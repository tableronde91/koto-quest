# Niveau DELF A1 (français, CECRL A1) : 8 étapes de Paris aux châteaux de la Loire, dans les contes de Charles Perrault.
# Mode histoire : le Chat botté cherche un·e secrétaire pour retrouver les pages perdues des contes (voir gen-story.py).
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/delfa1-level.py   (réécrit content/delfa1/delfa1.json)
from fr_common import *

REGION = 'Val de Loire'

# ═════════════════════════ 1 : Bonjour ! — saluer, se présenter, lire à voix haute ═════════════════════════
W1 = WORLD('delfa1-w1', ('Bonjour ! À Paris', 'Bonjour! In Paris'), REGION,
  ('Saluer et prendre congé, choisir entre tu et vous, se présenter avec être et s’appeler, épeler son nom et repérer les lettres muettes.', 'Greet and say goodbye, choose between tu and vous, introduce yourself with être and s’appeler, spell your name and spot silent letters.'),
  (('Le Chat botté', 'Puss in Boots'), 'À', ('Chapeau à plume, bottes de cuir et moustache fière : le Chat botté cherche un·e secrétaire pour Monsieur Perrault. Salue-le comme il faut, présente-toi, et il te confiera sa besace.', 'Feathered hat, leather boots and proud whiskers: Puss in Boots is looking for a secretary for Monsieur Perrault. Greet him properly, introduce yourself, and he will entrust you with his bag.')),
  [CH('delfa1-w1-c1', ('Au bord de la Seine', 'On the banks of the Seine'), [
    LESSON('fr-bonjour', ('Bonjour ! Saluer et prendre congé', 'Hello! Greeting and saying goodbye'), ('Saluer quelqu’un, demander comment il va et dire au revoir.', 'Greet someone, ask how they are and say goodbye.'), 7, [
        'Bonjour works all day long, with everyone. In the evening, say bonsoir. Between friends, salut means both “hi” and “bye”. In France, always say bonjour when you enter a shop: it matters.',
        'French has two words for “you”. Use tu with friends, family and children; use vous with adults you do not know, and with several people. So “How are you?” is Ça va ? (casual) or Comment allez-vous ? (polite).',
        'When leaving: au revoir (goodbye), à bientôt (see you soon), à demain (see you tomorrow). In writing, French puts a space before ? and !: Ça va ?',
      ], [
        F('bonjour', 'bonjour', 'hello, good morning'),
        F('bonsoir', 'bonsoir', 'good evening'),
        F('salut', 'salut', 'hi! / bye! (casual)'),
        F('ca-va', 'Ça va ?', 'How’s it going?'),
        F('comment-allez-vous', 'Comment allez-vous ?', 'How are you? (polite)'),
        F('merci', 'merci', 'thank you'),
        F('au-revoir', 'au revoir', 'goodbye'),
        F('a-bientot', 'à bientôt', 'see you soon'),
        F('tu-vous', 'tu / vous', 'you (casual) / you (polite or plural)'),
      ], [
        x('Bonjour, madame ! Comment allez-vous ?', 'Good morning, madam! How are you?'),
        x('Salut, Léa ! Ça va ? — Ça va bien, merci. Et toi ?', 'Hi, Léa! How’s it going? — Fine, thanks. And you?'),
      ], [
        reply('Le Chat', 'Bonjour ! Comment allez-vous ?', 'Puss in Boots asks politely how you are.', ['Très bien, merci. Et vous ?', 'Au revoir, monsieur.', 'Je m’appelle Anna.'], 'Answer how you are, then ask back with Et vous ? because he used vous.'),
        fill(COMPLETE, 'Il est vingt heures. ＿, monsieur ! Entrez !', ['Bonsoir', 'À demain', 'Merci'], 'At 8 pm you greet people with bonsoir.', 'It is 8 pm. Good evening, sir! Come in!'),
        tf('Au revoir, à bientôt !', 'The person is leaving.', True, 'Au revoir = goodbye, à bientôt = see you soon.'),
        fill('You are talking to a friend. Complete the sentence.', 'Ça va bien, et ＿ ?', ['toi', 'vous', 'merci'], 'With a friend you use tu, and after et it becomes toi.', 'I’m fine, and you?'),
      ]),
    LESSON('fr-etre', ('Je suis, je m’appelle : se présenter', 'Je suis, je m’appelle: introducing yourself'), ('Dire son nom, sa nationalité et d’où l’on vient.', 'Say your name, your nationality and where you come from.'), 8, [
        'Être (to be): je suis, tu es, il / elle est, nous sommes, vous êtes, ils / elles sont. The pronoun is always needed. On also takes est and often means “we”: on est amis.',
        'Je m’appelle… literally means “I call myself…”. To ask: Comment tu t’appelles ? (casual) or Comment vous appelez-vous ? (polite). Then say enchanté (a man speaking) or enchantée (a woman speaking).',
        'Nationalities change with the person: il est français, elle est française; il est anglais, elle est anglaise. They take no capital letter. Je viens de… = I come from…',
      ], [
        FG('etre-sing', 'je suis / tu es / il est', 'I am / you are / he is (être)'),
        FG('etre-plur', 'nous sommes / vous êtes / ils sont', 'we are / you are / they are (être)'),
        F('je-m-appelle', 'je m’appelle…', 'my name is…'),
        F('comment-tu-t-appelles', 'Comment tu t’appelles ?', 'What’s your name?'),
        F('enchante', 'enchanté / enchantée', 'pleased to meet you'),
        F('je-viens-de', 'je viens de…', 'I come from…'),
        F('francais', 'français / française', 'French'),
        F('anglais', 'anglais / anglaise', 'English'),
      ], [
        x('Je m’appelle Charles Perrault. Je suis français.', 'My name is Charles Perrault. I am French.'),
        x('Vous êtes anglaise ? — Non, je viens de Dublin.', 'Are you English? — No, I come from Dublin.'),
      ], [
        fill(CHOOSE, 'Nous ＿ à Paris.', ['sommes', 'êtes', 'sont'], 'With nous: sommes.', 'We are in Paris.'),
        fill(CHOOSE, 'Marie est ＿.', ['française', 'français', 'France'], 'Marie is a woman, so the adjective takes -e: française. The s is then pronounced.', 'Marie is French.'),
        order('My name is Lucas.', ['Je', 'm’appelle', 'Lucas.'], 'Je + m’appelle + name.'),
        reply('Une dame', 'Comment vous appelez-vous ?', 'A lady asks for your name.', ['Je m’appelle Tom Hill.', 'Je viens de Londres.', 'Très bien, merci.'], 'Give your name with je m’appelle.'),
      ]),
  ]),
  CH('delfa1-w1-c2', ('La plume de Monsieur Perrault', 'Monsieur Perrault’s quill'), [
    LESSON('fr-alphabet', ('L’alphabet et les lettres muettes', 'The alphabet and silent letters'), ('Épeler un nom, lire les accents et savoir quelles lettres ne se prononcent pas.', 'Spell a name, read accents and know which letters are not pronounced.'), 9, [
        'A final consonant is usually silent: Paris is “pa-ree”, petit is “puh-tee”, and in vous parlez you do not hear the z. A final -e without an accent is silent too, but it makes the consonant before it sound: petit / petite.',
        'Accents: é (accent aigu) sounds like a crisp “ay”; è and ê sound like the e in “bed”; ç (cedilla) sounds like s: français. Some vowels go through the nose: an / en, on, in, as in enfant, bonjour, vin.',
        'Before a vowel, a silent consonant often wakes up. This is the liaison: vous êtes sounds like “voo-zet”, les amis like “lay-za-mee”. To ask for spelling: Ça s’écrit comment ? Careful with letter names: e is “uh”, g is “zhay”, j is “zhee”.',
      ], [
        F('ca-s-ecrit', 'Ça s’écrit comment ?', 'How is it spelled?'),
        F('epeler', 'épeler', 'to spell'),
        F('la-lettre', 'la lettre', 'the letter'),
        F('le-nom', 'le nom', 'the surname, the name'),
        F('le-prenom', 'le prénom', 'the first name'),
        F('le-mot', 'le mot', 'the word'),
        F('oui-non', 'oui / non', 'yes / no'),
        F('repeter', 'Vous pouvez répéter ?', 'Can you say that again?'),
      ], [
        x('Mon nom est Martin. Ça s’écrit M, A, R, T, I, N.', 'My surname is Martin. It is spelled M, A, R, T, I, N.'),
        x('Vous pouvez répéter, s’il vous plaît ?', 'Can you say that again, please?'),
      ], [
        tf('Paris', 'You pronounce the s at the end of this word in French.', False, 'Final consonants are usually silent: Paris sounds like “pa-ree”.'),
        fill('Which word has a nasal vowel?', 'Le mot « ＿ » a une voyelle nasale.', ['bon', 'café', 'salut'], 'In bon, on is pronounced through the nose and the n itself is not heard.', 'The word “bon” has a nasal vowel.'),
        reply('Le Chat', 'Votre nom, ça s’écrit comment ?', 'Puss in Boots wants to write your name down.', ['H, I, deux L.', 'Je viens de Lyon.', 'Oui, ça va.'], 'You spell your name letter by letter. A double letter is deux L.'),
        fill(COMPLETE, 'Mon ＿ est Anna et mon nom est Hill.', ['prénom', 'mot', 'lettre'], 'Le prénom is the first name, le nom is the surname.', 'My first name is Anna and my surname is Hill.'),
      ]),
  ])])

