# Banque de questions de l'examen blanc DELF B2 (content/exams/delfb2.json), au format de France Éducation international :
# compréhension de l'oral (20 questions), compréhension des écrits (20 questions) et production écrite (ici en format à choix :
# prise de position, puis lettre formelle). La production orale n'est pas évaluée.
# 150 minutes (30 + 60 + 60), réussite à partir de 50 sur 100, avec au moins 20 % par épreuve.
# Dans chaque question, le premier choix est la bonne réponse (l'ordre est mélangé à chaque examen).
# Les documents et les questions sont en français, les corrections en anglais (voir fr_common.py).
# Les documents, chiffres et personnes cités sont inventés, sauf l'article sur la Querelle des Anciens et des Modernes.
# Usage : python3 scripts/delfb2-exam.py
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

def PART(id, section, jpTitle, title, prompt, count, questions, listening=False):
    for q in questions:
        assert 2 <= len(set(q['choices'])) == len(q['choices']) <= 4, q
    assert len(questions) >= count, id
    p = {'id': id, 'section': section, 'jpTitle': vb(jpTitle), 'title': t(title), 'prompt': vb(prompt), 'count': count, 'questions': questions}
    if listening: p['listening'] = True
    return p

# ═════════════════════════ Compréhension de l'oral ═════════════════════════
O1 = PART('o-entretiens', 'listening', 'Oral — Exercice 1', ('Entretiens et débats', 'Interviews and debates'), 'Vous entendez un extrait d’entretien ou de débat. Écoutez et choisissez la bonne réponse.', 8, [
  LQ('F|Vous avez quitté un poste de directeur pour devenir menuisier. Vos proches ont dû être surpris…\nM|Surpris, oui, et même inquiets. On m’a demandé si je traversais une crise. En réalité, je n’ai rien fui du tout : je gagnais bien ma vie et j’aimais mon équipe. Simplement, je ne voyais jamais le résultat de mon travail. Aujourd’hui, quand je livre une table, je sais à quoi j’ai passé ma semaine.', 'Pourquoi cet homme a-t-il changé de métier ?', ['Il voulait voir le fruit de son travail', 'Il ne s’entendait plus avec son équipe', 'Il souhaitait gagner davantage']),
  LQ('F|Faut-il rendre les musées gratuits ? Vous êtes économiste, et vous n’êtes pas convaincu.\nM|L’intention est généreuse, mais regardons les chiffres. Quand un musée devient gratuit, les visiteurs sont plus nombreux, certes ; or ce sont surtout les mêmes personnes qui reviennent plus souvent. Si l’on veut toucher un nouveau public, mieux vaut financer des sorties scolaires et des transports.', 'Quel est l’argument principal de l’économiste ?', ['La gratuité n’attire guère de nouveaux publics', 'Les musées gratuits perdent des visiteurs', 'Les écoles visitent trop de musées']),
  LQ('M|Votre livre s’intitule « Éloge de la lenteur ». Vous êtes contre le progrès ?\nF|On me le demande à chaque fois ! Je prends l’avion, j’ai un téléphone et je n’ai aucune envie de retourner au Moyen Âge. Ce que je critique, c’est l’idée que tout ce qui va vite serait forcément meilleur.', 'Quelle est la position de l’autrice ?', ['Elle refuse de confondre vitesse et progrès', 'Elle regrette les temps anciens', 'Elle a renoncé à la technologie']),
  LQ('F|Le maire affirme que la fermeture de la rue aux voitures a relancé le commerce. Vous qui êtes libraire, vous confirmez ?\nM|Pour les cafés, c’est indéniable. Quant à moi, j’ai perdu des clients la première année. Cela dit, je ne reviendrais pas en arrière : on respire, on se parle, et les ventes finissent par remonter.', 'Que pense le libraire de la fermeture de la rue ?', ['Il y est favorable malgré des débuts difficiles', 'Il demande le retour des voitures', 'Il estime que le maire a menti']),
  LQ('M|On vous reproche d’avoir écrit sur votre propre famille.\nF|Ma sœur ne m’a pas parlé pendant six mois, c’est vrai. Si c’était à refaire, je lui ferais lire le manuscrit avant sa parution. Mais je n’en changerais pas une ligne.', 'Que regrette la romancière ?', ['De ne pas avoir prévenu sa sœur', 'D’avoir publié le livre', 'D’avoir inventé certains passages']),
  LQ('F|Docteur, les Français dorment en moyenne moins qu’il y a cinquante ans. La faute aux écrans ?\nM|Ils ont bon dos, les écrans ! Ils jouent un rôle, bien sûr, mais on oublie les trajets plus longs, le bruit et surtout les horaires décalés. Un tiers de mes patients travaillent tôt le matin ou tard le soir.', 'Selon le médecin, les écrans…', ['ne sont qu’une cause parmi d’autres', 'sont les principaux responsables', 'n’ont aucun effet sur le sommeil']),
  LQ('M|Vous dirigez une école où les élèves ne reçoivent pas de notes avant douze ans. Comment les parents réagissent-ils ?\nF|Au début, ils sont perdus : ils ont peur que leur enfant prenne du retard sans qu’ils le sachent. Nous les recevons donc tous les deux mois avec les travaux de l’élève. Au bout d’un an, rares sont ceux qui réclament des notes.', 'Comment l’école rassure-t-elle les parents ?', ['En les rencontrant régulièrement', 'En leur envoyant des notes secrètes', 'En organisant des examens']),
  LQ('F|Le tourisme rapporte de l’argent à votre île. De quoi vous plaignez-vous ?\nM|Je ne me plains pas des touristes, je me plains du calendrier. Quatre-vingts pour cent des visiteurs arrivent en juillet et en août. L’eau manque, les loyers flambent, et en novembre tout est fermé. Qu’ils viennent, mais qu’ils viennent toute l’année !', 'Que souhaite cet habitant ?', ['Que les visites soient mieux réparties', 'Que les touristes ne viennent plus', 'Que les loyers des touristes augmentent']),
  LQ('M|Le télétravail, vous y étiez opposée ?\nF|Farouchement. Je pensais que les équipes allaient se défaire. Deux ans plus tard, je dois admettre que je me suis trompée sur un point : les dossiers avancent. En revanche, les nouveaux, eux, peinent à trouver leur place. Nous leur demandons donc d’être présents les six premiers mois.', 'Quelle limite du télétravail la femme souligne-t-elle ?', ['L’intégration des nouveaux employés', 'La baisse de la qualité des dossiers', 'Le coût du matériel']),
  LQ('F|Traduire un poème, n’est-ce pas le trahir ?\nM|C’est une jolie formule, mais elle est paresseuse. Sans traducteurs, la plupart d’entre nous n’auraient jamais lu ni Homère ni les contes d’Andersen. Je préfère une perte partielle à une absence totale.', 'Que répond le traducteur ?', ['Une traduction imparfaite vaut mieux que rien', 'La poésie est impossible à traduire', 'Il faut lire les poèmes dans leur langue']),
], listening=True)

