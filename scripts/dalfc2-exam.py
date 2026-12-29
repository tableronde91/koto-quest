# Banque de questions de l'examen blanc DALF C2 (content/exams/dalfc2.json), d'après le format de France Éducation international.
# Le vrai DALF C2 n'a que deux épreuves notées sur 50 : l'oral (compte rendu d'un document entendu deux fois, point de vue, débat) et
# l'écrit (texte structuré à partir d'un dossier d'environ 2 000 mots, 3 h 30). Ici, ce qui peut se corriger seul est évalué : la
# compréhension du document sonore (20 questions), celle du dossier et d'un texte littéraire (20 questions) et l'écriture, en format
# à choix (5 questions). L'oral n'est pas évalué. 240 minutes (30 + 210), réussite à partir de 50 %, avec au moins 20 % par épreuve.
# Dans chaque question, le premier choix est la bonne réponse (l'ordre est mélangé à chaque examen).
# Les documents et les questions sont en français, les corrections en anglais (voir fr_common.py).
# Les documents, chiffres et personnes cités sont inventés, sauf les faits historiques signalés comme tels.
# Usage : python3 scripts/dalfc2-exam.py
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
O1 = PART('o-conference', 'listening', 'Oral — Document 1', ('Conférence', 'Lecture'), 'Vous entendez un extrait de conférence. Écoutez et choisissez la bonne réponse.', 8, [
  LQ('F|On m’a demandé de parler du silence, ce qui est une manière élégante de m’inviter à me taire. Je désobéirai donc avec méthode. Le silence n’est pas l’absence de bruit : enfermez-vous dans une chambre sourde, vous y entendrez votre sang. Il est l’absence d’adresse. Une forêt bruisse, et nous la disons silencieuse, parce que rien, en elle, ne nous réclame.', 'Comment la conférencière définit-elle le silence ?', ['Comme un moment où rien ne nous sollicite', 'Comme une absence totale de son', 'Comme une forme de désobéissance']),
  LQ('M|L’historien du climat est un détective sans témoin. Il lit les dates des vendanges, les cernes des arbres, les plaintes des curés. En 1709, l’encre gelait dans les encriers ; nous le savons, et c’est assez beau, parce que des hommes ont attendu qu’elle dégèle pour l’écrire.', 'Pourquoi le conférencier trouve-t-il le détail « assez beau » ?', ['Le froid se raconte par ceux-là mêmes qu’il empêchait d’écrire', 'L’hiver de 1709 fut très doux', 'Les curés étaient d’excellents poètes']),
  LQ('F|Traduire, dit-on, c’est trahir. La formule est jolie en italien ; en français, elle a déjà perdu son jeu de mots, ce qui, convenez-en, est une démonstration. Je préfère dire que traduire, c’est lire si lentement que l’on finit par écrire.', 'Que montre la perte du jeu de mots ?', ['Toute traduction laisse échapper quelque chose', 'L’italien est supérieur au français', 'La formule n’a jamais existé en italien']),
  LQ('M|On prête à Haussmann d’avoir percé Paris pour y faire circuler les canons. L’explication flatte notre goût du complot. Il y a du vrai, l’intéressé en convenait. Mais relisez ses comptes : il y est question d’égouts, d’eau et de gaz bien plus que d’artillerie. Les grandes causes ont souvent des tuyaux.', 'Quelle est la position du conférencier sur l’explication militaire ?', ['Elle est en partie juste, mais surestimée', 'Elle est entièrement fausse', 'Elle est la seule valable']),
  LQ('F|Nous croyons choisir nos goûts comme on cueille des fruits. Un sociologue vous répondra que l’arbre a été planté avant vous. Je ne dirai pas qu’il a tort ; je dirai qu’il ne mange jamais la pêche. Connaître l’origine d’un plaisir ne l’a encore dissous chez personne.', 'Que reproche-t-elle au sociologue ?', ['D’expliquer le goût sans rendre compte du plaisir', 'De se tromper sur l’origine des goûts', 'De ne pas aimer les fruits']),
  LQ('M|Le premier phonographe a fait pleurer des gens. Non parce que le son était bon : il était affreux. Mais pour la première fois, une voix survivait à sa gorge. Nous avons aujourd’hui des enregistrements parfaits et nous ne pleurons plus. Ce n’est pas la technique qui s’est usée, c’est la stupeur.', 'Quelle idée l’orateur défend-il ?', ['L’habitude émousse l’émerveillement', 'La mauvaise qualité du son faisait pleurer', 'Les enregistrements actuels sont médiocres']),
  LQ('F|On oppose volontiers la règle et la liberté. Demandez à un joueur d’échecs ce qu’il ferait d’un échiquier sans règles : du bois de chauffage. La contrainte n’est pas l’ennemie de l’invention, à une condition, que l’on oublie toujours de préciser : il faut l’avoir choisie.', 'À quelle condition la contrainte est-elle féconde ?', ['Si elle est librement acceptée', 'Si elle est la plus sévère possible', 'Si elle peut être supprimée à tout moment']),
  LQ('M|Une langue ne meurt pas quand son dernier locuteur disparaît. Elle meurt un peu avant, le jour où il n’a plus personne à qui parler. L’avant-dernier locuteur emporte la conversation ; le dernier ne garde que le dictionnaire.', 'Selon le linguiste, une langue vit avant tout…', ['de l’échange entre ses locuteurs', 'des dictionnaires qui la conservent', 'du nombre de mots qu’elle possède']),
  LQ('F|J’ai longtemps cru que la politesse était un mensonge. J’avais dix-huit ans, et beaucoup de sincérité à infliger aux autres. J’y vois à présent une fiction utile : en faisant comme si autrui comptait, il arrive qu’on finisse par s’en apercevoir.', 'Quel jugement porte-t-elle sur la jeune fille qu’elle était ?', ['Un regard ironique', 'Une vive admiration', 'Une profonde colère']),
  LQ('M|Que l’on ne se méprenne pas : je ne plaide pas pour le retour de l’ennui, que l’on vante surtout quand on en a été préservé. Je dis simplement qu’un enfant à qui l’on propose sans cesse quelque chose à faire n’apprend jamais ce qu’il a envie de faire.', 'Quelle nuance le pédagogue tient-il à apporter ?', ['Il ne fait pas l’éloge de l’ennui en tant que tel', 'Il souhaite que les enfants s’ennuient davantage', 'Il n’a lui-même jamais connu l’ennui']),
], listening=True)

