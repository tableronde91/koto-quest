# Lecture en français : contes de Charles Perrault (Histoires ou contes du temps passé, 1697, domaine public), réécrits en
# français simple. Ajoute (ou remplace) les contes français dans content/reading/stories.json, sans toucher aux autres langues.
# Traductions, questions et vocabulaire en anglais (voir fr_common.py) ; titres et résumés en français et en anglais.
# Usage : python3 scripts/fr-reading.py
from fr_common import *
from reading_mix import mix
P = os.path.join(ROOT, 'content/reading/stories.json')

def bi(en): return {'fr': vb(en), 'en': vb(en)}
def S(fr, en): return {'jp': fr, 'kana': fr, **bi(en)}
def W(word, ipa, en): return {'jp': word, 'reading': f'/{ipa}/', **bi(en)}
def Q(q, choices): return {'q': bi(q), 'choices': [bi(c) for c in choices], 'answer': 0}
def CH_(slug, title, paragraphs, words, questions):
    fr, en = title
    return {'slug': slug, 'title': {'jp': fr, 'fr': fr, 'en': en}, 'paragraphs': paragraphs, 'words': words, 'questions': questions}
def STORY(slug, glyph, level, color, title, summary, chapters):
    fr, en = title
    return {'slug': slug, 'glyph': glyph, 'level': level, 'color': color, 'title': {'jp': fr, 'fr': fr, 'en': en}, 'summary': {'fr': summary[0], 'en': summary[1]}, 'chapters': chapters}

# ═════════════════════════ Le Petit Chaperon rouge ═════════════════════════
CHAPERON = STORY('petit-chaperon-rouge', 'È', 'DELFA1', '#B8323F', ('Le Petit Chaperon rouge', 'Little Red Riding Hood'),
  ('Une petite fille traverse le bois pour voir sa grand-mère. Dans la version de Perrault, personne ne vient la sauver…', 'A little girl crosses the wood to see her grandmother. In Perrault’s version, nobody comes to save her…'), [
  CH_('petit-chaperon-rouge-1', ('Dans le bois', 'In the wood'), [
    [S('Il était une fois une petite fille très jolie.', 'Once upon a time there was a very pretty little girl.'),
     S('Elle porte toujours un chaperon rouge.', 'She always wears a red hood.'),
     S('Un jour, sa mère dit : « Ta grand-mère est malade. Va chez elle avec cette galette et ce petit pot de beurre. »', 'One day her mother says: “Your grandmother is ill. Go to her house with this flat cake and this little pot of butter.”')],
    [S('La petite fille part à pied. Dans le bois, elle rencontre le Loup.', 'The little girl sets off on foot. In the wood she meets the Wolf.'),
     S('« Où vas-tu ? demande le Loup. — Je vais chez ma grand-mère. Elle habite là-bas, dans la première maison du village. »', '“Where are you going?” asks the Wolf. “I’m going to my grandmother’s. She lives over there, in the first house of the village.”'),
     S('« Moi aussi, je veux aller chez elle, dit le Loup. Je prends ce chemin-ci, et toi, tu prends ce chemin-là. »', '“I want to go to her house too,” says the Wolf. “I’ll take this path, and you take that path.”')],
    [S('Le Loup court vite sur le chemin le plus court. La petite fille prend son temps : elle regarde les fleurs.', 'The Wolf runs fast along the shortest path. The little girl takes her time: she looks at the flowers.')],
  ], [
    W('le chaperon', 'lə ʃa.pʁɔ̃', 'the hood (old word)'), W('la galette', 'la ɡa.lɛt', 'the flat cake'), W('le beurre', 'lə bœʁ', 'the butter'),
    W('le bois', 'lə bwa', 'the wood'), W('le loup', 'lə lu', 'the wolf'), W('le chemin', 'lə ʃə.mɛ̃', 'the path, the way'), W('la fleur', 'la flœʁ', 'the flower'),
  ], [
    Q('Why does the girl go to her grandmother’s?', ['Her grandmother is ill', 'It is her birthday', 'She is lost in the wood']),
    Q('What does the Wolf do?', ['He takes the shortest path', 'He eats the cake', 'He walks with the girl']),
  ]),
  CH_('petit-chaperon-rouge-2', ('Que vous avez de grandes dents !', 'What big teeth you have!'), [
    [S('Le Loup arrive le premier. Il frappe à la porte : toc, toc !', 'The Wolf arrives first. He knocks at the door: knock, knock!'),
     S('« Qui est là ? — C’est votre petite-fille », dit le Loup avec une petite voix.', '“Who’s there?” “It’s your granddaughter,” says the Wolf in a little voice.'),
     S('La grand-mère est dans son lit. Le Loup entre et la mange.', 'The grandmother is in her bed. The Wolf goes in and eats her.')],
    [S('Puis il se couche dans le lit. La petite fille arrive.', 'Then he lies down in the bed. The little girl arrives.'),
     S('« Ma grand-mère, que vous avez de grands bras ! — C’est pour mieux t’embrasser, ma fille. »', '“Grandmother, what big arms you have!” “All the better to hug you, my girl.”'),
     S('« Ma grand-mère, que vous avez de grandes oreilles ! — C’est pour mieux écouter, mon enfant. »', '“Grandmother, what big ears you have!” “All the better to listen, my child.”')],
    [S('« Ma grand-mère, que vous avez de grandes dents ! — C’est pour te manger ! »', '“Grandmother, what big teeth you have!” “They’re for eating you!”'),
     S('Et le méchant Loup mange le Petit Chaperon rouge.', 'And the wicked Wolf eats Little Red Riding Hood.'),
     S('Moralité : les enfants ne doivent pas écouter les inconnus, même les loups très gentils.', 'Moral: children must not listen to strangers, even very kind wolves.')],
  ], [
    W('frapper', 'fʁa.pe', 'to knock, to hit'), W('la voix', 'la vwa', 'the voice'), W('le bras', 'lə bʁa', 'the arm'), W('l’oreille', 'lɔ.ʁɛj', 'the ear'),
    W('la dent', 'la dɑ̃', 'the tooth'), W('méchant', 'me.ʃɑ̃', 'wicked, nasty'), W('embrasser', 'ɑ̃.bʁa.se', 'to hug, to kiss'),
  ], [
    Q('Where is the Wolf when the girl arrives?', ['In the grandmother’s bed', 'Behind the door', 'In the garden']),
    Q('What is the moral of the tale?', ['Do not listen to strangers', 'Always eat your cake', 'Never walk on foot']),
  ]),
])

