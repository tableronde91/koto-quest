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

# ═════════════════════════ DELF A2 : contes au passé (passé composé, imparfait, futur) ═════════════════════════
CENDRILLON = STORY('cendrillon', 'Î', 'DELFA2', '#4A7AB8', ('Cendrillon', 'Cinderella'),
  ('Une marraine, une citrouille et une pantoufle de verre : la soirée la plus courte et la plus célèbre du monde.', 'A godmother, a pumpkin and a glass slipper: the shortest and most famous evening in the world.'), [
  CH_('cendrillon-1', ('La citrouille', 'The pumpkin'), [
    [S('Il était une fois une jeune fille très douce. Sa mère était morte, et son père s’est marié avec une femme orgueilleuse.', 'Once upon a time there was a very gentle girl. Her mother was dead, and her father married a proud woman.'),
     S('Cette femme avait deux filles qui lui ressemblaient. Elles portaient de belles robes, et la jeune fille faisait tout le travail de la maison.', 'This woman had two daughters who were just like her. They wore fine dresses, and the girl did all the housework.'),
     S('Le soir, elle s’asseyait près du feu, dans les cendres. C’est pourquoi on l’appelait Cendrillon.', 'In the evening she sat by the fire, in the ashes. That is why they called her Cinderella.')],
    [S('Un jour, le fils du roi a donné un bal. Les deux sœurs sont parties, et Cendrillon s’est mise à pleurer.', 'One day the king’s son gave a ball. The two sisters left, and Cinderella began to cry.'),
     S('Sa marraine, qui était une fée, est arrivée. « Tu voudrais aller au bal, n’est-ce pas ? Va dans le jardin et apporte-moi une citrouille. »', 'Her godmother, who was a fairy, arrived. “You would like to go to the ball, wouldn’t you? Go into the garden and bring me a pumpkin.”'),
     S('Elle l’a touchée avec sa baguette, et la citrouille est devenue un beau carrosse doré.', 'She touched it with her wand, and the pumpkin became a beautiful golden carriage.')],
    [S('Puis elle a changé six souris en chevaux et un gros rat en cocher.', 'Then she changed six mice into horses and a big rat into a coachman.'),
     S('« Amuse-toi bien, a dit la fée, mais rentre avant minuit. Après, ton carrosse redeviendra une citrouille. »', '“Have a good time,” said the fairy, “but come home before midnight. After that, your carriage will turn back into a pumpkin.”')],
  ], [
    W('doux, douce', 'du, dus', 'gentle, soft'), W('orgueilleux', 'ɔʁ.ɡœ.jø', 'proud, haughty'), W('les cendres', 'le sɑ̃dʁ', 'the ashes'), W('la marraine', 'la ma.ʁɛn', 'the godmother'),
    W('la citrouille', 'la si.tʁuj', 'the pumpkin'), W('la baguette', 'la ba.ɡɛt', 'the wand (also: the French loaf)'), W('le carrosse', 'lə ka.ʁɔs', 'the carriage'), W('le cocher', 'lə kɔ.ʃe', 'the coachman'),
  ], [
    Q('Why is the girl called Cinderella?', ['She used to sit in the ashes', 'She loved pumpkins', 'She wore grey dresses']),
    Q('What must Cinderella do?', ['Come home before midnight', 'Bring back a slipper', 'Dance with the king']),
  ]),
  CH_('cendrillon-2', ('La pantoufle de verre', 'The glass slipper'), [
    [S('Quand Cendrillon est entrée dans la salle, tout le monde s’est tu. On n’entendait plus que : « Qu’elle est belle ! »', 'When Cinderella entered the hall, everyone fell silent. All you could hear was: “How beautiful she is!”'),
     S('Le prince a dansé avec elle toute la soirée. Elle était si heureuse qu’elle a oublié l’heure.', 'The prince danced with her all evening. She was so happy that she forgot the time.'),
     S('Soudain, minuit a sonné. Elle s’est levée et elle est partie en courant.', 'Suddenly the clock struck midnight. She got up and ran away.')],
    [S('Le prince l’a suivie, mais il ne l’a pas rattrapée. Sur l’escalier, il a trouvé une petite pantoufle de verre.', 'The prince followed her, but did not catch up with her. On the stairs he found a little glass slipper.'),
     S('Quelques jours plus tard, il a fait annoncer : « J’épouserai celle qui pourra mettre cette pantoufle. »', 'A few days later he had it announced: “I will marry the one who can put on this slipper.”')],
    [S('On l’a essayée à toutes les dames. Les deux sœurs ont poussé, tiré, mais leur pied était trop grand.', 'It was tried on every lady. The two sisters pushed and pulled, but their feet were too big.'),
     S('Cendrillon a demandé en riant : « Et moi, je peux l’essayer ? » La pantoufle lui allait parfaitement !', 'Cinderella asked, laughing: “What about me, may I try it?” The slipper fitted her perfectly!'),
     S('Ses sœurs lui ont demandé pardon. Elle les a embrassées, et quelques jours après, elle s’est mariée avec le prince.', 'Her sisters asked her to forgive them. She hugged them, and a few days later she married the prince.')],
  ], [
    W('se taire', 'sə tɛʁ', 'to fall silent'), W('sonner', 'sɔ.ne', 'to ring, to strike'), W('rattraper', 'ʁa.tʁa.pe', 'to catch up with'), W('l’escalier', 'lɛs.ka.lje', 'the stairs'),
    W('la pantoufle', 'la pɑ̃.tufl', 'the slipper'), W('le verre', 'lə vɛʁ', 'the glass'), W('essayer', 'e.sɛ.je', 'to try, to try on'), W('le pied', 'lə pje', 'the foot'),
  ], [
    Q('What did the prince find on the stairs?', ['A glass slipper', 'A golden ring', 'A pumpkin']),
    Q('How did Cinderella treat her sisters in the end?', ['She forgave them', 'She sent them away', 'She made them work']),
  ]),
])

POUCET = STORY('petit-poucet', 'Ê', 'DELFA2', '#5E7A3A', ('Le Petit Poucet', 'Little Thumb'),
  ('Sept frères perdus dans la forêt, un ogre affamé et des bottes magiques : le plus petit sera le plus malin.', 'Seven brothers lost in the forest, a hungry ogre and magic boots: the smallest will be the cleverest.'), [
  CH_('petit-poucet-1', ('Les cailloux blancs', 'The white pebbles'), [
    [S('Un bûcheron et sa femme avaient sept garçons. Le plus jeune était si petit qu’on l’appelait le Petit Poucet.', 'A woodcutter and his wife had seven boys. The youngest was so small that they called him Little Thumb.'),
     S('Il parlait peu, mais il écoutait beaucoup.', 'He said little, but he listened a lot.'),
     S('Une année, il n’y avait plus rien à manger. Un soir, le père a dit : « Demain, nous perdrons les enfants dans la forêt. »', 'One year there was nothing left to eat. One evening the father said: “Tomorrow we will lose the children in the forest.”')],
    [S('Le Petit Poucet, qui était caché sous une chaise, a tout entendu.', 'Little Thumb, who was hidden under a chair, heard everything.'),
     S('Il s’est levé très tôt, il est allé au bord de la rivière et il a rempli ses poches de petits cailloux blancs.', 'He got up very early, went to the river bank and filled his pockets with little white pebbles.'),
     S('Sur le chemin de la forêt, il les a laissés tomber un par un.', 'On the way to the forest, he dropped them one by one.')],
    [S('Quand les parents sont partis, ses frères ont crié et pleuré. « N’ayez pas peur, a-t-il dit, je vous ramènerai à la maison. »', 'When the parents left, his brothers shouted and cried. “Don’t be afraid,” he said, “I will take you back home.”'),
     S('Ils ont suivi les cailloux, et le soir, ils étaient devant leur porte.', 'They followed the pebbles, and by evening they were at their own door.')],
  ], [
    W('le bûcheron', 'lə by.ʃʁɔ̃', 'the woodcutter'), W('le caillou', 'lə ka.ju', 'the pebble'), W('la poche', 'la pɔʃ', 'the pocket'), W('caché', 'ka.ʃe', 'hidden'),
    W('remplir', 'ʁɑ̃.pliʁ', 'to fill'), W('suivre', 'sɥivʁ', 'to follow'), W('ramener', 'ʁam.ne', 'to bring back'),
  ], [
    Q('How did Little Thumb learn about his parents’ plan?', ['He was hiding under a chair', 'His mother told him', 'He read a letter']),
    Q('What did he drop on the path?', ['White pebbles', 'Flowers', 'Coins']),
  ]),
  CH_('petit-poucet-2', ('La maison de l’Ogre', 'The Ogre’s house'), [
    [S('La deuxième fois, le Petit Poucet n’avait que du pain. Il a semé des miettes, mais les oiseaux les ont mangées.', 'The second time, Little Thumb only had bread. He scattered crumbs, but the birds ate them.'),
     S('La nuit est tombée. Il est monté dans un arbre et il a vu une petite lumière, très loin.', 'Night fell. He climbed a tree and saw a little light, very far away.')],
    [S('Une femme leur a ouvert la porte. « Mes pauvres enfants ! C’est la maison d’un ogre qui mange les petits garçons ! »', 'A woman opened the door to them. “My poor children! This is the house of an ogre who eats little boys!”'),
     S('Elle les a cachés sous le lit. Mais l’Ogre est rentré et il a dit : « Ça sent la chair fraîche ! »', 'She hid them under the bed. But the Ogre came home and said: “I smell fresh meat!”'),
     S('Il les a trouvés. « Je les mangerai demain », a-t-il décidé, et il est allé dormir.', 'He found them. “I will eat them tomorrow,” he decided, and he went to sleep.')],
    [S('Pendant que l’Ogre ronflait, les sept frères sont sortis sans faire de bruit et ils ont couru toute la nuit.', 'While the Ogre was snoring, the seven brothers went out without a sound and ran all night.')],
  ], [
    W('semer', 'sə.me', 'to sow, to scatter'), W('la miette', 'la mjɛt', 'the crumb'), W('l’oiseau', 'lwa.zo', 'the bird'), W('la lumière', 'la ly.mjɛʁ', 'the light'),
    W('la chair', 'la ʃɛʁ', 'the flesh'), W('ronfler', 'ʁɔ̃.fle', 'to snore'), W('sentir', 'sɑ̃.tiʁ', 'to smell, to feel'),
  ], [
    Q('Why couldn’t they find their way the second time?', ['Birds ate the crumbs', 'It was snowing', 'They had lost the map']),
    Q('What did the Ogre decide?', ['To eat the boys the next day', 'To let the boys go', 'To send the boys to the king']),
  ]),
  CH_('petit-poucet-3', ('Les bottes de sept lieues', 'The seven-league boots'), [
    [S('Le matin, l’Ogre était furieux. Il a mis ses bottes de sept lieues, qui passaient les montagnes en un seul pas.', 'In the morning the Ogre was furious. He put on his seven-league boots, which crossed mountains in a single step.'),
     S('Mais ces bottes fatiguent beaucoup. Il s’est assis sur un rocher et il s’est endormi.', 'But those boots are very tiring. He sat down on a rock and fell asleep.')],
    [S('Le Petit Poucet était caché juste au-dessous ! Il a dit à ses frères de rentrer, puis il s’est approché de l’Ogre.', 'Little Thumb was hidden just below! He told his brothers to go home, then crept up to the Ogre.'),
     S('Il lui a pris ses bottes et il les a mises. Comme elles étaient magiques, elles sont devenues petites pour son pied.', 'He took his boots and put them on. As they were magic, they became small enough for his feet.')],
    [S('Grâce à elles, il est devenu le messager du roi : il portait les lettres plus vite que le vent.', 'Thanks to them, he became the king’s messenger: he carried letters faster than the wind.'),
     S('Il a gagné beaucoup d’argent, et sa famille n’a plus jamais eu faim.', 'He earned a lot of money, and his family was never hungry again.')],
  ], [
    W('la lieue', 'la ljø', 'the league (about 4 km)'), W('la montagne', 'la mɔ̃.taɲ', 'the mountain'), W('le pas', 'lə pɑ', 'the step'), W('le rocher', 'lə ʁɔ.ʃe', 'the rock'),
    W('s’endormir', 'sɑ̃.dɔʁ.miʁ', 'to fall asleep'), W('le messager', 'lə mɛ.sa.ʒe', 'the messenger'), W('le vent', 'lə vɑ̃', 'the wind'), W('l’argent', 'laʁ.ʒɑ̃', 'the money'),
  ], [
    Q('What is special about the boots?', ['They fit any foot and go very fast', 'They make you invisible', 'They never get dirty']),
    Q('What job did Little Thumb get?', ['The king’s messenger', 'The king’s cook', 'Woodcutter']),
  ]),
])

BARBE = STORY('barbe-bleue', 'Û', 'DELFA2', '#2F5FA8', ('La Barbe bleue', 'Bluebeard'),
  ('Toutes les portes sont permises, sauf une. Mais pourquoi donner la clé d’une porte interdite ?', 'Every door is allowed, except one. But why hand over the key to a forbidden door?'), [
  CH_('barbe-bleue-1', ('La petite clé', 'The little key'), [
    [S('Un homme très riche avait une barbe bleue. Les femmes avaient peur de lui, d’autant plus qu’il s’était déjà marié plusieurs fois.', 'A very rich man had a blue beard. Women were afraid of him, all the more so because he had already been married several times.'),
     S('Personne ne savait où étaient ses anciennes épouses. Pourtant, une jeune voisine a accepté de l’épouser.', 'Nobody knew where his former wives were. Yet a young neighbour agreed to marry him.')],
    [S('Un mois plus tard, il est parti en voyage. « Voici toutes mes clés. Ouvrez tout, invitez vos amies. »', 'A month later he went away on a journey. “Here are all my keys. Open everything, invite your friends.”'),
     S('« Mais cette petite clé, c’est celle du cabinet, au bout du couloir. Il est interdit d’y entrer. »', '“But this little key is the one to the small room at the end of the corridor. You are forbidden to go in there.”')],
    [S('La jeune femme était trop curieuse. Elle a ouvert la porte et, dans le noir, elle a vu les femmes mortes de la Barbe bleue !', 'The young woman was too curious. She opened the door and, in the dark, she saw Bluebeard’s dead wives!'),
     S('Elle a eu si peur que la clé est tombée. Il y avait une tache de sang dessus. Elle l’a lavée, mais la tache revenait toujours : la clé était magique.', 'She was so frightened that the key fell. There was a bloodstain on it. She washed it, but the stain kept coming back: the key was magic.')],
  ], [
    W('la barbe', 'la baʁb', 'the beard'), W('l’épouse', 'le.puz', 'the wife'), W('le cabinet', 'lə ka.bi.nɛ', 'the small private room (old use)'), W('le couloir', 'lə ku.lwaʁ', 'the corridor'),
    W('curieux', 'ky.ʁjø', 'curious'), W('la tache', 'la taʃ', 'the stain'), W('le sang', 'lə sɑ̃', 'the blood'), W('laver', 'la.ve', 'to wash'),
  ], [
    Q('What was the young woman not allowed to do?', ['Enter the room at the end of the corridor', 'Invite her friends', 'Use the kitchen']),
    Q('Why couldn’t she clean the key?', ['It was magic', 'She had no water', 'It was too small']),
  ]),
  CH_('barbe-bleue-2', ('Ma sœur Anne', 'My sister Anne'), [
    [S('La Barbe bleue est rentré le soir même. « Où est la petite clé ? » Elle la lui a donnée en tremblant.', 'Bluebeard came home that very evening. “Where is the little key?” She gave it to him, trembling.'),
     S('« Vous avez ouvert la porte ! Eh bien, madame, vous y entrerez aussi. »', '“You opened the door! Well, madam, you will go in there too.”'),
     S('« Laissez-moi un peu de temps, s’il vous plaît. — Un quart d’heure, et pas plus. »', '“Please give me a little time.” “A quarter of an hour, and no more.”')],
    [S('Sa sœur Anne est montée en haut de la tour. Leurs frères devaient venir ce jour-là.', 'Her sister Anne climbed to the top of the tower. Their brothers were supposed to come that day.'),
     S('« Anne, ma sœur Anne, ne vois-tu rien venir ? — Je ne vois que le soleil et l’herbe verte. »', '“Anne, sister Anne, do you see anyone coming?” “I see only the sun and the green grass.”'),
     S('« Descends vite, ou je monterai ! » criait la Barbe bleue.', '“Come down quickly, or I will come up!” Bluebeard was shouting.')],
    [S('« Anne, ma sœur Anne ? — Je vois deux cavaliers, mais ils sont encore loin ! »', '“Anne, sister Anne?” “I can see two horsemen, but they are still far away!”'),
     S('Au dernier moment, les deux frères sont entrés avec leurs épées, et la Barbe bleue est mort.', 'At the last moment the two brothers came in with their swords, and Bluebeard died.'),
     S('La jeune femme a gardé la maison, mais elle a jeté la petite clé dans la rivière.', 'The young woman kept the house, but she threw the little key into the river.')],
  ], [
    W('trembler', 'tʁɑ̃.ble', 'to tremble'), W('la tour', 'la tuʁ', 'the tower'), W('l’herbe', 'lɛʁb', 'the grass'), W('le cavalier', 'lə ka.va.lje', 'the horseman'),
    W('l’épée', 'le.pe', 'the sword'), W('en haut de', 'ɑ̃ o də', 'at the top of'), W('ce jour-là', 'sə ʒuʁ la', 'that day'),
  ], [
    Q('What was Anne watching for?', ['Her brothers', 'The king', 'Bluebeard’s friends']),
    Q('How much time did Bluebeard give his wife?', ['Fifteen minutes', 'One hour', 'One day']),
  ]),
])

