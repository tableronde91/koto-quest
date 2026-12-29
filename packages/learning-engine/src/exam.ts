import { AuthoredExercise, EngineItem, Question, QuestionType, authoredToQuestion, checkAnswer, generateQuestion } from './exercises';
import { Rng, shuffle } from './random';
import { verbatim } from './verbatim';

/**
 * Examen blanc (phase 3) — format inspiré des épreuves du JLPT, sans prétendre les reproduire :
 * c'est un entraînement non officiel.
 */
export type ExamSectionId = 'vocab' | 'grammar' | 'listening' | 'reading' | 'writing';

export interface ExamSectionDef {
  id: ExamSectionId;
  title: string;
  jpTitle: string;
  count: number;
}

export interface ExamDef {
  slug: string;
  level: string;
  title: string;
  durationMin: number;
  sections: ExamSectionDef[];
  /** Seuils indicatifs de Koto Quest (volontairement exigeants). */
  passPercent: number;
  sectionMinPercent: number;
  /** Banque de questions rédigées (format officiel) au lieu des notions du parcours */
  bank?: string;
  /** Notation : pourcentages (défaut), barème du JLPT (180 points) ou du TOPIK I (200 points) */
  scoring?: 'percent' | 'jlpt' | 'jlpt3' | 'topik' | 'topik2' | 'toeic' | 'hsk' | 'hsk3' | 'dele';
  /** TOPIK : niveau à obtenir pour réussir l'examen (1 par défaut) */
  passLevel?: 1 | 2 | 3 | 4 | 5 | 6;
}

/** Barème officiel N4/N5 : langue + lecture sur 120, écoute sur 60 ; réussite à 80/180 (N5) ou 90/180 (N4), avec 38 et 19 minimum. */
export const JLPT_SCALE = { language: 120, listening: 60, total: 180, passTotal: 80, passLanguage: 38, passListening: 19 } as const;

/**
 * Barème officiel N3 à N1 : connaissances de la langue (vocabulaire, grammaire), lecture et écoute,
 * chacune sur 60, soit 180 ; au moins 19 dans chaque partie.
 */
export const JLPT3_SCALE = { language: 60, reading: 60, listening: 60, total: 180, passLanguage: 19, passReading: 19, passListening: 19 } as const;

/** Total à atteindre au JLPT selon le niveau. */
export const JLPT_PASS_TOTAL: Record<string, number> = { N5: 80, N4: 90, N3: 95, N2: 90, N1: 100 };

/**
 * Barème du TOPIK I : écoute (듣기) sur 100 et lecture (읽기) sur 100. Pas de minimum par épreuve :
 * niveau 1 à partir de 80/200, niveau 2 à partir de 140/200.
 */
export const TOPIK_I_SCALE = { language: 100, listening: 100, total: 200, passTotal: 80, passLanguage: 0, passListening: 0, level2: 140 } as const;

/**
 * Barème du TOPIK II : écoute (듣기), écriture (쓰기) et lecture (읽기), chacune sur 100, soit 300 points.
 * Niveau 3 à partir de 120, 4 à 150, 5 à 190, 6 à 230.
 */
export const TOPIK_II_SCALE = { language: 100, listening: 100, writing: 100, total: 300, levels: [{ level: 3, min: 120 }, { level: 4, min: 150 }, { level: 5, min: 190 }, { level: 6, min: 230 }] } as const;

/**
 * Barème du TOEIC Listening & Reading : écoute et lecture notées chacune de 5 à 495, soit 10 à 990.
 * Le TOEIC n'a pas de seuil de réussite : Koto Quest vise le score correspondant au niveau du CECRL
 * (table de correspondance d'ETS), sans minimum par épreuve.
 */
export const TOEIC_SCALE = { listening: 495, reading: 495, total: 990, floor: 5 } as const;
export const TOEIC_PASS_TOTAL: Record<string, number> = { A1: 120, A2: 225, B1: 550, B2: 785, C1: 945 };

/**
 * Barème du HSK 2.0 : chaque épreuve (听力 écoute, 阅读 lecture, 书写 écriture à partir du HSK 3) est notée sur 100.
 * HSK 1 et 2 : 200 points, réussite à 120 ; HSK 3 à 6 : 300 points, réussite à 180. Pas de minimum par épreuve.
 */
export const HSK_SCALE = { listening: 100, reading: 100, writing: 100 } as const;
export const HSK_PASS_TOTAL = { hsk: 120, hsk3: 180 } as const;

/**
 * Barème du DELE A1-A2 (Instituto Cervantes) : quatre épreuves sur 25 points, réparties en deux groupes de 50 ;
 * il faut au moins 30 points dans chaque groupe. Groupe 1 : compréhension écrite (`language`) et expression écrite
 * (`writing`) ; groupe 2 : compréhension auditive et expression orale. L'oral ne pouvant pas être évalué ici,
 * le groupe 2 est noté sur l'écoute seule (`listening`, sur 50).
 */
export const DELE_SCALE = { language: 25, writing: 25, listening: 50, total: 100, passGroup: 30 } as const;

export interface ExamScale {
  system: 'jlpt' | 'topik' | 'toeic' | 'hsk' | 'dele';
  language: number;
  listening: number;
  total: number;
  passTotal: number;
  passLanguage: number;
  passListening: number;
  /** TOPIK : seuils des niveaux obtenus (1 puis 2) */
  levels?: { level: number; min: number }[];
  /** TOPIK : niveau à obtenir pour réussir cet examen */
  passLevel?: number;
  /** TOPIK II : écriture (쓰기) */
  writing?: number;
  /** JLPT N3 à N1 : lecture (読解), notée à part */
  reading?: number;
  passReading?: number;
}

/** Barème d'un examen noté sur points (JLPT ou TOPIK), ou null s'il est noté en pourcentage. */
export function examScale(def: ExamDef): ExamScale | null {
  if (def.scoring === 'jlpt') return { system: 'jlpt', ...JLPT_SCALE, passTotal: JLPT_PASS_TOTAL[def.level] ?? JLPT_SCALE.passTotal };
  if (def.scoring === 'jlpt3') return { system: 'jlpt', ...JLPT3_SCALE, passTotal: JLPT_PASS_TOTAL[def.level] ?? 95 };
  if (def.scoring === 'topik') {
    const { level2, ...rest } = TOPIK_I_SCALE;
    return { system: 'topik', ...rest, levels: [{ level: 1, min: TOPIK_I_SCALE.passTotal }, { level: 2, min: level2 }], passLevel: def.passLevel ?? 1 };
  }
  if (def.scoring === 'toeic')
    return { system: 'toeic', language: TOEIC_SCALE.reading, listening: TOEIC_SCALE.listening, total: TOEIC_SCALE.total, passTotal: TOEIC_PASS_TOTAL[def.level] ?? 550, passLanguage: 0, passListening: 0 };
  if (def.scoring === 'hsk')
    return { system: 'hsk', language: HSK_SCALE.reading, listening: HSK_SCALE.listening, total: 200, passTotal: HSK_PASS_TOTAL.hsk, passLanguage: 0, passListening: 0 };
  if (def.scoring === 'hsk3')
    return { system: 'hsk', language: HSK_SCALE.reading, listening: HSK_SCALE.listening, writing: HSK_SCALE.writing, total: 300, passTotal: HSK_PASS_TOTAL.hsk3, passLanguage: 0, passListening: 0 };
  if (def.scoring === 'dele')
    return { system: 'dele', language: DELE_SCALE.language, writing: DELE_SCALE.writing, listening: DELE_SCALE.listening, total: DELE_SCALE.total, passTotal: 2 * DELE_SCALE.passGroup, passLanguage: DELE_SCALE.passGroup, passListening: DELE_SCALE.passGroup };
  if (def.scoring === 'topik2') {
    const passLevel = def.passLevel ?? 3;
    return {
      system: 'topik', language: TOPIK_II_SCALE.language, listening: TOPIK_II_SCALE.listening, writing: TOPIK_II_SCALE.writing, total: TOPIK_II_SCALE.total,
      passTotal: TOPIK_II_SCALE.levels[0].min, passLanguage: 0, passListening: 0, levels: TOPIK_II_SCALE.levels.map((l) => ({ ...l })), passLevel,
    };
  }
  return null;
}

export interface BankQuestion {
  jp?: string;
  text?: string;
  passage?: string;
  /** Document sonore : lignes « N|… » (narrateur), « M|… » (homme), « F|… » (femme) */
  audio?: string;
  audioChoices?: boolean;
  /** Partie 1 du TOEIC : scène illustrée (identifiant de TOEIC_SCENES) ; les phrases sont lues, pas écrites. */
  image?: string;
  choices: string[];
  answer: string;
  explanation?: string;
}

export interface BankPart {
  id: string;
  section: ExamSectionId;
  jpTitle: string;
  title: string;
  prompt: string;
  count: number;
  listening?: boolean;
  /** Nombre d'écoutes permises de chaque document (2 par défaut ; une seule au CIMA) */
  plays?: number;
  questions: BankQuestion[];
}

export interface ExamBank {
  slug: string;
  level: string;
  notice?: string;
  parts: BankPart[];
}

/** Tirage d'une épreuve dans la banque : nombre de questions fixé par partie, choix mélangés. */
export function planBankExam(bank: ExamBank, rng: Rng): PlannedExamQuestion[] {
  return bank.parts.flatMap((part) =>
    shuffle(part.questions, rng)
      .slice(0, part.count)
      .map((bq) => {
        const choices = shuffle(bq.choices, rng);
        // Photo (partie 1 du TOEIC) : les quatre phrases sont lues dans l'ordre affiché, numérotées.
        const audio = bq.image ? choices.map((c, i) => `N|${i + 1}. ${c}`).join('\n') : bq.audio;
        return {
          section: part.section,
          question: {
            type: (part.listening ? 'listening_choice' : 'particle_choice') as QuestionType,
            prompt: part.prompt,
            display: { jp: bq.jp, text: bq.text, passage: bq.passage, audioChoices: bq.audioChoices || !!bq.image, image: bq.image, part: part.jpTitle, maxPlays: part.listening ? (part.plays ?? 2) : undefined },
            audio,
            choices,
            answer: bq.answer,
            explanation: bq.explanation ?? `Réponse : ${bq.answer}`,
            guessable: false,
          },
        };
      }),
  );
}

/** Nombre de questions par section d'une banque (pour la définition de l'examen). */
export function bankSections(bank: ExamBank): Partial<Record<ExamSectionId, number>> {
  const out: Partial<Record<ExamSectionId, number>> = {};
  for (const p of bank.parts) out[p.section] = (out[p.section] ?? 0) + p.count;
  return out;
}

