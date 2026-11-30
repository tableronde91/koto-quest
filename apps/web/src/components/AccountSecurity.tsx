import { useState, type FormEvent } from 'react';
import { Link, useSearchParams } from 'react-router';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import type { MeDto } from '@koto/shared';
import { LOCAL, api, del, post } from '../api/client';
import { T } from '../i18n';

/** Ce que le serveur sait faire : connexion Google (si les clés sont configurées), envoi réel d'e-mails (si un SMTP l'est). */
function useProviders() {
  return useQuery({ queryKey: ['auth-providers'], queryFn: () => api<{ google: boolean; email: boolean }>('/auth/providers'), enabled: !LOCAL, staleTime: Infinity, retry: false }).data;
}

export function useGoogleEnabled() {
  return !!useProviders()?.google;
}

/** Message correspondant à l'issue d'un aller-retour chez Google (paramètre « ?google= » posé par le serveur). */
export function googleOutcome(reason: string | null): { ok: boolean; text: string } | null {
  switch (reason) {
    case null:
    case '':
      return null;
    case 'linked':
      return { ok: true, text: T("Ton compte Google est relié : tu peux maintenant te connecter en un clic.") };
    case 'link_required':
      return { ok: false, text: T("Un compte existe déjà avec cette adresse, mais elle n’a pas encore été vérifiée. Connecte-toi avec ton mot de passe, puis relie Google depuis ton profil.") };
    case 'unverified':
      return { ok: false, text: T("Google n’a pas confirmé l’adresse e-mail de ce compte. Vérifie-la chez Google, ou connecte-toi avec ton mot de passe.") };
    case 'taken':
      return { ok: false, text: T("Ce compte Google est déjà relié à un autre compte Koto Quest.") };
    case 'unavailable':
      return { ok: false, text: T("La connexion avec Google n’est pas disponible pour le moment.") };
    default:
      return { ok: false, text: T("La connexion avec Google n’a pas abouti. Réessaie.") };
  }
}

function GoogleMark() {
  return (
    <svg viewBox="0 0 18 18" width="18" height="18" aria-hidden="true">
      <path fill="#4285F4" d="M17.64 9.2c0-.64-.06-1.25-.16-1.84H9v3.48h4.84a4.14 4.14 0 0 1-1.8 2.72v2.26h2.92c1.7-1.57 2.68-3.88 2.68-6.62z" />
      <path fill="#34A853" d="M9 18c2.43 0 4.47-.8 5.96-2.18l-2.92-2.26c-.8.54-1.84.86-3.04.86-2.34 0-4.32-1.58-5.03-3.7H.96v2.33A9 9 0 0 0 9 18z" />
      <path fill="#FBBC05" d="M3.97 10.72a5.4 5.4 0 0 1 0-3.44V4.95H.96a9 9 0 0 0 0 8.1l3.01-2.33z" />
      <path fill="#EA4335" d="M9 3.58c1.32 0 2.5.45 3.44 1.35l2.58-2.59A9 9 0 0 0 .96 4.95l3.01 2.33C4.68 5.16 6.66 3.58 9 3.58z" />
    </svg>
  );
}

/** Lien vers Google : une navigation complète (le serveur redirige), pas d'appel en arrière-plan ni de script tiers. */
export function GoogleButton({ link = false, children }: { link?: boolean; children: string }) {
  return (
    <a href={`/api/auth/google/start${link ? '?link=1' : ''}`} className="btn btn-quiet w-full gap-3">
      <GoogleMark />
      {children}
    </a>
  );
}

/** Rappel discret sur l'accueil tant que l'adresse du compte n'a pas été vérifiée. */
export function VerifyEmailBanner({ me }: { me: MeDto }) {
  const providers = useProviders();
  // Sans envoi d'e-mails sur ce serveur, on ne réclame pas un code que personne ne peut recevoir.
  if (LOCAL || me.emailVerified || !providers?.email) return null;
  return (
    <aside aria-label={T("Sécurité du compte")} className="mb-6 flex flex-wrap items-center gap-3 rounded-2xl border-2 border-gold bg-surface p-4">
      <p className="min-w-0 flex-1">
        <strong>{T("Ton adresse e-mail n’est pas encore vérifiée.")}</strong>{' '}
        {T("Vérifie-la pour pouvoir récupérer ton compte en cas d’oubli du mot de passe.")}
      </p>
      <Link to="/profile#securite" className="btn btn-gold">{T("Vérifier mon adresse")}</Link>
    </aside>
  );
}

