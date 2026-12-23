import { useEffect, useRef, useState } from 'react';
import { T } from '../i18n';
import { onMissingVoice } from '../lib/speech';

/**
 * Prévient quand le navigateur n'a pas de voix arabe : il se tait alors sans rien signaler,
 * et l'on croit que le bouton « Écouter » est en panne. Fermé, le message ne revient pas avant de recharger la page.
 */
export function VoiceNotice() {
  const [open, setOpen] = useState(false);
  const closed = useRef(false);
  useEffect(() => onMissingVoice((lang) => lang === 'ar' && !closed.current && setOpen(true)), []);
  return (
    <div className="pointer-events-none fixed inset-x-0 top-3 z-[65] flex justify-center px-3" role="status" aria-live="polite">
      {open && (
        <div data-testid="voice-notice" className="pointer-events-auto flex w-full max-w-lg items-start gap-3 rounded-3xl border border-line bg-surface p-4 shadow-xl">
          <div className="min-w-0 flex-1">
            <p className="font-bold">{T("Ce navigateur n’a pas de voix arabe")}</p>
            <p className="mt-1 text-sm text-ink-soft">{T("Rien ne peut donc être lu à voix haute ici. Sur ordinateur, ouvre Koto Quest dans Microsoft Edge, qui a des voix arabes. Sur téléphone, ajoute l’arabe dans les réglages de synthèse vocale.")}</p>
          </div>
          <button type="button" className="shrink-0 rounded-full p-2 text-ink-soft hover:bg-surface-2" onClick={() => { closed.current = true; setOpen(false); }} aria-label={T("Fermer")}>✕</button>
        </div>
      )}
    </div>
  );
}
