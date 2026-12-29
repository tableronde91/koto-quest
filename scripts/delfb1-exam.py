# Banque de questions de l'examen blanc DELF B1 (content/exams/delfb1.json), au format de France Éducation international :
# compréhension de l'oral (20 questions), compréhension des écrits (20 questions) et production écrite (ici en format à choix :
# essai argumenté, puis lettre ou courriel). La production orale n'est pas évaluée.
# 115 minutes (25 + 45 + 45), réussite à partir de 50 sur 100, avec au moins 20 % par épreuve.
# Dans chaque question, le premier choix est la bonne réponse (l'ordre est mélangé à chaque examen).
# Les documents et les questions sont en français, les corrections en anglais (voir fr_common.py).
# Usage : python3 scripts/delfb1-exam.py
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
O1 = PART('o-conversations', 'listening', 'Oral — Exercice 1', ('Conversations de la vie quotidienne', 'Everyday conversations'), 'Vous entendez une conversation. Écoutez et choisissez la bonne réponse.', 8, [
  LQ('F|Tu as l’air épuisé, Karim. Tout va bien ?\nM|Pas vraiment. J’ai commencé un nouveau travail il y a deux semaines, et je passe trois heures par jour dans les transports.\nF|Trois heures ? À ta place, je demanderais à travailler chez moi un jour ou deux par semaine.\nM|J’y ai pensé, mais j’ai peur que ma directrice refuse.', 'Pourquoi Karim est-il fatigué ?', ['Il a de longs trajets', 'Il travaille la nuit', 'Il cherche un emploi']),
  LQ('F|Tu as parlé à ta directrice, finalement ?\nM|Oui ! Elle m’a dit qu’elle était d’accord pour un jour par semaine, mais seulement à partir du mois prochain.\nF|Tu vois, tu t’inquiétais pour rien !', 'Qu’a répondu la directrice ?', ['Elle accepte, mais plus tard', 'Elle refuse', 'Elle doit encore réfléchir']),
  LQ('M|Bonjour, je vous appelle parce que la machine à laver que vous m’avez livrée hier ne fonctionne pas.\nF|Je suis désolée, monsieur. Nous pouvons vous envoyer un technicien jeudi.\nM|Jeudi, je travaille. Je préférerais que vous me remboursiez.', 'Que demande l’homme ?', ['Un remboursement', 'La visite d’un technicien', 'Une nouvelle machine']),
  LQ('F|On m’a proposé un poste à Strasbourg. C’est mieux payé, mais je devrais quitter tous mes amis.\nM|Tu pourrais essayer pendant un an, non ?\nF|C’est exactement ce que m’a conseillé ma sœur. Je crois que je vais accepter.', 'Que va probablement faire la femme ?', ['Partir à Strasbourg', 'Rester dans sa ville', 'Travailler avec sa sœur']),
  LQ('M|Alors, ce film ? Tout le monde en parle !\nF|Écoute, les acteurs sont excellents, mais je m’attendais à mieux. L’histoire n’avance pas.\nM|Ah bon ? Moi, je l’ai trouvé passionnant du début à la fin.', 'Que pense la femme du film ?', ['Elle est un peu déçue', 'Elle l’a adoré', 'Elle ne l’a pas vu']),
  LQ('F|Tu n’étais pas à l’anniversaire de Léa samedi. Elle t’en veut un peu, tu sais.\nM|Je sais, j’aurais dû la prévenir. Mon train a été annulé et je n’avais plus de batterie.\nF|Appelle-la et explique-lui, elle comprendra.', 'Que reproche Léa à l’homme ?', ['De ne pas avoir prévenu', 'D’être arrivé en retard', 'D’avoir oublié un cadeau']),
  LQ('M|Je voudrais inscrire ma fille au cours de théâtre du mercredi.\nF|Il est complet, malheureusement. En revanche, il reste des places le samedi matin.\nM|Le samedi, elle a piscine… Vous pourriez la mettre sur la liste d’attente ?', 'Que souhaite finalement l’homme ?', ['Mettre sa fille sur la liste d’attente', 'Inscrire sa fille le samedi', 'Inscrire sa fille à la piscine']),
  LQ('F|Tu fais tes courses au marché, maintenant ?\nM|Oui, depuis six mois. Ce n’est pas moins cher, mais je sais d’où viennent les produits, et je jette beaucoup moins d’emballages.', 'Pourquoi l’homme va-t-il au marché ?', ['Pour savoir d’où viennent les produits', 'Pour dépenser moins', 'Pour rencontrer des gens']),
  LQ('M|Vous cherchez une chambre pour combien de temps ?\nF|Jusqu’en juin, le temps de finir mes études. Je ne fume pas et je suis plutôt calme.\nM|Parfait. La seule chose que je demande, c’est qu’on fasse le ménage chacun son tour.', 'Qu’est-ce qui est important pour l’homme ?', ['Partager le ménage', 'Louer à une étudiante', 'Louer pour un an']),
  LQ('F|Si on partait en train plutôt qu’en avion ? Ce serait plus écologique.\nM|Oui, mais il faudrait changer trois fois !\nF|Justement, on pourrait s’arrêter une nuit à Lyon et visiter la ville.\nM|Vu comme ça… pourquoi pas ?', 'Comment réagit l’homme à la fin ?', ['Il se laisse convaincre', 'Il refuse le train', 'Il se met en colère']),
], listening=True)

