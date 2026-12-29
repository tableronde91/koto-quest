import request from 'supertest';
import { readFileSync } from 'fs';
import { resolve } from 'path';
import { isVerbatim, plainText } from '@koto/learning-engine';
import { Ctx, completeFirstLesson, correctAnswer, createTestApp, resetUsers } from './helpers';

/** Français (DELF et DALF) : une huitième langue, expliquée en anglais, avec son parcours, ses expressions, ses contes et son examen. */
const content = (p: string) => JSON.parse(readFileSync(resolve(__dirname, '../../../content', p), 'utf8'));

async function signUpFrench(ctx: Ctx) {
  const agent = request.agent(ctx.app.getHttpServer());
  await agent.post('/api/auth/register').send({ email: `fr${Date.now()}${Math.random()}@test.local`, password: 'motdepasse123', displayName: 'Tom' }).expect(201);
  const me = (await agent.put('/api/me/onboarding').send({ selfLevel: 'beginner', targetLevel: 'DELFA1', studyLanguage: 'fr', minutesPerDay: 20, difficultAreas: [], reminderMode: 'normal' }).expect(200)).body;
  return { agent, me };
}

describe('Français : préparer le DELF', () => {
  let ctx: Ctx;
  beforeAll(async () => {
    ctx = await createTestApp();
    await resetUsers(ctx.prisma);
  });
  afterAll(() => ctx.app.close());

  it('onboarding en français : parcours DELF A1, première île ouverte, niveaux français seulement', async () => {
    const { agent, me } = await signUpFrench(ctx);
    expect(me.preferences).toMatchObject({ studyLanguage: 'fr', targetLevel: 'DELFA1' });
    const path = (await agent.get('/api/path/DELFA1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DELFA1', region: 'Val de Loire' });
    expect(path.levels.map((l: any) => l.code)).toEqual(['DELFA1', 'DELFA2', 'DELFB1', 'DELFB2', 'DALFC1', 'DALFC2']);
    expect(path.worlds).toHaveLength(9);
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['À', 'Ê', 'È', 'Œ', 'Â', 'Ô', 'Î', 'Û']);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'delfa1-final', exam: { slug: 'delfa1-official' } });
    expect(path.worlds[0].chapters[0].lessons[0]).toMatchObject({ slug: 'fr-bonjour', status: 'available' });
    const dash = (await agent.get('/api/dashboard').expect(200)).body;
    expect(dash).toMatchObject({ targetLevel: 'DELFA1', nextLesson: { slug: 'fr-bonjour' } });
    // Changer de langue retrouve son niveau ; revenir au français aussi
    await agent.put('/api/me/preferences').send({ studyLanguage: 'de' }).expect(200);
    const back = (await agent.put('/api/me/preferences').send({ studyLanguage: 'fr' }).expect(200)).body;
    expect(back.preferences).toMatchObject({ studyLanguage: 'fr', targetLevel: 'DELFA1' });
  });

  it('pas d’écriture à apprendre ; expressions, contes, jeux et atelier en français', async () => {
    const { agent } = await signUpFrench(ctx);
    expect((await agent.get('/api/characters').expect(200)).body.sections).toEqual([]);

    const expr = (await agent.get('/api/expressions').expect(200)).body;
    expect(expr.themes.map((t: any) => t.slug)).toEqual(['fr-politesse', 'fr-quotidien', 'fr-images', 'fr-proverbes']);
    const s = (await agent.post('/api/expressions/practice').send({ theme: 'fr-proverbes' }).expect(201)).body;
    expect(s.questions.length).toBeGreaterThan(5);

    const reading = (await agent.get('/api/reading').expect(200)).body;
    expect(reading.stories.map((x: any) => x.slug)).toEqual(['petit-chaperon-rouge', 'le-chat-botte', 'les-fees', 'cendrillon', 'petit-poucet', 'barbe-bleue', 'riquet-a-la-houppe', 'belle-au-bois-dormant', 'peau-d-ane', 'souhaits-ridicules', 'la-belle-et-la-bete', 'l-oiseau-bleu', 'la-chatte-blanche', 'l-adroite-princesse', 'la-biche-au-bois', 'micromegas', 'la-chienne-de-la-reine', 'le-prince-cheri', 'jeannot-et-colin', 'la-venus-d-ille', 'la-fee-aux-gros-yeux', 'la-chevre-de-monsieur-seguin', 'l-homme-a-la-cervelle-d-or']);
    await agent.get('/api/reading/chapters/suesser-brei-1').expect(404);
    const ch = content('reading/stories.json').stories.find((x: any) => x.slug === 'les-fees').chapters[0];
    const r = (await agent.post('/api/reading/chapters/les-fees-1/complete').send({ answers: ch.questions.map((q: any) => q.answer) }).expect(201)).body;
    expect(r).toMatchObject({ firstTime: true, correct: ch.questions.length, next: { slug: 'les-fees-2' } });

    const games = (await agent.get('/api/games').expect(200)).body.games;
    expect(games.map((g: any) => g.id)).toEqual(['word-rush', 'speed', 'listening']);

    const drills = (await agent.get('/api/jlpt/drills').expect(200)).body.drills;
    expect(drills.map((d: any) => [d.part, plainText(d.jpTitle)])).toEqual([['grammar', 'Compréhension des écrits'], ['listening', 'Compréhension de l’oral']]);

    const slugs = (await agent.get('/api/achievements').expect(200)).body.achievements.map((a: any) => a.slug);
    expect(slugs).toEqual(expect.arrayContaining(['fr-bosses-8', 'delf-passed', 'fr-tales-10']));
    expect(slugs).not.toContain('goethe-passed');
  });

  it('une leçon se joue en français, sans mélanger les langues dans les révisions', async () => {
    const { agent } = await signUpFrench(ctx);
    const { start } = await completeFirstLesson(ctx, agent, 'fr-bonjour');
    expect(start.questions.some((q: any) => q.display?.jp === 'merci' || q.choices?.map(plainText).includes('merci'))).toBe(true);
    // Les mots montrés en français dans les choix gardent leur repère « à ne pas traduire »
    const reverse = start.questions.filter((q: any) => q.type === 'reverse_choice');
    expect(reverse.length).toBeGreaterThan(0);
    for (const q of reverse) {
      expect(q.prompt).toContain('en français');
      expect(q.choices.every(isVerbatim)).toBe(true);
    }
    const userId = (await agent.get('/api/me').expect(200)).body.id;
    expect(await ctx.prisma.reviewCard.count({ where: { userId, item: { levelCode: 'DELFA1' } } })).toBeGreaterThanOrEqual(6);
    expect(await ctx.prisma.reviewCard.count({ where: { userId, item: { levelCode: { not: 'DELFA1' } } } })).toBe(0);
    const games = (await agent.get('/api/games').expect(200)).body.games;
    expect(games[0]).toMatchObject({ id: 'word-rush', available: true });
  });

  it('examen blanc DELF A1 : 20 + 20 + 5 questions en 80 minutes, réussite à 50 % et 20 % par épreuve', async () => {
    const { agent } = await signUpFrench(ctx);
    const exam = (await agent.post('/api/exams/delfa1-official/start').expect(201)).body;
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(80);
    expect(exam.questions.filter((q: any) => q.type === 'listening_choice')).toHaveLength(20);
    const answers: Record<string, unknown> = {};
    for (const q of exam.questions) answers[q.id] = await correctAnswer(ctx.prisma, q.id);
    const result = (await agent.post('/api/exams/delfa1-official/submit').send({ sessionId: exam.sessionId, answers }).expect(200)).body;
    expect(result).toMatchObject({ passed: true, percent: 100, passPercent: 50, sectionMinPercent: 20 });

    // Rien de juste à l'oral : 25 sur 45, soit 56 %, mais l'épreuve est sous les 20 % éliminatoires
    const exam2 = (await agent.post('/api/exams/delfa1-official/start').expect(201)).body;
    const answers2: Record<string, unknown> = {};
    for (const q of exam2.questions) answers2[q.id] = q.type === 'listening_choice' ? '—' : await correctAnswer(ctx.prisma, q.id);
    const fail = (await agent.post('/api/exams/delfa1-official/submit').send({ sessionId: exam2.sessionId, answers: answers2 }).expect(200)).body;
    expect(fail).toMatchObject({ passed: false, percent: 56 });
  });

  it('DELF A2 : 24 leçons, huit gardiens et un examen blanc de 45 questions en 100 minutes', async () => {
    const { agent } = await signUpFrench(ctx);
    const path = (await agent.get('/api/path/DELFA2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DELFA2', region: 'Versailles' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['à', 'è', 'ê', 'œ', 'â', 'ô', 'î', 'û']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'delfa2-final', exam: { slug: 'delfa2-official' } });
    const exam = (await agent.post('/api/exams/delfa2-official/start').expect(201)).body;
    expect(content('exams/delfa2.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThanOrEqual(70);
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(100);
  });

  it('DELF B1 : 24 leçons, huit gardiens et un examen blanc de 45 questions en 115 minutes', async () => {
    const { agent } = await signUpFrench(ctx);
    const path = (await agent.get('/api/path/DELFB1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DELFB1', region: 'Provinces de France' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['ë', 'ï', 'ù', 'ÿ', 'æ', 'Ë', 'Ù', 'Ï']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'delfb1-final', exam: { slug: 'delfb1-official' } });
    const exam = (await agent.post('/api/exams/delfb1-official/start').expect(201)).body;
    expect(content('exams/delfb1.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThanOrEqual(60);
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(115);
  });

  it('DELF B2 : 24 leçons, huit gardiens et un examen blanc de 45 questions en 150 minutes', async () => {
    const { agent } = await signUpFrench(ctx);
    const path = (await agent.get('/api/path/DELFB2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DELFB2', region: 'Paris des salons' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['&', ';', '…', '±', 'Ÿ', '=', '%', '“']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'delfb2-final', exam: { slug: 'delfb2-official' } });
    const exam = (await agent.post('/api/exams/delfb2-official/start').expect(201)).body;
    expect(content('exams/delfb2.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThanOrEqual(60);
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(150);
  });

  it('DALF C1 : 24 leçons, huit gardiens et un examen blanc de 45 questions en 240 minutes', async () => {
    const { agent } = await signUpFrench(ctx);
    const path = (await agent.get('/api/path/DALFC1').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DALFC1', region: 'Paris des Lumières' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['∞', '÷', '≈', '√', '≠', '½', '↑', '№']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'dalfc1-final', exam: { slug: 'dalfc1-official' } });
    const exam = (await agent.post('/api/exams/dalfc1-official/start').expect(201)).body;
    expect(content('exams/dalfc1.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThanOrEqual(60);
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(240);
  });

  it('DALF C2 : 24 leçons, huit gardiens et un examen blanc de 45 questions en 240 minutes', async () => {
    const { agent } = await signUpFrench(ctx);
    const path = (await agent.get('/api/path/DALFC2').expect(200)).body;
    expect(path.level).toMatchObject({ code: 'DALFC2', region: 'Paris romantique' });
    expect(path.worlds.slice(0, 8).map((w: any) => w.boss.glyph)).toEqual(['∂', '∴', '∆', '@', 'µ', '⌂', '♩', '◐']);
    expect(path.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons))).toHaveLength(24);
    expect(path.worlds.at(-1)).toMatchObject({ slug: 'dalfc2-final', exam: { slug: 'dalfc2-official' } });
    const exam = (await agent.post('/api/exams/dalfc2-official/start').expect(201)).body;
    expect(content('exams/dalfc2.json').parts.flatMap((p: any) => p.questions).length).toBeGreaterThanOrEqual(60);
    expect(exam.questions).toHaveLength(45);
    expect(exam.exam.durationMin).toBe(240);
  });

  it('contenu : aucun sens en double, dessins de gardiens et saga présents', () => {
    const meanings: string[] = [];
    const boss = readFileSync(resolve(__dirname, '../../web/src/components/BossCreature.tsx'), 'utf8');
    for (const [code, glyph] of [['DELFA1', 'É'], ['DELFA2', 'Ç'], ['DELFB1', 'Æ'], ['DELFB2', 'Q'], ['DALFC1', 'Œ'], ['DALFC2', 'Ê']] as const) {
      const level = content(`${code.toLowerCase()}/${code.toLowerCase()}.json`);
      const items = level.worlds.flatMap((w: any) => w.chapters.flatMap((c: any) => c.lessons.flatMap((l: any) => l.items)));
      expect(items.length).toBeGreaterThan(200);
      meanings.push(...items.map((i: any) => i.meaning));
      const saga = content('story/story.json').levels[code];
      expect(saga).toMatchObject({ glyph });
      expect(Object.keys(saga.chapters)).toEqual(level.worlds.map((w: any) => w.slug));
      for (const w of level.worlds) if (w.boss) expect(boss).toMatch(new RegExp(`^  '?${w.boss.glyph}'?: \\{`, 'm'));
    }
    expect(new Set(meanings).size).toBe(meanings.length);
  });
});