RIQUET = STORY('riquet-a-la-houppe', 'Ô', 'DELFA2', '#9A5A8A', ('Riquet à la houppe', 'Ricky of the Tuft'),
  ('Un prince laid et plein d’esprit, une princesse belle et sans idées : et si chacun donnait à l’autre ce qui lui manque ?', 'An ugly prince full of wit, a beautiful princess with no ideas: what if each gave the other what they lack?'), [
  CH_('riquet-1', ('La promesse', 'The promise'), [
    [S('Le prince Riquet était très laid, avec une petite houppe de cheveux sur la tête. Mais il était plus intelligent que tout le monde.', 'Prince Ricky was very ugly, with a little tuft of hair on his head. But he was cleverer than anyone.'),
     S('Une fée lui avait donné un pouvoir : il pouvait rendre intelligente la personne qu’il aimerait le plus.', 'A fairy had given him a power: he could make the person he loved most clever.')],
    [S('Dans le pays voisin vivait la plus belle princesse du monde. Mais elle ne savait rien dire, et les gens s’ennuyaient avec elle.', 'In the neighbouring country lived the most beautiful princess in the world. But she never knew what to say, and people got bored with her.'),
     S('Un jour, elle pleurait dans un bois quand Riquet l’a rencontrée.', 'One day she was crying in a wood when Ricky met her.')],
    [S('« Pourquoi êtes-vous triste ? — Parce que je suis bête, a-t-elle répondu. J’aimerais mieux être laide et intelligente ! »', '“Why are you sad?” “Because I’m stupid,” she answered. “I would rather be ugly and clever!”'),
     S('« Je peux vous aider, a dit Riquet. Vous aurez autant d’esprit que moi si vous promettez de m’épouser dans un an. »', '“I can help you,” said Ricky. “You will have as much wit as I do if you promise to marry me in a year.”'),
     S('Elle a dit oui. Aussitôt, elle a trouvé des mots clairs, drôles et justes.', 'She said yes. At once, she found words that were clear, funny and right.')],
  ], [
    W('laid', 'lɛ', 'ugly'), W('la houppe', 'la up', 'the tuft of hair'), W('l’esprit', 'lɛs.pʁi', 'wit, mind'), W('le pouvoir', 'lə pu.vwaʁ', 'the power'),
    W('s’ennuyer', 'sɑ̃.nɥi.je', 'to be bored'), W('bête', 'bɛt', 'stupid, silly'), W('promettre', 'pʁɔ.mɛtʁ', 'to promise'),
  ], [
    Q('What was the princess’s problem?', ['She never knew what to say', 'She was very ugly', 'She was poor']),
    Q('What did Ricky ask for in return?', ['To marry her in a year', 'Half of the kingdom', 'A new hat']),
  ]),
  CH_('riquet-2', ('Un an après', 'One year later'), [
    [S('Au château, tout le monde a admiré la princesse. Le roi lui demandait même des conseils. Elle avait complètement oublié sa promesse.', 'At the castle, everyone admired the princess. The king even asked her for advice. She had completely forgotten her promise.'),
     S('Un an plus tard, elle se promenait dans le même bois. Sous ses pieds, elle a entendu du bruit : des cuisiniers préparaient un grand repas.', 'A year later she was walking in the same wood. Under her feet she heard noise: cooks were preparing a great meal.'),
     S('« C’est pour le mariage du prince Riquet, demain ! » ont-ils dit.', '“It’s for Prince Ricky’s wedding, tomorrow!” they said.')],
    [S('Riquet est arrivé. « Je ne sais pas si je peux vous épouser, a-t-elle dit. Quand j’ai promis, j’étais bête. »', 'Ricky arrived. “I don’t know whether I can marry you,” she said. “When I promised, I was stupid.”'),
     S('« À part mon visage, est-ce que quelque chose vous déplaît chez moi ? — Non, a-t-elle avoué. J’aime tout le reste. »', '“Apart from my face, is there anything you dislike about me?” “No,” she admitted. “I love everything else.”')],
    [S('« Alors, vous pouvez me rendre beau. La même fée vous a donné ce pouvoir. »', '“Then you can make me handsome. The same fairy gave you that power.”'),
     S('Elle l’a souhaité de tout son cœur, et Riquet lui a paru l’homme le plus beau du monde.', 'She wished it with all her heart, and Ricky seemed to her the handsomest man in the world.'),
     S('Certains disent que la fée n’a rien fait : l’amour seul a changé le regard de la princesse.', 'Some say the fairy did nothing: love alone changed the way the princess saw him.')],
  ], [
    W('le conseil', 'lə kɔ̃.sɛj', 'the piece of advice'), W('le cuisinier', 'lə kɥi.zi.nje', 'the cook'), W('le mariage', 'lə ma.ʁjaʒ', 'the wedding, the marriage'), W('le visage', 'lə vi.zaʒ', 'the face'),
    W('déplaire', 'de.plɛʁ', 'to displease'), W('avouer', 'a.vwe', 'to admit'), W('souhaiter', 'swɛ.te', 'to wish'), W('le cœur', 'lə kœʁ', 'the heart'),
  ], [
    Q('What had the princess forgotten?', ['Her promise', 'Her name', 'Her crown']),
    Q('According to some people, what really changed Ricky?', ['The princess’s love', 'A new face', 'A magic drink']),
  ]),
])

# ═════════════════════════ DELF B1 : plus-que-parfait, subjonctif, conditionnel, discours rapporté ═════════════════════════
BELLE_BOIS = STORY('belle-au-bois-dormant', 'É', 'DELFB1', '#8A4A7A', ('La Belle au bois dormant', 'Sleeping Beauty'),
  ('Cent ans de sommeil, un baiser qui n’existe pas chez Perrault… et une belle-mère que les autres versions ont oubliée.', 'A hundred years asleep, a kiss that isn’t in Perrault… and a mother-in-law the other versions left out.'), [
  CH_('belle-au-bois-dormant-1', ('Le sommeil de cent ans', 'The hundred-year sleep'), [
    [S('Un roi et une reine attendaient un enfant depuis si longtemps qu’ils n’y croyaient plus. Quand leur fille est née, ils ont invité sept fées au baptême.', 'A king and queen had been waiting for a child for so long that they no longer believed it would happen. When their daughter was born, they invited seven fairies to the christening.'),
     S('Au milieu du repas, une vieille fée est entrée. On ne l’avait pas invitée, parce qu’on la croyait morte.', 'In the middle of the meal, an old fairy came in. She had not been invited, because people thought she was dead.')],
    [S('Vexée, elle a annoncé que la princesse se percerait la main avec un fuseau et qu’elle en mourrait.', 'Offended, she announced that the princess would prick her hand on a spindle and that she would die of it.'),
     S('Une jeune fée, qui s’était cachée derrière un rideau, a alors pris la parole : « Je ne peux pas défaire ce que mon aînée a fait. La princesse ne mourra pas ; elle dormira cent ans, et un prince viendra la réveiller. »', 'A young fairy, who had hidden behind a curtain, then spoke up: “I cannot undo what my elder has done. The princess will not die; she will sleep for a hundred years, and a prince will come to wake her.”')],
    [S('Le roi a interdit tous les fuseaux du royaume. Mais quinze ans plus tard, en haut d’une tour, la princesse a rencontré une vieille femme qui filait et qui n’avait jamais entendu parler de l’interdiction.', 'The king banned every spindle in the kingdom. But fifteen years later, at the top of a tower, the princess met an old woman who was spinning and who had never heard of the ban.'),
     S('À peine avait-elle touché le fuseau qu’elle s’est évanouie.', 'She had barely touched the spindle when she fainted.'),
     S('Afin qu’elle ne soit pas seule à son réveil, la bonne fée a endormi tout le château, jusqu’au petit chien. Puis une forêt de ronces a poussé autour des murs.', 'So that she would not be alone when she woke up, the good fairy put the whole castle to sleep, right down to the little dog. Then a forest of brambles grew up around the walls.')],
  ], [
    W('le baptême', 'lə ba.tɛm', 'the christening'), W('vexé', 'vɛk.se', 'offended, hurt'), W('se percer', 'sə pɛʁ.se', 'to prick, to pierce'), W('le fuseau', 'lə fy.zo', 'the spindle'),
    W('le rideau', 'lə ʁi.do', 'the curtain'), W('filer', 'fi.le', 'to spin (thread)'), W('s’évanouir', 'se.va.nwiʁ', 'to faint'), W('la ronce', 'la ʁɔ̃s', 'the bramble'),
  ], [
    Q('Why had the old fairy not been invited?', ['People thought she was dead', 'She lived too far away', 'She was the king’s enemy']),
    Q('Why did the good fairy put everyone to sleep?', ['So the princess would not wake up alone', 'To punish the king', 'To hide from the old fairy']),
  ]),
  CH_('belle-au-bois-dormant-2', ('La belle-mère', 'The mother-in-law'), [
    [S('Cent ans après, un prince qui chassait dans la région a demandé à qui appartenaient ces vieilles tours. Chacun lui a répondu selon ce qu’il avait entendu dire.', 'A hundred years later, a prince who was hunting in the area asked who those old towers belonged to. Everyone answered according to what they had heard.'),
     S('Dès qu’il s’est approché, les ronces se sont écartées d’elles-mêmes. Dans une chambre dorée, il a vu la plus belle personne du monde et il s’est mis à genoux.', 'As soon as he came near, the brambles parted by themselves. In a golden room he saw the most beautiful person in the world, and he knelt down.'),
     S('Le charme était fini. La princesse a ouvert les yeux : « C’est vous, mon prince ? Vous vous êtes bien fait attendre. »', 'The spell was over. The princess opened her eyes: “Is that you, my prince? You certainly kept me waiting.”')],
    [S('Ils se sont mariés en secret, et ils ont eu deux enfants, Aurore et Jour. Le prince n’osait pas en parler à sa mère, car elle était de la famille des ogres.', 'They married in secret and had two children, Dawn and Day. The prince did not dare to tell his mother, because she came from a family of ogres.'),
     S('Devenu roi, il est parti à la guerre. Aussitôt, la vieille reine a dit à son cuisinier : « Je veux manger la petite Aurore demain à mon dîner. »', 'Once he had become king, he went off to war. Straight away, the old queen told her cook: “I want to eat little Dawn for my dinner tomorrow.”')],
    [S('Bien qu’il ait peur d’elle, le brave homme a caché la mère et les enfants, et il a servi de l’agneau à leur place.', 'Although he was afraid of her, the good man hid the mother and children, and served lamb instead.'),
     S('Quand l’ogresse s’en est aperçue, elle a fait apporter une grande cuve pleine de serpents. Au même moment, le roi est entré dans la cour, alors qu’on ne l’attendait pas si tôt.', 'When the ogress realised, she had a big vat full of snakes brought in. At that very moment the king rode into the courtyard, although nobody expected him so soon.'),
     S('Folle de rage, elle s’est jetée elle-même dans la cuve. Si le roi était arrivé une heure plus tard, l’histoire aurait fini autrement.', 'Mad with rage, she threw herself into the vat. If the king had arrived an hour later, the story would have ended differently.')],
  ], [
    W('chasser', 'ʃa.se', 'to hunt'), W('appartenir à', 'a.paʁ.tə.niʁ a', 'to belong to'), W('s’écarter', 'se.kaʁ.te', 'to move aside'), W('à genoux', 'a ʒə.nu', 'on one’s knees'),
    W('oser', 'o.ze', 'to dare'), W('l’agneau', 'la.ɲo', 'the lamb'), W('la cuve', 'la kyv', 'the vat'), W('la rage', 'la ʁaʒ', 'the rage'),
  ], [
    Q('Why did the prince keep his marriage secret?', ['His mother came from a family of ogres', 'His father had forbidden it', 'The princess had asked him to']),
    Q('How did the cook save the children?', ['He served lamb instead', 'He sent them to the king', 'He poisoned the queen']),
  ]),
])

PEAU = STORY('peau-d-ane', 'Ç', 'DELFB1', '#C08A3A', ('Peau d’Âne', 'Donkeyskin'),
  ('Trois robes impossibles, une peau d’âne et une bague dans un gâteau : une princesse décide de sa vie.', 'Three impossible dresses, a donkey’s skin and a ring in a cake: a princess takes charge of her own life.'), [
  CH_('peau-d-ane-1', ('Trois robes impossibles', 'Three impossible dresses'), [
    [S('Il était une fois un roi si riche que son âne, au lieu de fumier, donnait chaque matin des pièces d’or.', 'Once upon a time there was a king so rich that his donkey, instead of dung, gave gold coins every morning.'),
     S('Avant de mourir, la reine lui avait fait promettre de n’épouser qu’une femme plus belle qu’elle. Or, dans tout le royaume, seule leur propre fille l’était.', 'Before she died, the queen had made him promise to marry only a woman more beautiful than herself. But in the whole kingdom, only their own daughter was.')],
    [S('Rendu fou par le chagrin, le roi a déclaré qu’il épouserait la princesse. Désespérée, elle a couru chez sa marraine, la fée des Lilas.', 'Driven mad by grief, the king declared that he would marry the princess. In despair, she ran to her godmother, the Lilac Fairy.'),
     S('« Il ne faut pas que tu acceptes, lui a dit la fée. Demande-lui des robes impossibles : il finira par renoncer. »', '“You must not agree,” the fairy told her. “Ask him for impossible dresses: in the end he will give up.”'),
     S('La princesse a donc demandé une robe couleur du temps, puis une robe couleur de lune, puis une robe couleur de soleil. Chaque fois, les couturiers ont réussi.', 'So the princess asked for a dress the colour of the sky, then a dress the colour of the moon, then a dress the colour of the sun. Each time, the dressmakers succeeded.')],
    [S('« Demande-lui la peau de son âne, a conseillé la fée. Jamais il ne te la donnera. » Pourtant, le lendemain, la peau était là.', '“Ask him for the skin of his donkey,” the fairy advised. “He will never give it to you.” Yet the next day, the skin was there.'),
     S('Alors la princesse s’est couvert le visage de suie, elle s’est cachée sous la peau et elle a quitté le palais pendant la nuit.', 'So the princess covered her face with soot, hid under the skin and left the palace during the night.')],
  ], [
    W('l’âne', 'lɑn', 'the donkey'), W('la pièce d’or', 'la pjɛs dɔʁ', 'the gold coin'), W('le chagrin', 'lə ʃa.ɡʁɛ̃', 'grief, sorrow'), W('désespéré', 'de.zɛs.pe.ʁe', 'desperate, in despair'),
    W('renoncer', 'ʁə.nɔ̃.se', 'to give up'), W('le couturier', 'lə ku.ty.ʁje', 'the dressmaker'), W('la peau', 'la po', 'the skin'), W('la suie', 'la sɥi', 'the soot'),
  ], [
    Q('Why did the fairy suggest the dresses?', ['She hoped the king would give up', 'She wanted them for herself', 'The princess loved fashion']),
    Q('How did the princess leave the palace?', ['Hidden under a donkey’s skin', 'In a golden carriage', 'Dressed as a dressmaker']),
  ]),
  CH_('peau-d-ane-2', ('La bague dans le gâteau', 'The ring in the cake'), [
    [S('Très loin de là, une fermière l’a engagée pour laver les torchons et nettoyer la cour. On se moquait d’elle et on l’appelait Peau d’Âne.', 'Far away from there, a farmer’s wife hired her to wash the dishcloths and clean the yard. People made fun of her and called her Donkeyskin.'),
     S('Le dimanche, une fois sa porte fermée, elle ouvrait son coffre et essayait ses robes : ainsi, elle n’oubliait pas qui elle était.', 'On Sundays, once her door was shut, she would open her chest and try on her dresses: that way she did not forget who she was.')],
    [S('Un jour, un prince qui visitait la ferme a regardé par la serrure. Il en est tombé si amoureux qu’il ne mangeait plus.', 'One day, a prince who was visiting the farm looked through the keyhole. He fell so much in love that he stopped eating.'),
     S('Comme sa mère s’inquiétait, il a dit qu’il ne voulait qu’une chose : que Peau d’Âne lui fasse un gâteau.', 'As his mother was worried, he said that he wanted only one thing: for Donkeyskin to bake him a cake.'),
     S('Dans la pâte, elle a laissé tomber sa bague. Certains disent que ce n’était pas un accident.', 'She dropped her ring into the dough. Some say that it was no accident.')],
    [S('Le prince a annoncé qu’il épouserait celle dont le doigt irait à cette bague. Princesses, servantes, toutes sont venues ; aucune n’y est parvenue.', 'The prince announced that he would marry the woman whose finger fitted this ring. Princesses, servants, they all came; none of them managed it.'),
     S('Quand Peau d’Âne a tendu la main, on a ri. Puis la peau a glissé, et l’on a vu la robe couleur de soleil.', 'When Donkeyskin held out her hand, people laughed. Then the skin slipped off, and they saw the dress the colour of the sun.'),
     S('Son père, guéri de sa folie, est venu au mariage et lui a demandé pardon. Moralité : mieux vaut une vie dure qu’un devoir trahi.', 'Her father, cured of his madness, came to the wedding and asked her to forgive him. Moral: better a hard life than a duty betrayed.')],
  ], [
    W('engager', 'ɑ̃.ɡa.ʒe', 'to hire'), W('se moquer de', 'sə mɔ.ke də', 'to make fun of'), W('le coffre', 'lə kɔfʁ', 'the chest, the trunk'), W('la serrure', 'la se.ʁyʁ', 'the keyhole, the lock'),
    W('la pâte', 'la pɑt', 'the dough'), W('la bague', 'la baɡ', 'the ring'), W('le doigt', 'lə dwa', 'the finger'), W('glisser', 'ɡli.se', 'to slip, to slide'),
  ], [
    Q('Why did she try on her dresses on Sundays?', ['Not to forget who she was', 'To sell them', 'To go to church']),
    Q('Whom did the prince promise to marry?', ['The woman whose finger fitted the ring', 'The best cook in the kingdom', 'The richest princess']),
  ]),
])