O2 = PART('o-radio', 'listening', 'Oral — Exercice 2', ('Émissions de radio', 'Radio programmes'), 'Vous entendez une émission de radio. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('F|Vous êtes boulanger, et pourtant, vous ne travaillez plus la nuit. Pourquoi ?\nM|Quand ma fille est née, je me suis aperçu que je ne la voyais jamais. Alors j’ai changé mes horaires : j’ouvre à dix heures. Au début, les clients étaient surpris, mais ils se sont habitués.', 'Pourquoi le boulanger a-t-il changé ses horaires ?', ['Pour voir sa fille', 'Pour avoir plus de clients', 'Pour dormir le matin']),
  LQ('F|Et vos ventes n’ont pas baissé ?\nM|Au contraire ! Bien que la boutique soit fermée le matin, je vends autant qu’avant, et je jette beaucoup moins de pain le soir.', 'Quelle est la conséquence du changement ?', ['Il y a moins de pain perdu', 'Les ventes ont baissé', 'La boutique ferme le soir']),
  LQ('F|Dans notre rubrique santé : faut-il vraiment boire deux litres d’eau par jour ? Le docteur Morel nous répond.\nM|En réalité, cela dépend de chacun. Une partie de l’eau se trouve déjà dans les fruits et les légumes. Le plus simple, c’est de boire dès qu’on a soif.', 'Que conseille le docteur Morel ?', ['De boire quand on a soif', 'De boire deux litres par jour', 'De manger moins de fruits']),
  LQ('M|À Rennes, une bibliothèque un peu particulière prête… des outils ! Perceuses, échelles, machines à coudre : on les emprunte pour une semaine, contre dix euros par an.\nF|L’idée vient d’un groupe de voisins qui en avaient assez d’acheter des objets utilisés une seule fois.', 'Qu’est-ce qu’on peut faire dans ce lieu ?', ['Emprunter des outils', 'Vendre des outils', 'Apprendre à réparer']),
  LQ('F|Vous avez traversé la France à pied avec un âne. Qu’est-ce qui a été le plus difficile ?\nM|Pas la fatigue, ni la pluie. C’était de m’arrêter ! Quand je suis arrivé, j’étais presque triste que ce soit fini.', 'Selon le voyageur, le plus difficile a été…', ['de finir le voyage', 'de marcher sous la pluie', 'de s’occuper de l’âne']),
  LQ('M|Selon une enquête publiée ce matin, six jeunes Français sur dix ont déjà fait du bénévolat. Leur première motivation n’est pas de trouver un emploi, mais de se sentir utiles.', 'Pourquoi la plupart de ces jeunes sont-ils bénévoles ?', ['Pour être utiles', 'Pour trouver un emploi', 'Pour gagner de l’argent']),
  LQ('F|Le château de Montclair était en ruine. Il a été acheté par vingt mille personnes, sur Internet, à partir de cinquante euros chacune.\nM|Et ces propriétaires viennent maintenant aider aux travaux pendant leurs vacances !', 'Qui a sauvé le château ?', ['Des milliers de particuliers', 'Un riche propriétaire', 'L’État']),
  LQ('M|Vous dites que le téléphone portable devrait être interdit à table ?\nF|Interdit, non. Je dis simplement que les familles qui le rangent pendant le repas se parlent davantage. Chacun doit trouver sa propre règle.', 'Quelle est l’opinion de la femme ?', ['Chaque famille doit décider', 'Il faut interdire le téléphone', 'Le téléphone aide à parler']),
  LQ('F|Notre invité a appris huit langues sans jamais prendre de cours. Votre secret ?\nM|Je n’ai pas de mémoire extraordinaire. Je chante ! En apprenant des chansons, on retient des phrases entières sans s’en apercevoir.', 'Comment l’invité apprend-il les langues ?', ['En chantant', 'En prenant des cours', 'En voyageant']),
], listening=True)

