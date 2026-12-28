import { jlptReadingQuestion, jlptWritingQuestion } from './jlpt';
import { Rng, pick, shuffle } from './random';
import { isVerbatim, plainText, verbatim } from './verbatim';

export type ItemKind = 'kana' | 'vocabulary' | 'kanji' | 'grammar';

/** Représentation minimale d'une notion, indépendante de la base de données. */
export interface EngineItem {
  id: string;
  /** Slug du contenu (fr-bonjour), qui dit la langue. Absent quand `id` est déjà le slug (version hors ligne). */
  slug?: string;
  kind: ItemKind;
  /** Forme japonaise affichée (猫, あ, 水, 〜は〜です). */
  front: string;
  /** Lecture en kana (ねこ). Pour un kana : le kana lui-même. */
  reading?: string | null;
  /** Romanisation Hepburn (neko, a). */
  romaji?: string | null;
  /** Sens en français. Pour un kana : sa romanisation. */
  meaning: string;
}

export type QuestionType =
  | 'meaning_choice'
  | 'reverse_choice'
  | 'reading_choice'
  | 'listening_choice'
  | 'true_false'
  | 'matching'
  | 'particle_choice'
  | 'fill_blank'
  | 'sentence_order'
  | 'dialogue_choice'
  /** Format JLPT : lecture d'un mot en kanji (漢字読み) */
  | 'jlpt_reading'
  /** Format JLPT : écriture en kanji d'un mot en hiragana (表記) */
  | 'jlpt_writing';

export interface Question {
  type: QuestionType;
  itemId?: string;
  /** Consigne en français. */
  prompt: string;
  /** Contenu principal à afficher (texte japonais ou phrase). */
  display?: {
    jp?: string;
    reading?: string;
    text?: string;
    lines?: { speaker: string; jp: string; reading?: string }[];
    /** Examen : texte à lire (lecture) */
    passage?: string;
    /** Examen : les réponses s'écoutent au lieu de se lire */
    audioChoices?: boolean;
    /** Examen : illustration de la question (partie 1 du TOEIC, identifiant de TOEIC_SCENES) */
    image?: string;
    /** Examen : intitulé de l'épreuve (ex. « もんだい１　漢字読み ») */
    part?: string;
    /** Examen : nombre maximal d'écoutes du document */
    maxPlays?: number;
  };
  /** Texte japonais prononçable avant de répondre (ne doit jamais révéler la réponse). */
  audio?: string;
  /**
   * Phrase complète à prononcer après une bonne réponse. « ＿ » y est remplacé par la
   * réponse donnée (voir fillBlank) : la réponse elle-même n'est donc pas exposée.
   */
  answerAudio?: string;
  choices?: string[];
  tokens?: string[];
  pairs?: { left: string[]; right: string[] };
  /** Bonne réponse : jamais envoyée au client avant correction. */
  answer: string | string[];
  explanation: string;
  /** Vrai si le hasard aide beaucoup (vrai/faux) : on ne donne alors jamais « Facile ». */
  guessable: boolean;
}

export type PublicQuestion = Omit<Question, 'answer' | 'explanation'>;

export function toPublic(q: Question): PublicQuestion {
  const { answer: _a, explanation: _e, ...rest } = q;
  return rest;
}

export function normalizeAnswer(s: string): string {
  return s.normalize('NFKC').trim().toLowerCase().replace(/\s+/g, ' ');
}

export function checkAnswer(q: Pick<Question, 'answer' | 'type'>, given: unknown): boolean {
  if (Array.isArray(q.answer)) {
    if (!Array.isArray(given) || given.length !== q.answer.length) return false;
    return q.answer.every((a, i) => typeof given[i] === 'string' && normalizeAnswer(given[i]) === normalizeAnswer(a));
  }
  return typeof given === 'string' && normalizeAnswer(given) === normalizeAnswer(q.answer);
}

