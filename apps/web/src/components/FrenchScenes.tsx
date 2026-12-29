import type { ReactNode } from 'react';

/**
 * Mode histoire français (le ou la secrétaire du Chat botté) : le décor de chaque île raconte son chapitre.
 * DELF A1, les contes de Perrault, de Paris à Chambord : Pont-Neuf et pages envolées, chaumière du Petit Poucet et cailloux,
 * maison de la grand-mère, table du Bûcheron, château endormi d'Ussé, trois robes de Peau d'Âne, Chenonceau et la citrouille,
 * tour de sœur Anne, lanternes de Chambord.
 * DELF A2, le Labyrinthe de Versailles : charmilles et fontaines muettes qui jaillissent quand le gardien est apaisé, pelote du
 * fil d'Ariane, Tortue, vase de la Grue, rocher du Dragon, volière, nénuphars, balance du Singe, façade du château.
 * DELF B1, les légendes des provinces : menhirs de Carnac, tour de Mélusine, beffroi de Douai, rocher des quatre fils Aymon,
 * nid de cigogne, pente du dahu, Tarasque, ombre de la Bête du Gévaudan, feu de la grande Veillée.
 * DELF B2, la Querelle des Contes : salon de la rue Saint-Benoît, théâtre, Pont au Change, Palais-Royal, bois de Vincennes, place
 * Royale, Observatoire, cour du Louvre et porte de l'Académie.
 * DALF C1, le Cabinet des fées : café Procope, atelier de Vaucanson, Luxembourg, quai des Orfèvres, prés de la Villette, café de la
 * Régence, montgolfière de Versailles, bureau de la censure et imprimerie de la rue Serpente.
 * DALF C2, la Bibliothèque de minuit : salon de l'Arsenal, buffet de Gautier, Louvre, Palais-Royal, pavillon de George Sand,
 * Notre-Dame, lac de l'Opéra, studio de Méliès et salle Labrouste.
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

/** Fontaine d'un bosquet : bassin de pierre ; l'eau jaillit de nouveau quand le gardien est apaisé. */
function Basin({ calm = false, h = 18, ...p }: P & { calm?: boolean; h?: number }) {
  return (
    <g transform={at(p)}>
      {calm && <path d={`M0 -6 V${-6 - h} M0 ${-5 - h} Q-8 ${-10 - h} -11 -5 M0 ${-5 - h} Q8 ${-10 - h} 11 -5`} stroke="#BFE4F2" strokeWidth="1.8" fill="none" strokeLinecap="round" />}
      <ellipse cx="0" cy="-3" rx="16" ry="4" fill={TUFFEAU} stroke={SHADE} strokeWidth="1" />
      <ellipse cx="0" cy="-3.6" rx="13" ry="2.6" fill={calm ? WATER : SHADE} />
      <path d="M-16 -3 Q-14 4 0 4 Q14 4 16 -3 Q12 1 0 1 Q-12 1 -16 -3Z" fill={SHADE} />
    </g>
  );
}

/** Charmille : mur de buis taillé, avec une arche. */
function Hedge({ w = 24, arch = false, ...p }: P & { w?: number; arch?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d={arch ? `M${-w / 2} 0 V-18 Q0 -24 ${w / 2} -18 V0 H5 V-7 Q0 -14 -5 -7 V0Z` : `M${-w / 2} 0 V-14 H${w / 2} V0Z`} fill={LEAF_DARK} />
      <path d={arch ? `M${-w / 2} -18 Q0 -24 ${w / 2} -18 V-15 Q0 -21 ${-w / 2} -15Z` : `M${-w / 2} -14 H${w / 2} V-11 H${-w / 2}Z`} fill={LEAF} />
    </g>
  );
}

/** Socle de pierre pour les statues du Labyrinthe. */
function Plinth({ children, ...p }: P & { children?: ReactNode }) {
  return (
    <g transform={at(p)}>
      <path d="M-6 0 H6 V-2.5 H5 V-10 H6.5 V-12.5 H-6.5 V-10 H-5 V-2.5 H-6Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.7" />
      {children}
    </g>
  );
}

/** Pelote du fil d'Ariane, et le fil qui court dans l'allée. */
function ThreadBall({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M4 0 Q12 4 18 0 Q26 -4 32 1" fill="none" stroke={RED} strokeWidth="1.3" strokeLinecap="round" />
      <circle cx="0" cy="-3.5" r="4.5" fill={RED} />
      <path d="M-3.5 -5.5 Q0 -2 4 -4.5 M-4 -2 Q0 1 3.5 -1.5" stroke="#E88A92" strokeWidth="0.8" fill="none" />
    </g>
  );
}

/** La Tortue, tranquille, et son drapeau d'arrivée. */
function Tortoise({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <circle cx="9.5" cy="-4.5" r="2.6" fill="#9AB46A" />
      <path d="M-7 -1 V1 M5 -1 V1" stroke="#9AB46A" strokeWidth="3" strokeLinecap="round" />
      <path d="M-9 -1.5 Q-8 -10.5 0 -10.5 Q8 -10.5 9 -1.500Z" fill="#7A5A32" />
      <path d="M-4 -2 L-2 -7 H2 L4 -2 M-2 -7 L-3 -10 M2 -7 L3 -10" stroke="#C9A050" strokeWidth="0.8" fill="none" />
    </g>
  );
}

function Flag({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M0 0 V-22" stroke={WOOD} strokeWidth="1.4" />
      <path d="M0 -22 H12 V-14 H0Z" fill={PAPER} stroke={DARK} strokeWidth="0.5" />
      <path d="M0 -22 H4 V-18 H0Z M8 -22 H12 V-18 H8Z M4 -18 H8 V-14 H4Z" fill={DARK} />
    </g>
  );
}

/** Vase au long col de la Grue et assiette plate du Renard. */
function VaseAndPlate({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-15" y="-8" width="30" height="2.6" fill={WOOD} /><path d="M-12 -6 V0 M12 -6 V0" stroke={WOOD} strokeWidth="1.8" />
      <path d="M5 -8 Q1 -13 5 -16 V-25 H9 V-16 Q13 -13 9 -8Z" fill="#3A7A9A" /><path d="M4 -25.5 H10" stroke={GOLD} strokeWidth="1.4" />
      <ellipse cx="-6" cy="-9.3" rx="6.5" ry="1.5" fill={PAPER} stroke={SHADE} strokeWidth="0.6" /><ellipse cx="-6" cy="-9.7" rx="3.6" ry="0.8" fill={PUMPKIN} />
    </g>
  );
}

/** Rocher du vieux Dragon : la grotte fume, puis s'illumine. */
function DragonRock({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-18 0 L-14 -13 L-5 -21 L4 -16 L12 -18 L18 0Z" fill="#8A8F98" /><path d="M-5 -21 L4 -16 L1 -6 L-7 -9Z" fill="#A4A9B2" />
      <path d="M-7 0 V-5 Q0 -13 7 -5 V0Z" fill={DARK} />
      <circle cx="-2" cy="-4.5" r="1.1" fill={calm ? GOLD : RED} /><circle cx="2.5" cy="-4.5" r="1.1" fill={calm ? GOLD : RED} />
      {!calm && <path d="M9 -19 q-4 -4 0 -8 q4 -4 0 -8" stroke="#C4C8CE" strokeWidth="2.4" fill="none" strokeLinecap="round" />}
    </g>
  );
}

/** Volière dorée : la porte s'ouvre quand le Perroquet a compris. */
function Aviary({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-11 0 V-15 Q-11 -27 0 -27 Q11 -27 11 -15 V0Z" fill="#FFFFFF" opacity="0.35" />
      <path d="M-11 0 V-15 Q-11 -27 0 -27 Q11 -27 11 -15 V0 M-5.5 0 V-24 M0 0 V-27 M5.5 0 V-24 M-11 -13 H11" fill="none" stroke={GOLD} strokeWidth="1.3" />
      <rect x="-13" y="-1.5" width="26" height="3" fill={WOOD} /><circle cx="0" cy="-29" r="1.8" fill={GOLD} />
      {calm ? <path d="M15 -27 q4 -5 8 0 q-1 5 -8 5Z M15 -23 l-4 5 l6 -3Z" fill={RED} /> : <path d="M-2.5 -8 q0 -5 4 -4 q2 4 -1 8Z" fill={RED} />}
    </g>
  );
}

/** Bassin aux nénuphars. */
function LilyPond({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="0" rx="25" ry="7" fill={WATER} stroke={SHADE} strokeWidth="1.6" />
      {[[-13, 1], [1, -2.5], [13, 2]].map(([x, y]) => <g key={x}><ellipse cx={x} cy={y} rx="5.5" ry="2" fill={LEAF} />{calm && <path d={`M${x! - 2.6} ${y! - 1} q2.6 -5 5.2 0Z`} fill="#F4B8CC" />}</g>)}
      <circle cx="1" cy="-5.5" r="2.6" fill="#6EAA4A" /><circle cx="-0.6" cy="-7.9" r="1" fill="#6EAA4A" /><circle cx="2.6" cy="-7.9" r="1" fill="#6EAA4A" />
      <path d="M21 -2 V-17 M24 -1 V-13" stroke={LEAF_DARK} strokeWidth="1.1" /><path d="M21 -17 V-12 M24 -13 V-9" stroke={WOOD} strokeWidth="2.4" strokeLinecap="round" />
    </g>
  );
}

/** Balance du Singe juge : penchée, puis à l'équilibre. */
function Scales({ calm = false, ...p }: P & { calm?: boolean }) {
  const d = calm ? 0 : 3.5;
  return (
    <g transform={at(p)} stroke={GOLD} strokeWidth="1.4" strokeLinecap="round" fill="none">
      <path d={`M0 0 V-14 M-9 ${-13 + d} L9 ${-13 - d} M-9 ${-13 + d} l-3 6 M-9 ${-13 + d} l3 6 M9 ${-13 - d} l-3 6 M9 ${-13 - d} l3 6`} />
      <path d={`M-12.5 ${-7 + d} h7 q-3.5 3.5 -7 0Z M5.5 ${-7 - d} h7 q-3.5 3.5 -7 0Z`} fill={GOLD} />
    </g>
  );
}

