import type { ReactNode } from 'react';

/**
 * Mode histoire arabe (l'apprenti·e de Shéhérazade) : le décor de chaque île raconte son conte des Mille et Une Nuits.
 * CIMA A1 : maison du marchand au Perroquet, terrasse du Cheval d'ébène, échoppe à la lampe, caverne des quarante voleurs,
 * œuf du Rukh, souk aux épices, échoppe du Barbier, ville d'airain et palais de Shahrayar.
 * CIMA A2 : filet et flacon de l'Ifrit, fontaine au trésor, cité sous la mer, teinturerie d'Alexandrie, chambre du Calife
 * d'un jour, jardin de la pomme, festin et caravane de Maarouf, Arbre des îles Waq-Waq, banquet du Calife.
 * CIMA B1 : cuisine de Badr al-Din, jarres d'olives, montagne aux pierres noires, lac aux quatre couleurs, pupitre de
 * Tawaddud, ruelle de Dalila, plage du Singe aux trésors, salle des neuf statues, café du conteur à Damas.
 * CIMA B2 : tour aux serrures, cheval d'ébène en vol, porte aux lettres d'or, puits de la Reine des serpents, livre du
 * médecin Douban, barque du Faux Calife, trône de Boudour, tribune des sept vizirs, bibliothèque de Cordoue.
 * CIMA C1 : dîner du Bossu, noyer du Djinn, montagne d'aimant, île du Paon, les trois cadeaux et la tente de la Fée,
 * banquet de Zumurrud, jardin aux lampes d'Anis al-Jalis, tombe et chameau de Hatim, terrasses de Fès.
 * CIMA C2 : coffre des trois pommes, sept portes de Judar, boîte d'onguent, milan au turban, Iram aux colonnes, pupitre de
 * l'enfant vizir, chambre close d'Ibrahim, chambre du roi Shahrayar, Ville ronde de Bagdad.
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

/** Filet du pêcheur qui sèche ; le flacon de cuivre fume tant que l'Ifrit est dehors. */
function NetAndFlask({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-26 0 V-18 M-4 0 V-18" stroke={WOOD} strokeWidth="1.6" strokeLinecap="round" />
      <path d="M-26 -17 Q-15 -11 -4 -17 L-6 -3 Q-15 1 -24 -3Z" fill={LIME} opacity="0.35" />
      <path d="M-26 -17 Q-15 -11 -4 -17 M-25 -12 Q-15 -6 -5 -12 M-24 -7 Q-15 -1 -6 -7 M-20 -14 L-19 -1 M-15 -13.6 V-0.4 M-10 -14 L-11 -1" fill="none" stroke={LIME} strokeWidth="0.9" />
      {!calm && <path d="M13 -17 Q5 -24 13 -29 Q22 -34 13 -41" fill="none" stroke="#5E5078" strokeWidth="5" strokeLinecap="round" opacity="0.85" />}
      <path d="M11 -15 H15 V-10 Q21 -8 21 -3 Q21 2 13 2 Q5 2 5 -3 Q5 -8 11 -10Z" fill={BRASS} />
      <path d="M7 -4 H19" stroke={GOLD} strokeWidth="1.2" />
      {calm && <rect x="10" y="-18" width="6" height="3.4" rx="1" fill={RED} />}
    </g>
  );
}

/** Fontaine du jardin ; le trésor apparaît à son pied quand le rêve est compris. */
function Fountain({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M0 -14 Q-7 -22 -10 -11 M0 -14 Q7 -22 10 -11 M0 -14 V-21" fill="none" stroke="#9AD6EC" strokeWidth="1.6" strokeLinecap="round" />
      <path d="M-7 -13 H7 L4 -9 H-4Z" fill={LIME} />
      <rect x="-1.6" y="-10" width="3.2" height="6" fill={LIME} />
      <path d="M-15 -5 H15 L13 2 H-13Z" fill={TILE} />
      <ellipse cx="0" cy="-5" rx="15" ry="2.6" fill="#9AD6EC" />
      {calm && <><path d="M12 4 V-1 Q12 -5 18 -5 Q24 -5 24 -1 V4Z" fill={WOOD} /><path d="M12 0 H24" stroke={GOLD} strokeWidth="1.4" /><circle cx="15" cy="-5" r="1.7" fill={GOLD} /><circle cx="19" cy="-6" r="1.9" fill="#FFE9A8" /></>}
    </g>
  );
}

/** Minaret du Caire, trois étages et croissant. */
function Minaret({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <rect x="-4.5" y="-18" width="9" height="18" fill={CLAY} />
      <rect x="-6" y="-20" width="12" height="2.4" fill={CLAY_DARK} />
      <rect x="-3.2" y="-31" width="6.4" height="11" fill={LIME} />
      <rect x="-4.6" y="-32.4" width="9.2" height="2" fill={CLAY_DARK} />
      <path d="M-2.6 -32 Q-4 -38 0 -42 Q4 -38 2.6 -32Z" fill={TILE} />
      <circle cx="0" cy="-44" r="1.5" fill={GOLD} />
      <path d="M-1.6 0 V-6 Q0 -10 1.6 -6 V0Z M-1 -24 V-27 Q0 -29.4 1 -27 V-24Z" fill={NIGHT} />
    </g>
  );
}

/** Cité du peuple de la mer : coupoles de nacre, algues et bulles. */
function SeaCity({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="-6" rx="30" ry="21" fill="#7FC6DA" opacity="0.4" />
      <path d="M-14 4 V-7 Q-14 -16 -6 -16 Q2 -16 2 -7 V4Z M4 4 V-3 Q4 -10 11 -10 Q18 -10 18 -3 V4Z" fill="#F3DDE8" />
      <path d="M-6 -16 L-14 -8 M-6 -16 V-7 M-6 -16 L2 -8 M11 -10 L5 -3 M11 -10 L17 -3" stroke="#D89AB4" strokeWidth="1" />
      <path d="M-8.6 4 V-1 Q-6 -5 -3.4 -1 V4Z M9 4 V1 Q11 -2 13 1 V4Z" fill={calm ? '#FFE9A8' : NIGHT} />
      <path d="M-22 5 Q-26 -2 -21 -7 Q-18 -12 -22 -17 M23 5 Q27 -1 22 -6 Q20 -10 24 -14" fill="none" stroke={PALM} strokeWidth="2.4" strokeLinecap="round" />
      {[[-1, -22, 1.6], [6, -18, 1.2], [16, -20, 2]].map(([x, y, r]) => <circle key={x} cx={x} cy={y} r={r} fill="none" stroke="#FFFFFF" strokeWidth="0.8" />)}
      {calm && [-2, 1.5, 5].map((x) => <circle key={x} cx={x} cy="5" r="1.7" fill="#FFFFFF" />)}
    </g>
  );
}

/** Teinturerie : trois cuves et la corde où sèchent les étoffes rendues. */
function DyeWorks({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-24 0 V-26 M24 0 V-26" stroke={WOOD} strokeWidth="1.8" strokeLinecap="round" />
      <path d="M-24 -25 Q0 -20 24 -25" fill="none" stroke={WOOD} strokeWidth="0.9" />
      {([[-19, TILE], [-6, RED], [7, PALM]] as const).map(([x, c]) => <path key={x} d={`M${x} -23 h11 v13 q-3 2 -5.5 0 q-3 -2 -5.5 0Z`} fill={calm ? c : LIME} />)}
      {([[-15, TILE], [0, RED], [15, PALM]] as const).map(([x, c]) => <g key={x}><path d={`M${x - 6} -4 H${x + 6} L${x + 5} 3 H${x - 5}Z`} fill={CLAY_DARK} /><ellipse cx={x} cy="-4" rx="6" ry="2" fill={c} /></g>)}
    </g>
  );
}

/** Lit à baldaquin du Calife d'un jour. */
function RoyalBed({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-17 0 V-22 M17 0 V-22" stroke={GOLD} strokeWidth="1.8" />
      <path d="M-20 -21 Q0 -34 20 -21 Q15 -17 10 -21 Q5 -17 0 -21 Q-5 -17 -10 -21 Q-15 -17 -20 -21Z" fill="#8F3A6A" />
      <path d="M-17 -20 Q-10 -12 -16 -4Z M17 -20 Q10 -12 16 -4Z" fill="#C97AA0" />
      <rect x="-17" y="-7" width="34" height="7" rx="1.5" fill={GOLD} />
      <path d="M-8 -7 Q2 -13 16 -7Z" fill={TILE} />
      <ellipse cx="-11" cy="-8" rx="4.6" ry="2.6" fill={LIME} />
      {!calm && <><circle cx="-9" cy="-10" r="2.8" fill="#D8A878" /><text x="-3" y="-13" fontSize="6" fontWeight="800" fill={LIME}>z</text></>}
      {calm && <path d="M-5 -14 l1.6 -4 l2.6 2.6 l2.6 -3.6 l2.6 3.6 l2.6 -2.6 l1.6 4Z" fill={GOLD} />}
    </g>
  );
}

