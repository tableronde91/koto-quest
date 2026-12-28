/**
 * Synthèse vocale via le navigateur (gratuite, sans fichier audio à licencier). Exception : l'arabe, que la plupart
 * des ordinateurs ne savent pas lire, utilise des enregistrements (voir `sayArabic`).
 *
 * Toute la lecture passe par `say()`, qui contourne les défauts connus des navigateurs :
 * - les voix se chargent en différé : au premier appel, la liste est vide et le navigateur lit le
 *   japonais avec une voix étrangère (souvent muette) → on attend la liste avant de parler ;
 * - les voix « en ligne » (Google 日本語…) mettent parfois plusieurs secondes à démarrer, ou ne
 *   démarrent pas → on préfère une voix japonaise installée sur l'appareil ;
 * - `cancel()` suivi immédiatement de `speak()` fait sauter ou retarder la phrase suivante (Chrome)
 *   → si une lecture était en cours, on laisse un court instant au moteur pour s'arrêter ;
 * - un moteur resté « en pause » ne lit plus rien → `resume()` avant chaque lecture ;
 * - Chrome peut libérer une phrase en cours de lecture (plus d'événement de fin) → on garde une
 *   référence sur les phrases jusqu'à la fin ;
 * - deux lectures demandées coup sur coup se chevauchaient → seule la dernière demande est jouée.
 */
import { arabicAudioId, arabicParts, hasArabic, scriptAccents, spokenArabic, textLanguage, type ArabicVoice } from '@koto/shared';
import { plainText } from '@koto/learning-engine';
import { arabicFile } from '../audio/files';

export const speechSupported = () => typeof window !== 'undefined' && 'speechSynthesis' in window;

export interface SpeechPart {
  text: string;
  rate?: number;
  pitch?: number;
  /** Variante régionale (ex. en-US) : écoutes TOEIC aux accents variés */
  locale?: string;
  /** Arabe : voix de femme pour les rôles féminins des dialogues */
  voice?: ArabicVoice;
  onStart?: () => void;
}

type VoiceLang = 'ja' | 'ko' | 'en' | 'zh' | 'es' | 'de' | 'ar' | 'fr';
const LOCALE: Record<VoiceLang, string> = { ja: 'ja-JP', ko: 'ko-KR', en: 'en-GB', zh: 'zh-CN', es: 'es-ES', de: 'de-DE', ar: 'ar-SA', fr: 'fr-FR' };
const voices = new Map<VoiceLang, SpeechSynthesisVoice | null>();
let voicesReady: Promise<void> | null = null;

/** Langue d'un texte : coréen (hangeul), japonais (kana), chinois (caractères seuls quand on étudie le chinois) ou anglais (alphabet latin). */
export const voiceLangOf = (text: string): VoiceLang => textLanguage(text);

/** Meilleure voix pour la langue : installée sur l'appareil d'abord (démarrage immédiat), puis en ligne. */
function chooseVoice(lang: VoiceLang): SpeechSynthesisVoice | null {
  const list = speechSynthesis.getVoices().filter((v) => v.lang.toLowerCase().replace('_', '-').startsWith(lang));
  if (!list.length) return null;
  // Chinois : mandarin de Chine continentale d'abord, jamais le cantonais (zh-HK) si une autre voix existe.
  const score = (v: SpeechSynthesisVoice) => (v.localService ? 4 : 0) + (v.lang.toLowerCase().replace('_', '-') === LOCALE[lang].toLowerCase() ? 2 : 0) + (v.default ? 1 : 0) - (/zh-hk|yue/.test(v.lang.toLowerCase().replace('_', '-')) ? 10 : 0);
  return [...list].sort((a, b) => score(b) - score(a))[0];
}

/** Voix d'une variante régionale (en-US, en-AU…) ; à défaut, américaine pour le Canada, puis toute voix de la langue. */
const localeVoices = new Map<string, SpeechSynthesisVoice | null>();
function pickLocaleVoice(locale: string, lang: VoiceLang): SpeechSynthesisVoice | null {
  if (!speechSupported()) return null;
  if (!localeVoices.get(locale)) {
    const norm = (v: SpeechSynthesisVoice) => v.lang.toLowerCase().replace('_', '-');
    const all = speechSynthesis.getVoices();
    const find = (l: string) => all.filter((v) => norm(v) === l.toLowerCase()).sort((a, b) => Number(b.localService) - Number(a.localService))[0];
    localeVoices.set(locale, find(locale) ?? (locale === 'en-CA' ? find('en-US') : undefined) ?? null);
  }
  return localeVoices.get(locale) ?? pickVoice(lang);
}