SOUHAITS = STORY('souhaits-ridicules', 'Â', 'DELFB1', '#7A5A32', ('Les Souhaits ridicules', 'The Ridiculous Wishes'),
  ('Trois souhaits, un bûcheron, un boudin : que feriez-vous à sa place ?', 'Three wishes, a woodcutter, a black pudding: what would you do in his place?'), [
  CH_('souhaits-ridicules-1', ('Trois souhaits', 'Three wishes'), [
    [S('Un bûcheron, fatigué de sa vie, se plaignait que le ciel n’ait jamais réalisé un seul de ses désirs.', 'A woodcutter, tired of his life, was complaining that heaven had never granted a single one of his wishes.'),
     S('Un jour, au milieu du bois, Jupiter lui est apparu, la foudre à la main. « Je ne veux rien ! a crié le pauvre homme. Pas de souhaits, pas de tonnerre, et restons-en là ! »', 'One day, in the middle of the wood, Jupiter appeared to him, thunderbolt in hand. “I don’t want anything!” cried the poor man. “No wishes, no thunder, and let’s leave it at that!”')],
    [S('« N’aie pas peur, a répondu le dieu. Je t’accorde trois souhaits. Mais comme ton bonheur en dépend, réfléchis bien avant de les faire. »', '“Don’t be afraid,” replied the god. “I grant you three wishes. But since your happiness depends on them, think hard before you make them.”'),
     S('Le bûcheron est rentré chez lui en sautant de joie. « Fanchon, faisons un grand feu : nous sommes riches ! Il suffit de souhaiter. »', 'The woodcutter went home jumping for joy. “Fanchon, let’s make a big fire: we’re rich! All we have to do is wish.”')],
    [S('Sa femme, qui était prudente, lui a conseillé d’attendre le lendemain. « La nuit porte conseil », a-t-elle dit.', 'His wife, who was cautious, advised him to wait until the next day. “Sleep on it,” she said.'),
     S('Il a trouvé que c’était une excellente idée. Bien installé devant la cheminée, un verre à la main, il a soupiré : « Avec un si bon feu, une aune de boudin viendrait bien à propos ! »', 'He thought it was an excellent idea. Comfortably settled by the fireplace, a glass in his hand, he sighed: “With such a good fire, a yard of black pudding would be just the thing!”')],
  ], [
    W('se plaindre', 'sə plɛ̃dʁ', 'to complain'), W('la foudre', 'la fudʁ', 'the lightning, the thunderbolt'), W('le tonnerre', 'lə tɔ.nɛʁ', 'the thunder'), W('accorder', 'a.kɔʁ.de', 'to grant'),
    W('le bonheur', 'lə bɔ.nœʁ', 'happiness'), W('prudent', 'pʁy.dɑ̃', 'cautious'), W('la cheminée', 'la ʃə.mi.ne', 'the fireplace'), W('le boudin', 'lə bu.dɛ̃', 'the black pudding (sausage)'),
  ], [
    Q('What did Jupiter advise the woodcutter?', ['To think before wishing', 'To wish for gold', 'To keep it secret']),
    Q('What did Fanchon suggest?', ['Waiting until the next day', 'Asking for a sausage', 'Sending Jupiter away']),
  ]),
  CH_('souhaits-ridicules-2', ('Le nez de Fanchon', 'Fanchon’s nose'), [
    [S('À peine avait-il parlé qu’un très long boudin est sorti de la cheminée et s’est approché d’elle en serpentant.', 'He had barely spoken when a very long black pudding came out of the fireplace and wriggled towards her like a snake.'),
     S('Fanchon a compris que son mari venait de gaspiller un souhait. « Tu aurais pu avoir un empire, de l’or, des diamants ! Et c’est du boudin que tu demandes ? »', 'Fanchon realised that her husband had just wasted a wish. “You could have had an empire, gold, diamonds! And you ask for black pudding?”')],
    [S('« J’ai eu tort, a-t-il reconnu. Je ferai mieux la prochaine fois. » Mais elle continuait à lui faire des reproches.', '“I was wrong,” he admitted. “I’ll do better next time.” But she went on scolding him.'),
     S('Il a fini par s’énerver : « Maudit boudin ! Je voudrais qu’il te pende au bout du nez ! »', 'In the end he lost his temper: “Cursed pudding! I wish it were hanging from the end of your nose!”'),
     S('Aussitôt dit, aussitôt fait. Deux souhaits étaient perdus, et la pauvre Fanchon pouvait à peine parler.', 'No sooner said than done. Two wishes were gone, and poor Fanchon could barely speak.')],
    [S('« Avec le dernier souhait, pensait le bûcheron, je pourrais devenir roi. Mais que dirait une reine avec un nez pareil ? »', '“With the last wish,” thought the woodcutter, “I could become king. But what would a queen say with a nose like that?”'),
     S('Il lui a laissé le choix : être une reine au nez affreux, ou rester bûcheronne avec le nez qu’elle avait avant.', 'He let her choose: to be a queen with a dreadful nose, or to remain a woodcutter’s wife with the nose she had had before.'),
     S('Elle n’a pas hésité longtemps. Ils n’ont eu ni couronne ni trésor, et ils se sont servis du dernier souhait pour redevenir ce qu’ils étaient.', 'She did not hesitate for long. They got neither crown nor treasure, and they used the last wish to become what they had been before.')],
  ], [
    W('gaspiller', 'ɡas.pi.je', 'to waste'), W('l’empire', 'lɑ̃.piʁ', 'the empire'), W('reconnaître', 'ʁə.kɔ.nɛtʁ', 'to admit, to recognise'), W('le reproche', 'lə ʁə.pʁɔʃ', 'the reproach'),
    W('s’énerver', 'se.nɛʁ.ve', 'to lose one’s temper'), W('maudit', 'mo.di', 'cursed'), W('le nez', 'lə ne', 'the nose'), W('la couronne', 'la ku.ʁɔn', 'the crown'),
  ], [
    Q('What was the second wish?', ['That the pudding should hang from her nose', 'That they should be rich', 'That Jupiter should come back']),
    Q('What did they do with the last wish?', ['They went back to how they were', 'They became king and queen', 'They kept it for later']),
  ]),
])

BELLE_BETE = STORY('la-belle-et-la-bete', 'Ë', 'DELFB1', '#7E2A3A', ('La Belle et la Bête', 'Beauty and the Beast'),
  ('Une rose cueillie sans permission, une promesse et un monstre très poli. D’après Jeanne-Marie Leprince de Beaumont.', 'A rose picked without permission, a promise and a very polite monster. After Jeanne-Marie Leprince de Beaumont.'), [
  CH_('la-belle-et-la-bete-1', ('La rose', 'The rose'), [
    [S('Un marchand qui avait perdu sa fortune vivait à la campagne avec ses enfants. La plus jeune était si aimable qu’on l’appelait la Belle.', 'A merchant who had lost his fortune lived in the country with his children. The youngest was so kind that they called her Beauty.'),
     S('Un matin, avant de partir pour la ville, il a demandé à ses filles ce qu’elles désiraient. Les aînées voulaient des robes ; la Belle, qui ne voulait rien lui coûter, a demandé une rose.', 'One morning, before leaving for the city, he asked his daughters what they would like. The elder ones wanted dresses; Beauty, who didn’t want to cost him anything, asked for a rose.')],
    [S('Au retour, il s’est perdu dans la neige. Au bout d’une allée brillait un château où tout était prêt, le feu, le souper, le lit, sans qu’il y ait personne.', 'On the way back, he got lost in the snow. At the end of an avenue shone a castle where everything was ready, the fire, supper, a bed, without anybody being there.'),
     S('Le lendemain, en traversant le jardin, il s’est souvenu de sa promesse et il a cueilli une rose.', 'The next day, as he crossed the garden, he remembered his promise and picked a rose.')],
    [S('Un grand bruit a retenti, et une Bête horrible est apparue. « Je vous ai sauvé la vie et vous me volez mes roses, que j’aime plus que tout au monde ! Il faut que vous mouriez, à moins qu’une de vos filles ne vienne à votre place. »', 'There was a loud noise, and a horrible Beast appeared. “I saved your life and you steal my roses, which I love more than anything in the world! You must die, unless one of your daughters comes in your place.”'),
     S('Le marchand n’avait pas l’intention d’accepter. Mais quand la Belle a appris l’histoire, elle a déclaré : « C’est moi qui ai demandé la rose. C’est moi qui irai. »', 'The merchant had no intention of agreeing. But when Beauty heard the story, she declared: “I am the one who asked for the rose. I am the one who will go.”')],
  ], [
    W('le marchand', 'lə maʁ.ʃɑ̃', 'the merchant'), W('la fortune', 'la fɔʁ.tyn', 'the fortune'), W('aimable', 'ɛ.mabl', 'kind, pleasant'), W('l’allée', 'la.le', 'the avenue, the path'),
    W('le souper', 'lə su.pe', 'the supper'), W('cueillir', 'kœ.jiʁ', 'to pick'), W('horrible', 'ɔ.ʁibl', 'horrible'), W('à moins que', 'a mwɛ̃ kə', 'unless'),
  ], [
    Q('Why did Beauty ask for only a rose?', ['She didn’t want to cost her father money', 'She hated dresses', 'She knew the Beast’s garden']),
    Q('Why was the Beast angry?', ['The merchant had picked a rose', 'The merchant had eaten supper', 'The merchant had come at night']),
  ]),
  CH_('la-belle-et-la-bete-2', ('Le retour', 'The return'), [
    [S('La Belle s’attendait à être dévorée ; elle a trouvé une bibliothèque, un clavecin et un appartement à son nom.', 'Beauty expected to be devoured; she found a library, a harpsichord and a set of rooms with her name on the door.'),
     S('Chaque soir, la Bête lui rendait visite pendant le souper. « Je suis un monstre, disait-elle. — Il y a bien des hommes qui sont plus monstres que vous », répondait la Belle.', 'Every evening, the Beast visited her during supper. “I am a monster,” he would say. “There are plenty of men who are more monstrous than you,” Beauty would answer.'),
     S('Et chaque soir, la Bête lui demandait si elle voulait être sa femme. Chaque soir, elle disait non, avec douceur.', 'And every evening, the Beast asked her if she would be his wife. Every evening she said no, gently.')],
    [S('Un jour, un miroir magique lui a montré son père malade. La Bête l’a laissée partir, à condition qu’elle revienne au bout de huit jours. « Si vous ne revenez pas, je mourrai de chagrin. »', 'One day, a magic mirror showed her that her father was ill. The Beast let her go, provided that she came back after a week. “If you don’t come back, I shall die of grief.”'),
     S('Ses sœurs, jalouses de son bonheur, ont fait semblant de pleurer pour qu’elle reste plus longtemps. La dixième nuit, elle a rêvé que la Bête était étendue dans l’herbe, mourante.', 'Her sisters, jealous of her happiness, pretended to cry so that she would stay longer. On the tenth night, she dreamed that the Beast was lying in the grass, dying.')],
    [S('Elle est revenue aussitôt, et l’a trouvée près du canal. « Non, ma chère Bête, vous ne mourrez pas. Je croyais n’avoir que de l’amitié pour vous, mais je ne pourrais pas vivre sans vous voir. »', 'She came back at once, and found him by the canal. “No, my dear Beast, you will not die. I thought I felt only friendship for you, but I could not live without seeing you.”'),
     S('Le château s’est illuminé. La Bête avait disparu ; à ses pieds se tenait un prince, qu’une méchante fée avait condamné à garder cette forme jusqu’à ce que quelqu’un consente à l’épouser.', 'The castle lit up. The Beast had disappeared; at her feet stood a prince, whom a wicked fairy had condemned to keep that shape until someone agreed to marry him.'),
     S('« Et ma Bête, où est-elle ? » a demandé la Belle. « Vous la voyez devant vous », a répondu le prince.', '“And my Beast, where is he?” asked Beauty. “You see him before you,” replied the prince.')],
  ], [
    W('dévorer', 'de.vɔ.ʁe', 'to devour'), W('le clavecin', 'lə klav.sɛ̃', 'the harpsichord'), W('rendre visite à', 'ʁɑ̃dʁ vi.zit a', 'to visit (someone)'), W('le miroir', 'lə mi.ʁwaʁ', 'the mirror'),
    W('jaloux', 'ʒa.lu', 'jealous'), W('faire semblant de', 'fɛʁ sɑ̃.blɑ̃ də', 'to pretend to'), W('l’amitié', 'la.mi.tje', 'friendship'), W('condamner', 'kɔ̃.da.ne', 'to condemn'),
  ], [
    Q('Why did Beauty stay longer than a week?', ['Her sisters pretended to cry', 'Her father forbade her to leave', 'She lost the magic mirror']),
    Q('What had broken the prince’s curse?', ['Someone agreed to marry him', 'He read every book', 'A fairy forgave him']),
  ]),
])

# ═════════════════════════ DELF B2 : contes au passé simple (Mme d'Aulnoy, Mlle Lhéritier) ═════════════════════════
OISEAU = STORY('l-oiseau-bleu', 'Æ', 'DELFB2', '#3E7AC2', ('L’Oiseau bleu', 'The Blue Bird'),
  ('Un roi changé en oiseau, une fenêtre et beaucoup de malentendus. D’après Madame d’Aulnoy.', 'A king turned into a bird, a window and a great many misunderstandings. After Madame d’Aulnoy.'), [
  CH_('l-oiseau-bleu-1', ('La fenêtre de la tour', 'The tower window'), [
    [S('Un roi veuf avait une fille, Florine, aussi gaie que belle. Il épousa une veuve dont la fille, Truitonne, devait son nom à ses taches de rousseur et sa réputation à son caractère.', 'A widowed king had a daughter, Florine, as cheerful as she was beautiful. He married a widow whose daughter, Truitonne, owed her name to her freckles and her reputation to her temper.'),
     S('Lorsque le roi Charmant vint en visite, la reine cacha les robes de Florine et para Truitonne de diamants. Peine perdue : il ne vit que Florine.', 'When King Charming came to visit, the queen hid Florine’s dresses and decked Truitonne out in diamonds. It was no use: he had eyes only for Florine.')],
    [S('Furieuse, la reine fit enfermer la jeune fille dans une tour. Puis, une nuit sans lune, elle conduisit le roi auprès de Truitonne en lui faisant croire que c’était Florine. Il lui donna sa bague et jura de l’épouser.', 'Furious, the queen had the girl locked up in a tower. Then, one moonless night, she led the king to Truitonne, making him believe she was Florine. He gave her his ring and swore to marry her.'),
     S('Quand il découvrit la ruse, il refusa tout net. « Choisissez, dit la fée Soussio, marraine de Truitonne : l’épouser, ou être oiseau pendant sept ans. »', 'When he discovered the trick, he flatly refused. “Choose,” said the fairy Soussio, Truitonne’s godmother: “marry her, or be a bird for seven years.”'),
     S('À peine eut-il répondu que ses bras se couvrirent de plumes bleues, et il s’envola par la fenêtre.', 'He had scarcely answered when his arms were covered in blue feathers, and he flew out of the window.')],
    [S('Il chercha si longtemps qu’il finit par trouver la tour. Chaque nuit, pendant deux ans, il se posa sur le bord de la fenêtre, et les deux amants parlèrent jusqu’à l’aube.', 'He searched for so long that he ended up finding the tower. Every night, for two years, he settled on the window sill, and the two lovers talked until dawn.'),
     S('Une espionne les entendit. La reine fit alors attacher des couteaux aux branches du cyprès où il se reposait. Blessé, l’oiseau crut que Florine l’avait trahi, et ne revint plus.', 'A spy overheard them. The queen then had knives tied to the branches of the cypress tree where he rested. Wounded, the bird believed that Florine had betrayed him, and never came back.')],
  ], [
    W('veuf / veuve', 'vœf / vœv', 'widowed; the widower / the widow'), W('la tache de rousseur', 'la taʃ də ʁu.sœʁ', 'the freckle'), W('enfermer', 'ɑ̃.fɛʁ.me', 'to lock up'), W('jurer', 'ʒy.ʁe', 'to swear'),
    W('la ruse', 'la ʁyz', 'the trick, cunning'), W('la plume', 'la plym', 'the feather'), W('l’espion / l’espionne', 'lɛs.pjɔ̃ / lɛs.pjɔn', 'the spy'), W('trahir', 'tʁa.iʁ', 'to betray'),
  ], [
    Q('Why did Charming promise to marry Truitonne?', ['He thought he was speaking to Florine', 'He wanted her diamonds', 'The king ordered him to']),
    Q('Why did the bird stop coming?', ['He believed Florine had betrayed him', 'The seven years were over', 'He had forgotten the way']),
  ]),
  CH_('l-oiseau-bleu-2', ('Le cabinet des échos', 'The chamber of echoes'), [
    [S('Le vieux roi mourut, le peuple chassa la reine et Florine fut libérée. Déguisée en paysanne, elle partit à pied à la recherche de son oiseau.', 'The old king died, the people drove the queen out and Florine was set free. Disguised as a peasant, she set off on foot to look for her bird.'),
     S('Une vieille femme qu’elle avait aidée lui remit quatre œufs. « Casse-les quand tu seras au désespoir », lui conseilla-t-elle. C’était une fée.', 'An old woman she had helped gave her four eggs. “Break them when you are in despair,” she advised. She was a fairy.')],
    [S('Florine arriva dans la capitale de Charmant et y apprit une terrible nouvelle : ayant retrouvé sa forme humaine à condition de se marier, il épouserait Truitonne le lendemain.', 'Florine arrived in Charming’s capital and learned terrible news there: having got his human shape back on condition that he married, he was to wed Truitonne the next day.'),
     S('Elle cassa un œuf, dont sortit un carrosse d’acier tiré par des souris vertes. Truitonne le voulut aussitôt. « Je ne demande pas d’argent, répondit la paysanne, mais une nuit dans le cabinet des échos. »', 'She broke an egg, and out came a steel carriage drawn by green mice. Truitonne wanted it at once. “I ask for no money,” replied the peasant girl, “only a night in the chamber of echoes.”'),
     S('Tout ce que l’on murmurait dans cette pièce s’entendait dans la chambre du roi. Florine y pleura jusqu’au matin ; mais Charmant, qui ne dormait plus, prenait chaque soir un remède, et il n’entendit rien.', 'Everything whispered in that room could be heard in the king’s bedroom. Florine wept there until morning; but Charming, who could no longer sleep, took a remedy every evening, and he heard nothing.')],
    [S('Un domestique, qui dormait à côté, lui rapporta ces plaintes. La nuit suivante, Charmant ne but pas son remède.', 'A servant who slept next door told him of the weeping. The next night, Charming did not drink his remedy.'),
     S('« Oiseau bleu, couleur du temps, murmura la voix, m’as-tu donc oubliée ? » Il courut, il la reconnut, et chacun raconta à l’autre ce qu’on lui avait fait croire.', '“Blue bird, colour of the sky,” whispered the voice, “have you forgotten me, then?” He ran, he recognised her, and each told the other what they had been made to believe.'),
     S('Quant à Truitonne, elle entra en criant si fort que la bonne fée la changea en truie. Il aurait suffi, dit-on, que les deux amants se parlent plus tôt.', 'As for Truitonne, she came in shouting so loudly that the good fairy turned her into a sow. All it would have taken, they say, was for the two lovers to talk to each other sooner.')],
  ], [
    W('chasser', 'ʃa.se', 'to drive out'), W('déguisé', 'de.ɡi.ze', 'disguised'), W('à la recherche de', 'a la ʁə.ʃɛʁʃ də', 'in search of'), W('le désespoir', 'lə de.zɛs.pwaʁ', 'despair'),
    W('l’acier', 'la.sje', 'steel'), W('murmurer', 'myʁ.my.ʁe', 'to whisper'), W('le remède', 'lə ʁə.mɛd', 'the remedy'), W('le domestique', 'lə dɔ.mɛs.tik', 'the servant'),
  ], [
    Q('What did Florine ask for in exchange for the carriage?', ['A night in the chamber of echoes', 'A large sum of money', 'Truitonne’s ring']),
    Q('Why did Charming not hear her at first?', ['He had taken a sleeping remedy', 'He had left the palace', 'The room had no echo']),
  ]),
])