/** Pommier de Samarcande, chargé de fruits une fois la princesse guérie. */
function AppleTree({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-2 1 Q-1 -8 -3 -13 H4 Q2 -8 3 1Z" fill={WOOD} />
      <path d="M-15 -13 Q-20 -23 -10 -26 Q-6 -35 3 -31 Q14 -34 15 -24 Q21 -16 12 -12 Q0 -8 -15 -13Z" fill={PALM} />
      {(calm ? [[-9, -18], [-2, -25], [6, -17], [11, -23], [1, -14]] : [[1, -21]]).map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.4" fill={RED} />)}
    </g>
  );
}

/** Chameau de caravane avec son ballot. */
function Camel({ load = RED, ...p }: P & { load?: string }) {
  return (
    <g transform={at(p)}>
      <path d="M-9 0 V-9 M-6 0 V-9 M5 0 V-9 M8 0 V-9" stroke={CLAY_DARK} strokeWidth="1.8" strokeLinecap="round" />
      <path d="M-11 -8 Q-11 -14 -5 -14 Q-1 -21 4 -14 Q9 -13 11 -10 Q14 -12 14 -18 Q14 -21 18 -21 Q22 -20 21 -18 L17 -17 Q17 -8 9 -7 H-9Z" fill="#D8A860" />
      <path d="M-5 -14 Q0 -20 5 -14 L6 -9 H-6Z" fill={load} />
      <path d="M-5.6 -11 H5.6" stroke={GOLD} strokeWidth="1.2" />
    </g>
  );
}

/** Table basse du festin : plateau de cuivre, riz, gâteaux et théière. */
function FeastTable({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-10 1 L-8 -5 M10 1 L8 -5" stroke={WOOD} strokeWidth="2" />
      <ellipse cx="0" cy="-6" rx="15" ry="3.6" fill={BRASS} />
      <path d="M-11 -7 Q-7 -14 -3 -7Z" fill={LIME} />
      <path d="M-1 -7 h5 l-2.5 -4Z M4 -7 h5 l-2.5 -4Z" fill={GOLD} />
      <path d="M8 -8 Q8 -13 11 -13 Q14 -13 14 -8Z M14 -11 l3 -2" fill={TILE} stroke={TILE} strokeWidth="1" />
    </g>
  );
}

/** Arbre des îles Waq-Waq : ses fruits ont un visage, les yeux clos quand il est apaisé. */
function WaqTree({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-4 2 Q-2 -9 -11 -17 M4 2 Q2 -9 12 -17 M0 2 V-18" stroke={WOOD} strokeWidth="4" fill="none" strokeLinecap="round" />
      <path d="M-22 -16 Q-28 -27 -16 -30 Q-10 -41 1 -36 Q14 -41 18 -29 Q28 -26 22 -16 Q10 -11 0 -16 Q-10 -11 -22 -16Z" fill={PALM_DARK} />
      {[[-15, -13, GOLD], [-5, -10, RED], [6, -11, GOLD], [16, -13, RED]].map(([x, y, c]) => (
        <g key={x} transform={`translate(${x} ${y})`}>
          <path d="M0 -8 V-3" stroke={PALM} strokeWidth="1" />
          <circle r="3.8" fill={c as string} />
          {calm ? <path d="M-2.2 -0.6 q0.9 0.8 1.6 0 M0.6 -0.6 q0.9 0.8 1.6 0" stroke={NIGHT} strokeWidth="0.6" fill="none" /> : <><circle cx="-1.4" cy="-0.8" r="0.7" fill={NIGHT} /><circle cx="1.4" cy="-0.8" r="0.7" fill={NIGHT} /><ellipse cy="1.5" rx="1" ry="0.9" fill={NIGHT} /></>}
        </g>
      ))}
    </g>
  );
}

/** Marmite sur le feu ; le plat aux grenades est servi une fois la mémoire retrouvée. */
function PomegranatePot({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-10 2 L10 -1 M-10 -1 L10 2" stroke={WOOD} strokeWidth="2.6" strokeLinecap="round" />
      {!calm && <path d="M-6 0 Q-8 -6 -3 -9 Q-2 -5 0 -10 Q3 -5 5 -9 Q8 -5 6 0Z" fill={GOLD} />}
      <path d="M-12 -18 H12 Q14 -6 5 -5 H-5 Q-14 -6 -12 -18Z" fill="#4A4A5A" />
      <ellipse cx="0" cy="-18" rx="12" ry="3" fill={calm ? '#C8323F' : '#7A8A9A'} />
      {calm ? [[-6, -19], [0, -20], [6, -19]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2" fill="#F6D0D8" />) : <path d="M-4 -23 q-4 -5 0 -9 M4 -23 q-4 -5 0 -9" fill="none" stroke={LIME} strokeWidth="1.6" strokeLinecap="round" />}
      {[[-21, 0], [20, 1]].map(([x, y]) => <g key={x} transform={`translate(${x} ${y})`}><circle cy="-4" r="5" fill="#C8323F" /><path d="M-2 -8.4 l1 -3 l1 2 l1 -2 l1 3Z" fill="#C8323F" /></g>)}
    </g>
  );
}

/** Trois jarres ; l'or ressort de celle du milieu quand la vérité est dite. */
function OliveJars({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {([[-18, 0.85], [18, 0.8], [0, 1.15]] as const).map(([x, s]) => (
        <g key={x} transform={`translate(${x} 1) scale(${s})`}>
          <path d="M-5 -22 H5 L4 -18 Q11 -14 10 -7 Q9 1 0 1 Q-9 1 -10 -7 Q-11 -14 -4 -18Z" fill="#B8703E" />
          <path d="M-9.6 -9 H9.6" stroke={CLAY} strokeWidth="1.4" />
          <circle cx="-2" cy="-22.6" r="1.9" fill="#5E7A2E" /><circle cx="2" cy="-22.6" r="1.9" fill="#7E9A3E" />
        </g>
      ))}
      {calm && [[-8, 4], [-3, 5], [3, 4.4], [8, 5], [0, 2.4]].map(([x, y]) => <ellipse key={x} cx={x} cy={y} rx="2.6" ry="1.6" fill={GOLD} stroke={BRASS} strokeWidth="0.5" />)}
    </g>
  );
}

/** Montagne aux pierres noires, cage de l'Oiseau au sommet ; l'eau d'or coule une fois les princes délivrés. */
function StoneMountain({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-34 3 L-16 -16 L-7 -12 L4 -30 L15 -14 L21 -18 L36 3Z" fill="#8A7A9A" />
      <path d="M4 -30 L-3 -18 L3 -20 L8 -15 L11 -20Z" fill={LIME} />
      {calm
        ? <path d="M4 -17 Q-2 -10 3 -6 Q8 -2 2 4" fill="none" stroke={GOLD} strokeWidth="2.6" strokeLinecap="round" />
        : [[-22, 0], [-12, -5], [-2, -1], [12, -4], [22, 0]].map(([x, y]) => <path key={x} d={`M${x - 3} ${y + 2} Q${x - 3.6} ${y - 5} ${x} ${y - 6} Q${x + 3.6} ${y - 5} ${x + 3} ${y + 2}Z`} fill={NIGHT} />)}
      <path d="M0 -31 V-37 Q0 -42 4 -42 Q8 -42 8 -37 V-31Z M4 -42 V-31" fill="none" stroke={GOLD} strokeWidth="1.1" />
      <ellipse cx="4" cy="-34" rx="2.2" ry="2.8" fill="#2FA8A0" />
    </g>
  );
}

/** Lac aux poissons de quatre couleurs ; les coupoles de la ville réapparaissent quand le sort est levé. */
function ColourLake({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm && <><path d="M-18 -4 V-14 Q-18 -21 -11 -21 Q-4 -21 -4 -14 V-4Z M2 -4 V-18 Q2 -27 10 -27 Q18 -27 18 -18 V-4Z" fill={LIME} /><path d="M-18 -14 Q-18 -21 -11 -21 Q-4 -21 -4 -14Z M2 -18 Q2 -27 10 -27 Q18 -27 18 -18Z" fill={TILE} /></>}
      <ellipse cx="0" cy="0" rx="31" ry="9" fill="#4F9AC8" />
      <path d="M-22 -3 q5 -3 10 0 M10 4 q5 -3 10 0" fill="none" stroke="#BFE6F2" strokeWidth="1" strokeLinecap="round" />
      {!calm && ([[-19, 1, '#FFFFFF'], [-6, -3, RED], [5, 3, '#2B5FB0'], [17, -2, '#F2C93A']] as const).map(([x, y, c]) => <path key={x} d={`M${x - 5} ${y} q4 -5 8 0 l4 -3 v6 l-4 -3 q-4 5 -8 0Z`} fill={c} />)}
    </g>
  );
}

/** Pupitre et livres de Tawaddud ; l'astrolabe brille quand elle a gagné. */
function ScholarDesk({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-9 2 L7 -9 M-7 -9 L9 2" stroke={WOOD} strokeWidth="2.6" strokeLinecap="round" />
      <path d="M-13 -13 Q-6 -16 0 -11 Q6 -16 13 -13 L11 -7 Q5 -10 0 -6 Q-5 -10 -11 -7Z" fill="#FFFFFF" />
      <path d="M-10 -11.4 l7 1.6 M10 -11.4 l-7 1.6" stroke={NIGHT} strokeWidth="0.8" />
      {([[0, RED], [4, TILE], [8, PALM]] as const).map(([y, c]) => <rect key={y} x={-30 + y / 4} y={-1.6 - y} width="14" height="3.8" rx="1" fill={c} />)}
      <circle cx="0" cy="-27" r="7.5" fill={calm ? GOLD : BRASS} />
      <circle cx="0" cy="-27" r="4.4" fill="none" stroke={WOOD} strokeWidth="1" />
      <path d="M-6 -25 L6 -29" stroke={WOOD} strokeWidth="1.2" />
      {calm && <path d="M0 -38 V-41 M10 -33 L13 -36 M-10 -33 L-13 -36 M12 -26 H15 M-12 -26 H-15" stroke={GOLD} strokeWidth="1.4" strokeLinecap="round" />}
    </g>
  );
}

/** Ruelle de Damas en pierres noires et blanches ; Dalila y laisse son voile, puis rend les bourses. */
function DamascusAlley({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-20 2 V-26 H20 V2Z" fill={LIME} />
      {[-22, -14, -6].map((y) => <rect key={y} x="-20" y={y} width="40" height="4" fill="#5A5468" />)}
      <path d="M-10 2 V-10 Q-10 -20 0 -20 Q10 -20 10 -10 V2Z" fill={NIGHT} />
      {calm
        ? [[-5, 0], [1, 1], [6, 0]].map(([x, y]) => <g key={x} transform={`translate(${x} ${y})`}><path d="M-1.4 -5 Q-4.4 -1 -2.4 1.4 H2.4 Q4.4 -1 1.4 -5Z" fill={BRASS} /><path d="M-1.8 -5 H1.8" stroke={GOLD} strokeWidth="1.2" /></g>)
        : <><path d="M-6 2 Q-7 -14 0 -15 Q7 -14 6 2Z" fill={PALM} /><path d="M-2.8 -9.4 H2.8" stroke="#E0B48A" strokeWidth="2.4" strokeLinecap="round" /></>}
      <path d="M16 -26 V-31" stroke={WOOD} strokeWidth="1" /><path d="M13.5 -26 h5 l-1 6 h-3Z" fill="#FFD978" />
    </g>
  );
}

/** Coffre du Singe ; il s'ouvre sur les perles une fois le contrat signé. */
function PearlChest({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm && <path d="M-13 -9 L-15 -19 Q0 -25 15 -19 L13 -9Z" fill={WOOD} />}
      <rect x="-13" y="-10" width="26" height="12" rx="1.5" fill={WOOD} />
      {!calm && <path d="M-13 -9 Q-13 -18 0 -18 Q13 -18 13 -9Z" fill="#8F5A34" />}
      <path d="M-13 -9 H13 M-7 -9 V2 M7 -9 V2" stroke={GOLD} strokeWidth="1.5" />
      <rect x="-2" y="-9" width="4" height="5" rx="1" fill={GOLD} />
      {calm && [[-8, -11], [-3, -12.4], [3, -12], [8, -11], [0, -15]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.7" fill="#FFF8EC" stroke="#D8CDC0" strokeWidth="0.5" />)}
    </g>
  );
}

/** Singe assis au gilet rouge. */
function Monkey({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M6 0 Q14 0 13 -8 Q12 -12 9 -10" fill="none" stroke="#6E4828" strokeWidth="1.8" strokeLinecap="round" />
      <path d="M-6 1 Q-7 -10 0 -11 Q7 -10 6 1Z" fill="#8A5E3A" /><path d="M-5 -1 Q-5 -9 -1 -10 V0Z M5 -1 Q5 -9 1 -10 V0Z" fill={RED} />
      <circle cx="-6" cy="-15" r="2.4" fill="#8A5E3A" /><circle cx="6" cy="-15" r="2.4" fill="#8A5E3A" />
      <circle cx="0" cy="-15" r="5.6" fill="#8A5E3A" /><ellipse cx="0" cy="-14" rx="4" ry="3.6" fill="#E8C89A" />
      <circle cx="-1.6" cy="-15" r="0.8" fill={NIGHT} /><circle cx="1.6" cy="-15" r="0.8" fill={NIGHT} />
    </g>
  );
}

/** Salle des statues de diamant ; le socle du milieu reste vide jusqu'à ce que l'on dise la vérité. */
function NineStatues({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {[-29, -18, 18, 29].map((x) => <g key={x} transform={`translate(${x} 0)`}><rect x="-4" y="-5" width="8" height="7" fill={CLAY_DARK} /><path d="M0 -20 L4 -13 L2.4 -5 H-2.4 L-4 -13Z" fill="#BFF0FA" /><path d="M0 -20 V-5 M-4 -13 H4" stroke="#7FC6DA" strokeWidth="0.7" /></g>)}
      <rect x="-7" y="-9" width="14" height="11" fill={GOLD} /><rect x="-8.5" y="-10.5" width="17" height="2.6" fill={BRASS} />
      {calm
        ? <><circle cx="0" cy="-20" r="13" fill="#FFE9A8" opacity="0.45" /><path d="M-5 -10.5 Q-5.4 -20 0 -20 Q5.4 -20 5 -10.5Z" fill="#8F3A6A" /><circle cx="0" cy="-23.4" r="4" fill="#D8A878" /><path d="M-4.4 -23 Q-4 -29 0 -29 Q4 -29 4.4 -23 Q0 -27 -4.4 -23Z" fill={NIGHT} /></>
        : <text x="0" y="-14" textAnchor="middle" fontSize="13" fontWeight="800" fill={GOLD}>?</text>}
    </g>
  );
}

/** Chaise haute du conteur et son livre, au café de Damas. */
function StorytellerSeat({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-7 3 V-24 M7 3 V-12 M-7 -12 H7 M-7 -3 H7" stroke={WOOD} strokeWidth="2.4" strokeLinecap="round" />
      <path d="M-7 -24 Q-1 -27 -1 -20 L-1 -13 H-7Z" fill="#8F3A6A" />
      <rect x="-7" y="-14" width="15" height="3" rx="1" fill={RED} />
      <path d="M-3 -16 Q1 -18 4 -15.4 Q7 -18 11 -16 V-20 Q7 -22 4 -19.4 Q1 -22 -3 -20Z" fill="#FFFFFF" />
      {calm && <path d="M4 -24 q-2 -4 1 -7 M9 -24 q-2 -3 1 -6" fill="none" stroke={GOLD} strokeWidth="1.4" strokeLinecap="round" />}
    </g>
  );
}

/** Tour aux vingt-quatre serrures ; la porte s'ouvre sur une lueur quand le Gardien rend ses clés. */
function LockTower({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-14 2 L-11 -34 H11 L14 2Z" fill={CLAY} />
      <path d="M-13 -34 V-40 H-8 V-37 H-3 V-40 H3 V-37 H8 V-40 H13 V-34Z" fill={CLAY_DARK} />
      <path d="M-12 -26 H12 M-13 -12 H13" stroke={CLAY_DARK} strokeWidth="1" opacity="0.6" />
      <path d="M-7 2 V-12 Q-7 -20 0 -20 Q7 -20 7 -12 V2Z" fill={calm ? '#FFE9A8' : WOOD} />
      {calm
        ? <><path d="M-7 2 V-12 Q-7 -18 -3 -19.6 L-10 -15 V4Z" fill={WOOD} /><circle cx="2" cy="-7" r="2.6" fill="none" stroke={BRASS} strokeWidth="1.6" /><path d="M2 -4.4 V2 M2 -1 h2.4 M2 1.4 h2" stroke={BRASS} strokeWidth="1.6" strokeLinecap="round" /></>
        : [[-3.4, -14], [3.4, -14], [-3.4, -8], [3.4, -8], [-3.4, -2], [3.4, -2]].map(([x, y]) => <g key={`${x}${y}`}><path d={`M${x - 1.3} ${y} v-1.4 a1.3 1.3 0 0 1 2.6 0 v1.4`} fill="none" stroke={LIME} strokeWidth="0.8" /><rect x={x - 2} y={y} width="4" height="3.2" rx="0.6" fill={GOLD} /></g>)}
      <rect x="-1.6" y="-31" width="3.2" height="5" rx="1.6" fill={NIGHT} />
    </g>
  );
}

/** Cheval d'ébène : tenu par sa corde, puis libre au-dessus des toits. */
function EbonyHorse({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm ? <path d="M-24 -2 q7 -5 14 0 q7 -5 14 0 q7 -5 14 0" fill="none" stroke={LIME} strokeWidth="2.4" strokeLinecap="round" /> : <><path d="M-4 -14 Q-16 -6 -20 2" fill="none" stroke={BRASS} strokeWidth="1.4" /><rect x="-22" y="-2" width="4" height="6" rx="1" fill={WOOD} /></>}
      <g transform={calm ? 'translate(0 -10) rotate(-10)' : undefined}>
        <path d="M-12 -14 Q-20 -14 -19 -4 Q-15 -8 -11 -8Z" fill="#17120F" />
        <path d="M-12 -15 Q0 -12 7 -17 L13 -29 L15 -33 L17 -29 L23 -23 L20.6 -20 L15 -22 Q12 -10 9 -7 H-10 Q-14 -9 -12 -15Z" fill="#3A2C26" />
        <path d="M-10 -8 L-12 2 M-6 -8 L-5 2 M5 -8 L4 2 M9 -8 L12 2" stroke="#3A2C26" strokeWidth="3" strokeLinecap="round" />
        <path d="M13 -29 Q6 -24 6 -16" fill="none" stroke={GOLD} strokeWidth="2.2" strokeLinecap="round" />
        <path d="M-7 -15 Q-2 -13 4 -15.6 L3 -8 H-6Z" fill={RED} />
        <circle cx="17" cy="-25.6" r="1" fill={GOLD} /><circle cx="11" cy="-17" r="1.7" fill={GOLD} />
      </g>
    </g>
  );
}

/** Porte des trois dames ; elle s'ouvre sur le festin quand le Portefaix sait se taire. */
function GoldenDoor({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-20 2 V-30 H20 V2Z" fill={LIME} /><path d="M-20 -30 H20" stroke={TILE} strokeWidth="4" />
      <path d="M-11 2 V-9 Q-13 -22 0 -25 Q13 -22 11 -9 V2Z" fill={calm ? '#FFD978' : TILE} />
      {calm
        ? <><path d="M-7 1 H7 M-5 1 V-3 H5 V1" stroke={WOOD} strokeWidth="1.6" fill="none" /><circle cx="-3" cy="-5" r="1.9" fill={RED} /><circle cx="1" cy="-5.6" r="1.9" fill="#8F3A6A" /><circle cx="4" cy="-4.8" r="1.6" fill={PALM} /></>
        : <><path d="M0 -24 V2" stroke={NIGHT} strokeWidth="1" /><path d="M-7 -13 q2 -3 4 0 q2 3 4 0 q2 -3 4 0 q1 2 3 0" fill="none" stroke={GOLD} strokeWidth="1.6" strokeLinecap="round" /><circle cx="-2" cy="-5" r="1.2" fill={GOLD} /><circle cx="2" cy="-5" r="1.2" fill={GOLD} /></>}
      <path d="M-11 2 V-9 Q-13 -22 0 -25 Q13 -22 11 -9 V2" fill="none" stroke={GOLD} strokeWidth="1.8" />
    </g>
  );
}

/** Panier du Portefaix, rempli au marché. */
function Basket({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <circle cx="-4" cy="-9" r="3.4" fill={RED} /><circle cx="1" cy="-10.4" r="3.6" fill={GOLD} /><circle cx="5" cy="-8.6" r="3" fill={PALM} />
      <path d="M-9 -8 H9 L6.6 2 H-6.6Z" fill={BRASS} /><path d="M-8.4 -5 H8.4 M-7.6 -1.6 H7.6" stroke={WOOD} strokeWidth="1" />
    </g>
  );
}

/** Puits de miel et Reine des serpents ; elle se couronne d'or une fois la promesse tenue. */
function SerpentWell({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-14 2 V-9 H14 V2Z" fill="#9A94A8" /><path d="M-14 -5.4 H14 M-14 -1.6 H14 M-7 -9 V-5.4 M5 -9 V-5.4 M-1 -5.4 V-1.6 M9 -5.4 V-1.6 M-9 -5.4 V-1.6" stroke="#6E6880" strokeWidth="0.9" />
      <ellipse cx="0" cy="-9" rx="14" ry="3.6" fill={GOLD} />
      <path d="M2 -8 Q-10 -14 0 -19 Q10 -23 3 -30" fill="none" stroke="#F4F0E4" strokeWidth="5.4" strokeLinecap="round" />
      <path d="M2 -8 Q-10 -14 0 -19 Q10 -23 3 -30" fill="none" stroke={PALM} strokeWidth="1.4" strokeDasharray="1.6 3" />
      <circle cx="2" cy="-32" r="4.6" fill="#E8C49A" /><path d="M-3 -32 Q-3 -38 2 -38 Q7 -38 7 -32 Q2 -35 -3 -32Z" fill={PALM_DARK} />
      {calm ? <path d="M-2.6 -37 L-3.4 -42 L0 -39.4 L2 -43.4 L4 -39.4 L7.4 -42 L6.6 -37Z" fill={GOLD} /> : <path d="M-14 -7 q-3 5 -1 9 M12 -6 q3 4 1 8" fill="none" stroke={BRASS} strokeWidth="2.4" strokeLinecap="round" />}
    </g>
  );
}

/** Livre du médecin Douban : scellé, puis ouvert, avec le remède qui en sort. */
function DoubanBook({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-15 2 L-10 -8 H10 L15 2Z" fill={WOOD} /><path d="M-15 2 H15" stroke={BRASS} strokeWidth="2" />
      {calm
        ? <><path d="M-16 -12 Q-8 -17 0 -11 Q8 -17 16 -12 V-7 Q8 -12 0 -6 Q-8 -12 -16 -7Z" fill="#FFFFFF" /><path d="M-12 -12 Q-7 -14 -3 -11 M12 -12 Q7 -14 3 -11" stroke={NIGHT} strokeWidth="0.8" fill="none" /><path d="M0 -12 Q-1 -20 0 -27" stroke={PALM} strokeWidth="1.8" fill="none" /><path d="M0 -18 Q-9 -19 -9 -26 Q-1 -26 0 -18Z M0 -21 Q9 -22 9 -29 Q1 -29 0 -21Z" fill={PALM} /></>
        : <><rect x="-11" y="-17" width="22" height="9" rx="1.4" fill="#5E3A7A" /><path d="M-11 -10 H11" stroke="#FFF3DC" strokeWidth="2" /><path d="M-4 -17 V-8" stroke={GOLD} strokeWidth="2.2" /><circle cx="4" cy="-13.4" r="2.6" fill={RED} /></>}
    </g>
  );
}

/** Barque du Faux Calife, dais et lanternes ; la vraie lune se lève quand la vérité est faite. */
function CaliphBarge({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="3" rx="33" ry="7" fill="#2F4F8A" /><path d="M-26 4 q5 -3 10 0 M14 5 q5 -3 10 0" fill="none" stroke="#9AC2E8" strokeWidth="1" strokeLinecap="round" />
      <path d="M-24 -8 Q-20 3 -8 3 H9 Q20 3 25 -10 Q18 -5 10 -5 H-12 Q-19 -5 -24 -8Z" fill={WOOD} /><path d="M-22 -5 Q-18 -2 -12 -2 H10 Q18 -2 23 -7" fill="none" stroke={GOLD} strokeWidth="1.3" />
      <path d="M-10 -5 V-20 M10 -5 V-20" stroke={GOLD} strokeWidth="1.6" /><path d="M-14 -19 Q0 -31 14 -19Z" fill="#8F3A6A" />
      {!calm && <><path d="M-4 -5 Q-5 -14 0 -14.6 Q5 -14 4 -5Z" fill={GOLD} /><circle cx="0" cy="-15.6" r="3" fill="#C8986A" /><path d="M-3.8 -16 Q-3 -20 0 -20 Q3 -20 3.8 -16 Q0 -18 -3.8 -16Z" fill={LIME} /></>}
      {[-18, 18].map((x) => <g key={x}><path d={`M${x} -7 V-15`} stroke={WOOD} strokeWidth="1.2" /><circle cx={x} cy="-16.4" r="2.8" fill={calm ? '#BFB4D0' : '#FFD978'} /></g>)}
      {calm && <path d="M-1 -40 a7 7 0 1 0 6 11 a6 6 0 0 1 -6 -11Z" fill="#FFE9A8" />}
    </g>
  );
}

/** Trône de Boudour : le turban du roi, puis la couronne de la reine. */
function BudurThrone({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-18 3 H18 V-1 H-18Z" fill={CLAY_DARK} />
      <path d="M-11 -1 V-25 Q-11 -34 0 -36 Q11 -34 11 -25 V-1Z" fill={GOLD} /><path d="M-7.6 -8 V-24 Q-7.6 -30 0 -31.6 Q7.6 -30 7.6 -24 V-8Z" fill="#8A3B5E" />
      <rect x="-13" y="-10" width="26" height="5" rx="2" fill={RED} /><path d="M-13 -8 V-1 M13 -8 V-1" stroke={BRASS} strokeWidth="2.6" />
      {calm
        ? <path d="M-7 -11 L-8 -20 L-3.4 -15.4 L0 -22 L3.4 -15.4 L8 -20 L7 -11Z" fill="#FFE9A8" stroke={BRASS} strokeWidth="0.8" />
        : <><path d="M-8 -11 Q-9 -19 0 -20 Q9 -19 8 -11 Q0 -14 -8 -11Z" fill="#FFFFFF" /><path d="M-7 -14 Q0 -20 7 -15" fill="none" stroke={TILE} strokeWidth="1.4" /><circle cx="0" cy="-16.6" r="1.6" fill={RED} /></>}
    </g>
  );
}

/** Sept sièges de vizirs ; celui du milieu parle, et le septième parchemin se déroule. */
function VizierBench({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-34 3 H34 V-1 H-34Z" fill={CLAY_DARK} />
      {([[-28, TILE], [-19, PALM], [-10, '#8F3A6A'], [10, BRASS], [19, '#4A5A9A'], [28, RED]] as const).map(([x, c]) => <g key={x} transform={`translate(${x} -1)`}><path d="M-3.8 0 Q-4.4 -9 0 -9.6 Q4.4 -9 3.8 0Z" fill={c} /><circle cy="-11.6" r="2.6" fill="#C8986A" /><path d="M-3.4 -12 Q-3 -16 0 -16 Q3 -16 3.4 -12 Q0 -14 -3.4 -12Z" fill={LIME} /></g>)}
      <g transform="translate(0 -1)"><path d="M-5.4 0 Q-6 -13 0 -14 Q6 -13 5.4 0Z" fill={NIGHT} /><circle cy="-17" r="3.6" fill="#D8A878" /><path d="M-4.8 -17.6 Q-4.4 -23.6 0 -23.6 Q4.4 -23.6 4.8 -17.6 Q0 -20.4 -4.8 -17.6Z" fill={GOLD} /></g>
      {calm
        ? <g><rect x="-13" y="-38" width="26" height="10" fill="#FFF8EC" /><path d="M-10 -35 H10 M-10 -31.6 H6" stroke={NIGHT} strokeWidth="1" /><path d="M-13 -39 V-27 M13 -39 V-27" stroke={BRASS} strokeWidth="2.4" strokeLinecap="round" /></g>
        : <path d="M-4 -28 h1 M0 -28 h1 M4 -28 h1" stroke={LIME} strokeWidth="2.4" strokeLinecap="round" />}
    </g>
  );
}

/** Arcs rouges et blancs de Cordoue. */
function CordobaArches({ ...p }: P) {
  const red = [[-90, -60], [-30, 0], [30, 60]];
  return (
    <g transform={at(p)}>
      {[-20, 0, 20].map((x) => (
        <g key={x} transform={`translate(${x} -16)`}>
          <path d="M-10 0 A10 10 0 0 1 10 0 H6.4 A6.4 6.4 0 0 0 -6.4 0Z" fill={LIME} />
          {red.map(([a, b]) => { const pt = (d: number, r: number) => `${(Math.sin((d * Math.PI) / 180) * r).toFixed(2)} ${(-Math.cos((d * Math.PI) / 180) * r).toFixed(2)}`; return <path key={a} d={`M${pt(a, 10)} A10 10 0 0 1 ${pt(b, 10)} L${pt(b, 6.4)} A6.4 6.4 0 0 0 ${pt(a, 6.4)}Z`} fill={RED} />; })}
        </g>
      ))}
      {[-28.2, -10, 10, 28.2].map((x) => <g key={x}><rect x={x - 1.8} y="-16" width="3.6" height="18" fill="#D8D0C4" /><rect x={x - 2.8} y="-17.4" width="5.6" height="2.6" fill={BRASS} /></g>)}
    </g>
  );
}

/** Rayonnages de Cordoue : les livres s'illuminent quand toutes les fins sont revenues. */
function BookShelf({ calm = false, ...p }: P & { calm?: boolean }) {
  const colors = [RED, TILE, PALM, '#8F3A6A', GOLD, NIGHT];
  return (
    <g transform={at(p)}>
      <rect x="-12" y="-27" width="24" height="30" rx="1" fill={WOOD} />
      {[-25, -15.6, -6.2].map((y, r) => <g key={y}><rect x="-10.4" y={y} width="20.8" height="8" fill={calm ? '#FFE9A8' : '#3A2418'} />{colors.map((_, i) => <rect key={i} x={-9.8 + i * 3.3} y={y + 1 + ((i + r) % 3) * 0.7} width="2.7" height={7 - ((i + r) % 3) * 0.7} fill={colors[(i + r * 2) % 6]} />)}</g>)}
    </g>
  );
}

/** Dîner du Bossu : l'arête dans la gorge, puis le Bossu debout qui réclame du poisson. */
function HunchbackDinner({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="3" rx="30" ry="5" fill="#8A3B2E" /><path d="M-26 3 H26" stroke={GOLD} strokeWidth="1.2" strokeDasharray="3 2" />
      <path d="M4 2 V-4 H26 V2" fill="none" stroke={WOOD} strokeWidth="2.4" /><rect x="2" y="-7" width="26" height="3.4" rx="1.4" fill={BRASS} />
      <ellipse cx="15" cy="-8" rx="8" ry="2" fill="#FFFFFF" />
      {calm
        ? <path d="M9 -9 Q15 -14 20 -9 L24 -12 V-6 L20 -9 Q15 -5 9 -9Z" fill="#6FA8C8" />
        : <path d="M9 -9 H22 M12 -11.4 V-6.6 M15 -11.4 V-6.6 M18 -11.4 V-6.6" stroke="#9A94A8" strokeWidth="1.3" strokeLinecap="round" />}
      {calm
        ? <g transform="translate(-10 0)"><path d="M-9 2 Q-15 -14 -6 -18 Q2 -20 7 -10 L7 2Z" fill={PALM} /><circle cx="4" cy="-20" r="5" fill="#C8986A" /><path d="M-2 -21 Q-1 -28 5 -27 Q10 -26 9.6 -21 Q4 -24 -2 -21Z" fill={RED} /><path d="M5 -12 L13 -17" stroke="#C8986A" strokeWidth="2.6" strokeLinecap="round" /></g>
        : <g transform="translate(-10 1)"><path d="M-14 1 Q-12 -13 -2 -11 Q8 -9 8 1Z" fill={PALM} /><circle cx="-17" cy="-3" r="4.8" fill="#C8986A" /><path d="M-21.6 -5 Q-24 0 -19 2 L-20.6 -6Z" fill={RED} /><path d="M-13 -20 h4 l-4 5 h4 M-6 -27 h3 l-3 4 h3" fill="none" stroke={LIME} strokeWidth="1.2" /></g>}
    </g>
  );
}

/** Noyer du marchand : le Djinn sort en fumée, puis le noyau germe. */
function WalnutDjinn({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-20 3 Q-17 -10 -20 -20 H-13 Q-15 -8 -11 3Z" fill={WOOD} /><circle cx="-23" cy="-25" r="10" fill={PALM_DARK} /><circle cx="-10" cy="-25" r="10" fill={PALM} /><circle cx="-17" cy="-32" r="10" fill={PALM} />
      {calm
        ? <><ellipse cx="13" cy="2.4" rx="9" ry="2.4" fill={CLAY_DARK} /><path d="M13 1 V-10" stroke={PALM} strokeWidth="2" strokeLinecap="round" /><path d="M13 -5 Q5 -6 5 -12 Q12 -12 13 -5Z M13 -8 Q21 -9 21 -15 Q14 -15 13 -8Z" fill={PALM} /></>
        : <><ellipse cx="13" cy="2.6" rx="3" ry="1.6" fill={WOOD} /><path d="M12 1 Q4 -5 11 -10 Q0 -20 8 -28 H20 Q28 -18 18 -10 Q22 -4 14 1Z" fill="#5A7FB8" /><circle cx="14" cy="-32" r="6" fill="#7FA2D0" /><path d="M8.6 -35 L6 -41 L11.6 -37.6 M19.4 -35 L22 -41 L16.4 -37.6" fill="#7FA2D0" /><circle cx="12" cy="-32.4" r="1" fill={RED} /><circle cx="16" cy="-32.4" r="1" fill={RED} /><path d="M23 -20 L34 -36 Q37 -30 26 -18Z" fill="#E8EEF4" /><path d="M21 -21 L27 -16" stroke={GOLD} strokeWidth="2" strokeLinecap="round" /></>}
    </g>
  );
}

/** Montagne d'aimant : les clous s'envolent vers le Cavalier ; il tombe, et le navire passe. */
function MagnetMountain({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="3" rx="34" ry="7" fill="#2F6F8A" />
      <path d="M-4 3 L4 -18 L9 -22 L20 -22 L25 -10 L32 3Z" fill="#3A3A4A" /><path d="M9 -22 L12 -8 L6 3 M20 -22 L18 -10 L24 3" stroke="#5A5A70" strokeWidth="1.4" fill="none" />
      {!calm && <><path d="M9 -22 Q14.5 -30 20 -22Z" fill={BRASS} /><path d="M10 -27 L11 -32 H18 L20 -36 L22 -33 L20 -29 L19 -27 M12 -27 V-31 M17 -27 V-31" stroke="#B8642E" strokeWidth="2" fill="none" strokeLinecap="round" /><path d="M14 -32 V-38" stroke="#B8642E" strokeWidth="2.6" strokeLinecap="round" /><circle cx="14" cy="-40" r="1.9" fill="#B8642E" /></>}
      <g transform="translate(-19 0)"><path d="M-10 -5 H10 L7 3 H-7Z" fill={WOOD} /><path d="M0 -5 V-22" stroke={WOOD} strokeWidth="1.8" />{calm ? <path d="M1 -21 Q12 -15 1 -8Z" fill="#FFF8EC" /> : <path d="M1 -21 L8 -17 L3 -14 L7 -11 L1 -8Z" fill="#FFF8EC" />}</g>
      {!calm && [[-8, -8, -28], [-5, -15, -24], [-1, -11, -30], [-11, -14, -20]].map(([x, y, r]) => <path key={`${x}${y}`} transform={`translate(${x} ${y}) rotate(${r})`} d="M-3 0 H3 M-3 -1.6 V1.6" stroke="#D8DCE4" strokeWidth="1.2" strokeLinecap="round" />)}
    </g>
  );
}

/** Paon : queue fermée et méfiante, puis la roue. */
function PeacockIsle({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm
        ? [-72, -48, -24, 0, 24, 48, 72].map((r) => <g key={r} transform={`translate(0 -8) rotate(${r})`}><path d="M-1 0 Q-6 -16 0 -30 Q6 -16 1 0Z" fill={PALM} /><circle cy="-24" r="3.2" fill={GOLD} /><circle cy="-24" r="1.8" fill="#2B4FA3" /></g>)
        : <path d="M4 -6 Q18 -6 34 3 Q18 5 4 0Z" fill={PALM} />}
      {!calm && [[14, -1], [21, 0.6], [28, 2]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="1.7" fill="#2B4FA3" stroke={GOLD} strokeWidth="0.8" />)}
      <path d="M-8 -4 Q-9 -14 -5 -20 Q-4 -25 0 -25 Q4 -25 3 -20 Q1 -14 7 -9 Q9 1 0 2 Q-7 2 -8 -4Z" fill="#2B4FA3" />
      <path d="M-3.4 -22 L-8 -20.6 L-3.4 -19.6Z" fill={GOLD} /><circle cx="-0.8" cy="-21.6" r="1" fill="#FFFFFF" /><path d="M0 -25 V-30 M-1 -25 L-3.4 -29 M1 -25 L3.4 -29" stroke="#6FC2C8" strokeWidth="1.2" strokeLinecap="round" /><path d="M-2 2 V5 M2 2 V5" stroke={BRASS} strokeWidth="1.4" />
    </g>
  );
}

/** Tente de la Fée Péri-Banou, pliée dans la main puis grande ouverte. */
function FairyTent({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm
        ? <><path d="M-24 3 L-18 -14 Q0 -20 0 -34 Q0 -20 18 -14 L24 3Z" fill="#6A4C93" /><path d="M-10 3 L-7 -16 Q0 -20 0 -34 Q0 -20 7 -16 L10 3Z" fill="#E8C8F0" /><path d="M-5 3 Q-4 -10 0 -13 Q4 -10 5 3Z" fill={NIGHT} /><path d="M-18 -14 q3 4 6 0 q3 4 6 0 q3 4 6 0 q3 4 6 0 q3 4 6 0 q3 4 6 0" stroke={GOLD} strokeWidth="1.4" fill="none" /><path d="M0 -34 V-41 L8 -38 L0 -36" fill={RED} stroke={RED} strokeWidth="1" /></>
        : <><path d="M-9 3 H9 V-3 Q0 -7 -9 -3Z" fill="#6A4C93" /><path d="M-9 -1 H9" stroke={GOLD} strokeWidth="1.3" /><path d="M0 -10 V-14 M-9 -8 L-12 -11 M9 -8 L12 -11" stroke="#FFE9A8" strokeWidth="1.6" strokeLinecap="round" /></>}
    </g>
  );
}