O2 = PART('o-exposes', 'listening', 'Oral — Exercice 2', ('Conférences et reportages', 'Talks and reports'), 'Vous entendez un extrait de conférence ou de reportage. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('F|On imagine souvent que les contes de fées ont été écrits pour les enfants. Il n’en est rien. À la fin du dix-septième siècle, c’est dans les salons parisiens, entre adultes cultivés, que des femmes comme Madame d’Aulnoy ou Mademoiselle Lhéritier les racontent et les publient. On y parle de mariage forcé, de pouvoir et d’argent, sous le masque du merveilleux.', 'Selon la conférencière, à qui s’adressaient d’abord ces contes ?', ['À des adultes instruits', 'Aux enfants des paysans', 'Aux élèves des écoles']),
  LQ('F|Pourquoi le merveilleux ? Parce qu’il protège. Critiquer un père ou un roi était risqué ; faire parler une chatte ou un oiseau l’était beaucoup moins.', 'À quoi servaient les personnages animaux ?', ['À critiquer sans danger', 'À faire rire les enfants', 'À enseigner la nature']),
  LQ('M|Les abeilles des villes se portent-elles mieux que celles des campagnes ? Pendant longtemps, on l’a cru, car elles y trouvent des fleurs variées et peu de pesticides. Mais l’installation de centaines de ruches sur les toits a eu un effet inattendu : la nourriture ne suffit plus, et les abeilles sauvages, moins connues, en font les frais.', 'Quel problème le reportage met-il en évidence ?', ['Trop de ruches nuisent aux abeilles sauvages', 'Les fleurs des villes sont empoisonnées', 'Les habitants détruisent les ruches']),
  LQ('F|Dans notre laboratoire, nous avons demandé à deux groupes de prendre des notes, l’un à la main, l’autre au clavier. Les seconds ont écrit davantage, mais ils ont moins bien répondu aux questions de compréhension. Notre hypothèse est la suivante : écrire à la main oblige à résumer, donc à réfléchir. Je précise que l’étude portait sur soixante personnes seulement ; il faudra la confirmer.', 'Que faut-il retenir de cette étude ?', ['Ses résultats sont intéressants mais à vérifier', 'Elle prouve que le clavier est inutile', 'Elle montre qu’il faut écrire davantage']),
  LQ('M|Le pain français a failli perdre son goût. Dans les années soixante, on a voulu produire plus vite, avec des pâtes qui reposaient à peine. Ce sont quelques boulangers têtus, soutenus par des consommateurs déçus, qui ont imposé le retour aux méthodes lentes. Depuis, une loi protège l’appellation « pain de tradition ».', 'Qu’est-ce qui a sauvé le goût du pain ?', ['Le retour à une fabrication plus lente', 'L’arrivée de nouvelles machines', 'La baisse du prix de la farine']),
  LQ('F|Contrairement à une idée reçue, les villes ne sont pas toujours plus polluantes que les campagnes. Par habitant, un citadin émet souvent moins de gaz carbonique : son logement est plus petit et il se déplace davantage en transports en commun. C’est la ville étalée, avec ses longues banlieues, qui pose problème.', 'Quelle forme de ville est critiquée ?', ['Celle qui s’étend sur de grandes distances', 'Celle dont les logements sont petits', 'Celle qui a beaucoup de transports en commun']),
  LQ('M|À Marseille, un collectif récupère les bateaux de plaisance abandonnés. Leur coque, faite de plastique et de fibre de verre, ne se recycle pas. L’équipe les découpe donc pour en faire des bancs, des abris de bus et même un petit théâtre. « On ne réglera pas le problème à nous seuls, reconnaît la fondatrice, mais on le rend visible. »', 'Que dit la fondatrice de son action ?', ['Elle est utile, mais ne suffit pas', 'Elle a réglé le problème', 'Elle coûte trop cher']),
  LQ('F|Un mot sur les langues régionales. Le breton, l’occitan ou l’alsacien ont reculé tout au long du vingtième siècle, notamment parce que l’école les interdisait. Aujourd’hui, des classes bilingues voient le jour. Leur succès est réel, mais une langue ne vit pas seulement à l’école : encore faut-il qu’on la parle à la maison et dans la rue.', 'Selon l’intervenante, que faut-il pour qu’une langue survive ?', ['Qu’on l’utilise au quotidien', 'Que l’école l’interdise', 'Qu’elle devienne obligatoire']),
  LQ('M|L’Observatoire de Paris, construit à partir de 1667 sur les plans de Claude Perrault, le frère du conteur, est le plus ancien encore en activité. Paradoxalement, on n’y observe plus guère le ciel : les lumières de la ville sont trop vives. On y travaille surtout sur la mesure du temps et l’histoire de l’astronomie.', 'Pourquoi observe-t-on peu le ciel à l’Observatoire de Paris ?', ['La ville est trop éclairée', 'Le bâtiment est en ruine', 'Les astronomes ont disparu']),
], listening=True)

