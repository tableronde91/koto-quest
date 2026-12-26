// Liste tous les textes arabes que le site lit à voix haute (lettres, leçons, exercices, contes, expressions, examens),
// avec le nom du fichier audio attendu. Usage : node scripts/ar-audio-texts.mjs > textes.json, puis scripts/ar-audio.py.
import { readFileSync } from 'fs';
import { build } from 'esbuild';

const root = new URL('..', import.meta.url);
const { outputFiles } = await build({
  stdin: { contents: "export * from './packages/learning-engine/src'; export { arabicAudioId, arabicParts, hasArabic, spokenArabic, spokenForm } from './packages/shared/src';", resolveDir: root.pathname, loader: 'ts' },
  bundle: true, format: 'esm', platform: 'node', write: false,
  alias: { '@koto/shared': root.pathname + 'packages/shared/src/index.ts', '@koto/learning-engine': root.pathname + 'packages/learning-engine/src/index.ts' },
});
const e = await import('data:text/javascript;base64,' + Buffer.from(outputFiles[0].text).toString('base64'));
const json = (p) => JSON.parse(readFileSync(new URL(`content/${p}`, root), 'utf8'));

const out = new Map();
const add = (group, text, voice = 'm') => {
  if (!text) return;
  for (const part of e.arabicParts(text)) {
    if (/[＿_]/.test(part)) throw new Error(`Trou dans un texte à lire : ${part}`);
    const id = e.arabicAudioId(part, voice);
    const spoken = e.spokenArabic(part);
    const known = out.get(id);
    if (known && known.text !== spoken) throw new Error(`Même identifiant pour deux textes : ${known.text} / ${spoken}`);
    if (!known) out.set(id, { id, voice, group, text: spoken });
  }
};
/** Document d'écoute : une ligne par réplique, « F| » pour une femme. */
const addScript = (group, script) => script.split('\n').forEach((l) => add(group, l[1] === '|' ? l.slice(2) : l, l.startsWith('F|') ? 'f' : 'm'));

for (const s of json('characters/arabic.json').sections) for (const g of s.groups) for (const i of g.items) add('lettres', e.spokenForm(i.front, i.reading));
const rng = e.createRng('voix');
for (const level of ['cimaa1', 'cimaa2', 'cimab1', 'cimab2', 'cimac1', 'cimac2']) {
  for (const l of json(`${level}/${level}.json`).worlds.flatMap((w) => w.chapters.flatMap((c) => c.lessons))) {
    for (const i of l.items) if (i.kind !== 'grammar') add(i.kind === 'kana' ? 'lettres' : 'mots', i.kind === 'kana' ? e.spokenForm(i.front, i.reading) : i.front);
    for (const x of l.examples ?? []) add('phrases', x.jp);
    for (const ex of l.exercises ?? []) {
      const q = e.authoredToQuestion(ex, rng);
      add('phrases', q.audio);
      // Après une bonne réponse, la phrase complète est lue. Réponse en lettres latines : seule la phrase sans trou se lit.
      if (q.answerAudio && [q.answer].flat().every(e.hasArabic)) add('phrases', e.fillBlank(q.answerAudio, q.answer));
      else if (q.answerAudio && !e.hasBlank(q.answerAudio)) add('phrases', q.answerAudio);
      const drill = e.cimaListeningFromDialogue(ex, rng);
      if (drill?.audio) addScript('examens', drill.audio);
    }
  }
  for (const p of json(`exams/${level}.json`).parts) for (const q of p.questions) {
    if (q.audio) addScript('examens', q.audio);
    if (q.audioChoices) q.choices.forEach((c) => add('examens', c));
  }
}
for (const s of json('reading/stories.json').stories) for (const c of s.chapters) {
  for (const x of c.paragraphs.flat()) if (e.hasArabic(x.jp)) add('contes', x.kana);
  for (const w of c.words) if (e.hasArabic(w.jp)) add('mots', w.jp);
}
for (const x of json('expressions/expressions-ar.json').themes.flatMap((t) => t.expressions)) {
  add('phrases', e.spokenForm(x.front, x.reading).replace(/〜/g, ''));
  if (x.example) add('phrases', x.example.jp);
}
process.stdout.write(JSON.stringify([...out.values()], null, 1) + '\n');