# ═════════════════════════ 2 : la famille, avoir, les nombres ═════════════════════════
W2 = WORLD('delfa1-w2', ('Sept frères à Fontainebleau', 'Seven brothers in Fontainebleau'), REGION,
  ('Présenter sa famille avec mon, ma, mes, dire son âge avec avoir, compter jusqu’à soixante et parler de son métier.', 'Introduce your family with mon, ma, mes, give your age with avoir, count up to sixty and talk about your job.'),
  (('L’Ogre aux bottes de sept lieues', 'The Ogre with the seven-league boots'), 'Ê', ('Dans la forêt, l’Ogre compte et recompte les frères du Petit Poucet sans jamais tomber juste. Nomme la famille, donne l’âge de chacun… et compte mieux que lui.', 'In the forest, the Ogre counts and recounts Little Thumb’s brothers without ever getting it right. Name the family, give everyone’s age… and count better than he does.')),
  [CH('delfa1-w2-c1', ('La maison du bûcheron', 'The woodcutter’s house'), [
    LESSON('fr-famille', ('Ma famille : mon, ma, mes', 'My family: mon, ma, mes'), ('Présenter les membres de sa famille.', 'Introduce the members of your family.'), 8, [
        'Every French noun is masculine or feminine. “The” is le (masculine), la (feminine) or l’ before a vowel or a silent h; in the plural it is always les. Learn each noun with its article.',
        '“My” agrees with the thing or person that follows, not with the owner: mon père, ma mère, mes parents. In the same way: ton, ta, tes (your, casual) and son, sa, ses (his or her). Son frère can mean “his brother” or “her brother”.',
        'Before a feminine noun starting with a vowel, use mon, ton, son: mon amie, not “ma amie”. To introduce someone: C’est ma sœur. Ce sont mes parents.',
      ], [
        F('le-pere', 'le père', 'the father'),
        F('la-mere', 'la mère', 'the mother'),
        F('les-parents', 'les parents', 'the parents'),
        F('le-frere', 'le frère', 'the brother'),
        F('la-soeur', 'la sœur', 'the sister'),
        F('l-enfant', 'l’enfant', 'the child'),
        F('le-fils-fille', 'le fils / la fille', 'the son / the daughter'),
        F('l-ami', 'l’ami / l’amie', 'the friend'),
        FG('mon-ma-mes', 'mon / ma / mes', 'my (masculine / feminine / plural)'),
      ], [
        x('Voici ma mère, mon père et mes six frères.', 'Here are my mother, my father and my six brothers.'),
        x('C’est la sœur de Paul ? — Oui, c’est sa sœur.', 'Is that Paul’s sister? — Yes, that’s his sister.'),
      ], [
        fill(CHOOSE, 'C’est ＿ mère.', ['ma', 'mon', 'mes'], 'Mère is feminine: ma mère.', 'It’s my mother.'),
        fill(CHOOSE, 'Léa est ＿ amie.', ['mon', 'ma', 'mes'], 'Amie is feminine but starts with a vowel, so ma becomes mon.', 'Léa is my friend.'),
        tf('Sophie et son frère sont à Paris.', 'Sophie is in Paris with her brother.', True, 'Son agrees with frère (masculine), even though Sophie is a woman.'),
        order('Here are my parents.', ['Voici', 'mes', 'parents.'], 'Voici + mes + plural noun.'),
      ]),
    LESSON('fr-avoir-age', ('J’ai vingt ans : avoir et les nombres', 'J’ai vingt ans: avoir and numbers'), ('Compter jusqu’à vingt, dire son âge et ce que l’on possède.', 'Count up to twenty, give your age and say what you have.'), 9, [
        'Avoir (to have): j’ai, tu as, il / elle a, nous avons, vous avez, ils / elles ont. In French you “have” your age: J’ai vingt ans (I am twenty). Never leave out ans.',
        'One to ten: un, deux, trois, quatre, cinq, six, sept, huit, neuf, dix. Eleven to sixteen: onze, douze, treize, quatorze, quinze, seize. Then you add: dix-sept, dix-huit, dix-neuf, vingt.',
        'To ask someone’s age: Tu as quel âge ? or Quel âge avez-vous ? The liaison is important: ils ont sounds like “eel-zon”, while ils sont (they are) sounds like “eel-son”.',
      ], [
        FG('avoir-sing', 'j’ai / tu as / il a', 'I have / you have / he has (avoir)'),
        FG('avoir-plur', 'nous avons / vous avez / ils ont', 'we have / you have / they have (avoir)'),
        F('quel-age', 'Tu as quel âge ?', 'How old are you?'),
        F('un-an', 'l’an', 'the year (of age)'),
        F('sept', 'sept', 'seven'),
        F('dix', 'dix', 'ten'),
        F('douze', 'douze', 'twelve'),
        F('quinze', 'quinze', 'fifteen'),
        F('vingt', 'vingt', 'twenty'),
      ], [
        x('Le Petit Poucet a sept ans.', 'Little Thumb is seven years old.'),
        x('Vous avez des enfants ? — Oui, j’ai deux filles.', 'Do you have children? — Yes, I have two daughters.'),
      ], [
        fill(CHOOSE, 'J’＿ dix-huit ans.', ['ai', 'as', 'est'], 'Age uses avoir: j’ai … ans.', 'I am eighteen.'),
        fill(COMPLETE, 'Sept et huit font ＿.', ['quinze', 'douze', 'seize'], '7 + 8 = 15, quinze.', 'Seven and eight make fifteen.'),
        reply('L’Ogre', 'Tu as quel âge ?', 'The Ogre asks how old you are.', ['J’ai vingt ans.', 'Je suis vingt.', 'J’ai deux sœurs.'], 'In French you “have” years: j’ai vingt ans.'),
        fill(CHOOSE, 'Ils ＿ une fille.', ['ont', 'sont', 'avez'], 'They have = ils ont. Ils sont means “they are”.', 'They have a daughter.'),
      ]),
  ]),
  CH('delfa1-w2-c2', ('Des cailloux blancs', 'White pebbles'), [
    LESSON('fr-metiers', ('Mon métier, mon numéro', 'My job, my number'), ('Dire son métier, donner son numéro de téléphone et compter jusqu’à soixante.', 'Say what you do, give your phone number and count up to sixty.'), 8, [
        'With a job, French uses no article: Je suis professeur (I am a teacher). Many jobs have two forms: étudiant / étudiante, vendeur / vendeuse, boulanger / boulangère.',
        'Tens: vingt, trente (30), quarante (40), cinquante (50), soixante (60). Add the unit with a hyphen: vingt-deux, trente-cinq. With 1, say et un: vingt et un, trente et un.',
        'French phone numbers have ten digits, read two by two: 06 12 25 40 31 is zéro six, douze, vingt-cinq, quarante, trente et un.',
      ], [
        F('le-metier', 'le métier', 'the job, the trade'),
        F('etudiant', 'étudiant / étudiante', 'student'),
        F('professeur', 'professeur', 'teacher'),
        F('medecin', 'médecin', 'doctor'),
        F('vendeur', 'vendeur / vendeuse', 'shop assistant'),
        F('travailler', 'travailler', 'to work'),
        F('le-numero-tel', 'le numéro de téléphone', 'the phone number'),
        F('trente', 'trente', 'thirty'),
        F('soixante', 'soixante', 'sixty'),
      ], [
        x('Je suis étudiante et ma sœur est médecin.', 'I am a student and my sister is a doctor.'),
        x('Mon numéro de téléphone est le 06 30 21 45 60.', 'My phone number is 06 30 21 45 60.'),
      ], [
        order('I am a teacher.', ['Je', 'suis', 'professeur.'], 'No article before a job after être.'),
        fill(CHOOSE, 'Julie est ＿.', ['vendeuse', 'vendeur', 'un vendeur'], 'Vendeur becomes vendeuse for a woman, with no article.', 'Julie is a shop assistant.'),
        fill(COMPLETE, 'Vingt et dix font ＿.', ['trente', 'soixante', 'quarante'], '20 + 10 = 30, trente.', 'Twenty and ten make thirty.'),
        reply('Une employée', 'Quel est votre numéro de téléphone ?', 'An employee asks for your phone number.', ['C’est le 06 14 52 33 20.', 'J’ai trente ans.', 'Je suis médecin.'], 'You give it two digits at a time, starting with C’est le…'),
      ]),
  ])])