O3 = PART('o-reportages', 'listening', 'Oral — Exercice 3', ('Informations et reportages', 'News and reports'), 'Vous entendez une information ou un reportage. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('N|Les fêtes de Gayant commencent demain à Douai. Le géant, qui mesure plus de huit mètres, sera porté par six hommes à travers la ville. À cause de travaux, le défilé ne passera pas cette année devant la gare.', 'Qu’est-ce qui change cette année ?', ['Le parcours du défilé', 'La taille du géant', 'Le nombre de porteurs']),
  LQ('N|En Alsace, les cigognes avaient presque disparu dans les années soixante-dix. Aujourd’hui, grâce à un programme de protection, on en compte plusieurs centaines de couples. Certaines ne partent même plus en Afrique l’hiver.', 'Que dit-on des cigognes d’Alsace ?', ['Elles sont de nouveau nombreuses', 'Elles ont disparu', 'Elles partent toutes en hiver']),
  LQ('F|Face à la sécheresse, la mairie interdit d’arroser les jardins entre huit heures et vingt heures. Les agriculteurs ne sont pas concernés, mais on leur demande de faire des efforts.', 'Qui doit respecter l’interdiction ?', ['Les habitants qui ont un jardin', 'Les agriculteurs', 'Les employés de la mairie']),
  LQ('M|L’homme qui avait disparu mardi dans les Alpes a été retrouvé sain et sauf ce matin. Il s’était perdu en cherchant un raccourci et avait passé deux nuits dans une cabane.', 'Pourquoi l’homme s’était-il perdu ?', ['Il cherchait un chemin plus court', 'Il marchait la nuit', 'Il n’avait pas de carte']),
  LQ('F|Une fausse information circule depuis hier : non, la tour de l’Horloge ne sera pas détruite. La mairie a précisé qu’elle serait seulement fermée pendant six mois pour des réparations.', 'Que va-t-il se passer ?', ['La tour sera fermée pour travaux', 'La tour sera détruite', 'La tour ne changera pas']),
  LQ('M|Le prix des billets de train pour les moins de vingt-six ans va baisser de vingt pour cent dès janvier. En revanche, les réservations ne seront plus remboursées la veille du départ.', 'Quel est l’inconvénient de la nouvelle offre ?', ['On ne rembourse plus au dernier moment', 'Les billets coûtent plus cher', 'Elle ne concerne pas les jeunes']),
  LQ('F|Dans ce village de deux cents habitants, il n’y avait plus aucun commerce. Une ancienne institutrice a transformé un bus en épicerie. Elle passe trois fois par semaine et, dit-elle, on lui demande autant de nouvelles que de légumes.', 'Que fait cette femme ?', ['Elle vend des produits dans un bus', 'Elle donne des cours dans un bus', 'Elle conduit des touristes']),
  LQ('M|Le festival de contes de Lusignan attend dix mille visiteurs. Les organisateurs cherchent encore une trentaine de bénévoles, de préférence disponibles le soir, pour accueillir le public. Aucune expérience n’est nécessaire.', 'Pour devenir bénévole, il vaut mieux…', ['être libre le soir', 'avoir de l’expérience', 'savoir raconter des histoires']),
  LQ('F|Les cantines scolaires de la région proposeront désormais deux repas sans viande par semaine. Les parents y sont plutôt favorables ; les élèves, eux, attendent de goûter avant de se prononcer.', 'Quelle est la réaction des élèves ?', ['Ils veulent d’abord goûter', 'Ils sont contre', 'Ils sont enthousiastes']),
], listening=True)