O2 = PART('o-debat', 'listening', 'Oral — Document 2', ('Débat', 'Debate'), 'Vous entendez un échange entre deux invités. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('M|Un musée sans cartels, ce n’est pas de l’audace, c’est du mépris : seuls s’y retrouvent ceux qui savaient déjà.\nF|Ou bien ceux qui, pour une fois, regardent le tableau au lieu de l’étiquette. Cela dit, je vous accorde qu’il faut pouvoir demander.', 'Sur quel point la femme cède-t-elle ?', ['L’information doit rester accessible', 'Les cartels doivent tous être rétablis', 'Les visiteurs ne regardent pas les tableaux']),
  LQ('F|Vous réclamez un droit à la déconnexion. Très bien. Mais l’infirmière, le conducteur de train, y auront-ils droit ?\nM|Vous touchez juste : on légifère souvent pour les bureaux en croyant légiférer pour tous.', 'Comment l’homme réagit-il à l’objection ?', ['Il en reconnaît le bien-fondé', 'Il la juge hors sujet', 'Il se met en colère']),
  LQ('M|Rendre le vote obligatoire réglerait la question de l’abstention.\nF|Comme casser le thermomètre règle celle de la fièvre.', 'Que veut dire la femme ?', ['La mesure cacherait le problème sans le résoudre', 'La mesure guérirait la démocratie', 'L’abstention est une question de santé']),
  LQ('F|Votre livre compte six cents pages contre la croissance. N’est-ce pas une forme d’abondance ?\nM|Touché. Mon éditeur m’a fait la même remarque ; il l’a facturée.', 'Quel est le ton de l’échange ?', ['Complice et ironique', 'Glacial et hostile', 'Grave et solennel']),
  LQ('M|Il y a dix ans, vous défendiez exactement le contraire.\nF|Je l’espère bien. Qui n’aurait pas changé d’avis en dix ans n’aurait pas eu d’avis : il aurait eu une habitude.', 'Comment la femme se défend-elle ?', ['Elle présente son changement comme une preuve de réflexion', 'Elle nie avoir changé d’avis', 'Elle s’excuse de son erreur passée']),
  LQ('F|Les robots tiendront bientôt compagnie à nos aînés. Où est le mal, s’ils se sentent moins seuls ?\nM|Le mal n’est pas dans le robot. Il est dans le soulagement que nous éprouverons à ne plus venir le dimanche.', 'Que redoute l’homme ?', ['Que la machine serve d’excuse aux familles', 'Que les robots tombent en panne', 'Que les personnes âgées refusent les machines']),
  LQ('M|L’orthographe est une marque de distinction sociale. Simplifions-la, et l’on jugera enfin les gens sur leurs idées.\nF|J’en serais ravie, si je ne craignais qu’on ne trouvât aussitôt une autre marque. Les barrières sont comme les chats : chassées par la porte, elles rentrent par la fenêtre.', 'Quelle est l’objection de la femme ?', ['La distinction sociale se déplacerait ailleurs', 'L’orthographe est déjà très simple', 'Les idées comptent moins que l’orthographe']),
  LQ('F|Vous parlez de « redéploiement des effectifs ». Combien de postes en moins ?\nM|Je parlerais plutôt d’une optimisation des compétences au service du client.\nF|Donc vous ne répondrez pas.', 'Que met en lumière la dernière réplique ?', ['L’homme esquive la question', 'L’homme a donné un chiffre précis', 'La journaliste est convaincue']),
  LQ('M|À vous entendre, le livre numérique aurait tué la librairie. Or il n’a jamais dépassé une part modeste des ventes.\nF|Je n’ai pas dit qu’il l’avait tuée. J’ai dit qu’il lui avait fait peur, et qu’elle s’en était trouvée mieux.', 'Que soutient réellement la femme ?', ['La menace a poussé les libraires à s’améliorer', 'Le livre numérique a détruit les librairies', 'Les librairies n’ont rien remarqué']),
], listening=True)