/** Types de questions générables automatiquement pour une notion. */
export function questionTypesFor(item: EngineItem): QuestionType[] {
  switch (item.kind) {
    case 'kana':
      // ㅇ en tête de syllabe ne se prononce pas : impossible de le reconnaître à l'oreille.
      // Une forme de lettre (ـعـ) se reconnaît à l'œil seulement : toutes ses formes se prononcent pareil.
      return silentInitial(item) || isLetterForm(item.front) ? ['meaning_choice', 'reverse_choice', 'true_false'] : ['meaning_choice', 'reverse_choice', 'listening_choice', 'true_false'];
    case 'vocabulary': {
      const types: QuestionType[] = ['meaning_choice', 'reverse_choice', 'listening_choice', 'true_false'];
      if (item.reading && item.reading !== item.front) types.push('reading_choice');
      return types;
    }
    case 'kanji':
      return ['meaning_choice', 'reverse_choice', 'reading_choice', 'true_false'];
    case 'grammar':
      return ['meaning_choice', 'reverse_choice'];
  }
}

/** Choisit un type adapté : reconnaissance d'abord, rappel actif et écoute ensuite. */
/**
 * Type d'exercice selon la familiarité avec la notion. Plus elle est connue, plus l'exercice ressemble à
 * l'examen : consignes en japonais, lecture et écriture des kanji avec les pièges du JLPT.
 */
export function chooseQuestionType(item: EngineItem, reps: number, rng: Rng): QuestionType {
  const types = questionTypesFor(item);
  if (reps < 1) return 'meaning_choice';
  // Formats JLPT (lecture et écriture des kanji) : seulement pour le japonais (lecture en kana, pas en pinyin).
  const withKanji = item.kind === 'vocabulary' && !!item.reading && /[一-龯々]/.test(item.front) && /[\u3040-\u30ff]/.test(item.reading);
  const jlpt: QuestionType[] = withKanji ? ['jlpt_reading', ...(item.reading !== item.front ? (['jlpt_writing'] as QuestionType[]) : [])] : [];
  if (reps < 2) return pick(types.filter((t) => t !== 'true_false'), rng);
  if (reps < 4) return pick([...types.filter((t) => t !== 'true_false'), ...jlpt], rng);
  // Notion bien installée : une fois sur deux au format exact de l'examen.
  if (jlpt.length && rng() < 0.5) return pick(jlpt, rng);
  return pick(types, rng);
}

const field = (item: EngineItem, key: 'meaning' | 'front' | 'reading') =>
  key === 'reading' ? (item.reading ?? item.front) : item[key];

/**
 * Choisit des distracteurs non ambigus : même type de notion, valeur différente
 * de la bonne réponse et sans doublon (ex. じ/ぢ se lisent tous deux « ji »).
 */
export function pickDistractors(
  item: EngineItem,
  pool: readonly EngineItem[],
  key: 'meaning' | 'front' | 'reading',
  count: number,
  rng: Rng,
  /** Question d'écoute : écarte aussi les notions qui se prononcent comme la bonne réponse (他 / 她, 来ます / 着ます, ㅐ / ㅔ). */
  byEar = false,
): string[] {
  const correct = normalizeAnswer(field(item, key));
  const sound = byEar ? soundKey(item) : null;
  const seen = new Set([correct]);
  // Pour les kana, les choix restent dans la même écriture (hiragana ou katakana) : sinon la réponse saute aux yeux.
  const script = item.kind === 'kana' ? kanaScript(item.front) : null;
  const sameKind = shuffle(pool.filter((p) => p.id !== item.id && p.kind === item.kind && (!script || kanaScript(p.front) === script)), rng);
  const others = shuffle(pool.filter((p) => p.id !== item.id && p.kind !== item.kind && p.kind !== 'grammar'), rng);
  const out: string[] = [];
  for (const cand of [...sameKind, ...(item.kind === 'grammar' ? [] : others)]) {
    if (out.length >= count) break;
    // Un mot de vocabulaire ne doit pas proposer un kana isolé (et inversement) si possible.
    if (cand.kind !== item.kind && sameKind.length >= count) continue;
    // Écarte aussi les notions partageant le même sens ou la même graphie (réponses ambiguës).
    if (normalizeAnswer(cand.meaning) === normalizeAnswer(item.meaning)) continue;
    if (normalizeAnswer(cand.front) === normalizeAnswer(item.front)) continue;
    if (sound && soundKey(cand) === sound) continue;
    const v = normalizeAnswer(field(cand, key));
    if (seen.has(v)) continue;
    seen.add(v);
    out.push(field(cand, key));
  }
  return out;
}

