# Alphabet arabe : définitions communes à l'onglet Caractères (content/characters/arabic.json) et aux deux premières îles
# du parcours CIMA A1. Même slug = même notion = maîtrise partagée. Trois familles, jamais mélangées dans un même exercice :
#   - lettres seules (ب) : la voix lit leur nom (بَاء) ;
#   - syllabes vocalisées (بَ, بَا, هَلْ) ;
#   - formes liées (بـ ـبـ ـب), notées avec le trait de liaison : début, milieu, fin d'un mot.
# Usage : python3 scripts/ar_alphabet.py   (écrit l'onglet Caractères)
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from ar_common import item, t, ROOT, DICO, P_DICT, translit
import kq_content

# slug : lettre, nom vocalisé, nom latin, son (français, anglais), se lie à la lettre suivante ?
ALPHABET = {
  'alif': ('ا', 'أَلِف', 'alif', ('ā', 'ā'), False),
  'ba': ('ب', 'بَاء', 'bāʾ', ('b', 'b'), True),
  'ta': ('ت', 'تَاء', 'tāʾ', ('t', 't'), True),
  'tha': ('ث', 'ثَاء', 'thāʾ', ('th (think)', 'th (as in think)'), True),
  'jim': ('ج', 'جِيم', 'jīm', ('j', 'j'), True),
  'hha': ('ح', 'حَاء', 'ḥāʾ', ('ḥ (h soufflé)', 'ḥ (breathy h)'), True),
  'kha': ('خ', 'خَاء', 'khāʾ', ('kh (jota)', 'kh (as in loch)'), True),
  'dal': ('د', 'دَال', 'dāl', ('d', 'd'), False),
  'dhal': ('ذ', 'ذَال', 'dhāl', ('dh (this)', 'dh (as in this)'), False),
  'ra': ('ر', 'رَاء', 'rāʾ', ('r (roulé)', 'r (rolled)'), False),
  'zay': ('ز', 'زَاي', 'zāy', ('z', 'z'), False),
  'sin': ('س', 'سِين', 'sīn', ('s', 's'), True),
  'shin': ('ش', 'شِين', 'shīn', ('sh (chat)', 'sh (as in ship)'), True),
  'sad': ('ص', 'صَاد', 'ṣād', ('ṣ (s emphatique)', 'ṣ (emphatic s)'), True),
  'dad': ('ض', 'ضَاد', 'ḍād', ('ḍ (d emphatique)', 'ḍ (emphatic d)'), True),
  'tta': ('ط', 'طَاء', 'ṭāʾ', ('ṭ (t emphatique)', 'ṭ (emphatic t)'), True),
  'zza': ('ظ', 'ظَاء', 'ẓāʾ', ('ẓ (dh emphatique)', 'ẓ (emphatic dh)'), True),
  'ayn': ('ع', 'عَيْن', 'ʿayn', ('ʿ (gorge serrée)', 'ʿ (tight throat)'), True),
  'ghayn': ('غ', 'غَيْن', 'ghayn', ('gh (r de Paris)', 'gh (French r)'), True),
  'fa': ('ف', 'فَاء', 'fāʾ', ('f', 'f'), True),
  'qaf': ('ق', 'قَاف', 'qāf', ('q (k guttural)', 'q (guttural k)'), True),
  'kaf': ('ك', 'كَاف', 'kāf', ('k', 'k'), True),
  'lam': ('ل', 'لَام', 'lām', ('l', 'l'), True),
  'mim': ('م', 'مِيم', 'mīm', ('m', 'm'), True),
  'nun': ('ن', 'نُون', 'nūn', ('n', 'n'), True),
  'ha': ('ه', 'هَاء', 'hāʾ', ('h', 'h'), True),
  'waw': ('و', 'وَاو', 'wāw', ('w / ū', 'w / ū'), False),
  'ya': ('ي', 'يَاء', 'yāʾ', ('y / ī', 'y / ī'), True),
}
assert len(ALPHABET) == 28

LETTER = {k: item(f'al-{k}', 'kana', g, name, latin, sound) for k, (g, name, latin, sound, _) in ALPHABET.items()}
SPECIAL = {
  'hamza': item('al-hamza', 'kana', 'ء', 'هَمْزَة', 'hamza', ('ʾ (coup de glotte)', 'ʾ (glottal stop)')),
  'marbuta': item('al-marbuta', 'kana', 'ة', 'تَاء مَرْبُوطَة', 'tāʾ marbūṭa', ('a (féminin)', 'a (feminine)')),
  'maqsura': item('al-maqsura', 'kana', 'ى', 'أَلِف مَقْصُورَة', 'alif maqṣūra', ('ā (en fin de mot)', 'ā (at the end of a word)')),
}

def forms(k):
    """Formes liées d'une lettre : début, milieu, fin (fin seulement si elle ne s'attache pas à la suivante)."""
    g, _, latin, sound, joins = ALPHABET[k]
    s = sound[0].split(' (')[0]
    full = [('i', g + 'ـ', ('au début d’un mot', 'at the start of a word')), ('m', 'ـ' + g + 'ـ', ('au milieu d’un mot', 'in the middle of a word')), ('f', 'ـ' + g, ('à la fin d’un mot', 'at the end of a word'))]
    if not joins: full = [('f', 'ـ' + g, ('après une lettre liée', 'after a joined letter'))]
    return [item(f'al-{k}-{p}', 'kana', f, f, latin, (f'{s} {w[0]}', f'{s} {w[1]}')) for p, f, w in full]

FORMS = {k: forms(k) for k in ALPHABET}

def SY(slug, front):
    r = translit(front)
    return item(f'al-s-{slug}', 'kana', front, front, r, (r, r))

