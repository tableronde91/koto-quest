import request from 'supertest';
import { createHash } from 'crypto';
import { Agent, Ctx, createTestApp, resetUsers, signUp } from './helpers';
import { GoogleService, type GoogleProfile } from '../src/auth/google.service';
import { config } from '../src/config';

describe('Authentification et sessions', () => {
  let ctx: Ctx;
  beforeAll(async () => {
    ctx = await createTestApp();
    await resetUsers(ctx.prisma);
  });
  afterEach(() => ctx.clock.reset());
  afterAll(() => ctx.app.close());

  it('inscrit un utilisateur avec un cookie httpOnly et le reconnaît', async () => {
    const agent = request.agent(ctx.app.getHttpServer());
    const res = await agent.post('/api/auth/register').send({ email: 'Alice@Test.local ', password: 'secret1234', displayName: 'Alice' }).expect(201);
    const cookie = String(res.headers['set-cookie']);
    expect(cookie).toMatch(/koto_session=/);
    expect(cookie).toMatch(/HttpOnly/i);
    expect(cookie).toMatch(/SameSite=Lax/i);
    const me = await agent.get('/api/me').expect(200);
    expect(me.body).toMatchObject({ email: 'alice@test.local', displayName: 'Alice', onboarded: false });
    expect(me.body.passwordHash).toBeUndefined();
  });

  it('refuse un e-mail déjà utilisé, des données invalides et des champs inattendus', async () => {
    const http = request(ctx.app.getHttpServer());
    await http.post('/api/auth/register').send({ email: 'alice@test.local', password: 'secret1234', displayName: 'A' }).expect(409);
    const bad = await http.post('/api/auth/register').send({ email: 'pas-un-email', password: 'court', displayName: '' }).expect(400);
    expect(JSON.stringify(bad.body.message)).toMatch(/e-mail invalide/);
    await http.post('/api/auth/register').send({ email: 'x@test.local', password: 'secret1234', displayName: 'X', isAdmin: true }).expect(400);
  });

  it('connecte avec le bon mot de passe uniquement', async () => {
    const http = request(ctx.app.getHttpServer());
    await http.post('/api/auth/login').send({ email: 'alice@test.local', password: 'mauvais!!' }).expect(401);
    await http.post('/api/auth/login').send({ email: 'inconnu@test.local', password: 'mauvais!!' }).expect(401);
    await http.post('/api/auth/login').send({ email: 'alice@test.local', password: 'secret1234' }).expect(200);
  });

  it('protège les routes et révoque la session à la déconnexion', async () => {
    await request(ctx.app.getHttpServer()).get('/api/dashboard').expect(401);
    const { agent } = await signUp(ctx.app);
    await agent.get('/api/dashboard').expect(200);
    await agent.post('/api/auth/logout').expect(204);
    await agent.get('/api/dashboard').expect(401);
  });

  it('expire les sessions après leur durée de vie', async () => {
    const { agent } = await signUp(ctx.app);
    ctx.clock.advance(31 * 86_400_000);
    await agent.get('/api/me').expect(401);
  });

  it('réinitialise le mot de passe via un lien à usage unique et révoque les sessions', async () => {
    const { agent, email } = await signUp(ctx.app);
    const http = request(ctx.app.getHttpServer());
    const r = await http.post('/api/auth/forgot-password').send({ email }).expect(200);
    // Même réponse pour une adresse inconnue : pas d'énumération des comptes.
    const r2 = await http.post('/api/auth/forgot-password').send({ email: 'nobody@test.local' }).expect(200);
    expect(r2.body).toEqual(r.body);
    const mail = ctx.mail.outbox.filter((m) => m.to === email).pop()!;
    const token = /token=([\w-]+)/.exec(mail.body)![1];
    await http.post('/api/auth/reset-password').send({ token, password: 'nouveau-mdp-42' }).expect(200);
    await http.post('/api/auth/reset-password').send({ token, password: 'encore-un-42' }).expect(400);
    await agent.get('/api/me').expect(401);
    await http.post('/api/auth/login').send({ email, password: 'nouveau-mdp-42' }).expect(200);
  });

  it('enregistre l’onboarding, le rythme de rappels choisi et le fuseau horaire', async () => {
    const { agent } = await signUp(ctx.app, { onboard: false });
    const me = await agent
      .put('/api/me/onboarding')
      .send({ selfLevel: 'kana', targetLevel: 'N5', examDate: '2027-07-05', minutesPerDay: 45, difficultAreas: ['kanji', 'listening'], reminderMode: 'intense', timezone: 'Asia/Tokyo' })
      .expect(200);
    expect(me.body).toMatchObject({ onboarded: true, preferences: { selfLevel: 'kana', minutesPerDay: 45, timezone: 'Asia/Tokyo', examDate: '2027-07-05' } });
    const notif = await agent.get('/api/notifications/preferences').expect(200);
    expect(notif.body).toMatchObject({ mode: 'intense', consent: false, enabled: false });
    await agent.put('/api/me/preferences').send({ timezone: 'Mars/Olympus' }).expect(400);
  });
});