function pickVoice(lang: VoiceLang = 'ja') {
  if (!speechSupported()) return null;
  if (!voices.has(lang) || !voices.get(lang)) voices.set(lang, chooseVoice(lang));
  return voices.get(lang) ?? null;
}

/** Attend que la liste des voix soit disponible (au plus 1,5 s : certains navigateurs n'envoient jamais l'événement). */
function loadVoices(): Promise<void> {
  if (!speechSupported()) return Promise.resolve();
  if (speechSynthesis.getVoices().length) return Promise.resolve();
  voicesReady ??= new Promise<void>((resolve) => {
    const done = () => {
      speechSynthesis.removeEventListener?.('voiceschanged', done);
      voices.clear();
      resolve();
    };
    speechSynthesis.addEventListener?.('voiceschanged', done);
    window.setTimeout(done, 1500);
  });
  return voicesReady;
}

if (speechSupported()) {
  speechSynthesis.addEventListener?.('voiceschanged', () => {
    voices.clear();
    localeVoices.clear();
  });
  // Charge la liste des voix dès le démarrage, pour que la première lecture parte tout de suite.
  speechSynthesis.getVoices();
}

/**
 * Aucune voix pour cette langue sur l'appareil : le navigateur se tait, sans erreur. On prévient l'interface.
 * Liste vide = on ne sait pas (certains navigateurs mobiles parlent sans annoncer leurs voix) : pas d'alerte.
 */
const missingListeners = new Set<(lang: VoiceLang) => void>();
export function onMissingVoice(listener: (lang: VoiceLang) => void) {
  missingListeners.add(listener);
  return () => void missingListeners.delete(listener);
}

let request = 0;
const live = new Set<SpeechSynthesisUtterance>();

// ───────── Enregistrements arabes ─────────

// Un seul lecteur, réutilisé : Safari n'autorise la suite d'un dialogue que sur un lecteur déjà lancé par un clic.
let player: HTMLAudioElement | null = null;
let endCurrent: ((r: 'done') => void) | null = null;

function stopPlayer() {
  player?.pause();
  endCurrent?.('done');
}

/** Joue un enregistrement jusqu'au bout. « failed » : fichier illisible (hors connexion, par exemple). */
function playFile(url: string, rate: number): Promise<'done' | 'failed'> {
  player ??= new Audio();
  const p = player;
  return new Promise((resolve) => {
    const finish = (r: 'done' | 'failed') => {
      p.onended = p.onerror = null;
      endCurrent = null;
      resolve(r);
    };
    endCurrent = finish;
    p.onended = () => finish('done');
    p.onerror = () => finish('failed');
    p.src = url;
    // Les enregistrements correspondent au débit normal de la synthèse (0,9). Changer la source remet la vitesse par défaut.
    p.defaultPlaybackRate = p.playbackRate = rate / 0.9;
    // Refusé avant tout clic sur la page, ou interrompu par une autre lecture : ce n'est pas un fichier manquant.
    p.play().catch((e: unknown) => finish(e instanceof DOMException && (e.name === 'NotAllowedError' || e.name === 'AbortError') ? 'done' : 'failed'));
  });
}

/** Fichiers d'un texte arabe, réplique par réplique (null : pas d'enregistrement). */
const arabicSteps = (p: SpeechPart) =>
  arabicParts(p.text).map((text) => ({ text, url: arabicFile(arabicAudioId(text, p.voice)) ?? arabicFile(arabicAudioId(text)) }));

/** Phrase sans enregistrement : voix arabe du navigateur s'il en a une, sinon on prévient l'interface. */
function utterArabic(text: string, rate: number): Promise<void> {
  if (!speechSupported()) return Promise.resolve();
  return loadVoices().then(
    () =>
      new Promise((resolve) => {
        const v = pickVoice('ar');
        if (!v && speechSynthesis.getVoices().length) {
          missingListeners.forEach((f) => f('ar'));
          return resolve();
        }
        const u = new SpeechSynthesisUtterance(spokenArabic(text));
        u.lang = v?.lang ?? LOCALE.ar;
        try {
          if (v) u.voice = v;
        } catch {
          // voix refusée par le navigateur : la langue suffit
        }
        u.rate = rate;
        live.add(u);
        u.onend = u.onerror = () => {
          live.delete(u);
          resolve();
        };
        speechSynthesis.resume();
        speechSynthesis.speak(u);
      }),
  );
}