# ═════════════════════════ Le Chat botté ═════════════════════════
CHAT = STORY('le-chat-botte', 'À', 'DELFA1', '#8A5A2E', ('Le Maître chat ou le Chat botté', 'The Master Cat, or Puss in Boots'),
  ('Un jeune homme pauvre n’a qu’un chat. Mais ce chat porte des bottes, et il a beaucoup d’idées.', 'A poor young man has only a cat. But this cat wears boots, and he is full of ideas.'), [
  CH_('le-chat-botte-1', ('Un sac et des bottes', 'A bag and some boots'), [
    [S('Un meunier a trois fils. Le premier a le moulin, le deuxième a l’âne et le plus jeune a le chat.', 'A miller has three sons. The first gets the mill, the second gets the donkey and the youngest gets the cat.'),
     S('« Un chat ! Et après ? Je vais mourir de faim », dit le jeune homme.', '“A cat! And then what? I’m going to starve,” says the young man.'),
     S('Le chat répond : « Donnez-moi un sac et des bottes, mon maître. »', 'The cat answers: “Give me a bag and some boots, master.”')],
    [S('Le chat met ses bottes et va dans le bois. Il attrape un lapin.', 'The cat puts on his boots and goes into the wood. He catches a rabbit.'),
     S('Il ne mange pas le lapin. Il va chez le roi.', 'He doesn’t eat the rabbit. He goes to the king’s.'),
     S('« Sire, voici un lapin. C’est un cadeau de mon maître, le marquis de Carabas ! »', '“Sire, here is a rabbit. It’s a gift from my master, the Marquis of Carabas!”')],
    [S('Le roi est très content. Il ne sait pas que le marquis de Carabas n’existe pas.', 'The king is very pleased. He doesn’t know that the Marquis of Carabas doesn’t exist.')],
  ], [
    W('le meunier', 'lə mø.nje', 'the miller'), W('le moulin', 'lə mu.lɛ̃', 'the mill'), W('l’âne', 'lɑn', 'the donkey'), W('la botte', 'la bɔt', 'the boot'),
    W('le sac', 'lə sak', 'the bag'), W('le lapin', 'lə la.pɛ̃', 'the rabbit'), W('le roi', 'lə ʁwa', 'the king'), W('le cadeau', 'lə ka.do', 'the gift'),
  ], [
    Q('What does the youngest son get?', ['The cat', 'The mill', 'The donkey']),
    Q('What does the cat do with the rabbit?', ['He gives it to the king', 'He eats it', 'He sells it at the market']),
  ]),
  CH_('le-chat-botte-2', ('Le marquis de Carabas', 'The Marquis of Carabas'), [
    [S('Un jour, le roi passe près de la rivière avec sa fille.', 'One day the king passes near the river with his daughter.'),
     S('Le jeune homme est dans l’eau. Le chat crie : « Au secours ! Le marquis de Carabas se noie ! »', 'The young man is in the water. The cat shouts: “Help! The Marquis of Carabas is drowning!”'),
     S('Le roi donne de beaux vêtements au jeune homme. La princesse le regarde : il est très beau.', 'The king gives the young man fine clothes. The princess looks at him: he is very handsome.')],
    [S('Le chat court devant. Il arrive au château d’un ogre.', 'The cat runs ahead. He arrives at an ogre’s castle.'),
     S('« Vous pouvez devenir un lion ? — Oui ! dit l’ogre. Regarde ! » Le chat a très peur.', '“Can you turn into a lion?” “Yes!” says the ogre. “Look!” The cat is very frightened.'),
     S('« Et une souris ? C’est impossible… — Impossible ? » L’ogre devient une souris, et le chat la mange.', '“And a mouse? That’s impossible…” “Impossible?” The ogre turns into a mouse, and the cat eats it.')],
    [S('Le roi arrive. « Bienvenue au château du marquis de Carabas ! » dit le chat.', 'The king arrives. “Welcome to the castle of the Marquis of Carabas!” says the cat.'),
     S('Le jeune homme épouse la princesse. Le chat devient un grand seigneur.', 'The young man marries the princess. The cat becomes a great lord.')],
  ], [
    W('la rivière', 'la ʁi.vjɛʁ', 'the river'), W('crier', 'kʁi.je', 'to shout'), W('devenir', 'də.və.niʁ', 'to become'), W('la souris', 'la su.ʁi', 'the mouse'),
    W('la peur', 'la pœʁ', 'the fear'), W('épouser', 'e.pu.ze', 'to marry'), W('le seigneur', 'lə sɛ.ɲœʁ', 'the lord'),
  ], [
    Q('How does the cat beat the ogre?', ['He asks him to become a mouse', 'He fights him with a sword', 'He gives him a rabbit']),
    Q('What happens at the end?', ['The young man marries the princess', 'The king takes the castle', 'The cat goes back to the mill']),
  ]),
])

