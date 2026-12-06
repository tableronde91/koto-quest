import { useState } from 'react';
import { KeyboardAvoidingView, Platform, Pressable, Text, TextInput, View } from 'react-native';
import { useAuth } from '../src/auth';
import { post } from '../src/api';
import { API_URL, DEV_SERVER } from '../src/config';
import { LegalLinks } from '../src/legal';
import { C } from '../src/theme';
import { Button, Card, H1, P, Screen } from '../src/ui';
import { LanguageSwitch } from '../src/LanguageSwitch';
import { T } from '../src/i18n';
import { GoogleButton, useGoogleEnabled } from '../src/security';

export default function Welcome() {
  const { login, register, loginWithGoogle } = useAuth();
  const googleEnabled = useGoogleEnabled();
  const [mode, setMode] = useState<'register' | 'login' | 'forgot'>('login');
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [sent, setSent] = useState<string | null>(null);

  async function submit() {
    setBusy(true);
    setError(null);
    try {
      if (mode === 'register') await register(name.trim(), email.trim(), password);
      else await login(email.trim(), password);
    } catch (e) {
      setError(e instanceof Error ? e.message : T('Erreur'));
    } finally {
      setBusy(false);
    }
  }

  // Le lien reçu par e-mail ouvre la page du site où l'on choisit un nouveau mot de passe.
  async function forgot() {
    setBusy(true);
    setError(null);
    try {
      setSent((await post<{ message: string }>('/auth/forgot-password', { email: email.trim() })).message);
    } catch (e) {
      setError(e instanceof Error ? e.message : T('Erreur'));
    } finally {
      setBusy(false);
    }
  }

  async function google() {
    setBusy(true);
    setError(null);
    try {
      await loginWithGoogle();
    } catch (e) {
      setError(e instanceof Error ? e.message : T('Erreur'));
    } finally {
      setBusy(false);
    }
  }

  const field = { borderWidth: 2, borderColor: C.line, borderRadius: 14, padding: 14, fontSize: 16, backgroundColor: C.surface, color: C.ink } as const;
  return (
    <KeyboardAvoidingView style={{ flex: 1 }} behavior={Platform.OS === 'ios' ? 'padding' : undefined}>
      <Screen>
        <View style={{ alignItems: 'center', gap: 6, marginTop: 24 }}>
          <Text style={{ fontSize: 88, fontWeight: '900', color: C.ink }}>言<Text style={{ color: C.ko }}>。</Text></Text>
          <H1>Koto Quest</H1>
          <P soft style={{ textAlign: 'center' }}>{T('Un mot le matin, un défi l’après-midi. Japonais, coréen, anglais, chinois, espagnol ou allemand, au rythme de ta mémoire.')}</P>
          <LanguageSwitch />
        </View>
        {mode === 'forgot' ? (
          <Card testID="forgot" style={{ gap: 12 }}>
            <Text accessibilityRole="header" style={{ fontSize: 20, fontWeight: '800', color: C.ink }}>{T('Mot de passe oublié')}</Text>
            {sent ? (
              <Text accessibilityLiveRegion="polite" style={{ color: C.ink, backgroundColor: C.okBg, padding: 12, borderRadius: 12, overflow: 'hidden' }}>{sent}</Text>
            ) : (
              <>
                <P soft>{T('Indique l’adresse e-mail de ton compte : tu recevras un lien pour choisir un nouveau mot de passe.')}</P>
                <TextInput placeholder={T('Adresse e-mail du compte')} accessibilityLabel={T('Adresse e-mail du compte')} autoCapitalize="none" keyboardType="email-address" autoComplete="email" value={email} onChangeText={setEmail} style={field} />
                {error && <Text accessibilityRole="alert" style={{ color: C.ko, fontWeight: '700' }}>{error}</Text>}
                <Button label={busy ? '…' : T('Recevoir un lien')} disabled={busy || !email.includes('@')} onPress={forgot} />
              </>
            )}
            <Button tone="quiet" label={T('Retour à la connexion')} onPress={() => { setMode('login'); setSent(null); setError(null); }} />
          </Card>
        ) : (
        <Card style={{ gap: 12 }}>
          <View style={{ flexDirection: 'row', backgroundColor: C.surface2, borderRadius: 12, padding: 4 }}>
            {(['login', 'register'] as const).map((m) => (
              <Pressable key={m} accessibilityRole="tab" accessibilityState={{ selected: mode === m }} onPress={() => setMode(m)} style={{ flex: 1, padding: 10, borderRadius: 10, backgroundColor: mode === m ? C.surface : 'transparent', alignItems: 'center' }}>
                <Text style={{ fontWeight: '800', color: mode === m ? C.ink : C.inkSoft }}>{m === 'login' ? T('Se connecter') : T('Créer un compte')}</Text>
              </Pressable>
            ))}
          </View>
          {mode === 'register' && <TextInput placeholder={T('Pseudo')} accessibilityLabel={T('Pseudo')} value={name} onChangeText={setName} style={field} />}
          <TextInput placeholder={T('Adresse e-mail')} accessibilityLabel={T('Adresse e-mail')} autoCapitalize="none" keyboardType="email-address" autoComplete="email" value={email} onChangeText={setEmail} style={field} />
          <TextInput placeholder={T('Mot de passe (8 caractères minimum)')} accessibilityLabel={T('Mot de passe')} secureTextEntry value={password} onChangeText={setPassword} style={field} />
          {error && <Text style={{ color: C.ko, fontWeight: '700' }}>{error}</Text>}
          <Button label={busy ? '…' : mode === 'login' ? T('Se connecter') : T('Créer mon compte')} disabled={busy || !email || password.length < 8 || (mode === 'register' && !name.trim())} onPress={submit} />
          {googleEnabled && (
            <>
              <P soft style={{ textAlign: 'center', fontSize: 13 }}>{T('ou')}</P>
              <GoogleButton label={T('Continuer avec Google')} disabled={busy} onPress={google} />
            </>
          )}
          {mode === 'login' && (
            <Pressable accessibilityRole="button" onPress={() => { setMode('forgot'); setError(null); }} hitSlop={8} style={{ minHeight: 36, justifyContent: 'center' }}>
              <Text style={{ textAlign: 'center', color: C.inkSoft, textDecorationLine: 'underline' }}>{T('Mot de passe oublié ?')}</Text>
            </Pressable>
          )}
        </Card>
        )}
        <LegalLinks />
        {DEV_SERVER && <P soft style={{ textAlign: 'center', fontSize: 12 }}>{T('Serveur : {0}', [API_URL])}</P>}
      </Screen>
    </KeyboardAvoidingView>
  );
}
