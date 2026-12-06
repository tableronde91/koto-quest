# Publier l'application mobile (Android, puis iOS)

L'application (`apps/mobile`, Expo) se construit dans le cloud avec **EAS Build** : pas besoin d'Android Studio, ni d'un Mac pour iOS. Le fichier `apps/mobile/eas.json` contient deux profils, tous deux branchés sur le serveur de production `https://koto-quest.ananda-garapati.fr` :

| Profil | Produit | Sert à |
|---|---|---|
| `preview` | un fichier `.apk` | l'installer directement sur ton téléphone pour l'essayer |
| `production` | un `.aab` (Android) ou une archive iOS | l'envoyer sur Google Play ou l'App Store |

## 1. Préparer (une seule fois)

```bash
npm install -g eas-cli
cd apps/mobile
eas login          # compte Expo gratuit, à créer sur https://expo.dev
eas init           # relie le projet à ton compte : ajoute un identifiant dans app.json, à committer
```

## 2. Essayer sur ton téléphone Android

```bash
cd apps/mobile
eas build -p android --profile preview
```

À la fin, EAS affiche un lien (et un QR code) pour télécharger l'`.apk`. Installe-le, puis vérifie au minimum :

- [ ] inscription, connexion, déconnexion ;
- [ ] « Continuer avec Google » : le navigateur s'ouvre, puis l'appli reprend la main, connectée (ce retour ne fonctionne pas dans Expo Go) ;
- [ ] profil → relier Google, puis le détacher ;
- [ ] code de vérification reçu par e-mail et accepté ;
- [ ] « Mot de passe oublié » : e-mail reçu, lien qui ouvre le site ;
- [ ] rappels : autorisation demandée, notification reçue, qui ouvre la bonne page ;
- [ ] audio (écoute des mots) et une leçon complète ;
- [ ] Réglages → liens légaux, puis « Supprimer mon compte » sur un compte de test.

## 3. Google Play

1. Crée un compte développeur sur <https://play.google.com/console> (frais d'inscription uniques).
2. **Compte personnel récent : test fermé obligatoire.** Pour un compte personnel créé après le 13 novembre 2023, Google impose un test fermé avec au moins 12 testeurs inscrits pendant 14 jours d'affilée avant de pouvoir demander la mise en production. Un compte « organisation » n'y est pas soumis, mais demande un numéro D-U-N-S. Prévois donc ces deux semaines dans ton calendrier.
3. Crée l'application dans la console, puis construis la version à envoyer :

```bash
eas build -p android --profile production     # produit le .aab ; le numéro de version interne augmente tout seul
```

4. Dépose le `.aab` dans la piste de test (le tout premier envoi se fait à la main dans la console ; ensuite `eas submit -p android` peut s'en charger).
5. Remplis la fiche : description, captures d'écran, icône 512 × 512, **adresse de la politique de confidentialité** (`https://koto-quest.ananda-garapati.fr/confidentialite`), formulaire « Sécurité des données » (adresse e-mail, pseudo, progression ; identifiant Google si la connexion Google est activée), et l'adresse où demander la suppression du compte (la suppression se fait dans l'appli : Réglages → « Supprimer mon compte », et sur le site).

## 4. App Store (iOS)

1. Inscris-toi à l'Apple Developer Program (abonnement annuel) sur <https://developer.apple.com/programs/>.
2. `eas build -p ios --profile production`, puis `eas submit -p ios` : EAS crée les certificats à ta place.
3. Points que la validation d'Apple regarde de près :
   - la suppression du compte doit être possible dans l'appli (c'est le cas : Réglages) ;
   - une appli qui propose la connexion Google doit en général proposer aussi une option équivalente respectueuse de la vie privée (par exemple « Sign in with Apple »), qui n'est pas encore développée : relis la règle 4.8 en vigueur avant d'envoyer, ou laisse `GOOGLE_CLIENT_ID` vide le temps de la première validation iOS ;
   - un compte de démonstration à fournir au relecteur.

## 5. Images

Les images de l'appli sont produites par `node scripts/icons.mjs` (depuis `apps/mobile`) à partir du logo :

| Fichier | Rôle |
|---|---|
| `assets/icon.png` | icône 1024 × 1024, carrée et sans transparence (demandée par l'App Store ; sert aussi de base à l'icône 512 × 512 de Google Play) |
| `assets/adaptive-icon.png` | premier plan de l'icône Android, dessin dans la zone sûre |
| `assets/splash.png` | écran de démarrage, sur fond bleu nuit |
| `assets/notification-icon.png` | silhouette blanche des notifications Android |

Les captures d'écran des fiches ne sont pas dans le dépôt : elles se prennent sur l'appli (Google Play accepte du 1080 × 1920 ; l'App Store demande les tailles de ses iPhone actuels, par exemple 1290 × 2796).

## 6. Mettre à jour l'application

Change `version` dans `apps/mobile/app.json` (par exemple `1.0.1`), puis relance `eas build --profile production` et envoie le nouveau fichier.
