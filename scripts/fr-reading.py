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

FR_STORIES = [CHAPERON, CHAT, FEES, CENDRILLON, POUCET, BARBE, RIQUET, BELLE_BOIS, PEAU, SOUHAITS, BELLE_BETE]
mix(FR_STORIES)
is_fr = lambda s: s['level'].startswith(('DELF', 'DALF'))
data = json.load(open(P, encoding='utf-8'))
data['stories'] = [s for s in data['stories'] if not is_fr(s)] + FR_STORIES
data.setdefault('notices', {})['fr'] = {
  'fr': 'Contes de Charles Perrault (Histoires ou contes du temps passé, 1697, domaine public) et, au B1, de Jeanne-Marie Leprince de Beaumont (1756), réécrits pour Koto Quest dans un français adapté à chaque niveau. La prononciation est notée en alphabet phonétique (API).',
  'en': 'Tales by Charles Perrault (Histoires ou contes du temps passé, 1697, public domain) and, at B1, by Jeanne-Marie Leprince de Beaumont (1756), retold for Koto Quest in French suited to each level. Pronunciation is given in phonetic alphabet (IPA).'}
slugs = [c['slug'] for s in data['stories'] for c in s['chapters']]
assert len(slugs) == len(set(slugs)), 'slug de chapitre en double'
others, glyphs = {s['glyph'] for s in data['stories'] if not is_fr(s)}, [s['glyph'] for s in FR_STORIES]
assert len(glyphs) == len(set(glyphs)) and not others & set(glyphs), 'glyphe de conte en double'
for s in FR_STORIES:
    for c in s['chapters']: assert len(c['words']) >= 6, c['slug']
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Contes français :', len(FR_STORIES), 'contes,', sum(len(s['chapters']) for s in FR_STORIES), 'chapitres')
