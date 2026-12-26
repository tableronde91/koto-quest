import request from 'supertest';
import { execFileSync } from 'child_process';
import { existsSync, readFileSync } from 'fs';
import { resolve } from 'path';
import { spokenArabic } from '@koto/shared';
import { Ctx, completeFirstLesson, correctAnswer, createTestApp, resetUsers } from './helpers';

/** Arabe littéraire (CIMA) : une septième langue, avec son alphabet, son parcours, ses expressions, ses contes et son examen. */
const json = (p: string) => JSON.parse(readFileSync(resolve(__dirname, '../../../content', p), 'utf8'));
const stories = json('reading/stories.json');
const HARAKAT = /[\u064b-\u0652\u0670]/;

async function signUpArabic(ctx: Ctx) {
  const agent = request.agent(ctx.app.getHttpServer());
  await agent.post('/api/auth/register').send({ email: `ar${Date.now()}${Math.random()}@test.local`, password: 'motdepasse123', displayName: 'Nour' }).expect(201);
  const me = (await agent.put('/api/me/onboarding').send({ selfLevel: 'beginner', targetLevel: 'CIMAA1', studyLanguage: 'ar', minutesPerDay: 20, difficultAreas: [], reminderMode: 'normal' }).expect(200)).body;
  return { agent, me };
}

