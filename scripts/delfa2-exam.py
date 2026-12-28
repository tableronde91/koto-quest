# Banque de questions de l'examen blanc DELF A2 (content/exams/delfa2.json), au format de France Éducation international :
# compréhension de l'oral (20 questions), compréhension des écrits (20 questions) et production écrite (ici en format à choix :
# raconter une expérience, puis répondre à un message). La production orale n'est pas évaluée.
# 100 minutes (25 + 30 + 45), réussite à partir de 50 sur 100, avec au moins 20 % par épreuve.
# Dans chaque question, le premier choix est la bonne réponse (l'ordre est mélangé à chaque examen).
# Les documents et les questions sont en français, les corrections en anglais (voir fr_common.py).
# Usage : python3 scripts/delfa2-exam.py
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
O1 = PART('o-annonces', 'listening', 'Oral — Exercice 1', ('Annonces et répondeurs', 'Announcements and recorded messages'), 'Vous entendez une annonce ou un message enregistré. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('N|Votre attention, s’il vous plaît. Le TGV à destination de Rennes partira avec vingt-cinq minutes de retard. Nous vous prions de nous excuser.', 'Que se passe-t-il ?', ['Le train est en retard', 'Le train est annulé', 'Le train change de quai']),
  LQ('N|Bonjour et bienvenue au cinéma Le Labyrinthe. Pour réserver vos places, tapez un. Pour connaître les horaires, tapez deux.', 'Vous voulez savoir à quelle heure commence le film. Que faites-vous ?', ['Je tape 2', 'Je tape 1', 'Je rappelle demain']),
  LQ('N|Chers visiteurs, à cause de la pluie, le spectacle dans les jardins aura lieu à l’intérieur du château, dans la galerie.', 'Où aura lieu le spectacle ?', ['Dans la galerie', 'Dans les jardins', 'Devant la grille']),
  LQ('N|Dans notre magasin, cette semaine seulement, pour deux pantalons achetés, le troisième est gratuit !', 'Pour avoir un pantalon gratuit, il faut…', ['en acheter deux', 'en acheter trois', 'venir la semaine prochaine']),
  LQ('N|Vous êtes bien au cabinet du docteur Lambert. Nous sommes fermés jusqu’à lundi. En cas d’urgence, appelez le quinze.', 'Quand le cabinet ouvrira-t-il ?', ['Lundi', 'Aujourd’hui', 'Le quinze']),
  LQ('N|Mesdames et messieurs, la bibliothèque fermera ses portes dans dix minutes. Merci de rapporter vos livres à l’accueil.', 'Que faut-il faire ?', ['Rapporter les livres à l’accueil', 'Attendre dix minutes dehors', 'Choisir un autre livre']),
  LQ('N|Demain, il fera beau sur toute la moitié sud. Dans le nord, il y aura des nuages et un peu de vent, mais il ne pleuvra pas.', 'Quel temps fera-t-il demain dans le nord ?', ['Il y aura des nuages', 'Il pleuvra', 'Il fera très beau']),
  LQ('N|Suite à un problème technique, la ligne trois du métro ne fonctionne plus entre Opéra et République. Des bus gratuits remplacent les métros.', 'Entre Opéra et République, on peut prendre…', ['un bus', 'le métro', 'un taxi gratuit']),
  LQ('N|Bienvenue au musée. Les photos sont autorisées, mais sans flash. Les sacs doivent rester au vestiaire.', 'Dans ce musée, on peut…', ['prendre des photos sans flash', 'garder son sac', 'prendre des photos avec flash']),
], listening=True)