O3 = PART('o-chronique', 'listening', 'Oral — Document 3', ('Chronique et entretien', 'Column and interview'), 'Vous entendez une chronique ou un extrait d’entretien. Écoutez et choisissez la bonne réponse.', 6, [
  LQ('F|Mon voisin a coupé le tilleul. Il gênait, paraît-il. Il gênait depuis cent vingt ans, avec une constance qui forçait l’admiration. Nous avons désormais une vue imprenable sur le parking.', 'Quel sentiment la chroniqueuse exprime-t-elle ?', ['Un regret teinté d’ironie', 'La joie d’avoir une belle vue', 'De la reconnaissance envers son voisin']),
  LQ('M|Le ministre a déclaré qu’il « prenait acte de l’émotion ». Prendre acte d’une émotion, c’est la ranger dans un tiroir en veillant à ce que le bruit du tiroir soit audible.', 'Que critique le chroniqueur ?', ['Une formule qui feint l’écoute sans rien changer', 'Un ministre trop sensible', 'Le bruit des bureaux ministériels']),
  LQ('F|J’écris le matin, debout, dans la cuisine. On me demande si c’est un rituel. C’est un appartement de trente mètres carrés.', 'Que fait la romancière dans sa réponse ?', ['Elle démystifie l’image de l’écrivain', 'Elle vante ses habitudes de travail', 'Elle se plaint de ne pas pouvoir écrire']),
  LQ('M|La nostalgie ne regrette pas le passé, elle regrette l’avenir que l’on avait alors. Quand mon père parlait de l’année 1960, il ne parlait ni du froid ni de l’usine : il parlait d’avoir vingt ans devant une porte ouverte.', 'De quoi son père avait-il vraiment la nostalgie ?', ['Des possibilités qui s’offraient à lui', 'De son travail à l’usine', 'De la maison de son enfance']),
  LQ('F|L’étude conclut que les gens heureux vivent plus longtemps. Elle aurait pu conclure, avec les mêmes chiffres, que l’on est plus heureux quand on n’est pas malade. Mais cela aurait fait un moins beau titre.', 'Quelle erreur la journaliste signale-t-elle ?', ['Avoir peut-être confondu la cause et la conséquence', 'Avoir interrogé trop peu de malades', 'Avoir inventé les chiffres']),
  LQ('M|On me félicite d’avoir « réussi malgré mes origines ». J’ai longtemps dit merci. J’ai mis des années à entendre le « malgré ».', 'Qu’a compris l’invité avec le temps ?', ['Le compliment contenait un préjugé', 'Il devait sa réussite à la chance', 'On ne le félicitait pas assez']),
  LQ('F|Le village a gagné son procès contre l’autoroute : elle passera six kilomètres plus au nord. Dans le village du nord, on n’a pas débouché le champagne.', 'Que laisse entendre la dernière phrase ?', ['Le problème a seulement été déplacé', 'Le village du nord se réjouit aussi', 'L’autoroute ne sera pas construite']),
  LQ('M|Mon métier consiste à accorder des pianos que personne ne joue. On les garde pour la photo de famille posée dessus. Je les accorde quand même. On ne sait jamais : un enfant pourrait passer.', 'Que révèle la fin de son propos ?', ['Un espoir discret', 'Un profond dégoût de son métier', 'Le désir de vendre des pianos']),
  LQ('F|Ce film n’est pas mauvais. Il est même irréprochable, comme un hall d’hôtel. On en sort sans avoir rien cassé, ni en lui, ni en soi.', 'Quel est l’avis de la critique ?', ['Le film est soigné mais ne laisse aucune trace', 'Le film est bouleversant', 'Le film est mal réalisé']),
], listening=True)

