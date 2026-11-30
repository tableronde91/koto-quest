import { useEffect } from 'react';
import { useRouter } from 'expo-router';
import { Loading } from '../src/ui';

/**
 * Retour de Google (« kotoquest://auth?… »). La réponse est lue par l'écran qui a ouvert le navigateur
 * (src/security.tsx) ; sur Android le lien ouvre aussi cette route, qui ne fait donc que rendre la main
 * à l'écran d'où l'on vient, sans rien lire dans l'adresse.
 */
export default function AuthReturn() {
  const router = useRouter();
  useEffect(() => {
    if (router.canGoBack()) router.back();
    else router.replace('/');
  }, [router]);
  return <Loading />;
}