/** Caractères que la voix prononce comme un autre : を comme お, ぢ comme じ, づ comme ず ; ㅔ comme ㅐ, ㅖ comme ㅒ, ㅚ et ㅞ comme ㅙ. */
const SAME_SOUND: Record<string, string> = { を: 'お', ぢ: 'じ', づ: 'ず', ヲ: 'オ', ヂ: 'ジ', ヅ: 'ズ', ㅔ: 'ㅐ', ㅖ: 'ㅒ', ㅚ: 'ㅙ', ㅞ: 'ㅙ' };

/**
 * Ce qu'on entend quand la voix prononce une notion : deux notions de même clé sont indiscernables à l'oreille.
 * C'est la lecture (kana, ou pinyin en chinois : 他 et 她 se disent tā), sans les parenthèses de l'okurigana.
 */
export function soundKey(item: Pick<EngineItem, 'kind' | 'front' | 'reading'>): string {
  if (item.kind === 'kana') return [...item.front].map((c) => SAME_SOUND[c] ?? c).join('');
  const spoken = item.reading ?? item.front;
  return spoken.normalize('NFKC').toLowerCase().replace(/[\s()（）〜~]/g, '');
}

/**
 * Consonne coréenne muette en tête de syllabe (ㅇ) : la synthèse vocale la prononce avec ㅏ (아),
 * on n'entend donc que la voyelle. Pas de question d'écoute pour elle.
 */
export function silentInitial(item: Pick<EngineItem, 'kind' | 'front' | 'reading'>): boolean {
  if (item.kind !== 'kana' || kanaScript(item.front) !== 'consonant' || !item.reading) return false;
  const c = item.reading.codePointAt(0) ?? 0;
  return c >= 0xac00 && c <= 0xd7a3 && Math.floor((c - 0xac00) / 588) === 11;
}

/** Forme d'une lettre arabe selon sa place dans le mot (عـ, ـعـ, ـع), notée avec un trait de liaison. */
export const isLetterForm = (front: string) => /^(ـ[\u0621-\u063a\u0641-\u064a]ـ?|[\u0621-\u063a\u0641-\u064a]ـ)$/.test(front);

function kanaScript(s: string): 'hiragana' | 'katakana' | 'consonant' | 'vowel' | 'syllable' | 'letter' | 'form' | 'other' {
  const c = s.codePointAt(0) ?? 0;
  // Arabe : lettres seules (ب), syllabes vocalisées (بَ) et formes liées (ـبـ) ne se mélangent pas non plus.
  if (isArabic(s)) return isLetterForm(s) ? 'form' : [...s].length === 1 ? 'letter' : 'syllable';
  if (c >= 0x3040 && c <= 0x309f) return 'hiragana';
  if (c >= 0x30a0 && c <= 0x30ff) return 'katakana';
  // Hangeul : consonnes (ㄱ…ㅎ), voyelles (ㅏ…ㅣ) et syllabes (가…) ne se mélangent pas dans les choix.
  if (c >= 0x3131 && c <= 0x314e) return 'consonant';
  if (c >= 0x314f && c <= 0x3163) return 'vowel';
  if (c >= 0xac00 && c <= 0xd7af) return 'syllable';
  return 'other';
}

const kindLabel: Record<ItemKind, string> = {
  kana: 'ce caractère',
  vocabulary: 'ce mot',
  kanji: 'ce kanji',
  grammar: 'cette construction',
};

/**
 * Notion chinoise : des caractères chinois sans kana, lus en pinyin (lettres latines).
 * Une structure sans lecture (« 年 + 月 + 号 ») est chinoise aussi : en japonais, toute notion a sa lecture en kana.
 */
export function isChineseItem(item: Pick<EngineItem, 'front' | 'reading'>): boolean {
  return /[\u3400-\u9fff]/.test(item.front) && !/[\u3040-\u30ff]/.test(item.front) && (!item.reading || /[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]/.test(item.reading));
}

const labelOf = (item: EngineItem) => (item.kind === 'kanji' && isChineseItem(item) ? 'ce caractère' : kindLabel[item.kind]);