# ═════════════════════════ Compréhension des écrits ═════════════════════════
NUIT = ('DOSSIER : FAUT-IL ÉTEINDRE LA VILLE ?\n\n'
        'DOCUMENT 1 — Éditorial, presse régionale\n\n'
        'Il aura fallu une facture pour que nous redécouvrions les étoiles. Depuis que notre commune éteint ses réverbères de minuit à cinq heures, on économise, paraît-il, de quoi réparer le toit de l’école. Tant mieux. Mais avouons que la vertu nous est venue par le portefeuille. Personne, il y a dix ans, n’écoutait l’astronome amateur qui réclamait la même chose au nom du ciel ; on le trouvait poétique, ce qui est, dans un conseil municipal, une manière d’être congédié.\n\n'
        'Je me garderai donc de célébrer notre sagesse. Une décision bonne prise pour une raison étroite reste une bonne décision ; elle est seulement fragile. Que le prix de l’électricité vienne à baisser, et l’on rallumera, avec la même bonne conscience.\n\n'
        'DOCUMENT 2 — Entretien avec une écologue\n\n'
        '« On parle de pollution lumineuse depuis peu, et l’expression fait encore sourire : comment la lumière, qui sert à nommer tout ce que nous admirons, les Lumières, l’illumination, la clarté d’esprit, pourrait-elle salir quoi que ce soit ? Il faut pourtant se représenter un réverbère du point de vue d’un papillon de nuit. Ce n’est pas une lampe, c’est un piège. L’insecte tourne jusqu’à l’épuisement ; il ne se nourrit pas, ne se reproduit pas, ne pollinise pas. Les chauves-souris les plus farouches, elles, contournent la rue éclairée comme nous contournerions un ravin.\n\n'
        'Je me méfie néanmoins du tout ou rien. Éteindre au cœur de la nuit, quand l’essentiel de l’activité animale a lieu au crépuscule, c’est fermer l’écurie après le départ des chevaux. Mieux vaudrait parfois une lumière plus basse, plus chaude, orientée vers le sol, qu’une extinction spectaculaire à l’heure où tout le monde, bêtes comprises, est déjà rentré. »\n\n'
        'DOCUMENT 3 — Tribune, signée par une aide-soignante\n\n'
        'Je prends mon service à cinq heures et demie. J’ai donc, sur l’obscurité, des lumières que n’ont pas ceux qui la votent. Entre l’arrêt du bus et la porte de l’hôpital, il y a quatre cents mètres. Je les fais avec mes clés dans la main, en parlant à haute voix dans un téléphone éteint.\n\n'
        'On m’a opposé les statistiques : dans la plupart des communes concernées, les agressions n’ont pas augmenté. Je veux bien le croire. Mais les statistiques ne comptent pas les trajets que l’on renonce à faire, les cours du soir auxquels on ne s’inscrit plus, le détour, le taxi payé sur un salaire qui ne le permet pas. La peur ne laisse pas de trace dans les registres ; elle se contente de rétrécir la ville.\n\n'
        'Je n’ai rien contre les étoiles. Je demande seulement qu’on n’en fasse pas porter le prix à celles et ceux qui se lèvent sous elles.\n\n'
        'DOCUMENT 4 — Extrait d’un rapport municipal\n\n'
        'L’expérimentation a porté sur dix-huit mois. La consommation liée à l’éclairage a reculé de 41 %. Le nombre de plaintes pour vol ou agression est demeuré stable, sans qu’il soit possible d’en tirer de conclusion définitive, compte tenu de la brièveté de la période. La fréquentation des deux lignes de bus nocturnes a diminué de 12 % ; la baisse atteint 19 % chez les femmes. Le comité de suivi préconise de maintenir l’éclairage aux abords des arrêts et de l’hôpital, d’abaisser l’intensité dès vingt-deux heures et d’associer les usagers de nuit, jusqu’ici non consultés, à toute décision ultérieure.')