O2 = PART('o-radio', 'listening', 'Oral — Exercice 2', ('À la radio', 'On the radio'), 'Vous entendez une information à la radio. Écoutez et choisissez la bonne réponse.', 4, [
  LQ('F|Ce week-end à Versailles, c’est la fête de la musique ancienne ! Plus de trente concerts sont prévus, et tous sont gratuits pour les moins de dix-huit ans.', 'Pour qui les concerts sont-ils gratuits ?', ['Pour les moins de 18 ans', 'Pour tout le monde', 'Pour les musiciens']),
  LQ('M|Une nouvelle piscine a ouvert hier à Nantes. Elle est plus grande que l’ancienne et l’eau y est chauffée par le soleil.', 'La nouvelle piscine est…', ['plus grande que l’ancienne', 'aussi grande que l’ancienne', 'fermée depuis hier']),
  LQ('F|Les Français lisent moins de journaux en papier qu’il y a dix ans, mais ils les lisent plus souvent sur leur téléphone.', 'Selon la journaliste, les Français…', ['lisent le journal sur leur téléphone', 'ne lisent plus le journal', 'achètent plus de journaux en papier']),
  LQ('M|Notre recette du jour est très simple : il faut trois pommes, un peu de sucre et du beurre. On la prépare en dix minutes !', 'La recette est…', ['rapide', 'difficile', 'chère']),
  LQ('F|Le petit village de Montbel cherche un boulanger. L’ancien est parti à la retraite en mars, et les habitants doivent faire quinze kilomètres pour acheter leur pain.', 'Pourquoi les habitants vont-ils loin pour acheter du pain ?', ['Il n’y a plus de boulanger', 'La boulangerie est trop chère', 'Le pain du village est mauvais']),
  LQ('M|Le musicien Karim Benali a raconté son enfance ce matin : il n’avait pas de piano, alors il jouait sur une table !', 'Quand il était enfant, Karim Benali…', ['n’avait pas de piano', 'détestait la musique', 'vendait des tables']),
  LQ('F|À partir du premier septembre, les bus de la ville seront gratuits le samedi et le dimanche.', 'Quand les bus seront-ils gratuits ?', ['Le week-end', 'Tous les jours', 'Seulement le 1er septembre']),
], listening=True)

O3 = PART('o-messages', 'listening', 'Oral — Exercice 3', ('Messages de proches et de collègues', 'Messages from friends and colleagues'), 'Vous entendez un message sur votre répondeur. Écoutez et choisissez la bonne réponse.', 5, [
  LQ('F|Salut, c’est Nina. J’ai oublié mon livre d’anglais chez toi hier soir. J’en ai besoin demain. Tu peux me l’apporter au lycée ? Merci !', 'Que demande Nina ?', ['De lui apporter son livre', 'De lui prêter un livre', 'De venir chez elle ce soir']),
  LQ('M|Bonjour, c’est Marc, du bureau. La réunion n’est plus à dix heures mais à quatorze heures, dans la même salle. À tout à l’heure !', 'Qu’est-ce qui a changé ?', ['L’heure de la réunion', 'La salle de la réunion', 'Le jour de la réunion']),
  LQ('F|Coucou, c’est mamie ! Je suis bien arrivée. Le voyage a été long parce que j’ai raté ma correspondance, mais tout va bien. Je t’embrasse.', 'Pourquoi le voyage a-t-il été long ?', ['Elle a raté un train', 'Elle a perdu sa valise', 'Elle a été malade']),
  LQ('M|Bonjour, ici le garage Dupuis. Votre voiture est réparée. Vous pouvez venir la chercher avant dix-neuf heures. Ça fait cent quatre-vingts euros.', 'Que doit-on faire ?', ['Aller chercher la voiture', 'Apporter la voiture au garage', 'Appeler avant 19 heures']),
  LQ('F|Salut Hugo, c’est Inès. Finalement, on ne va pas au restaurant, il est complet. On mange chez moi, et toi, tu apportes le dessert, d’accord ?', 'Que doit apporter Hugo ?', ['Le dessert', 'Les boissons', 'Le repas']),
  LQ('M|Bonjour madame, vous avez répondu à notre annonce. Nous aimerions vous rencontrer jeudi à onze heures pour un entretien. Pourriez-vous nous rappeler ?', 'Pourquoi cet homme appelle-t-il ?', ['Pour proposer un entretien', 'Pour vendre un appartement', 'Pour annuler un rendez-vous']),
  LQ('F|C’est Sophie. Je suis en train de faire les courses. Est-ce qu’il reste du lait à la maison ? Rappelle-moi vite !', 'Que veut savoir Sophie ?', ['S’il y a encore du lait', 'S’il faut faire du thé', 'Où est le supermarché']),
  LQ('M|Salut ! Je viens de trouver un appartement ! Il est moins grand que l’ancien, mais il est beaucoup plus clair. Tu m’aides à déménager samedi ?', 'Comment est le nouvel appartement ?', ['Plus clair que l’ancien', 'Plus grand que l’ancien', 'Aussi grand que l’ancien']),
], listening=True)