function describe(item: EngineItem): string {
  // Lecture d'un kanji seul : « なが(い) » s'écrit ici « なが・い », pour ne pas emboîter les parenthèses.
  const reading = item.reading && item.reading !== item.front ? ` (${item.reading.replace(/[(（](.+?)[)）]/g, '・$1')})` : '';
  if (isLetterForm(item.front)) return `${item.front} est la forme de « ${item.meaning} ».`;
  if (item.kind === 'kana') return `${item.front} se lit « ${item.meaning} ».`;
  return `${item.front}${reading} signifie « ${item.meaning} ».`;
}

/**
 * Génère une question à choix pour une notion. Renvoie `null` s'il n'y a pas
 * assez de distracteurs pour une question non ambiguë.
 */
export function generateQuestion(
  item: EngineItem,
  pool: readonly EngineItem[],
  type: QuestionType,
  rng: Rng,
  /** Phrase d'exemple contenant le mot (format JLPT) */
  example?: string,
): Question | null {
  // Les formats JLPT (lecture et écriture en kana) n'existent pas en chinois : on demande le pinyin.
  if ((type === 'jlpt_reading' || type === 'jlpt_writing') && isChineseItem(item)) type = 'reading_choice';
  if (type === 'jlpt_reading') return jlptReadingQuestion(item, pool, rng, example);
  if (type === 'jlpt_writing') return jlptWritingQuestion(item, pool, rng, example);
  // Français : les mots montrés dans les choix, la consigne et l'explication gardent leur repère « à ne pas traduire ».
  const spokenFront = item.front;
  if (isFrenchItem(item)) {
    item = { ...item, front: verbatim(item.front) };
    pool = pool.map((p) => ({ ...p, front: verbatim(p.front) }));
  }
  const base = { itemId: item.id, explanation: describe(item), guessable: false };
  // La voix lit la lecture sans les parenthèses de l'okurigana (なが(い) → ながい).
  // En arabe, elle lit l'écriture arabe (jamais la translittération) et, pour une lettre, son nom.
  const audio = item.kind === 'grammar' ? undefined : isChineseItem(item) || (isArabicItem(item) && item.kind !== 'kana') ? item.front : (item.reading ?? spokenFront).replace(/[()（）]/g, '');
  const choiceQuestion = (key: 'meaning' | 'front' | 'reading', prompt: string, display: Question['display'], extra: Partial<Question> = {}): Question | null => {
    const distractors = pickDistractors(item, pool, key, 3, rng, type === 'listening_choice');
    if (distractors.length < 2) return null;
    const answer = field(item, key);
    return { ...base, type, prompt, display, choices: shuffle([answer, ...distractors], rng), answer, ...extra };
  };

  if (item.kind === 'kana' && isLetterForm(item.front)) {
    if (type === 'meaning_choice') return choiceQuestion('meaning', 'Quelle lettre est-ce, et où se trouve-t-elle dans le mot ?', { jp: item.front });
    if (type === 'reverse_choice') return choiceQuestion('front', `Quelle est la forme de « ${item.meaning} » ?`, { text: item.meaning });
    if (type !== 'true_false') return null;
  }
  switch (type) {
    case 'meaning_choice':
      return choiceQuestion(
        'meaning',
        item.kind === 'kana' ? 'Comment se lit ce caractère ?' : `Que signifie ${labelOf(item)} ?`,
        { jp: spokenFront, reading: item.kind === 'kana' ? undefined : (item.reading ?? undefined) },
        { audio },
      );
    case 'reverse_choice':
      return choiceQuestion(
        'front',
        item.kind === 'kana' ? `Quel caractère se lit « ${item.meaning} » ?` : isKorean(item.front) ? `Comment dit-on « ${item.meaning} » en coréen ?` : isChineseItem(item) ? `Comment dit-on « ${item.meaning} » en chinois ?` : isSpanishItem(item) ? `Comment dit-on « ${item.meaning} » en espagnol ?` : isGermanItem(item) ? `Comment dit-on « ${item.meaning} » en allemand ?` : isArabicItem(item) ? `Comment dit-on « ${item.meaning} » en arabe ?` : isFrenchItem(item) ? `Comment dit-on « ${item.meaning} » en français ?` : isEnglish(item.front) ? `Comment dit-on « ${item.meaning} » en anglais ?` : `Comment dit-on « ${item.meaning} » en japonais ?`,
        { text: item.meaning },
      );
    case 'reading_choice':
      // Un kana ou une lettre du hangeul n'a pas d'autre « lecture » que son son (la syllabe lue par la voix n'en est pas une).
      if (item.kind === 'kana') return null;
      return choiceQuestion('reading', isChineseItem(item) ? `Quel est le pinyin de ${labelOf(item)} ?` : isArabicItem(item) ? 'Quelle est la translittération de ce mot ?' : `Quelle est la lecture de ${labelOf(item)} ?`, { jp: item.front }, { audio });
    case 'listening_choice':
      if (item.kind === 'kana') {
        if (silentInitial(item)) return null;
        // Consonne du hangeul : la voix la prononce avec ㅏ (ㄱ → 가), on reconnaît donc le début de la syllabe.
        const prompt = kanaScript(item.front) === 'consonant' ? 'Écoute la syllabe : par quelle consonne commence-t-elle ?' : kanaScript(item.front) === 'letter' ? 'Écoute le nom de la lettre : laquelle est-ce ?' : 'Écoute : quel caractère entends-tu ?';
        return choiceQuestion('front', prompt, {}, { audio });
      }
      return choiceQuestion('meaning', 'Écoute : que signifie le mot prononcé ?', {}, { audio });
    case 'true_false': {
      const [distractor] = pickDistractors(item, pool, 'meaning', 1, rng);
      const truthful = !distractor || rng() < 0.5;
      const shown = truthful ? item.meaning : distractor;
      const statement = isLetterForm(item.front) ? `${item.front} est la forme de « ${shown} »` : item.kind === 'kana' ? `${item.front} se lit « ${shown} »` : `${item.front} signifie « ${shown} »`;
      return {
        ...base,
        type,
        guessable: true,
        prompt: 'Vrai ou faux ?',
        display: { text: statement, jp: spokenFront },
        audio,
        choices: ['Vrai', 'Faux'],
        answer: truthful ? 'Vrai' : 'Faux',
      };
    }
    default:
      return null;
  }
}

