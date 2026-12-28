# Onglet Expressions en français (content/expressions/expressions-fr.json) : politesse, vie quotidienne, images et proverbes.
# Sens et notes en anglais (voir fr_common.py) ; titres et descriptions des thèmes en français et en anglais.
# Usage : python3 scripts/fr-expressions.py
from fr_common import *

def E(slug, front, meaning, note, register, example=None):
    it = {'slug': 'frx-' + slug, 'kind': 'vocabulary', 'front': front, 'reading': None, 'romaji': None, 'meaning': vb(meaning), 'note': vb(note), 'register': register}
    if example: it['example'] = {'jp': example[0], 'fr': vb(example[1])}
    return it

def TH(slug, glyph, title, description, expressions):
    return {'slug': slug, 'glyph': glyph, 'title': t(title), 'description': t(description), 'expressions': expressions}

THEMES = [
  TH('fr-politesse', '«', ('Politesse à la française', 'French politeness'), ('Les petites formules qui changent tout : en France, on dit bonjour avant toute question.', 'The little phrases that change everything: in France, you say bonjour before asking anything.'), [
    E('je-vous-en-prie', 'Je vous en prie.', 'you’re welcome; please, go ahead', 'Polite answer to merci, or what you say when letting someone go first. With a friend: Je t’en prie.', 'polite', ('Merci, monsieur. — Je vous en prie.', 'Thank you, sir. — You’re welcome.')),
    E('de-rien', 'De rien.', 'no problem, don’t mention it', 'Literally “of nothing”. The everyday answer to merci.', 'neutral', ('Merci pour le café ! — De rien.', 'Thanks for the coffee! — Don’t mention it.')),
    E('bonne-journee', 'Bonne journée !', 'have a nice day!', 'Said when leaving, never when arriving. In the evening: Bonne soirée !', 'neutral', ('Au revoir, madame. Bonne journée !', 'Goodbye, madam. Have a nice day!')),
    E('bon-appetit', 'Bon appétit !', 'enjoy your meal!', 'Said at the start of a meal, even to strangers sitting next to you.', 'neutral', ('Voici votre plat. Bon appétit !', 'Here is your dish. Enjoy your meal!')),
    E('a-vos-souhaits', 'À vos souhaits !', 'bless you! (after a sneeze)', 'Literally “to your wishes”. With a friend: À tes souhaits !', 'polite'),
    E('ca-ne-fait-rien', 'Ça ne fait rien.', 'it doesn’t matter', 'Used to reassure someone who apologises.', 'neutral', ('Désolé, je suis en retard. — Ça ne fait rien.', 'Sorry, I’m late. — It doesn’t matter.')),
  ]),
  TH('fr-quotidien', '!', ('La vie de tous les jours', 'Everyday life'), ('Les mots que l’on entend partout, au café, au bureau et dans la rue.', 'The words you hear everywhere, in cafés, at work and in the street.'), [
    E('on-y-va', 'On y va !', 'let’s go!', 'Also works as a question: On y va ? (Shall we go?)', 'casual', ('Tu as ton manteau ? On y va !', 'Do you have your coat? Let’s go!')),
    E('ca-marche', 'Ça marche !', 'sounds good, that works', 'Literally “it walks”. In a restaurant, the waiter says it to confirm your order.', 'casual', ('Rendez-vous à huit heures ? — Ça marche !', 'Shall we meet at eight? — Sounds good!')),
    E('bof', 'Bof.', 'meh, not really', 'One small word for a total lack of enthusiasm, usually with a shrug.', 'casual', ('Tu aimes ce film ? — Bof.', 'Do you like this film? — Meh.')),
    E('n-importe-quoi', 'N’importe quoi !', 'that’s nonsense!', 'Literally “no matter what”. Said when something is absurd.', 'casual'),
    E('tant-pis', 'Tant pis !', 'too bad, never mind', 'The opposite is Tant mieux ! (so much the better).', 'neutral', ('Le musée est fermé. — Tant pis !', 'The museum is closed. — Never mind!')),
    E('bon-courage', 'Bon courage !', 'hang in there, good luck with it', 'For someone facing a hard task. For an exam or a game, people also say Bonne chance !', 'neutral', ('J’ai un examen demain. — Bon courage !', 'I have an exam tomorrow. — Hang in there!')),
  ]),
  TH('fr-images', '»', ('Expressions imagées', 'Colourful expressions'), ('Chats, pommes et lapins : le français adore les images.', 'Cats, apples and rabbits: French loves images.'), [
    E('coute-les-yeux', 'Ça coûte les yeux de la tête.', 'it costs a fortune', 'Literally “it costs the eyes of the head”.', 'casual', ('Cette robe coûte les yeux de la tête !', 'This dress costs a fortune!')),
    E('tomber-dans-les-pommes', 'tomber dans les pommes', 'to faint', 'Literally “to fall into the apples”.', 'casual'),
    E('poser-un-lapin', 'poser un lapin à quelqu’un', 'to stand someone up', 'Literally “to put down a rabbit for someone”: not to turn up for an appointment.', 'casual'),
    E('avoir-un-chat', 'avoir un chat dans la gorge', 'to have a frog in one’s throat', 'Literally “to have a cat in the throat”. Puss in Boots is not amused.', 'neutral'),
    E('pleuvoir-des-cordes', 'il pleut des cordes', 'it’s pouring with rain', 'Literally “it’s raining ropes”.', 'neutral', ('Prends ton parapluie, il pleut des cordes !', 'Take your umbrella, it’s pouring!')),
    E('bottes-sept-lieues', 'mettre ses bottes de sept lieues', 'to go very fast, to make giant strides', 'Comes straight from Perrault: the Ogre’s boots cross seven leagues in a single step.', 'neutral'),
  ]),
  TH('fr-proverbes', '…', ('Proverbes et contes', 'Proverbs and tales'), ('La sagesse populaire et les phrases célèbres de Perrault.', 'Popular wisdom and Perrault’s famous lines.'), [
    E('il-etait-une-fois', 'Il était une fois…', 'once upon a time…', 'The opening of Perrault’s tales, and of almost every French tale since.', 'neutral', ('Il était une fois un roi et une reine…', 'Once upon a time there were a king and a queen…')),
    E('petit-a-petit', 'Petit à petit, l’oiseau fait son nid.', 'little by little, things get done', 'Literally “little by little, the bird builds its nest”. A good motto for learning French.', 'neutral'),
    E('qui-vivra-verra', 'Qui vivra verra.', 'time will tell', 'Literally “who will live will see”.', 'neutral'),
    E('la-nuit-chats', 'La nuit, tous les chats sont gris.', 'in the dark you can’t tell things apart', 'Literally “at night, all cats are grey”.', 'neutral'),
    E('mieux-vaut-tard', 'Mieux vaut tard que jamais.', 'better late than never', 'Mieux vaut… que… = … is better than…', 'neutral'),
    E('bobinette', 'Tire la chevillette, la bobinette cherra.', 'pull the peg and the latch will fall', 'The grandmother’s famous line in Little Red Riding Hood. Cherra is an old future of choir (to fall) that nobody uses today, but every French person knows this sentence.', 'literary'),
  ]),
]

DATA = {
  'contentVersion': '2026.12.28', 'language': 'fr',
  'notice': t(('Expressions françaises courantes sélectionnées par Koto Quest (français de France) ; le registre (poli, familier…) aide à choisir la bonne formule selon la situation.',
               'Common French expressions selected by Koto Quest (French as spoken in France); the register (polite, casual…) helps you choose the right phrase for the situation.')),
  'themes': THEMES,
}
slugs = [e['slug'] for th in THEMES for e in th['expressions']]
assert len(slugs) == len(set(slugs)), 'slug en double'
json.dump(DATA, open(os.path.join(ROOT, 'content/expressions/expressions-fr.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f'Expressions françaises : {len(THEMES)} thèmes, {len(slugs)} expressions')