/** Profil : adresse e-mail (vérification par code, changement) et compte Google relié. */
export function SecuritySection({ me }: { me: MeDto }) {
  const qc = useQueryClient();
  const providers = useProviders();
  const googleEnabled = !!providers?.google;
  const mailOff = providers?.email === false;
  const [params, setParams] = useSearchParams();
  const outcome = googleOutcome(params.get('google'));
  /** Adresse à laquelle un code vient d'être envoyé (null : aucun envoi pendant cette visite). */
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [changing, setChanging] = useState(false);
  const [notice, setNotice] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [pending, setPending] = useState(false);

  async function run(action: () => Promise<void>) {
    setPending(true);
    setError(null);
    setNotice(null);
    try {
      await action();
    } catch (err) {
      setError(err instanceof Error ? err.message : T("Erreur"));
    } finally {
      setPending(false);
    }
  }

  const sendCode = () =>
    run(async () => {
      const r = await post<{ email: string }>('/auth/email/send-code');
      setSentTo(r.email);
      setNotice(T("Code envoyé à {0}.", [r.email]));
    });

  const verify = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const form = e.currentTarget;
    void run(async () => {
      const r = await post<{ email: string; changed: boolean }>('/auth/email/verify', { code: new FormData(form).get('code') });
      await qc.invalidateQueries({ queryKey: ['me'] });
      setSentTo(null);
      setChanging(false);
      setNotice(r.changed ? T("Ton adresse est maintenant {0}, et elle est vérifiée.", [r.email]) : T("Adresse vérifiée, merci !"));
    });
  };

  const changeEmail = (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    void run(async () => {
      const r = await post<{ email: string }>('/auth/email/change', { email: f.get('email'), ...(me.hasPassword ? { password: f.get('password') } : {}) });
      setSentTo(r.email);
      setNotice(T("Code envoyé à {0}. L’adresse ne changera qu’une fois le code saisi.", [r.email]));
    });
  };

  const unlink = () =>
    run(async () => {
      await del('/auth/google');
      await qc.invalidateQueries({ queryKey: ['me'] });
      if (params.has('google')) setParams({}, { replace: true });
      setNotice(T("Compte Google détaché."));
    });

  // Un code est parti à l'inscription : tant que l'adresse n'est pas vérifiée, on propose directement de le saisir.
  const awaitingCode = !mailOff && (sentTo !== null || !me.emailVerified);

  return (
    <section id="securite" aria-labelledby="security-title" className="flex scroll-mt-6 flex-col gap-5">
      <h2 id="security-title" className="text-2xl">{T("Connexion et sécurité")}</h2>
      {outcome && <p role={outcome.ok ? 'status' : 'alert'} className={`rounded-xl p-3 font-bold ${outcome.ok ? 'bg-ok-bg' : 'bg-ko-bg'}`}>{outcome.text}</p>}

      <div className="panel flex flex-col gap-4 p-5">
        <div className="flex flex-wrap items-center gap-3">
          <div className="min-w-0 flex-1">
            <h3 className="font-bold">{T("Adresse e-mail")}</h3>
            <p className="break-all">{me.email}</p>
          </div>
          <span className={`rounded-full px-3 py-1 text-sm font-bold ${me.emailVerified ? 'bg-ok-bg' : 'bg-ko-bg'}`}>{me.emailVerified ? T("Vérifiée") : T("Non vérifiée")}</span>
        </div>

        {awaitingCode && (
          <form onSubmit={verify} className="flex flex-col gap-3">
            <p className="text-ink-soft">
              {sentTo
                ? T("Saisis le code à 6 chiffres reçu à {0}. Il est valable 15 minutes.", [sentTo])
                : T("Saisis le code à 6 chiffres reçu par e-mail à l’inscription, ou demande-en un nouveau.")}
            </p>
            <div className="flex flex-wrap items-end gap-3">
              <label className="flex flex-col gap-1 font-bold">{T("Code de vérification")}
                <input name="code" required inputMode="numeric" pattern="\d{6}" maxLength={6} autoComplete="one-time-code" className="field w-40 text-center text-xl font-normal tracking-widest" />
              </label>
              <button className="btn btn-primary" disabled={pending}>{T("Valider le code")}</button>
              {!me.emailVerified && (!sentTo || sentTo === me.email) && <button type="button" className="btn btn-quiet" disabled={pending} onClick={sendCode}>{T("Renvoyer un code")}</button>}
            </div>
          </form>
        )}

        {mailOff && !me.emailVerified && <p className="text-ink-soft">{T("L’envoi d’e-mails n’est pas encore activé sur ce site : la vérification par code sera proposée dès qu’il le sera.")}</p>}

        {mailOff ? null : changing ? (
          <form onSubmit={changeEmail} className="flex flex-col gap-3 border-t border-line pt-4">
            <label className="flex flex-col gap-1 font-bold">{T("Nouvelle adresse e-mail")}<input name="email" type="email" required maxLength={254} autoComplete="email" className="field max-w-md font-normal" /></label>
            {me.hasPassword && <label className="flex flex-col gap-1 font-bold">{T("Ton mot de passe actuel")}<input name="password" type="password" required autoComplete="current-password" className="field max-w-md font-normal" /></label>}
            <div className="flex flex-wrap gap-3">
              <button className="btn btn-primary" disabled={pending}>{T("Recevoir un code à cette adresse")}</button>
              <button type="button" className="btn btn-quiet" onClick={() => setChanging(false)}>{T("Annuler")}</button>
            </div>
          </form>
        ) : (
          <div><button className="btn btn-quiet" onClick={() => { setChanging(true); setNotice(null); setError(null); }}>{T("Changer d’adresse e-mail")}</button></div>
        )}

        {notice && <p role="status" className="rounded-xl bg-ok-bg p-3 font-bold">{notice}</p>}
        {error && <p role="alert" className="rounded-xl bg-ko-bg p-3 font-bold">{error}</p>}
      </div>

      {(googleEnabled || me.googleLinked) && (
        <div className="panel flex flex-wrap items-center gap-4 p-5">
          <div className="min-w-0 flex-1">
            <h3 className="font-bold">{T("Compte Google")}</h3>
            <p className="text-ink-soft">
              {me.googleLinked
                ? T("Relié : tu peux te connecter avec Google, sans mot de passe.")
                : T("Relie ton compte Google pour te connecter en un clic, sans saisir de mot de passe.")}
            </p>
            {me.googleLinked && !me.hasPassword && <p className="mt-1 text-sm text-ink-soft">{T("Ce compte n’a pas de mot de passe. Pour en créer un, déconnecte-toi puis utilise « Mot de passe oublié ».")}</p>}
          </div>
          {me.googleLinked
            ? me.hasPassword && <button className="btn btn-quiet" disabled={pending} onClick={unlink}>{T("Détacher Google")}</button>
            : <div className="w-full sm:w-auto"><GoogleButton link>{T("Relier mon compte Google")}</GoogleButton></div>}
        </div>
      )}
    </section>
  );
}