# ═════════════════════════ 3 : la ville, les directions, les transports ═════════════════════════
W3 = WORLD('delfa1-w3', ('Le chemin d’Orléans', 'The road to Orléans'), REGION,
  ('Nommer les lieux de la ville avec un, une, des et il y a, demander son chemin, prendre un moyen de transport et dire où l’on va.', 'Name places in town with un, une, des and il y a, ask your way, take transport and say where you are going.'),
  (('Le Loup du Petit Chaperon rouge', 'Little Red Riding Hood’s Wolf'), 'È', ('Au carrefour, le Loup montre toujours le chemin le plus long aux voyageurs. Demande ta route aux passants et arrive avant lui chez la grand-mère !', 'At the crossroads, the Wolf always shows travellers the longest way. Ask passers-by for directions and get to the grandmother’s before he does!')),
  [CH('delfa1-w3-c1', ('Le plan de la ville', 'The map of the town'), [
    LESSON('fr-ville', ('Dans la ville : un, une, des, il y a', 'In town: un, une, des, il y a'), ('Nommer les lieux et dire ce qu’il y a dans un quartier.', 'Name places and say what there is in a neighbourhood.'), 8, [
        '“A” is un (masculine) or une (feminine). In the plural it becomes des, which English often leaves out: Il y a des magasins = There are shops.',
        'Il y a means both “there is” and “there are”. It never changes: Il y a une gare. Il y a deux musées. For the negative: Il n’y a pas de gare (there is no station).',
        'Most plurals just add a silent -s: le parc, les parcs. You hear the difference in the article: le / les, un / des.',
      ], [
        F('la-ville', 'la ville', 'the town, the city'),
        F('la-rue', 'la rue', 'the street'),
        F('la-gare', 'la gare', 'the station'),
        F('la-boulangerie', 'la boulangerie', 'the bakery'),
        F('la-pharmacie', 'la pharmacie', 'the pharmacy'),
        F('le-musee', 'le musée', 'the museum'),
        F('le-marche', 'le marché', 'the market'),
        F('l-ecole', 'l’école', 'the school'),
        FG('il-y-a', 'il y a…', 'there is… / there are…'),
      ], [
        x('Dans ma rue, il y a une boulangerie et des cafés.', 'In my street there is a bakery and there are cafés.'),
        x('Il y a un musée à Orléans ? — Oui, il y a trois musées.', 'Is there a museum in Orléans? — Yes, there are three museums.'),
      ], [
        fill(CHOOSE, 'Il y a ＿ pharmacie dans la rue.', ['une', 'un', 'des'], 'La pharmacie is feminine: une pharmacie.', 'There is a pharmacy in the street.'),
        fill(CHOOSE, 'Il y a ＿ magasins près d’ici.', ['des', 'un', 'une'], 'Plural: des magasins.', 'There are shops near here.'),
        tf('Il n’y a pas de gare dans ce village.', 'This village has a station.', False, 'Il n’y a pas de… = there is no…'),
        order('There is a market in the town.', ['Il', 'y a', 'un marché', 'dans la ville.'], 'Il y a + un + noun, then the place.'),
      ]),
    LESSON('fr-directions', ('Pardon, où est la gare ?', 'Excuse me, where is the station?'), ('Demander son chemin et comprendre la réponse.', 'Ask your way and understand the answer.'), 8, [
        'To stop someone politely: Pardon, monsieur or Excusez-moi, madame. Then ask Où est la gare ? (Where is the station?) or Je cherche la gare (I’m looking for the station).',
        'The answer often uses the vous form: Allez tout droit (go straight on), Tournez à gauche (turn left), Tournez à droite (turn right), Prenez la première rue (take the first street).',
        'Do not mix up tout droit (straight on) and à droite (on the right). In droit the final t is silent; in droite you hear it.',
      ], [
        F('excusez-moi', 'excusez-moi', 'excuse me'),
        F('ou-est', 'Où est… ?', 'Where is…?'),
        F('a-gauche', 'à gauche', 'on the left'),
        F('a-droite', 'à droite', 'on the right'),
        F('tout-droit', 'tout droit', 'straight on'),
        F('pres-de', 'près de', 'near'),
        F('loin-de', 'loin de', 'far from'),
        F('chercher', 'chercher', 'to look for'),
        F('le-plan', 'le plan', 'the map (of a town)'),
      ], [
        x('Excusez-moi, je cherche le musée. — Allez tout droit, puis tournez à gauche.', 'Excuse me, I’m looking for the museum. — Go straight on, then turn left.'),
        x('La gare est loin ? — Non, elle est près du marché.', 'Is the station far? — No, it’s near the market.'),
      ], [
        reply('Un touriste', 'Pardon, où est la gare, s’il vous plaît ?', 'A tourist is looking for the station.', ['Tout droit, puis à droite.', 'Oui, j’ai un plan.', 'Je suis à Paris.'], 'You answer a question with où by giving directions.'),
        fill(COMPLETE, 'La boulangerie n’est pas loin : elle est ＿ de la gare.', ['près', 'loin', 'gauche'], 'Pas loin means close: près de.', 'The bakery isn’t far: it’s near the station.'),
        tf('Tournez à gauche après l’école.', 'You have to turn right.', False, 'À gauche = left, à droite = right.'),
        fill(COMPLETE, '＿ est la pharmacie ?', ['Où', 'Quel', 'Comment'], 'Où (with an accent) = where.', 'Where is the pharmacy?'),
      ]),
  ]),
  CH('delfa1-w3-c2', ('Le chemin le plus court', 'The shortest way'), [
    LESSON('fr-aller', ('Je vais à… : aller et les transports', 'Je vais à…: aller and transport'), ('Dire où l’on va et comment on y va.', 'Say where you are going and how you get there.'), 9, [
        'Aller (to go) is irregular: je vais, tu vas, il / elle va, nous allons, vous allez, ils / elles vont.',
        'À (to, at) merges with le and les: à + le = au (au marché), à + les = aux. It stays à la (à la gare) and à l’ (à l’école). De does the same: de + le = du (près du musée), de + les = des.',
        'Transport: en train, en bus, en voiture, en métro, but à pied (on foot) and à vélo (by bike). Countries: en France, en Italie (feminine), au Canada, au Japon (masculine); cities take à: à Paris.',
      ], [
        FG('aller-sing', 'je vais / tu vas / il va', 'I go / you go / he goes (aller)'),
        FG('aller-plur', 'nous allons / vous allez / ils vont', 'we go / you go / they go (aller)'),
        FG('au-a-la', 'au / à la / à l’', 'to the, at the'),
        F('le-train', 'le train', 'the train'),
        F('la-voiture', 'la voiture', 'the car'),
        F('a-pied', 'à pied', 'on foot'),
        F('le-velo', 'le vélo', 'the bicycle'),
        F('le-billet', 'le billet', 'the ticket'),
      ], [
        x('Je vais à l’école à pied et ma mère va au marché en bus.', 'I walk to school and my mother goes to the market by bus.'),
        x('Vous allez à Orléans en train ? — Oui, j’ai mon billet.', 'Are you going to Orléans by train? — Yes, I have my ticket.'),
      ], [
        fill(CHOOSE, 'Nous allons ＿ marché.', ['au', 'à la', 'à le'], 'À + le always becomes au.', 'We’re going to the market.'),
        fill(CHOOSE, 'Tu ＿ à Paris ?', ['vas', 'va', 'vais'], 'With tu: vas.', 'Are you going to Paris?'),
        order('I go to the station by bike.', ['Je', 'vais', 'à la gare', 'à vélo.'], 'Subject, verb, place, then transport.'),
        fill(COMPLETE, 'La gare est loin : on y va ＿ voiture.', ['en', 'à', 'au'], 'En with vehicles you sit inside: en voiture, en train.', 'The station is far: we’ll go by car.'),
      ]),
  ])])

