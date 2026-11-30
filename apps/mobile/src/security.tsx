import { useState } from 'react';
import { Platform, Pressable, Text, TextInput, View } from 'react-native';
import { useRouter } from 'expo-router';
import { useQuery, useQueryClient } from '@tanstack/react-query';
import * as Crypto from 'expo-crypto';
import * as WebBrowser from 'expo-web-browser';
import type { MeDto } from '@koto/shared';
import { api, del, post } from './api';
import { API_URL } from './config';
import { C } from './theme';
import { Button, Card, H2, P } from './ui';
import { T } from './i18n';

/** Adresse par laquelle le navigateur rend la main à l'appli (schéma déclaré dans app.json, connu du serveur). */
const RETURN_URL = 'kotoquest://auth';

/** Ce que le serveur sait faire : connexion Google (si configurée), envoi réel d'e-mails (si un SMTP l'est). */
export function useProviders() {
  return useQuery({ queryKey: ['auth-providers'], queryFn: () => api<{ google: boolean; email: boolean }>('/auth/providers'), staleTime: Infinity, retry: false }).data;
}

/**
 * Google est proposé dans l'appli installée, pas dans son aperçu web : le retour se fait par le schéma « kotoquest:// »,
 * qu'un navigateur ne connaît pas (le site web a son propre bouton).
 */
export function useGoogleEnabled() {
  return !!useProviders()?.google && Platform.OS !== 'web';
}

/** Message correspondant à l'issue d'un passage chez Google. */
export function googleOutcome(reason: string | null | undefined): { ok: boolean; text: string } | null {
  switch (reason) {
    case null:
    case undefined:
    case '':
    case 'cancelled':
      return null;
    case 'linked':
      return { ok: true, text: T('Ton compte Google est relié : tu peux maintenant te connecter en un clic.') };
    case 'link_required':
      return { ok: false, text: T('Un compte existe déjà avec cette adresse, mais elle n’a pas encore été vérifiée. Connecte-toi avec ton mot de passe, puis relie Google depuis ton profil.') };
    case 'unverified':
      return { ok: false, text: T('Google n’a pas confirmé l’adresse e-mail de ce compte. Vérifie-la chez Google, ou connecte-toi avec ton mot de passe.') };
    case 'taken':
      return { ok: false, text: T('Ce compte Google est déjà relié à un autre compte Koto Quest.') };
    case 'unavailable':
      return { ok: false, text: T('La connexion avec Google n’est pas disponible pour le moment.') };
    default:
      return { ok: false, text: T('La connexion avec Google n’a pas abouti. Réessaie.') };
  }
}

const param = (url: string, name: string) => new RegExp(`[?&]${name}=([^&#]*)`).exec(url)?.[1] ?? null;

/**
 * Ouvre Google dans le navigateur sécurisé du téléphone (pas dans une vue intégrée : Google le refuse, et l'appli ne doit
 * jamais voir le mot de passe). L'appli garde un secret tiré au hasard et n'en montre que l'empreinte : si une autre
 * application interceptait le retour, le ticket qu'elle obtiendrait ne lui servirait à rien sans ce secret.
 */
export async function passThroughGoogle(linkTicket?: string): Promise<{ ticket: string | null; verifier: string; outcome: string | null }> {
  const bytes = await Crypto.getRandomBytesAsync(32);
  const verifier = Array.from(bytes, (b) => b.toString(16).padStart(2, '0')).join('');
  const challenge = await Crypto.digestStringAsync(Crypto.CryptoDigestAlgorithm.SHA256, verifier);
  const url = `${API_URL}/api/auth/google/start?app=${challenge}${linkTicket ? `&link=${encodeURIComponent(linkTicket)}` : ''}`;
  const res = await WebBrowser.openAuthSessionAsync(url, RETURN_URL);
  if (res.type !== 'success') return { ticket: null, verifier, outcome: 'cancelled' };
  const ticket = param(res.url, 'ticket');
  return { ticket, verifier, outcome: ticket ? null : param(res.url, 'google') ?? 'failed' };
}

function GoogleMark() {
  return (
    <View accessible={false} style={{ width: 22, height: 22, borderRadius: 11, backgroundColor: '#fff', alignItems: 'center', justifyContent: 'center', borderWidth: 1, borderColor: C.line }}>
      <Text style={{ fontWeight: '900', color: '#4285F4', fontSize: 14 }}>G</Text>
    </View>
  );
}

