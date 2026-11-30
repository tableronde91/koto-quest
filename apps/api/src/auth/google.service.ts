import { Injectable, Logger } from '@nestjs/common';
import { config } from '../config';

export interface GoogleProfile {
  /** Identifiant stable du compte Google */
  sub: string;
  email: string;
  /** Google garantit-il que l'adresse appartient bien à ce compte ? */
  emailVerified: boolean;
  name?: string;
}

/**
 * Connexion avec Google (OpenID Connect, « authorization code »).
 * Le navigateur est envoyé chez Google, qui le renvoie avec un code à usage unique ; le serveur échange ce code
 * contre l'identité du compte en s'authentifiant avec son secret. Aucun script Google n'est chargé dans la page
 * et le secret ne quitte jamais le serveur.
 */
@Injectable()
export class GoogleService {
  private readonly logger = new Logger('Google');

  get enabled() {
    return !!config.google.clientId && !!config.google.clientSecret;
  }

  get redirectUri() {
    return `${config.publicUrl}/api/auth/google/callback`;
  }

  authUrl(state: string, nonce: string) {
    const q = new URLSearchParams({
      client_id: config.google.clientId,
      redirect_uri: this.redirectUri,
      response_type: 'code',
      scope: 'openid email profile',
      state,
      nonce,
      prompt: 'select_account',
    });
    return `https://accounts.google.com/o/oauth2/v2/auth?${q}`;
  }

  /** Échange le code reçu contre l'identité du compte. Renvoie null si Google refuse ou si le jeton ne nous est pas destiné. */
  async exchange(code: string, nonce: string): Promise<GoogleProfile | null> {
    try {
      const res = await fetch('https://oauth2.googleapis.com/token', {
        method: 'POST',
        headers: { 'content-type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({
          code,
          client_id: config.google.clientId,
          client_secret: config.google.clientSecret,
          redirect_uri: this.redirectUri,
          grant_type: 'authorization_code',
        }),
      });
      if (!res.ok) {
        this.logger.warn(`Échange du code refusé par Google (${res.status})`);
        return null;
      }
      const { id_token } = (await res.json()) as { id_token?: string };
      return id_token ? this.readIdToken(id_token, nonce) : null;
    } catch (e) {
      this.logger.error(`Échange du code impossible : ${(e as Error).message}`);
      return null;
    }
  }

  /**
   * Le jeton vient d'être reçu de Google sur une connexion TLS authentifiée par notre secret : sa provenance est établie.
   * On vérifie tout de même qu'il nous est destiné, qu'il n'est pas périmé et qu'il répond bien à notre demande (nonce).
   */
  readIdToken(idToken: string, nonce: string, now = Date.now()): GoogleProfile | null {
    try {
      const p = JSON.parse(Buffer.from(idToken.split('.')[1], 'base64url').toString('utf8')) as Record<string, unknown>;
      const issOk = p.iss === 'https://accounts.google.com' || p.iss === 'accounts.google.com';
      if (!issOk || p.aud !== config.google.clientId || p.nonce !== nonce) return null;
      if (typeof p.exp !== 'number' || p.exp * 1000 <= now) return null;
      if (typeof p.sub !== 'string' || typeof p.email !== 'string') return null;
      return { sub: p.sub, email: p.email.trim().toLowerCase(), emailVerified: p.email_verified === true || p.email_verified === 'true', name: typeof p.name === 'string' ? p.name : undefined };
    } catch {
      return null;
    }
  }
}