# ═════════════════════════ 4 : la nourriture, commander, aimer ═════════════════════════
W4 = WORLD('delfa1-w4', ('Trois souhaits à Blois', 'Three wishes in Blois'), REGION,
  ('Parler de ce que l’on mange avec du, de la, des, commander au café et dire ce que l’on aime ou non.', 'Talk about food with du, de la, des, order in a café and say what you like or dislike.'),
  (('Le Bûcheron au boudin', 'The Woodcutter with the sausage'), 'Œ', ('Trois souhaits, et le premier pour un boudin… qui s’est collé à son nez ! Le Bûcheron ne sait plus demander ce qu’il veut. Montre-lui comment on commande un vrai repas.', 'Three wishes, and the first one for a sausage… which got stuck to his nose! The Woodcutter no longer knows how to ask for what he wants. Show him how to order a proper meal.')),
  [CH('delfa1-w4-c1', ('Le marché de Blois', 'Blois market'), [
    LESSON('fr-nourriture', ('Du pain, de la soupe : les partitifs', 'Du pain, de la soupe: some food'), ('Dire ce que l’on mange et ce que l’on boit.', 'Say what you eat and drink.'), 9, [
        'To talk about an amount you do not count, French uses du (masculine), de la (feminine) or de l’ (before a vowel): du pain, de la soupe, de l’eau. English says “some bread” or just “bread”, but French always needs the little word.',
        'For things you can count, use un, une, des: une pomme, des œufs. In œuf you hear the f, but in the plural œufs the f and s are silent: “uh”.',
        'Manger (to eat): je mange, tu manges, il mange, nous mangeons, vous mangez, ils mangent. Boire (to drink): je bois, tu bois, il boit, nous buvons, vous buvez, ils boivent.',
      ], [
        F('le-pain', 'le pain', 'the bread'),
        F('le-fromage', 'le fromage', 'the cheese'),
        F('l-eau', 'l’eau', 'the water'),
        F('la-viande', 'la viande', 'the meat'),
        F('le-legume', 'le légume', 'the vegetable'),
        F('la-pomme', 'la pomme', 'the apple'),
        F('l-oeuf', 'l’œuf', 'the egg'),
        F('manger', 'manger', 'to eat'),
        F('boire', 'boire', 'to drink'),
        FG('partitif', 'du / de la / de l’', 'some, any (uncounted amount)'),
      ], [
        x('Au petit déjeuner, je mange du pain et je bois du thé.', 'For breakfast I eat bread and drink tea.'),
        x('Il y a de la viande, des légumes et de l’eau.', 'There is meat, vegetables and water.'),
      ], [
        fill(CHOOSE, 'Je mange ＿ fromage.', ['du', 'de la', 'de l’'], 'Le fromage is masculine: du fromage.', 'I eat some cheese.'),
        fill(CHOOSE, 'Vous buvez ＿ eau ?', ['de l’', 'du', 'de la'], 'Eau starts with a vowel: de l’eau.', 'Are you drinking water?'),
        fill(COMPLETE, 'Le matin, je ＿ du café.', ['bois', 'mange', 'suis'], 'You drink coffee: boire, je bois.', 'In the morning I drink coffee.'),
        tf('Elle mange une pomme.', 'She is drinking something.', False, 'Manger = to eat; une pomme = an apple.'),
      ]),
    LESSON('fr-cafe', ('Je voudrais un café : commander', 'Je voudrais un café: ordering'), ('Commander au café ou au restaurant et demander l’addition.', 'Order in a café or restaurant and ask for the bill.'), 8, [
        'To order politely, say Je voudrais… (I would like…) and finish with s’il vous plaît (please). Je veux (I want) sounds abrupt.',
        'The waiter may ask: Vous désirez ? (What would you like?), Et comme boisson ? (And to drink?), C’est tout ? (Is that all?). To pay: L’addition, s’il vous plaît.',
        'A French menu often has une entrée (starter), un plat (main course) and un dessert. Careful: une entrée is not the main course. Le plat du jour is the dish of the day.',
      ], [
        F('je-voudrais', 'je voudrais…', 'I would like…'),
        F('s-il-vous-plait', 's’il vous plaît', 'please (polite)'),
        F('l-addition', 'l’addition', 'the bill'),
        F('la-carte', 'la carte', 'the menu'),
        F('l-entree', 'l’entrée', 'the starter'),
        F('le-plat', 'le plat', 'the main course'),
        F('la-boisson', 'la boisson', 'the drink'),
        F('le-serveur', 'le serveur / la serveuse', 'the waiter / the waitress'),
      ], [
        x('Bonjour, je voudrais une salade et un jus d’orange, s’il vous plaît.', 'Hello, I would like a salad and an orange juice, please.'),
        x('L’addition, s’il vous plaît ! — Oui, tout de suite.', 'The bill, please! — Yes, right away.'),
      ], [
        reply('Le serveur', 'Bonjour ! Vous désirez ?', 'The waiter takes your order.', ['Je voudrais un café, s’il vous plaît.', 'Je m’appelle Café.', 'Le café est à gauche.'], 'Order with je voudrais… s’il vous plaît.'),
        fill(COMPLETE, 'Nous avons fini. ＿, s’il vous plaît !', ['L’addition', 'La carte', 'L’entrée'], 'At the end of the meal you ask for the bill: l’addition.', 'We’ve finished. The bill, please!'),
        order('I would like the dish of the day.', ['Je', 'voudrais', 'le plat', 'du jour.'], 'Je voudrais + le plat du jour.'),
        tf('L’entrée est une soupe.', 'The soup is the first course.', True, 'L’entrée is the starter, before le plat.'),
      ]),
  ]),
  CH('delfa1-w4-c2', ('Le nez et le boudin', 'The nose and the sausage'), [
    LESSON('fr-gouts', ('J’aime, je n’aime pas : les goûts et la négation', 'J’aime, je n’aime pas: tastes and negation'), ('Dire ce que l’on aime et former une phrase négative.', 'Say what you like and make a negative sentence.'), 9, [
        'After aimer (to like, to love), adorer and détester, use le, la, les even for things in general: J’aime le chocolat = I like chocolate.',
        'To make a sentence negative, put ne… pas around the verb: Je ne mange pas. Before a vowel, ne becomes n’: Je n’aime pas le café. In conversation many people drop the ne: J’aime pas.',
        'After a negative verb, du, de la, un, une, des become de (or d’): Je mange de la viande → Je ne mange pas de viande. But le, la, les stay the same: Je n’aime pas la viande.',
      ], [
        F('aimer', 'aimer', 'to like, to love'),
        F('adorer', 'adorer', 'to adore, to really love'),
        F('detester', 'détester', 'to hate'),
        F('preferer', 'préférer', 'to prefer'),
        FG('ne-pas', 'ne… pas', 'not (around the verb)'),
        FG('pas-de', 'pas de / pas d’', 'no, not any'),
        F('beaucoup', 'beaucoup', 'a lot'),
        F('bon', 'bon / bonne', 'good'),
      ], [
        x('J’aime beaucoup le fromage, mais je n’aime pas le lait.', 'I like cheese a lot, but I don’t like milk.'),
        x('Je ne bois pas de café. Je préfère le thé.', 'I don’t drink coffee. I prefer tea.'),
      ], [
        fill(CHOOSE, 'Je ne mange pas ＿ viande.', ['de', 'de la', 'la'], 'After a negative, de la becomes de.', 'I don’t eat meat.'),
        order('I don’t like coffee.', ['Je', 'n’aime', 'pas', 'le café.'], 'Ne (n’) goes before the verb and pas after it.'),
        fill(CHOOSE, 'J’aime ＿ chocolat.', ['le', 'du', 'de'], 'After aimer, use le, la, les for things in general.', 'I like chocolate.'),
        reply('Le Bûcheron', 'Vous aimez le boudin ?', 'The Woodcutter asks if you like black pudding.', ['Non, je n’aime pas ça.', 'Non, je suis bûcheron.', 'Oui, à gauche.'], 'Je n’aime pas ça = I don’t like it.'),
      ]),
  ])])