/** Versailles : la façade, les grandes fenêtres et le soleil du roi. */
function Versailles({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-30" y="-17" width="60" height="17" fill={TUFFEAU} /><rect x="-11" y="-21" width="22" height="21" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.6" />
      <path d="M-30 -17 H-11 V-19 H-30Z M11 -17 H30 V-19 H11Z M-12 -21 H12 V-23 H-12Z" fill={SHADE} />
      {[-27, -21, -15, -7, 0, 7, 15, 21, 27].map((x) => <path key={x} d={`M${x - 1.6} -4 V-12 Q${x} -14.5 ${x + 1.6} -12 V-4Z`} fill={GOLD} />)}
      <circle cx="0" cy="-29" r="3.4" fill={GOLD} /><path d="M0 -35 V-33.5 M-6 -29 H-4.5 M6 -29 H4.5 M-4.2 -33.2 L-3.2 -32.2 M4.2 -33.2 L3.2 -32.2" stroke={GOLD} strokeWidth="1.2" strokeLinecap="round" />
    </g>
  );
}

/** Menhirs de Carnac : la ronde s'arrête et les pierres s'alignent. */
function Menhirs({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {[[-20, 11, -8], [-9, 17, 6], [3, 21, -5], [15, 15, 10]].map(([x, h, r]) => (
        <g key={x} transform={`translate(${x} 0) rotate(${calm ? 0 : r!})`}><path d={`M-4.5 0 L-3.5 ${-h!} Q0 ${-h! - 4} 3.5 ${-h! + 1} L4.5 0Z`} fill="#9AA0A8" /><path d={`M0.5 0 L1.5 ${-h! - 1} L3.5 ${-h! + 1} L4.5 0Z`} fill="#7A808A" /></g>
      ))}
      {!calm && <path d="M-26 3 Q-4 9 21 3" fill="none" stroke={GOLD} strokeWidth="1.2" strokeDasharray="1 3" strokeLinecap="round" />}
    </g>
  );
}

/** Lusignan : la tour de Mélusine, dont la fenêtre s'éclaire quand elle revient. */
function FairyTower({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-15 0 V-14 H-11 V-17 H-7 V-14 H11 V-17 H15 V0Z" fill={SHADE} /><rect x="-7" y="-30" width="14" height="30" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.7" />
      <path d="M-9 -30 L0 -46 L9 -30Z" fill={SLATE} /><path d="M-2.5 -17 V-23 Q0 -26.5 2.5 -23 V-17Z" fill={calm ? GOLD : DARK} /><path d="M-3.5 0 V-6 Q0 -10 3.5 -6 V0Z" fill={WOOD} />
      {calm && <path d="M14 -38 q-7 -7 -10 0 q5 0 10 3 q5 -3 10 -3 q-3 -7 -10 0Z" fill="#3E7A7A" />}
    </g>
  );
}

/** Beffroi de Douai, et ses fanions les jours de fête. */
function Belfry({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-7" y="-28" width="14" height="28" fill="#B8937A" /><rect x="-8.5" y="-30" width="17" height="3" fill={SHADE} />
      <path d="M-8 -30 V-36 L-5 -31 L0 -46 L5 -31 L8 -36 V-30Z" fill={SLATE} /><circle cx="0" cy="-22" r="3.6" fill={PAPER} stroke={GOLD} strokeWidth="1" /><path d="M0 -22 V-24.5 M0 -22 H2" stroke={DARK} strokeWidth="0.7" />
      <path d="M-3 0 V-6 Q0 -10 3 -6 V0Z" fill={DARK} />
      {calm && <><path d="M7 -26 Q20 -20 33 -24" stroke={DARK} strokeWidth="0.6" fill="none" />{[[11, -24.5, RED], [17, -22.5, GOLD], [23, -22.5, WATER], [29, -23.5, RED]].map(([x, y, c]) => <path key={x} d={`M${x} ${y} h4 l-2 5Z`} fill={String(c)} />)}</>}
    </g>
  );
}

/** Rocher des quatre fils Aymon, au-dessus de la Meuse : l'empreinte du sabot s'illumine. */
function AymonRock({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-30 5 Q-15 1 0 5 T30 5 V9 H-30Z" fill={WATER} />
      <path d="M-22 4 L-19 -13 L-15 -9 L-11 -20 L-6 -12 L-1 -23 L4 -13 L9 -18 L14 4Z" fill="#7A808C" /><path d="M-11 -20 L-6 -12 L-8 4 H-13Z M-1 -23 L4 -13 L4 4 H-1Z" fill="#9AA0AC" />
      <path d="M17 -2 q0 -8 5 -8 q5 0 5 8 h-3 q0 -4.5 -2 -4.5 q-2 0 -2 4.500Z" fill={calm ? GOLD : SLATE} />
    </g>
  );
}

/** Maison à colombages d'Alsace et nid de cigogne. */
function Timbered({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-13" y="-17" width="26" height="17" fill="#F2DDB4" /><path d="M-13 -17 V0 M13 -17 V0 M-13 -9 H13 M-4.5 -17 V0 M4.5 -17 V0 M-13 -9 L-4.5 -17 M13 -9 L4.5 -17" stroke={WOOD} strokeWidth="1.6" fill="none" />
      <path d="M-17 -16 L-1 -33 H1 L17 -16Z" fill="#A8482F" /><rect x="5" y="-34" width="5" height="9" fill="#8A5A44" />
      <path d="M0 -34 Q7.5 -30 15 -34 L13 -38 H2Z" fill={THATCH} /><path d="M-3 0 V-6 H3 V0Z" fill={WOOD} />
      {calm
        ? <g transform="translate(-23 -34)"><path d="M0 0 Q-9 -9 -15 -3 Q-7 -1 0 3 Q7 -1 15 -3 Q9 -9 0 0Z" fill={PAPER} stroke={DARK} strokeWidth="0.5" /><path d="M-15 -3 l5 -2 M15 -3 l-5 -2" stroke={DARK} strokeWidth="2" /><path d="M0 1 L-1 8" stroke={RED} strokeWidth="1.3" /></g>
        : <g><path d="M7 -38 V-43" stroke={RED} strokeWidth="1" /><ellipse cx="7" cy="-46" rx="4.5" ry="3.5" fill={PAPER} stroke={DARK} strokeWidth="0.5" /><path d="M9 -46 h4" stroke={DARK} strokeWidth="2.4" /><path d="M4 -48 Q2 -54 1 -53" stroke={PAPER} strokeWidth="2.2" fill="none" /><path d="M1 -53 L-6 -51" stroke={RED} strokeWidth="1.3" /></g>}
    </g>
  );
}

/** Sommets des Alpes, et l'ombre du dahu dans la pente. */
function Alps({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-30 0 L-12 -30 L-3 -16 L8 -36 L30 0Z" fill="#7A8AA4" /><path d="M-12 -30 L-17.5 -21 L-13 -23 L-10 -19 L-7 -22Z M8 -36 L1.5 -24 L6 -27 L9 -22 L12 -26 L15 -24.500Z" fill="#FFFFFF" />
      <path d="M-30 0 Q-10 -10 30 0 V3 H-30Z" fill={LEAF} />
      <g transform={`translate(${calm ? 6 : -10} -6) rotate(${calm ? 6 : -10}) scale(${calm ? 1 : 0.9})`}><path d="M-5 0 V-5 H5 L7 -9 L10 -8 L8 -4 L6 -3 V2 H4.5 V-2 H-3.5 V0Z" fill="#8A5A30" /><path d="M7 -9 Q7 -13 5 -14 M8.5 -9 Q9 -13 7.5 -14" stroke={DARK} strokeWidth="0.9" fill="none" /></g>
    </g>
  );
}

/** Tarascon : château au bord du Rhône ; la Tarasque dans l'eau, puis enrubannée. */
function Tarascon({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-26 -2 V-22 H-23 V-25 H-20 V-22 H-16 V-25 H-13 V-22 H-9 V-25 H-6 V-22 H-3 V-2Z" fill="#E8D2A0" /><path d="M-19 -9 v-5 M-10 -9 v-5" stroke={DARK} strokeWidth="1.6" strokeLinecap="round" />
      <path d="M-30 -2 Q-15 -5 0 -2 T30 -2 V5 H-30Z" fill={WATER} />
      <g transform={`translate(14 ${calm ? -4 : -1})`}><path d="M-10 1 Q-9 -10 0 -10 Q9 -10 10 1Z" fill="#7A4E32" /><path d="M-6 -8 l-1 -5 l4 3 M-1 -10 l1 -5 l2 5 M5 -9 l4 -4 v6" fill="#54321E" /><circle cx="-11" cy="-5" r="5" fill="#A85A24" /><circle cx="-11.5" cy="-5" r="3.2" fill="#D8A04A" /><circle cx="-12.5" cy="-5.5" r="0.7" fill={DARK} />{calm && <path d="M-9 -1 l-5 3 v-4Z M-9 -1 l5 3 v-4Z" fill={RED} />}</g>
    </g>
  );
}

/** Le Gévaudan : gazettes au vent et silhouette de la Bête, qui rapetisse. */
function BeastShadow({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-30 2 Q-14 -10 4 -3 Q18 -9 30 2Z" fill={LEAF_DARK} />
      <g transform={`translate(-3 -4) scale(${calm ? 0.6 : 1.3})`}><path d="M-13 0 L-11 -9 Q-17 -13 -17 -19 Q-12 -13 -7 -14 H4 L7 -20 L10 -16 L17 -13 L15 -10 L9 -8 L8 0 H5 L4 -6 H-6 L-9 0Z" fill={DARK} /><circle cx="10.5" cy="-14" r="0.9" fill={calm ? GOLD : RED} /></g>
    </g>
  );
}

/** Le feu de la grande Veillée, et Ma mère l'Oye qui écoute. */
function Fireside({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-9 1 L9 -3 M-9 -3 L9 1" stroke={WOOD} strokeWidth="3.2" strokeLinecap="round" />
      <path d="M-8 -3 Q-10 -13 -3 -18 Q-3 -13 0 -13 Q-1 -22 5 -26 Q3 -17 8 -13 Q11 -7 7 -3Z" fill={PUMPKIN} /><path d="M-4 -3 Q-5 -9 0 -13 Q5 -9 4 -3Z" fill={GOLD} />
      <g transform="translate(23 1)"><ellipse cx="0" cy="-6" rx="8" ry="6" fill={PAPER} stroke={SHADE} strokeWidth="0.7" /><path d="M-5 -9 Q-7 -17 -5 -20" stroke={PAPER} strokeWidth="4" fill="none" strokeLinecap="round" /><circle cx="-5" cy="-21" r="3.5" fill={PAPER} /><path d="M-8 -21.5 L-13 -20 L-8 -19.500Z" fill={PUMPKIN} /><circle cx="-6" cy="-22" r="0.7" fill={DARK} /><path d="M-9 -24 Q-5 -29 0 -23 L-2 -19Z" fill={RED} /></g>
      <Boot x={-24} y={2} s={0.7} />
    </g>
  );
}

