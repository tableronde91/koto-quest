import { useState } from 'react';
import { KeyboardAvoidingView, Platform, Pressable, Text, TextInput, View } from 'react-native';
import { useAuth } from '../src/auth';
import { API_URL } from '../src/config';
import { C } from '../src/theme';
import { Button, Card, H1, P, Screen } from '../src/ui';
import { LanguageSwitch } from '../src/LanguageSwitch';
import { T } from '../src/i18n';
import { GoogleButton, useGoogleEnabled } from '../src/security';

export default function Welcome() {
  const { login, register, loginWithGoogle } = useAuth();
  const googleEnabled = useGoogleEnabled();
  const [mode, setMode] = useState<'register' | 'login'>('login');
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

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
        </Card>
        <P soft style={{ textAlign: 'center', fontSize: 12 }}>{T('Serveur : {0}', [API_URL])}</P>
      </Screen>
    </KeyboardAvoidingView>
  );
}