O4 = PART('o-dialogues', 'listening', 'Oral — Exercice 4', ('Conversations', 'Conversations'), 'Vous entendez une conversation. Écoutez et choisissez la bonne réponse.', 5, [
  LQ('F|Alors, tes vacances en Bretagne ?\nM|Il a plu tous les jours, mais on a visité plein de musées. Finalement, c’était super !', 'Qu’est-ce que l’homme pense de ses vacances ?', ['Il est content', 'Il est déçu', 'Il est malade']),
  LQ('M|Tu as déjà vu ce film ?\nF|Oui, la semaine dernière. L’histoire est intéressante, mais il est beaucoup trop long.', 'Selon la femme, le film est…', ['trop long', 'trop court', 'sans intérêt']),
  LQ('F|Je me sens mal depuis ce matin.\nM|Tu as de la fièvre ? Tu devrais rentrer chez toi.\nF|Tu as raison, je vais partir.', 'Que va faire la femme ?', ['Rentrer chez elle', 'Rester au travail', 'Aller à une réunion']),
  LQ('M|Bonjour, je voudrais échanger cette chemise : elle est trop petite.\nF|Bien sûr. Vous avez le ticket ?\nM|Oui, le voici.', 'Pourquoi l’homme est-il au magasin ?', ['Pour changer une chemise', 'Pour acheter un ticket', 'Pour vendre une chemise']),
  LQ('F|Tu viens au concert avec nous vendredi ?\nM|J’aimerais bien, mais j’ai un examen samedi matin.\nF|Dommage ! Bon courage !', 'Pourquoi l’homme refuse-t-il ?', ['Il a un examen', 'Il n’aime pas la musique', 'Il travaille vendredi']),
  LQ('M|Excusez-moi, il y a un problème dans ma chambre : la douche ne marche pas.\nF|Je suis désolée, monsieur. Je vous donne une autre chambre.', 'Où se passe cette conversation ?', ['À l’hôtel', 'À l’hôpital', 'Au restaurant']),
  LQ('F|Avant, tu habitais où ?\nM|À Lyon. J’y suis resté cinq ans, et puis j’ai trouvé un travail ici.', 'Pourquoi l’homme a-t-il quitté Lyon ?', ['Pour son travail', 'Pour ses études', 'Pour sa famille']),
  LQ('M|On prend la voiture ou le train ?\nF|Le train est plus cher, mais on arrivera plus vite.\nM|D’accord, alors je réserve les billets.', 'Comment vont-ils voyager ?', ['En train', 'En voiture', 'En avion']),
  LQ('F|C’est toi, le petit garçon sur la photo ?\nM|Non, c’est mon frère. Moi, je suis celui qui porte un chapeau.', 'Sur la photo, l’homme…', ['porte un chapeau', 'est à côté de sa sœur', 'n’est pas là']),
], listening=True)

# ═════════════════════════ Compréhension des écrits ═════════════════════════
ADS = ('ACTIVITÉS DU SAMEDI À VERSAILLES\n\nA. ATELIER CUISINE — Apprenez à faire un vrai dessert français. 25 €, tout est fourni.\n'
       'B. VISITE DU POTAGER DU ROI — Découvrez les fruits et légumes anciens avec un jardinier.\n'
       'C. TOUR EN BATEAU — Une heure sur le Grand Canal. À partir de 6 ans.\n'
       'D. COURS DE DANSE ANCIENNE — Dansez comme à la cour de Louis XIV. Débutants bienvenus.\n'
       'E. CONTES EN PLEIN AIR — Pour les enfants de 3 à 5 ans, avec leurs parents. Gratuit.\n'
       'F. VISITE DE NUIT — Le château à la lumière des bougies, de 21 h à 23 h.')
