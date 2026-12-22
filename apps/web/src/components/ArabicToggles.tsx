import { T } from '../i18n';
import { setVowels, useVowels } from '../lib/arabic';

/** Aides à la lecture de l'arabe : translittération (lettres latines) et voyelles brèves, à masquer dès qu'on s'en passe. */
export function ArabicToggles({ translit, onTranslit, className = '' }: { translit: boolean; onTranslit: (on: boolean) => void; className?: string }) {
  const vowels = useVowels();
  return (
    <div className={`flex flex-wrap items-center gap-x-4 gap-y-2 text-sm ${className}`} data-testid="arabic-toggles">
      <label className="flex items-center gap-2">
        <input type="checkbox" checked={translit} onChange={(e) => onTranslit(e.target.checked)} className="h-5 w-5 accent-[var(--ink)]" />{T("Translittération")}</label>
      <label className="flex items-center gap-2">
        <input type="checkbox" checked={vowels} onChange={(e) => setVowels(e.target.checked)} className="h-5 w-5 accent-[var(--ink)]" />{T("Voyelles brèves")}</label>
    </div>
  );
}
