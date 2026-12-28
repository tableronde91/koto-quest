import type { ReactNode } from 'react';

/**
 * Mode histoire français (le ou la secrétaire du Chat botté) : le décor de chaque île raconte son chapitre.
 * DELF A1, les contes de Perrault, de Paris à Chambord : Pont-Neuf et pages envolées, chaumière du Petit Poucet et cailloux,
 * maison de la grand-mère, table du Bûcheron, château endormi d'Ussé, trois robes de Peau d'Âne, Chenonceau et la citrouille,
 * tour de sœur Anne, lanternes de Chambord.
 * Dessins originaux, centrés sur (0, 0).
 */
const TUFFEAU = '#F1E8D6';
const SHADE = '#D9CDB4';
const SLATE = '#4A5A74';
const DARK = '#2E3648';
const WOOD = '#7A4A2A';
const THATCH = '#C9A050';
const LEAF = '#4E8A4A';
const LEAF_DARK = '#2F6338';
const RED = '#B8323F';
const GOLD = '#E8BE4A';
const WATER = '#6AA8C8';
const PUMPKIN = '#E2863A';
const PAPER = '#FFFDF6';

type P = { x: number; y: number; s?: number };
const at = ({ x, y, s = 1 }: P) => `translate(${x} ${y}) scale(${s})`;

/** Arbre rond des bords de Loire. */
function Tree({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-1.4" y="-9" width="2.8" height="10" fill={WOOD} />
      <circle cx="0" cy="-15" r="8.5" fill={LEAF} />
      <path d="M0 -23.5 A8.5 8.5 0 0 0 0 -6.5 A12 12 0 0 1 0 -23.5Z" fill={LEAF_DARK} opacity="0.55" />
    </g>
  );
}

/** Le Pont-Neuf : trois arches de pierre blonde sur la Seine. */
function PontNeuf({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-26" y="-2" width="52" height="4" fill={WATER} />
      <path d="M-26 0 V-11 Q0 -17 26 -11 V0 H20 A5.5 6 0 0 0 9 0 H6 A6 7.5 0 0 0 -6 0 H-9 A5.5 6 0 0 0 -20 0Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.8" />
      <path d="M-26 -11 Q0 -17 26 -11" fill="none" stroke={SHADE} strokeWidth="2" />
      {[-7.5, 7.5].map((x) => <rect key={x} x={x - 1.6} y="-17.5" width="3.2" height="4" fill={SHADE} />)}
    </g>
  );
}

/** Pages du livre de Perrault : emportées par le vent, puis rangées en pile. */
function Pages({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)} fill={PAPER} stroke={SLATE} strokeWidth="0.6">
      {calm
        ? [0, 1, 2].map((i) => <rect key={i} x={-5} y={-2 - i * 2} width="10" height="2" />)
        : [[-10, -4, -18], [2, -12, 14], [12, -3, 32], [18, -16, -8]].map(([cx, cy, r]) => <g key={cx} transform={`translate(${cx} ${cy}) rotate(${r})`}><path d="M-3 -4 H3 V4 H-3Z" /><path d="M-1.8 -2 H1.8 M-1.8 0 H1.8 M-1.8 2 H1" /></g>)}
    </g>
  );
}

/** Chaumière : murs clairs, toit de chaume, cheminée. */
function Cottage({ smoke = false, ...p }: P & { smoke?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-10" y="-11" width="20" height="11" fill={TUFFEAU} />
      <rect x="4" y="-23" width="4" height="8" fill={SHADE} />
      <path d="M-14 -10 Q-9 -22 0 -24 Q9 -22 14 -10Z" fill={THATCH} />
      <rect x="-7" y="-7" width="5" height="7" fill={WOOD} />
      <rect x="2" y="-8" width="4.5" height="4" fill={WATER} />
      {smoke && <path d="M6 -24 q-3 -4 1 -7 q3 -3 0 -6" fill="none" stroke="#FFFFFF" strokeWidth="1.8" strokeLinecap="round" opacity="0.85" />}
    </g>
  );
}

