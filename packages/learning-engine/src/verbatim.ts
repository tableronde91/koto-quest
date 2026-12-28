/**
 * Texte à ne jamais traduire. Le dictionnaire de l'interface a le français pour clé : sans repère, un mot à apprendre
 * en français (« la maison ») s'afficherait en anglais. On l'entoure d'un caractère invisible (U+2060) que le
 * traducteur reconnaît (packages/shared/src/i18n.ts) et que la voix ignore (plainText).
 */
const VERBATIM = '\u2060';
export const verbatim = (s: string): string => (s && !isVerbatim(s) ? VERBATIM + s + VERBATIM : s);
export const isVerbatim = (s: string): boolean => s.length > 2 && s.startsWith(VERBATIM) && s.indexOf(VERBATIM, 1) === s.length - 1;
/** Le même texte sans ses repères invisibles. */
export const plainText = (s: string): string => s.replace(/\u2060/g, '');
