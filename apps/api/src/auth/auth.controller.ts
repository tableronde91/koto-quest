import { Body, Controller, Delete, Get, HttpCode, Post, Query, Req, Res, Headers } from '@nestjs/common';
import { ApiTags } from '@nestjs/swagger';
import { Throttle } from '@nestjs/throttler';
import type { Request, Response } from 'express';
import { CurrentUser, Public, AuthUser } from '../common/decorators';
import { OAUTH_COOKIE, SESSION_COOKIE, config } from '../config';
import { AuthService, GoogleSignInError } from './auth.service';
import { GoogleService } from './google.service';
import { MailService } from './mail.service';
import { EmailChangeDto, EmailCodeDto, ForgotPasswordDto, LoginDto, RegisterDto, ResetPasswordDto } from './dto';
import { newToken } from '../common/crypto';
import { asLocale } from '../common/i18n';

const authLimit = { default: { limit: config.authRateLimit, ttl: 60_000 } };

@ApiTags('auth')
@Controller('auth')
export class AuthController {
  constructor(private auth: AuthService, private google: GoogleService, private mail: MailService) {}

  /**
   * Ouvre une session. Navigateur : cookie httpOnly (le jeton n'est jamais lisible par le JavaScript).
   * Application mobile (en-tête X-Koto-Client: mobile) : le jeton est renvoyé dans la réponse pour être
   * rangé dans le coffre sécurisé du téléphone, puis envoyé en « Authorization: Bearer ».
   */
  private async startSession(res: Response, req: Request, userId: string): Promise<{ token?: string; expiresAt?: string }> {
    const { token, expiresAt } = await this.auth.createSession(userId, req.headers['user-agent']);
    if (req.headers['x-koto-client'] === 'mobile') return { token, expiresAt: expiresAt.toISOString() };
    res.cookie(SESSION_COOKIE, token, {
      httpOnly: true,
      sameSite: 'lax',
      secure: config.cookieSecure,
      expires: expiresAt,
      path: '/',
    });
    return {};
  }

  @Public() @Throttle(authLimit) @Post('register')
  async register(@Body() dto: RegisterDto, @Req() req: Request, @Res({ passthrough: true }) res: Response) {
    const tz = typeof req.headers['x-timezone'] === 'string' ? req.headers['x-timezone'] : undefined;
    const valid = tz && (() => { try { new Intl.DateTimeFormat('en', { timeZone: tz }); return true; } catch { return false; } })();
    const user = await this.auth.register(dto.email, dto.password, dto.displayName, valid ? tz : undefined);
    // Le code de vérification part tout de suite ; le compte fonctionne sans attendre.
    await this.auth.sendEmailCode(user.id, asLocale(req.headers['accept-language'])).catch(() => undefined);
    return { id: user.id, ...(await this.startSession(res, req, user.id)) };
  }

  @Public() @Throttle(authLimit) @Post('login') @HttpCode(200)
  async login(@Body() dto: LoginDto, @Req() req: Request, @Res({ passthrough: true }) res: Response) {
    const user = await this.auth.login(dto.email, dto.password);
    return { id: user.id, ...(await this.startSession(res, req, user.id)) };
  }

  @Post('logout') @HttpCode(204)
  async logout(@CurrentUser() user: AuthUser, @Res({ passthrough: true }) res: Response) {
    await this.auth.logout(user.sessionId);
    res.clearCookie(SESSION_COOKIE, { path: '/' });
  }

  @Public() @Throttle(authLimit) @Post('forgot-password') @HttpCode(200)
  async forgot(@Body() dto: ForgotPasswordDto, @Headers('accept-language') lang?: string) {
    await this.auth.forgotPassword(dto.email, asLocale(lang));
    return { message: 'Si un compte existe pour cette adresse, un e-mail vient d’être envoyé.' };
  }

  @Public() @Throttle(authLimit) @Post('reset-password') @HttpCode(200)
  async reset(@Body() dto: ResetPasswordDto) {
    await this.auth.resetPassword(dto.token, dto.password);
    return { message: 'Mot de passe modifié. Vous pouvez vous connecter.' };
  }

  // ───────────────────────────── Adresse e-mail vérifiée ─────────────────────────────