CHATTE = STORY('la-chatte-blanche', 'Ï', 'DELFB2', '#6A5A9A', ('La Chatte blanche', 'The White Cat'),
  ('Trois épreuves absurdes, un château servi par des mains sans corps et une chatte qui en sait long. D’après Madame d’Aulnoy.', 'Three absurd tasks, a castle served by bodiless hands and a cat who knows more than she says. After Madame d’Aulnoy.'), [
  CH_('la-chatte-blanche-1', ('Les mains sans corps', 'The bodiless hands'), [
    [S('Un roi craignait que ses trois fils ne lui prennent sa couronne avant qu’il ne soit mort. Afin de les éloigner, il promit son royaume à celui qui lui rapporterait, au bout d’un an, le plus petit chien du monde.', 'A king feared that his three sons would take his crown before he was dead. In order to send them away, he promised his kingdom to the one who would bring him, after a year, the smallest dog in the world.'),
     S('Les princes se séparèrent sans jalousie. Le plus jeune, surpris par l’orage dans une forêt, aperçut une lumière et frappa à la porte d’un château de porcelaine.', 'The princes parted without jealousy. The youngest, caught by a storm in a forest, saw a light and knocked at the door of a porcelain castle.')],
    [S('Des mains sans corps, tenant des flambeaux, le poussèrent doucement à travers soixante salons. On le sécha, on l’habilla, on le conduisit à table.', 'Bodiless hands, holding torches, gently pushed him through sixty drawing rooms. He was dried, dressed and led to the table.'),
     S('Une petite silhouette entra alors, couverte d’un long voile noir. C’était la plus jolie chatte blanche qui eût jamais existé. « Fils de roi, dit-elle, sois le bienvenu. »', 'Then a small figure came in, covered by a long black veil. She was the prettiest white cat that had ever existed. “Son of a king,” she said, “be welcome.”')],
    [S('Elle avait de l’esprit et l’on ne s’ennuyait jamais auprès d’elle : chasses à dos de singe, concerts de matous, longues conversations. L’année passa si vite qu’il en oublia sa mission.', 'She was witty and one was never bored in her company: hunting on monkey-back, tomcat concerts, long conversations. The year went by so fast that he forgot his mission.'),
     S('Ce fut la Chatte qui la lui rappela. Elle lui remit un gland : « Approche-le de ton oreille. » À l’intérieur, on aboyait.', 'It was the Cat who reminded him of it. She handed him an acorn: “Hold it to your ear.” Inside, something was barking.'),
     S('Devant toute la cour, il ouvrit le gland. Le chien passa au travers d’une bague sans la toucher.', 'Before the whole court, he opened the acorn. The dog walked through a ring without touching it.')],
  ], [
    W('craindre', 'kʁɛ̃dʁ', 'to fear'), W('éloigner', 'e.lwa.ɲe', 'to send away'), W('l’orage', 'lɔ.ʁaʒ', 'the thunderstorm'), W('le flambeau', 'lə flɑ̃.bo', 'the torch'),
    W('le voile', 'lə vwal', 'the veil'), W('avoir de l’esprit', 'a.vwaʁ də lɛs.pʁi', 'to be witty'), W('le gland', 'lə ɡlɑ̃', 'the acorn'), W('aboyer', 'a.bwa.je', 'to bark'),
  ], [
    Q('Why did the king send his sons away?', ['He was afraid they would take his crown', 'He wanted a pet', 'They had quarrelled']),
    Q('Who reminded the prince of his mission?', ['The White Cat', 'His brothers', 'A bodiless hand']),
  ]),
  CH_('la-chatte-blanche-2', ('La troisième épreuve', 'The third task'), [
    [S('Le roi, embarrassé, exigea alors une toile si fine qu’elle passerait par le trou d’une aiguille. Un an plus tard, le prince cassa devant lui une noix.', 'The king, in an awkward position, then demanded a cloth so fine that it would pass through the eye of a needle. A year later, the prince cracked a walnut before him.'),
     S('Il y trouva une noisette, dans la noisette un noyau de cerise, dans le noyau un grain de blé, dans le blé un grain de millet. On commençait à rire. Il en tira quatre cents mètres de toile, où étaient peints tous les animaux de la terre.', 'In it he found a hazelnut, in the hazelnut a cherry stone, in the stone a grain of wheat, in the wheat a grain of millet. People were beginning to laugh. He drew out four hundred metres of cloth, painted with every animal on earth.')],
    [S('« Il faut un héritier marié, déclara le roi, à bout d’arguments. Que chacun revienne avec une princesse ; la plus belle décidera. »', '“An heir must be married,” declared the king, who had run out of arguments. “Let each of you come back with a princess; the most beautiful will settle it.”'),
     S('À la fin de la troisième année, la Chatte blanche dit au prince : « Pour ramener ta princesse, il faut que tu me coupes la tête et la queue, et que tu les jettes au feu. — Jamais ! » s’écria-t-il.', 'At the end of the third year, the White Cat said to the prince: “To bring back your princess, you must cut off my head and my tail and throw them into the fire.” “Never!” he cried.'),
     S('Elle insista tant qu’il finit par obéir, en tremblant. Une jeune femme se dressa devant lui : ayant refusé d’épouser un nain choisi par les fées, elle avait été condamnée à cette forme jusqu’à ce qu’un homme l’aimât pour son esprit.', 'She insisted so much that he finally obeyed, trembling. A young woman rose up before him: having refused to marry a dwarf chosen by the fairies, she had been condemned to that shape until a man should love her for her mind.')],
    [S('Elle se présenta à la cour dans un rocher de cristal. Le roi balbutia qu’elle méritait sa couronne.', 'She arrived at court inside a crystal rock. The king stammered that she deserved his crown.'),
     S('« Sire, répondit-elle, je ne suis pas venue vous prendre un royaume : j’en possède six. Permettez que je vous en offre un, ainsi qu’à chacun de vos fils aînés. Il nous en restera trois. »', '“Sire,” she replied, “I have not come to take a kingdom from you: I own six. Allow me to offer you one, and one to each of your elder sons. We shall still have three left.”')],
  ], [
    W('la toile', 'la twal', 'the cloth, the canvas'), W('l’aiguille', 'le.ɡɥij', 'the needle'), W('la noix', 'la nwa', 'the walnut'), W('le noyau', 'lə nwa.jo', 'the stone (of a fruit)'),
    W('l’héritier', 'le.ʁi.tje', 'the heir'), W('être à bout de', 'ɛtʁ a bu də', 'to have run out of'), W('trembler', 'tʁɑ̃.ble', 'to tremble'), W('balbutier', 'bal.by.sje', 'to stammer'),
  ], [
    Q('What did the prince have to do to break the spell?', ['Cut off the Cat’s head and tail', 'Marry a fairy', 'Steal the king’s crown']),
    Q('How did the princess settle the question of the kingdom?', ['She gave kingdoms away', 'She took the king’s crown', 'She chose the eldest son']),
  ]),
])

FINETTE = STORY('l-adroite-princesse', 'Ù', 'DELFB2', '#B8862A', ('L’Adroite Princesse', 'The Discreet Princess'),
  ('Trois sœurs, trois quenouilles de verre et une héroïne qui se défend toute seule. D’après Marie-Jeanne Lhéritier, nièce de Perrault.', 'Three sisters, three glass distaffs and a heroine who looks after herself. After Marie-Jeanne Lhéritier, Perrault’s niece.'), [
  CH_('l-adroite-princesse-1', ('Les quenouilles de verre', 'The glass distaffs'), [
    [S('Un roi avait trois filles. Nonchalante se levait à midi et oubliait la moitié de ses vêtements ; Babillarde parlait du matin au soir, sans que l’on sût toujours de quoi ; Finette pensait à tout.', 'A king had three daughters. Nonchalante got up at noon and forgot half her clothes; Babillarde talked from morning to night, without anyone always knowing what about; Finette thought of everything.'),
     S('C’était elle qui avait deviné le piège caché dans un traité et sauvé le royaume. L’ambassadeur trompeur, le prince Riche-Cautèle, ne le lui avait pas pardonné.', 'It was she who had spotted the trap hidden in a treaty and saved the kingdom. The deceitful ambassador, Prince Riche-Cautèle, had not forgiven her for it.')],
    [S('Devant partir à la guerre, le roi demanda à une fée trois quenouilles de verre, qui se briseraient si leur propriétaire manquait à sa parole. Puis il enferma ses filles dans une tour, à condition qu’elles n’ouvrent à personne.', 'As he had to go off to war, the king asked a fairy for three glass distaffs, which would break if their owner failed to keep her word. Then he shut his daughters up in a tower, on condition that they open the door to nobody.'),
     S('On montait les repas dans un panier, au moyen d’une poulie. Au bout de quelques jours, les deux aînées s’ennuyaient à mourir.', 'Meals were hauled up in a basket by means of a pulley. After a few days, the two elder sisters were bored to death.')],
    [S('Un soir, une vieille mendiante supplia qu’on l’abritât du froid. Malgré l’avis de Finette, ses sœurs la hissèrent dans le panier. Sous les haillons se cachait Riche-Cautèle.', 'One evening, an old beggar woman pleaded to be sheltered from the cold. Against Finette’s advice, her sisters hauled her up in the basket. Under the rags hid Riche-Cautèle.'),
     S('Il jura à Nonchalante qu’il l’aimait, puis tint le même discours à Babillarde. Chacune promit de l’épouser, et deux quenouilles se brisèrent.', 'He swore to Nonchalante that he loved her, then gave Babillarde the same speech. Each promised to marry him, and two distaffs shattered.')],
  ], [
    W('adroit', 'a.dʁwa', 'skilful, clever'), W('deviner', 'də.vi.ne', 'to guess'), W('le piège', 'lə pjɛʒ', 'the trap'), W('le traité', 'lə tʁɛ.te', 'the treaty'),
    W('se briser', 'sə bʁi.ze', 'to shatter'), W('le panier', 'lə pa.nje', 'the basket'), W('supplier', 'sy.pli.je', 'to beg, to plead'), W('les haillons', 'le ɑ.jɔ̃', 'rags'),
  ], [
    Q('Why did Riche-Cautèle hold a grudge against Finette?', ['She had seen through his treaty', 'She had refused to feed him', 'She had broken his distaff']),
    Q('What did a broken distaff mean?', ['Its owner had broken her word', 'The war was lost', 'The tower was open']),
  ]),
  CH_('l-adroite-princesse-2', ('Méfiance est mère de sûreté', 'Better safe than sorry'), [
    [S('Restait Finette. Le prince enfonça sa porte ; il la trouva un marteau à la main. « Approchez, dit-elle, et je vous fends la tête. »', 'That left Finette. The prince broke down her door; he found her with a hammer in her hand. “Come any closer,” she said, “and I’ll split your head open.”'),
     S('Feignant de céder, elle lui proposa de patienter et lui prépara un lit moelleux… au-dessus d’un trou qui donnait dans les égouts du château. Il s’y jeta avec élégance, et disparut.', 'Pretending to give in, she suggested that he wait and made him up a soft bed… over a hole that led into the castle sewers. He threw himself onto it elegantly, and vanished.')],
    [S('Couvert de bleus, il ne rêva plus que de vengeance. Il la fit enlever et lui montra un tonneau hérissé de lames, dans lequel il comptait la faire rouler du haut d’une montagne.', 'Covered in bruises, he now dreamed only of revenge. He had her kidnapped and showed her a barrel bristling with blades, in which he meant to roll her down a mountain.'),
     S('Comme il se penchait pour vérifier que les pointes étaient bien aiguisées, Finette l’y poussa d’un coup de pied. Le tonneau dévala la pente.', 'As he leaned over to check that the points were nice and sharp, Finette kicked him in. The barrel hurtled down the slope.')],
    [S('Avant de mourir, il fit jurer à son frère, l’honnête Bel-à-Voir, d’épouser Finette et de la tuer le soir des noces. Désespéré, le jeune homme se crut obligé de tenir parole.', 'Before he died, he made his brother, the honest Bel-à-Voir, swear to marry Finette and to kill her on their wedding night. In despair, the young man felt bound to keep his word.'),
     S('Mais elle, qui trouvait son mari bien triste pour un jour de fête, avait couché à sa place une poupée de paille. Il frappa, fondit en larmes et jeta son épée au loin.', 'But she, who found her husband rather sad for a day of celebration, had laid a straw doll in her place. He struck, burst into tears and flung his sword away.'),
     S('« Arrêtez ! dit Finette en sortant de derrière le rideau. Une promesse injuste n’oblige personne. » Ils vécurent heureux, et elle garda sa quenouille intacte sur la cheminée.', '“Stop!” said Finette, coming out from behind the curtain. “An unjust promise binds no one.” They lived happily, and she kept her distaff, unbroken, on the mantelpiece.')],
  ], [
    W('le marteau', 'lə maʁ.to', 'the hammer'), W('feindre', 'fɛ̃dʁ', 'to feign, to pretend'), W('moelleux', 'mwa.lø', 'soft'), W('l’égout', 'le.ɡu', 'the sewer'),
    W('la vengeance', 'la vɑ̃.ʒɑ̃s', 'revenge'), W('le tonneau', 'lə tɔ.no', 'the barrel'), W('se pencher', 'sə pɑ̃.ʃe', 'to lean over'), W('la paille', 'la pɑj', 'straw'),
  ], [
    Q('What happened to Riche-Cautèle at the top of the mountain?', ['Finette pushed him into his own barrel', 'He slipped on the snow', 'His brother betrayed him']),
    Q('What is Finette’s conclusion?', ['An unjust promise binds no one', 'A promise must always be kept', 'Princes cannot be trusted']),
  ]),
])

BICHE = STORY('la-biche-au-bois', 'Ü', 'DELFB2', '#4E7A4A', ('La Biche au bois', 'The Doe in the Wood'),
  ('Une princesse qui ne doit pas voir le jour, un carrosse fendu et une flèche tirée trop vite. D’après Madame d’Aulnoy.', 'A princess who must not see daylight, a slashed carriage and an arrow shot too soon. After Madame d’Aulnoy.'), [
  CH_('la-biche-au-bois-1', ('Le carrosse sans fenêtres', 'The carriage without windows'), [
    [S('Une reine sans enfant fut conduite par une écrevisse, qui était fée, jusqu’à un palais de diamant. On lui prédit une fille, Désirée ; mais, au baptême, la reine oublia d’inviter l’Écrevisse.', 'A queen without children was led by a crayfish, who was a fairy, to a diamond palace. She was told she would have a daughter, Désirée; but, at the christening, the queen forgot to invite the Crayfish.'),
     S('« Ingrate ! tonna la fée. Si votre fille voit la lumière du jour avant ses vingt ans, elle aura lieu de s’en repentir. » On bâtit donc un palais sans fenêtres, éclairé par mille bougies.', '“Ungrateful woman!” thundered the fairy. “If your daughter sees the light of day before she is twenty, she will have cause to regret it.” So a palace was built without windows, lit by a thousand candles.')],
    [S('Les années passèrent. Le prince Guerrier, à qui l’on avait envoyé le portrait de Désirée, en tomba si éperdument amoureux qu’il en perdit l’appétit et parlait au tableau.', 'The years went by. Prince Guerrier, who had been sent Désirée’s portrait, fell so desperately in love that he lost his appetite and talked to the painting.'),
     S('Il ne restait que trois mois à attendre ; on le crut mourant. Le roi consentit alors à laisser partir sa fille, pourvu que son carrosse fût fermé de toutes parts.', 'There were only three months left to wait; he was thought to be dying. The king then agreed to let his daughter leave, provided that her carriage was closed on all sides.')],
    [S('Parmi ses dames voyageait Longue-Épine, que la jalousie rongeait. En plein midi, sa mère sortit un grand couteau et fendit le toit du carrosse.', 'Among her ladies travelled Longue-Épine, who was eaten up with jealousy. In the middle of the day, her mother took out a large knife and slashed open the roof of the carriage.'),
     S('À peine le soleil l’eut-il touchée que Désirée bondit par la portière et s’enfuit dans la forêt, sous la forme d’une biche blanche. Seule la fidèle Giroflée courut derrière elle.', 'The sun had scarcely touched her when Désirée leapt out of the door and fled into the forest in the form of a white doe. Only faithful Giroflée ran after her.')],
  ], [
    W('l’écrevisse', 'le.kʁə.vis', 'the crayfish'), W('prédire', 'pʁe.diʁ', 'to foretell'), W('ingrat', 'ɛ̃.ɡʁa', 'ungrateful'), W('la bougie', 'la bu.ʒi', 'the candle'),
    W('le tableau', 'lə ta.blo', 'the painting'), W('la jalousie', 'la ʒa.lu.zi', 'jealousy'), W('fendre', 'fɑ̃dʁ', 'to split, to slash open'), W('s’enfuir', 'sɑ̃.fɥiʁ', 'to run away'),
  ], [
    Q('Why was Désirée raised without daylight?', ['A fairy had cursed her', 'She had weak eyes', 'Her parents were too poor for windows']),
    Q('Who caused her transformation?', ['Longue-Épine’s mother', 'Giroflée', 'Prince Guerrier']),
  ]),
  CH_('la-biche-au-bois-2', ('La flèche', 'The arrow'), [
    [S('Longue-Épine se présenta à la cour sous le nom de Désirée. En la voyant, le prince recula : « On m’a trompé ! Ce n’est pas la personne dont j’ai le portrait. »', 'Longue-Épine presented herself at court under the name of Désirée. When he saw her, the prince stepped back: “I have been deceived! This is not the person whose portrait I have.”'),
     S('Honteux et désespéré, il quitta le palais en secret et chercha refuge au fond d’un bois, dans la cabane d’une vieille femme.', 'Ashamed and in despair, he left the palace secretly and sought refuge deep in a wood, in an old woman’s cottage.')],
    [S('Or Désirée logeait dans la chambre voisine. Biche tout le jour, elle redevenait femme dès que la nuit tombait, sans que ni l’un ni l’autre se doutât de rien.', 'Now Désirée was staying in the next room. A doe all day long, she became a woman again as soon as night fell, without either of them suspecting a thing.'),
     S('Le prince aperçut une biche blanche et la poursuivit trois jours durant. Le troisième, il tira une flèche et l’atteignit à la patte.', 'The prince caught sight of a white doe and chased her for three days running. On the third, he shot an arrow and hit her in the leg.'),
     S('Quand il la vit couchée dans l’herbe, le regard presque humain, il eut honte de son geste. Il pansa la plaie avec son mouchoir et la supplia de ne plus le fuir.', 'When he saw her lying in the grass, with an almost human look in her eyes, he was ashamed of what he had done. He dressed the wound with his handkerchief and begged her not to run from him any more.')],
    [S('Ce soir-là, son ami Becafigue, qui avait entendu des voix à travers la cloison, y perça un petit trou. Il vit une jeune femme, le bras entouré du mouchoir du prince.', 'That evening, his friend Becafigue, who had heard voices through the partition wall, made a small hole in it. He saw a young woman, her arm wrapped in the prince’s handkerchief.'),
     S('Le prince reconnut enfin le visage du portrait et tomba à ses genoux. « Quelle que soit votre forme, dit-il, c’est vous que je cherchais. »', 'At last the prince recognised the face in the portrait and fell to his knees. “Whatever your shape,” he said, “it was you I was looking for.”'),
     S('Le jour se leva, et Désirée resta Désirée : elle avait eu vingt ans dans la nuit. On pardonna même à Longue-Épine, ce que la fée trouva exagéré.', 'Day broke, and Désirée remained Désirée: she had turned twenty in the night. Even Longue-Épine was forgiven, which the fairy thought was going too far.')],
  ], [
    W('tromper', 'tʁɔ̃.pe', 'to deceive'), W('le refuge', 'lə ʁə.fyʒ', 'the refuge, the shelter'), W('se douter de', 'sə du.te də', 'to suspect'), W('la flèche', 'la flɛʃ', 'the arrow'),
    W('panser', 'pɑ̃.se', 'to dress (a wound)'), W('la plaie', 'la plɛ', 'the wound'), W('le mouchoir', 'lə mu.ʃwaʁ', 'the handkerchief'), W('la cloison', 'la klwa.zɔ̃', 'the partition wall'),
  ], [
    Q('How did the prince know Longue-Épine was an impostor?', ['She did not look like the portrait', 'Giroflée had warned him', 'She was wearing his handkerchief']),
    Q('What gave Désirée away?', ['The prince’s handkerchief on her arm', 'Her voice in the forest', 'A letter from her father']),
  ]),
])