/** Hôtel particulier de la rue Saint-Benoît : la fenêtre du salon et l'Oiseau bleu. */
function SalonHouse({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-15" y="-26" width="30" height="26" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.7" /><path d="M-17 -26 L-13 -37 H13 L17 -26Z" fill={SLATE} /><path d="M-15 -13 H15" stroke={SHADE} strokeWidth="1.2" />
      {[-9, 9].map((x) => <g key={x}><rect x={x - 3} y="-23" width="6" height="8" fill={calm ? GOLD : DARK} /><path d={`M${x} -23 V-15 M${x - 3} -19 H${x + 3}`} stroke={PAPER} strokeWidth="0.6" /></g>)}
      <path d="M-3.500 0 V-7 Q0 -11 3.500 -7 V0Z" fill={WOOD} /><rect x="-12" y="-9" width="5" height="6" fill={DARK} /><rect x="7" y="-9" width="5" height="6" fill={DARK} />
      <g transform={calm ? 'translate(-9 -26) scale(0.85)' : 'translate(22 -34)'}><path d="M-6 0 Q-3 -7 3 -5 L6 -9 L7 -4 Q6 3 -1 3 L-8 5Z" fill="#3E7AC2" /><path d="M-1 -2 Q-6 -10 -10 -7 Q-7 0 -1 1Z" fill="#7AB4EA" /><path d="M7 -5 l3.500 1 l-3.500 1Z" fill={GOLD} /></g>
    </g>
  );
}

/** Petit théâtre : rideau fermé, puis ouvert sur la lune et la chaise de la Chatte blanche. */
function Playhouse({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-24" y="-30" width="48" height="30" fill="#7A3A2A" /><path d="M-26 -30 Q0 -44 26 -30Z" fill={GOLD} /><rect x="-19" y="-27" width="38" height="22" fill={calm ? '#33406E' : DARK} />
      {calm
        ? <><circle cx="9" cy="-20" r="4" fill="#F2E2A0" /><path d="M-3 -5 V-12 Q-6 -13 -5.500 -17 L-3.500 -15 H0.500 L2.500 -17 Q3 -13 0 -12 V-5Z" fill={PAPER} /><path d="M-19 -27 H-10 Q-12 -14 -19 -8Z M19 -27 H12 Q13 -14 19 -8Z" fill={RED} /></>
        : <><path d="M-19 -27 H19 V-5 H-19Z" fill={RED} /><path d="M-13 -27 V-5 M-6.500 -27 V-5 M0 -27 V-5 M6.500 -27 V-5 M13 -27 V-5" stroke="#8A1F2E" strokeWidth="1.400" /></>}
      <path d="M-19 -27 q4.750 5 9.500 0 q4.750 5 9.500 0 q4.750 5 9.500 0 q4.750 5 9.500 0" fill="#D8505A" stroke={GOLD} strokeWidth="0.700" /><rect x="-26" y="-5" width="52" height="5" fill={WOOD} />
      {[-16, -8, 0, 8, 16].map((x) => <circle key={x} cx={x} cy="-5.500" r="1.300" fill={GOLD} />)}
    </g>
  );
}