E1 = PART('e-dossier', 'reading', 'Écrits — Dossier', ('Un dossier documentaire', 'A file of documents'), 'Lisez le dossier et choisissez la bonne réponse.', 10, [
  RP(NUIT, 'Document 1 : que reproche l’éditorialiste à sa commune ?', ['D’avoir bien agi pour un motif purement financier', 'D’avoir éteint les réverbères', 'D’avoir trop écouté l’astronome']),
  RP(NUIT, 'Document 1 : « on le trouvait poétique » signifie, dans ce contexte, que…', ['l’on ne prenait pas sa demande au sérieux', 'l’on admirait son style', 'l’on publiait ses poèmes'], 'The text adds: ce qui est une manière d’être congédié (dismissed).'),
  RP(NUIT, 'Document 1 : pourquoi la décision est-elle dite « fragile » ?', ['Elle dépend du prix de l’électricité', 'Elle a été prise sans vote', 'Elle est contestée par l’école']),
  RP(NUIT, 'Document 2 : pourquoi l’expression « pollution lumineuse » fait-elle sourire ?', ['La lumière est d’ordinaire associée à des valeurs positives', 'Les insectes n’y sont pas sensibles', 'Les scientifiques l’ont inventée par jeu']),
  RP(NUIT, 'Document 2 : que critique l’écologue avec l’image de l’écurie ?', ['Une extinction trop tardive pour être vraiment utile', 'La présence de chevaux en ville', 'Le coût des lampes orientées vers le sol'], 'Closing the stable after the horses have left = acting too late.'),
  RP(NUIT, 'Document 2 : quelle solution a sa préférence ?', ['Un éclairage plus doux et mieux orienté', 'Une extinction totale dès le crépuscule', 'Le maintien des réverbères actuels']),
  RP(NUIT, 'Document 3 : « J’ai, sur l’obscurité, des lumières… » : sur quoi joue l’autrice ?', ['Sur le double sens de « lumières »', 'Sur une répétition involontaire', 'Sur le nom de l’hôpital'], 'Avoir des lumières sur quelque chose = to have some knowledge of it.'),
  RP(NUIT, 'Document 3 : quel est l’argument central de l’aide-soignante ?', ['Les chiffres ignorent les renoncements dus à la peur', 'Les agressions ont fortement augmenté', 'Les statistiques ont été falsifiées']),
  RP(NUIT, 'Quelle donnée du rapport conforte le document 3 ?', ['La baisse de fréquentation des bus, plus forte chez les femmes', 'Le recul de 41 % de la consommation', 'La stabilité du nombre de plaintes']),
  RP(NUIT, 'Document 4 : quelle prudence le rapport observe-t-il ?', ['Il juge la période trop courte pour conclure sur la sécurité', 'Il doute des économies réalisées', 'Il refuse de formuler des recommandations']),
  RP(NUIT, 'Sur quel point les documents 2 et 4 se rejoignent-ils ?', ['Réduire l’intensité plutôt que de tout éteindre partout', 'Consulter d’abord les astronomes', 'Rallumer toute la ville la nuit'], 'Document 2: a lower light, aimed at the ground. Document 4: lower intensity from 10 p.m., with some areas still lit.'),
  RP(NUIT, 'Quelle problématique rendrait le mieux compte de l’ensemble du dossier ?', ['Comment préserver la nuit sans exclure ceux qui y vivent et y travaillent ?', 'Combien coûte un réverbère à une commune ?', 'Les papillons de nuit sont-ils en danger ?'], 'A good central question covers all four documents, not just one.'),
])

