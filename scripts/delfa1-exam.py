# Banque de questions de l'examen blanc DELF A1 (content/exams/delfa1.json), au format de France Éducation international :
# compréhension de l'oral (20 questions), compréhension des écrits (20 questions) et production écrite (ici en format à choix :
# remplir un formulaire et choisir le message le mieux écrit). La production orale n'est pas évaluée.
# 80 minutes (20 + 30 + 30), réussite à partir de 50 sur 100, avec au moins 20 % par épreuve.
# Dans chaque question, le premier choix est la bonne réponse (l'ordre est mélangé à chaque examen).
# Les documents et les questions sont en français, les corrections en anglais (voir fr_common.py).
# Usage : python3 scripts/delfa1-exam.py
from fr_common import *
WHO = {'N': 'Narrator', 'M': 'Man', 'F': 'Woman'}

def RQ(choices, text, expl=None, passage=None):
    q = {'choices': [vb(c) for c in choices], 'answer': vb(choices[0]), 'explanation': vb(expl or f'Answer: {choices[0]}'), 'text': vb('★ ' + text)}
    if passage: q['passage'] = vb(passage)
    return q

def LQ(audio, question, choices):
    lines = [l.strip() for l in audio.strip().split('\n')]
    for l in lines:
        assert l[1] == '|' and l[0] in WHO, l
    q = RQ(choices, question, 'Transcript: ' + ' / '.join(f'{WHO[l[0]]}: {l[2:]}' for l in lines))
    q['audio'] = '\n'.join(lines)
    return q

def RP(passage, question, choices, expl=None):
    return RQ(choices, question, expl, passage)

V, F_ = ['Vrai', 'Faux'], ['Faux', 'Vrai']

def PART(id, section, jpTitle, title, prompt, count, questions, listening=False):
    for q in questions:
        assert 2 <= len(set(q['choices'])) == len(q['choices']) <= 4, q
    assert len(questions) >= count, id
    p = {'id': id, 'section': section, 'jpTitle': vb(jpTitle), 'title': t(title), 'prompt': vb(prompt), 'count': count, 'questions': questions}
    if listening: p['listening'] = True
    return p

# ═════════════════════════ Compréhension de l'oral ═════════════════════════
O1 = PART('o-annonces', 'listening', 'Oral — Exercice 1', ('Annonces au public', 'Public announcements'), 'Vous entendez une annonce. Écoutez et choisissez la bonne réponse.', 5, [
  LQ('N|Mesdames et messieurs, le train pour Tours part à dix heures quinze, voie quatre.', 'Le train part de quelle voie ?', ['Voie 4', 'Voie 10', 'Voie 15']),
  LQ('N|Chers clients, votre magasin ferme dans quinze minutes. Merci et bonne soirée.', 'Le magasin ferme dans combien de temps ?', ['Quinze minutes', 'Cinq minutes', 'Une heure']),
  LQ('N|Bienvenue au château de Chambord. La visite commence à onze heures devant la grande porte.', 'Où commence la visite ?', ['Devant la grande porte', 'Dans le jardin', 'À la gare']),
  LQ('N|Votre attention, s’il vous plaît. Le bus numéro douze ne passe pas aujourd’hui. Prenez le bus numéro vingt.', 'Quel bus faut-il prendre ?', ['Le bus 20', 'Le bus 12', 'Le bus 2']),
  LQ('N|Aujourd’hui au marché, les pommes sont à deux euros le kilo.', 'Combien coûte un kilo de pommes ?', ['2 €', '10 €', '12 €']),
  LQ('N|Voici la météo de demain : il pleut le matin, et l’après-midi, il fait beau.', 'Quel temps fait-il demain matin ?', ['Il pleut', 'Il fait beau', 'Il neige']),
  LQ('N|Le petit Lucas, cinq ans, attend sa maman à l’accueil du magasin. Il porte un manteau rouge.', 'De quelle couleur est le manteau de Lucas ?', ['Rouge', 'Bleu', 'Noir']),
  LQ('N|La piscine est ouverte du mardi au dimanche. Elle est fermée le lundi.', 'Quel jour la piscine est-elle fermée ?', ['Le lundi', 'Le mardi', 'Le dimanche']),
], listening=True)