# ═════════════════════════ Compréhension des écrits ═════════════════════════
SEJOURS = ('QUATRE SÉJOURS POUR LE MOIS DE JUIN\n\nA. LA BERGERIE (Lozère) — Séjour de cinq jours dans une ferme isolée. Randonnée chaque matin avec un guide, repas préparés avec les produits de la ferme. Pas de réseau téléphonique. Accès en voiture uniquement. 420 €.\n\n'
           'B. LE QUAI DES CONTES (Strasbourg) — Trois jours en centre-ville, à dix minutes de la gare. Visites guidées, spectacle le soir, petit déjeuner compris. Chiens acceptés. 390 €.\n\n'
           'C. LES EMBRUNS (Bretagne) — Une semaine au bord de la mer, cours de voile pour adultes et club pour les enfants de 4 à 12 ans. Gare à deux kilomètres, navette gratuite. 640 €.\n\n'
           'D. L’ATELIER DU SUD (Provence) — Quatre jours pour apprendre la cuisine provençale. Groupe de huit personnes au maximum. Cuisine végétarienne sur demande. Bus depuis Avignon. 510 €.')
E1 = PART('e-sejours', 'reading', 'Écrits — Exercice 1', ('Choisir un séjour', 'Choosing a holiday'), 'Quel séjour convient à chaque personne ? Lisez les annonces et choisissez.', 6, [
  RP(SEJOURS, 'Inès veut couper complètement avec son téléphone et marcher tous les jours. Elle a une voiture.', ['Séjour A', 'Séjour B', 'Séjour C', 'Séjour D'], 'No phone network, a hike every morning, access by car: A.'),
  RP(SEJOURS, 'Marc n’a que trois jours et il ne part jamais sans son chien.', ['Séjour B', 'Séjour A', 'Séjour D', 'Séjour C'], 'Three days, Chiens acceptés: B.'),
  RP(SEJOURS, 'Les Diallo cherchent une activité pour eux et une autre pour leur fille de six ans.', ['Séjour C', 'Séjour D', 'Séjour A', 'Séjour B'], 'Sailing for adults and a club for ages 4 to 12: C.'),
  RP(SEJOURS, 'Claire ne mange pas de viande et aimerait progresser en cuisine.', ['Séjour D', 'Séjour A', 'Séjour C', 'Séjour B'], 'A cookery course with vegetarian food on request: D.'),
  RP(SEJOURS, 'Tom préfère la ville et veut sortir le soir.', ['Séjour B', 'Séjour D', 'Séjour C', 'Séjour A'], 'City centre, a show in the evening: B.'),
  RP(SEJOURS, 'Nadia n’aime pas les grands groupes et voyage en bus.', ['Séjour D', 'Séjour C', 'Séjour B', 'Séjour A'], 'Eight people at most, bus from Avignon: D.'),
  RP(SEJOURS, 'Hugo voyage en train avec 700 € et veut rester une semaine entière.', ['Séjour C', 'Séjour B', 'Séjour D', 'Séjour A'], 'The only week-long stay, with a free shuttle from the station: C.'),
  RP(SEJOURS, 'Quel séjour ne peut-on pas faire sans voiture ?', ['Séjour A', 'Séjour B', 'Séjour C', 'Séjour D'], 'Accès en voiture uniquement = access by car only.'),
])