describe('Session de l’application mobile (jeton Bearer)', () => {
  let ctx: Ctx;
  beforeAll(async () => {
    ctx = await createTestApp();
  });
  afterAll(() => ctx.app.close());

  it('renvoie un jeton (sans cookie) au client mobile, accepté en Authorization Bearer, révoqué à la déconnexion', async () => {
    const http = request(ctx.app.getHttpServer());
    const email = `mobile${Date.now()}@test.local`;
    await http.post('/api/auth/register').send({ email, password: 'motdepasse123', displayName: 'Mobile' }).expect(201);
    const login = await http.post('/api/auth/login').set('X-Koto-Client', 'mobile').send({ email, password: 'motdepasse123' }).expect(200);
    expect(login.headers['set-cookie']).toBeUndefined();
    expect(typeof login.body.token).toBe('string');
    const me = await http.get('/api/me').set('Authorization', `Bearer ${login.body.token}`).expect(200);
    expect(me.body.email).toBe(email);
    await http.get('/api/me').set('Authorization', 'Bearer faux-jeton').expect(401);
    await http.post('/api/auth/logout').set('Authorization', `Bearer ${login.body.token}`).expect(204);
    await http.get('/api/me').set('Authorization', `Bearer ${login.body.token}`).expect(401);
  });

  it('le navigateur ne reçoit jamais le jeton dans la réponse', async () => {
    const http = request(ctx.app.getHttpServer());
    const email = `web${Date.now()}@test.local`;
    const reg = await http.post('/api/auth/register').send({ email, password: 'motdepasse123', displayName: 'Web' }).expect(201);
    expect(reg.body.token).toBeUndefined();
    expect(reg.headers['set-cookie']).toBeDefined();
  });

  // ───────────────────────────── Adresse vérifiée, changement d'adresse, Google ─────────────────────────────

  const codeFor = (to: string) => /: (\d{6})/.exec(ctx.mail.outbox.filter((m) => m.to === to).pop()!.body)![1];

  it('vérifie l’adresse par un code à 6 chiffres envoyé à l’inscription (cinq essais, quinze minutes)', async () => {
    const { agent, email } = await signUp(ctx.app);
    expect((await agent.get('/api/me').expect(200)).body).toMatchObject({ emailVerified: false, googleLinked: false, hasPassword: true });
    const code = codeFor(email);
    const wrong = code === '000000' ? '111111' : '000000';
    await agent.post('/api/auth/email/verify').send({ code: 'abc' }).expect(400);
    await agent.post('/api/auth/email/verify').send({ code: wrong }).expect(400);
    await agent.post('/api/auth/email/verify').send({ code }).expect(200);
    expect((await agent.get('/api/me').expect(200)).body.emailVerified).toBe(true);
    // Un code ne sert qu'une fois, et une adresse déjà vérifiée n'en redemande pas.
    await agent.post('/api/auth/email/verify').send({ code }).expect(400);
    await agent.post('/api/auth/email/send-code').expect(400);
    // Sans session : rien.
    await request(ctx.app.getHttpServer()).post('/api/auth/email/verify').send({ code }).expect(401);
  });

  it('bloque un code après cinq erreurs ou quinze minutes, et limite les renvois à un par minute', async () => {
    const { agent, email } = await signUp(ctx.app);
    const code = codeFor(email);
    const wrong = code === '000000' ? '111111' : '000000';
    await agent.post('/api/auth/email/send-code').expect(429);
    for (let i = 0; i < 5; i++) await agent.post('/api/auth/email/verify').send({ code: wrong }).expect(400);
    await agent.post('/api/auth/email/verify').send({ code }).expect(400);
    ctx.clock.advance(61_000);
    await agent.post('/api/auth/email/send-code').expect(200);
    const fresh = codeFor(email);
    ctx.clock.advance(16 * 60_000);
    await agent.post('/api/auth/email/verify').send({ code: fresh }).expect(400);
    await agent.post('/api/auth/email/send-code').expect(200);
    await agent.post('/api/auth/email/verify').send({ code: codeFor(email) }).expect(200);
  });

  it('change d’adresse : mot de passe redemandé, code envoyé à la nouvelle adresse, ancienne adresse prévenue', async () => {
    const { agent, email } = await signUp(ctx.app);
    const other = await signUp(ctx.app);
    const next = `nouvelle${Date.now()}@test.local`;
    await agent.post('/api/auth/email/change').send({ email: next, password: 'mauvais-mdp' }).expect(401);
    ctx.clock.advance(61_000);
    await agent.post('/api/auth/email/change').send({ email: other.email, password: 'motdepasse123' }).expect(409);
    await agent.post('/api/auth/email/change').send({ email: next.toUpperCase(), password: 'motdepasse123' }).expect(200);
    // Tant que le code n'est pas saisi, rien ne change.
    expect((await agent.get('/api/me').expect(200)).body).toMatchObject({ email, emailVerified: false });
    await agent.post('/api/auth/email/verify').send({ code: codeFor(next) }).expect(200);
    expect((await agent.get('/api/me').expect(200)).body).toMatchObject({ email: next, emailVerified: true });
    expect(ctx.mail.outbox.filter((m) => m.to === email).pop()!.body).toContain(next);
    const http = request(ctx.app.getHttpServer());
    await http.post('/api/auth/login').send({ email, password: 'motdepasse123' }).expect(401);
    await http.post('/api/auth/login').send({ email: next, password: 'motdepasse123' }).expect(200);
  });

  describe('connexion avec Google', () => {
    let google: GoogleService;
    const profile = (over: Partial<GoogleProfile> = {}): GoogleProfile => ({ sub: `sub-${Date.now()}-${Math.random()}`, email: `g${Date.now()}${Math.floor(Math.random() * 1e6)}@gmail.test`, emailVerified: true, name: 'Gina Google', ...over });
    /** Aller-retour complet : départ (cookie d'état), puis retour de Google avec le bon état. */
    async function roundTrip(agent: Agent, p: GoogleProfile | null, link = false) {
      const start = await agent.get(`/api/auth/google/start${link ? '?link=1' : ''}`).expect(302);
      const state = new URL(start.headers.location).searchParams.get('state')!;
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(p);
      return agent.get(`/api/auth/google/callback?code=abc&state=${state}`).expect(302);
    }

    beforeAll(() => {
      google = ctx.app.get(GoogleService);
      config.google.clientId = 'client-test.apps.googleusercontent.com';
      config.google.clientSecret = 'secret-test';
    });
    afterAll(() => {
      config.google.clientId = '';
      config.google.clientSecret = '';
    });

    it('n’est proposée que si le serveur est configuré, et envoie chez Google avec un état protégé', async () => {
      const http = request(ctx.app.getHttpServer());
      expect((await http.get('/api/auth/providers').expect(200)).body).toEqual({ google: true, email: true });
      const start = await http.get('/api/auth/google/start').expect(302);
      const url = new URL(start.headers.location);
      expect(url.origin + url.pathname).toBe('https://accounts.google.com/o/oauth2/v2/auth');
      expect(url.searchParams.get('client_id')).toBe('client-test.apps.googleusercontent.com');
      expect(url.searchParams.get('redirect_uri')).toMatch(/\/api\/auth\/google\/callback$/);
      expect(url.searchParams.get('scope')).toBe('openid email profile');
      expect(String(start.headers['set-cookie'])).toMatch(/koto_oauth=.*HttpOnly/i);
      // Retour sans le cookie d'état, ou avec un état qui ne correspond pas : refusé sans appeler Google.
      const spy = jest.spyOn(google, 'exchange');
      expect((await http.get('/api/auth/google/callback?code=abc&state=xyz').expect(302)).headers.location).toMatch(/google=failed/);
      const agent = request.agent(ctx.app.getHttpServer());
      await agent.get('/api/auth/google/start').expect(302);
      expect((await agent.get('/api/auth/google/callback?code=abc&state=faux').expect(302)).headers.location).toMatch(/google=failed/);
      expect(spy).not.toHaveBeenCalled();
      spy.mockRestore();
    });

    it('crée un compte sans mot de passe, déjà vérifié, puis le retrouve par son identifiant Google', async () => {
      const p = profile();
      const agent = request.agent(ctx.app.getHttpServer());
      const back = await roundTrip(agent, p);
      expect(back.headers.location).not.toMatch(/google=/);
      expect(String(back.headers['set-cookie'])).toMatch(/koto_session=.*HttpOnly/i);
      const me = (await agent.get('/api/me').expect(200)).body;
      expect(me).toMatchObject({ email: p.email, displayName: 'Gina Google', emailVerified: true, googleLinked: true, hasPassword: false });
      // Pas de mot de passe : la connexion classique échoue, et Google ne peut pas être détaché.
      await request(ctx.app.getHttpServer()).post('/api/auth/login').send({ email: p.email, password: '!' }).expect(401);
      await agent.delete('/api/auth/google').expect(400);
      // Deuxième appareil : même identifiant Google, même compte (même si l'adresse Google a changé entre-temps).
      const again = request.agent(ctx.app.getHttpServer());
      await roundTrip(again, { ...p, email: 'autre-adresse@gmail.test' });
      expect((await again.get('/api/me').expect(200)).body).toMatchObject({ id: me.id, email: p.email });
    });

    it('ne relie pas en silence un compte dont l’adresse n’a jamais été vérifiée', async () => {
      const { agent, email } = await signUp(ctx.app);
      const visitor = request.agent(ctx.app.getHttpServer());
      const p = profile({ email });
      expect((await roundTrip(visitor, p)).headers.location).toMatch(/google=link_required/);
      await visitor.get('/api/me').expect(401);
      // Une adresse que Google lui-même ne garantit pas ne crée ni ne relie rien.
      expect((await roundTrip(visitor, profile({ emailVerified: false }))).headers.location).toMatch(/google=unverified/);
      expect((await roundTrip(visitor, null)).headers.location).toMatch(/google=failed/);
      // Une fois l'adresse vérifiée par code, Google est relié automatiquement.
      await agent.post('/api/auth/email/verify').send({ code: codeFor(email) }).expect(200);
      expect((await roundTrip(visitor, p)).headers.location).not.toMatch(/google=/);
      expect((await visitor.get('/api/me').expect(200)).body).toMatchObject({ email, googleLinked: true, hasPassword: true });
    });

    it('relie Google depuis le profil (ce qui vérifie l’adresse si c’est la même), puis le détache', async () => {
      const { agent, email } = await signUp(ctx.app);
      const p = profile({ email });
      expect((await roundTrip(agent, p, true)).headers.location).toMatch(/\/profile\?google=linked$/);
      expect((await agent.get('/api/me').expect(200)).body).toMatchObject({ emailVerified: true, googleLinked: true });
      // Le même compte Google ne peut pas être relié à un deuxième compte.
      const second = await signUp(ctx.app);
      expect((await roundTrip(second.agent, p, true)).headers.location).toMatch(/google=taken/);
      expect((await second.agent.get('/api/me').expect(200)).body.googleLinked).toBe(false);
      // Relier exige d'être connecté.
      expect((await request(ctx.app.getHttpServer()).get('/api/auth/google/start?link=1').expect(302)).headers.location).toMatch(/google=failed/);
      await agent.delete('/api/auth/google').expect(204);
      expect((await agent.get('/api/me').expect(200)).body).toMatchObject({ googleLinked: false, emailVerified: true });
    });

    it('application mobile : le navigateur rapporte un ticket à usage unique, échangé contre un jeton avec le secret de l’appli', async () => {
      const verifier = 'secret-garde-par-l-appli-0123456789';
      const challenge = createHash('sha256').update(verifier).digest('hex');
      const p = profile();
      const browser = request.agent(ctx.app.getHttpServer());
      const start = await browser.get(`/api/auth/google/start?app=${challenge}`).expect(302);
      const state = new URL(start.headers.location).searchParams.get('state')!;
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(p);
      const back = await browser.get(`/api/auth/google/callback?code=abc&state=${state}`).expect(302);
      // Retour dans l'appli par son schéma d'adresse, sans cookie de session ni jeton dans l'adresse.
      expect(back.headers.location).toMatch(/^kotoquest:\/\/auth\?ticket=[\w-]+$/);
      expect(String(back.headers['set-cookie'] ?? '')).not.toMatch(/koto_session/);
      const ticket = new URL(back.headers.location).searchParams.get('ticket')!;
      const appClient = () => request(ctx.app.getHttpServer()).post('/api/auth/google/ticket').set('X-Koto-Client', 'mobile');
      // Sans le bon secret, le ticket est refusé… et consommé : il ne peut plus servir.
      await appClient().send({ ticket, verifier: 'un-autre-secret-0123456789abcdef' }).expect(401);
      await appClient().send({ ticket, verifier }).expect(401);
      // Nouveau passage : cette fois l'appli présente le bon secret.
      const start2 = await browser.get(`/api/auth/google/start?app=${challenge}`).expect(302);
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(p);
      const back2 = await browser.get(`/api/auth/google/callback?code=abc&state=${new URL(start2.headers.location).searchParams.get('state')}`).expect(302);
      const ticket2 = new URL(back2.headers.location).searchParams.get('ticket')!;
      const session = await appClient().send({ ticket: ticket2, verifier }).expect(200);
      expect(session.body.token).toEqual(expect.any(String));
      const me = await request(ctx.app.getHttpServer()).get('/api/me').set('Authorization', `Bearer ${session.body.token}`).expect(200);
      expect(me.body).toMatchObject({ email: p.email, googleLinked: true, emailVerified: true });
      await appClient().send({ ticket: ticket2, verifier }).expect(401);
      // Un ticket périmé (plus de 2 minutes) est refusé ; une empreinte mal formée aussi, dès le départ.
      const start3 = await browser.get(`/api/auth/google/start?app=${challenge}`).expect(302);
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(p);
      const back3 = await browser.get(`/api/auth/google/callback?code=abc&state=${new URL(start3.headers.location).searchParams.get('state')}`).expect(302);
      ctx.clock.advance(121_000);
      await appClient().send({ ticket: new URL(back3.headers.location).searchParams.get('ticket'), verifier }).expect(401);
      expect((await browser.get('/api/auth/google/start?app=pas-une-empreinte').expect(302)).headers.location).toBe('kotoquest://auth?google=failed');
      // Les refus reviennent aussi dans l'appli, avec leur raison.
      const start4 = await browser.get(`/api/auth/google/start?app=${challenge}`).expect(302);
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(profile({ emailVerified: false }));
      expect((await browser.get(`/api/auth/google/callback?code=abc&state=${new URL(start4.headers.location).searchParams.get('state')}`).expect(302)).headers.location).toBe('kotoquest://auth?google=unverified');
    });

    it('application mobile : relie Google au compte connecté grâce à un ticket obtenu avec la session', async () => {
      const http = request(ctx.app.getHttpServer());
      const email = `mobile${Date.now()}@test.local`;
      const reg = await http.post('/api/auth/register').set('X-Koto-Client', 'mobile').send({ email, password: 'motdepasse123', displayName: 'Mobile' }).expect(201);
      const bearer = { Authorization: `Bearer ${reg.body.token}` };
      await http.post('/api/auth/google/link-ticket').expect(401);
      const { ticket } = (await http.post('/api/auth/google/link-ticket').set(bearer).expect(200)).body;
      const challenge = 'a'.repeat(64);
      const browser = request.agent(ctx.app.getHttpServer());
      const start = await browser.get(`/api/auth/google/start?app=${challenge}&link=${ticket}`).expect(302);
      expect(new URL(start.headers.location).hostname).toBe('accounts.google.com');
      jest.spyOn(google, 'exchange').mockResolvedValueOnce(profile({ email }));
      const back = await browser.get(`/api/auth/google/callback?code=abc&state=${new URL(start.headers.location).searchParams.get('state')}`).expect(302);
      expect(back.headers.location).toBe('kotoquest://auth?google=linked');
      expect((await http.get('/api/me').set(bearer).expect(200)).body).toMatchObject({ googleLinked: true, emailVerified: true });
      // Le ticket de liaison ne sert qu'une fois, et un ticket inventé ne relie rien.
      expect((await browser.get(`/api/auth/google/start?app=${challenge}&link=${ticket}`).expect(302)).headers.location).toBe('kotoquest://auth?google=failed');
      expect((await browser.get(`/api/auth/google/start?app=${challenge}&link=ticket-invente-0123456789`).expect(302)).headers.location).toBe('kotoquest://auth?google=failed');
    });

    it('lit le jeton Google : destinataire, émetteur, péremption et nonce sont contrôlés', () => {
      const token = (claims: Record<string, unknown>) => `x.${Buffer.from(JSON.stringify(claims)).toString('base64url')}.y`;
      const ok = { iss: 'https://accounts.google.com', aud: config.google.clientId, nonce: 'n1', exp: 2_000_000_000, sub: '42', email: 'Jo@Gmail.test', email_verified: true, name: 'Jo' };
      expect(google.readIdToken(token(ok), 'n1', 1_000_000_000_000)).toEqual({ sub: '42', email: 'jo@gmail.test', emailVerified: true, name: 'Jo' });
      expect(google.readIdToken(token({ ...ok, aud: 'un-autre-client' }), 'n1', 1_000_000_000_000)).toBeNull();
      expect(google.readIdToken(token({ ...ok, iss: 'https://evil.example' }), 'n1', 1_000_000_000_000)).toBeNull();
      expect(google.readIdToken(token(ok), 'autre-nonce', 1_000_000_000_000)).toBeNull();
      expect(google.readIdToken(token(ok), 'n1', 2_000_000_000_001)).toBeNull();
      expect(google.readIdToken('pas-un-jeton', 'n1')).toBeNull();
    });
  });
});