/** Les cailloux blancs du Petit Poucet, en chemin. */
function Pebbles({ ...p }: P) {
  return (
    <g transform={at(p)} fill="#FFFFFF" stroke={SHADE} strokeWidth="0.6">
      {[[-14, 2], [-9, -1], [-3, 1], [3, -2], [9, 0], [14, -4], [18, -8]].map(([cx, cy]) => <ellipse key={cx} cx={cx} cy={cy} rx="1.9" ry="1.4" />)}
    </g>
  );
}

/** Une botte de sept lieues, abandonnée au bord du chemin. */
function Boot({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-5 -17 H4 V-5 Q12 -4 12 0 H-5Z" fill="#8A4A22" />
      <path d="M-6 -18 H5 V-13 H-6Z" fill="#B87238" />
      <rect x="-5" y="-1" width="17" height="2" fill={DARK} />
    </g>
  );
}

/** Panier du Petit Chaperon rouge : galette et pot de beurre. */
function Basket({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-6 -6 Q0 -17 6 -6" fill="none" stroke={WOOD} strokeWidth="1.5" />
      <path d="M-7 -7 H7 L5 0 H-5Z" fill="#B87238" />
      <ellipse cx="-2" cy="-7.5" rx="4" ry="1.8" fill={GOLD} />
      <rect x="2" y="-10.5" width="4" height="4" rx="1" fill={PAPER} />
    </g>
  );
}

/** Table du Bûcheron : le boudin du premier souhait, puis une simple soupe fumante. */
function WishTable({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-12 -8 V0 M12 -8 V0" stroke={WOOD} strokeWidth="2" />
      <rect x="-16" y="-10" width="32" height="3" fill={WOOD} />
      {calm ? (
        <g><path d="M-6 -15 H6 Q5 -10 0 -10 Q-5 -10 -6 -15Z" fill={PAPER} stroke={SHADE} strokeWidth="0.7" /><path d="M-2 -17 q-2 -3 0 -5 M2 -17 q-2 -3 0 -5" stroke="#FFFFFF" strokeWidth="1.3" fill="none" strokeLinecap="round" /></g>
      ) : (
        <path d="M-10 -13 Q-4 -20 1 -14 Q6 -8 11 -15" fill="none" stroke="#6A2230" strokeWidth="4" strokeLinecap="round" />
      )}
      {[[-13, -26], [0, -30], [13, -26]].map(([cx, cy], i) => <path key={cx} d={`M${cx} ${cy! - 3.4} l1 2.4 l2.4 1 l-2.4 1 l-1 2.4 l-1 -2.4 l-2.4 -1 l2.4 -1Z`} fill={GOLD} opacity={calm || i < 2 ? 0.35 : 1} />)}
    </g>
  );
}

/** Château de la Loire : pierre blanche, toits d'ardoise, tours rondes. */
function LoireCastle({ asleep = false, ...p }: P & { asleep?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-13" y="-15" width="26" height="15" fill={TUFFEAU} />
      <path d="M-13 -15 L-9 -23 H9 L13 -15Z" fill={SLATE} />
      {[-15, 15].map((x) => <g key={x}><rect x={x - 4.5} y="-20" width="9" height="20" fill={SHADE} /><path d={`M${x - 6} -20 L${x} -34 L${x + 6} -20Z`} fill={SLATE} /><path d={`M${x} -34 V-37`} stroke={DARK} strokeWidth="0.8" /></g>)}
      {[-7, 0, 7].map((x) => <rect key={x} x={x - 1.5} y="-12" width="3" height="4" fill={asleep ? DARK : GOLD} />)}
      <path d="M-3 0 V-4 Q0 -8 3 -4 V0Z" fill={WOOD} />
      {asleep && <path d="M-22 0 Q-15 -13 -8 -4 Q0 -15 8 -4 Q15 -13 22 0" fill="none" stroke={LEAF_DARK} strokeWidth="1.8" />}
    </g>
  );
}