O3 = PART('o-courts', 'listening', 'Oral — Exercice 3', ('Documents courts', 'Short recordings'), 'Vous entendez un document court. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('N|En raison d’un mouvement de grève, un train sur trois circulera demain entre Paris et Lille. Les voyageurs qui le souhaitent pourront reporter leur trajet sans frais, à condition d’en faire la demande avant ce soir minuit.', 'Que peuvent faire les voyageurs ?', ['Changer de date gratuitement', 'Se faire rembourser demain', 'Voyager gratuitement en bus']),
  LQ('F|Notre chroniqueur a passé une semaine sans plastique. Bilan ?\nM|J’ai dépensé vingt euros de plus, j’ai oublié mes bocaux deux fois, et j’ai découvert que mon épicier était un homme charmant. Je ne tiendrai pas un an, mais j’ai gardé quelques réflexes.', 'Quel est le bilan du chroniqueur ?', ['Contrasté : il gardera certaines habitudes', 'Négatif : il abandonne tout', 'Parfait : il va continuer un an']),
  LQ('F|Selon une enquête publiée ce matin, la moitié des moins de trente ans déclarent acheter leurs vêtements d’occasion. Attention toutefois : ils n’en achètent pas moins pour autant.', 'Que révèle l’enquête ?', ['Les jeunes achètent d’occasion, mais autant qu’avant', 'Les jeunes achètent beaucoup moins de vêtements', 'Les jeunes préfèrent les vêtements neufs']),
  LQ('M|Je vous appelle au sujet de l’appartement. Le propriétaire est prêt à baisser le loyer de cinquante euros, à moins que vous ne préfériez qu’il fasse repeindre le salon. Il faudrait qu’il connaisse votre choix d’ici vendredi.', 'Que doit faire la personne appelée ?', ['Choisir entre deux propositions', 'Repeindre le salon', 'Payer cinquante euros de plus']),
  LQ('F|Le tribunal a donné raison aux habitants : l’usine devra réduire le bruit la nuit. L’entreprise, qui conteste les mesures effectuées, a annoncé qu’elle ferait appel.', 'Comment l’entreprise réagit-elle ?', ['Elle conteste la décision', 'Elle accepte de fermer', 'Elle s’excuse auprès des habitants']),
  LQ('M|Madame, je comprends votre mécontentement. Je ne peux pas vous rembourser les billets, puisque le concert a bien eu lieu. En revanche, je peux vous offrir deux places pour le mois prochain.', 'Que propose l’employé ?', ['Un geste commercial', 'Un remboursement complet', 'Une lettre d’excuses']),
  LQ('F|Le prix du roman étranger a été attribué hier soir à un premier livre, tiré à huit cents exemplaires seulement. Son éditrice, qui l’avait publié contre l’avis de tous, n’a pas caché son émotion.', 'Qu’est-ce qui est surprenant dans ce prix ?', ['Le livre était presque inconnu', 'L’autrice a refusé le prix', 'L’éditrice n’aimait pas le livre']),
  LQ('N|Suite aux intempéries, l’accès au parc est interdit jusqu’à nouvel ordre. Les visites guidées sont maintenues, mais elles auront lieu à l’intérieur du château.', 'Que peut-on encore faire ?', ['Visiter le château avec un guide', 'Se promener dans le parc', 'Louer le château']),
  LQ('M|Tu as lu son article ?\nF|Oui. C’est brillant, drôle, bien écrit… et totalement faux. Il cite trois études dont aucune ne dit ce qu’il prétend.', 'Que reproche la femme à l’article ?', ['De déformer ses sources', 'D’être mal écrit', 'De manquer d’humour']),
], listening=True)

