import type { ReactNode } from 'react';

/**
 * Mode histoire arabe (l'apprenti·e de Shéhérazade) : le décor de chaque île raconte son conte des Mille et Une Nuits.
 * CIMA A1 : maison du marchand au Perroquet, terrasse du Cheval d'ébène, échoppe à la lampe, caverne des quarante voleurs,
 * œuf du Rukh, souk aux épices, échoppe du Barbier, ville d'airain et palais de Shahrayar.
 * Dessins originaux, centrés sur (0, 0).
 */
const CLAY = '#E3BE8A';
const CLAY_DARK = '#C4945A';
const LIME = '#F6EAD2';
const TILE = '#2B7FA3';
const GOLD = '#E8B84A';
const NIGHT = '#2A2350';
const WOOD = '#7A4A2A';
const RED = '#B8402E';
const PALM = '#3F8A56';
const PALM_DARK = '#2A6640';
const BRASS = '#C98F3A';

type P = { x: number; y: number; s?: number };
const at = ({ x, y, s = 1 }: P) => `translate(${x} ${y}) scale(${s})`;

/** Palmier dattier. */
export function DatePalm({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-1.6 1 Q-0.4 -10 1 -19 L3 -19 Q1.8 -9 2 1Z" fill={WOOD} />
      <path d="M2 -20 Q-6 -27 -12 -19 Q-5 -22 2 -19Z M2 -20 Q10 -27 16 -19 Q9 -22 2 -19Z" fill={PALM} />
      <path d="M2 -20 Q-7 -20 -9 -11 Q-4 -17 2 -18Z M2 -20 Q11 -20 13 -11 Q8 -17 2 -18Z" fill={PALM_DARK} />
      <path d="M2 -19 Q-1 -29 4 -31 Q6 -26 3 -19Z" fill={PALM} />
      <circle cx="0.5" cy="-17" r="1.5" fill={RED} />
      <circle cx="4" cy="-17" r="1.5" fill={RED} />
    </g>
  );
}

/** Maison de terre : toit en terrasse, porte en arc outrepassé, moucharabieh. */
function ClayHouse({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-12" y="-18" width="24" height="18" fill={CLAY} />
      <path d="M-12 -18 v-3 h4 v3 h4 v-3 h4 v3 h4 v-3 h4 v3 h4 v-3 h0 v3Z" fill={CLAY} />
      <rect x="-12" y="-18" width="24" height="1.6" fill={CLAY_DARK} />
      <path d="M-7 0 V-6 Q-7.6 -11 -4 -11 Q-0.4 -11 -1 -6 V0Z" fill={TILE} />
      <rect x="3" y="-13" width="6" height="6" fill={WOOD} />
      <path d="M5 -13 v6 M7 -13 v6 M3 -11 h6 M3 -9 h6" stroke={CLAY} strokeWidth="0.6" />
    </g>
  );
}

/** Palais à coupoles, étoile d'or au sommet. */
function Palace({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-22" y="-14" width="44" height="14" fill={LIME} />
      <path d="M-9 -14 Q-13 -24 0 -32 Q13 -24 9 -14Z" fill={TILE} />
      <path d="M-20 -14 Q-22 -20 -15 -25 Q-8 -20 -10 -14Z M20 -14 Q22 -20 15 -25 Q8 -20 10 -14Z" fill={GOLD} />
      <path d="M0 -40 L1.4 -36.8 L4.8 -36.6 L2.2 -34.4 L3 -31.2 L0 -33 L-3 -31.2 L-2.2 -34.4 L-4.8 -36.6 L-1.4 -36.8Z" fill={GOLD} />
      <path d="M-4 0 V-6 Q-5 -12 0 -12 Q5 -12 4 -6 V0Z" fill={NIGHT} />
      {[-17, -10, 10, 17].map((x) => <path key={x} d={`M${x - 2} -2 V-6 Q${x} -11 ${x + 2} -6 V-2Z`} fill={TILE} />)}
    </g>
  );
}

