import { Page, expect, test } from '@playwright/test';

async function answerUntil(page: Page, end: RegExp) {
  for (let guard = 0; guard < 80; guard++) {
    if (await page.getByRole('heading', { name: end }).isVisible().catch(() => false)) return;
    const q = page.getByTestId('question').last();
    if (!(await q.isVisible().catch(() => false))) {
      await page.waitForTimeout(250);
      continue;
    }
    const verify = q.getByRole('button', { name: 'Vérifier' });
    // Remise en ordre : on pose les morceaux dans l'ordre affiché ; association : on remplit ligne à ligne.
    // Repère d'étape : l'intitulé de la barre de progression (« Question n sur m ») et le titre de la séance.
    const stepOf = async () => `${await page.getByRole('progressbar').first().getAttribute('aria-label').catch(() => '')}|${await page.getByText('Mini-révision').count()}`;
    const before = await stepOf();
    const right = q.getByTestId('match-right');
    if ((await right.count()) > 0) {
      for (let k = 0; k < (await right.count()); k++) await right.nth(k).click();
      await verify.click();
    } else if (await verify.isVisible().catch(() => false)) {
      for (let k = 0; k < 12 && (await verify.isDisabled().catch(() => false)); k++) {
        const chips = q.getByRole('button').filter({ hasNotText: /Vérifier|Continuer|Terminer|Écouter/ });
        await chips.nth(Math.min(k, (await chips.count()) - 1)).click();
      }
      await verify.click();
    } else {
      await q.getByRole('button').filter({ hasNotText: /Écouter|🔊/ }).first().click();
    }
    const next = page.getByRole('button', { name: /^(Continuer|Terminer)$/ });
    await expect(next).toBeVisible();
    await next.click();
    await expect.poll(async () => (await page.getByRole('heading', { name: end }).isVisible().catch(() => false)) || (await stepOf()) !== before).toBe(true);
  }
  throw new Error('séance non terminée');
}

