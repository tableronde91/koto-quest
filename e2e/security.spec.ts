import { expect, test } from '@playwright/test';

const password = 'motdepasse-e2e';

test('sécurité du compte : bandeau d’adresse non vérifiée, code refusé, changement d’adresse protégé, retours de Google', async ({ page }) => {
  const email = `e2e_sec_${Date.now()}_${Math.floor(Math.random() * 1e6)}@test.local`;
  await page.goto('/');
  await expect(page).toHaveURL(/\/welcome/);
  // Google n'est proposé que si le serveur est configuré : ce n'est pas le cas ici.
  await expect(page.getByRole('link', { name: 'Continuer avec Google' })).toHaveCount(0);
  await page.getByLabel('Pseudo').fill('Mika');
  await page.getByLabel('Adresse e-mail').fill(email);
  await page.getByLabel('Mot de passe').fill(password);
  await page.getByRole('button', { name: 'Créer mon compte' }).click();
  await expect(page.getByRole('heading', { name: 'Où en es-tu en japonais ?' })).toBeVisible();
  await page.getByRole('radio', { name: /Je pars de zéro/ }).click();
  for (let i = 0; i < 5; i++) await page.getByRole('button', { name: 'Suivant' }).click();
  await page.getByRole('button', { name: 'Commencer l’aventure' }).click();

  // Accueil : rappel non bloquant, qui mène au profil.
  const banner = page.getByRole('complementary', { name: 'Sécurité du compte' });
  await expect(banner).toContainText('Ton adresse e-mail n’est pas encore vérifiée.');
  await banner.getByRole('link', { name: 'Vérifier mon adresse' }).click();
  await expect(page).toHaveURL(/\/profile#securite/);
  const section = page.getByRole('region', { name: 'Connexion et sécurité' });
  await expect(section).toContainText(email);
  await expect(section.getByText('Non vérifiée', { exact: true })).toBeVisible();

  // Un mauvais code est refusé, et l'adresse reste non vérifiée.
  await section.getByLabel('Code de vérification').fill('000000');
  await section.getByRole('button', { name: 'Valider le code' }).click();
  await expect(section.getByRole('alert')).toContainText(/Code incorrect ou expiré|Le code comporte 6 chiffres/);
  await expect(section.getByText('Non vérifiée', { exact: true })).toBeVisible();
  // Un code vient de partir à l'inscription : pas de second envoi dans la minute.
  await section.getByRole('button', { name: 'Renvoyer un code' }).click();
  await expect(section.getByRole('alert')).toContainText('Patiente une minute');

  // Changer d'adresse redemande le mot de passe.
  await section.getByRole('button', { name: 'Changer d’adresse e-mail' }).click();
  await section.getByLabel('Nouvelle adresse e-mail').fill(`autre_${Date.now()}@test.local`);
  await section.getByLabel('Ton mot de passe actuel').fill('pas-le-bon');
  await section.getByRole('button', { name: 'Recevoir un code à cette adresse' }).click();
  await expect(section.getByRole('alert')).toContainText('Mot de passe incorrect.');
  await page.reload();
  await expect(page.getByRole('region', { name: 'Connexion et sécurité' })).toContainText(email);

  // Retours de Google : relié depuis le profil, puis refus expliqué sur la page de connexion.
  await page.goto('/profile?google=taken');
  await expect(page.getByRole('region', { name: 'Connexion et sécurité' }).getByRole('alert')).toContainText('déjà relié à un autre compte');
  await page.goto('/settings');
  await page.getByRole('button', { name: 'Se déconnecter' }).click();
  await expect(page).toHaveURL(/\/welcome/);
  await page.goto('/welcome?google=link_required');
  await expect(page.getByRole('alert')).toContainText('Connecte-toi avec ton mot de passe, puis relie Google depuis ton profil.');
  // Le départ vers Google, sans configuration, revient avec une explication au lieu d'une erreur.
  await page.goto('/api/auth/google/start');
  await expect(page).toHaveURL(/\/welcome\?google=unavailable/);
  await expect(page.getByRole('alert')).toContainText('n’est pas disponible pour le moment');
});
