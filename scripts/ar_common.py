# Outils communs au parcours d'arabe littéraire (CIMA) : translittération, notions, exemples, île finale et écriture du niveau.
# Tout l'arabe est écrit entièrement vocalisé ; la translittération est calculée à partir des voyelles (une voyelle
# oubliée arrête le script), et les textes sans voyelles de l'examen sont obtenus en les retirant.
# Les phrases gardent les finales de cas à l'intérieur et se terminent à la pause, comme on les prononce : هٰذَا كِتَابٌ جَدِيد.
import os, sys, json, re
sys.path.insert(0, os.path.dirname(__file__))
from kq_content import *
import kq_content
import de_common  # remplace kq_content.t : un texte déjà traduit garde sa traduction
from de_common import t, _load_taken, _meaning, ADOPTED, OTHER_LEVELS, GOETHE_PATHS

CIMA_PATHS = [f'content/cima{c}/cima{c}.json' for c in ('a1', 'a2', 'b1', 'b2', 'c1', 'c2')]

# ─── Translittération ───
FATHA, DAMMA, KASRA, SUKUN, SHADDA, FATHATAN, DAMMATAN, KASRATAN, DAGGER = '\u064e', '\u064f', '\u0650', '\u0652', '\u0651', '\u064b', '\u064c', '\u064d', '\u0670'
MARKS = {FATHA: 'a', DAMMA: 'u', KASRA: 'i', SUKUN: '', FATHATAN: 'an', DAMMATAN: 'un', KASRATAN: 'in', DAGGER: 'ā'}
CONS = {'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'j', 'ح': 'ḥ', 'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r', 'ز': 'z', 'س': 's', 'ش': 'sh', 'ص': 'ṣ', 'ض': 'ḍ',
        'ط': 'ṭ', 'ظ': 'ẓ', 'ع': 'ʿ', 'غ': 'gh', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n', 'ه': 'h', 'و': 'w', 'ي': 'y',
        'ء': 'ʾ', 'أ': 'ʾ', 'إ': 'ʾ', 'ؤ': 'ʾ', 'ئ': 'ʾ'}
PUNCT = {'،': ',', '؟': '?', '؛': ';', '«': '“', '»': '”'}
DIGITS = {ord(a): str(i) for i, a in enumerate('٠١٢٣٤٥٦٧٨٩')}

def _units(word):
    """Découpe un mot en (lettre, redoublée ?, voyelle)."""
    out = []
    for ch in word:
        if ch == SHADDA: out[-1][1] = True
        elif ch in MARKS: out[-1][2] = ch if out[-1][2] is None else out[-1][2] + ch
        else: out.append([ch, False, None])
    return out

# Petits mots collés au suivant, séparés par un trait d'union (وَمَال → wa-māl), sauf quand la lettre appartient au mot (وَلَد).
GLUED = {'وَ': ('ولد', 'وجد', 'واحد', 'واد', 'واسع', 'وقت', 'وسخ', 'وحيد', 'وضع', 'وصل', 'وقف', 'وزير', 'وجه', 'وطن', 'ورد', 'وظيف', 'ورق', 'وظا', 'وصف', 'وعد', 'والد', 'وافق', 'وسيل', 'وسائل', 'وراء', 'وفاء', 'وثيق', 'واضح', 'وحده', 'وثق', 'واجب', 'وليم', 'وفق', 'وكال', 'واقف', 'ورث', 'وقع', 'وزع', 'وضح', 'وصي', 'وزن', 'وسيط', 'واثق', 'وظف', 'وفى'), 'لِ': ('لص', 'لماذا', 'لسان', 'لحم', 'لذيذ', 'لقاء', 'لقاح', 'لحي'), 'بِ': ('بنت', 'بنا', 'بلا', 'بكم', 'بطاق', 'بداي', 'بركة', 'بيئ', 'بطال', 'بضاع', 'بئر', 'بيع', 'بساط', 'بئس', 'بضع')}