# ═════════════════════════ 5 : l'heure, les verbes en -er, la journée ═════════════════════════
W5 = WORLD('delfa1-w5', ('Cent ans de sommeil à Ussé', 'A hundred years’ sleep in Ussé'), REGION,
  ('Demander et dire l’heure, conjuguer les verbes en -er, raconter sa journée avec les verbes pronominaux et les jours de la semaine.', 'Ask and tell the time, conjugate -er verbs and describe your day with reflexive verbs and the days of the week.'),
  (('La Vieille Fée au fuseau', 'The Old Fairy with the spindle'), 'Â', ('On a oublié de l’inviter au baptême, et tout le château d’Ussé dort depuis cent ans. Lis l’heure, réveille les cuisiniers et raconte une journée entière pour que les horloges repartent.', 'They forgot to invite her to the christening, and the whole castle of Ussé has been asleep for a hundred years. Read the time, wake the cooks and describe a whole day so that the clocks start again.')),
  [CH('delfa1-w5-c1', ('Les horloges arrêtées', 'The stopped clocks'), [
    LESSON('fr-heure', ('Quelle heure est-il ?', 'What time is it?'), ('Demander et donner l’heure et un horaire.', 'Ask for and give the time and a schedule.'), 8, [
        'Quelle heure est-il ? (or, more casual, Il est quelle heure ?). Answer with Il est… heure(s): Il est une heure, il est trois heures. The word heure is never left out.',
        'Et quart = quarter past, et demie = half past, moins le quart = quarter to: huit heures et demie = 8:30; neuf heures moins le quart = 8:45. Noon is midi, midnight is minuit.',
        'Timetables use the 24-hour clock: 18 h 30 is dix-huit heures trente. To say at what time: à huit heures. From… to…: de neuf heures à midi.',
      ], [
        F('quelle-heure', 'Quelle heure est-il ?', 'What time is it?'),
        F('l-heure', 'l’heure', 'the hour, the time'),
        F('midi', 'midi', 'noon'),
        F('minuit', 'minuit', 'midnight'),
        F('et-demie', 'et demie', 'half past'),
        F('et-quart', 'et quart', 'quarter past'),
        F('moins-le-quart', 'moins le quart', 'quarter to'),
        F('ouvert', 'ouvert / ouverte', 'open'),
        F('ferme', 'fermé / fermée', 'closed'),
      ], [
        x('Il est sept heures et demie : le château dort.', 'It is half past seven: the castle is asleep.'),
        x('Le musée est ouvert de dix heures à midi.', 'The museum is open from ten to noon.'),
      ], [
        reply('Un passant', 'Pardon, quelle heure est-il ?', 'A passer-by asks for the time.', ['Il est midi et quart.', 'Elle est ouverte.', 'J’ai une heure.'], 'You give the time with il est…'),
        fill('It is 8:30. Complete the sentence.', 'Il est huit heures ＿.', ['et demie', 'et quart', 'moins le quart'], 'Half past = et demie.', 'It is half past eight.'),
        tf('Il est neuf heures moins le quart.', 'It is 8:45.', True, 'Moins le quart = a quarter less: 9:00 minus 15 minutes.'),
        fill(COMPLETE, 'La boulangerie est ＿ le lundi : on achète du pain le mardi.', ['fermée', 'ouverte', 'loin'], 'If you buy bread on Tuesday, it’s because the bakery is closed on Mondays.', 'The bakery is closed on Mondays: we buy bread on Tuesdays.'),
      ]),
    LESSON('fr-verbes-er', ('Je parle, tu parles : les verbes en -er', 'Je parle, tu parles: -er verbs'), ('Conjuguer les verbes réguliers au présent et poser des questions.', 'Conjugate regular verbs in the present and ask questions.'), 9, [
        'Most French verbs end in -er. Remove -er and add -e, -es, -e, -ons, -ez, -ent: je parle, tu parles, il parle, nous parlons, vous parlez, ils parlent.',
        'Good news: je parle, tu parles, il parle and ils parlent all sound exactly the same, because the endings are silent. Only -ons and -ez are heard. Before a vowel, je becomes j’: j’habite, j’écoute.',
        'The French present covers both “I speak” and “I am speaking”. To ask a question, raise your voice (Tu parles français ?) or start with Est-ce que: Est-ce que tu parles français ?',
      ], [
        FG('er-present', '-e / -es / -e / -ons / -ez / -ent', 'present endings of -er verbs'),
        FG('est-ce-que', 'Est-ce que… ?', 'yes-or-no question opener'),
        F('parler', 'parler', 'to speak'),
        F('habiter', 'habiter', 'to live (somewhere)'),
        F('ecouter', 'écouter', 'to listen to'),
        F('regarder', 'regarder', 'to watch, to look at'),
        F('etudier', 'étudier', 'to study'),
        F('dormir', 'dormir', 'to sleep'),
      ], [
        x('J’habite à Tours et j’étudie le français.', 'I live in Tours and I study French.'),
        x('Est-ce que vous parlez anglais ? — Oui, un peu.', 'Do you speak English? — Yes, a little.'),
      ], [
        fill(CHOOSE, 'Nous ＿ de la musique.', ['écoutons', 'écoutez', 'écoutent'], 'With nous: -ons.', 'We are listening to music.'),
        fill(CHOOSE, 'Mes parents ＿ à Blois.', ['habitent', 'habite', 'habitons'], 'Mes parents = ils: -ent, which is silent.', 'My parents live in Blois.'),
        order('Do you speak French?', ['Est-ce que', 'tu', 'parles', 'français ?'], 'Est-ce que + subject + verb.'),
        fill(CHOOSE, 'Est-ce que tu ＿ la télévision ?', ['regardes', 'regarde', 'regardez'], 'With tu: -es.', 'Are you watching television?'),
      ]),
  ]),
  CH('delfa1-w5-c2', ('Le réveil du château', 'The castle wakes up'), [
    LESSON('fr-journee', ('Je me lève à sept heures : la journée', 'Je me lève à sept heures: daily routine'), ('Raconter sa journée et sa semaine.', 'Describe your day and your week.'), 9, [
        'Many daily actions use a reflexive verb, with a small pronoun: je me lève (I get up), tu te lèves, il / elle se lève, nous nous levons, vous vous levez, ils / elles se lèvent. Before a vowel or silent h: je m’habille.',
        'Days: lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche. They take no capital letter. With le it means every week: le samedi = on Saturdays. Without le, one day only: samedi = this Saturday.',
        'Moments: le matin (in the morning), l’après-midi (in the afternoon), le soir (in the evening). No word for “in”: Le soir, je lis. Order your story with d’abord (first), puis or ensuite (then).',
      ], [
        F('se-lever', 'se lever', 'to get up'),
        F('se-coucher', 'se coucher', 'to go to bed'),
        F('s-habiller', 's’habiller', 'to get dressed'),
        FG('pronominaux', 'je me… / tu te… / il se…', 'myself / yourself / himself (reflexive verbs)'),
        F('le-matin', 'le matin', 'the morning, in the morning'),
        F('l-apres-midi', 'l’après-midi', 'the afternoon, in the afternoon'),
        F('le-soir', 'le soir', 'the evening, in the evening'),
        F('la-semaine', 'la semaine', 'the week'),
        F('lundi', 'lundi', 'Monday'),
        F('dimanche', 'dimanche', 'Sunday'),
      ], [
        x('Le matin, je me lève à sept heures et je m’habille.', 'In the morning I get up at seven and get dressed.'),
        x('Le dimanche, nous nous couchons tard.', 'On Sundays we go to bed late.'),
      ], [
        fill(CHOOSE, 'Tu ＿ à quelle heure ?', ['te lèves', 'se lève', 'me lève'], 'With tu, the pronoun is te and the ending -es.', 'What time do you get up?'),
        tf('Le lundi, je travaille.', 'The person works every Monday.', True, 'Le lundi = on Mondays, every week.'),
        order('I go to bed at eleven.', ['Je', 'me couche', 'à', 'onze heures.'], 'Je + me + verb, then the time.'),
        fill(COMPLETE, 'Le ＿, je dîne avec ma famille.', ['soir', 'matin', 'midi'], 'Dîner is the evening meal in France.', 'In the evening I have dinner with my family.'),
      ]),
  ])])