# ═════════════════════════ DALF C1 : contes philosophiques et moraux du XVIIIe siècle (Voltaire, Mme Leprince de Beaumont) ═════════════════════════
MICRO = STORY('micromegas', 'é', 'DALFC1', '#2E3E7A', ('Micromégas', 'Micromegas'),
  ('Un géant venu de Sirius découvre, au microscope, des atomes qui raisonnent. D’après Voltaire.', 'A giant from Sirius discovers, under a microscope, atoms that reason. After Voltaire.'), [
  CH_('micromegas-1', ('Le voyageur de Sirius', 'The traveller from Sirius'), [
    [S('Dans l’une de ces planètes qui tournent autour de l’étoile nommée Sirius vivait un jeune homme de beaucoup d’esprit. Il s’appelait Micromégas, nom qui convient fort à tous les grands, et il mesurait huit lieues de haut.', 'On one of the planets that revolve around the star called Sirius lived a young man of great wit. His name was Micromegas, a name that suits all great people very well, and he was eight leagues tall.'),
     S('Vers la fin de son enfance, à quatre cent cinquante ans, il publia un livre sur les insectes. Un juge fort ignorant, et d’autant plus scrupuleux, le fit condamner sans l’avoir lu ; l’auteur eut ordre de ne point paraître à la cour pendant huit cents ans.', 'Towards the end of his childhood, at four hundred and fifty, he published a book on insects. A very ignorant judge, and all the more scrupulous for it, had it condemned without having read it; the author was ordered not to appear at court for eight hundred years.')],
    [S('Il ne fut que médiocrement affligé d’être banni d’une cour qui n’était remplie que de tracasseries. Il se mit à voyager de planète en planète, tantôt à l’aide d’un rayon de soleil, tantôt par la commodité d’une comète.', 'He was only moderately distressed at being banished from a court that was full of nothing but petty annoyances. He set about travelling from planet to planet, now with the help of a sunbeam, now by the convenience of a comet.'),
     S('Sur Saturne, il se lia d’amitié avec le secrétaire de l’Académie, un nain de deux kilomètres qui n’avait rien inventé, mais qui rendait un fort bon compte des inventions des autres.', 'On Saturn, he became friends with the secretary of the Academy, a dwarf two kilometres tall who had invented nothing, but who gave a very good account of other people’s inventions.')],
    [S('« Nous n’avons que soixante-douze sens, soupirait le nain, et nous nous plaignons tous les jours du peu. — Nous en avons près de mille, répondit Micromégas, et il nous reste encore je ne sais quelle inquiétude. »', '“We have only seventy-two senses,” sighed the dwarf, “and we complain every day of how few they are.” “We have nearly a thousand,” replied Micromegas, “and we are still left with some vague uneasiness.”'),
     S('S’étant communiqué l’un à l’autre un peu de ce qu’ils savaient, et beaucoup de ce qu’ils ne savaient pas, ils résolurent de faire ensemble un petit voyage philosophique. C’est ainsi qu’ils abordèrent sur la Terre, au bord de la mer Baltique, le 5 juillet 1737.', 'Having shared with each other a little of what they knew, and a great deal of what they did not know, they resolved to make a little philosophical journey together. That is how they landed on Earth, on the shore of the Baltic Sea, on 5 July 1737.')],
  ], [
    W('une lieue', 'yn ljø', 'a league (about four kilometres)'), W('scrupuleux', 'skʁy.py.lø', 'scrupulous'), W('affligé', 'a.fli.ʒe', 'distressed'), W('bannir', 'ba.niʁ', 'to banish'),
    W('la tracasserie', 'la tʁa.kas.ʁi', 'petty annoyance'), W('se lier d’amitié', 'sə lje da.mi.tje', 'to become friends'), W('rendre compte de', 'ʁɑ̃dʁ kɔ̃t də', 'to give an account of'), W('résoudre de', 'ʁe.zudʁ də', 'to resolve to'),
  ], [
    Q('What is Voltaire mocking in the judge who condemned the book?', ['He judged a book he had not read', 'He was afraid of insects', 'He was too tall to read']),
    Q('What do the two travellers have in common?', ['However many senses they have, they are never satisfied', 'They both invented a great deal', 'They were both banished from Saturn']),
  ]),
  CH_('micromegas-2', ('Des atomes qui parlent', 'Atoms that talk'), [
    [S('Ils eurent fait le tour du globe en trente-six heures ; la mer leur allait à peine aux chevilles. Le nain, qui jugeait un peu vite, décida qu’il n’y avait personne sur cette planète, puisqu’il n’y avait vu personne.', 'They had gone round the globe in thirty-six hours; the sea hardly came up to their ankles. The dwarf, who judged rather hastily, decided that there was no one on this planet, since he had seen no one there.'),
     S('Micromégas lui fit sentir poliment que c’était raisonner assez mal. Dans la chaleur de la dispute, il rompit son collier de diamants ; les pierres, taillées d’une certaine façon, se trouvèrent être d’excellents microscopes.', 'Micromegas politely made him feel that this was rather poor reasoning. In the heat of the argument, he broke his diamond necklace; the stones, cut in a certain way, turned out to be excellent microscopes.')],
    [S('Ils aperçurent d’abord une baleine, puis quelque chose d’aussi gros qu’elle qui flottait. C’était un navire, qui ramenait du cercle polaire une volée de philosophes. Micromégas le posa sur son ongle.', 'First they caught sight of a whale, then of something just as big, floating. It was a ship, bringing a flock of philosophers back from the polar circle. Micromegas set it down on his fingernail.'),
     S('Quelle ne fut pas sa surprise lorsqu’il vit ces atomes se parler ! Et quand ils lui eurent dit sa taille exacte, qu’ils avaient calculée à l’aide d’un triangle, il s’écria : « Ô atomes intelligents, vous devez sans doute goûter des joies bien pures sur votre globe ! »', 'How great was his surprise when he saw these atoms talking to one another! And when they had told him his exact height, which they had worked out with the help of a triangle, he cried: “O intelligent atoms, you must surely taste very pure joys on your globe!”')],
    [S('À ce discours, tous hochèrent la tête. « Savez-vous, répondit l’un d’eux, qu’à l’heure où je vous parle, cent mille fous de notre espèce, couverts de chapeaux, tuent cent mille autres animaux couverts d’un turban, pour quelques tas de boue qu’aucun d’eux n’a jamais vus ? »', 'At these words, they all shook their heads. “Do you know,” replied one of them, “that as I speak, a hundred thousand madmen of our species, wearing hats, are killing a hundred thousand other animals wearing turbans, over a few heaps of mud that none of them has ever seen?”'),
     S('Interrogés sur ce qu’ils savaient mesurer, ils répondirent tous d’une seule voix. Interrogés sur ce qu’était leur âme, ils parlèrent tous à la fois, et chacun fut d’un avis différent.', 'Asked about what they knew how to measure, they all answered with one voice. Asked what their soul was, they all spoke at once, and each was of a different opinion.')],
    [S('Un petit animalcule en bonnet carré coupa la parole aux autres : il savait tout le secret. Il toisa les deux géants et leur soutint que leurs personnes, leurs mondes, leurs soleils, tout était fait uniquement pour l’homme. Les voyageurs furent pris d’un rire si inextinguible que le vaisseau tomba dans une poche du nain.', 'A tiny animalcule in a square cap interrupted the others: he knew the whole secret. He looked the two giants up and down and maintained that their persons, their worlds, their suns, all were made solely for man. The travellers were seized by such uncontrollable laughter that the ship fell into one of the dwarf’s pockets.'),
     S('Avant de partir, Micromégas promit aux philosophes un beau livre, écrit tout exprès pour eux, où ils verraient le bout des choses. On le porta à Paris, à l’Académie des sciences. Quand le vieux secrétaire l’eut ouvert, il n’y vit rien que des pages blanches. « Ah ! dit-il, je m’en étais bien douté. »', 'Before leaving, Micromegas promised the philosophers a fine book, written expressly for them, in which they would see the bottom of things. It was taken to Paris, to the Academy of Sciences. When the old secretary had opened it, he saw nothing but blank pages. “Ah!” he said, “I had suspected as much.”')],
  ], [
    W('la cheville', 'la ʃə.vij', 'the ankle'), W('rompre', 'ʁɔ̃pʁ', 'to break'), W('tailler', 'ta.je', 'to cut (a stone)'), W('la baleine', 'la ba.lɛn', 'the whale'),
    W('hocher la tête', 'ɔ.ʃe la tɛt', 'to shake one’s head, to nod'), W('la boue', 'la bu', 'mud'), W('toiser', 'twa.ze', 'to look up and down'), W('inextinguible', 'i.nɛk.stɛ̃.ɡibl', 'uncontrollable (laughter)'),
  ], [
    Q('Why does the dwarf’s reasoning not hold up?', ['Not seeing something does not prove that it does not exist', 'He had not gone all the way round the globe', 'He had lost his microscope']),
    Q('What do the blank pages suggest?', ['No one can claim to know the ultimate meaning of things', 'The giant had forgotten to write', 'The secretary could not read']),
  ]),
])

CHIENNE = STORY('la-chienne-de-la-reine', 'à', 'DALFC1', '#8A6A3A', ('Le Chien et le Cheval', 'The Dog and the Horse'),
  ('Zadig décrit deux animaux qu’il n’a jamais vus. Mal lui en prend. D’après Voltaire.', 'Zadig describes two animals he has never seen. He comes to regret it. After Voltaire.'), [
  CH_('la-chienne-de-la-reine-1', ('Le petit bois', 'The little wood'), [
    [S('Revenu de bien des illusions, Zadig s’était retiré dans une maison de campagne au bord de l’Euphrate. « Rien n’est plus heureux, disait-il, qu’un philosophe qui lit dans ce grand livre que l’on a mis sous nos yeux. »', 'Cured of a good many illusions, Zadig had retired to a country house on the banks of the Euphrates. “No one is happier,” he used to say, “than a philosopher who reads in the great book that has been placed before our eyes.”'),
     S('Il étudia surtout les propriétés des animaux et des plantes, et il acquit bientôt une sagacité qui lui découvrait mille différences là où les autres hommes ne voient rien que d’uniforme.', 'He studied above all the properties of animals and plants, and he soon acquired a shrewdness that revealed to him a thousand differences where other men see nothing but sameness.')],
    [S('Un jour qu’il se promenait auprès d’un petit bois, il vit accourir un officier de la reine, qui paraissait dans la plus grande inquiétude. « Jeune homme, n’auriez-vous point vu le chien de la reine ? »', 'One day, as he was walking near a little wood, he saw one of the queen’s officers running up, apparently in the greatest anxiety. “Young man, you wouldn’t have seen the queen’s dog, would you?”'),
     S('Zadig répondit modestement : « C’est une chienne, et non pas un chien. — Vous avez raison, reprit l’officier. — C’est une épagneule très petite, ajouta Zadig. Elle a eu depuis peu des petits ; elle boite du pied gauche de devant, et elle a les oreilles très longues. — Vous l’avez donc vue ! — Non, répondit Zadig, je ne l’ai jamais vue. »', 'Zadig modestly replied: “It is a bitch, not a dog.” “You are right,” said the officer. “It is a very small spaniel,” added Zadig. “She has recently had puppies; she is lame in the left forefoot, and she has very long ears.” “So you have seen her!” “No,” replied Zadig, “I have never seen her.”')],
    [S('Précisément dans le même temps, par une bizarrerie ordinaire de la fortune, le plus beau cheval du roi s’était échappé. Le grand veneur demanda à Zadig s’il ne l’avait point vu passer.', 'At precisely the same time, by one of fortune’s usual quirks, the king’s finest horse had escaped. The master of the hunt asked Zadig whether he had seen it go by.'),
     S('« C’est le cheval qui galope le mieux, dit Zadig ; il a cinq pieds de haut, le sabot fort petit, une queue de trois pieds et demi ; son mors est d’or, ses fers sont d’argent. — Quel chemin a-t-il pris ? Où est-il ? — Je ne l’ai point vu, répondit Zadig, et je n’en ai jamais entendu parler. »', '“It is the horse that gallops best,” said Zadig; “it is five feet high, with a very small hoof and a tail three and a half feet long; its bit is of gold, its shoes are of silver.” “Which way did it go? Where is it?” “I have not seen it,” replied Zadig, “and I have never heard of it.”')],
  ], [
    W('se retirer', 'sə ʁə.ti.ʁe', 'to withdraw, to retire'), W('la sagacité', 'la sa.ɡa.si.te', 'shrewdness, insight'), W('accourir', 'a.ku.ʁiʁ', 'to come running'), W('l’épagneul / l’épagneule', 'le.pa.ɲœl', 'the spaniel'),
    W('boiter', 'bwa.te', 'to limp'), W('la bizarrerie', 'la bi.zaʁ.ʁi', 'the quirk, the oddity'), W('le sabot', 'lə sa.bo', 'the hoof'), W('le mors', 'lə mɔʁ', 'the bit (of a horse)'),
  ], [
    Q('Why is the officer convinced that Zadig has seen the dog?', ['His description is far too precise', 'Zadig is holding a lead', 'The queen told him so']),
    Q('What is the « grand livre » Zadig reads?', ['Nature', 'A treatise on horses', 'The laws of Babylon']),
  ]),
  CH_('la-chienne-de-la-reine-2', ('Le prix d’un regard', 'The price of a glance'), [
    [S('Le grand veneur et l’officier ne doutèrent pas que Zadig n’eût volé les deux bêtes. On le condamna à finir ses jours en Sibérie. À peine le jugement fut-il rendu qu’on retrouva le cheval et la chienne.', 'The master of the hunt and the officer had no doubt that Zadig had stolen both animals. He was sentenced to end his days in Siberia. Hardly had judgement been passed when the horse and the dog were found.'),
     S('Les juges furent dans la douloureuse nécessité de réformer leur arrêt ; mais ils condamnèrent Zadig à payer quatre cents onces d’or, pour avoir dit qu’il n’avait point vu ce qu’il avait vu. Il fallut d’abord payer ; après quoi il lui fut permis de plaider.', 'The judges were in the painful necessity of revising their verdict; but they fined Zadig four hundred ounces of gold, for having said he had not seen what he had seen. First he had to pay; after which he was allowed to plead his case.')],
    [S('« J’ai vu sur le sable les traces d’un animal, expliqua-t-il, et j’ai jugé aisément que c’étaient celles d’un petit chien. Des sillons légers, entre les pattes, m’ont appris que c’était une femelle qui venait de mettre bas.', '“I saw an animal’s tracks in the sand,” he explained, “and I easily judged that they were those of a small dog. Light furrows between the paws told me that it was a female who had just given birth.'),
     S('D’autres traces, à côté des pattes de devant, m’ont appris qu’elle avait les oreilles très longues ; et comme le sable était toujours moins creusé par une patte que par les trois autres, j’ai compris que la chienne de notre auguste reine était un peu boiteuse, si je l’ose dire. »', 'Other marks, beside the front paws, told me that she had very long ears; and as the sand was always less deeply marked by one paw than by the other three, I understood that our august queen’s dog was a little lame, if I may say so.”')],
    [S('Tous les juges admirèrent un discernement si profond. Le roi ordonna qu’on lui rendît les quatre cents onces d’or. Les greffiers, les huissiers et les procureurs vinrent chez lui en grande cérémonie les lui rapporter ; ils en retinrent seulement trois cent quatre-vingt-dix-huit pour les frais de justice.', 'All the judges admired such deep discernment. The king ordered that the four hundred ounces of gold be returned to him. The clerks, the bailiffs and the prosecutors came to his house with great ceremony to bring them back; they kept back only three hundred and ninety-eight for legal costs.'),
     S('Zadig vit combien il était dangereux quelquefois d’être trop savant, et se promit bien, à la première occasion, de ne point dire ce qu’il avait vu.', 'Zadig saw how dangerous it sometimes was to be too learned, and firmly promised himself, at the first opportunity, not to say what he had seen.')],
    [S('Cette occasion se trouva bientôt. Un prisonnier d’État s’échappa ; il passa sous les fenêtres de sa maison. On interrogea Zadig, il ne répondit rien ; mais on lui prouva qu’il avait regardé par la fenêtre. Il fut condamné pour ce crime à cinq cents onces d’or, et il remercia ses juges de leur indulgence, selon la coutume de Babylone.', 'That opportunity soon arose. A state prisoner escaped; he passed beneath the windows of his house. Zadig was questioned and said nothing; but it was proved that he had looked out of the window. For this crime he was fined five hundred ounces of gold, and he thanked his judges for their leniency, according to the custom of Babylon.'),
     S('« Grand Dieu ! se dit-il à lui-même, qu’on est à plaindre quand on se promène dans un bois où ont passé la chienne de la reine et le cheval du roi ! Qu’il est dangereux de se mettre à la fenêtre ! Et qu’il est difficile d’être heureux dans cette vie ! »', '“Good God!” he said to himself, “how one is to be pitied when one walks in a wood through which the queen’s dog and the king’s horse have passed! How dangerous it is to stand at the window! And how hard it is to be happy in this life!”')],
  ], [
    W('rendre un jugement', 'ʁɑ̃dʁ œ̃ ʒyʒ.mɑ̃', 'to pass judgement'), W('plaider', 'plɛ.de', 'to plead (a case)'), W('le sillon', 'lə si.jɔ̃', 'the furrow'), W('mettre bas', 'mɛtʁ bɑ', 'to give birth (animals)'),
    W('le discernement', 'lə di.sɛʁ.nə.mɑ̃', 'discernment'), W('le greffier / la greffière', 'lə ɡʁɛ.fje / la ɡʁɛ.fjɛʁ', 'the clerk of the court'), W('les frais', 'le fʁɛ', 'costs, fees'), W('l’indulgence', 'lɛ̃.dyl.ʒɑ̃s', 'leniency'),
  ], [
    Q('What is the target of the irony in this chapter?', ['A justice system that punishes whatever one does', 'Zadig’s lack of intelligence', 'The queen’s love of animals']),
    Q('How much gold does Zadig really get back?', ['Two ounces', 'Four hundred ounces', 'Three hundred and ninety-eight ounces']),
  ]),
])