/** Le tapis volant, avec le tube d'ivoire et la pomme. */
function GiftCarpet({ ...p }: P) {
  return (
    <g transform={at(p)}>
      <path d="M-18 0 Q-9 -6 0 -1 Q9 4 18 -2 L16 4 Q8 9 0 4 Q-8 0 -16 6Z" fill={RED} stroke={GOLD} strokeWidth="1.3" />
      <path d="M-11 -4 L-2 -10" stroke="#FFF3DC" strokeWidth="3.6" strokeLinecap="round" /><path d="M-9.4 -5 L-8 -6" stroke={BRASS} strokeWidth="3.8" />
      <circle cx="8" cy="-3.6" r="4.2" fill="#C8323F" /><path d="M8 -7.6 q1 -3 3.4 -3.4" stroke={PALM} strokeWidth="1.4" fill="none" strokeLinecap="round" />
    </g>
  );
}

/** Banquet de Zumurrud : grand plat de riz, trône au turban puis à la couronne. */
function ZumurrudFeast({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-9 -4 V-30 Q0 -38 9 -30 V-4Z" fill="#1F6B57" stroke={GOLD} strokeWidth="1.6" />
      <path d="M-6 -4 Q-7 -16 0 -17 Q7 -16 6 -4Z" fill={RED} /><circle cy="-20" r="4" fill="#D8A878" />
      {calm
        ? <><path d="M-4.4 -19 Q-5 -25 0 -25 Q5 -25 4.4 -19 L6 -10 M-4.4 -19 L-6 -10" fill="none" stroke="#2A1A14" strokeWidth="2.2" strokeLinecap="round" /><path d="M-4.6 -23 L-5 -29 L-2 -26 L0 -30 L2 -26 L5 -29 L4.6 -23Z" fill={GOLD} /></>
        : <path d="M-6 -20.6 Q-7 -28 0 -28 Q7 -28 6 -20.6 Q0 -24 -6 -20.6Z" fill="#FFFFFF" />}
      <ellipse cx="0" cy="1" rx="31" ry="5.4" fill={WOOD} /><ellipse cx="0" cy="0" rx="29" ry="4.6" fill="#FFF3DC" />
      <path d="M-9 -1 Q0 -12 9 -1Z" fill="#FFFFFF" stroke="#D8CDB4" strokeWidth="0.8" /><circle cx="-2" cy="-5" r="1" fill={RED} /><circle cx="3" cy="-4" r="1" fill={GOLD} />
      {[-22, -16, 16, 22].map((x) => <g key={x}><ellipse cx={x} cy="0" rx="2.8" ry="1.3" fill={TILE} />{calm && <path d={`M${x - 2} -0.4 q2 -4 4 0Z`} fill="#FFFFFF" />}</g>)}
    </g>
  );
}