# ═════════════════════════ Compréhension des écrits ═════════════════════════
QUERELLE = ('QUAND LES MODERNES ONT OSÉ\n\nLe 27 janvier 1687, l’Académie française fête la guérison de Louis XIV. Charles Perrault y fait lire un poème, « Le Siècle de Louis le Grand », dans lequel il affirme que l’on peut comparer son époque, « sans craindre d’être injuste », à celle de l’empereur Auguste. L’Antiquité, dit-il en somme, est admirable, mais pas adorable. Le poète Nicolas Boileau, scandalisé, se lève et parle d’une honte pour l’Académie.\n\n'
            'Ainsi éclate au grand jour la Querelle des Anciens et des Modernes. Pour les Anciens, Homère et Virgile ont atteint la perfection : tout l’art consiste à les imiter. Pour les Modernes, les connaissances s’accumulent, si bien que les hommes d’aujourd’hui en savent davantage que leurs prédécesseurs ; pourquoi en irait-il autrement des arts ?\n\n'
            'On aurait tort de n’y voir qu’une dispute de spécialistes. Derrière la question littéraire se cachent des enjeux de pouvoir : qui décide de ce qui est beau ? Les savants, qui lisent le grec, ou le public des salons, où les femmes jouent un rôle essentiel ? En défendant le goût de ce public, Perrault prend parti. Ses contes, publiés dix ans plus tard, prolongent d’ailleurs le débat : ils prouvent qu’un récit français, transmis par les nourrices, peut valoir une fable antique.\n\n'
            'Les deux adversaires se réconcilient publiquement en 1694, sans que ni l’un ni l’autre ait vraiment changé d’avis. La querelle, elle, n’a jamais tout à fait cessé. Chaque fois qu’une forme nouvelle apparaît, roman, cinéma, bande dessinée ou jeu vidéo, il se trouve quelqu’un pour déclarer que ce n’est pas de l’art, et quelqu’un d’autre pour sourire en pensant à Perrault.')