export const EXAM_N5: ExamDef = {
  slug: 'n5-mock',
  level: 'N5',
  title: 'Examen blanc JLPT N5',
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '文字・語彙', count: 12 },
    { id: 'grammar', title: 'Grammaire et compréhension', jpTitle: '文法・読解', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

export const EXAM_N4: ExamDef = {
  slug: 'n4-mock',
  level: 'N4',
  title: 'Examen blanc JLPT N4',
  durationMin: 30,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '文字・語彙', count: 14 },
    { id: 'grammar', title: 'Grammaire et compréhension', jpTitle: '文法・読解', count: 12 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

export const EXAM_N3: ExamDef = {
  slug: 'n3-mock',
  level: 'N3',
  title: 'Examen blanc JLPT N3',
  durationMin: 35,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '文字・語彙', count: 16 },
    { id: 'grammar', title: 'Grammaire et compréhension', jpTitle: '文法・読解', count: 14 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

/** Examen blanc N5 au format officiel : banque rédigée, épreuves et barème du JLPT. */
export const EXAM_N5_JLPT: ExamDef = {
  slug: 'n5-jlpt',
  level: 'N5',
  title: 'Examen blanc JLPT N5 — format officiel',
  durationMin: 70,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '言語知識（文字・語彙）', count: 28 },
    { id: 'grammar', title: 'Grammaire et lecture', jpTitle: '言語知識（文法）・読解', count: 21 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 18 },
  ],
  passPercent: 44,
  sectionMinPercent: 32,
  bank: 'n5-jlpt',
  scoring: 'jlpt',
};

const JLPT_OFFICIAL = (level: 'N4' | 'N3' | 'N2' | 'N1', durationMin: number, vocab: number, grammar: number, reading: number, listening: number): ExamDef => ({
  slug: `${level.toLowerCase()}-jlpt`,
  level,
  title: `Examen blanc JLPT ${level} — format officiel (abrégé)`,
  durationMin,
  sections:
    level === 'N4'
      ? [
          { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '言語知識（文字・語彙）', count: vocab },
          { id: 'grammar', title: 'Grammaire et lecture', jpTitle: '言語知識（文法）・読解', count: grammar },
          { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: listening },
        ]
      : [
          { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '言語知識（文字・語彙）', count: vocab },
          { id: 'grammar', title: 'Grammaire', jpTitle: '言語知識（文法）', count: grammar },
          { id: 'reading', title: 'Compréhension écrite', jpTitle: '読解', count: reading },
          { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: listening },
        ],
  passPercent: 50,
  sectionMinPercent: 32,
  bank: `${level.toLowerCase()}-jlpt`,
  scoring: level === 'N4' ? 'jlpt' : 'jlpt3',
});

/** Examens blancs N4 à N1 au format officiel (abrégé) : banques content/exams/nX-jlpt.json, barème du JLPT. */
export const EXAM_N4_JLPT = JLPT_OFFICIAL('N4', 60, 18, 14, 0, 8);
export const EXAM_N3_JLPT = JLPT_OFFICIAL('N3', 70, 18, 11, 3, 8);
export const EXAM_N2_JLPT = JLPT_OFFICIAL('N2', 75, 18, 11, 3, 8);
export const EXAM_N1_JLPT = JLPT_OFFICIAL('N1', 80, 14, 11, 3, 7);

export const EXAM_N2: ExamDef = {
  slug: 'n2-mock',
  level: 'N2',
  title: 'Examen blanc JLPT N2',
  durationMin: 40,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '文字・語彙', count: 18 },
    { id: 'grammar', title: 'Grammaire et compréhension', jpTitle: '文法・読解', count: 16 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

export const EXAM_N1: ExamDef = {
  slug: 'n1-mock',
  level: 'N1',
  title: 'Examen blanc JLPT N1',
  durationMin: 45,
  sections: [
    { id: 'vocab', title: 'Vocabulaire et kanji', jpTitle: '文字・語彙', count: 18 },
    { id: 'grammar', title: 'Grammaire et compréhension', jpTitle: '文法・読解', count: 18 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '聴解', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

/** Examen d'entraînement TOPIK 1 généré à partir des leçons (vocabulaire, grammaire, écoute). */
export const EXAM_TOPIK1_MOCK: ExamDef = {
  slug: 'topik1-mock',
  level: 'TOPIK1',
  title: 'Entraînement TOPIK 1',
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: '어휘', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: '문법', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '듣기', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
};

/** Examen blanc TOPIK I au format officiel : banque rédigée en coréen, épreuves et barème du TOPIK I. */
export const EXAM_TOPIK1: ExamDef = {
  slug: 'topik1-official',
  level: 'TOPIK1',
  title: 'Examen blanc TOPIK I — format officiel',
  durationMin: 100,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: '듣기', count: 30 },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: '읽기', count: 40 },
  ],
  passPercent: 40,
  sectionMinPercent: 0,
  bank: 'topik1',
  scoring: 'topik',
};

/** Examen blanc du niveau 2 : même format que le TOPIK I, banque enrichie de questions plus difficiles, réussite au niveau 2 (140/200). */
export const EXAM_TOPIK2: ExamDef = {
  ...EXAM_TOPIK1,
  slug: 'topik2-official',
  level: 'TOPIK2',
  title: 'Examen blanc TOPIK I (niveau 2) — format officiel',
  bank: 'topik2',
  passPercent: 70,
  passLevel: 2,
};

/** Examen blanc TOPIK II (version abrégée) : écoute, écriture (format adapté à choix) et lecture, notée sur 300 ; réussite au niveau 3 (120). */
export const EXAM_TOPIK3: ExamDef = {
  slug: 'topik3-official',
  level: 'TOPIK3',
  title: 'Examen blanc TOPIK II — format officiel (abrégé)',
  durationMin: 90,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: '듣기', count: 25 },
    { id: 'writing', title: 'Expression écrite', jpTitle: '쓰기', count: 5 },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: '읽기', count: 25 },
  ],
  passPercent: 40,
  sectionMinPercent: 0,
  bank: 'topik3',
  scoring: 'topik2',
  passLevel: 3,
};

/** Examen blanc TOPIK II du niveau 4 : même format, banque enrichie de questions plus difficiles, réussite au niveau 4 (150/300). */
export const EXAM_TOPIK4: ExamDef = {
  ...EXAM_TOPIK3,
  slug: 'topik4-official',
  level: 'TOPIK4',
  title: 'Examen blanc TOPIK II (niveau 4) — format officiel (abrégé)',
  bank: 'topik4',
  passPercent: 50,
  passLevel: 4,
};

/** Examens blancs TOPIK II des niveaux 5 et 6 : banques enrichies, réussite à 190 puis 230 points sur 300. */
export const EXAM_TOPIK5: ExamDef = { ...EXAM_TOPIK3, slug: 'topik5-official', level: 'TOPIK5', title: 'Examen blanc TOPIK II (niveau 5) — format officiel (abrégé)', bank: 'topik5', passPercent: 63, passLevel: 5 };
export const EXAM_TOPIK6: ExamDef = { ...EXAM_TOPIK3, slug: 'topik6-official', level: 'TOPIK6', title: 'Examen blanc TOPIK II (niveau 6) — format officiel (abrégé)', bank: 'topik6', passPercent: 77, passLevel: 6 };
export const EXAM_TOPIK5_MOCK: ExamDef = { ...EXAM_TOPIK1_MOCK, slug: 'topik5-mock', level: 'TOPIK5', title: 'Entraînement TOPIK 5' };
export const EXAM_TOPIK6_MOCK: ExamDef = { ...EXAM_TOPIK1_MOCK, slug: 'topik6-mock', level: 'TOPIK6', title: 'Entraînement TOPIK 6' };

/** Examen d'entraînement TOPIK 4 généré à partir des leçons. */
export const EXAM_TOPIK4_MOCK: ExamDef = { ...EXAM_TOPIK1_MOCK, slug: 'topik4-mock', level: 'TOPIK4', title: 'Entraînement TOPIK 4' };

/** Examen d'entraînement TOPIK 3 généré à partir des leçons. */
export const EXAM_TOPIK3_MOCK: ExamDef = { ...EXAM_TOPIK1_MOCK, slug: 'topik3-mock', level: 'TOPIK3', title: 'Entraînement TOPIK 3' };

/** Examen d'entraînement TOPIK 2 généré à partir des leçons. */
export const EXAM_TOPIK2_MOCK: ExamDef = { ...EXAM_TOPIK1_MOCK, slug: 'topik2-mock', level: 'TOPIK2', title: 'Entraînement TOPIK 2' };

/**
 * Examen blanc TOEIC Listening & Reading (version abrégée) : parties 1 à 4 (écoute, dont des photos), 5 et 6 (phrases et
 * textes à compléter), 7 (compréhension écrite), noté sur 990. Banques content/exams/<niveau>-toeic.json.
 */
const TOEIC_OFFICIAL = (level: string, durationMin: number, listening: number, grammar: number, reading: number): ExamDef => ({
  slug: `${level.toLowerCase()}-toeic`,
  level,
  title: `Examen blanc TOEIC ${level} — format officiel (abrégé)`,
  durationMin,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'Listening (Parts 1–4)', count: listening },
    { id: 'grammar', title: 'Phrases et textes à compléter', jpTitle: 'Reading (Parts 5–6)', count: grammar },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: 'Reading (Part 7)', count: reading },
  ],
  passPercent: 50,
  sectionMinPercent: 0,
  bank: `${level.toLowerCase()}-toeic`,
  scoring: 'toeic',
});

/** Entraînement généré à partir des leçons d'un niveau d'anglais (notions et exercices déjà rencontrés). */
const TOEIC_MOCK = (level: string): ExamDef => ({
  slug: `${level.toLowerCase()}-mock`,
  level,
  title: `Entraînement anglais ${level}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: 'Vocabulary', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: 'Grammar', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'Listening', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});

export const EXAM_A1_TOEIC = TOEIC_OFFICIAL('A1', 30, 12, 12, 6);
export const EXAM_A1_MOCK = TOEIC_MOCK('A1');
export const EXAM_A2_TOEIC = TOEIC_OFFICIAL('A2', 35, 14, 14, 8);
export const EXAM_A2_MOCK = TOEIC_MOCK('A2');
export const EXAM_B1_TOEIC = TOEIC_OFFICIAL('B1', 40, 16, 16, 10);
export const EXAM_B1_MOCK = TOEIC_MOCK('B1');
export const EXAM_B2_TOEIC = TOEIC_OFFICIAL('B2', 45, 18, 18, 12);
export const EXAM_B2_MOCK = TOEIC_MOCK('B2');
export const EXAM_C1_TOEIC = TOEIC_OFFICIAL('C1', 50, 20, 20, 14);
export const EXAM_C1_MOCK = TOEIC_MOCK('C1');

/**
 * Examen blanc HSK 2.0 au format officiel : 听力 (écoute), 阅读 (lecture) et, à partir du HSK 3, 书写 (écriture,
 * en format à choix adapté). Banques content/exams/hsk<n>.json, rédigées en chinois.
 */
const HSK_OFFICIAL = (n: number, durationMin: number, listening: number, reading: number, writing = 0, abridged = false): ExamDef => ({
  slug: `hsk${n}-official`,
  level: `HSK${n}`,
  title: `Examen blanc HSK ${n} — format officiel${abridged ? ' (abrégé)' : ''}`,
  durationMin,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: '听力', count: listening },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: '阅读', count: reading },
    ...(writing ? [{ id: 'writing' as const, title: 'Expression écrite', jpTitle: '书写', count: writing }] : []),
  ],
  passPercent: 60,
  sectionMinPercent: 0,
  bank: `hsk${n}`,
  scoring: writing ? 'hsk3' : 'hsk',
});

/** Entraînement généré à partir des leçons d'un niveau HSK. */
const HSK_MOCK = (n: number): ExamDef => ({
  slug: `hsk${n}-mock`,
  level: `HSK${n}`,
  title: `Entraînement HSK ${n}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: '词汇', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: '语法', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: '听力', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});