/** Oud et bassin d'Anis al-Jalis ; les notes montent quand le vers est trouvé. */
function OudGarden({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="3" rx="26" ry="5" fill="#4FA8B8" stroke={LIME} strokeWidth="1.6" /><path d="M-14 3 h6 M6 4 h8" stroke="#D8F0F4" strokeWidth="1" strokeLinecap="round" />
      <g transform="translate(-2 -9) rotate(28)"><path d="M0 -8 Q11 -4 10 6 Q8 14 0 14 Q-8 14 -10 6 Q-11 -4 0 -8Z" fill="#B8762E" stroke={WOOD} strokeWidth="1.2" /><circle cy="3" r="3.2" fill="#3A2418" /><path d="M-1.8 -7 V-22 H1.8 V-7Z" fill={WOOD} /><path d="M-1.8 -22 L-7 -25 M1.8 -22 L-4 -26" stroke={WOOD} strokeWidth="2.4" strokeLinecap="round" /><path d="M-1 10 V-21 M1 10 V-21" stroke="#FFF3DC" strokeWidth="0.5" /></g>
      {calm && <g fill={GOLD} stroke={GOLD} strokeWidth="1.4"><ellipse cx="14" cy="-18" rx="2.4" ry="1.8" /><path d="M16 -18 V-27 L21 -29" fill="none" /><ellipse cx="22" cy="-10" rx="2.4" ry="1.8" /><path d="M24 -10 V-19" fill="none" /></g>}
    </g>
  );
}