O2 = PART('o-messages', 'listening', 'Oral — Exercice 2', ('Messages téléphoniques', 'Phone messages'), 'Vous entendez un message sur votre téléphone. Écoutez et choisissez la bonne réponse.', 5, [
  LQ('F|Salut, c’est Julie ! Samedi, je fais une fête pour mon anniversaire. Tu viens ? C’est chez moi, à dix-neuf heures. Bisous !', 'Pourquoi Julie fait-elle une fête ?', ['Pour son anniversaire', 'Pour son mariage', 'Pour les vacances']),
  LQ('M|Bonjour, ici le cabinet du docteur Morel. Votre rendez-vous est jeudi à neuf heures trente. Au revoir.', 'Quand est le rendez-vous ?', ['Jeudi à 9 h 30', 'Mardi à 9 h 30', 'Jeudi à 19 h']),
  LQ('F|Bonsoir, c’est maman. Je suis au travail. Achète du pain et des œufs, s’il te plaît. À ce soir !', 'Que faut-il acheter ?', ['Du pain et des œufs', 'Du pain et du lait', 'De la viande et des œufs']),
  LQ('M|Salut Karim, c’est Hugo. Je suis malade, je ne peux pas jouer au football ce soir. Désolé !', 'Pourquoi Hugo ne vient-il pas ?', ['Il est malade', 'Il travaille', 'Il est en vacances']),
  LQ('F|Bonjour, c’est la librairie du Château. Votre livre est arrivé. Nous sommes ouverts jusqu’à dix-huit heures.', 'Qu’est-ce qui est arrivé ?', ['Un livre', 'Un billet', 'Un manteau']),
  LQ('M|Bonjour madame, votre numéro de chambre est le quarante-deux, au troisième étage.', 'Quel est le numéro de la chambre ?', ['42', '32', '43']),
  LQ('F|Coucou, c’est Emma. Rendez-vous demain à midi devant le musée. On mange au restaurant et après on visite l’exposition.', 'Où est le rendez-vous ?', ['Devant le musée', 'Au restaurant', 'Chez Emma']),
  LQ('M|Bonjour, c’est Paul, votre voisin. J’ai vos clés chez moi. Je suis à la maison ce soir.', 'Qu’est-ce que Paul a chez lui ?', ['Des clés', 'Un chat', 'Un vélo']),
], listening=True)

O3 = PART('o-dialogues', 'listening', 'Oral — Exercice 3', ('Dialogues courts', 'Short dialogues'), 'Vous entendez un dialogue. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('F|Bonjour monsieur, vous désirez ?\nM|Un café et un croissant, s’il vous plaît.', 'Où sont ces personnes ?', ['Au café', 'À la gare', 'À la pharmacie']),
  LQ('M|Pardon madame, où est la poste ?\nF|Allez tout droit, puis tournez à gauche. C’est à côté de la banque.', 'Où est la poste ?', ['À côté de la banque', 'À côté de l’école', 'En face du marché']),
  LQ('F|C’est combien, cette robe ?\nM|Soixante-dix euros, madame.', 'Combien coûte la robe ?', ['70 €', '60 €', '17 €']),
  LQ('M|Tu habites où ?\nF|J’habite à Orléans, avec ma sœur.', 'Avec qui la femme habite-t-elle ?', ['Avec sa sœur', 'Avec ses parents', 'Avec une amie']),
  LQ('F|Vous avez quel âge ?\nM|J’ai vingt-trois ans. Je suis étudiant.', 'Quel âge a l’homme ?', ['23 ans', '33 ans', '20 ans']),
  LQ('M|Qu’est-ce que tu fais dimanche ?\nF|Je vais faire du vélo avec mes enfants.', 'Que va faire la femme dimanche ?', ['Du vélo', 'Du sport en salle', 'De la musique']),
  LQ('F|Bonjour docteur. J’ai mal à la tête et j’ai froid.\nM|D’accord. Prenez ce médicament et dormez bien.', 'Où la femme a-t-elle mal ?', ['À la tête', 'Au ventre', 'À la main']),
  LQ('M|Quelle heure est-il, s’il te plaît ?\nF|Il est cinq heures moins le quart.', 'Quelle heure est-il ?', ['4 h 45', '5 h 15', '5 h 45']),
  LQ('F|Tu veux de la viande ou du poisson ?\nM|Du poisson, s’il te plaît. Je ne mange pas de viande.', 'Que va manger l’homme ?', ['Du poisson', 'De la viande', 'Du fromage']),
  LQ('M|Un billet pour Paris, s’il vous plaît.\nF|Vous partez aujourd’hui ?\nM|Non, demain matin.', 'Quand l’homme part-il ?', ['Demain matin', 'Aujourd’hui', 'Demain soir']),
], listening=True)