/** Cage dorée du Perroquet (il y dort une fois l'île terminée). */
function Cage({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm && <><ellipse cx="0" cy="-7" rx="3.4" ry="4.6" fill={PALM} /><circle cx="0" cy="-12" r="2.6" fill={RED} /></>}
      <path d="M-7 -2 V-10 Q-7 -18 0 -18 Q7 -18 7 -10 V-2Z M-3.5 -2 V-15 M0 -2 V-18 M3.5 -2 V-15" fill="none" stroke={GOLD} strokeWidth="1.2" />
      <rect x="-8" y="-3" width="16" height="3" rx="1" fill={BRASS} />
      <circle cx="0" cy="-19.5" r="1.6" fill="none" stroke={GOLD} strokeWidth="1" />
    </g>
  );
}

/** Tapis volant, au-dessus du jardin. */
function Carpet({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-13 -2 Q-6 -8 0 -3 Q7 2 13 -4 L11 1 Q6 6 0 1 Q-6 -4 -12 2Z" fill={RED} />
      <path d="M-11 -1 Q-6 -5 0 -1 Q6 3 11 -1" fill="none" stroke={GOLD} strokeWidth="1.2" />
    </g>
  );
}

/** Lampe à huile sur son coussin ; la fumée bleue s'en va quand le Génie est rentré. */
function Lamp({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {!calm && <path d="M13 -10 Q20 -16 14 -21 Q7 -26 14 -33" fill="none" stroke="#7CC4E8" strokeWidth="4" strokeLinecap="round" opacity="0.85" />}
      <rect x="-10" y="-3" width="20" height="4" rx="2" fill={RED} />
      <path d="M-8 -7 Q-6 -3 0 -3 Q7 -3 13 -10 Q8 -9 6 -10 H-6 Q-9 -10 -8 -7Z" fill={GOLD} />
      <path d="M-7 -9 Q-13 -9 -11 -5 Q-9 -4 -7 -5" fill="none" stroke={BRASS} strokeWidth="1.4" />
      <path d="M-4 -10 Q0 -14 4 -10Z" fill={BRASS} />
    </g>
  );
}

/** Caverne d'Ali Baba : la roche s'ouvre sur l'or quand le Chef est vaincu. */
function TreasureCave({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-24 0 Q-22 -20 -8 -26 Q2 -32 12 -23 Q24 -16 24 0Z" fill="#A8794E" />
      <path d="M-24 0 Q-20 -14 -8 -20 Q-14 -8 -13 0Z" fill="#8C6240" />
      {calm ? (
        <><path d="M-8 0 V-9 Q-8 -17 1 -17 Q10 -17 10 -9 V0Z" fill={NIGHT} /><ellipse cx="1" cy="-1" rx="7" ry="3.4" fill={GOLD} /><circle cx="-1" cy="-4" r="1.6" fill="#FFE9A8" /><circle cx="4" cy="-3.6" r="1.3" fill={RED} /></>
      ) : (
        <><path d="M-8 0 V-9 Q-8 -17 1 -17 Q10 -17 10 -9 V0Z" fill="#6E4C32" /><path d="M1 -17 L-1 -10 L2 -6 L0 0" stroke={NIGHT} strokeWidth="1" fill="none" /></>
      )}
    </g>
  );
}

/** Grandes jarres de terre cuite. */
function Jars({ ...p }: P) {
  return (
    <g transform={at(p)}>
      {[-7, 0, 7].map((x, i) => (
        <g key={x} transform={`translate(${x} ${i === 1 ? 1.5 : 0})`}>
          <path d="M-2 -10 H2 Q4 -7 3.4 -3 Q2.6 0 0 0 Q-2.6 0 -3.4 -3 Q-4 -7 -2 -10Z" fill={i === 1 ? CLAY_DARK : RED} />
          <rect x="-2.4" y="-11.4" width="4.8" height="1.8" rx="0.8" fill={WOOD} />
        </g>
      ))}
    </g>
  );
}