# ═════════════════════════ 6 : les vêtements, les couleurs, les prix ═════════════════════════
W6 = WORLD('delfa1-w6', ('Trois robes à Tours', 'Three dresses in Tours'), REGION,
  ('Décrire des vêtements et leurs couleurs, accorder les adjectifs, demander un prix et compter jusqu’à cent.', 'Describe clothes and colours, make adjectives agree, ask for a price and count up to a hundred.'),
  (('L’Âne aux écus d’or', 'The Donkey with the gold coins'), 'Ô', ('L’Âne du roi garde les trois robes de Peau d’Âne : couleur du temps, couleur de lune et couleur de soleil. Nomme chaque couleur, accorde chaque adjectif et discute le prix.', 'The king’s Donkey guards Donkeyskin’s three dresses: the colour of the sky, of the moon and of the sun. Name every colour, make every adjective agree and discuss the price.')),
  [CH('delfa1-w6-c1', ('Les soies de Tours', 'The silks of Tours'), [
    LESSON('fr-vetements', ('Les vêtements et les couleurs', 'Clothes and colours'), ('Dire ce que l’on porte et de quelle couleur.', 'Say what you are wearing and what colour it is.'), 8, [
        'Porter means “to wear” as well as “to carry”: Elle porte une robe bleue. Mettre (to put on): je mets, tu mets, il met, nous mettons, vous mettez, ils mettent.',
        'Colours come after the noun and agree with it: un manteau vert, une robe verte, des manteaux verts, des robes vertes. White is irregular: blanc / blanche.',
        'Colours that already end in -e do not change in the feminine: rouge, jaune, rose. Orange and marron never change at all: des chaussures marron.',
      ], [
        F('la-robe', 'la robe', 'the dress'),
        F('le-pantalon', 'le pantalon', 'the trousers'),
        F('la-chemise', 'la chemise', 'the shirt'),
        F('le-manteau', 'le manteau', 'the coat'),
        F('les-chaussures', 'les chaussures', 'the shoes'),
        F('porter', 'porter', 'to wear, to carry'),
        F('rouge', 'rouge', 'red'),
        F('bleu', 'bleu / bleue', 'blue'),
        F('blanc', 'blanc / blanche', 'white'),
        F('noir', 'noir / noire', 'black'),
      ], [
        x('Aujourd’hui, je porte un pantalon noir et une chemise blanche.', 'Today I am wearing black trousers and a white shirt.'),
        x('Le Petit Chaperon rouge met son manteau.', 'Little Red Riding Hood puts on her coat.'),
      ], [
        fill(CHOOSE, 'Elle porte une chemise ＿.', ['blanche', 'blanc', 'blancs'], 'Chemise is feminine: blanche.', 'She is wearing a white shirt.'),
        fill(CHOOSE, 'J’ai des chaussures ＿.', ['noires', 'noir', 'noire'], 'Chaussures is feminine plural: noires.', 'I have black shoes.'),
        order('He is wearing a blue coat.', ['Il', 'porte', 'un manteau', 'bleu.'], 'The colour comes after the noun.'),
        tf('Marc met un pantalon.', 'Marc is putting on trousers.', True, 'Mettre = to put on. Un pantalon is singular in French.'),
      ]),
    LESSON('fr-adjectifs', ('Grand, petit, beau : décrire', 'Grand, petit, beau: describing'), ('Décrire une personne ou un objet en accordant l’adjectif.', 'Describe a person or a thing with the right adjective form.'), 8, [
        'Most adjectives add -e for the feminine and -s for the plural: grand, grande, grands, grandes. The d is silent in grand but heard in grande.',
        'Most adjectives come after the noun, but a few short, common ones come before: petit, grand, bon, beau, jeune, vieux, nouveau. Une petite robe, un grand château.',
        'Three irregular ones to know: beau / belle (beautiful), nouveau / nouvelle (new), vieux / vieille (old). Très = very: très belle. Mais = but: petit mais beau.',
      ], [
        F('grand', 'grand / grande', 'tall, big'),
        F('petit', 'petit / petite', 'small, short'),
        F('beau', 'beau / belle', 'beautiful, handsome'),
        F('vieux', 'vieux / vieille', 'old'),
        F('nouveau', 'nouveau / nouvelle', 'new'),
        F('jeune', 'jeune', 'young'),
        F('gentil', 'gentil / gentille', 'kind, nice'),
        F('tres', 'très', 'very'),
      ], [
        x('La princesse est jeune et très belle.', 'The princess is young and very beautiful.'),
        x('C’est un vieux château, mais il a une nouvelle porte.', 'It’s an old castle, but it has a new door.'),
      ], [
        fill(CHOOSE, 'Ma sœur est ＿.', ['grande', 'grand', 'grands'], 'Sœur is feminine: grande.', 'My sister is tall.'),
        fill(CHOOSE, 'C’est une ＿ robe.', ['belle', 'beau', 'bel'], 'Robe is feminine: belle.', 'It’s a beautiful dress.'),
        order('It’s a small house.', ['C’est', 'une', 'petite', 'maison.'], 'Petit comes before the noun and agrees: petite.'),
        tf('Mon grand-père est très vieux.', 'My grandfather is young.', False, 'Vieux = old, the opposite of jeune.'),
      ]),
  ]),
  CH('delfa1-w6-c2', ('Le prix de la lune', 'The price of the moon'), [
    LESSON('fr-prix', ('C’est combien ? Les prix jusqu’à cent', 'C’est combien? Prices up to a hundred'), ('Demander un prix, montrer un article et compter de 60 à 100.', 'Ask for a price, point to an item and count from 60 to 100.'), 9, [
        'To ask a price: C’est combien ? or Ça coûte combien ? Answer: C’est dix euros. Ça coûte vingt euros cinquante (20,50 €: French uses a comma for decimals).',
        'After 60, French counts differently. 70 is sixty-ten: soixante-dix, then soixante et onze (71), soixante-douze (72). 80 is four-twenties: quatre-vingts, quatre-vingt-un (81). 90 is quatre-vingt-dix, 91 is quatre-vingt-onze. 100 is cent.',
        '“This” is ce before a masculine noun (ce pantalon), cet before a masculine noun starting with a vowel (cet homme), cette before a feminine noun (cette robe) and ces in the plural (ces chaussures).',
      ], [
        F('c-est-combien', 'C’est combien ?', 'How much is it?'),
        F('cher', 'cher / chère', 'expensive, dear'),
        F('acheter', 'acheter', 'to buy'),
        F('payer', 'payer', 'to pay'),
        F('le-magasin', 'le magasin', 'the shop'),
        F('soixante-dix', 'soixante-dix', 'seventy'),
        F('quatre-vingts', 'quatre-vingts', 'eighty'),
        F('quatre-vingt-dix', 'quatre-vingt-dix', 'ninety'),
        F('cent', 'cent', 'one hundred'),
        FG('ce-cette-ces', 'ce / cette / ces', 'this / these'),
      ], [
        x('C’est combien, cette robe ? — Quatre-vingts euros. — C’est trop cher !', 'How much is this dress? — Eighty euros. — That’s too expensive!'),
        x('Je voudrais acheter ces chaussures. Je paie par carte.', 'I would like to buy these shoes. I’m paying by card.'),
      ], [
        fill(CHOOSE, 'J’aime ＿ chemise.', ['cette', 'ce', 'ces'], 'Chemise is feminine: cette.', 'I like this shirt.'),
        fill('The price is €75. Complete the sentence.', 'Ça coûte ＿ euros.', ['soixante-quinze', 'soixante-cinq', 'quatre-vingt-cinq'], '75 = sixty-fifteen: soixante-quinze.', 'It costs 75 euros.'),
        reply('Une cliente', 'Pardon, c’est combien, ce manteau ?', 'A customer asks you for the price of a coat.', ['Quatre-vingt-dix euros.', 'Il est noir.', 'À neuf heures.'], 'Combien asks for a price or a number.'),
        tf('Cette robe est trop chère.', 'The dress is cheap.', False, 'Trop cher = too expensive.'),
      ]),
  ])])