E1 = PART('e-choisir', 'reading', 'Écrits — Exercice 1', ('Choisir une activité', 'Choosing an activity'), 'Quelle activité convient à chaque personne ? Lisez les annonces et choisissez.', 5, [
  RP(ADS, 'Paul adore préparer des gâteaux.', ['Annonce A', 'Annonce B', 'Annonce D', 'Annonce F'], 'Un dessert, atelier cuisine: ad A.'),
  RP(ADS, 'Léa s’intéresse aux plantes.', ['Annonce B', 'Annonce A', 'Annonce C', 'Annonce E'], 'Fruits, légumes and a jardinier: ad B.'),
  RP(ADS, 'Karim veut faire une promenade sur l’eau avec son fils de huit ans.', ['Annonce C', 'Annonce E', 'Annonce B', 'Annonce D'], 'A boat trip, from age 6: ad C.'),
  RP(ADS, 'Julie aime bouger en musique, mais elle n’a jamais pris de cours.', ['Annonce D', 'Annonce F', 'Annonce A', 'Annonce E'], 'Débutants bienvenus = beginners welcome: ad D.'),
  RP(ADS, 'Madame Roy cherche une activité gratuite pour sa petite-fille de quatre ans.', ['Annonce E', 'Annonce C', 'Annonce A', 'Annonce B'], 'Ages 3 to 5, free: ad E.'),
  RP(ADS, 'Tom travaille toute la journée ; il est libre après 20 heures.', ['Annonce F', 'Annonce D', 'Annonce C', 'Annonce B'], 'The night visit starts at 9 pm: ad F.'),
])

MAIL = ('De : Camille\nÀ : Sam\nObjet : Des nouvelles !\n\nSalut Sam,\nÇa y est, j’ai déménagé ! J’habite maintenant à Versailles, dans un petit appartement au quatrième étage. Il n’y a pas d’ascenseur, mais je vois le parc de ma fenêtre. '
        'Mes voisins sont sympas : la dame du troisième m’a apporté un gâteau le premier jour ! Le seul problème, c’est le bruit : il y a une école juste à côté.\n'
        'J’ai commencé mon nouveau travail lundi dernier. Je suis guide au château. Avant, je travaillais dans un bureau et je m’ennuyais ; maintenant, je rencontre des gens du monde entier.\n'
        'Tu viens me voir en mai ? Tu pourras dormir dans le salon. Si tu viens avant le 15, je te ferai visiter les jardins gratuitement.\nBises,\nCamille')
E2 = PART('e-courriel', 'reading', 'Écrits — Exercice 2', ('Le courriel d’une amie', 'An email from a friend'), 'Vous recevez ce courriel. Lisez et choisissez la bonne réponse.', 5, [
  RP(MAIL, 'Pourquoi Camille écrit-elle à Sam ?', ['Pour donner des nouvelles', 'Pour vendre son appartement', 'Pour s’excuser']),
  RP(MAIL, 'Quel est l’avantage de l’appartement ?', ['Il a une vue sur le parc', 'Il a un ascenseur', 'Il est très calme']),
  RP(MAIL, 'Qu’a fait la voisine du troisième étage ?', ['Elle a offert un gâteau', 'Elle a fait du bruit', 'Elle a prêté une clé']),
  RP(MAIL, 'De quoi Camille se plaint-elle ?', ['Du bruit', 'Du loyer', 'De ses voisins'], 'Le seul problème, c’est le bruit: there is a school next door.'),
  RP(MAIL, 'Que faisait Camille avant ?', ['Elle travaillait dans un bureau', 'Elle était guide', 'Elle était professeure']),
  RP(MAIL, 'Que pense Camille de son nouveau travail ?', ['Il est plus intéressant que l’ancien', 'Il est moins intéressant que l’ancien', 'Il est ennuyeux'], 'She used to be bored; now she meets people from all over the world.'),
  RP(MAIL, 'Où Sam dormira-t-il ?', ['Dans le salon', 'À l’hôtel', 'Chez la voisine']),
  RP(MAIL, 'La visite des jardins sera gratuite si Sam vient…', ['avant le 15 mai', 'après le 15 mai', 'en juin']),
])