/** Pont au Change : maisons de changeurs sur les arches, pièces en désordre puis en piles. */
function MoneyBridge({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-32" y="-1" width="64" height="6" fill={WATER} /><path d="M-32 1 V-9 H32 V1 H26 A7 7 0 0 0 12 1 H7 A7 7 0 0 0 -7 1 H-12 A7 7 0 0 0 -26 1Z" fill={SHADE} />
      {[[-24, 13, '#E8C9A0'], [-12, 17, TUFFEAU], [0, 14, '#E2B48A'], [12, 18, TUFFEAU], [24, 13, '#E8C9A0']].map(([x, h, c]) => { const X = Number(x), H = Number(h); return <g key={X}><rect x={X - 5.500} y={-9 - H} width="11" height={H} fill={String(c)} /><path d={`M${X - 6.500} ${-9 - H} L${X} ${-16 - H} L${X + 6.500} ${-9 - H}Z`} fill={SLATE} /><rect x={X - 1.800} y={-5 - H} width="3.600" height="4" fill={calm ? GOLD : DARK} /></g>; })}
      {calm
        ? [-8, 0, 8].map((x, k) => <g key={x}>{Array.from({ length: k + 2 }, (_, i) => <ellipse key={i} cx={x} cy={8 - i * 1.800} rx="3.400" ry="1.300" fill={GOLD} stroke="#B8862A" strokeWidth="0.400" />)}</g>)
        : [[-20, 7], [-9, 9], [2, 6], [11, 9], [21, 7]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.200" fill={GOLD} stroke="#B8862A" strokeWidth="0.500" />)}
    </g>
  );
}

/** Jardins du Palais-Royal : colonnade et Serpentin vert enroulé autour d'une colonne. */
function PalaisRoyal({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-30" y="-30" width="60" height="6" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-30 -30 L-27 -35 H27 L30 -30Z" fill={SLATE} />
      {[-25, -12.500, 0, 12.500, 25].map((x) => <g key={x}><rect x={x - 2.500} y="-24" width="5" height="24" fill={TUFFEAU} /><path d={`M${x + 1} -24 V0`} stroke={SHADE} strokeWidth="1.500" /><path d={`M${x - 4} -24 h8 M${x - 4} 0 h8`} stroke={SHADE} strokeWidth="1.800" /></g>)}
      {calm
        ? <g><path d="M-10 4 q5 -5 10 0 t10 0" stroke="#3E9A5A" strokeWidth="3.400" fill="none" strokeLinecap="round" /><circle cx="11" cy="2" r="3" fill="#48A866" /><path d="M9 -0.500 l1 -3 l1.500 2 l1.500 -2 l0.500 3Z" fill={GOLD} /></g>
        : <g><path d="M-3 -2 Q5 -4 3 -7 M-3 -9 Q5 -11 3 -14 M-3 -16 Q5 -18 3 -21" stroke="#3E9A5A" strokeWidth="3" fill="none" strokeLinecap="round" /><circle cx="5" cy="-22" r="3.200" fill="#48A866" /><circle cx="6" cy="-22.500" r="0.700" fill={RED} /></g>}
    </g>
  );
}

/** Bois de Vincennes : la Biche cachée, puis dans la clairière sous la lune. */
function DoeWood({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <circle cx="4" cy="-33" r="5" fill="#F2E2A0" opacity={calm ? 1 : 0.45} />
      <g transform={calm ? 'translate(2 2)' : 'translate(-9 0) scale(0.900)'}><path d="M-7 0 V-8 Q-7 -12 -2 -12 H4 L7 -19 Q12 -20 13 -16 L10 -14 L8 -8 V0 H6 V-6 H-4.500 V0Z" fill="#B87A4A" /><path d="M7 -18 l-4 -4 l1 5Z" fill="#B87A4A" /><circle cx="10" cy="-17" r="0.700" fill={DARK} /><path d="M-7 -10 l-3 1 l3 2Z" fill={PAPER} /><path d="M-3 -9.500 h0.100 M0 -8.500 h0.100 M3 -9.500 h0.100" stroke={PAPER} strokeWidth="1.400" strokeLinecap="round" /></g>
      <Tree x={-24} y={1} s={1.250} /><Tree x={calm ? 26 : 4} y={3} s={1.100} />
      <path d="M-34 3 Q-28 -4 -22 3 Q-17 -2 -12 3Z M14 4 Q20 -3 27 4Z" fill={LEAF_DARK} />
    </g>
  );
}

/** Place Royale : pavillons de brique, statue voilée puis tribune ouverte à tous. */
function PlaceRoyale({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {[-21, 0, 21].map((x) => <g key={x}><rect x={x - 10} y="-20" width="20" height="20" fill="#B8604A" /><path d={`M${x - 10} -20 V0 M${x + 10} -20 V0 M${x - 10} -11 H${x + 10}`} stroke={TUFFEAU} strokeWidth="1.800" /><path d={`M${x - 11} -20 L${x - 7} -31 H${x + 7} L${x + 11} -20Z`} fill={SLATE} /><path d={`M${x - 6} 0 V-5 Q${x - 3.500} -8 ${x - 1} -5 V0Z M${x + 1} 0 V-5 Q${x + 3.500} -8 ${x + 6} -5 V0Z`} fill={DARK} /><rect x={x - 5} y="-18" width="3.500" height="5" fill={calm ? GOLD : WATER} /><rect x={x + 1.500} y="-18" width="3.500" height="5" fill={calm ? GOLD : WATER} /></g>)}
      <g transform="translate(0 5)"><rect x="-5" y="-5" width="10" height="5" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><ellipse cx="0" cy="-9" rx="5" ry="3.800" fill={PAPER} stroke={SHADE} strokeWidth="0.600" /><circle cx="5" cy="-11" r="2.400" fill="#5A4A42" />{calm && <path d="M3 -13 l0.500 -3 l1.500 1.500 l1.500 -1.500 l0.500 3Z" fill={GOLD} />}</g>
      {calm && [[-15, RED], [-10, WATER], [11, LEAF], [16, GOLD]].map(([x, c]) => <g key={x} transform={`translate(${x} 6)`}><circle cx="0" cy="-6" r="1.700" fill="#E8C4A0" /><path d="M-2.300 0 V-3 Q0 -5.500 2.300 -3 V0Z" fill={String(c)} /></g>)}
    </g>
  );
}

/** L'Observatoire de Paris : lunette sur le toit, constellation qui apparaît. */
function Observatory({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-14" y="-24" width="28" height="24" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-22 0 V-22 L-19 -25 H-14 V0Z M22 0 V-22 L19 -25 H14 V0Z" fill={SHADE} /><path d="M-23 -25 H23" stroke={TUFFEAU} strokeWidth="2.400" />
      {[-9, 0, 9].map((x) => <path key={x} d={`M${x - 2.500} -8 V-17 Q${x} -20.500 ${x + 2.500} -17 V-8Z`} fill={WATER} />)}<rect x="-2.500" y="-6" width="5" height="6" fill={WOOD} />
      <path d="M-2 -26 L1 -31 L4 -26" stroke={WOOD} strokeWidth="1.200" fill="none" /><g transform="translate(1 -31) rotate(-35)"><rect x="-6" y="-1.700" width="12" height="3.400" fill={GOLD} /><rect x="5" y="-2.300" width="3" height="4.600" fill="#B8862A" /></g>
      {calm && <><path d="M-26 -36 L-18 -41 L-10 -37 L-4 -43" stroke="#FFFFFF" strokeWidth="0.500" fill="none" opacity="0.900" />{[[-26, -36], [-18, -41], [-10, -37], [-4, -43]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="1.500" fill="#FFF6C8" />)}<ellipse cx="-16" cy="-27" rx="4" ry="2.600" fill="#6AA84A" /><circle cx="-13.500" cy="-29.500" r="1.200" fill="#6AA84A" /></>}
    </g>
  );
}

/** Cour du Louvre : colonnade de Claude Perrault et Sphinx devant la porte. */
function LouvreFront({ calm = false, sphinx = true, ...p }: P & { calm?: boolean; sphinx?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-32" y="-24" width="64" height="24" fill={TUFFEAU} /><path d="M-32 -24 H32 V-27 H-32Z M-32 -9 H32" fill={SHADE} stroke={SHADE} strokeWidth="1" /><path d="M-10 -27 L0 -35 L10 -27Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="1" />
      {[-29, -25, -19, -15, 15, 19, 25, 29].map((x) => <path key={x} d={`M${x} -23 V-10`} stroke="#FFFFFF" strokeWidth="2" />)}{[-22, 22].map((x) => <rect key={x} x={x - 1.500} y="-20" width="3" height="8" fill={SLATE} />)}
      <path d="M-5 0 V-12 Q0 -18 5 -12 V0Z" fill={calm ? GOLD : WOOD} />{calm && <path d="M-5 0 V-12 L-9 -10 V2Z M5 0 V-12 L9 -10 V2Z" fill={WOOD} />}
      {sphinx && <g transform={`translate(${calm ? 21 : 0} 7) scale(${calm ? 0.850 : 1.050})`}><path d="M-10 0 V-3 Q-9 -8 -2 -8 H2 V-13 Q6 -16 9 -12 L10 -6 L12 0Z" fill="#D8B26A" /><path d="M3 -7 L2.500 -13 Q6 -18 9.500 -13 L10 -7 L8 -11 H5Z" fill="#2F5FA8" /><circle cx="6.400" cy="-11" r="2.600" fill="#E8C48A" /><circle cx="7.300" cy="-11.300" r="0.500" fill={DARK} /><path d="M-4 -8 Q-10 -15 -14 -14 Q-10 -6 -4 -6Z" fill="#B8863A" /><rect x="-13" y="0" width="27" height="3" fill={SHADE} /></g>}
    </g>
  );
}

/** Café Procope : enseigne et terrasse, sous l'ombre de Micromégas puis sous ses étoiles. */
function CafeProcope({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm
        ? <g fill="#F2E2A0">{[[-24, -38], [-8, -43], [10, -39], [25, -42]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="1.400" />)}</g>
        : <g><circle cx="13" cy="-36" r="9" fill="#8FC4D8" /><path d="M4 -37 Q4 -46 13 -46 Q22 -46 22 -37 Q18 -41 13 -41 Q8 -41 4 -37Z" fill={PAPER} /><circle cx="10" cy="-35" r="1.100" fill={DARK} /><circle cx="16" cy="-35" r="1.100" fill={DARK} /><path d="M17 -27 Q30 -26 30 0 H22 V-20Z" fill="#2E3E7A" /></g>}
      <rect x="-20" y="-26" width="38" height="26" fill="#E8C9A0" stroke={SHADE} strokeWidth="0.700" /><path d="M-22 -26 L-18 -33 H16 L20 -26Z" fill={SLATE} />
      {[-14, -1, 12].map((x) => <rect key={x} x={x - 3} y="-23" width="6" height="7" fill={calm ? GOLD : DARK} />)}
      <rect x="-20" y="-14" width="38" height="3.500" fill={RED} /><path d="M-20 -10.500 q3.800 4 7.600 0 q3.800 4 7.600 0 q3.800 4 7.600 0 q3.800 4 7.600 0 q3.800 4 7.600 0Z" fill="#D8505A" />
      <rect x="-4" y="-8" width="6" height="8" fill={WOOD} /><rect x="-17" y="-7" width="10" height="6" fill={calm ? GOLD : DARK} /><rect x="5" y="-7" width="10" height="6" fill={calm ? GOLD : DARK} />
      {[-15, 12].map((x) => <g key={x}><path d={`M${x - 4} 2 H${x + 4} M${x} 2 V7 M${x - 2.500} 7 H${x + 2.500}`} stroke={WOOD} strokeWidth="1.400" /><rect x={x - 1.500} y="-0.500" width="3" height="2.300" fill={PAPER} /></g>)}
    </g>
  );
}

/** Atelier de Vaucanson : le Canard automate sur son socle, tiroir fermé puis ouvert. */
function DuckWorkshop({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-20" y="-12" width="40" height="12" fill={WOOD} /><path d="M-22 -12 H22" stroke="#5A3418" strokeWidth="2" /><rect x={calm ? 6 : 4} y="-9" width="12" height="6" fill="#A86C3E" stroke="#5A3418" strokeWidth="0.700" transform={calm ? 'translate(5 2)' : undefined} />{calm && <path d="M12 -8 l1 -6 h8 l-1 7Z" fill={PAPER} stroke={SHADE} strokeWidth="0.500" />}
      <path d="M-13 -13 Q-17 -26 -4 -25 Q6 -24 13 -28 Q14 -13 2 -12.500 H-8Z" fill="#C87A3E" /><path d="M-9 -22 Q-13 -30 -8 -34 L-5 -24Z" fill="#C87A3E" /><circle cx="-8" cy="-35" r="4.500" fill="#D88A4A" /><path d="M-12 -36 L-19 -34 L-12 -32.500Z" fill={GOLD} /><circle cx="-9.500" cy="-36" r="0.900" fill={DARK} />
      <circle cx="1" cy="-19" r="4" fill="#5A3418" /><circle cx="1" cy="-19" r="2.600" fill={GOLD} /><circle cx="1" cy="-19" r="0.900" fill="#5A3418" />
      <g transform="translate(-28 -8)"><circle r="7" fill="#8A7A5A" /><circle r="3" fill={SHADE} />{[0, 60, 120].map((a) => <path key={a} d="M0 -8.500 V8.500" stroke="#8A7A5A" strokeWidth="2.400" transform={`rotate(${a})`} />)}<circle r="2.500" fill={SHADE} /></g>
      <g transform="translate(28 -5)"><circle r="5" fill={GOLD} />{[0, 45, 90, 135].map((a) => <path key={a} d="M0 -6.500 V6.500" stroke={GOLD} strokeWidth="1.800" transform={`rotate(${a})`} />)}<circle r="1.800" fill="#8A6A2A" /></g>
    </g>
  );
}

/** Jardin du Luxembourg : l'œuf dans les cendres, puis le Phénix au-dessus du bassin. */
function PhoenixGarden({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-26" y="-20" width="52" height="12" fill={TUFFEAU} /><path d="M-28 -20 L-24 -28 H-14 L-10 -20Z M10 -20 L14 -28 H24 L28 -20Z M-9 -20 L-5 -25 H5 L9 -20Z" fill={SLATE} />{[-21, -14, -6, 0, 6, 14, 21].map((x) => <rect key={x} x={x - 1.300} y="-17" width="2.600" height="5" fill={WATER} />)}
      <ellipse cx="0" cy="0" rx="25" ry="6.500" fill={SHADE} /><ellipse cx="0" cy="-0.500" rx="22" ry="5" fill={WATER} /><path d="M-7 1 Q0 -7 7 1Z" fill="#6A6470" />
      {calm
        ? <g transform="translate(0 -14)"><path d="M-2 0 Q-18 -4 -20 -20 Q-12 -14 -9 -16 Q-6 -8 0 -8 Q6 -8 9 -16 Q12 -14 20 -20 Q18 -4 2 0 L6 11 L0 7 L-6 11Z" fill="#F0852E" /><path d="M-3 -1 Q-3 -12 0 -13 Q3 -12 3 -1 L0 5Z" fill={RED} /><circle cx="0" cy="-14" r="3" fill="#E85A34" /><path d="M-2 -17 Q-2 -22 0 -24 Q2 -22 2 -17Z" fill={GOLD} /></g>
        : <g><ellipse cx="0" cy="-5" rx="4" ry="5.200" fill="#F2D27A" stroke="#B8862A" strokeWidth="0.700" /><path d="M-10 -8 q2 -3 0 -6 M10 -8 q-2 -3 0 -6 M0 -13 q2 -3 0 -6" stroke="#8A8490" strokeWidth="1.300" fill="none" strokeLinecap="round" /></g>}
    </g>
  );
}

/** Quai des Orfèvres : traces dans le sable, puis la Chienne de la reine retrouvée. */
function SpanielTrail({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-14" y="-24" width="36" height="22" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-15 -24 L-12 -30 H20 L23 -24Z" fill={SLATE} /><rect x="-22" y="-28" width="9" height="26" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-23 -28 L-17.500 -41 L-12 -28Z" fill={SLATE} />
      {[-7, 1, 9, 17].map((x) => <rect key={x} x={x - 2} y="-20" width="4" height="7" fill={calm ? GOLD : DARK} />)}<path d="M1 -2 V-8 Q4 -12 7 -8 V-2Z" fill={WOOD} />
      <path d="M-32 -2 H32 V9 H-32Z" fill="#E2C88A" />
      <g fill="#9A7A3E">{[-27, -18, -9, 0].concat(calm ? [] : [9, 18, 27]).map((x, i) => <g key={x} transform={`translate(${x} ${i % 2 ? 5.500 : 2})`} opacity={i % 4 === 2 ? 0.450 : 1}><ellipse rx="1.900" ry="1.400" /><circle cx="-1.700" cy="-1.900" r="0.700" /><circle cy="-2.500" r="0.700" /><circle cx="1.700" cy="-1.900" r="0.700" /></g>)}</g>
      {calm && <g transform="translate(15 6)"><path d="M-6 0 Q-7 -8 0 -9 H5 Q9 -7 8 0Z" fill="#F2E8D8" /><circle cx="-3" cy="-12" r="5" fill="#F6EEE0" /><path d="M0 -16 Q5 -15 4 -7 Q1 -6 0 -10Z M-6 -16 Q-10 -15 -9 -8 Q-7 -7 -6 -10Z" fill="#A85A2E" /><circle cx="-4.500" cy="-12.500" r="0.700" fill={DARK} /><circle cx="-1.500" cy="-12.500" r="0.700" fill={DARK} /><ellipse cx="-3" cy="-10" rx="1.200" ry="0.900" fill={DARK} /><path d="M8 -3 Q13 -5 12 -10" stroke="#A85A2E" strokeWidth="2" fill="none" strokeLinecap="round" /></g>}
    </g>
  );
}

/** Prés de la Villette : le Taureau blanc et son moulin, page sur la corne puis couronne retrouvée. */
function BullMeadow({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-34 6 Q-10 -2 34 5 V9 H-34Z" fill={LEAF} /><g transform="translate(-22 0)"><path d="M-6 0 L-4 -18 H4 L6 0Z" fill={TUFFEAU} /><path d="M-5 -18 Q0 -25 5 -18Z" fill={SLATE} /><g transform={`translate(0 -17) rotate(${calm ? 20 : 45})`}><path d="M0 -13 V13 M-13 0 H13" stroke={WOOD} strokeWidth="1.300" /><path d="M0 -13 h3.500 v9 h-3.500Z M0 13 h-3.500 v-9 h3.500Z M13 0 v3.500 h-9 v-3.500Z M-13 0 v-3.500 h9 v3.500Z" fill={PAPER} /></g></g>
      <g transform="translate(8 3)"><path d="M-14 0 V-10 Q-14 -17 -5 -17 H8 Q14 -17 14 -9 V0 H10 V-6 H-9 V0Z" fill="#FBF9F4" stroke={SHADE} strokeWidth="0.700" /><path d="M-14 -13 Q-18 -10 -17 -3" stroke={SHADE} strokeWidth="1.300" fill="none" /><ellipse cx="14" cy="-17" rx="6" ry="6.500" fill="#FBF9F4" stroke={SHADE} strokeWidth="0.700" /><ellipse cx="17" cy="-13.500" rx="4" ry="3" fill="#F2C8BC" /><circle cx="14.500" cy="-18.500" r="0.900" fill={DARK} /><path d="M10 -22 Q5 -23 5 -29 Q9 -26 13 -25Z M17 -23 Q22 -23 23 -29 Q19 -27 15 -25Z" fill="#D8C08A" />
        {calm ? <path d="M9 -25 l-1 -7 l3.500 3 l2.500 -5 l2.500 5 l3.500 -3 l-1 7Z" fill={GOLD} /> : <g transform="rotate(-14 5 -30)"><rect x="0" y="-36" width="8" height="10" fill={PAPER} stroke={SHADE} strokeWidth="0.500" /><path d="M1.500 -33.500 H6.500 M1.500 -31 H6.500 M1.500 -28.500 H5" stroke={SHADE} strokeWidth="0.700" /></g>}</g>
    </g>
  );
}

/** Café de la Régence : l'automate joueur d'échecs, meuble fermé puis ouvert sur sa joueuse. */
function ChessCabinet({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-21" y="-16" width="42" height="18" fill={WOOD} stroke="#5A3418" strokeWidth="0.800" /><path d="M-24 -16 H24 L21 -20 H-21Z" fill="#F0E2C0" stroke="#5A3418" strokeWidth="0.700" />{[-18, -9, 0, 9].map((x) => <path key={x} d={`M${x} -19.500 h4.500 l0.300 3 h-4.800Z`} fill="#5A3418" />)}
      {calm
        ? <g><rect x="-17" y="-13" width="15" height="13" fill={DARK} /><path d="M-17 -13 L-25 -11 V3 L-17 0Z" fill="#A86C3E" /><circle cx="-9.500" cy="-6.500" r="3" fill="#E8C4A0" /><path d="M-13 -7 Q-13 -11 -9.500 -11 Q-6 -11 -6 -7 Q-9 -9 -13 -7Z" fill="#8A4A2A" /><path d="M-14 0 Q-13 -4 -9.500 -4 Q-6 -4 -5 0Z" fill={LEAF} /></g>
        : <rect x="-17" y="-13" width="15" height="13" fill="#A86C3E" stroke="#5A3418" strokeWidth="0.700" />}
      <rect x="2" y="-13" width="15" height="13" fill="#A86C3E" stroke="#5A3418" strokeWidth="0.700" /><circle cx="4.500" cy="-6.500" r="0.900" fill={GOLD} />
      <path d="M-7 -20 Q-8 -30 0 -30 Q8 -30 7 -20Z" fill="#7A2F4A" /><circle cx="0" cy="-34" r="5" fill="#E2B88A" /><path d="M-5.500 -33 Q-7 -41 0 -41 Q7 -41 5.500 -33 Q3 -37 0 -37 Q-3 -37 -5.500 -33Z" fill={PAPER} /><circle cx="-1.700" cy="-34" r="0.700" fill={DARK} /><circle cx="1.700" cy="-34" r="0.700" fill={DARK} /><path d="M6 -26 L14 -22" stroke="#7A2F4A" strokeWidth="3" strokeLinecap="round" />
      <path d="M15 -20 v-4 h-1 v-3 h5 v3 h-1 v4Z" fill={DARK} /><path d="M-15 -20 l1 -4 a1.800 1.800 0 1 1 2 0 l1 4Z" fill="#FFFFFF" stroke={SHADE} strokeWidth="0.400" />
    </g>
  );
}

/** Montgolfière de Versailles : accrochée au toit, puis en plein ciel avec le Coq. */
function BalloonFlight({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-30" y="-13" width="60" height="13" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-31 -13 L-27 -20 H27 L31 -13Z" fill={SLATE} />{[-24, -15, -6, 6, 15, 24].map((x) => <rect key={x} x={x - 2} y="-10" width="4" height="7" fill={calm ? GOLD : WATER} />)}
      <g transform={calm ? 'translate(4 -19)' : 'translate(-9 -14) rotate(-13)'}><path d="M-4 -4 L-8 -13 M4 -4 L8 -13" stroke={WOOD} strokeWidth="0.800" /><path d="M-7 -12 Q-15 -18 -12.500 -25 Q-9 -32 0 -32 Q9 -32 12.500 -25 Q15 -18 7 -12Z" fill="#3E6FB8" /><path d="M-13 -21 Q0 -16 13 -21 M-10 -28 Q0 -25 10 -28" stroke={GOLD} strokeWidth="1.500" fill="none" /><rect x="-4.500" y="-4.500" width="9" height="6" rx="1" fill="#C89A56" stroke="#8A6430" strokeWidth="0.700" /><circle cx="0" cy="-6.500" r="2.300" fill={PAPER} /><path d="M-1.500 -8.500 q0.500 -2 1.500 -1 q1 -1.500 2 1Z" fill={RED} /><path d="M2 -6.800 l2.500 0.800 l-2.500 0.700Z" fill={GOLD} /></g>
    </g>
  );
}

/** Imprimerie de la rue Serpente et bureau de la censure : presse à bras et sceau du Griffon. */
function PrintingPress({ calm = false, griffin = false, ...p }: P & { calm?: boolean; griffin?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-24 0 V-36 H-19 V0Z M1 0 V-36 H6 V0Z" fill={WOOD} /><rect x="-26" y="-39" width="34" height="5" fill="#5A3418" /><rect x="-10.500" y="-34" width="3" height="12" fill={GOLD} /><path d="M-9 -27 H12" stroke="#5A3418" strokeWidth="2" strokeLinecap="round" /><rect x="-18" y={calm ? -17 : -23} width="18" height="4" fill="#5A3418" /><rect x="-25" y="-12" width="33" height="4" fill="#A86C3E" /><rect x="-17" y="-14" width="16" height="2" fill={PAPER} />
      {griffin
        ? <g transform="translate(20 0)"><path d="M-6 -8 Q-15 -15 -12 -26 Q-5 -20 -2 -11Z M7 -8 Q15 -14 13 -24 Q7 -19 3 -11Z" fill="#6A4A28" /><path d="M-6 0 Q-8 -14 0 -14 Q8 -14 7 0Z" fill="#A8783A" /><circle cx="0" cy="-17" r="5" fill={PAPER} /><path d="M-4 -21 l-1.500 -4 l3.500 2Z M4 -21 l1.500 -4 l-3.500 2Z" fill={SHADE} /><path d="M-1.500 -16.500 L0 -11.500 L2 -16.500Z" fill={GOLD} /><circle cx="-2" cy="-18" r="0.800" fill={DARK} /><circle cx="2.200" cy="-18" r="0.800" fill={DARK} />{calm && <g><rect x="-6" y="-7" width="12" height="8" fill={PAPER} stroke={SHADE} strokeWidth="0.500" /><circle cx="2.500" cy="-2" r="2.300" fill={RED} /></g>}</g>
        : <g>{[0, 1, 2, 3].map((i) => <rect key={i} x={13 + (i % 2)} y={-4 - i * 4} width="17" height="4" fill={[RED, LEAF, WATER, GOLD][i]} stroke={DARK} strokeWidth="0.300" />)}<path d="M15 -20 Q21 -24 22 -20 Q24 -24 30 -20 L29 -17 H16Z" fill={PAPER} stroke={SHADE} strokeWidth="0.500" /></g>}
    </g>
  );
}

/** Salon de l'Arsenal : la grande cheminée, Trilby caché puis sorti des braises. */
function ArsenalHearth({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-28" y="-36" width="56" height="36" fill="#7A8A6A" /><path d="M-31 -36 H31 V-39 H-31Z" fill={GOLD} />
      {[-23, 23].map((x) => <g key={x}><rect x={x - 5} y="-32" width="10" height="32" fill={WOOD} />{[-26, -18, -10].map((y) => <g key={y}><path d={`M${x - 4} ${y} H${x + 4}`} stroke="#5A3418" strokeWidth="1" />{[-3, -1, 1].map((d, i) => <rect key={d} x={x + d - 0.4} y={y - 5} width="1.800" height="5" fill={[RED, GOLD, WATER][i]} />)}</g>)}</g>)}
      <path d="M-15 0 V-20 H15 V0Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><rect x="-18" y="-23" width="36" height="4" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-10 0 V-10 Q0 -20 10 -10 V0Z" fill={DARK} />
      <path d="M-7 0 Q-9 -7 -4 -10 Q-3 -6 0 -12 Q3 -6 5 -9 Q8 -5 7 0Z" fill={PUMPKIN} /><path d="M-3 0 Q-4 -5 0 -7 Q4 -4 3 0Z" fill={GOLD} />
      {calm
        ? <g transform="translate(13 4)"><path d="M-4 0 Q-5 -9 0 -9 Q5 -9 4 0Z" fill={LEAF} /><circle cx="0" cy="-12" r="4.200" fill="#E8B080" /><path d="M-4 -12 L-8 -15 L-3.500 -14.500Z M4 -12 L8 -15 L3.500 -14.500Z" fill="#E8B080" /><path d="M-4.500 -14 Q0 -20 4.500 -14Z" fill="#2F4E7E" /><circle cx="0" cy="-18" r="1.300" fill={PAPER} /><circle cx="-1.500" cy="-12" r="0.700" fill={DARK} /><circle cx="1.500" cy="-12" r="0.700" fill={DARK} /><rect x="4" y="-9" width="5" height="6" fill={PAPER} stroke={SHADE} strokeWidth="0.400" /></g>
        : <g fill={GOLD}><circle cx="-2.200" cy="-12.500" r="0.900" /><circle cx="2.200" cy="-12.500" r="0.900" /></g>}
    </g>
  );
}

/** Le buffet de Gautier : la Cafetière immobile, puis le bal de la vaisselle. */
function CoffeePotBall({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-26" y="-12" width="52" height="12" fill={WOOD} /><path d="M-28 -12 H28" stroke="#5A3418" strokeWidth="2.500" />{[-18, 0, 18].map((x) => <g key={x}><rect x={x - 7} y="-9" width="14" height="7" fill="#A86C3E" stroke="#5A3418" strokeWidth="0.600" /><circle cx={x} cy="-5.500" r="0.900" fill={GOLD} /></g>)}
      <circle cx="19" cy="-31" r="7" fill={PAPER} stroke={GOLD} strokeWidth="1.500" /><path d={calm ? 'M19 -31 V-36 M19 -31 L22 -29' : 'M19 -31 V-36 M19 -31 L16 -33.500'} stroke={DARK} strokeWidth="1.100" strokeLinecap="round" /><path d="M17 -24 H21 L24 -13 H14Z" fill={GOLD} />
      <g transform={calm ? 'translate(-3 -17) rotate(-10)' : 'translate(-5 -13)'}><path d="M-7 0 Q-10 -12 -5 -17 H5 Q10 -12 7 0Z" fill={PAPER} stroke="#2F5FA0" strokeWidth="1" /><path d="M7 -14 Q15 -13 8 -4" stroke="#2F5FA0" strokeWidth="1.800" fill="none" /><path d="M-7 -6 Q-13 -7 -14 -15 L-11.500 -14 Q-11 -10 -8 -10Z" fill={PAPER} stroke="#2F5FA0" strokeWidth="0.800" /><path d="M-6 -17 Q0 -23 6 -17Z" fill="#2F5FA0" /><circle cx="0" cy="-21.500" r="1.600" fill={GOLD} /><circle cx="-2.200" cy="-10" r="0.900" fill={DARK} /><circle cx="2.200" cy="-10" r="0.900" fill={DARK} /></g>
      {calm
        ? <g>{[[-21, -22, -15], [8, -23, 18]].map(([x, y, r]) => <g key={x} transform={`translate(${x} ${y}) rotate(${r})`}><path d="M-3.500 -4 H3.500 Q3.500 1 0 1 Q-3.500 1 -3.500 -4Z" fill={PAPER} stroke={RED} strokeWidth="0.800" /><path d="M3.500 -3 q3 0.500 0 3" stroke={RED} strokeWidth="0.800" fill="none" /></g>)}<g stroke={DARK} strokeWidth="1" fill={DARK}><path d="M-16 -33 v-6 l5 -1 v6" fill="none" /><circle cx="-17" cy="-33" r="1.300" /><circle cx="-12" cy="-34" r="1.300" /></g></g>
        : <g>{[-20, 9].map((x) => <path key={x} d={`M${x - 3.500} -18 H${x + 3.500} Q${x + 3.500} -13 ${x} -13 Q${x - 3.500} -13 ${x - 3.500} -18Z`} fill={PAPER} stroke={RED} strokeWidth="0.800" />)}</g>}
    </g>
  );
}

/** Salle fermée du Louvre : la Vénus d'Ille sur son socle, main close puis main tendue. */
function BronzeVenus({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-28 0 V-30 Q0 -46 28 -30 V0Z" fill="#B8605A" /><path d="M-28 -30 Q0 -46 28 -30" stroke={GOLD} strokeWidth="2" fill="none" />{[-23, 23].map((x) => <g key={x}><rect x={x - 3} y="-29" width="6" height="29" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.600" /><rect x={x - 4.500} y="-31" width="9" height="3" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.600" /></g>)}
      <rect x="-9" y="-8" width="18" height="8" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-6 -4 H6" stroke={SHADE} strokeWidth="1" />
      <path d="M-6 -8 Q-8 -24 0 -25 Q8 -24 6 -8Z" fill="#7AAE98" /><path d="M-3 -22 Q-4 -14 -3 -8 M1 -23 Q3 -15 2 -8" stroke="#3E6E5E" strokeWidth="0.800" fill="none" /><circle cx="0" cy="-29" r="4.200" fill="#5A8E7C" /><path d="M-4.500 -29 Q-4 -35 0 -35 Q4 -35 4.500 -29 Q2 -32 0 -32 Q-2 -32 -4.500 -29Z" fill="#2F5648" /><circle cx="0" cy="-35.500" r="1.800" fill="#2F5648" /><circle cx="-1.600" cy="-29" r="0.700" fill={PAPER} /><circle cx="1.600" cy="-29" r="0.700" fill={PAPER} />
      {calm
        ? <><path d="M5 -21 L14 -20" stroke="#5A8E7C" strokeWidth="2.800" strokeLinecap="round" /><circle cx="13" cy="3" r="2" fill="none" stroke={GOLD} strokeWidth="1.200" /><path d="M12 0.500 l1 -1.800 l1 1.800Z" fill={WATER} /></>
        : <><path d="M5 -21 L11 -23 L10 -28" stroke="#5A8E7C" strokeWidth="2.800" fill="none" strokeLinecap="round" strokeLinejoin="round" /><path d="M8.300 -27 H11.800" stroke={GOLD} strokeWidth="1.500" /><circle cx="10" cy="-30" r="1.200" fill={WATER} /></>}
      <path d="M-20 4 Q0 -2 20 4" stroke={RED} strokeWidth="1.600" fill="none" />{[-20, 20].map((x) => <path key={x} d={`M${x} 7 V0`} stroke={GOLD} strokeWidth="1.800" strokeLinecap="round" />)}
    </g>
  );
}

/** Jardins du Palais-Royal : le Homard en promenade au bout de son ruban. */
function LobsterWalk({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-32" y="-26" width="64" height="20" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-33 -26 L-30 -32 H30 L33 -26Z" fill={SLATE} />{[-26, -16, -6, 4, 14, 24].map((x) => <g key={x}><path d={`M${x - 3} -6 V-13 Q${x} -17 ${x + 3} -13 V-6Z`} fill={DARK} /><rect x={x - 2} y="-23.500" width="4" height="4" fill={calm ? GOLD : WATER} /></g>)}
      <path d="M-34 -6 H34 V9 H-34Z" fill="#E2D2A8" />
      <g transform={calm ? 'translate(4 3)' : 'translate(14 3)'}><path d="M-9 0 Q-15 -1 -16 -5 L-14 3 L-17 4 Q-12 5 -9 3Z" fill="#2E5A8E" /><ellipse cx="-2" cy="0" rx="9" ry="4.500" fill="#3A6CA6" /><path d="M-6 -4 V4 M-2 -4.500 V4.500 M2 -4.300 V4.300" stroke="#1F3E66" strokeWidth="0.700" /><path d="M5 -2 Q11 -3 12 -7 M5 2 Q12 2 13 -1" stroke="#2E5A8E" strokeWidth="1.800" fill="none" /><circle cx="12.500" cy="-8.500" r="2.600" fill="#3A6CA6" /><circle cx="14.500" cy="-1.500" r="2.300" fill="#3A6CA6" /><path d="M12.500 -8.500 l1.500 -3 M14.500 -1.500 l3 -1" stroke={PAPER} strokeWidth="0.800" /><circle cx="5.500" cy="-3.500" r="1.300" fill={PAPER} /><circle cx="5.800" cy="-3.500" r="0.600" fill={DARK} /><path d="M-5 5 l-1.500 2.500 M-1 5 l0 2.500 M3 4.500 l1.500 2.500" stroke="#2E5A8E" strokeWidth="1" /></g>
      {calm
        ? <g><path d="M2 -1 Q-6 -10 -14 -10" stroke="#6AB8E8" strokeWidth="1.500" fill="none" /><path d="M-22 6 L-21 -8 Q-21 -13 -17.500 -13 Q-14 -13 -14 -8 L-13 6Z" fill={DARK} /><circle cx="-17.500" cy="-16.500" r="3.500" fill="#E8C4A0" /><rect x="-21" y="-20.500" width="7" height="1.500" fill={DARK} /><rect x="-20" y="-26" width="5" height="6" fill={DARK} /></g>
        : <path d="M12 -1 Q0 -12 -10 -2 Q-18 6 -30 -1" stroke="#6AB8E8" strokeWidth="1.500" fill="none" strokeLinecap="round" />}
    </g>
  );
}

/** Pavillon de la Fée aux gros yeux : volets clos, puis ouverts sur le bal des papillons. */
function MothPavilion({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-34 2 Q0 -5 34 2 V9 H-34Z" fill={LEAF_DARK} />
      <path d="M-15 0 V-22 H15 V0Z" fill="#E4D8EC" stroke="#A892C0" strokeWidth="0.700" /><path d="M-19 -22 Q-9 -26 0 -39 Q9 -26 19 -22Z" fill="#6A4A7E" /><circle cx="0" cy="-40" r="1.800" fill={GOLD} />
      {calm
        ? <><circle cx="0" cy="-10" r="16" fill={GOLD} opacity="0.350" /><rect x="-7" y="-18" width="14" height="18" fill="#FBE9A8" /><path d="M-7 -18 L-13 -16 V1 L-7 0Z M7 -18 L13 -16 V1 L7 0Z" fill="#8A6AA0" /><path d="M-2.500 0 Q-4 -8 0 -8 Q4 -8 2.500 0Z" fill="#6A4A7E" /><circle cx="0" cy="-11" r="3.300" fill="#F2CDB0" /><circle cx="-1.500" cy="-11" r="1.400" fill={PAPER} stroke={DARK} strokeWidth="0.500" /><circle cx="1.500" cy="-11" r="1.400" fill={PAPER} stroke={DARK} strokeWidth="0.500" /><path d="M-3.300 -12 Q0 -17 3.300 -12Z" fill="#A8542E" />{[[-22, -20, WATER], [21, -26, RED], [-19, -8, GOLD], [23, -12, PAPER], [-9, -33, PAPER]].map(([x, y, c]) => <path key={`${x}`} transform={`translate(${x} ${y})`} d="M0 0 Q-3.500 -4 -3.500 0.500 Q-2 3 0 1 Q2 3 3.500 0.500 Q3.500 -4 0 0Z" fill={String(c)} stroke={DARK} strokeWidth="0.400" />)}</>
        : <><rect x="-7" y="-18" width="14" height="18" fill="#8A6AA0" stroke="#4A3260" strokeWidth="0.700" /><path d="M0 -18 V0" stroke="#FBE9A8" strokeWidth="1.200" />{[-15, -11, -7, -3].map((y) => <path key={y} d={`M-5.500 ${y} H-1.500 M1.500 ${y} H5.500`} stroke="#FBE9A8" strokeWidth="0.700" />)}</>}
      <g fill={LEAF}><circle cx="-26" cy="0" r="6" /><circle cx="27" cy="1" r="5" /></g><g fill={RED}><circle cx="-27" cy="-2" r="1.200" /><circle cx="-24" cy="1" r="1.200" /><circle cx="28" cy="0" r="1.200" /></g>
    </g>
  );
}

/** Notre-Dame : les deux tours et la Stryge accoudée au-dessus de la ville. */
function NotreDameStryge({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-24 0 V-40 H-10 V-26 H4 V-40 H18 V0Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.800" /><path d="M-25 -41 H-9 M3 -41 H19 M-24 -26 H18 M-24 -13 H18" stroke={SHADE} strokeWidth="2" />
      {[-20.500, -14, 7.500, 14].map((x) => <path key={x} d={`M${x - 1.700} -28 V-35 Q${x} -38 ${x + 1.700} -35 V-28Z`} fill={DARK} />)}
      <circle cx="-3" cy="-19.500" r="4.700" fill={calm ? GOLD : WATER} stroke={SHADE} strokeWidth="1.300" /><path d="M-7.500 -19.500 H1.500 M-3 -24 V-15" stroke={SHADE} strokeWidth="0.700" />{[-17, -3, 11].map((x) => <path key={x} d={`M${x - 3.500} 0 V-6 Q${x} -11 ${x + 3.500} -6 V0Z`} fill={WOOD} stroke={SHADE} strokeWidth="0.700" />)}
      <g transform="translate(22 0)"><rect x="-9" y="-8" width="20" height="9" fill="#C9C2B2" stroke="#9A927E" strokeWidth="0.700" /><path d="M-6 -8 Q-12 -14 -9 -23 Q-4 -18 -2 -11Z M6 -8 Q13 -14 11 -23 Q6 -18 3 -11Z" fill="#74727C" /><path d="M-5 -8 Q-5 -15 0 -15 Q5 -15 5 -8Z" fill="#8E8C94" /><circle cx="0" cy="-18" r="4.500" fill="#9A98A0" /><path d="M-3 -21.500 L-4 -26 L-0.800 -22.500Z M3 -21.500 L4 -26 L0.800 -22.500Z" fill="#74727C" /><circle cx="-1.700" cy="-18.500" r="0.800" fill={DARK} /><circle cx="1.700" cy="-18.500" r="0.800" fill={DARK} />{calm ? <path d="M-1.800 -15.800 Q0 -14.600 1.800 -15.800" stroke={DARK} strokeWidth="0.700" fill="none" /> : <path d="M-0.900 -16 V-13.500 Q0 -12.500 0.900 -13.500 V-16Z" fill={RED} />}<path d="M-5 -8 L-3 -14 M5 -8 L3 -14" stroke="#74727C" strokeWidth="1.800" strokeLinecap="round" /></g>
    </g>
  );
}

/** Sous l'Opéra : le palais Garnier, le lac noir et la barque du Fantôme. */
function OperaLake({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-26 -14 V-30 H26 V-14Z" fill={TUFFEAU} stroke={SHADE} strokeWidth="0.700" /><path d="M-13 -30 Q-12 -41 0 -41 Q12 -41 13 -30Z" fill="#6AA08A" /><path d="M-2 -41 L0 -46 L2 -41Z" fill={GOLD} /><circle cx="-23" cy="-32" r="2" fill={GOLD} /><circle cx="23" cy="-32" r="2" fill={GOLD} />{[-20, -10, 0, 10, 20].map((x) => <path key={x} d={`M${x - 3} -14 V-23 Q${x} -27 ${x + 3} -23 V-14Z`} fill={calm ? GOLD : DARK} />)}
      <path d="M-32 -13 H32 V9 H-32Z" fill="#2E2A3E" /><path d="M-32 -13 Q-24 -2 -22 9 M32 -13 Q24 -2 22 9" stroke="#4A445E" strokeWidth="2" fill="none" /><path d="M-28 1 H28 V9 H-28Z" fill="#35506E" /><path d="M-20 5 h8 M4 7 h9 M14 4 h6" stroke={WATER} strokeWidth="0.800" />
      <path d="M-13 0 H11 Q8 5 4 5 H-7 Q-11 5 -13 0Z" fill={WOOD} />
      {calm
        ? <><path d="M-3 -1 Q-3.500 -6 0 -6 Q3.500 -6 3 -1Z" fill={PAPER} stroke={SHADE} strokeWidth="0.500" /><circle cx="-1" cy="-3.500" r="0.900" fill={DARK} /><path d="M5 -0.500 V-6" stroke={LEAF} strokeWidth="1" /><circle cx="5" cy="-7" r="1.900" fill={RED} /></>
        : <><path d="M-6 0 Q-6 -9 -1 -9 Q4 -9 4 0Z" fill="#15111C" /><circle cx="-1" cy="-10.500" r="3" fill="#E2C8A8" /><path d="M-1 -13.500 Q3 -13 2 -9 L-1 -8.500Z" fill={PAPER} /><path d="M-4 -11 Q-4 -14.500 -1 -14.500 Q2 -14.500 2 -12 Q-1 -13.500 -4 -11Z" fill="#15111C" /><path d="M3 -6 L14 4" stroke="#A86C3E" strokeWidth="1.400" strokeLinecap="round" /></>}
      <path d="M-14 -7 v4 M17 -8 v4" stroke={GOLD} strokeWidth="1.600" /><circle cx="-14" cy="-8.500" r="1.300" fill={PUMPKIN} /><circle cx="17" cy="-9.500" r="1.300" fill={PUMPKIN} />
    </g>
  );
}

/** Studio de verre de Montreuil : la Lune de carton, la caméra, la fusée. */
function MoonStudio({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-30 0 V-26 L0 -42 L30 -26 V0Z" fill="#2E3E6A" stroke={PAPER} strokeWidth="1.500" /><path d="M-30 -26 H30 M-15 0 V-34 M15 0 V-34 M0 -26 V-42" stroke={PAPER} strokeWidth="0.700" opacity="0.600" />
      <g fill={GOLD}>{[[-23, -20], [-20, -8], [23, -19], [9, -32], [-9, -31]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="1.200" />)}</g>
      <circle cx="-3" cy="-16" r="11" fill="#F6ECC8" stroke="#D8C68E" strokeWidth="1" /><circle cx="-7" cy="-18" r="1.400" fill={DARK} /><path d="M-7.500 -11 Q-3 -7.500 1.500 -11" stroke={DARK} strokeWidth="1" fill="none" strokeLinecap="round" /><circle cx="-10" cy="-11" r="1.500" fill="#E8D8A2" /><circle cx="-3" cy="-23.500" r="1.200" fill="#E8D8A2" />
      <g transform="translate(1 -18) rotate(40)"><path d="M-2.300 0 V-8 Q0 -13 2.300 -8 V0Z" fill="#8A929E" stroke={DARK} strokeWidth="0.700" /></g>{calm && <path d="M1 -14.500 q-1.500 3 0 3.800 q1.700 -0.800 0 -3.800Z" fill={WATER} />}
      <g transform="translate(20 4)"><path d="M0 -8 L-5 3 M0 -8 L5 3 M0 -8 V3" stroke={WOOD} strokeWidth="1.300" /><rect x="-5" y="-16" width="10" height="8" fill="#A86C3E" stroke="#5A3418" strokeWidth="0.700" /><rect x="-9" y="-14" width="4" height="4" fill={DARK} /><circle cx="6.500" cy="-12" r="1.600" fill="none" stroke={DARK} strokeWidth="1" /></g>
      {calm && <g transform="translate(-20 5)"><rect x="-7" y="-9" width="14" height="9" fill={DARK} /><path d="M-7 -9 L6 -13 L7 -10.500 L-6.500 -7.500Z" fill={PAPER} stroke={DARK} strokeWidth="0.500" /><path d="M-4 -5.500 H4 M-4 -3 H2" stroke={PAPER} strokeWidth="0.800" /></g>}
    </g>
  );
}

/** Salle Labrouste : coupoles, colonnes fines, rayonnages et lampe verte. */
function LabrousteRoom({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-32" y="-30" width="64" height="30" fill="#E8D8B8" />{[-21.300, 0, 21.300].map((x) => <g key={x}><path d={`M${x - 10.600} -28 Q${x} -46 ${x + 10.600} -28Z`} fill={PAPER} stroke={SHADE} strokeWidth="0.800" /><circle cx={x} cy="-36" r="2" fill={calm ? GOLD : DARK} /><path d={`M${x - 8} -30 Q${x} -41 ${x + 8} -30`} stroke={WATER} strokeWidth="0.800" fill="none" /></g>)}
      <g>{[-28, -17, -6, 5, 16].map((x, i) => <g key={x}><rect x={x} y="-22" width="10" height="18" fill={WOOD} />{[-17, -11, -5].map((y) => <g key={y}>{[1, 3, 5, 7].map((d, j) => <rect key={d} x={x + d} y={y - 4} width="1.600" height="4" fill={[RED, LEAF, WATER, GOLD][(i + j) % 4]} />)}</g>)}</g>)}</g>
      {[-32, -10.700, 10.700, 32].map((x) => <path key={x} d={`M${x} 0 V-28`} stroke={SLATE} strokeWidth="1.500" />)}
      <path d="M-20 -1 H20 V2 H-20Z" fill="#5A3418" /><path d="M-17 2 V8 M17 2 V8" stroke="#5A3418" strokeWidth="2" />
      <path d="M-9 -1 V-7" stroke={GOLD} strokeWidth="1.300" /><path d="M-14 -7 Q-9 -13 -4 -7Z" fill={LEAF} />{calm && <path d="M-14 -7 H-4 L1 -1 H-19Z" fill={GOLD} opacity="0.500" />}
      <path d="M2 -2 Q6 -5 9 -2 Q12 -5 16 -2 V-0.500 H2Z" fill={PAPER} stroke={SHADE} strokeWidth="0.600" />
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
  // Labyrinthe de Versailles : l'entrée, la pelote de fil et la première fontaine
  'delfa2-w1': (calm) => (<><Hedge x={-16} y={11} w={26} arch /><Basin x={14} y={13} calm={calm} /><ThreadBall x={-24} y={18} /></>),
  // Le bosquet du Paon : une plume bleue sur le socle
  'delfa2-w2': (calm) => (<><Hedge x={-24} y={10} w={20} /><Plinth x={-7} y={14}><path d="M0 -12.5 Q-7 -24 0 -33 Q7 -24 0 -12.5Z" fill="#3E8A5A" /><circle cx="0" cy="-26" r="3" fill={GOLD} /><circle cx="0" cy="-26" r="1.7" fill="#1F2F6A" /></Plinth><Basin x={19} y={14} calm={calm} h={20} /></>),
  // La course : la Tortue devant la ligne d'arrivée
  'delfa2-w3': (calm) => (<><Hedge x={-23} y={9} w={22} /><Tortoise x={calm ? 9 : -12} y={16} s={1.2} /><Flag x={7} y={13} s={1.1} />{calm && <Basin x={27} y={11} calm s={0.65} />}</>),
  // Le dîner du Renard et de la Grue
  'delfa2-w4': (calm) => (<><Hedge x={24} y={9} w={20} arch /><VaseAndPlate x={-12} y={15} s={1.2} /><Basin x={19} y={17} calm={calm} s={0.7} /></>),
  // La grotte du vieux Dragon
  'delfa2-w5': (calm) => (<><DragonRock x={-10} y={13} s={1.15} calm={calm} /><Basin x={21} y={16} calm={calm} s={0.8} h={24} /></>),
  // La volière du Perroquet
  'delfa2-w6': (calm) => (<><Hedge x={22} y={10} w={24} /><Aviary x={-8} y={14} s={1.1} calm={calm} /><Basin x={22} y={17} calm={calm} s={0.7} /></>),
  // Le bassin des Grenouilles
  'delfa2-w7': (calm) => (<><Hedge x={-18} y={5} w={26} /><LilyPond x={2} y={13} calm={calm} /></>),
  // Le tribunal du Singe
  'delfa2-w8': (calm) => (<><Hedge x={-19} y={10} w={24} arch /><Plinth x={5} y={15}><g transform="translate(0 -12.5)"><Scales x={0} y={0} calm={calm} /></g></Plinth><Basin x={26} y={16} calm={calm} s={0.65} /></>),
  // Les Grandes Eaux devant le château
  'delfa2-final': (calm) => (<><Versailles x={0} y={9} /><Basin x={-18} y={17} calm s={0.6} /><Basin x={18} y={17} calm s={0.6} />{calm && <Basin x={0} y={19} calm s={0.7} h={26} />}</>),
  // Bretagne : la ronde des Korrigans entre les menhirs
  'delfb1-w1': (calm) => (<><Menhirs x={0} y={14} calm={calm} /></>),
  // Poitou : la tour de Mélusine à Lusignan
  'delfb1-w2': (calm) => (<><FairyTower x={-4} y={15} s={0.95} calm={calm} /><Tree x={24} y={14} s={0.8} /></>),
  // Flandre : le beffroi de Douai pavoisé
  'delfb1-w3': (calm) => (<><Cottage x={-19} y={14} s={0.8} /><Belfry x={4} y={14} calm={calm} s={0.9} /></>),
  // Ardennes : le rocher des quatre fils Aymon
  'delfb1-w4': (calm) => (<><AymonRock x={0} y={10} calm={calm} /></>),
  // Alsace : le nid sur le toit
  'delfb1-w5': (calm) => (<><Timbered x={2} y={15} calm={calm} s={0.9} /><Tree x={27} y={13} s={0.7} /></>),
  // Alpes : la pente du dahu
  'delfb1-w6': (calm) => (<><Alps x={0} y={14} calm={calm} /></>),
  // Provence : la Tarasque dans le Rhône
  'delfb1-w7': (calm) => (<><Tarascon x={0} y={13} calm={calm} /></>),
  // Gévaudan : la Bête et ses gazettes
  'delfb1-w8': (calm) => (<><BeastShadow x={0} y={14} calm={calm} /><Pages x={6} y={calm ? 15 : 2} s={0.8} calm={calm} /></>),
  // Paris : la grande Veillée
  'delfb1-final': () => (<><Fireside x={0} y={14} /></>),
  // Rue Saint-Benoît : le salon de l'Oiseau bleu
  'delfb2-w1': (calm) => (<><SalonHouse x={-3} y={14} calm={calm} s={0.95} /></>),
  // Le théâtre de la Chatte blanche
  'delfb2-w2': (calm) => (<><Playhouse x={0} y={14} calm={calm} /></>),
  // Le Pont au Change et ses changeurs
  'delfb2-w3': (calm) => (<><MoneyBridge x={0} y={8} calm={calm} /></>),
  // Les jardins du Palais-Royal
  'delfb2-w4': (calm) => (<><PalaisRoyal x={0} y={12} calm={calm} /></>),
  // Le bois de Vincennes
  'delfb2-w5': (calm) => (<><DoeWood x={0} y={12} calm={calm} /></>),
  // La place Royale
  'delfb2-w6': (calm) => (<><PlaceRoyale x={0} y={10} calm={calm} /></>),
  // L'Observatoire
  'delfb2-w7': (calm) => (<><Observatory x={2} y={15} calm={calm} /></>),
  // La cour du Louvre
  'delfb2-w8': (calm) => (<><LouvreFront x={0} y={9} calm={calm} /></>),
  // La séance à l'Académie : la porte est ouverte et les pages sont en ordre
  'delfb2-final': (calm) => (<><LouvreFront x={0} y={9} calm sphinx={false} /><Pages x={-16} y={18} s={0.9} calm={calm} /><Boot x={17} y={18} s={0.55} /></>),
  // Le café Procope, sous le regard de Micromégas
  'dalfc1-w1': (calm) => (<><CafeProcope x={-2} y={11} calm={calm} /></>),
  // L'atelier de Vaucanson
  'dalfc1-w2': (calm) => (<><DuckWorkshop x={1} y={13} calm={calm} /></>),
  // Le jardin du Luxembourg et le Phénix
  'dalfc1-w3': (calm) => (<><PhoenixGarden x={0} y={11} calm={calm} /></>),
  // Le quai des Orfèvres
  'dalfc1-w4': (calm) => (<><SpanielTrail x={0} y={9} calm={calm} /></>),
  // Les prés de la Villette
  'dalfc1-w5': (calm) => (<><BullMeadow x={0} y={9} calm={calm} /></>),
  // Le café de la Régence
  'dalfc1-w6': (calm) => (<><ChessCabinet x={0} y={14} calm={calm} /></>),
  // La montgolfière de Versailles
  'dalfc1-w7': (calm) => (<><BalloonFlight x={0} y={14} calm={calm} /></>),
  // Le bureau de la censure
  'dalfc1-w8': (calm) => (<><PrintingPress x={0} y={14} calm={calm} griffin /></>),
  // L'imprimerie de la rue Serpente : les pages sont revenues
  'dalfc1-final': (calm) => (<><PrintingPress x={0} y={13} calm /><Pages x={-4} y={18} s={0.85} calm={calm} /></>),
  // Le salon de l'Arsenal
  'dalfc2-w1': (calm) => (<><ArsenalHearth x={0} y={12} calm={calm} /></>),
  // Le bal de la Cafetière
  'dalfc2-w2': (calm) => (<><CoffeePotBall x={0} y={12} calm={calm} /></>),
  // La Vénus d'Ille
  'dalfc2-w3': (calm) => (<><BronzeVenus x={0} y={12} calm={calm} /></>),
  // Le Homard au Palais-Royal
  'dalfc2-w4': (calm) => (<><LobsterWalk x={0} y={12} calm={calm} /></>),
  // Le pavillon de la Fée aux gros yeux
  'dalfc2-w5': (calm) => (<><MothPavilion x={0} y={12} calm={calm} /></>),
  // La galerie de Notre-Dame
  'dalfc2-w6': (calm) => (<><NotreDameStryge x={0} y={12} calm={calm} /></>),
  // Le lac sous l'Opéra
  'dalfc2-w7': (calm) => (<><OperaLake x={0} y={12} calm={calm} /></>),
  // Le studio de Méliès
  'dalfc2-w8': (calm) => (<><MoonStudio x={0} y={12} calm={calm} /></>),
  // La salle Labrouste, à minuit : le livre est écrit, les bottes sont posées
  'dalfc2-final': (calm) => (<><LabrousteRoom x={0} y={10} calm={calm} /><Boot x={26} y={19} s={0.55} /></>),
};
