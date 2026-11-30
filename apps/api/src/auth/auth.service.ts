import { ConflictException, Injectable, UnauthorizedException, BadRequestException, HttpException, HttpStatus } from '@nestjs/common';
import { randomInt } from 'crypto';
import * as bcrypt from 'bcryptjs';
import { PrismaService } from '../common/prisma.service';
import { ClockService } from '../common/clock.service';
import { hashToken, newToken } from '../common/crypto';
import { AuthUser } from '../common/decorators';
import { config } from '../config';
import { MailService } from './mail.service';
import { serverT, serverText } from '../common/i18n';
import type { Locale } from '@koto/shared';
import type { GoogleProfile } from './google.service';

const BCRYPT_ROUNDS = process.env.NODE_ENV === 'test' ? 4 : 12;
// Hash factice pour que la durée de réponse ne révèle pas si un compte existe.
const DUMMY_HASH = bcrypt.hashSync('dummy-password-koto', 4);
/** Valeur de passwordHash d'un compte créé avec Google : aucun mot de passe ne peut y correspondre. */
export const NO_PASSWORD = '!';
const CODE_TTL_MS = 15 * 60_000;
const CODE_MAX_ATTEMPTS = 5;
const CODE_RESEND_MS = 60_000;

/** Issue d'une connexion Google qui ne peut pas aboutir (affichée par l'application). */
export class GoogleSignInError extends Error {
  constructor(readonly reason: 'unverified' | 'link_required' | 'taken') {
    super(reason);
  }
}

@Injectable()
export class AuthService {
  constructor(private prisma: PrismaService, private clock: ClockService, private mail: MailService) {}

  async register(email: string, password: string, displayName: string, timezone?: string) {
    const existing = await this.prisma.user.findUnique({ where: { email } });
    if (existing) throw new ConflictException('Un compte existe déjà avec cette adresse e-mail.');
    const passwordHash = await bcrypt.hash(password, BCRYPT_ROUNDS);
    return this.prisma.user.create({
      data: {
        email,
        passwordHash,
        displayName: displayName.trim(),
        preferences: { create: timezone ? { timezone } : {} },
        notificationPrefs: { create: {} },
      },
    });
  }

  async login(email: string, password: string) {
    const user = await this.prisma.user.findUnique({ where: { email } });
    const hash = user && user.passwordHash !== NO_PASSWORD ? user.passwordHash : DUMMY_HASH;
    const ok = await bcrypt.compare(password, hash);
    if (!user || user.passwordHash === NO_PASSWORD || !ok) throw new UnauthorizedException('E-mail ou mot de passe incorrect.');
    return user;
  }

  async verifyPassword(userId: string, password: string) {
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    if (user.passwordHash === NO_PASSWORD) return false;
    return bcrypt.compare(password, user.passwordHash);
  }

  // ───────────────────────────── Adresse e-mail vérifiée ─────────────────────────────

  private codeHash(userId: string, code: string) {
    return hashToken(`${userId}:${code}`);
  }

  /**
   * Envoie un code à 6 chiffres (valable 15 minutes) à l'adresse du compte, ou à une nouvelle adresse à adopter.
   * Un seul envoi par minute ; un nouveau code annule les précédents.
   */
  async sendEmailCode(userId: string, locale: Locale = 'fr', newEmail?: string) {
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    const target = newEmail ?? user.email;
    if (!newEmail && user.emailVerifiedAt) throw new BadRequestException('Cette adresse est déjà vérifiée.');
    if (newEmail) {
      if (newEmail === user.email) throw new BadRequestException('C’est déjà l’adresse de ce compte.');
      if (await this.prisma.user.findUnique({ where: { email: newEmail } })) throw new ConflictException('Un compte existe déjà avec cette adresse e-mail.');
    }
    const now = this.clock.now();
    const last = await this.prisma.emailCode.findFirst({ where: { userId }, orderBy: { createdAt: 'desc' } });
    if (last && now.getTime() - last.createdAt.getTime() < CODE_RESEND_MS)
      throw new HttpException('Un code vient d’être envoyé. Patiente une minute avant d’en demander un autre.', HttpStatus.TOO_MANY_REQUESTS);
    const code = String(randomInt(0, 1_000_000)).padStart(6, '0');
    await this.prisma.$transaction([
      this.prisma.emailCode.updateMany({ where: { userId, usedAt: null }, data: { usedAt: now } }),
      this.prisma.emailCode.create({ data: { userId, email: target, codeHash: this.codeHash(userId, code), expiresAt: new Date(now.getTime() + CODE_TTL_MS), createdAt: now } }),
    ]);
    await this.mail.send(
      target,
      serverText('Koto Quest — ton code de vérification', locale),
      serverT('Ton code de vérification Koto Quest : {0}\n\nIl est valable 15 minutes. Si tu n’es pas à l’origine de cette demande, ignore ce message : sans ce code, rien ne change sur le compte.', [code], locale),
    );
    return { email: target };
  }