/**
 * Réserve de distracteurs centrée sur le monde en cours : on propose d'abord des notions
 * déjà rencontrées dans ce monde (plus crédibles que des caractères jamais vus).
 * Pour chaque type de notion trop peu représenté (< 4), on complète avec la réserve du niveau.
 */
export function focusedPool(focus: readonly EngineItem[], full: readonly EngineItem[]): EngineItem[] {
  const out = [...focus];
  const ids = new Set(focus.map((i) => i.id));
  const kinds: ItemKind[] = ['kana', 'vocabulary', 'kanji', 'grammar'];
  for (const k of kinds) {
    if (focus.filter((i) => i.kind === k).length >= 4) continue;
    out.push(...full.filter((i) => i.kind === k && !ids.has(i.id)));
  }
  return out;
}

/** Association de mots : 3 à 5 notions à relier à leur sens. */
export function generateMatching(items: readonly EngineItem[], rng: Rng): Question | null {
  const unique = items.filter(
    (it, i) => items.findIndex((o) => normalizeAnswer(o.meaning) === normalizeAnswer(it.meaning)) === i,
  );
  if (unique.length < 3) return null;
  const chosen = shuffle(unique, rng).slice(0, 5);
  return {
    type: 'matching',
    prompt: chosen.some((i) => isKorean(i.front)) ? 'Associe chaque élément coréen à son sens.' : chosen.some(isChineseItem) ? 'Associe chaque élément chinois à son sens.' : chosen.some(isSpanishItem) ? 'Associe chaque mot espagnol à son sens.' : chosen.some(isGermanItem) ? 'Associe chaque mot allemand à son sens.' : chosen.some(isArabicItem) ? 'Associe chaque élément arabe à son sens.' : chosen.some(isFrenchItem) ? 'Associe chaque mot français à son sens.' : chosen.every((i) => isEnglish(i.front)) ? 'Associe chaque mot anglais à son sens.' : 'Associe chaque élément japonais à son sens.',
    pairs: { left: chosen.map((i) => (isFrenchItem(i) ? verbatim(i.front) : i.front)), right: shuffle(chosen.map((i) => i.meaning), rng) },
    answer: chosen.map((i) => i.meaning),
    explanation: chosen.map((i) => describe(isFrenchItem(i) ? { ...i, front: verbatim(i.front) } : i)).join(' '),
    guessable: false,
  };
}