E1 = PART('e-article', 'reading', 'Écrits — Exercice 1', ('Un article d’information', 'A news feature'), 'Lisez l’article et choisissez la bonne réponse.', 7, [
  RP(QUERELLE, 'Pourquoi le poème de Perrault a-t-il fait scandale ?', ['Il plaçait son siècle au niveau de l’Antiquité', 'Il se moquait de la maladie du roi', 'Il insultait Boileau']),
  RP(QUERELLE, '« L’Antiquité est admirable, mais pas adorable » : cela signifie que…', ['on peut l’estimer sans la vénérer', 'elle est ennuyeuse', 'il faut cesser de l’étudier'], 'Adorable here keeps its strong sense: to be adored, like a god. Admire, but do not worship.'),
  RP(QUERELLE, 'Selon les Anciens, un artiste doit…', ['prendre l’Antiquité pour modèle', 'inventer des formes nouvelles', 'écrire pour les salons']),
  RP(QUERELLE, 'Sur quelle idée les Modernes s’appuient-ils ?', ['Le savoir progresse avec le temps', 'Les arts ne changent jamais', 'Le grec est une langue inutile']),
  RP(QUERELLE, 'Quel est l’enjeu caché de la Querelle, d’après l’article ?', ['Savoir qui a le droit de juger le beau', 'Choisir un nouveau roi', 'Décider de la langue des écoles']),
  RP(QUERELLE, 'Quel lien l’auteur établit-il entre la Querelle et les Contes ?', ['Les Contes poursuivent la même démonstration', 'Les Contes ont mis fin à la Querelle', 'Les Contes ont été écrits par les Anciens']),
  RP(QUERELLE, 'Que s’est-il passé en 1694 ?', ['Une réconciliation de façade', 'La victoire des Anciens', 'La mort de Boileau'], 'Sans que ni l’un ni l’autre ait vraiment changé d’avis: they made peace in public, but kept their opinions.'),
  RP(QUERELLE, 'Dans le dernier paragraphe, l’auteur suggère que…', ['ce débat revient à chaque époque', 'le jeu vidéo n’est pas un art', 'plus personne ne lit Perrault']),
  RP(QUERELLE, 'Le ton de la dernière phrase est plutôt…', ['amusé', 'indigné', 'triste'], 'Quelqu’un d’autre pour sourire en pensant à Perrault: the author is amused.'),
])

NUIT = ('RENDEZ-NOUS LA NUIT\n\nIl y a vingt ans, on pouvait encore voir la Voie lactée depuis mon jardin. Aujourd’hui, un parking désert brille à deux heures du matin, et mes enfants dessinent le ciel en orange. On s’indigne, à juste titre, de la pollution de l’air et de l’eau. Celle de la lumière, en revanche, passe inaperçue, sans doute parce qu’elle ressemble à un cadeau.\n\n'
        'C’est pourtant un cadeau empoisonné. Les oiseaux migrateurs s’égarent, les insectes meurent par millions autour des lampadaires, et notre propre sommeil en souffre. Sans parler de la facture : dans une petite commune, l’éclairage public peut représenter plus du tiers de la consommation d’électricité.\n\n'
        'On m’objecte toujours la sécurité. L’argument mérite d’être pris au sérieux : personne n’a envie de rentrer chez soi dans le noir. Mais les faits sont têtus. Plusieurs communes qui éteignent leurs lumières entre minuit et cinq heures n’ont pas constaté de hausse des cambriolages. Ce qui rassure n’est pas toujours ce qui protège.\n\n'
        'Je ne réclame pas l’obscurité totale. Des lampes orientées vers le sol, des détecteurs de présence, des vitrines éteintes une fois les magasins fermés : les solutions existent, et elles coûtent moins cher que le problème. Encore faut-il que nous acceptions une idée toute simple. La nuit n’est pas un défaut du jour qu’il faudrait corriger. C’est la moitié de notre vie.\n\nMarion Delcourt, institutrice et astronome amateur')
E2 = PART('e-tribune', 'reading', 'Écrits — Exercice 2', ('Un texte argumentatif', 'An argued piece'), 'Lisez la tribune et choisissez la bonne réponse.', 7, [
  RP(NUIT, 'Quelle est la thèse de Marion Delcourt ?', ['Il faut éclairer moins et mieux', 'Il faut supprimer tout éclairage', 'Il faut éclairer davantage les parkings']),
  RP(NUIT, 'Pourquoi, selon elle, la pollution lumineuse passe-t-elle inaperçue ?', ['On perçoit la lumière comme un bienfait', 'Les journaux refusent d’en parler', 'Elle n’a aucun effet']),
  RP(NUIT, 'Pourquoi ses enfants dessinent-ils le ciel en orange ?', ['À cause de l’éclairage de la ville', 'Parce qu’ils aiment les couchers de soleil', 'Parce qu’ils n’ont plus de crayon bleu']),
  RP(NUIT, 'Comment traite-t-elle l’argument de la sécurité ?', ['Elle le reconnaît, puis le réfute', 'Elle l’ignore', 'Elle l’accepte sans réserve'], 'L’argument mérite d’être pris au sérieux… Mais les faits sont têtus: a concession followed by a refutation.'),
  RP(NUIT, '« Ce qui rassure n’est pas toujours ce qui protège » veut dire que…', ['se sentir en sécurité ne suffit pas à l’être', 'il ne faut rassurer personne', 'la lumière protège toujours']),
  RP(NUIT, 'Laquelle de ces mesures l’autrice propose-t-elle ?', ['Éteindre les vitrines après la fermeture', 'Fermer les magasins plus tôt', 'Interdire les parkings']),
  RP(NUIT, 'Que dit-elle du coût des solutions ?', ['Il est inférieur à celui du gaspillage', 'Il est trop élevé pour les communes', 'Il est impossible à calculer']),
  RP(NUIT, 'L’expression « un cadeau empoisonné » désigne…', ['un avantage qui cache un danger', 'un présent trop cher', 'une nourriture dangereuse'], 'Un cadeau empoisonné = a poisoned chalice: it looks like a gift but does harm.'),
  RP(NUIT, 'Dans la conclusion, la nuit est présentée comme…', ['une part de la vie à respecter', 'une erreur de la nature', 'un moment à oublier']),
])