HORLOGER = ('L’HORLOGER DE LA RUE AUX OURS\n\nMa grand-tante Adélaïde possédait une pendule qui retardait de sept minutes, et une opinion arrêtée sur tout le reste. Elle tenait la première de son père et la seconde de personne, précisait-elle, ce qui était faux : ses opinions lui venaient du journal, qu’elle lisait avec un crayon, en corrigeant.\n\n'
            'Chaque automne, l’horloger de la rue aux Ours venait remettre la pendule à l’heure. C’était un homme long, d’une courtoisie si exacte qu’elle décourageait la conversation. Il ôtait son chapeau, ouvrait le boîtier, écoutait. Car il écoutait, la tête inclinée, comme on écoute un enfant qui ment. Puis il déplaçait quelque chose d’invisible, refermait, remettait son chapeau et annonçait : « Voilà, Mademoiselle. Elle est avec nous. »\n\n'
            'Le lendemain, elle retardait de sept minutes.\n\n'
            'Que l’on se figure la scène trente fois répétée. Jamais ma grand-tante ne se plaignit ; jamais elle ne changea d’horloger. Quand mon père, qui était ingénieur et par conséquent impatient, lui proposa de faire réparer la pendule « une bonne fois pour toutes », elle posa sur lui un regard dont je ne compris que bien plus tard la nature : c’était de la peur.\n\n'
            'L’année de mes douze ans, l’horloger ne vint pas. Novembre passa, puis décembre. Adélaïde ne dit rien. Elle avait mis, je m’en souviens, sa broche en grenat dès la Toussaint, et ne l’ôta qu’à Noël. En janvier, on apprit qu’il était mort, dans l’ordre et la discrétion qu’il mettait à toute chose, et que sa boutique était à louer.\n\n'
            'C’est moi qui, le soir même, trouvai la pendule à l’heure. Elle marquait huit heures au moment précis où l’église les sonnait. Je crus à un miracle et courus chercher ma grand-tante, qui s’essuya les mains, regarda longuement le cadran et dit seulement, d’une voix que je ne lui connaissais pas : « Il n’y a donc plus de raison. »\n\n'
            'Il me fallut des années, et une clé de remontoir retrouvée au fond de sa boîte à couture, enveloppée dans trente petits billets tous identiques, pour entendre cette phrase. « À l’automne prochain, donc », disaient les billets. Pas un mot de plus. Ils étaient signés d’une initiale.\n\n'
            'La pendule est chez moi. Elle marche à merveille, ce qui m’a toujours paru un peu triste. Aussi m’arrive-t-il, certains soirs de novembre, d’ouvrir le boîtier et de la mettre en retard. De sept minutes. Quelqu’un, sait-on jamais, pourrait venir.')
E2 = PART('e-recit', 'reading', 'Écrits — Texte littéraire', ('Un texte littéraire', 'A literary text'), 'Lisez le récit et choisissez la bonne réponse.', 10, [
  RP(HORLOGER, 'Quel est le ton du premier paragraphe ?', ['Tendre et moqueur', 'Amer et violent', 'Neutre et scientifique']),
  RP(HORLOGER, 'Que nous apprend le crayon d’Adélaïde ?', ['Elle conteste même ce qui l’influence', 'Elle est correctrice de métier', 'Elle écrit des articles']),
  RP(HORLOGER, '« Comme on écoute un enfant qui ment » suggère que l’horloger…', ['sait que la pendule n’est pas vraiment en panne', 'n’aime pas les enfants', 'a perdu l’ouïe'], 'He listens with the indulgence of someone who is not fooled: he has guessed what is going on.'),
  RP(HORLOGER, 'Pourquoi la pendule retardait-elle toujours le lendemain ?', ['Adélaïde la déréglait elle-même', 'L’horloger travaillait mal', 'Le mécanisme était trop ancien'], 'The winding key was hidden in her sewing box: she needed a reason for him to come back.'),
  RP(HORLOGER, '« Ingénieur et par conséquent impatient » relève…', ['de l’humour du narrateur', 'd’un fait médical', 'd’un reproche d’Adélaïde']),
  RP(HORLOGER, 'De quoi Adélaïde avait-elle peur ?', ['Que l’horloger n’ait plus de motif de venir', 'Que son neveu casse la pendule', 'Que la réparation coûte trop cher']),
  RP(HORLOGER, 'Que signifie la broche portée de la Toussaint à Noël ?', ['Elle attendait la visite de l’horloger', 'Elle était en deuil depuis longtemps', 'Elle fêtait son anniversaire']),
  RP(HORLOGER, 'Comment comprendre « Il n’y a donc plus de raison » ?', ['Elle n’a plus de motif de dérégler la pendule', 'Elle a perdu l’esprit', 'Elle refuse de croire au miracle'], 'Double meaning of raison: a motive, not sanity.'),
  RP(HORLOGER, 'Que prouvent les trente billets ?', ['L’attachement était partagé, bien que jamais avoué', 'L’horloger réclamait son paiement', 'Adélaïde refusait de le recevoir']),
  RP(HORLOGER, 'Que veut dire ici « pour entendre cette phrase » ?', ['Pour la comprendre', 'Pour l’écouter à nouveau', 'Pour l’oublier'], 'In literary French, entendre often means to understand.'),
  RP(HORLOGER, 'Pourquoi le narrateur trouve-t-il « un peu triste » que la pendule marche bien ?', ['Son retard était le signe d’une attente amoureuse', 'Il préfère les objets cassés', 'Il n’aime pas être à l’heure']),
  RP(HORLOGER, 'Quel sens donner au geste final du narrateur ?', ['Il perpétue à sa manière l’espoir de sa grand-tante', 'Il veut vendre la pendule', 'Il se venge de l’horloger']),
])