  /** Changement d'adresse : le mot de passe est redemandé (s'il y en a un), puis la nouvelle adresse doit être prouvée par code. */
  async requestEmailChange(userId: string, newEmail: string, password: string | undefined, locale: Locale = 'fr') {
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    if (user.passwordHash !== NO_PASSWORD && !(await this.verifyPassword(userId, password ?? ''))) throw new UnauthorizedException('Mot de passe incorrect.');
    return this.sendEmailCode(userId, locale, newEmail);
  }

  /** Valide le code : l'adresse visée devient l'adresse vérifiée du compte. Cinq essais par code. */
  async verifyEmailCode(userId: string, code: string, locale: Locale = 'fr') {
    const now = this.clock.now();
    const row = await this.prisma.emailCode.findFirst({ where: { userId, usedAt: null }, orderBy: { createdAt: 'desc' } });
    const invalid = new BadRequestException('Code incorrect ou expiré. Demande un nouveau code.');
    if (!row || row.expiresAt <= now || row.attempts >= CODE_MAX_ATTEMPTS) throw invalid;
    if (row.codeHash !== this.codeHash(userId, code.trim())) {
      await this.prisma.emailCode.update({ where: { id: row.id }, data: { attempts: { increment: 1 } } });
      throw invalid;
    }
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    const changed = row.email !== user.email;
    if (changed && (await this.prisma.user.findUnique({ where: { email: row.email } }))) throw new ConflictException('Un compte existe déjà avec cette adresse e-mail.');
    await this.prisma.$transaction([
      this.prisma.emailCode.update({ where: { id: row.id }, data: { usedAt: now } }),
      this.prisma.user.update({ where: { id: userId }, data: { email: row.email, emailVerifiedAt: now } }),
      // Un lien « mot de passe oublié » envoyé à l'ancienne adresse ne doit plus servir.
      ...(changed ? [this.prisma.passwordResetToken.deleteMany({ where: { userId } })] : []),
    ]);
    if (changed)
      await this.mail.send(
        user.email,
        serverText('Koto Quest — adresse e-mail modifiée', locale),
        serverT('L’adresse e-mail de ton compte Koto Quest vient d’être remplacée par {0}. Si ce n’est pas toi, réponds à ce message ou écris-nous sans attendre.', [row.email], locale),
      );
    return { email: row.email, changed };
  }

  // ───────────────────────────── Compte Google ─────────────────────────────

  /**
   * Connexion avec Google. Un compte déjà relié est retrouvé par son identifiant Google ; sinon l'adresse sert de lien,
   * mais seulement si elle est prouvée des deux côtés (par Google, et sur le compte Koto Quest). Un compte existant dont
   * l'adresse n'a jamais été vérifiée n'est pas relié en silence : n'importe qui aurait pu le créer avec l'adresse d'autrui.
   */
  async loginWithGoogle(g: GoogleProfile, timezone?: string) {
    const linked = await this.prisma.user.findUnique({ where: { googleSub: g.sub } });
    if (linked) return linked;
    if (!g.emailVerified) throw new GoogleSignInError('unverified');
    const byEmail = await this.prisma.user.findUnique({ where: { email: g.email } });
    if (byEmail) {
      if (!byEmail.emailVerifiedAt) throw new GoogleSignInError('link_required');
      return this.prisma.user.update({ where: { id: byEmail.id }, data: { googleSub: g.sub } });
    }
    const displayName = (g.name?.trim() || g.email.split('@')[0]).slice(0, 40);
    return this.prisma.user.create({
      data: {
        email: g.email,
        emailVerifiedAt: this.clock.now(),
        googleSub: g.sub,
        passwordHash: NO_PASSWORD,
        displayName,
        preferences: { create: timezone ? { timezone } : {} },
        notificationPrefs: { create: {} },
      },
    });
  }

  /** Relie un compte Google au compte connecté. Si c'est la même adresse, elle est du même coup vérifiée. */
  async linkGoogle(userId: string, g: GoogleProfile) {
    const other = await this.prisma.user.findUnique({ where: { googleSub: g.sub } });
    if (other && other.id !== userId) throw new GoogleSignInError('taken');
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    const proves = g.emailVerified && g.email === user.email && !user.emailVerifiedAt;
    await this.prisma.user.update({ where: { id: userId }, data: { googleSub: g.sub, ...(proves ? { emailVerifiedAt: this.clock.now() } : {}) } });
  }

  // ───────────────────────────── Tickets de l'application mobile ─────────────────────────────

  private async newTicket(kind: 'login' | 'link', userId: string, challenge?: string) {
    const token = newToken();
    await this.prisma.authTicket.create({ data: { kind, userId, tokenHash: hashToken(token), challenge: challenge ?? null, expiresAt: new Date(this.clock.now().getTime() + 120_000) } });
    return token;
  }