def _word(word, after_vowel):
    if word[:2] in GLUED and len(bare(word)) > 2 and bare(word) not in ('وشك', 'وتر', 'وترا') and not word.startswith(('وَعْي', 'وَهْم', 'وَرَّاق')) and not bare(word).startswith(GLUED[word[:2]]):
        article = bare(word)[1:3] == 'ال' or (word[0] == 'ل' and bare(word)[1] == 'ل')
        if not article: return {'و': 'wa-', 'ل': 'li-', 'ب': 'bi-'}[word[0]] + _word(word[2:], True)
    if word.replace(SHADDA, '').replace(DAGGER, '').replace(FATHA, '') in ('الله', 'اللهِ', 'اللهُ'):
        end = {'ِ': 'i', 'ُ': 'u'}.get(word[-1], '')
        return ('' if after_vowel else 'a') + 'llāh' + end
    u = _units(word)
    s, i, prefix = '', 0, ''
    # Préfixes collés devant l'article : وَالـ, بِالـ, فَالـ, كَالـ, لِلـ
    if len(u) > 3 and u[0][0] in 'وبفك' and u[0][2] and u[1][0] == 'ا' and u[1][2] is None and u[2][0] == 'ل' and u[2][2] in (None, SUKUN) and not u[2][1]:
        prefix = CONS[u[0][0]] + MARKS[u[0][2]] + '-'; i = 1; after_vowel = True
    elif len(u) > 3 and u[0][0] == 'ل' and u[0][2] == KASRA and u[1][0] == 'ل' and u[1][2] in (None, SUKUN) and not u[1][1]:
        nxt = u[2]; art = CONS[nxt[0]] if nxt[1] else 'l'
        prefix = f'li-{art}-'; i = 2
        if nxt[1]: nxt[1] = False
    if i < 2 and len(u) > i + 2 and u[i][0] == 'ا' and u[i][2] is None and u[i + 1][0] == 'ل' and u[i + 1][2] in (None, SUKUN) and not u[i + 1][1]:
        nxt = u[i + 2]
        if nxt[0] == 'ا':  # الاِسْم : le lām prend la voyelle de liaison
            s += ('' if after_vowel else 'a') + 'l-'
        else:
            art = CONS[nxt[0]] if nxt[1] else 'l'
            s += ('' if after_vowel else 'a') + art + '-'
            nxt[1] = False
        i += 2
    s = prefix + s
    start = i
    while i < len(u):
        ch, dbl, v = u[i]
        last = i == len(u) - 1
        prev = u[i - 1][2] if i > start else None
        if ch == 'ا':
            if i == start:
                if v: s += MARKS[v]
                elif u[i + 1][0] == 'ل' and u[i + 1][1]: s += '' if after_vowel or s else 'a'  # الَّذِي
                elif not (after_vowel or s): _fail(word, 'alif initial sans voyelle')
            elif prev == FATHATAN: pass
            elif prev == FATHA: s = s[:-1] + 'ā'
            elif u[i - 1][0] == 'و' and last: pass  # ـُوا : alif muet
            elif i == 1: pass  # بِاسْمِ : alif de liaison après un préfixe
            else: _fail(word, 'alif sans fatḥa avant')
        elif ch == 'آ': s += ('' if i == start else 'ʾ') + 'ā'
        elif ch == 'ى':
            if prev == FATHATAN: pass
            elif prev == FATHA: s = s[:-1] + 'ā'
            else: _fail(word, 'ى')
        elif ch == 'ة':
            if v is None or v == SUKUN: s += 'h' if s.endswith('ā') else ''  # à la pause : le a de la lettre précédente suffit ; حَيَاة → ḥayāh
            else: s += 't' + MARKS[v]
        elif ch == 'و' and v is None and not dbl and prev == DAMMA: s = s[:-1] + 'ū'
        elif ch == 'ي' and v is None and not dbl and prev == KASRA: s = s[:-1] + 'ī'
        elif ch in CONS:
            c = '' if ch in 'أإ' and i == start and not (s and not s.endswith('-')) else CONS[ch]
            if v is None and not last: _fail(word, f'{ch} sans voyelle')
            s += c * 2 if dbl else c
            if v: s += 'ā' if v in (DAGGER, FATHA + DAGGER) else MARKS[v]
        else: _fail(word, f'signe inconnu {ch!r}')
        i += 1
    return s

def _fail(word, why): raise SystemExit(f'Vocalisation : {word} — {why}')