/** Œuf du Rukh dans son nid ; il se fend quand l'oiseau est apaisé. */
function RukhEgg({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-12 -4 Q-12 -26 0 -28 Q12 -26 12 -4Z" fill={LIME} />
      <path d="M4 -25 Q10 -18 9 -8" stroke="#FFFFFF" strokeWidth="2.4" fill="none" strokeLinecap="round" />
      {calm && <path d="M-12 -14 L-7 -17 L-4 -12 L1 -17 L5 -12 L12 -15" fill="none" stroke={CLAY_DARK} strokeWidth="1.4" />}
      <path d="M-18 -4 Q0 4 18 -4 L15 2 Q0 7 -15 2Z" fill={WOOD} />
      <path d="M-15 -2 L-10 3 M-6 0 L-1 4 M4 0 L8 3 M12 -2 L9 2" stroke={CLAY} strokeWidth="1" />
    </g>
  );
}

/** Boutre à voile latine. */
function Dhow({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-14 -4 H12 L16 -8 Q12 2 6 3 H-8 Q-13 1 -14 -4Z" fill={WOOD} />
      <path d="M-2 -4 V-20" stroke={WOOD} strokeWidth="1.4" />
      <path d="M-9 -7 L6 -26 Q9 -14 5 -7Z" fill={LIME} />
    </g>
  );
}

/** Étal du souk : auvent rayé et cônes d'épices. */
function SpiceStall({ awning = RED, ...p }: P & { awning?: string }) {
  return (
    <g transform={at(p)}>
      <path d="M-11 0 V-17 M11 0 V-17" stroke={WOOD} strokeWidth="1.6" />
      <path d="M-13 -16 L-10 -22 H10 L13 -16Z" fill={awning} />
      <path d="M-7 -22 L-8 -16 H-4 L-4 -22Z M1 -22 V-16 H5 L4 -22Z" fill={LIME} />
      <rect x="-11" y="-6" width="22" height="6" fill={CLAY_DARK} />
      <path d="M-10 -6 L-7 -12 L-4 -6Z" fill={GOLD} />
      <path d="M-3 -6 L0 -12 L3 -6Z" fill={RED} />
      <path d="M4 -6 L7 -12 L10 -6Z" fill={PALM} />
    </g>
  );
}

/** Échoppe du Barbier : bassin de cuivre pendu, sablier. */
function BarberShop({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <rect x="-13" y="-20" width="26" height="20" fill={LIME} />
      <path d="M-15 -20 H15 L13 -15 H-13Z" fill={TILE} />
      <path d="M-9 0 V-8 Q-9 -13 -4 -13 Q1 -13 1 -8 V0Z" fill={WOOD} />
      <circle cx="7" cy="-9" r="3.6" fill={BRASS} />
      <circle cx="7" cy="-9" r="1.8" fill={GOLD} />
      <g transform="translate(20 0)">
        <path d="M-4 0 H4 M-4 -12 H4" stroke={WOOD} strokeWidth="1.6" strokeLinecap="round" />
        <path d="M-3 -12 L0 -6 L-3 0 H3 L0 -6 L3 -12Z" fill="#DDEFF5" stroke={BRASS} strokeWidth="0.7" />
        <path d={calm ? 'M-2.4 -0.4 L0 -4 L2.4 -0.4Z' : 'M-2.2 -10.8 H2.2 L0 -6.4Z'} fill={GOLD} />
      </g>
    </g>
  );
}

