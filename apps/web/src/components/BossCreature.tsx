import type { ReactNode } from 'react';
import { T } from '../i18n';

/**
 * Gardiens de fin d'île : yokai originaux dessinés en SVG, style « chibi » cohérent avec l'avatar.
 * Une créature par sceau (glyphe). L'expression change selon le combat.
 */
export type BossMood = 'idle' | 'hurt' | 'angry' | 'ko' | 'laugh';

const INK = '#1F2433';

interface Species {
  body: string;
  belly: string;
  head?: string;
  /** Derrière le corps : queues, ailes, carapace */
  back?: ReactNode;
  /** Sur la tête : oreilles, cornes, coiffe */
  top?: ReactNode;
  /** Sous les yeux : masque, marques */
  under?: ReactNode;
  /** Sur le visage : bec, nez, moustaches */
  face?: ReactNode;
  /** Devant : objet tenu */
  front?: ReactNode;
  /** Couleur des yeux (clairs sur fond sombre) */
  eye?: string;
}

const ear = (x: number, flip: boolean, color: string, inner: string) => (
  <g transform={`translate(${x} 48) scale(${flip ? -1 : 1} 1)`}>
    <path d="M0 0 L16 -34 L30 4Z" fill={color} />
    <path d="M7 -2 L16 -24 L23 2Z" fill={inner} />
  </g>
);

const SPECIES: Record<string, Species> = {
  // ───── Gardiens français (DELF A1 — les contes de Perrault, de Paris à Chambord) ─────
  // Le Chat botté : pelage roux, chapeau à plume, moustaches et besace
  À: {
    body: '#C9803A', belly: '#F4E2C4', head: '#D8924A', eye: '#2F5A2A',
    back: <path d="M142 164 Q190 170 184 122 Q180 104 168 112 Q176 144 140 146Z" fill="#C9803A" />,
    top: <>{ear(56, false, '#C9803A', '#F2C4B0')}{ear(144, true, '#C9803A', '#F2C4B0')}</>,
    under: <ellipse cx="100" cy="112" rx="20" ry="13" fill="#F4E2C4" />,
    face: <><path d="M95 102 H105 L100 108Z" fill="#B85A5A" /><path d="M80 108 L52 102 M80 113 L52 116 M120 108 L148 102 M120 113 L148 116" stroke="#6A3A1A" strokeWidth="2" strokeLinecap="round" /></>,
    front: <g><ellipse cx="100" cy="55" rx="52" ry="10" fill="#2F5FA8" /><path d="M70 54 Q72 24 100 24 Q128 24 130 54Z" fill="#2F5FA8" /><path d="M70 47 H130 V54 H70Z" fill="#E8BE4A" /><path d="M124 46 Q136 8 172 14 Q160 38 130 52Z" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="1.5" /><path d="M62 164 H92 V186 Q76 194 60 186Z M108 164 H138 L140 186 Q124 194 108 186Z" fill="#7A3E1C" /><path d="M60 162 H93 V170 H60Z M107 162 H140 V170 H107Z" fill="#A85E2E" /></g>,
  },
  // L'Ogre aux bottes de sept lieues : barbe hirsute, gourdin, grandes bottes
  Ê: {
    body: '#7A8A4A', belly: '#C4CC92', head: '#A8B46A', eye: '#3A1A10',
    top: <path d="M58 66 Q56 34 74 44 Q82 22 98 38 Q112 20 124 42 Q144 32 142 66Z" fill="#4A3020" />,
    under: <path d="M56 98 Q60 146 80 134 Q90 150 100 136 Q110 150 120 134 Q140 146 144 98 Q124 116 100 116 Q76 116 56 98Z" fill="#4A3020" />,
    face: <><ellipse cx="100" cy="100" rx="9" ry="7" fill="#8A9650" /><path d="M88 117 L91 109 L94 117 M106 117 L109 109 L112 117" fill="#FFFFFF" stroke="#C9C4B0" strokeWidth="1" /></>,
    front: <g><path d="M160 178 L172 104 Q182 92 190 106 L172 180Z" fill="#7A4A2A" /><circle cx="180" cy="118" r="3" fill="#4A2A14" /><path d="M54 158 H94 V186 Q72 198 50 188Z M106 158 H146 L150 188 Q128 198 106 186Z" fill="#8A4A22" /><path d="M52 156 H95 V165 H52Z M105 156 H148 V165 H105Z" fill="#C9803A" /></g>,
  },
  // Le Loup du Petit Chaperon rouge : pelage brun, chaperon volé, galette
  È: {
    body: '#5E5248', belly: '#B8A898', head: '#6E6256', eye: '#F2C94E',
    back: <path d="M44 100 Q30 160 48 186 H152 Q170 160 156 100Z" fill="#B8323F" />,
    top: <><path d="M46 96 Q44 34 100 28 Q156 34 154 96 Q140 58 100 54 Q60 58 46 96Z" fill="#B8323F" stroke="#7E1B26" strokeWidth="2" />{ear(58, false, '#5E5248', '#C99A8A')}{ear(142, true, '#5E5248', '#C99A8A')}</>,
    under: <ellipse cx="100" cy="112" rx="23" ry="16" fill="#B8A898" />,
    face: <><ellipse cx="100" cy="101" rx="8" ry="5.5" fill="#1F1A18" /><path d="M84 116 L89 124 L94 116 L99 124 L104 116 L109 124 L114 116" fill="#FFFFFF" stroke="#1F1A18" strokeWidth="1.5" strokeLinejoin="round" /></>,
    front: <g transform="translate(156 156)"><ellipse cx="0" cy="0" rx="19" ry="8" fill="#E8BE4A" stroke="#B8862A" strokeWidth="2" /><path d="M-10 -3 L8 4 M-2 -6 L13 0 M-13 1 L0 6" stroke="#B8862A" strokeWidth="1.5" /></g>,
  },
  // Le Bûcheron des souhaits ridicules : bonnet, hache, boudin au bout du nez
  Œ: {
    body: '#A8442E', belly: '#E8D2B4', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M56 70 Q58 26 104 28 Q146 30 144 70 Q100 54 56 70Z" fill="#4E6A3A" stroke="#334A26" strokeWidth="2" />,
    under: <path d="M70 108 Q100 142 130 108 Q116 120 100 120 Q84 120 70 108Z" fill="#7A4A2A" />,
    face: <><path d="M100 98 Q118 92 122 112 Q126 134 146 128 Q156 124 154 112" stroke="#5A1E2A" strokeWidth="11" fill="none" strokeLinecap="round" /><path d="M103 95 Q116 92 119 106" stroke="#A85A68" strokeWidth="2.5" fill="none" strokeLinecap="round" /></>,
    front: <g><path d="M36 192 L52 112" stroke="#7A4A2A" strokeWidth="6" strokeLinecap="round" /><path d="M50 106 Q28 100 26 122 Q38 128 52 128Z" fill="#B4BCC8" stroke="#7E8794" strokeWidth="2" /></g>,
  },
  // La Vieille Fée au fuseau : hennin sombre, cheveux gris, fuseau et étoiles
  Â: {
    body: '#5A4A7A', belly: '#9A8ABA', head: '#E8D4C4', eye: '#4A2A6A',
    back: <g fill="#D8E4F4" opacity="0.8"><path d="M52 122 Q8 92 16 140 Q22 164 54 152Z" /><path d="M148 122 Q192 92 184 140 Q178 164 146 152Z" /></g>,
    top: <><path d="M56 70 L112 -8 L142 66Z" fill="#3E3060" /><path d="M112 -8 Q152 10 158 60" stroke="#C9BEE0" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M54 88 Q50 58 66 52 M146 88 Q150 58 134 52" stroke="#C4C4CC" strokeWidth="11" fill="none" strokeLinecap="round" /></>,
    face: <path d="M100 94 Q110 104 101 109" stroke="#C49A84" strokeWidth="4" fill="none" strokeLinecap="round" />,
    front: <g><path d="M164 196 V106" stroke="#7A4A2A" strokeWidth="4" strokeLinecap="round" /><path d="M164 112 Q180 132 164 154 Q148 132 164 112Z" fill="#F4EDDC" stroke="#C9B890" strokeWidth="2" /><path d="M156 126 H172 M155 134 H173 M157 142 H171" stroke="#C9B890" strokeWidth="1.5" /><path d="M34 60 l2.5 6 l6 2.5 l-6 2.5 l-2.5 6 l-2.5 -6 l-6 -2.5 l6 -2.5Z" fill="#E8BE4A" /></g>,
  },
  // L'Âne aux écus d'or : longues oreilles, crinière, pièces d'or
  Ô: {
    body: '#8A8E9A', belly: '#D8DAE2', head: '#9CA0AC', eye: '#2A2A34',
    top: <><path d="M66 60 Q34 14 50 -4 Q76 8 84 50Z" fill="#8A8E9A" /><path d="M66 50 Q46 18 54 6 Q70 18 76 46Z" fill="#E4B8B0" /><path d="M134 60 Q166 14 150 -4 Q124 8 116 50Z" fill="#8A8E9A" /><path d="M134 50 Q154 18 146 6 Q130 18 124 46Z" fill="#E4B8B0" /><path d="M82 52 Q86 18 100 26 Q114 18 118 52Z" fill="#3E4250" /></>,
    under: <ellipse cx="100" cy="112" rx="27" ry="18" fill="#D8DAE2" />,
    face: <><ellipse cx="90" cy="106" rx="3" ry="4" fill="#4A4E5C" /><ellipse cx="110" cy="106" rx="3" ry="4" fill="#4A4E5C" /></>,
    front: <g stroke="#B8862A" strokeWidth="2" fill="#E8BE4A"><circle cx="156" cy="180" r="11" /><circle cx="176" cy="184" r="10" /><circle cx="166" cy="166" r="10" /><circle cx="32" cy="184" r="10" /><path d="M156 175 V185 M166 161 V171 M176 179 V189 M32 179 V189" /></g>,
  },
  // Le Rat cocher : tricorne, livrée, longues moustaches et fouet
  Î: {
    body: '#2F6B5A', belly: '#F4EDDC', head: '#9A8A7E', eye: '#1F1A18',
    back: <path d="M136 172 Q196 190 188 146 Q184 128 174 136" stroke="#D8A8A0" strokeWidth="6" fill="none" strokeLinecap="round" />,
    top: <><circle cx="58" cy="56" r="19" fill="#9A8A7E" /><circle cx="58" cy="56" r="11" fill="#E4B8B0" /><circle cx="142" cy="56" r="19" fill="#9A8A7E" /><circle cx="142" cy="56" r="11" fill="#E4B8B0" /></>,
    under: <ellipse cx="100" cy="110" rx="18" ry="13" fill="#D8CCC0" />,
    face: <><circle cx="100" cy="101" r="6" fill="#D87A8A" /><path d="M82 108 Q62 98 48 106 M82 113 Q62 112 50 122 M118 108 Q138 98 152 106 M118 113 Q138 112 150 122" stroke="#5A4A40" strokeWidth="2.2" fill="none" strokeLinecap="round" /></>,
    front: <g><path d="M52 54 Q100 20 148 54 Q124 46 100 58 Q76 46 52 54Z" fill="#24303E" stroke="#E8BE4A" strokeWidth="3" strokeLinejoin="round" /><path d="M88 134 h24 M88 148 h24 M88 162 h24" stroke="#E8BE4A" strokeWidth="3" strokeLinecap="round" /><path d="M42 186 L30 96" stroke="#7A4A2A" strokeWidth="4" strokeLinecap="round" /><path d="M30 96 Q8 70 26 48 Q36 40 40 52" stroke="#4A3020" strokeWidth="2" fill="none" /></g>,
  },
  // Barbe bleue : longue barbe bleue, turban, trousseau de clés
  Û: {
    body: '#6A2A3A', belly: '#E8BE4A', head: '#E8C8A8', eye: '#1F2A4A',
    top: <><path d="M52 66 Q56 24 100 24 Q144 24 148 66 Q100 44 52 66Z" fill="#F4EDDC" stroke="#C9B890" strokeWidth="2" /><path d="M62 48 Q100 28 142 54 M76 32 Q112 30 146 60" stroke="#C9B890" strokeWidth="2" fill="none" /><circle cx="100" cy="38" r="7" fill="#B8323F" stroke="#E8BE4A" strokeWidth="2.5" /></>,
    under: <><path d="M55 92 Q56 158 100 178 Q144 158 145 92 Q132 116 100 114 Q68 116 55 92Z" fill="#2F5FA8" /><path d="M76 122 Q84 148 96 162 M100 122 V166 M124 122 Q116 148 104 162" stroke="#1F4076" strokeWidth="2.5" fill="none" strokeLinecap="round" /></>,
    face: <><path d="M72 66 Q80 60 90 67 M110 67 Q120 60 128 66" stroke="#2F5FA8" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M100 103 Q88 98 76 108 M100 103 Q112 98 124 108" stroke="#1F4076" strokeWidth="5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(160 138)" stroke="#E8BE4A" fill="none" strokeWidth="4" strokeLinecap="round"><circle r="13" /><path d="M-6 12 L-14 40 M-14 40 l-6 -2 M-11 31 l-6 -2 M2 13 V46 M2 46 h7 M2 37 h6 M9 10 L20 34 M20 34 l6 -3" /></g>,
  },
  // ───── Gardiens français (DELF A2 — les fontaines du Labyrinthe de Versailles) ─────
  // Le Grand Hibou : aigrettes, grands disques autour des yeux, bec, plume d'eau
  à: {
    body: '#8A6A48', belly: '#E8D6B4', head: '#9C7A54', eye: '#2A1A10',
    back: <g fill="#6E5236"><path d="M58 112 Q14 130 26 184 Q48 180 64 160Z" /><path d="M142 112 Q186 130 174 184 Q152 180 136 160Z" /></g>,
    top: <><path d="M62 62 Q44 34 46 16 Q72 26 86 48Z" fill="#6E5236" /><path d="M138 62 Q156 34 154 16 Q128 26 114 48Z" fill="#6E5236" /></>,
    under: <><circle cx="80" cy="88" r="21" fill="#F4E8CC" stroke="#C9A050" strokeWidth="3" /><circle cx="120" cy="88" r="21" fill="#F4E8CC" stroke="#C9A050" strokeWidth="3" /></>,
    face: <path d="M92 98 H108 L100 116Z" fill="#E8A83A" stroke="#B8782A" strokeWidth="1.5" />,
    front: <><path d="M80 142 q7 8 14 0 q7 8 14 0 q7 8 14 0 M86 156 q7 8 14 0 q7 8 14 0" stroke="#B8946A" strokeWidth="2.5" fill="none" strokeLinecap="round" /><path d="M68 186 v8 M78 187 v8 M88 186 v8 M112 186 v8 M122 187 v8 M132 186 v8" stroke="#E8A83A" strokeWidth="4" strokeLinecap="round" /></>,
  },
  // Le Paon vaniteux : roue d'ocelles, aigrette et miroir
  è: {
    body: '#1F6A9A', belly: '#3A9AB8', head: '#2A7EB0', eye: '#0E2436',
    back: <g>{[-72, -48, -24, 0, 24, 48, 72].map((a) => <g key={a} transform={`rotate(${a} 100 140)`}><path d="M92 120 Q82 20 100 2 Q118 20 108 120Z" fill="#3E8A5A" stroke="#2A6A44" strokeWidth="1.5" /><circle cx="100" cy="24" r="11" fill="#E8BE4A" /><circle cx="100" cy="24" r="7.5" fill="#2F9AA8" /><circle cx="100" cy="25" r="4" fill="#1F2F6A" /></g>)}</g>,
    top: <g stroke="#1F6A9A" strokeWidth="2.5" fill="#E8BE4A"><path d="M100 46 V20 M96 46 L84 24 M104 46 L116 24" /><circle cx="100" cy="17" r="5" /><circle cx="83" cy="21" r="5" /><circle cx="117" cy="21" r="5" /></g>,
    under: <><ellipse cx="80" cy="88" rx="15" ry="13" fill="#F4F8F4" /><ellipse cx="120" cy="88" rx="15" ry="13" fill="#F4F8F4" /></>,
    face: <path d="M90 100 Q100 95 110 100 L100 117Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.5" />,
    front: <g><path d="M160 152 V182" stroke="#B8862A" strokeWidth="6" strokeLinecap="round" /><ellipse cx="160" cy="136" rx="15" ry="19" fill="#D8ECF4" stroke="#E8BE4A" strokeWidth="4" /><path d="M152 142 L164 126" stroke="#FFFFFF" strokeWidth="3" strokeLinecap="round" /></g>,
  },
  // Le Lièvre pressé : oreilles en arrière, dents, foulard et besace
  ê: {
    body: '#B08A5E', belly: '#F2E4CC', head: '#C09A6C', eye: '#2A1A10',
    top: <><path d="M72 56 Q40 22 52 -22 Q82 -6 90 48Z" fill="#B08A5E" /><path d="M74 48 Q54 18 58 -8 Q76 8 83 44Z" fill="#F0C0B0" /><path d="M128 56 Q172 40 186 4 Q146 -4 110 46Z" fill="#B08A5E" /><path d="M128 48 Q158 34 170 12 Q144 12 118 44Z" fill="#F0C0B0" /></>,
    under: <><ellipse cx="88" cy="110" rx="14" ry="11" fill="#F2E4CC" /><ellipse cx="112" cy="110" rx="14" ry="11" fill="#F2E4CC" /></>,
    face: <><path d="M94 100 H106 L100 107Z" fill="#C86A6A" /><path d="M95 124 h10 v11 h-10Z M100 124 v11" fill="#FFFFFF" stroke="#C9BCA0" strokeWidth="1.5" /><path d="M76 108 L52 102 M76 114 L52 118 M124 108 L148 102 M124 114 L148 118" stroke="#7A5A3A" strokeWidth="2" strokeLinecap="round" /></>,
    front: <g><path d="M64 128 Q100 150 136 128 L132 142 Q100 160 68 142Z" fill="#C8323F" /><path d="M66 134 Q32 128 14 142 Q30 146 24 158 Q46 154 68 144Z" fill="#C8323F" /><circle cx="152" cy="166" r="15" fill="#FFFDF6" stroke="#E8BE4A" strokeWidth="4" /><path d="M152 166 V156 M152 166 L159 169" stroke="#2E3648" strokeWidth="2.5" strokeLinecap="round" /></g>,
  },
  // Le Renard hospitalier : museau blanc, tablier, soupe sur assiette plate
  œ: {
    body: '#D2662A', belly: '#F6E6D0', head: '#DE7432', eye: '#2A1A10',
    back: <><path d="M140 174 Q200 176 192 122 Q188 104 172 116 Q166 148 136 154Z" fill="#D2662A" /><path d="M192 122 Q188 104 172 116 Q170 128 174 134 Q186 136 192 122Z" fill="#FFF6E8" /></>,
    top: <>{ear(52, false, '#D2662A', '#4A2A1A')}{ear(148, true, '#D2662A', '#4A2A1A')}</>,
    under: <path d="M55 96 Q74 100 100 98 Q126 100 145 96 Q138 134 100 134 Q62 134 55 96Z" fill="#FFF6E8" />,
    face: <ellipse cx="100" cy="103" rx="8" ry="6" fill="#2A1A14" />,
    front: <g><path d="M74 142 Q100 150 126 142 L132 184 Q100 196 68 184Z" fill="#FFFFFF" stroke="#D8D2C4" strokeWidth="2" /><ellipse cx="40" cy="152" rx="29" ry="8" fill="#F4F6FA" stroke="#8EA4C4" strokeWidth="2.5" /><ellipse cx="40" cy="150" rx="18" ry="4" fill="#E2A03A" /><path d="M32 142 q-4 -6 0 -11 M46 142 q-4 -6 0 -11" stroke="#FFFFFF" strokeWidth="3" fill="none" strokeLinecap="round" /></g>,
  },
  // Le vieux Dragon : crête, barbiche, bésicles et lime mordue
  â: {
    body: '#4E7A5A', belly: '#D8D29A', head: '#5E8C68', eye: '#5A2A1A',
    back: <g fill="#3A5E46"><path d="M58 122 Q20 78 2 96 Q14 104 10 124 Q24 122 28 140 Q42 134 58 150Z" /><path d="M142 122 Q180 78 198 96 Q186 104 190 124 Q176 122 172 140 Q158 134 142 150Z" /></g>,
    top: <><path d="M66 56 Q50 34 58 12 Q72 26 84 48Z M134 56 Q150 34 142 12 Q128 26 116 48Z" fill="#E8DCB4" stroke="#B8A878" strokeWidth="2" /><path d="M84 48 L92 22 L100 44 L108 22 L116 48Z" fill="#C8783A" /></>,
    under: <ellipse cx="100" cy="110" rx="26" ry="15" fill="#7AA480" />,
    face: <><ellipse cx="91" cy="104" rx="3" ry="2.4" fill="#2A4632" /><ellipse cx="109" cy="104" rx="3" ry="2.4" fill="#2A4632" /><g fill="none" stroke="#E8BE4A" strokeWidth="3"><circle cx="81" cy="88" r="14" /><circle cx="119" cy="88" r="14" /><path d="M95 88 Q100 84 105 88" /></g><path d="M88 125 Q92 150 100 158 Q108 150 112 125 Q100 132 88 125Z" fill="#F0EDE2" /></>,
    front: <g transform="rotate(24 160 160)"><rect x="154" y="122" width="11" height="48" rx="2" fill="#A8B0BC" stroke="#6E7684" strokeWidth="2" /><path d="M155 130 l9 5 M155 138 l9 5 M155 146 l9 5 M155 154 l9 5" stroke="#6E7684" strokeWidth="1.6" /><rect x="155.5" y="169" width="8" height="20" rx="4" fill="#7A4A2A" /></g>,
  },
  // Le Perroquet bavard : plumage rouge et vert, gros bec, enveloppe
  ô: {
    body: '#C8323F', belly: '#F2C24A', head: '#D8404A', eye: '#1F1A18',
    back: <><path d="M62 118 Q18 140 34 190 Q58 178 68 156Z" fill="#2F7AB8" /><path d="M138 118 Q182 140 166 190 Q142 178 132 156Z" fill="#2F7AB8" /><path d="M46 138 Q38 158 42 176 M154 138 Q162 158 158 176" stroke="#F2C24A" strokeWidth="6" strokeLinecap="round" /></>,
    top: <path d="M84 48 Q70 20 86 6 Q92 22 98 30 Q100 8 118 4 Q116 24 112 32 Q126 20 138 26 Q130 40 118 50Z" fill="#3E9A5A" />,
    under: <><ellipse cx="78" cy="90" rx="19" ry="17" fill="#FFF6EC" /><ellipse cx="122" cy="90" rx="19" ry="17" fill="#FFF6EC" /></>,
    face: <><path d="M84 98 Q100 84 116 98 Q118 120 100 132 Q104 118 96 114 Q86 112 84 98Z" fill="#3A3A44" /><path d="M90 98 Q100 90 108 97" stroke="#8A8A98" strokeWidth="2.5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="rotate(-10 154 160)"><rect x="132" y="146" width="44" height="29" rx="2" fill="#FFFDF6" stroke="#C9B890" strokeWidth="2" /><path d="M133 147 L154 163 L175 147" fill="none" stroke="#C9B890" strokeWidth="2" /><circle cx="154" cy="164" r="5" fill="#C8323F" /></g>,
  },
  // La Grenouille du bassin : yeux hauts, couronne de travers, nénuphar
  î: {
    body: '#5E9A3E', belly: '#E2EDB4', head: '#6EAA4A', eye: '#1F2A14',
    back: <><ellipse cx="100" cy="188" rx="82" ry="11" fill="#3E8A5A" /><path d="M150 180 Q158 162 166 180 Q176 166 178 184Z" fill="#F4B8CC" /></>,
    top: <><circle cx="68" cy="54" r="19" fill="#6EAA4A" /><circle cx="132" cy="54" r="19" fill="#6EAA4A" /><path d="M80 44 L82 20 L92 32 L102 14 L110 32 L121 22 L120 46Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="2" strokeLinejoin="round" /></>,
    under: <><circle cx="77" cy="80" r="19" fill="#7CBA56" /><circle cx="123" cy="80" r="19" fill="#7CBA56" /><circle cx="79" cy="85" r="14" fill="#F4F2C8" /><circle cx="121" cy="85" r="14" fill="#F4F2C8" /></>,
    face: <><circle cx="95" cy="101" r="2" fill="#3A6A2A" /><circle cx="105" cy="101" r="2" fill="#3A6A2A" /><path d="M64 110 Q100 142 136 110" stroke="#3A6A2A" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <g fill="#4E8A32"><circle cx="60" cy="126" r="4" /><circle cx="142" cy="132" r="5" /><circle cx="134" cy="122" r="3" /></g>,
  },
  // Le Singe juge : perruque blanche à rouleaux, robe noire, balance
  û: {
    body: '#2E3040', belly: '#4A4C60', head: '#8A5E3C', eye: '#1F120A',
    top: <><circle cx="50" cy="90" r="15" fill="#8A5E3C" /><circle cx="150" cy="90" r="15" fill="#8A5E3C" /><path d="M48 104 Q40 30 100 28 Q160 30 152 104 Q160 132 144 136 Q134 118 138 80 Q100 48 62 80 Q66 118 56 136 Q40 132 48 104Z" fill="#F0EEE6" stroke="#C9C6BA" strokeWidth="2" /></>,
    under: <path d="M66 86 Q72 66 100 78 Q128 66 134 86 Q138 124 100 128 Q62 124 66 86Z" fill="#EAC9A0" />,
    face: <><path d="M96 102 h1 M103 102 h1" stroke="#5A3A22" strokeWidth="4" strokeLinecap="round" /><path d="M62 62 Q100 34 138 62 M72 52 Q100 34 128 52" stroke="#C9C6BA" strokeWidth="2.5" fill="none" /></>,
    front: <><path d="M88 132 H112 L108 166 L100 158 L92 166Z" fill="#FFFFFF" stroke="#D8D2C4" strokeWidth="1.5" /><g stroke="#E8BE4A" strokeWidth="3.5" fill="none" strokeLinecap="round"><path d="M160 184 V120 M138 126 L182 118 M138 126 L131 148 M138 126 L145 148 M182 118 L175 140 M182 118 L189 140" /><path d="M128 148 H148 Q138 160 128 148Z M172 140 H192 Q182 152 172 140Z" fill="#E8BE4A" /></g></>,
  },
  // ───── Gardiens français (DELF B1 — les légendes des provinces) ─────
  // Le Vieux Korrigan : chapeau breton à ruban, oreilles pointues, barbe, petite bombarde
  ë: {
    body: '#6E5A3E', belly: '#B8A478', head: '#C89A6A', eye: '#2F4A2A',
    top: <><path d="M58 84 L18 66 Q24 98 58 104Z M142 84 L182 66 Q176 98 142 104Z" fill="#C89A6A" /><path d="M52 86 L30 76 Q34 94 54 98Z M148 86 L170 76 Q166 94 146 98Z" fill="#E2B48A" /></>,
    under: <path d="M58 100 Q60 158 100 166 Q140 158 142 100 Q126 122 100 118 Q74 122 58 100Z" fill="#EDEAE0" />,
    face: <><ellipse cx="100" cy="102" rx="10" ry="8" fill="#D8846A" /><path d="M66 70 Q78 62 90 70 M110 70 Q122 62 134 70" stroke="#EDEAE0" strokeWidth="6" fill="none" strokeLinecap="round" /></>,
    front: <><ellipse cx="100" cy="54" rx="62" ry="10" fill="#2A2E3A" /><path d="M66 54 Q66 24 100 24 Q134 24 134 54Z" fill="#2A2E3A" /><path d="M66 46 Q100 54 134 46 V54 Q100 60 66 54Z" fill="#3A6AA8" /><path d="M132 48 L158 60 L152 74 L136 56Z" fill="#3A6AA8" /><g transform="rotate(28 156 162)"><path d="M152 128 H160 L163 184 Q156 190 149 184Z" fill="#5A3420" /><path d="M150 176 H162 M152 140 h2 M155 150 h2 M155 160 h2" stroke="#E8BE4A" strokeWidth="3" strokeLinecap="round" /></g></>,
  },
  // La Fée Mélusine : longue chevelure, ailes et queue de serpent, peigne d'or
  ï: {
    body: '#3E7A7A', belly: '#9AD0C0', head: '#F2D2B8', eye: '#2A6A5A',
    back: <><path d="M60 118 Q18 74 6 104 Q18 108 14 128 Q28 124 32 142 Q46 134 62 148Z M140 118 Q182 74 194 104 Q182 108 186 128 Q172 124 168 142 Q154 134 138 148Z" fill="#5E9A9A" stroke="#2F6464" strokeWidth="1.5" /><path d="M126 182 Q184 198 188 164 Q188 148 174 152 Q178 172 134 162Z" fill="#3E7A7A" /><path d="M174 152 L166 140 L180 144 L190 136 L188 156Z" fill="#9AD0C0" /><path d="M52 74 Q34 130 48 172 Q66 176 70 150 V80Z M148 74 Q166 130 152 172 Q134 176 130 150 V80Z" fill="#C8602A" /></>,
    top: <><path d="M52 92 Q46 34 100 32 Q154 34 148 92 Q138 62 106 56 Q84 74 52 92Z" fill="#C8602A" /><path d="M76 40 L80 20 L91 32 L100 14 L109 32 L120 20 L124 40 Q100 30 76 40Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.5" strokeLinejoin="round" /><circle cx="100" cy="30" r="3.5" fill="#3E9A9A" /></>,
    face: <><ellipse cx="72" cy="104" rx="8" ry="5" fill="#E89A8A" opacity="0.6" /><ellipse cx="128" cy="104" rx="8" ry="5" fill="#E89A8A" opacity="0.6" /><path d="M98 100 q2 4 5 1" stroke="#C99274" strokeWidth="2" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M86 150 q7 7 14 0 q7 7 14 0 M80 162 q7 7 14 0 q7 7 14 0 q6 6 12 0 M88 174 q6 6 12 0 q6 6 12 0" stroke="#3E7A7A" strokeWidth="2.5" fill="none" strokeLinecap="round" /><g transform="rotate(-18 44 158)"><path d="M28 146 Q44 136 60 146 V154 H28Z" fill="#E8BE4A" /><path d="M31 154 V168 M37 154 V170 M43 154 V171 M49 154 V170 M56 154 V168" stroke="#E8BE4A" strokeWidth="3" strokeLinecap="round" /></g></>,
  },
  // Gayant, le géant de Douai : casque à panache, moustache, jupe d'osier, lance et bouclier
  ù: {
    body: '#A87A3E', belly: '#E2C48A', head: '#F0C8A4', eye: '#2A2E3A',
    back: <path d="M46 112 Q28 160 40 190 H160 Q172 160 154 112Z" fill="#B8323F" />,
    top: <><path d="M104 32 Q92 4 130 2 Q166 2 168 32 Q158 17 142 20 Q128 17 116 34Z" fill="#B8323F" /><path d="M50 82 Q48 28 100 26 Q152 28 150 82 L138 78 Q100 62 62 78Z" fill="#C4CAD4" stroke="#8A929E" strokeWidth="2" /><path d="M56 62 Q100 44 144 62" stroke="#E8BE4A" strokeWidth="5" fill="none" /></>,
    face: <><path d="M100 104 Q84 96 66 110 Q82 118 100 108 Q118 118 134 110 Q116 96 100 104Z" fill="#5A3420" /><path d="M92 128 Q100 146 108 128Z" fill="#5A3420" /></>,
    front: <><g stroke="#8A5E2A" strokeWidth="2" fill="none"><path d="M66 150 Q100 160 134 150 M64 163 Q100 173 136 163 M66 176 Q100 186 134 176 M78 146 L74 184 M92 150 L90 188 M108 150 L110 188 M122 146 L126 184" /></g><path d="M170 188 V60" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M170 34 L178 62 H162Z" fill="#C4CAD4" stroke="#8A929E" strokeWidth="1.5" /><path d="M20 134 H60 V156 Q58 176 40 184 Q22 176 20 156Z" fill="#2F5FA8" stroke="#E8BE4A" strokeWidth="4" /><path d="M40 142 V174 M28 156 H52" stroke="#E8BE4A" strokeWidth="4" /></>,
  },
  // Le Cheval Bayard : robe baie, crinière, caparaçon aux quatre écus des fils Aymon
  ÿ: {
    body: '#8A4A2A', belly: '#C98A5A', head: '#96522E', eye: '#1F120A',
    back: <path d="M142 166 Q186 160 184 196 Q172 188 166 194 Q160 180 140 184Z" fill="#2A1A14" />,
    top: <>{ear(56, false, '#8A4A2A', '#D89A7A')}{ear(144, true, '#8A4A2A', '#D89A7A')}<path d="M84 50 Q86 14 112 18 Q104 26 122 30 Q112 36 124 46 Q112 48 114 74 Q104 62 98 76 Q86 66 84 50Z" fill="#2A1A14" /></>,
    under: <path d="M72 106 Q74 92 100 92 Q126 92 128 106 Q130 136 100 138 Q70 136 72 106Z" fill="#E2B48A" />,
    face: <><ellipse cx="88" cy="110" rx="4" ry="3" fill="#5A3020" /><ellipse cx="112" cy="110" rx="4" ry="3" fill="#5A3020" /><path d="M56 78 Q58 104 72 112 M144 78 Q142 104 128 112 M74 112 H126" stroke="#E8BE4A" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M58 146 Q100 162 142 146 L148 180 Q100 194 52 180Z" fill="#2F5FA8" stroke="#E8BE4A" strokeWidth="3" />{[[66, '#B8323F'], [89, '#E8BE4A'], [111, '#4E8A4A'], [134, '#FFFDF6']].map(([cx, c]) => <path key={cx} d={`M${Number(cx) - 8} 160 h16 v9 q-1 8 -8 11 q-7 -3 -8 -11Z`} fill={String(c)} stroke="#1F2433" strokeWidth="1.2" />)}</>,
  },
  // La Cigogne d'Alsace : grand nœud noir, long bec rouge, plumes noires, bretzel
  æ: {
    body: '#F4F4EE', belly: '#FFFFFF', head: '#FAFAF4', eye: '#1F2433',
    back: <path d="M58 116 Q12 134 22 186 Q36 176 42 186 Q50 170 62 174Z M142 116 Q188 134 178 186 Q164 176 158 186 Q150 170 138 174Z" fill="#2A2E3A" />,
    top: <path d="M100 50 Q70 8 26 26 Q22 60 62 62 Q86 62 100 50 Q114 62 138 62 Q178 60 174 26 Q130 8 100 50Z M88 44 Q100 36 112 44 L110 60 H90Z" fill="#1F2433" stroke="#3E4456" strokeWidth="2" />,
    under: <><ellipse cx="80" cy="88" rx="13" ry="12" fill="#E4E4DC" /><ellipse cx="120" cy="88" rx="13" ry="12" fill="#E4E4DC" /></>,
    face: <><path d="M89 102 Q100 95 111 102 L101 156 H99Z" fill="#D8432F" stroke="#A82E20" strokeWidth="1.5" /><path d="M92 108 Q100 112 108 108" stroke="#A82E20" strokeWidth="1.5" fill="none" /></>,
    front: <><path d="M82 184 V196 M118 184 V196" stroke="#D8432F" strokeWidth="6" strokeLinecap="round" /><path d="M150 168 Q134 154 146 144 Q158 140 160 156 Q162 140 174 144 Q186 154 170 168 Q160 174 150 168Z M152 166 L166 150 M168 166 L154 150" fill="none" stroke="#A8622A" strokeWidth="6" strokeLinecap="round" strokeLinejoin="round" /></>,
  },
  // Le Dahu farceur : chamois aux pattes inégales sur sa pente, edelweiss
  Ë: {
    body: '#B07A46', belly: '#F0DCB8', head: '#C08A54', eye: '#2A1A10',
    back: <path d="M6 172 L196 192 V200 H6Z" fill="#6A9A5A" />,
    top: <><path d="M78 52 Q74 14 60 2 Q90 4 92 48Z M122 52 Q126 14 140 2 Q110 4 108 48Z" fill="#4A3A2E" /><path d="M58 66 Q22 48 20 72 Q34 88 58 82Z M142 66 Q178 48 180 72 Q166 88 142 82Z" fill="#B07A46" /><path d="M54 70 Q34 60 30 72 Q40 80 56 78Z M146 70 Q166 60 170 72 Q160 80 144 78Z" fill="#F0C8A8" /></>,
    under: <><path d="M70 62 Q66 96 86 122 L78 124 Q54 100 60 68Z M130 62 Q134 96 114 122 L122 124 Q146 100 140 68Z" fill="#5A3E28" opacity="0.75" /><ellipse cx="100" cy="110" rx="21" ry="15" fill="#F0DCB8" /></>,
    face: <path d="M92 100 H108 L100 109Z" fill="#3A2A20" />,
    front: <><path d="M68 170 V178 M132 172 V188" stroke="#7A5230" strokeWidth="18" strokeLinecap="round" /><path d="M58 178 H78 M122 189 H142" stroke="#3A2A20" strokeWidth="6" strokeLinecap="round" /><g transform="translate(160 150)">{[0, 60, 120, 180, 240, 300].map((a) => <ellipse key={a} cx="0" cy="-11" rx="5" ry="10" transform={`rotate(${a})`} fill="#FFFFFF" stroke="#D8DCD0" strokeWidth="1" />)}<circle r="6" fill="#E8BE4A" /><path d="M2 12 Q6 26 0 36" stroke="#4E8A4A" strokeWidth="3" fill="none" /></g></>,
  },
  // La Tarasque : crinière de lion, carapace à piquants, six pattes, ruban de Marthe
  Ù: {
    body: '#6A8A4A', belly: '#E2D29A', head: '#D8A04A', eye: '#5A1F14',
    back: <><path d="M36 152 Q28 96 66 84 L62 64 L82 78 L92 58 L104 76 L120 58 L122 78 L142 66 L136 86 Q172 98 164 152 Q150 184 100 184 Q50 184 36 152Z" fill="#7A4E32" stroke="#54321E" strokeWidth="2.5" strokeLinejoin="round" /><path d="M150 168 Q192 176 186 138 L196 126 L178 124 Q176 152 148 150Z" fill="#6A8A4A" /></>,
    top: <path d="M100 26 L112 36 L128 28 L132 44 L150 44 L146 62 L162 72 L150 86 L160 102 L144 110 L146 128 L128 126 L118 142 L100 132 L82 142 L72 126 L54 128 L56 110 L40 102 L50 86 L38 72 L54 62 L50 44 L68 44 L72 28 L88 36Z" fill="#A85A24" />,
    under: <><circle cx="100" cy="86" r="40" fill="#D8A04A" /><ellipse cx="100" cy="110" rx="21" ry="14" fill="#F2DDAC" /></>,
    face: <><path d="M90 99 H110 L100 109Z" fill="#5A2A1A" /><path d="M86 118 L89 126 L92 119 M108 119 L111 126 L114 118" fill="#FFFFFF" stroke="#C9C4B0" strokeWidth="1" /></>,
    front: <><g fill="#6A8A4A" stroke="#4A6632" strokeWidth="2">{[44, 66, 88, 112, 134, 156].map((cx) => <ellipse key={cx} cx={cx} cy="187" rx="11" ry="8" />)}</g><path d="M66 140 Q100 158 134 140 L132 150 Q100 168 68 150Z" fill="#C8323F" /><path d="M100 158 L78 148 L80 172Z M100 158 L122 148 L120 172Z" fill="#C8323F" stroke="#8A1F2A" strokeWidth="1.5" /><circle cx="100" cy="159" r="5" fill="#8A1F2A" /></>,
  },
  // La Bête du Gévaudan : raie noire, crocs, gazette à la une
  Ï: {
    body: '#6A4A3A', belly: '#A88468', head: '#7A5644', eye: '#F2B83A',
    back: <path d="M140 172 Q196 172 188 112 Q184 96 172 108 Q174 146 136 150Z M172 108 Q184 92 192 100 L188 124Z" fill="#4A3228" />,
    top: <>{ear(50, false, '#5A3E30', '#B88A78')}{ear(150, true, '#5A3E30', '#B88A78')}<path d="M86 48 L92 26 L98 42 L106 22 L110 44 L118 30 L116 52 Q100 60 86 48Z M94 46 H106 L103 78 H97Z" fill="#2A1C16" /></>,
    under: <ellipse cx="100" cy="112" rx="32" ry="20" fill="#A88468" />,
    face: <><ellipse cx="100" cy="99" rx="9" ry="6" fill="#1F1410" /><path d="M72 112 Q100 130 128 112" stroke="#2A1A14" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M78 115 L82 127 L87 119 M94 121 L98 131 L102 121 M113 119 L118 127 L122 115" fill="#FFFFFF" stroke="#D8D2C4" strokeWidth="1" /><path d="M64 72 L88 78 M136 72 L112 78" stroke="#2A1C16" strokeWidth="5" strokeLinecap="round" /></>,
    front: <g transform="rotate(-7 100 166)"><rect x="62" y="142" width="76" height="46" rx="2" fill="#FFFDF2" stroke="#B8AE94" strokeWidth="2" /><path d="M68 150 H132" stroke="#1F2433" strokeWidth="5" /><path d="M68 160 H96 M68 167 H96 M68 174 H96 M68 181 H90" stroke="#9A927C" strokeWidth="2" /><path d="M104 180 Q104 162 112 164 L112 158 L119 163 L128 160 Q132 166 128 180Z" fill="#4A3228" /></g>,
  },
  // ───── Gardiens français (DELF B2 — la Querelle des Contes, personnages de Mme d'Aulnoy) ─────
  // L'Oiseau bleu : aigrette, couronne de roi, plume d'oie d'écrivain
  '&': {
    body: '#3E7AC2', belly: '#BFE0F2', head: '#4A8AD2', eye: '#16284A',
    back: <><path d="M58 118 Q6 110 10 172 Q28 158 34 178 Q46 164 62 168Z M142 118 Q194 110 190 172 Q172 158 166 178 Q154 164 138 168Z" fill="#2A5A9E" /><path d="M84 176 L72 200 L92 192 L100 200 L108 192 L128 200 L116 176Z" fill="#2A5A9E" /></>,
    top: <><path d="M92 50 Q62 30 60 8 Q86 14 96 44 Q92 14 106 0 Q116 18 104 44 Q118 18 140 14 Q136 36 108 50Z" fill="#7AB4EA" /></>,
    face: <path d="M88 98 Q100 92 112 98 L100 118Z" fill="#E8A83A" stroke="#B87A1E" strokeWidth="1.5" strokeLinejoin="round" />,
    front: <><path d="M74 54 L70 32 L84 43 L100 28 L116 43 L130 32 L126 54 Q100 44 74 54Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.5" strokeLinejoin="round" /><circle cx="100" cy="42" r="3.5" fill="#B8323F" /><g transform="rotate(24 158 146)"><path d="M158 188 V126" stroke="#8A7A5A" strokeWidth="2.5" /><path d="M158 166 Q142 144 158 104 Q176 140 158 166Z" fill="#FFFDF6" stroke="#CFC6B0" strokeWidth="1.5" /></g></>,
  },
  // La Chatte blanche : voile noir de deuil, collier et médaillon, éventail
  ';': {
    body: '#F6F3EE', belly: '#FFFFFF', head: '#FBF9F5', eye: '#2F7A8A',
    back: <><path d="M136 168 Q196 172 184 116 Q180 100 168 108 Q176 150 130 154Z" fill="#E6E0D6" /><path d="M54 62 Q30 120 44 184 L70 178 L66 80Z M146 62 Q170 120 156 184 L130 178 L134 80Z" fill="#3A3450" opacity="0.85" /></>,
    top: <>{ear(50, false, '#F6F3EE', '#F2B8B8')}{ear(150, true, '#F6F3EE', '#F2B8B8')}</>,
    face: <><path d="M94 101 H106 L100 108Z" fill="#E08A94" /><path d="M66 104 L44 100 M66 110 L46 114 M134 104 L156 100 M134 110 L154 114" stroke="#B8AEA0" strokeWidth="2" strokeLinecap="round" /></>,
    front: <><path d="M58 62 Q100 30 142 62 Q100 46 58 62Z" fill="#3A3450" /><path d="M70 130 Q100 150 130 130" stroke="#3E9A9A" strokeWidth="5" fill="none" /><ellipse cx="100" cy="150" rx="9" ry="11" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.5" /><path d="M100 144 q5 5 0 11 q-5 -6 0 -11Z" fill="#B8323F" /><g transform="translate(42 164) rotate(-18)"><path d="M0 12 L-26 -14 Q0 -38 26 -14Z" fill="#B8323F" /><path d="M0 12 L-15 -23 M0 12 L0 -27 M0 12 L15 -23" stroke="#F2C8A0" strokeWidth="2" /><circle cx="0" cy="12" r="3" fill="#E8BE4A" /></g></>,
  },
  // Le Nain jaune : justaucorps jaune, grand chapeau, balance de changeur, bourse
  '…': {
    body: '#E2B22E', belly: '#F6DE8A', head: '#F0C49A', eye: '#3A2410',
    top: <path d="M54 78 Q50 40 100 40 Q150 40 146 78Z" fill="#8A5A2A" />,
    under: <path d="M60 104 Q64 156 100 162 Q136 156 140 104 Q122 126 100 122 Q78 126 60 104Z" fill="#C8782A" />,
    face: <><ellipse cx="100" cy="102" rx="11" ry="9" fill="#E09A72" /><path d="M66 72 L90 78 M134 72 L110 78" stroke="#C8782A" strokeWidth="6" strokeLinecap="round" /></>,
    front: <><ellipse cx="100" cy="58" rx="66" ry="11" fill="#C8961E" /><path d="M66 58 Q64 14 100 12 Q136 14 134 58Z" fill="#E2B22E" /><path d="M66 48 Q100 58 134 48 V58 Q100 68 66 58Z" fill="#7A3A20" /><rect x="92" y="46" width="16" height="15" rx="2" fill="none" stroke="#F6E6A8" strokeWidth="3" /><path d="M126 32 Q160 -4 172 26 Q152 20 132 44Z" fill="#7A3A20" /><g stroke="#8A6A2A" strokeWidth="3" fill="none" strokeLinecap="round"><path d="M42 118 V132 M18 136 H66 M18 136 L10 156 M18 136 L26 156 M66 136 L58 162 M66 136 L74 162" /></g><path d="M7 156 H29 Q18 168 7 156Z M55 162 H77 Q66 174 55 162Z" fill="#E8BE4A" stroke="#8A6A2A" strokeWidth="1.5" /><path d="M146 150 Q132 178 156 184 Q180 178 166 150Z" fill="#8A4A2A" /><path d="M144 150 H168" stroke="#E8BE4A" strokeWidth="4" strokeLinecap="round" /><circle cx="156" cy="168" r="6" fill="#E8BE4A" /></>,
  },
  // Le Serpentin vert : anneaux d'émeraude, crête, petites ailes, traité scellé
  '±': {
    body: '#3E9A5A', belly: '#D8ECA0', head: '#48A866', eye: '#7A1F2A',
    back: <><path d="M52 118 Q12 78 8 122 Q20 118 22 136 Q34 126 42 142 Q50 134 60 142Z M148 118 Q188 78 192 122 Q180 118 178 136 Q166 126 158 142 Q150 134 140 142Z" fill="#8ACB6A" stroke="#2F7A46" strokeWidth="1.500" /><path d="M136 176 Q196 190 184 150 Q178 138 168 146 Q176 168 134 160Z" fill="#3E9A5A" /></>,
    top: <path d="M66 58 L62 26 L80 42 L88 14 L100 36 L112 14 L120 42 L138 26 L134 58 Q100 34 66 58Z" fill="#E8C24A" stroke="#B8902A" strokeWidth="1.5" strokeLinejoin="round" />,
    under: <><path d="M62 72 q6 -6 12 0 M76 60 q6 -6 12 0 M112 60 q6 -6 12 0 M126 72 q6 -6 12 0 M94 54 q6 -6 12 0" stroke="#2F7A46" strokeWidth="2.5" fill="none" strokeLinecap="round" /><ellipse cx="100" cy="110" rx="26" ry="15" fill="#8ACB6A" /></>,
    face: <><path d="M93 103 h1 M106 103 h1" stroke="#2F6338" strokeWidth="4" strokeLinecap="round" /><path d="M100 121 V136 M100 136 l-5 7 M100 136 l5 7" stroke="#C8323F" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M72 146 Q100 156 128 146 M69 158 Q100 169 131 158 M74 170 Q100 180 126 170" stroke="#8AB85A" strokeWidth="3" fill="none" /><g transform="rotate(10 158 158)"><path d="M138 132 H176 V176 H138Z" fill="#FFFDF2" stroke="#C8BC9A" strokeWidth="1.500" /><path d="M134 128 H180 V136 H134Z" fill="#EADFC0" stroke="#C8BC9A" strokeWidth="1.5" /><path d="M144 144 H170 M144 151 H170 M144 158 H160" stroke="#8A8270" strokeWidth="2" /><circle cx="167" cy="168" r="7" fill="#B8323F" /></g></>,
  },
  // La Biche au bois : grands yeux, taches, guirlande de fleurs, croissant de lune
  Ÿ: {
    body: '#B87A4A', belly: '#F4E2C4', head: '#C48854', eye: '#2A1A10',
    back: <path d="M144 158 Q168 146 166 166 Q160 174 142 172Z" fill="#F4E2C4" />,
    top: <><path d="M60 66 Q14 34 12 64 Q26 90 60 86Z M140 66 Q186 34 188 64 Q174 90 140 86Z" fill="#B87A4A" /><path d="M56 70 Q26 52 24 66 Q36 80 58 80Z M144 70 Q174 52 176 66 Q164 80 142 80Z" fill="#F0C0A8" /></>,
    under: <><ellipse cx="100" cy="110" rx="24" ry="17" fill="#F4E2C4" /><path d="M94 44 Q100 78 106 44Z" fill="#8A5630" /></>,
    face: <><ellipse cx="100" cy="102" rx="8" ry="5.500" fill="#3A2418" /><path d="M68 74 L62 68 M74 70 L70 63 M132 74 L138 68 M126 70 L130 63" stroke="#2A1A10" strokeWidth="2.5" strokeLinecap="round" /></>,
    front: <><g fill="#F4E2C4">{[[58, 132], [66, 148], [60, 162], [142, 132], [134, 148], [140, 162]].map(([cx, cy]) => <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r="4" />)}</g><path d="M60 58 Q100 34 140 58" stroke="#4E8A4A" strokeWidth="5" fill="none" strokeLinecap="round" />{[[64, 55, '#E88AA0'], [82, 46, '#FFFDF6'], [100, 43, '#E88AA0'], [118, 46, '#FFFDF6'], [136, 55, '#E88AA0']].map(([cx, cy, c]) => <g key={cx}><circle cx={cx} cy={cy} r="7.5" fill={String(c)} stroke="#C86A84" strokeWidth="1" /><circle cx={cx} cy={cy} r="2.800" fill="#E8BE4A" /></g>)}<path d="M94 20 A13 13 0 1 0 108 30 A10 10 0 0 1 94 20Z" fill="#F2E2A0" stroke="#C8A84A" strokeWidth="1.500" /></>,
  },
  // Le Mouton royal : toison bouclée, cornes, couronne, écharpe et table de la loi
  '=': {
    body: '#F2ECDD', belly: '#FFFDF4', head: '#5A4A42', eye: '#F2D27A',
    back: <g fill="#E4DAC4">{[[52, 122], [44, 144], [52, 166], [148, 122], [156, 144], [148, 166]].map(([cx, cy]) => <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r="18" />)}</g>,
    top: <><path d="M58 66 Q10 48 14 92 Q22 118 46 104 Q32 102 34 86 Q40 76 58 84Z M142 66 Q190 48 186 92 Q178 118 154 104 Q168 102 166 86 Q160 76 142 84Z" fill="#C8A878" stroke="#8A6A42" strokeWidth="2" /></>,
    under: <><g fill="#F7F1E2">{[[66, 56], [82, 46], [100, 42], [118, 46], [134, 56], [90, 58], [110, 58]].map(([cx, cy]) => <circle key={cx} cx={cx} cy={cy} r="13" />)}</g><ellipse cx="100" cy="110" rx="22" ry="15" fill="#8A7466" /></>,
    face: <path d="M92 101 H108 L100 109Z" fill="#2A1F1A" />,
    front: <><path d="M76 42 L72 16 L87 29 L100 10 L113 29 L128 16 L124 42 Q100 33 76 42Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.5" strokeLinejoin="round" /><path d="M58 126 Q104 142 138 172 L126 180 Q98 154 54 140Z" fill="#2F5FA8" stroke="#E8BE4A" strokeWidth="2" /><g transform="rotate(-8 44 164)"><path d="M26 184 V152 Q26 142 44 142 Q62 142 62 152 V184Z" fill="#D8D2C4" stroke="#A8A090" strokeWidth="2" /><path d="M34 158 H54 M34 168 H54" stroke="#5A4A42" strokeWidth="4" strokeLinecap="round" /></g></>,
  },
  // La Grenouille bienfaisante : bonnet d'astronome, longue-vue, constellations
  '%': {
    body: '#6AA84A', belly: '#E8F0B8', head: '#78B856', eye: '#1F3A1A',
    top: <><circle cx="72" cy="56" r="19" fill="#78B856" /><circle cx="128" cy="56" r="19" fill="#78B856" /></>,
    under: <><circle cx="80" cy="84" r="15" fill="#F6F8DC" /><circle cx="120" cy="84" r="15" fill="#F6F8DC" /></>,
    face: <path d="M94 102 h1 M105 102 h1" stroke="#3E6A2A" strokeWidth="3.5" strokeLinecap="round" />,
    front: <><path d="M62 50 L110 2 L138 50 Q100 36 62 50Z" fill="#2E3E7A" /><path d="M58 52 Q100 34 142 52 L140 60 Q100 44 60 60Z" fill="#E8BE4A" /><path d="M107 17 l2.500 5 l5.500 0.600 l-4 4 l1 5.500 l-5 -2.700 l-5 2.700 l1 -5.500 l-4 -4 l5.500 -0.600Z M88 32 l1.500 3 l3.500 0.400 l-2.500 2.500 l0.500 3.500 l-3 -1.700 l-3 1.700 l0.500 -3.500 l-2.500 -2.500 l3.500 -0.400Z" fill="#F2E2A0" /><g transform="rotate(-32 156 142)"><rect x="126" y="134" width="30" height="16" rx="2" fill="#8A5A2A" /><rect x="152" y="130" width="28" height="24" rx="2" fill="#B87A3A" /><path d="M126 134 V150 M152 130 V154 M178 130 V154" stroke="#E8BE4A" strokeWidth="4" /></g><path d="M80 146 L92 158 L108 148 L120 162" stroke="#6AA84A" strokeWidth="2" fill="none" /><g fill="#3E7A2A"><circle cx="80" cy="146" r="3" /><circle cx="92" cy="158" r="3" /><circle cx="108" cy="148" r="3" /><circle cx="120" cy="162" r="3" /></g></>,
  },
  // Le Sphinx des Anciens : némès rayé, ailes, corps de lion sur un socle, laurier
  '“': {
    body: '#D8B26A', belly: '#F0D89A', head: '#E8C48A', eye: '#5A2A1A',
    back: <><path d="M56 122 Q2 92 4 44 Q26 54 32 72 Q44 66 50 84 Q62 86 66 118Z M144 122 Q198 92 196 44 Q174 54 168 72 Q156 66 150 84 Q138 86 134 118Z" fill="#B8863A" stroke="#8A6224" strokeWidth="2" strokeLinejoin="round" /><path d="M138 174 Q190 178 180 144" stroke="#C89A52" strokeWidth="8" fill="none" strokeLinecap="round" /><circle cx="180" cy="142" r="8" fill="#8A6224" /></>,
    top: <><path d="M100 34 Q50 34 46 84 L34 146 H64 L70 92 H130 L136 146 H166 L154 84 Q150 34 100 34Z" fill="#2F5FA8" /><path d="M46 98 L66 102 M42 112 L64 116 M39 126 L62 130 M154 98 L134 102 M158 112 L136 116 M161 126 L138 130" stroke="#E8BE4A" strokeWidth="5" /></>,
    under: <path d="M56 74 Q62 40 100 40 Q138 40 144 74 Q100 54 56 74Z" fill="#2F5FA8" stroke="#E8BE4A" strokeWidth="3" />,
    face: <><path d="M68 72 Q80 64 92 71 M108 71 Q120 64 132 72" stroke="#5A2A1A" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M100 92 L95 105 H104" stroke="#B88A52" strokeWidth="2.500" fill="none" strokeLinecap="round" strokeLinejoin="round" /></>,
    front: <><path d="M58 60 Q74 30 98 34 M142 60 Q126 30 102 34" stroke="#4E8A4A" strokeWidth="3" fill="none" /><g fill="#5EA05A">{[[62, 50, -50], [72, 40, -35], [86, 33, -15], [138, 50, 50], [128, 40, 35], [114, 33, 15]].map(([cx, cy, r]) => <ellipse key={cx} cx={cx} cy={cy} rx="8" ry="4" transform={`rotate(${r} ${cx} ${cy})`} />)}</g><path d="M40 184 H160 V198 H40Z" fill="#C9C2B2" stroke="#9A927E" strokeWidth="2" /><path d="M62 184 q0 -12 16 -12 q16 0 16 12 M106 184 q0 -12 16 -12 q16 0 16 12" fill="#E2BE78" stroke="#A87C3A" strokeWidth="2" /></>,
  },
  // ───── Gardiens français (DALF C1 — le Cabinet des fées, créatures du siècle des Lumières) ─────
  // Micromégas : géant étoilé, perruque, loupe de diamant, toits de Paris à ses pieds
  '∞': {
    body: '#2E3E7A', belly: '#4A5EA8', head: '#8FC4D8', eye: '#1B2348',
    back: <g fill="#F2E2A0">{[[18, 40, 3], [34, 18, 2], [176, 30, 3], [188, 62, 2], [14, 92, 2], [184, 104, 3]].map(([cx, cy, r]) => <circle key={`${cx}-${cy}`} cx={cx} cy={cy} r={r} />)}</g>,
    top: <><circle cx="50" cy="74" r="16" fill="#F4F1EA" /><circle cx="150" cy="74" r="16" fill="#F4F1EA" /><circle cx="48" cy="98" r="14" fill="#E4DFD4" /><circle cx="152" cy="98" r="14" fill="#E4DFD4" /></>,
    under: <path d="M54 72 Q56 36 100 34 Q144 36 146 72 Q124 52 100 54 Q76 52 54 72Z" fill="#F4F1EA" />,
    front: <><circle cx="120" cy="84" r="17" fill="#CFF2FF" opacity="0.350" /><circle cx="120" cy="84" r="17" fill="none" stroke="#E8BE4A" strokeWidth="4" /><path d="M133 96 L150 122" stroke="#E8BE4A" strokeWidth="5" strokeLinecap="round" /><path d="M86 126 L100 134 L114 126 L112 146 L100 138 L88 146Z" fill="#FFFFFF" stroke="#D8D2C4" strokeWidth="1" /><g fill="#F2E2A0"><circle cx="78" cy="152" r="2.500" /><circle cx="122" cy="156" r="2.500" /><circle cx="100" cy="160" r="2.500" /></g><path d="M22 198 V184 L32 176 L42 184 V180 L54 170 L66 180 V186 H74 V176 L80 166 L86 176 V184 H96 L106 174 L116 184 V178 L128 168 L140 178 V186 L150 178 L162 186 V180 L170 174 L178 180 V198Z" fill="#6A5A6E" /><g fill="#F2C85A"><rect x="30" y="186" width="4" height="5" /><rect x="52" y="182" width="4" height="5" /><rect x="78" y="180" width="4" height="5" /><rect x="104" y="186" width="4" height="5" /><rect x="126" y="180" width="4" height="5" /><rect x="154" y="188" width="4" height="5" /></g></>,
  },
  // Le Canard de Vaucanson : cuivre, rivets, engrenages apparents, clé de remontoir
  '÷': {
    body: '#C87A3E', belly: '#E8B074', head: '#D88A4A', eye: '#2A1A12',
    back: <><g stroke="#8A6A2A" strokeWidth="6" fill="none"><path d="M150 140 H172" /><circle cx="180" cy="130" r="9" /><circle cx="180" cy="150" r="9" /></g><path d="M56 122 Q14 116 12 160 L28 154 L30 172 L44 162 L52 174 L64 156Z" fill="#A85E2A" stroke="#7A4018" strokeWidth="2" strokeLinejoin="round" /></>,
    top: <path d="M92 48 Q86 26 100 18 Q98 30 108 34 Q116 24 122 30 Q118 44 108 50Z" fill="#A85E2A" />,
    under: <path d="M100 46 V68 M60 78 Q66 60 78 52 M140 78 Q134 60 122 52" stroke="#A85E2A" strokeWidth="2.500" fill="none" />,
    face: <><path d="M72 102 Q100 88 128 102 Q132 112 116 114 Q100 118 84 114 Q68 112 72 102Z" fill="#E8C24A" stroke="#A87C1E" strokeWidth="2" /><path d="M74 106 Q100 114 126 106" stroke="#A87C1E" strokeWidth="2" fill="none" /></>,
    front: <><circle cx="100" cy="150" r="24" fill="#5A3418" /><g fill="#E8BE4A"><circle cx="93" cy="146" r="10" /><circle cx="111" cy="158" r="7" />{[0, 45, 90, 135, 180, 225, 270, 315].map((a) => <rect key={a} x="91" y="133" width="4" height="5" transform={`rotate(${a} 93 146)`} />)}{[0, 60, 120, 180, 240, 300].map((a) => <rect key={`p${a}`} x="109.500" y="148.500" width="3" height="4" transform={`rotate(${a} 111 158)`} />)}</g><circle cx="93" cy="146" r="4" fill="#5A3418" /><circle cx="111" cy="158" r="2.500" fill="#5A3418" /><circle cx="100" cy="150" r="24" fill="none" stroke="#8A4E20" strokeWidth="4" />{[0, 60, 120, 180, 240, 300].map((a) => <circle key={`r${a}`} cx="100" cy="126" r="2" fill="#F2D27A" transform={`rotate(${a} 100 150)`} />)}<path d="M64 184 l-10 10 h20 Z M136 184 l-10 10 h20 Z" fill="#E8C24A" stroke="#A87C1E" strokeWidth="1.500" /></>,
  },
  // Le Phénix de Babylone : ailes de flammes, aigrette, œuf d'or dans les cendres
  '≈': {
    body: '#D8452E', belly: '#F6B04A', head: '#E85A34', eye: '#4A1410',
    back: <><path d="M58 126 Q10 116 6 50 Q24 72 30 64 Q30 86 42 80 Q42 100 56 96Z M142 126 Q190 116 194 50 Q176 72 170 64 Q170 86 158 80 Q158 100 144 96Z" fill="#F0852E" /><path d="M58 126 Q26 112 20 78 Q34 98 44 96 Q48 108 60 108Z M142 126 Q174 112 180 78 Q166 98 156 96 Q152 108 140 108Z" fill="#F8CE5A" /></>,
    top: <><path d="M82 52 Q64 30 72 6 Q84 20 92 42 Q88 14 102 -2 Q112 16 106 42 Q116 20 130 8 Q136 32 118 52Z" fill="#F0852E" /><path d="M92 50 Q86 32 92 20 Q98 30 100 44 Q104 30 110 22 Q114 36 108 50Z" fill="#F8CE5A" /></>,
    face: <path d="M88 97 Q100 91 112 97 L100 118Z" fill="#F2C24A" stroke="#A8641E" strokeWidth="1.500" strokeLinejoin="round" />,
    front: <><path d="M78 138 q7 8 14 0 q8 8 16 0 q7 8 14 0 M84 152 q8 8 16 0 q8 8 16 0" stroke="#D8452E" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M34 198 Q50 176 100 178 Q150 176 166 198Z" fill="#6A6470" /><path d="M52 198 Q70 184 100 186 Q130 184 148 198Z" fill="#8A8490" /><ellipse cx="100" cy="180" rx="12" ry="15" fill="#F2D27A" stroke="#B8862A" strokeWidth="2" /><path d="M90 178 l6 -5 l5 6 l5 -6 l5 5" stroke="#B8862A" strokeWidth="1.800" fill="none" /><g fill="#F0852E"><circle cx="50" cy="180" r="2.500" /><circle cx="152" cy="178" r="2.500" /><circle cx="70" cy="174" r="1.800" /></g></>,
  },
  // La Chienne de la reine : épagneule, longues oreilles bouclées, ruban royal, empreintes dans le sable
  '√': {
    body: '#F2E8D8', belly: '#FFFFFF', head: '#F6EEE0', eye: '#3A2010',
    back: <path d="M140 160 Q186 160 178 122 Q168 134 160 128 Q160 146 134 146Z" fill="#A85A2E" />,
    top: <><path d="M66 50 Q24 48 22 104 Q22 134 42 134 Q58 132 62 92Z M134 50 Q176 48 178 104 Q178 134 158 134 Q142 132 138 92Z" fill="#A85A2E" /><path d="M32 112 q6 8 0 14 M44 108 q6 8 0 18 M168 112 q-6 8 0 14 M156 108 q-6 8 0 18" stroke="#7A3E1C" strokeWidth="2.500" fill="none" strokeLinecap="round" /></>,
    under: <><path d="M62 88 Q58 50 92 44 L96 70 Q92 96 76 100Z M138 88 Q142 50 108 44 L104 70 Q108 96 124 100Z" fill="#B8683A" /><ellipse cx="100" cy="108" rx="24" ry="16" fill="#FFFFFF" /></>,
    face: <ellipse cx="100" cy="100" rx="9" ry="6.500" fill="#2A1A14" />,
    front: <><path d="M66 128 Q100 146 134 128 L132 138 Q100 156 68 138Z" fill="#7A2F8A" /><circle cx="100" cy="152" r="10" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.500" /><path d="M94 156 V149 L97 152 L100 147 L103 152 L106 149 V156Z" fill="#7A2F8A" /><path d="M20 198 Q100 180 180 198Z" fill="#E2C88A" /><g fill="#A8884A">{[[52, 192], [84, 188], [118, 188], [150, 192]].map(([cx, cy], i) => <g key={cx} opacity={i === 2 ? 0.450 : 1}><ellipse cx={cx} cy={cy + 1} rx="4" ry="3" /><circle cx={cx - 4} cy={cy - 3} r="1.500" /><circle cx={cx} cy={cy - 4.500} r="1.500" /><circle cx={cx + 4} cy={cy - 3} r="1.500" /></g>)}</g></>,
  },
  // Le Taureau blanc : ancien roi, cornes, page plantée sur la corne, couronne en pointillé
  '≠': {
    body: '#F4F1EA', belly: '#FFFFFF', head: '#FBF9F4', eye: '#2A3A6A',
    back: <><path d="M140 154 Q178 148 178 176" stroke="#E4DCCB" strokeWidth="7" fill="none" strokeLinecap="round" /><path d="M178 172 q-10 10 -3 20 q14 -4 3 -20Z" fill="#B8AE9A" /></>,
    top: <><path d="M64 62 Q26 62 22 18 Q42 44 74 44Z M136 62 Q174 62 178 18 Q158 44 126 44Z" fill="#D8C08A" stroke="#8A6E3A" strokeWidth="2" strokeLinejoin="round" /><path d="M56 74 Q30 70 26 86 Q42 96 58 88Z M144 74 Q170 70 174 86 Q158 96 142 88Z" fill="#E4DCCB" /></>,
    under: <><ellipse cx="100" cy="112" rx="30" ry="18" fill="#F2C8BC" /><path d="M86 46 q6 14 14 6 q8 8 14 -6 q-2 22 -14 20 q-12 2 -14 -20Z" fill="#E4DCCB" /></>,
    face: <><ellipse cx="90" cy="105" rx="3.500" ry="4.500" fill="#A86A60" /><ellipse cx="110" cy="105" rx="3.500" ry="4.500" fill="#A86A60" /></>,
    front: <><path d="M76 38 L72 12 L87 25 L100 6 L113 25 L128 12 L124 38 Z" fill="#F2E2A0" opacity="0.350" stroke="#B8862A" strokeWidth="2.500" strokeDasharray="5 4" strokeLinejoin="round" /><g transform="rotate(-14 24 34)"><rect x="6" y="20" width="32" height="40" rx="1.500" fill="#FFFDF2" stroke="#C8BC9A" strokeWidth="1.500" /><path d="M11 29 H33 M11 36 H33 M11 43 H33 M11 50 H25" stroke="#9A927C" strokeWidth="2" /></g><path d="M64 130 Q100 150 136 130" stroke="#3E6FA8" strokeWidth="6" fill="none" /><path d="M90 142 H110 L108 158 Q100 164 92 158Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="1.500" /><circle cx="100" cy="159" r="2.500" fill="#5A4020" /></>,
  },
  // Le Joueur d'échecs : automate de bois à perruque, visage entrouvert sur ses rouages, damier et tiroir
  '½': {
    body: '#7A2F4A', belly: '#A84A66', head: '#E2B88A', eye: '#2A1A14',
    top: <><circle cx="52" cy="72" r="13" fill="#EDE8DE" /><circle cx="148" cy="72" r="13" fill="#EDE8DE" /><circle cx="50" cy="94" r="12" fill="#DAD3C4" /><circle cx="150" cy="94" r="12" fill="#DAD3C4" /></>,
    under: <><path d="M100 44 Q146 44 146 86 Q146 122 100 126Z" fill="#C89A66" /><path d="M54 74 Q58 38 100 38 Q142 38 146 74 Q124 58 100 60 Q76 58 54 74Z" fill="#EDE8DE" /><path d="M100 60 V126" stroke="#8A5E34" strokeWidth="2" /></>,
    face: <><path d="M88 112 V124 M112 112 V124" stroke="#8A5E34" strokeWidth="2.500" /><circle cx="134" cy="104" r="7" fill="#E8BE4A" />{[0, 60, 120, 180, 240, 300].map((a) => <rect key={a} x="132.500" y="94.500" width="3" height="4" fill="#E8BE4A" transform={`rotate(${a} 134 104)`} />)}<circle cx="134" cy="104" r="2.500" fill="#8A5E34" /><circle cx="66" cy="104" r="6" fill="#E08A74" opacity="0.600" /></>,
    front: <><path d="M88 128 L100 136 L112 128 L110 146 L100 138 L90 146Z" fill="#FFFFFF" /><path d="M30 158 H170 L178 170 H22Z" fill="#F0E2C0" stroke="#5A3418" strokeWidth="2" /><g fill="#5A3418">{[0, 1, 2, 3, 4, 5, 6].map((i) => <path key={i} d={`M${34 + i * 19} ${i % 2 ? 164 : 158.500} h9.500 l0.500 5.500 h-10Z`} />)}</g><rect x="24" y="170" width="152" height="28" fill="#8A5630" /><rect x="70" y="175" width="60" height="17" rx="2" fill="#A86C3E" stroke="#5A3418" strokeWidth="2" /><circle cx="100" cy="183.500" r="3" fill="#E8BE4A" /><path d="M46 158 v-9 q-4 -3 0 -8 l-2 -4 l5 -5 l5 5 l-2 4 q4 5 0 8 v9Z" fill="#FFFDF2" stroke="#8A7A5A" strokeWidth="1.500" /><path d="M146 158 v-8 h-3 v-10 h4 v3 h3 v-3 h4 v3 h3 v-3 h4 v10 h-3 v8Z" fill="#3A2A24" /></>,
  },
  // Le Coq de la montgolfière : crête, bec, nacelle d'osier et ballon d'azur fleurdelisé
  '↑': {
    body: '#E8E2D4', belly: '#FFFFFF', head: '#F6F1E6', eye: '#3A2010',
    back: <><path d="M100 40 Q26 40 28 -4 Q40 -46 100 -46 Q160 -46 172 -4 Q174 40 100 40Z" transform="translate(0 32) scale(1 0.700)" fill="#3E6FB8" /><path d="M34 34 L52 152 M166 34 L148 152" stroke="#8A6A3A" strokeWidth="2.500" /><path d="M36 30 Q100 52 164 30" stroke="#E8BE4A" strokeWidth="5" fill="none" /><g fill="#F2D27A"><circle cx="58" cy="18" r="4" /><circle cx="142" cy="18" r="4" /></g><path d="M144 132 Q190 130 186 84 Q172 96 170 86 Q160 102 152 96 Q150 112 140 114Z" fill="#2F6A5A" /></>,
    top: <path d="M76 52 Q66 30 78 26 Q86 28 88 38 Q88 18 100 16 Q112 18 112 38 Q116 26 124 28 Q134 34 122 54Z" fill="#D8323F" stroke="#A01F2E" strokeWidth="1.500" />,
    face: <><path d="M86 98 Q100 90 114 98 L100 113Z" fill="#E8A83A" stroke="#B87A1E" strokeWidth="1.500" strokeLinejoin="round" /><path d="M92 112 Q86 130 95 130 Q101 126 100 114 Q99 126 106 130 Q114 128 108 112Z" fill="#D8323F" /></>,
    front: <><path d="M44 148 H156 L148 198 H52Z" fill="#C89A56" /><path d="M46 160 H154 M48 172 H152 M50 185 H150 M62 148 L66 198 M81 148 L83 198 M100 148 V198 M119 148 L117 198 M138 148 L134 198" stroke="#8A6430" strokeWidth="2" /><rect x="40" y="142" width="120" height="9" rx="4.500" fill="#A87A3E" /><g transform="rotate(8 146 164)"><rect x="132" y="150" width="24" height="30" fill="#FFFDF2" stroke="#C8BC9A" strokeWidth="1.500" /><path d="M136 157 H152 M136 163 H152 M136 169 H147" stroke="#9A927C" strokeWidth="1.800" /></g></>,
  },
  // Le Griffon censeur : tête d'aigle à besicles, ailes, sceau de cire et manuscrit
  '№': {
    body: '#A8783A', belly: '#DCBC82', head: '#F2EDE0', eye: '#6A1F1A',
    back: <><path d="M56 122 Q0 108 8 36 Q26 52 34 48 Q36 68 48 64 Q50 84 62 84Z M144 122 Q200 108 192 36 Q174 52 166 48 Q164 68 152 64 Q150 84 138 84Z" fill="#6A4A28" stroke="#4A3018" strokeWidth="2" strokeLinejoin="round" /><path d="M138 178 Q188 184 182 146" stroke="#A8783A" strokeWidth="7" fill="none" strokeLinecap="round" /><path d="M182 148 q-12 -12 0 -22 q12 10 0 22Z" fill="#6A4A28" /></>,
    top: <path d="M66 58 L54 22 L84 46Z M134 58 L146 22 L116 46Z" fill="#D8CDB4" stroke="#A89A78" strokeWidth="2" strokeLinejoin="round" />,
    under: <path d="M58 112 l8 14 l10 -8 l10 12 l14 -10 l14 10 l10 -12 l10 8 l8 -14 Q100 132 58 112Z" fill="#F2EDE0" />,
    face: <><path d="M88 94 Q100 86 114 95 Q118 108 104 120 Q106 108 96 107 Q86 104 88 94Z" fill="#E8A83A" stroke="#A8701E" strokeWidth="1.800" strokeLinejoin="round" /><path d="M64 68 L90 76 M136 68 L110 76" stroke="#6A4A28" strokeWidth="5" strokeLinecap="round" /></>,
    front: <><g fill="none" stroke="#E8BE4A" strokeWidth="3.500"><circle cx="80" cy="84" r="16" /><circle cx="120" cy="84" r="16" /><path d="M96 84 Q100 80 104 84" /></g><g transform="rotate(-5 100 168)"><rect x="60" y="142" width="80" height="54" rx="2" fill="#FFFDF2" stroke="#C8BC9A" strokeWidth="2" /><path d="M68 152 H132 M68 160 H132 M68 168 H132 M68 176 H104" stroke="#9A927C" strokeWidth="2.500" /><path d="M112 184 l-4 14 l8 -4 l5 7 l2 -15Z" fill="#8A1F2E" /><circle cx="117" cy="179" r="11" fill="#B8323F" stroke="#8A1F2E" strokeWidth="2" /><path d="M112 179 l4 4 l7 -8" stroke="#F2C8C0" strokeWidth="2.500" fill="none" strokeLinecap="round" /></g><path d="M58 150 q8 -8 16 0 l-2 8 h-12Z M126 146 q8 -8 16 0 l-2 8 h-12Z" fill="#E8A83A" stroke="#A8701E" strokeWidth="1.500" /></>,
  },
  // ───── Gardiens français (DALF C2 — la Bibliothèque de minuit, conteurs du XIXe siècle) ─────
  // Trilby : lutin du foyer, bonnet écossais, tartan, braises et page roussie
  '∂': {
    body: '#3E7A4E', belly: '#C8443A', head: '#E8B080', eye: '#2A3A1E',
    back: <><path d="M40 198 V120 Q40 60 100 60 Q160 60 160 120 V198Z" fill="#3A2A2E" /><path d="M46 198 Q24 160 44 122 Q48 142 58 134 Q56 160 66 198Z M154 198 Q176 160 156 122 Q152 142 142 134 Q144 160 134 198Z" fill="#F0852E" /><path d="M50 198 Q38 172 48 150 Q54 164 60 198Z M150 198 Q162 172 152 150 Q146 164 140 198Z" fill="#F8CE5A" /></>,
    top: <path d="M62 76 Q26 58 20 34 Q46 40 70 62Z M138 76 Q174 58 180 34 Q154 40 130 62Z" fill="#E8B080" stroke="#B87C50" strokeWidth="2" strokeLinejoin="round" />,
    under: <><path d="M50 64 Q52 26 100 24 Q148 26 150 64 Q100 46 50 64Z" fill="#2F4E7E" /><path d="M52 66 Q100 46 148 66 L147 56 Q100 38 53 56Z" fill="#C8443A" /><circle cx="100" cy="22" r="9" fill="#F4F1EA" /><path d="M126 40 Q150 20 162 -2 Q134 4 118 36Z" fill="#E8BE4A" /></>,
    front: <><g stroke="#F2D27A" strokeWidth="2.500" opacity="0.900"><path d="M76 130 V170 M100 126 V176 M124 130 V170 M70 142 H130 M69 158 H131" /></g><g stroke="#2A5A3A" strokeWidth="2"><path d="M88 128 V174 M112 128 V174 M69 150 H131" /></g><g transform="rotate(9 146 164)"><path d="M132 144 H162 V178 L156 184 L150 179 L143 186 L138 180 L132 184Z" fill="#FFFDF2" stroke="#A86C3E" strokeWidth="2" strokeLinejoin="round" /><path d="M137 152 H157 M137 159 H157 M137 166 H150" stroke="#9A927C" strokeWidth="2" /></g></>,
  },
  // La Cafetière enchantée : porcelaine bleue, bec, anse et volutes de vapeur
  '∴': {
    body: '#F6F3EC', belly: '#FFFFFF', head: '#F6F3EC', eye: '#1F3A6E',
    back: <><path d="M146 104 Q196 96 188 142 Q182 172 144 164" stroke="#2F5FA0" strokeWidth="9" fill="none" strokeLinecap="round" /><path d="M56 150 Q22 144 18 92 L6 84 Q24 74 34 86 Q38 122 62 124Z" fill="#F6F3EC" stroke="#2F5FA0" strokeWidth="3" strokeLinejoin="round" /><path d="M14 74 q-8 -10 0 -20 q8 -10 0 -20 M26 70 q-8 -10 0 -18" stroke="#C8D2DE" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    top: <><path d="M58 60 Q62 34 100 32 Q138 34 142 60Z" fill="#2F5FA0" /><rect x="94" y="20" width="12" height="14" fill="#2F5FA0" /><circle cx="100" cy="16" r="9" fill="#E8BE4A" stroke="#B8862A" strokeWidth="2" /></>,
    under: <path d="M55 64 Q100 46 145 64" stroke="#E8BE4A" strokeWidth="5" fill="none" strokeLinecap="round" />,
    front: <><path d="M60 126 Q100 142 140 126" stroke="#2F5FA0" strokeWidth="5" fill="none" /><g fill="#2F5FA0">{[0, 60, 120, 180, 240, 300].map((a) => <ellipse key={a} cx="100" cy="146" rx="5" ry="9" transform={`rotate(${a} 100 157)`} />)}</g><circle cx="100" cy="157" r="5" fill="#E8BE4A" /><path d="M70 150 q-10 6 -8 18 M130 150 q10 6 8 18" stroke="#4E8A4A" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M62 178 H138 L144 190 H56Z" fill="#E8BE4A" stroke="#B8862A" strokeWidth="2" strokeLinejoin="round" /></>,
  },
  // La Vénus d'Ille : bronze verdi, yeux d'argent, diadème, drapé et anneau de diamants
  '∆': {
    body: '#3E6E5E', belly: '#4E8270', head: '#5A8E7C', eye: '#DCE6EE',
    back: <path d="M46 200 V176 H154 V200Z" fill="#C9C2B2" stroke="#9A927E" strokeWidth="2" />,
    top: <><circle cx="100" cy="36" r="17" fill="#2F5648" /><path d="M54 96 Q42 48 100 40 Q158 48 146 96 Q150 124 138 124 Q144 100 130 80 H70 Q56 100 62 124 Q50 124 54 96Z" fill="#2F5648" /></>,
    under: <><path d="M56 78 Q60 44 100 44 Q140 44 144 78 Q124 58 100 60 Q76 58 56 78Z" fill="#2F5648" /><path d="M64 60 Q100 40 136 60" stroke="#C8A24A" strokeWidth="5" fill="none" /><path d="M94 50 L100 36 L106 50Z" fill="#C8A24A" /><path d="M66 70 Q78 62 90 69 M110 69 Q122 62 134 70" stroke="#2F5648" strokeWidth="3.500" fill="none" strokeLinecap="round" /></>,
    face: <path d="M101 82 L95 101 H105" stroke="#2F5648" strokeWidth="2.500" fill="none" strokeLinecap="round" strokeLinejoin="round" />,
    front: <><path d="M56 122 Q100 142 144 122 L150 180 H50Z" fill="#7AAE98" /><path d="M66 128 Q74 154 68 180 M88 134 Q96 158 90 180 M112 134 Q120 156 114 180 M134 128 Q140 152 134 180" stroke="#3E6E5E" strokeWidth="2.500" fill="none" /><path d="M56 122 Q100 142 144 122" stroke="#C8A24A" strokeWidth="4" fill="none" /><path d="M140 150 Q160 140 164 118 L160 96 Q164 88 169 96 L173 116 Q176 142 152 162Z" fill="#5A8E7C" stroke="#2F5648" strokeWidth="2" /><ellipse cx="166" cy="106" rx="8" ry="4" fill="none" stroke="#F2D27A" strokeWidth="3.500" /><path d="M160 100 l6 -9 l6 9 l-6 6Z" fill="#CFF2FF" stroke="#7AB8D8" strokeWidth="1.500" /><path d="M56 186 H144" stroke="#9A927E" strokeWidth="2" /></>,
  },
  // Le Homard de Nerval : pinces, antennes, haut-de-forme et ruban bleu
  '@': {
    body: '#2E5A8E', belly: '#7AA2CE', head: '#3A6CA6', eye: '#141E34',
    back: <><path d="M58 132 Q30 124 26 96" stroke="#2E5A8E" strokeWidth="12" fill="none" strokeLinecap="round" /><path d="M142 132 Q170 124 174 96" stroke="#2E5A8E" strokeWidth="12" fill="none" strokeLinecap="round" /><path d="M28 100 Q-2 92 4 56 Q12 40 20 50 L22 72 L32 48 Q46 52 44 76 Q42 96 28 100Z M172 100 Q202 92 196 56 Q188 40 180 50 L178 72 L168 48 Q154 52 156 76 Q158 96 172 100Z" fill="#3A6CA6" stroke="#1F3E66" strokeWidth="2.500" strokeLinejoin="round" /><path d="M56 160 l-24 10 M56 172 l-22 16 M144 160 l24 10 M144 172 l22 16" stroke="#2E5A8E" strokeWidth="5" strokeLinecap="round" /></>,
    top: <path d="M78 48 Q50 20 24 22 M122 48 Q150 20 176 22" stroke="#1F3E66" strokeWidth="3.500" fill="none" strokeLinecap="round" />,
    under: <><ellipse cx="80" cy="84" rx="14" ry="16" fill="#F4F8FC" /><ellipse cx="120" cy="84" rx="14" ry="16" fill="#F4F8FC" /><path d="M62 48 H138 Q142 56 134 56 H66 Q58 56 62 48Z" fill="#241E2E" /><path d="M74 50 L71 10 Q100 4 129 10 L126 50Z" fill="#2E2638" /><path d="M73 38 Q100 44 127 38 V48 H74Z" fill="#B8323F" /></>,
    front: <><path d="M70 146 Q100 156 130 146 M72 160 Q100 170 128 160" stroke="#2E5A8E" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M64 126 Q100 144 136 126" stroke="#6AB8E8" strokeWidth="7" fill="none" /><path d="M100 136 L82 126 V148Z M100 136 L118 126 V148Z" fill="#6AB8E8" stroke="#2F7AB0" strokeWidth="2" strokeLinejoin="round" /><circle cx="100" cy="136" r="4.500" fill="#2F7AB0" /><path d="M136 130 Q168 140 160 166 Q152 190 196 192" stroke="#6AB8E8" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
  },
  // La Fée aux gros yeux : yeux immenses, chignon, lampe et papillons de nuit
  'µ': {
    body: '#6A4A7E', belly: '#8A6AA0', head: '#F2CDB0', eye: '#3A2A5E',
    back: <><path d="M56 118 Q8 104 14 60 Q42 62 62 100Z M144 118 Q192 104 186 60 Q158 62 138 100Z" fill="#D8CCE8" opacity="0.850" stroke="#A892C0" strokeWidth="2" /><path d="M58 134 Q22 136 20 164 Q44 166 62 148Z M142 134 Q178 136 180 164 Q156 166 138 148Z" fill="#E8E0F2" opacity="0.850" stroke="#A892C0" strokeWidth="2" /></>,
    top: <><circle cx="100" cy="34" r="17" fill="#A8542E" /><path d="M52 90 Q44 44 100 40 Q156 44 148 90 L140 100 H60Z" fill="#A8542E" /></>,
    under: <><path d="M56 78 Q58 46 100 46 Q142 46 144 78 Q128 56 100 60 Q72 56 56 78Z" fill="#B8643A" /><circle cx="78" cy="86" r="21" fill="#FFFFFF" stroke="#C89A7A" strokeWidth="1.500" /><circle cx="122" cy="86" r="21" fill="#FFFFFF" stroke="#C89A7A" strokeWidth="1.500" /><circle cx="80" cy="85" r="14" fill="#9AC8B8" /><circle cx="120" cy="85" r="14" fill="#9AC8B8" /></>,
    face: <path d="M97 104 q3 3 6 0" stroke="#B87A5A" strokeWidth="2.500" fill="none" strokeLinecap="round" />,
    front: <><path d="M76 124 Q100 138 124 124 L128 134 Q100 150 72 134Z" fill="#F4F1EA" stroke="#D8CEDE" strokeWidth="1.500" /><circle cx="100" cy="137" r="5" fill="#4E8A4A" /><circle cx="150" cy="146" r="26" fill="#F8E08A" opacity="0.400" /><path d="M138 170 H162 L158 160 H142Z" fill="#B8862A" /><path d="M142 160 Q136 144 150 132 Q164 144 158 160Z" fill="#FFF6D0" stroke="#D8B45A" strokeWidth="2" /><path d="M150 156 Q144 148 150 140 Q156 148 150 156Z" fill="#F0852E" /><g>{[[168, 128, '#B8C2D0', 20], [128, 126, '#C8543F', -20], [178, 154, '#5EA08A', 60], [40, 148, '#B8C2D0', -30]].map(([cx, cy, c, r]) => <g key={`${cx}`} transform={`translate(${cx} ${cy}) rotate(${r})`}><path d="M0 0 Q-9 -9 -8 2 Q-5 7 0 2 Q5 7 8 2 Q9 -9 0 0Z" fill={String(c)} stroke="#4A3A5E" strokeWidth="1" /><path d="M0 -3 V5" stroke="#4A3A5E" strokeWidth="1.800" strokeLinecap="round" /></g>)}</g></>,
  },
  // La Stryge de Notre-Dame : pierre grise, ailes, cornes, langue tirée, accoudée à la balustrade
  '⌂': {
    body: '#8E8C94', belly: '#A4A2AA', head: '#9A98A0', eye: '#2A2A34',
    back: <path d="M58 122 Q18 128 4 62 Q22 70 28 60 Q38 80 48 70 Q54 88 66 92Z M142 122 Q182 128 196 62 Q178 70 172 60 Q162 80 152 70 Q146 88 134 92Z" fill="#74727C" stroke="#56545E" strokeWidth="2" strokeLinejoin="round" />,
    top: <><path d="M70 54 Q56 34 62 12 Q76 26 88 46Z M130 54 Q144 34 138 12 Q124 26 112 46Z" fill="#74727C" stroke="#56545E" strokeWidth="2" strokeLinejoin="round" /><path d="M58 78 Q30 66 26 50 Q46 50 64 64Z M142 78 Q170 66 174 50 Q154 50 136 64Z" fill="#9A98A0" stroke="#74727C" strokeWidth="2" /></>,
    under: <><path d="M64 70 Q80 60 94 74 M136 70 Q120 60 106 74" stroke="#5E5C66" strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M70 112 l6 5 M132 56 l-7 7 l3 7" stroke="#74727C" strokeWidth="2" fill="none" /></>,
    face: <><path d="M94 82 Q88 100 96 103 H104 Q112 100 106 82Z" fill="#86848E" stroke="#5E5C66" strokeWidth="1.800" /><path d="M78 110 Q100 118 122 110" stroke="#3E3C46" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M94 114 V126 Q100 134 106 126 V114Z" fill="#B87A7E" stroke="#8A5258" strokeWidth="1.500" /></>,
    front: <><path d="M14 168 H186 V182 H14Z" fill="#C9C2B2" stroke="#9A927E" strokeWidth="2" /><g fill="#D8D0BE" stroke="#9A927E" strokeWidth="2">{[22, 54, 86, 118, 150].map((x) => <path key={x} d={`M${x} 200 V190 Q${x + 14} 176 ${x + 28} 190 V200`} />)}</g><path d="M52 170 Q48 146 66 126 Q72 118 80 124 Q76 140 74 170Z M148 170 Q152 146 134 126 Q128 118 120 124 Q124 140 126 170Z" fill="#9A98A0" stroke="#74727C" strokeWidth="2" /><path d="M26 168 q6 -12 14 0Z M160 168 q8 -9 14 0Z" fill="#6A9A5E" /></>,
  },
  // Le Fantôme de l'Opéra : demi-masque, cape doublée de rouge, rose et partition
  '♩': {
    body: '#241E2E', belly: '#F4F1EA', head: '#E2C8A8', eye: '#3A1E1E',
    back: <><path d="M56 112 Q14 130 8 200 H192 Q186 130 144 112 Q100 132 56 112Z" fill="#241E2E" /><path d="M60 118 Q34 140 34 200 H166 Q166 140 140 118 Q100 134 60 118Z" fill="#A82A38" /></>,
    top: <path d="M46 120 L52 84 L76 110Z M154 120 L148 84 L124 110Z" fill="#241E2E" stroke="#4A3E58" strokeWidth="2" strokeLinejoin="round" />,
    under: <><path d="M54 80 Q54 40 100 40 Q146 40 146 80 Q132 56 104 56 Q74 54 54 80Z" fill="#1A1622" /><path d="M100 58 Q142 54 145 84 Q144 104 126 110 Q112 108 108 98 Q100 100 100 94Z" fill="#FFFFFF" stroke="#C8C2D0" strokeWidth="2" /><ellipse cx="120" cy="84" rx="12" ry="12" fill="#E4DEE8" /></>,
    front: <><path d="M82 124 L100 134 L118 124 V144 L100 136 L82 144Z" fill="#A82A38" stroke="#701A26" strokeWidth="1.500" strokeLinejoin="round" /><path d="M66 126 L92 176 L78 180 Q58 160 58 134Z M134 126 L108 176 L122 180 Q142 160 142 134Z" fill="#241E2E" /><g fill="#241E2E"><circle cx="100" cy="150" r="2.500" /><circle cx="100" cy="162" r="2.500" /></g><path d="M146 176 Q152 156 148 136" stroke="#3E7A3E" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M150 160 q12 -8 16 2 q-8 8 -16 -2Z" fill="#4E8A4A" /><circle cx="148" cy="128" r="12" fill="#C8323F" /><path d="M141 128 q7 -8 13 -1 q-1 7 -7 5 q-3 -3 1 -5" stroke="#7A1420" strokeWidth="2" fill="none" strokeLinecap="round" /><g transform="rotate(-8 46 164)"><rect x="28" y="144" width="36" height="42" rx="2" fill="#FFFDF2" stroke="#C8BC9A" strokeWidth="2" /><path d="M33 154 H59 M33 159 H59 M33 169 H59 M33 174 H59" stroke="#9A927C" strokeWidth="1.300" /><path d="M40 160 v-8 M50 174 v-8" stroke="#241E2E" strokeWidth="1.800" /><circle cx="38.500" cy="160" r="2.500" fill="#241E2E" /><circle cx="48.500" cy="174" r="2.500" fill="#241E2E" /></g></>,
  },
  // La Lune de Méliès : visage de carton crémeux, fusée dans l'œil, étoiles, nuage et ciseaux
  '◐': {
    body: '#5A6AA0', belly: '#7A8AC0', head: '#F6ECC8', eye: '#4A3E2A',
    back: <><circle cx="100" cy="86" r="62" fill="#F2E2A8" opacity="0.350" /><g fill="#F2D27A">{[[20, 40, 0], [180, 44, 12], [14, 116, 20], [186, 120, 0]].map(([cx, cy, r]) => <path key={`${cx}-${cy}`} transform={`translate(${cx} ${cy}) rotate(${r})`} d="M0 -10 L2.800 -3 L10 -3 L4.300 1.600 L6.200 9 L0 4.800 L-6.200 9 L-4.300 1.600 L-10 -3 L-2.800 -3Z" />)}</g></>,
    under: <><circle cx="100" cy="88" r="48" fill="#F6ECC8" stroke="#D8C68E" strokeWidth="3" /><g fill="#E8D8A2"><circle cx="76" cy="58" r="7" /><circle cx="98" cy="50" r="4" /><circle cx="64" cy="108" r="6" /><circle cx="134" cy="112" r="5" /></g></>,
    face: <><path d="M100 84 Q92 100 98 103 H104" stroke="#C8B070" strokeWidth="3" fill="none" strokeLinecap="round" /><circle cx="120" cy="84" r="13" fill="#E8D8A2" stroke="#C8B070" strokeWidth="2" /><g transform="rotate(38 120 84)"><path d="M111 84 V50 Q111 36 120 36 Q129 36 129 50 V84Z" fill="#8A929E" stroke="#4A525E" strokeWidth="2.500" /><path d="M111 52 H129 M111 74 H129" stroke="#4A525E" strokeWidth="2" /><circle cx="120" cy="63" r="4" fill="#CFE8F2" stroke="#4A525E" strokeWidth="1.500" /></g><path d="M110 96 q-4 9 0 12 q5 -2 0 -12Z" fill="#8AC0E0" /></>,
    front: <><path d="M20 200 Q12 180 34 178 Q40 160 62 168 Q76 154 98 166 Q118 152 136 168 Q160 160 166 178 Q188 180 180 200Z" fill="#FFFFFF" stroke="#D0D8E8" strokeWidth="2" /><g transform="rotate(20 154 152)" stroke="#6A727E" strokeWidth="4" fill="none" strokeLinecap="round"><path d="M146 128 L160 160 M164 128 L150 160" /><circle cx="146" cy="167" r="7" stroke="#B8323F" /><circle cx="164" cy="167" r="7" stroke="#B8323F" /></g></>,
  },
  // ───── Gardiens chinois (HSK 1 — Royaumes combattants, bêtes du Classique des monts et des mers) ─────
  // Nian : bête du Nouvel An, rouge, corne unique, crinière dorée, pétards
  年: {
    body: '#C8323F', belly: '#F2C14E', head: '#D9483B', eye: '#FFF3DC',
    top: <><path d="M60 70 Q50 40 74 46 Q78 28 96 38 Q110 24 120 40 Q144 30 140 70Z" fill="#E2B84A" /><path d="M100 44 L96 14 L108 40Z" fill="#F6EBD3" stroke="#B8962A" strokeWidth="2" /></>,
    face: <path d="M86 116 Q100 130 114 116" stroke="#5A1A10" strokeWidth="3" fill="none" />,
    front: <g transform="translate(160 150)"><rect x="-5" y="-14" width="10" height="22" rx="2" fill="#C8323F" stroke="#E2B84A" strokeWidth="2" /><path d="M0 -14 Q4 -22 0 -26" stroke="#5A4A3A" strokeWidth="2" fill="none" /></g>,
  },
  // Taotie : glouton des bronzes, vert-de-gris, motifs en spirale, grandes cornes
  饕: {
    body: '#3E7A6A', belly: '#8FBFA8', head: '#4E8A78', eye: '#F2D94E',
    top: <path d="M62 66 Q40 40 56 22 Q60 44 78 50 M138 66 Q160 40 144 22 Q140 44 122 50" stroke="#2E5A4E" strokeWidth="9" fill="none" strokeLinecap="round" />,
    under: <path d="M62 96 q8 -10 16 0 q-8 10 -16 0Z M122 96 q8 -10 16 0 q-8 10 -16 0Z" fill="none" stroke="#C9A24A" strokeWidth="2.4" />,
    face: <path d="M80 118 H120 M86 118 v8 M100 118 v10 M114 118 v8" stroke="#F6EBD3" strokeWidth="3" strokeLinecap="round" />,
  },
  // Renarde à neuf queues : fourrure blanche et orange, éventail de queues
  尾: {
    body: '#F2F0EA', belly: '#FFFFFF', head: '#F6F3EC', eye: '#C8323F',
    back: <g fill="#E8772E" stroke="#F6EBD3" strokeWidth="3">{[-60, -42, -24, -8, 8, 24, 42, 60, 0].map((a, i) => <ellipse key={i} cx="100" cy="96" rx="12" ry="56" transform={`rotate(${a} 100 150)`} />)}</g>,
    top: <>{ear(58, false, '#F2F0EA', '#E8772E')}{ear(142, true, '#F2F0EA', '#E8772E')}</>,
    under: <path d="M70 92 q6 -6 12 0 M118 92 q6 -6 12 0" stroke="#C8323F" strokeWidth="2.4" fill="none" />,
    face: <path d="M95 106 L105 106 L100 112Z" fill="#5A4A4A" />,
  },
  // Kui : bête à une patte, gris de tempête, corne courte, tambour de peau
  夔: {
    body: '#5A6A7A', belly: '#9AAAB8', head: '#6A7A8A', eye: '#F2D94E',
    top: <path d="M88 50 L94 30 L100 48 L106 30 L112 50" stroke="#3A4A58" strokeWidth="5" fill="none" strokeLinejoin="round" />,
    face: <path d="M84 116 Q100 126 116 116" stroke="#2A3440" strokeWidth="3" fill="none" />,
    front: <g transform="translate(152 150)"><ellipse cx="0" cy="0" rx="16" ry="12" fill="#C9A86A" stroke="#7A5A34" strokeWidth="3" /><path d="M-24 -18 L-12 -6 M-30 -6 L-18 -2" stroke="#F2D94E" strokeWidth="3" strokeLinecap="round" /></g>,
  },
  // Pixiu : lion ailé doré qui avale l'or, pièces trouées
  貔: {
    body: '#D9A63A', belly: '#F6E3A8', head: '#E2B84A', eye: '#5A1A10',
    back: <path d="M50 120 Q10 92 20 64 Q40 84 58 100 M150 120 Q190 92 180 64 Q160 84 142 100" fill="#C9A24A" stroke="#9A7A2A" strokeWidth="3" />,
    top: <path d="M96 46 Q100 26 112 22 Q106 36 106 46" fill="#9A7A2A" />,
    face: <path d="M84 116 Q100 128 116 116" stroke="#7A4A10" strokeWidth="3" fill="none" />,
    front: <g transform="translate(156 160)">{[0, 12].map((d) => <g key={d} transform={`translate(${d - 6} ${-d})`}><circle r="8" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="2" /><rect x="-2.5" y="-2.5" width="5" height="5" fill="#9A7A2A" /></g>)}</g>,
  },
  // Bifang : oiseau de feu à une patte, plumes bleues tachées de rouge, bec blanc, flammes
  毕: {
    body: '#2E6AA8', belly: '#9AC4E8', head: '#3A7ABA', eye: '#FFF3DC',
    back: <path d="M46 130 Q8 110 16 76 Q34 102 56 112 M154 130 Q192 110 184 76 Q166 102 144 112" fill="#2E5A92" />,
    top: <path d="M92 46 Q96 24 104 20 Q104 34 110 44" fill="#C8323F" />,
    under: <path d="M64 136 l6 -4 M80 150 l6 -4 M120 150 l6 -4 M134 136 l6 -4" stroke="#C8323F" strokeWidth="4" strokeLinecap="round" />,
    face: <path d="M92 104 L108 104 L100 120Z" fill="#F6F3EC" stroke="#C9C4BA" strokeWidth="1.5" />,
    front: <g transform="translate(160 156)"><path d="M0 12 Q-12 0 -4 -10 Q-2 0 4 -2 Q2 -14 10 -20 Q12 -4 10 6 Q8 12 0 12Z" fill="#E8772E" /><path d="M2 10 Q-4 2 0 -4 Q4 2 6 0 Q8 6 2 10Z" fill="#F2D94E" /></g>,
  },
  // Xiangliu : serpent vert à neuf têtes dressées
  柳: {
    body: '#4E7A3A', belly: '#B8C98A', head: '#5E8A48', eye: '#E2483B',
    back: <g stroke="#3E6A2E" strokeWidth="9" fill="none" strokeLinecap="round">{[-70, -52, -34, 34, 52, 70].map((a, i) => <path key={i} d="M100 130 Q100 80 100 40" transform={`rotate(${a} 100 130)`} />)}</g>,
    under: <g fill="#5E8A48">{[-70, -52, -34, 34, 52, 70].map((a, i) => <circle key={i} cx="100" cy="36" r="8" transform={`rotate(${a} 100 130)`} />)}</g>,
    face: <path d="M96 116 v10 l-4 5 M104 116 v10 l4 5" stroke="#C8323F" strokeWidth="2.6" fill="none" strokeLinecap="round" />,
  },
  // Zhulong : dragon-chandelle rouge, cornes de cerf, moustaches, bougie allumée
  烛: {
    body: '#B8322E', belly: '#F2C14E', head: '#C8423A', eye: '#F2D94E',
    top: <path d="M78 50 L70 22 L62 28 M70 22 L76 10 M122 50 L130 22 L138 28 M130 22 L124 10" stroke="#E2B84A" strokeWidth="5" fill="none" strokeLinecap="round" />,
    face: <path d="M84 112 Q60 118 46 108 M116 112 Q140 118 154 108" stroke="#F2C14E" strokeWidth="3" fill="none" strokeLinecap="round" />,
    back: <path d="M150 170 Q196 160 188 120 Q180 96 160 104" stroke="#B8322E" strokeWidth="14" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(156 152)"><rect x="-5" y="-6" width="10" height="22" rx="2" fill="#FFF3DC" stroke="#C9A24A" strokeWidth="2" /><path d="M0 -8 Q-6 -16 0 -26 Q6 -16 0 -8Z" fill="#F2A93B" /></g>,
  },
  // ───── Gardiens chinois (HSK 2 — royaume de Wu) ─────
  // Xingtian : géant sans tête, yeux sur la poitrine, bouche au nombril, hache et bouclier
  刑: {
    body: '#7A5A3A', belly: '#C9A86A', head: '#7A5A3A', eye: '#F6EBD3',
    top: <path d="M70 66 H130" stroke="#5A3A24" strokeWidth="6" strokeLinecap="round" />,
    face: <path d="M86 122 Q100 132 114 122 Q100 126 86 122Z" fill="#5A1A10" />,
    front: <g transform="translate(150 150)"><path d="M0 -30 V22" stroke="#5A3A24" strokeWidth="4" /><path d="M0 -30 Q20 -26 18 -10 Q8 -14 0 -12Z" fill="#B9AE98" stroke="#6A6458" strokeWidth="1.5" /></g>,
    back: <ellipse cx="44" cy="140" rx="18" ry="24" fill="#8E1B26" stroke="#E2B84A" strokeWidth="3" />,
  },
  // Jiuying : monstre d'eau et de feu à neuf têtes (bleu et rouge)
  婴: {
    body: '#2E5A92', belly: '#E8772E', head: '#3A6AA8', eye: '#F2D94E',
    back: <g strokeWidth="8" fill="none" strokeLinecap="round">{[-64, -44, -24, 24, 44, 64].map((a, i) => <path key={i} d="M100 130 Q100 90 100 48" stroke={i % 2 ? '#C8323F' : '#2E5A92'} transform={`rotate(${a} 100 130)`} />)}</g>,
    under: <g>{[-64, -44, -24, 24, 44, 64].map((a, i) => <circle key={i} cx="100" cy="44" r="7" fill={i % 2 ? '#C8323F' : '#3A6AA8'} transform={`rotate(${a} 100 130)`} />)}</g>,
    face: <ellipse cx="100" cy="120" rx="8" ry="6" fill="#1A2A40" />,
  },
  // Qiongqi : tigre ailé aux rayures sombres
  穷: {
    body: '#E8962E', belly: '#F6E3C8', head: '#F0A23A', eye: '#2A3A2A',
    back: <path d="M48 116 Q4 84 18 52 Q36 80 60 96 M152 116 Q196 84 182 52 Q164 80 140 96" fill="#6A5A4A" stroke="#3A2A1A" strokeWidth="2" />,
    top: <>{ear(62, false, '#F0A23A', '#3A2A1A')}{ear(138, true, '#F0A23A', '#3A2A1A')}</>,
    under: <path d="M76 66 l6 12 M100 60 v14 M124 66 l-6 12 M64 140 l12 -4 M136 140 l-12 -4" stroke="#3A2A1A" strokeWidth="4" strokeLinecap="round" />,
    face: <path d="M88 118 Q100 126 112 118 M94 118 v6 M106 118 v6" stroke="#3A2A1A" strokeWidth="2.6" fill="none" strokeLinecap="round" />,
  },
  // Kun : poisson géant des mers du Nord, nageoires, écailles
  鲲: {
    body: '#3E6A8A', belly: '#BFD8E8', head: '#4E7A9A', eye: '#F6EBD3',
    back: <path d="M30 150 L6 120 L10 170Z M170 150 L194 120 L190 170Z" fill="#2E5A7A" />,
    top: <path d="M82 54 Q100 18 118 54Z" fill="#2E5A7A" />,
    under: <g fill="none" stroke="#2E5A7A" strokeWidth="2">{[0, 1, 2].map((r) => [0, 1, 2, 3].map((c) => <path key={`${r}${c}`} d={`M${66 + c * 18 + (r % 2) * 9} ${140 + r * 10} q9 8 18 0`} />))}</g>,
    face: <path d="M86 118 Q100 124 114 118" stroke="#1A3A52" strokeWidth="3" fill="none" />,
  },
  // Hundun : chaos sans visage, sac jaune à six pattes et quatre ailes rouges
  混: {
    body: '#E2B84A', belly: '#F2D58A', head: '#E2B84A', eye: '#E2B84A',
    back: <path d="M50 110 Q14 90 22 60 Q40 88 58 98 M150 110 Q186 90 178 60 Q160 88 142 98" fill="#C8323F" />,
    face: <path d="M70 100 q10 -8 20 0 q10 8 20 0 q10 -8 20 0" stroke="#C9A24A" strokeWidth="2" fill="none" />,
    front: <g fill="#C9A24A">{[64, 84, 116, 136].map((x) => <rect key={x} x={x - 4} y="182" width="8" height="10" rx="3" />)}</g>,
  },
  // Baize : bête blanche savante, cornes, barbiche, rouleau
  泽: {
    body: '#F2F0EA', belly: '#FFFFFF', head: '#F6F3EC', eye: '#2F7A6E',
    top: <path d="M80 50 Q70 26 80 14 M120 50 Q130 26 120 14" stroke="#C9A24A" strokeWidth="6" fill="none" strokeLinecap="round" />,
    under: <path d="M66 140 q6 -6 12 0 M122 140 q6 -6 12 0 M94 72 q6 -6 12 0" stroke="#2F7A6E" strokeWidth="2.4" fill="none" />,
    face: <path d="M96 124 Q100 140 104 124" fill="#E8E2D4" stroke="#C9C4BA" strokeWidth="1.5" />,
    front: <g transform="translate(156 156)"><rect x="-12" y="-6" width="24" height="12" fill="#D9C28A" stroke="#9A8452" strokeWidth="1.5" /><path d="M-12 0 H12" stroke="#C8323F" strokeWidth="1.5" /></g>,
  },
  // Hanba : démone de la sécheresse en robe verte, soleil brûlant
  魃: {
    body: '#3E7A4A', belly: '#8FBF8A', head: '#C9B08A', eye: '#C8323F',
    top: <path d="M64 70 Q60 40 80 48 Q84 30 100 40 Q116 30 120 48 Q140 40 136 70" fill="#2A2A2A" />,
    face: <path d="M88 118 Q100 112 112 118" stroke="#5A3A24" strokeWidth="3" fill="none" />,
    front: <g transform="translate(158 54)"><circle r="12" fill="#F2A93B" />{[0, 45, 90, 135, 180, 225, 270, 315].map((a) => <path key={a} d="M0 -16 V-22" stroke="#E8772E" strokeWidth="3" transform={`rotate(${a})`} />)}</g>,
  },
  // Chiyou : dieu de la guerre, front de bronze, cornes, huit bras
  蚩: {
    body: '#6A2A2A', belly: '#A86A4A', head: '#7A3A2A', eye: '#F2D94E',
    back: <g stroke="#6A2A2A" strokeWidth="10" strokeLinecap="round">{[-50, -30, 30, 50].map((a, i) => <path key={i} d="M100 120 L100 46" transform={`rotate(${a} 100 120)`} />)}</g>,
    top: <><rect x="70" y="56" width="60" height="12" rx="3" fill="#B8962A" /><path d="M74 58 Q60 30 70 18 M126 58 Q140 30 130 18" stroke="#E2D9C4" strokeWidth="7" fill="none" strokeLinecap="round" /></>,
    face: <path d="M84 116 L92 124 L100 116 L108 124 L116 116" stroke="#F6EBD3" strokeWidth="3" fill="none" strokeLinejoin="round" />,
    front: <g transform="translate(154 150)"><path d="M0 -36 V20" stroke="#5A3A24" strokeWidth="4" /><path d="M0 -36 L-10 -22 H10Z" fill="#B9AE98" /></g>,
  },
  // ───── Gardiens chinois (HSK 3 — les Cent Écoles au royaume de Qi) ─────
  // Taowu : bête têtue à visage d'homme, longs poils gris, défenses de sanglier, queue immense
  梼: {
    body: '#6E6A62', belly: '#A39C8E', head: '#C9A27A', eye: '#2A2A2A',
    back: <path d="M40 160 Q0 150 10 110 Q20 140 46 140" fill="#5A564E" />,
    top: <path d="M62 74 Q56 40 80 46 Q86 28 100 38 Q114 28 120 46 Q144 40 138 74" fill="#8A847A" />,
    face: <><path d="M88 116 Q100 122 112 116" stroke="#4A2A1A" strokeWidth="3" fill="none" /><path d="M86 118 Q80 104 84 96 M114 118 Q120 104 116 96" stroke="#F6EBD3" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
  },
  // Jingwei : petit oiseau à tête tachetée, bec blanc, pattes rouges, caillou dans le bec
  精: {
    body: '#3A3A44', belly: '#D9D4C8', head: '#4A4A56', eye: '#F6EBD3',
    back: <path d="M48 120 Q10 100 20 70 Q36 96 58 104 M152 120 Q190 100 180 70 Q164 96 142 104" fill="#2A2A34" />,
    under: <g fill="#E2D9C4">{[[78, 70], [96, 62], [116, 68], [88, 80], [110, 82]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="3.4" />)}</g>,
    face: <><path d="M92 114 L100 132 L108 114Z" fill="#F6F3EC" stroke="#B9AE98" strokeWidth="1" /><circle cx="100" cy="134" r="5" fill="#8A847A" /></>,
    front: <path d="M80 184 v10 M120 184 v10" stroke="#C8323F" strokeWidth="4" strokeLinecap="round" />,
  },
  // Zheng : léopard rouge à cinq queues et à une corne
  狰: {
    body: '#C8423A', belly: '#F2C8A0', head: '#D9524A', eye: '#F2D94E',
    back: <g stroke="#A8322A" strokeWidth="6" fill="none" strokeLinecap="round">{[-40, -20, 0, 20, 40].map((a) => <path key={a} d="M150 160 Q178 140 186 112" transform={`rotate(${a} 150 160)`} />)}</g>,
    top: <><path d="M100 46 L94 14 L106 14Z" fill="#E2D9C4" stroke="#9A8452" strokeWidth="1.5" />{ear(64, false, '#D9524A', '#3A1A1A')}{ear(136, true, '#D9524A', '#3A1A1A')}</>,
    under: <g fill="#7A1A14">{[[70, 140], [90, 150], [116, 146], [134, 136], [80, 70], [122, 72]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="4" />)}</g>,
    face: <path d="M88 118 Q100 126 112 118 M94 118 v5 M106 118 v5" stroke="#3A1A1A" strokeWidth="2.4" fill="none" strokeLinecap="round" />,
  },
  // Kuafu : géant qui poursuit le soleil, serpents jaunes aux oreilles, bâton
  夸: {
    body: '#8A5A3A', belly: '#D9B08A', head: '#C9925A', eye: '#2A1A10',
    top: <><path d="M58 70 Q40 56 52 40 Q60 56 66 60 M142 70 Q160 56 148 40 Q140 56 134 60" stroke="#E2B84A" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M66 64 Q100 36 134 64" fill="#3A2A1A" /></>,
    face: <path d="M86 116 Q100 128 114 116" stroke="#5A1A10" strokeWidth="3" fill="none" />,
    front: <g transform="translate(158 150)"><path d="M0 -46 V30" stroke="#5A3A24" strokeWidth="4" /><circle cy="-52" r="9" fill="#F2A93B" /></g>,
  },
  // Xiezhi : licorne noire des juges, une corne, crinière
  獬: {
    body: '#2A2A30', belly: '#5A5A64', head: '#34343C', eye: '#F2D94E',
    top: <><path d="M100 48 Q96 20 104 6 Q106 26 108 48Z" fill="#E2B84A" stroke="#9A8452" strokeWidth="1.5" /><path d="M62 72 Q56 50 72 50 Q76 38 88 46" fill="#1A1A20" /></>,
    under: <path d="M66 140 q8 -8 16 0 M118 140 q8 -8 16 0" stroke="#E2B84A" strokeWidth="2.4" fill="none" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#E2B84A" strokeWidth="2.4" fill="none" />,
  },
  // Hou : bête au poil de flamme qui dévore les dragons
  犼: {
    body: '#D9632E', belly: '#F2B84A', head: '#E2733A', eye: '#2A1A10',
    back: <path d="M44 120 Q20 96 32 70 Q40 96 56 104 Q36 84 46 60 Q56 88 66 96" fill="#C8323F" />,
    top: <><path d="M62 70 Q66 40 80 50 Q88 26 100 42 Q112 26 120 50 Q134 40 138 70" fill="#C8323F" />{ear(70, false, '#E2733A', '#7A2A14')}{ear(130, true, '#E2733A', '#7A2A14')}</>,
    face: <path d="M84 116 L92 124 L100 116 L108 124 L116 116" stroke="#3A1A10" strokeWidth="3" fill="none" strokeLinejoin="round" />,
  },
  // Yinglong : dragon ailé des pluies, ailes, cornes, nuages
  应: {
    body: '#2F7A6E', belly: '#E2D9A4', head: '#3A8A7C', eye: '#F2D94E',
    back: <path d="M50 116 Q6 78 24 40 Q40 76 60 90 Q36 66 48 34 Q60 70 70 82 M150 116 Q194 78 176 40 Q160 76 140 90 Q164 66 152 34 Q140 70 130 82" fill="#5FA89A" stroke="#1F5A50" strokeWidth="2" />,
    top: <path d="M80 52 Q70 30 80 18 Q82 34 88 46 M120 52 Q130 30 120 18 Q118 34 112 46" stroke="#E2B84A" strokeWidth="5" fill="none" strokeLinecap="round" />,
    face: <><path d="M88 118 Q100 126 112 118" stroke="#1F4A40" strokeWidth="3" fill="none" /><path d="M80 114 Q64 112 58 120 M120 114 Q136 112 142 120" stroke="#1F4A40" strokeWidth="2" fill="none" /></>,
  },
  // Gonggong : dieu des eaux furieux, cheveux rouges, corps de serpent, vagues
  共: {
    body: '#2E5A92', belly: '#9CC4E4', head: '#4A7AA8', eye: '#F2D94E',
    top: <path d="M60 72 Q52 36 72 42 Q76 20 92 34 Q100 14 108 34 Q124 20 128 42 Q148 36 140 72" fill="#C8323F" />,
    face: <path d="M86 120 Q100 112 114 120" stroke="#1A2A40" strokeWidth="3" fill="none" />,
    front: <path d="M20 190 q12 -10 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" stroke="#9CC4E4" strokeWidth="4" fill="none" />,
  },
  // ───── Gardiens chinois (HSK 4 — l'empire de Qin) ─────
  // Fei : bœuf blanc pestilentiel, queue de serpent
  蜚: {
    body: '#E8E4DA', belly: '#FFFFFF', head: '#F2EEE4', eye: '#2A2A2A',
    back: <path d="M150 160 Q190 150 182 120 Q176 104 188 96" stroke="#6E8A4A" strokeWidth="7" fill="none" strokeLinecap="round" />,
    top: <path d="M70 58 Q54 40 60 26 Q70 42 82 50 M130 58 Q146 40 140 26 Q130 42 118 50" fill="#C9B08A" stroke="#9A8452" strokeWidth="2" />,
    under: <ellipse cx="100" cy="86" rx="16" ry="14" fill="#F6EBD3" stroke="#B9AE98" strokeWidth="2" />,
    face: <ellipse cx="100" cy="122" rx="14" ry="8" fill="#E2B0A0" />,
  },
  // Zhuyan : singe à tête blanche et aux pieds rouges
  朱: {
    body: '#8A6A4A', belly: '#C9A27A', head: '#F2EEE4', eye: '#2A1A10',
    back: <path d="M150 150 Q190 120 170 80" stroke="#8A6A4A" strokeWidth="8" fill="none" strokeLinecap="round" />,
    top: <><circle cx="56" cy="92" r="12" fill="#F2EEE4" /><circle cx="144" cy="92" r="12" fill="#F2EEE4" /></>,
    face: <path d="M88 118 Q100 112 112 118" stroke="#5A1A10" strokeWidth="3" fill="none" />,
    front: <g fill="#C8323F">{[84, 116].map((x) => <ellipse key={x} cx={x} cy="190" rx="12" ry="6" />)}</g>,
  },
  // Xiqu : bête cornue à corps de bœuf, cuir épais
  犀: {
    body: '#5A6A7A', belly: '#8A9AAA', head: '#6A7A8A', eye: '#F2D94E',
    top: <path d="M100 50 L92 22 Q100 14 108 22Z M80 56 L74 40 L88 50Z" fill="#E2D9C4" stroke="#9A8452" strokeWidth="1.5" />,
    under: <path d="M62 136 q10 -4 18 0 M120 136 q10 -4 18 0 M66 156 q14 -4 26 0" stroke="#3A4A5A" strokeWidth="3" fill="none" />,
    face: <path d="M86 120 Q100 128 114 120" stroke="#2A3A4A" strokeWidth="3" fill="none" />,
  },
  // Feiyi : serpent à six pattes et quatre ailes, soleil de sécheresse
  肥: {
    body: '#B8962A', belly: '#F2D58A', head: '#C9A23A', eye: '#C8323F',
    back: <path d="M52 108 Q12 88 22 58 Q38 84 60 96 M52 126 Q14 120 18 96 M148 108 Q188 88 178 58 Q162 84 140 96 M148 126 Q186 120 182 96" stroke="#8A6A1A" strokeWidth="3" fill="#E2C46A" />,
    face: <path d="M96 120 l4 10 l4 -10" stroke="#C8323F" strokeWidth="2.5" fill="none" />,
    front: <g fill="#8A6A1A">{[60, 80, 120, 140].map((x) => <rect key={x} x={x - 4} y="180" width="8" height="12" rx="3" />)}</g>,
  },
  // Xuangui : tortue noire à tête d'oiseau et à queue de serpent
  旋: {
    body: '#2E3A30', belly: '#6E7A5A', head: '#3E4A40', eye: '#F2D94E',
    back: <ellipse cx="100" cy="150" rx="70" ry="42" fill="#4E5A3A" stroke="#2A3220" strokeWidth="3" />,
    under: <path d="M60 146 L80 132 L100 146 L120 132 L140 146" stroke="#2A3220" strokeWidth="2.5" fill="none" />,
    face: <path d="M92 116 L100 132 L108 116Z" fill="#E2B84A" stroke="#9A8452" strokeWidth="1" />,
  },
  // Zouyu : grand tigre blanc à rayures sombres, queue immense
  驺: {
    body: '#F2EEE4', belly: '#FFFFFF', head: '#F6F3EC', eye: '#2F7A6E',
    back: <path d="M150 170 Q200 160 196 110 Q194 70 170 60" stroke="#F2EEE4" strokeWidth="9" fill="none" strokeLinecap="round" />,
    top: <>{ear(66, false, '#F6F3EC', '#2A2A2A')}{ear(134, true, '#F6F3EC', '#2A2A2A')}</>,
    under: <path d="M76 66 l6 12 M100 60 v14 M124 66 l-6 12 M62 140 l12 -4 M138 140 l-12 -4 M70 160 l12 -2 M130 160 l-12 -2" stroke="#2A2A2A" strokeWidth="4" strokeLinecap="round" />,
    face: <path d="M88 118 Q100 126 112 118 M94 118 v6 M106 118 v6" stroke="#2A2A2A" strokeWidth="2.4" fill="none" strokeLinecap="round" />,
  },
  // Huashe : serpent ailé à visage humain, appelle les eaux
  化: {
    body: '#4E7A9A', belly: '#BFD8E8', head: '#D9B08A', eye: '#2A1A10',
    back: <path d="M50 116 Q8 84 22 50 Q40 80 62 94 M150 116 Q192 84 178 50 Q160 80 138 94" fill="#9CC4E4" stroke="#2E5A7A" strokeWidth="2" />,
    top: <path d="M64 74 Q60 46 82 50 Q90 34 100 44 Q110 34 118 50 Q140 46 136 74" fill="#2A2A2A" />,
    face: <path d="M90 120 Q100 116 110 120" stroke="#5A3A24" strokeWidth="2.5" fill="none" />,
    front: <path d="M20 190 q12 -10 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" stroke="#9CC4E4" strokeWidth="4" fill="none" />,
  },
  // Bibi : renard ailé couleur de sable
  獙: {
    body: '#D9A25A', belly: '#F6E3C8', head: '#E2B06A', eye: '#2A1A10',
    back: <path d="M48 116 Q8 92 18 56 Q36 86 60 98 M152 116 Q192 92 182 56 Q164 86 140 98" fill="#F2D58A" stroke="#9A7A3A" strokeWidth="2" />,
    top: <>{ear(66, false, '#E2B06A', '#7A4A1A')}{ear(134, true, '#E2B06A', '#7A4A1A')}</>,
    under: <path d="M150 170 Q190 160 186 128" stroke="#E2B06A" strokeWidth="12" fill="none" strokeLinecap="round" />,
    face: <path d="M92 118 Q100 124 108 118" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
  },
  // ───── Gardiens chinois (HSK 5 — les mers de l'Est) ─────
  // Yuqiang : dieu des vents marins, corps d'oiseau, serpents verts aux oreilles
  禺: {
    body: '#2A2A3A', belly: '#6A6A8A', head: '#C9A27A', eye: '#2A1A10',
    back: <path d="M50 116 Q8 84 22 46 Q40 80 62 94 M150 116 Q192 84 178 46 Q160 80 138 94" fill="#3A3A4E" stroke="#1A1A28" strokeWidth="2" />,
    top: <path d="M58 92 Q40 80 48 62 Q56 74 66 78 M142 92 Q160 80 152 62 Q144 74 134 78" stroke="#3E8A4A" strokeWidth="5" fill="none" strokeLinecap="round" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
    front: <path d="M30 60 q14 -8 28 0 M142 50 q14 -8 28 0" stroke="#9CC4E4" strokeWidth="3" fill="none" strokeLinecap="round" />,
  },
  // Shen : palourde géante qui souffle des mirages
  蜃: {
    body: '#C9B8D8', belly: '#F2E8F6', head: '#D8C8E4', eye: '#3A2A4A',
    back: <path d="M24 150 Q100 70 176 150 Q100 190 24 150Z" fill="#B8A2C9" stroke="#7A5A8A" strokeWidth="3" />,
    under: <path d="M40 150 Q100 100 160 150" stroke="#7A5A8A" strokeWidth="2" fill="none" />,
    face: <path d="M92 118 Q100 124 108 118" stroke="#3A2A4A" strokeWidth="2.5" fill="none" />,
    front: <g fill="#F2E8F6" opacity="0.8"><rect x="146" y="28" width="10" height="20" /><path d="M140 30 L151 18 L162 30Z" /><rect x="164" y="36" width="8" height="12" /></g>,
  },
  // Jiaoren : gens de la mer à queue de poisson, perles
  鲛: {
    body: '#3E8A8A', belly: '#BFE4E0', head: '#E8C8A8', eye: '#2A1A10',
    back: <path d="M150 170 Q190 160 186 130 L196 120 L176 128 Q172 150 150 156" fill="#2F7A6E" />,
    top: <path d="M62 80 Q58 44 84 48 Q94 30 106 40 Q126 34 132 56 Q146 66 138 92" fill="#2A4A5A" />,
    face: <path d="M92 118 Q100 124 108 118" stroke="#8A3A2A" strokeWidth="2.5" fill="none" />,
    front: <g fill="#F6F3EC" stroke="#C9C4BA" strokeWidth="1">{[[64, 186], [76, 192], [124, 190]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="4" />)}</g>,
  },
  // Ao : tortue colossale portant des îles sur son dos
  鳌: {
    body: '#4E6A4A', belly: '#9AB08A', head: '#5E7A5A', eye: '#F2D94E',
    back: <><ellipse cx="100" cy="150" rx="76" ry="44" fill="#6E5A3A" stroke="#3A2A1A" strokeWidth="3" /><path d="M56 112 L68 92 L80 112Z M118 108 L132 84 L146 108Z" fill="#5E8C3A" /></>,
    under: <path d="M56 150 L76 136 L100 150 L124 136 L144 150" stroke="#3A2A1A" strokeWidth="2.5" fill="none" />,
    face: <path d="M88 118 Q100 126 112 118" stroke="#1F3A1A" strokeWidth="3" fill="none" />,
  },
  // Jiaolong : dragon sans cornes des crues, écailles, éclairs
  蛟: {
    body: '#2E5A7A', belly: '#9CC4E4', head: '#3E6A8A', eye: '#F2D94E',
    back: <path d="M150 160 Q194 140 184 100 Q176 72 196 56" stroke="#2E5A7A" strokeWidth="12" fill="none" strokeLinecap="round" />,
    under: <g fill="none" stroke="#1E4A6A" strokeWidth="2">{[0, 1].map((r) => [0, 1, 2, 3].map((c) => <path key={`${r}${c}`} d={`M${66 + c * 18 + (r % 2) * 9} ${140 + r * 12} q9 8 18 0`} />))}</g>,
    face: <><path d="M86 118 Q100 126 114 118" stroke="#1A2A40" strokeWidth="3" fill="none" /><path d="M80 112 Q64 108 56 116 M120 112 Q136 108 144 116" stroke="#1A2A40" strokeWidth="2" fill="none" /></>,
    front: <path d="M30 40 L40 58 L34 58 L44 78" stroke="#F2D94E" strokeWidth="3" fill="none" strokeLinejoin="round" />,
  },
  // Heluo : poisson à une tête et dix corps
  何: {
    body: '#6A8AAA', belly: '#C8D8E8', head: '#7A9ABA', eye: '#2A1A10',
    back: <g fill="#5A7A9A" stroke="#3A5A7A" strokeWidth="2">{[-50, -30, -10, 10, 30, 50].map((a) => <path key={a} d="M100 150 L100 92 L92 80 L108 80 L100 92Z" transform={`rotate(${a + 180} 100 150)`} />)}</g>,
    face: <path d="M90 120 Q100 116 110 120" stroke="#1A2A40" strokeWidth="2.5" fill="none" />,
  },
  // Chiru : poisson rouge à visage humain
  鱬: {
    body: '#D9483B', belly: '#F2B8A0', head: '#E8C8A8', eye: '#2A1A10',
    back: <path d="M150 160 Q186 150 190 120 L200 140 L190 160 L200 180 L186 170 Q170 172 150 166" fill="#C8323F" />,
    top: <path d="M64 80 Q60 50 84 54 Q100 40 116 54 Q140 50 136 80" fill="#3A2A1A" />,
    under: <path d="M62 140 q8 -6 16 0 M122 140 q8 -6 16 0" stroke="#8E1B26" strokeWidth="2.5" fill="none" />,
    face: <path d="M88 118 Q100 112 112 118" stroke="#5A1A10" strokeWidth="2.5" fill="none" />,
  },
  // Ranyi : poisson à tête de serpent et à six pieds
  冉: {
    body: '#4A3A5A', belly: '#9A8AAA', head: '#5A4A6A', eye: '#F2D94E',
    back: <path d="M150 160 Q186 150 190 120 L200 140 L190 160 L200 180 L186 170 Q170 172 150 166" fill="#3A2A4A" />,
    top: <path d="M78 52 Q100 36 122 52" stroke="#2A1A3A" strokeWidth="6" fill="none" strokeLinecap="round" />,
    face: <path d="M96 120 l4 10 l4 -10" stroke="#C8323F" strokeWidth="2.5" fill="none" />,
    front: <g fill="#3A2A4A">{[56, 74, 92, 108, 126, 144].map((x) => <rect key={x} x={x - 3} y="182" width="6" height="12" rx="2" />)}</g>,
  },
  // ───── Gardiens chinois (HSK 6 — la route de la soie) ─────
  // Paoxiao : corps de mouton, visage d'homme, yeux sous les aisselles, glouton
  狍: {
    body: '#E8E0CC', belly: '#FFFFFF', head: '#E8C8A8', eye: '#2A1A10',
    back: <g fill="#F6F0E0" stroke="#C9BFA6" strokeWidth="2">{[[40, 120], [58, 100], [142, 100], [160, 120], [100, 92]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="20" />)}</g>,
    top: <path d="M64 70 Q44 60 50 40 Q60 54 74 58 M136 70 Q156 60 150 40 Q140 54 126 58" stroke="#8A7A5A" strokeWidth="7" fill="none" strokeLinecap="round" />,
    face: <path d="M84 114 Q100 132 116 114 Z" fill="#8E1B26" />,
    front: <g fill="#F2D94E" stroke="#2A1A10" strokeWidth="1.5"><circle cx="40" cy="150" r="5" /><circle cx="160" cy="150" r="5" /></g>,
  },
  // Aoyin : bœuf blanc à quatre cornes, poil tombant comme un manteau de paille
  獓: {
    body: '#F2EEE6', belly: '#FFFFFF', head: '#F6F3EC', eye: '#2A1A10',
    back: <path d="M40 120 L30 186 M56 116 L50 190 M144 116 L150 190 M160 120 L170 186" stroke="#C9B88A" strokeWidth="6" strokeLinecap="round" />,
    top: <path d="M66 64 Q44 44 48 24 M80 54 Q70 34 78 18 M120 54 Q130 34 122 18 M134 64 Q156 44 152 24" stroke="#8A7A5A" strokeWidth="7" fill="none" strokeLinecap="round" />,
    face: <path d="M88 118 Q100 126 112 118" stroke="#4A2A1A" strokeWidth="3" fill="none" />,
  },
  // Bo : cheval blanc à queue noire, une corne, griffes de tigre
  驳: {
    body: '#F6F3EC', belly: '#FFFFFF', head: '#F2EEE6', eye: '#2A1A10',
    back: <path d="M150 160 Q190 150 192 110 Q196 140 180 170" fill="#1F2433" />,
    top: <><path d="M100 46 L94 8 L108 44Z" fill="#C9A24A" stroke="#8A6A2A" strokeWidth="2" /><path d="M70 60 Q80 40 100 46 Q120 40 130 60" stroke="#1F2433" strokeWidth="8" fill="none" /></>,
    face: <path d="M90 118 Q100 124 110 118" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
    front: <g stroke="#1F2433" strokeWidth="2.5" fill="none">{[56, 140].map((x) => <path key={x} d={`M${x} 186 l-5 8 M${x + 6} 186 l0 9 M${x + 12} 186 l5 8`} />)}</g>,
  },
  // Toulou : mouton à quatre cornes tapi sous les dunes
  蝼: {
    body: '#D9B07A', belly: '#F2DEB8', head: '#E2BC88', eye: '#2A1A10',
    top: <path d="M66 64 Q50 40 62 30 Q66 46 78 50 M82 56 Q78 36 88 28 M118 56 Q122 36 112 28 M134 64 Q150 40 138 30 Q134 46 122 50" stroke="#6E5A3A" strokeWidth="6" fill="none" strokeLinecap="round" />,
    face: <path d="M88 116 Q100 112 112 116" stroke="#5A3A24" strokeWidth="2.5" fill="none" />,
    front: <path d="M10 196 Q50 170 100 192 Q150 172 190 196Z" fill="#E8C88A" />,
  },
  // Jiao : chien tacheté comme un léopard, cornes de bœuf
  狡: {
    body: '#E2A24A', belly: '#F6E0B8', head: '#E8AE5A', eye: '#2A1A10',
    back: <path d="M150 160 Q188 150 186 118" stroke="#E2A24A" strokeWidth="10" fill="none" strokeLinecap="round" />,
    top: <><path d="M62 64 Q42 52 44 34 Q56 48 72 52 M138 64 Q158 52 156 34 Q144 48 128 52" stroke="#6E5A3A" strokeWidth="7" fill="none" strokeLinecap="round" />{ear(70, false, '#E8AE5A', '#7A4A1A')}{ear(130, true, '#E8AE5A', '#7A4A1A')}</>,
    under: <g fill="#5A3A1A">{[[60, 150], [80, 168], [120, 166], [140, 150], [100, 156]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="4.5" />)}</g>,
    face: <path d="M92 118 Q100 124 108 118" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
  },
  // Jufu : singe aux bras tigrés qui lance des pierres
  举: {
    body: '#8A6A4A', belly: '#D8C0A0', head: '#C9A27A', eye: '#2A1A10',
    back: <path d="M150 160 Q194 150 186 106 Q180 86 194 76" stroke="#8A6A4A" strokeWidth="8" fill="none" strokeLinecap="round" />,
    top: <>{ear(66, false, '#8A6A4A', '#D8C0A0')}{ear(134, true, '#8A6A4A', '#D8C0A0')}</>,
    under: <path d="M30 150 l10 -6 M34 160 l10 -6 M156 144 l10 6 M152 154 l10 6" stroke="#2A1A10" strokeWidth="3" />,
    face: <path d="M88 120 Q100 112 112 120" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
    front: <ellipse cx="172" cy="40" rx="12" ry="10" fill="#8A8A8A" stroke="#4A4A4A" strokeWidth="2" />,
  },
  // Luwu : corps de tigre, neuf queues, visage d'homme, gardien de Kunlun
  陆: {
    body: '#E8A23A', belly: '#F6E0B8', head: '#E8C8A8', eye: '#2A1A10',
    back: <g stroke="#E8A23A" strokeWidth="7" fill="none" strokeLinecap="round">{[-56, -42, -28, -14, 0, 14, 28, 42, 56].map((a) => <path key={a} d="M100 150 Q104 110 100 76" transform={`rotate(${a} 100 150)`} />)}</g>,
    top: <path d="M64 80 Q60 48 84 52 Q100 38 116 52 Q140 48 136 80" fill="#3A2A1A" />,
    under: <path d="M52 140 l14 4 M50 156 l14 2 M148 140 l-14 4 M150 156 l-14 2" stroke="#2A1A10" strokeWidth="3.5" strokeLinecap="round" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#5A3A24" strokeWidth="2.5" fill="none" />,
  },
  // Eshou : lièvre à visage d'homme, menteur
  讹: {
    body: '#C9C0B0', belly: '#F2EEE6', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M78 56 Q66 6 82 4 Q92 20 90 52 M122 56 Q134 6 118 4 Q108 20 110 52" fill="#C9C0B0" stroke="#8A8070" strokeWidth="2" />,
    face: <path d="M88 116 Q96 124 104 116 Q110 112 114 118" stroke="#4A2A1A" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(156 140)"><rect x="-14" y="-18" width="28" height="36" rx="3" fill="#F6EBD3" stroke="#8A6A3A" strokeWidth="2" /><path d="M-8 -8 H8 M-8 0 H8 M-8 8 H4" stroke="#8A6A3A" strokeWidth="2" /></g>,
  },
  // ───── Gardiens espagnols (DELE A1 — les chemins de la Manche) ─────
  // Duende : petit lutin des maisons, bonnet rouge pointu, clé dérobée
  Á: {
    body: '#6E8A4A', belly: '#C8D8A8', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M58 72 Q70 20 120 10 Q108 40 142 72Z" fill="#C8323F" stroke="#8E1B26" strokeWidth="2" />,
    face: <path d="M90 116 Q100 124 110 116" stroke="#5A3A24" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(160 150) rotate(30)" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5"><circle cx="0" cy="-12" r="7" fill="none" strokeWidth="4" stroke="#E2B84A" /><rect x="-2" y="-5" width="4" height="22" /><rect x="2" y="10" width="7" height="3" /></g>,
  },
  // Trasgu : lutin asturien noiraud, petites cornes, bonnet rouge, une main percée
  É: {
    body: '#4A3A3A', belly: '#8A7A6A', head: '#6A5048', eye: '#F2D94E',
    top: <><path d="M74 58 Q66 40 76 32 M126 58 Q134 40 124 32" stroke="#E8DCC0" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M66 60 Q100 24 134 60Z" fill="#C8323F" /></>,
    face: <path d="M90 118 Q100 112 110 118" stroke="#F6E7C8" strokeWidth="2.5" fill="none" />,
    front: <circle cx="146" cy="150" r="4" fill="#1F2433" />,
  },
  // Nuberu : vieux maître des nuages en peaux de chèvre, grand chapeau, grêle
  Í: {
    body: '#8A7A5A', belly: '#C9B88A', head: '#D8C0A0', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="52" rx="58" ry="10" fill="#3A3A4A" /><path d="M72 52 Q74 26 100 24 Q126 26 128 52Z" fill="#3A3A4A" /></>,
    under: <path d="M70 108 Q100 150 130 108" fill="#E8E8E8" />,
    front: <g fill="#B8C4D8"><ellipse cx="40" cy="36" rx="22" ry="12" /><ellipse cx="58" cy="30" rx="16" ry="11" /><circle cx="36" cy="56" r="3" fill="#FFFFFF" /><circle cx="48" cy="62" r="3" fill="#FFFFFF" /><circle cx="60" cy="54" r="3" fill="#FFFFFF" /></g>,
  },
  // Ojáncanu : géant cantabre à un seul œil et barbe rousse
  Ó: {
    body: '#A86A4A', belly: '#E2B48A', head: '#D9A07A', eye: '#2A1A10',
    top: <path d="M62 78 Q58 46 82 48 Q100 34 118 48 Q142 46 138 78" fill="#C8562E" />,
    under: <path d="M62 104 Q100 168 138 104 Q120 124 100 124 Q80 124 62 104Z" fill="#C8562E" />,
    face: <><rect x="66" y="72" width="68" height="26" rx="12" fill="#D9A07A" /><circle cx="100" cy="84" r="13" fill="#FFFFFF" stroke="#5A3A24" strokeWidth="2" /><circle cx="100" cy="85" r="6" fill="#2A1A10" /></>,
  },
  // Busgosu : gardien des bois mi-homme mi-bouc, cornes, feuillage
  Ü: {
    body: '#6E5A3A', belly: '#B8A07A', head: '#C9A27A', eye: '#2A1A10',
    top: <path d="M70 60 Q50 40 58 18 Q66 36 80 46 M130 60 Q150 40 142 18 Q134 36 120 46" stroke="#E8DCC0" strokeWidth="7" fill="none" strokeLinecap="round" />,
    under: <path d="M90 112 Q100 140 110 112" fill="#8A7A5A" />,
    front: <g fill="#3E7A3A">{[[30, 120], [40, 104], [170, 116], [160, 100]].map(([x, y]) => <ellipse key={`${x}${y}`} cx={x} cy={y} rx="9" ry="5" transform={`rotate(-30 ${x} ${y})`} />)}</g>,
  },
  // Cuélebre : serpent ailé des Asturies couché sur son trésor
  Ú: {
    body: '#3E7A4A', belly: '#BFE0A0', head: '#4E8A5A', eye: '#F2D94E',
    back: <path d="M50 116 Q6 86 18 46 Q38 80 62 94 M150 116 Q194 86 182 46 Q162 80 138 94" fill="#2E6A3A" stroke="#1E4A2A" strokeWidth="2" />,
    under: <g fill="none" stroke="#2E6A3A" strokeWidth="2">{[0, 1, 2].map((c) => <path key={c} d={`M${70 + c * 20} 150 q10 8 20 0`} />)}</g>,
    face: <path d="M88 116 Q100 124 112 116" stroke="#1E3A20" strokeWidth="3" fill="none" />,
    front: <g fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1">{[[52, 190], [64, 194], [140, 192], [152, 188]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="5" />)}</g>,
  },
  // Basajaun : géant velu des forêts basques, longue chevelure, bâton de berger
  '¿': {
    body: '#6A4A2A', belly: '#9A7A5A', head: '#C9A27A', eye: '#2A1A10',
    back: <path d="M44 70 Q30 130 52 170 L148 170 Q170 130 156 70 Q100 30 44 70Z" fill="#5A3A1A" />,
    top: <path d="M58 86 Q56 40 100 36 Q144 40 142 86 Q130 60 100 58 Q70 60 58 86Z" fill="#5A3A1A" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#3A2A1A" strokeWidth="2.5" fill="none" />,
    front: <path d="M168 196 L176 70 Q178 58 168 56" stroke="#8A6A3A" strokeWidth="5" fill="none" strokeLinecap="round" />,
  },
  // Coco : croque-mitaine des berceuses, ombre drapée aux yeux luisants
  '¡': {
    body: '#2A2A3A', belly: '#3A3A4E', head: '#2E2E40', eye: '#F2D94E',
    back: <path d="M30 190 Q40 120 60 80 Q100 20 140 80 Q160 120 170 190 Q150 176 135 190 Q118 176 100 190 Q82 176 65 190 Q50 176 30 190Z" fill="#1F1F2E" />,
    face: <path d="M86 118 L92 124 L100 118 L108 124 L114 118" stroke="#F2D94E" strokeWidth="2" fill="none" strokeLinejoin="round" />,
  },
  // ───── Gardiens allemands (Goethe A1 — la Route des contes des frères Grimm) ─────
  // Rumpelstilzchen : petit bonhomme à longue barbe, bonnet pointu, fil d'or
  Ä: {
    body: '#7A5A3A', belly: '#C9B08A', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M56 70 Q76 14 132 6 Q116 38 144 70Z" fill="#6E3A8A" stroke="#4A2460" strokeWidth="2" />,
    under: <path d="M70 108 Q100 176 130 108 Q116 122 100 122 Q84 122 70 108Z" fill="#E8E0D0" />,
    face: <path d="M94 104 Q100 112 106 104" stroke="#8A5A3A" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(158 150)"><circle r="12" fill="none" stroke="#E2B84A" strokeWidth="5" /><path d="M-12 0 H12 M0 -12 V12" stroke="#E2B84A" strokeWidth="2" /><path d="M12 0 Q26 -20 18 -40" stroke="#E2B84A" strokeWidth="2" fill="none" /></g>,
  },
  // Les sept Nains : bonnet rouge tombant, barbe blanche, pioche et lanterne
  Ö: {
    body: '#3A6AA8', belly: '#9CC0E4', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M56 72 Q70 22 118 26 Q150 30 158 62 Q138 44 142 72Z" fill="#C8323F" stroke="#8E1B26" strokeWidth="2" />,
    under: <path d="M66 104 Q100 164 134 104 Q118 120 100 120 Q82 120 66 104Z" fill="#FFFFFF" />,
    front: <g><path d="M30 196 L52 110" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M36 106 Q54 96 70 112" stroke="#8A93A6" strokeWidth="6" fill="none" strokeLinecap="round" /><text x="160" y="168" fontSize="26" fontWeight="900" fill="#E2B84A" textAnchor="middle">7</text></g>,
  },
  // Le Loup du Chaperon rouge : pelage gris, grandes oreilles, bonnet de nuit de la grand-mère
  ß: {
    body: '#6A6E78', belly: '#C9CCD4', head: '#7A7E88', eye: '#F2D94E',
    top: <>{ear(58, false, '#6A6E78', '#E8B8B0')}{ear(142, true, '#6A6E78', '#E8B8B0')}<path d="M62 62 Q100 22 138 62 Q120 50 100 50 Q80 50 62 62Z" fill="#FFFFFF" stroke="#E8B8D0" strokeWidth="3" /></>,
    under: <ellipse cx="100" cy="112" rx="22" ry="16" fill="#C9CCD4" />,
    face: <><ellipse cx="100" cy="102" rx="7" ry="5" fill="#1F2433" /><path d="M86 116 L91 124 L96 116 L100 124 L104 116 L109 124 L114 116" fill="#FFFFFF" stroke="#1F2433" strokeWidth="1.5" strokeLinejoin="round" /></>,
  },
  // ───── Arabe, CIMA A1 : les personnages échappés des Mille et Une Nuits ─────
  // Le Perroquet du marchand : bec crochu, huppe et ailes colorées
  ب: {
    body: '#2E9A5E', belly: '#F2D25A', head: '#D8432E', eye: '#1F2433',
    back: <path d="M112 170 Q150 196 168 190 Q150 176 140 150Z" fill="#2B6FB0" />,
    top: <path d="M88 48 Q78 20 92 14 Q92 32 100 42 Q100 14 114 10 Q108 32 112 46Z" fill="#F2D25A" />,
    under: <><ellipse cx="80" cy="86" rx="17" ry="18" fill="#FFFFFF" /><ellipse cx="120" cy="86" rx="17" ry="18" fill="#FFFFFF" /></>,
    face: <path d="M88 98 Q100 88 112 98 Q112 112 98 124 Q100 112 92 108 Q87 104 88 98Z" fill="#3A3F52" />,
    front: <><path d="M46 118 Q30 150 52 172 Q66 150 62 122Z" fill="#2B6FB0" /><path d="M154 118 Q170 150 148 172 Q134 150 138 122Z" fill="#2B6FB0" /></>,
  },
  // Le Cheval d'ébène : robe noire marquetée d'or, crinière et cheville au cou
  ح: {
    body: '#2E2A3A', belly: '#4A4458', head: '#38334A', eye: '#F2C14E',
    top: <><path d="M62 58 L58 22 L82 46Z M138 58 L142 22 L118 46Z" fill="#38334A" stroke="#E8B84A" strokeWidth="2.5" /><path d="M84 46 Q100 14 116 46 Q108 62 100 66 Q92 62 84 46Z" fill="#E8B84A" /></>,
    under: <ellipse cx="100" cy="114" rx="27" ry="18" fill="#4A4458" />,
    face: <><ellipse cx="90" cy="112" rx="3" ry="4.5" fill="#E8B84A" /><ellipse cx="110" cy="112" rx="3" ry="4.5" fill="#E8B84A" /><path d="M90 123 Q100 128 110 123" stroke="#E8B84A" strokeWidth="2.5" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M62 134 Q100 160 138 134" stroke="#E8B84A" strokeWidth="6" fill="none" /><circle cx="100" cy="150" r="8" fill="#B8402E" stroke="#E8B84A" strokeWidth="3" /><path d="M150 138 q14 -4 18 6" stroke="#E8B84A" strokeWidth="5" fill="none" strokeLinecap="round" /></>,
  },
  // Le Génie de la lampe : bleu, chignon, anneaux d'or, lampe à la main
  ج: {
    body: '#3F8FD0', belly: '#7CC4E8', head: '#4FA2E0', eye: '#1F2A5A',
    top: <><rect x="91" y="34" width="18" height="12" rx="4" fill="#E8B84A" /><path d="M100 36 Q80 20 98 6 Q122 14 104 36Z" fill="#1F2A5A" /></>,
    face: <><path d="M66 70 L88 74 M134 70 L112 74" stroke="#1F2A5A" strokeWidth="5" strokeLinecap="round" /><path d="M94 126 Q100 142 106 126Z" fill="#1F2A5A" /><circle cx="54" cy="104" r="6" fill="none" stroke="#E8B84A" strokeWidth="3.5" /><circle cx="146" cy="104" r="6" fill="none" stroke="#E8B84A" strokeWidth="3.5" /></>,
    front: <><path d="M54 166 Q100 186 146 166 L144 178 Q100 196 56 178Z" fill="#B8402E" /><rect x="42" y="148" width="20" height="8" rx="3" fill="#E8B84A" transform="rotate(20 52 152)" /><g transform="translate(156 152)"><path d="M-16 0 Q-12 10 0 10 Q12 10 22 -6 Q12 -4 10 -5 H-12 Q-18 -5 -16 0Z" fill="#E8B84A" /><path d="M-6 -5 Q0 -13 6 -5Z" fill="#C98F3A" /></g></>,
  },
  // Le Chef des quarante voleurs : turban noir, foulard sur le nez, sabre courbe
  ل: {
    body: '#6A3A2E', belly: '#C98F5A', head: '#D8A87A', eye: '#2A1A10',
    top: <><path d="M50 74 Q46 34 100 32 Q154 34 150 74 Q126 56 100 56 Q74 56 50 74Z" fill="#2A2350" /><path d="M56 60 Q100 34 146 58" stroke="#4A4078" strokeWidth="5" fill="none" /><circle cx="100" cy="48" r="7" fill="#D2526A" stroke="#E8B84A" strokeWidth="3" /></>,
    face: <><path d="M54 100 Q100 112 146 100 Q142 134 100 138 Q58 134 54 100Z" fill="#B8402E" /><path d="M66 72 L90 78 M134 72 L110 78" stroke="#2A1A10" strokeWidth="5" strokeLinecap="round" /></>,
    front: <g transform="translate(158 146)"><path d="M-4 0 Q20 -26 6 -62 Q4 -30 -10 -4Z" fill="#DDE3EA" stroke="#8A93A6" strokeWidth="1.5" /><path d="M-14 -4 L4 4" stroke="#E8B84A" strokeWidth="5" strokeLinecap="round" /><path d="M-6 2 L-10 16" stroke="#7A4A2A" strokeWidth="6" strokeLinecap="round" /></g>,
  },
  // Le Rukh : immense oiseau de nuit, ailes ouvertes et étoiles dans les plumes
  ر: {
    body: '#2F3E6B', belly: '#C9D2EA', head: '#F4F1E6', eye: '#B8641E',
    back: <><path d="M60 120 Q10 70 -6 100 Q4 104 2 118 Q16 118 16 134 Q30 132 34 150 Q50 150 62 160Z" fill="#24305A" /><path d="M140 120 Q190 70 206 100 Q196 104 198 118 Q184 118 184 134 Q170 132 166 150 Q150 150 138 160Z" fill="#24305A" /><circle cx="24" cy="112" r="2.4" fill="#FFE9A8" /><circle cx="42" cy="132" r="2" fill="#FFE9A8" /><circle cx="176" cy="112" r="2.4" fill="#FFE9A8" /><circle cx="160" cy="134" r="2" fill="#FFE9A8" /></>,
    top: <path d="M72 54 Q60 34 52 36 Q62 46 64 62Z M88 46 Q82 22 72 22 Q80 34 80 50Z M112 46 Q118 22 128 22 Q120 34 120 50Z" fill="#2F3E6B" />,
    face: <><path d="M66 72 L90 78 M134 72 L110 78" stroke="#2F3E6B" strokeWidth="5" strokeLinecap="round" /><path d="M86 100 Q100 90 114 100 L102 126 Q100 116 96 114Z" fill="#E8A23B" /></>,
  },
  // Le Portefaix de Bagdad : panier débordant sur la tête, gilet et ceinture
  ك: {
    body: '#E8D8B8', belly: '#F6EAD2', head: '#C98F5A', eye: '#2A1A10',
    top: <><circle cx="78" cy="26" r="11" fill="#B8402E" /><circle cx="100" cy="18" r="12" fill="#E8A23B" /><circle cx="121" cy="26" r="11" fill="#5E9A4A" /><path d="M56 30 H144 L134 58 H66Z" fill="#A8743A" /><path d="M58 38 H142 M62 48 H138 M78 30 L82 58 M100 30 V58 M122 30 L118 58" stroke="#7A4A2A" strokeWidth="2.5" /></>,
    face: <path d="M80 104 Q90 96 100 104 Q110 96 120 104 Q110 112 100 107 Q90 112 80 104Z" fill="#3A2418" />,
    front: <><path d="M58 122 Q54 158 66 176 Q80 156 78 122Z M142 122 Q146 158 134 176 Q120 156 122 122Z" fill="#2B7FA3" /><path d="M66 166 Q100 178 134 166 L133 176 Q100 188 67 176Z" fill="#B8402E" /></>,
  },
  // Le Barbier bavard : fez, moustaches en guidon, rasoir et bassin
  ق: {
    body: '#FFFFFF', belly: '#DDEFF5', head: '#E0B48A', eye: '#2A1A10',
    top: <><path d="M72 54 L78 18 H122 L128 54 Q100 44 72 54Z" fill="#B8402E" /><path d="M100 18 Q128 10 138 34" stroke="#2A2350" strokeWidth="3" fill="none" /><path d="M134 32 h8 l1 14 h-10Z" fill="#2A2350" /></>,
    face: <path d="M100 104 Q84 96 72 106 Q64 112 58 102 Q60 120 76 118 Q92 118 100 108 Q108 118 124 118 Q140 120 142 102 Q136 112 128 106 Q116 96 100 104Z" fill="#3A2418" />,
    front: <><path d="M70 128 Q100 142 130 128 L134 182 H66Z" fill="#2B7FA3" opacity={0.85} /><g transform="translate(158 144) rotate(18)"><rect x="-4" y="-2" width="8" height="26" rx="3" fill="#7A4A2A" /><path d="M-4 0 V-34 Q8 -34 8 -26 V0Z" fill="#DDE3EA" stroke="#8A93A6" strokeWidth="1.5" /></g><ellipse cx="42" cy="156" rx="17" ry="8" fill="#C98F3A" /><ellipse cx="42" cy="153" rx="13" ry="5" fill="#FFFFFF" /></>,
  },
  // Le Cavalier d'airain : statue de métal poli, casque à plumet et lance
  ف: {
    body: '#B8802E', belly: '#E8B84A', head: '#D09A3E', eye: '#FFF1C8',
    top: <><path d="M52 82 Q50 34 100 30 Q150 34 148 82 L136 70 Q100 52 64 70Z" fill="#8A5A1E" /><path d="M100 32 Q92 8 112 2 Q108 16 116 24 Q108 28 104 34Z" fill="#B8402E" /><path d="M94 40 H106 L103 96 H97Z" fill="#8A5A1E" /></>,
    under: <><ellipse cx="80" cy="84" rx="14" ry="15" fill="#5E3F18" /><ellipse cx="120" cy="84" rx="14" ry="15" fill="#5E3F18" /></>,
    front: <><path d="M80 138 H120 M84 150 H116 M80 162 H120" stroke="#8A5A1E" strokeWidth="4" strokeLinecap="round" /><path d="M160 194 V70" stroke="#5E3F18" strokeWidth="5" strokeLinecap="round" /><path d="M160 44 L169 72 L160 80 L151 72Z" fill="#DDE3EA" stroke="#8A93A6" strokeWidth="1.5" /></>,
  },
  // ───── Arabe, CIMA A2 : les contes qui ont voyagé jusqu'au Caire ─────
  // L'Ifrit du flacon : corps de fumée, cornes de braise, flacon de cuivre à la main
  ص: {
    body: '#4A3F5E', belly: '#7A6A94', head: '#5E5078', eye: '#FFC24A',
    back: <path d="M50 186 Q22 170 34 144 Q16 124 40 106 Q34 82 60 78 H140 Q166 82 160 106 Q184 124 166 144 Q178 170 150 186Z" fill="#2E2740" opacity={0.85} />,
    top: <><path d="M66 58 Q44 46 48 16 Q60 38 84 44Z M134 58 Q156 46 152 16 Q140 38 116 44Z" fill="#D8562E" /><path d="M86 44 Q92 22 100 34 Q108 14 114 44Z" fill="#FFB04A" /></>,
    face: <><path d="M64 70 L90 80 M136 70 L110 80" stroke="#2E2740" strokeWidth="6" strokeLinecap="round" /><path d="M86 118 L92 126 L98 118 M102 118 L108 126 L114 118" fill="#FFFFFF" stroke="#2E2740" strokeWidth="1.5" strokeLinejoin="round" /></>,
    front: <g transform="translate(158 150)"><path d="M-4 -28 H4 V-14 Q14 -8 14 6 Q14 20 0 20 Q-14 20 -14 6 Q-14 -8 -4 -14Z" fill="#C97A3A" stroke="#8A4A1E" strokeWidth="2" /><rect x="-6" y="-34" width="12" height="7" rx="2" fill="#8A4A1E" /><path d="M-10 4 H10" stroke="#F2C98A" strokeWidth="2.5" /></g>,
  },
  // Le Wali du Caire : haut turban blanc, moustache fine, clé de la ville
  و: {
    body: '#1F6E6A', belly: '#F2E2BC', head: '#D8A070', eye: '#2A1A10',
    top: <><path d="M52 70 Q44 44 70 34 Q100 12 130 34 Q156 44 148 70 Q124 54 100 54 Q76 54 52 70Z" fill="#FFFFFF" stroke="#D8CDB4" strokeWidth="2" /><path d="M58 56 Q100 24 142 56 M66 42 Q100 34 134 42" stroke="#D8CDB4" strokeWidth="3" fill="none" /><path d="M100 30 Q94 6 108 0 Q110 16 104 32Z" fill="#1F6E6A" /><circle cx="101" cy="36" r="6" fill="#B8402E" stroke="#E8B84A" strokeWidth="2.5" /></>,
    face: <path d="M100 106 Q86 102 72 110 Q86 114 100 109 Q114 114 128 110 Q114 102 100 106Z" fill="#2A1A10" />,
    front: <><path d="M62 128 Q100 146 138 128" stroke="#E8B84A" strokeWidth="6" fill="none" /><g transform="translate(158 148)" stroke="#E8B84A" strokeWidth="5" fill="none" strokeLinecap="round"><circle cx="0" cy="-16" r="9" /><path d="M0 -7 V22 M0 14 H9 M0 22 H9" /></g></>,
  },
  // Le Dandan : poisson géant aux yeux ronds, nageoires et dents
  د: {
    body: '#2F6F8F', belly: '#CFE8EC', head: '#3F87A8', eye: '#1F2433',
    back: <path d="M60 150 Q20 130 10 160 Q30 162 24 188 Q52 184 66 172Z M140 150 Q180 130 190 160 Q170 162 176 188 Q148 184 134 172Z" fill="#24566F" />,
    top: <path d="M70 52 Q76 16 88 38 Q96 4 104 36 Q116 10 118 40 Q128 22 132 54Z" fill="#E8A23B" stroke="#B8702A" strokeWidth="2" />,
    under: <><circle cx="80" cy="86" r="17" fill="#F6F3E0" /><circle cx="120" cy="86" r="17" fill="#F6F3E0" /></>,
    face: <path d="M66 112 Q100 100 134 112 L126 122 L118 113 L109 123 L100 112 L91 123 L82 113 L74 122Z" fill="#FFFFFF" stroke="#1F3A4A" strokeWidth="2" strokeLinejoin="round" />,
    front: <path d="M80 140 q10 10 20 0 q10 10 20 0 M74 156 q13 10 26 0 q13 10 26 0" stroke="#7FB6C8" strokeWidth="3" fill="none" strokeLinecap="round" />,
  },
  // Abu Qir le Teinturier : calotte, mains tachées, tablier aux trois couleurs
  غ: {
    body: '#D8C8A0', belly: '#F2E8CE', head: '#C98A58', eye: '#2A1A10',
    top: <><path d="M62 58 Q64 26 100 26 Q136 26 138 58 Q100 46 62 58Z" fill="#5A3F8F" /><path d="M64 54 Q100 42 136 54" stroke="#E8B84A" strokeWidth="4" fill="none" /></>,
    face: <><path d="M68 72 L88 70 M134 68 L112 74" stroke="#2A1A10" strokeWidth="5" strokeLinecap="round" /><path d="M76 108 Q100 100 124 108 Q124 132 100 140 Q76 132 76 108Z M90 114 Q100 120 110 114 Q100 110 90 114Z" fill="#3A2418" fillRule="evenodd" /></>,
    front: <><path d="M70 138 H130 L134 184 H66Z" fill="#FFFFFF" /><path d="M72 146 q8 -6 14 2 q2 14 -8 14 q-10 -4 -6 -16Z" fill="#2B6FB0" /><path d="M106 142 q12 -2 14 8 q-4 12 -14 8 q-6 -8 0 -16Z" fill="#B8402E" /><path d="M88 166 q12 -6 18 4 q-2 12 -14 10 q-8 -6 -4 -14Z" fill="#3F8A56" /><circle cx="50" cy="150" r="10" fill="#2B6FB0" /><circle cx="150" cy="150" r="10" fill="#B8402E" /></>,
  },
  // Le Calife déguisé : capuchon de marchand entrouvert sur un turban d'or
  خ: {
    body: '#7A5A3E', belly: '#A8845E', head: '#D8A878', eye: '#2A1A10',
    back: <path d="M44 84 Q30 150 48 190 H152 Q170 150 156 84Z" fill="#5E432C" />,
    top: <><path d="M46 96 Q40 26 100 22 Q160 26 154 96 Q146 58 100 54 Q54 58 46 96Z" fill="#5E432C" /><path d="M64 66 Q74 38 100 38 Q126 38 136 66 Q100 50 64 66Z" fill="#E8B84A" /><path d="M100 40 l5 7 l-5 7 l-5 -7Z" fill="#2E9A5E" stroke="#FFF3D8" strokeWidth="1.5" /></>,
    face: <path d="M74 104 Q88 98 100 105 Q112 98 126 104 Q130 128 100 140 Q70 128 74 104Z M88 114 Q100 124 112 114 Q100 110 88 114Z" fill="#2A1A10" fillRule="evenodd" />,
    front: <g transform="translate(156 148)"><path d="M0 -10 V-18" stroke="#5E432C" strokeWidth="3" /><path d="M-10 -8 L0 -14 L10 -8 L8 14 H-8Z" fill="#FFD978" stroke="#8A5A1E" strokeWidth="2.5" /><path d="M0 -14 V14" stroke="#8A5A1E" strokeWidth="1.5" /></g>,
  },
  // La Fée Pari Banou : diadème, ailes de gaze, pomme qui guérit
  ن: {
    body: '#C85A8A', belly: '#F6D0E0', head: '#EBC09A', eye: '#3A1F4A',
    back: <><path d="M62 120 Q6 60 2 110 Q8 146 58 150Z M138 120 Q194 60 198 110 Q192 146 142 150Z" fill="#BFE6E8" opacity={0.85} /><path d="M52 74 Q40 130 56 164 H144 Q160 130 148 74Z" fill="#2A1A2E" /></>,
    top: <><path d="M50 84 Q50 34 100 30 Q150 34 150 84 Q132 54 100 54 Q68 54 50 84Z" fill="#2A1A2E" /><path d="M66 58 Q100 38 134 58 L128 48 L116 50 L112 36 L104 44 L100 26 L96 44 L88 36 L84 50 L72 48Z" fill="#E8B84A" /><circle cx="100" cy="42" r="4" fill="#4FC2C8" /></>,
    face: <><circle cx="66" cy="102" r="6" fill="#E88A9A" opacity={0.6} /><circle cx="134" cy="102" r="6" fill="#E88A9A" opacity={0.6} /></>,
    front: <g transform="translate(156 146)"><circle cx="-4" cy="0" r="10" fill="#D8432E" /><circle cx="5" cy="0" r="10" fill="#D8432E" /><path d="M0 -8 Q2 -16 6 -18" stroke="#7A4A2A" strokeWidth="3" fill="none" /><path d="M3 -12 Q14 -18 16 -10 Q8 -6 3 -12Z" fill="#5E9A4A" /></g>,
  },
  // Le Vizir soupçonneux : turban prune, sourcil levé, longue barbe et registre
  ز: {
    body: '#5A2E52', belly: '#8F5A82', head: '#D8A878', eye: '#1F1A2A',
    top: <><path d="M50 72 Q42 40 74 32 Q100 14 128 32 Q158 42 150 72 Q124 54 100 54 Q76 54 50 72Z" fill="#8F3A6A" /><path d="M56 60 Q104 20 140 40 M70 34 Q112 34 146 62" stroke="#C97AA0" strokeWidth="4" fill="none" /><circle cx="100" cy="46" r="6" fill="#4FC2C8" stroke="#E8B84A" strokeWidth="2.5" /></>,
    face: <><path d="M66 74 L90 76 M112 66 Q124 58 136 68" stroke="#3A3440" strokeWidth="5" strokeLinecap="round" fill="none" /><path d="M78 106 Q100 98 122 106 L100 162Z" fill="#6A6470" /><path d="M90 112 H110" stroke="#2A1A2E" strokeWidth="3" strokeLinecap="round" /></>,
    front: <g transform="translate(152 154) rotate(8)"><rect x="-16" y="-20" width="32" height="38" rx="3" fill="#FFF3DC" stroke="#8A5A2A" strokeWidth="3" /><path d="M-9 -11 H9 M-9 -3 H9 M-9 5 H3" stroke="#8A5A2A" strokeWidth="2.5" strokeLinecap="round" /></g>,
  },
  // L'Arbre qui parle : écorce, feuillage et fruits à visage des îles Waq-Waq
  ش: {
    body: '#7A5234', belly: '#A87A4E', head: '#8A6040', eye: '#FFE9A8',
    back: <path d="M58 140 Q20 130 12 96 M142 140 Q180 130 188 96" stroke="#7A5234" strokeWidth="12" fill="none" strokeLinecap="round" />,
    top: <><path d="M46 72 Q22 62 38 42 Q36 18 64 24 Q78 2 100 14 Q124 2 138 24 Q164 18 162 42 Q178 62 154 72 Q128 54 100 58 Q72 54 46 72Z" fill="#3F8A56" /><path d="M60 44 Q72 34 84 42 M112 30 Q126 26 134 38" stroke="#6AB47A" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    under: <><ellipse cx="80" cy="86" rx="14" ry="15" fill="#3E2818" /><ellipse cx="120" cy="86" rx="14" ry="15" fill="#3E2818" /></>,
    face: <path d="M60 104 q4 10 -2 18 M140 104 q-4 10 2 18" stroke="#5E3E26" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <>{[[14, 104, '#E8A23B'], [186, 104, '#D8562E'], [46, 66, '#D8562E'], [154, 66, '#E8A23B']].map(([x, y, c]) => <g key={`${x}`} transform={`translate(${x} ${y})`}><circle r="12" fill={c as string} /><circle cx="-4" cy="-2" r="1.8" fill="#2A1A10" /><circle cx="4" cy="-2" r="1.8" fill="#2A1A10" /><ellipse cy="5" rx="3" ry="2.6" fill="#2A1A10" /></g>)}</>,
  },
  // ───── Arabe, CIMA B1 : les contes des jardins de Damas ─────
  // Le Cuisinier amnésique : toque de lin, moustache enfarinée, grenade ouverte
  ط: {
    body: '#F2E8D4', belly: '#FFFFFF', head: '#D8A878', eye: '#2A1A10',
    top: <><path d="M58 64 Q36 52 48 32 Q58 14 80 22 Q100 4 120 22 Q142 14 152 32 Q164 52 142 64Z" fill="#FFFFFF" stroke="#D8CDB4" strokeWidth="2" /><path d="M58 54 H142 V66 Q100 56 58 66Z" fill="#A83A4A" /></>,
    face: <><path d="M100 106 Q84 98 70 108 Q82 118 100 110 Q118 118 130 108 Q116 98 100 106Z" fill="#5A3A28" /><circle cx="66" cy="100" r="6" fill="#E89A8A" opacity={0.6} /><circle cx="134" cy="100" r="6" fill="#E89A8A" opacity={0.6} /></>,
    front: <><path d="M72 138 H128 L132 184 H68Z" fill="#A83A4A" /><path d="M72 148 H128" stroke="#F2E8D4" strokeWidth="3" /><g transform="translate(158 148)"><circle r="15" fill="#C8323F" /><path d="M-6 -14 L-3 -21 L0 -15 L3 -21 L6 -14Z" fill="#C8323F" /><path d="M-9 -4 Q0 -12 9 -4 Q8 9 0 10 Q-8 9 -9 -4Z" fill="#FFE3D8" />{[[-4, -2], [3, -3], [0, 3], [-4, 5], [5, 4]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="2.3" fill="#A81F3A" />)}</g></>,
  },
  // Le Marchand menteur : turban olive, regard fuyant, jarre d'olives serrée contre lui
  ت: {
    body: '#6E7A2E', belly: '#D8D2A0', head: '#CF9A68', eye: '#1F1A10',
    top: <><path d="M50 72 Q44 42 74 34 Q100 18 128 34 Q156 42 150 72 Q124 56 100 56 Q76 56 50 72Z" fill="#A8B45A" /><path d="M56 60 Q96 26 140 42 M64 40 Q110 36 146 62" stroke="#7E8A3A" strokeWidth="4" fill="none" /></>,
    face: <><path d="M66 70 L90 76 M134 70 L110 76" stroke="#3A2A18" strokeWidth="5" strokeLinecap="round" /><path d="M78 104 Q100 98 122 104 Q120 122 108 128 L100 142 L92 128 Q80 122 78 104Z M90 111 Q102 118 112 109" fill="#3A2A18" stroke="#CF9A68" strokeWidth="2" /><path d="M140 78 q6 8 0 12 q-6 -4 0 -12Z" fill="#9AD6EC" /></>,
    front: <g transform="translate(150 152)"><path d="M-9 -24 H9 L8 -16 Q20 -8 18 8 Q16 24 0 24 Q-16 24 -18 8 Q-20 -8 -8 -16Z" fill="#B8703E" stroke="#7E4420" strokeWidth="2.5" /><path d="M-17 2 H17" stroke="#E8B84A" strokeWidth="3" /><circle cx="-4" cy="-27" r="4.5" fill="#5E7A2E" /><circle cx="4" cy="-27" r="4.5" fill="#7E9A3E" /><circle cx="0" cy="8" r="4" fill="#E8B84A" /></g>,
  },
  // L'Oiseau qui parle : huppe d'or, ailes turquoise, bec ouvert
  ه: {
    body: '#1F8A8A', belly: '#F6D88A', head: '#2FA8A0', eye: '#1F2433',
    back: <path d="M58 130 Q8 104 14 168 Q34 160 40 184 Q56 170 70 176Z M142 130 Q192 104 186 168 Q166 160 160 184 Q144 170 130 176Z" fill="#166A72" />,
    top: <><path d="M96 46 Q70 26 74 4 Q90 14 96 30 Q92 8 104 -2 Q112 12 106 32 Q116 12 130 10 Q128 32 108 46Z" fill="#E8B84A" stroke="#B87A1E" strokeWidth="2" /></>,
    under: <><circle cx="80" cy="84" r="16" fill="#FFF6DC" /><circle cx="120" cy="84" r="16" fill="#FFF6DC" /></>,
    face: <><path d="M84 100 Q100 90 116 100 L100 116Z" fill="#E8862E" stroke="#A8561A" strokeWidth="2" strokeLinejoin="round" /><path d="M90 116 Q100 126 110 116 L100 132Z" fill="#C8641E" /></>,
    front: <><path d="M82 146 q9 9 18 0 q9 9 18 0 M78 162 q11 10 22 0 q11 10 22 0" stroke="#D8A03A" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M150 112 q10 -6 18 2 M152 122 q12 0 18 8" stroke="#FFE9A8" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
  },
  // La Magicienne du lac : longue chevelure bleue, diadème d'écailles, coupe d'eau ensorcelée
  س: {
    body: '#2F4F9A', belly: '#9AB8E8', head: '#DDB890', eye: '#3A1F6A',
    back: <path d="M54 70 Q22 130 40 192 H160 Q178 130 146 70Z" fill="#1B2A5E" />,
    top: <><path d="M50 88 Q46 32 100 28 Q154 32 150 88 Q134 56 100 54 Q66 56 50 88Z" fill="#1B2A5E" /><path d="M64 60 Q100 42 136 60 L130 46 L116 52 L108 36 L100 50 L92 36 L84 52 L70 46Z" fill="#7FD6E0" stroke="#3A8AA8" strokeWidth="1.5" /></>,
    face: <><path d="M66 70 Q78 62 92 72 M134 70 Q122 62 108 72" stroke="#1B2A5E" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M92 112 Q100 118 108 112" stroke="#8A2F5A" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    front: <><g transform="translate(156 150)"><path d="M-14 -12 H14 Q12 6 3 8 V16 H9 V20 H-9 V16 H-3 V8 Q-12 6 -14 -12Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2" /><ellipse cx="0" cy="-12" rx="14" ry="4" fill="#7FD6E0" /><path d="M-4 -18 q4 -10 0 -16 M5 -18 q5 -8 1 -14" stroke="#7FD6E0" strokeWidth="3" fill="none" strokeLinecap="round" /></g>{[[70, '#FFFFFF'], [88, '#D8432E'], [106, '#4FA8E8'], [124, '#F2C93A']].map(([x, c]) => <path key={`${x}`} d={`M${Number(x) - 7} 160 q6 -7 12 0 l5 -4 v8 l-5 -4 q-6 7 -12 0Z`} fill={c as string} />)}</>,
  },
  // Le Savant au turban : immense turban blanc, longue barbe grise, astrolabe
  ع: {
    body: '#3A5A4A', belly: '#C8B88A', head: '#D8A878', eye: '#1F2A24',
    top: <><path d="M44 76 Q28 40 66 26 Q100 0 134 26 Q172 40 156 76 Q128 56 100 56 Q72 56 44 76Z" fill="#F6F0E0" stroke="#CFC4A4" strokeWidth="2" /><path d="M48 62 Q96 14 150 48 M54 42 Q104 26 152 66" stroke="#CFC4A4" strokeWidth="4" fill="none" /></>,
    face: <><path d="M64 72 Q78 62 92 72 M136 72 Q122 62 108 72" stroke="#B8B4AC" strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M72 104 Q100 94 128 104 Q130 142 100 176 Q70 142 72 104Z" fill="#D8D4CC" /><path d="M90 114 Q100 120 110 114" stroke="#6A5A50" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(158 146)"><circle r="17" fill="#E8B84A" stroke="#8A5A1E" strokeWidth="3" /><circle r="10" fill="none" stroke="#8A5A1E" strokeWidth="2" /><path d="M-13 6 L13 -6 M0 -17 V-25 M-4 -25 H4" stroke="#8A5A1E" strokeWidth="2.5" strokeLinecap="round" /><circle r="2.5" fill="#8A5A1E" /></g>,
  },
  // Dalila la Rusée : voile vert de sainte femme, sourire en coin, bourse volée
  ذ: {
    body: '#3F7A5A', belly: '#5E9A78', head: '#E0B48A', eye: '#2A1A10',
    back: <path d="M48 76 Q26 140 44 192 H156 Q174 140 152 76Z" fill="#2A5A42" />,
    top: <><path d="M46 100 Q38 24 100 20 Q162 24 154 100 Q146 58 100 56 Q54 58 46 100Z" fill="#3F7A5A" /><path d="M54 78 Q62 50 100 48 Q138 50 146 78" stroke="#E8B84A" strokeWidth="3.5" fill="none" /></>,
    face: <><path d="M66 74 L90 70 M112 66 Q124 60 136 70" stroke="#2A1A10" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M88 112 Q104 118 116 106" stroke="#A8323F" strokeWidth="4.5" fill="none" strokeLinecap="round" /><circle cx="70" cy="104" r="2.5" fill="#2A1A10" /></>,
    front: <><g transform="translate(156 150)"><path d="M-7 -14 Q-22 4 -12 16 Q0 22 12 16 Q22 4 7 -14Z" fill="#8A4A2A" stroke="#5A2A14" strokeWidth="2.5" /><path d="M-9 -14 H9" stroke="#E8B84A" strokeWidth="4" strokeLinecap="round" /><circle cx="0" cy="4" r="6" fill="#E8B84A" /></g><path d="M62 132 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0 q4 5 8 0" stroke="#E8D8B0" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
  },
  // Le Singe aux trésors : gilet rouge, grandes oreilles, perle à la main
  ث: {
    body: '#8A5E3A', belly: '#E8C89A', head: '#8A5E3A', eye: '#1F140A',
    back: <path d="M146 176 Q190 176 184 140 Q180 116 164 124" stroke="#6E4828" strokeWidth="9" fill="none" strokeLinecap="round" />,
    top: <><circle cx="44" cy="84" r="17" fill="#8A5E3A" /><circle cx="44" cy="84" r="10" fill="#E8B48A" /><circle cx="156" cy="84" r="17" fill="#8A5E3A" /><circle cx="156" cy="84" r="10" fill="#E8B48A" /><path d="M76 50 Q76 22 100 20 Q124 22 124 50 Q100 42 76 50Z" fill="#B8402E" /><path d="M100 20 q12 -10 20 2" stroke="#E8B84A" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    under: <><path d="M60 90 Q60 64 82 66 Q100 68 100 76 Q100 68 118 66 Q140 64 140 90 Q142 128 100 130 Q58 128 60 90Z" fill="#E8C89A" /></>,
    face: <><circle cx="95" cy="100" r="2" fill="#5A3A20" /><circle cx="105" cy="100" r="2" fill="#5A3A20" /><path d="M80 110 Q100 124 120 110" stroke="#5A3A20" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M56 136 L84 134 L90 186 H60Z M144 136 L116 134 L110 186 H140Z" fill="#B8402E" /><path d="M84 134 L90 186 M116 134 L110 186" stroke="#E8B84A" strokeWidth="3" /><circle cx="44" cy="146" r="12" fill="#FFF8EC" stroke="#D8CDC0" strokeWidth="2" /><circle cx="40" cy="142" r="3.5" fill="#FFFFFF" /></>,
  },
  // Le Roi des Djinns : couronne de flammes bleues, peau de nuit, miroir de vérité
  م: {
    body: '#2A2350', belly: '#5A4A9A', head: '#3F3578', eye: '#FFE9A8',
    back: <path d="M52 188 Q20 168 32 140 Q18 116 44 100 Q48 80 70 84 H130 Q152 80 156 100 Q182 116 168 140 Q180 168 148 188Z" fill="#1A1638" opacity={0.9} />,
    top: <><path d="M58 58 Q46 30 62 8 Q66 26 78 30 Q80 6 100 -6 Q120 6 122 30 Q134 26 138 8 Q154 30 142 58 Q100 40 58 58Z" fill="#4FC2E8" /><path d="M76 50 Q74 34 84 28 Q90 34 100 14 Q110 34 116 28 Q126 34 124 50 Q100 42 76 50Z" fill="#D8F6FF" /><path d="M58 60 Q100 40 142 60" stroke="#E8B84A" strokeWidth="6" fill="none" /></>,
    face: <><path d="M64 70 L90 78 M136 70 L110 78" stroke="#1A1638" strokeWidth="5" strokeLinecap="round" /><path d="M86 112 Q100 122 114 112" stroke="#D8F6FF" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    front: <><g transform="translate(158 144)"><path d="M0 18 V36" stroke="#E8B84A" strokeWidth="6" strokeLinecap="round" /><ellipse cx="0" cy="0" rx="15" ry="19" fill="#D8F0F6" stroke="#E8B84A" strokeWidth="4" /><path d="M-7 4 L6 -10 M-3 10 L9 -3" stroke="#FFFFFF" strokeWidth="3" strokeLinecap="round" /></g><path d="M100 138 L112 152 L100 170 L88 152Z" fill="#BFF0FA" stroke="#4FC2E8" strokeWidth="2.5" /></>,
  },
  // ───── Arabe, CIMA B2 : les contes de la bibliothèque de Cordoue ─────
  // Le Gardien aux clés : capuche de laine, barbe grise, trousseau et cadenas
  ض: {
    body: '#6A5A48', belly: '#B8A078', head: '#D8A878', eye: '#2A1E14',
    top: <><path d="M46 96 Q38 24 100 14 Q162 24 154 96 Q144 52 100 50 Q56 52 46 96Z" fill="#54463A" /><path d="M54 80 Q64 46 100 44 Q136 46 146 80" stroke="#E8B84A" strokeWidth="3" fill="none" strokeDasharray="6 5" /></>,
    face: <><path d="M66 72 L90 74 M134 72 L110 74" stroke="#A8A29A" strokeWidth="6" strokeLinecap="round" /><path d="M76 102 Q100 94 124 102 Q126 134 100 152 Q74 134 76 102Z" fill="#B8B2A8" /><path d="M90 114 H110" stroke="#4A3A2E" strokeWidth="3.5" strokeLinecap="round" /></>,
    front: <><g transform="translate(158 142)" fill="none" stroke="#E8B84A" strokeLinecap="round"><circle r="13" strokeWidth="4" /><path d="M-7 12 L-14 34 M-12 28 l-6 -2 M-14 34 l-6 -2 M0 13 V38 M0 32 h7 M0 38 h7 M7 12 L16 32 M14 26 l6 -3 M16 32 l6 -3" strokeWidth="4" /></g><g transform="translate(88 164)"><path d="M-7 -6 V-13 a7 7 0 0 1 14 0 V-6" fill="none" stroke="#D8D2C8" strokeWidth="4" /><rect x="-12" y="-7" width="24" height="20" rx="3" fill="#C98F3A" stroke="#7A4A1E" strokeWidth="2" /><circle cy="1" r="3" fill="#3A2414" /><path d="M0 2 V8" stroke="#3A2414" strokeWidth="3" /></g></>,
  },
  // Le Cheval d'ébène : bois noir verni, crinière d'or, chevilles à tourner
  أ: {
    body: '#33261F', belly: '#5A4436', head: '#33261F', eye: '#E8B84A',
    back: <path d="M52 112 Q4 92 14 146 Q26 138 34 152 Q46 146 56 156Z M148 112 Q196 92 186 146 Q174 138 166 152 Q154 146 144 156Z" fill="#C98F3A" />,
    top: <><path d="M60 58 L56 16 L84 42Z M140 58 L144 16 L116 42Z" fill="#33261F" /><path d="M64 48 L62 28 L76 42Z M136 48 L138 28 L124 42Z" fill="#8A5E3A" /><path d="M86 58 Q78 20 100 6 Q122 20 114 58 Q108 40 100 60 Q92 40 86 58Z" fill="#E8B84A" /></>,
    under: <><circle cx="80" cy="84" r="16" fill="#FFF3DC" /><circle cx="120" cy="84" r="16" fill="#FFF3DC" /></>,
    face: <><path d="M72 106 Q100 92 128 106 Q134 134 100 136 Q66 134 72 106Z" fill="#5A4436" /><ellipse cx="88" cy="114" rx="4" ry="5" fill="#17110D" /><ellipse cx="112" cy="114" rx="4" ry="5" fill="#17110D" /><path d="M88 126 Q100 132 112 126" stroke="#E8B84A" strokeWidth="3" fill="none" strokeLinecap="round" /><path d="M58 76 Q52 100 70 116 M142 76 Q148 100 130 116" stroke="#B8402E" strokeWidth="5" fill="none" /></>,
    front: <><path d="M66 146 Q100 160 134 146" stroke="#E8B84A" strokeWidth="5" fill="none" />{[[78, '#B8402E'], [122, '#2B7FA3']].map(([x, c]) => <g key={`${x}`} transform={`translate(${x} 172)`}><circle r="9" fill={c as string} stroke="#E8B84A" strokeWidth="3" /><path d={x === 78 ? 'M0 -4 L4 3 H-4Z' : 'M0 4 L4 -3 H-4Z'} fill="#FFF3DC" /></g>)}</>,
  },
  // Le Portefaix bavard : panier sur la tête, bouche grande ouverte
  ء: {
    body: '#3F7FA0', belly: '#F0E2C4', head: '#C88A5A', eye: '#2A1A10',
    top: <><circle cx="76" cy="24" r="13" fill="#C8323F" /><circle cx="100" cy="16" r="15" fill="#E8A23B" /><circle cx="124" cy="24" r="13" fill="#6E9A3E" /><path d="M94 4 q6 -10 14 -8" stroke="#3F7A3A" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M46 30 H154 L142 60 H58Z" fill="#C98F3A" stroke="#7A4A1E" strokeWidth="2.5" /><path d="M50 40 H150 M54 50 H146 M70 30 L74 60 M90 30 L92 60 M110 30 L108 60 M130 30 L126 60" stroke="#8A5A24" strokeWidth="2.5" /></>,
    face: <><path d="M66 68 Q78 60 90 68 M134 68 Q122 60 110 68" stroke="#3A2414" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M80 104 Q100 98 120 104 Q120 132 100 134 Q80 132 80 104Z" fill="#6A1F24" /><path d="M86 106 H114 V111 H86Z" fill="#FFFFFF" /><path d="M88 126 Q100 118 112 126 Q100 134 88 126Z" fill="#E87A7A" /></>,
    front: <><path d="M60 142 H140 V152 H60Z" fill="#B8402E" /><path d="M156 92 q12 -8 24 0 q8 10 -2 20 q-8 6 -14 4 l-8 8 l1 -12 q-10 -10 -1 -20Z" fill="#FFFFFF" stroke="#C8B89A" strokeWidth="1.5" /><circle cx="162" cy="104" r="2.4" fill="#3A2414" /><circle cx="169" cy="104" r="2.4" fill="#3A2414" /><circle cx="176" cy="104" r="2.4" fill="#3A2414" /></>,
  },
  // La Reine des serpents : anneaux d'écailles vertes, diadème, regard doré
  ي: {
    body: '#2F7A54', belly: '#D8E8B0', head: '#E0C09A', eye: '#8A5A14',
    back: <><path d="M40 184 Q4 160 22 128 Q40 104 60 124" stroke="#256244" strokeWidth="18" fill="none" strokeLinecap="round" /><path d="M160 184 Q196 160 178 128 Q160 104 140 124" stroke="#256244" strokeWidth="18" fill="none" strokeLinecap="round" /></>,
    top: <><path d="M48 98 Q36 28 100 22 Q164 28 152 98 Q146 56 100 54 Q54 56 48 98Z" fill="#1F5A3E" /><path d="M62 56 L58 26 L78 42 L88 14 L100 36 L112 14 L122 42 L142 26 L138 56 Q100 42 62 56Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2" /><circle cx="100" cy="42" r="5" fill="#2FA8A0" /></>,
    face: <><path d="M64 72 Q78 64 92 72 M136 72 Q122 64 108 72" stroke="#1F5A3E" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M92 110 Q100 116 108 110" stroke="#A8323F" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M100 114 V122 M100 122 l-4 6 M100 122 l4 6" stroke="#C8323F" strokeWidth="2.4" fill="none" strokeLinecap="round" /><path d="M58 98 l5 4 l-5 4 M142 98 l-5 4 l5 4" stroke="#2F7A54" strokeWidth="3" fill="none" strokeLinejoin="round" /></>,
    front: <>{[142, 154, 166, 178].map((y, i) => <path key={y} d={`M${72 + i * 2} ${y} Q${86 + i} ${y + 8} 100 ${y} Q${114 - i} ${y + 8} ${128 - i * 2} ${y}`} stroke="#7FA85A" strokeWidth="3" fill="none" strokeLinecap="round" />)}</>,
  },
  // Le Médecin Douban : bonnet de savant, lunettes de cuivre, livre scellé et fiole
  ئ: {
    body: '#5E3A7A', belly: '#D8C8E8', head: '#D0A070', eye: '#2A1A34',
    top: <><path d="M56 62 Q54 18 100 14 Q146 18 144 62 Q100 48 56 62Z" fill="#7A4A9A" /><path d="M56 60 Q100 44 144 60" stroke="#E8B84A" strokeWidth="6" fill="none" /><circle cx="100" cy="14" r="6" fill="#E8B84A" /></>,
    under: <><circle cx="80" cy="84" r="17" fill="#EAF6F8" stroke="#C98F3A" strokeWidth="4" /><circle cx="120" cy="84" r="17" fill="#EAF6F8" stroke="#C98F3A" strokeWidth="4" /></>,
    face: <><path d="M97 82 H103" stroke="#C98F3A" strokeWidth="4" /><path d="M80 106 Q100 98 120 106 Q118 128 100 146 Q82 128 80 106Z" fill="#F0ECE4" /><path d="M91 114 Q100 120 109 114" stroke="#6A4A3A" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <><g transform="rotate(-8 66 160)"><rect x="46" y="142" width="42" height="34" rx="3" fill="#8A2F3A" stroke="#5A1A24" strokeWidth="2" /><path d="M50 172 H86" stroke="#FFF3DC" strokeWidth="4" /><path d="M60 142 V176" stroke="#E8B84A" strokeWidth="4" /><circle cx="74" cy="156" r="6" fill="#E8B84A" /></g><g transform="translate(152 150)"><path d="M-5 -22 H5 V-10 Q16 -2 14 10 Q12 20 0 20 Q-12 20 -14 10 Q-16 -2 -5 -10Z" fill="#DFF4F0" stroke="#7FA8A8" strokeWidth="2.5" /><path d="M-13 4 H13 Q13 18 0 18 Q-13 18 -13 4Z" fill="#4FB88A" /><rect x="-6" y="-27" width="12" height="7" rx="2" fill="#8A5E3A" /></g></>,
  },
  // Le Faux Calife : turban d'or trop grand, demi-masque, manteau d'étoiles
  ظ: {
    body: '#1F2F6A', belly: '#4A5EA8', head: '#CF9A68', eye: '#FFE9A8',
    back: <path d="M46 116 Q14 160 28 192 H172 Q186 160 154 116Z" fill="#141F4A" />,
    top: <><path d="M40 72 Q26 30 70 22 Q100 -6 130 22 Q174 30 160 72 Q130 50 100 50 Q70 50 40 72Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2" /><path d="M48 58 Q100 14 154 48 M58 34 Q108 26 154 64" stroke="#B87A1E" strokeWidth="4" fill="none" /><ellipse cx="100" cy="34" rx="7" ry="9" fill="#C8323F" /><path d="M100 24 Q92 4 104 -8 Q114 6 104 24Z" fill="#FFFFFF" /></>,
    under: <path d="M52 78 Q76 62 100 76 Q124 62 148 78 Q146 104 120 102 Q106 100 100 90 Q94 100 80 102 Q54 104 52 78Z" fill="#141F4A" stroke="#E8B84A" strokeWidth="2.5" />,
    face: <><path d="M86 114 Q100 124 116 110" stroke="#5A2A1E" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M94 126 Q100 142 106 126Z" fill="#2A1A10" /></>,
    front: <>{[[62, 150, 5], [138, 146, 6], [82, 174, 4], [122, 176, 5], [100, 156, 6]].map(([x, y, r]) => <path key={x} d={`M${x} ${y - r} L${x + r * 0.35} ${y - r * 0.35} L${x + r} ${y} L${x + r * 0.35} ${y + r * 0.35} L${x} ${y + r} L${x - r * 0.35} ${y + r * 0.35} L${x - r} ${y} L${x - r * 0.35} ${y - r * 0.35}Z`} fill="#FFE9A8" />)}</>,
  },
  // Boudour, le Roi masqué : turban de roi, longue tresse qui dépasse, bague au doigt
  ى: {
    body: '#8A3B5E', belly: '#F0C8D4', head: '#DDB088', eye: '#3A1A2A',
    back: <path d="M138 84 Q176 104 162 144 Q154 170 168 190" stroke="#2A1A14" strokeWidth="14" fill="none" strokeLinecap="round" />,
    top: <><path d="M46 74 Q36 36 72 26 Q100 8 128 26 Q164 36 154 74 Q128 54 100 54 Q72 54 46 74Z" fill="#FFF8EC" stroke="#D8CDB4" strokeWidth="2" /><path d="M54 62 Q98 24 146 46 M60 40 Q108 30 148 62" stroke="#2B7FA3" strokeWidth="4" fill="none" /><path d="M88 38 L100 22 L112 38 L100 50Z" fill="#C8323F" stroke="#E8B84A" strokeWidth="3" /><path d="M54 78 Q48 96 56 108" stroke="#2A1A14" strokeWidth="6" fill="none" strokeLinecap="round" /></>,
    face: <><path d="M66 70 Q78 62 90 70 M134 70 Q122 62 110 70" stroke="#2A1A14" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M88 110 Q100 120 112 110" stroke="#A8323F" strokeWidth="4.5" fill="none" strokeLinecap="round" /><circle cx="66" cy="100" r="6" fill="#E88A9A" opacity={0.5} /><circle cx="134" cy="100" r="6" fill="#E88A9A" opacity={0.5} /></>,
    front: <><path d="M64 134 Q100 152 136 134" stroke="#E8B84A" strokeWidth="6" fill="none" strokeLinecap="round" /><g transform="translate(52 154)"><circle r="12" fill="none" stroke="#E8B84A" strokeWidth="5" /><path d="M-7 -12 L0 -22 L7 -12 L0 -6Z" fill="#4FC2E8" stroke="#2B7FA3" strokeWidth="1.5" /></g></>,
  },
  // Le Septième Vizir : haut bonnet, barbe tressée, parchemin marqué ٧
  ؤ: {
    body: '#2B5A4A', belly: '#C8D8B0', head: '#C8966A', eye: '#1F1A14',
    top: <><path d="M62 60 L72 -2 H128 L138 60 Q100 44 62 60Z" fill="#B8402E" /><path d="M50 70 Q48 44 100 40 Q152 44 150 70 Q124 54 100 54 Q76 54 50 70Z" fill="#F6EAD2" stroke="#CFC4A4" strokeWidth="2" /><path d="M72 8 H128" stroke="#E8B84A" strokeWidth="5" /></>,
    face: <><path d="M64 72 Q78 64 92 74 M136 72 Q122 64 108 74" stroke="#3A2A1E" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M74 104 Q100 94 126 104 Q124 128 108 136 L106 158 Q100 166 94 158 L92 136 Q76 128 74 104Z" fill="#3A2A1E" /><path d="M92 142 H108 M93 152 H107" stroke="#E8B84A" strokeWidth="3" /><path d="M88 113 Q100 120 112 113" stroke="#E8B08A" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(152 152) rotate(6)"><rect x="-16" y="-22" width="32" height="42" fill="#FFF3DC" stroke="#C9A06A" strokeWidth="2" /><path d="M-19 -23 H19 M-19 21 H19" stroke="#8A5E3A" strokeWidth="6" strokeLinecap="round" /><path d="M-7 -10 L0 8 L7 -10" stroke="#B8402E" strokeWidth="4.5" fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>,
  },
  // ───── Arabe, CIMA C1 : les contes des terrasses de Fès ─────
  // Le Bossu du sultan : bonnet à grelot, bosse, arête de poisson à la main
  آ: {
    body: '#3F7A4A', belly: '#F2D98A', head: '#D29A68', eye: '#2A1A10',
    back: <path d="M118 126 Q124 74 166 86 Q198 104 178 152 Q160 174 130 164Z" fill="#326240" />,
    top: <><path d="M52 62 Q58 20 104 20 Q150 24 148 62 Q100 44 52 62Z" fill="#C8323F" /><path d="M118 24 Q156 -4 170 32" stroke="#C8323F" strokeWidth="14" fill="none" strokeLinecap="round" /><circle cx="171" cy="40" r="8" fill="#E8B84A" stroke="#A8761E" strokeWidth="2" /><path d="M54 60 Q100 42 146 60" stroke="#E8B84A" strokeWidth="6" fill="none" /></>,
    face: <><path d="M66 70 Q78 60 90 70 M134 70 Q122 60 110 70" stroke="#3A2414" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M76 104 Q100 112 124 104 Q120 130 100 130 Q80 130 76 104Z" fill="#6A1F24" /><path d="M84 108 H116 V113 H84Z" fill="#FFFFFF" /><circle cx="64" cy="102" r="7" fill="#E8785A" opacity={0.5} /><circle cx="136" cy="102" r="7" fill="#E8785A" opacity={0.5} /></>,
    front: <><g transform="translate(44 146) rotate(-50)" stroke="#8FA8B4" strokeWidth="4.5" strokeLinecap="round"><path d="M-24 0 H20 M-12 -9 V9 M-3 -9 V9 M6 -9 V9" /><path d="M20 0 L30 -8 V8Z" fill="#8FA8B4" /><path d="M-24 0 l-8 -7 M-24 0 l-8 7" /></g>{[148, 162, 176].map((y) => <circle key={y} cx="100" cy={y} r="4" fill="#C8323F" />)}</>,
  },
  // Le Djinn au noyau : peau bleue, cornes, queue de fumée, sabre levé
  إ: {
    body: '#4A72B0', belly: '#8FB4DC', head: '#5A86C4', eye: '#C8323F',
    back: <><path d="M60 170 Q20 176 26 146 Q6 128 32 112" stroke="#B8CCE4" strokeWidth="14" fill="none" strokeLinecap="round" opacity={0.7} /><path d="M160 156 L176 70 Q196 40 190 20 Q160 40 162 72 L150 150Z" fill="#E4ECF4" stroke="#9AA8BC" strokeWidth="2.5" /><path d="M140 140 L176 150" stroke="#E8B84A" strokeWidth="9" strokeLinecap="round" /></>,
    top: <><path d="M58 54 Q34 40 40 8 Q62 18 78 42Z M142 54 Q166 40 160 8 Q138 18 122 42Z" fill="#E8D8B0" stroke="#A8946A" strokeWidth="2" /><path d="M84 42 Q88 4 100 -2 Q112 4 116 42 Q100 34 84 42Z" fill="#1A2440" /><path d="M84 38 Q100 30 116 38" stroke="#E8B84A" strokeWidth="5" fill="none" /></>,
    face: <><path d="M62 64 L92 78 M138 64 L108 78" stroke="#1A2440" strokeWidth="6" strokeLinecap="round" /><path d="M76 108 Q100 98 124 108 Q118 128 100 128 Q82 128 76 108Z" fill="#1A2440" /><path d="M82 107 L86 118 L91 105Z M118 107 L114 118 L109 105Z" fill="#FFFFFF" /></>,
    front: <><path d="M62 140 Q100 160 138 140" stroke="#E8B84A" strokeWidth="6" fill="none" /><path d="M100 152 Q114 162 108 178 Q100 188 92 178 Q86 162 100 152Z" fill="#7A4A1E" stroke="#4A2A10" strokeWidth="2" /><path d="M100 160 V178" stroke="#C98F3A" strokeWidth="2.5" strokeLinecap="round" /></>,
  },
  // Le Cavalier de cuivre : heaume patiné, lance, aimant et clous sur la poitrine
  ة: {
    body: '#B0672E', belly: '#D89A5A', head: '#C47A3A', eye: '#1F3A3A',
    back: <><path d="M168 186 V22" stroke="#7A4A22" strokeWidth="7" strokeLinecap="round" /><path d="M168 2 L180 28 L168 40 L156 28Z" fill="#5FA89A" stroke="#2F6A60" strokeWidth="2" /></>,
    top: <><path d="M48 78 Q46 22 100 16 Q154 22 152 78 L140 66 Q100 50 60 66Z" fill="#9A5626" stroke="#6A3A16" strokeWidth="2" /><path d="M98 20 Q90 6 104 2 Q132 2 146 24 Q120 14 98 20Z" fill="#5FA89A" /><path d="M60 60 Q100 44 140 60" stroke="#5FA89A" strokeWidth="5" fill="none" />{[70, 100, 130].map((x) => <circle key={x} cx={x} cy={x === 100 ? 42 : 47} r="3.4" fill="#F0C890" />)}</>,
    face: <><path d="M94 74 H106 L104 104 H96Z" fill="#9A5626" /><path d="M76 118 H124 M84 112 V124 M94 112 V124 M106 112 V124 M116 112 V124" stroke="#6A3A16" strokeWidth="3.5" strokeLinecap="round" /><path d="M60 98 Q66 106 62 114 M140 96 Q134 104 138 112" stroke="#5FA89A" strokeWidth="5" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M80 146 V162 Q80 182 100 182 Q120 182 120 162 V146 H109 V162 Q109 171 100 171 Q91 171 91 162 V146Z" fill="#C8323F" /><path d="M80 146 H91 V154 H80Z M109 146 H120 V154 H109Z" fill="#E8EEF4" />{[[66, 142, 40], [134, 142, -40], [100, 138, 0]].map(([x, y, r]) => <path key={x} transform={`translate(${x} ${y}) rotate(${r})`} d="M0 -7 V7 M-4 -7 H4" stroke="#D8DCE4" strokeWidth="3" strokeLinecap="round" />)}</>,
  },
  // Le Paon inquiet : grande roue d'ocelles, aigrette, sourcils froncés
  ٱ: {
    body: '#2450A0', belly: '#4FA8C8', head: '#2B5AB4', eye: '#14204A',
    back: <>{[-78, -52, -26, 0, 26, 52, 78].map((r) => <g key={r} transform={`translate(100 130) rotate(${r})`}><path d="M-8 -30 Q-24 -80 0 -122 Q24 -80 8 -30Z" fill="#2F8A5A" stroke="#1F6A44" strokeWidth="2" /><ellipse cy="-96" rx="10" ry="13" fill="#E8B84A" /><ellipse cy="-94" rx="6" ry="8" fill="#2450A0" /></g>)}</>,
    top: <><path d="M100 50 V18 M92 50 L80 22 M108 50 L120 22" stroke="#6FC8D8" strokeWidth="4" strokeLinecap="round" /><circle cx="100" cy="16" r="6" fill="#6FC8D8" /><circle cx="79" cy="20" r="6" fill="#6FC8D8" /><circle cx="121" cy="20" r="6" fill="#6FC8D8" /></>,
    under: <><ellipse cx="80" cy="86" rx="19" ry="16" fill="#FFFFFF" /><ellipse cx="120" cy="86" rx="19" ry="16" fill="#FFFFFF" /></>,
    face: <><path d="M62 72 L88 62 M138 72 L112 62" stroke="#14204A" strokeWidth="5" strokeLinecap="round" /><path d="M88 102 H112 L100 124Z" fill="#E8A23B" stroke="#A8701E" strokeWidth="2" /></>,
    front: <>{[146, 160, 174].map((y, i) => <path key={y} d={`M${76 + i * 3} ${y} q8 8 16 0 q8 8 16 0 q8 8 ${16 - i * 2} 0`} stroke="#A8E0E8" strokeWidth="3" fill="none" strokeLinecap="round" />)}</>,
  },
  // La Fée Péri-Banou : ailes de nacre, diadème, tente pliée dans la main
  '٣': {
    body: '#7A5AB0', belly: '#E0D0F4', head: '#E4B890', eye: '#3A2060',
    back: <><path d="M70 130 Q-6 70 10 40 Q52 40 84 110Z M130 130 Q206 70 190 40 Q148 40 116 110Z" fill="#D8F0F4" stroke="#8FC8D8" strokeWidth="2.5" opacity={0.9} /><path d="M66 144 Q14 150 20 184 Q56 184 84 154Z M134 144 Q186 150 180 184 Q144 184 116 154Z" fill="#F0D8F4" stroke="#C8A0D8" strokeWidth="2.5" opacity={0.9} /></>,
    top: <><path d="M46 104 Q34 30 100 22 Q166 30 154 104 Q146 58 100 52 Q54 58 46 104Z" fill="#3A2030" /><path d="M58 54 Q100 34 142 54" stroke="#E8B84A" strokeWidth="6" fill="none" /><path d="M100 14 L106 30 L122 32 L110 42 L114 58 L100 49 L86 58 L90 42 L78 32 L94 30Z" fill="#FFE9A8" stroke="#C8942E" strokeWidth="2" /></>,
    face: <><path d="M64 71 Q78 63 91 71 M136 71 Q122 63 109 71" stroke="#3A2030" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M88 109 Q100 119 112 109" stroke="#C83A5A" strokeWidth="4.5" fill="none" strokeLinecap="round" /><circle cx="64" cy="100" r="6" fill="#F08AA8" opacity={0.5} /><circle cx="136" cy="100" r="6" fill="#F08AA8" opacity={0.5} /></>,
    front: <><path d="M58 138 Q100 158 142 138" stroke="#E8B84A" strokeWidth="5" fill="none" /><g transform="translate(152 156)"><path d="M-17 12 L-12 -6 Q0 -10 0 -24 Q0 -10 12 -6 L17 12Z" fill="#C8323F" stroke="#8A1F2A" strokeWidth="2" /><path d="M-5 12 Q-4 0 0 -2 Q4 0 5 12Z" fill="#FFE9A8" /><circle cy="-26" r="3.4" fill="#E8B84A" /></g><circle cx="48" cy="150" r="9" fill="#C8323F" /><path d="M48 141 q2 -8 9 -8" stroke="#3F7A3A" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
  },
  // Zumurrud : grand turban vert à l'émeraude, moustache postiche, couronne au bras
  لا: {
    body: '#1F6B57', belly: '#BFE0C8', head: '#DBA97C', eye: '#1F2A1E',
    back: <path d="M48 112 Q18 160 34 190 H166 Q182 160 152 112Z" fill="#154A3C" />,
    top: <><path d="M44 74 Q28 40 66 26 Q100 2 134 26 Q172 40 156 74 Q128 52 100 52 Q72 52 44 74Z" fill="#F4ECD4" stroke="#C8BC98" strokeWidth="2" /><path d="M52 62 Q96 20 148 48 M56 42 Q106 24 150 62" stroke="#C8A85A" strokeWidth="4" fill="none" /><path d="M100 20 L114 30 V44 L100 54 L86 44 V30Z" fill="#2FA868" stroke="#E8B84A" strokeWidth="3.5" /><path d="M92 32 L100 27 L108 32" stroke="#BFF0D0" strokeWidth="2.5" fill="none" /></>,
    face: <><path d="M64 70 Q78 61 91 70 M136 70 Q122 61 109 70" stroke="#2A1A14" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M100 104 Q88 98 76 108 Q88 114 100 107 Q112 114 124 108 Q112 98 100 104Z" fill="#2A1A14" /><path d="M124 108 q6 -1 8 -7" stroke="#C8BC98" strokeWidth="2" fill="none" /><path d="M90 119 Q100 126 110 119" stroke="#A8323F" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M62 136 Q100 154 138 136" stroke="#E8B84A" strokeWidth="6" fill="none" strokeLinecap="round" /><g transform="translate(150 156) rotate(10)"><path d="M-17 12 L-19 -12 L-9 0 L0 -16 L9 0 L19 -12 L17 12Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2" /><circle cx="0" cy="5" r="3.6" fill="#2FA868" /></g></>,
  },
  // Le Calife en pêcheur : chapeau de paille sur le turban, filet et poisson
  'ـّ': {
    body: '#8A7A5A', belly: '#D8CCA8', head: '#CE9A66', eye: '#2A2014',
    back: <><path d="M34 190 L44 20" stroke="#8A5E2E" strokeWidth="6" strokeLinecap="round" /><path d="M44 20 Q10 40 16 96" stroke="#E8E0CC" strokeWidth="2" fill="none" /></>,
    top: <><path d="M62 58 Q58 34 100 32 Q142 34 138 58 Q100 46 62 58Z" fill="#8A2F5A" /><path d="M66 50 Q100 38 134 50" stroke="#E8B84A" strokeWidth="4" fill="none" /><path d="M30 46 Q100 26 170 46 Q134 32 124 8 Q100 -2 76 8 Q66 32 30 46Z" fill="#E0BE6E" stroke="#A8843A" strokeWidth="2.5" /><path d="M70 26 Q100 18 130 26" stroke="#A8843A" strokeWidth="4" fill="none" /></>,
    face: <><path d="M64 72 Q78 64 91 71 M136 72 Q122 64 109 71" stroke="#3A2A1A" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M72 104 Q100 92 128 104 Q126 132 100 140 Q74 132 72 104Z" fill="#3A2A1A" /><path d="M86 112 Q100 122 114 112" stroke="#F0C8A0" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M58 142 L142 184 M54 160 L112 188 M88 138 L150 168 M142 142 L58 184 M146 160 L88 188 M112 138 L50 168" stroke="#F0E8D4" strokeWidth="2.2" opacity={0.75} /><g transform="translate(154 150) rotate(-20)"><path d="M-18 0 Q-4 -14 12 0 L22 -8 V8 L12 0 Q-4 14 -18 0Z" fill="#6FA8C8" stroke="#3A708A" strokeWidth="2" /><circle cx="-9" cy="-2" r="2.4" fill="#14303A" /></g><circle cx="60" cy="150" r="7" fill="none" stroke="#E8B84A" strokeWidth="4" /></>,
  },
  // Le Chameau de Hatim : longs cils, pompons, tapis de selle et marmite offerte
  ا: {
    body: '#C08A48', belly: '#E4C088', head: '#CC9854', eye: '#3A2410',
    back: <path d="M44 132 Q40 66 76 74 Q96 80 100 110 Q104 80 124 74 Q160 66 156 132Z" fill="#A8743A" />,
    top: <><path d="M58 60 Q40 50 44 30 Q62 32 72 48Z M142 60 Q160 50 156 30 Q138 32 128 48Z" fill="#B88446" /><path d="M74 48 Q80 22 100 26 Q120 22 126 48 Q100 34 74 48Z" fill="#7A4E22" /><path d="M56 62 Q100 42 144 62" stroke="#C8323F" strokeWidth="7" fill="none" />{[[60, 66], [100, 52], [140, 66]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="6" fill="#E8B84A" />)}</>,
    face: <><path d="M62 74 Q78 62 94 76 M138 74 Q122 62 106 76" stroke="#5A3816" strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M66 106 Q100 88 134 106 Q140 138 100 140 Q60 138 66 106Z" fill="#E4C088" /><path d="M86 108 l6 5 M114 108 l-6 5" stroke="#5A3816" strokeWidth="4" strokeLinecap="round" /><path d="M100 114 V122 M80 128 Q92 120 100 122 Q108 120 120 128" stroke="#5A3816" strokeWidth="3.5" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M62 150 H138 L132 184 H68Z" fill="#B8323F" /><path d="M64 160 H136 M67 174 H133" stroke="#E8B84A" strokeWidth="4" /><path d="M100 162 L107 167 L100 172 L93 167Z" fill="#2B7FA3" /><g transform="translate(158 160)"><path d="M-16 -8 H16 Q17 14 0 14 Q-17 14 -16 -8Z" fill="#4A4A54" /><ellipse cy="-8" rx="16" ry="4.5" fill="#E8D8A8" /><path d="M-6 -18 q-4 -6 0 -11 M5 -18 q-4 -6 0 -11" stroke="#FFFFFF" strokeWidth="3" fill="none" strokeLinecap="round" opacity={0.8} /></g></>,
  },
  // ───── Arabe, CIMA C2 : les contes de la Ville ronde ─────
  // Le Vizir aux trois jours : turban noir abbasside, sablier et pomme rouge
  '؟': {
    body: '#2A2A34', belly: '#C8BFA8', head: '#D8A574', eye: '#2A1A10',
    back: <path d="M46 116 Q16 160 32 190 H168 Q184 160 154 116Z" fill="#1C1C26" />,
    top: <><path d="M46 72 Q34 38 70 26 Q102 6 132 26 Q168 38 154 72 Q128 52 100 52 Q72 52 46 72Z" fill="#2F2F3C" stroke="#50505F" strokeWidth="2" /><path d="M54 60 Q98 24 146 48 M58 40 Q106 26 150 60" stroke="#5F5F72" strokeWidth="4" fill="none" /><circle cx="100" cy="34" r="8" fill="#C8323F" stroke="#E8B84A" strokeWidth="3" /></>,
    face: <><path d="M64 68 Q76 58 90 70 M136 68 Q124 58 110 70" stroke="#2A1A10" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M72 104 Q100 94 128 104 Q126 134 100 146 Q74 134 72 104Z" fill="#3A2A1E" /><path d="M90 116 Q100 110 110 116" stroke="#E8B08A" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M146 74 q-6 9 0 13 q6 -4 0 -13Z" fill="#8FD0E8" /></>,
    front: <><g transform="translate(48 154)"><path d="M-14 -20 H14 M-14 20 H14" stroke="#C98F3A" strokeWidth="6" strokeLinecap="round" /><path d="M-10 -18 H10 Q10 -6 2 0 Q10 6 10 18 H-10 Q-10 6 -2 0 Q-10 -6 -10 -18Z" fill="#E8F4F8" stroke="#8FB0BC" strokeWidth="2" /><path d="M-8 17 Q0 6 8 17Z M-4 -8 H4 L0 -2Z" fill="#E8B84A" /></g><circle cx="154" cy="156" r="14" fill="#C8323F" stroke="#8A1F2A" strokeWidth="2" /><path d="M154 143 q1 -9 9 -10" stroke="#3F7A3A" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
  },
  // L'Ombre de la septième porte : silhouette voilée violette, larme et arche derrière
  '٧': {
    body: '#4A3F6E', belly: '#7A6CA6', head: '#5C5086', eye: '#E8D8FF',
    back: <><path d="M20 190 V84 Q20 8 100 8 Q180 8 180 84 V190 H156 V88 Q156 32 100 32 Q44 32 44 88 V190Z" fill="#2A2348" stroke="#E8B84A" strokeWidth="3" /><path d="M100 10 V30 M44 40 L56 54 M156 40 L144 54" stroke="#E8B84A" strokeWidth="3" /></>,
    top: <><path d="M44 126 Q30 34 100 26 Q170 34 156 126 Q152 66 100 60 Q48 66 44 126Z" fill="#372D5C" /><path d="M54 74 Q100 46 146 74" stroke="#9A8AC8" strokeWidth="4" fill="none" /></>,
    face: <><path d="M62 74 L88 68 M138 74 L112 68" stroke="#E8D8FF" strokeWidth="4" strokeLinecap="round" /><path d="M88 116 Q100 107 112 116" stroke="#E8D8FF" strokeWidth="4.5" fill="none" strokeLinecap="round" /><path d="M66 98 q-7 11 0 16 q7 -5 0 -16Z" fill="#8FD0F0" /></>,
    front: <path d="M44 168 q9 -12 18 0 q9 12 18 0 q9 -12 18 0 q9 12 18 0 q9 -12 18 0 q9 12 18 0 M54 184 q8 -10 16 0 q8 10 16 0 q8 -10 16 0 q8 10 16 0 q8 -10 16 0" stroke="#9A8AC8" strokeWidth="4" fill="none" strokeLinecap="round" opacity={0.7} />,
  },
  // Le Derviche à l'onguent : haut bonnet de feutre, manteau rapiécé, boîte turquoise
  '٨٠': {
    body: '#8A6A44', belly: '#E0CDA4', head: '#C88F5E', eye: '#1F4A48',
    back: <><path d="M166 190 V40" stroke="#6A4422" strokeWidth="7" strokeLinecap="round" /><path d="M166 40 Q190 30 184 14 Q168 8 162 26" stroke="#6A4422" strokeWidth="7" fill="none" strokeLinecap="round" /></>,
    top: <><path d="M62 58 L70 -2 Q100 -14 130 -2 L138 58 Q100 40 62 58Z" fill="#C8A878" stroke="#8A6A3E" strokeWidth="2.5" /><path d="M62 58 Q100 40 138 58 L137 46 Q100 28 63 46Z" fill="#2F7F78" /></>,
    face: <><path d="M62 70 Q76 62 91 72 M138 70 Q124 62 109 72" stroke="#EDE6D8" strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M66 102 Q100 92 134 102 Q138 142 100 168 Q62 142 66 102Z" fill="#EDE6D8" /><path d="M86 114 Q100 126 114 114" stroke="#A8543A" strokeWidth="4.5" fill="none" strokeLinecap="round" /></>,
    front: <><path d="M40 150 h20 v18 h-20Z" fill="#B8402E" /><path d="M40 150 h20 v18 h-20Z" fill="none" stroke="#F4E6C0" strokeWidth="2" strokeDasharray="4 3" /><path d="M58 176 h16 v12 h-16Z" fill="#2F6F8A" /><g transform="translate(144 158)"><ellipse cy="10" rx="20" ry="7" fill="#1F5F58" /><path d="M-20 -4 V10 M20 -4 V10" stroke="#1F5F58" strokeWidth="2" /><path d="M-20 -4 H20 V10 Q0 18 -20 10Z" fill="#2F9A90" /><ellipse cy="-4" rx="20" ry="7" fill="#E8F4E0" stroke="#E8B84A" strokeWidth="3" /><path d="M-8 -5 q8 -4 15 1" stroke="#9FCFA8" strokeWidth="3" fill="none" strokeLinecap="round" /></g></>,
  },
  // Le Milan au turban : ailes rousses, bec crochu, turban volé d'où tombent des pièces
  '٢': {
    body: '#8A4A28', belly: '#E0B888', head: '#A8623A', eye: '#C8761E',
    back: <><path d="M62 128 Q-4 96 4 40 Q22 58 34 58 Q30 74 48 76 Q48 92 76 100Z M138 128 Q204 96 196 40 Q178 58 166 58 Q170 74 152 76 Q152 92 124 100Z" fill="#6A3418" /><path d="M86 176 L70 200 L100 188 L130 200 L114 176Z" fill="#6A3418" /></>,
    top: <><path d="M44 58 Q34 20 72 14 Q100 -6 130 14 Q168 20 156 58 Q128 42 100 42 Q72 42 44 58Z" fill="#FFF8EC" stroke="#D0C4A4" strokeWidth="2" /><path d="M52 48 Q96 10 146 38 M58 26 Q104 16 150 50" stroke="#D0C4A4" strokeWidth="4" fill="none" />{[[78, 8], [122, 10]].map(([x, y]) => <circle key={x} cx={x} cy={y} r="8" fill="#E8B84A" stroke="#A8761E" strokeWidth="2.5" />)}</>,
    under: <><ellipse cx="78" cy="86" rx="20" ry="17" fill="#F0DCC0" /><ellipse cx="122" cy="86" rx="20" ry="17" fill="#F0DCC0" /></>,
    face: <><path d="M58 68 L92 78 M142 68 L108 78" stroke="#4A2410" strokeWidth="6" strokeLinecap="round" /><path d="M86 98 Q100 90 114 98 Q116 116 100 130 Q102 116 86 98Z" fill="#E8B84A" stroke="#A8701E" strokeWidth="2.5" /></>,
    front: <>{[146, 160, 174].map((y, i) => <path key={y} d={`M${76 + i * 3} ${y} q8 9 16 0 q8 9 16 0 q8 9 ${16 - i * 2} 0`} stroke="#A8623A" strokeWidth="3.5" fill="none" strokeLinecap="round" />)}</>,
  },
  // Le Roi d'Iram : visage de sable, couronne-colonnade, bijoux d'or
  'ـٰ': {
    body: '#C9A05A', belly: '#F0DCA8', head: '#DDBB7C', eye: '#6A4A1E',
    back: <path d="M34 190 Q20 128 58 112 H142 Q180 128 166 190Z" fill="#A87E3C" />,
    top: <><path d="M46 60 V46 H154 V60 Q100 44 46 60Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2.5" />{[56, 78, 100, 122, 144].map((x) => <g key={x}><rect x={x - 5} y="14" width="10" height="34" fill="#FFF3DC" stroke="#C9A05A" strokeWidth="2" /><rect x={x - 8} y="9" width="16" height="6" fill="#E8B84A" /></g>)}<path d="M80 9 Q80 -12 100 -12 Q120 -12 120 9Z" fill="#2B7FA3" stroke="#E8B84A" strokeWidth="3" /></>,
    face: <><path d="M62 70 L90 74 M138 70 L110 74" stroke="#7A561E" strokeWidth="5" strokeLinecap="round" /><path d="M74 106 H126 L120 140 H80Z" fill="#8A6426" /><path d="M78 118 H122 M80 128 H120" stroke="#E8B84A" strokeWidth="3" /><path d="M88 111 H112" stroke="#F4DCA8" strokeWidth="4" strokeLinecap="round" /></>,
    front: <><path d="M58 146 Q100 172 142 146" stroke="#E8B84A" strokeWidth="9" fill="none" /><path d="M100 152 L112 164 L100 178 L88 164Z" fill="#2B7FA3" stroke="#FFF3DC" strokeWidth="2.5" /><path d="M30 190 Q50 168 72 184 Q100 200 128 182 Q152 168 172 190Z" fill="#E8CB8E" /></>,
  },
  // L'Enfant vizir : turban trop grand, joues rondes, plume et lettre scellée
  '؛': {
    body: '#2B6A8A', belly: '#CFE4EC', head: '#D9A06C', eye: '#2A1A10',
    back: <path d="M50 116 Q26 156 38 190 H162 Q174 156 150 116Z" fill="#1F506A" />,
    top: <><path d="M36 74 Q16 22 68 10 Q102 -14 136 10 Q184 22 164 74 Q130 50 100 50 Q70 50 36 74Z" fill="#FFF3DC" stroke="#D0BC90" strokeWidth="2.5" /><path d="M44 58 Q98 6 156 42 M50 28 Q108 10 158 58" stroke="#D8C49A" strokeWidth="5" fill="none" /><path d="M100 4 Q92 -18 108 -22 Q112 -8 104 6Z" fill="#C8323F" /><circle cx="101" cy="24" r="8" fill="#2F8A6A" stroke="#E8B84A" strokeWidth="3" /></>,
    face: <><path d="M66 70 Q78 64 88 70 M134 70 Q122 64 112 70" stroke="#3A2414" strokeWidth="3.6" fill="none" strokeLinecap="round" /><path d="M86 108 Q100 122 114 108" stroke="#8A3A2A" strokeWidth="4.5" fill="none" strokeLinecap="round" /><circle cx="62" cy="102" r="8" fill="#E8785A" opacity={0.5} /><circle cx="138" cy="102" r="8" fill="#E8785A" opacity={0.5} /></>,
    front: <><path d="M46 178 Q34 142 50 112 Q64 136 54 178Z" fill="#FFFFFF" stroke="#B8C4CC" strokeWidth="2" /><path d="M50 190 V122" stroke="#8A9AA4" strokeWidth="2.5" /><g transform="translate(146 158) rotate(8)"><rect x="-22" y="-15" width="44" height="30" fill="#FFF8EC" stroke="#C9A878" strokeWidth="2" /><path d="M-22 -15 L0 3 L22 -15" stroke="#C9A878" strokeWidth="2.5" fill="none" /><circle cy="4" r="7" fill="#C8323F" /></g></>,
  },
  // Le Musicien invisible : corps translucide, barbe de fumée, oud bien réel
  'ـً': {
    body: '#8FA8C8', belly: '#C8D8EC', head: '#A8BEDA', eye: '#7A2F6A',
    back: <><path d="M58 176 Q14 172 26 140 Q10 118 34 104 M142 176 Q186 172 174 140 Q190 118 166 104" stroke="#D8E4F4" strokeWidth="12" fill="none" strokeLinecap="round" opacity={0.6} /><path d="M20 60 V34 L38 28 V54" stroke="#E8B84A" strokeWidth="4" fill="none" /><ellipse cx="15" cy="61" rx="7" ry="5" fill="#E8B84A" /><ellipse cx="33" cy="55" rx="7" ry="5" fill="#E8B84A" /></>,
    top: <><path d="M50 64 Q44 28 80 20 Q104 4 128 22 Q158 32 150 64 Q100 42 50 64Z" fill="#6A4C93" stroke="#8F74B4" strokeWidth="2" /><path d="M56 54 Q100 26 146 52" stroke="#A890C8" strokeWidth="4" fill="none" /><path d="M66 40 L56 18 L76 30Z M134 40 L144 18 L124 30Z" fill="#C8323F" /></>,
    face: <><path d="M62 72 Q74 58 92 74 M138 72 Q126 58 108 74" stroke="#FFFFFF" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M74 104 Q100 96 126 104 Q122 134 108 146 Q112 156 100 166 Q90 154 92 146 Q78 134 74 104Z" fill="#F4F8FF" opacity={0.9} /><path d="M86 112 Q102 124 116 110" stroke="#7A2F6A" strokeWidth="4.5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(122 164) rotate(58)"><path d="M0 -20 Q24 -12 22 8 Q18 26 0 26 Q-18 26 -22 8 Q-24 -12 0 -20Z" fill="#B8762E" stroke="#6A3A16" strokeWidth="2.5" /><circle cy="6" r="7" fill="#3A2418" /><path d="M-4 -18 V-56 H4 V-18Z" fill="#7A4A2A" /><path d="M-4 -56 L-16 -62 M4 -56 L-8 -66" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M-1.6 20 V-54 M1.6 20 V-54" stroke="#FFF3DC" strokeWidth="1.2" /></g>,
  },
  // Le roi Shahrayar : cheveux et barbe blancs, couronne posée au bras, tasse de thé
  '١': {
    body: '#5A3A6E', belly: '#E8D8B8', head: '#D2A074', eye: '#3A2A4A',
    back: <path d="M46 114 Q14 158 30 190 H170 Q186 158 154 114Z" fill="#3F2850" />,
    top: <><path d="M42 98 Q30 26 100 20 Q170 26 158 98 Q154 60 128 52 Q100 42 72 52 Q46 60 42 98Z" fill="#EDEAF0" /><path d="M58 52 Q80 30 104 32 M96 40 Q124 32 144 56" stroke="#C8C2D2" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
    face: <><path d="M64 73 Q78 66 91 74 M136 73 Q122 66 109 74" stroke="#EDEAF0" strokeWidth="6" fill="none" strokeLinecap="round" /><path d="M68 102 Q100 94 132 102 Q132 136 100 154 Q68 136 68 102Z" fill="#EDEAF0" /><path d="M86 113 Q100 124 114 113" stroke="#A8543A" strokeWidth="4.5" fill="none" strokeLinecap="round" /></>,
    front: <><g transform="translate(46 158) rotate(-14)"><path d="M-19 13 L-21 -12 L-10 0 L0 -17 L10 0 L21 -12 L19 13Z" fill="#E8B84A" stroke="#A8761E" strokeWidth="2.5" /><circle cy="5" r="4" fill="#C8323F" /></g><g transform="translate(150 160)"><path d="M-12 -10 H12 Q11 12 0 14 Q-11 12 -12 -10Z" fill="#F4F8F0" stroke="#2F8A6A" strokeWidth="2.5" /><path d="M-10 -8 H10 Q9 -2 0 -1 Q-9 -2 -10 -8Z" fill="#A8641E" /><path d="M-4 -18 q-4 -6 0 -11 M5 -18 q-4 -6 0 -11" stroke="#FFFFFF" strokeWidth="3" fill="none" strokeLinecap="round" opacity={0.85} /></g></>,
  },
  // La Sorcière de pain d'épices : chapeau noir, nez crochu, bonhomme de pain d'épices
  ä: {
    body: '#4A3A5A', belly: '#7A6A8A', head: '#C8D8A8', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="52" rx="60" ry="9" fill="#2A2233" /><path d="M72 52 Q88 2 124 -4 Q112 26 128 52Z" fill="#2A2233" /><rect x="74" y="42" width="52" height="7" fill="#B8733A" /></>,
    face: <path d="M100 92 Q112 104 100 112" stroke="#8AA06A" strokeWidth="6" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(156 152)" fill="#B8733A" stroke="#FFFFFF" strokeWidth="1.5"><circle cx="0" cy="-14" r="7" /><path d="M-4 -8 H4 L12 -2 L10 2 L5 -1 V8 L9 18 H4 L0 10 L-4 18 H-9 L-5 8 V-1 L-10 2 L-12 -2Z" /></g>,
  },
  // La Treizième Fée : voile sombre, fuseau et rose des ronces
  ö: {
    body: '#3A2A5A', belly: '#6A5A9A', head: '#E8D8E8', eye: '#5A2A8A',
    back: <path d="M40 80 Q20 150 44 190 L156 190 Q180 150 160 80 Q100 20 40 80Z" fill="#2A1F44" />,
    top: <path d="M54 84 Q54 34 100 30 Q146 34 146 84 Q130 56 100 54 Q70 56 54 84Z" fill="#2A1F44" />,
    front: <g><path d="M160 196 V112" stroke="#C9B08A" strokeWidth="3" /><path d="M160 104 L154 122 H166Z" fill="#E8E0D0" stroke="#8A7A5A" strokeWidth="1.5" /><g transform="translate(40 150)"><circle r="8" fill="#C8323F" /><path d="M-4 -2 Q0 4 4 -2" stroke="#8E1B26" strokeWidth="1.5" fill="none" /><path d="M0 8 V26 M0 16 l6 -4" stroke="#2F6B4F" strokeWidth="2.5" /></g></g>,
  },
  // Le Vaillant Petit Tailleur : ceinture « 7 », ciseaux, bonnet à plume
  '7': {
    body: '#2F6B4F', belly: '#F4EDDC', head: '#E8C8A8', eye: '#2A1A10',
    top: <><path d="M58 66 Q100 26 142 66 Q120 54 100 54 Q80 54 58 66Z" fill="#8A6A3A" /><path d="M128 52 Q146 20 160 22 Q150 38 140 58Z" fill="#C8323F" /></>,
    under: <g><rect x="52" y="156" width="96" height="12" fill="#E2B84A" /><text x="100" y="166" fontSize="11" fontWeight="900" fill="#5A3A1A" textAnchor="middle">7</text></g>,
    front: <g transform="translate(158 140) rotate(20)" stroke="#8A93A6" strokeWidth="3" fill="none"><path d="M-6 -22 L4 8 M6 -22 L-4 8" /><circle cx="-6" cy="14" r="5" stroke="#C8323F" /><circle cx="6" cy="14" r="5" stroke="#C8323F" /></g>,
  },
  // Dame Holle : coiffe blanche, édredon et flocons
  '❄': {
    body: '#8AA8C8', belly: '#E8F0F8', head: '#F0DCCB', eye: '#2A3A5A',
    top: <><path d="M54 78 Q54 30 100 28 Q146 30 146 78 Q124 56 100 56 Q76 56 54 78Z" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="2" /><path d="M54 78 Q46 96 54 112 M146 78 Q154 96 146 112" stroke="#FFFFFF" strokeWidth="8" fill="none" strokeLinecap="round" /></>,
    front: <g><rect x="132" y="126" width="46" height="34" rx="10" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="2" /><path d="M144 126 V160 M156 126 V160 M168 126 V160" stroke="#C9D4E4" strokeWidth="1.5" /><g fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="1">{[[24, 40], [38, 70], [16, 96], [176, 36], [186, 84], [150, 14]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="4" />)}</g></g>,
  },
  // Le Joueur de flûte : habit bariolé, chapeau à plume, flûte et notes
  '♪': {
    body: '#C8323F', belly: '#E2B84A', head: '#E8C8A8', eye: '#2A1A10',
    back: <path d="M50 120 L50 184 L74 170 L100 186 L126 170 L150 184 L150 120Z" fill="#2F6B4F" />,
    top: <><path d="M56 68 Q100 30 144 68 Q120 56 100 56 Q80 56 56 68Z" fill="#2F6B4F" /><path d="M60 62 Q40 26 30 30 Q44 44 52 68Z" fill="#E2B84A" /></>,
    under: <path d="M100 118 V178 M84 124 V176 M116 124 V176" stroke="#3A6AA8" strokeWidth="5" opacity="0.7" />,
    front: <g><path d="M104 112 L168 96" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><g fill="#1F2433"><circle cx="176" cy="66" r="5" /><rect x="179" y="44" width="2.5" height="22" /><circle cx="158" cy="54" r="5" /><rect x="161" y="32" width="2.5" height="22" /></g></g>,
  },
  // ───── Gardiens allemands (Goethe A2 — du Rhin à la Forêt-Noire) ─────
  // Le Roi Grenouille : grenouille verte, petite couronne, balle d'or
  '♔': {
    body: '#4E9A4A', belly: '#D8ECA8', head: '#5AAE56', eye: '#1F3A20',
    top: <><circle cx="70" cy="52" r="16" fill="#5AAE56" /><circle cx="130" cy="52" r="16" fill="#5AAE56" /><path d="M84 40 L88 22 L96 34 L100 18 L104 34 L112 22 L116 40Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /></>,
    face: <path d="M74 112 Q100 132 126 112" stroke="#1F3A20" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <circle cx="156" cy="158" r="13" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="2" />,
  },
  // La Marâtre de Cendrillon : chignon sévère, col haut, balai
  '♟': {
    body: '#4A3A4E', belly: '#7A6A80', head: '#E8D0C0', eye: '#2A1A2A',
    top: <><circle cx="100" cy="36" r="18" fill="#5A4A4A" /><path d="M56 84 Q56 40 100 38 Q144 40 144 84 Q126 60 100 60 Q74 60 56 84Z" fill="#5A4A4A" /></>,
    under: <path d="M70 128 Q100 112 130 128 L124 140 Q100 128 76 140Z" fill="#E8E0D0" />,
    face: <path d="M90 118 Q100 112 110 118" stroke="#6A3A3A" strokeWidth="2.5" fill="none" strokeLinecap="round" />,
    front: <g><path d="M34 196 L46 96" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M24 196 L34 172 H46 L42 198Z" fill="#C9A24A" /></g>,
  },
  // Dame Gothel : capuche sombre, mèche grise, grande tresse dorée volée
  '♜': {
    body: '#3A4A3A', belly: '#5E6E5A', head: '#D8D0B8', eye: '#2A2A1A',
    back: <path d="M42 84 Q24 150 46 190 L154 190 Q176 150 158 84 Q100 22 42 84Z" fill="#2A3A2A" />,
    top: <path d="M52 86 Q52 32 100 28 Q148 32 148 86 Q130 54 100 52 Q70 54 52 86Z" fill="#2A3A2A" />,
    under: <path d="M76 62 Q86 78 80 96" stroke="#B8B8B8" strokeWidth="6" fill="none" strokeLinecap="round" />,
    front: <path d="M150 110 Q170 130 158 150 Q146 170 162 196" stroke="#E2B84A" strokeWidth="9" fill="none" strokeLinecap="round" />,
  },
  // La Reine au miroir : haute couronne, col noir, miroir à main
  '♕': {
    body: '#5A2A6A', belly: '#8A5A9A', head: '#F0E0D8', eye: '#2A1A3A',
    back: <path d="M50 96 Q30 60 60 44 Q100 76 140 44 Q170 60 150 96Z" fill="#1F1A2A" />,
    top: <><path d="M56 82 Q56 38 100 36 Q144 38 144 82 Q126 58 100 58 Q74 58 56 82Z" fill="#1F1A2A" /><path d="M72 40 L72 14 L86 30 L100 8 L114 30 L128 14 L128 40Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /></>,
    face: <path d="M92 116 Q100 120 108 116" stroke="#8E1B26" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(160 146)"><path d="M0 14 V40" stroke="#E2B84A" strokeWidth="5" strokeLinecap="round" /><ellipse rx="14" ry="17" fill="#E2B84A" /><ellipse rx="10" ry="13" fill="#CFE6F2" /></g>,
  },
  // Jean le Chanceux : chapeau de paille, baluchon, trèfle
  '☘': {
    body: '#B8823A', belly: '#F4EDDC', head: '#E8C8A8', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="54" rx="62" ry="9" fill="#E2C46A" /><path d="M70 54 Q72 28 100 26 Q128 28 130 54Z" fill="#E2C46A" stroke="#B89A3A" strokeWidth="1.5" /></>,
    front: <g><path d="M176 196 L150 92" stroke="#7A4A2A" strokeWidth="4" strokeLinecap="round" /><circle cx="150" cy="88" r="15" fill="#C8323F" /><g transform="translate(42 150)" fill="#3E8A3A"><circle cx="-5" cy="-3" r="6" /><circle cx="5" cy="-3" r="6" /><circle cx="0" cy="5" r="6" /><path d="M0 8 V18" stroke="#3E8A3A" strokeWidth="2.5" /></g></g>,
  },
  // Le Chat botté : chat roux, chapeau à plume, grandes bottes
  '♞': {
    body: '#C8823A', belly: '#F6E0B8', head: '#D8924A', eye: '#2E6A3A',
    top: <>{ear(58, false, '#C8823A', '#F2B8A8')}{ear(142, true, '#C8823A', '#F2B8A8')}<ellipse cx="100" cy="50" rx="50" ry="8" fill="#3A2A2A" /><path d="M76 50 Q78 30 100 28 Q122 30 124 50Z" fill="#3A2A2A" /><path d="M122 40 Q150 10 162 16 Q150 30 134 50Z" fill="#C8323F" /></>,
    face: <><path d="M96 104 L104 104 L100 110Z" fill="#8E3A2A" /><path d="M70 106 H48 M70 112 H50 M130 106 H152 M130 112 H150" stroke="#5A3A1A" strokeWidth="1.5" /></>,
    front: <g fill="#5A3A24"><path d="M60 168 H96 V192 H56 Q54 180 60 168Z" /><path d="M104 168 H140 Q146 180 144 192 H104Z" /><rect x="58" y="164" width="40" height="7" fill="#7A5A3A" /><rect x="102" y="164" width="40" height="7" fill="#7A5A3A" /></g>,
  },
  // L'Oie d'or : plumage doré, bec orange, plumes brillantes
  '♢': {
    body: '#E2B84A', belly: '#FFF0B8', head: '#EEC85A', eye: '#2A1A10',
    back: <path d="M48 120 Q14 104 20 70 Q40 96 62 104 M152 120 Q186 104 180 70 Q160 96 138 104" fill="#C89A2A" stroke="#9A7A2A" strokeWidth="2" />,
    face: <path d="M86 104 Q100 96 114 104 Q108 120 100 122 Q92 120 86 104Z" fill="#E2703A" stroke="#B8502A" strokeWidth="1.5" />,
    front: <g fill="#FFFFFF" opacity="0.9">{[[36, 40], [166, 34], [150, 180], [44, 176]].map(([x, y]) => <path key={`${x}${y}`} d={`M${x} ${y - 7} L${x + 2} ${y - 2} L${x + 7} ${y} L${x + 2} ${y + 2} L${x} ${y + 7} L${x - 2} ${y + 2} L${x - 7} ${y} L${x - 2} ${y - 2}Z`} />)}</g>,
  },
  // Le Roi Barbe-de-Grive : couronne, longue barbe pointue, violon de ménestrel
  '♚': {
    body: '#3A5A8A', belly: '#9CB8D8', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M66 48 L66 20 L82 36 L100 14 L118 36 L134 20 L134 48Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" />,
    under: <path d="M72 108 Q100 124 128 108 Q116 150 100 176 Q84 150 72 108Z" fill="#8A5A3A" />,
    front: <g transform="translate(158 150) rotate(-25)"><ellipse rx="11" ry="15" fill="#B8733A" stroke="#7A4A2A" strokeWidth="1.5" /><rect x="-2" y="-40" width="4" height="28" fill="#7A4A2A" /><path d="M-1 -12 V12 M1 -12 V12" stroke="#F4EDDC" strokeWidth="0.8" /></g>,
  },
  // ───── Gardiens allemands (Goethe B1 — le pays des légendes) ─────
  // L'Empereur Barberousse : couronne impériale, immense barbe rousse, yeux mi-clos
  '♤': {
    body: '#7A2A2A', belly: '#B8923A', head: '#E8C8A8', eye: '#3A2A1A',
    top: <><path d="M64 50 L64 24 L78 38 L100 12 L122 38 L136 24 L136 50Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /><circle cx="100" cy="30" r="5" fill="#C8323F" /></>,
    under: <path d="M64 100 Q100 120 136 100 Q150 160 100 196 Q50 160 64 100Z" fill="#C8582A" />,
    face: <><path d="M76 84 H92 M108 84 H124" stroke="#3A2A1A" strokeWidth="4" strokeLinecap="round" /><path d="M84 108 Q100 116 116 108" stroke="#8A3A1A" strokeWidth="3" fill="none" /></>,
  },
  // Rübezahl : géant des montagnes, barbe de mousse, bâton noueux
  '♧': {
    body: '#5A6A4A', belly: '#8A9A7A', head: '#C8B898', eye: '#2A3A1A',
    top: <path d="M52 76 Q60 30 100 26 Q140 30 148 76 Q128 52 100 50 Q72 52 52 76Z" fill="#4A5A3A" />,
    under: <path d="M68 104 Q100 120 132 104 Q128 150 100 170 Q72 150 68 104Z" fill="#6E8A5A" />,
    front: <g><path d="M164 198 Q158 140 166 84" stroke="#6A4A2A" strokeWidth="8" fill="none" strokeLinecap="round" /><circle cx="166" cy="80" r="9" fill="#6A4A2A" /><path d="M24 150 L34 128 L44 150Z M16 170 L30 144 L44 170Z" fill="#2F6B4F" /></g>,
  },
  // La Femme du pêcheur (Ilsebill) : fichu, couronne trop grande, vague sombre
  '♡': {
    body: '#3A5A7A', belly: '#7A9AB8', head: '#E8D0C0', eye: '#2A2A3A',
    back: <path d="M10 196 q22 -30 44 0 q22 -30 46 0 q24 -30 46 0 q22 -30 44 0 V200 H10Z" fill="#2A3A4A" />,
    top: <><path d="M54 84 Q54 36 100 34 Q146 36 146 84 Q126 58 100 58 Q74 58 54 84Z" fill="#C8323F" /><path d="M70 40 L70 20 L84 32 L100 14 L116 32 L130 20 L130 40Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" transform="rotate(-12 100 30)" /></>,
    face: <path d="M88 118 Q100 110 112 118" stroke="#8E1B26" strokeWidth="3" fill="none" strokeLinecap="round" />,
  },
  // Les Lutins de Cologne : bonnet pointu, tablier, marteau et lanterne
  '♙': {
    body: '#8A4A6A', belly: '#F4EDDC', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M58 72 Q84 10 96 -6 Q112 30 142 72Z" fill="#3A6AA8" stroke="#2A4A78" strokeWidth="2" />,
    under: <path d="M72 130 H128 V176 Q100 186 72 176Z" fill="#F4EDDC" stroke="#C9B08A" strokeWidth="1.5" />,
    front: <g><path d="M160 190 L150 120" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><rect x="136" y="106" width="30" height="16" rx="3" fill="#8A93A6" /><g transform="translate(40 156)"><rect x="-8" y="-12" width="16" height="20" rx="3" fill="#E2B84A" stroke="#5A3A24" strokeWidth="2" /><path d="M-5 -12 Q0 -22 5 -12" stroke="#5A3A24" strokeWidth="2" fill="none" /></g></g>,
  },
  // Le Docteur Faust : bonnet de savant, col blanc, livre et plume
  '♗': {
    body: '#2A2A3A', belly: '#4A4A5E', head: '#E8D8C8', eye: '#2A1A2A',
    top: <path d="M56 70 Q60 34 100 30 Q140 34 144 70 Q146 52 100 50 Q54 52 56 70Z" fill="#5A1F2A" />,
    under: <><path d="M70 126 Q100 114 130 126 L126 138 Q100 128 74 138Z" fill="#FFFFFF" /><path d="M84 106 Q100 126 116 106 Q108 130 100 136 Q92 130 84 106Z" fill="#B8B8B8" /></>,
    front: <g><g transform="translate(152 152)"><path d="M-18 -10 Q-9 -16 0 -10 Q9 -16 18 -10 V10 Q9 4 0 10 Q-9 4 -18 10Z" fill="#F4EDDC" stroke="#5A3A24" strokeWidth="1.5" /><path d="M0 -10 V10" stroke="#5A3A24" strokeWidth="1" /></g><path d="M36 180 Q44 140 60 116" stroke="#F4EDDC" strokeWidth="3" fill="none" strokeLinecap="round" /></g>,
  },
  // Till l'Espiègle : bonnet de bouffon à grelots, chouette et miroir
  '♘': {
    body: '#C8323F', belly: '#E2B84A', head: '#E8C8A8', eye: '#2A1A10',
    top: <><path d="M58 70 Q30 40 20 62 Q40 60 60 84Z" fill="#E2B84A" /><path d="M142 70 Q170 40 180 62 Q160 60 140 84Z" fill="#3E8A3A" /><path d="M56 78 Q60 36 100 34 Q140 36 144 78 Q124 56 100 56 Q76 56 56 78Z" fill="#C8323F" /><circle cx="20" cy="64" r="5" fill="#E2B84A" stroke="#9A7A2A" /><circle cx="180" cy="64" r="5" fill="#E2B84A" stroke="#9A7A2A" /></>,
    under: <path d="M100 122 V180" stroke="#3E8A3A" strokeWidth="46" opacity="0.5" strokeDasharray="14 14" />,
    face: <path d="M80 110 Q100 128 120 110" stroke="#8E1B26" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(160 150)"><path d="M0 14 V38" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><circle r="14" fill="#C9D4E4" stroke="#7A4A2A" strokeWidth="3" /></g>,
  },
  // La Lorelei : longue chevelure dorée, peigne d'or, vagues du Rhin
  '♫': {
    body: '#3A7A8A', belly: '#A8D8D0', head: '#F0E0D8', eye: '#2A4A5A',
    back: <path d="M46 80 Q20 140 40 196 L160 196 Q180 140 154 80 Q100 20 46 80Z" fill="#E2B84A" />,
    top: <path d="M54 84 Q54 34 100 30 Q146 34 146 84 Q128 56 100 54 Q72 56 54 84Z" fill="#E2B84A" />,
    front: <g><g transform="translate(160 132) rotate(20)"><rect x="-10" y="-4" width="20" height="6" rx="2" fill="#C89A2A" />{[-8, -4, 0, 4, 8].map((x) => <rect key={x} x={x - 1} y="2" width="2" height="10" fill="#C89A2A" />)}</g><path d="M14 184 q14 -14 28 0 q14 14 28 0" fill="none" stroke="#FFFFFF" strokeWidth="3" opacity="0.8" /></g>,
  },
  // Le Baron de Münchhausen : tricorne, moustache en croc, boulet de canon
  '♖': {
    body: '#2E4A7A', belly: '#E2B84A', head: '#E8C8A8', eye: '#2A1A10',
    top: <path d="M40 66 Q100 20 160 66 Q130 54 100 60 Q70 54 40 66Z" fill="#1F1A2A" stroke="#E2B84A" strokeWidth="2" />,
    face: <><path d="M100 104 Q84 98 72 108 M100 104 Q116 98 128 108" stroke="#5A3A1A" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M92 116 Q100 120 108 116" stroke="#8A3A1A" strokeWidth="2.5" fill="none" /></>,
    front: <g><circle cx="158" cy="160" r="18" fill="#3A3A3A" /><circle cx="152" cy="154" r="5" fill="#7A7A7A" /><path d="M170 144 Q182 132 178 120" stroke="#E2703A" strokeWidth="3" fill="none" strokeLinecap="round" /></g>,
  },
  // ───── Gardiens allemands (Goethe B2 — Weimar, la cour des poètes) ─────
  // Le Roi des Aulnes : couronne de branches, manteau de brume, longue traîne grise
  '☾': {
    body: '#5A6A72', belly: '#A8B8BE', head: '#D8E0DC', eye: '#E8F4F0',
    back: <path d="M30 196 Q20 120 60 70 Q100 40 140 70 Q180 120 170 196 Q140 176 100 190 Q60 176 30 196Z" fill="#8A9AA0" opacity="0.7" />,
    top: <><path d="M62 62 L56 26 M78 54 L72 14 M100 50 V8 M122 54 L128 14 M138 62 L144 26" stroke="#4A5A4A" strokeWidth="5" strokeLinecap="round" /><path d="M72 30 l-8 -6 M100 22 l8 -8 M128 30 l8 -6" stroke="#4A5A4A" strokeWidth="3" strokeLinecap="round" /></>,
    face: <path d="M88 116 Q100 110 112 116" stroke="#3A4A52" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <path d="M10 160 q14 -10 28 0 t28 0 M134 176 q14 -10 28 0 t28 0" stroke="#FFFFFF" strokeWidth="3" fill="none" opacity="0.6" strokeLinecap="round" />,
  },
  // Le Balai ensorcelé : manche de bois, brins de paille, deux seaux qui débordent
  '✤': {
    body: '#C8A45A', belly: '#E8D08A', head: '#9A6A3A', eye: '#FFFFFF',
    top: <rect x="93" y="-6" width="14" height="60" rx="5" fill="#7A4A2A" />,
    under: <path d="M64 150 L58 198 M76 154 L72 198 M88 156 L86 198 M100 158 V198 M112 156 L114 198 M124 154 L128 198 M136 150 L142 198" stroke="#B8923A" strokeWidth="5" strokeLinecap="round" />,
    front: <g><g transform="translate(30 150)"><path d="M-12 -12 H12 L9 12 H-9Z" fill="#7A4A2A" stroke="#5A3A24" strokeWidth="2" /><path d="M-12 -12 Q0 -30 12 -12" stroke="#5A3A24" strokeWidth="2.5" fill="none" /><path d="M-10 -12 H10 V-8 H-10Z" fill="#7FC4D8" /><path d="M-6 12 q-2 8 0 12 M6 12 q2 8 0 12" stroke="#7FC4D8" strokeWidth="3" strokeLinecap="round" /></g><g transform="translate(170 150)"><path d="M-12 -12 H12 L9 12 H-9Z" fill="#7A4A2A" stroke="#5A3A24" strokeWidth="2" /><path d="M-12 -12 Q0 -30 12 -12" stroke="#5A3A24" strokeWidth="2.5" fill="none" /><path d="M-10 -12 H10 V-8 H-10Z" fill="#7FC4D8" /></g></g>,
  },
  // Le Monstre du gouffre : pieuvre des abysses, tentacules, coupe d'or
  '❂': {
    body: '#3A4A7A', belly: '#6A7AB8', head: '#4A5A8E', eye: '#F2D94E',
    back: <path d="M40 150 Q10 170 14 198 M60 170 Q40 186 44 200 M160 150 Q190 170 186 198 M140 170 Q160 186 156 200" stroke="#3A4A7A" strokeWidth="12" fill="none" strokeLinecap="round" />,
    top: <path d="M56 80 Q54 28 100 24 Q146 28 144 80 Q124 60 100 60 Q76 60 56 80Z" fill="#2A3A66" />,
    under: <>{[70, 85, 100, 115, 130].map((x) => <circle key={x} cx={x} cy="150" r="4" fill="#A8B4E0" />)}</>,
    front: <g transform="translate(164 120)"><path d="M-12 -12 H12 Q12 4 0 6 Q-12 4 -12 -12Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /><path d="M0 6 V16 M-7 16 H7" stroke="#9A7A2A" strokeWidth="3" strokeLinecap="round" /></g>,
  },
  // Le Lion de l'arène : crinière fauve, museau, gant tombé à ses pieds
  '✠': {
    body: '#C8923A', belly: '#F0D8A0', head: '#E2B45A', eye: '#3A2A10',
    back: <>{Array.from({ length: 12 }, (_, i) => { const a = (i * Math.PI) / 6; return <ellipse key={i} cx={100 + Math.cos(a) * 52} cy={84 + Math.sin(a) * 50} rx="20" ry="14" transform={`rotate(${(i * 30)} ${100 + Math.cos(a) * 52} ${84 + Math.sin(a) * 50})`} fill="#8A5A2A" />; })}</>,
    face: <><path d="M92 100 H108 L100 110Z" fill="#5A3A1A" /><path d="M100 110 V116 M100 116 Q92 124 84 118 M100 116 Q108 124 116 118" stroke="#5A3A1A" strokeWidth="2.5" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(156 184) rotate(-14)"><path d="M-14 -8 H6 Q14 -8 14 0 Q14 8 6 8 H-14Z" fill="#F4EDDC" stroke="#8A7A5A" strokeWidth="1.5" /><path d="M-14 -8 V8" stroke="#C8323F" strokeWidth="4" /></g>,
  },
  // Les Grues d'Ibycus : long cou, calotte rouge, ailes grises déployées
  '❖': {
    body: '#8A93A0', belly: '#D8DCE2', head: '#E8ECF0', eye: '#2A2A2A',
    back: <><path d="M56 130 Q10 110 2 150 Q30 140 60 160Z" fill="#6A7380" /><path d="M144 130 Q190 110 198 150 Q170 140 140 160Z" fill="#6A7380" /></>,
    top: <path d="M78 60 Q100 44 122 60 Q112 52 100 52 Q88 52 78 60Z" fill="#C8323F" stroke="#C8323F" strokeWidth="6" strokeLinejoin="round" />,
    face: <path d="M92 100 L100 132 L108 100Z" fill="#3A3A3A" />,
    front: <g stroke="#3A3A3A" strokeWidth="2.5" fill="none" strokeLinecap="round"><path d="M20 40 l10 8 l10 -8" /><path d="M150 30 l10 8 l10 -8" /><path d="M164 60 l8 6 l8 -6" /></g>,
  },
  // Le Chasseur sauvage : chapeau à plume, barbe noire, cor de chasse
  '✺': {
    body: '#2F4A36', belly: '#5A7A5E', head: '#D8B898', eye: '#E2703A',
    top: <><path d="M44 66 Q100 50 156 66 Q132 60 100 62 Q68 60 44 66Z" fill="#1F2E22" stroke="#1F2E22" strokeWidth="6" strokeLinejoin="round" /><path d="M66 60 Q70 30 100 28 Q130 30 134 60Z" fill="#1F2E22" /><path d="M128 40 Q150 10 166 14 Q150 26 138 50Z" fill="#C8323F" /></>,
    under: <path d="M72 106 Q100 122 128 106 Q124 150 100 164 Q76 150 72 106Z" fill="#1F1A1A" />,
    front: <g transform="translate(158 150)"><path d="M-16 6 Q-22 -22 4 -22 Q22 -22 18 -2" stroke="#E2B84A" strokeWidth="7" fill="none" strokeLinecap="round" /><path d="M18 -2 L28 12 L8 10Z" fill="#E2B84A" /></g>,
  },
  // L'Ondine : chevelure d'algues, couronne de nénuphars, eau jusqu'aux épaules
  '⚘': {
    body: '#3F8A8A', belly: '#A8E0D8', head: '#E0F0E8', eye: '#1F5A6A',
    back: <path d="M50 78 Q24 130 36 196 L164 196 Q176 130 150 78 Q100 24 50 78Z" fill="#2F6B5A" />,
    top: <><path d="M56 82 Q56 36 100 32 Q144 36 144 82 Q126 58 100 56 Q74 58 56 82Z" fill="#2F6B5A" />{[72, 100, 128].map((x) => <g key={x} transform={`translate(${x} ${x === 100 ? 34 : 42})`}><path d="M0 0 q-4 -8 0 -12 q4 4 0 12Z M0 0 q-9 -3 -9 -9 q7 0 9 9Z M0 0 q9 -3 9 -9 q-7 0 -9 9Z" fill="#F4C8D8" /><circle r="2" fill="#E2B84A" /></g>)}</>,
    front: <path d="M0 176 q16 -14 32 0 t32 0 t34 0 t34 0 t34 0 t34 0 V200 H0Z" fill="#7FC4D8" opacity="0.85" />,
  },
  // Méphisto : calotte rouge à plume, barbiche, contrat roulé et plume
  '✥': {
    body: '#7A1F26', belly: '#2A1A1E', head: '#E0C8B8', eye: '#F2D94E',
    top: <><path d="M58 72 Q60 30 100 26 Q140 30 142 72 Q122 54 100 54 Q78 54 58 72Z" fill="#C8323F" /><path d="M100 56 L92 70 H108Z" fill="#C8323F" /><path d="M134 40 Q160 4 170 10 Q156 24 142 52Z" fill="#1F1A1A" /></>,
    under: <path d="M92 124 Q100 128 108 124 L100 150Z" fill="#1F1A1A" />,
    face: <><path d="M72 74 L92 82 M128 74 L108 82" stroke="#1F1A1A" strokeWidth="4" strokeLinecap="round" /><path d="M84 112 Q100 122 118 108" stroke="#5A1F1A" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
    front: <g><g transform="translate(160 150) rotate(-18)"><rect x="-10" y="-22" width="20" height="44" rx="4" fill="#F4EDDC" stroke="#8A7A5A" strokeWidth="1.5" /><path d="M-5 -12 H5 M-5 -4 H5 M-5 4 H3" stroke="#8A7A5A" strokeWidth="1.5" /><circle cx="4" cy="14" r="4" fill="#C8323F" /></g><path d="M34 186 Q44 150 62 126" stroke="#F4EDDC" strokeWidth="3" fill="none" strokeLinecap="round" /></g>,
  },
  // ───── Gardiens allemands (Goethe C1 — le Danube des Nibelungen) ─────
  // Le Dragon Fafnir : écailles vertes, crête, ailes, pièces d'or sous les griffes
  '☄': {
    body: '#3E7A4A', belly: '#D8C878', head: '#4E8A5A', eye: '#F2D94E',
    back: <><path d="M52 120 Q4 80 8 40 Q34 70 62 96Z" fill="#2E5A3A" /><path d="M148 120 Q196 80 192 40 Q166 70 138 96Z" fill="#2E5A3A" /></>,
    top: <path d="M70 52 L78 26 L90 46 L100 18 L110 46 L122 26 L130 52Z" fill="#C8582A" />,
    face: <><path d="M90 104 q-2 -4 2 -5 M110 104 q2 -4 -2 -5" stroke="#1F3A24" strokeWidth="2.5" fill="none" strokeLinecap="round" /><path d="M80 116 Q100 128 120 116" stroke="#1F3A24" strokeWidth="3" fill="none" /><path d="M88 119 l3 6 l3 -5 M106 120 l3 5 l3 -6" fill="#FFFFFF" stroke="#FFFFFF" strokeWidth="1" /></>,
    front: <g fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5"><circle cx="40" cy="188" r="8" /><circle cx="56" cy="192" r="8" /><circle cx="150" cy="190" r="8" /><circle cx="164" cy="186" r="8" /></g>,
  },
  // La Reine Kriemhild : haute couronne, longues tresses blondes, voile
  '♛': {
    body: '#6A2A5A', belly: '#C89AB8', head: '#F0D8C8', eye: '#3A4A7A',
    back: <><path d="M58 80 Q40 140 52 190" stroke="#E2B84A" strokeWidth="14" fill="none" strokeLinecap="round" /><path d="M142 80 Q160 140 148 190" stroke="#E2B84A" strokeWidth="14" fill="none" strokeLinecap="round" /></>,
    top: <><path d="M56 82 Q56 40 100 36 Q144 40 144 82 Q126 58 100 56 Q74 58 56 82Z" fill="#E2B84A" /><path d="M66 48 L62 14 L80 32 L100 6 L120 32 L138 14 L134 48Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /><circle cx="100" cy="26" r="5" fill="#3A6AA8" /><circle cx="76" cy="36" r="3.4" fill="#C8323F" /><circle cx="124" cy="36" r="3.4" fill="#C8323F" /></>,
    face: <path d="M90 116 Q100 112 110 116" stroke="#8E1B26" strokeWidth="3" fill="none" strokeLinecap="round" />,
    under: <path d="M76 128 Q100 138 124 128" stroke="#E2B84A" strokeWidth="4" fill="none" />,
  },
  // Hagen de Tronje : casque sombre, bandeau sur un œil, lance
  '⚔': {
    body: '#2A2E3A', belly: '#5A6272', head: '#D8C0A8', eye: '#1F1A1A',
    top: <><path d="M54 78 Q54 30 100 26 Q146 30 146 78 Q124 60 100 60 Q76 60 54 78Z" fill="#3A3E4A" stroke="#1F2228" strokeWidth="2" /><path d="M100 26 V8" stroke="#1F2228" strokeWidth="5" strokeLinecap="round" /><path d="M96 60 H104 V86 H96Z" fill="#3A3E4A" /></>,
    face: <><path d="M56 78 L124 96" stroke="#1F1A1A" strokeWidth="3" /><ellipse cx="118" cy="90" rx="11" ry="9" fill="#1F1A1A" /><path d="M84 116 H112" stroke="#5A3A2A" strokeWidth="3" strokeLinecap="round" /></>,
    front: <g><path d="M168 200 L160 60" stroke="#6A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M160 60 L152 80 L168 80Z" fill="#B8C0CC" stroke="#6A7280" strokeWidth="1.5" transform="rotate(-3 160 70) translate(0 -22)" /></g>,
  },
  // Le Basilic de Vienne : corps de coq, queue de serpent, crête rouge
  '☤': {
    body: '#6A8A3A', belly: '#D8D078', head: '#8AA84A', eye: '#C8323F',
    back: <path d="M150 150 Q196 150 186 110 Q178 84 158 96 Q176 106 170 122 Q164 134 146 130Z" fill="#4A6A2A" />,
    top: <path d="M78 54 Q74 30 86 34 Q88 20 100 28 Q112 20 114 34 Q126 30 122 54Z" fill="#C8323F" />,
    face: <><path d="M90 102 L100 118 L110 102Z" fill="#E2A03A" stroke="#9A6A1A" strokeWidth="1.5" /><path d="M94 120 Q100 132 106 120Z" fill="#C8323F" /></>,
    front: <g transform="translate(40 150) rotate(-14)"><ellipse rx="15" ry="20" fill="#C9D4E4" stroke="#7A4A2A" strokeWidth="3" /><path d="M0 20 V40" stroke="#7A4A2A" strokeWidth="5" strokeLinecap="round" /><path d="M-6 -8 L4 -14" stroke="#FFFFFF" strokeWidth="2.5" strokeLinecap="round" /></g>,
  },
  // Le Cher Augustin : chapeau à plume, joues rouges, cornemuse
  '♨': {
    body: '#7A5A2A', belly: '#D8B878', head: '#F0C8A8', eye: '#3A2A1A',
    top: <><ellipse cx="100" cy="58" rx="52" ry="9" fill="#3A4A2A" /><path d="M70 58 Q72 28 100 26 Q128 28 130 58Z" fill="#3A4A2A" /><path d="M126 38 Q146 8 158 14 Q146 24 136 50Z" fill="#C8323F" /></>,
    face: <><circle cx="76" cy="106" r="8" fill="#E88A7A" opacity="0.8" /><circle cx="124" cy="106" r="8" fill="#E88A7A" opacity="0.8" /><path d="M82 112 Q100 130 118 112 Q100 122 82 112Z" fill="#8E3A2A" /></>,
    front: <g transform="translate(156 150)"><ellipse rx="20" ry="16" fill="#C8323F" stroke="#7A1F26" strokeWidth="2" /><path d="M-8 -14 L-14 -44 M2 -16 L2 -50 M12 -12 L22 -42" stroke="#5A3A24" strokeWidth="4" strokeLinecap="round" /><path d="M-20 4 L-34 14" stroke="#5A3A24" strokeWidth="4" strokeLinecap="round" /></g>,
  },
  // Le Golem : argile craquelée, lettres sur le front, yeux sans pupille
  '⚒': {
    body: '#A8785A', belly: '#C89A78', head: '#B8866A', eye: '#F4EDDC',
    top: <path d="M58 60 H142 V72 H58Z" fill="#8A5E44" />,
    face: <><rect x="80" y="62" width="40" height="14" rx="2" fill="#F4EDDC" stroke="#5A3A24" strokeWidth="1.5" /><path d="M86 66 v6 M92 66 h5 v6 M103 66 l3 6 l3 -6 M113 66 v6" stroke="#5A3A24" strokeWidth="1.6" fill="none" /><path d="M84 118 H116" stroke="#5A3A24" strokeWidth="4" strokeLinecap="round" /></>,
    under: <path d="M70 140 l8 10 l-6 12 M126 132 l-8 12 l8 14 M96 150 l6 10" stroke="#7A5038" strokeWidth="2.5" fill="none" strokeLinecap="round" />,
    front: <path d="M52 92 l6 8 l-4 8 M146 100 l-6 6 l5 8" stroke="#7A5038" strokeWidth="2.5" fill="none" strokeLinecap="round" />,
  },
  // Dame Vénus : chevelure rousse, couronne de roses, miroir à main
  '❀': {
    body: '#C8507A', belly: '#F4C8D8', head: '#F8E0D4', eye: '#3A6A5A',
    back: <path d="M48 80 Q26 140 44 196 L156 196 Q174 140 152 80 Q100 22 48 80Z" fill="#C8582A" />,
    top: <><path d="M54 84 Q54 36 100 32 Q146 36 146 84 Q128 58 100 56 Q72 58 54 84Z" fill="#C8582A" />{[68, 84, 100, 116, 132].map((x) => <g key={x}><circle cx={x} cy={44 - Math.abs(x - 100) / 8} r="6" fill="#E84A6A" /><circle cx={x} cy={44 - Math.abs(x - 100) / 8} r="2.4" fill="#F4A8B8" /></g>)}</>,
    face: <path d="M90 114 Q100 122 110 114" stroke="#A8283F" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(160 150) rotate(16)"><circle r="13" fill="#C9E4EC" stroke="#E2B84A" strokeWidth="3" /><path d="M0 13 V34" stroke="#E2B84A" strokeWidth="5" strokeLinecap="round" /></g>,
  },
  // Le Chevalier au cygne : heaume argenté à ailes de cygne, bouclier au cygne
  '⚜': {
    body: '#8A98B0', belly: '#DCE4F0', head: '#E8D0BC', eye: '#2A3A5A',
    back: <><path d="M58 60 Q24 30 14 52 Q34 52 52 80Z" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="1.5" /><path d="M142 60 Q176 30 186 52 Q166 52 148 80Z" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="1.5" /></>,
    top: <path d="M56 80 Q56 30 100 26 Q144 30 144 80 Q124 60 100 60 Q76 60 56 80Z" fill="#B8C4D8" stroke="#7A869A" strokeWidth="2" />,
    face: <path d="M92 114 Q100 118 108 114" stroke="#7A4A3A" strokeWidth="2.5" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(156 152)"><path d="M-18 -20 H18 V4 Q18 22 0 30 Q-18 22 -18 4Z" fill="#3A5A9A" stroke="#E2B84A" strokeWidth="2.5" /><ellipse cx="2" cy="6" rx="8" ry="5" fill="#FFFFFF" /><path d="M-4 4 Q-10 -8 -3 -10" stroke="#FFFFFF" strokeWidth="3.4" fill="none" strokeLinecap="round" /><path d="M-3 -10 l5 1 l-4.4 2Z" fill="#E2703A" /></g>,
  },
  // ───── Gardiens allemands (Goethe C2 — Berlin et les contes des romantiques) ─────
  // Le Marchand de sable : haut-de-forme, lunettes rondes, sac de sable
  '☽': {
    body: '#2E3350', belly: '#5A6088', head: '#D8D0C0', eye: '#1F1A2A',
    top: <><rect x="72" y="4" width="56" height="50" rx="4" fill="#1F1F2E" /><ellipse cx="100" cy="56" rx="50" ry="8" fill="#1F1F2E" /><rect x="72" y="40" width="56" height="7" fill="#C8A84A" /></>,
    face: <><circle cx="80" cy="92" r="17" fill="#C9E4EC" opacity="0.55" stroke="#1F1A2A" strokeWidth="3" /><circle cx="120" cy="92" r="17" fill="#C9E4EC" opacity="0.55" stroke="#1F1A2A" strokeWidth="3" /><path d="M97 92 H103" stroke="#1F1A2A" strokeWidth="3" /><path d="M88 122 Q100 116 112 122" stroke="#4A3A3A" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
    front: <g transform="translate(160 158)"><path d="M-16 -14 Q-20 16 0 18 Q20 16 16 -14Z" fill="#C8B078" stroke="#8A7A4A" strokeWidth="2" /><path d="M-12 -14 Q0 -24 12 -14" stroke="#8A7A4A" strokeWidth="3" fill="none" /><g fill="#F4E4A8"><circle cx="-30" cy="20" r="2" /><circle cx="-22" cy="28" r="2" /><circle cx="-36" cy="30" r="2" /></g></g>,
  },
  // Le Roi des souris : sept petites couronnes, grandes oreilles, moustaches, sabre
  '✹': {
    body: '#7A7480', belly: '#C8C0C8', head: '#9A94A0', eye: '#C8323F',
    back: <><circle cx="52" cy="62" r="24" fill="#8A8490" /><circle cx="52" cy="62" r="14" fill="#E8B8C0" /><circle cx="148" cy="62" r="24" fill="#8A8490" /><circle cx="148" cy="62" r="14" fill="#E8B8C0" /></>,
    top: <>{[58, 72, 86, 100, 114, 128, 142].map((x, i) => <path key={x} d={`M${x - 6} ${50 - (3 - Math.abs(i - 3)) * 5} l1.5 -9 l3 5 l1.5 -7 l1.5 7 l3 -5 l1.5 9Z`} fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1" />)}</>,
    face: <><ellipse cx="100" cy="108" rx="6" ry="4.4" fill="#E8909A" /><path d="M94 110 L66 104 M94 113 L66 116 M106 110 L134 104 M106 113 L134 116" stroke="#4A4450" strokeWidth="1.6" /><path d="M96 118 h8 v7 h-8Z" fill="#FFFFFF" stroke="#4A4450" strokeWidth="1" /></>,
    front: <g transform="translate(160 160) rotate(20)"><path d="M0 12 V-42" stroke="#C9D4E4" strokeWidth="5" strokeLinecap="round" /><path d="M-9 12 H9" stroke="#E2B84A" strokeWidth="5" strokeLinecap="round" /></g>,
  },
  // L'Homme gris : redingote grise, chapeau plat, ombre roulée sous le bras
  '✵': {
    body: '#8A8A8E', belly: '#B8B8BC', head: '#D8D4CC', eye: '#3A3A3E',
    top: <><ellipse cx="100" cy="60" rx="54" ry="8" fill="#5A5A5E" /><path d="M68 60 Q70 34 100 32 Q130 34 132 60Z" fill="#5A5A5E" /></>,
    face: <path d="M86 116 Q100 122 114 114" stroke="#5A5A5E" strokeWidth="2.5" fill="none" strokeLinecap="round" />,
    under: <path d="M100 126 V170 M88 132 L100 142 L112 132" stroke="#5A5A5E" strokeWidth="3" fill="none" />,
    front: <g><g transform="translate(40 150) rotate(-24)"><rect x="-9" y="-30" width="18" height="60" rx="9" fill="#2A2A30" /><path d="M-9 -16 H9 M-9 0 H9 M-9 16 H9" stroke="#4A4A52" strokeWidth="1.5" /></g><g transform="translate(160 160)"><path d="M-11 -6 Q-13 12 0 12 Q13 12 11 -6Z" fill="#8A5A2A" /><path d="M-9 -6 Q0 -14 9 -6" stroke="#5A3A1A" strokeWidth="2.5" fill="none" /><circle cx="0" cy="2" r="4" fill="#E2B84A" /></g></g>,
  },
  // Michel le Hollandais : géant flotteur, chapeau large, perche, cœur de pierre en main
  '❃': {
    body: '#3E5A46', belly: '#7A6A4A', head: '#D8B090', eye: '#2A2A1A',
    top: <><ellipse cx="100" cy="56" rx="66" ry="10" fill="#2A2A22" /><path d="M66 56 Q68 26 100 24 Q132 26 134 56Z" fill="#2A2A22" /></>,
    under: <path d="M70 110 Q100 136 130 110 Q126 150 100 160 Q74 150 70 110Z" fill="#8A4A2A" />,
    back: <path d="M24 200 L40 6" stroke="#6A4A2A" strokeWidth="7" strokeLinecap="round" />,
    front: <g transform="translate(160 156)"><path d="M0 16 q-22 -16 -13 -30 q8 -9 13 1 q5 -10 13 -1 q9 14 -13 30Z" fill="#8A8478" stroke="#5A564C" strokeWidth="2" /><path d="M-5 -6 l4 6 l-3 6" stroke="#5A564C" strokeWidth="1.6" fill="none" /></g>,
  },
  // Le Calife Cigogne : turban à plume, long bec rouge, ailes blanches bordées de noir
  '✶': {
    body: '#F4F0E8', belly: '#FFFFFF', head: '#F8F4EC', eye: '#2A2A2A',
    back: <><path d="M56 130 Q14 120 8 160 Q34 150 60 164Z" fill="#F4F0E8" stroke="#2A2A2A" strokeWidth="5" strokeLinejoin="round" /><path d="M144 130 Q186 120 192 160 Q166 150 140 164Z" fill="#F4F0E8" stroke="#2A2A2A" strokeWidth="5" strokeLinejoin="round" /></>,
    top: <><path d="M58 70 Q56 32 100 30 Q144 32 142 70 Q122 54 100 54 Q78 54 58 70Z" fill="#3F8A9A" /><path d="M62 58 Q100 40 138 58" stroke="#E2B84A" strokeWidth="4" fill="none" /><circle cx="100" cy="44" r="6" fill="#C8323F" /><path d="M100 38 Q104 12 116 8 Q112 24 106 40Z" fill="#FFFFFF" stroke="#C9D4E4" strokeWidth="1" /></>,
    face: <path d="M90 102 L100 146 L110 102Z" fill="#D8423A" stroke="#9A2A22" strokeWidth="1.5" />,
    under: <path d="M82 196 V178 M118 196 V178" stroke="#D8423A" strokeWidth="5" strokeLinecap="round" />,
  },
  // Michael Kohlhaas : chapeau de maquignon, barbe rousse, plainte scellée et torche
  '⚙': {
    body: '#5A4030', belly: '#9A7A5A', head: '#E0C0A0', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="58" rx="58" ry="9" fill="#3A2A1E" /><path d="M70 58 Q70 30 100 28 Q130 30 130 58Z" fill="#3A2A1E" /><path d="M70 50 H130" stroke="#C8323F" strokeWidth="5" /></>,
    under: <path d="M74 108 Q100 124 126 108 Q124 146 100 156 Q76 146 74 108Z" fill="#B8582A" />,
    face: <path d="M72 76 L92 82 M128 76 L108 82" stroke="#3A2A1E" strokeWidth="4" strokeLinecap="round" />,
    front: <g><g transform="translate(40 150) rotate(-12)"><rect x="-12" y="-24" width="24" height="46" rx="3" fill="#F4EDDC" stroke="#8A7A5A" strokeWidth="1.5" /><path d="M-7 -15 H7 M-7 -8 H7 M-7 -1 H7 M-7 6 H3" stroke="#8A7A5A" strokeWidth="1.4" /><circle cx="5" cy="15" r="4.4" fill="#C8323F" /></g><g transform="translate(164 150)"><path d="M0 30 V-10" stroke="#6A4A2A" strokeWidth="6" strokeLinecap="round" /><path d="M0 -8 Q-12 -24 0 -40 Q4 -30 10 -28 Q14 -16 0 -8Z" fill="#E2703A" /><path d="M0 -10 Q-5 -20 1 -28 Q6 -20 0 -10Z" fill="#F2D94E" /></g></g>,
  },
  // L'Archiviste Lindhorst : robe de chambre à ramages, yeux de feu, salamandre et plume
  '❈': {
    body: '#B8482A', belly: '#F2C24A', head: '#E8D0B8', eye: '#E2703A',
    back: <path d="M44 86 Q20 50 44 26 Q40 50 62 66 M156 86 Q180 50 156 26 Q160 50 138 66" fill="#E2703A" />,
    top: <path d="M58 76 Q56 34 100 30 Q144 34 142 76 Q122 56 100 56 Q78 56 58 76Z" fill="#E8E4DC" />,
    face: <><path d="M74 76 L92 84 M126 76 L108 84" stroke="#8A8478" strokeWidth="4" strokeLinecap="round" /><path d="M88 116 Q100 124 112 116" stroke="#7A3A2A" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
    under: <g fill="#F4E4A8" opacity="0.8"><circle cx="78" cy="146" r="5" /><circle cx="100" cy="158" r="5" /><circle cx="122" cy="146" r="5" /></g>,
    front: <g><path d="M34 190 Q46 150 66 122" stroke="#F4EDDC" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M66 122 l-10 2 l6 8Z" fill="#2A2A2A" /><g transform="translate(160 164)"><path d="M-18 4 Q-8 -10 6 -4 Q16 0 20 -10" stroke="#4FA85A" strokeWidth="7" fill="none" strokeLinecap="round" /><circle cx="-18" cy="4" r="5" fill="#4FA85A" /><circle cx="-20" cy="2.6" r="1.2" fill="#F2D94E" /></g></g>,
  },
  // Maître Hans Sachs : béret de maître, barbe blanche, tablier de cordonnier, marteau
  '❁': {
    body: '#6A3A2A', belly: '#C8A878', head: '#E8C8A8', eye: '#3A2A1A',
    top: <><path d="M48 66 Q56 26 104 26 Q152 30 148 62 Q124 50 100 54 Q70 56 48 66Z" fill="#7A1F26" /><circle cx="140" cy="38" r="7" fill="#E2B84A" /></>,
    under: <path d="M72 108 Q100 120 128 108 Q126 152 100 164 Q74 152 72 108Z" fill="#F4F0E8" />,
    face: <path d="M88 112 Q100 120 112 112" stroke="#8A5A4A" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g><path d="M70 170 H130 V198 H70Z" fill="#8A6A4A" opacity="0.9" /><g transform="translate(160 150) rotate(24)"><path d="M0 34 V-18" stroke="#6A4A2A" strokeWidth="6" strokeLinecap="round" /><rect x="-16" y="-32" width="32" height="16" rx="3" fill="#6A7280" stroke="#3A424E" strokeWidth="2" /></g></g>,
  },
  // ───── Gardiens espagnols (DELE A2 — la route de Barcelone) ─────
  // Lamia : nymphe des rivières, longue chevelure dorée, peigne d'or
  ñ: {
    body: '#5A8AA8', belly: '#BFDCEA', head: '#E8C8A8', eye: '#1F3A5A',
    back: <path d="M54 70 Q34 140 50 186 L80 150 Q70 110 78 78Z M146 70 Q166 140 150 186 L120 150 Q130 110 122 78Z" fill="#E2B84A" />,
    top: <path d="M60 84 Q58 40 100 36 Q142 40 140 84 Q124 58 100 56 Q76 58 60 84Z" fill="#E2B84A" />,
    face: <path d="M90 116 Q100 124 110 116" stroke="#8A4A3A" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(158 146)"><rect x="-12" y="-4" width="24" height="7" rx="2" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1" /><path d="M-10 3 V12 M-5 3 V12 M0 3 V12 M5 3 V12 M10 3 V12" stroke="#E2B84A" strokeWidth="2" /></g>,
  },
  // Tragaldabas : ogre goinfre, gros ventre, serviette nouée, cuisse de poulet
  á: {
    body: '#B87A4A', belly: '#F2C89A', head: '#D9A07A', eye: '#2A1A10',
    top: <path d="M70 60 Q80 40 100 46 Q120 40 130 60" stroke="#5A3A24" strokeWidth="6" fill="none" strokeLinecap="round" />,
    under: <path d="M74 132 L100 150 L126 132 L100 138Z" fill="#F6F1E6" stroke="#B9AE98" strokeWidth="1.5" />,
    face: <><ellipse cx="100" cy="104" rx="8" ry="6" fill="#C8784A" /><path d="M82 120 Q100 134 118 120" stroke="#5A2A1A" strokeWidth="3" fill="#8E3A2A" /></>,
    front: <g transform="translate(160 150) rotate(-20)"><ellipse cx="0" cy="-8" rx="9" ry="12" fill="#C8823A" /><rect x="-2.5" y="2" width="5" height="12" rx="2" fill="#F6F1E6" /></g>,
  },
  // Hombre del Saco : vieux vagabond en manteau, chapeau rabattu, sac sur l'épaule
  é: {
    body: '#4A4038', belly: '#6A5E50', head: '#C9A27A', eye: '#F2D94E',
    top: <><ellipse cx="100" cy="54" rx="50" ry="8" fill="#2E2A26" /><path d="M72 54 Q74 30 100 28 Q126 30 128 54Z" fill="#2E2A26" /></>,
    under: <path d="M76 110 Q100 140 124 110 Q112 124 100 124 Q88 124 76 110Z" fill="#8A8078" />,
    back: <g transform="translate(150 70) rotate(18)"><ellipse cx="0" cy="20" rx="26" ry="30" fill="#A8925A" stroke="#6A5A3A" strokeWidth="2" /><path d="M-8 -8 Q0 -14 8 -8" stroke="#6A5A3A" strokeWidth="3" fill="none" /></g>,
  },
  // Encantada : demoiselle enchantée, voile d'eau, perles
  í: {
    body: '#7AA8C8', belly: '#DCEBF4', head: '#F0D2B8', eye: '#2A3A5A',
    back: <path d="M40 186 Q50 100 100 60 Q150 100 160 186 Q130 170 100 186 Q70 170 40 186Z" fill="#BFDCEA" opacity="0.8" />,
    top: <><path d="M62 82 Q60 42 100 38 Q140 42 138 82 Q120 62 100 60 Q80 62 62 82Z" fill="#2A2A3A" />{[76, 88, 100, 112, 124].map((x) => <circle key={x} cx={x} cy={46 - Math.abs(x - 100) / 6} r="3" fill="#FFFFFF" />)}</>,
    face: <path d="M92 118 Q100 122 108 118" stroke="#A84A5A" strokeWidth="2.5" fill="none" />,
  },
  // Diablo Cojuelo : petit diable boiteux, cornes, béquille, tuile à la main
  ó: {
    body: '#A83A2E', belly: '#E27A5A', head: '#C84A3A', eye: '#F2D94E',
    top: <path d="M74 58 Q60 34 70 22 Q74 40 86 50 M126 58 Q140 34 130 22 Q126 40 114 50" stroke="#2A1A10" strokeWidth="6" fill="none" strokeLinecap="round" />,
    face: <path d="M86 116 Q100 128 114 116 M94 120 L96 126 M104 120 L106 126" stroke="#2A1A10" strokeWidth="2.5" fill="none" />,
    front: <><path d="M40 196 L46 120 Q46 112 38 112" stroke="#7A4A2A" strokeWidth="5" fill="none" strokeLinecap="round" /><path d="M150 130 L176 124 L178 138 L152 144Z" fill="#9A3E22" /></>,
  },
  // Mari : dame des montagnes basques, couronne de flammes, boule de feu
  ú: {
    body: '#6A4A7A', belly: '#B8A0C8', head: '#E8C8A8', eye: '#2A1A30',
    top: <><path d="M62 84 Q58 42 100 38 Q142 42 138 84 Q122 60 100 58 Q78 60 62 84Z" fill="#3A2A2A" /><path d="M76 40 L82 22 L90 36 L100 16 L110 36 L118 22 L124 40Z" fill="#E2862A" /></>,
    face: <path d="M90 118 Q100 124 110 118" stroke="#8A3A4A" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(160 132)"><circle r="13" fill="#E2862A" /><circle r="7" fill="#F2D94E" /><path d="M-10 -10 Q-4 -24 0 -12 Q6 -26 10 -10" fill="#E2862A" /></g>,
  },
  // Mula Guita : mule de fête catalane, harnais rouge et or, étincelles
  ü: {
    body: '#3A3A3A', belly: '#6A6A6A', head: '#4A4A4A', eye: '#F2D94E',
    top: <path d="M74 56 Q64 18 80 12 Q86 30 88 52 M126 56 Q136 18 120 12 Q114 30 112 52" fill="#3A3A3A" stroke="#1F1F1F" strokeWidth="2" />,
    under: <path d="M58 136 H142 L136 150 H64Z" fill="#C8323F" stroke="#E2B84A" strokeWidth="2" />,
    face: <><ellipse cx="100" cy="118" rx="18" ry="11" fill="#6A6A6A" /><circle cx="93" cy="118" r="2.5" fill="#1F1F1F" /><circle cx="107" cy="118" r="2.5" fill="#1F1F1F" /></>,
    front: <g fill="#F2D94E">{[[150, 96], [164, 108], [172, 90], [40, 100], [30, 116]].map(([x, y]) => <path key={x} d={`M${x} ${y - 6} L${x + 2} ${y - 2} L${x + 6} ${y} L${x + 2} ${y + 2} L${x} ${y + 6} L${x - 2} ${y + 2} L${x - 6} ${y} L${x - 2} ${y - 2}Z`} />)}</g>,
  },
  // Drac : dragon de la légende de Sant Jordi, écailles vertes, ailes, rose
  Ñ: {
    body: '#3E8A5A', belly: '#C8E0A0', head: '#4E9A6A', eye: '#F2D94E',
    back: <path d="M50 110 Q10 70 24 30 Q40 64 64 84 M150 110 Q190 70 176 30 Q160 64 136 84" fill="#2E6A4A" stroke="#1E4A2A" strokeWidth="2" />,
    top: <path d="M78 56 L84 36 L92 52 L100 30 L108 52 L116 36 L122 56" fill="#E2B84A" />,
    face: <><path d="M86 116 Q100 126 114 116" stroke="#1E3A20" strokeWidth="3" fill="none" /><circle cx="94" cy="106" r="2" fill="#1E3A20" /><circle cx="106" cy="106" r="2" fill="#1E3A20" /></>,
    front: <g transform="translate(160 150)"><path d="M0 14 V-4" stroke="#3E7A3A" strokeWidth="2" /><circle cx="0" cy="-8" r="6" fill="#C8323F" /></g>,
  },
  // ───── Gardiens espagnols (DELE B1 — le chemin de Saint-Jacques) ─────
  // Herensuge : dragon à sept têtes de la sierra d'Aralar (petites têtes sur les épaules)
  'Ç': {
    body: '#4A7A3A', belly: '#C8D890', head: '#5A8A4A', eye: '#F2D94E',
    back: <g fill="#5A8A4A" stroke="#2E4A22" strokeWidth="1.5">{[[34, 78], [50, 56], [150, 56], [166, 78], [24, 104], [176, 104]].map(([x, y]) => <g key={`${x}${y}`}><path d={`M100 110 Q${(x + 100) / 2} ${y + 20} ${x} ${y}`} fill="none" strokeWidth="9" stroke="#4A7A3A" /><circle cx={x} cy={y} r="10" /><circle cx={x + 3} cy={y - 2} r="2.2" fill="#F2D94E" stroke="none" /></g>)}</g>,
    top: <path d="M84 56 L90 38 L96 54 L104 54 L110 38 L116 56" fill="#E2B84A" />,
    face: <path d="M88 118 Q100 126 112 118" stroke="#1E3A18" strokeWidth="3" fill="none" />,
  },
  // Gizotso : loup-garou basque, fourrure grise, oreilles pointues, crocs
  'ç': {
    body: '#6A6A72', belly: '#A8A8B0', head: '#7A7A84', eye: '#F2D94E',
    top: <>{ear(66, false, '#6A6A72', '#C8A8A8')}{ear(134, true, '#6A6A72', '#C8A8A8')}</>,
    face: <><ellipse cx="100" cy="114" rx="16" ry="11" fill="#9A9AA2" /><ellipse cx="100" cy="108" rx="5" ry="3.5" fill="#1F2433" /><path d="M92 120 L94 126 L96 120 M104 120 L106 126 L108 120" fill="#FFFFFF" /></>,
    back: <path d="M150 170 Q192 150 186 110 Q172 140 150 146Z" fill="#5A5A62" />,
  },
  // Tarasca : dragon de procession, carapace de tortue, cavalière juchée sur le dos
  'º': {
    body: '#3E7A5A', belly: '#BFE0A0', head: '#4E8A6A', eye: '#F2D94E',
    back: <><ellipse cx="100" cy="130" rx="82" ry="52" fill="#8A6A3A" stroke="#5A4A2A" strokeWidth="3" />{[[70, 112], [100, 104], [130, 112], [84, 146], [116, 146]].map(([x, y]) => <path key={`${x}${y}`} d={`M${x - 10} ${y} l10 -8 l10 8 l-10 8Z`} fill="#A8824A" />)}</>,
    top: <g transform="translate(100 40)"><path d="M-10 0 L0 -26 L10 0Z" fill="#C8323F" /><circle cx="0" cy="-30" r="6" fill="#E8C8A8" /></g>,
    face: <path d="M86 118 Q100 128 114 118" stroke="#1E3A20" strokeWidth="3" fill="#C8323F" />,
  },
  // Basilic : roi des serpents, crête de coq et couronne d'or
  'ª': {
    body: '#6E8A2E', belly: '#D8E08A', head: '#7E9A3E', eye: '#E2422E',
    top: <><path d="M80 52 L86 34 L94 48 L100 30 L106 48 L114 34 L120 52Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" /><path d="M92 30 Q96 16 102 26 Q108 14 110 30" fill="#C8323F" /></>,
    back: <path d="M150 180 Q196 168 184 132 Q176 156 154 160 Q176 140 166 118" stroke="#5E7A1E" strokeWidth="14" fill="none" strokeLinecap="round" />,
    face: <><path d="M92 116 L100 124 L108 116Z" fill="#E2B84A" /><path d="M100 124 V132 M100 132 L96 136 M100 132 L104 136" stroke="#C8323F" strokeWidth="2" /></>,
  },
  // Trenti : petit lutin cantabre couvert de mousse et de feuilles
  '«': {
    body: '#5A7A3A', belly: '#8AAA5A', head: '#7A9A4A', eye: '#2A1A10',
    top: <g fill="#3E6A2A">{[[70, 62], [86, 46], [100, 40], [114, 46], [130, 62]].map(([x, y]) => <ellipse key={x} cx={x} cy={y} rx="12" ry="7" transform={`rotate(${(x - 100) / 2} ${x} ${y})`} />)}</g>,
    under: <path d="M78 112 Q100 150 122 112 Q110 126 100 126 Q90 126 78 112Z" fill="#4A6A2A" />,
    front: <g fill="#C8823A">{[[36, 140], [164, 136], [44, 170]].map(([x, y]) => <path key={x} d={`M${x} ${y} q6 -10 12 0 q-6 6 -12 0Z`} />)}</g>,
  },
  // Diaño burlón : diable farceur qui change de forme, cornes de bouc et sourire moqueur
  '»': {
    body: '#3A2A4A', belly: '#6A5A7A', head: '#B8323A', eye: '#F2D94E',
    top: <path d="M72 60 Q58 40 66 20 Q74 40 86 50 M128 60 Q142 40 134 20 Q126 40 114 50" stroke="#E8DCC0" strokeWidth="7" fill="none" strokeLinecap="round" />,
    face: <><path d="M82 114 Q100 132 118 114" stroke="#1F1F1F" strokeWidth="3" fill="#FFFFFF" /><path d="M96 134 Q100 150 104 134" fill="#3A2A2A" /></>,
    back: <path d="M150 160 Q186 170 180 130 L188 124 L178 122" stroke="#3A2A4A" strokeWidth="6" fill="none" strokeLinecap="round" />,
  },
  // Meiga : sorcière galicienne, foulard noir, chaudron de queimada aux flammes bleues
  '~': {
    body: '#2A2A3A', belly: '#4A4A5E', head: '#E8C8A8', eye: '#3A5A2A',
    top: <path d="M58 86 Q56 40 100 34 Q144 40 142 86 Q132 70 100 66 Q68 70 58 86Z" fill="#1F1F2A" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#6A2A3A" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(158 158)"><path d="M-18 -6 H18 Q16 16 0 18 Q-16 16 -18 -6Z" fill="#3A3A3A" /><path d="M-10 -8 Q-6 -24 0 -12 Q4 -26 10 -8" fill="#5A9AE2" opacity="0.85" /></g>,
  },
  // Urco : grand chien noir des côtes galiciennes, cornes de taureau, ruisselant d'eau de mer
  '€': {
    body: '#1F1F26', belly: '#3A3A44', head: '#2A2A32', eye: '#F2D94E',
    top: <path d="M70 62 Q48 52 44 30 Q60 44 80 50 M130 62 Q152 52 156 30 Q140 44 120 50" stroke="#E8DCC0" strokeWidth="7" fill="none" strokeLinecap="round" />,
    face: <><ellipse cx="100" cy="116" rx="17" ry="11" fill="#3A3A44" /><ellipse cx="100" cy="110" rx="6" ry="4" fill="#0F0F14" /></>,
    front: <g fill="#7AB8E2">{[[60, 186], [80, 192], [124, 192], [144, 186]].map(([x, y]) => <path key={x} d={`M${x} ${y - 8} Q${x + 3} ${y - 2} ${x} ${y} Q${x - 3} ${y - 2} ${x} ${y - 8}Z`} />)}</g>,
  },
  // ───── Gardiens hispano-américains (DELE B2 — la traversée des Amériques ; voyelles à tilde du guaraní) ─────
  // Guayota : démon guanche des volcans, corps de lave, cornes de basalte
  'ã': {
    body: '#3A2A2A', belly: '#E2622E', head: '#4A3030', eye: '#F2D94E',
    top: <path d="M74 58 Q62 36 72 20 Q78 38 88 48 M126 58 Q138 36 128 20 Q122 38 112 48" stroke="#2A1A1A" strokeWidth="7" fill="none" strokeLinecap="round" />,
    under: <g stroke="#E2862A" strokeWidth="2" fill="none">{[[70, 140, 82, 160], [130, 140, 118, 166], [100, 150, 104, 176]].map(([a, b, c, d]) => <path key={a} d={`M${a} ${b} L${c} ${d}`} />)}</g>,
    face: <path d="M86 118 Q100 128 114 118" stroke="#E2622E" strokeWidth="3" fill="none" />,
  },
  // Ciguapa : femme sauvage des Caraïbes, longue chevelure noire, pieds tournés vers l'arrière
  'ẽ': {
    body: '#A86A4A', belly: '#D89A72', head: '#C88A62', eye: '#2A1A10',
    back: <path d="M50 70 Q36 150 56 196 L144 196 Q164 150 150 70 Q100 30 50 70Z" fill="#1F1A1A" />,
    top: <path d="M60 86 Q58 40 100 36 Q142 40 140 86 Q124 64 100 62 Q76 64 60 86Z" fill="#1F1A1A" />,
    face: <path d="M90 118 Q100 124 110 118" stroke="#6A2A2A" strokeWidth="2.5" fill="none" />,
    front: <g fill="#A86A4A">{[78, 122].map((x) => <path key={x} d={`M${x - 10} 196 Q${x} 186 ${x + 10} 196 L${x + 14} 202 H${x - 6}Z`} transform={`scale(-1 1) translate(${-2 * x} 0)`} />)}</g>,
  },
  // Nahual : sorcier masqué qui se change en jaguar (oreilles et taches de jaguar)
  'ĩ': {
    body: '#C8923A', belly: '#F2D8A0', head: '#D8A24A', eye: '#2A1A10',
    top: <>{ear(70, false, '#C8923A', '#F2D8A0')}{ear(130, true, '#C8923A', '#F2D8A0')}</>,
    under: <g fill="#5A3A1A">{[[72, 140], [92, 156], [116, 146], [132, 164], [84, 176]].map(([x, y]) => <circle key={`${x}${y}`} cx={x} cy={y} r="4.5" />)}</g>,
    face: <><rect x="70" y="86" width="60" height="16" rx="6" fill="#3A8A7A" /><path d="M94 114 L100 120 L106 114Z" fill="#3A2A1A" /></>,
  },
  // Sombrerón : petit homme au chapeau immense et à la guitare
  'õ': {
    body: '#2A2A3A', belly: '#4A4A5E', head: '#C9A27A', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="56" rx="78" ry="14" fill="#1F1F2A" /><path d="M66 56 Q68 14 100 12 Q132 14 134 56Z" fill="#1F1F2A" /><rect x="66" y="44" width="68" height="6" fill="#C8323F" /></>,
    face: <path d="M88 116 Q100 126 112 116 M86 108 Q100 112 114 108" stroke="#2A1A10" strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(160 150) rotate(-30)"><ellipse cx="0" cy="8" rx="12" ry="14" fill="#C8823A" /><circle cx="0" cy="8" r="4" fill="#3A2A1A" /><rect x="-2" y="-30" width="4" height="26" fill="#7A4A2A" /></g>,
  },
  // Mohán : vieux sorcier du fleuve, longue barbe, pipe fumante
  'ũ': {
    body: '#3A5A4A', belly: '#6A8A6A', head: '#C9A27A', eye: '#2A1A10',
    top: <path d="M62 86 Q60 46 100 42 Q140 46 138 86 Q130 66 100 64 Q70 66 62 86Z" fill="#E8E8E8" />,
    under: <path d="M68 108 Q100 196 132 108 Q118 130 100 130 Q82 130 68 108Z" fill="#E8E8E8" />,
    front: <g transform="translate(124 120)"><path d="M0 0 L22 6" stroke="#5A3A24" strokeWidth="3" /><rect x="20" y="0" width="8" height="10" rx="2" fill="#5A3A24" /><g fill="#B8B8C0" opacity="0.8"><circle cx="26" cy="-6" r="4" /><circle cx="30" cy="-14" r="5" /></g></g>,
  },
  // Muki : gnome des mines andines, casque d'or, lampe
  'Ã': {
    body: '#8A5A3A', belly: '#C89A6A', head: '#D9A07A', eye: '#2A1A10',
    top: <><path d="M62 70 Q62 30 100 28 Q138 30 138 70Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="2" /><circle cx="100" cy="44" r="7" fill="#FFF6C8" stroke="#9A7A2A" strokeWidth="1.5" /></>,
    under: <path d="M72 110 Q100 160 128 110 Q114 126 100 126 Q86 126 72 110Z" fill="#E8E8E8" />,
    front: <g transform="translate(160 150)"><path d="M-6 0 L6 -18 L12 -14" stroke="#7A7A7A" strokeWidth="4" fill="none" /><path d="M8 -20 L22 -12 L14 -8Z" fill="#9A9A9A" /></g>,
  },
  // Caleuche : navire fantôme vivant, coque sombre, voiles lumineuses
  'Õ': {
    body: '#2A3A4A', belly: '#4A5A6A', head: '#3A4A5A', eye: '#F2F6FF',
    back: <g><path d="M100 14 V60 M36 30 V130 M164 30 V130" stroke="#1F2A3A" strokeWidth="4" /><path d="M36 34 L6 118 H36Z M164 34 L194 118 H164Z M100 16 L76 52 H100Z" fill="#D8E4F8" stroke="#7A8AA8" strokeWidth="2" /></g>,
    under: <g fill="#F2D94E">{[64, 84, 104, 124, 144].map((x) => <circle key={x} cx={x} cy={170} r="4" />)}</g>,
    face: <path d="M88 118 Q100 112 112 118" stroke="#E8F0FF" strokeWidth="2.5" fill="none" />,
  },
  // Pombero : petit homme velu des forêts, chapeau de paille, oiseaux autour
  'ỹ': {
    body: '#5A3A2A', belly: '#8A6A4A', head: '#7A5A3A', eye: '#F2D94E',
    top: <><ellipse cx="100" cy="54" rx="56" ry="10" fill="#E2C87A" /><path d="M72 54 Q74 30 100 28 Q126 30 128 54Z" fill="#E2C87A" /></>,
    under: <path d="M70 106 Q100 150 130 106 Q116 122 100 122 Q84 122 70 106Z" fill="#4A2A1A" />,
    front: <g>{[[36, 70, '#E2622E'], [168, 84, '#3A8AE2'], [40, 140, '#E2B84A']].map(([x, y, c]) => <g key={String(x)} transform={`translate(${x} ${y})`}><ellipse rx="9" ry="6" fill={String(c)} /><path d="M7 -2 L13 0 L7 2Z" fill="#E2B84A" /><circle cx="3" cy="-2" r="1.4" fill="#1F2433" /></g>)}</g>,
  },
  // ───── Gardiens de la Bibliothèque enchantée (DELE C1 — personnages des classiques espagnols ; signes typographiques) ─────
  // Lion du Cid : crinière fauve, couronne
  '§': {
    body: '#C8923A', belly: '#F2D8A0', head: '#D8A24A', eye: '#2A1A10',
    back: <g fill="#A8622A">{Array.from({ length: 12 }, (_, i) => i * 30).map((a) => <ellipse key={a} cx="100" cy="46" rx="14" ry="26" transform={`rotate(${a} 100 96)`} />)}</g>,
    top: <path d="M80 50 L86 34 L94 46 L100 30 L106 46 L114 34 L120 50Z" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="1.5" />,
    face: <><ellipse cx="100" cy="112" rx="14" ry="10" fill="#F2D8A0" /><path d="M94 106 L100 112 L106 106Z" fill="#5A3A24" /><path d="M100 112 V118 M92 120 Q100 124 108 120" stroke="#5A3A24" strokeWidth="2" fill="none" /></>,
  },
  // Célestine : vieille entremetteuse, mante noire, quenouille et fil rouge
  '¶': {
    body: '#3A2A3A', belly: '#5A4A5A', head: '#D8B898', eye: '#2A1A10',
    top: <path d="M56 92 Q52 40 100 34 Q148 40 144 92 Q132 66 100 62 Q68 66 56 92Z" fill="#2A1F2A" />,
    face: <><path d="M88 120 Q100 114 112 120" stroke="#6A3A2A" strokeWidth="2.5" fill="none" /><path d="M80 98 Q86 94 92 98 M108 98 Q114 94 120 98" stroke="#8A6A5A" strokeWidth="1.2" fill="none" /></>,
    front: <g transform="translate(160 140)"><path d="M0 -40 V40" stroke="#7A4A2A" strokeWidth="4" /><ellipse cx="0" cy="-30" rx="8" ry="12" fill="#E8DCC0" /><path d="M0 -20 Q-30 0 -60 10" stroke="#C8323F" strokeWidth="2" fill="none" /></g>,
  },
  // Aveugle du Lazarillo : yeux clos, bâton, cruche de vin
  '†': {
    body: '#6A5A4A', belly: '#9A8A6A', head: '#C9A27A', eye: '#C9A27A',
    top: <path d="M62 70 Q66 40 100 38 Q134 40 138 70 Q120 58 100 58 Q80 58 62 70Z" fill="#4A3A2A" />,
    under: <path d="M78 96 Q88 92 96 96 M104 96 Q112 92 122 96" stroke="#3A2A1A" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <><path d="M40 196 L56 80" stroke="#8A6A3A" strokeWidth="5" strokeLinecap="round" /><g transform="translate(160 156)"><path d="M-10 -14 Q-12 6 0 10 Q12 6 10 -14Z" fill="#B8562E" /><rect x="-4" y="-20" width="8" height="7" fill="#9A4A2A" /></g></>,
  },
  // Segismundo : prince sauvage vêtu de peaux, chaînes aux poignets
  '‡': {
    body: '#8A6A4A', belly: '#B89A6A', head: '#D9A07A', eye: '#2A1A10',
    top: <path d="M58 86 Q54 34 100 30 Q146 34 142 86 Q134 56 120 60 Q110 44 100 54 Q90 44 80 60 Q66 56 58 86Z" fill="#3A2A1A" />,
    under: <path d="M66 140 Q100 170 134 140 L140 160 Q100 186 60 160Z" fill="#6A4A2A" />,
    front: <g fill="none" stroke="#6A6A6A" strokeWidth="3">{[[44, 150], [56, 160], [68, 168]].map(([x, y]) => <ellipse key={x} cx={x} cy={y} rx="6" ry="4" />)}{[[156, 150], [144, 160], [132, 168]].map(([x, y]) => <ellipse key={x} cx={x} cy={y} rx="6" ry="4" />)}</g>,
  },
  // Licencié de verre : corps translucide, reflets
  '°': {
    body: '#BFE0F0', belly: '#E8F6FC', head: '#CFE8F4', eye: '#2A4A6A',
    top: <path d="M70 60 Q74 40 100 38 Q126 40 130 60" stroke="#7AA8C8" strokeWidth="3" fill="none" />,
    under: <g stroke="#FFFFFF" strokeWidth="4" strokeLinecap="round" fill="none"><path d="M70 130 Q74 120 80 116" /><path d="M120 76 Q126 72 130 74" /></g>,
    face: <path d="M90 118 Q100 124 110 118" stroke="#2A4A6A" strokeWidth="2.5" fill="none" />,
  },
  // Commandeur : statue de pierre en armure, épée
  '¤': {
    body: '#9A9A96', belly: '#B8B8B4', head: '#A8A8A4', eye: '#F2F2EE',
    top: <><path d="M64 80 Q62 36 100 34 Q138 36 136 80Z" fill="#8A8A86" /><path d="M100 34 V20 M94 24 H106" stroke="#7A7A76" strokeWidth="4" /></>,
    under: <path d="M70 140 H130 M100 126 V160" stroke="#7A7A76" strokeWidth="3" />,
    front: <path d="M162 190 L170 80 M160 100 H180" stroke="#7A7A76" strokeWidth="5" strokeLinecap="round" />,
  },
  // Dame aux yeux verts : chevelure d'eau, yeux d'émeraude
  '‰': {
    body: '#5A9AA8', belly: '#BFE0E8', head: '#E8D0C0', eye: '#2EA86A',
    back: <path d="M48 70 Q30 150 50 196 Q70 180 80 196 Q90 180 100 196 Q110 180 120 196 Q130 180 150 196 Q170 150 152 70 Q100 30 48 70Z" fill="#3A7A8A" opacity="0.85" />,
    top: <path d="M60 86 Q58 40 100 36 Q142 40 140 86 Q124 64 100 62 Q76 64 60 86Z" fill="#3A7A8A" />,
    face: <path d="M92 118 Q100 122 108 118" stroke="#8A4A5A" strokeWidth="2.5" fill="none" />,
    front: <g fill="#7AC8E2">{[[40, 120], [164, 132], [52, 160]].map(([x, y]) => <path key={x} d={`M${x} ${y - 8} Q${x + 4} ${y - 2} ${x} ${y} Q${x - 4} ${y - 2} ${x} ${y - 8}Z`} />)}</g>,
  },
  // Spectre de Salamanque : dame voilée de blanc, visage pâle
  '¬': {
    body: '#E8E8F0', belly: '#F6F6FA', head: '#DADAE6', eye: '#3A3A4A',
    back: <path d="M44 196 Q40 110 60 70 Q100 20 140 70 Q160 110 156 196 Q140 184 128 196 Q114 184 100 196 Q86 184 72 196 Q58 184 44 196Z" fill="#F2F2F8" stroke="#C8C8D8" strokeWidth="2" />,
    top: <path d="M58 90 Q56 40 100 34 Q144 40 142 90 Q130 70 100 68 Q70 70 58 90Z" fill="#F6F6FA" stroke="#C8C8D8" strokeWidth="2" />,
    face: <path d="M92 120 Q100 116 108 120" stroke="#5A5A6A" strokeWidth="2" fill="none" />,
  },
  // ───── Gardiens du Rayon secret (DELE C2 — personnages des classiques d'Espagne et d'Amérique ; fleurons typographiques) ─────
  // Dixième Muse (Sor Juana) : habit blanc, voile noir, grand médaillon sur la poitrine
  '❦': {
    body: '#F2EEE6', belly: '#E6DFD2', head: '#E8C8A8', eye: '#2A1A10',
    back: <path d="M52 92 Q44 150 54 196 H146 Q156 150 148 92 Q100 64 52 92Z" fill="#1F1A22" />,
    top: <><path d="M56 96 Q52 38 100 32 Q148 38 144 96 Q138 70 100 64 Q62 70 56 96Z" fill="#1F1A22" /><path d="M66 92 Q66 60 100 56 Q134 60 134 92 Q120 78 100 76 Q80 78 66 92Z" fill="#FFFFFF" /></>,
    face: <path d="M92 120 Q100 124 108 120" stroke="#8A4A3A" strokeWidth="2" fill="none" />,
    front: <><circle cx="100" cy="152" r="17" fill="#E2B84A" stroke="#9A7A2A" strokeWidth="2" /><circle cx="100" cy="152" r="12" fill="#7A9AC8" /><path d="M160 190 L176 120 Q180 112 178 124 L166 190Z" fill="#FFFFFF" stroke="#B9AE98" strokeWidth="1" /></>,
  },
  // Cygne de Darío : plumes blanches, grandes ailes, bec orange, aigrette bleue (Azul…)
  '❧': {
    body: '#FAFAF6', belly: '#FFFFFF', head: '#F6F6F2', eye: '#1A1A22',
    back: <g fill="#ECECE6" stroke="#C8C8C0" strokeWidth="1.5"><path d="M60 120 Q14 96 20 60 Q50 80 70 108Z" /><path d="M140 120 Q186 96 180 60 Q150 80 130 108Z" /></g>,
    top: <path d="M92 44 Q100 22 108 44 Q100 36 92 44Z" fill="#3A6AB8" />,
    face: <path d="M90 112 L100 128 L110 112Z" fill="#E2902A" stroke="#A85A1A" strokeWidth="1.2" />,
  },
  // Souris de fray Martín : pelage gris, grandes oreilles roses, moustaches, longue queue
  '☙': {
    body: '#9A9AA4', belly: '#C8C8D0', head: '#A8A8B2', eye: '#1A1A22',
    back: <path d="M150 170 Q186 168 182 132 Q178 108 192 96" stroke="#C88A9A" strokeWidth="4" fill="none" strokeLinecap="round" />,
    top: <g><circle cx="66" cy="58" r="22" fill="#A8A8B2" /><circle cx="66" cy="58" r="14" fill="#E8B0BA" /><circle cx="134" cy="58" r="22" fill="#A8A8B2" /><circle cx="134" cy="58" r="14" fill="#E8B0BA" /></g>,
    face: <><circle cx="100" cy="114" r="5" fill="#E88A9A" /><path d="M94 116 L66 110 M94 118 L66 122 M106 116 L134 110 M106 118 L134 122" stroke="#5A5A62" strokeWidth="1.2" /></>,
  },
  // Miroir déformant : cadre doré, reflet argenté ondulé
  '⁂': {
    body: '#C8D4DE', belly: '#E4ECF2', head: '#D2DCE4', eye: '#3A2A4A',
    back: <rect x="34" y="28" width="132" height="168" rx="40" fill="#8A5A2A" stroke="#E2B84A" strokeWidth="4" />,
    top: <path d="M70 50 Q100 24 130 50 Q118 40 100 40 Q82 40 70 50Z" fill="#E2B84A" />,
    under: <g stroke="#FFFFFF" strokeWidth="3" fill="none" opacity="0.8"><path d="M64 140 Q82 128 100 140 T136 140" /><path d="M70 160 Q86 150 100 160 T130 160" /></g>,
    face: <path d="M86 118 Q94 128 100 116 Q106 128 114 118" stroke="#6A3A5A" strokeWidth="2.5" fill="none" />,
  },
  // Martín Fierro : chapeau de gaucho, moustache, poncho, guitare
  '✦': {
    body: '#8A3A2A', belly: '#B8562E', head: '#C99A70', eye: '#2A1A10',
    top: <><ellipse cx="100" cy="64" rx="56" ry="10" fill="#2A2420" /><path d="M72 62 Q74 36 100 34 Q126 36 128 62Z" fill="#2A2420" /></>,
    under: <path d="M56 136 L100 180 L144 136 L150 150 L100 196 L50 150Z" fill="#E2B84A" opacity="0.9" />,
    face: <path d="M84 116 Q92 110 100 116 Q108 110 116 116 Q108 122 100 118 Q92 122 84 116Z" fill="#3A2A1A" />,
    front: <g transform="translate(160 150) rotate(-25)"><circle cx="0" cy="10" r="13" fill="#C8823A" /><circle cx="0" cy="-6" r="10" fill="#C8823A" /><circle cx="0" cy="2" r="3.5" fill="#3A2414" /><rect x="-2.5" y="-48" width="5" height="40" fill="#7A4A2A" /></g>,
  },
  // Tortue géante de Quiroga : carapace à écailles, lianes, regard patient
  '✿': {
    body: '#6A7A3A', belly: '#C8C08A', head: '#8A9A5A', eye: '#2A2A1A',
    back: <g><path d="M30 170 Q24 76 100 70 Q176 76 170 170Z" fill="#5A6A2A" stroke="#3A4A1A" strokeWidth="3" />{[[70, 120], [100, 104], [130, 120], [84, 150], [116, 150]].map(([x, y]) => <path key={`${x}-${y}`} d={`M${x} ${y - 14} L${x + 12} ${y - 6} L${x + 12} ${y + 8} L${x} ${y + 14} L${x - 12} ${y + 8} L${x - 12} ${y - 6}Z`} fill="#7A8A3A" stroke="#3A4A1A" strokeWidth="2" />)}</g>,
    top: <path d="M60 60 Q80 40 100 52 Q120 40 140 56" stroke="#2E7A3A" strokeWidth="4" fill="none" strokeLinecap="round" />,
    face: <path d="M90 120 Q100 126 110 120" stroke="#3A4A1A" strokeWidth="2.5" fill="none" />,
  },
  // Augusto dans le brouillard : chapeau melon, parapluie, volutes de brume
  '◊': {
    body: '#5A6470', belly: '#8A949E', head: '#D8C0A8', eye: '#2A2A3A',
    back: <g stroke="#DCE2E8" strokeWidth="8" fill="none" strokeLinecap="round" opacity="0.7"><path d="M20 120 Q50 108 80 120" /><path d="M120 176 Q150 164 184 176" /><path d="M14 176 Q40 166 64 176" /></g>,
    top: <><ellipse cx="100" cy="62" rx="40" ry="7" fill="#1F2228" /><path d="M76 60 Q76 32 100 32 Q124 32 124 60Z" fill="#1F2228" /></>,
    face: <path d="M92 120 L108 120" stroke="#6A4A3A" strokeWidth="2.5" strokeLinecap="round" />,
    front: <g transform="translate(164 120)"><path d="M-28 0 Q0 -34 28 0 Q20 -6 14 0 Q7 -6 0 0 Q-7 -6 -14 0 Q-20 -6 -28 0Z" fill="#2A2A32" /><path d="M0 0 V54 Q0 62 -8 60" stroke="#3A2A1A" strokeWidth="3" fill="none" /></g>,
  },
  // Manuscrit de Benengeli : parchemin, turban, lignes d'écriture arabe, calame
  '✧': {
    body: '#E6D4A8', belly: '#F2E6C6', head: '#C9A27A', eye: '#2A1A10',
    top: <path d="M58 82 Q54 40 100 36 Q146 40 142 82 Q128 70 100 70 Q72 70 58 82Z M100 36 Q112 46 100 58 Q88 46 100 36Z" fill="#F6F1E6" stroke="#B89A6A" strokeWidth="2" />,
    under: <g stroke="#5A3A2A" strokeWidth="2" fill="none">{[138, 152, 166].map((y) => <path key={y} d={`M128 ${y} Q120 ${y - 4} 112 ${y} T96 ${y} T80 ${y} T70 ${y}`} />)}</g>,
    face: <path d="M90 120 Q100 126 110 120" stroke="#6A3A2A" strokeWidth="2" fill="none" />,
    front: <path d="M168 186 L178 110 L182 112 L172 186Z" fill="#7A4A2A" />,
  },
  // ───── Gardiens anglais (C1 — îles du Nord) ─────
  // Nuckelavee : démon marin sans peau, rouge vif, veines jaunes, un seul œil
  n: {
    body: '#B8322E', belly: '#E26A5A', head: '#C8423A', eye: '#F2D94E',
    back: <path d="M40 120 Q10 160 30 196 M160 120 Q190 160 170 196" stroke="#8E1B26" strokeWidth="12" fill="none" strokeLinecap="round" />,
    under: <path d="M70 140 Q80 120 90 140 M110 140 Q120 120 130 140 M84 170 Q100 150 116 170" stroke="#F2D94E" strokeWidth="2" fill="none" />,
    face: <path d="M84 116 Q100 126 116 116" stroke="#5A1A10" strokeWidth="3" fill="none" />,
    front: <path d="M20 190 Q40 180 60 190 T100 190 T140 190 T180 190" stroke="#5E8FA0" strokeWidth="4" fill="none" strokeLinecap="round" />,
  },
  // Hommes bleus du Minch : peau bleue, cheveux d'écume, vagues
  p: {
    body: '#2E5A9A', belly: '#6A9AD8', head: '#4A7AC0', eye: '#F4F1EA',
    top: <path d="M58 72 q4 -28 18 -30 q6 -14 16 -6 q10 -14 20 0 q14 -8 16 8 q14 4 14 28" fill="#E8F2F8" />,
    face: <path d="M82 114 Q100 128 118 114" stroke="#0E2A5A" strokeWidth="3" fill="none" />,
    front: <path d="M14 182 Q34 166 54 182 T94 182 T134 182 T174 182 T194 182" stroke="#E8F2F8" strokeWidth="5" fill="none" strokeLinecap="round" />,
  },
  // Wulver : homme à tête de loup, pelage brun, poisson
  g: {
    body: '#6A5A4A', belly: '#B8A890', head: '#7A6A58', eye: '#F2D94E',
    top: <>{ear(58, false, '#5A4A3A', '#B8A890')}{ear(142, true, '#5A4A3A', '#B8A890')}</>,
    face: <><ellipse cx="100" cy="114" rx="16" ry="10" fill="#9A8A74" /><ellipse cx="100" cy="108" rx="5" ry="3.5" fill={INK} /></>,
    front: <g transform="translate(152 158)"><path d="M-18 0 Q-6 -10 10 0 Q-6 10 -18 0Z" fill="#9AB8C8" /><path d="M10 0 L20 -8 L20 8Z" fill="#9AB8C8" /></g>,
  },
  // Gwrach y Rhibyn : sorcière galloise aux ailes de cuir
  r: {
    body: '#4A4458', belly: '#8A84A0', head: '#B8B0A8', eye: '#E2483B',
    back: <><path d="M58 110 Q6 80 18 160 Q28 130 44 150 Q50 128 62 146Z" fill="#2A2434" /><path d="M142 110 Q194 80 182 160 Q172 130 156 150 Q150 128 138 146Z" fill="#2A2434" /></>,
    top: <path d="M56 82 Q52 32 100 28 Q148 32 144 82 Q140 54 100 52 Q60 54 56 82Z" fill="#D8D4CC" />,
    face: <path d="M86 116 l5 4 l5 -4 l5 4 l5 -4 l5 4" stroke={INK} strokeWidth="2.5" fill="none" />,
  },
  // Cailleach : vieille déesse de l'hiver, voile bleu, marteau
  c: {
    body: '#3E5A7A', belly: '#9AB8D8', head: '#D8D0C8', eye: '#2A3A5A',
    top: <path d="M54 90 Q52 26 100 22 Q148 26 146 90 Q140 50 100 48 Q60 50 54 90Z" fill="#DDEFF5" stroke="#9CC6D1" strokeWidth="2" />,
    face: <path d="M86 118 Q100 112 114 118" stroke={INK} strokeWidth="2.5" fill="none" />,
    front: <g transform="translate(160 146)"><path d="M0 44 V-30" stroke="#6A4428" strokeWidth="5" /><rect x="-14" y="-44" width="28" height="16" rx="3" fill="#8A8E96" /></g>,
  },
  // Hob : petit esprit domestique poilu, jatte de crème
  e: {
    body: '#8A6A48', belly: '#C8A87A', head: '#9A7A56', eye: INK,
    top: <path d="M60 74 q-4 -20 10 -26 q4 -14 16 -8 q10 -12 22 0 q12 -6 18 8 q14 6 10 26" fill="#6A4E34" />,
    face: <><ellipse cx="100" cy="110" rx="6" ry="4" fill="#C87A5A" /><path d="M88 120 Q100 128 112 120" stroke={INK} strokeWidth="2.5" fill="none" /></>,
    front: <g transform="translate(100 176)"><path d="M-22 -6 H22 Q20 10 0 12 Q-20 10 -22 -6Z" fill="#E8D8B8" stroke="#A8987A" strokeWidth="2" /><ellipse cx="0" cy="-6" rx="22" ry="5" fill="#FBF8F1" /></g>,
  },
  // Morgawr : serpent de mer de Cornouailles, bosses, long cou
  s: {
    body: '#3E6A5E', belly: '#8FBFA8', head: '#4E7F70', eye: '#F2D94E',
    back: <>{[[28, 176], [172, 176]].map(([cx, cy]) => <path key={cx} d={`M${cx - 18} ${cy} Q${cx} ${cy - 30} ${cx + 18} ${cy}`} fill="#3E6A5E" />)}</>,
    top: <path d="M80 50 l6 -10 l6 8 l8 -12 l8 12 l6 -8 l6 10" stroke="#2E5A4E" strokeWidth="4" fill="none" />,
    front: <path d="M10 190 Q30 180 50 190 T90 190 T130 190 T170 190 T200 190" stroke="#5E9FC4" strokeWidth="4" fill="none" strokeLinecap="round" />,
  },
  // La Dame du Lac : robe d'eau, Excalibur
  a: {
    body: '#4A7AA8', belly: '#A8CCE8', head: '#EAD8C8', eye: '#2E4A6A',
    top: <path d="M56 86 Q54 26 100 22 Q146 26 144 86 Q138 50 100 48 Q62 50 56 86Z" fill="#3A2E28" />,
    back: <path d="M50 100 Q24 160 40 196 L160 196 Q176 160 150 100Z" fill="#7FB8D8" opacity={0.7} />,
    front: <g transform="translate(160 150)"><path d="M0 40 V-46" stroke="#D8E0E8" strokeWidth="5" /><path d="M-10 26 H10" stroke="#C9A24A" strokeWidth="5" /><circle cy="34" r="3" fill="#C9A24A" /></g>,
  },
  // ───── Gardiens anglais (B2 — Marches galloises) ─────
  // Barghest : chien-gobelin noir aux yeux de braise
  b: {
    body: '#1A1A20', belly: '#2E2E36', head: '#22222A', eye: '#F2482B',
    top: <path d="M58 70 Q44 40 62 30 Q70 50 80 58 M142 70 Q156 40 138 30 Q130 50 120 58" fill="#1A1A20" stroke="#1A1A20" strokeWidth="4" />,
    face: <><ellipse cx="100" cy="112" rx="14" ry="8" fill="#0E0E12" /><path d="M90 122 l4 6 l4 -6 M102 122 l4 6 l4 -6" stroke="#F6F3EC" strokeWidth="2" fill="none" /></>,
    back: <path d="M30 170 Q60 150 50 190 M170 170 Q140 150 150 190" stroke="#4A4A58" strokeWidth="6" fill="none" opacity={0.6} strokeLinecap="round" />,
  },
  // Spring-heeled Jack : cape noire, haut-de-forme, bottes à ressorts
  Z: {
    body: '#22222E', belly: '#4A4A5E', head: '#D8D0C0', eye: '#E2483B',
    top: <><rect x="72" y="16" width="56" height="34" fill="#1A1A20" /><rect x="60" y="48" width="80" height="8" rx="2" fill="#1A1A20" /></>,
    back: <path d="M54 80 Q20 150 34 196 L166 196 Q180 150 146 80Z" fill="#5A1A22" />,
    front: <>{[70, 130].map((x) => <path key={x} d={`M${x - 8} 186 l16 -6 l-16 -6 l16 -6`} stroke="#9AA0A8" strokeWidth="3" fill="none" />)}</>,
  },
  // Grindylow : démon aquatique vert, longs bras, nénuphars
  I: {
    body: '#3E6E52', belly: '#7FAF8E', head: '#4E8A62', eye: '#F2D94E',
    back: <path d="M50 110 Q10 150 30 190 M150 110 Q190 150 170 190" stroke="#2E5A40" strokeWidth="10" fill="none" strokeLinecap="round" />,
    top: <path d="M70 52 l6 -14 l6 12 l8 -16 l8 16 l8 -16 l8 16 l6 -12 l6 14" stroke="#2E5A40" strokeWidth="4" fill="none" />,
    face: <path d="M84 114 l6 8 l6 -8 l6 8 l6 -8 l6 8" stroke="#F6F3EC" strokeWidth="2.5" fill="none" />,
    front: <>{[[46, 190], [154, 192]].map(([cx, cy]) => <g key={cx}><ellipse cx={cx} cy={cy} rx="14" ry="5" fill="#6DA84E" /><circle cx={cx} cy={cy - 4} r="4" fill="#F2A7BB" /></g>)}</>,
  },
  // Coblynau : petits lutins des mines, hirsutes, outil cassé
  h: {
    body: '#6A5A48', belly: '#A8987A', head: '#7A6A56', eye: '#F2D94E',
    top: <path d="M58 70 q-6 -24 12 -30 q2 -16 18 -12 q8 -16 24 -4 q16 -10 22 8 q16 4 10 30" fill="#4A3E30" />,
    face: <path d="M84 116 Q100 104 116 116" stroke={INK} strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(150 166) rotate(20)"><path d="M-12 -12 H12 V12 H-12Z" fill="#C9C4BA" stroke="#8A8478" strokeWidth="2" /><path d="M-12 -12 L4 2 L-2 12" stroke="#5A564C" strokeWidth="2" fill="none" /></g>,
  },
  // Selkie : mi-femme mi-phoque, peau de phoque grise, vagues
  f: {
    body: '#7A8A96', belly: '#C9D4DC', head: '#E8D2BE', eye: '#3A5A7A',
    top: <path d="M56 84 Q56 26 100 24 Q144 26 144 84 Q140 50 100 46 Q60 50 56 84Z" fill="#2E3A4A" />,
    back: <path d="M48 96 Q20 160 52 194 L148 194 Q180 160 152 96Z" fill="#5A6A78" />,
    front: <path d="M30 186 Q46 176 62 186 T94 186 T126 186 T158 186" stroke="#7FC4D9" strokeWidth="4" fill="none" strokeLinecap="round" />,
  },
  // Bean Nighe : lavandière des Highlands, linge blanc, eau du gué
  m: {
    body: '#3E5A4A', belly: '#7F9A88', head: '#D8C8B0', eye: '#2A3A30',
    top: <path d="M58 80 Q58 30 100 26 Q142 30 142 80 Q130 60 100 58 Q70 60 58 80Z" fill="#7A7A7A" />,
    face: <path d="M88 116 H112" stroke={INK} strokeWidth="2.5" strokeLinecap="round" />,
    front: <g transform="translate(100 176)"><path d="M-30 0 Q-10 -12 10 0 Q24 8 30 0" fill="#F4F1EA" stroke="#C9C4BA" strokeWidth="2" /><path d="M-44 12 Q-20 4 0 12 T44 12" stroke="#7FC4D9" strokeWidth="3" fill="none" /></g>,
  },
  // Gwyn ap Nudd : roi de l'Autre Monde, bois de cerf, cor de chasse
  d: {
    body: '#2E3A5A', belly: '#6A7AA0', head: '#D8D0E0', eye: '#7FD9E2',
    top: <path d="M74 52 L66 24 L58 30 M66 24 L70 12 M126 52 L134 24 L142 30 M134 24 L130 12" stroke="#C9B89A" strokeWidth="5" fill="none" strokeLinecap="round" />,
    back: <path d="M54 96 Q18 150 36 194 L164 194 Q182 150 146 96Z" fill="#1E2640" />,
    front: <g transform="translate(152 150)"><path d="M-14 -10 Q10 -16 16 6 L8 10 Q4 -4 -12 -2Z" fill="#E2D2A8" stroke="#A8987A" strokeWidth="2" /></g>,
  },
  // Mordred : chevalier félon, armure noire, couronne volée, épée
  k: {
    body: '#2A2A34', belly: '#5A5A6A', head: '#D8C8B8', eye: '#5A1A22',
    top: <><path d="M60 78 Q58 30 100 26 Q142 30 140 78 Q124 56 100 56 Q76 56 60 78Z" fill="#3A2A20" /><path d="M72 36 L78 20 L88 32 L100 16 L112 32 L122 20 L128 36Z" fill="#C9A24A" stroke="#8C6A2A" strokeWidth="2" /></>,
    face: <path d="M86 118 Q100 112 114 118" stroke="#5A1A22" strokeWidth="3" fill="none" strokeLinecap="round" />,
    back: <path d="M52 92 Q22 150 36 196 L164 196 Q178 150 148 92Z" fill="#5A1A22" />,
    front: <g transform="translate(158 144)"><path d="M0 44 V-40" stroke="#A8B4C0" strokeWidth="5" /><path d="M-10 30 H10" stroke="#2A2A34" strokeWidth="5" /></g>,
  },
  // ───── Gardiens anglais (B1 — côtes de Cornouailles) ─────
  // L'Afanc : monstre du lac, castor-crocodile écailleux, vagues
  A: {
    body: '#3E6A6E', belly: '#8FBFB8', head: '#5E8F88', eye: '#F2D94E',
    back: <path d="M52 150 Q10 170 30 196 Q60 188 70 170Z" fill="#2E4F52" />,
    top: <path d="M66 60 l8 -16 l8 14 l8 -16 l8 14 l8 -16 l8 14 l8 -16 l6 18" stroke="#2E4F52" strokeWidth="5" fill="none" strokeLinejoin="round" />,
    face: <path d="M84 114 l6 6 l6 -6 l6 6 l6 -6 l6 6" stroke="#F6F3EC" strokeWidth="3" fill="none" />,
    front: <path d="M20 186 Q40 174 60 186 T100 186 T140 186 T180 186" stroke="#7FC4D9" strokeWidth="5" fill="none" strokeLinecap="round" />,
  },
  // Cait Sìth : grand chat noir à tache blanche sur la poitrine
  C: {
    body: '#1E1E26', belly: '#F4F1EA', head: '#26262F', eye: '#7FD957',
    top: <>{ear(58, false, '#26262F', '#5A4A5A')}{ear(142, true, '#26262F', '#5A4A5A')}</>,
    face: <><path d="M94 104 L106 104 L100 110Z" fill="#E28A9A" /><path d="M70 108 H50 M70 114 H52 M130 108 H150 M130 114 H148" stroke="#C9C4BA" strokeWidth="2" /></>,
    back: <path d="M150 170 Q196 150 180 100" stroke="#1E1E26" strokeWidth="12" fill="none" strokeLinecap="round" />,
  },
  // Le ver de Lambton : serpent géant enroulé, écailles, puits
  L: {
    body: '#6A7A3A', belly: '#C9C98A', head: '#7F8F48', eye: '#E2483B',
    back: <><path d="M30 160 Q20 110 60 104 M170 160 Q180 110 140 104" stroke="#55652E" strokeWidth="22" fill="none" strokeLinecap="round" /></>,
    face: <path d="M96 116 v12 l-5 6 M104 116 v12 l5 6" stroke="#C8323F" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(100 182)"><rect x="-26" y="-8" width="52" height="16" rx="3" fill="#8A8478" stroke="#5A564C" strokeWidth="2" /><path d="M-26 0 H26 M-10 -8 V8 M10 -8 V8" stroke="#5A564C" strokeWidth="2" /></g>,
  },
  // Tom Tit Tot : petit diable noir à longue queue, rouet
  T: {
    body: '#2A2228', belly: '#6A5A60', head: '#3A2E34', eye: '#F2A23B',
    top: <path d="M66 58 Q60 34 74 26 Q72 44 80 52 M134 58 Q140 34 126 26 Q128 44 120 52" stroke="#1A1418" strokeWidth="7" fill="none" strokeLinecap="round" />,
    face: <path d="M82 112 Q100 126 118 112" stroke="#F2A23B" strokeWidth="3" fill="none" strokeLinecap="round" />,
    back: <path d="M140 170 Q190 170 178 120 l8 -6 l-14 0Z" stroke="#1A1418" strokeWidth="5" fill="#1A1418" />,
    front: <g transform="translate(152 158)"><circle r="18" fill="none" stroke="#8C6A2A" strokeWidth="4" />{[0, 60, 120].map((a) => <path key={a} d="M-18 0 H18" stroke="#8C6A2A" strokeWidth="2" transform={`rotate(${a})`} />)}</g>,
  },
  // La Licorne d'Écosse : blanche, corne dorée, crinière, chaîne d'or
  U: {
    body: '#F4F1EA', belly: '#FFFFFF', head: '#FBF8F1', eye: '#3A4E8F',
    top: <><path d="M92 46 L100 6 L108 46Z" fill="#E2B84A" stroke="#B08A2A" strokeWidth="2" /><path d="M58 72 Q50 40 80 36 Q66 56 70 72Z" fill="#B9C9E8" /></>,
    face: <><ellipse cx="92" cy="112" rx="3" ry="2" fill="#B8A8A0" /><ellipse cx="108" cy="112" rx="3" ry="2" fill="#B8A8A0" /></>,
    front: <path d="M56 166 q8 -8 16 0 q8 8 16 0 q8 -8 16 0 q8 8 16 0 q8 -8 16 0" stroke="#E2B84A" strokeWidth="4" fill="none" />,
  },
  // L'Homme-hibou : plumes grises, aigrettes, grands yeux rouges, bec
  O: {
    body: '#7A7468', belly: '#C9C0AE', head: '#8A8478', eye: '#E2483B',
    top: <path d="M62 60 L58 26 L82 50 M138 60 L142 26 L118 50" stroke="#4A463E" strokeWidth="6" fill="#4A463E" strokeLinejoin="round" />,
    under: <><circle cx="80" cy="88" r="15" fill="#F2E9D0" /><circle cx="120" cy="88" r="15" fill="#F2E9D0" /></>,
    face: <path d="M92 102 L108 102 L100 120Z" fill="#2A2A2A" />,
    back: <><path d="M58 110 Q6 90 20 160 Q40 140 62 150Z" fill="#5A564C" /><path d="M142 110 Q194 90 180 160 Q160 140 138 150Z" fill="#5A564C" /></>,
  },
  // Les dragons de Vortigern : rouge et blanc, tour qui tremble
  V: {
    body: '#B8322E', belly: '#F2E9E0', head: '#C84A3E', eye: '#F2D94E',
    back: <><path d="M58 110 Q8 70 24 150 Q42 130 62 146Z" fill="#F4F1EA" stroke="#B9B1A0" strokeWidth="2" /><path d="M142 110 Q192 70 176 150 Q158 130 138 146Z" fill="#8E1B26" /></>,
    top: <path d="M74 52 L68 28 L86 46 M126 52 L132 28 L114 46" stroke="#F2E9E0" strokeWidth="6" fill="none" strokeLinecap="round" />,
    face: <path d="M90 110 Q100 116 110 110 M94 100 h2 M104 100 h2" stroke="#5A1A10" strokeWidth="3" fill="none" />,
    front: <g transform="translate(152 150)"><rect x="-12" y="-26" width="24" height="50" fill="#8A8478" stroke="#5A564C" strokeWidth="2" /><path d="M-12 -26 v-6 h6 v6 h6 v-6 h6 v6 h6 v-6" stroke="#5A564C" strokeWidth="2" fill="#8A8478" /></g>,
  },
  // Y Brenin Llwyd, le roi gris : vieillard de brume, couronne de givre
  Y: {
    body: '#8E96A0', belly: '#C9D0D8', head: '#B9C0C8', eye: '#3A4A5A',
    back: <><circle cx="40" cy="160" r="26" fill="#D8DEE4" opacity={0.8} /><circle cx="164" cy="164" r="30" fill="#D8DEE4" opacity={0.8} /><circle cx="100" cy="190" r="24" fill="#E4E8EC" opacity={0.8} /></>,
    top: <path d="M70 52 L74 30 L86 44 L100 24 L114 44 L126 30 L130 52Z" fill="#DDEFF5" stroke="#9CC6D1" strokeWidth="2" />,
    face: <path d="M74 112 Q100 160 126 112 Q112 124 100 122 Q88 124 74 112Z" fill="#E4E8EC" stroke="#B9C0C8" strokeWidth="2" />,
  },
  // ───── Gardiens anglais (A2 — terres de Logres) ─────
  // Redcap : lutin trapu au bonnet rouge, bottes de fer, pique
  R: {
    body: '#6E6A5E', belly: '#B9B19A', head: '#C9A882', eye: '#E2483B',
    top: <path d="M58 72 Q58 22 104 14 Q112 30 146 40 Q130 46 142 72Z" fill="#C8323F" />,
    face: <path d="M86 116 l6 -6 l6 6 l6 -6 l6 6 l6 -6" stroke="#F6F3EC" strokeWidth="3" fill="none" />,
    front: <g transform="translate(160 150)"><path d="M0 40 V-46" stroke="#6A4428" strokeWidth="5" /><path d="M-6 -46 L0 -64 L6 -46Z" fill="#9AA0A8" /></g>,
  },
  // Jenny Greenteeth : sorcière des étangs, cheveux d'algues, dents vertes, lentilles d'eau
  J: {
    body: '#4E7F5E', belly: '#9CC4A2', head: '#8FB89A', eye: '#F2D94E',
    back: <path d="M48 90 Q30 150 50 186 M152 90 Q170 150 150 186 M60 80 Q44 130 64 176 M140 80 Q156 130 136 176" stroke="#2F6B3E" strokeWidth="8" fill="none" strokeLinecap="round" />,
    top: <path d="M56 80 Q60 30 100 26 Q140 30 144 80 Q130 56 100 54 Q70 56 56 80Z" fill="#2F6B3E" />,
    face: <path d="M84 112 Q100 122 116 112 M88 113 v6 M96 115 v7 M104 115 v7 M112 113 v6" stroke="#3E8E3A" strokeWidth="3" fill="none" />,
    front: <>{[[40, 186], [70, 192], [150, 188], [176, 182]].map(([cx, cy]) => <ellipse key={cx} cx={cx} cy={cy} rx="9" ry="4" fill="#7FB84E" />)}</>,
  },
  // Morgane la fée : couronne, longs cheveux noirs, miroir magique
  M: {
    body: '#5A3E7A', belly: '#B9A2D6', head: '#EAD2C0', eye: '#3E2A5E',
    back: <path d="M54 70 Q30 140 56 180 L144 180 Q170 140 146 70Z" fill="#1F1A2E" />,
    top: <path d="M70 46 L76 26 L88 40 L100 20 L112 40 L124 26 L130 46Z" fill="#E2B84A" stroke="#B08A2A" strokeWidth="2" />,
    front: <g transform="translate(154 146)"><ellipse rx="14" ry="18" fill="#BFD6E8" stroke="#E2B84A" strokeWidth="4" /><path d="M0 18 V36" stroke="#E2B84A" strokeWidth="5" /><path d="M-6 -6 L4 4" stroke="#FFFFFF" strokeWidth="2" /></g>,
  },
  // Bête glatissante : corps tacheté de léopard, tête de serpent, queue de lion
  Q: {
    body: '#D9A23B', belly: '#F2D9A0', head: '#8A9A4A', eye: '#F2D94E',
    back: <path d="M150 150 Q190 150 186 120 Q196 110 188 104 Q182 116 170 126 Q160 136 146 136Z" fill="#B87F2A" />,
    under: <>{[[64, 130], [80, 152], [120, 156], [136, 132], [100, 170]].map(([cx, cy]) => <circle key={cx} cx={cx} cy={cy} r="6" fill="#7A4E1A" />)}</>,
    face: <path d="M100 112 V122 M100 122 l-5 6 M100 122 l5 6" stroke="#C8323F" strokeWidth="2.5" fill="none" />,
  },
  // Kelpie : cheval des eaux, crinière d'algues, gouttes
  H: {
    body: '#D9E4EA', belly: '#F6F8FA', eye: '#1F3A5F',
    top: <><path d="M68 66 L60 34 L84 52Z" fill="#D9E4EA" /><path d="M132 66 L140 34 L116 52Z" fill="#D9E4EA" /><path d="M86 40 Q100 20 116 40 Q124 60 140 70 Q120 66 112 52 Q100 60 86 40Z" fill="#3E7A6A" /></>,
    face: <><ellipse cx="100" cy="112" rx="16" ry="10" fill="#C2D1DA" /><circle cx="94" cy="112" r="2" fill="#5E6E7A" /><circle cx="106" cy="112" r="2" fill="#5E6E7A" /></>,
    front: <>{[[40, 160], [164, 150], [52, 190]].map(([cx, cy]) => <path key={cx} d={`M${cx} ${cy} q-6 8 0 12 q6 -4 0 -12Z`} fill="#7FB4E8" />)}</>,
  },
  // Herne le chasseur : bois de cerf, cape de feuilles, cor de chasse
  E: {
    body: '#6A5A3E', belly: '#A89A78', head: '#C9A882', eye: '#2E3A2A',
    top: <path d="M74 50 L60 20 M66 34 L52 30 M64 26 L70 12 M126 50 L140 20 M134 34 L148 30 M136 26 L130 12" stroke="#8A6A44" strokeWidth="6" fill="none" strokeLinecap="round" />,
    back: <path d="M50 100 Q40 160 60 186 L140 186 Q160 160 150 100Z" fill="#3E6B3A" />,
    front: <g transform="translate(150 150)"><path d="M-16 0 Q0 -18 16 -10 L18 2 Q2 -6 -12 8Z" fill="#E9DCC0" stroke="#A8946A" strokeWidth="2" /></g>,
  },
  // Reine Mab : minuscule fée aux ailes de libellule, couronne de fleurs
  F: {
    body: '#E7B7D6', belly: '#FBE6F2', head: '#F6DCC8', eye: '#5A3E7A',
    back: <><ellipse cx="50" cy="96" rx="34" ry="18" fill="#CFE8FB" opacity={0.8} transform="rotate(-25 50 96)" /><ellipse cx="150" cy="96" rx="34" ry="18" fill="#CFE8FB" opacity={0.8} transform="rotate(25 150 96)" /></>,
    top: <>{[74, 88, 100, 112, 126].map((x, i) => <circle key={x} cx={x} cy={i % 2 ? 44 : 48} r="5" fill={i % 2 ? '#F2D94E' : '#E2709A'} />)}</>,
    front: <g transform="translate(158 140)"><path d="M0 30 V0" stroke="#C9A24A" strokeWidth="3" /><path d="M0 -8 l3 6 l6 1 l-5 4 l1 6 l-5 -3 l-5 3 l1 -6 l-5 -4 l6 -1Z" fill="#F2D94E" /></g>,
  },
  // Chevalier noir : armure sombre, heaume à fente, bouclier
  X: {
    body: '#2B2F38', belly: '#4A505C', head: '#3A404C', eye: '#E2483B',
    top: <><path d="M62 84 Q60 30 100 26 Q140 30 138 84Z" fill="#3A404C" stroke="#1A1E26" strokeWidth="3" /><path d="M100 26 Q108 8 124 6" stroke="#1A1E26" strokeWidth="6" fill="none" strokeLinecap="round" /></>,
    under: <path d="M74 96 H126" stroke="#111" strokeWidth="6" />,
    front: <g transform="translate(152 150)"><path d="M-18 -22 H18 V4 Q18 22 0 30 Q-18 22 -18 4Z" fill="#1A1E26" stroke="#8A8E96" strokeWidth="3" /><path d="M0 -22 V30 M-18 0 H18" stroke="#8A8E96" strokeWidth="2" /></g>,
  },
  // ───── Gardiens anglais (A1 — légendes britanniques) ─────
  // Boggart : lutin des maisons, nez crochu, bonnet mité, trousseau de badges volés
  B: {
    body: '#7A6A4A', belly: '#C9B98F', eye: '#F2D94E',
    top: <><path d="M62 64 Q66 26 100 20 Q130 24 140 64 Q120 50 100 50 Q80 50 62 64Z" fill="#5A3E5E" /><circle cx="134" cy="26" r="7" fill="#C9A24A" /></>,
    face: <path d="M100 92 Q114 104 104 112 Q98 108 100 92Z" fill="#5E4E34" />,
    front: <g transform="translate(152 150)"><circle r="10" fill="none" stroke="#B0B6BE" strokeWidth="3" /><rect x="-4" y="6" width="16" height="12" rx="2" fill="#3F6FB5" /><rect x="-14" y="8" width="14" height="10" rx="2" fill="#C8323F" /></g>,
  },
  // Puck : lutin des bois, oreilles pointues, couronne de feuilles, fleur magique
  P: {
    body: '#6DA84E', belly: '#D7EBC4', head: '#E8C9A4', eye: INK,
    top: <>{ear(58, false, '#E8C9A4', '#F2A7BB')}{ear(142, true, '#E8C9A4', '#F2A7BB')}{[64, 82, 100, 118, 136].map((x, i) => <path key={x} d={`M${x} ${i % 2 ? 44 : 50} q8 -14 16 0 q-8 6 -16 0Z`} fill="#3E7A3A" />)}</>,
    face: <path d="M84 112 Q100 124 116 112" stroke={INK} strokeWidth="4" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(156 150)"><path d="M0 0 V24" stroke="#4E7F36" strokeWidth="3" />{[0, 72, 144, 216, 288].map((r) => <ellipse key={r} cx="0" cy="-8" rx="5" ry="9" fill="#A97BD6" transform={`rotate(${r})`} />)}<circle r="4" fill="#F2D94E" /></g>,
  },
  // Feu follet : petite flamme bleue qui flotte, lanterne de brume
  W: {
    body: '#7FB4E8', belly: '#DDEEFB', eye: '#1F3A5F',
    back: <><path d="M100 190 Q40 160 56 100 Q66 120 76 110 Q70 70 100 30 Q130 70 124 110 Q134 120 144 100 Q160 160 100 190Z" fill="#A9D3F5" opacity={0.85} /><circle cx="40" cy="70" r="6" fill="#CFE8FB" /><circle cx="164" cy="60" r="4" fill="#CFE8FB" /></>,
    top: <path d="M82 54 Q90 30 100 22 Q110 30 118 54Z" fill="#CFE8FB" />,
  },
  // Black Shuck : grand chien fantôme noir, yeux rouges, chaînes
  S: {
    body: '#2B2B33', belly: '#4A4A55', eye: '#E2483B',
    back: <path d="M150 150 Q196 140 186 100 Q174 124 148 128Z" fill="#2B2B33" />,
    top: <><path d="M58 70 L50 30 L82 54Z" fill="#2B2B33" /><path d="M142 70 L150 30 L118 54Z" fill="#2B2B33" /></>,
    face: <><ellipse cx="100" cy="104" rx="18" ry="12" fill="#3A3A44" /><ellipse cx="100" cy="98" rx="7" ry="5" fill="#111" /><path d="M90 114 l4 8 l4 -8 M102 114 l4 8 l4 -8" fill="#F6F3EC" /></>,
    front: <path d="M60 150 q10 8 20 0 q10 -8 20 0 q10 8 20 0 q10 -8 20 0" stroke="#8A8E96" strokeWidth="4" fill="none" />,
  },
  // Cormoran : géant de Cornouailles, barbe rousse, massue, tasse de thé géante
  G: {
    body: '#8A6A4A', belly: '#D9C2A0', head: '#E8B994', eye: INK,
    top: <path d="M62 70 Q60 36 100 32 Q140 36 138 70 Q120 52 100 52 Q80 52 62 70Z" fill="#B5542E" />,
    face: <path d="M74 112 Q100 168 126 112 Q114 126 100 122 Q86 126 74 112Z" fill="#B5542E" />,
    front: <g transform="translate(152 160)"><path d="M-14 -12 H14 V8 Q14 18 0 18 Q-14 18 -14 8Z" fill="#F6F3EC" stroke="#C9C2B4" strokeWidth="2" /><path d="M14 -6 q10 0 10 8 q0 8 -10 8" stroke="#C9C2B4" strokeWidth="3" fill="none" /><path d="M-6 -18 q4 -6 0 -12 M4 -18 q4 -6 0 -12" stroke="#C9C2B4" strokeWidth="2" fill="none" /></g>,
  },
  // Nessie : monstre du loch, long cou, bosses dans l'eau, écailles vertes
  N: {
    body: '#3E8E6B', belly: '#A8D9BF', eye: INK,
    back: <><path d="M0 178 Q30 166 60 178 T120 178 T200 178 L200 200 L0 200Z" fill="#3F7FBF" opacity={0.75} /><path d="M150 176 Q162 146 176 176Z M24 176 Q36 152 48 176Z" fill="#3E8E6B" /></>,
    top: <>{[70, 86, 102, 118].map((x) => <path key={x} d={`M${x} 46 l8 -12 l8 12Z`} fill="#2E6B4F" />)}</>,
    face: <><circle cx="86" cy="104" r="3" fill="#2E6B4F" /><circle cx="114" cy="104" r="3" fill="#2E6B4F" /></>,
  },
  // Chevalier vert : armure verte, heaume, hache, branche de houx
  K: {
    body: '#3E7A3A', belly: '#8FBF7A', head: '#8FBF7A', eye: '#F6F3EC',
    top: <><path d="M62 82 Q60 32 100 28 Q140 32 138 82 L128 82 L128 70 H72 V82Z" fill="#5E8A4A" stroke="#2E5A2A" strokeWidth="3" /><path d="M100 28 Q96 12 108 4" stroke="#C8323F" strokeWidth="5" fill="none" strokeLinecap="round" /></>,
    under: <path d="M72 84 H128" stroke="#2E5A2A" strokeWidth="4" />,
    front: <g transform="translate(158 150) rotate(-15)"><path d="M0 40 V-40" stroke="#6A4428" strokeWidth="6" /><path d="M0 -40 Q26 -34 22 -10 Q10 -16 0 -14Z" fill="#B0B6BE" stroke="#7A808A" strokeWidth="2" /></g>,
  },
  // Y Ddraig Goch : dragon rouge du pays de Galles, ailes, cornes, flammes
  D: {
    body: '#C8323F', belly: '#F2C27A', eye: '#F2D94E',
    back: <><path d="M60 120 Q10 80 20 40 Q40 70 60 60 Q50 90 70 110Z" fill="#A82632" /><path d="M140 120 Q190 80 180 40 Q160 70 140 60 Q150 90 130 110Z" fill="#A82632" /></>,
    top: <><path d="M70 56 Q60 30 74 18 Q76 38 86 48Z" fill="#F2C27A" /><path d="M130 56 Q140 30 126 18 Q124 38 114 48Z" fill="#F2C27A" /></>,
    face: <><circle cx="92" cy="104" r="3" fill="#7A1A22" /><circle cx="108" cy="104" r="3" fill="#7A1A22" /></>,
    front: <path d="M118 120 Q150 114 164 130 Q152 124 146 134 Q140 124 130 130Z" fill="#F2943A" />,
  },
  // ───── Gardiens coréens (TOPIK 1) ─────
  // Dokkaebi : lutin à corne unique, peau bleue, massue magique (bangmangi) à clous
  도: {
    body: '#4F7FBF', belly: '#BFD3EE', eye: '#FFFFFF',
    top: <><path d="M92 50 L100 18 L108 50Z" fill="#F2D98A" stroke="#C9A24A" strokeWidth="3" /><path d="M58 64 q-10 -18 6 -26 M142 64 q10 -18 -6 -26" stroke="#2E3F66" strokeWidth="8" fill="none" strokeLinecap="round" /></>,
    under: <><path d="M70 74 l18 6 M130 74 l-18 6" stroke="#22304F" strokeWidth="5" strokeLinecap="round" /></>,
    front: <g transform="rotate(-25 160 150)"><rect x="155" y="112" width="12" height="56" rx="5" fill="#8A5A34" /><ellipse cx="161" cy="112" rx="16" ry="22" fill="#A8743F" />{[[150, 100], [172, 100], [150, 122], [172, 122], [161, 92]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3.5" fill="#E9E1CF" />)}</g>,
  },
  // Haetae : lion de pierre couleur de jade, crinière bouclée, petite corne, cloche au cou
  해: {
    body: '#8FB7A8', belly: '#D7E7DF', eye: INK,
    top: <>{[60, 78, 96, 114, 132, 150].map((x, i) => <circle key={x} cx={x - 5} cy={i % 2 ? 50 : 58} r="14" fill="#5F8F7E" />)}<path d="M94 40 L100 22 L106 40Z" fill="#E2B84A" /></>,
    face: <><ellipse cx="100" cy="104" rx="16" ry="10" fill="#B6D2C6" /><ellipse cx="100" cy="99" rx="7" ry="5" fill={INK} /></>,
    front: <><path d="M74 128 Q100 138 126 128" stroke="#B23A3A" strokeWidth="6" fill="none" /><circle cx="100" cy="140" r="7" fill="#E2B84A" stroke="#A57E22" strokeWidth="2" /></>,
  },
  // Gumiho : renarde à neuf queues, pelage doré, bijou bleu au front
  호: {
    body: '#F6E3BE', belly: '#FFF8EA', eye: INK,
    back: <>{[-48, -36, -24, -12, 0, 12, 24, 36, 48].map((a) => <path key={a} d="M100 150 Q144 124 162 74 Q174 112 144 150Z" fill="#F0D29C" stroke="#D9B577" strokeWidth="2.5" transform={`rotate(${a} 100 150)`} />)}{[-48, -24, 0, 24, 48].map((a) => <path key={a} d="M156 84 Q162 76 162 74 Q168 90 160 98Z" fill="#FFFFFF" transform={`rotate(${a} 100 150)`} />)}</>,
    top: <>{ear(56, false, '#F6E3BE', '#F2A7BB')}{ear(144, true, '#F6E3BE', '#F2A7BB')}</>,
    face: <><path d="M100 54 l-6 8 l6 8 l6 -8Z" fill="#2F5D8A" /><path d="M94 100 L106 100 L100 107Z" fill={INK} /></>,
  },
  // Tigre du conte (호랑이) : rayures noires, oreilles rondes, et le kaki séché qu'il redoute
  범: {
    body: '#E8913A', belly: '#FFF3DE', eye: INK,
    back: <path d="M148 158 Q196 150 186 104 Q176 96 172 108 Q178 138 146 140Z" fill="#E8913A" stroke="#1F2433" strokeWidth="0" />,
    top: <><circle cx="66" cy="54" r="15" fill="#E8913A" /><circle cx="66" cy="54" r="7" fill="#FFF3DE" /><circle cx="134" cy="54" r="15" fill="#E8913A" /><circle cx="134" cy="54" r="7" fill="#FFF3DE" /></>,
    under: <>{[[100, 46, 100, 60], [84, 48, 88, 60], [116, 48, 112, 60], [58, 86, 72, 88], [142, 86, 128, 88]].map(([x1, y1, x2, y2], i) => <path key={i} d={`M${x1} ${y1} L${x2} ${y2}`} stroke={INK} strokeWidth="5" strokeLinecap="round" />)}</>,
    face: <><ellipse cx="100" cy="104" rx="18" ry="11" fill="#FFF3DE" /><path d="M94 98 L106 98 L100 104Z" fill={INK} /></>,
    front: <g transform="translate(150 150)"><ellipse rx="11" ry="9" fill="#D9682B" /><path d="M-4 -9 q4 -6 8 0" stroke="#5B3A2A" strokeWidth="2.5" fill="none" /></g>,
  },
  // Imugi : serpent d'eau qui rêve de devenir dragon (pas encore de cornes), crête et perle convoitée
  무: {
    body: '#3E8E6B', belly: '#CFE8C9', eye: '#FFF3C4',
    back: <path d="M60 170 Q20 150 34 116 Q48 92 30 70 Q60 84 54 118 Q48 146 84 160Z" fill="#3E8E6B" stroke="#2C6A4F" strokeWidth="3" />,
    top: <>{[70, 86, 100, 114, 130].map((x, i) => <path key={x} d={`M${x - 7} ${54 - (i % 2) * 2} L${x} ${34 - (i === 2 ? 8 : 0)} L${x + 7} ${54 - (i % 2) * 2}Z`} fill="#6FC1A0" />)}</>,
    face: <><path d="M86 108 q14 8 28 0" stroke="#2C6A4F" strokeWidth="3" fill="none" /><circle cx="92" cy="102" r="2" fill="#2C6A4F" /><circle cx="108" cy="102" r="2" fill="#2C6A4F" /></>,
    front: <><circle cx="158" cy="150" r="13" fill="#E9F4FF" stroke="#9FD8FF" strokeWidth="3" /><circle cx="154" cy="146" r="4" fill="#FFFFFF" /></>,
  },
  // Bulgasari : monstre de bronze mangeur de fer, couvert de plaques et de piquants, une cloche avalée à moitié
  불: {
    body: '#8C6E4E', belly: '#C9A97A', eye: '#FFD27A',
    back: <>{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M${48 + i * 26} ${108 - (i === 2 ? 6 : 0)} l13 -28 l13 28Z`} fill="#6B5238" />)}</>,
    top: <><path d="M70 48 L62 26 L82 42Z M130 48 L138 26 L118 42Z" fill="#B8865A" /></>,
    under: <>{[[70, 120], [130, 120], [100, 170]].map(([x, y], i) => <rect key={i} x={x - 9} y={y - 6} width="18" height="12" rx="3" fill="#A88A62" stroke="#6B5238" strokeWidth="2" />)}</>,
    front: <g transform="translate(152 160)"><path d="M-12 8 Q-13 -10 0 -14 Q13 -10 12 8Z" fill="#C9A24A" stroke="#8C6A2A" strokeWidth="2" /><rect x="-13" y="6" width="26" height="4" rx="2" fill="#8C6A2A" /></g>,
  },
  // Jeoseung saja : messager de l'au-delà, robe noire, visage pâle, grand chapeau gat
  저: {
    body: '#2B2B33', belly: '#3A3A44', head: '#ECE6DC', eye: INK,
    top: <><ellipse cx="100" cy="46" rx="64" ry="10" fill="#141418" /><rect x="76" y="14" width="48" height="34" rx="10" fill="#141418" /><path d="M58 50 q-6 30 4 46 M142 50 q6 30 -4 46" stroke="#5A4632" strokeWidth="2" strokeDasharray="3 4" fill="none" /></>,
    under: <><path d="M70 74 q10 -6 20 0 M110 74 q10 -6 20 0" stroke="#5A5A66" strokeWidth="3" fill="none" /></>,
    front: <g transform="translate(150 146)"><rect x="-10" y="-14" width="20" height="28" rx="2" fill="#F6EBD3" stroke="#8C7A5A" strokeWidth="2" /><path d="M-6 -6 H6 M-6 0 H6 M-6 6 H4" stroke="#B23A3A" strokeWidth="2" /></g>,
  },
  // Dragon de la mer de l'Est : bois de cerf dorés, moustaches, perle
  용: {
    body: '#2E8B7A', belly: '#F2D98A', eye: '#FFF3C4',
    back: <path d="M150 156 Q196 132 180 92 Q172 112 156 116 Q170 134 140 146Z" fill="#2E8B7A" stroke="#1F5C52" strokeWidth="3" />,
    top: <><path d="M74 52 L60 22 M66 36 L52 30 M126 52 L140 22 M134 36 L148 30" stroke="#E2B84A" strokeWidth="6" strokeLinecap="round" /><path d="M84 46 q16 -14 32 0" stroke="#1F5C52" strokeWidth="5" fill="none" /></>,
    face: <><ellipse cx="100" cy="104" rx="20" ry="12" fill="#5FB7A4" /><circle cx="93" cy="101" r="2.5" fill="#1F5C52" /><circle cx="107" cy="101" r="2.5" fill="#1F5C52" /><path d="M82 108 q-26 4 -34 20 M118 108 q26 4 34 20" stroke="#E2B84A" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
    front: <><circle cx="100" cy="176" r="10" fill="#E9F4FF" stroke="#E2B84A" strokeWidth="3" /></>,
  },

  // ───── Gardiens coréens (TOPIK 2) ─────
  // Jangseung : totem de bois du village, chapeau noir, sourcils broussailleux, gros nez
  장: {
    body: '#A8743F', belly: '#C9935A', eye: INK,
    top: <><rect x="72" y="14" width="56" height="34" rx="6" fill="#1F2433" /><ellipse cx="100" cy="46" rx="44" ry="7" fill="#1F2433" /></>,
    under: <><path d="M64 70 q16 -12 30 0 M106 70 q14 -12 30 0" stroke="#3B2A1A" strokeWidth="7" fill="none" strokeLinecap="round" /><circle cx="80" cy="84" r="13" fill="#F4EEDF" /><circle cx="120" cy="84" r="13" fill="#F4EEDF" /></>,
    face: <><path d="M92 92 Q100 112 108 92Z" fill="#8A5A34" /><path d="M86 112 l4 6 l4 -6 M106 112 l4 6 l4 -6" stroke="#FFFFFF" strokeWidth="3" fill="none" /></>,
    front: <>{[110, 126, 142].map((y) => <path key={y} d={`M74 ${y} H126`} stroke="#8A5A34" strokeWidth="2" opacity={0.6} />)}<text x="100" y="166" textAnchor="middle" fontSize="16" fontWeight="900" fill="#B23A3A">대장군</text></>,
  },
  // Crapaud d'or (금두꺼비) : peau dorée à pustules, larges yeux, pièce trouée (yeopjeon)
  두: {
    body: '#E2B84A', belly: '#F6E3A8', eye: INK,
    top: <><circle cx="76" cy="56" r="18" fill="#E2B84A" /><circle cx="124" cy="56" r="18" fill="#E2B84A" /></>,
    under: <>{[[64, 100], [136, 100], [86, 60], [114, 60], [100, 54]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="4" fill="#C9962A" />)}</>,
    face: <path d="M68 108 Q100 124 132 108" stroke="#8C6A2A" strokeWidth="4" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(100 150)"><circle r="16" fill="#C9A24A" stroke="#8C6A2A" strokeWidth="3" /><rect x="-5" y="-5" width="10" height="10" fill="#F6E3A8" stroke="#8C6A2A" strokeWidth="2" /></g>,
  },
  // Pie (까치) : plumage noir et blanc aux reflets bleus, longue queue, bec noir
  까: {
    body: '#26304A', belly: '#FFFFFF', eye: '#FFFFFF',
    back: <><path d="M148 150 L196 176 L188 160 L198 150Z" fill="#26304A" /><path d="M58 116 Q10 96 18 150 Q38 138 60 150Z" fill="#3B5BA5" /><path d="M142 116 Q190 96 182 150 Q162 138 140 150Z" fill="#3B5BA5" /><path d="M24 140 Q36 128 52 132 M176 140 Q164 128 148 132" stroke="#FFFFFF" strokeWidth="5" fill="none" /></>,
    face: <path d="M90 96 L110 96 L100 116Z" fill="#141418" stroke="#3B5BA5" strokeWidth="2" />,
  },
  // Samjogo : corbeau à trois pattes, oiseau du soleil, disque rouge derrière lui
  삼: {
    body: '#2B2B33', belly: '#4A4A55', eye: '#FFD27A',
    back: <><circle cx="100" cy="92" r="84" fill="#D9483B" opacity={0.85} /><path d="M58 120 Q14 92 22 150 Q42 138 62 150Z" fill="#1A1A20" /><path d="M142 120 Q186 92 178 150 Q158 138 138 150Z" fill="#1A1A20" /></>,
    top: <path d="M86 44 Q100 26 114 44" stroke="#1A1A20" strokeWidth="8" fill="none" strokeLinecap="round" />,
    face: <path d="M88 96 Q100 90 112 96 L100 120Z" fill="#E2B84A" stroke="#A57E22" strokeWidth="2" />,
    front: <ellipse cx="100" cy="186" rx="13" ry="8" fill="#2B2B33" />,
  },
  // Grand-mère Seolmundae : géante de Jeju, chignon et épingle, jupe moussue pleine de terre et de pierres
  설: {
    body: '#6E8B5A', belly: '#C9D9B0', head: '#F2D6B8', eye: INK,
    top: <><circle cx="100" cy="40" r="20" fill="#9A9A9A" /><path d="M70 40 H130" stroke="#E2B84A" strokeWidth="5" strokeLinecap="round" /><path d="M58 70 Q60 40 100 40 Q140 40 142 70" fill="#B0B0B0" /></>,
    under: <><path d="M70 72 q10 -4 20 0 M110 72 q10 -4 20 0" stroke="#9A9A9A" strokeWidth="3" fill="none" /></>,
    front: <>{[[80, 150, '#5C5348'], [100, 158, '#7E776C'], [120, 148, '#5C5348'], [92, 138, '#4A3F36']].map(([x, y, c], i) => <ellipse key={i} cx={x as number} cy={y as number} rx="11" ry="8" fill={c as string} />)}<path d="M66 162 Q100 186 134 162" stroke="#4E6B3E" strokeWidth="5" fill="none" /></>,
  },
  // Masque de Hahoe : masque de bois souriant aux joues ridées, mâchoire détachée, robe sombre
  탈: {
    body: '#3E4C6B', belly: '#E9E1CF', head: '#E9D3A8', eye: INK,
    under: <><path d="M62 96 q8 6 4 16 M138 96 q-8 6 -4 16" stroke="#B8935A" strokeWidth="3" fill="none" /><path d="M76 66 q6 -6 12 0 M112 66 q6 -6 12 0" stroke="#7A5A34" strokeWidth="3" fill="none" /></>,
    face: <><path d="M94 92 Q100 104 106 92" stroke="#B8935A" strokeWidth="3" fill="none" /><path d="M78 110 Q100 126 122 110 Q100 118 78 110Z" fill={INK} /><path d="M80 124 Q100 140 120 124 L116 132 Q100 142 84 132Z" fill="#D9BE8C" stroke="#B8935A" strokeWidth="2" /></>,
  },
  // Bonghwang : phénix royal, crête, queue en éventail aux couleurs du dancheong, bec d'or
  봉: {
    body: '#D9483B', belly: '#F2C14E', eye: INK,
    back: <>{[-50, -25, 0, 25, 50].map((a, i) => <path key={a} d="M100 150 Q120 90 100 30 Q80 90 100 150Z" fill={['#2E8B7A', '#2F5D8A', '#E2B84A', '#2F5D8A', '#2E8B7A'][i]} transform={`rotate(${a} 100 150)`} />)}</>,
    top: <><path d="M100 46 Q92 24 104 12 Q100 28 112 34 Q104 36 100 46Z" fill="#E2B84A" /><circle cx="104" cy="14" r="5" fill="#2E8B7A" /></>,
    face: <path d="M90 96 Q100 90 110 96 L100 114Z" fill="#E2B84A" stroke="#A57E22" strokeWidth="2" />,
  },
  // Tigre blanc (백호) : pelage blanc à rayures noires, yeux bleus, gardien de l'Ouest
  백: {
    body: '#F4F1EA', belly: '#FFFFFF', eye: '#2F5D8A',
    back: <path d="M148 158 Q196 150 186 104 Q176 96 172 108 Q178 138 146 140Z" fill="#F4F1EA" stroke="#C9C2B4" strokeWidth="2" />,
    top: <><circle cx="66" cy="54" r="15" fill="#F4F1EA" stroke="#C9C2B4" strokeWidth="2" /><circle cx="66" cy="54" r="7" fill="#F2A7BB" /><circle cx="134" cy="54" r="15" fill="#F4F1EA" stroke="#C9C2B4" strokeWidth="2" /><circle cx="134" cy="54" r="7" fill="#F2A7BB" /></>,
    under: <>{[[100, 46, 100, 60], [84, 48, 88, 60], [116, 48, 112, 60], [58, 86, 72, 88], [142, 86, 128, 88], [60, 100, 72, 98], [140, 100, 128, 98]].map(([x1, y1, x2, y2], i) => <path key={i} d={`M${x1} ${y1} L${x2} ${y2}`} stroke={INK} strokeWidth="5" strokeLinecap="round" />)}</>,
    face: <><ellipse cx="100" cy="104" rx="18" ry="11" fill="#FFFFFF" stroke="#E2DED4" strokeWidth="2" /><path d="M94 98 L106 98 L100 104Z" fill="#D2526A" /></>,
    front: <>{[[74, 140], [126, 140], [100, 168]].map(([x, y], i) => <path key={i} d={`M${x - 8} ${y} L${x + 8} ${y + 4}`} stroke={INK} strokeWidth="4" strokeLinecap="round" />)}</>,
  },

  // ───── Gardiens coréens (TOPIK 3) ─────
  // Jangsanbeom : bête au long pelage blanc qui imite les voix, crinière en mèches
  산: {
    body: '#EDEAE2', belly: '#FFFFFF', eye: '#B23A3A',
    back: <>{Array.from({ length: 11 }, (_, i) => <path key={i} d={`M100 90 Q${40 + i * 12} ${40 + (i % 2) * 10} ${30 + i * 14} ${150 + (i % 3) * 8}`} stroke="#DAD5CA" strokeWidth="10" fill="none" strokeLinecap="round" />)}</>,
    top: <><path d="M60 64 Q56 30 76 40 M140 64 Q144 30 124 40" stroke="#DAD5CA" strokeWidth="9" fill="none" strokeLinecap="round" /></>,
    face: <><path d="M90 98 L110 98 L100 106Z" fill="#B8AFA0" /><path d="M86 110 q14 10 28 0" stroke="#8A8275" strokeWidth="3" fill="none" /><path d="M60 100 H78 M122 100 H140" stroke="#B8AFA0" strokeWidth="2" /></>,
  },
  // Eoduksini : ombre noire qui grandit, yeux jaunes, contours vaporeux
  둑: {
    body: '#22222E', belly: '#2E2E3C', eye: '#F2D94E',
    back: <>{[[40, 70, 30], [160, 60, 34], [30, 140, 26], [172, 136, 28], [100, 30, 36]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#22222E" opacity={0.55} />)}</>,
    top: <path d="M62 60 Q70 28 84 46 Q92 20 104 42 Q116 18 122 46 Q134 26 140 60Z" fill="#22222E" />,
    under: <><ellipse cx="80" cy="84" rx="15" ry="12" fill="#14141C" /><ellipse cx="120" cy="84" rx="15" ry="12" fill="#14141C" /></>,
  },
  // Esprit du grand arbre (dangsan namu) : feuillage, tronc, corde de paille sacrée et rubans
  당: {
    body: '#7A5A3A', belly: '#9A7650', head: '#5E9E5A', eye: INK,
    back: <>{[[50, 70], [150, 70], [70, 40], [130, 40], [100, 26]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="30" fill="#4E8A4A" />)}</>,
    front: <><path d="M56 120 Q100 136 144 120" stroke="#D9C38A" strokeWidth="7" fill="none" />{[70, 90, 110, 130].map((x, i) => <path key={x} d={`M${x} ${126 + (i % 2) * 3} v22`} stroke={['#D9483B', '#2F5D8A', '#F2C14E', '#FFFFFF'][i]} strokeWidth="5" strokeLinecap="round" />)}</>,
  },
  // Cheval céleste (천마) : cheval blanc ailé, crinière de flammes
  천: {
    body: '#F6F3EC', belly: '#FFFFFF', eye: INK,
    back: <><path d="M58 120 Q8 70 22 150 Q40 132 62 146Z" fill="#E9D9B0" stroke="#C9A24A" strokeWidth="2" /><path d="M142 120 Q192 70 178 150 Q160 132 138 146Z" fill="#E9D9B0" stroke="#C9A24A" strokeWidth="2" /></>,
    top: <><path d="M72 56 L66 32 L84 46Z M128 56 L134 32 L116 46Z" fill="#F6F3EC" stroke="#D9D2C2" strokeWidth="2" />{[0, 1, 2, 3].map((i) => <path key={i} d={`M${84 + i * 10} 46 q-6 -18 4 -26 q-2 12 8 18`} fill="#E36A3A" />)}</>,
    face: <><ellipse cx="100" cy="106" rx="20" ry="12" fill="#ECE5D6" /><circle cx="93" cy="106" r="2.5" fill={INK} /><circle cx="107" cy="106" r="2.5" fill={INK} /></>,
  },
  // Cerf de longévité : bois de corail, taches claires, champignon de l'immortalité
  록: {
    body: '#C98A4E', belly: '#F2DDB8', eye: INK,
    top: <><path d="M76 52 L66 20 M70 34 L56 26 M68 28 L74 14 M124 52 L134 20 M130 34 L144 26 M132 28 L126 14" stroke="#E36A5A" strokeWidth="6" strokeLinecap="round" /></>,
    under: <>{[[64, 120], [136, 124], [78, 146], [124, 150]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="5" fill="#F6E7CC" />)}</>,
    face: <ellipse cx="100" cy="104" rx="8" ry="6" fill={INK} />,
    front: <g transform="translate(152 162)"><path d="M-12 0 Q-12 -14 0 -16 Q12 -14 12 0Z" fill="#C8323F" /><rect x="-3" y="0" width="6" height="10" rx="2" fill="#E9D9B0" /></g>,
  },
  // Mulgwisin : esprit des eaux, peau bleutée, cheveux trempés, algues
  물: {
    body: '#5E8FA8', belly: '#A8CCDA', head: '#9FC2D0', eye: '#FFFFFF',
    top: <path d="M54 92 Q50 40 100 38 Q150 40 146 92 Q140 64 128 78 Q120 56 100 62 Q80 56 72 78 Q60 64 54 92Z" fill="#1F3D4E" />,
    under: <><path d="M68 70 q4 20 -2 34 M132 70 q-4 20 2 34" stroke="#1F3D4E" strokeWidth="5" fill="none" strokeLinecap="round" /></>,
    front: <>{[[60, 150], [140, 154], [100, 172]].map(([x, y], i) => <path key={i} d={`M${x} ${y} q-6 -10 0 -20 q6 -10 0 -20`} stroke="#3E8E6B" strokeWidth="4" fill="none" strokeLinecap="round" />)}</>,
  },
  // Janghwa et Hongryeon : esprit d'une jeune fille en hanbok blanc, ruban rouge, fleur de lotus
  홍: {
    body: '#F4F1EC', belly: '#FFFFFF', head: '#F6E3D6', eye: INK,
    back: <path d="M54 150 Q40 176 60 190 Q80 176 70 150Z M146 150 Q160 176 140 190 Q120 176 130 150Z" fill="#F4F1EC" opacity={0.6} />,
    top: <><path d="M56 96 Q52 40 100 40 Q148 40 144 96 Q132 64 100 62 Q68 64 56 96Z" fill="#1F2433" /><path d="M136 70 Q156 76 150 120" stroke="#1F2433" strokeWidth="10" fill="none" strokeLinecap="round" /><path d="M144 112 l10 8 l-12 4Z" fill="#C8323F" /></>,
    front: <g transform="translate(100 150)"><path d="M0 0 Q-14 -6 -10 -18 Q-2 -10 0 -20 Q2 -10 10 -18 Q14 -6 0 0Z" fill="#F29BB8" /><path d="M-30 -24 Q0 -10 30 -24" stroke="#C8323F" strokeWidth="4" fill="none" /></g>,
  },
  // Préfet Byeon : magistrat cupide, chapeau gat, moustache, robe rouge et sacs d'or
  변: {
    body: '#B23A3A', belly: '#D9A93E', head: '#F2D6B8', eye: INK,
    top: <><ellipse cx="100" cy="48" rx="62" ry="9" fill="#141418" /><rect x="78" y="16" width="44" height="32" rx="8" fill="#141418" /></>,
    under: <path d="M66 72 l18 6 M134 72 l-18 6" stroke="#3B2F26" strokeWidth="5" strokeLinecap="round" />,
    face: <><path d="M80 108 Q90 102 100 108 Q110 102 120 108 Q110 112 100 110 Q90 112 80 108Z" fill="#3B2F26" /><path d="M94 100 L106 100 L100 106Z" fill="#D9A08A" /></>,
    front: <>{[[58, 162], [144, 164]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y})`}><path d="M-12 0 Q-14 -14 0 -16 Q14 -14 12 0Z" fill="#E2B84A" stroke="#A57E22" strokeWidth="2" /><text x="0" y="-3" textAnchor="middle" fontSize="10" fontWeight="900" fill="#8C6A2A">₩</text></g>)}</>,
  },

  // ───── Gardiens coréens (TOPIK 4) ─────
  // Serpent gardien du grenier (업구렁이) : grand serpent doré enroulé sur des sacs de riz
  업: {
    body: '#C9A24A', belly: '#F2E2B0', eye: INK,
    back: <path d="M30 170 Q10 120 60 110 Q20 96 40 70" stroke="#B08A34" strokeWidth="22" fill="none" strokeLinecap="round" />,
    under: <>{[[72, 132], [100, 142], [128, 132], [86, 156], [114, 156]].map(([x, y], i) => <path key={i} d={`M${x - 8} ${y} q8 -6 16 0`} stroke="#A57E22" strokeWidth="3" fill="none" />)}</>,
    face: <path d="M100 110 v10 M100 120 l-6 6 M100 120 l6 6" stroke="#C8323F" strokeWidth="3" strokeLinecap="round" />,
    front: <>{[[60, 176], [140, 176]].map(([x, y], i) => <g key={i} transform={`translate(${x} ${y})`}><path d="M-14 0 Q-16 -18 0 -20 Q16 -18 14 0Z" fill="#E9D9B0" stroke="#A8987A" strokeWidth="2" /><text x="0" y="-5" textAnchor="middle" fontSize="11" fontWeight="900" fill="#8A3A2A">쌀</text></g>)}</>,
  },
  // Yagwanggwi : petit fantôme du Nouvel An qui vole les souliers
  야: {
    body: '#EEF0F8', belly: '#FFFFFF', eye: INK,
    back: <path d="M50 150 Q46 186 64 176 Q72 192 84 180 Q100 196 116 180 Q128 192 136 176 Q154 186 150 150Z" fill="#EEF0F8" />,
    top: <path d="M100 40 L94 22 L106 22Z" fill="#9AA6D9" />,
    front: <>{[[56, 168, -20], [148, 170, 20]].map(([x, y, r], i) => <g key={i} transform={`translate(${x} ${y}) rotate(${r})`}><path d="M-14 0 Q-14 -8 -4 -8 L12 -6 Q16 0 10 2 H-12Z" fill={i ? '#D9483B' : '#2F5D8A'} /><path d="M-6 -8 Q0 -12 6 -7" stroke="#F2C14E" strokeWidth="2" fill="none" /></g>)}</>,
  },
  // Jowangsin : esprit du foyer, flamme sur la tête, tablier, bol d'eau claire
  조: {
    body: '#C8553D', belly: '#F2E2C4', head: '#F2D6B8', eye: INK,
    top: <><path d="M100 50 Q80 30 92 10 Q96 26 104 18 Q102 34 116 24 Q120 44 100 50Z" fill="#F29A3A" /><path d="M100 48 Q92 36 98 26 Q102 36 108 32 Q108 44 100 48Z" fill="#F2D94E" /></>,
    front: <g transform="translate(100 162)"><ellipse rx="18" ry="6" fill="#F6F3EC" stroke="#2F5D8A" strokeWidth="2" /><ellipse cy="-1" rx="13" ry="3" fill="#A8D8EA" /></g>,
  },
  // Grand-mère Samsin : déesse des naissances, coiffe blanche, cordon de naissance (금줄)
  신: {
    body: '#F4F1EC', belly: '#E9D9B0', head: '#F2D6B8', eye: INK,
    top: <><path d="M56 80 Q56 36 100 34 Q144 36 144 80 Q130 56 100 56 Q70 56 56 80Z" fill="#B0B0B0" /><path d="M52 70 Q100 20 148 70 Q100 50 52 70Z" fill="#FFFFFF" stroke="#DAD5CA" strokeWidth="2" /></>,
    under: <path d="M74 106 q4 4 8 0 M118 106 q4 4 8 0" stroke="#C9A98A" strokeWidth="2" fill="none" />,
    front: <><path d="M48 132 Q100 150 152 132" stroke="#D9C38A" strokeWidth="5" fill="none" />{[66, 84, 116, 134].map((x, i) => <g key={x}>{i % 2 ? <ellipse cx={x} cy={144} rx="4" ry="6" fill="#2E2E3C" /> : <path d={`M${x} 140 l-4 10 h8Z`} fill="#C8323F" />}</g>)}</>,
  },
  // Dueoksini : gobelin aux cheveux hirsutes, cornes, gourdin
  억: {
    body: '#5E7A3A', belly: '#9AB46A', head: '#7E9A4E', eye: '#F2D94E',
    top: <><path d="M48 80 Q40 40 64 54 Q60 22 88 40 Q96 14 112 40 Q138 22 136 54 Q160 40 152 80" fill="#3B2F26" /><path d="M78 40 L72 18 L86 34Z M122 40 L128 18 L114 34Z" fill="#E9D9B0" /></>,
    face: <><path d="M80 112 Q100 104 120 112 L116 122 Q100 116 84 122Z" fill={INK} /><path d="M88 112 l3 7 l3 -7 M106 112 l3 7 l3 -7" fill="#FFFFFF" /></>,
    front: <g transform="translate(156 150) rotate(20)"><rect x="-6" y="-46" width="12" height="52" rx="6" fill="#8A5A34" />{[-36, -24, -12].map((y) => <circle key={y} cx={y % 24 ? 6 : -6} cy={y} r="3" fill="#B8AFA0" />)}</g>,
  },
  // Gangcheori : bête de feu de la sécheresse, crinière de flammes, terre craquelée
  강: {
    body: '#B83A2A', belly: '#F29A3A', eye: '#F2D94E',
    back: <>{Array.from({ length: 7 }, (_, i) => <path key={i} d={`M${46 + i * 18} 90 Q${40 + i * 18} 40 ${56 + i * 18} 24 Q${52 + i * 18} 52 ${66 + i * 18} 60`} fill={i % 2 ? '#F29A3A' : '#E3542E'} />)}</>,
    face: <><path d="M88 102 L112 102 L100 112Z" fill="#5A1A10" /><path d="M84 116 Q100 126 116 116" stroke="#5A1A10" strokeWidth="3" fill="none" /></>,
    front: <path d="M44 186 L70 176 L84 186 L104 174 L120 186 L140 176 L158 186" stroke="#7A4E30" strokeWidth="3" fill="none" />,
  },
  // Chiens de feu (불개) : chien noir aux flammes bleues qui mord la lune
  개: {
    body: '#2B2B33', belly: '#4A4A55', eye: '#7FD0F2',
    back: <path d="M150 150 Q190 130 176 96 Q170 120 158 128 Q168 104 150 92 Q156 120 140 134Z" fill="#3F8FD9" />,
    top: <><path d="M62 70 L54 28 L84 54Z M138 70 L146 28 L116 54Z" fill="#2B2B33" /><path d="M64 60 L60 38 L76 54Z M136 60 L140 38 L124 54Z" fill="#3F8FD9" /></>,
    face: <><ellipse cx="100" cy="106" rx="20" ry="12" fill="#3A3A44" /><ellipse cx="100" cy="100" rx="7" ry="5" fill={INK} /><path d="M90 114 Q100 120 110 114" stroke="#7FD0F2" strokeWidth="2" fill="none" /></>,
    front: <g transform="translate(152 46)"><circle r="20" fill="#F6E7B0" /><circle cx="-12" cy="-6" r="10" fill="#2B2B33" /></g>,
  },
  // Hyeonmu : tortue noire du Nord enlacée par un serpent, carapace à motifs
  현: {
    body: '#2F3E4A', belly: '#5E7A6A', eye: '#E9FF8A',
    back: <><ellipse cx="100" cy="128" rx="80" ry="56" fill="#24313B" />{[[70, 112], [100, 100], [130, 112], [80, 144], [120, 144]].map(([x, y], i) => <path key={i} d={`M${x} ${y - 14} l12 7 v14 l-12 7 l-12 -7 v-14Z`} fill="none" stroke="#4E6A6A" strokeWidth="3" />)}</>,
    front: <path d="M36 150 Q60 110 100 150 Q140 190 166 140 Q176 118 160 110" stroke="#3E8E6B" strokeWidth="9" fill="none" strokeLinecap="round" />,
  },

  // ───── Gardiens coréens (TOPIK 5 — mythes et contes) ─────
  // Femme-escargot (우렁각시) : coquille spiralée dans le dos, bol de riz fumant
  우: {
    body: '#7FA88A', belly: '#E9EFD9', head: '#F2D6B8', eye: INK,
    back: <g transform="translate(100 120)"><circle r="70" fill="#C99A6A" /><path d="M0 0 m-56 0 a56 56 0 1 1 56 56 a40 40 0 1 1 -40 -40 a24 24 0 1 1 24 24 a10 10 0 1 1 -10 -10" stroke="#8A5E3A" strokeWidth="6" fill="none" /></g>,
    top: <path d="M58 74 Q58 34 100 32 Q142 34 142 74 Q128 52 100 52 Q72 52 58 74Z" fill="#2E2E3C" />,
    front: <g transform="translate(100 166)"><path d="M-20 -6 H20 Q18 10 0 12 Q-18 10 -20 -6Z" fill="#F6F3EC" stroke="#2F5D8A" strokeWidth="2" /><ellipse cy="-6" rx="18" ry="5" fill="#FFFFFF" /><path d="M-6 -14 q-4 -6 0 -12 M6 -14 q4 -6 0 -12" stroke="#C9D3EA" strokeWidth="2" fill="none" /></g>,
  },
  // Yeono et Seo-nyeo : rocher-tortue qui emporte vers le Japon, soleil et lune
  연: {
    body: '#6E7F8C', belly: '#B9C6CF', eye: INK,
    back: <><ellipse cx="100" cy="150" rx="86" ry="30" fill="#5A6773" /><path d="M14 176 Q40 166 64 176 T114 176 T164 176 T200 176" stroke="#3F8FD9" strokeWidth="5" fill="none" /></>,
    top: <><circle cx="60" cy="40" r="16" fill="#F29A3A" /><circle cx="142" cy="40" r="14" fill="#F6E7B0" /><circle cx="136" cy="36" r="10" fill="#6E7F8C" /></>,
    face: <path d="M90 112 Q100 118 110 112" stroke={INK} strokeWidth="3" fill="none" />,
  },
  // Enfant général ailé (아기장수) : petites ailes sous les bras, cheval-dragon
  아: {
    body: '#E9D9B0', belly: '#FFF6DE', head: '#F2D6B8', eye: INK,
    back: <><path d="M58 112 Q8 80 22 142 Q40 126 62 138Z" fill="#FFFFFF" stroke="#D9D4C8" strokeWidth="2" /><path d="M142 112 Q192 80 178 142 Q160 126 138 138Z" fill="#FFFFFF" stroke="#D9D4C8" strokeWidth="2" /></>,
    top: <><circle cx="100" cy="40" r="12" fill="#2E2E3C" /><path d="M60 70 Q60 40 100 40 Q140 40 140 70 Q120 54 100 56 Q80 54 60 70Z" fill="#2E2E3C" /></>,
    front: <g transform="translate(154 152)"><path d="M-14 0 Q-10 -26 8 -22 L20 -30 L16 -16 Q22 -4 12 4Z" fill="#3E8E6B" /><circle cx="6" cy="-18" r="2" fill="#F2D94E" /></g>,
  },
  // Garçon-arbre (나무도령) : tronc, feuillage en couronne, racines
  목: {
    body: '#8A5E3A', belly: '#B98A5E', eye: '#F6E7B0',
    back: <>{[[60, 50], [100, 30], [140, 50], [80, 34], [120, 34]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="26" fill={i % 2 ? '#4E9A4A' : '#3E7A3A'} />)}</>,
    under: <path d="M70 120 q6 -10 0 -20 M130 120 q-6 -10 0 -20" stroke="#6A4428" strokeWidth="3" fill="none" />,
    front: <path d="M60 184 Q66 170 76 176 M90 186 Q96 172 104 186 M124 176 Q134 170 140 184" stroke="#6A4428" strokeWidth="6" fill="none" strokeLinecap="round" />,
  },
  // Oneuri : jeune fille du jardin des saisons, fleurs des quatre saisons
  오: {
    body: '#D97A9A', belly: '#F7D9E2', head: '#F2D6B8', eye: INK,
    top: <><path d="M58 76 Q58 36 100 34 Q142 36 142 76 Q128 54 100 54 Q72 54 58 76Z" fill="#2E2E3C" />{[['#F2A7C0', 64], ['#4E9A4A', 86], ['#E36A3A', 114], ['#FFFFFF', 136]].map(([c, x], i) => <circle key={i} cx={x} cy={44 - (i % 2) * 6} r="7" fill={c as string} stroke="#B07A8A" strokeWidth="1.5" />)}</>,
    front: <g transform="translate(150 150)"><rect x="-3" y="-30" width="6" height="40" fill="#6A4428" /><circle cy="-34" r="10" fill="#F2A7C0" /></g>,
  },
  // Jacheongbi : déesse de l'agriculture, gerbe de céréales, fleurs magiques
  자: {
    body: '#C9A24A', belly: '#F2E2B0', head: '#F2D6B8', eye: INK,
    top: <><path d="M58 76 Q58 36 100 34 Q142 36 142 76 Q128 54 100 54 Q72 54 58 76Z" fill="#2E2E3C" /><path d="M86 30 L100 14 L114 30Z" fill="#E7B53B" /></>,
    front: <g transform="translate(150 160) rotate(-15)">{[-8, 0, 8].map((x) => <g key={x}><path d={`M${x} 0 V-50`} stroke="#A57E22" strokeWidth="3" />{[-46, -38, -30].map((y) => <ellipse key={y} cx={x} cy={y} rx="4" ry="6" fill="#E7B53B" />)}</g>)}<path d="M-12 -6 H12" stroke="#C8323F" strokeWidth="4" /></g>,
  },
  // Grand-mère Mago (마고할미) : géante qui modèle les montagnes
  마: {
    body: '#7A6A5A', belly: '#B8A890', head: '#E2C6A8', eye: INK,
    back: <path d="M0 186 L40 120 L70 160 L110 96 L150 150 L200 110 L200 186Z" fill="#5E6A5A" />,
    top: <><path d="M54 82 Q50 30 100 30 Q150 30 146 82 Q130 52 100 52 Q70 52 54 82Z" fill="#E8E4DA" /><circle cx="100" cy="30" r="14" fill="#E8E4DA" /></>,
    under: <path d="M72 100 q6 4 12 0 M116 100 q6 4 12 0" stroke="#B8987A" strokeWidth="2" fill="none" />,
    front: <g transform="translate(48 160)"><circle r="14" fill="#9A9A92" /><circle cx="6" cy="-4" r="4" fill="#B8B8B0" /></g>,
  },
  // Mujangseung : gardien de l'eau de vie, géant barbu, gourde de vie
  생: {
    body: '#3E5A7A', belly: '#9AB6D2', head: '#D9B898', eye: INK,
    top: <><path d="M60 74 L58 30 H142 L140 74 Q120 54 100 54 Q80 54 60 74Z" fill="#1F2433" /></>,
    face: <path d="M74 112 Q100 170 126 112 Q114 124 100 120 Q86 124 74 112Z" fill="#2E2E3C" />,
    front: <g transform="translate(150 150)"><path d="M0 -24 Q14 -24 12 -10 Q24 4 14 18 Q0 28 -14 18 Q-24 4 -12 -10 Q-14 -24 0 -24Z" fill="#E9C46A" stroke="#A57E22" strokeWidth="2" /><path d="M-6 -2 q6 -8 12 0 q-6 8 -12 0Z" fill="#7FD0F2" /></g>,
  },

  // ───── Gardiens coréens (TOPIK 6 — mythes fondateurs) ─────
  // Hwanung : fils du Ciel, couronne, trois sceaux célestes (천부인)
  환: {
    body: '#F2E2B0', belly: '#FFFFFF', head: '#F2D6B8', eye: INK,
    back: <circle cx="100" cy="80" r="76" fill="#F6E7B0" opacity={0.6} />,
    top: <><path d="M66 56 L72 26 L86 44 L100 20 L114 44 L128 26 L134 56Z" fill="#E7B53B" stroke="#A57E22" strokeWidth="2" /><circle cx="100" cy="34" r="4" fill="#C8323F" /></>,
    front: <>{[[56, 168, 'mirror'], [100, 176, 'sword'], [144, 168, 'bell']].map(([x, y, k]) => <g key={k as string} transform={`translate(${x} ${y})`}>{k === 'mirror' ? <circle r="11" fill="#D9D4C8" stroke="#A57E22" strokeWidth="3" /> : k === 'sword' ? <path d="M0 -20 V10 M-7 4 H7" stroke="#A8B4C0" strokeWidth="4" /> : <path d="M-9 8 Q-10 -12 0 -12 Q10 -12 9 8Z" fill="#C9A24A" />}</g>)}</>,
  },
  // Ungnyeo : ourse devenue femme, oreilles d'ourse, armoise et ail
  웅: {
    body: '#6A4A34', belly: '#C9A98A', head: '#F2D6B8', eye: INK,
    top: <><circle cx="62" cy="50" r="16" fill="#6A4A34" /><circle cx="62" cy="50" r="8" fill="#C9A98A" /><circle cx="138" cy="50" r="16" fill="#6A4A34" /><circle cx="138" cy="50" r="8" fill="#C9A98A" /><path d="M64 78 Q64 44 100 44 Q136 44 136 78 Q120 60 100 60 Q80 60 64 78Z" fill="#2E2E3C" /></>,
    front: <><g transform="translate(56 166)"><path d="M0 0 V-30 M0 -20 l-8 -8 M0 -14 l8 -8 M0 -26 l6 -6" stroke="#5E8A4A" strokeWidth="4" strokeLinecap="round" /></g><g transform="translate(146 170)"><path d="M0 -16 Q14 -10 10 4 Q0 12 -10 4 Q-14 -10 0 -16Z" fill="#F6F3EC" stroke="#C9C2B4" strokeWidth="2" /><path d="M0 -16 V2" stroke="#C9C2B4" strokeWidth="1.5" /></g></>,
  },
  // Jumong : archer né d'un œuf, arc tendu, carquois
  주: {
    body: '#2F5D8A', belly: '#A8C4DE', head: '#F2D6B8', eye: INK,
    back: <path d="M40 60 Q10 110 40 160" stroke="#8A5A34" strokeWidth="6" fill="none" />,
    top: <><path d="M62 74 Q62 40 100 40 Q138 40 138 74 Q120 58 100 58 Q80 58 62 74Z" fill="#2E2E3C" /><path d="M70 50 H130" stroke="#C8323F" strokeWidth="5" /></>,
    front: <><path d="M40 60 L40 160" stroke="#E9D9B0" strokeWidth="2" /><path d="M40 110 H140 M132 104 L144 110 L132 116" stroke="#6A4428" strokeWidth="3" fill="none" /><g transform="translate(160 170)"><ellipse rx="14" ry="18" fill="#F6F3EC" stroke="#C9C2B4" strokeWidth="2" /><path d="M-10 -2 L-4 4 L2 -4 L8 2" stroke="#C9C2B4" strokeWidth="2" fill="none" /></g></>,
  },
  // Bak Hyeokgeose : roi né d'un œuf de lumière, cheval blanc, halo
  박: {
    body: '#F6F3EC', belly: '#FFFFFF', head: '#F2D6B8', eye: INK,
    back: <>{Array.from({ length: 12 }, (_, i) => <path key={i} d="M0 -64 L4 -84 L-4 -84Z" fill="#F2D94E" transform={`translate(100 90) rotate(${i * 30})`} />)}<circle cx="100" cy="90" r="64" fill="#FFF3B0" opacity={0.7} /></>,
    top: <path d="M70 52 H130 L124 34 H76Z" fill="#E7B53B" stroke="#A57E22" strokeWidth="2" />,
    front: <g transform="translate(154 166)"><path d="M-14 0 Q-12 -20 4 -20 L14 -28 L12 -14 Q18 -4 10 2Z" fill="#FFFFFF" stroke="#C9C2B4" strokeWidth="2" /></g>,
  },
  // Esprit de la cloche d'Emille : grande cloche de bronze, ondes sonores
  종: {
    body: '#7A8A6A', belly: '#9AAA8A', eye: '#F6E7B0',
    back: <><path d="M40 170 Q30 60 100 40 Q170 60 160 170Z" fill="#5E6E4E" /><path d="M14 120 q-10 20 0 40 M186 120 q10 20 0 40 M4 110 q-14 30 0 60 M196 110 q14 30 0 60" stroke="#A8C4A0" strokeWidth="3" fill="none" /></>,
    top: <path d="M84 40 Q84 18 100 18 Q116 18 116 40" stroke="#4E5E3E" strokeWidth="8" fill="none" />,
    front: <g transform="translate(100 168)"><ellipse rx="14" ry="8" fill="#C9A24A" /><path d="M-6 0 l6 -4 l6 4 l-6 4Z" fill="#8A6A2A" /></g>,
  },
  // Manpasikjeok : flûte magique qui apaise les vagues, dragon de la mer de l'Est
  적: {
    body: '#2F8F9A', belly: '#BDE6EA', eye: '#FFFFFF',
    back: <path d="M10 170 Q40 150 60 170 T110 170 T160 170 T200 170 L200 200 L10 200Z" fill="#3F8FD9" opacity={0.7} />,
    top: <><path d="M72 52 Q62 26 76 16 Q74 36 86 46Z M128 52 Q138 26 124 16 Q126 36 114 46Z" fill="#E7B53B" /></>,
    face: <path d="M78 104 Q50 100 42 118 M122 104 Q150 100 158 118" stroke="#E7B53B" strokeWidth="3" fill="none" strokeLinecap="round" />,
    front: <g transform="translate(100 140) rotate(-20)"><rect x="-50" y="-5" width="100" height="10" rx="5" fill="#7A9A4A" />{[-30, -14, 2, 18, 34].map((x) => <circle key={x} cx={x} cy="0" r="2.5" fill="#3A4A2A" />)}<path d="M-50 -5 V5 M-20 -5 V5 M10 -5 V5" stroke="#5A7A3A" strokeWidth="2" /></g>,
  },
  // Cheoyong : danseur au masque rouge, chapeau de fleurs de pivoine
  처: {
    body: '#2F5D8A', belly: '#E7B53B', head: '#C8553D', eye: '#FFFFFF',
    top: <><path d="M62 60 Q62 30 100 26 Q138 30 138 60Z" fill="#141418" />{[[70, 34], [100, 22], [130, 34]].map(([x, y], i) => <g key={i}><circle cx={x} cy={y} r="10" fill="#E36A8A" /><circle cx={x} cy={y} r="4" fill="#F2D94E" /></g>)}</>,
    face: <><path d="M88 96 Q100 90 112 96 L100 112Z" fill="#A83A2A" /><path d="M82 118 Q100 128 118 118" stroke={INK} strokeWidth="3" fill="none" /></>,
    front: <><path d="M40 120 Q20 140 30 170" stroke="#F6F3EC" strokeWidth="10" fill="none" strokeLinecap="round" /><path d="M160 120 Q180 140 170 170" stroke="#F6F3EC" strokeWidth="10" fill="none" strokeLinecap="round" /></>,
  },
  // Dangun : roi fondateur, robe dorée, sceptre de l'arbre sacré, mont Taebaek
  단: {
    body: '#A57E22', belly: '#F2E2B0', head: '#F2D6B8', eye: INK,
    back: <path d="M0 190 L60 90 L100 130 L140 70 L200 190Z" fill="#5E6A5A" opacity={0.7} />,
    top: <><path d="M64 60 L68 22 H132 L136 60Z" fill="#141418" /><path d="M64 44 H136" stroke="#E7B53B" strokeWidth="4" /><circle cx="100" cy="32" r="5" fill="#3E8E6B" /></>,
    face: <path d="M82 112 Q100 150 118 112 Q100 122 82 112Z" fill="#3B2F26" />,
    front: <g transform="translate(156 176)"><path d="M0 0 V-70" stroke="#6A4428" strokeWidth="5" /><circle cy="-76" r="14" fill="#3E7A3A" /><circle cx="-8" cy="-82" r="8" fill="#4E9A4A" /></g>,
  },

  // ───── Gardiens japonais ─────
  // Kappa : carapace, bec, assiette d'eau sur la tête
  河: {
    body: '#5FA85A', belly: '#E8D98C', eye: INK,
    back: <ellipse cx="100" cy="132" rx="62" ry="54" fill="#3F6F3B" stroke="#2D5229" strokeWidth="4" />,
    top: <><ellipse cx="100" cy="44" rx="30" ry="9" fill="#DDEFF5" stroke="#9CC6D1" strokeWidth="3" /><path d="M64 56 l8 -14 l6 12 l8 -14 l6 12 l8 -12 l6 12 l8 -12 l6 14 l8 -12 l6 14" stroke="#2E5A2A" strokeWidth="5" fill="none" strokeLinejoin="round" /></>,
    face: <path d="M86 98 Q100 92 114 98 L100 112Z" fill="#E7B53B" stroke="#B88A1E" strokeWidth="2" />,
  },
  // Tanuki : masque sombre, oreilles rondes, feuille sur la tête
  狸: {
    body: '#9A6B45', belly: '#E9D3B0', eye: '#FFFFFF',
    back: <path d="M150 150 Q190 150 182 112 Q170 130 146 128Z" fill="#7A5235" />,
    top: <><circle cx="66" cy="54" r="14" fill="#6E4A2F" /><circle cx="134" cy="54" r="14" fill="#6E4A2F" /><path d="M96 34 Q112 14 124 30 Q112 40 96 34Z" fill="#6DA84E" /><path d="M96 34 L120 26" stroke="#4E7F36" strokeWidth="2" /></>,
    under: <><ellipse cx="80" cy="86" rx="20" ry="15" fill="#4A3020" /><ellipse cx="120" cy="86" rx="20" ry="15" fill="#4A3020" /></>,
    face: <ellipse cx="100" cy="102" rx="9" ry="6" fill={INK} />,
  },
  // Kitsune : renarde blanche, marques vermillon, trois queues
  狐: {
    body: '#F4EFE6', belly: '#FFFFFF', eye: INK,
    back: <>{[-30, 0, 30].map((a) => <path key={a} d="M100 150 Q150 120 170 70 Q182 110 150 150Z" fill="#F4EFE6" stroke="#E2D7C5" strokeWidth="3" transform={`rotate(${a} 100 150)`} />)}{[-30, 0, 30].map((a) => <path key={a} d="M163 80 Q170 72 170 70 Q176 86 168 96Z" fill="#E36A3A" transform={`rotate(${a} 100 150)`} />)}</>,
    top: <>{ear(56, false, '#F4EFE6', '#F2A7BB')}{ear(144, true, '#F4EFE6', '#F2A7BB')}</>,
    face: <><path d="M68 72 Q78 64 86 74" stroke="#D2352F" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M114 74 Q122 64 132 72" stroke="#D2352F" strokeWidth="4" fill="none" strokeLinecap="round" /><path d="M100 56 v10" stroke="#D2352F" strokeWidth="4" strokeLinecap="round" /><path d="M94 100 L106 100 L100 107Z" fill={INK} /></>,
  },
  // Tengu de la montagne : visage rouge, long nez, ailes, petite coiffe
  山: {
    body: '#3E4C6B', belly: '#E9DCC3', head: '#D9483B', eye: '#FFFFFF',
    back: <><path d="M60 120 Q10 90 18 150 Q40 140 62 150Z" fill="#2A2F3A" /><path d="M140 120 Q190 90 182 150 Q160 140 138 150Z" fill="#2A2F3A" /></>,
    top: <><path d="M86 42 L114 42 L108 26 L92 26Z" fill={INK} /><path d="M60 62 Q100 40 140 62" stroke="#FFFFFF" strokeWidth="8" fill="none" strokeLinecap="round" /></>,
    face: <path d="M94 96 Q100 92 106 96 L134 107 Q137 113 131 114 L100 108Z" fill="#C53A2E" stroke="#A12C22" strokeWidth="2" />,
  },
  // Maneki-neko : chat porte-bonheur, patte levée, grelot et pièce d'or
  招: {
    body: '#FBF8F1', belly: '#FFFFFF', eye: INK,
    back: <path d="M150 166 Q186 168 182 140" stroke="#FBF8F1" strokeWidth="12" fill="none" strokeLinecap="round" />,
    top: <>{ear(58, false, '#FBF8F1', '#F2A7BB')}{ear(142, true, '#FBF8F1', '#F2A7BB')}<path d="M118 50 Q132 46 138 58" fill="#E9A25A" /><circle cx="128" cy="56" r="10" fill="#E9A25A" opacity={0.8} /></>,
    face: <><path d="M95 100 L105 100 L100 105Z" fill="#D2526A" /><path d="M60 98 H80 M60 106 H80 M120 98 H140 M120 106 H140" stroke="#C9C2B4" strokeWidth="2" strokeLinecap="round" /></>,
    front: <><path d="M60 128 Q100 140 140 128" stroke="#C8323F" strokeWidth="7" fill="none" strokeLinecap="round" /><circle cx="100" cy="140" r="7" fill="#E7B53B" stroke="#B88A1E" strokeWidth="2" /><ellipse cx="148" cy="96" rx="13" ry="18" fill="#FBF8F1" stroke="#E2D7C5" strokeWidth="2" /><path d="M141 84 v6 M148 82 v7 M155 84 v6" stroke="#E2D7C5" strokeWidth="2" strokeLinecap="round" /><ellipse cx="100" cy="164" rx="16" ry="11" fill="#E7B53B" stroke="#B88A1E" strokeWidth="2" /><text x="100" y="169" textAnchor="middle" fontSize="12" fontWeight="900" fill="#8A6414">千</text></>,
  },
  // Raijū : bête de l'orage, fourrure hérissée, queue en éclair
  雷: {
    body: '#4F5DB8', belly: '#F6E7A8', eye: '#FFFFFF',
    back: <><path d="M146 160 L176 128 L162 126 L190 88 L150 120 L164 122 L138 150Z" fill="#FFD84A" stroke="#E0A800" strokeWidth="2" strokeLinejoin="round" />{[[34, 70], [176, 54]].map(([x, y], i) => <path key={i} d={`M${x} ${y} l8 -14 l-2 10 l8 -2 l-10 16 l2 -10Z`} fill="#FFD84A" />)}</>,
    top: <><path d="M62 70 L58 36 L78 52 L86 26 L98 46 L110 24 L118 48 L136 32 L138 66Z" fill="#3D4895" />{ear(56, false, '#4F5DB8', '#8F9BE0')}{ear(144, true, '#4F5DB8', '#8F9BE0')}</>,
    face: <><ellipse cx="100" cy="104" rx="14" ry="9" fill="#6C79D0" /><ellipse cx="100" cy="100" rx="6" ry="4" fill={INK} /></>,
  },
  // Chat-boulier : chat tigré qui tient un boulier
  算: {
    body: '#E8A64A', belly: '#FFF1D6', eye: INK,
    back: <path d="M148 160 Q196 150 186 104" stroke="#E8A64A" strokeWidth="14" fill="none" strokeLinecap="round" />,
    top: <>{ear(58, false, '#E8A64A', '#F7C9A0')}{ear(142, true, '#E8A64A', '#F7C9A0')}<path d="M92 46 l4 12 M100 44 v14 M108 46 l-4 12" stroke="#C47A22" strokeWidth="4" strokeLinecap="round" /></>,
    face: <><path d="M95 100 L105 100 L100 105Z" fill="#D2526A" /><path d="M60 98 H80 M60 106 H80 M120 98 H140 M120 106 H140" stroke={INK} strokeWidth="2" strokeLinecap="round" /></>,
    front: <g transform="translate(70 128)"><rect width="60" height="40" rx="4" fill="none" stroke="#7A4E2D" strokeWidth="5" />{[10, 20, 30].map((y) => <g key={y}><path d={`M2 ${y} H58`} stroke="#7A4E2D" strokeWidth="2" />{[12, 22, 40, 50].map((x, i) => <circle key={x} cx={x} cy={y} r="4" fill={i < 2 ? '#C8323F' : '#E7B53B'} />)}</g>)}</g>,
  },
  // Oni : peau rouge, cornes, cheveux en bataille, massue
  鬼: {
    body: '#D9483B', belly: '#F2C14E', eye: '#FFFFFF',
    top: <><path d="M74 58 L62 18 L90 46Z" fill="#F2C14E" stroke="#C9962A" strokeWidth="2" /><path d="M126 58 L138 18 L110 46Z" fill="#F2C14E" stroke="#C9962A" strokeWidth="2" /></>,
    under: <path d="M56 78 Q56 40 100 42 Q144 40 144 78 Q134 58 120 62 Q108 50 98 60 Q86 50 76 62 Q64 58 56 78Z" fill={INK} />,
    face: <><path d="M86 108 L90 116 L94 108 M106 108 L110 116 L114 108" fill="#FFFFFF" /><path d="M84 106 Q100 114 116 106" stroke={INK} strokeWidth="3" fill="none" /></>,
    front: <g transform="translate(142 96) rotate(20)"><rect x="-7" y="0" width="14" height="70" rx="6" fill="#6B4A2E" />{[10, 26, 42].map((y) => <circle key={y} cx="0" cy={y} r="3" fill="#C9C2B4" />)}</g>,
  },
  // Dragon des caractères : museau, cornes, moustaches, ventre écaillé
  龍: {
    body: '#2F8F7A', belly: '#E9D98C', eye: '#FFFFFF',
    back: <path d="M150 150 Q200 130 190 80 Q176 110 156 112 Q170 96 160 80" stroke="#2F8F7A" strokeWidth="16" fill="none" strokeLinecap="round" />,
    top: <><path d="M70 50 Q60 24 74 14 Q72 34 84 44Z" fill="#E7B53B" /><path d="M130 50 Q140 24 126 14 Q128 34 116 44Z" fill="#E7B53B" /><path d="M86 40 l6 -10 l6 10 l6 -10 l6 10" stroke="#1E6B5B" strokeWidth="4" fill="none" /></>,
    face: <><ellipse cx="100" cy="104" rx="24" ry="14" fill="#3FA68E" /><circle cx="92" cy="102" r="2.5" fill={INK} /><circle cx="108" cy="102" r="2.5" fill={INK} /><path d="M76 104 Q50 100 40 120 M124 104 Q150 100 160 120" stroke="#E7B53B" strokeWidth="3" fill="none" strokeLinecap="round" /></>,
  },
  // Karasu-tengu : corbeau bleu nuit, bec jaune, ailes
  天: {
    body: '#33416B', belly: '#C9D3EA', eye: '#FFFFFF',
    back: <><path d="M58 116 Q4 76 14 150 Q36 132 60 150Z" fill="#232C49" /><path d="M142 116 Q196 76 186 150 Q164 132 140 150Z" fill="#232C49" /></>,
    top: <><path d="M88 42 L112 42 L106 28 L94 28Z" fill={INK} /><path d="M72 52 Q100 36 128 52" stroke="#4A5A8C" strokeWidth="6" fill="none" /></>,
    face: <path d="M88 96 Q100 88 112 96 L100 122Z" fill="#E7B53B" stroke="#B88A1E" strokeWidth="2" />,
  },
  // Komainu : chien-lion de pierre, crinière bouclée dorée
  狛: {
    body: '#A7A39A', belly: '#D9D4C8', eye: INK,
    back: <>{Array.from({ length: 9 }, (_, i) => <circle key={i} cx={100 + Math.cos((i / 9) * Math.PI * 2) * 52} cy={86 + Math.sin((i / 9) * Math.PI * 2) * 50} r="17" fill="#C9A24A" stroke="#A88331" strokeWidth="3" />)}</>,
    top: <><circle cx="68" cy="54" r="10" fill="#8F8B82" /><circle cx="132" cy="54" r="10" fill="#8F8B82" /></>,
    face: <><ellipse cx="100" cy="104" rx="16" ry="10" fill="#8F8B82" /><ellipse cx="100" cy="98" rx="7" ry="5" fill={INK} /><path d="M80 66 Q88 60 94 68 M106 68 Q112 60 120 66" stroke="#6E6A62" strokeWidth="4" fill="none" strokeLinecap="round" /></>,
  },
  // Baku : tapir des rêves, trompe, étoiles
  獏: {
    body: '#8E7BC2', belly: '#D9CFF0', eye: INK,
    back: <>{[[40, 70], [168, 60], [176, 110]].map(([x, y], i) => <path key={i} d={`M${x} ${y - 8} L${x + 3} ${y - 2} L${x + 9} ${y} L${x + 3} ${y + 2} L${x} ${y + 8} L${x - 3} ${y + 2} L${x - 9} ${y} L${x - 3} ${y - 2}Z`} fill="#FFE08A" />)}</>,
    top: <><ellipse cx="64" cy="58" rx="12" ry="16" fill="#7564A8" /><ellipse cx="136" cy="58" rx="12" ry="16" fill="#7564A8" /></>,
    face: <path d="M90 96 Q100 92 110 96 Q112 120 104 132 Q98 138 94 130 Q100 122 96 110Z" fill="#7F6BB5" stroke="#6555A0" strokeWidth="2" />,
  },
  // Grue : blanche, calotte rouge, long bec, plumes noires
  鶴: {
    body: '#F7F5F0', belly: '#FFFFFF', head: '#F7F5F0', eye: INK,
    back: <><path d="M150 150 Q190 160 194 130 Q176 140 152 128Z" fill={INK} /><path d="M56 120 Q14 100 22 150 Q40 140 60 150Z" fill="#E8E4DA" /><path d="M144 120 Q186 100 178 150 Q160 140 140 150Z" fill="#E8E4DA" /></>,
    top: <ellipse cx="100" cy="46" rx="18" ry="10" fill="#D2352F" />,
    face: <><path d="M94 96 L100 92 L106 96 L102 132 L98 132Z" fill="#B9B2A3" /><path d="M64 118 Q100 136 136 118 L136 128 Q100 146 64 128Z" fill={INK} /></>,
  },
  // Kirin : cerf-dragon doré, bois, crinière de flammes
  麒: {
    body: '#D9A93E', belly: '#F6E3A8', eye: INK,
    back: <>{[0, 1, 2, 3, 4].map((i) => <path key={i} d="M0 0 Q-10 -20 0 -34 Q4 -18 12 -10Z" fill="#E36A3A" transform={`translate(${60 + i * 20} ${56 - Math.sin((i / 4) * Math.PI) * 10}) rotate(${-30 + i * 15})`} />)}</>,
    top: <><path d="M80 46 L72 18 M72 30 L62 22 M120 46 L128 18 M128 30 L138 22" stroke="#8A5A2B" strokeWidth="5" strokeLinecap="round" /></>,
    face: <><ellipse cx="100" cy="104" rx="18" ry="11" fill="#E9BE5A" /><circle cx="94" cy="102" r="2" fill={INK} /><circle cx="106" cy="102" r="2" fill={INK} />{[[70, 80], [130, 80], [84, 66], [116, 66]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="4" fill="#3FA68E" opacity={0.7} />)}</>,
  },
};

function Eyes({ mood, color, y = 84 }: { mood: BossMood; color: string; y?: number }) {
  if (mood === 'ko')
    return (
      <g stroke={color} strokeWidth="3.5" strokeLinecap="round">
        {[80, 120].map((x) => <path key={x} d={`M${x - 8} ${y - 8} L${x + 8} ${y + 8} M${x + 8} ${y - 8} L${x - 8} ${y + 8}`} />)}
      </g>
    );
  if (mood === 'hurt')
    return (
      <g stroke={color} strokeWidth="4" fill="none" strokeLinecap="round" strokeLinejoin="round">
        <path d={`M72 ${y - 6} L84 ${y} L72 ${y + 6}`} />
        <path d={`M128 ${y - 6} L116 ${y} L128 ${y + 6}`} />
      </g>
    );
  if (mood === 'laugh')
    return (
      <g stroke={color} strokeWidth="4" fill="none" strokeLinecap="round">
        <path d={`M72 ${y + 3} Q80 ${y - 7} 88 ${y + 3}`} />
        <path d={`M112 ${y + 3} Q120 ${y - 7} 128 ${y + 3}`} />
      </g>
    );
  return (
    <g>
      <g className="avatar-blink">
        <ellipse cx="80" cy={y} rx="7" ry="9" fill={color} />
        <ellipse cx="120" cy={y} rx="7" ry="9" fill={color} />
        {color !== '#FFFFFF' && <><circle cx="82.5" cy={y - 3} r="2.4" fill="#FFFFFF" /><circle cx="122.5" cy={y - 3} r="2.4" fill="#FFFFFF" /></>}
      </g>
      {mood === 'angry' && (
        <g stroke={INK} strokeWidth="5" strokeLinecap="round">
          <path d={`M68 ${y - 18} L90 ${y - 10}`} />
          <path d={`M132 ${y - 18} L110 ${y - 10}`} />
        </g>
      )}
    </g>
  );
}

function Mouth({ mood }: { mood: BossMood }) {
  if (mood === 'hurt' || mood === 'ko') return <ellipse cx="100" cy="118" rx="7" ry="5" fill={INK} />;
  if (mood === 'laugh' || mood === 'angry') return <path d="M86 114 Q100 130 114 114Z" fill={INK} />;
  return <path d="M92 116 Q100 122 108 116" stroke={INK} strokeWidth="3" fill="none" strokeLinecap="round" />;
}

/** Lanterne hantée (chōchin-obake) : la lanterne est le corps, un seul grand œil et une langue. */
function Lantern({ mood }: { mood: BossMood }) {
  return (
    <g>
      <rect x="82" y="22" width="36" height="10" rx="3" fill={INK} />
      <path d="M100 8 V22" stroke={INK} strokeWidth="3" />
      <ellipse cx="100" cy="100" rx="62" ry="72" fill="#F2E3C2" stroke="#D9C49A" strokeWidth="3" />
      {[50, 72, 94, 116, 138, 158].map((y) => <path key={y} d={`M${100 - Math.sqrt(Math.max(0, 1 - ((y - 100) / 72) ** 2)) * 62} ${y} Q100 ${y + 6} ${100 + Math.sqrt(Math.max(0, 1 - ((y - 100) / 72) ** 2)) * 62} ${y}`} stroke="#CDB688" strokeWidth="2" fill="none" />)}
      <rect x="82" y="168" width="36" height="10" rx="3" fill={INK} />
      <ellipse cx="100" cy="100" rx="70" ry="80" fill="#FFB65C" opacity={0.12} />
      {mood === 'ko' ? (
        <path d="M88 76 L112 100 M112 76 L88 100" stroke={INK} strokeWidth="5" strokeLinecap="round" />
      ) : (
        <g className={mood === 'hurt' ? undefined : 'avatar-blink'}>
          <ellipse cx="100" cy="86" rx="20" ry={mood === 'hurt' ? 4 : 18} fill="#FFFFFF" stroke={INK} strokeWidth="3" />
          {mood !== 'hurt' && <circle cx="104" cy="88" r="8" fill={INK} />}
        </g>
      )}
      <path d="M76 124 Q100 146 124 124" stroke={INK} strokeWidth="4" fill={mood === 'laugh' || mood === 'angry' ? INK : 'none'} />
      <path d="M100 132 Q110 160 98 172 Q92 160 96 136Z" fill="#D2526A" />
    </g>
  );
}

export function BossCreature({ glyph, mood = 'idle', size = 180, title }: { glyph: string; mood?: BossMood; size?: number; title?: string }) {
  if (glyph === '灯')
    return (
      <svg viewBox="0 0 200 200" width={size} height={size} role="img" aria-label={title ?? T("Gardien")} className="block overflow-visible">
        <Lantern mood={mood} />
      </svg>
    );
  const sp = SPECIES[glyph] ?? SPECIES['鬼'];
  const head = sp.head ?? sp.body;
  return (
    <svg viewBox="0 0 200 200" width={size} height={size} role="img" aria-label={title ?? T("Gardien")} className="block overflow-visible">
      {sp.back}
      {/* Pieds */}
      <ellipse cx="78" cy="182" rx="16" ry="9" fill={sp.body} stroke="rgb(0 0 0 / .15)" strokeWidth="2" />
      <ellipse cx="122" cy="182" rx="16" ry="9" fill={sp.body} stroke="rgb(0 0 0 / .15)" strokeWidth="2" />
      {/* Corps et ventre */}
      <ellipse cx="100" cy="140" rx="50" ry="44" fill={sp.body} />
      <ellipse cx="100" cy="148" rx="32" ry="30" fill={sp.belly} />
      {/* Bras */}
      <ellipse cx="54" cy="138" rx="12" ry="20" fill={sp.body} transform="rotate(20 54 138)" />
      <ellipse cx="146" cy="138" rx="12" ry="20" fill={sp.body} transform="rotate(-20 146 138)" />
      {/* Tête */}
      {sp.top}
      <circle cx="100" cy="88" r="46" fill={head} />
      <ellipse cx="72" cy="104" rx="8" ry="5" fill="#F2A7A0" opacity={0.5} />
      <ellipse cx="128" cy="104" rx="8" ry="5" fill="#F2A7A0" opacity={0.5} />
      {sp.under}
      <Eyes mood={mood} color={sp.eye ?? INK} />
      {sp.face}
      {!['河', '天', '鶴', '獏', '해', '범', '용', '두', '까', '삼', '탈', '봉', '백', '산', '록', '변', '업', '억', '강', '개', '연', '목', '마', '생', '종', '적', '처', '단', '毕', '¡', 'ß', '♔', '♟', '♕', '♢', '♤', '♡', '♘', '♖', '☾', '✠', '❖', '✥', '☄', '♛', '⚔', '☤', '♨', '⚒', '❀', '⚜', '☽', '✹', '✵', '✶', '❈', '❁', 'ب', 'ح', 'ل', 'ر', 'È', 'à', 'è', 'ô', 'î', 'æ', 'Ï', '&', '÷', '≈', '↑', '№', '⌂'].includes(glyph) && <Mouth mood={mood} />}
      {sp.front}
    </svg>
  );
}