export function GoogleButton({ label, onPress, disabled }: { label: string; onPress: () => void; disabled?: boolean }) {
  return (
    <Pressable accessibilityRole="button" accessibilityLabel={label} disabled={disabled} onPress={onPress} style={{ minHeight: 50, flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 10, borderWidth: 2, borderColor: C.line, borderRadius: 14, backgroundColor: C.surface, opacity: disabled ? 0.5 : 1, paddingHorizontal: 14 }}>
      <GoogleMark />
      <Text style={{ fontWeight: '800', color: C.ink, fontSize: 16 }}>{label}</Text>
    </Pressable>
  );
}

/** Accueil : rappel discret tant que l'adresse du compte n'a pas été vérifiée (et que le serveur sait envoyer des e-mails). */
export function VerifyEmailBanner({ me }: { me: MeDto }) {
  const providers = useProviders();
  const router = useRouter();
  if (me.emailVerified || !providers?.email) return null;
  return (
    <View testID="verify-banner" style={{ borderWidth: 2, borderColor: C.gold, borderRadius: 18, backgroundColor: C.surface, padding: 14, gap: 10 }}>
      <Text style={{ color: C.ink }}><Text style={{ fontWeight: '800' }}>{T('Ton adresse e-mail n’est pas encore vérifiée.')}</Text> {T('Vérifie-la pour pouvoir récupérer ton compte en cas d’oubli du mot de passe.')}</Text>
      <Button tone="gold" label={T('Vérifier mon adresse')} onPress={() => router.push('/profile')} />
    </View>
  );
}