FORUM = ('FORUM : « LE BAC, LES CONCOURS, LES EXAMENS… FAUT-IL ENCORE ÉVALUER AINSI ? »\n\nA. SAMIRA — Je suis professeure depuis quinze ans. Un examen mesure surtout la capacité à résister au stress un matin de juin. Je lui préfère de loin des travaux suivis toute l’année, même si leur correction me prend mes dimanches.\n\n'
         'B. ANTOINE — Supprimer les examens ? Quelle drôle d’idée ! Mes parents étaient ouvriers et personne ne pouvait m’aider pour mes dossiers. Le jour du concours, ma copie était anonyme. C’est la seule fois où l’on m’a jugé sans regarder mon adresse.\n\n'
         'C. LUCILE — Gardons l’examen, mais changeons ce qu’on y fait. À quoi bon réciter des dates que chacun trouve en trois secondes ? Donnons des documents aux candidats et demandons-leur de réfléchir.\n\n'
         'D. YANIS — J’ai raté mon bac deux fois. Sur le moment, j’ai cru que ma vie était finie. Avec le recul, cet échec m’a poussé vers un métier que j’adore. Le problème, à mon sens, ce n’est pas l’examen, c’est l’importance démesurée qu’on lui donne.')
AUTH = ['Samira', 'Antoine', 'Lucile', 'Yanis']
def WHOIS(q, name, expl): return RP(FORUM, q, [name] + [a for a in AUTH if a != name], expl)
E3 = PART('e-forum', 'reading', 'Écrits — Exercice 3', ('Des points de vue sur un forum', 'Points of view on a forum'), 'Lisez les messages. Qui exprime cette opinion ?', 6, [
  WHOIS('Qui pense que l’examen garantit l’égalité entre les candidats ?', 'Antoine', 'His paper was anonymous: he was judged without anyone looking at his address.'),
  WHOIS('Qui voudrait remplacer l’examen par un travail régulier ?', 'Samira', 'She much prefers work done throughout the year.'),
  WHOIS('Qui souhaite conserver l’examen en modifiant son contenu ?', 'Lucile', 'Gardons l’examen, mais changeons ce qu’on y fait.'),
  WHOIS('Qui trouve que l’on accorde trop de poids à l’examen ?', 'Yanis', 'L’importance démesurée qu’on lui donne = the excessive importance given to it.'),
  WHOIS('Qui reconnaît que la solution défendue lui donne plus de travail ?', 'Samira', 'Marking continuous work takes up her Sundays.'),
  WHOIS('Qui tire une conclusion positive d’un échec ?', 'Yanis', 'His failure pushed him towards a job he loves.'),
  WHOIS('Qui estime que la mémoire n’est plus l’essentiel ?', 'Lucile', 'À quoi bon réciter des dates… ? = What is the point of reciting dates?'),
  WHOIS('Qui évoque son milieu social pour justifier son avis ?', 'Antoine', 'His parents were factory workers and nobody could help him with his coursework.'),
])

