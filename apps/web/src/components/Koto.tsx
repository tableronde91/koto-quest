import { KOTO_POSES } from './kotoPoses';

export type KotoPose = keyof typeof KOTO_POSES;

/** Koto, le panda roux : la mascotte. Décorative, donc non annoncée aux lecteurs d'écran. */
export function Koto({ pose, className = '' }: { pose: KotoPose; className?: string }) {
  return <svg viewBox="-12 -12 624 734" className={className} aria-hidden="true" data-koto={pose} dangerouslySetInnerHTML={{ __html: KOTO_POSES[pose] }} />;
}