# ═════════════════════════ Les Fées ═════════════════════════
FEES = STORY('les-fees', 'Œ', 'DELFA1', '#3A7A9A', ('Les Fées', 'The Fairies'),
  ('À la fontaine, une vieille femme demande à boire. Une parole gentille peut valoir de l’or.', 'At the fountain, an old woman asks for a drink. A kind word can be worth gold.'), [
  CH_('les-fees-1', ('À la fontaine', 'At the fountain'), [
    [S('Une mère a deux filles. La grande est comme elle : méchante. La petite est belle et gentille.', 'A mother has two daughters. The elder is like her: nasty. The younger is beautiful and kind.'),
     S('La petite travaille beaucoup. Deux fois par jour, elle va chercher de l’eau à la fontaine.', 'The younger one works a lot. Twice a day she goes to fetch water at the fountain.')],
    [S('Un jour, une vieille femme arrive. « J’ai soif. Tu peux me donner à boire ? »', 'One day an old woman arrives. “I’m thirsty. Can you give me a drink?”'),
     S('« Bien sûr, madame », dit la jeune fille. Et elle donne de l’eau fraîche.', '“Of course, madam,” says the girl. And she gives her fresh water.'),
     S('La vieille femme est une fée. « Tu es bonne et polie. Voici un cadeau : à chaque mot, une fleur ou un diamant va sortir de ta bouche. »', 'The old woman is a fairy. “You are good and polite. Here is a gift: with every word, a flower or a diamond will come out of your mouth.”')],
  ], [
    W('la fontaine', 'la fɔ̃.tɛn', 'the fountain'), W('la fée', 'la fe', 'the fairy'), W('bien sûr', 'bjɛ̃ syʁ', 'of course'), W('poli', 'pɔ.li', 'polite'),
    W('le diamant', 'lə dja.mɑ̃', 'the diamond'), W('la bouche', 'la buʃ', 'the mouth'), W('fraîche', 'fʁɛʃ', 'fresh, cool (feminine)'),
  ], [
    Q('What does the old woman ask for?', ['Something to drink', 'Some bread', 'The way to the castle']),
    Q('What comes out of the kind girl’s mouth?', ['Flowers and diamonds', 'Water', 'Snakes']),
  ]),
  CH_('les-fees-2', ('Des roses et des serpents', 'Roses and snakes'), [
    [S('À la maison, la jeune fille parle, et deux roses, deux perles et deux diamants tombent sur la table.', 'At home the girl speaks, and two roses, two pearls and two diamonds fall on the table.'),
     S('La mère dit à sa grande fille : « Va à la fontaine, toi aussi ! »', 'The mother says to her elder daughter: “You go to the fountain too!”'),
     S('La fée arrive. Cette fois, elle porte une robe de princesse. « Je voudrais de l’eau, s’il te plaît. »', 'The fairy arrives. This time she is wearing a princess’s dress. “I would like some water, please.”')],
    [S('« Je ne suis pas votre servante ! » répond la méchante fille.', '“I’m not your servant!” answers the nasty girl.'),
     S('« Tu n’es pas polie. À chaque mot, un serpent va sortir de ta bouche ! »', '“You are not polite. With every word, a snake will come out of your mouth!”')],
    [S('La mère est furieuse. La petite fille part dans la forêt et pleure.', 'The mother is furious. The younger girl goes off into the forest and cries.'),
     S('Le fils du roi passe par là. Il l’écoute, il la regarde, et il l’aime.', 'The king’s son passes by. He listens to her, he looks at her, and he falls in love.'),
     S('Ils vont au château et ils se marient.', 'They go to the castle and get married.')],
  ], [
    W('le serpent', 'lə sɛʁ.pɑ̃', 'the snake'), W('tomber', 'tɔ̃.be', 'to fall'), W('la perle', 'la pɛʁl', 'the pearl'), W('la servante', 'la sɛʁ.vɑ̃t', 'the servant'),
    W('la forêt', 'la fɔ.ʁɛ', 'the forest'), W('pleurer', 'plœ.ʁe', 'to cry'), W('se marier', 'sə ma.ʁje', 'to get married'),
  ], [
    Q('Why does the elder daughter get snakes?', ['She is rude to the fairy', 'She drinks all the water', 'She breaks the fountain']),
    Q('Who does the kind girl meet in the forest?', ['The king’s son', 'A wolf', 'Her mother']),
  ]),
])