# ═════════════════════════ Production écrite ═════════════════════════
P1 = PART('p-texte', 'writing', 'Production écrite — Texte structuré', ('Texte structuré', 'Structured text'), 'Lisez la situation et choisissez le passage le plus réussi.', 3, [
  RQ(['Nous avons longtemps cru que la nuit était un vide à combler. Elle est un bien à partager. Entre le papillon qui s’épuise sous nos lampes et l’infirmière qui presse le pas, il n’y a pas à choisir : il y a à régler, rue par rue, l’heure et l’intensité.',
      'Le document 1 dit que l’on économise. Le document 2 dit que c’est mauvais pour les papillons. Le document 3 dit que l’on a peur. Le document 4 donne des chiffres. Voilà pour les documents.',
      'La nuit, c’est la nuit. De tout temps, les hommes ont eu peur du noir et de nos jours, dans le monde d’aujourd’hui, c’est encore le cas au niveau de l’éclairage.'],
     'À partir du dossier « Faut-il éteindre la ville ? », vous écrivez l’éditorial d’un quotidien.', 'An editorial takes a stand and blends the sources into its own argument. The second text lists the documents, the third strings clichés together.'),
  RQ(['Il ressort des auditions que les usagers de nuit n’ont pas été consultés. Il conviendrait, en premier lieu, de les associer au comité de suivi ; en second lieu, de maintenir l’éclairage aux abords des arrêts de bus.',
      'Il ressort aux auditions que les usagers de nuit n’ont pas été consulté. Il conviendrait, en premier lieu, les associer au comité de suivi ; en second lieu, maintenir l’éclairage aux abords aux arrêts de bus.',
      'Franchement, vous avez oublié tous ceux qui bossent la nuit ! C’est n’importe quoi. Rallumez tout, et vite.'],
     'Vous rédigez les recommandations d’un rapport adressé au maire.', 'Il ressort de…, n’ont pas été consultés, il conviendrait de + infinitive, aux abords de. The third text has the wrong register for a report.'),
  RQ(['Mesdames et Messieurs, chers voisins, regardez cette salle. Hier encore, on nous disait que personne ne viendrait. Vous êtes venus. On nous disait que la bibliothèque n’intéressait plus personne. Vous êtes là, debout, faute de chaises.',
      'Mesdames et Messieurs, la présente allocution se propose d’examiner, dans un premier temps, les déterminants de la fréquentation, puis, dans un second temps, les modalités de financement de l’équipement susmentionné.',
      'Salut tout le monde ! Bon, je vais pas faire long, y a pas assez de chaises, désolé. La bibliothèque, c’est cool, faut la garder.'],
     'Vous prononcez un discours devant les habitants pour sauver la bibliothèque du quartier.', 'A speech is written for the ear: direct address, short sentences, repetition. The second sounds like an administrative note, the third is far too casual.'),
  RQ(['Que l’on ne s’y trompe pas : défendre les langues régionales n’est pas se replier. C’est refuser que l’unité se paie de l’oubli. Encore faut-il s’en donner les moyens, car une langue que l’on célèbre sans l’enseigner est déjà un musée.',
      'Que l’on ne s’y trompe pas : défendre les langues régionales n’est pas se replier. C’est refuser que l’unité se paie à l’oubli. Encore il faut s’en donner les moyens, car une langue que l’on célèbre sans l’enseigner est déjà un musée.',
      'Que l’on ne s’y trompe pas : les langues régionales sont des langues, elles se parlent dans des régions, et les régions sont nombreuses. Chaque région a en effet sa langue régionale.'],
     '« Faut-il enseigner les langues régionales ? » Vous signez une tribune.', 'Se payer de, encore faut-il (inversion). The third text is correct but empty: it goes round in circles.'),
  RQ(['À la rentrée, l’école du village ouvrira avec onze élèves. On peut y voir une anomalie comptable. On peut aussi compter autrement : onze enfants qui ne prendront pas le car à six heures, onze raisons, pour une boulangerie, de ne pas fermer.',
      'À la rentrée, l’école du village ouvrira avec onze élèves. C’est peu. C’est même très peu. Ce n’est pas beaucoup, onze élèves, pour une école, car une école a en général plus de onze élèves.',
      'À la rentrée, l’école du village ouvrira avec onze élèves, ce que je trouve scandaleux, honteux, inadmissible, révoltant, inqualifiable et, pour tout dire, tout à fait regrettable.'],
     'Vous commencez un article sur les petites écoles rurales.', 'A concrete fact, a reversal and a surprising use of numbers. The second text repeats itself, the third piles up adjectives without an argument.'),
])
P2 = PART('p-style', 'writing', 'Production écrite — Style et précision', ('Style et précision', 'Style and precision'), 'Lisez la situation et choisissez la meilleure version.', 2, [
  RQ(['La fermeture du cinéma a consterné le quartier.',
      'Le fait que le cinéma a fermé, c’est quelque chose qui a fait que les gens du quartier ont été consternés.',
      'Le cinéma, sa fermeture a consterné au quartier.'],
     'Vous allégez une phrase trop lourde de votre article.', 'A noun replaces le fait que. Consterner takes a direct object.'),
  RQ(['Les deux ministres se sont succédé à la tribune ; ni l’un ni l’autre n’a évoqué les efforts qu’il a fallu consentir.',
      'Les deux ministres se sont succédés à la tribune ; ni l’un ni l’autre n’a évoqué les efforts qu’il a fallus consentir.',
      'Les deux ministres se sont succédé à la tribune ; ni l’un ni l’autre n’ont pas évoqué les efforts qu’il a fallu consentir.'],
     'Vous relisez les accords de votre compte rendu.', 'Se succéder never agrees, fallu never changes, and ni… ni… takes ne without pas.'),
  RQ(['L’intervenante part du constat que la lecture recule, sans pour autant incriminer les écrans.',
      'L’intervenante a tort de ne pas accuser les écrans, comme chacun le sait.',
      'L’intervenante part du constat que la lecture recule, sans pour autant incriminer aux écrans.'],
     'Vous rendez compte d’une conférence, en restant fidèle et neutre.', 'A report does not judge the speaker (second text). Incriminer takes a direct object (third text).'),
  RQ(['Soit qu’il eût oublié, soit qu’il fût vexé, le maire ne répondit pas à l’invitation.',
      'Soit qu’il avait oublié, soit qu’il était vexé, le maire ne répondit pas à l’invitation.',
      'Tantôt qu’il ait oublié, tantôt il soit vexé, le maire ne répondit pas à l’invitation.'],
     'Vous écrivez une phrase de récit dans un style très soutenu.', 'Soit que… soit que + subjunctive. Tantôt… tantôt takes the indicative, with no que.'),
  RQ(['Certes, le projet coûte cher ; mais que coûterait l’inaction ? À trop compter ce que l’on dépense, on oublie de chiffrer ce que l’on perd.',
      'Certes, le projet coûte cher. Il coûte vraiment très cher. C’est pourquoi je suis pour, malgré que ça coûte.',
      'Certes, le projet coûte cher ; mais combien coûterait-elle l’inaction ? À trop compter ce qu’on dépense, on oublie à chiffrer ce qu’on perd.'],
     'Vous réfutez une objection financière dans votre éditorial.', 'Concession, then reversal. Oublier de + infinitive; with an inverted noun subject, no extra pronoun is needed after que.'),
])