/** Exercice rédigé dans le contenu pédagogique (grammaire, phrases, dialogues). */
export interface AuthoredExercise {
  type: 'particle_choice' | 'fill_blank' | 'sentence_order' | 'dialogue_choice' | 'true_false';
  prompt: string;
  sentence?: string;
  reading?: string;
  translation?: string;
  lines?: { speaker: string; jp: string; reading?: string }[];
  choices?: string[];
  tokens?: string[];
  answer: string | string[];
  explanation: string;
}

export function validateAuthoredExercise(ex: AuthoredExercise): string[] {
  const errors: string[] = [];
  if (ex.type === 'sentence_order') {
    if (!Array.isArray(ex.answer) || ex.answer.length < 2) errors.push('sentence_order: answer doit être une liste de 2 segments ou plus');
  } else {
    if (typeof ex.answer !== 'string') errors.push(`${ex.type}: answer doit être une chaîne`);
    if (!ex.choices || ex.choices.length < 2) errors.push(`${ex.type}: au moins 2 choix`);
    else {
      const norm = ex.choices.map(normalizeAnswer);
      if (new Set(norm).size !== norm.length) errors.push(`${ex.type}: choix en double`);
      if (typeof ex.answer === 'string' && norm.filter((c) => c === normalizeAnswer(ex.answer as string)).length !== 1)
        errors.push(`${ex.type}: la réponse doit figurer exactement une fois parmi les choix`);
    }
  }
  if (!ex.explanation?.trim()) errors.push(`${ex.type}: explication manquante`);
  return errors;
}

/** Texte coréen (hangeul) : sert à adapter les consignes et la mise en forme. */
export function isKorean(s: string | null | undefined): boolean {
  return !!s && /[\u1100-\u11ff\u3130-\u318f\uac00-\ud7af]/.test(s);
}

/** Texte en kana ou en kanji (japonais). */
const hasJapaneseScript = (s: string) => /[\u3040-\u30ff\u3400-\u9fff]/.test(s) && !isKorean(s);

/** Notion espagnole (slugs es-…, gram-es-…, esx-…) : l'alphabet latin ne suffit pas à la distinguer de l'anglais. */
export function isSpanishItem(item: Pick<EngineItem, 'id' | 'slug'>): boolean {
  return /^(es-|gram-es-|esx-)/.test(item.slug ?? item.id);
}

/** Notion allemande (slugs de-…, gram-de-…, dex-…). */
export function isGermanItem(item: Pick<EngineItem, 'id' | 'slug'>): boolean {
  return /^(de-|gram-de-|dex-)/.test(item.slug ?? item.id);
}

/** Notion française (slugs fr-…, gram-fr-…, frx-…). */
export function isFrenchItem(item: Pick<EngineItem, 'id' | 'slug'>): boolean {
  return /^(fr-|gram-fr-|frx-)/.test(item.slug ?? item.id);
}

/** Texte en lettres arabes. */
export function isArabic(s: string | null | undefined): boolean {
  return !!s && /[\u0600-\u06ff]/.test(s);
}

/** Notion arabe : l'écriture suffit à la reconnaître. */
export function isArabicItem(item: Pick<EngineItem, 'front'>): boolean {
  return isArabic(item.front);
}

/** Texte anglais : des lettres latines, sans kana, kanji ni hangeul. */
export function isEnglish(s: string | null | undefined): boolean {
  return !!s && /[A-Za-z]/.test(s) && !isKorean(s) && !isArabic(s) && !hasJapaneseScript(s);
}

/** Recolle les segments d'une phrase : sans espace en japonais, avec des espaces en coréen (띄어쓰기), en arabe et en anglais. */
export function joinTokens(tokens: readonly string[]): string {
  return tokens.some(hasJapaneseScript) && !tokens.some(isKorean) ? tokens.join('') : tokens.map((t) => t.trim()).join(' ');
}

/** Marque du trou dans une phrase à compléter. */
export const BLANK = '＿';
const BLANK_RE = /＿+|_+/g;