CHERI = STORY('le-prince-cheri', 'ç', 'DALFC1', '#A8433A', ('Le Prince Chéri', 'Prince Chéri'),
  ('Une bague qui pique à chaque faute, et un roi qui préfère la jeter. D’après Madame Leprince de Beaumont.', 'A ring that pricks at every wrong deed, and a king who would rather throw it away. After Madame Leprince de Beaumont.'), [
  CH_('le-prince-cheri-1', ('La bague', 'The ring'), [
    [S('Un roi si honnête homme que ses sujets l’appelaient le Roi bon chassait un jour, quand un petit lapin blanc se jeta dans ses bras. « Puisqu’il s’est mis sous ma protection, dit-il, je ne veux pas qu’on lui fasse de mal. »', 'A king so upright that his subjects called him the Good King was out hunting one day when a little white rabbit leapt into his arms. “Since he has placed himself under my protection,” he said, “I will not have him harmed.”'),
     S('C’était la fée Candide. Elle offrit au roi, pour son fils, ce qu’il voudrait : la beauté, la richesse, la puissance. Il ne demanda qu’une chose, qu’elle fût son amie, et qu’elle l’avertît de ses fautes. « Je le ferai, dit-elle, pourvu qu’il m’écoute. »', 'It was the fairy Candide. She offered the king whatever he wished for his son: beauty, wealth, power. He asked for only one thing, that she should be his friend and warn him of his faults. “I will do so,” she said, “provided that he listens to me.”')],
    [S('À la mort du Roi bon, elle remit à Chéri une petite bague d’or. « Gardez-la soigneusement, elle est plus précieuse que des diamants. Toutes les fois que vous ferez une mauvaise action, elle vous piquera le doigt. Si, malgré sa piqûre, vous persévérez, vous perdrez mon amitié, et je deviendrai votre ennemie. »', 'When the Good King died, she gave Chéri a small gold ring. “Take great care of it; it is more precious than diamonds. Every time you do a bad deed, it will prick your finger. If you persist in spite of the prick, you will lose my friendship, and I will become your enemy.”'),
     S('Pendant quelque temps, il fut si sage que la bague ne le piqua point. Puis, un jour que la chasse avait été mauvaise, sa chienne Bibi vint le caresser ; il lui donna un coup de pied. La bague piqua comme une épingle.', 'For some time he was so good that the ring did not prick him. Then, one day when the hunting had been poor, his dog Bibi came to nuzzle him; he gave her a kick. The ring pricked like a pin.')],
    [S('« À quoi me sert-il d’être maître d’un grand empire, bougonna-t-il, si je ne puis battre mon chien ? — Un empire ne vous a pas été donné pour faire le mal, répondit une voix, mais pour faire le bien. »', '“What is the use of being master of a great empire,” he grumbled, “if I may not beat my dog?” “An empire was not given to you to do harm,” replied a voice, “but to do good.”'),
     S('Il se corrigeait, puis retombait. Le doigt en sang, las d’être rappelé à l’ordre, il finit par ôter la bague pour se livrer à toutes ses fantaisies, et se crut le plus heureux des hommes.', 'He would mend his ways, then slip again. His finger bleeding, weary of being called to order, he ended up taking off the ring in order to give in to all his whims, and thought himself the happiest of men.')],
  ], [
    W('honnête', 'ɔ.nɛt', 'honest, upright'), W('avertir', 'a.vɛʁ.tiʁ', 'to warn'), W('soigneusement', 'swa.ɲøz.mɑ̃', 'carefully'), W('la piqûre', 'la pi.kyʁ', 'the prick, the sting'),
    W('persévérer', 'pɛʁ.se.ve.ʁe', 'to persist'), W('bougonner', 'bu.ɡɔ.ne', 'to grumble'), W('ôter', 'o.te', 'to take off'), W('la fantaisie', 'la fɑ̃.te.zi', 'the whim'),
  ], [
    Q('What does the ring stand for?', ['Conscience', 'Royal wealth', 'The love of a fairy']),
    Q('Why does Chéri think himself happy at the end of the chapter?', ['Nothing holds him back any more', 'He has become a better man', 'He has found his dog again']),
  ]),
  CH_('le-prince-cheri-2', ('Le lion, le chien, le pigeon', 'The lion, the dog, the pigeon'), [
    [S('Chéri voulut épouser Zélie, une bergère aussi vertueuse que belle. « Sire, lui dit-elle, vous me donneriez de beaux habits et des carrosses ; mais les mauvaises actions que je vous verrais faire chaque jour me forceraient à vous mépriser. »', 'Chéri wished to marry Zélie, a shepherdess as virtuous as she was beautiful. “Sire,” she told him, “you would give me fine clothes and carriages; but the bad deeds I would see you do every day would force me to despise you.”'),
     S('Il la fit enfermer. Suliman, son vieux maître, osa lui dire ses vérités ; il ordonna qu’on le jetât en prison à son tour. Poussé par de mauvais amis, il courut chez Zélie, bien décidé à ne plus souffrir de refus : la chambre était vide.', 'He had her locked up. Suliman, his old tutor, dared to tell him some home truths; he ordered that he be thrown into prison in his turn. Urged on by bad friends, he ran to Zélie, quite determined to put up with no more refusals: the room was empty.')],
    [S('Candide parut dans un éclair. « Je vous condamne à devenir semblable aux bêtes dont vous avez pris les inclinations. » À peine eut-elle prononcé ces paroles qu’il se vit avec horreur la tête d’un lion, les cornes d’un taureau, les pieds d’un loup et la queue d’une vipère.', 'Candide appeared in a flash of lightning. “I condemn you to become like the beasts whose inclinations you have adopted.” Hardly had she spoken these words when he saw with horror that he had the head of a lion, the horns of a bull, the feet of a wolf and the tail of a viper.'),
     S('Des chasseurs le prirent au piège et le menèrent, enchaîné, dans sa propre capitale. Tout y était en fête : le méchant roi avait disparu, disait-on, et le peuple avait couronné Suliman.', 'Hunters caught him in a trap and led him, in chains, to his own capital. Everything there was rejoicing: the wicked king had vanished, people said, and the people had crowned Suliman.')],
    [S('Un jour, un tigre échappé se jeta sur le gardien qui battait Chéri à toute heure. Il eut d’abord un mouvement de joie ; puis il souhaita d’être libre pour sauver ce malheureux. Sa cage s’ouvrit : il étrangla le tigre, et se trouva changé en petit chien.', 'One day, an escaped tiger leapt on the keeper who beat Chéri at all hours. At first he felt a surge of joy; then he wished he were free so that he could save the wretched man. His cage opened: he strangled the tiger, and found himself changed into a little dog.'),
     S('Il n’avait qu’un morceau de pain par jour. Voyant une jeune fille affamée arracher de l’herbe pour la manger, il le lui porta. Il devint alors un pigeon blanc et, libre enfin, s’envola à la recherche de Zélie.', 'He had only one piece of bread a day. Seeing a starving girl pulling up grass to eat, he took it to her. Then he became a white pigeon and, free at last, flew off in search of Zélie.')],
    [S('Il la trouva dans une caverne, à la table d’un vieil ermite, et se posa sur son épaule. « Je t’accepte, dit-elle en le caressant, et je te promets de t’aimer toujours. — Qu’avez-vous fait, Zélie ? » s’écria l’ermite, et Chéri reprit sa forme naturelle.', 'He found her in a cave, at the table of an old hermit, and settled on her shoulder. “I accept you,” she said, stroking him, “and I promise to love you always.” “What have you done, Zélie?” cried the hermit, and Chéri took back his natural shape.'),
     S('L’ermite n’était autre que Candide. Suliman rendit la couronne avec soulagement. Chéri remit la bague à son doigt, et régna si bien qu’elle ne le piqua plus jamais jusqu’au sang.', 'The hermit was none other than Candide. Suliman gave back the crown with relief. Chéri put the ring back on his finger, and reigned so well that it never again pricked him until it drew blood.')],
  ], [
    W('le berger / la bergère', 'lə bɛʁ.ʒe / la bɛʁ.ʒɛʁ', 'the shepherd / the shepherdess'), W('mépriser', 'me.pʁi.ze', 'to despise'), W('dire ses vérités à', 'diʁ se ve.ʁi.te a', 'to tell someone some home truths'), W('la vipère', 'la vi.pɛʁ', 'the viper'),
    W('couronner', 'ku.ʁɔ.ne', 'to crown'), W('étrangler', 'e.tʁɑ̃.ɡle', 'to strangle'), W('affamé', 'a.fa.me', 'starving'), W('n’être autre que', 'nɛtʁ otʁ kə', 'to be none other than'),
  ], [
    Q('What brings about each of his gentler shapes?', ['A generous act', 'A magic word', 'The passing of time']),
    Q('Why had Zélie refused to marry him?', ['She could not respect him', 'She loved Suliman', 'She found him too poor']),
  ]),
])

JEANNOT = STORY('jeannot-et-colin', 'œ', 'DALFC1', '#4E7A4A', ('Jeannot et Colin', 'Jeannot and Colin'),
  ('Deux amis d’enfance, une fortune soudaine et une éducation où l’on n’apprend rien. D’après Voltaire.', 'Two childhood friends, a sudden fortune and an education in which nothing is taught. After Voltaire.'), [
  CH_('jeannot-et-colin-1', ('Monsieur le marquis', 'His lordship the marquis'), [
    [S('Plusieurs personnes dignes de foi ont vu Jeannot et Colin à l’école dans la ville d’Issoire, en Auvergne. Jeannot était fils d’un marchand de mulets ; Colin devait le jour à un brave laboureur. Ils s’aimaient beaucoup, et avaient ensemble de ces petites familiarités dont on se ressouvient toujours avec agrément.', 'Several trustworthy people saw Jeannot and Colin at school in the town of Issoire, in Auvergne. Jeannot was the son of a mule dealer; Colin owed his life to a good ploughman. They were very fond of each other, and shared those little familiarities that one always remembers with pleasure.'),
     S('Le temps de leurs études était sur le point de finir, quand un tailleur apporta à Jeannot un habit de velours, avec une lettre adressée à Monsieur de La Jeannotière. Son père avait fait fortune dans les affaires, comme on la fait quand on a de la chance et peu de scrupules.', 'Their schooldays were about to end when a tailor brought Jeannot a velvet suit, with a letter addressed to Monsieur de La Jeannotière. His father had made a fortune in business, the way one does when one has luck and few scruples.')],
    [S('Colin admira l’habit, et ne fut point jaloux ; mais Jeannot prit un air de supériorité qui l’affligea. Une chaise de poste vint chercher monsieur le marquis. En y montant, il tendit la main à Colin avec un sourire noble et protecteur. Colin sentit son néant, et pleura.', 'Colin admired the suit and was not jealous; but Jeannot took on an air of superiority that saddened him. A post-chaise came to fetch his lordship the marquis. As he got in, he held out his hand to Colin with a noble, patronising smile. Colin felt his own nothingness, and wept.'),
     S('Quelque temps après, il lui écrivit une lettre de compliments. Le petit marquis ne lui fit point de réponse. Colin en fut malade de douleur.', 'Some time later, he wrote him a letter of congratulations. The little marquis sent him no reply. Colin was sick with grief over it.')],
    [S('Il s’agissait à présent de donner au jeune homme une brillante éducation. Un bel esprit fut consulté. Le latin ? À quoi bon : jouait-on la comédie en latin ? La géographie ? Quand il irait dans ses terres, les postillons sauraient bien le chemin.', 'It was now a matter of giving the young man a brilliant education. A fashionable wit was consulted. Latin? What was the point: were plays performed in Latin? Geography? When he went to his estates, the coachmen would certainly know the way.'),
     S('L’histoire ? Des fables convenues. La géométrie ? S’il avait besoin d’un géomètre, il le paierait. Ainsi, science après science, on établit qu’un jeune homme bien né n’avait que faire de savoir quoi que ce fût.', 'History? Agreed-upon fables. Geometry? If he needed a surveyor, he would pay one. And so, science after science, it was established that a well-born young man had no need whatever to know anything at all.')],
    [S('« Mais enfin, demanda le père, que faut-il donc que mon fils sache ? — L’art de plaire », répondit l’ami de la maison. Il fut décidé que monsieur le marquis apprendrait à danser.', '“But then,” asked the father, “what must my son know?” “The art of pleasing,” replied the family friend. It was decided that his lordship the marquis would learn to dance.')],
  ], [
    W('digne de foi', 'diɲ də fwa', 'trustworthy'), W('le laboureur', 'lə la.bu.ʁœʁ', 'the ploughman'), W('le tailleur', 'lə ta.jœʁ', 'the tailor'), W('le velours', 'lə və.luʁ', 'velvet'),
    W('le néant', 'lə ne.ɑ̃', 'nothingness'), W('le bel esprit', 'lə bɛl ɛs.pʁi', 'the fashionable wit'), W('n’avoir que faire de', 'na.vwaʁ kə fɛʁ də', 'to have no use for'), W('la terre', 'la tɛʁ', 'the land, the estate'),
  ], [
    Q('How does Jeannot react to his new fortune?', ['He looks down on his friend', 'He shares it with Colin', 'He refuses the velvet suit']),
    Q('What is Voltaire criticising in the discussion about education?', ['Rich people’s contempt for knowledge', 'The difficulty of Latin', 'The price of geometry lessons']),
  ]),
  CH_('jeannot-et-colin-2', ('Une vieille chaise de poste', 'An old post-chaise'), [
    [S('Une jeune veuve de qualité, qui n’avait qu’une fortune médiocre, voulut bien se résoudre à mettre en sûreté les grands biens de monsieur de La Jeannotière, en épousant son fils. On préparait déjà les noces.', 'A young widow of rank, who had only a modest fortune, was good enough to resolve to place Monsieur de La Jeannotière’s great wealth in safety, by marrying his son. The wedding was already being prepared.'),
     S('Un matin qu’il était à ses genoux, un valet de chambre arriva tout effaré. « Voici bien d’autres nouvelles ! Des huissiers déménagent la maison ; tout est saisi, on parle de prison. »', 'One morning, when he was on his knees before her, a valet arrived in a great fright. “Here is news of quite another sort! Bailiffs are clearing out the house; everything has been seized, there is talk of prison.”')],
    [S('Il courut chez lui : son père était déjà arrêté, sa mère, seule, noyée dans les larmes. Il revint auprès de la marquise. Elle lui proposa, avec bonté, une place de femme de chambre pour sa mère.', 'He ran home: his father had already been arrested, his mother was alone, drowned in tears. He went back to the marquise. She kindly offered him a position as a chambermaid for his mother.'),
     S('Il vit tous ses amis ; aucun ne le reconnut tout à fait. On lui conseilla l’armée. Il apprit mieux à connaître le monde en une demi-journée que dans tout le reste de sa vie.', 'He saw all his friends; not one of them quite recognised him. He was advised to join the army. He learned more about the world in half a day than in all the rest of his life.')],
    [S('Comme il était plongé dans l’accablement, il vit avancer une chaise roulante à l’antique, suivie de quatre charrettes bien chargées. Il y avait dedans un jeune homme grossièrement vêtu, au visage rond et frais, qui respirait la douceur et la gaieté.', 'As he was sunk in despondency, he saw an old-fashioned carriage approaching, followed by four well-laden carts. Inside was a roughly dressed young man with a round, fresh face, who radiated gentleness and good cheer.'),
     S('« Eh, mon Dieu ! s’écria le voyageur, je crois que c’est là Jeannot. » À ce nom, le marquis leva les yeux. Le petit homme rebondi ne fit qu’un saut, et courut embrasser son ancien camarade.', '“Good heavens!” cried the traveller, “I do believe that’s Jeannot.” At that name, the marquis looked up. The plump little man leapt down in one bound and ran to embrace his old schoolmate.')],
    [S('Jeannot, confus, lui raconta une partie de son histoire. « Viens dans mon hôtellerie me conter le reste, lui dit Colin, embrasse ma petite femme, et allons dîner ensemble. Tu m’as abandonné ; mais tu as beau être un grand seigneur, je t’aimerai toujours. »', 'Jeannot, embarrassed, told him part of his story. “Come to my inn and tell me the rest,” said Colin, “embrace my little wife, and let us dine together. You abandoned me; but however great a lord you may be, I shall always love you.”'),
     S('Colin fabriquait du cuivre et du fer-blanc, et ses affaires prospéraient. Il délivra le père, consola la mère, et apprit le métier à son ami. Jeannot retourna dans sa patrie, et vit que le bonheur n’est pas dans la vanité.', 'Colin manufactured copper and tinplate goods, and his business was thriving. He got the father released, comforted the mother, and taught his friend the trade. Jeannot went back to his native region, and saw that happiness does not lie in vanity.')],
  ], [
    W('se résoudre à', 'sə ʁe.zudʁ a', 'to bring oneself to'), W('effaré', 'e.fa.ʁe', 'alarmed, bewildered'), W('saisir', 'sɛ.ziʁ', 'to seize'), W('l’accablement', 'la.kɑ.blə.mɑ̃', 'despondency'),
    W('la charrette', 'la ʃa.ʁɛt', 'the cart'), W('rebondi', 'ʁə.bɔ̃.di', 'plump, chubby'), W('le cuivre', 'lə kɥivʁ', 'copper'), W('la vanité', 'la va.ni.te', 'vanity'),
  ], [
    Q('What does the marquise’s « kind » offer reveal?', ['Her interest was only in the money', 'Her affection for Jeannot’s mother', 'Her wish to learn a trade']),
    Q('How does Colin treat his old friend?', ['He helps him without holding a grudge', 'He pretends not to recognise him', 'He demands an apology first']),
  ]),
])