/** Tombe de Hatim et feu éteint ; au matin, son chameau attend, la marmite fume. */
function HatimCamel({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-32 3 V-8 Q-32 -15 -25 -15 Q-18 -15 -18 -8 V3Z" fill="#C8BFB0" /><path d="M-29 -6 h8 M-29 -2 h8" stroke="#8A8274" strokeWidth="1.2" />
      {calm
        ? <g transform="translate(12 0)"><path d="M-14 -10 Q-13 -18 -7 -17 Q-5 -25 0 -25 Q5 -25 7 -16 Q12 -12 15 -22 L16 -28 Q18 -32 23 -29 L26 -26 L20 -24 Q19 -10 10 -7 H-12Z" fill="#C9954E" /><path d="M-12 -8 V3 M-7 -8 V3 M5 -8 V3 M10 -8 V3" stroke="#B07F3C" strokeWidth="2.8" strokeLinecap="round" /><path d="M-7 -17 Q-4 -25 0 -25 Q4 -25 7 -16 L8 -10 H-8Z" fill={RED} /><path d="M-7.6 -12 H7.6" stroke={GOLD} strokeWidth="1.6" /><circle cx="20" cy="-28" r="0.9" fill={NIGHT} /></g>
        : <><path d="M4 2 L16 -3 M4 -3 L16 2" stroke={WOOD} strokeWidth="2.6" strokeLinecap="round" /><path d="M2 -5 H18 Q18 -14 10 -14 Q2 -14 2 -5Z" fill="#4A4A54" /><path d="M23 -20 a5 5 0 1 0 4 8 a4.4 4.4 0 0 1 -4 -8Z" fill="#FFE9A8" /></>}
    </g>
  );
}