/** Horloge : arrêtée sur minuit, ou repartie. */
function Clock({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <circle r="7" fill={PAPER} stroke={WOOD} strokeWidth="1.6" />
      <path d={calm ? 'M0 0 V-5 M0 0 L3.6 2' : 'M0 0 V-5 M0 0 V-3.4'} stroke={DARK} strokeWidth="1.2" strokeLinecap="round" />
    </g>
  );
}

/** Une robe de Peau d'Âne sur son pied : couleur du temps, de lune ou de soleil. */
function Dress({ color, trim, ...p }: P & { color: string; trim: string }) {
  return (
    <g transform={at(p)}>
      <path d="M0 -3 V1 M-3 1 H3" stroke={WOOD} strokeWidth="1.3" />
      <path d="M-3 -20 L-1.5 -18 H1.5 L3 -20 L4 -13 L2.5 -12 Q8 -8 8 -2 H-8 Q-8 -8 -2.5 -12 L-4 -13Z" fill={color} stroke={trim} strokeWidth="0.9" strokeLinejoin="round" />
      <path d="M-2.5 -12 H2.5 M-7 -4 Q0 -7 7 -4" stroke={trim} strokeWidth="1" fill="none" />
    </g>
  );
}

/** Chenonceau : le château-pont, ses arches sur le Cher. */
function BridgeCastle({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-27" y="-2" width="54" height="5" fill={WATER} />
      <path d="M-24 0 V-8 H24 V0 H20 A4 5 0 0 0 12 0 H8 A4 5 0 0 0 0 0 H-4 A4 5 0 0 0 -12 0Z" fill={SHADE} />
      <rect x="-8" y="-16" width="32" height="8" fill={TUFFEAU} />
      <path d="M-8 -16 L-5 -21 H21 L24 -16Z" fill={SLATE} />
      {[-4, 2, 8, 14, 20].map((x) => <rect key={x} x={x - 1} y="-14" width="2" height="3.4" fill={GOLD} />)}
      <rect x="-24" y="-22" width="16" height="14" fill={TUFFEAU} />
      <path d="M-26 -22 L-16 -34 L-6 -22Z" fill={SLATE} />
      <rect x="-18" y="-18" width="4" height="6" fill={GOLD} />
    </g>
  );
}

/** La citrouille de Cendrillon, puis le carrosse. */
function Pumpkin({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="-7" rx="9" ry="7" fill={PUMPKIN} />
      <path d="M0 -14 Q-5 -7 0 0 M0 -14 Q5 -7 0 0" stroke="#B8622A" strokeWidth="0.9" fill="none" />
      <path d="M0 -14 q0 -3 3 -4" stroke={LEAF_DARK} strokeWidth="1.8" fill="none" strokeLinecap="round" />
      {calm && <g><rect x="-3.5" y="-10" width="7" height="6" rx="1" fill={PAPER} stroke={GOLD} strokeWidth="0.9" />{[-6, 6].map((x) => <g key={x}><circle cx={x} cy="1" r="3.4" fill="none" stroke={GOLD} strokeWidth="1.3" /><path d={`M${x - 3} 1 H${x + 3} M${x} -2 V4`} stroke={GOLD} strokeWidth="0.7" /></g>)}</g>}
    </g>
  );
}

/** La tour de sœur Anne : elle agite son mouchoir quand les cavaliers arrivent. */
function AnneTower({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-7" y="-28" width="14" height="28" fill={SHADE} />
      <path d="M-9 -28 V-33 H-5 V-30 H-2 V-33 H2 V-30 H5 V-33 H9 V-28Z" fill={TUFFEAU} />
      <path d="M-3 0 V-6 Q0 -10 3 -6 V0Z" fill={calm ? GOLD : DARK} />
      <circle cx="0" cy="-36" r="2.4" fill="#E8C8A8" /><path d="M-3 -31 L0 -34 L3 -31Z" fill={RED} />
      {calm && <path d="M2 -34 L7 -39 L11 -37 L8 -35Z" fill={PAPER} stroke={SHADE} strokeWidth="0.5" />}
    </g>
  );
}