O4 = PART('o-situations', 'listening', 'Oral — Exercice 4', ('Trouver la situation', 'Finding the situation'), 'Vous entendez une ou deux phrases. Quelle est la situation ?', 4, [
  LQ('F|Bonjour, je m’appelle Claire, et vous ?', 'Que fait cette personne ?', ['Elle se présente', 'Elle demande l’heure', 'Elle achète un billet']),
  LQ('M|L’addition, s’il vous plaît !', 'Que veut cette personne ?', ['Payer', 'Commander un plat', 'Partir en train']),
  LQ('F|Désolée, je ne peux pas venir samedi.', 'Que fait cette personne ?', ['Elle refuse une invitation', 'Elle accepte une invitation', 'Elle invite un ami']),
  LQ('M|Attention ! Il est interdit d’entrer ici.', 'Que dit cette personne ?', ['On ne peut pas entrer', 'On peut entrer', 'La porte est ouverte à tous']),
  LQ('F|Pardon monsieur, je cherche la rue Perrault.', 'Que fait cette personne ?', ['Elle demande son chemin', 'Elle demande un prix', 'Elle dit au revoir']),
  LQ('M|Merci pour cette soirée. Bonne nuit et à bientôt !', 'Que fait cette personne ?', ['Elle dit au revoir', 'Elle arrive à la fête', 'Elle commande un café']),
], listening=True)

# ═════════════════════════ Compréhension des écrits ═════════════════════════
MAIL = ('De : Lucie\nÀ : Thomas\nObjet : Week-end à Blois\n\nSalut Thomas,\nJe suis à Blois avec mon frère Paul. Notre hôtel est petit mais très beau, près du château. Le matin, nous visitons la ville à pied. '
        'L’après-midi, nous faisons du vélo au bord de la Loire. Il fait froid, mais il y a du soleil. J’adore le fromage d’ici ! Demain, nous allons visiter Chambord. Dimanche, nous rentrons à Paris en train.\nBises,\nLucie')
E1 = PART('e-courriel', 'reading', 'Écrits — Exercice 1', ('Un courriel d’amie', 'An email from a friend'), 'Vous recevez ce message. Lisez et choisissez la bonne réponse.', 5, [
  RP(MAIL, 'Lucie est à Blois avec…', ['son frère', 'sa mère', 'Thomas']),
  RP(MAIL, 'L’hôtel est…', ['près du château', 'loin du château', 'à côté de la gare']),
  RP(MAIL, 'Que fait Lucie l’après-midi ?', ['Du vélo', 'De la danse', 'Du football']),
  RP(MAIL, 'Quel temps fait-il à Blois ?', ['Il fait froid', 'Il fait chaud', 'Il pleut']),
  RP(MAIL, 'Lucie aime beaucoup…', ['le fromage', 'la viande', 'le poisson']),
  RP(MAIL, 'Comment Lucie rentre-t-elle à Paris ?', ['En train', 'En voiture', 'À vélo']),
  RP(MAIL, 'Quand Lucie va-t-elle visiter Chambord ?', ['Demain', 'Dimanche', 'Aujourd’hui']),
])