/** Terrasses de Fès, l'une au-dessus de l'autre ; toutes les lampes s'allument à la fin. */
function FezRoofs({ calm = false, ...p }: P & { calm?: boolean }) {
  const roofs: [number, number, number, string][] = [[-28, -12, 20, CLAY_DARK], [-6, -18, 18, CLAY], [14, -13, 20, CLAY_DARK], [-34, -2, 24, CLAY], [-9, -6, 22, LIME], [14, -1, 22, CLAY]];
  return (
    <g transform={at(p)}>
      {roofs.map(([x, y, w, c], i) => (
        <g key={x + y * 100}>
          <rect x={x} y={y} width={w} height={14 - y - 10} fill={c} /><rect x={x - 1} y={y - 2.4} width={w + 2} height="2.8" fill={i % 2 ? '#1F6B57' : BRASS} />
          <rect x={x + w / 2 - 1.6} y={y + 3} width="3.2" height="3.6" rx="1.6" fill={calm ? '#FFD978' : NIGHT} />
          <circle cx={x + 4} cy={y - 5} r="2" fill={calm ? '#FFE9A8' : '#8A8274'} />{calm && <circle cx={x + 4} cy={y - 5} r="4" fill="#FFD978" opacity="0.35" />}
        </g>
      ))}
    </g>
  );
}

/** Coffre des trois pommes : scellé et ruisselant, puis ouvert, avec les trois pommes. */
function AppleChest({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <ellipse cx="0" cy="4" rx="31" ry="5" fill="#2F6F8A" /><path d="M-25 4 h9 M12 5 h12" stroke="#9FD0DC" strokeWidth="1.2" strokeLinecap="round" />
      {calm && <path d="M-16 -12 L-19 -26 Q0 -34 19 -26 L16 -12Z" fill="#5A3320" stroke={GOLD} strokeWidth="1.4" />}
      <rect x="-17" y="-13" width="34" height="16" rx="1.6" fill={WOOD} /><path d="M-17 -5 H17 M-10 -13 V3 M10 -13 V3" stroke={BRASS} strokeWidth="1.8" />
      {calm
        ? <>{[[-8, -14], [0, -16], [8, -14]].map(([x, y]) => <g key={x}><circle cx={x} cy={y} r="4.6" fill="#C8323F" /><path d={`M${x} ${y - 4} q0.6 -3 2.8 -3.4`} stroke={PALM} strokeWidth="1.4" fill="none" strokeLinecap="round" /></g>)}</>
        : <><path d="M-17 -13 Q-17 -23 0 -23 Q17 -23 17 -13Z" fill="#8A5530" /><path d="M-10 -13 V-21.4 M10 -13 V-21.4" stroke={BRASS} strokeWidth="1.8" /><circle cx="0" cy="-10" r="3.8" fill={RED} /><path d="M-20 -20 q-2.6 4 0 5.4 q2.6 -1.4 0 -5.4Z M21 -14 q-2.4 4 0 5.2 q2.4 -1.2 0 -5.2Z" fill="#6FB6D0" /></>}
    </g>
  );
}

/** Les sept portes de Judar, emboîtées ; la dernière laisse voir l'ombre, puis la lumière. */
function SevenGates({ calm = false, ...p }: P & { calm?: boolean }) {
  const tones = ['#4A3A6A', '#5A477C', '#6B568F', '#7D66A2', '#9078B4', '#A48CC6'];
  return (
    <g transform={at(p)}>
      {tones.map((c, i) => { const w = 30 - i * 4, h = 38 - i * 4.4; return <path key={c} d={`M${-w} 3 V${-h * 0.55} Q${-w} ${-h} 0 ${-h} Q${w} ${-h} ${w} ${-h * 0.55} V3Z`} fill={c} stroke={GOLD} strokeWidth="0.9" />; })}
      <path d="M-7 3 V-6 Q-7 -12 0 -12 Q7 -12 7 -6 V3Z" fill={calm ? '#FFE9A8' : '#14102A'} />
      {calm
        ? <><path d="M-3.4 2 H3.4 L2.6 -3 Q0 -5 -2.6 -3Z" fill={BRASS} /><path d="M0 -14 V-19 M-8 -12 L-11 -16 M8 -12 L11 -16" stroke="#FFE9A8" strokeWidth="1.6" strokeLinecap="round" /></>
        : <><path d="M-4 3 Q-4.6 -4 0 -5 Q4.6 -4 4 3Z" fill="#6A5F8A" /><circle cy="-7" r="2.4" fill="#6A5F8A" /></>}
    </g>
  );
}

/** Boîte d'onguent : fermée devant l'or, puis ouverte sur l'œil qui voit. */
function OintmentBox({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-20 3 Q-12 -9 0 -9 Q12 -9 20 3Z" fill={GOLD} />{[[-9, -2], [-2, -5], [6, -3], [12, 0], [0, 0]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="2" fill="#F8D878" stroke={BRASS} strokeWidth="0.7" />)}
      <path d="M-7 -8 H7 V-16 H-7Z" fill="#2F7F78" stroke={BRASS} strokeWidth="1.2" />
      {calm
        ? <><path d="M-7 -16 L-12 -23 H2 L7 -16Z" fill="#46A096" stroke={BRASS} strokeWidth="1.2" /><path d="M-9 -32 Q0 -40 9 -32 Q0 -25 -9 -32Z" fill="#FFFFFF" stroke={NIGHT} strokeWidth="1.4" /><circle cy="-32" r="3" fill="#2F7F78" /><circle cy="-32" r="1.3" fill={NIGHT} /></>
        : <><path d="M-8 -16 H8 L6 -20 H-6Z" fill="#46A096" stroke={BRASS} strokeWidth="1.2" /><circle cy="-22" r="1.8" fill={GOLD} /><path d="M-9 -30 Q0 -25 9 -30 M-6 -28 l-2 3 M0 -27 v3.4 M6 -28 l2 3" fill="none" stroke={NIGHT} strokeWidth="1.6" strokeLinecap="round" /></>}
    </g>
  );
}