  /** Consomme un ticket (une seule fois, dans les 2 minutes). Renvoie null s'il est inconnu, périmé ou déjà utilisé. */
  private async useTicket(kind: 'login' | 'link', token: string) {
    const now = this.clock.now();
    const row = await this.prisma.authTicket.findUnique({ where: { tokenHash: hashToken(token) } });
    if (!row || row.kind !== kind || row.usedAt || row.expiresAt <= now) return null;
    const done = await this.prisma.authTicket.updateMany({ where: { id: row.id, usedAt: null }, data: { usedAt: now } });
    return done.count === 1 ? row : null;
  }

  /** Appli connectée qui veut relier Google : ticket à présenter au départ vers Google (le navigateur n'a pas la session de l'appli). */
  linkTicket(userId: string) {
    return this.newTicket('link', userId);
  }

  async userOfLinkTicket(token: string) {
    return (await this.useTicket('link', token))?.userId ?? null;
  }

  /** Fin d'une connexion Google réussie depuis l'appli : ticket rapporté par le navigateur, lié au secret de l'appli. */
  loginTicket(userId: string, challenge: string) {
    return this.newTicket('login', userId, challenge);
  }

  /** L'appli échange son ticket contre une session, en prouvant qu'elle détient le secret annoncé au départ. */
  async redeemLoginTicket(token: string, verifier: string) {
    const row = await this.useTicket('login', token);
    if (!row || !row.challenge || row.challenge !== hashToken(verifier)) throw new UnauthorizedException('Connexion expirée. Réessaie.');
    return row.userId;
  }

  /** Détache le compte Google, à condition qu'il reste un mot de passe pour se connecter. */
  async unlinkGoogle(userId: string) {
    const user = await this.prisma.user.findUniqueOrThrow({ where: { id: userId } });
    if (user.passwordHash === NO_PASSWORD) throw new BadRequestException('Choisis d’abord un mot de passe (« Mot de passe oublié »), sinon tu ne pourrais plus te connecter.');
    await this.prisma.user.update({ where: { id: userId }, data: { googleSub: null } });
  }

  async createSession(userId: string, userAgent?: string) {
    const token = newToken();
    const expiresAt = new Date(this.clock.now().getTime() + config.sessionTtlDays * 86_400_000);
    await this.prisma.session.create({ data: { userId, tokenHash: hashToken(token), expiresAt, userAgent: userAgent?.slice(0, 200) } });
    return { token, expiresAt };
  }

  async validateSession(token: string): Promise<AuthUser | null> {
    const session = await this.prisma.session.findUnique({ where: { tokenHash: hashToken(token) }, include: { user: true } });
    const now = this.clock.now();
    if (!session || session.expiresAt <= now) return null;
    // Dernière visite, enregistrée au plus une fois par jour (durée de conservation des comptes)
    if (!session.user.lastSeenAt || now.getTime() - session.user.lastSeenAt.getTime() > 86_400_000)
      await this.prisma.user.update({ where: { id: session.user.id }, data: { lastSeenAt: now } }).catch(() => undefined);
    return { id: session.user.id, email: session.user.email, sessionId: session.id };
  }

  async logout(sessionId: string) {
    await this.prisma.session.deleteMany({ where: { id: sessionId } });
  }

  /** Répond toujours de la même façon pour ne pas révéler l'existence d'un compte. */
  async forgotPassword(email: string, locale: Locale = 'fr') {
    const user = await this.prisma.user.findUnique({ where: { email } });
    if (!user) return;
    const token = newToken();
    await this.prisma.passwordResetToken.create({
      data: { userId: user.id, tokenHash: hashToken(token), expiresAt: new Date(this.clock.now().getTime() + 3600_000) },
    });
    await this.mail.send(
      email,
      serverText('Koto Quest — réinitialisation du mot de passe', locale),
      serverT('Pour choisir un nouveau mot de passe (lien valable 1 heure) :\n{0}/reset-password?token={1}', [config.webOrigin.split(',')[0].trim(), token], locale),
    );
  }

  async resetPassword(token: string, password: string) {
    const row = await this.prisma.passwordResetToken.findUnique({ where: { tokenHash: hashToken(token) } });
    if (!row || row.usedAt || row.expiresAt <= this.clock.now()) throw new BadRequestException('Lien invalide ou expiré.');
    const passwordHash = await bcrypt.hash(password, BCRYPT_ROUNDS);
    await this.prisma.$transaction([
      this.prisma.user.update({ where: { id: row.userId }, data: { passwordHash } }),
      this.prisma.passwordResetToken.update({ where: { id: row.id }, data: { usedAt: this.clock.now() } }),
      // Toutes les sessions existantes sont révoquées.
      this.prisma.session.deleteMany({ where: { userId: row.userId } }),
    ]);
  }
}