export const hasBlank = (s: string | null | undefined) => !!s && /＿|_/.test(s);

/** Remplace le trou par la réponse (une liste de segments est recollée). Sans trou, renvoie le texte tel quel. */
export function fillBlank(template: string, answer: string | string[]): string {
  const value = Array.isArray(answer) ? joinTokens(answer) : answer;
  return hasBlank(template) ? template.replace(BLANK_RE, value) : template;
}

/** Les réponses en romaji (« neko ») ne se prononcent pas : on lit alors la phrase seule. */
const isJapanese = (s: string) => /[\u3040-\u30ff\u4e00-\u9faf]/.test(s) || isKorean(s) || isArabic(s);

export function authoredToQuestion(ex: AuthoredExercise, rng: Rng, itemId?: string): Question {
  const display: Question['display'] = ex.lines
    ? { lines: ex.lines, text: ex.translation }
    : { jp: ex.sentence?.replace(BLANK_RE, BLANK), reading: ex.reading?.replace(BLANK_RE, BLANK), text: ex.translation };
  const spoken = ex.sentence ? (ex.reading && !/[a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]/.test(ex.reading) && !isArabic(ex.sentence) ? ex.reading : ex.sentence).replace(BLANK_RE, BLANK) : undefined;
  // En anglais, la réponse se prononce aussi (ce n'est jamais du romaji).
  const answerIsJp = typeof ex.answer === 'string' && (isJapanese(ex.answer) || (isEnglish(spoken) && isEnglish(ex.answer)));
  let answerAudio: string | undefined;
  if (ex.type === 'dialogue_choice') answerAudio = [...(ex.lines ?? []).map((l) => (isArabic(l.jp) ? l.jp : (l.reading ?? l.jp))), BLANK].join('　');
  else if (spoken && hasBlank(spoken)) answerAudio = answerIsJp ? spoken : spoken.replace(BLANK_RE, '');
  else if (spoken) answerAudio = spoken;

  // Français : la phrase lue après la réponse garde elle aussi son repère.
  if (answerAudio && [ex.answer].flat().some(isVerbatim)) answerAudio = verbatim(plainText(answerAudio));

  const base: Question = {
    type: ex.type,
    itemId,
    prompt: ex.prompt,
    display,
    answer: ex.answer,
    explanation: ex.explanation,
    guessable: ex.type === 'true_false',
    // Avant de répondre, on ne lit jamais une phrase à trou (le trou serait « sauté » et dénaturerait la phrase).
    audio: spoken && !hasBlank(spoken) && ex.type !== 'fill_blank' ? spoken : undefined,
    answerAudio,
  };
  if (ex.type === 'sentence_order') {
    const answer = ex.answer as string[];
    let tokens = shuffle(answer, rng);
    // Évite de proposer les segments déjà dans le bon ordre.
    for (let i = 0; i < 5 && tokens.join('|') === answer.join('|'); i++) tokens = shuffle(answer, rng);
    return { ...base, tokens, audio: undefined, answerAudio: BLANK };
  }
  return { ...base, choices: shuffle(ex.choices ?? [], rng) };
}

/**
 * Prépare la même question pour une nouvelle tentative (exercice raté repris en fin de séance) :
 * même contenu, mais choix, segments et colonnes remélangés pour ne pas répondre « de mémoire de position ».
 */
export function reshuffleForRetry(pub: PublicQuestion, answer: string | string[], rng: Rng): PublicQuestion {
  const differentOrder = <T>(items: T[], avoid: T[]) => {
    let out = shuffle(items, rng);
    for (let i = 0; i < 6 && items.length > 1 && out.join('|') === avoid.join('|'); i++) out = shuffle(items, rng);
    return out;
  };
  const next: PublicQuestion = { ...pub };
  if (pub.choices) next.choices = differentOrder(pub.choices, pub.choices);
  if (pub.tokens) next.tokens = differentOrder(pub.tokens, Array.isArray(answer) ? answer : pub.tokens);
  // La colonne de gauche garde son ordre : la réponse attendue (liste des sens) en dépend.
  if (pub.pairs) next.pairs = { left: pub.pairs.left, right: differentOrder(pub.pairs.right, pub.pairs.right) };
  return next;
}