export const EXAM_HSK1 = HSK_OFFICIAL(1, 40, 20, 20);
export const EXAM_HSK1_MOCK = HSK_MOCK(1);
export const EXAM_HSK2 = HSK_OFFICIAL(2, 55, 35, 25);
export const EXAM_HSK2_MOCK = HSK_MOCK(2);
export const EXAM_HSK3 = HSK_OFFICIAL(3, 90, 40, 30, 10);
export const EXAM_HSK3_MOCK = HSK_MOCK(3);
export const EXAM_HSK4 = HSK_OFFICIAL(4, 100, 45, 40, 15);
export const EXAM_HSK4_MOCK = HSK_MOCK(4);
export const EXAM_HSK5 = HSK_OFFICIAL(5, 120, 45, 45, 10);
export const EXAM_HSK5_MOCK = HSK_MOCK(5);
export const EXAM_HSK6 = HSK_OFFICIAL(6, 135, 50, 50, 3);
export const EXAM_HSK6_MOCK = HSK_MOCK(6);

/**
 * Examen blanc DELE au format officiel : compréhension écrite, compréhension auditive et expression écrite
 * (en format à choix adapté) ; l'expression orale n'est pas évaluée. Banques content/exams/<niveau>.json, en espagnol.
 */
const DELE_OFFICIAL = (level: string, durationMin: number, reading: number, listening: number, writing: number): ExamDef => ({
  slug: `${level.toLowerCase()}-official`,
  level,
  title: `Examen blanc DELE ${level.slice(4)} — format officiel`,
  durationMin,
  sections: [
    { id: 'reading', title: 'Compréhension écrite', jpTitle: 'Comprensión de lectura', count: reading },
    { id: 'listening', title: 'Compréhension auditive', jpTitle: 'Comprensión auditiva', count: listening },
    { id: 'writing', title: 'Expression écrite', jpTitle: 'Expresión e interacción escritas', count: writing },
  ],
  passPercent: 60,
  sectionMinPercent: 0,
  bank: level.toLowerCase(),
  scoring: 'dele',
});

/** Entraînement généré à partir des leçons d'un niveau DELE. */
const DELE_MOCK = (level: string): ExamDef => ({
  slug: `${level.toLowerCase()}-mock`,
  level,
  title: `Entraînement DELE ${level.slice(4)}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: 'Vocabulario', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: 'Gramática', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'Comprensión auditiva', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});

/**
 * Examen blanc Goethe-Zertifikat au format officiel : Hören, Lesen et Schreiben (en format à choix adapté) ;
 * l'épreuve orale (Sprechen) n'est pas évaluée. Noté sur 100, réussite à 60 points comme à l'examen.
 * À partir du B1, l'examen est modulaire : chaque module se valide séparément à 60 % (`moduleMin`).
 * Banques content/exams/<niveau>.json, en allemand.
 */
const GOETHE_OFFICIAL = (level: string, durationMin: number, listening: number, reading: number, writing: number, moduleMin = 0): ExamDef => ({
  slug: `${level.toLowerCase()}-official`,
  level,
  title: `Examen blanc Goethe-Zertifikat ${level.slice(6)} — format officiel`,
  durationMin,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'Hören', count: listening },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: 'Lesen', count: reading },
    { id: 'writing', title: 'Expression écrite', jpTitle: 'Schreiben', count: writing },
  ],
  passPercent: 60,
  sectionMinPercent: moduleMin,
  bank: level.toLowerCase(),
});

/** Entraînement généré à partir des leçons d'un niveau du Goethe-Zertifikat. */
const GOETHE_MOCK = (level: string): ExamDef => ({
  slug: `${level.toLowerCase()}-mock`,
  level,
  title: `Entraînement Goethe ${level.slice(6)}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: 'Wortschatz', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: 'Grammatik', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'Hören', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});

/**
 * Examen blanc CIMA (Institut du monde arabe), version abrégée et adaptée au niveau étudié : écoute et lecture à trois
 * choix comme à l'examen (documents entendus une seule fois, textes sans voyelles brèves), et une épreuve d'écriture en
 * format à choix. L'oral n'est pas évalué. Le vrai CIMA est une épreuve unique pour tous les niveaux, sans réussite ni
 * échec : il attribue un niveau. Le seuil de 60 % est celui de Koto Quest. Banques content/exams/<niveau>.json, en arabe.
 */
