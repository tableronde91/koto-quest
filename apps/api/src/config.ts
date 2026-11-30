import 'dotenv/config';

function bool(v: string | undefined, d: boolean) {
  return v === undefined || v === '' ? d : ['1', 'true', 'yes'].includes(v.toLowerCase());
}

/** Configuration lue depuis l'environnement (aucun secret en dur dans le code). */
export const config = {
  port: Number(process.env.PORT ?? 3000),
  databaseUrl: process.env.DATABASE_URL ?? '',
  webOrigin: process.env.WEB_ORIGIN ?? 'http://localhost:5173',
  cookieSecure: bool(process.env.COOKIE_SECURE, false),
  sessionTtlDays: Number(process.env.SESSION_TTL_DAYS ?? 30),
  schedulerEnabled: bool(process.env.SCHEDULER_ENABLED, true),
  vapid: {
    publicKey: process.env.VAPID_PUBLIC_KEY ?? '',
    privateKey: process.env.VAPID_PRIVATE_KEY ?? '',
    subject: process.env.VAPID_SUBJECT ?? 'mailto:contact@koto-quest.local',
  },
  /**
   * Derrière un proxy inverse (Caddy, Nginx, hébergeur…) : nombre de proxys de confiance,
   * pour que la limitation de débit voie l'IP réelle des joueurs et non celle du proxy.
   */
  trustProxy: process.env.TRUST_PROXY ?? '',
  /** Dossier du site web compilé (apps/web/dist) : l'API le sert elle-même en production. */
  webDist: process.env.WEB_DIST ?? '',
  /** Envoi réel des e-mails (ex. smtps://utilisateur:motdepasse@smtp.exemple.fr:465). Vide = e-mails écrits dans les logs. */
  smtpUrl: process.env.SMTP_URL ?? '',
  mailFrom: process.env.MAIL_FROM ?? 'Koto Quest <no-reply@koto-quest.local>',
  /**
   * Connexion avec Google (facultative) : identifiant et secret du « client OAuth » créé dans la console Google Cloud.
   * Sans ces deux valeurs, le bouton Google n'est pas proposé.
   */
  google: {
    clientId: process.env.GOOGLE_CLIENT_ID ?? '',
    clientSecret: process.env.GOOGLE_CLIENT_SECRET ?? '',
  },
  /** Adresse publique du site (retour de Google). Par défaut : la première origine de WEB_ORIGIN. */
  publicUrl: (process.env.PUBLIC_URL ?? (process.env.WEB_ORIGIN ?? 'http://localhost:5173').split(',')[0]).trim().replace(/\/$/, ''),
  /** Plafond de limitation de débit des routes d'authentification (requêtes / minute / IP). */
  authRateLimit: Number(process.env.AUTH_RATE_LIMIT ?? 10),
};

/** Adresse de retour dans l'application mobile après un passage chez Google (schéma déclaré dans apps/mobile/app.json). */
export const APP_RETURN_URL = 'kotoquest://auth';
export const SESSION_COOKIE = 'koto_session';
/** Cookie éphémère (10 min) qui protège l'aller-retour vers Google. */
export const OAUTH_COOKIE = 'koto_oauth';