# ═════════════════════════ Production écrite ═════════════════════════
P1 = PART('p-position', 'writing', 'Production écrite — Prendre position', ('Prendre position', 'Taking a position'), 'Lisez le sujet et choisissez le passage le mieux écrit.', 3, [
  RQ(['Certes, les réseaux sociaux permettent de s’informer rapidement. Toutefois, quelle que soit la source, il convient de la vérifier. À force de partager sans lire, nous finissons par propager des erreurs, d’où la nécessité d’un véritable apprentissage à l’école.',
      'Certes, les réseaux sociaux permettent de s’informer rapidement. Toutefois, quelque soit la source, il convient de la vérifier. Faute de partager sans lire, nous finissons par propager des erreurs, d’où il faut un véritable apprentissage à l’école.',
      'Les réseaux sociaux, c’est nul. Tout le monde ment. Moi, j’ai arrêté. Du coup, faites pareil, quoi.'],
     '« Faut-il apprendre à s’informer à l’école ? » Vous écrivez un article pour un journal étudiant.', 'Quelle que soit (agrees with la source), à force de (repeated action), d’où + noun. The third text is too casual and gives no argument.'),
  RQ(['La gratuité des transports séduit, d’autant plus que les prix de l’essence augmentent. Or, sans bus supplémentaires, elle ne profiterait qu’à ceux qui en ont déjà un devant leur porte. Il vaudrait donc mieux que la ville investisse d’abord dans de nouvelles lignes.',
      'La gratuité des transports séduit, d’autant plus les prix de l’essence augmentent. Or, sans bus supplémentaires, elle ne profiterait que ceux qui en ont déjà un devant leur porte. Il vaudrait donc mieux que la ville investit d’abord dans de nouvelles lignes.',
      'La gratuité des transports est une bonne chose et une mauvaise chose. Certains sont pour. D’autres sont contre. C’est compliqué.'],
     '« Faut-il rendre les transports gratuits ? » Vous donnez votre opinion dans le journal municipal.', 'D’autant plus que, profiter à, il vaudrait mieux que + subjunctive (investisse).'),
  RQ(['Je ne partage pas l’avis de ceux qui voudraient interdire les écrans aux adolescents. Que l’on fixe des limites, soit ; mais une interdiction totale les pousserait à se cacher. Mieux vaut leur donner les moyens de se protéger eux-mêmes.',
      'Je ne partage pas l’avis de ceux qui voudraient interdire les écrans aux adolescents. Qu’on fixe des limites, soit ; mais une interdiction totale leur pousserait de se cacher. Mieux vaut leur donner les moyens de se protéger leur-mêmes.',
      'Je suis d’accord avec tout le monde : il faut interdire les écrans et il ne faut pas les interdire.'],
     '« Faut-il interdire les écrans aux moins de seize ans ? » Vous réagissez sur un forum.', 'Pousser quelqu’un à (les pousserait à), eux-mêmes; the concession Que + subjunctive…, soit; mais….'),
  RQ(['On reproche souvent aux jeunes de ne plus lire. Il n’en est rien : ils lisent autrement. Il est vrai que les longs romans leur font parfois peur, mais jamais ils n’ont autant écrit ni commenté. Plutôt que de déplorer leurs habitudes, apprenons à en tirer parti.',
      'On reproche souvent les jeunes de ne plus lire. Il n’en est rien : ils lisent autrement. Il est vrai que les longs romans les font parfois peur, mais jamais ils ont autant écrit. Plutôt de déplorer leurs habitudes, apprenons d’en tirer parti.',
      'Les jeunes ne lisent plus. Avant, on lisait. C’était mieux avant. Tout était mieux avant.'],
     '« Les jeunes ne lisent plus » : vous répondez à cette affirmation dans un magazine.', 'Reprocher à quelqu’un de, faire peur à quelqu’un (leur font peur), plutôt que de + infinitive, apprendre à.'),
  RQ(['Vivre à l’étranger ne se résume pas à apprendre une langue. Ayant passé un an à Montréal, j’y ai surtout découvert mes propres habitudes, auxquelles je n’avais jamais prêté attention. C’est la raison pour laquelle je recommande cette expérience à tous.',
      'Vivre à l’étranger ne se résume pas d’apprendre une langue. Ayant passer un an à Montréal, j’y ai surtout découvert mes propres habitudes, lesquelles je n’avais jamais prêté attention. C’est la raison que je recommande cette expérience à tous.',
      'J’ai habité à Montréal. Il faisait froid. J’ai mangé des crêpes. Voilà pourquoi il faut partir.'],
     '« Partir étudier à l’étranger : une expérience indispensable ? » Vous témoignez.', 'Se résumer à, ayant + past participle (passé), prêter attention à → auxquelles, la raison pour laquelle.'),
])
P2 = PART('p-lettre', 'writing', 'Production écrite — Lettre formelle', ('Écrire une lettre formelle', 'Writing a formal letter'), 'Lisez la situation et choisissez le meilleur texte.', 2, [
  RQ(['Madame la Maire, au nom de l’association des parents, je me permets d’attirer votre attention sur la fermeture annoncée de la bibliothèque. Bien que nous comprenions les contraintes de votre budget, cette mesure nous paraît injustifiée. Nous vous demandons donc de bien vouloir nous recevoir afin d’étudier d’autres solutions.',
      'Madame la Maire, au nom de l’association des parents, je me permets d’attirer votre attention à la fermeture annoncée de la bibliothèque. Bien que nous comprenons les contraintes de votre budget, cette mesure nous paraît injustifiée. Nous vous demandons donc de vouloir bien recevoir nous.',
      'Madame la Maire, vous fermez la bibliothèque, c’est une honte ! Vous ne lisez donc jamais ? On viendra tous lundi devant chez vous.'],
     'La ville veut fermer la bibliothèque. Vous écrivez à la maire au nom d’une association.', 'Attirer l’attention sur, bien que + subjunctive (comprenions), bien vouloir nous recevoir. A formal protest stays courteous and proposes something.'),
  RQ(['Monsieur le Directeur, je tiens à vous faire part de l’inquiétude du personnel concernant les nouveaux horaires. Ceux-ci ont été décidés sans que nous ayons été consultés. Nous serions prêts à les accepter, à condition que deux jours de télétravail soient maintenus.',
      'Monsieur le Directeur, je tiens de vous faire part de l’inquiétude du personnel concernant les nouveaux horaires. Ceux-ci ont été décidés sans que nous avons été consultés. Nous serions prêts à les accepter, à condition que deux jours de télétravail sont maintenus.',
      'Salut chef, les horaires, ça le fait pas du tout. Tout le monde râle. Tu peux changer ça ?'],
     'Votre entreprise change les horaires. Vous écrivez au directeur au nom de vos collègues.', 'Tenir à, sans que and à condition que + subjunctive (ayons été, soient). The third text has the wrong register.'),
  RQ(['Madame, Monsieur, ayant assisté à votre festival le 12 juillet, je souhaite vous faire part de ma déception. Le concert pour lequel j’avais réservé a été annulé une heure avant, sans qu’aucune explication nous soit donnée. Je vous saurais gré de bien vouloir me rembourser.',
      'Madame, Monsieur, étant assisté à votre festival le 12 juillet, je souhaite vous faire part de ma déception. Le concert que j’avais réservé pour a été annulé une heure avant, sans aucune explication nous est donnée. Je vous saurais gré que me rembourser.',
      'Madame, Monsieur, votre festival était formidable et tout s’est bien passé. C’est pourquoi je demande un remboursement.'],
     'Un concert a été annulé au dernier moment. Vous écrivez aux organisateurs.', 'Ayant assisté à, pour lequel, sans que + subjunctive, je vous saurais gré de (I would be grateful if you…).'),
  RQ(['Monsieur le Rédacteur en chef, l’article paru le 3 mai sur notre quartier m’a surprise. Vous y affirmez que les habitants auraient peur de sortir le soir. Or aucun de mes voisins n’a été interrogé. Je vous serais reconnaissante de publier ce témoignage, qui apporte un autre éclairage.',
      'Monsieur le Rédacteur en chef, l’article paru le 3 mai sur notre quartier m’a surprise. Vous y affirmez que les habitants auraient peur de sortir le soir. Or aucun de mes voisins a été interrogé. Je vous serais reconnaissante de publier ce témoignage, quel apporte un autre éclairage.',
      'Monsieur, votre journal est rempli de mensonges depuis toujours et vous le savez parfaitement. N’écrivez plus jamais sur nous.'],
     'Un journal a donné une mauvaise image de votre quartier. Vous répondez.', 'Aucun… n’a (ne is needed), or bringing in the decisive fact, qui for the subject.'),
])

PARTS = [O1, O2, O3, E1, E2, E3, P1, P2]
tot = {s: sum(p['count'] for p in PARTS if p['section'] == s) for s in ('listening', 'reading', 'writing')}
assert tot == {'listening': 20, 'reading': 20, 'writing': 5}, tot
bank = {
  'slug': 'delfb2', 'level': 'DELFB2', 'contentVersion': '2026.12.29',
  'notice': t(('Questions rédigées par Koto Quest au format du DELF B2 (France Éducation international : consignes et documents en français, réussite à 50 sur 100 avec au moins 5 sur 25 par épreuve). La production écrite se fait ici en format à choix, et la production orale n’est pas évaluée. Ce n’est pas un sujet officiel.',
               'Questions written by Koto Quest in the format of the DELF B2 (France Éducation international: instructions and documents in French, pass from 50 out of 100 with at least 5 out of 25 in each test). The writing test is multiple choice here, and speaking is not assessed. This is not an official paper.')),
  'parts': PARTS,
}
json.dump(bank, open(os.path.join(ROOT, 'content/exams/delfb2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f"DELF B2 : {sum(len(p['questions']) for p in PARTS)} questions en banque ; examen de 20 + 20 + 5 questions")