BETE = ('LA BÊTE QUI FIT VENDRE DES JOURNAUX\n\nÀ partir de l’été 1764, dans le Gévaudan, une région pauvre et montagneuse du centre de la France, des bergers et des enfants sont attaqués par un animal mystérieux. Les témoins ne sont pas d’accord : certains décrivent un loup énorme, d’autres un monstre à la queue de lion.\n\n'
        'L’affaire aurait pu rester locale. Mais le Courrier d’Avignon, un petit journal, raconte chaque attaque avec beaucoup de détails, parfois inventés. Les gazettes de Paris le copient, puis celles de l’étranger. Bientôt, toute l’Europe suit l’histoire comme un feuilleton. Pour la presse, qui avait peu de choses à raconter depuis la fin de la guerre, c’est une chance.\n\n'
        'Le roi Louis XV finit par envoyer son porte-arquebuse, François Antoine, qui tue un grand loup en septembre 1765. L’animal est montré à Versailles, et les journaux annoncent que tout est fini. Pourtant, les attaques recommencent quelques mois plus tard, mais on n’en parle presque plus : officiellement, la Bête est morte ! C’est un paysan de la région, Jean Chastel, qui abat le dernier animal en juin 1767.\n\n'
        'Aujourd’hui, la plupart des historiens pensent qu’il s’agissait de plusieurs loups. La Bête, elle, est devenue une vedette : elle a son musée, ses romans et ses films.')
E2 = PART('e-information', 'reading', 'Écrits — Exercice 2', ('Un article d’information', 'A news feature'), 'Lisez l’article et choisissez la bonne réponse.', 7, [
  RP(BETE, 'Quel est le sujet principal de l’article ?', ['Le rôle de la presse dans l’affaire de la Bête', 'La vie des bergers au XVIIIe siècle', 'La protection des loups aujourd’hui']),
  RP(BETE, 'Que dit-on des témoins ?', ['Leurs descriptions étaient différentes', 'Ils avaient tous vu un lion', 'Ils refusaient de parler']),
  RP(BETE, 'Comment le Courrier d’Avignon racontait-il les attaques ?', ['Avec des détails parfois faux', 'Avec beaucoup de prudence', 'Sans donner de détails']),
  RP(BETE, 'Pourquoi cette histoire était-elle une chance pour les journaux ?', ['Il y avait peu d’autres nouvelles', 'Ils étaient payés par le roi', 'Ils avaient trouvé la Bête']),
  RP(BETE, 'Que se passe-t-il après septembre 1765 ?', ['Les attaques reprennent, mais la presse en parle peu', 'Il n’y a plus jamais d’attaque', 'Le roi vient dans la région']),
  RP(BETE, 'Qui était Jean Chastel ?', ['Un habitant de la région', 'Un envoyé du roi', 'Un journaliste d’Avignon']),
  RP(BETE, 'Que pensent la plupart des historiens ?', ['Il y avait plusieurs loups', 'La Bête n’a jamais tué personne', 'C’était un lion échappé']),
  RP(BETE, 'Dans le texte, « une vedette » signifie…', ['une célébrité', 'un petit bateau', 'une victime'], 'The next words show it: a museum, novels and films. Une vedette = a star, a celebrity.'),
  RP(BETE, '« L’affaire aurait pu rester locale » : cela veut dire que…', ['l’affaire est devenue célèbre ailleurs', 'l’affaire est restée locale', 'personne ne connaît l’affaire'], 'The past conditional: it could have stayed local, but it did not.'),
])

OPINION = ('FAUT-IL SUPPRIMER LES DEVOIRS À LA MAISON ?\nPar Hélène Bastide, enseignante\n\nChaque soir, la même scène se répète dans des milliers de foyers : un enfant fatigué, un parent énervé et un cahier ouvert sur la table de la cuisine. Après vingt ans d’enseignement, je me demande si les devoirs sont vraiment utiles.\n\n'
           'Certes, ils apprennent aux élèves à s’organiser. Mais ils sont surtout injustes. L’enfant dont les parents ont fait des études reçoit de l’aide ; celui dont les parents rentrent tard ou parlent mal le français reste seul devant ses exercices. Au lieu de réduire les différences, l’école les augmente.\n\n'
           'Bien sûr, je ne propose pas que les élèves ne fassent plus rien. Lire une histoire, apprendre une poésie : tout le monde peut le faire. En revanche, les exercices écrits devraient être faits en classe, là où le professeur peut expliquer.\n\n'
           'Dans mon école, nous avons essayé pendant un an. Les parents avaient peur que le niveau baisse. Résultat : les notes n’ont pas changé, mais les enfants arrivent plus reposés le matin. Et les parents ? Ils m’ont avoué qu’ils avaient retrouvé leurs soirées.')