E2 = PART('e-annonces', 'reading', 'Écrits — Exercice 2', ('Petites annonces', 'Small ads'), 'Vous lisez une petite annonce. Choisissez la bonne réponse.', 5, [
  RP('À LOUER\nAppartement, deux pièces, cuisine et salle de bains. Troisième étage. Près de la gare. 550 € par mois.\nTél. : 02 47 33 21 60', 'L’appartement est…', ['près de la gare', 'loin de la gare', 'au premier étage']),
  RP('COURS DE GUITARE\nPour enfants et adultes, le mercredi et le samedi.\nLe premier cours est gratuit.', 'Combien coûte le premier cours ?', ['Il est gratuit', '10 €', '20 €']),
  RP('À VENDRE\nVélo de femme, bleu, comme neuf : 80 €.\nAppelez Nadia après 18 heures.', 'Quand peut-on appeler Nadia ?', ['Le soir', 'Le matin', 'À midi']),
  RP('LE CHAT BOTTÉ — Restaurant\nMenu du jour : 15 €\nEntrée + plat ou plat + dessert.\nFermé le dimanche soir et le lundi.', 'Quand le restaurant est-il fermé ?', ['Le lundi', 'Le mardi', 'Le samedi']),
  RP('CHERCHE vendeur ou vendeuse pour boulangerie.\nTravail le matin, de 6 h à 13 h.\nParler français et anglais.', 'Pour ce travail, il faut…', ['parler deux langues', 'travailler le soir', 'avoir une voiture']),
  RP('PETIT CHAT PERDU\nIl est noir et blanc, il a un an. Il s’appelle Figaro.\nTéléphonez à Marc : 06 45 12 30 22', 'Quel âge a le chat ?', ['Un an', 'Deux ans', 'Dix ans']),
  RP('GARDE D’ENFANTS\nÉtudiante, 21 ans, garde vos enfants le mercredi et le week-end.', 'Cette personne…', ['cherche un travail', 'cherche un appartement', 'vend un livre']),
])

E3 = PART('e-panneaux', 'reading', 'Écrits — Exercice 3', ('Panneaux et messages : vrai ou faux', 'Signs and messages: true or false'), 'Lisez le document. La phrase est-elle vraie ou fausse ?', 5, [
  RP('Au parc :\nIL EST INTERDIT DE JOUER AU BALLON.', 'On peut jouer au football dans ce parc.', F_, 'Interdit = forbidden: you may not play ball games here.'),
  RP('Sur la porte de la boulangerie :\nOUVERT DU MARDI AU SAMEDI, DE 7 H À 19 H 30.', 'La boulangerie est ouverte le mercredi.', V, 'Wednesday falls between Tuesday and Saturday.'),
  RP('À la gare :\nLe train de 14 h 10 pour Nantes part à 14 h 40.', 'Le train part à 14 h 10 aujourd’hui.', F_, 'The 14:10 train is late: it leaves at 14:40.'),
  RP('Sur la table de la cuisine :\nJe rentre à 21 heures. Il y a de la soupe et du fromage. Bon appétit ! Maman', 'Maman ne mange pas à la maison à 20 heures.', V, 'She comes home at 9 pm.'),
  RP('Au musée :\nGRATUIT POUR LES ENFANTS ET LES ÉTUDIANTS.', 'Une étudiante paie son billet.', F_, 'Gratuit = free of charge, for children and students.'),
  RP('À la bibliothèque :\nParlez doucement, s’il vous plaît. Téléphones interdits.', 'On ne peut pas téléphoner ici.', V, 'Téléphones interdits = no phones.'),
  RP('Dans un magasin :\nVêtements pour enfants : deuxième étage. Chaussures : premier étage.', 'Les chaussures sont au deuxième étage.', F_, 'Shoes are on the first floor, children’s clothes on the second.'),
  RP('Message de Léo :\nLe cours de français est jeudi, pas mercredi. À jeudi !', 'Le cours est jeudi.', V, 'Pas mercredi = not Wednesday.'),
])