/** Lit des phrases arabes l'une après l'autre avec les enregistrements du site. */
async function sayArabic(list: SpeechPart[], my: number, onEnd?: () => void) {
  for (const [i, p] of list.entries()) {
    if (i) await new Promise((r) => window.setTimeout(r, 250));
    if (my !== request) return;
    p.onStart?.();
    const rate = p.rate ?? 0.9;
    for (const { text, url } of arabicSteps(p)) {
      const played = url ? await playFile(url, rate) : 'failed';
      if (my !== request) return;
      if (played === 'failed') await utterArabic(text, rate);
      if (my !== request) return;
    }
  }
  onEnd?.();
}

/** Lit une suite de phrases ; remplace toute lecture en cours. Renvoie false si le navigateur ne sait pas parler. */
export function say(parts: SpeechPart[], onEnd?: () => void): boolean {
  const list = parts.map((p) => ({ ...p, text: plainText(p.text) })).filter((p) => p.text.trim());
  if (!list.length) return false;
  const recorded = list.every((p) => hasArabic(p.text)) && list.some((p) => arabicSteps(p).some((s) => s.url));
  if (!recorded && !speechSupported()) return false;
  const my = ++request;
  stopPlayer();
  if (recorded) {
    if (speechSupported()) speechSynthesis.cancel();
    live.clear();
    void sayArabic(list, my, onEnd);
    return true;
  }
  const wasBusy = speechSynthesis.speaking || speechSynthesis.pending;
  speechSynthesis.cancel();
  live.clear();

  const go = () => {
    if (my !== request) return; // une lecture plus récente a été demandée entre-temps
    speechSynthesis.resume();
    if (speechSynthesis.getVoices().length) {
      for (const lang of new Set(list.map((p) => voiceLangOf(p.text)))) if (!pickVoice(lang)) missingListeners.forEach((f) => f(lang));
    }
    list.forEach((p, i) => {
      // Chaque phrase est lue par une voix de sa langue (japonais ou coréen).
      const lang = voiceLangOf(p.text);
      const v = p.locale && lang === 'en' ? pickLocaleVoice(p.locale, lang) : pickVoice(lang);
      const u = new SpeechSynthesisUtterance(lang === 'ar' ? spokenArabic(p.text) : p.text);
      u.lang = v?.lang ?? (p.locale && lang === 'en' ? p.locale : LOCALE[lang]);
      try {
        if (v) u.voice = v;
      } catch {
        // voix refusée par le navigateur : la langue suffit
      }
      u.rate = p.rate ?? 0.9;
      u.pitch = p.pitch ?? 1;
      u.volume = 1;
      live.add(u);
      if (p.onStart) u.onstart = () => my === request && p.onStart?.();
      const finish = () => {
        live.delete(u);
        if (i === list.length - 1 && my === request) onEnd?.();
      };
      u.onend = finish;
      u.onerror = finish;
      speechSynthesis.speak(u);
    });
  };

  const ready = speechSynthesis.getVoices().length > 0;
  if (ready && !wasBusy) go();
  else loadVoices().then(() => (wasBusy ? window.setTimeout(go, 120) : go()));
  return true;
}

export function speak(text: string, slow = false) {
  if (!text) return false;
  return say([{ text, rate: slow ? 0.55 : 0.9 }]);
}

/** Arrête toute lecture (et annule une lecture en attente de démarrage). */
export function stopSpeech() {
  request++;
  stopPlayer();
  if (!speechSupported()) return;
  live.clear();
  speechSynthesis.cancel();
}

export const hasJapaneseVoice = () => !!pickVoice('ja');
export const hasVoiceFor = (lang: VoiceLang) => !!pickVoice(lang);

/**
 * Document d'écoute d'examen : lignes « N|… » (narrateur), « M|… » (homme), « F|… » (femme).
 * Une seule voix japonaise est souvent disponible : on distingue les rôles par la hauteur de voix.
 * En anglais, comme au TOEIC, chaque rôle a son accent (américain, britannique, australien, canadien),
 * qui change d'un document à l'autre ; faute de voix pour un accent, la voix anglaise habituelle le remplace.
 */
export function speakScript(script: string, onEnd?: () => void) {
  if (!script) return false;
  const lines = script.split('\n').map((l) => (l[1] === '|' ? { who: l[0], text: l.slice(2) } : { who: 'N', text: l }));
  const accents = voiceLangOf(scriptText(script)) === 'en' ? scriptAccents(script) : null;
  return say(lines.map((l) => ({ text: l.text, rate: 0.9, pitch: l.who === 'M' ? 0.7 : l.who === 'F' ? 1.4 : 1, locale: accents?.[l.who], voice: l.who === 'F' ? 'f' : 'm' })), onEnd);
}

/** Texte lisible d'un document d'écoute (sans les marques de rôle). */
export const scriptText = (script: string) => script.split('\n').map((l) => (l[1] === '|' ? l.slice(2) : l)).join('\n');