# ═════════════════════════ DALF C2 : contes fantastiques du XIXe siècle (Mérimée, Sand, Daudet) ═════════════════════════
VENUS = STORY('la-venus-d-ille', 'ê', 'DALFC2', '#3E6A5A', ('La Vénus d’Ille', 'The Venus of Ille'),
  ('Un jeune marié passe son anneau au doigt d’une statue. Il ne pourra plus le reprendre. D’après Prosper Mérimée.', 'A young bridegroom slips his ring onto a statue’s finger. He will not be able to take it back. After Prosper Mérimée.'), [
  CH_('la-venus-d-ille-1', ('L’anneau', 'The ring'), [
    [S('J’étais venu dans le Roussillon pour visiter des ruines ; je n’y trouvai qu’un sujet d’inquiétude. Mon hôte, M. de Peyrehorade, antiquaire de province, venait de déterrer sous un olivier une Vénus de bronze, et ne vivait plus que pour elle.', 'I had come to Roussillon to visit ruins; all I found there was a cause for concern. My host, M. de Peyrehorade, a provincial antiquarian, had just dug up a bronze Venus from under an olive tree, and now lived only for her.'),
     S('Les gens du pays la voyaient d’un autre œil. En basculant, le jour de la découverte, l’idole avait cassé la jambe d’un ouvrier. « Elle a l’air méchante, me dit mon guide, et elle l’est aussi. »', 'The local people saw her differently. As she toppled over on the day she was found, the idol had broken a workman’s leg. “She looks wicked,” my guide told me, “and wicked she is.”')],
    [S('Je dois convenir que jamais visage ne me troubla davantage. La beauté y était parfaite, et la bonté, absente. Une ironie dédaigneuse relevait la bouche ; les yeux d’argent, incrustés dans le bronze verdi, semblaient jouir de l’embarras où ils me mettaient.', 'I must admit that no face ever unsettled me more. Its beauty was perfect, and kindness was absent from it. A scornful irony lifted the mouth; the silver eyes, inlaid in the greenish bronze, seemed to relish the embarrassment they caused me.'),
     S('Sur le socle, deux mots latins : Cave amantem. « Prends garde à celui qui t’aime », traduisit mon hôte, ravi. Je proposai, à part moi, une autre version : prends garde à toi, si elle t’aime.', 'On the base were two Latin words: Cave amantem. “Beware of the one who loves you,” translated my host, delighted. To myself, I suggested another version: beware, if she loves you.')],
    [S('On mariait le fils de la maison, Alphonse, ce vendredi-là, jour de Vénus. C’était un grand garçon solide, plus épris de la dot que de la demoiselle. Le matin des noces, comme une partie de paume tournait mal pour son équipe, il jeta son habit et descendit sur le terrain.', 'The son of the house, Alphonse, was to be married that Friday, the day of Venus. He was a big sturdy fellow, more in love with the dowry than with the young lady. On the morning of the wedding, as a ball game was going badly for his team, he threw off his coat and stepped onto the court.'),
     S('L’anneau de diamants qu’il destinait à sa fiancée le gênait pour jouer. Il l’ôta et, trouvant la statue à portée de main, le lui passa au doigt. Il gagna la partie, humilia son adversaire, un muletier aragonais, et partit en calèche se marier. L’anneau était resté là-bas.', 'The diamond ring he intended for his bride was hampering his game. He took it off and, finding the statue within reach, slipped it onto her finger. He won the match, humiliated his opponent, a mule driver from Aragon, and drove off to be married. The ring had stayed behind.')],
  ], [
    W('l’antiquaire', 'lɑ̃.ti.kɛʁ', 'the antiquarian'), W('déterrer', 'de.te.ʁe', 'to dig up'), W('basculer', 'bas.ky.le', 'to topple over'), W('dédaigneux', 'de.dɛ.ɲø', 'scornful'),
    W('incrusté', 'ɛ̃.kʁys.te', 'inlaid'), W('à part moi', 'a paʁ mwa', 'to myself, inwardly'), W('la dot', 'la dɔt', 'the dowry'), W('épris de', 'e.pʁi də', 'in love with'),
  ], [
    Q('How does the narrator’s translation change the meaning of the inscription?', ['The danger comes from the statue’s own love', 'The danger comes from the workmen', 'The statue protects those who love her']),
    Q('What does the narrator suggest about Alphonse?', ['He is marrying for money rather than love', 'He is afraid of the statue from the start', 'He is a passionate archaeologist']),
  ]),
  CH_('la-venus-d-ille-2', ('Des pas dans l’escalier', 'Footsteps on the stairs'), [
    [S('Au souper, Alphonse me prit à part. Il était pâle, et je le crus ivre. « L’anneau… Je ne peux pas le retirer du doigt de cette diablesse de statue. — Vous n’aurez pas tiré assez fort. — Si fait. Mais elle… elle a serré le doigt. »', 'At supper, Alphonse took me aside. He was pale, and I thought he was drunk. “The ring… I can’t get it off that devil of a statue’s finger.” “You can’t have pulled hard enough.” “Oh, but I did. Only she… she has bent her finger.”'),
     S('J’eus un frisson, puis je me souvins du vin de Collioure. Il voulait que j’allasse voir. Il pleuvait à verse ; je préférai le croire ivre, ce qui me dispensait d’être mouillé. On a parfois, pour son repos, des certitudes de ce genre.', 'I shivered, then I remembered the wine of Collioure. He wanted me to go and see. It was pouring with rain; I preferred to believe he was drunk, which spared me a soaking. For the sake of our peace of mind, we sometimes hold certainties of that sort.')],
    [S('Dans la nuit, des pas lourds montèrent l’escalier. Les marches de bois gémissaient. J’accusai quelque convive attardé, et me rendormis. Aux premières lueurs du jour, les mêmes pas redescendirent. Alors, le coq chanta, et l’on cria.', 'In the night, heavy footsteps came up the stairs. The wooden steps groaned. I blamed some lingering guest and went back to sleep. At the first light of day, the same footsteps went back down. Then the cock crowed, and someone screamed.'),
     S('Alphonse gisait en travers du lit brisé. Il portait sur la poitrine une marque livide qui se prolongeait dans le dos : on eût dit qu’il avait été étreint par un cercle de fer. Mon pied heurta quelque chose de dur, sur le tapis. C’était l’anneau de diamants.', 'Alphonse lay across the broken bed. On his chest was a livid mark that ran round to his back: it was as if he had been clasped in a hoop of iron. My foot struck something hard on the carpet. It was the diamond ring.')],
    [S('Sa femme, disait-on, avait perdu la raison. Elle jurait avoir vu entrer la statue, l’avoir vue prendre son mari dans ses bras et ne le lâcher qu’à l’aube. Le procureur haussa les épaules et fit interroger le muletier, qui avait passé la nuit au chevet d’une mule malade. On le relâcha.', 'His wife, people said, had lost her mind. She swore that she had seen the statue come in, take her husband in its arms and let go of him only at dawn. The public prosecutor shrugged and had the mule driver questioned; he had spent the night at the bedside of a sick mule. He was released.'),
     S('Mon hôte suivit son fils de près dans la tombe. Sa veuve fit fondre la Vénus, et l’on en tira une cloche pour l’église d’Ille. Mais il semble qu’un mauvais sort poursuive ceux qui possèdent ce bronze : depuis que la cloche sonne, les vignes ont gelé deux fois.', 'My host soon followed his son to the grave. His widow had the Venus melted down, and a bell was made from her for the church at Ille. But it seems that an evil fate pursues those who own that bronze: since the bell began to ring, the vines have frozen twice.')],
  ], [
    W('pleuvoir à verse', 'plø.vwaʁ a vɛʁs', 'to pour with rain'), W('dispenser de', 'dis.pɑ̃.se də', 'to exempt from'), W('gémir', 'ʒe.miʁ', 'to groan'), W('gésir (il gisait)', 'ʒe.ziʁ', 'to be lying (dead or ill)'),
    W('livide', 'li.vid', 'livid, deathly pale'), W('étreindre', 'e.tʁɛ̃dʁ', 'to clasp, to embrace'), W('au chevet de', 'o ʃə.vɛ də', 'at the bedside of'), W('le mauvais sort', 'lə mo.vɛ sɔʁ', 'the evil spell, bad luck'),
  ], [
    Q('Why does the narrator prefer to believe that Alphonse is drunk?', ['It spares him from going out to check', 'He has seen him drink all day', 'He wants to protect the bride']),
    Q('How does the tale keep its fantastic character?', ['No explanation, natural or supernatural, is ever proved', 'The murderer confesses at the end', 'The narrator wakes up from a dream']),
  ]),
])

FEE_YEUX = STORY('la-fee-aux-gros-yeux', 'ô', 'DALFC2', '#6A4A7E', ('La Fée aux gros yeux', 'The Big-Eyed Fairy'),
  ('Une gouvernante trop myope pour voir une porte reçoit chaque nuit des invités que nul ne voit. D’après George Sand.', 'A governess too short-sighted to see a door receives guests every night whom no one else can see. After George Sand.'), [
  CH_('la-fee-aux-gros-yeux-1', ('Miss Barbara', 'Miss Barbara'), [
    [S('Elsie avait pour gouvernante une Irlandaise nommée Miss Barbara, la meilleure personne qui fût au monde, et la plus singulière. Ses yeux ronds, énormes, lui mangeaient le visage ; aussi l’enfant l’avait-elle surnommée la Fée aux gros yeux.', 'Elsie had for a governess an Irishwoman called Miss Barbara, the best person in the world, and the oddest. Her huge round eyes took up her whole face; and so the child had nicknamed her the Big-Eyed Fairy.'),
     S('Ces yeux-là, du reste, ne lui servaient à rien, ou peu s’en faut. Elle se cognait aux portes, saluait les fauteuils et tendait la main aux statues. On lui offrit des lunettes ; elle les refusa avec une politesse un peu vexée.', 'Those eyes, moreover, were of no use to her, or very nearly. She bumped into doors, bowed to armchairs and held out her hand to statues. She was offered spectacles; she refused them with rather hurt politeness.')],
    [S('C’est qu’elle y voyait mieux que personne, à condition que la chose fût minuscule. À la loupe, nul n’aurait distingué ce qu’elle décrivait à l’œil nu : les velours d’une aile, les nervures d’une poussière, tout un monde dans l’épaisseur d’un pétale.', 'The fact was that she saw better than anyone, provided the thing was minute. Even with a magnifying glass, no one could have made out what she described with the naked eye: the velvet of a wing, the veins of a speck of dust, a whole world in the thickness of a petal.'),
     S('Elle n’avait qu’une aversion, mais tenace : les chauves-souris. Et comme le précepteur du frère d’Elsie portait le nom de M. Bat, qui veut dire chauve-souris en anglais, elle ne pouvait dîner en face de lui sans reculer sa chaise.', 'She had only one dislike, but a stubborn one: bats. And since the tutor of Elsie’s brother was called Mr Bat, she could not dine opposite him without moving her chair back.')],
    [S('Un soir, Elsie remarqua que sa gouvernante, sitôt la maisonnée endormie, gagnait le pavillon du jardin. Les volets étaient clos, mais une vive clarté filtrait entre les lames. Le lendemain, Barbara bâillait, l’air ravi de quelqu’un qui a dansé.', 'One evening, Elsie noticed that as soon as the household was asleep, her governess made her way to the pavilion in the garden. The shutters were closed, but a bright light filtered between the slats. The next day, Barbara was yawning, with the delighted look of someone who has been dancing.'),
     S('Que pouvait-elle bien faire là-bas ? Recevait-elle un amoureux, des conspirateurs, des fantômes ? L’enfant n’y tint plus. La nuit suivante, pieds nus dans l’herbe, elle alla coller son œil à la fente du volet.', 'Whatever could she be doing there? Was she receiving a sweetheart, conspirators, ghosts? The child could stand it no longer. The following night, barefoot in the grass, she went and put her eye to the crack in the shutter.')],
  ], [
    W('la gouvernante', 'la ɡu.vɛʁ.nɑ̃t', 'the governess'), W('surnommer', 'syʁ.nɔ.me', 'to nickname'), W('peu s’en faut', 'pø sɑ̃ fo', 'very nearly'), W('la loupe', 'la lup', 'the magnifying glass'),
    W('à l’œil nu', 'a lœj ny', 'with the naked eye'), W('la nervure', 'la nɛʁ.vyʁ', 'the vein (of a leaf or wing)'), W('tenace', 'tə.nas', 'stubborn, persistent'), W('n’y plus tenir', 'ni ply tə.niʁ', 'to be unable to stand it any longer'),
  ], [
    Q('What is paradoxical about Miss Barbara’s eyesight?', ['She misses large things but sees the tiniest ones', 'She sees well only in the dark', 'She pretends to be short-sighted']),
    Q('« Recevait-elle un amoureux, des conspirateurs, des fantômes ? » Whose thoughts are these?', ['Elsie’s, in free indirect speech', 'The author’s own', 'Mr Bat’s']),
  ]),
  CH_('la-fee-aux-gros-yeux-2', ('Le bal invisible', 'The invisible ball'), [
    [S('Le pavillon flamboyait de lampes. Au milieu, seule, Miss Barbara faisait la révérence. « Que vous voilà belle, ma chère ! disait-elle au vide. Ce manteau de satin gris, ces perles au bord des manches ! Et vous, Monsieur, toujours en noir et or ? »', 'The pavilion was ablaze with lamps. In the middle, all alone, Miss Barbara was curtsying. “How beautiful you look, my dear!” she was saying to the empty air. “That grey satin cloak, those pearls along the sleeves! And you, sir, still in black and gold?”'),
     S('Elsie eut peur, puis pitié : la pauvre demoiselle était folle. Elle entra. Loin de se troubler, la gouvernante mit un doigt sur ses lèvres. « Vous arrivez pour le bal. Mais vous ne voyez rien, n’est-ce pas ? Prenez ceci. » Et elle lui tendit une loupe.', 'Elsie was afraid, then sorry: the poor lady was mad. She went in. Far from being embarrassed, the governess put a finger to her lips. “You are just in time for the ball. But you can’t see a thing, can you? Take this.” And she handed her a magnifying glass.')],
    [S('Ce que l’enfant avait pris pour de la poussière autour des lampes était une foule. Des papillons de nuit, si petits qu’un grain de sable les eût écrasés, tournoyaient par centaines, vêtus d’argent, de pourpre et de vert changeant. Jamais cour d’Europe n’avait étalé pareil luxe.', 'What the child had taken for dust around the lamps was a crowd. Moths so small that a grain of sand would have crushed them were whirling by the hundred, dressed in silver, crimson and shimmering green. No court in Europe had ever displayed such luxury.'),
     S('« On dit qu’ils ne servent à rien, murmura la Fée. On en dit autant de moi. Ils ne vivent qu’une nuit ou deux, et s’habillent pour cela mieux que des reines. Il faut bien que quelqu’un les regarde. »', '“People say they are useless,” murmured the Fairy. “They say as much of me. They live only a night or two, and for that they dress better than queens. Someone really has to look at them.”')],
    [S('À cet instant, une ombre passa la fenêtre, molle et rapide. Une chauve-souris ! Barbara poussa un cri, et ce cri n’avait rien de ridicule : d’un seul crochet, la bête venait d’engloutir trente danseurs. La gouvernante souffla les lampes l’une après l’autre, afin que les survivants pussent fuir.', 'At that moment, a shadow came through the window, soft and swift. A bat! Barbara let out a cry, and there was nothing ridiculous about that cry: in a single swerve, the creature had just swallowed thirty dancers. The governess blew out the lamps one after the other, so that the survivors might escape.'),
     S('Elsie ne se moqua plus jamais. Elle continua de guider sa gouvernante entre les chaises, et celle-ci, en échange, lui apprit à s’agenouiller dans l’herbe. L’une voyait les portes ; l’autre, ce qu’il y a derrière.', 'Elsie never made fun of her again. She went on guiding her governess between the chairs, and in return the governess taught her to kneel in the grass. One of them could see doors; the other, what lies behind them.')],
  ], [
    W('flamboyer', 'flɑ̃.bwa.je', 'to blaze'), W('la révérence', 'la ʁe.ve.ʁɑ̃s', 'the curtsy, the bow'), W('se troubler', 'sə tʁu.ble', 'to become flustered'), W('tournoyer', 'tuʁ.nwa.je', 'to whirl, to swirl'),
    W('étaler', 'e.ta.le', 'to display, to show off'), W('pareil', 'pa.ʁɛj', 'such, similar'), W('le crochet', 'lə kʁɔ.ʃɛ', 'the swerve, the hook'), W('engloutir', 'ɑ̃.ɡlu.tiʁ', 'to swallow up'),
  ], [
    Q('What makes Barbara feel close to the moths?', ['Like her, they are thought to be useless', 'Like her, they are afraid of light', 'Like her, they come from Ireland']),
    Q('How does Elsie’s view of the « madness » change?', ['She realises that Barbara saw something real', 'She becomes convinced that Barbara is ill', 'She decides to tell Mr Bat']),
  ]),
])

