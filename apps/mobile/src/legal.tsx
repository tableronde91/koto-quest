import { Linking, Platform, Pressable, Text, View } from 'react-native';
import * as WebBrowser from 'expo-web-browser';
import { API_URL } from './config';
import { C } from './theme';
import { T } from './i18n';

/** Pages légales du site (le serveur de l'API sert aussi le site web), lisibles sans compte. */
const PAGES = [
  { path: '/confidentialite', label: () => T('Confidentialité') },
  { path: '/conditions', label: () => T('Conditions d’utilisation') },
  { path: '/mentions-legales', label: () => T('Mentions légales') },
] as const;

function open(path: string) {
  const url = `${API_URL}${path}`;
  if (Platform.OS === 'web') void Linking.openURL(url);
  else void WebBrowser.openBrowserAsync(url);
}

export function LegalLinks() {
  return (
    <View testID="legal-links" style={{ flexDirection: 'row', flexWrap: 'wrap', justifyContent: 'center', columnGap: 16, rowGap: 4 }}>
      {PAGES.map((p) => (
        <Pressable key={p.path} accessibilityRole="link" accessibilityLabel={p.label()} onPress={() => open(p.path)} hitSlop={8} style={{ minHeight: 32, justifyContent: 'center' }}>
          <Text style={{ color: C.inkSoft, textDecorationLine: 'underline', fontSize: 13 }}>{p.label()}</Text>
        </Pressable>
      ))}
    </View>
  );
}
