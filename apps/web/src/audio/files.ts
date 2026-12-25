import ids from './arabic.json';

/** Enregistrements arabes (scripts/ar-audio.py), chargés un par un quand on les écoute. */
const known = new Set<string>(ids);
export const arabicFile = (id: string): string | null => (known.has(id) ? `/assets/ar-voix-1/${id}.mp3` : null);