PARTS = [O1, O2, O3, E1, E2, P1, P2]
tot = {s: sum(p['count'] for p in PARTS if p['section'] == s) for s in ('listening', 'reading', 'writing')}
assert tot == {'listening': 20, 'reading': 20, 'writing': 5}, tot
bank = {
  'slug': 'dalfc2', 'level': 'DALFC2', 'contentVersion': '2026.12.29',
  'notice': t(('Questions rédigées par Koto Quest d’après le DALF C2 (France Éducation international). Le vrai examen compte deux épreuves notées sur 50 : un oral (compte rendu d’un document sonore, point de vue et débat) et un texte à rédiger en 3 h 30 à partir d’un dossier. Ici, la compréhension et l’écriture sont évaluées en format à choix, et l’oral ne l’est pas. Ce n’est pas un sujet officiel.',
               'Questions written by Koto Quest, based on the DALF C2 (France Éducation international). The real exam has two tests marked out of 50: an oral (report on a recording, point of view and debate) and a text to be written in 3 h 30 from a file of documents. Here, comprehension and writing are assessed through multiple choice, and speaking is not assessed. This is not an official paper.')),
  'parts': PARTS,
}
json.dump(bank, open(os.path.join(ROOT, 'content/exams/dalfc2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
save_translations()
print(f"DALF C2 : {sum(len(p['questions']) for p in PARTS)} questions en banque ; examen de 20 + 20 + 5 questions")