describe('Arabe littéraire : préparer le CIMA', () => {
  let ctx: Ctx;
  beforeAll(async () => {
    ctx = await createTestApp();
    await resetUsers(ctx.prisma);
  });
  afterAll(() => ctx.app.close());

  it('onboarding en arabe : parcours CIMA A1, première île ouverte sur l’alphabet', async () => {
    const { agent, me } = await signUpArabic(ctx);
    expect(me.preferences).toMatchObject({ studyLanguage: 'ar', targetLevel: 'CIMAA1' });
    const path = (await agent.get('/api/path/CIMAA1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAA1', region: 'Bagdad' });
    expect(path.levels.map((l: any) => l.code)).toEqual(['CIMAA1', 'CIMAA2', 'CIMAB1', 'CIMAB2', 'CIMAC1', 'CIMAC2']);
    expect(path.worlds).toHaveLength(9);
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['ب', 'ح', 'ج', 'ل', 'ر', 'ك', 'ق', 'ف']);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimaa1-final', exam: { slug: 'cimaa1-official' } });
    expect(path.worlds[0].chapters[0].lessons[0]).toMatchObject({ slug: 'ar-lettres-l1', status: 'available' });
    const dash = (await agent.get('/api/dashboard').expect(200)).body;
    expect(dash).toMatchObject({ targetLevel: 'CIMAA1', nextLesson: { slug: 'ar-lettres-l1' } });
    // Changer de langue retrouve son niveau ; revenir à l'arabe aussi
    await agent.put('/api/me/preferences').send({ studyLanguage: 'ja' }).expect(200);
    const back = (await agent.put('/api/me/preferences').send({ studyLanguage: 'ar' }).expect(200)).body;
    expect(back.preferences).toMatchObject({ studyLanguage: 'ar', targetLevel: 'CIMAA1' });
  });

  it('qui lit déjà l’alphabet commence aux premières phrases', async () => {
    const agent = request.agent(ctx.app.getHttpServer());
    await agent.post('/api/auth/register').send({ email: `ar${Date.now()}${Math.random()}@test.local`, password: 'motdepasse123', displayName: 'Sami' }).expect(201);
    await agent.put('/api/me/onboarding').send({ selfLevel: 'kana', targetLevel: 'CIMAA1', studyLanguage: 'ar', minutesPerDay: 20, difficultAreas: [], reminderMode: 'normal' }).expect(200);
    const dash = (await agent.get('/api/dashboard').expect(200)).body;
    expect(dash.nextLesson).toMatchObject({ slug: 'ar-saluer' });
  });

  it('alphabet : lettres, formes liées et syllabes, à pratiquer section par section', async () => {
    const { agent } = await signUpArabic(ctx);
    const chars = (await agent.get('/api/characters').expect(200)).body;
    expect(chars.sections.map((s: any) => s.slug)).toEqual(['ar-lettres', 'ar-formes', 'ar-syllabes']);
    const letters = json('characters/arabic.json').sections[0].groups.flatMap((g: any) => g.items).map((i: any) => i.front);
    expect(letters).toHaveLength(31);
    expect(new Set(letters).size).toBe(31);
    for (const scope of ['ar-lettres', 'ar-formes', 'ar-syllabes', 'ar-lettres-2']) {
      const s = (await agent.post('/api/characters/practice').send({ scope }).expect(201)).body;
      expect(s.questions.length).toBeGreaterThan(3);
      // Une forme liée ne se reconnaît pas à l'oreille : toutes les formes d'une lettre se prononcent pareil
      if (scope === 'ar-formes') expect(s.questions.some((q: any) => q.type === 'listening_choice')).toBe(false);
    }
  });

  it('expressions, contes, jeux, atelier et succès en arabe', async () => {
    const { agent } = await signUpArabic(ctx);
    const expr = (await agent.get('/api/expressions').expect(200)).body;
    expect(expr.themes.map((t: any) => t.slug)).toEqual(['ar-politesse', 'ar-quotidien', 'ar-images', 'ar-proverbes']);
    const s = (await agent.post('/api/expressions/practice').send({ theme: 'ar-proverbes' }).expect(201)).body;
    expect(s.questions.length).toBeGreaterThan(5);

    const reading = (await agent.get('/api/reading').expect(200)).body;
    expect(reading.stories.map((x: any) => x.slug)).toEqual(['shahrazad', 'sindibad', 'ali-baba', 'ala-ad-din', 'juha', 'sayyad', 'hulm', 'naim', 'maruf', 'khawaja', 'farizad', 'buhayra', 'badr', 'faras', 'burj', 'yamlikha', 'budur', 'ahdab', 'tajir', 'hadaya', 'jabal', 'tuffahat', 'judar', 'habbal', 'fajr']);
    await agent.get('/api/reading/chapters/suesser-brei-1').expect(404);
    const ch = stories.stories.find((x: any) => x.slug === 'sindibad').chapters[0];
    const r = (await agent.post('/api/reading/chapters/sindibad-1/complete').send({ answers: ch.questions.map((q: any) => q.answer) }).expect(201)).body;
    expect(r).toMatchObject({ firstTime: true, correct: ch.questions.length, next: { slug: 'sindibad-2' } });

    const games = (await agent.get('/api/games').expect(200)).body.games;
    expect(games.map((g: any) => g.id)).toEqual(['alif-rush', 'word-rush', 'speed', 'listening']);

    const drills = (await agent.get('/api/jlpt/drills').expect(200)).body.drills;
    expect(drills.map((d: any) => [d.part, d.jpTitle])).toEqual([['grammar', 'فَهْمُ المَقْرُوءِ'], ['listening', 'فَهْمُ المَسْمُوعِ']]);

    const slugs = (await agent.get('/api/achievements').expect(200)).body.achievements.map((a: any) => a.slug);
    expect(slugs).toEqual(expect.arrayContaining(['arabic-10', 'arabic-28', 'ar-bosses-8', 'cima-passed', 'ar-tales-10']));
    expect(slugs).not.toContain('goethe-passed');
  });

  it('voix : une lettre seule ou liée est dite par son nom, une syllabe reste telle quelle', () => {
    const items = json('characters/arabic.json').sections.flatMap((x: any) => x.groups.flatMap((g: any) => g.items));
    const names = new Map(items.filter((i: any) => i.reading !== i.front).map((i: any) => [i.front, i.reading]));
    expect(names.size).toBe(31);
    for (const i of items) {
      const letter = i.front.replace(/\u0640/g, '');
      expect(spokenArabic(i.front)).toBe(names.get(letter) ?? i.front);
    }
  });

  it('voix : chaque texte arabe lu par le site a son enregistrement (sinon relancer scripts/ar-audio.py)', () => {
    const root = resolve(__dirname, '../../..');
    const texts = JSON.parse(execFileSync(process.execPath, [resolve(root, 'scripts/ar-audio-texts.mjs')], { encoding: 'utf8', maxBuffer: 1 << 24 }));
    const index = new Set(JSON.parse(readFileSync(resolve(root, 'apps/web/src/audio/arabic.json'), 'utf8')));
    expect(texts.length).toBeGreaterThan(1000);
    const missing = texts.filter((t: any) => !index.has(t.id) || !existsSync(resolve(root, `apps/web/public/assets/ar-voix-1/${t.id}.mp3`)));
    expect(missing.map((t: any) => t.text)).toEqual([]);
    expect(index.size).toBe(texts.length);
  });

  it('contes : translittération et voix pour chaque phrase, bonne réponse pas toujours en premier', () => {
    const arabic = stories.stories.filter((x: any) => x.level.startsWith('CIMA'));
    const answers = arabic.flatMap((x: any) => x.chapters.flatMap((c: any) => c.questions.map((q: any) => q.answer)));
    expect(new Set(answers).size).toBeGreaterThan(1);
    for (const c of arabic.flatMap((x: any) => x.chapters)) for (const s of c.paragraphs.flat()) {
      expect(s.roman).toMatch(/^[\p{Script=Latin}ʾʿ\s.,!?…:;“”-]+$/u);
      expect(s.jp).toMatch(HARAKAT);
    }
  });

  it('une leçon se joue en arabe, sans mélanger les langues dans les révisions', async () => {
    const { agent } = await signUpArabic(ctx);
    const { start } = await completeFirstLesson(ctx, agent, 'ar-lettres-l1');
    expect(start.questions.some((q: any) => q.display?.jp === 'ب' || q.choices?.includes('ب'))).toBe(true);
    const userId = (await agent.get('/api/me').expect(200)).body.id;
    expect(await ctx.prisma.reviewCard.count({ where: { userId, item: { levelCode: 'CIMAA1' } } })).toBe(5);
    expect(await ctx.prisma.reviewCard.count({ where: { userId, item: { levelCode: { not: 'CIMAA1' } } } })).toBe(0);
    // Les lettres apprises dans le parcours comptent dans l'onglet Alphabet
    const chars = (await agent.get('/api/characters').expect(200)).body;
    const ba = chars.sections[0].groups[0].items.find((i: any) => i.front === 'ب');
    expect(ba).toMatchObject({ romaji: 'bāʾ', meaning: 'b' });
    expect(await ctx.prisma.reviewCard.count({ where: { userId, itemId: ba.id } })).toBe(1);
  });

  it('examen blanc CIMA A1 : 20 + 20 + 5 questions, trois choix, une seule écoute, textes sans voyelles', async () => {
    const { agent } = await signUpArabic(ctx);
    const exam = (await agent.post('/api/exams/cimaa1-official/start').expect(201)).body;
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(60);
    const listening = exam.questions.filter((q: any) => q.section === 'listening');
    expect(listening).toHaveLength(20);
    for (const q of listening) expect(q.display.maxPlays).toBe(1);
    for (const q of exam.questions) {
      expect(q.choices).toHaveLength(3);
      for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
    }
    const answers: Record<string, unknown> = {};
    for (const q of exam.questions) answers[q.id] = await correctAnswer(ctx.prisma, q.id);
    const result = (await agent.post('/api/exams/cimaa1-official/submit').send({ sessionId: exam.sessionId, answers }).expect(200)).body;
    expect(result).toMatchObject({ passed: true, percent: 100, passPercent: 60, sectionMinPercent: 0 });
  });

  it('CIMA A2 : 24 leçons, huit gardiens et un examen blanc de 50 questions', async () => {
    const { agent } = await signUpArabic(ctx);
    const path = (await agent.get('/api/path/CIMAA2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAA2', region: 'Le Caire' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['ص', 'و', 'د', 'غ', 'خ', 'ن', 'ز', 'ش']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimaa2-final', exam: { slug: 'cimaa2-official' } });
    const exam = (await agent.post('/api/exams/cimaa2-official/start').expect(201)).body;
    const bank = json('exams/cimaa2.json').parts.flatMap((p: any) => p.questions);
    expect(bank.length).toBeGreaterThan(70);
    expect(exam.questions).toHaveLength(50);
    for (const q of exam.questions) for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
  });

  it('CIMA B1 : 24 leçons, huit gardiens et un examen blanc de 55 questions', async () => {
    const { agent } = await signUpArabic(ctx);
    const path = (await agent.get('/api/path/CIMAB1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAB1', region: 'Damas' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['ط', 'ت', 'ه', 'س', 'ع', 'ذ', 'ث', 'م']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimab1-final', exam: { slug: 'cimab1-official' } });
    const exam = (await agent.post('/api/exams/cimab1-official/start').expect(201)).body;
    expect(json('exams/cimab1.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThan(80);
    expect(exam.questions).toHaveLength(55);
    for (const q of exam.questions) for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
  });

  it('CIMA B2 : 24 leçons, huit gardiens et un examen blanc de 60 questions', async () => {
    const { agent } = await signUpArabic(ctx);
    const path = (await agent.get('/api/path/CIMAB2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAB2', region: 'Cordoue' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['ض', 'أ', 'ء', 'ي', 'ئ', 'ظ', 'ى', 'ؤ']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimab2-final', exam: { slug: 'cimab2-official' } });
    const exam = (await agent.post('/api/exams/cimab2-official/start').expect(201)).body;
    expect(json('exams/cimab2.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThan(80);
    expect(exam.questions).toHaveLength(60);
    for (const q of exam.questions) for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
  });

  it('CIMA C1 : 24 leçons, huit gardiens et un examen blanc de 65 questions', async () => {
    const { agent } = await signUpArabic(ctx);
    const path = (await agent.get('/api/path/CIMAC1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAC1', region: 'Fès' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['آ', 'إ', 'ة', 'ٱ', '٣', 'لا', 'ـّ', 'ا']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimac1-final', exam: { slug: 'cimac1-official' } });
    const exam = (await agent.post('/api/exams/cimac1-official/start').expect(201)).body;
    expect(json('exams/cimac1.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThan(90);
    expect(exam.questions).toHaveLength(65);
    for (const q of exam.questions) for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
  });

  it('CIMA C2 : 24 leçons, huit gardiens et un examen blanc de 70 questions', async () => {
    const { agent } = await signUpArabic(ctx);
    const path = (await agent.get('/api/path/CIMAC2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'CIMAC2', region: 'La Ville ronde' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['؟', '٧', '٨٠', '٢', 'ـٰ', '؛', 'ـً', '١']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'cimac2-final', exam: { slug: 'cimac2-official' } });
    const exam = (await agent.post('/api/exams/cimac2-official/start').expect(201)).body;
    expect(json('exams/cimac2.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThan(90);
    expect(exam.questions).toHaveLength(70);
    for (const q of exam.questions) for (const t of [...q.choices, q.display?.passage, q.display?.text, q.display?.jp]) if (t) expect(t).not.toMatch(HARAKAT);
  });

  it('saga : l’apprenti·e de Shéhérazade, un chapitre par île', () => {
    const saga = json('story/story.json').levels;
    expect(saga.CIMAA1).toMatchObject({ glyph: 'ش' });
    expect(saga.CIMAA2).toMatchObject({ glyph: 'ل' });
    expect(saga.CIMAB1).toMatchObject({ glyph: 'د' });
    expect(saga.CIMAB2).toMatchObject({ glyph: 'غ' });
    expect(saga.CIMAC1).toMatchObject({ glyph: 'ف' });
    expect(saga.CIMAC2).toMatchObject({ glyph: 'ن' });
    for (const l of ['CIMAA1', 'CIMAA2', 'CIMAB1', 'CIMAB2', 'CIMAC1', 'CIMAC2']) expect(Object.keys(saga[l].chapters)).toHaveLength(9);
  });
});