/** Milan voleur : il emporte le turban ; à la fin, le turban est un nid plein de pièces. */
function KiteTurban({ calm = false, ...p }: P & { calm?: boolean }) {
  const turban = (x: number, y: number) => <g transform={`translate(${x} ${y})`}><path d="M-8 3 Q-10 -5 0 -6 Q10 -5 8 3 Q0 6 -8 3Z" fill="#FFF8EC" /><path d="M-8 0 Q0 -5 8 1 M-7 -3 Q1 1 7 -3" stroke="#D8CDB4" strokeWidth="1.2" fill="none" /></g>;
  return (
    <g transform={at(p)}>
      <path d="M13 3 Q16 -10 13 -20 L17 -20 Q19 -8 21 3Z" fill={WOOD} /><path d="M15 -14 L2 -19" stroke={WOOD} strokeWidth="2.6" strokeLinecap="round" /><circle cx="18" cy="-25" r="9" fill={PALM} /><circle cx="25" cy="-19" r="7" fill={PALM_DARK} />
      <ellipse cx="-17" cy="0" rx="8" ry="3.6" fill={CLAY_DARK} /><ellipse cx="-17" cy="-3" rx="6" ry="3" fill="none" stroke="#F0D8A8" strokeWidth="2.4" />
      {calm
        ? <>{turban(3, -22)}{[[-1, -27], [3, -28.6], [7, -27]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="2.2" fill={GOLD} stroke={BRASS} strokeWidth="0.7" />)}</>
        : <>{turban(-11, -20)}<path d="M-11 -31 Q-22 -42 -33 -34 Q-22 -34 -14 -27 Q-11 -25 -8 -27 Q0 -35 10 -37 Q0 -44 -11 -31Z" fill="#8A4A28" /><path d="M-14 -28 L-16 -22 L-11 -25 L-6 -22 L-8 -28Z" fill="#6A3418" /><circle cx="-11" cy="-32" r="2.6" fill="#D8B088" /><path d="M-13 -31.4 l-2.6 1.4 l2.8 0.6Z" fill={GOLD} /></>}
    </g>
  );
}

/** Iram aux colonnes : à demi ensablée, puis dégagée et brillante. */
function IramColumns({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-30 -25 H30 L26 -30 H-26Z" fill={GOLD} /><path d="M-8 -30 Q-8 -41 0 -41 Q8 -41 8 -30Z" fill={TILE} stroke={GOLD} strokeWidth="1.4" /><path d="M0 -41 V-45" stroke={GOLD} strokeWidth="1.6" />
      {[-25, -14, 14, 25].map((x) => <g key={x}><rect x={x - 3} y="-24" width="6" height="27" fill={LIME} /><path d={`M${x - 1} -22 V2 M${x + 1.2} -22 V2`} stroke="#D8C49A" strokeWidth="0.8" /><rect x={x - 4.4} y="-25" width="8.8" height="3" fill={BRASS} /></g>)}
      <path d="M-7 3 V-12 Q-7 -19 0 -19 Q7 -19 7 -12 V3Z" fill={calm ? '#FFE9A8' : NIGHT} />
      {calm ? <path d="M-34 4 Q0 -1 34 4Z" fill={CLAY} /> : <><path d="M-36 4 Q-26 -14 -12 -5 Q0 2 12 -8 Q24 -16 36 4Z" fill={CLAY} /><path d="M-24 -5 q6 -3 11 1 M14 -7 q6 -4 11 0" stroke={CLAY_DARK} strokeWidth="1.2" fill="none" strokeLinecap="round" /></>}
    </g>
  );
}

/** Pupitre de l'enfant vizir : la lettre menaçante, puis la réponse scellée et la colombe. */
function ChildDesk({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-22 3 L-18 -8 H18 L22 3 M-10 3 L-8 -8 M10 3 L8 -8" stroke={WOOD} strokeWidth="2.6" fill="none" strokeLinecap="round" /><rect x="-23" y="-11" width="46" height="4" rx="1.6" fill={BRASS} />
      <path d="M12 -11 Q11 -17 15 -17 Q19 -17 18 -11Z" fill={TILE} /><path d="M15 -16 Q19 -27 25 -29 Q23 -21 16 -16Z" fill="#FFFFFF" stroke="#C8C0B0" strokeWidth="0.8" />
      {calm
        ? <><path d="M-14 -12 H6 V-24 H-14Z" fill="#FFF8EC" stroke="#D8C49A" strokeWidth="1" /><path d="M-11 -21 H3 M-11 -18 H-1" stroke={NIGHT} strokeWidth="1.1" strokeLinecap="round" /><circle cx="3" cy="-14.6" r="2.4" fill={RED} /><path d="M-12 -32 Q-6 -37 -2 -33 L4 -40 Q6 -32 0 -29 Q-7 -26 -12 -32Z" fill="#FFFFFF" /><path d="M-12 -32 l-3 1" stroke={GOLD} strokeWidth="1.6" strokeLinecap="round" /><circle cx="-9" cy="-32.6" r="0.7" fill={NIGHT} /></>
        : <><path d="M-16 -12 L-13 -36 L8 -33 L5 -12Z" fill="#E8D0A0" stroke="#A8844A" strokeWidth="1" /><path d="M-9 -31 L4 -29 M-10 -27 L2 -25.4 M-10.6 -23 L2 -21.6 M-11 -19 L-3 -18" stroke="#8A1F1F" strokeWidth="1.5" strokeLinecap="round" /><path d="M-18 -30 L6 -17" stroke="#C8D0D8" strokeWidth="2" strokeLinecap="round" /><path d="M-20 -31 L-15 -28.4" stroke={RED} strokeWidth="3.4" strokeLinecap="round" /></>}
    </g>
  );
}

/** Chambre d'Ibrahim : l'oud joue seul, porte verrouillée ; puis la mélodie reste dans l'air. */
function LockedOud({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-28 3 V-22 Q-28 -34 -18 -34 Q-8 -34 -8 -22 V3Z" fill="#6A4C93" stroke={GOLD} strokeWidth="1.4" /><path d="M-18 -34 V3" stroke={GOLD} strokeWidth="1" />{!calm && <><rect x="-21.6" y="-14" width="7.2" height="6" rx="1" fill={GOLD} /><path d="M-20 -14 v-2.6 a2 2 0 0 1 4 0 v2.6" stroke={GOLD} strokeWidth="1.3" fill="none" /></>}
      <ellipse cx="13" cy="3" rx="16" ry="4" fill={RED} /><path d="M0 3 H26" stroke={GOLD} strokeWidth="1" strokeDasharray="2.4 2" />
      <g transform="translate(13 -8) rotate(-24)"><path d="M0 -8 Q10 -4 9 5 Q7 12 0 12 Q-7 12 -9 5 Q-10 -4 0 -8Z" fill="#B8762E" stroke={WOOD} strokeWidth="1.2" /><circle cy="3" r="2.8" fill="#3A2418" /><path d="M-1.6 -7 V-20 H1.6 V-7Z" fill={WOOD} /><path d="M-1.6 -20 L-6 -23 M1.6 -20 L-3.4 -24" stroke={WOOD} strokeWidth="2.2" strokeLinecap="round" /></g>
      {calm
        ? <g fill={GOLD} stroke={GOLD} strokeWidth="1.3">{[[-1, -26], [9, -36], [22, -30]].map(([x, y]) => <g key={x}><ellipse cx={x} cy={y} rx="2.3" ry="1.7" /><path d={`M${x + 2} ${y} v-8 l4 -1.6`} fill="none" /></g>)}</g>
        : <path d="M20 -13 Q24 -22 18 -27 Q22 -36 29 -31 Q35 -25 28 -20 Q32 -12 27 -6" fill="none" stroke="#FFFFFF" strokeWidth="2" strokeDasharray="1 3.2" strokeLinecap="round" />}
    </g>
  );
}

/** Chambre du roi : sabre et couronne ; puis le sabre posé, le thé et deux coussins. */
function LastListener({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      <path d="M-15 -8 V-24 Q-15 -38 0 -38 Q15 -38 15 -24 V-8Z" fill={NIGHT} stroke={GOLD} strokeWidth="1.6" /><path d="M5 -32 a5 5 0 1 0 4 8 a4.4 4.4 0 0 1 -4 -8Z" fill="#FFE9A8" /><circle cx="-7" cy="-28" r="0.9" fill="#FFFFFF" /><circle cx="-3" cy="-20" r="0.9" fill="#FFFFFF" />
      <ellipse cx="0" cy="3" rx="32" ry="5" fill="#8A3B4E" /><path d="M-27 3 H27" stroke={GOLD} strokeWidth="1.2" strokeDasharray="3 2" />
      <ellipse cx="-18" cy="-3" rx="8" ry="4.4" fill="#4A3A7A" /><circle cx="-25.6" cy="-3" r="1.4" fill={GOLD} /><circle cx="-10.4" cy="-3" r="1.4" fill={GOLD} />
      {calm
        ? <><ellipse cx="18" cy="-3" rx="8" ry="4.4" fill="#1F6B57" /><circle cx="10.4" cy="-3" r="1.4" fill={GOLD} /><circle cx="25.6" cy="-3" r="1.4" fill={GOLD} /><path d="M-4 1 Q-6 -8 0 -9 Q6 -8 4 1Z M3.6 -4 L8.6 -8" fill={BRASS} stroke={BRASS} strokeWidth="1.6" strokeLinecap="round" /><path d="M9 -10 q2.4 -3 0 -6" stroke="#FFFFFF" strokeWidth="1.3" fill="none" strokeLinecap="round" opacity="0.8" /></>
        : <><path d="M-24 -7 L-25 -14 L-21 -10 L-18 -16 L-15 -10 L-11 -14 L-12 -7Z" fill={GOLD} /><path d="M10 2 Q24 -6 24 -26 Q30 -10 14 4Z" fill="#E8EEF4" stroke="#A8B4C0" strokeWidth="0.8" /><path d="M8 -1 L16 5" stroke={GOLD} strokeWidth="2.4" strokeLinecap="round" /></>}
    </g>
  );
}