  /** Renvoie un code de vérification à l'adresse du compte. */
  @Throttle(authLimit) @Post('email/send-code') @HttpCode(200)
  async sendCode(@CurrentUser() user: AuthUser, @Headers('accept-language') lang?: string) {
    return this.auth.sendEmailCode(user.id, asLocale(lang));
  }

  /** Demande à remplacer l'adresse du compte : un code part vers la nouvelle adresse. */
  @Throttle(authLimit) @Post('email/change') @HttpCode(200)
  async changeEmail(@CurrentUser() user: AuthUser, @Body() dto: EmailChangeDto, @Headers('accept-language') lang?: string) {
    return this.auth.requestEmailChange(user.id, dto.email, dto.password, asLocale(lang));
  }

  @Throttle(authLimit) @Post('email/verify') @HttpCode(200)
  async verifyCode(@CurrentUser() user: AuthUser, @Body() dto: EmailCodeDto, @Headers('accept-language') lang?: string) {
    return this.auth.verifyEmailCode(user.id, dto.code, asLocale(lang));
  }

  // ───────────────────────────── Compte Google ─────────────────────────────

  /** Ce que ce serveur sait faire : connexion Google (si configurée) et envoi réel d'e-mails (si un SMTP est configuré). */
  @Public() @Get('providers')
  providers() {
    return { google: this.google.enabled, email: this.mail.delivers };
  }

  /**
   * Départ vers Google. « link=1 » : relier Google au compte déjà connecté (depuis le profil).
   * Un cookie éphémère garde l'état de la demande : au retour, il doit correspondre à ce que Google renvoie.
   */
  @Public() @Throttle(authLimit) @Get('google/start')
  async googleStart(@Query('link') link: string | undefined, @Req() req: Request, @Res() res: Response) {
    if (!this.google.enabled) return res.redirect(`${config.publicUrl}/welcome?google=unavailable`);
    let linkUserId: string | undefined;
    if (link) {
      const session = req.cookies?.[SESSION_COOKIE] ? await this.auth.validateSession(req.cookies[SESSION_COOKIE]) : null;
      if (!session) return res.redirect(`${config.publicUrl}/welcome?google=failed`);
      linkUserId = session.id;
    }
    const state = newToken();
    const nonce = newToken();
    res.cookie(OAUTH_COOKIE, JSON.stringify({ state, nonce, link: linkUserId }), { httpOnly: true, sameSite: 'lax', secure: config.cookieSecure, maxAge: 600_000, path: '/api/auth/google' });
    return res.redirect(this.google.authUrl(state, nonce));
  }

  @Public() @Throttle(authLimit) @Get('google/callback')
  async googleCallback(@Query('code') code: string | undefined, @Query('state') state: string | undefined, @Req() req: Request, @Res() res: Response) {
    const home = config.publicUrl;
    let saved: { state?: string; nonce?: string; link?: string } = {};
    try { saved = JSON.parse(req.cookies?.[OAUTH_COOKIE] ?? '{}'); } catch { /* cookie illisible : traité comme absent */ }
    res.clearCookie(OAUTH_COOKIE, { path: '/api/auth/google' });
    const back = (page: string, outcome: string) => res.redirect(`${home}${page}?google=${outcome}`);
    const page = saved.link ? '/profile' : '/welcome';
    if (!this.google.enabled || !code || !state || !saved.state || state !== saved.state || !saved.nonce) return back(page, 'failed');
    const profile = await this.google.exchange(code, saved.nonce);
    if (!profile) return back(page, 'failed');
    try {
      if (saved.link) {
        // La personne qui revient de Google doit être celle qui est partie du profil.
        const session = req.cookies?.[SESSION_COOKIE] ? await this.auth.validateSession(req.cookies[SESSION_COOKIE]) : null;
        if (!session || session.id !== saved.link) return back('/welcome', 'failed');
        await this.auth.linkGoogle(session.id, profile);
        return back('/profile', 'linked');
      }
      const user = await this.auth.loginWithGoogle(profile);
      await this.startSession(res, req, user.id);
      return res.redirect(`${home}/`);
    } catch (e) {
      if (e instanceof GoogleSignInError) return back(page, e.reason);
      throw e;
    }
  }

  @Delete('google') @HttpCode(204)
  async googleUnlink(@CurrentUser() user: AuthUser) {
    await this.auth.unlinkGoogle(user.id);
  }
}