/** Profil : adresse e-mail (vérification par code, changement) et compte Google relié. */
export function SecurityCard({ me }: { me: MeDto }) {
  const qc = useQueryClient();
  const providers = useProviders();
  const googleEnabled = useGoogleEnabled();
  const mailOff = providers?.email === false;
  const [code, setCode] = useState('');
  /** Adresse à laquelle un code vient d'être envoyé (null : aucun envoi pendant cette visite). */
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [changing, setChanging] = useState(false);
  const [newEmail, setNewEmail] = useState('');
  const [password, setPassword] = useState('');
  const [notice, setNotice] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function run(action: () => Promise<void>) {
    setBusy(true);
    setError(null);
    setNotice(null);
    try {
      await action();
    } catch (e) {
      setError(e instanceof Error ? e.message : T('Erreur'));
    } finally {
      setBusy(false);
    }
  }

  const sendCode = () =>
    run(async () => {
      const r = await post<{ email: string }>('/auth/email/send-code');
      setSentTo(r.email);
      setNotice(T('Code envoyé à {0}.', [r.email]));
    });

  const verify = () =>
    run(async () => {
      const r = await post<{ email: string; changed: boolean }>('/auth/email/verify', { code: code.trim() });
      await qc.invalidateQueries({ queryKey: ['me'] });
      setCode('');
      setSentTo(null);
      setChanging(false);
      setNewEmail('');
      setPassword('');
      setNotice(r.changed ? T('Ton adresse est maintenant {0}, et elle est vérifiée.', [r.email]) : T('Adresse vérifiée, merci !'));
    });

  const changeEmail = () =>
    run(async () => {
      const r = await post<{ email: string }>('/auth/email/change', { email: newEmail.trim(), ...(me.hasPassword ? { password } : {}) });
      setSentTo(r.email);
      setNotice(T('Code envoyé à {0}. L’adresse ne changera qu’une fois le code saisi.', [r.email]));
    });

  const linkGoogle = () =>
    run(async () => {
      const { ticket } = await post<{ ticket: string }>('/auth/google/link-ticket');
      const out = googleOutcome((await passThroughGoogle(ticket)).outcome);
      await qc.invalidateQueries({ queryKey: ['me'] });
      if (out?.ok) setNotice(out.text);
      else if (out) setError(out.text);
    });

  const unlinkGoogle = () =>
    run(async () => {
      await del('/auth/google');
      await qc.invalidateQueries({ queryKey: ['me'] });
      setNotice(T('Compte Google détaché.'));
    });

  // Un code est parti à l'inscription : tant que l'adresse n'est pas vérifiée, on propose directement de le saisir.
  const awaitingCode = !mailOff && (sentTo !== null || !me.emailVerified);
  const field = { borderWidth: 2, borderColor: C.line, borderRadius: 14, padding: 12, fontSize: 16, backgroundColor: C.surface, color: C.ink } as const;

  return (
    <Card testID="security" style={{ gap: 14 }}>
      <H2>{T('Connexion et sécurité')}</H2>
      <View style={{ flexDirection: 'row', alignItems: 'center', gap: 10 }}>
        <View style={{ flex: 1 }}>
          <Text style={{ fontWeight: '800', color: C.ink }}>{T('Adresse e-mail')}</Text>
          <Text style={{ color: C.ink }}>{me.email}</Text>
        </View>
        <Text testID="email-status" style={{ fontWeight: '800', color: C.ink, backgroundColor: me.emailVerified ? C.okBg : C.koBg, paddingHorizontal: 10, paddingVertical: 4, borderRadius: 999, overflow: 'hidden', fontSize: 13 }}>{me.emailVerified ? T('Vérifiée') : T('Non vérifiée')}</Text>
      </View>

      {mailOff && !me.emailVerified && <P soft>{T('L’envoi d’e-mails n’est pas encore activé sur ce site : la vérification par code sera proposée dès qu’il le sera.')}</P>}

      {awaitingCode && (
        <View style={{ gap: 10 }}>
          <P soft>{sentTo ? T('Saisis le code à 6 chiffres reçu à {0}. Il est valable 15 minutes.', [sentTo]) : T('Saisis le code à 6 chiffres reçu par e-mail à l’inscription, ou demande-en un nouveau.')}</P>
          <TextInput value={code} onChangeText={(v) => setCode(v.replace(/\D/g, '').slice(0, 6))} placeholder="000000" accessibilityLabel={T('Code de vérification')} keyboardType="number-pad" autoComplete="one-time-code" textContentType="oneTimeCode" maxLength={6} style={[field, { fontSize: 22, letterSpacing: 6, textAlign: 'center' }]} />
          <Button label={T('Valider le code')} disabled={busy || code.length !== 6} onPress={verify} />
          {!me.emailVerified && (!sentTo || sentTo === me.email) && <Button tone="quiet" label={T('Renvoyer un code')} disabled={busy} onPress={sendCode} />}
        </View>
      )}

      {mailOff ? null : changing ? (
        <View style={{ gap: 10, borderTopWidth: 1, borderTopColor: C.line, paddingTop: 12 }}>
          <TextInput value={newEmail} onChangeText={setNewEmail} placeholder={T('Nouvelle adresse e-mail')} accessibilityLabel={T('Nouvelle adresse e-mail')} autoCapitalize="none" keyboardType="email-address" autoComplete="email" maxLength={254} style={field} />
          {me.hasPassword && <TextInput value={password} onChangeText={setPassword} placeholder={T('Ton mot de passe actuel')} accessibilityLabel={T('Ton mot de passe actuel')} secureTextEntry style={field} />}
          <Button label={T('Recevoir un code à cette adresse')} disabled={busy || !newEmail.includes('@') || (me.hasPassword && !password)} onPress={changeEmail} />
          <Button tone="quiet" label={T('Annuler')} onPress={() => setChanging(false)} />
        </View>
      ) : (
        <Button tone="quiet" label={T('Changer d’adresse e-mail')} onPress={() => { setChanging(true); setNotice(null); setError(null); }} />
      )}

      {(googleEnabled || me.googleLinked) && (
        <View style={{ gap: 8, borderTopWidth: 1, borderTopColor: C.line, paddingTop: 12 }}>
          <Text style={{ fontWeight: '800', color: C.ink }}>{T('Compte Google')}</Text>
          <P soft>{me.googleLinked ? T('Relié : tu peux te connecter avec Google, sans mot de passe.') : T('Relie ton compte Google pour te connecter en un clic, sans saisir de mot de passe.')}</P>
          {me.googleLinked && !me.hasPassword && <P soft style={{ fontSize: 13 }}>{T('Ce compte n’a pas de mot de passe. Pour en créer un, utilise « Mot de passe oublié » sur le site web de Koto Quest.')}</P>}
          {me.googleLinked
            ? me.hasPassword && <Button tone="quiet" label={T('Détacher Google')} disabled={busy} onPress={unlinkGoogle} />
            : googleEnabled && <GoogleButton label={T('Relier mon compte Google')} disabled={busy} onPress={linkGoogle} />}
        </View>
      )}

      {notice && <Text accessibilityLiveRegion="polite" style={{ color: C.ink, backgroundColor: C.okBg, padding: 10, borderRadius: 12, fontWeight: '700', overflow: 'hidden' }}>{notice}</Text>}
      {error && <Text accessibilityRole="alert" style={{ color: C.ink, backgroundColor: C.koBg, padding: 10, borderRadius: 12, fontWeight: '700', overflow: 'hidden' }}>{error}</Text>}
    </Card>
  );
}