/** La Ville ronde de Bagdad vue de haut : murailles, quatre portes, dôme vert ; l'aube la dore. */
function RoundCity({ calm = false, ...p }: P & { calm?: boolean }) {
  return (
    <g transform={at(p)}>
      {calm && <><circle cx="0" cy="-26" r="13" fill="#FFD978" /><path d="M0 -42 V-46 M-13 -37 L-16 -40 M13 -37 L16 -40 M-18 -27 H-22 M18 -27 H22" stroke="#FFE9A8" strokeWidth="1.8" strokeLinecap="round" /></>}
      <ellipse cx="0" cy="-3" rx="35" ry="13" fill={CLAY_DARK} /><ellipse cx="0" cy="-6" rx="35" ry="13" fill={CLAY} /><ellipse cx="0" cy="-6" rx="29" ry="10" fill="#A97C48" /><ellipse cx="0" cy="-5" rx="29" ry="9.4" fill={LIME} />
      <path d="M-29 -5 H29 M0 -14 V4" stroke={CLAY} strokeWidth="2.4" />
      {[[-19, -9], [-11, -11], [12, -11], [20, -8], [-18, -1], [-9, 1], [9, 1], [18, -1]].map(([x, y]) => <g key={x}><rect x={x - 3} y={y - 4} width="6" height="5" fill={CLAY} /><rect x={x - 0.9} y={y - 2.6} width="1.8" height="2" fill={calm ? '#FFD978' : NIGHT} /></g>)}
      <rect x="-6" y="-14" width="12" height="9" fill="#FFF8EC" /><path d="M-7 -14 Q-7 -25 0 -25 Q7 -25 7 -14Z" fill="#2F8A6A" stroke={GOLD} strokeWidth="1" /><path d="M0 -25 V-29" stroke={GOLD} strokeWidth="1.6" /><path d="M-1.8 -5 V-9 Q0 -11.4 1.8 -9 V-5Z" fill={NIGHT} />
      {[[-35, -5], [35, -5], [0, 8]].map(([x, y]) => <g key={x}><rect x={x - 4} y={y - 8} width="8" height="9" fill={BRASS} /><path d={`M${x - 1.8} ${y + 1} v-4 q1.8 -2.6 3.6 0 v4Z`} fill={NIGHT} /></g>)}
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
  // ── CIMA A2 ── Le rivage du pêcheur et le flacon de l'Ifrit
  'cimaa2-w1': (calm) => (<><NetAndFlask x={-4} y={13} calm={calm} /><Dhow x={29} y={14} s={0.7} /></>),
  // Le Caire, sa fontaine et ses minarets
  'cimaa2-w2': (calm) => (<><Minaret x={-24} y={11} s={0.95} /><Fountain x={0} y={13} calm={calm} /><DatePalm x={32} y={10} s={0.7} /></>),
  // Le royaume sous la mer
  'cimaa2-w3': (calm) => (<SeaCity x={0} y={11} calm={calm} />),
  // La teinturerie d'Alexandrie
  'cimaa2-w4': (calm) => (<><DyeWorks x={-4} y={12} calm={calm} /><DatePalm x={33} y={10} s={0.65} /></>),
  // La chambre du Calife d'un jour
  'cimaa2-w5': (calm) => (<><Palace x={-20} y={8} s={0.6} /><RoyalBed x={11} y={14} calm={calm} /></>),
  // Le jardin de la pomme qui guérit, survolé par le tapis
  'cimaa2-w6': (calm) => (<><AppleTree x={-8} y={13} calm={calm} /><Carpet x={22} y={-12} s={0.9} /></>),
  // Le festin de Maarouf ; la caravane arrive quand le Vizir est convaincu
  'cimaa2-w7': (calm) => (<><FeastTable x={-19} y={14} />{calm ? <><Camel x={8} y={12} s={0.85} /><Camel x={31} y={13} s={0.75} load={TILE} /></> : <><Dunes x={12} y={12} /><DatePalm x={32} y={11} s={0.65} /></>}</>),
  // L'Arbre des îles Waq-Waq
  'cimaa2-w8': (calm) => (<WaqTree x={0} y={12} calm={calm} />),
  // Le banquet du Calife
  'cimaa2-final': (calm) => (<><Minaret x={-31} y={11} s={0.8} /><Palace x={2} y={11} s={0.9} /><FeastTable x={2} y={16} s={0.8} /><Lanterns x={2} y={-2} calm={calm} /></>),
  // ── CIMA B1 ── La cuisine de Badr al-Din
  'cimab1-w1': (calm) => (<><ClayHouse x={-27} y={9} s={0.8} /><PomegranatePot x={3} y={13} calm={calm} /></>),
  // Les jarres d'Ali Cogia
  'cimab1-w2': (calm) => (<><OliveJars x={-4} y={12} calm={calm} /><DatePalm x={32} y={11} s={0.7} /></>),
  // La montagne de l'Oiseau qui parle
  'cimab1-w3': (calm) => (<StoneMountain x={0} y={13} calm={calm} />),
  // Le lac aux quatre couleurs
  'cimab1-w4': (calm) => (<ColourLake x={0} y={10} calm={calm} />),
  // Le pupitre de Tawaddud
  'cimab1-w5': (calm) => (<><Palace x={25} y={8} s={0.5} /><ScholarDesk x={-3} y={13} calm={calm} /></>),
  // La ruelle de Dalila
  'cimab1-w6': (calm) => (<><DamascusAlley x={-5} y={12} calm={calm} /><DatePalm x={30} y={11} s={0.7} /></>),
  // La plage du Singe aux trésors
  'cimab1-w7': (calm) => (<><Monkey x={-20} y={13} s={1.1} /><PearlChest x={9} y={13} calm={calm} /><Dhow x={33} y={8} s={0.5} /></>),
  // La salle des neuf statues
  'cimab1-w8': (calm) => (<NineStatues x={0} y={12} calm={calm} />),
  // Le café du conteur, à Damas
  'cimab1-final': (calm) => (<><Minaret x={-30} y={11} s={0.85} /><ClayHouse x={24} y={10} s={0.95} /><StorytellerSeat x={-3} y={14} calm={calm} /><Lanterns x={-1} y={-14} calm={calm} /></>),
  // ── CIMA B2 ── La tour aux vingt-quatre serrures
  'cimab2-w1': (calm) => (<><LockTower x={-4} y={13} calm={calm} /><ClayHouse x={27} y={10} s={0.75} /></>),
  // L'atelier du cheval d'ébène
  'cimab2-w2': (calm) => (<><EbonyHorse x={-4} y={13} s={1.1} calm={calm} /><Minaret x={30} y={10} s={0.7} /></>),
  // La porte aux lettres d'or et le panier du Portefaix
  'cimab2-w3': (calm) => (<><GoldenDoor x={-6} y={12} calm={calm} /><Basket x={24} y={14} s={1.1} /></>),
  // Le puits de la Reine des serpents
  'cimab2-w4': (calm) => (<><SerpentWell x={-2} y={13} calm={calm} /><DatePalm x={29} y={11} s={0.75} /></>),
  // Le livre du médecin Douban
  'cimab2-w5': (calm) => (<><Palace x={25} y={8} s={0.5} /><DoubanBook x={-5} y={13} s={1.2} calm={calm} /></>),
  // La barque du Faux Calife
  'cimab2-w6': (calm) => (<CaliphBarge x={0} y={10} calm={calm} />),
  // Le trône de Boudour
  'cimab2-w7': (calm) => (<><DatePalm x={-28} y={11} s={0.75} /><BudurThrone x={0} y={13} calm={calm} /><DatePalm x={27} y={11} s={0.75} /></>),
  // La tribune des sept vizirs
  'cimab2-w8': (calm) => (<VizierBench x={0} y={12} calm={calm} />),
  // La bibliothèque de Cordoue
  'cimab2-final': (calm) => (<><CordobaArches x={0} y={12} s={1.1} /><BookShelf x={0} y={15} s={0.8} calm={calm} /><Lanterns x={0} y={-24} calm={calm} /></>),
  // ── CIMA C1 ── Le dîner du Bossu
  'cimac1-w1': (calm) => (<HunchbackDinner x={0} y={13} calm={calm} />),
  // Le noyer du marchand et le Djinn
  'cimac1-w2': (calm) => (<WalnutDjinn x={-2} y={13} calm={calm} />),
  // La montagne d'aimant
  'cimac1-w3': (calm) => (<MagnetMountain x={0} y={12} calm={calm} />),
  // L'île du Paon
  'cimac1-w4': (calm) => (<><DatePalm x={-31} y={10} s={0.7} /><PeacockIsle x={6} y={12} s={0.92} calm={calm} /></>),
  // Les trois cadeaux et la tente de la Fée
  'cimac1-w5': (calm) => (<><FairyTent x={12} y={13} s={0.9} calm={calm} /><GiftCarpet x={-16} y={2} /></>),
  // Le banquet de Zumurrud
  'cimac1-w6': (calm) => (<ZumurrudFeast x={0} y={13} calm={calm} />),
  // Le jardin d'Anis al-Jalis
  'cimac1-w7': (calm) => (<><DatePalm x={-28} y={11} s={0.8} /><OudGarden x={2} y={13} calm={calm} /><Lanterns x={0} y={-22} calm={calm} /></>),
  // La tombe de Hatim
  'cimac1-w8': (calm) => (<HatimCamel x={0} y={13} calm={calm} />),
  // Les terrasses de Fès
  'cimac1-final': (calm) => (<><Minaret x={2} y={0} s={0.85} /><FezRoofs x={0} y={9} calm={calm} /></>),
  // ── CIMA C2 ── Le coffre des trois pommes, sorti du Tigre
  'cimac2-w1': (calm) => (<AppleChest x={0} y={12} s={1.1} calm={calm} />),
  // Les sept portes de Judar
  'cimac2-w2': (calm) => (<SevenGates x={0} y={13} calm={calm} />),
  // La boîte d'onguent et les chameaux chargés d'or
  'cimac2-w3': (calm) => (<><Camel x={-23} y={12} s={0.72} load={GOLD} /><OintmentBox x={13} y={13} s={0.95} calm={calm} /></>),
  // Le milan au turban
  'cimac2-w4': (calm) => (<KiteTurban x={2} y={14} s={0.95} calm={calm} />),
  // Iram aux colonnes
  'cimac2-w5': (calm) => (<IramColumns x={0} y={14} s={0.95} calm={calm} />),
  // Le pupitre de l'enfant vizir
  'cimac2-w6': (calm) => (<ChildDesk x={0} y={13} calm={calm} />),
  // La chambre close d'Ibrahim
  'cimac2-w7': (calm) => (<LockedOud x={0} y={13} calm={calm} />),
  // La chambre du roi Shahrayar
  'cimac2-w8': (calm) => (<LastListener x={0} y={13} calm={calm} />),
  // La Ville ronde, à l'aube
  'cimac2-final': (calm) => (<RoundCity x={0} y={10} calm={calm} />),
};