FR_STORIES = [CHAPERON, CHAT, FEES]
mix(FR_STORIES)
is_fr = lambda s: s['level'].startswith(('DELF', 'DALF'))
data = json.load(open(P, encoding='utf-8'))
data['stories'] = [s for s in data['stories'] if not is_fr(s)] + FR_STORIES
data.setdefault('notices', {})['fr'] = {
  'fr': 'Contes de Charles Perrault (Histoires ou contes du temps passé, 1697, domaine public), réécrits pour Koto Quest dans un français adapté à chaque niveau. La prononciation est notée en alphabet phonétique (API).',
  'en': 'Tales by Charles Perrault (Histoires ou contes du temps passé, 1697, public domain), retold for Koto Quest in French suited to each level. Pronunciation is given in phonetic alphabet (IPA).'}
slugs = [c['slug'] for s in data['stories'] for c in s['chapters']]
assert len(slugs) == len(set(slugs)), 'slug de chapitre en double'
others, glyphs = {s['glyph'] for s in data['stories'] if not is_fr(s)}, [s['glyph'] for s in FR_STORIES]
assert len(glyphs) == len(set(glyphs)) and not others & set(glyphs), 'glyphe de conte en double'
for s in FR_STORIES:
    for c in s['chapters']: assert len(c['words']) >= 6, c['slug']
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Contes français :', len(FR_STORIES), 'contes,', sum(len(s['chapters']) for s in FR_STORIES), 'chapitres')