E3 = PART('e-opinion', 'reading', 'Écrits — Exercice 3', ('Un article d’opinion', 'An opinion piece'), 'Lisez l’article et choisissez la bonne réponse.', 7, [
  RP(OPINION, 'Quelle est la position d’Hélène Bastide ?', ['Elle est contre les devoirs écrits', 'Elle est pour tous les devoirs', 'Elle n’a pas d’opinion']),
  RP(OPINION, 'Quel avantage des devoirs reconnaît-elle ?', ['Ils apprennent à s’organiser', 'Ils améliorent les notes', 'Ils rapprochent les familles'], 'Certes, ils apprennent aux élèves à s’organiser: certes admits a point before a “but”.'),
  RP(OPINION, 'Pourquoi les devoirs sont-ils injustes, selon elle ?', ['Tous les enfants n’ont pas la même aide', 'Certains professeurs en donnent trop', 'Les exercices sont trop difficiles']),
  RP(OPINION, 'Quel travail à la maison accepte-t-elle ?', ['La lecture', 'Les exercices de calcul', 'Aucun travail']),
  RP(OPINION, 'Où les exercices écrits devraient-ils être faits ?', ['À l’école', 'À la maison', 'À la bibliothèque']),
  RP(OPINION, 'De quoi les parents avaient-ils peur ?', ['Que les enfants apprennent moins', 'Que les enfants dorment trop', 'Que l’école ferme']),
  RP(OPINION, 'Quel a été le résultat de l’essai ?', ['Les enfants sont moins fatigués', 'Les notes ont beaucoup baissé', 'Les parents se sont plaints']),
  RP(OPINION, 'Au début de l’article, l’ambiance du soir est…', ['tendue', 'joyeuse', 'calme'], 'A tired child, an irritated parent: the mood is tense.'),
  RP(OPINION, 'Hélène Bastide parle de ce sujet…', ['à partir de son expérience', 'à partir d’une enquête nationale', 'pour la première fois de sa vie'], 'Twenty years of teaching, and a one-year trial in her own school.'),
])