def translit(text):
    out, after, tanwin = [], False, False
    for tok in re.split(r'(\s+)', text):
        if not tok.strip(): out.append(tok); continue
        m = re.match(r'^([«(]*)(.*?)([»).،؟!:؛…]*)$', tok)
        a, w, z = m.groups()
        if '＿' in w or not re.search('[\u0621-\u064a]', w): r = w.translate(DIGITS); after = False
        else:
            if tanwin and re.match('ا[^\u064b-\u0652]', w):  # voyelle de liaison : حَارٌّ اليَوْم → ḥārruni l-yawm
                out[-2] += 'i'; after = True
            r = _word(w, after)
            after = r[-1] in 'aiuāīū'
            if z: after = False
            tanwin = not z and w.rstrip(SHADDA)[-1] in FATHATAN + DAMMATAN + KASRATAN or not z and w.endswith(FATHATAN + 'ا')
        out.append(''.join(PUNCT.get(c, c) for c in a) + r + ''.join(PUNCT.get(c, c) for c in z))
    return ''.join(out)

def bare(text):
    """Le même texte sans voyelles brèves, comme dans un livre ou à l'examen."""
    return re.sub('[\u064b-\u0652\u0670]', '', text)

# ─── Notions et exercices ───
def A(slug, front, meaning):
    """Mot ou expression : la forme vocalisée, sans finale de cas."""
    return V('ar-' + slug, front, translit(front.replace('ـ', '')), None, _meaning(meaning))

def AG(slug, front, meaning):
    """Point de grammaire."""
    return G('gram-ar-' + slug, front, translit(front) if '+' not in front and '…' not in front and 'ـ' not in front else None, None, _meaning(meaning))

def x(ar, fr, en): return ex(ar, translit(ar), fr, en)

ANSWER = ('Que réponds-tu ?', 'What do you answer?')

def FILL(sentence, choices, answer, expl, tr, prompt=COMPLETE):
    """Phrase à compléter ; la vocalisation est contrôlée une fois la réponse en place."""
    translit(sentence.replace('＿', answer))
    return FB(prompt, sentence, choices, answer, expl, tr)

def ORDER(prompt, words, expl):
    translit(' '.join(words))
    return SO(prompt, words, expl)

def SAY(lines, tr, choices, answer, expl):
    for _, l in lines: translit(l)
    for c in choices: translit(c)
    return DC(ANSWER, lines, tr, choices, answer, expl)

def YN(sentence, claim, answer, expl):
    if '\u064e' in sentence: translit(sentence)
    return TF(sentence, claim, answer, expl)

def begin(code):
    path = f'content/{code.lower()}/{code.lower()}.json'
    _load_taken(path)
    # Les sens des niveaux arabes précédents gardent aussi leur libellé.
    for p in CIMA_PATHS[:CIMA_PATHS.index(path)]:
        for it in items_of(json.load(open(os.path.join(ROOT, p), encoding='utf-8'))):
            de_common._TAKEN.setdefault(DICO.get(it['meaning'], it['meaning']), it['meaning'])

def FINAL(code, region, title):
    cefr = code[4:]
    return {
      'slug': f'{code.lower()}-final', 'title': t(title), 'region': region,
      'description': t((f'Examen blanc d’après le format du CIMA, au niveau {cefr} : écoute et lecture à trois choix, documents entendus une seule fois et textes sans voyelles brèves, puis une épreuve d’écriture. Réussite à partir de 60 %.',
                        f'Mock exam based on the CIMA format, at level {cefr}: listening and reading with three choices, recordings heard only once and texts without short vowels, then a writing section. Pass from 60%.')),
      'exam': f'{code.lower()}-official', 'chapters': [],
    }

def write_level(code, title, region, region_en, order_, worlds):
    cefr = code[4:]
    level = {
      'contentVersion': '2026.12.25',
      'level': {'code': code, 'title': t(title), 'region': region, 'order': order_},
      'notice': t((f'Les listes de vocabulaire de Koto Quest suivent les compétences du niveau {cefr} du CECRL et préparent au CIMA (Institut du monde arabe), mais ne sont pas des listes officielles. Cet arabe littéraire sert à lire, à écrire et à suivre les médias ; au quotidien, chaque pays parle son dialecte.',
                   f'Koto Quest’s vocabulary lists follow the CEFR {cefr} skills and prepare for the CIMA (Institut du monde arabe), but they are not official lists. This literary Arabic is for reading, writing and following the media; in daily life, each country speaks its own dialect.')),
      'worlds': worlds,
    }
    t((region, region_en))
    path = f'content/{code.lower()}/{code.lower()}.json'
    os.makedirs(os.path.join(ROOT, f'content/{code.lower()}'), exist_ok=True)
    earlier = CIMA_PATHS[:CIMA_PATHS.index(path)]
    for a in ADOPTED: print(' ·', a)
    check_and_write(level, path, OTHER_LEVELS + GOETHE_PATHS + earlier, earlier)