PROG = ('PROGRAMME DU SAMEDI — CHÂTEAU D’USSÉ\n10 h : visite du château (8 €)\n12 h 30 : pique-nique dans le jardin\n14 h : contes pour les enfants (gratuit)\n16 h : cours de danse (5 €)\n20 h : grand bal. Portez une belle robe ou un beau costume !')
MENU = ('CAFÉ DE LA LOIRE\nCafé : 2 €\nThé : 3 €\nJus de pomme : 3,50 €\nSalade du jardin : 9 €\nSandwich au fromage : 6 €\nTarte aux pommes : 5 €\nOuvert tous les jours de 8 h à 20 h')
E4 = PART('e-programmes', 'reading', 'Écrits — Exercice 4', ('Programmes et menus', 'Programmes and menus'), 'Vous lisez ce document. Choisissez la bonne réponse.', 5, [
  RP(PROG, 'À quelle heure est la visite du château ?', ['À 10 h', 'À 14 h', 'À 16 h']),
  RP(PROG, 'Qu’est-ce qui est gratuit ?', ['Les contes', 'La visite', 'Le cours de danse']),
  RP(PROG, 'Où est le pique-nique ?', ['Dans le jardin', 'Dans la cuisine', 'Au restaurant']),
  RP(PROG, 'Qu’est-ce qu’il y a le soir ?', ['Un bal', 'Une visite', 'Un cours de cuisine']),
  RP(MENU, 'Vous avez soif et vous avez 3 €. Vous pouvez prendre…', ['un thé', 'un jus de pomme', 'une tarte'], 'A tea costs €3. The apple juice costs €3.50 and the tart €5.'),
  RP(MENU, 'Combien coûte le sandwich ?', ['6 €', '9 €', '5 €']),
  RP(MENU, 'Le café est ouvert…', ['tous les jours', 'le week-end', 'le soir après 20 h']),
  RP(MENU, 'Quel plat est avec du fromage ?', ['Le sandwich', 'La salade', 'La tarte']),
])