# ═════════════════════════ 7 : le temps, les loisirs, les projets ═════════════════════════
W7 = WORLD('delfa1-w7', ('Avant minuit à Chenonceau', 'Before midnight at Chenonceau'), REGION,
  ('Parler du temps, des saisons et des dates, dire ce que l’on fait pendant ses loisirs, inviter quelqu’un et annoncer un projet.', 'Talk about the weather, seasons and dates, say what you do in your free time, invite someone and announce a plan.'),
  (('Le Rat cocher', 'The Rat coachman'), 'Î', ('La marraine de Cendrillon a changé un gros rat en cocher à moustaches. Il ne partira pour le bal que si tu lui dis quel temps il fait, quel jour on est… et ce que tu vas faire ce soir.', 'Cinderella’s godmother turned a fat rat into a coachman with whiskers. He will only leave for the ball if you tell him what the weather is like, what day it is… and what you are going to do tonight.')),
  [CH('delfa1-w7-c1', ('Le jardin de la marraine', 'The godmother’s garden'), [
    LESSON('fr-meteo', ('Il fait beau : le temps et les saisons', 'Il fait beau: weather and seasons'), ('Parler du temps qu’il fait, des saisons et de la date.', 'Talk about the weather, the seasons and the date.'), 8, [
        'Weather uses il fait (it makes): il fait beau (the weather is nice), il fait chaud (it’s hot), il fait froid (it’s cold). But il pleut (it’s raining) and il neige (it’s snowing).',
        'For a person, use avoir: J’ai chaud, j’ai froid (I’m hot, I’m cold). Seasons: au printemps, en été, en automne, en hiver.',
        'Dates: Nous sommes le 14 juillet. Use le and the plain number, except for the first: le premier mai. Months take no capital: janvier, février, mars, avril, mai, juin, juillet, août, septembre, octobre, novembre, décembre.',
      ], [
        F('il-fait-beau', 'il fait beau', 'the weather is nice'),
        F('il-fait-chaud', 'il fait chaud', 'it’s hot'),
        F('il-fait-froid', 'il fait froid', 'it’s cold'),
        F('il-pleut', 'il pleut', 'it’s raining'),
        F('le-printemps', 'le printemps', 'the spring'),
        F('l-ete', 'l’été', 'the summer'),
        F('l-hiver', 'l’hiver', 'the winter'),
        F('le-mois', 'le mois', 'the month'),
        F('aujourd-hui', 'aujourd’hui', 'today'),
      ], [
        x('Aujourd’hui, il fait froid et il pleut.', 'Today it’s cold and raining.'),
        x('En été, il fait chaud à Chenonceau.', 'In summer it’s hot in Chenonceau.'),
      ], [
        fill(CHOOSE, 'En hiver, il ＿ froid.', ['fait', 'est', 'a'], 'Weather uses faire: il fait froid.', 'In winter it’s cold.'),
        fill(COMPLETE, 'Je prends mon parapluie : il ＿.', ['pleut', 'fait chaud', 'fait beau'], 'Le parapluie is an umbrella: it’s raining, il pleut.', 'I’m taking my umbrella: it’s raining.'),
        tf('Nous sommes le premier avril.', 'It is the first of April.', True, 'The first of the month is le premier.'),
        reply('Le Rat cocher', 'Quel temps fait-il ?', 'The Rat coachman asks about the weather.', ['Il fait beau.', 'Il est deux heures.', 'J’ai chaud aux mains.'], 'Quel temps fait-il ? asks about the weather, not the time.'),
      ]),
    LESSON('fr-loisirs', ('Faire du sport, jouer aux cartes : les loisirs', 'Faire du sport, jouer aux cartes: free time'), ('Dire ce que l’on fait pendant son temps libre.', 'Say what you do in your free time.'), 8, [
        'Faire (to do, to make): je fais, tu fais, il fait, nous faisons, vous faites, ils font. With activities: faire du sport, faire de la danse, faire de l’équitation.',
        'Jouer (to play): jouer à for games and sports (jouer au football, jouer aux cartes), jouer de for instruments (jouer du piano, jouer de la guitare).',
        'How often? Souvent (often), parfois (sometimes), toujours (always). They come right after the verb: Je joue souvent au tennis. Ne… jamais = never: Je ne danse jamais.',
      ], [
        FG('faire-pres', 'je fais / nous faisons / ils font', 'I do / we do / they do (faire)'),
        F('faire-du-sport', 'faire du sport', 'to do sport'),
        F('jouer', 'jouer', 'to play'),
        F('danser', 'danser', 'to dance'),
        F('lire', 'lire', 'to read'),
        F('la-musique', 'la musique', 'the music'),
        F('le-livre', 'le livre', 'the book'),
        F('souvent', 'souvent', 'often'),
        F('ne-jamais', 'ne… jamais', 'never'),
      ], [
        x('Le samedi, je fais du vélo et je joue au tennis.', 'On Saturdays I go cycling and play tennis.'),
        x('Elle lit souvent, mais elle ne danse jamais.', 'She often reads, but she never dances.'),
      ], [
        fill(CHOOSE, 'Tu joues ＿ piano ?', ['du', 'au', 'le'], 'Jouer de + instrument: de + le = du.', 'Do you play the piano?'),
        fill(CHOOSE, 'Vous ＿ du sport ?', ['faites', 'faisez', 'font'], 'Faire is irregular: vous faites.', 'Do you do sport?'),
        order('I often play football.', ['Je', 'joue', 'souvent', 'au football.'], 'Souvent comes right after the verb.'),
        tf('Il ne regarde jamais la télévision.', 'He watches television every evening.', False, 'Ne… jamais = never.'),
      ]),
  ]),
  CH('delfa1-w7-c2', ('En route pour le bal', 'Off to the ball'), [
    LESSON('fr-projets', ('Je vais danser : inviter et faire des projets', 'Je vais danser: inviting and making plans'), ('Annoncer ce que l’on va faire, inviter, accepter ou refuser.', 'Say what you are going to do, invite, accept or decline.'), 9, [
        'For the near future, use aller + infinitive, just like “going to”: Je vais danser (I’m going to dance). Negative: Je ne vais pas danser.',
        'To invite: Tu veux venir ? (Do you want to come?), Tu es libre samedi ? (Are you free on Saturday?). Vouloir (to want): je veux, tu veux, il veut, nous voulons, vous voulez, ils veulent.',
        'To accept: D’accord ! (OK!), Avec plaisir ! (With pleasure!). To decline: Désolé·e, je ne peux pas (Sorry, I can’t). Time words: ce soir (tonight), demain (tomorrow), ce week-end (this weekend).',
      ], [
        FG('futur-proche', 'je vais + infinitif', 'I am going to (do something)'),
        F('demain', 'demain', 'tomorrow'),
        F('ce-soir', 'ce soir', 'tonight'),
        F('d-accord', 'd’accord', 'OK, agreed'),
        F('avec-plaisir', 'avec plaisir', 'with pleasure'),
        F('desole', 'désolé / désolée', 'sorry'),
        F('la-fete', 'la fête', 'the party'),
        F('venir', 'venir', 'to come'),
        F('libre', 'libre', 'free (available)'),
      ], [
        x('Ce soir, Cendrillon va danser au château.', 'Tonight Cinderella is going to dance at the castle.'),
        x('Tu es libre demain ? — Oui, avec plaisir !', 'Are you free tomorrow? — Yes, with pleasure!'),
      ], [
        order('We are going to eat at the restaurant.', ['Nous', 'allons', 'manger', 'au restaurant.'], 'Aller (nous allons) + infinitive (manger).'),
        fill(CHOOSE, 'Demain, je vais ＿ mes parents.', ['inviter', 'invite', 'invitez'], 'After je vais, the verb stays in the infinitive.', 'Tomorrow I’m going to invite my parents.'),
        reply('Cendrillon', 'Tu veux venir à la fête samedi ?', 'Cinderella invites you to a party.', ['D’accord, avec plaisir !', 'Il fait beau samedi.', 'Oui, je m’appelle Paul.'], 'You accept with d’accord or avec plaisir.'),
        tf('Désolée, je ne suis pas libre ce soir.', 'She accepts the invitation.', False, 'Désolée… pas libre = sorry, not free: she declines.'),
      ]),
  ])])

