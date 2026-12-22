import { useSyncExternalStore } from 'react';
import { hasArabic, stripHarakat } from '@koto/shared';

/**
 * Voyelles brèves de l'arabe (كِتَاب) : affichées pour apprendre, masquées pour lire comme dans un livre (كتاب).
 * Réglage gardé dans le navigateur, comme la romanisation des contes.
 */
const KEY = 'kq.ar.vowels';
const listeners = new Set<() => void>();
let shown = (() => {
  try {
    return localStorage.getItem(KEY) !== '0';
  } catch {
    return true;
  }
})();

export function setVowels(on: boolean) {
  shown = on;
  try {
    localStorage.setItem(KEY, on ? '1' : '0');
  } catch {
    /* stockage indisponible : le réglage vaut pour cette visite */
  }
  listeners.forEach((l) => l());
}

const subscribe = (l: () => void) => {
  listeners.add(l);
  return () => void listeners.delete(l);
};

/** Voyelles brèves affichées ? */
export const useVowels = () => useSyncExternalStore(subscribe, () => shown);

/** Nombre de signes visibles : les voyelles brèves se posent sur les lettres et ne prennent pas de place. */
export const visibleLength = (s: string) => [...stripHarakat(s)].length;

/**
 * Affichage d'un texte arabe selon le réglage. Une lettre, une syllabe ou un mot de deux lettres garde toujours ses
 * voyelles : c'est justement ce qu'on apprend à lire (بَ / بِ), et مِن ne se distinguerait plus de مَن.
 */
export const arabicText = (s: string, vowels: boolean) => (vowels || !hasArabic(s) || visibleLength(s) < 3 ? s : stripHarakat(s));

/** Fonction d'affichage à appliquer aux textes montrés (les réponses envoyées gardent leur forme d'origine). */
export function useArabicText() {
  const vowels = useVowels();
  return (s: string) => arabicText(s, vowels);
}

/** Même chose pour une liste de choix : si deux choix ne diffèrent que par leurs voyelles, elles restent toutes affichées. */
export function useArabicChoices(choices: readonly string[]) {
  const vowels = useVowels();
  const distinct = new Set(choices.map((c) => arabicText(c, false))).size === choices.length;
  return (s: string) => arabicText(s, vowels || !distinct);
}
