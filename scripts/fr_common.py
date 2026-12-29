# Outils communs aux niveaux de français (DELF A1 à B2, DALF C1 et C2) : notions, exemples, consignes, examen final.
# Particularité : l'interface a le français pour langue source, et un débutant ne lit pas des consignes en français. Les sens,
# les explications et les traductions sont donc écrits en anglais, quelle que soit la langue de l'interface. Seuls les titres,
# les objectifs, les descriptions et l'histoire sont en français avec leur traduction (dictionnaire habituel).
# Tout texte qui ne doit jamais passer par le dictionnaire (anglais des leçons, français à apprendre) est entouré d'un
# caractère invisible, U+2060 : voir verbatim() dans packages/learning-engine/src/exercises.ts.
import os, re, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from kq_content import *
import kq_content

VERBATIM = '\u2060'
def vb(s):
    # Espace insécable avant la ponctuation double et dans les guillemets : « Ça va ? » ne se coupe pas en fin de ligne.
    s = re.sub(r' ([?!;:»])', '\u00a0\\1', s).replace('« ', '«\u00a0') if s else s
    return s if not s or s.startswith(VERBATIM) else VERBATIM + s + VERBATIM

DELF_PATHS = [f'content/{c}/{c}.json' for c in ('delfa1', 'delfa2', 'delfb1', 'delfb2', 'dalfc1', 'dalfc2')]

def _item(slug, kind, front, en):
    return {'slug': slug, 'kind': kind, 'front': front, 'reading': None, 'romaji': None, 'meaning': vb(en)}

def F(slug, front, en):
    """Mot ou expression en français, avec son sens en anglais."""
    return _item('fr-' + slug, 'vocabulary', front, en)

def FG(slug, front, en):
    """Point de grammaire."""
    return _item('gram-fr-' + slug, 'grammar', front, en)

def x(fr, en):
    return {'jp': fr, 'reading': None, 'fr': vb(en)}

COMPLETE = 'Complete the sentence.'
CHOOSE = 'Choose the right form.'
ANSWER = 'What do you answer?'

def _choices(choices):
    """Le premier choix est toujours la bonne réponse (l'ordre est mélangé à l'affichage)."""
    assert 3 <= len(choices) == len(set(choices)), choices
    return {'choices': [vb(c) for c in choices], 'answer': vb(choices[0])}

def fill(prompt, sentence, choices, expl, en):
    assert '＿' in sentence, sentence
    return {'type': 'fill_blank', 'prompt': vb(prompt), 'sentence': sentence, **_choices(choices), 'explanation': vb(expl), 'translation': vb(en)}

def order(en, words, expl):
    return {'type': 'sentence_order', 'prompt': vb(f'Put in order: “{en}”'), 'answer': [vb(w) for w in words], 'explanation': vb(expl)}

def tf(sentence, claim, truth, expl):
    return {'type': 'true_false', 'prompt': t(('Vrai ou faux ?', 'True or false?')), 'sentence': sentence, 'translation': vb(claim),
            'choices': [t(VRAI), t(FAUX)], 'answer': t(VRAI if truth else FAUX), 'explanation': vb(expl)}

def reply(speaker, line, context, choices, expl):
    return {'type': 'dialogue_choice', 'prompt': vb(ANSWER), 'lines': [{'speaker': vb(speaker), 'jp': line}], 'translation': vb(context), **_choices(choices), 'explanation': vb(expl)}

def LESSON(slug, title, objective, minutes, explanation, items, examples, exercises):
    return {'slug': slug, 'title': t(title), 'objective': t(objective), 'minutes': minutes, 'explanation': [vb(e) for e in explanation],
            'items': items, 'examples': examples, 'exercises': exercises}

def label(code):
    return f'{code[:4]} {code[4:]}'

def FINAL(code, region, title):
    return {
      'slug': f'{code.lower()}-final', 'title': t(title), 'region': region,
      'description': t((f'Examen blanc au format du {label(code)}, en français : compréhension de l’oral, compréhension des écrits et production écrite (l’oral n’est pas évalué). Réussite à partir de 50 %, avec au moins 20 % à chaque épreuve.',
                        f'Mock exam in {label(code)} format, in French: listening, reading and writing (speaking is not assessed). Pass from 50%, with at least 20% in each test.')),
      'exam': f'{code.lower()}-official', 'chapters': [],
    }

def write_level(code, title, region, region_en, order_, worlds):
    level = {
      'contentVersion': '2026.12.28',
      'level': {'code': code, 'title': t(title), 'region': region, 'order': order_},
      'notice': t((f'Les listes de vocabulaire de Koto Quest suivent les compétences du niveau {code[4:]} du CECRL et préparent au {label(code)}, mais ne sont pas des listes officielles de France Éducation international.',
                   f'Koto Quest’s vocabulary lists follow the CEFR {code[4:]} skills and prepare for the {label(code)}, but they are not official France Éducation international lists.')),
      'worlds': worlds,
    }
    t((region, region_en))
    path = f'content/{code.lower()}/{code.lower()}.json'
    os.makedirs(os.path.join(ROOT, f'content/{code.lower()}'), exist_ok=True)
    earlier = [p for p in DELF_PATHS if p != path and os.path.exists(os.path.join(ROOT, p))]
    # Un identifiant de leçon partagé par deux niveaux ferait disparaître l'une des deux leçons à la mise en base.
    lessons = lambda l: [x['slug'] for w in l['worlds'] for c in w['chapters'] for x in c['lessons']]
    taken = {s for p in earlier for s in lessons(json.load(open(os.path.join(ROOT, p), encoding='utf-8')))}
    if taken & set(lessons(level)): raise SystemExit(f'leçon déjà présente dans un autre niveau : {taken & set(lessons(level))}')
    seen = {}
    for it in items_of(level):
        if it['meaning'] in seen: raise SystemExit(f"sens en double : {it['meaning']} ({seen[it['meaning']]}, {it['slug']})")
        seen[it['meaning']] = it['slug']
    check_and_write(level, path, earlier, earlier)

def save_translations():
    """Ajoute les traductions rassemblées par t() au dictionnaire anglais du contenu, sans toucher aux autres."""
    for fr, en in kq_content.EN.items():
        if fr in DICO and DICO[fr] != en: raise SystemExit(f'traduction existante différente : {fr} → {DICO[fr]} / {en}')
    DICO.update(kq_content.EN)
    json.dump(DICO, open(P_DICT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