test('appli mobile : inscription, profil, leçon complète, révisions, rappels, déconnexion', async ({ page }) => {
  test.setTimeout(200_000);
  const email = `mobile${Date.now()}@test.local`;
  await page.goto('/');
  await expect(page.getByRole('heading', { name: 'Koto Quest' })).toBeVisible();
  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  await page.getByLabel('Pseudo').fill('Mobile');
  await page.getByLabel('Adresse e-mail').fill(email);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();

  await expect(page.getByRole('heading', { name: 'Bienvenue dans l’archipel !' })).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  await expect(page.getByRole('heading', { name: 'Prêt·e pour la suite ?' })).toBeVisible();
  // Le jeton est dans le stockage de l'appli, jamais dans un cookie
  expect((await page.context().cookies()).filter((c) => c.name.includes('koto'))).toHaveLength(0);
  // Accueil d'un débutant : guide « Comment ça marche » et test de niveau proposé
  await expect(page.getByTestId('how-it-works')).toBeVisible();
  await expect(page.getByTestId('placement-suggest')).toBeVisible();
  await expect(page.getByRole('tab')).toHaveCount(5);

  await page.getByRole('button', { name: 'Commencer la leçon' }).click();
  await expect(page.getByRole('heading', { name: 'Les voyelles あいうえお' })).toBeVisible();
  await page.getByRole('button', { name: 'Passer aux exercices' }).click();
  await answerUntil(page, /Sans faute|Leçon terminée/);
  await expect(page.getByText(/\+\d+ XP/).filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('button', { name: 'Retour à l’accueil' }).click();
  // Succès vérifié en revenant à l'accueil : bannière « Succès débloqué »
  await expect(page.getByTestId('achievement-toast')).toBeVisible({ timeout: 10_000 });

  // Parcours : la leçon est terminée, la suivante est ouverte
  await page.getByRole('tab', { name: /Parcours/ }).click();
  await expect(page.getByRole('button', { name: 'Les voyelles あいうえお, terminée' })).toBeVisible();
  // Mode histoire : saga du niveau, chapitre de l'île, et les cinq niveaux
  await expect(page.getByRole('heading', { name: 'N5 : La Voie du samouraï' })).toBeVisible();
  await expect(page.getByRole('heading', { name: /Chapitre 1 · Le premier pinceau/ })).toBeVisible();
  await expect(page.getByText(/Le Kappa garde le gué/).first()).toBeVisible();
  await page.getByRole('tab', { name: /^N4/ }).click();
  await expect(page.getByRole('heading', { name: 'N4 : L’Ombre du ninja' })).toBeVisible();
  await page.getByRole('tab', { name: /^N1/ }).click();
  await expect(page.getByRole('heading', { name: 'N1 : Le Règne du shōgun' })).toBeVisible();

  // Examen blanc depuis l'île finale : chronomètre, réponse, copie rendue, résultat par compétence
  await page.getByRole('button', { name: /Examen blanc : Simulation JLPT N1/ }).click();
  await page.getByRole('button', { name: 'Commencer l’examen' }).click();
  await expect(page.getByRole('timer')).toBeVisible();
  await expect(page.getByText(/80:00|79:5\d/)).toBeVisible(); // N1 au format officiel abrégé
  await page.getByTestId('exam-question').getByRole('radio').first().click();
  await expect(page.getByText('1 réponse sur 35.')).toBeVisible();
  await page.getByRole('button', { name: 'Rendre ma copie maintenant' }).click();
  await page.getByRole('button', { name: 'Confirmer : rendre ma copie' }).click();
  await expect(page.getByRole('heading', { name: 'Pas encore le seuil' })).toBeVisible();
  await expect(page.getByRole('heading', { name: 'Par compétence' })).toBeVisible();
  await page.getByRole('button', { name: 'Retour au parcours' }).click();
  await expect(page.getByText(/Meilleur score : \d+ %/).first()).toBeVisible();
  // Gardien pas encore accessible tant que les leçons de l'île ne sont pas finies
  await expect(page.getByRole('button', { name: /Gardien : Le Sceau Animé, termine les leçons/ })).toBeDisabled();

  // Caractères : grille des hiragana (les voyelles sont vues), fiche d'un caractère, pratique d'un groupe
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await page.getByRole('button', { name: 'Kana et kanji' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Caractères' })).toBeVisible();
  await page.getByRole('button', { name: /^あ, a, / }).click();
  await expect(page.getByTestId('char-sheet')).toBeVisible();
  await page.getByRole('button', { name: 'Fermer' }).click();
  await expect(page.getByTestId('char-sheet')).toHaveCount(0);
  await page.getByRole('button', { name: /^Pratiquer : / }).first().click();
  await answerUntil(page, /Séance terminée/);
  await expect(page.getByText(/bonnes réponses · \+\d+ XP/)).toBeVisible();
  await page.getByRole('button', { name: 'Retour aux caractères' }).click();
  await page.getByRole('tab', { name: 'Kanji' }).click();
  await expect(page.getByTestId('char-group').filter({ visible: true }).first()).toBeVisible();
  // Expressions : recherche, puis un thème à pratiquer (on quitte après la première question)
  await page.getByRole('tab', { name: 'Expressions' }).click();
  await page.getByLabel('Rechercher une expression').fill('merci');
  await expect(page.getByText(/expression\(s\) trouvée\(s\)/)).toBeVisible();
  await expect(page.getByTestId('expression').filter({ visible: true }).first()).toBeVisible();
  await page.getByLabel('Rechercher une expression').fill('');
  await page.getByRole('button', { name: 'Apprendre ces expressions' }).click();
  await expect(page.getByTestId('question').last()).toBeVisible({ timeout: 10_000 });
  await page.getByRole('button', { name: 'Quitter la session' }).click();
  await expect(page.getByRole('heading', { name: 'Caractères' })).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();

  // Lecture : tout est ouvert, liseuse avec traduction au toucher, compréhension
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await page.getByRole('button', { name: 'Lecture', exact: true }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Lecture', exact: true })).toBeVisible();
  await expect(page.getByText('Conseillé aujourd’hui')).toBeVisible();
  await page.getByRole('button', { name: 'Lire le chapitre du jour' }).click();
  await expect(page.getByTestId('reader')).toBeVisible();
  await page.getByTestId('reader').getByRole('button').first().click();
  await expect(page.getByText(/Il était une fois|Autrefois/).first()).toBeVisible();
  for (let k = 0; k < 8; k++) {
    const first = page.getByRole('radio').nth(k * 3);
    if (!(await first.isVisible().catch(() => false))) break;
    await first.click();
  }
  await page.getByRole('button', { name: 'Valider mes réponses' }).click();
  await expect(page.getByText(/bonnes réponses/)).toBeVisible();
  await expect(page.getByText(/\+\d+ XP/).filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('button', { name: 'Tous les contes' }).last().click();
  await expect(page.getByText('Lu aujourd’hui')).toBeVisible();
  // Un chapitre éloigné s'ouvre directement
  await page.getByTestId('story').last().getByRole('link').last().click();
  await expect(page.getByTestId('reader')).toBeVisible();
  await page.getByRole('link', { name: '← Tous les contes' }).click();

  // Mini-jeux : les jeux de kana sont débloqués après la première leçon ; une partie complète d'une minute
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();
  await page.getByRole('tab', { name: /Jouer/ }).click();
  await expect(page.getByRole('heading', { name: 'Mini-jeux' })).toBeVisible();
  await expect(page.getByTestId('game-card')).toHaveCount(4);
  await expect(page.getByRole('button', { name: /^Jouer à Kana Rush/ })).toBeVisible();
  const playable = page.getByRole('button', { name: /^Jouer à / });
  await expect(playable.first()).toBeVisible();
  await playable.first().click();
  await page.getByRole('button', { name: 'C’est parti' }).click();
  await expect(page.getByRole('timer')).toBeVisible({ timeout: 5000 });
  for (let k = 0; k < 6; k++) {
    await page.getByLabel('Réponses').getByRole('button').first().click();
    await page.waitForTimeout(800);
  }
  await expect(page.getByRole('heading', { name: /Nouveau record|Partie terminée/ })).toBeVisible({ timeout: 75_000 });
  await expect(page.getByTestId('final-score')).toBeVisible();
  await page.getByRole('button', { name: 'Autres mini-jeux' }).click();
  await expect(page.getByText(/Record : \d+, 1 partie/)).toBeVisible();

  // Duels : entraînement contre un rōnin, une réponse puis abandon
  await page.getByRole('button', { name: 'Entrer dans le dojo' }).click();
  await expect(page.getByText('TON RANG')).toBeVisible();
  await expect(page.getByTestId('duel-friends').filter({ visible: true })).toBeVisible();
  await page.getByTestId('duel-practice').click();
  await expect(page.getByTestId('duel-arena').filter({ visible: true })).toBeVisible();
  await expect(page.getByTestId('duel-question').filter({ visible: true })).toBeVisible({ timeout: 15_000 });
  await page.getByTestId('duel-choice').filter({ visible: true }).first().click();
  await expect(page.getByText(/Juste ! Coup de|Raté…|pas de réponse|juste en|faux/).filter({ visible: true }).first()).toBeVisible({ timeout: 15_000 });
  await page.getByRole('button', { name: 'Abandonner' }).filter({ visible: true }).first().click();
  await page.getByRole('button', { name: 'Abandonner' }).filter({ visible: true }).last().click();
  await expect(page.getByText('Tu as abandonné.').filter({ visible: true })).toBeVisible({ timeout: 10_000 });
  await page.getByRole('button', { name: 'Retour au dojo' }).filter({ visible: true }).click();
  await page.getByRole('tab', { name: 'Mes duels' }).filter({ visible: true }).click();
  await expect(page.getByText('Défaite').filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();

  // Révisions, profil et réglages
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await page.getByTestId('learn-reviews').filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Révisions' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();

  // Atelier JLPT : les épreuves au format de l'examen
  await page.getByRole('button', { name: 'Atelier JLPT' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Atelier JLPT' }).filter({ visible: true })).toBeVisible();
  await expect(page.getByTestId('drill').filter({ visible: true })).toHaveCount(5);
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();

  // Test de niveau : « Je ne sais pas » au premier monde, le parcours reprend au début
  await page.getByRole('button', { name: 'Test de niveau' }).filter({ visible: true }).click();
  await page.getByRole('button', { name: 'Commencer le test' }).filter({ visible: true }).click();
  await expect(page.getByTestId('exam-question').filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('button', { name: 'Je ne sais pas' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'On commence au début' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('button', { name: 'Voir le parcours' }).filter({ visible: true }).click();
  await page.getByRole('tab', { name: /Profil/ }).click();
  await expect(page.getByRole('heading', { name: 'Profil' }).filter({ visible: true })).toBeVisible();
  await expect(page.getByText(/^Niveau \d+ · objectif JLPT N5$/).filter({ visible: true })).toBeVisible();
  await expect(page.getByTestId('my-code').filter({ visible: true })).toHaveText(/^KQ-/);
  // Niveau visé modifié depuis le profil, enregistré sur le compte
  await page.getByRole('radiogroup', { name: 'Niveau visé' }).filter({ visible: true }).getByRole('radio', { name: 'N4' }).click();
  await expect(page.getByText(/objectif JLPT N4$/).filter({ visible: true })).toBeVisible();
  await page.getByRole('radiogroup', { name: 'Niveau visé' }).filter({ visible: true }).getByRole('radio', { name: 'N5' }).click();
  await expect(page.getByText(/objectif JLPT N5$/).filter({ visible: true })).toBeVisible();
  // Personnage : apparence enregistrée, boutique
  await page.getByRole('button', { name: 'Personnaliser' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Mon personnage' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('radio', { name: 'Longs' }).filter({ visible: true }).click();
  await page.getByRole('button', { name: 'Enregistrer' }).filter({ visible: true }).click();
  await expect(page.getByText('Apparence enregistrée.').filter({ visible: true })).toBeVisible();
  await page.getByRole('tab', { name: 'Boutique' }).filter({ visible: true }).click();
  await expect(page.getByTestId('shop-item').filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();
  // Succès : la première leçon en a débloqué au moins un
  await page.getByRole('button', { name: 'Mes succès' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Succès' }).filter({ visible: true })).toBeVisible();
  await expect(page.getByText(/^[1-9]\d* sur \d+ débloqués$/).filter({ visible: true })).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();
  // Mon aventure : fiche du héros, compétences, jardin
  await page.getByRole('button', { name: 'Mon aventure' }).filter({ visible: true }).click();
  await expect(page.getByTestId('hero').filter({ visible: true })).toBeVisible();
  await expect(page.getByTestId('skill').filter({ visible: true })).toHaveCount(4);
  await expect(page.getByText('Jardin de la mémoire').filter({ visible: true })).toBeVisible();
  await page.getByRole('button', { name: 'Retour' }).filter({ visible: true }).click();
  await page.getByRole('button', { name: 'Réglages' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Réglages' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('switch', { name: 'Recevoir les rappels' }).click();
  await expect(page.getByText(/Rappels enregistrés/).filter({ visible: true })).toBeVisible();
  await expect(page.getByText(/Créneaux du jour/).filter({ visible: true })).toBeVisible();

  // Anglais : interface, données de l'API et récit traduits ; retour au français
  await page.getByRole('radio', { name: 'English', exact: true }).click();
  await expect(page.getByRole('heading', { name: 'Settings' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('button', { name: 'Back' }).filter({ visible: true }).click();
  await expect(page.getByRole('heading', { name: 'Profile' }).filter({ visible: true })).toBeVisible();
  await page.getByRole('tab', { name: /Path/ }).click();
  await expect(page.getByText(/STORY MODE/).filter({ visible: true }).first()).toBeVisible();
  await expect(page.getByText(/^Chapter 1 · /).filter({ visible: true }).first()).toBeVisible();
  await page.getByRole('tab', { name: /Home/ }).click();
  await expect(page.getByText('Daily quests').filter({ visible: true })).toBeVisible();
  await page.getByRole('tab', { name: /Profile/ }).click();
  await page.getByRole('button', { name: 'Settings' }).filter({ visible: true }).click();
  await page.getByRole('radio', { name: 'Français' }).click();
  await expect(page.getByRole('heading', { name: 'Réglages' }).filter({ visible: true })).toBeVisible();

  // Session conservée au rechargement, puis déconnexion
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Réglages' })).toBeVisible();
  await page.getByRole('button', { name: 'Se déconnecter' }).click();
  await expect(page.getByRole('heading', { name: 'Koto Quest' })).toBeVisible();
});

test('appli mobile en coréen : choix de la langue, parcours TOPIK, hangeul et atelier TOPIK', async ({ page }) => {
  test.setTimeout(150_000);
  await page.goto('/');
  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  await page.getByLabel('Pseudo').fill('민지');
  await page.getByLabel('Adresse e-mail').fill(`mobile-ko${Date.now()}@test.local`);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();

  await expect(page.getByRole('heading', { name: 'Bienvenue dans l’archipel !' })).toBeVisible();
  await page.getByTestId('lang-ko').click();
  await expect(page.getByRole('heading', { name: 'Où en es-tu en coréen ?' })).toBeVisible();
  await expect(page.getByRole('radio', { name: /TOPIK 6/ })).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  // Accueil : la première leçon est celle du hangeul
  await expect(page.getByText('Tu connais déjà un peu de coréen ?')).toBeVisible();
  await page.getByRole('tab', { name: /Parcours/ }).click();
  await expect(page.getByRole('heading', { name: 'TOPIK 1 : La Voie du hwarang' })).toBeVisible();
  await page.getByRole('tab', { name: /^TOPIK 6/ }).click();
  await expect(page.getByRole('heading', { name: 'TOPIK 6 : La Légende de Dangun' })).toBeVisible();

  // Apprendre : hangeul, atelier et examen TOPIK
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await expect(page.getByRole('button', { name: 'Atelier TOPIK' })).toBeVisible();
  await expect(page.getByRole('button', { name: 'Examen blanc TOPIK 1' })).toBeVisible();
  await page.getByRole('button', { name: 'Hangeul et expressions' }).click();
  await expect(page.getByRole('tab', { name: 'Voyelles' })).toBeVisible();
  await expect(page.getByText('ㅏ', { exact: true }).first()).toBeVisible();
  await page.getByRole('tab', { name: 'Expressions' }).click();
  await expect(page.getByText('감사합니다', { exact: true }).first()).toBeVisible();

  // La langue étudiée se change dans les réglages (le profil renvoie vers eux), et le parcours repasse au japonais
  await page.goto('/profile');
  await expect(page.getByText(/objectif TOPIK 1/)).toBeVisible();
  await expect(page.getByText('Tu étudies le coréen. La langue se change dans les Réglages.')).toBeVisible();
  await expect(page.getByRole('radio', { name: /Japonais/ })).toHaveCount(0);
  await page.getByRole('button', { name: 'Réglages' }).click();
  await Promise.all([page.waitForResponse((r) => r.url().endsWith('/me/preferences') && r.request().method() === 'PUT' && r.ok()), page.getByTestId('study-ja').click()]);
  await page.goto('/profile');
  await expect(page.getByText(/objectif JLPT N5/)).toBeVisible();
  await page.getByRole('tab', { name: /Parcours/ }).click();
  await expect(page.getByRole('heading', { name: 'N5 : La Voie du samouraï' })).toBeVisible();
});

test('appli mobile en anglais : choix de la langue, parcours A1 à C1, examen blanc TOEIC et contes', async ({ page }) => {
  test.setTimeout(150_000);
  await page.goto('/');
  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  await page.getByLabel('Pseudo').fill('Arthur');
  await page.getByLabel('Adresse e-mail').fill(`mobile-en${Date.now()}@test.local`);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();

  await expect(page.getByRole('heading', { name: 'Bienvenue dans l’archipel !' })).toBeVisible();
  await page.getByTestId('lang-en').click();
  await expect(page.getByRole('heading', { name: 'Où en es-tu en anglais ?' })).toBeVisible();
  for (const code of ['A1', 'A2', 'B1', 'B2', 'C1']) await expect(page.getByRole('radio', { name: new RegExp(`^${code}`) })).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  // Parcours : saga de l'A1, puis celle du C1
  await page.getByRole('tab', { name: /Parcours/ }).click();
  await expect(page.getByRole('heading', { name: 'A1 : L’Épée dans le bureau' })).toBeVisible();
  await page.getByRole('tab', { name: /héritier/ }).click();
  await expect(page.getByRole('heading', { name: 'C1 : Le retour d’Excalibur' })).toBeVisible();

  // Apprendre : examen blanc TOEIC du niveau visé et contes en anglais
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await expect(page.getByText('Des contes et légendes en anglais simple, un chapitre par jour.')).toBeVisible();
  await page.getByRole('button', { name: 'Examen blanc TOEIC A1' }).click();
  await expect(page.getByRole('heading', { name: 'Examen blanc TOEIC A1' })).toBeVisible();
  await expect(page.getByText(/le TOEIC d’ETS/)).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’examen' }).click();
  await expect(page.getByText(/30:00|29:5\d/)).toBeVisible(); // TOEIC A1 abrégé : 30 minutes
  await expect(page.getByTestId('exam-photo')).toBeVisible(); // partie 1 : photo
  await page.getByTestId('exam-question').getByRole('radio').first().click();
  await expect(page.getByText('1 réponse sur 30.')).toBeVisible();
});

test('appli mobile en chinois : choix de la langue, parcours HSK 1, examen blanc HSK et fables', async ({ page }) => {
  test.setTimeout(150_000);
  await page.goto('/');
  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  await page.getByLabel('Pseudo').fill('Mencius');
  await page.getByLabel('Adresse e-mail').fill(`mobile-zh${Date.now()}@test.local`);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();

  await expect(page.getByRole('heading', { name: 'Bienvenue dans l’archipel !' })).toBeVisible();
  await page.getByTestId('lang-zh').click();
  await expect(page.getByRole('heading', { name: 'Où en es-tu en chinois ?' })).toBeVisible();
  await expect(page.getByRole('radio', { name: /^HSK 1/ })).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  // Parcours : saga du messager des Royaumes
  await page.getByRole('tab', { name: /Parcours/ }).click();
  await expect(page.getByRole('heading', { name: 'HSK 1 : le messager des Royaumes' })).toBeVisible();

  // Apprendre : fables chinoises, puis examen blanc HSK 1 (20 + 20 questions, 40 minutes)
  await page.getByRole('tab', { name: /Apprendre/ }).click();
  await expect(page.getByText('Des contes chinois en chinois simple, un chapitre par jour.')).toBeVisible();
  await page.getByRole('button', { name: 'Examen blanc HSK 1' }).click();
  await expect(page.getByRole('heading', { name: 'Examen blanc HSK 1' })).toBeVisible();
  await expect(page.getByText(/certification du HSK/)).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’examen' }).click();
  await expect(page.getByText(/40:00|39:5\d/)).toBeVisible();
  await page.getByTestId('exam-question').getByRole('radio').first().click();
  await expect(page.getByText('1 réponse sur 40.')).toBeVisible();
});

test('appli mobile : adresse non vérifiée rappelée à l’accueil, code refusé, changement d’adresse protégé', async ({ page }) => {
  const email = `mobsec${Date.now()}@test.local`;
  await page.goto('/');
  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  // Google passe par le schéma « kotoquest:// » : proposé dans l'appli installée seulement, jamais dans l'aperçu web.
  await expect(page.getByRole('button', { name: 'Continuer avec Google' })).toHaveCount(0);
  await page.getByLabel('Pseudo').fill('Sécu');
  await page.getByLabel('Adresse e-mail').fill(email);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();
  await expect(page.getByRole('heading', { name: 'Bienvenue dans l’archipel !' })).toBeVisible();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  // Accueil : rappel non bloquant, qui mène au profil.
  const banner = page.getByTestId('verify-banner');
  await expect(banner).toContainText('Ton adresse e-mail n’est pas encore vérifiée.');
  await banner.getByRole('button', { name: 'Vérifier mon adresse' }).click();
  const card = page.getByTestId('security');
  await expect(card).toContainText(email);
  await expect(card.getByTestId('email-status')).toHaveText('Non vérifiée');

  // Un mauvais code est refusé ; un code vient de partir à l'inscription, donc pas de second envoi dans la minute.
  await card.getByLabel('Code de vérification').fill('000000');
  await card.getByRole('button', { name: 'Valider le code' }).click();
  await expect(card.getByRole('alert')).toContainText(/Code incorrect ou expiré|Le code comporte 6 chiffres/);
  await card.getByRole('button', { name: 'Renvoyer un code' }).click();
  await expect(card.getByRole('alert')).toContainText('Patiente une minute');

  // Changer d'adresse redemande le mot de passe.
  await card.getByRole('button', { name: 'Changer d’adresse e-mail' }).click();
  await card.getByLabel('Nouvelle adresse e-mail').fill(`autre${Date.now()}@test.local`);
  await card.getByLabel('Ton mot de passe actuel').fill('pas-le-bon');
  await card.getByRole('button', { name: 'Recevoir un code à cette adresse' }).click();
  await expect(card.getByRole('alert')).toContainText('Mot de passe incorrect.');
  await expect(card.getByTestId('email-status')).toHaveText('Non vérifiée');
});

test('appli mobile : mot de passe oublié, pages légales, suppression du compte confirmée par mot de passe', async ({ page }) => {
  const email = `mobdel${Date.now()}@test.local`;
  await page.goto('/');
  await expect(page.getByTestId('legal-links').getByRole('link', { name: 'Confidentialité' })).toBeVisible();

  // Mot de passe oublié : la réponse ne dit pas si un compte existe.
  await page.getByRole('button', { name: 'Mot de passe oublié ?' }).click();
  const forgot = page.getByTestId('forgot');
  await forgot.getByLabel('Adresse e-mail du compte').fill('personne@test.local');
  await forgot.getByRole('button', { name: 'Recevoir un lien' }).click();
  await expect(forgot).toContainText(/Si un compte existe/);
  await forgot.getByRole('button', { name: 'Retour à la connexion' }).click();

  await page.getByRole('tab', { name: 'Créer un compte' }).click();
  await page.getByLabel('Pseudo').fill('Adieu');
  await page.getByLabel('Adresse e-mail').fill(email);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Créer mon compte' }).click();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();
  await expect(page.getByTestId('verify-banner')).toBeVisible();

  await page.goto('/settings');
  await expect(page.getByTestId('legal-links').getByRole('link', { name: 'Conditions d’utilisation' })).toBeVisible();
  await page.getByRole('button', { name: 'Supprimer mon compte' }).click();
  const box = page.getByTestId('delete-account');
  await expect(box).toContainText('La suppression est définitive');
  // Un mauvais mot de passe ne supprime rien.
  await box.getByLabel('Confirme avec ton mot de passe').fill('pas-le-bon');
  await box.getByRole('button', { name: 'Supprimer définitivement' }).click();
  await expect(box.getByRole('alert')).toContainText('Mot de passe incorrect.');
  await box.getByLabel('Confirme avec ton mot de passe').fill('motdepasse123');
  await box.getByRole('button', { name: 'Supprimer définitivement' }).click();
  await expect(page.getByRole('heading', { name: 'Koto Quest' })).toBeVisible();

  // Le compte n'existe plus : la connexion est refusée.
  await page.getByLabel('Adresse e-mail').fill(email);
  await page.getByLabel('Mot de passe').fill('motdepasse123');
  await page.getByRole('button', { name: 'Se connecter' }).click();
  await expect(page.getByText(/incorrect/i)).toBeVisible();
});