# ═════════════════════════ Production écrite ═════════════════════════
FORM = 'Vous vous appelez Anna Rossi. Vous avez 24 ans. Vous êtes italienne et vous habitez à Milan. Vous êtes étudiante. Vous voulez apprendre le français à Tours.\n\nÉCOLE DE LANGUES DE TOURS — FICHE D’INSCRIPTION'
P1 = PART('p-formulaire', 'writing', 'Production écrite — Exercice 1', ('Remplir un formulaire', 'Filling in a form'), 'Vous complétez le formulaire. Choisissez la bonne réponse.', 3, [
  RP(FORM, 'Nom :', ['Rossi', 'Anna', 'Milan', 'Étudiante'], 'Le nom is the surname. Anna is the prénom.'),
  RP(FORM, 'Prénom :', ['Anna', 'Rossi', 'Tours', 'Italienne'], 'Le prénom is the first name.'),
  RP(FORM, 'Âge :', ['24 ans', 'Vingt-quatre euros', 'Milan', 'Le 24'], 'You give an age with ans.'),
  RP(FORM, 'Nationalité :', ['Italienne', 'Italie', 'Italien', 'Milan'], 'Anna is a woman, so the feminine form is needed: italienne.'),
  RP(FORM, 'Profession :', ['Étudiante', 'Étudiant', 'Française', 'Tours'], 'Feminine form: étudiante.'),
  RP(FORM, 'Ville :', ['Milan', 'Italie', 'Rossi', 'Rue'], 'She lives in Milan. Italie is the country.'),
])
P2 = PART('p-message', 'writing', 'Production écrite — Exercice 2', ('Un message court', 'A short message'), 'Lisez la situation et choisissez le meilleur message.', 2, [
  RQ(['Chère Emma, samedi, c’est mon anniversaire. Tu veux venir chez moi à 19 heures ? On va manger et danser. Bises, Tom',
      'Chère Emma, samedi, c’est ma anniversaire. Tu veux viens chez moi à 19 heures ? On va mange et danse. Bises, Tom',
      'Emma. Samedi anniversaire 19 heures manger danser.',
      'Chère Emma, samedi, c’est ton anniversaire. Je ne veux pas venir. Au revoir, Tom'],
     'Vous invitez votre amie Emma à votre anniversaire (jour, heure, lieu, activités).', 'The right message uses mon anniversaire and infinitives after vouloir and aller: tu veux venir, on va manger.'),
  RQ(['Cher Paul, je suis à Tours avec ma famille. L’hôtel est très beau et il fait chaud. Demain, nous allons visiter un château. À bientôt, Sara',
      'Cher Paul, je suis à Tours avec mon famille. L’hôtel est très belle et il est chaud. Demain, nous allons visitons un château. À bientôt, Sara',
      'Paul : Tours, famille, hôtel, chaud, château.',
      'Cher Paul, tu es à Tours avec ta famille. Il fait froid et chaud. Demain, je m’appelle Sara.'],
     'Vous êtes en vacances. Vous écrivez une carte postale à Paul (lieu, personnes, temps, projet).', 'The right card says ma famille, un hôtel très beau, il fait chaud, nous allons visiter.'),
  RQ(['Bonjour madame, je m’appelle Hugo Leroy. Je voudrais une chambre pour deux personnes, du 10 au 12 juillet. Merci beaucoup. Hugo Leroy',
      'Bonjour madame, je m’appelle Hugo Leroy. Je voudrais un chambre pour deux personne, le 10 au 12 juillet. Merci beaucoup. Hugo Leroy',
      'Salut ! Je veux chambre. Merci.',
      'Bonjour madame, vous vous appelez Hugo Leroy. J’ai une chambre le 10 juillet. Au revoir.'],
     'Vous écrivez à un hôtel pour demander une chambre (nom, personnes, dates).', 'The right message is polite (je voudrais) and correct: une chambre, deux personnes, du 10 au 12.'),
  RQ(['Salut Léa, merci pour ton invitation ! Je suis désolé, je ne peux pas venir dimanche : je travaille. On se voit lundi ? Bises, Karim',
      'Salut Léa, merci pour ta invitation ! Je suis désolé, je ne peux pas viens dimanche : je travailler. Bises, Karim',
      'Léa : non dimanche. Travail.',
      'Salut Léa, je ne viens pas dimanche avec plaisir. Merci pour mon invitation !'],
     'Votre amie Léa vous invite dimanche. Vous refusez et vous proposez un autre jour.', 'Ton invitation (before a vowel), je ne peux pas venir (infinitive), je travaille.'),
])

PARTS = [O1, O2, O3, O4, E1, E2, E3, E4, P1, P2]
tot = {s: sum(p['count'] for p in PARTS if p['section'] == s) for s in ('listening', 'reading', 'writing')}
assert tot == {'listening': 20, 'reading': 20, 'writing': 5}, tot
bank = {
  'slug': 'delfa1', 'level': 'DELFA1', 'contentVersion': '2026.12.28',
  'notice': t(('Questions rédigées par Koto Quest au format du DELF A1 (France Éducation international : consignes et documents en français, réussite à 50 sur 100 avec au moins 5 sur 25 par épreuve). La production écrite se fait ici en format à choix, et la production orale n’est pas évaluée. Ce n’est pas un sujet officiel.',
               'Questions written by Koto Quest in the format of the DELF A1 (France Éducation international: instructions and documents in French, pass from 50 out of 100 with at least 5 out of 25 in each test). The writing test is multiple choice here, and speaking is not assessed. This is not an official paper.')),
  'parts': PARTS,
}
json.dump(bank, open(os.path.join(ROOT, 'content/exams/delfa1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f"DELF A1 : {sum(len(p['questions']) for p in PARTS)} questions en banque ; examen de 20 + 20 + 5 questions")
