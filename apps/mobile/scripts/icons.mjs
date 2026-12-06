// Génère les images de l'appli (icône, icône adaptative Android, écran de démarrage, icône de notification).
// Lancer depuis apps/mobile : node scripts/icons.mjs
import sharp from 'sharp';

const INK = '#1B2550';
const mark = (ring, k) =>
  `<circle cx="256" cy="256" r="168" fill="none" stroke="${ring}" stroke-width="20"/><path d="M196 150v212M196 262c40-10 96-58 118-112M222 274c34 26 70 62 94 90" fill="none" stroke="${k}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>`;
const svg = (body, view = '0 0 512 512') => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${view}">${body}</svg>`);
const colour = mark('#E3A13A', '#EEF3F1');

// Icône des stores : carré plein, sans transparence ni coins arrondis (iOS et Google Play arrondissent eux-mêmes).
await sharp(svg(`<rect width="512" height="512" fill="${INK}"/>${colour}`), { density: 300 }).resize(1024, 1024).flatten({ background: INK }).png().toFile('assets/icon.png');
// Android : premier plan transparent, dessin dans la zone sûre (les lanceurs rognent jusqu'à un tiers) ; le fond vient d'app.json.
await sharp(svg(colour, '-144 -144 800 800'), { density: 300 }).resize(1024, 1024).png().toFile('assets/adaptive-icon.png');
// Écran de démarrage : même dessin, posé sur le bleu nuit défini dans app.json.
await sharp(svg(colour, '-64 -64 640 640'), { density: 300 }).resize(1024, 1024).png().toFile('assets/splash.png');
// Notifications Android : silhouette blanche sur fond transparent (le système la teinte).
await sharp(svg(mark('#FFFFFF', '#FFFFFF'), '40 40 432 432'), { density: 300 }).resize(96, 96).png().toFile('assets/notification-icon.png');
console.log('images générées');
