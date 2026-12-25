import letters from './arabic-letters.json';

/** Version hors ligne (fichier unique) : seuls les sons de l'alphabet sont embarqués, pour garder un fichier léger. */
const embedded: Record<string, string> = letters;
export const arabicFile = (id: string): string | null => (embedded[id] ? `data:audio/mpeg;base64,${embedded[id]}` : null);