SEGUIN = STORY('la-chevre-de-monsieur-seguin', 'î', 'DALFC2', '#8A9A5E', ('La Chèvre de monsieur Seguin', 'Monsieur Seguin’s Goat'),
  ('Blanquette préfère une nuit de liberté à une longue vie au bout d’une corde. D’après Alphonse Daudet.', 'Blanquette prefers one night of freedom to a long life at the end of a rope. After Alphonse Daudet.'), [
  CH_('la-chevre-de-monsieur-seguin-1', ('La corde', 'The rope'), [
    [S('M. Seguin n’avait jamais eu de bonheur avec ses chèvres. Il les perdait toutes de la même façon : un beau matin, elles cassaient leur corde, s’en allaient dans la montagne, et là-haut le loup les mangeait.', 'M. Seguin had never had any luck with his goats. He lost them all in the same way: one fine morning, they would break their rope and go off into the mountains, and up there the wolf ate them.'),
     S('Ni les caresses de leur maître ni la peur du loup, rien ne les retenait. Le brave homme, qui n’entendait rien au caractère de ses bêtes, en était consterné. Il en avait perdu six ; il en acheta une septième, toute jeune, afin qu’elle s’habituât mieux à demeurer chez lui.', 'Neither their master’s caresses nor fear of the wolf, nothing could hold them back. The good man, who understood nothing of his animals’ character, was dismayed. He had lost six of them; he bought a seventh, a very young one, so that she would get used to living with him.')],
    [S('Qu’elle était jolie, la petite Blanquette ! Des yeux doux, une barbiche de sous-officier, des sabots noirs et luisants, de longs poils blancs qui lui faisaient une houppelande. Il l’attacha au plus bel endroit du pré, en ayant soin de lui laisser beaucoup de corde.', 'How pretty she was, little Blanquette! Gentle eyes, a sergeant’s goatee, shiny black hooves, long white hair that hung about her like a cloak. He tethered her in the finest spot in the meadow, taking care to leave her plenty of rope.'),
     S('« Enfin, se disait le pauvre homme, en voilà une qui ne s’ennuiera pas chez moi ! » Il se trompait. Un jour, elle regarda la montagne. Comme on devait être bien là-haut ! Quel plaisir de gambader dans la bruyère, sans cette maudite longe qui vous écorche le cou !', '“At last,” the poor man said to himself, “here’s one who won’t be bored with me!” He was mistaken. One day, she looked at the mountain. How good it must be up there! What joy to frolic in the heather, without this wretched tether chafing one’s neck!')],
    [S('Dès lors, l’herbe du clos lui parut fade. « Écoutez, monsieur Seguin, dit-elle un matin dans son patois, je me languis chez vous. — Est-ce l’herbe qui te manque ? — Non. — Veux-tu que j’allonge la corde ? — Ce n’est pas la peine. Je veux aller dans la montagne. »', 'From then on, the grass in the paddock seemed tasteless to her. “Listen, Monsieur Seguin,” she said one morning in her own dialect, “I am pining away here.” “Is it grass you want?” “No.” “Shall I lengthen the rope?” “It isn’t worth it. I want to go to the mountain.”'),
     S('Il lui parla du loup, de la vieille Renaude, forte comme un bouc, qui s’était battue toute la nuit et que le matin avait vue mourir. « Pécaïre ! Cela ne fait rien. » Alors il l’enferma dans une étable toute noire, à double tour. Malheureusement, il avait oublié la fenêtre.', 'He told her about the wolf, about old Renaude, strong as a billy goat, who had fought all night long and whom morning had seen die. “Poor thing! It makes no difference.” So he shut her up in a pitch-dark stable and double-locked the door. Unfortunately, he had forgotten the window.')],
  ], [
    W('la barbiche', 'la baʁ.biʃ', 'the goatee'), W('le sabot', 'lə sa.bo', 'the hoof, the clog'), W('luisant', 'lɥi.zɑ̃', 'shiny'), W('gambader', 'ɡɑ̃.ba.de', 'to frolic'),
    W('la bruyère', 'la bʁɥi.jɛʁ', 'heather'), W('la longe', 'la lɔ̃ʒ', 'the tether'), W('fade', 'fad', 'tasteless, bland'), W('se languir', 'sə lɑ̃.ɡiʁ', 'to pine away'),
  ], [
    Q('What does M. Seguin fail to understand?', ['His goats want freedom, not more comfort', 'His goats are badly fed', 'His rope is too weak']),
    Q('What is the function of the story of old Renaude?', ['It tells us in advance how the tale may end', 'It proves that the wolf does not exist', 'It makes Blanquette change her mind']),
  ]),
  CH_('la-chevre-de-monsieur-seguin-2', ('Jusqu’à l’aube', 'Until dawn'), [
    [S('Quand elle arriva dans la montagne, ce fut un ravissement général. Les châtaigniers se baissaient jusqu’à terre pour la caresser du bout de leurs branches. Plus de corde, plus de pieu : elle se roulait, bondissait, franchissait les torrents d’un saut.', 'When she arrived on the mountain, there was general delight. The chestnut trees bent down to the ground to stroke her with the tips of their branches. No more rope, no more stake: she rolled about, leapt, and cleared the torrents in a single bound.'),
     S('Vers midi, du bord d’un plateau, elle aperçut tout en bas la maison de M. Seguin et le clos derrière. Cela la fit rire aux larmes. « Que c’est petit ! Comment ai-je pu tenir là-dedans ? » Se voyant si haut perchée, elle se croyait au moins aussi grande que le monde.', 'Towards noon, from the edge of a plateau, she caught sight of M. Seguin’s house far below, with the paddock behind it. It made her laugh until she cried. “How small it is! How did I ever fit in there?” Seeing herself perched so high, she thought she was at least as big as the world.')],
    [S('Tout à coup, le vent fraîchit. La montagne devint violette ; c’était le soir. Une trompe sonna au loin dans la vallée : le bon M. Seguin tentait un dernier effort. « Reviens ! reviens ! » criait la trompe. « Hou ! hou ! » faisait le loup.', 'Suddenly, the wind turned cooler. The mountain went purple; it was evening. A horn sounded far off in the valley: good M. Seguin was making one last attempt. “Come back! Come back!” called the horn. “Howl! howl!” went the wolf.'),
     S('Blanquette eut envie de rentrer. Mais elle se rappela le pieu, la corde, la haie, et pensa que mieux valait rester. La trompe se tut. Derrière elle, dans l’ombre, deux oreilles courtes, toutes droites, et deux yeux qui reluisaient. Il ne se pressait pas : il savait bien qu’il la mangerait.', 'Blanquette felt like going home. But she remembered the stake, the rope, the hedge, and thought it better to stay. The horn fell silent. Behind her, in the shadows, two short ears, bolt upright, and two gleaming eyes. He was in no hurry: he knew very well that he would eat her.')],
    [S('Elle songea un moment à se laisser dévorer tout de suite ; puis, s’étant ravisée, elle tomba en garde, la corne en avant. Non qu’elle eût l’espoir de tuer le loup, les chèvres ne tuent pas le loup ; elle voulait seulement voir si elle pourrait tenir aussi longtemps que la Renaude.', 'For a moment she thought of letting herself be devoured at once; then, thinking better of it, she took up her guard, horns forward. Not that she had any hope of killing the wolf, goats do not kill wolves; she only wanted to see whether she could hold out as long as Renaude.'),
     S('Les étoiles s’éteignirent l’une après l’autre. Une lueur pâle parut à l’horizon ; le chant d’un coq enroué monta d’une métairie. « Enfin ! » dit la pauvre bête, qui n’attendait plus que le jour pour mourir. Et elle s’allongea dans sa belle fourrure blanche, toute tachée de sang.', 'The stars went out one after the other. A pale glow appeared on the horizon; the crowing of a hoarse cock rose from a farmhouse. “At last!” said the poor creature, who was waiting only for daylight to die. And she lay down in her beautiful white coat, all stained with blood.')],
  ], [
    W('le ravissement', 'lə ʁa.vis.mɑ̃', 'rapture, delight'), W('le pieu', 'lə pjø', 'the stake, the post'), W('franchir', 'fʁɑ̃.ʃiʁ', 'to cross, to clear'), W('perché', 'pɛʁ.ʃe', 'perched'),
    W('fraîchir', 'fʁɛ.ʃiʁ', 'to turn cooler'), W('tomber en garde', 'tɔ̃.be ɑ̃ ɡaʁd', 'to take up one’s guard'), W('enroué', 'ɑ̃.ʁwe', 'hoarse'), W('la métairie', 'la me.te.ʁi', 'the tenant farm'),
  ], [
    Q('What does the goat’s laughter on the plateau reveal?', ['An illusion of greatness brought on by freedom', 'Her contempt for the wolf', 'Her regret at having left']),
    Q('What victory does Blanquette win?', ['She holds out until dawn, though she knows she will lose', 'She kills the wolf at sunrise', 'She gets back to the farm in time']),
  ]),
])

CERVELLE = STORY('l-homme-a-la-cervelle-d-or', 'û', 'DALFC2', '#B8862A', ('L’Homme à la cervelle d’or', 'The Man with the Golden Brain'),
  ('Il payait tout avec l’or de sa tête, jusqu’au jour où il n’en resta plus. D’après Alphonse Daudet.', 'He paid for everything with the gold in his head, until the day there was none left. After Alphonse Daudet.'), [
  CH_('l-homme-a-la-cervelle-d-or-1', ('Le trésor', 'The treasure'), [
    [S('Il était une fois un homme qui avait une cervelle d’or ; oui, une cervelle toute en or. Lorsqu’il vint au monde, les médecins pensaient que cet enfant ne vivrait pas, tant sa tête était lourde et son crâne démesuré.', 'Once upon a time there was a man who had a golden brain; yes, a brain made entirely of gold. When he came into the world, the doctors thought that the child would not live, so heavy was his head and so outsized his skull.'),
     S('Il vécut cependant, et grandit au soleil comme un beau plant d’olivier. Seulement, sa grosse tête l’entraînait toujours, et c’était pitié de le voir se cogner à tous les meubles en marchant.', 'He lived, however, and grew in the sun like a fine young olive tree. Only his big head was forever dragging him along, and it was pitiful to see him bump into all the furniture as he walked.')],
    [S('Un jour, il roula du haut d’un perron et donna du front contre une marche de marbre. Son crâne sonna comme un lingot. On le crut mort ; mais, en le relevant, on ne lui trouva qu’une légère blessure, avec deux ou trois gouttelettes d’or caillées dans ses cheveux blonds.', 'One day, he rolled down from the top of some steps and struck his forehead on a marble stair. His skull rang like an ingot. They thought he was dead; but when they picked him up, they found only a slight wound, with two or three droplets of gold clotted in his fair hair.'),
     S('C’est ainsi que les parents apprirent la chose. On la tint secrète ; le petit lui-même ne se douta de rien. Il demandait parfois pourquoi on ne le laissait plus courir devant la porte. « On vous volerait, mon beau trésor ! » répondait sa mère.', 'That is how the parents found out. It was kept secret; the boy himself suspected nothing. He would sometimes ask why he was no longer allowed to run about outside the door. “Someone would steal you, my precious treasure!” his mother would answer.')],
    [S('À dix-huit ans seulement, ses parents lui révélèrent le don monstrueux qu’il tenait du destin. Et comme ils l’avaient élevé et nourri jusque-là, ils lui demandèrent, en retour, un peu de son or. L’enfant n’hésita pas : il arracha de son crâne un morceau gros comme une noix, qu’il jeta fièrement sur les genoux de sa mère.', 'Only when he was eighteen did his parents reveal to him the monstrous gift he had received from fate. And since they had brought him up and fed him until then, they asked him, in return, for a little of his gold. The boy did not hesitate: he tore from his skull a piece as big as a walnut, and threw it proudly into his mother’s lap.'),
     S('Puis, tout ébloui des richesses qu’il portait dans la tête, ivre de sa puissance, il quitta la maison paternelle et s’en alla par le monde en gaspillant son trésor.', 'Then, quite dazzled by the wealth he carried in his head, drunk with his own power, he left his father’s house and went off into the world, squandering his treasure.')],
  ], [
    W('la cervelle', 'la sɛʁ.vɛl', 'the brain, the brains'), W('le crâne', 'lə kʁan', 'the skull'), W('démesuré', 'de.mə.zy.ʁe', 'outsized, excessive'), W('le perron', 'lə pɛ.ʁɔ̃', 'the flight of front steps'),
    W('le lingot', 'lə lɛ̃.ɡo', 'the ingot'), W('se douter de', 'sə du.te də', 'to suspect'), W('ébloui', 'e.blu.i', 'dazzled'), W('gaspiller', 'ɡas.pi.je', 'to squander'),
  ], [
    Q('What is double-edged about the mother’s « mon beau trésor » ?', ['It is a term of affection and also the literal truth', 'It is a way of mocking the child', 'It is a code between the doctors']),
    Q('What does the parents’ request reveal?', ['Even their love presents a bill', 'They do not know the gift is precious', 'They want to cure their son']),
  ]),
  CH_('l-homme-a-la-cervelle-d-or-2', ('Les bottines bleues', 'The little blue boots'), [
    [S('Du train dont il menait sa vie, royalement, semant l’or sans compter, on eût dit que sa cervelle était inépuisable. Elle s’épuisait pourtant ; et l’on voyait à mesure les yeux s’éteindre, la joue se creuser. Un matin, au milieu des débris d’un festin, il s’épouvanta de la brèche qu’il avait faite à son lingot.', 'From the way he lived, like a king, scattering gold without counting, one would have thought his brain inexhaustible. Yet it was running out; and little by little one could see his eyes grow dull and his cheeks hollow. One morning, among the remains of a feast, he was appalled at the hole he had made in his ingot.'),
     S('Il résolut de vivre à l’écart, du travail de ses mains, soupçonneux et craintif comme un avare. Par malheur, un ami l’avait suivi dans sa solitude, et cet ami connaissait son secret. Une nuit, une effroyable douleur le réveilla : l’ami s’enfuyait sous la lune, en cachant quelque chose sous son manteau.', 'He resolved to live apart, by the work of his hands, suspicious and fearful as a miser. Unfortunately, a friend had followed him into his solitude, and that friend knew his secret. One night, a dreadful pain woke him: the friend was running away in the moonlight, hiding something under his cloak.')],
    [S('Quelque temps après, il devint amoureux, et cette fois tout fut fini. Il aimait du meilleur de son âme une petite femme blonde, qui l’aimait bien aussi, mais qui préférait encore les pompons, les plumes blanches et les jolis glands dorés le long des bottines.', 'Some time later, he fell in love, and this time all was over. He loved with the best of his soul a little fair-haired woman, who was fond of him too, but who was even fonder of pompons, white feathers and pretty golden tassels along her boots.'),
     S('Entre les mains de cette mignonne créature, moitié oiseau, moitié poupée, les piécettes d’or fondaient que c’était un plaisir. « Nous sommes donc bien riches ? » demandait-elle. Et le pauvre homme souriait : « Oh ! oui, bien riches. » Il n’osait lui dire d’où venait la fortune.', 'In the hands of this sweet creature, half bird, half doll, the little gold coins melted away beautifully. “So we are very rich, then?” she would ask. And the poor man would smile: “Oh yes, very rich.” He did not dare to tell her where the fortune came from.')],
    [S('Cela dura deux ans. Puis, un matin, la petite femme mourut sans qu’on sût pourquoi, comme un oiseau. Avec ce qui lui restait, le veuf lui fit faire un bel enterrement. Il donna de l’or pour l’église, pour les porteurs, pour les revendeuses d’immortelles ; il en donna partout, sans marchander.', 'It lasted two years. Then, one morning, the little woman died without anyone knowing why, like a bird. With what he had left, the widower gave her a fine funeral. He gave gold for the church, for the bearers, for the women selling everlasting flowers; he gave it everywhere, without haggling.'),
     S('Le soir, à l’heure où les boutiques s’illuminent, il s’arrêta devant une vitrine et regarda longtemps deux bottines de satin bleu bordées de duvet de cygne. « Je sais quelqu’un à qui ces bottines feront bien plaisir », se disait-il en souriant ; et, ne se souvenant déjà plus que la petite femme était morte, il entra.', 'That evening, at the hour when the shops light up, he stopped in front of a window and gazed for a long time at two little blue satin boots trimmed with swansdown. “I know someone who will be so pleased with those boots,” he said to himself with a smile; and, no longer remembering that the little woman was dead, he went in.')],
    [S('Du fond de l’arrière-boutique, la marchande entendit un cri. Elle accourut, et recula de peur en voyant un homme debout, appuyé au comptoir, qui la regardait d’un air hébété. Il tenait d’une main les bottines bleues, et tendait l’autre, sanglante, avec des raclures d’or au bout des ongles.', 'From the back of the shop, the shopkeeper heard a cry. She came running, and shrank back in fear at the sight of a man standing propped against the counter, looking at her in a daze. In one hand he held the blue boots, and he was holding out the other, covered in blood, with scrapings of gold under the nails.'),
     S('Malgré ses airs de conte fantastique, cette légende est vraie d’un bout à l’autre. Il y a par le monde de pauvres gens condamnés à vivre de leur cerveau, et qui paient en bel or fin, avec leur moelle et leur substance, les moindres choses de la vie.', 'For all its air of a fantastic tale, this legend is true from beginning to end. There are poor people in this world who are condemned to live by their brains, and who pay in fine pure gold, with their marrow and their substance, for the least things in life.')],
  ], [
    W('inépuisable', 'i.ne.pɥi.zabl', 'inexhaustible'), W('la brèche', 'la bʁɛʃ', 'the breach, the gap'), W('l’avare', 'la.vaʁ', 'the miser'), W('le gland', 'lə ɡlɑ̃', 'the tassel, the acorn'),
    W('marchander', 'maʁ.ʃɑ̃.de', 'to haggle'), W('le duvet', 'lə dy.vɛ', 'the down (feathers)'), W('hébété', 'e.be.te', 'dazed'), W('la raclure', 'la ʁa.klyʁ', 'the scraping'),
  ], [
    Q('Who, according to the last paragraph, is the man with the golden brain?', ['Anyone who lives by their mind, such as a writer', 'A miser punished for his greed', 'A doctor who never became rich']),
    Q('Why is his answer « Oh ! oui, bien riches » moving?', ['He hides the price he is paying for her pleasure', 'He is lying about owning any gold', 'He is making fun of her taste']),
  ]),
])

FR_STORIES = [CHAPERON, CHAT, FEES, CENDRILLON, POUCET, BARBE, RIQUET, BELLE_BOIS, PEAU, SOUHAITS, BELLE_BETE, OISEAU, CHATTE, FINETTE, BICHE, MICRO, CHIENNE, CHERI, JEANNOT, VENUS, FEE_YEUX, SEGUIN, CERVELLE]
mix(FR_STORIES)
is_fr = lambda s: s['level'].startswith(('DELF', 'DALF'))
data = json.load(open(P, encoding='utf-8'))
data['stories'] = [s for s in data['stories'] if not is_fr(s)] + FR_STORIES
data.setdefault('notices', {})['fr'] = {
  'fr': 'Contes de Charles Perrault (Histoires ou contes du temps passé, 1697, domaine public) ainsi que de Jeanne-Marie Leprince de Beaumont (1756, au B1 et au C1), de Marie-Catherine d’Aulnoy (1697 et 1698), de Marie-Jeanne Lhéritier (1696, au B2) de Voltaire (1747 à 1764, au C1), de Prosper Mérimée (1837), de George Sand (1875) et d’Alphonse Daudet (1866, au C2), réécrits pour Koto Quest dans un français adapté à chaque niveau. La prononciation est notée en alphabet phonétique (API).',
  'en': 'Tales by Charles Perrault (Histoires ou contes du temps passé, 1697, public domain) as well as by Jeanne-Marie Leprince de Beaumont (1756, at B1 and C1), Marie-Catherine d’Aulnoy (1697 and 1698), Marie-Jeanne Lhéritier (1696, at B2) Voltaire (1747 to 1764, at C1), Prosper Mérimée (1837), George Sand (1875) and Alphonse Daudet (1866, at C2), retold for Koto Quest in French suited to each level. Pronunciation is given in phonetic alphabet (IPA).'}
slugs = [c['slug'] for s in data['stories'] for c in s['chapters']]
assert len(slugs) == len(set(slugs)), 'slug de chapitre en double'
others, glyphs = {s['glyph'] for s in data['stories'] if not is_fr(s)}, [s['glyph'] for s in FR_STORIES]
assert len(glyphs) == len(set(glyphs)) and not others & set(glyphs), 'glyphe de conte en double'
for s in FR_STORIES:
    for c in s['chapters']: assert len(c['words']) >= 6, c['slug']
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Contes français :', len(FR_STORIES), 'contes,', sum(len(s['chapters']) for s in FR_STORIES), 'chapitres')