REGLES = ('RÉSIDENCE DU GRAND CANAL — RÈGLES DE L’IMMEUBLE\n\n1. Il est interdit de faire du bruit après 22 heures.\n2. Les vélos doivent être rangés dans le garage, pas dans l’entrée.\n3. Les animaux sont acceptés, mais ils ne peuvent pas aller seuls dans le jardin.\n'
          '4. Les poubelles sortent le mardi et le vendredi soir.\n5. Si l’ascenseur est en panne, appelez le gardien au 01 39 00 00 00.\n6. Pour une fête, prévenez vos voisins trois jours avant.')
E3 = PART('e-regles', 'reading', 'Écrits — Exercice 3', ('Un règlement : vrai ou faux', 'House rules: true or false'), 'Lisez le règlement. La phrase est-elle vraie ou fausse ?', 5, [
  RP(REGLES, 'On peut écouter de la musique forte à 23 heures.', F_, 'Rule 1: no noise after 10 pm.'),
  RP(REGLES, 'Il ne faut pas laisser son vélo dans l’entrée.', V, 'Rule 2: bikes go in the garage.'),
  RP(REGLES, 'On n’a pas le droit d’avoir un chien.', F_, 'Rule 3: pets are accepted.'),
  RP(REGLES, 'Un chat ne peut pas se promener seul dans le jardin.', V, 'Rule 3: animals may not go into the garden on their own.'),
  RP(REGLES, 'On sort les poubelles deux fois par semaine.', V, 'Rule 4: Tuesday and Friday evenings.'),
  RP(REGLES, 'Quand l’ascenseur ne marche pas, il faut le réparer soi-même.', F_, 'Rule 5: call the caretaker.'),
  RP(REGLES, 'Les fêtes sont interdites dans l’immeuble.', F_, 'Rule 6: they are allowed if you tell the neighbours three days before.'),
])

ARTICLE = ('UN LABYRINTHE DISPARU\n\nAu XVIIe siècle, il y avait dans les jardins de Versailles un labyrinthe extraordinaire. On y trouvait trente-neuf fontaines avec des animaux qui racontaient les fables d’Ésope. L’eau sortait de leur bouche : ils avaient l’air de parler !\n'
           'C’est Charles Perrault, l’auteur du Petit Chaperon rouge, qui a eu l’idée de ce jardin et qui en a écrit le guide. Le fils du roi Louis XIV y a appris à lire, dit-on, grâce aux petits textes placés devant chaque fontaine.\n'
           'Mais les fontaines coûtaient très cher. En 1778, le roi Louis XVI a décidé de détruire le labyrinthe et de le remplacer par un jardin plus simple. Aujourd’hui, on ne peut plus s’y perdre, mais on peut encore voir quelques animaux au musée.')
E4 = PART('e-article', 'reading', 'Écrits — Exercice 4', ('Un article', 'An article'), 'Lisez l’article et choisissez la bonne réponse.', 5, [
  RP(ARTICLE, 'Cet article parle…', ['d’un jardin qui n’existe plus', 'd’un nouveau musée', 'd’un film sur Louis XIV']),
  RP(ARTICLE, 'Que représentaient les fontaines ?', ['Des animaux', 'Des rois', 'Des enfants']),
  RP(ARTICLE, 'Pourquoi les animaux avaient-ils l’air de parler ?', ['L’eau sortait de leur bouche', 'Des acteurs étaient cachés', 'On entendait de la musique']),
  RP(ARTICLE, 'Quel a été le rôle de Charles Perrault ?', ['Il a eu l’idée du labyrinthe', 'Il a détruit le labyrinthe', 'Il a payé les fontaines']),
  RP(ARTICLE, 'Qu’est-ce qui était écrit devant les fontaines ?', ['De petits textes', 'Le prix de l’entrée', 'Le nom des visiteurs']),
  RP(ARTICLE, 'Pourquoi le labyrinthe a-t-il été détruit ?', ['Il coûtait trop cher', 'Il était trop petit', 'Un enfant s’y est perdu']),
  RP(ARTICLE, 'Aujourd’hui, où peut-on voir des animaux du labyrinthe ?', ['Au musée', 'Dans le labyrinthe', 'Nulle part'], 'On peut encore voir quelques animaux au musée.'),
])