/** Ville d'airain : murailles de métal et tours aux portes closes (elles s'ouvrent une fois l'inscription lue). */
function BrassCity({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-24 0 V-13 h3 v-3 h4 v3 h4 v-3 h4 v3 h18 v-3 h4 v3 h4 v-3 h4 v3 h3 V0Z" fill={BRASS} />
      <path d="M-13 -13 V-24 Q-9 -31 -5 -24 V-13Z M5 -13 V-24 Q9 -31 13 -24 V-13Z" fill="#A9742C" />
      <path d="M-13 -24 Q-9 -33 -5 -24Z M5 -24 Q9 -33 13 -24Z" fill={GOLD} />
      <path d="M-5 0 V-7 Q-5 -12 0 -12 Q5 -12 5 -7 V0Z" fill={calm ? '#FFE9A8' : '#5E3F18'} />
      {!calm && <path d="M0 -12 V0" stroke={BRASS} strokeWidth="0.8" />}
    </g>
  );
}

/** Dunes. */
function Dunes({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-14 0 Q-6 -9 2 -4 Q8 -9 16 0Z" fill={CLAY} />
      <path d="M2 -4 Q8 -9 16 0 H6 Q6 -3 2 -4Z" fill={CLAY_DARK} opacity="0.6" />
    </g>
  );
}

/** Guirlande de lanternes ; elles s'allument toutes quand l'histoire est finie. */
function Lanterns({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-18 -8 Q0 2 18 -8" fill="none" stroke={WOOD} strokeWidth="0.9" />
      {[-12, -4, 4, 12].map((x, i) => (
        <g key={x} transform={`translate(${x} ${i === 0 || i === 3 ? -3.4 : -1.8})`}>
          <path d="M-2.2 1 L0 -1 L2.2 1 L1.8 6 H-1.8Z" fill={calm || i % 2 ? GOLD : NIGHT} />
        </g>
      ))}
    </g>
  );
}

export const ARABIC_SCENES: Record<string, (calm: boolean) => ReactNode> = {
  // Bagdad : la maison du marchand et la cage du Perroquet
  'cimaa1-w1': (calm) => (<><ClayHouse x={-14} y={12} s={1.1} /><Cage x={11} y={14} calm={calm} /><DatePalm x={28} y={12} s={0.8} /></>),
  // La terrasse du palais, d'où s'envole le Cheval d'ébène
  'cimaa1-w2': (calm) => (<><Palace x={-8} y={13} s={0.85} />{!calm && <Carpet x={24} y={-14} />}<DatePalm x={26} y={12} s={0.8} /></>),
  // L'échoppe et la lampe du Génie
  'cimaa1-w3': (calm) => (<><ClayHouse x={-18} y={11} s={0.9} /><Lamp x={8} y={14} s={1.1} calm={calm} /></>),
  // La caverne aux quarante jarres
  'cimaa1-w4': (calm) => (<><TreasureCave x={-8} y={13} calm={calm} /><Jars x={26} y={14} /></>),
  // L'œuf du Rukh et le boutre de Sindbad
  'cimaa1-w5': (calm) => (<><RukhEgg x={-10} y={11} calm={calm} /><Dhow x={22} y={13} s={0.85} /></>),
  // Le souk aux mille épices
  'cimaa1-w6': () => (<><SpiceStall x={-15} y={13} /><SpiceStall x={13} y={14} s={0.9} awning={TILE} /><DatePalm x={33} y={11} s={0.65} /></>),
  // L'échoppe du Barbier et le sablier du rendez-vous
  'cimaa1-w7': (calm) => (<><BarberShop x={-8} y={13} calm={calm} /><DatePalm x={-32} y={11} s={0.65} /></>),
  // La ville d'airain au milieu des dunes
  'cimaa1-w8': (calm) => (<><Dunes x={-26} y={10} /><BrassCity x={0} y={12} calm={calm} /><Dunes x={28} y={13} s={0.8} /></>),
  // Le palais de Shahrayar et les lanternes de Shéhérazade
  'cimaa1-final': (calm) => (<><Palace x={0} y={12} /><Lanterns x={0} y={15} calm={calm} /></>),
};