/** La petite clé tachée de Barbe bleue. */
function Key({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <circle cx="0" cy="-15" r="4.4" fill="none" stroke={GOLD} strokeWidth="2.2" />
      <path d="M0 -10.6 V0 M0 -1 H4.5 M0 -4.5 H3.5" stroke={GOLD} strokeWidth="2.2" strokeLinecap="round" />
      {!calm && <circle cx="0.8" cy="-7.4" r="1.7" fill={RED} />}
    </g>
  );
}

/** Chambord : la forêt de cheminées et de lanternes autour de la grande tour. */
function Chambord({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-28" y="-13" width="56" height="13" fill={TUFFEAU} />
      <path d="M-28 -13 H28 M-28 -6.5 H28" stroke={SHADE} strokeWidth="1" />
      {[-26, -11, 11, 26].map((x) => <g key={x}><rect x={x - 5} y="-17" width="10" height="17" fill={SHADE} /><path d={`M${x - 6} -17 L${x} -29 L${x + 6} -17Z`} fill={SLATE} /></g>)}
      <rect x="-3.5" y="-32" width="7" height="19" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.7" />
      <path d="M-4.5 -32 Q0 -41 4.5 -32Z" fill={SLATE} /><path d="M0 -37 V-43" stroke={GOLD} strokeWidth="1.3" />
      {[-18, -6, 6, 18].map((x) => <rect key={x} x={x - 1} y="-24" width="2" height="11" fill={RED} opacity="0.75" />)}
      {[-19, -5, 5, 19].map((x) => <rect key={x} x={x - 1.4} y="-5" width="2.8" height="4" fill={GOLD} />)}
      <path d="M-4 0 V-4 Q0 -8 4 -4 V0Z" fill={WOOD} />
    </g>
  );
}

export const FRENCH_SCENES: Record<string, (calm: boolean) => ReactNode> = {
  // Paris : le Pont-Neuf et les pages du livre emportées par le vent
  'delfa1-w1': (calm) => (<><PontNeuf x={-2} y={14} /><Pages x={2} y={calm ? -1 : -8} calm={calm} /><Tree x={32} y={13} s={0.8} /></>),
  // Fontainebleau : la chaumière du bûcheron, les cailloux et la botte de l'Ogre
  'delfa1-w2': () => (<><Tree x={-32} y={12} /><Cottage x={-12} y={12} /><Pebbles x={8} y={16} /><Boot x={28} y={13} s={0.9} /></>),
  // Orléans : la maison de la grand-mère au bout du bois
  'delfa1-w3': (calm) => (<><Tree x={-26} y={13} /><Tree x={-13} y={11} s={0.8} /><Cottage x={9} y={13} smoke={calm} /><Basket x={28} y={15} /></>),
  // Blois : la table aux trois souhaits
  'delfa1-w4': (calm) => (<><WishTable x={-3} y={14} calm={calm} /><Tree x={28} y={13} s={0.85} /></>),
  // Ussé : le château de la Belle, ses ronces et son horloge
  'delfa1-w5': (calm) => (<><LoireCastle x={-6} y={13} asleep={!calm} /><Clock x={27} y={4} calm={calm} /></>),
  // Tours : les robes couleur du temps, de lune et de soleil
  'delfa1-w6': () => (<><Dress x={-20} y={13} color="#8EC4E4" trim="#FFFFFF" /><Dress x={0} y={13} color="#DDE2EC" trim="#8A93A6" /><Dress x={20} y={13} color={GOLD} trim="#B8862A" /></>),
  // Chenonceau : le château-pont et la citrouille
  'delfa1-w7': (calm) => (<><BridgeCastle x={-6} y={12} /><Pumpkin x={30} y={15} s={0.85} calm={calm} /></>),
  // Amboise : la tour de sœur Anne et la petite clé
  'delfa1-w8': (calm) => (<><AnneTower x={-10} y={14} calm={calm} /><Key x={12} y={14} calm={calm} /><Tree x={29} y={13} s={0.75} /></>),
  // Chambord : le grand bal
  'delfa1-final': () => (<><Chambord x={0} y={13} /></>),
};