const CIMA_OFFICIAL = (level: string, durationMin: number, listening: number, reading: number, writing: number): ExamDef => ({
  slug: `${level.toLowerCase()}-official`,
  level,
  title: `Examen blanc CIMA ${level.slice(4)} — d’après le format officiel (abrégé)`,
  durationMin,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'فَهْمُ المَسْمُوعِ', count: listening },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: 'فَهْمُ المَقْرُوءِ', count: reading },
    { id: 'writing', title: 'Expression écrite', jpTitle: 'التَّعْبِيرُ الكِتَابِيُّ', count: writing },
  ],
  passPercent: 60,
  sectionMinPercent: 0,
  bank: level.toLowerCase(),
});
/** Entraînement généré à partir des leçons d'un niveau du CIMA. */
const CIMA_MOCK = (level: string): ExamDef => ({
  slug: `${level.toLowerCase()}-mock`,
  level,
  title: `Entraînement CIMA ${level.slice(4)}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: 'المُفْرَدَاتُ', count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: 'القَوَاعِدُ', count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: 'فَهْمُ المَسْمُوعِ', count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});
export const EXAM_CIMAA1 = CIMA_OFFICIAL('CIMAA1', 60, 20, 20, 5);
export const EXAM_CIMAA1_MOCK = CIMA_MOCK('CIMAA1');
export const EXAM_CIMAA2 = CIMA_OFFICIAL('CIMAA2', 75, 22, 22, 6);
export const EXAM_CIMAA2_MOCK = CIMA_MOCK('CIMAA2');
export const EXAM_CIMAB1 = CIMA_OFFICIAL('CIMAB1', 90, 24, 24, 7);
export const EXAM_CIMAB1_MOCK = CIMA_MOCK('CIMAB1');
export const EXAM_CIMAB2 = CIMA_OFFICIAL('CIMAB2', 105, 26, 26, 8);
export const EXAM_CIMAB2_MOCK = CIMA_MOCK('CIMAB2');
export const EXAM_CIMAC1 = CIMA_OFFICIAL('CIMAC1', 120, 28, 28, 9);
export const EXAM_CIMAC1_MOCK = CIMA_MOCK('CIMAC1');
export const EXAM_CIMAC2 = CIMA_OFFICIAL('CIMAC2', 135, 30, 30, 10);
export const EXAM_CIMAC2_MOCK = CIMA_MOCK('CIMAC2');

/**
 * Examen blanc DELF au format officiel : compréhension de l'oral, compréhension des écrits et production écrite (en format à
 * choix adapté) ; la production orale n'est pas évaluée. Réussite à 50 sur 100, avec au moins 5 sur 25 (20 %) par épreuve.
 * Banques content/exams/<niveau>.json, en français.
 */
const DELF_OFFICIAL = (level: string, durationMin: number, listening: number, reading: number, writing: number): ExamDef => ({
  slug: `${level.toLowerCase()}-official`,
  level,
  title: `Examen blanc ${level.slice(0, 4)} ${level.slice(4)} — format officiel`,
  durationMin,
  sections: [
    { id: 'listening', title: 'Compréhension orale', jpTitle: verbatim('Compréhension de l’oral'), count: listening },
    { id: 'reading', title: 'Compréhension écrite', jpTitle: verbatim('Compréhension des écrits'), count: reading },
    { id: 'writing', title: 'Expression écrite', jpTitle: verbatim('Production écrite'), count: writing },
  ],
  passPercent: 50,
  sectionMinPercent: 20,
  bank: level.toLowerCase(),
});

/** Entraînement généré à partir des leçons d'un niveau du DELF ou du DALF. */
const DELF_MOCK = (level: string): ExamDef => ({
  slug: `${level.toLowerCase()}-mock`,
  level,
  title: `Entraînement ${level.slice(0, 4)} ${level.slice(4)}`,
  durationMin: 25,
  sections: [
    { id: 'vocab', title: 'Vocabulaire', jpTitle: verbatim('Vocabulaire'), count: 12 },
    { id: 'grammar', title: 'Grammaire', jpTitle: verbatim('Grammaire'), count: 10 },
    { id: 'listening', title: 'Compréhension orale', jpTitle: verbatim('Écoute'), count: 8 },
  ],
  passPercent: 60,
  sectionMinPercent: 40,
});

export const EXAM_DELFA1 = DELF_OFFICIAL('DELFA1', 80, 20, 20, 5);
export const EXAM_DELFA1_MOCK = DELF_MOCK('DELFA1');
export const EXAM_DELFA2 = DELF_OFFICIAL('DELFA2', 100, 20, 20, 5);
export const EXAM_DELFA2_MOCK = DELF_MOCK('DELFA2');
export const EXAM_DELFB1 = DELF_OFFICIAL('DELFB1', 115, 20, 20, 5);
export const EXAM_DELFB1_MOCK = DELF_MOCK('DELFB1');
export const EXAM_DELFB2 = DELF_OFFICIAL('DELFB2', 150, 20, 20, 5);
export const EXAM_DELFB2_MOCK = DELF_MOCK('DELFB2');
export const EXAM_DALFC1 = DELF_OFFICIAL('DALFC1', 240, 20, 20, 5);
export const EXAM_DALFC1_MOCK = DELF_MOCK('DALFC1');
export const EXAM_DALFC2 = DELF_OFFICIAL('DALFC2', 240, 20, 20, 5);
export const EXAM_DALFC2_MOCK = DELF_MOCK('DALFC2');
export const EXAM_GOETHEA1 = GOETHE_OFFICIAL('GOETHEA1', 65, 15, 15, 5);
export const EXAM_GOETHEA1_MOCK = GOETHE_MOCK('GOETHEA1');
export const EXAM_GOETHEA2 = GOETHE_OFFICIAL('GOETHEA2', 90, 20, 20, 5);
export const EXAM_GOETHEA2_MOCK = GOETHE_MOCK('GOETHEA2');
export const EXAM_GOETHEB1 = GOETHE_OFFICIAL('GOETHEB1', 165, 30, 30, 5, 60);
export const EXAM_GOETHEB1_MOCK = GOETHE_MOCK('GOETHEB1');
export const EXAM_GOETHEB2 = GOETHE_OFFICIAL('GOETHEB2', 180, 30, 30, 5, 60);
export const EXAM_GOETHEB2_MOCK = GOETHE_MOCK('GOETHEB2');
export const EXAM_GOETHEC1 = GOETHE_OFFICIAL('GOETHEC1', 180, 30, 30, 5, 60);
export const EXAM_GOETHEC1_MOCK = GOETHE_MOCK('GOETHEC1');
export const EXAM_GOETHEC2 = GOETHE_OFFICIAL('GOETHEC2', 195, 30, 30, 5, 60);
export const EXAM_GOETHEC2_MOCK = GOETHE_MOCK('GOETHEC2');

export const EXAM_DELEA1 = DELE_OFFICIAL('DELEA1', 90, 25, 25, 5);
export const EXAM_DELEA1_MOCK = DELE_MOCK('DELEA1');
export const EXAM_DELEA2 = DELE_OFFICIAL('DELEA2', 110, 25, 30, 5);
export const EXAM_DELEA2_MOCK = DELE_MOCK('DELEA2');
export const EXAM_DELEB1 = DELE_OFFICIAL('DELEB1', 130, 30, 30, 5);
export const EXAM_DELEB1_MOCK = DELE_MOCK('DELEB1');
export const EXAM_DELEB2 = DELE_OFFICIAL('DELEB2', 150, 36, 30, 5);
export const EXAM_DELEB2_MOCK = DELE_MOCK('DELEB2');
export const EXAM_DELEC1 = DELE_OFFICIAL('DELEC1', 170, 40, 30, 5);
export const EXAM_DELEC1_MOCK = DELE_MOCK('DELEC1');
export const EXAM_DELEC2 = DELE_OFFICIAL('DELEC2', 190, 45, 30, 5);
export const EXAM_DELEC2_MOCK = DELE_MOCK('DELEC2');

export const EXAMS: Record<string, ExamDef> = {
  [EXAM_HSK1_MOCK.slug]: EXAM_HSK1_MOCK,
  [EXAM_HSK1.slug]: EXAM_HSK1,
  [EXAM_HSK2_MOCK.slug]: EXAM_HSK2_MOCK,
  [EXAM_HSK2.slug]: EXAM_HSK2,
  [EXAM_HSK3_MOCK.slug]: EXAM_HSK3_MOCK,
  [EXAM_HSK3.slug]: EXAM_HSK3,
  [EXAM_HSK4_MOCK.slug]: EXAM_HSK4_MOCK,
  [EXAM_HSK4.slug]: EXAM_HSK4,
  [EXAM_HSK5_MOCK.slug]: EXAM_HSK5_MOCK,
  [EXAM_HSK5.slug]: EXAM_HSK5,
  [EXAM_HSK6_MOCK.slug]: EXAM_HSK6_MOCK,
  [EXAM_HSK6.slug]: EXAM_HSK6,
  [EXAM_CIMAA1_MOCK.slug]: EXAM_CIMAA1_MOCK,
  [EXAM_CIMAA1.slug]: EXAM_CIMAA1,
  [EXAM_CIMAA2_MOCK.slug]: EXAM_CIMAA2_MOCK,
  [EXAM_CIMAA2.slug]: EXAM_CIMAA2,
  [EXAM_CIMAB1_MOCK.slug]: EXAM_CIMAB1_MOCK,
  [EXAM_CIMAB1.slug]: EXAM_CIMAB1,
  [EXAM_CIMAB2_MOCK.slug]: EXAM_CIMAB2_MOCK,
  [EXAM_CIMAB2.slug]: EXAM_CIMAB2,
  [EXAM_CIMAC1_MOCK.slug]: EXAM_CIMAC1_MOCK,
  [EXAM_CIMAC1.slug]: EXAM_CIMAC1,
  [EXAM_CIMAC2_MOCK.slug]: EXAM_CIMAC2_MOCK,
  [EXAM_CIMAC2.slug]: EXAM_CIMAC2,
  [EXAM_DELFA1_MOCK.slug]: EXAM_DELFA1_MOCK,
  [EXAM_DELFA1.slug]: EXAM_DELFA1,
  [EXAM_DELFA2_MOCK.slug]: EXAM_DELFA2_MOCK,
  [EXAM_DELFA2.slug]: EXAM_DELFA2,
  [EXAM_DELFB1_MOCK.slug]: EXAM_DELFB1_MOCK,
  [EXAM_DELFB1.slug]: EXAM_DELFB1,
  [EXAM_DELFB2_MOCK.slug]: EXAM_DELFB2_MOCK,
  [EXAM_DELFB2.slug]: EXAM_DELFB2,
  [EXAM_DALFC1_MOCK.slug]: EXAM_DALFC1_MOCK,
  [EXAM_DALFC1.slug]: EXAM_DALFC1,
  [EXAM_DALFC2_MOCK.slug]: EXAM_DALFC2_MOCK,
  [EXAM_DALFC2.slug]: EXAM_DALFC2,
  [EXAM_GOETHEA1_MOCK.slug]: EXAM_GOETHEA1_MOCK,
  [EXAM_GOETHEA1.slug]: EXAM_GOETHEA1,
  [EXAM_GOETHEA2_MOCK.slug]: EXAM_GOETHEA2_MOCK,
  [EXAM_GOETHEA2.slug]: EXAM_GOETHEA2,
  [EXAM_GOETHEB1_MOCK.slug]: EXAM_GOETHEB1_MOCK,
  [EXAM_GOETHEB1.slug]: EXAM_GOETHEB1,
  [EXAM_GOETHEB2_MOCK.slug]: EXAM_GOETHEB2_MOCK,
  [EXAM_GOETHEB2.slug]: EXAM_GOETHEB2,
  [EXAM_GOETHEC1_MOCK.slug]: EXAM_GOETHEC1_MOCK,
  [EXAM_GOETHEC1.slug]: EXAM_GOETHEC1,
  [EXAM_GOETHEC2_MOCK.slug]: EXAM_GOETHEC2_MOCK,
  [EXAM_GOETHEC2.slug]: EXAM_GOETHEC2,
  [EXAM_DELEA1_MOCK.slug]: EXAM_DELEA1_MOCK,
  [EXAM_DELEA1.slug]: EXAM_DELEA1,
  [EXAM_DELEA2_MOCK.slug]: EXAM_DELEA2_MOCK,
  [EXAM_DELEA2.slug]: EXAM_DELEA2,
  [EXAM_DELEB1_MOCK.slug]: EXAM_DELEB1_MOCK,
  [EXAM_DELEB1.slug]: EXAM_DELEB1,
  [EXAM_DELEB2_MOCK.slug]: EXAM_DELEB2_MOCK,
  [EXAM_DELEB2.slug]: EXAM_DELEB2,
  [EXAM_DELEC1_MOCK.slug]: EXAM_DELEC1_MOCK,
  [EXAM_DELEC1.slug]: EXAM_DELEC1,
  [EXAM_DELEC2_MOCK.slug]: EXAM_DELEC2_MOCK,
  [EXAM_DELEC2.slug]: EXAM_DELEC2,
  [EXAM_A1_MOCK.slug]: EXAM_A1_MOCK,
  [EXAM_A1_TOEIC.slug]: EXAM_A1_TOEIC,
  [EXAM_A2_MOCK.slug]: EXAM_A2_MOCK,
  [EXAM_A2_TOEIC.slug]: EXAM_A2_TOEIC,
  [EXAM_B1_MOCK.slug]: EXAM_B1_MOCK,
  [EXAM_B1_TOEIC.slug]: EXAM_B1_TOEIC,
  [EXAM_B2_MOCK.slug]: EXAM_B2_MOCK,
  [EXAM_B2_TOEIC.slug]: EXAM_B2_TOEIC,
  [EXAM_C1_MOCK.slug]: EXAM_C1_MOCK,
  [EXAM_C1_TOEIC.slug]: EXAM_C1_TOEIC,
  [EXAM_N1.slug]: EXAM_N1,
  [EXAM_N5.slug]: EXAM_N5,
  [EXAM_N4.slug]: EXAM_N4,
  [EXAM_N3.slug]: EXAM_N3,
  [EXAM_N2.slug]: EXAM_N2,
  [EXAM_N5_JLPT.slug]: EXAM_N5_JLPT,
  [EXAM_N4_JLPT.slug]: EXAM_N4_JLPT,
  [EXAM_N3_JLPT.slug]: EXAM_N3_JLPT,
  [EXAM_N2_JLPT.slug]: EXAM_N2_JLPT,
  [EXAM_N1_JLPT.slug]: EXAM_N1_JLPT,
  [EXAM_TOPIK1_MOCK.slug]: EXAM_TOPIK1_MOCK,
  [EXAM_TOPIK1.slug]: EXAM_TOPIK1,
  [EXAM_TOPIK2_MOCK.slug]: EXAM_TOPIK2_MOCK,
  [EXAM_TOPIK2.slug]: EXAM_TOPIK2,
  [EXAM_TOPIK3_MOCK.slug]: EXAM_TOPIK3_MOCK,
  [EXAM_TOPIK3.slug]: EXAM_TOPIK3,
  [EXAM_TOPIK4_MOCK.slug]: EXAM_TOPIK4_MOCK,
  [EXAM_TOPIK4.slug]: EXAM_TOPIK4,
  [EXAM_TOPIK5_MOCK.slug]: EXAM_TOPIK5_MOCK,
  [EXAM_TOPIK5.slug]: EXAM_TOPIK5,
  [EXAM_TOPIK6_MOCK.slug]: EXAM_TOPIK6_MOCK,
  [EXAM_TOPIK6.slug]: EXAM_TOPIK6,
};

/** Types de questions exclus d'une épreuve sans correction immédiate (association à plusieurs réponses). */
const EXAM_TYPES_EXCLUDED = new Set(['matching']);

export interface PlannedExamQuestion {
  section: ExamSectionId;
  question: Question;
}

function pickTyped(items: EngineItem[], pool: EngineItem[], types: QuestionType[], count: number, rng: Rng): Question[] {
  const out: Question[] = [];
  const used = new Set<string>();
  for (const item of shuffle(items, rng)) {
    if (out.length >= count) break;
    if (used.has(item.id)) continue;
    const allowed = types.filter((t) => t !== 'reading_choice' || (item.reading && item.reading !== item.front));
    const q = generateQuestion(item, pool, allowed[Math.floor(rng() * allowed.length)] ?? 'meaning_choice', rng);
    if (q) {
      out.push(q);
      used.add(item.id);
    }
  }
  return out;
}

/** Compose l'examen à partir du contenu du niveau (notions + exercices rédigés). */
export function planExam(def: ExamDef, items: EngineItem[], authored: AuthoredExercise[], pool: EngineItem[], rng: Rng): PlannedExamQuestion[] {
  const count = (id: ExamSectionId) => def.sections.find((s) => s.id === id)!.count;
  const lexical = items.filter((i) => i.kind === 'vocabulary' || i.kind === 'kanji');
  const vocab = pickTyped(lexical, pool, ['reading_choice', 'meaning_choice', 'reverse_choice'], count('vocab'), rng);

  const grammarAuthored = shuffle(
    authored.filter((e) => ['particle_choice', 'fill_blank', 'sentence_order', 'dialogue_choice'].includes(e.type)),
    rng,
  )
    .slice(0, count('grammar'))
    .map((e) => authoredToQuestion(e, rng));
  const grammarItems = pickTyped(items.filter((i) => i.kind === 'grammar'), pool, ['meaning_choice', 'reverse_choice'], count('grammar') - grammarAuthored.length, rng);

  const listening = pickTyped(items.filter((i) => i.kind === 'vocabulary' || i.kind === 'kana'), pool, ['listening_choice'], count('listening'), rng);

  return [
    ...vocab.map((q) => ({ section: 'vocab' as const, question: q })),
    ...[...grammarAuthored, ...grammarItems].filter((q) => !EXAM_TYPES_EXCLUDED.has(q.type)).map((q) => ({ section: 'grammar' as const, question: q })),
    ...listening.map((q) => ({ section: 'listening' as const, question: q })),
  ];
}

export interface ExamSectionScore {
  id: ExamSectionId;
  title: string;
  jpTitle: string;
  correct: number;
  total: number;
  percent: number;
}

export interface ExamGrade {
  sections: ExamSectionScore[];
  correct: number;
  total: number;
  percent: number;
  passed: boolean;
  weakest: ExamSectionId | null;
  /** Barème JLPT ou TOPIK (si l'examen l'utilise). TOPIK : `language` = lecture (읽기), `level` = niveau obtenu (0 = aucun). */
  scaled?: { language: number; listening: number; total: number; level?: number; writing?: number; reading?: number };
}

/** Corrige une copie : `answers` contient la réponse donnée (ou rien) pour chaque question. */
export function gradeExam(def: ExamDef, questions: { section: ExamSectionId; type: string; answer: string | string[] }[], answers: (unknown | undefined)[]): ExamGrade & { results: boolean[] } {
  const results = questions.map((q, i) => answers[i] !== undefined && answers[i] !== null && checkAnswer({ type: q.type as QuestionType, answer: q.answer }, answers[i]));
  const sections = def.sections.map((s) => {
    const idx = questions.map((q, i) => (q.section === s.id ? i : -1)).filter((i) => i >= 0);
    const correct = idx.filter((i) => results[i]).length;
    return { id: s.id, title: s.title, jpTitle: s.jpTitle, correct, total: idx.length, percent: idx.length ? Math.round((correct / idx.length) * 100) : 0 };
  });
  const correct = results.filter(Boolean).length;
  const total = questions.length;
  const weakest = sections.filter((s) => s.total > 0).sort((a, b) => a.percent - b.percent)[0]?.id ?? null;
  if (def.scoring === 'jlpt') {
    const lang = sections.filter((s) => s.id !== 'listening');
    const langTotal = lang.reduce((n, s) => n + s.total, 0);
    const langCorrect = lang.reduce((n, s) => n + s.correct, 0);
    const lis = sections.find((s) => s.id === 'listening')!;
    const scaled = {
      language: langTotal ? Math.round((langCorrect / langTotal) * JLPT_SCALE.language) : 0,
      listening: lis.total ? Math.round((lis.correct / lis.total) * JLPT_SCALE.listening) : 0,
      total: 0,
    };
    scaled.total = scaled.language + scaled.listening;
    const passTotal = JLPT_PASS_TOTAL[def.level] ?? JLPT_SCALE.passTotal;
    const passed = scaled.total >= passTotal && scaled.language >= JLPT_SCALE.passLanguage && scaled.listening >= JLPT_SCALE.passListening;
    return { sections, correct, total, percent: Math.round((scaled.total / JLPT_SCALE.total) * 100), passed, weakest, results, scaled };
  }
  if (def.scoring === 'jlpt3') {
    const pts = (list: typeof sections, max: number) => {
      const t = list.reduce((n, s) => n + s.total, 0);
      return t ? Math.round((list.reduce((n, s) => n + s.correct, 0) / t) * max) : 0;
    };
    const scaled = {
      language: pts(sections.filter((s) => s.id === 'vocab' || s.id === 'grammar'), JLPT3_SCALE.language),
      reading: pts(sections.filter((s) => s.id === 'reading'), JLPT3_SCALE.reading),
      listening: pts(sections.filter((s) => s.id === 'listening'), JLPT3_SCALE.listening),
      total: 0,
    };
    scaled.total = scaled.language + scaled.reading + scaled.listening;
    const passed = scaled.total >= (JLPT_PASS_TOTAL[def.level] ?? 95) && scaled.language >= JLPT3_SCALE.passLanguage && scaled.reading >= JLPT3_SCALE.passReading && scaled.listening >= JLPT3_SCALE.passListening;
    return { sections, correct, total, percent: Math.round((scaled.total / JLPT3_SCALE.total) * 100), passed, weakest, results, scaled };
  }
  if (def.scoring === 'topik') {
    const lis = sections.filter((s) => s.id === 'listening');
    const read = sections.filter((s) => s.id !== 'listening');
    const pts = (list: typeof sections, max: number) => {
      const t = list.reduce((n, s) => n + s.total, 0);
      return t ? Math.round((list.reduce((n, s) => n + s.correct, 0) / t) * max) : 0;
    };
    const scaled = { language: pts(read, TOPIK_I_SCALE.language), listening: pts(lis, TOPIK_I_SCALE.listening), total: 0, level: 0 };
    scaled.total = scaled.language + scaled.listening;
    scaled.level = scaled.total >= TOPIK_I_SCALE.level2 ? 2 : scaled.total >= TOPIK_I_SCALE.passTotal ? 1 : 0;
    return { sections, correct, total, percent: Math.round((scaled.total / TOPIK_I_SCALE.total) * 100), passed: scaled.level >= (def.passLevel ?? 1), weakest, results, scaled };
  }
  if (def.scoring === 'topik2') {
    const pts = (id: ExamSectionId, max: number) => {
      const s = sections.find((x) => x.id === id);
      return s && s.total ? Math.round((s.correct / s.total) * max) : 0;
    };
    const scaled = { listening: pts('listening', TOPIK_II_SCALE.listening), writing: pts('writing', TOPIK_II_SCALE.writing), language: pts('reading', TOPIK_II_SCALE.language), total: 0, level: 0 };
    scaled.total = scaled.listening + scaled.writing + scaled.language;
    scaled.level = [...TOPIK_II_SCALE.levels].reverse().find((l) => scaled.total >= l.min)?.level ?? 0;
    return { sections, correct, total, percent: Math.round((scaled.total / TOPIK_II_SCALE.total) * 100), passed: scaled.level >= (def.passLevel ?? 3), weakest, results, scaled };
  }
  if (def.scoring === 'hsk' || def.scoring === 'hsk3') {
    // HSK : 听力 (écoute), 阅读 (lecture, `language`) et, à partir du HSK 3, 书写 (écriture), chacune sur 100.
    const pts = (id: ExamSectionId) => {
      const x = sections.find((y) => y.id === id);
      return x && x.total ? Math.round((x.correct / x.total) * 100) : 0;
    };
    const writing = def.scoring === 'hsk3';
    const scaled: NonNullable<ExamGrade['scaled']> = { listening: pts('listening'), language: pts('reading'), total: 0 };
    if (writing) scaled.writing = pts('writing');
    scaled.total = scaled.listening + scaled.language + (scaled.writing ?? 0);
    const max = writing ? 300 : 200;
    return { sections, correct, total, percent: Math.round((scaled.total / max) * 100), passed: scaled.total >= HSK_PASS_TOTAL[def.scoring], weakest, results, scaled };
  }
  if (def.scoring === 'dele') {
    // Groupe 1 : lecture + écriture (25 + 25), au moins 30 ; groupe 2 : écoute (sur 50, l'oral n'étant pas évalué), au moins 30.
    const pts = (id: ExamSectionId, max: number) => {
      const x = sections.find((y) => y.id === id);
      return x && x.total ? Math.round((x.correct / x.total) * max) : 0;
    };
    const scaled: NonNullable<ExamGrade['scaled']> = { language: pts('reading', DELE_SCALE.language), writing: pts('writing', DELE_SCALE.writing), listening: pts('listening', DELE_SCALE.listening), total: 0 };
    scaled.total = scaled.language + scaled.writing! + scaled.listening;
    const passed = scaled.language + scaled.writing! >= DELE_SCALE.passGroup && scaled.listening >= DELE_SCALE.passGroup;
    return { sections, correct, total, percent: scaled.total, passed, weakest, results, scaled };
  }
  if (def.scoring === 'toeic') {
    // Lecture = parties 5 à 7 (phrases et textes à compléter, compréhension écrite) ; chaque épreuve vaut de 5 à 495.
    const pts = (list: typeof sections) => {
      const t = list.reduce((n, s) => n + s.total, 0);
      const c = list.reduce((n, s) => n + s.correct, 0);
      return Math.round((TOEIC_SCALE.floor + (t ? (c / t) * (TOEIC_SCALE.listening - TOEIC_SCALE.floor) : 0)) / 5) * 5;
    };
    const scaled = { listening: pts(sections.filter((s) => s.id === 'listening')), language: pts(sections.filter((s) => s.id !== 'listening')), total: 0 };
    scaled.total = scaled.listening + scaled.language;
    return { sections, correct, total, percent: Math.round((scaled.total / TOEIC_SCALE.total) * 100), passed: scaled.total >= (TOEIC_PASS_TOTAL[def.level] ?? 550), weakest, results, scaled };
  }
  const percent = total ? Math.round((correct / total) * 100) : 0;
  const passed = percent >= def.passPercent && sections.every((s) => s.total === 0 || s.percent >= def.sectionMinPercent);
  return { sections, correct, total, percent, passed, weakest, results };
}

/** Conseils de révision selon les sections les plus faibles. */
const TIPS_TOPIK1: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 1 et révise les mots du quotidien (nombres, lieux, famille, nourriture).',
  grammar: 'Grammaire : reprends les particules (은/는, 이/가, 을/를, 에/에서) et les terminaisons -아요/-어요, -았어요, -(으)ㄹ 거예요.',
  listening: 'Écoute (듣기) : réécoute les dialogues des leçons et joue à Listening Ninja ; entraîne-toi à reconnaître le lieu et le sujet d’une conversation.',
  reading: 'Lecture (읽기) : lis un chapitre de conte coréen chaque jour et entraîne-toi à repérer le sujet d’un court texte, d’une annonce ou d’un message.',
};

const TIPS_TOPIK2: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 2 et révise les mots des îles (raisons, permissions, temps, respect).',
  grammar: 'Grammaire : reprends les raisons (-아서, -(으)니까), les permissions et obligations, les propositions relatives (-는, -(으)ㄴ, -(으)ㄹ) et les honorifiques (-(으)시-, 드시다, 께).',
  listening: 'Écoute (듣기) : réécoute les dialogues des leçons TOPIK 2 et repère l’idée principale et les détails (qui, quand, pourquoi).',
  reading: 'Lecture (읽기) : lis les contes de niveau TOPIK 2 et entraîne-toi aux textes plus longs : idée principale, ordre des phrases, détails.',
};

const TIPS_TOPIK3: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 3 et révise les mots des îles (rumeurs, changements, buts, passif et causatif).',
  grammar: 'Grammaire : reprends le discours indirect (-다고, -냐고, -대요), -는데, -거든요, -잖아요, -게 되다, -아/어지다, -기 위해서, -도록 et le passif.',
  listening: 'Écoute (듣기) : réécoute les dialogues TOPIK 3 et entraîne-toi à deviner la suite d’une conversation et l’action qui va suivre.',
  reading: 'Lecture (읽기) : lis les contes de niveau TOPIK 3 et entraîne-toi aux titres de presse, aux reformulations et aux textes longs.',
  writing: 'Écriture (쓰기) : complète des phrases avec la grammaire du niveau (-기 위해서, -는데, -(으)ㄹ 것 같다) et entraîne-toi à décrire un tableau ou un graphique.',
};

const TIPS_TOPIK4: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 4 et révise les mots de société (environnement, prix, travail, presse).',
  grammar: 'Grammaire : reprends -다면서요, -더라고요, -는 모양이다, -나 보다, -다면, -았/었더라면, -더라도, -는데도, -는 바람에, -느라고, -는 김에 et -아/어 버리다.',
  listening: 'Écoute (듣기) : réécoute les dialogues TOPIK 4 et entraîne-toi à repérer l’attitude et l’intention de la personne qui parle.',
  reading: 'Lecture (읽기) : lis les contes de niveau TOPIK 4 et entraîne-toi aux articles de presse, aux titres et au but d’un texte.',
  writing: 'Écriture (쓰기) : complète des textes argumentés avec -더라도, -(으)ㄹ 뿐만 아니라, -는 데다가, et décris l’évolution d’un graphique.',
};

const TIPS_TOPIK5: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 5 et révise les mots abstraits (valeur, cause, influence, responsabilité, destin).',
  grammar: 'Grammaire : reprends -기 마련이다, -는 법이다, -는 반면에, -(으)ㄹ 만하다, -(으)ㄹ 리가 없다, -는 한, -(으)므로, -(으)ㄴ 셈이다, -(으)ㄹ수록, -다가는, -기는커녕, 조차, 마저 et -(으)ㄴ 이상.',
  listening: 'Écoute (듣기) : réécoute les dialogues TOPIK 5 et entraîne-toi aux exposés et aux débats : idée centrale, attitude, argument.',
  reading: 'Lecture (읽기) : lis le conte de la princesse Bari et entraîne-toi aux textes argumentatifs et aux reformulations.',
  writing: 'Écriture (쓰기) : complète des textes argumentés avec -기 마련이다, -(으)므로, -는 반면에, et compare des données d’un graphique.',
};

const TIPS_TOPIK6: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons TOPIK 6 et révise les proverbes (속담) et les expressions en quatre caractères (사자성어).',
  grammar: 'Grammaire : reprends -고자 하다, -(으)며, -는 바, -(으)ㄴ들, -(으)ㄹ지언정, -다시피, -는 듯하다, -기 그지없다, -(으)ㄹ까 봐, -는 마당에, -(으)ㄴ 나머지, -기 십상이다 et -(으)ㄹ 게 뻔하다.',
  listening: 'Écoute (듣기) : réécoute les dialogues TOPIK 6 et entraîne-toi aux conférences : but de l’intervenant, organisation, nuances.',
  reading: 'Lecture (읽기) : lis le mythe de Dangun et entraîne-toi aux textes académiques, aux proverbes et aux idées implicites.',
  writing: 'Écriture (쓰기) : complète des textes soutenus (-고자, -(으)며, -는 바와 같이) et justifie une opinion avec des arguments nuancés.',
};

const TIPS_N4: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire et kanji : refais les leçons du N4 et entraîne-toi aux kanji avec Kanji Rush.',
  grammar: 'Grammaire : reprends les formes en て, ない, た et du dictionnaire (îles 1 à 3), puis les comparaisons et les raisons (îles 4 et 5), donner/recevoir et 〜たら (îles 6 et 7).',
  listening: 'Écoute : joue à Listening Ninja et réécoute les exemples des leçons N4 en vitesse lente.',
};

const TIPS_N1: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire et kanji : refais les leçons du N1 et entraîne-toi aux kanji avec Kanji Rush.',
  grammar: 'Grammaire : reprends le style des proclamations et les extrêmes (îles 1 et 2), les concessions et les jugements (îles 3 et 4), puis les degrés, les occasions et les conditions inévitables (îles 5 à 7) et le style des discours (île 8).',
  listening: 'Écoute : joue à Listening Ninja et réécoute les exemples des leçons N1 en vitesse lente.',
};

const TIPS_N2: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire et kanji : refais les leçons du N2 et entraîne-toi aux kanji avec Kanji Rush.',
  grammar: 'Grammaire : reprends les points de vue et les sources (île 1), l’instant précis (île 2), les raisons et les oppositions (îles 3 et 4), puis l’étendue, les conditions et les tendances (îles 5 à 7) et les convictions du locuteur (île 8).',
  listening: 'Écoute : joue à Listening Ninja et réécoute les exemples des leçons N2 en vitesse lente.',
};

const TIPS_N3: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire et kanji : refais les leçons du N3 et entraîne-toi aux kanji avec Kanji Rush.',
  grammar: 'Grammaire : reprends les impressions (〜ようだ, 〜らしい, 〜はずだ) et les décisions (îles 1 et 2), puis les concessions et le moment de l’action (îles 3 et 4), les raisons, les degrés et les points de vue (îles 5 à 7).',
  listening: 'Écoute : joue à Listening Ninja et réécoute les exemples des leçons N3 en vitesse lente.',
};

const TIPS_EN: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons du niveau et joue à Word Rush pour retrouver vite le sens des mots.',
  grammar: 'Phrases à compléter (parties 5 et 6) : reprends les leçons de grammaire du niveau et entraîne-toi dans l’atelier TOEIC.',
  listening: 'Écoute (parties 1 à 4) : décris les photos à voix haute, réécoute les dialogues des leçons, joue à Listening Ninja et entraîne-toi aux questions-réponses de l’atelier TOEIC.',
  reading: 'Compréhension écrite (partie 7) : lis un chapitre de conte en anglais chaque jour et entraîne-toi à repérer l’essentiel d’un e-mail, d’une annonce ou d’un mémo.',
};

/** Conseils HSK (communs aux niveaux : les leçons et contes du niveau étudié). */
const TIPS_HSK: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons du niveau et joue à Hanzi Rush pour reconnaître vite les caractères, leur sens et leur pinyin.',
  grammar: 'Grammaire : reprends les leçons de grammaire du niveau (ordre des mots, 的, 了, 吗, les mesures) et les phrases à remettre dans l’ordre.',
  listening: 'Écoute (听力) : réécoute les dialogues des leçons, joue à Listening Ninja et entraîne-toi à reconnaître les tons des mots du niveau.',
  reading: 'Lecture (阅读) : lis un chapitre de conte chinois chaque jour et entraîne-toi à lire sans le pinyin les mots que tu connais.',
  writing: 'Écriture (书写) : remets des mots dans l’ordre pour former une phrase et entraîne-toi à reconnaître le bon caractère d’après son pinyin.',
};

/** Conseils DELE (communs aux niveaux : les leçons et contes du niveau étudié). */
const TIPS_DELE: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons du niveau et joue à Word Rush pour retrouver vite le sens des mots espagnols.',
  grammar: 'Grammaire : reprends les leçons sur ser et estar, les articles, l’accord des adjectifs et les verbes au présent, puis entraîne-toi dans l’atelier DELE.',
  listening: 'Compréhension auditive : réécoute les dialogues des leçons, joue à Listening Ninja et entraîne-toi à repérer les nombres, les heures et les lieux.',
  reading: 'Compréhension écrite : lis un chapitre de conte espagnol chaque jour et entraîne-toi à repérer l’essentiel d’un message, d’une annonce ou d’une affiche.',
  writing: 'Expression écrite : reprends les leçons sur les présentations, les formulaires et les messages courts (saluer, remercier, donner des informations).',
};

/** Conseils propres au DELE A2 (et au-delà) : les temps du passé, les pronoms, le voyage. */
const TIPS_DELE_A2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur les temps du passé (passé composé, passé simple, imparfait), les pronoms lo, la, le, les et l’impératif, puis entraîne-toi dans l’atelier DELE.',
  listening: 'Compréhension auditive : réécoute les dialogues des leçons, joue à Listening Ninja et entraîne-toi à repérer les horaires, les retards et les raisons dans les annonces et les messages.',
  writing: 'Expression écrite : reprends les leçons sur les temps du passé et les invitations ; vérifie que ta réponse traite chaque point demandé et que les verbes sont au bon temps.',
};

/** Conseils propres au DELE B1 et au-delà : le subjonctif, l'hypothèse, l'argumentation. */
const TIPS_DELE_B1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le subjonctif (souhaits, opinions, cuando, para que), le conditionnel et les hypothèses avec si, puis entraîne-toi dans l’atelier DELE.',
  reading: 'Compréhension écrite : lis un conte ou un article chaque jour ; entraîne-toi à repérer l’opinion de chaque personne et les connecteurs qui organisent le texte.',
  writing: 'Expression écrite : structure ton texte avec des connecteurs (por un lado, sin embargo, por eso), donne ton avis et vérifie l’emploi du subjonctif.',
};

/** Conseils propres au DELE B2 et au-delà : la concordance des temps, l'irréel du passé, les variétés de l'espagnol. */
const TIPS_DELE_B2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends la concordance des temps (quería que vinieras), l’irréel du passé (si hubiera…, habría…), la concession (aunque, por mucho que) et le passif, puis entraîne-toi dans l’atelier DELE.',
  listening: 'Compréhension auditive : écoute des débats, des interviews et des reportages, et habitue-toi aux accents d’Espagne et d’Amérique (voseo, ustedes, vocabulaire local).',
  writing: 'Expression écrite : rédige des lettres formelles et des articles d’opinion structurés (en primer lugar, no obstante, por consiguiente) et vérifie la concordance des temps.',
};

/** Conseils propres au DELE C1 et au-delà : le registre, les nuances, l'écrit académique. */
const TIPS_DELE_C1: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Lexique : révise les collocations (llevar a cabo, hacer frente a), les expressions idiomatiques et les proverbes ; joue à Word Rush pour gagner en rapidité.',
  grammar: 'Usage de la langue : reprends le subjonctif avancé (el hecho de que, sea como sea), les périphrases et les verbes à préposition, puis entraîne-toi dans l’atelier DELE.',
  listening: 'Compréhension auditive : écoute des conférences, des interviews et des débats radio, et entraîne-toi à saisir l’ironie et le sens implicite.',
  writing: 'Expression écrite : entraîne-toi à résumer fidèlement une conférence et à rédiger un compte rendu critique dans un registre soutenu.',
};

/** Conseils propres au DELE C2 : la précision du lexique, les ressources expressives, la médiation. */
const TIPS_DELE_C2: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Lexique : travaille la précision (quasi-synonymes, faux amis, verbes exacts à la place de hacer ou tener), les mots savants et les euphémismes ; joue à Word Rush pour gagner en rapidité.',
  grammar: 'Usage de la langue : reprends la concession littéraire (si bien, aun cuando, así + subjonctif), les constructions absolues, le neutre lo, les valeurs de se et la mise en relief, puis entraîne-toi dans l’atelier DELE.',
  reading: 'Compréhension écrite : lis des essais, des chroniques et des classiques (Darío, Unamuno, Quiroga) et repère le ton, l’ironie et les nuances de l’auteur.',
  listening: 'Compréhension auditive : écoute des conférences, des interviews et des débats sans transcription, en repérant l’humour, les euphémismes et ce qui n’est pas dit.',
  writing: 'Expression écrite : entraîne-toi à reformuler et à synthétiser fidèlement un texte, puis à rédiger un article d’opinion nuancé (cabría objetar, ahora bien, de ahí que + subjonctif).',
};

/** Conseils DELF : liaisons et lettres muettes, genre des noms, deux écoutes. */
const TIPS_DELF: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons du niveau et joue à Word Rush ; apprends chaque nom avec son article (un, une, le, la).',
  grammar: 'Grammaire : reprends les leçons sur les articles et les partitifs, l’accord des adjectifs, la négation ne… pas et le présent, puis entraîne-toi dans l’atelier DELF.',
  listening: 'Écoute : lis les questions avant de lancer le document, puis profite de la deuxième écoute. Entraîne-toi aux nombres, aux heures et aux liaisons (vous‿avez, les‿enfants).',
  reading: 'Lecture : lis un chapitre de conte français chaque jour et entraîne-toi à trouver qui, quand et où dans un message ou une affiche.',
  writing: 'Production écrite : entraîne-toi à remplir un formulaire et à écrire une courte carte postale, avec une formule au début (Cher…, Bonjour) et à la fin (Bises, À bientôt).',
};

/** Conseils propres au DELF A2 : raconter au passé, comparer, remplacer par un pronom, conseiller. */
const TIPS_DELF_A2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le passé composé et l’imparfait, le futur, le comparatif et les pronoms (le, lui, y, en), puis entraîne-toi dans l’atelier DELF.',
  writing: 'Production écrite : raconte ton week-end au passé composé, ajoute une impression à l’imparfait (c’était…), puis entraîne-toi à remercier, t’excuser et proposer dans un court message.',
};

/** Conseils propres au DELF B1 : subjonctif et conditionnel, émissions de radio, articles, essai argumenté. */
const TIPS_DELF_B1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le subjonctif, le conditionnel, le discours rapporté et les pronoms relatifs (dont, ce qui, ce que), puis entraîne-toi dans l’atelier DELF.',
  listening: 'Écoute : au B1, on entend des conversations et des émissions de radio. Repère d’abord le sujet et l’opinion de chacun, puis les mots qui changent le sens (pourtant, en revanche, au contraire).',
  reading: 'Lecture : entraîne-toi à distinguer les faits et l’opinion de l’auteur dans un article, et à comprendre un mot inconnu grâce à la phrase qui l’entoure.',
  writing: 'Production écrite : écris un texte de 160 mots avec une introduction, deux arguments illustrés d’exemples et une conclusion, reliés par d’une part, de plus, cependant, c’est pourquoi.',
};

/** Conseils propres au DELF B2 : nuances, débats, textes argumentatifs, lettre ou article de 250 mots. */
const TIPS_DELF_B2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur la concession, les conditions, le subjonctif passé et les relatifs composés (auquel, duquel), puis entraîne-toi dans l’atelier DELF.',
  listening: 'Écoute : au B2, certains documents ne passent qu’une fois. Lis la question avant, puis cherche la position de chacun derrière les concessions (certes, cela dit, il n’en est rien).',
  reading: 'Lecture : dans un texte argumentatif, repère la thèse, les arguments et l’objection réfutée, puis reformule chaque paragraphe en une phrase.',
  writing: 'Production écrite : écris un texte de 250 mots avec une position claire, trois arguments illustrés, une objection réfutée et une proposition, dans un registre soutenu.',
};

/** Conseils propres au DALF C1 : implicite, longs textes d’idées, synthèse de 220 mots et essai de 250 mots. */
const TIPS_DALF_C1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur l’inversion, les hypothèses fines (quand bien même, pour peu que) et la concession (si puissant soit-il), puis entraîne-toi dans l’atelier DELF.',
  listening: 'Écoute : au C1, on t’interroge souvent sur l’implicite. Repère le ton, les litotes et ce que l’orateur sous-entend, pas seulement les faits.',
  reading: 'Lecture : lis de longs textes d’idées et note en marge la fonction de chaque paragraphe (exemple, concession, réfutation), puis l’intention de l’auteur.',
  writing: 'Production écrite : entraîne-toi à croiser deux textes en 220 mots, sans avis personnel ni phrase recopiée, puis à défendre ta position en 250 mots.',
};

/** Conseils propres au DALF C2 : document sonore entendu deux fois, dossier de 2 000 mots, texte structuré en 3 h 30. */
const TIPS_DALF_C2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le « ne » littéraire, les accords difficiles et la longue phrase (soit que, tantôt, non seulement), puis entraîne-toi dans l’atelier DELF.',
  listening: 'Écoute : au C2, le document dure longtemps et passe deux fois. Note les liens logiques plutôt que les phrases, puis classe les idées par importance.',
  reading: 'Lecture : lis un dossier de plusieurs textes et cherche ce qui les relie, ce qui les oppose et la question commune à laquelle ils répondent.',
  writing: 'Production écrite : à partir d’un dossier, écris en 3 h 30 un éditorial, une tribune, un rapport ou un discours, avec une ligne claire, puis relis-toi pour alléger.',
};

/** Conseils CIMA : lettres et vocalisation, écoute unique, textes sans voyelles. */
const TIPS_CIMA: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : lance une séance de révision, puis relis les mots en masquant les voyelles brèves pour les reconnaître à leur silhouette.',
  grammar: 'Grammaire : reprends les leçons sur l’article الـ, l’accord au féminin (ة), les possessifs collés au nom et le présent, puis entraîne-toi dans l’atelier CIMA.',
  listening: 'Écoute : au CIMA, chaque document ne passe qu’une fois. Entraîne-toi avec le jeu d’écoute et lis les questions avant de lancer l’audio.',
  reading: 'Lecture : les textes du CIMA n’ont pas de voyelles brèves. Relis les contes en les masquant et repère d’abord les mots que tu connais.',
  writing: 'Expression écrite : relis les leçons sur se présenter, la famille et les activités, et recopie des phrases à la main, de droite à gauche.',
};

/** Conseils propres au CIMA A2 : raconter, prévoir, relier, conseiller. */
const TIPS_CIMA_A2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le passé et sa négation (لَمْ), le futur (سَـ), les pluriels, le comparatif, أَنْ et أَنَّ, et les relatifs الَّذِي et الَّتِي, puis entraîne-toi dans l’atelier CIMA.',
  writing: 'Expression écrite : relis les leçons sur inviter, conseiller et donner son avis, puis écris de courts messages avec لِأَنَّ, لِذٰلِكَ et عِنْدَمَا, sans voyelles.',
};

/** Conseils propres au CIMA B1 : rapporter, supposer, nuancer, écrire dans les formes. */
const TIPS_CIMA_B1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur كَانَ + présent, la condition (إِذَا et لَوْ), le passif, la cause et la concession (بِسَبَبِ, رَغْمَ), et les relatives avec pronom de rappel (الَّذِي … فِيهِ), puis entraîne-toi dans l’atelier CIMA.',
  writing: 'Expression écrite : relis les leçons sur la lettre formelle et le débat, puis écris une lettre et un avis argumenté avec مِنْ نَاحِيَةٍ أُخْرَى, مَثَلًا et لِذٰلِكَ, sans voyelles.',
};

/** Conseils propres au CIMA B2 : situer dans le temps, restreindre, argumenter. */
const TIPS_CIMA_B2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur كَانَ قَدْ, مَهْمَا et مَنْ, la restriction (لَا … إِلَّا), la question indirecte (مَا إِذَا), le ḥāl et تَمَّ + nom d’action, puis entraîne-toi dans l’atelier CIMA.',
  writing: 'Expression écrite : relis les leçons sur argumenter et rédiger un essai, puis écris un texte en trois temps avec صَحِيحٌ أَنَّ, إِلَّا أَنَّ et فِي الخِتَام, sans voyelles.',
};

/** Conseils propres au CIMA C1 : nuancer, relier les causes, soigner le style. */
const TIPS_CIMA_C1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur le passif impersonnel (حُكِمَ عَلَيْهِ), كَادَ, لَوْلَا, مِمَّا, le motif (خَوْفًا مِنْ), كِلَا et les connecteurs soutenus (بَيْدَ أَنَّ, لَا سِيَّمَا), puis entraîne-toi dans l’atelier CIMA.',
  writing: 'Expression écrite : relis les leçons sur les connecteurs soutenus, la critique et la langue, puis écris un article nuancé avec نَظَرًا لِـ, غَيْرَ أَنَّ et يَنْبَغِي أَنْ, sans voyelles.',
};

/** Conseils propres au CIMA C2 : la phrase juste, le registre, l'art de dire moins. */
const TIPS_CIMA_C2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends les leçons sur la mise en garde (إِيَّاكَ وَ), طَالَمَا et قَلَّمَا, مَا لَمْ, رَيْثَمَا, le style nominal (كَوْنُهُ) et la négation d’insistance (مَا هُوَ بِـ), puis entraîne-toi dans l’atelier CIMA.',
  writing: 'Expression écrite : relis les leçons sur les registres, la litote et la synthèse, puis réécris un même texte dans deux tons, l’un solennel, l’autre simple, sans voyelles.',
};

/** Conseils Goethe-Zertifikat (communs aux niveaux : les leçons et contes du niveau étudié). */
const TIPS_GOETHE: Partial<Record<ExamSectionId, string>> = {
  vocab: 'Vocabulaire : refais les leçons du niveau et joue à Word Rush ; apprends chaque nom avec son article (der, die, das) et son pluriel.',
  grammar: 'Grammaire : reprends les leçons sur la place du verbe (en deuxième position), les articles à l’accusatif, les verbes à particule et les verbes de modalité, puis entraîne-toi dans l’atelier Goethe.',
  listening: 'Hören : réécoute les dialogues des leçons et joue à Listening Ninja ; entraîne-toi à noter les chiffres, les heures et les prix dès la première écoute.',
  reading: 'Lesen : lis un chapitre de conte allemand chaque jour et entraîne-toi à repérer l’essentiel d’un message, d’une annonce ou d’un panneau.',
  writing: 'Schreiben : entraîne-toi à remplir un formulaire et à écrire un court message avec formule d’appel, trois informations et formule de fin (Liebe…, Viele Grüße).',
};

/** Conseils propres au Goethe A2 et au-delà : le passé, les cas, les subordonnées. */
const TIPS_GOETHE_A2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends le Perfekt (haben ou sein, participes irréguliers), le datif après mit, bei, zu, les prépositions mixtes (wo ? / wohin ?) et le verbe à la fin après weil, dass et wenn, puis entraîne-toi dans l’atelier Goethe.',
  listening: 'Hören : écoute la radio, les annonces de gare et les messages de répondeur ; note d’abord l’heure, le jour et le lieu, puis vérifie à la deuxième écoute.',
  writing: 'Schreiben : entraîne-toi à écrire un SMS de trois informations et un courriel formel (Sehr geehrte…, Könnten Sie…, Mit freundlichen Grüßen).',
};

/** Conseils propres au Goethe B1 : le récit, l'irréel, le passif, l'argumentation. */
const TIPS_GOETHE_B1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends le prétérit des verbes forts, le Konjunktiv II (wäre, hätte, würde), le passif, les relatives et les connecteurs (obwohl, trotzdem, deshalb), puis entraîne-toi dans l’atelier Goethe.',
  listening: 'Hören : entraîne-toi sur des textes longs (visite guidée, conversation, débat radio) ; lis les affirmations avant l’écoute et repère qui défend quelle opinion.',
  reading: 'Lesen : lis chaque jour un article court et un courrier des lecteurs ; demande-toi si l’auteur est pour ou contre, et relève les mots qui le montrent (obwohl, trotzdem, einerseits).',
  writing: 'Schreiben : entraîne-toi aux trois formats du B1 — courriel à un ami (trois points à traiter), avis argumenté sur un forum, courriel formel d’excuse — avec connecteurs et formules de politesse.',
};

/** Conseils propres au Goethe B2 : l'irréel du passé, le discours rapporté, le style soigné, l'argumentation. */
const TIPS_GOETHE_B2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends le Konjunktiv II passé (hätte… sollen), le Konjunktiv I du discours rapporté, les substituts du passif (sich lassen, sein + zu), les connecteurs doubles et les prépositions suivies du génitif, puis entraîne-toi dans l’atelier Goethe.',
  listening: 'Hören : écoute des interviews, des tables rondes et des exposés ; note qui défend quelle position et repère les nuances (zwar… aber, allerdings, dennoch) qui renversent le sens d’une phrase.',
  reading: 'Lesen : lis chaque jour un article de fond ; repère la thèse, les arguments et les réserves de l’auteur, et entraîne-toi à attribuer chaque opinion à la bonne personne dans un forum.',
  writing: 'Schreiben : entraîne-toi aux deux formats du B2 — contribution argumentée à un forum (avis, raisons, objection, conclusion) et message formel à un supérieur — avec un registre soigné et des phrases bien reliées.',
};

/** Conseils propres au Goethe C1 : le style nominal, les attributs étendus, les registres, l'écrit universitaire. */
const TIPS_GOETHE_C1: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : reprends le style nominal (wegen, trotz, nach + nom), les attributs étendus et le gérondif (das zu lösende Problem), le passif avec verbe de modalité aux temps composés, les connecteurs soutenus et les rections des noms, puis entraîne-toi dans l’atelier Goethe.',
  listening: 'Hören : écoute des podcasts, des débats d’experts et des conférences sans transcription ; note la thèse, les réserves et les concessions de chaque intervenant, car les questions portent sur les nuances.',
  reading: 'Lesen : lis des articles de fond, des commentaires de presse et des textes réglementaires ; reformule la thèse de l’auteur en une phrase et repère ce qu’il concède avant de le réfuter.',
  writing: 'Schreiben : entraîne-toi à une contribution de forum structurée (position, pesée des arguments, proposition) et à un message formel au registre irréprochable, avec connecteurs soutenus et mots de reprise.',
};

/** Conseils propres au Goethe C2 : nuances, registres, langue littéraire et administrative, rhétorique. */
const TIPS_GOETHE_C2: Partial<Record<ExamSectionId, string>> = {
  grammar: 'Grammaire : à ce niveau, ce sont les nuances qui comptent — subjonctifs figés (wie dem auch sei), ordre des mots expressif, préfixes séparables ou non selon l’accent, génitif soutenu, langue administrative. Reprends-les dans l’atelier Goethe.',
  listening: 'Hören : écoute des reportages, des conversations à débit naturel et des entretiens d’experts ; entraîne-toi à distinguer ce qui est affirmé, concédé ou seulement suggéré, et à attribuer une opinion à l’un, à l’autre ou aux deux interlocuteurs.',
  reading: 'Lesen : lis des textes de fond, des commentaires et des reportages en repérant l’implicite — ironie, réserves, sous-entendus ; pour les annonces, vérifie chaque condition avant d’associer une offre à une personne.',
  writing: 'Schreiben : entraîne-toi à reformuler une phrase sans en changer le sens (style nominal, passif, discours indirect), puis à rédiger une lettre de lecteur ou une recension nuancée, au registre soutenu et sans familiarité.',
};

export function examRecommendations(grade: ExamGrade, level = 'N5'): string[] {
  if (/^(DELF|DALF)/.test(level)) {
    const weakFr = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakFr.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    const tipsFr = { ...TIPS_DELF, ...(level === 'DELFA2' ? TIPS_DELF_A2 : level === 'DELFB1' ? TIPS_DELF_B1 : level === 'DELFB2' ? TIPS_DELF_B2 : level === 'DALFC1' ? TIPS_DALF_C1 : level === 'DALFC2' ? TIPS_DALF_C2 : {}) };
    return weakFr.map((s) => tipsFr[s.id] ?? tipsFr.grammar!).filter(Boolean);
  }
  if (/^CIMA[ABC][12]$/.test(level)) {
    const weakAr = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakAr.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    const tipsAr = { ...TIPS_CIMA, ...(level === 'CIMAA1' ? {} : level === 'CIMAA2' ? TIPS_CIMA_A2 : level === 'CIMAB1' ? TIPS_CIMA_B1 : level === 'CIMAB2' ? TIPS_CIMA_B2 : level === 'CIMAC1' ? TIPS_CIMA_C1 : TIPS_CIMA_C2) };
    return weakAr.map((s) => tipsAr[s.id] ?? tipsAr.grammar!).filter(Boolean);
  }
  if (/^GOETHE[ABC][12]$/.test(level)) {
    const weakDe = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakDe.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    const tipsDe = level === 'GOETHEA1' ? TIPS_GOETHE : level === 'GOETHEA2' ? { ...TIPS_GOETHE, ...TIPS_GOETHE_A2 } : level === 'GOETHEB1' ? { ...TIPS_GOETHE, ...TIPS_GOETHE_A2, ...TIPS_GOETHE_B1 } : level === 'GOETHEB2' ? { ...TIPS_GOETHE, ...TIPS_GOETHE_A2, ...TIPS_GOETHE_B1, ...TIPS_GOETHE_B2 } : level === 'GOETHEC1' ? { ...TIPS_GOETHE, ...TIPS_GOETHE_A2, ...TIPS_GOETHE_B1, ...TIPS_GOETHE_B2, ...TIPS_GOETHE_C1 } : { ...TIPS_GOETHE, ...TIPS_GOETHE_A2, ...TIPS_GOETHE_B1, ...TIPS_GOETHE_B2, ...TIPS_GOETHE_C1, ...TIPS_GOETHE_C2 };
    return weakDe.map((s) => tipsDe[s.id] ?? tipsDe.grammar!).filter(Boolean);
  }
  if (/^DELE[ABC][12]$/.test(level)) {
    const weakEs = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakEs.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    const tips = level === 'DELEA1' ? TIPS_DELE : level === 'DELEA2' ? { ...TIPS_DELE, ...TIPS_DELE_A2 } : level === 'DELEB1' ? { ...TIPS_DELE, ...TIPS_DELE_A2, ...TIPS_DELE_B1 } : level === 'DELEB2' ? { ...TIPS_DELE, ...TIPS_DELE_A2, ...TIPS_DELE_B1, ...TIPS_DELE_B2 } : level === 'DELEC1' ? { ...TIPS_DELE, ...TIPS_DELE_A2, ...TIPS_DELE_B1, ...TIPS_DELE_B2, ...TIPS_DELE_C1 } : { ...TIPS_DELE, ...TIPS_DELE_A2, ...TIPS_DELE_B1, ...TIPS_DELE_B2, ...TIPS_DELE_C1, ...TIPS_DELE_C2 };
    return weakEs.map((s) => tips[s.id] ?? tips.grammar!).filter(Boolean);
  }
  if (/^HSK[1-6]$/.test(level)) {
    const weakZh = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakZh.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    return weakZh.map((s) => TIPS_HSK[s.id] ?? TIPS_HSK.grammar!).filter(Boolean);
  }
  if (/^[ABC][12]$/.test(level)) {
    const weakEn = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
    if (!weakEn.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
    return weakEn.map((s) => TIPS_EN[s.id] ?? TIPS_EN.grammar!).filter(Boolean);
  }
  const tips: Partial<Record<ExamSectionId, string>> = level === 'TOPIK1' ? TIPS_TOPIK1 : level === 'TOPIK2' ? TIPS_TOPIK2 : level === 'TOPIK3' ? TIPS_TOPIK3 : level === 'TOPIK4' ? TIPS_TOPIK4 : level === 'TOPIK5' ? TIPS_TOPIK5 : level === 'TOPIK6' ? TIPS_TOPIK6 : level === 'N1' ? TIPS_N1 : level === 'N2' ? TIPS_N2 : level === 'N3' ? TIPS_N3 : level === 'N4' ? TIPS_N4 : {
    vocab: 'Vocabulaire et kanji : entraîne-toi dans l’onglet Caractères et avec Kanji Rush, puis refais les leçons des mondes 5 et 7.',
    grammar: 'Grammaire : reprends les leçons sur les particules (mondes 3, 4 et 6) et les phrases à remettre dans l’ordre.',
    listening: 'Écoute : joue à Listening Ninja et réécoute les exemples des leçons en vitesse lente.',
  };
  const weak = grade.sections.filter((s) => s.total > 0 && s.percent < 75).sort((a, b) => a.percent - b.percent);
  if (!weak.length) return ['Très bon résultat dans toutes les sections. Continue tes révisions quotidiennes pour le garder dans la durée.'];
  return weak.map((s) => tips[s.id] ?? tips.grammar ?? '').filter(Boolean);
}

// ───────── Test de positionnement ─────────

export const PLACEMENT_BLOCK = 3;
export const PLACEMENT_PASS = 2;

/** Bloc de questions pour un monde : notions du monde et, si possible, un exercice rédigé. */
export function planPlacementBlock(items: EngineItem[], authored: AuthoredExercise[], pool: EngineItem[], rng: Rng): Question[] {
  const fromAuthored = shuffle(authored.filter((e) => e.type !== 'sentence_order'), rng).slice(0, 1).map((e) => authoredToQuestion(e, rng));
  const generated = pickTyped(items.filter((i) => i.kind !== 'grammar'), pool, ['meaning_choice', 'reverse_choice'], PLACEMENT_BLOCK - fromAuthored.length, rng);
  return shuffle([...generated, ...fromAuthored], rng).filter((q) => !EXAM_TYPES_EXCLUDED.has(q.type));
}

export const placementBlockPassed = (correct: number) => correct >= PLACEMENT_PASS;