# ═════════════════════════ Production écrite ═════════════════════════
P1 = PART('p-raconter', 'writing', 'Production écrite — Exercice 1', ('Raconter une expérience', 'Describing an experience'), 'Lisez la situation et choisissez le texte le mieux écrit.', 3, [
  RQ(['Samedi dernier, je suis allée à Versailles avec ma sœur. Il faisait beau. Nous avons visité le château, puis nous avons mangé dans le parc. C’était magnifique !',
      'Samedi dernier, j’ai allé à Versailles avec ma sœur. Il a fait beau. Nous avons visiter le château, puis nous mangeons dans le parc. C’est magnifique !',
      'Samedi prochain, j’irai à Versailles avec ma sœur. Il fera beau. Nous visiterons le château. Ce sera magnifique !'],
     'Vous racontez votre dernier week-end : où, avec qui, ce que vous avez fait et vos impressions.', 'The right text uses the passé composé for actions (je suis allée, nous avons visité) and the imparfait for the setting and feelings (il faisait beau, c’était). The third one is about the future.'),
  RQ(['Mon premier jour de travail s’est bien passé. Mes collègues étaient gentils et ils m’ont montré le bureau. À midi, on a déjeuné ensemble. J’étais un peu fatigué le soir, mais content.',
      'Mon premier jour de travail s’est bien passé. Mes collègues étaient gentil et ils m’a montré le bureau. À midi, on a déjeuner ensemble. J’étais un peu fatigué le soir, mais contente.',
      'Mon travail est un bureau. J’ai des collègues. Je mange à midi. Je suis fatigué.'],
     'Vous racontez votre premier jour dans une entreprise et vos impressions.', 'Agreements are right (gentils, ils m’ont) and the text tells what happened, in the past, with an impression at the end.'),
  RQ(['Quand j’étais enfant, je passais mes vacances chez mes grands-parents. Ils avaient une ferme et je donnais à manger aux poules. J’adorais ça, parce que j’étais libre toute la journée.',
      'Quand j’ai été enfant, je suis passé mes vacances chez mes grands-parents. Ils ont eu une ferme et je donne à manger aux poules. J’ai adoré ça, parce que j’ai été libre toute la journée.',
      'Quand j’étais enfant, je passerai mes vacances chez mes grands-parents. Ils auront une ferme.'],
     'Vous racontez un souvenir d’enfance : où, avec qui, ce que vous faisiez.', 'Habits and descriptions in the past need the imparfait: je passais, ils avaient, j’adorais.'),
  RQ(['Hier, j’ai perdu mon téléphone dans le bus. J’étais très inquiète. Heureusement, le chauffeur l’a trouvé et il m’a appelée le soir. Je lui ai offert des chocolats !',
      'Hier, j’ai perdu mon téléphone dans le bus. J’étais très inquiète. Heureusement, le chauffeur lui a trouvé et il a m’appelé le soir. Je l’ai offert des chocolats !',
      'Hier, téléphone perdu, bus. Chauffeur gentil. Chocolats.'],
     'Vous racontez une mésaventure qui s’est bien terminée.', 'Pronouns make the difference: il l’a trouvé (direct object), il m’a appelée, je lui ai offert (offrir à).'),
  RQ(['L’année dernière, j’ai commencé à apprendre le français. Au début, c’était difficile, surtout la prononciation. Maintenant, je comprends mieux et je peux parler avec mes voisins.',
      'L’année dernière, j’ai commencé apprendre le français. Au début, c’était difficile, surtout le prononciation. Maintenant, je comprends meilleur et je peux parle avec mes voisins.',
      'L’année prochaine, le français est difficile. Mes voisins parlent.'],
     'Vous racontez comment vous apprenez le français : les débuts, les difficultés, les progrès.', 'Commencer à + infinitive, la prononciation, je comprends mieux (adverb), je peux parler.'),
])
P2 = PART('p-repondre', 'writing', 'Production écrite — Exercice 2', ('Répondre à un message', 'Replying to a message'), 'Lisez le message reçu et choisissez la meilleure réponse.', 2, [
  RP('Bonjour,\nJe me marie le 12 juin ! Je t’invite à la fête, à la campagne. Tu viens ? Tu peux dormir chez mes parents.\nLucie',
     'Vous remerciez Lucie, vous acceptez et vous posez une question.', ['Chère Lucie, merci pour ton invitation et félicitations ! Je viendrai avec plaisir. Est-ce que je peux venir avec mon ami ? À bientôt, Sam',
      'Chère Lucie, merci pour ton invitation, mais je ne pourrai pas venir. À bientôt, Sam',
      'Chère Lucie, je me marie le 12 juin. Tu viendras avec plaisir ? Sam'], 'You must thank, accept and ask a question. Only the first answer does all three.'),
  RP('Salut !\nJe voudrais aller au cinéma samedi soir. Ça te dit ? Il y a un nouveau film policier à 20 h.\nAlex',
     'Vous refusez, vous expliquez pourquoi et vous proposez autre chose.', ['Salut Alex, merci, mais je ne peux pas samedi : je vais chez ma sœur. On pourrait y aller dimanche après-midi ? Bises, Inès',
      'Salut Alex, d’accord pour samedi soir ! On se retrouve devant le cinéma ? Bises, Inès',
      'Salut Alex, je n’aime pas samedi. Au revoir. Inès'], 'You must refuse, give a reason and suggest something else: on pourrait y aller dimanche.'),
  RP('Bonjour,\nVotre fils Léo n’était pas à l’école hier. Pourriez-vous nous expliquer son absence ?\nLa directrice',
     'Vous répondez à la directrice et vous vous excusez.', ['Madame la Directrice, Léo était malade hier : il avait de la fièvre. Je suis désolé de ne pas vous avoir prévenue. Il reviendra demain. Cordialement, M. Petit',
      'Salut ! Léo était malade, c’est tout. Bisous, M. Petit',
      'Madame la Directrice, Léo sera malade hier. Il a venu demain. Cordialement, M. Petit'], 'A formal message: Madame la Directrice… Cordialement, with a reason, an apology and correct tenses.'),
  RP('Coucou,\nJe viens passer trois jours dans ta ville la semaine prochaine. Qu’est-ce que tu me conseilles de visiter ?\nEmma',
     'Vous donnez des conseils à Emma.', ['Coucou Emma, super ! Tu devrais visiter le château, c’est le plus beau monument de la ville. S’il fait beau, on fera un tour en bateau ensemble. À bientôt !',
      'Coucou Emma, super ! Tu devrais visites le château, c’est le plus belle monument. S’il fera beau, on fait un tour en bateau. À bientôt !',
      'Coucou Emma, j’ai visité ta ville la semaine dernière. Merci pour tes conseils !'], 'Tu devrais + infinitive, le plus beau monument, si + present then the future.'),
])

PARTS = [O1, O2, O3, O4, E1, E2, E3, E4, P1, P2]
tot = {s: sum(p['count'] for p in PARTS if p['section'] == s) for s in ('listening', 'reading', 'writing')}
assert tot == {'listening': 20, 'reading': 20, 'writing': 5}, tot
bank = {
  'slug': 'delfa2', 'level': 'DELFA2', 'contentVersion': '2026.12.28',
  'notice': t(('Questions rédigées par Koto Quest au format du DELF A2 (France Éducation international : consignes et documents en français, réussite à 50 sur 100 avec au moins 5 sur 25 par épreuve). La production écrite se fait ici en format à choix, et la production orale n’est pas évaluée. Ce n’est pas un sujet officiel.',
               'Questions written by Koto Quest in the format of the DELF A2 (France Éducation international: instructions and documents in French, pass from 50 out of 100 with at least 5 out of 25 in each test). The writing test is multiple choice here, and speaking is not assessed. This is not an official paper.')),
  'parts': PARTS,
}
json.dump(bank, open(os.path.join(ROOT, 'content/exams/delfa2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f"DELF A2 : {sum(len(p['questions']) for p in PARTS)} questions en banque ; examen de 20 + 20 + 5 questions")