# ─── Voyelles et syllabes ───
S_SHORT = [SY('ba', 'بَ'), SY('bi', 'بِ'), SY('bu', 'بُ'), SY('ka', 'كَ'), SY('ki', 'كِ'), SY('ku', 'كُ')]
S_LONG = [SY('baa', 'بَا'), SY('bii', 'بِي'), SY('buu', 'بُو'), SY('naa', 'نَا'), SY('nii', 'نِي'), SY('nuu', 'نُو')]
S_CLOSED = [SY('hal', 'هَلْ'), SY('qul', 'قُلْ'), SY('an', 'عَنْ')]
S_DOUBLE = [SY('umm', 'أُمّ'), SY('hubb', 'حُبّ'), SY('kull', 'كُلّ')]
S_TANWIN = [SY('dun', 'دٌ'), SY('dan', 'دًا'), SY('din', 'دٍ')]
S_LAMALIF = [SY('laa', 'لَا')]
S_FATHA = [SY(k + '-a', ALPHABET[k][0] + '\u064e') for k in ALPHABET if k not in ('alif', 'ba', 'kaf')]

G1, G2, G3 = ['alif', 'ba', 'ta', 'tha', 'nun'], ['jim', 'hha', 'kha', 'ha'], ['dal', 'dhal', 'ra', 'zay', 'waw']
G4, G5, G6 = ['sin', 'shin', 'sad', 'dad'], ['tta', 'zza', 'ayn', 'ghayn'], ['fa', 'qaf', 'kaf', 'lam', 'mim', 'ya']
letters = lambda ks: [LETTER[k] for k in ks]
flat = lambda ks: [f for k in ks for f in FORMS[k]]

def section(slug, glyph, title, description, groups):
    return {'slug': slug, 'glyph': glyph, 'title': t(title), 'description': t(description),
            'groups': [{'slug': f'{slug}-{i + 1}', 'title': t(gt), 'items': items} for i, (gt, items) in enumerate(groups)]}

CATALOG = {
  'contentVersion': '2026.12.22',
  'language': 'ar',
  'notice': t(('L’arabe se lit de droite à gauche et toutes ses lettres sont des consonnes ou des voyelles longues ; les voyelles brèves sont de petits signes posés dessus ou dessous. La translittération note les sons sans équivalent en français : ḥ, ʿ, ṣ…',
               'Arabic is read from right to left, and all its letters are consonants or long vowels; short vowels are small marks placed above or below. The transliteration marks the sounds that English lacks: ḥ, ʿ, ṣ…')),
  'sections': [
    section('ar-lettres', 'ا', ('Lettres', 'Letters'), ('Les 28 lettres de l’alphabet, rangées par silhouette : beaucoup ne se distinguent que par leurs points. La voix lit leur nom.', 'The 28 letters of the alphabet, grouped by outline: many differ only by their dots. The voice reads their name.'), [
      (('La famille de ب', 'The ب family'), letters(G1)), (('La famille de ج, et ه', 'The ج family, and ه'), letters(G2)), (('Celles qui ne s’attachent pas à gauche', 'Those that don’t join on the left'), letters(G3)),
      (('Les dents : س et ص', 'The teeth: س and ص'), letters(G4)), (('Les sons de gorge', 'Throat sounds'), letters(G5)), (('Les dernières lettres', 'The last letters'), letters(G6)),
      (('Signes spéciaux', 'Special signs'), list(SPECIAL.values())),
    ]),
    section('ar-formes', 'ـع', ('Formes liées', 'Joined forms'), ('Dans un mot, les lettres se tiennent par la main : la même lettre change un peu de forme au début, au milieu et à la fin.', 'Inside a word, letters hold hands: the same letter changes shape slightly at the start, in the middle and at the end.'), [
      (('Formes de la famille de ب', 'Forms of the ب family'), flat(G1)), (('Formes de la famille de ج, et de ه', 'Forms of the ج family, and of ه'), flat(G2)), (('Formes des lettres qui ne s’attachent pas à gauche', 'Forms of the letters that don’t join on the left'), flat(G3)),
      (('Formes de س et ص', 'Forms of س and ص'), flat(G4)), (('Formes des sons de gorge', 'Forms of the throat sounds'), flat(G5)), (('Formes des dernières lettres', 'Forms of the last letters'), flat(G6)),
    ]),
    section('ar-syllabes', 'بَ', ('Voyelles et syllabes', 'Vowels and syllables'), ('Trois voyelles brèves, trois longues, et trois petits signes : le sukūn (pas de voyelle), la shadda (lettre doublée) et le tanwīn (n final).', 'Three short vowels, three long ones, and three small signs: the sukūn (no vowel), the shadda (doubled letter) and the tanwīn (final n).'), [
      (('Voyelles brèves', 'Short vowels'), S_SHORT), (('Voyelles longues', 'Long vowels'), S_LONG + S_LAMALIF), (('Sukūn, shadda et tanwīn', 'Sukūn, shadda and tanwīn'), S_CLOSED + S_DOUBLE + S_TANWIN), (('Chaque lettre avec la voyelle a', 'Each letter with the vowel a'), S_FATHA),
    ]),
  ],
}

if __name__ == '__main__':
    slugs = [i['slug'] for s in CATALOG['sections'] for g in s['groups'] for i in g['items']]
    assert len(slugs) == len(set(slugs)), 'slug en double'
    json.dump(CATALOG, open(os.path.join(ROOT, 'content/characters/arabic.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    DICO.update(kq_content.EN)
    json.dump(DICO, open(P_DICT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"Alphabet arabe : {len(slugs)} notions en {sum(len(s['groups']) for s in CATALOG['sections'])} groupes")