# ═════════════════════════ 8 : la maison, le corps, pouvoir et devoir ═════════════════════════
W8 = WORLD('delfa1-w8', ('La petite clé d’Amboise', 'The little key of Amboise'), REGION,
  ('Décrire un logement et situer les objets, dire où l’on a mal, demander de l’aide et comprendre une interdiction.', 'Describe a home and say where things are, say where it hurts, ask for help and understand a ban.'),
  (('Barbe bleue', 'Bluebeard'), 'Û', ('Il te confie toutes les clés du château, mais défend d’ouvrir une petite porte au bout du couloir. Décris les pièces, comprends chaque interdiction et trouve de l’aide avant son retour.', 'He hands you all the keys of the castle, but forbids you to open one little door at the end of the corridor. Describe the rooms, understand every rule and find help before he comes back.')),
  [CH('delfa1-w8-c1', ('Le trousseau de clés', 'The bunch of keys'), [
    LESSON('fr-maison', ('Dans la maison : les pièces et les meubles', 'In the house: rooms and furniture'), ('Décrire son logement et dire où sont les objets.', 'Describe your home and say where things are.'), 8, [
        'Une maison is a house, un appartement a flat. Une pièce is any room; une chambre is only a bedroom. A French ad for un deux-pièces means a flat with a living room and one bedroom.',
        'Where is it? Dans (in), sur (on), sous (under), devant (in front of), derrière (behind), à côté de (next to). Sur and sous sound close: sur has the tight French u, sous has “oo”.',
        'The ground floor is le rez-de-chaussée, so le premier étage is the floor above it. Louer = to rent: Je loue un appartement au deuxième étage.',
      ], [
        F('la-maison', 'la maison', 'the house, the home'),
        F('l-appartement', 'l’appartement', 'the flat, the apartment'),
        F('la-chambre', 'la chambre', 'the bedroom'),
        F('la-cuisine', 'la cuisine', 'the kitchen'),
        F('la-porte', 'la porte', 'the door'),
        F('la-cle', 'la clé', 'the key'),
        F('le-lit', 'le lit', 'the bed'),
        FG('sur-sous', 'sur / sous', 'on / under'),
        FG('devant-derriere', 'devant / derrière', 'in front of / behind'),
      ], [
        x('La clé est sur la table, à côté de la porte.', 'The key is on the table, next to the door.'),
        x('Il y a trois chambres et une grande cuisine.', 'There are three bedrooms and a big kitchen.'),
      ], [
        fill(COMPLETE, 'Le lit est dans la ＿.', ['chambre', 'cuisine', 'clé'], 'La chambre is the bedroom.', 'The bed is in the bedroom.'),
        fill('The cat is hiding. Complete the sentence.', 'Le chat est ＿ le lit : je ne le vois pas.', ['sous', 'sur', 'à'], 'If you can’t see it, it is under the bed: sous.', 'The cat is under the bed: I can’t see it.'),
        order('The key is behind the door.', ['La clé', 'est', 'derrière', 'la porte.'], 'Place word + article + noun.'),
        tf('J’habite dans un petit appartement.', 'The person lives in a big house.', False, 'Petit = small, appartement = flat.'),
      ]),
    LESSON('fr-corps', ('J’ai mal à la tête : le corps et la santé', 'My head hurts: the body and health'), ('Dire où l’on a mal et parler au médecin.', 'Say where it hurts and talk to the doctor.'), 8, [
        'To say where it hurts: avoir mal à + body part. J’ai mal à la tête (I have a headache), au ventre (stomach ache), aux dents (toothache). French says “the head”, not “my head”.',
        'Avoir is used for many feelings: j’ai faim (I’m hungry), j’ai soif (I’m thirsty), j’ai froid, j’ai peur (I’m afraid). Être for others: je suis malade (I’m ill), je suis fatigué·e (I’m tired).',
        'The doctor asks: Qu’est-ce que vous avez ? (What’s the matter?) and may say: Prenez ce médicament (take this medicine), Reposez-vous (rest). Useful: le rendez-vous (the appointment).',
      ], [
        F('avoir-mal', 'avoir mal à…', 'to have a pain in…'),
        F('la-tete', 'la tête', 'the head'),
        F('la-main', 'la main', 'the hand'),
        F('le-ventre', 'le ventre', 'the stomach, the belly'),
        F('malade', 'malade', 'ill, sick'),
        F('fatigue', 'fatigué / fatiguée', 'tired'),
        F('j-ai-faim', 'j’ai faim', 'I’m hungry'),
        F('j-ai-soif', 'j’ai soif', 'I’m thirsty'),
        F('le-rendez-vous', 'le rendez-vous', 'the appointment'),
      ], [
        x('Je suis malade : j’ai mal à la tête et j’ai chaud.', 'I’m ill: I have a headache and I’m hot.'),
        x('J’ai un rendez-vous chez le médecin à dix heures.', 'I have a doctor’s appointment at ten.'),
      ], [
        fill(CHOOSE, 'J’ai mal ＿ ventre.', ['au', 'à la', 'à le'], 'À + le ventre = au ventre.', 'I have a stomach ache.'),
        reply('Le médecin', 'Bonjour. Qu’est-ce que vous avez ?', 'The doctor asks what the matter is.', ['J’ai mal à la main.', 'J’ai deux enfants.', 'Je suis français.'], 'You say where it hurts with j’ai mal à…'),
        fill(CHOOSE, 'Tu ＿ faim ?', ['as', 'es', 'a'], 'Hunger uses avoir: tu as faim.', 'Are you hungry?'),
        tf('Elle est fatiguée et elle va dormir.', 'She is going to sleep because she is tired.', True, 'Fatiguée = tired; elle va dormir = she is going to sleep.'),
      ]),
  ]),
  CH('delfa1-w8-c2', ('La porte interdite', 'The forbidden door'), [
    LESSON('fr-pouvoir', ('Pouvoir, devoir : demander et interdire', 'Pouvoir, devoir: asking and forbidding'), ('Demander de l’aide, dire ce qu’il faut faire et comprendre un panneau.', 'Ask for help, say what must be done and understand a sign.'), 9, [
        'Pouvoir (can): je peux, tu peux, il peut, nous pouvons, vous pouvez, ils peuvent. Devoir (must): je dois, tu dois, il doit, nous devons, vous devez, ils doivent. Both are followed by an infinitive: Je dois partir.',
        'To ask for something: Je peux entrer ? (Can I come in?), Vous pouvez m’aider ? (Can you help me?). On signs: Défense d’entrer, Interdit, Il est interdit de fumer = you must not.',
        'To give an order or advice, use the verb without its pronoun: Écoute ! Ouvrez la porte ! With tu, -er verbs lose their final s: tu regardes → Regarde ! Negative: N’ouvre pas !',
      ], [
        FG('pouvoir-pres', 'je peux / il peut / vous pouvez', 'I can / he can / you can (pouvoir)'),
        FG('devoir-pres', 'je dois / il doit / vous devez', 'I must / he must / you must (devoir)'),
        F('aider', 'aider', 'to help'),
        F('ouvrir', 'ouvrir', 'to open'),
        F('fermer', 'fermer', 'to close'),
        F('entrer', 'entrer', 'to go in, to come in'),
        F('interdit', 'interdit / interdite', 'forbidden'),
        F('attention', 'Attention !', 'Watch out!'),
        F('au-secours', 'Au secours !', 'Help! (emergency)'),
      ], [
        x('Vous pouvez ouvrir toutes les portes, mais pas cette petite porte.', 'You can open all the doors, but not this little door.'),
        x('Au secours ! Vous pouvez m’aider ?', 'Help! Can you help me?'),
      ], [
        fill(CHOOSE, 'Vous ＿ fermer la porte, s’il vous plaît ?', ['pouvez', 'peux', 'peuvent'], 'With vous: pouvez. It is a polite request.', 'Can you close the door, please?'),
        tf('Il est interdit d’entrer.', 'You may go in.', False, 'Interdit = forbidden.'),
        order('I must help my brother.', ['Je', 'dois', 'aider', 'mon frère.'], 'Devoir + infinitive.'),
        fill('You are talking to a friend. Complete the order.', '＿ ! C’est une belle histoire.', ['Écoute', 'Écoutes', 'Écouter'], 'With tu, an -er verb loses its s in an order: Écoute !', 'Listen! It’s a beautiful story.'),
      ]),
  ])])

write_level('DELFA1', ('DELF A1 : les contes de Perrault', 'DELF A1: Perrault’s fairy tales'), REGION, 'Loire Valley', 60,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('DELFA1', REGION, ('Le bal de Chambord', 'The ball at Chambord'))])