# ═════════════════════════ Production écrite ═════════════════════════
P1 = PART('p-essai', 'writing', 'Production écrite — Donner son point de vue', ('Donner son point de vue', 'Giving your point of view'), 'Lisez le sujet et choisissez le texte le mieux écrit.', 3, [
  RQ(['À mon avis, le télétravail est une bonne chose. D’une part, on perd moins de temps dans les transports. D’autre part, on peut mieux s’organiser. Cependant, il faut que les collègues se voient régulièrement. En conclusion, deux jours par semaine me semblent idéaux.',
      'À mon avis, le télétravail est une bonne chose. D’une part, on perd moins de temps dans les transports. D’autre part, on peut meilleur s’organiser. Cependant, il faut que les collègues se voyent régulièrement. En conclusion, deux jours par semaine me semble idéal.',
      'Le télétravail, c’est travailler. J’aime bien. Mon frère le fait aussi. Il a un chien. Voilà.'],
     '« Faut-il développer le travail à la maison ? » Vous donnez votre avis dans un forum.', 'The right text has a clear plan and correct forms: mieux s’organiser, il faut que… se voient, deux jours me semblent.'),
  RQ(['Je ne pense pas que les voitures doivent disparaître du centre-ville, mais je crois qu’il faudrait en réduire le nombre. Par exemple, on pourrait rendre les bus gratuits le week-end. Ainsi, l’air serait plus propre et les rues plus agréables.',
      'Je ne pense pas que les voitures doivent disparaître du centre-ville, mais je crois qu’il faudrait en réduire le nombre. Par exemple, on pourra rendre les bus gratuit le week-end. Ainsi, l’air soit plus propre et les rues plus agréable.',
      'Les voitures sont interdites. Les bus sont gratuits. L’air est propre. Merci.'],
     '« Faut-il interdire les voitures en centre-ville ? » Vous écrivez au journal de votre ville.', 'Ne pas penser que + subjunctive, il faudrait, on pourrait, l’air serait: the conditional suggests without ordering. Agreements: gratuits, agréables.'),
  RQ(['Bien que les réseaux sociaux soient pratiques, je m’en méfie. On y passe des heures sans s’en rendre compte, et tout ce qu’on y lit n’est pas vrai. C’est pourquoi je conseille de vérifier les informations avant de les partager.',
      'Bien que les réseaux sociaux sont pratiques, je me méfie. On passe des heures sans se rendre compte, et tout ce qui on lit n’est pas vrai. C’est pourquoi je conseille vérifier les informations avant les partager.',
      'Malgré les réseaux sociaux sont pratiques, je suis contre. Tout est faux. Il faut que on ne partage rien.'],
     '« Les réseaux sociaux : utiles ou dangereux ? » Vous participez au débat.', 'Bien que + subjunctive (soient), tout ce qu’on y lit, conseiller de, avant de les partager.'),
  RQ(['Selon moi, il est important que les jeunes apprennent une langue étrangère très tôt. En jouant et en chantant, un enfant retient mieux qu’un adulte. De plus, il découvre une autre culture. Pourtant, il n’est jamais trop tard : j’ai commencé le français à quarante ans !',
      'Selon moi, il est important que les jeunes apprendront une langue étrangère très tôt. En jouer et en chanter, un enfant retient mieux qu’un adulte. De plus, il découvre une autre culture. Pourtant, il n’est jamais trop tard : je commence le français à quarante ans !',
      'Les langues sont importantes. L’anglais est important. Le français est important. L’espagnol est important.'],
     '« À quel âge faut-il apprendre une langue étrangère ? » Vous répondez à un magazine.', 'Il est important que + subjunctive (apprennent), gérondif (en jouant, en chantant), a personal example and link words.'),
  RQ(['L’année où j’ai quitté mon pays, je ne connaissais personne ici. Un voisin que je n’avais jamais vu m’a invité à dîner. Ce soir-là, j’ai compris que j’étais chez moi. Si je ne l’avais pas rencontré, je serais peut-être reparti.',
      'L’année que j’ai quitté mon pays, je n’ai connu personne ici. Un voisin dont je n’ai jamais vu m’a invité à dîner. Ce soir-là, j’ai compris que je suis chez moi. Si je ne l’aurais pas rencontré, je serais peut-être reparti.',
      'Je quitte mon pays. Il y a un voisin. On dîne. C’est bien.'],
     'Vous racontez une rencontre qui a changé votre vie et vous expliquez pourquoi.', 'L’année où, que je n’avais jamais vu (pluperfect), si + plus-que-parfait: never si + conditional.'),
])
P2 = PART('p-lettre', 'writing', 'Production écrite — Lettre ou courriel', ('Écrire une lettre ou un courriel', 'Writing a letter or an email'), 'Lisez la situation et choisissez le meilleur texte.', 2, [
  RQ(['Madame, Monsieur, je me permets de vous écrire au sujet de mon séjour du 3 juin. La chambre que vous m’aviez réservée donnait sur la rue, alors que j’avais demandé une chambre calme. Je vous serais reconnaissante de me rembourser une nuit. Cordialement, A. Petit',
      'Salut ! La chambre était nulle et il y avait du bruit. Rendez-moi mon argent tout de suite. A. Petit',
      'Madame, Monsieur, je suis très contente de mon séjour du 3 juin. La chambre était calme. Je reviendrai avec plaisir. Cordialement, A. Petit'],
     'Votre chambre d’hôtel était bruyante. Vous écrivez à la direction pour vous plaindre.', 'A complaint must stay polite and precise: what you had asked for, what you got, what you want.'),
  RQ(['Madame, votre annonce a retenu mon attention. J’ai travaillé pendant deux ans dans une école, où je m’occupais d’enfants de six à dix ans. Je suis disponible à partir du 1er juillet. Je vous prie d’agréer, Madame, mes salutations distinguées.',
      'Madame, votre annonce a retenu mon attention. J’ai travaillé depuis deux ans dans une école, où je m’occupe des enfants. Je suis disponible à partir le 1er juillet. Bisous !',
      'Madame, je n’ai jamais travaillé et je n’aime pas les enfants, mais j’ai besoin d’argent. Répondez-moi vite.'],
     'Vous répondez à une annonce : un centre de vacances cherche des animateurs.', 'Pendant deux ans (finished), à partir du, and the formal closing Je vous prie d’agréer….'),
  RQ(['Chère Marion, je suis tellement contente que tu viennes vivre à Nantes ! Si tu veux, je t’aiderai à trouver un appartement. À ta place, je chercherais près du tramway : c’est pratique et moins cher. Dis-moi quand tu arrives. Je t’embrasse, Zoé',
      'Chère Marion, je suis tellement contente que tu viens vivre à Nantes ! Si tu voudras, je t’aide de trouver un appartement. À ta place, je cherche près du tramway. Dis-moi quand tu arrives. Je t’embrasse, Zoé',
      'Madame, votre arrivée à Nantes a retenu mon attention. Veuillez trouver un appartement. Cordialement, Zoé'],
     'Une amie va s’installer dans votre ville. Vous lui dites votre joie et vous lui donnez des conseils.', 'Contente que + subjunctive (tu viennes), si + present, à ta place + conditional, in a friendly tone.'),
  RQ(['Bonjour à tous, comme vous le savez, Paul prendra sa retraite vendredi. Pour le remercier, nous aimerions lui offrir un vélo. Ceux qui souhaitent participer peuvent me donner leur part avant jeudi. Surtout, ne lui en parlez pas : c’est une surprise ! Merci, Sarah',
      'Bonjour à tous, comme vous le savez, Paul prendra sa retraite vendredi. Pour lui remercier, nous aimerions l’offrir un vélo. Ceux que souhaitent participer peuvent me donner leur part avant jeudi. Surtout, ne parlez-lui-en pas ! Merci, Sarah',
      'Bonjour Paul, nous allons t’offrir un vélo vendredi, mais c’est une surprise. Merci, Sarah'],
     'Vous organisez un cadeau pour un collègue qui part. Vous écrivez à toute l’équipe.', 'Le remercier (direct), lui offrir (indirect), ceux qui, ne lui en parlez pas: pronouns make the difference. And do not tell Paul!'),
  RQ(['Monsieur le Maire, les habitants de la rue des Lilas s’inquiètent de la fermeture du parc. C’est le seul endroit où nos enfants peuvent jouer. Serait-il possible d’organiser une réunion afin d’en parler ? Dans l’attente de votre réponse, nous vous prions d’agréer nos salutations respectueuses.',
      'Monsieur le Maire, les habitants de la rue des Lilas s’inquiète de la fermeture du parc. C’est le seul endroit que nos enfants peuvent jouer. Est-il possible organiser une réunion afin que d’en parler ? À plus !',
      'Monsieur le Maire, on veut le parc. Sinon, on ne votera plus pour vous. Les habitants'],
     'La mairie veut fermer un parc. Vous écrivez au maire au nom des habitants.', 'L’endroit où, les habitants s’inquiètent, serait-il possible de, afin de: formal, polite and correct.'),
])

PARTS = [O1, O2, O3, E1, E2, E3, P1, P2]
tot = {s: sum(p['count'] for p in PARTS if p['section'] == s) for s in ('listening', 'reading', 'writing')}
assert tot == {'listening': 20, 'reading': 20, 'writing': 5}, tot
bank = {
  'slug': 'delfb1', 'level': 'DELFB1', 'contentVersion': '2026.12.29',
  'notice': t(('Questions rédigées par Koto Quest au format du DELF B1 (France Éducation international : consignes et documents en français, réussite à 50 sur 100 avec au moins 5 sur 25 par épreuve). La production écrite se fait ici en format à choix, et la production orale n’est pas évaluée. Ce n’est pas un sujet officiel.',
               'Questions written by Koto Quest in the format of the DELF B1 (France Éducation international: instructions and documents in French, pass from 50 out of 100 with at least 5 out of 25 in each test). The writing test is multiple choice here, and speaking is not assessed. This is not an official paper.')),
  'parts': PARTS,
}
json.dump(bank, open(os.path.join(ROOT, 'content/exams/delfb1.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f"DELF B1 : {sum(len(p['questions']) for p in PARTS)} questions en banque ; examen de 20 + 20 + 5 questions")
