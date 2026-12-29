# Niveau DELF B1 (français, CECRL B1) : tour des provinces de France en bottes de sept lieues, à la rencontre des légendes que
# Perrault n'a pas écrites (korrigans, Mélusine, Gayant, Bayard, cigogne, dahu, Tarasque, Bête du Gévaudan). Mode histoire :
# le Chat botté et son ou sa secrétaire recueillent ces récits pour la grande Veillée (voir gen-story.py).
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/delfb1-level.py   (réécrit content/delfb1/delfb1.json)
from fr_common import *

REGION = 'Provinces de France'

# ═════════════════════════ 1 : Bretagne — raconter dans le bon ordre ═════════════════════════
W1 = WORLD('delfb1-w1', ('La ronde des Korrigans', 'The Korrigans’ dance'), REGION,
  ('Raconter une histoire dans l’ordre, revenir en arrière avec le plus-que-parfait et garder l’attention de celui qui écoute.', 'Tell a story in order, go back in time with the pluperfect and keep your listener’s attention.'),
  (('Le Vieux Korrigan', 'The Old Korrigan'), 'ë', ('Entre les pierres de Carnac, le Vieux Korrigan mélange le début et la fin de toutes les histoires. Raconte-lui la tienne dans l’ordre, et il te laissera sortir de la ronde.', 'Among the standing stones of Carnac, the Old Korrigan muddles the beginning and the end of every story. Tell him yours in order, and he will let you out of the dance.')),
  [CH('delfb1-w1-c1', ('Avant la nuit', 'Before nightfall'), [
    LESSON('fr-plus-que-parfait', ('J’avais oublié : le plus-que-parfait', 'J’avais oublié: the pluperfect'), ('Dire qu’une action s’est passée avant une autre.', 'Say that one action happened before another.'), 10, [
        'When a story is already in the past and you want to go further back, use the plus-que-parfait: avoir or être in the imparfait + past participle. J’avais oublié mes clés = I had forgotten my keys.',
        'The choice of avoir or être and the agreements are the same as in the passé composé: elle était partie, ils s’étaient perdus.',
        'French uses it more strictly than English. Quand je suis arrivé, le train était parti: the train left first, then I arrived. With quand je suis arrivé, le train est parti, it left as I arrived.',
      ], [
        FG('pqp-avoir', 'j’avais + participe passé', 'I had done… (pluperfect)'),
        FG('pqp-etre', 'j’étais parti / partie', 'I had left (pluperfect with être)'),
        F('la-veille', 'la veille', 'the day before'),
        F('la-legende', 'la légende', 'the legend'),
        F('la-pierre', 'la pierre', 'the stone'),
        F('s-apercevoir', 's’apercevoir', 'to notice, to realise'),
        F('se-perdre', 'se perdre', 'to get lost'),
        F('faire-demi-tour', 'faire demi-tour', 'to turn back'),
        F('le-lendemain', 'le lendemain', 'the next day, the day after'),
      ], [
        x('Quand nous sommes arrivés au village, la nuit était déjà tombée.', 'When we arrived in the village, night had already fallen.'),
        x('Je me suis aperçu que j’avais laissé la carte à l’hôtel la veille.', 'I noticed that I had left the map at the hotel the day before.'),
      ], [
        fill(CHOOSE, 'Elle ne reconnaissait pas la route, parce qu’elle n’＿ jamais venue.', ['était', 'avait', 'est'], 'Venir takes être, and the action came before: était venue.', 'She didn’t recognise the road because she had never been there.'),
        fill(CHOOSE, 'Il m’a rendu le livre que je lui ＿ prêté.', ['avais', 'ai', 'aurai'], 'The loan came before the return: plus-que-parfait.', 'He gave me back the book I had lent him.'),
        tf('Quand Yann a téléphoné, nous avions dîné.', 'They had finished dinner before Yann called.', True, 'Avions dîné is the plus-que-parfait: dinner came first.'),
        order('I noticed that I had lost my keys.', ['Je me suis aperçu', 'que', 'j’avais perdu', 'mes clés.'], 'First past action in the plus-que-parfait: j’avais perdu.'),
      ]),
    LESSON('fr-chronologie', ('Avant de partir, après avoir dansé : l’ordre des actions', 'Avant de partir, après avoir dansé: the order of events'), ('Situer deux actions l’une par rapport à l’autre.', 'Place two actions in relation to each other.'), 9, [
        'Before doing: avant de + infinitive. Avant de sortir, il a fermé la porte. After doing: après + avoir or être in the infinitive + past participle. Après avoir mangé, nous sommes sortis. Après être rentrée, elle a dormi.',
        'Both only work when the same person does the two actions. With a noun it is simpler: avant le dîner, après le film.',
        'Other markers: dès que (as soon as), jusqu’à (until, up to), à partir de (from … on), au bout de deux heures (after two hours, when they had gone by).',
      ], [
        FG('avant-de', 'avant de + infinitif', 'before doing…'),
        FG('apres-avoir', 'après avoir / être + participe passé', 'after doing…'),
        FG('des-que', 'dès que', 'as soon as'),
        F('jusqu-a', 'jusqu’à', 'until, as far as'),
        F('a-partir-de', 'à partir de', 'from … on, starting from'),
        F('au-bout-de', 'au bout de', 'after (a length of time), at the end of'),
        F('traverser', 'traverser', 'to cross'),
        F('s-arreter', 's’arrêter', 'to stop'),
        F('en-meme-temps', 'en même temps', 'at the same time'),
      ], [
        x('Après avoir traversé la forêt, ils se sont arrêtés au bord de la mer.', 'After crossing the forest, they stopped by the sea.'),
        x('Dès que la musique commence, tout le monde danse jusqu’à minuit.', 'As soon as the music starts, everyone dances until midnight.'),
      ], [
        fill(CHOOSE, 'Lave-toi les mains avant ＿ manger.', ['de', 'à', 'que'], 'Avant de + infinitive.', 'Wash your hands before eating.'),
        fill(CHOOSE, 'Après ＿ rentrée, Lucie a pris une douche.', ['être', 'avoir', 'est'], 'Rentrer takes être, so: après être rentrée.', 'After getting home, Lucie had a shower.'),
        fill(COMPLETE, 'Il a attendu longtemps ; ＿ deux heures, il est parti.', ['au bout de', 'dès que', 'à partir de'], 'Au bout de + a length of time: once it had gone by.', 'He waited a long time; after two hours he left.'),
        tf('Je t’appellerai dès que je serai arrivée.', 'She will call immediately after arriving.', True, 'Dès que = as soon as.'),
      ]),
  ]),
  CH('delfb1-w1-c2', ('Sortir de la ronde', 'Out of the dance'), [
    LESSON('fr-anecdote', ('Figure-toi que… : raconter une anecdote', 'Figure-toi que…: telling an anecdote'), ('Raconter une mésaventure et réagir à celle d’un autre.', 'Tell a story about something that went wrong, and react to someone else’s.'), 9, [
        'To catch someone’s attention: Figure-toi que… (You’ll never guess…), Tu ne devineras jamais ce qui m’est arrivé. To move on: tout à coup (all of a sudden), heureusement (luckily), malheureusement (unfortunately), finalement (in the end).',
        'To react: Ce n’est pas vrai ! C’est incroyable ! Quelle chance ! (What luck!), Quelle horreur ! Le pauvre ! And to keep the story going: Et alors ? Qu’est-ce qui s’est passé ensuite ?',
        'Arriver has a second meaning: to happen. Il m’est arrivé une chose bizarre = Something strange happened to me. It takes être.',
      ], [
        F('figure-toi-que', 'Figure-toi que…', 'Just imagine, … / You’ll never guess, …'),
        F('tout-a-coup', 'tout à coup', 'all of a sudden'),
        F('heureusement', 'heureusement', 'luckily'),
        F('malheureusement', 'malheureusement', 'unfortunately'),
        FG('il-m-est-arrive', 'il m’est arrivé…', '… happened to me'),
        F('incroyable', 'incroyable', 'unbelievable'),
        F('bizarre', 'bizarre', 'strange, odd'),
        F('la-chance', 'la chance', 'luck'),
        F('avoir-peur', 'avoir peur', 'to be afraid'),
      ], [
        x('Figure-toi que je me suis perdu entre les pierres et que quelqu’un chantait !', 'Just imagine: I got lost among the stones and someone was singing!'),
        x('Il m’est arrivé une histoire bizarre hier soir. — Ah bon ? Raconte !', 'Something odd happened to me last night. — Really? Tell me!'),
      ], [
        reply('Un ami', 'Figure-toi que j’ai retrouvé mon portefeuille dans le bus !', 'A friend tells you some good news.', ['C’est incroyable ! Tu as eu de la chance.', 'Quelle horreur ! Le pauvre !', 'Tu devrais acheter un billet.'], 'React to a happy ending: C’est incroyable, tu as eu de la chance.'),
        fill(CHOOSE, 'Il m’＿ arrivé quelque chose de drôle.', ['est', 'a', 'ai'], 'Arriver takes être, even when it means “to happen”.', 'Something funny happened to me.'),
        fill(COMPLETE, 'J’avais perdu mon passeport. ＿, un policier l’a retrouvé.', ['Heureusement', 'Malheureusement', 'Bizarre'], 'It ends well: heureusement.', 'I had lost my passport. Luckily, a policeman found it.'),
        tf('Tout à coup, la lumière s’est éteinte.', 'The light went out gradually.', False, 'Tout à coup = all of a sudden.'),
      ]),
  ])])

# ═════════════════════════ 2 : Poitou — rapporter des paroles ═════════════════════════
W2 = WORLD('delfb1-w2', ('Le secret de Mélusine', 'Mélusine’s secret'), REGION,
  ('Rapporter ce que quelqu’un a dit ou demandé, et parler de la confiance entre les gens.', 'Report what someone said or asked, and talk about trust between people.'),
  (('Mélusine la Fée', 'Mélusine the Fairy'), 'ï', ('Mélusine a bâti Lusignan en une nuit, mais son mari a trahi leur promesse et des rumeurs courent partout. Rapporte exactement ce que chacun a dit, sans un mot de trop, et la fée reviendra au château.', 'Mélusine built Lusignan in a single night, but her husband broke their promise and rumours are flying. Report exactly what each person said, without a word too many, and the fairy will come back to the castle.')),
  [CH('delfb1-w2-c1', ('Ce que dit la rumeur', 'What rumour says'), [
    LESSON('fr-discours-present', ('Elle dit que…, il demande si… : rapporter des paroles', 'Elle dit que…, il demande si…: reporting speech'), ('Transmettre ce que quelqu’un dit, demande ou ordonne.', 'Pass on what someone says, asks or orders.'), 9, [
        'A statement: dire que. « Je suis fatiguée » → Elle dit qu’elle est fatiguée. Que can never be left out. Change the pronouns and possessives as in English.',
        'A yes/no question: demander si (s’il, s’ils). Est-ce que disappears: « Est-ce que tu viens ? » → Il demande si tu viens. Qu’est-ce que becomes ce que, qu’est-ce qui becomes ce qui: Il demande ce que tu fais. Other question words stay: Il demande où tu vas.',
        'An order: dire de or demander de + infinitive. « Ferme la porte ! » → Elle me dit de fermer la porte. Negative: Elle me dit de ne pas entrer.',
      ], [
        FG('dire-que', 'dire que', 'to say that'),
        FG('demander-si', 'demander si', 'to ask whether'),
        FG('demander-ce-que', 'demander ce que / ce qui', 'to ask what'),
        FG('dire-de', 'dire de + infinitif', 'to tell (someone) to do'),
        F('le-secret', 'le secret', 'the secret'),
        F('la-rumeur', 'la rumeur', 'the rumour'),
        F('expliquer', 'expliquer', 'to explain'),
        F('repeter-verbe', 'répéter', 'to repeat'),
        F('prevenir', 'prévenir', 'to warn, to let know'),
      ], [
        x('Il me demande si je connais la légende et ce que j’en pense.', 'He asks me whether I know the legend and what I think of it.'),
        x('Mélusine lui dit de ne jamais entrer dans sa chambre le samedi.', 'Mélusine tells him never to go into her room on Saturdays.'),
      ], [
        fill(CHOOSE, '« Tu viens ? » Elle demande ＿ je viens.', ['si', 'que', 'est-ce que'], 'A yes/no question is reported with si.', '“Are you coming?” She asks whether I’m coming.'),
        fill(CHOOSE, 'Il veut savoir ＿ tu fais ce soir.', ['ce que', 'qu’est-ce que', 'quoi'], 'Qu’est-ce que becomes ce que in reported speech.', 'He wants to know what you are doing tonight.'),
        fill(CHOOSE, 'Le médecin me dit ＿ me reposer.', ['de', 'que', 'à'], 'A reported order: dire de + infinitive.', 'The doctor tells me to rest.'),
        order('She says that she doesn’t know him.', ['Elle dit', 'qu’', 'elle', 'ne le connaît pas.'], 'Que becomes qu’ before elle and cannot be left out.'),
      ]),
    LESSON('fr-discours-passe', ('Il a dit qu’il viendrait : rapporter au passé', 'Il a dit qu’il viendrait: reporting in the past'), ('Rapporter une conversation passée avec les bons temps.', 'Report a past conversation with the right tenses.'), 10, [
        'When the reporting verb is in the past, the tenses move back, as in English. Present → imparfait: « Je suis malade » → Il a dit qu’il était malade.',
        'Passé composé → plus-que-parfait: « J’ai fini » → Il a dit qu’il avait fini. Future → conditional: « Je viendrai » → Il a dit qu’il viendrait. The conditional = future stem + imparfait endings.',
        'Time words move too: hier → la veille, demain → le lendemain, aujourd’hui → ce jour-là, la semaine prochaine → la semaine suivante.',
      ], [
        FG('dit-imparfait', 'il a dit que + imparfait', 'he said that he was …'),
        FG('dit-pqp', 'il a dit que + plus-que-parfait', 'he said that he had …'),
        FG('dit-conditionnel', 'il a dit que + conditionnel', 'he said that he would …'),
        F('ce-jour-la', 'ce jour-là', 'that day'),
        F('suivant', 'suivant / suivante', 'following, next (in a series)'),
        F('annoncer', 'annoncer', 'to announce'),
        F('affirmer', 'affirmer', 'to state, to claim'),
        F('avouer', 'avouer', 'to confess, to admit'),
        F('mentir', 'mentir', 'to lie'),
      ], [
        x('Raymond a avoué qu’il avait regardé par la serrure.', 'Raymond confessed that he had looked through the keyhole.'),
        x('Elle m’avait dit qu’elle reviendrait le lendemain.', 'She had told me that she would come back the next day.'),
      ], [
        fill(CHOOSE, '« Je suis pressé. » Il a dit qu’il ＿ pressé.', ['était', 'est', 'sera'], 'Present → imparfait after a past reporting verb.', '“I’m in a hurry.” He said he was in a hurry.'),
        fill(CHOOSE, '« Je t’écrirai. » Elle a promis qu’elle m’＿.', ['écrirait', 'écrira', 'écrivait'], 'Future → conditional: écrirait.', '“I’ll write to you.” She promised that she would write to me.'),
        fill(COMPLETE, '« J’arrive demain. » Il a annoncé qu’il arrivait ＿.', ['le lendemain', 'la veille', 'hier'], 'Demain becomes le lendemain.', '“I’m arriving tomorrow.” He announced that he was arriving the next day.'),
        tf('Paul a affirmé qu’il avait payé.', 'According to Paul, the payment was already made.', True, 'Avait payé reports « J’ai payé »: it is done, according to him.'),
      ]),
  ]),
  CH('delfb1-w2-c2', ('La promesse', 'The promise'), [
    LESSON('fr-relations', ('Se faire confiance : amis, couple, famille', 'Se faire confiance: friends, couples, family'), ('Parler de ses relations, d’une dispute et d’une réconciliation.', 'Talk about relationships, an argument and making up.'), 9, [
        'With a plural subject, a reflexive verb often means “each other”: Ils se parlent (they talk to each other), Nous nous sommes disputés (we had an argument), Elles s’entendent bien (they get on well).',
        'In the passé composé, the participle does not agree if se means “to each other”: Ils se sont parlé (parler à quelqu’un), but Ils se sont rencontrés (rencontrer quelqu’un).',
        'Useful patterns: faire confiance à quelqu’un (to trust), promettre à quelqu’un de + infinitive, en vouloir à quelqu’un (to hold a grudge), s’excuser de + infinitive.',
      ], [
        F('faire-confiance', 'faire confiance à', 'to trust'),
        F('promettre', 'promettre', 'to promise'),
        F('s-entendre', 's’entendre bien', 'to get on well'),
        F('se-disputer', 'se disputer', 'to argue, to quarrel'),
        F('en-vouloir', 'en vouloir à', 'to be angry with, to hold a grudge against'),
        F('s-excuser', 's’excuser', 'to apologise'),
        F('pardonner', 'pardonner', 'to forgive'),
        FG('se-reciproque', 'ils se parlent', 'they talk to each other'),
        F('le-couple', 'le couple', 'the couple'),
      ], [
        x('Nous nous sommes disputés, mais il s’est excusé et je lui ai pardonné.', 'We had an argument, but he apologised and I forgave him.'),
        x('Je lui fais confiance : elle m’a promis de garder le secret.', 'I trust her: she promised me she would keep the secret.'),
      ], [
        fill(CHOOSE, 'Il m’a promis ＿ ne plus mentir.', ['de', 'à', 'que'], 'Promettre de + infinitive.', 'He promised me not to lie any more.'),
        fill(COMPLETE, 'Je suis encore fâché : je lui en ＿.', ['veux', 'peux', 'dois'], 'En vouloir à quelqu’un = to hold a grudge against someone.', 'I’m still cross: I’m holding it against him.'),
        tf('Ces deux sœurs s’entendent très bien.', 'They argue all the time.', False, 'S’entendre bien = to get on well.'),
        reply('Une amie', 'Tu m’en veux encore pour hier ?', 'A friend was late yesterday and is worried.', ['Non, je t’ai déjà pardonné.', 'Oui, j’en voudrais deux.', 'Non, je n’en ai pas.'], 'En vouloir à = to be angry with; it has nothing to do with wanting some.'),
      ]),
  ])])

# ═════════════════════════ 3 : Flandre — la fête et la vie collective ═════════════════════════
W3 = WORLD('delfb1-w3', ('Gayant, le géant de Douai', 'Gayant, the giant of Douai'), REGION,
  ('Décrire une fête et une tradition à la voix passive, s’engager dans une association et dire comment on fait les choses.', 'Describe a festival and a tradition in the passive, get involved in an association and say how things are done.'),
  (('Gayant le Géant', 'Gayant the Giant'), 'ù', ('Le géant d’osier de Douai ne peut avancer que si six porteurs marchent du même pas. Explique comment la fête est préparée, trouve des bénévoles, et le cortège repartira.', 'The wicker giant of Douai can only move if six bearers walk in step. Explain how the festival is prepared, find some volunteers, and the procession will set off again.')),
  [CH('delfb1-w3-c1', ('Un géant sans porteurs', 'A giant without bearers'), [
    LESSON('fr-passif', ('La fête est organisée par… : la voix passive', 'La fête est organisée par…: the passive'), ('Présenter une tradition, un monument ou un événement.', 'Present a tradition, a monument or an event.'), 10, [
        'The passive is être + past participle, which agrees with the subject. The tense is carried by être: Le géant est porté par six hommes (is carried), a été construit (was built), sera présenté (will be presented).',
        'The person who does it comes after par. If nobody is named, French often prefers on + active verb: On a construit ce pont en 1604, or a reflexive verb: Ça se mange froid (It is eaten cold).',
        'Only a direct object can become the subject. “I was given a book” has no word-for-word equivalent: say On m’a donné un livre.',
      ], [
        FG('passif-present', 'est / sont + participe passé', 'is / are done (passive)'),
        FG('passif-passe', 'a été + participe passé', 'was done, has been done (passive)'),
        FG('ca-se-mange', 'ça se mange, ça se dit', 'it is eaten, it is said (reflexive passive)'),
        F('la-tradition', 'la tradition', 'the tradition'),
        F('le-siecle', 'le siècle', 'the century'),
        F('organiser', 'organiser', 'to organise'),
        F('construire', 'construire', 'to build'),
        F('le-defile', 'le défilé', 'the parade'),
        F('avoir-lieu', 'avoir lieu', 'to take place'),
      ], [
        x('Le premier géant a été construit au seizième siècle.', 'The first giant was built in the sixteenth century.'),
        x('Le défilé a lieu en juillet ; il est organisé par les habitants.', 'The parade takes place in July; it is organised by the residents.'),
      ], [
        fill(CHOOSE, 'Les costumes ＿ été cousus à la main.', ['ont', 'sont', 'étaient'], 'Passive in the passé composé: ont été + participle.', 'The costumes were sewn by hand.'),
        fill(CHOOSE, 'La ville est ＿ par des milliers de touristes.', ['visitée', 'visité', 'visiter'], 'The participle agrees with la ville.', 'The town is visited by thousands of tourists.'),
        fill(COMPLETE, 'La fête ＿ lieu tous les ans.', ['a', 'est', 'fait'], 'Avoir lieu = to take place.', 'The festival takes place every year.'),
        tf('Le pont sera construit l’année prochaine.', 'The bridge already exists.', False, 'Sera construit is a future passive: will be built.'),
      ]),
    LESSON('fr-associations', ('Donner un coup de main : la vie associative', 'Donner un coup de main: clubs and volunteering'), ('Parler d’un engagement et proposer son aide.', 'Talk about getting involved and offer your help.'), 8, [
        'France has more than a million associations: non-profit clubs for sport, culture or solidarity. Their volunteers are des bénévoles; faire du bénévolat is to volunteer.',
        'To join: s’inscrire à (to sign up for), adhérer à (to become a member of), participer à (to take part in), s’occuper de (to take care of). Watch the prepositions: with y and en, J’y participe, Je m’en occupe.',
        'To offer help: Je peux vous donner un coup de main ? (Can I give you a hand?), Si vous avez besoin de quelqu’un…, N’hésitez pas à m’appeler.',
      ], [
        F('l-association', 'l’association', 'the association, the club'),
        F('le-benevole', 'le bénévole / la bénévole', 'the volunteer'),
        F('s-inscrire', 's’inscrire', 'to sign up, to enrol'),
        F('participer', 'participer à', 'to take part in'),
        F('s-occuper', 's’occuper de', 'to take care of, to deal with'),
        F('avoir-besoin', 'avoir besoin de', 'to need'),
        F('coup-de-main', 'donner un coup de main', 'to give a hand'),
        F('n-hesitez-pas', 'N’hésitez pas à…', 'Don’t hesitate to…, Feel free to…'),
        F('gratuit', 'gratuit / gratuite', 'free (of charge)'),
      ], [
        x('Nous avons besoin de bénévoles pour s’occuper des enfants.', 'We need volunteers to look after the children.'),
        x('Je participe à cette association depuis deux ans : je m’occupe du journal.', 'I have been part of this association for two years: I look after the newsletter.'),
      ], [
        fill(CHOOSE, 'Les réunions ? J’＿ participe chaque mois.', ['y', 'en', 'les'], 'Participer à → y.', 'The meetings? I take part in them every month.'),
        fill(CHOOSE, 'Ne t’inquiète pas pour les boissons : je m’＿ occupe.', ['en', 'y', 'le'], 'S’occuper de → en.', 'Don’t worry about the drinks: I’ll take care of them.'),
        reply('L’organisatrice', 'Il nous manque deux personnes pour porter le géant…', 'The organiser is short of helpers.', ['Je peux vous donner un coup de main !', 'Vous me manquez aussi.', 'Je prends deux géants, merci.'], 'Donner un coup de main = to give a hand.'),
        tf('L’entrée est gratuite pour les bénévoles.', 'Volunteers pay to get in.', False, 'Gratuit = free of charge.'),
      ]),
  ]),
  CH('delfb1-w3-c2', ('Du même pas', 'In step'), [
    LESSON('fr-gerondif', ('En marchant, en chantant : le gérondif', 'En marchant, en chantant: the gerund'), ('Dire comment on fait quelque chose, ou ce que l’on fait en même temps.', 'Say how you do something, or what you do at the same time.'), 9, [
        'The gérondif is en + the nous stem of the present + -ant: nous marchons → en marchant, nous finissons → en finissant. Three exceptions: en étant, en ayant, en sachant.',
        'It says when (Je lis en mangeant = I read while eating) or how (J’ai appris le français en écoutant des chansons = by listening to songs). The subject of both verbs must be the same.',
        'With tout, it insists on doing two things at once or on a contrast: Tout en souriant, il a refusé. Do not use -ant for “I am working”: that is just je travaille.',
      ], [
        FG('gerondif', 'en + -ant', 'while doing, by doing'),
        FG('gerondif-irr', 'en étant / en ayant / en sachant', 'by being / by having / by knowing'),
        F('avancer', 'avancer', 'to move forward'),
        F('la-foule', 'la foule', 'the crowd'),
        F('chanter', 'chanter', 'to sing'),
        F('sourire', 'sourire', 'to smile'),
        F('le-succes', 'le succès', 'the success'),
        F('la-maniere', 'la manière', 'the way, the manner'),
        F('s-entrainer', 's’entraîner', 'to practise, to train'),
      ], [
        x('Les porteurs avancent en chantant pour garder le rythme.', 'The bearers move forward singing, to keep the rhythm.'),
        x('C’est en s’entraînant tous les jours qu’on fait des progrès.', 'It is by practising every day that you make progress.'),
      ], [
        fill(CHOOSE, 'Il s’est blessé en ＿ dans l’escalier.', ['tombant', 'tomber', 'tombé'], 'En + -ant tells you how it happened.', 'He hurt himself falling down the stairs.'),
        fill(CHOOSE, 'En ＿ plus tôt, tu auras le premier train.', ['partant', 'partir', 'partiras'], 'Nous partons → en partant: by leaving.', 'By leaving earlier, you will catch the first train.'),
        tf('Elle écoute la radio en conduisant.', 'She does one thing, then the other.', False, 'The gérondif shows two actions at the same time.'),
        order('I learned to cook by watching my mother.', ['J’ai appris', 'à cuisiner', 'en regardant', 'ma mère.'], 'By + -ing = en + -ant.'),
      ]),
  ])])

# ═════════════════════════ 4 : Ardennes — préciser, relier ═════════════════════════
W4 = WORLD('delfb1-w4', ('Le cheval Bayard', 'Bayard the horse'), REGION,
  ('Relier ses phrases avec dont, ce qui et ce que, et utiliser deux pronoms à la suite.', 'Link sentences with dont, ce qui and ce que, and use two pronouns in a row.'),
  (('Bayard le Cheval', 'Bayard the Horse'), 'ÿ', ('Bayard portait les quatre fils Aymon sur son dos et franchissait la Meuse d’un bond. Il ne laisse monter que ceux qui savent relier leurs phrases sans tomber entre deux.', 'Bayard carried the four sons of Aymon on his back and cleared the Meuse in one leap. He only lets you ride if you can link your sentences without falling between two of them.')),
  [CH('delfb1-w4-c1', ('Quatre frères sur un dos', 'Four brothers on one back'), [
    LESSON('fr-dont', ('Le cheval dont je parle : dont', 'Le cheval dont je parle: dont'), ('Donner une précision avec dont.', 'Add a detail with dont.'), 10, [
        'Dont replaces de + a noun. Use it with verbs built with de: parler de, avoir besoin de, se souvenir de, avoir peur de, rêver de. Le cheval dont je parle = the horse I’m talking about.',
        'It also means “whose”: un homme dont le frère est célèbre (a man whose brother is famous). The word order stays normal, with an article: dont le frère, not “dont frère”.',
        'With numbers: Il a quatre fils, dont deux jumeaux (four sons, two of them twins). Compare: le livre que je lis (lire quelque chose), le livre dont j’ai besoin (avoir besoin de).',
      ], [
        FG('dont-verbe', 'dont + verbe avec de', '(that) … about, … of (dont)'),
        FG('dont-possession', 'dont le / la / les', 'whose'),
        F('le-cheval', 'le cheval / les chevaux', 'the horse(s)'),
        F('rever-de', 'rêver de', 'to dream of'),
        F('la-riviere', 'la rivière', 'the river'),
        F('le-courage', 'le courage', 'courage'),
        F('fier', 'fier / fière', 'proud'),
        F('sauter', 'sauter', 'to jump'),
        F('le-chevalier', 'le chevalier', 'the knight'),
      ], [
        x('C’est un voyage dont je rêve depuis longtemps.', 'It’s a journey I have been dreaming of for a long time.'),
        x('Voici le chevalier dont le cheval peut sauter la rivière.', 'Here is the knight whose horse can jump the river.'),
      ], [
        fill(CHOOSE, 'Voilà les outils ＿ vous avez besoin.', ['dont', 'que', 'qui'], 'Avoir besoin de → dont.', 'Here are the tools you need.'),
        fill(CHOOSE, 'Le film ＿ j’ai vu hier était très long.', ['que', 'dont', 'qui'], 'Voir takes a direct object, so: que.', 'The film I saw yesterday was very long.'),
        fill(CHOOSE, 'J’ai une amie ＿ le père est boulanger.', ['dont', 'que', 'où'], 'Whose = dont + article + noun.', 'I have a friend whose father is a baker.'),
        tf('Il a trois enfants, dont une fille.', 'Two of the children are boys.', True, 'Dont une fille = one of them a girl; the other two are boys.'),
      ]),
    LESSON('fr-ce-qui', ('Ce qui m’étonne, c’est… : mettre en relief', 'Ce qui m’étonne, c’est…: adding emphasis'), ('Insister sur une idée avec ce qui, ce que, ce dont.', 'Stress an idea with ce qui, ce que, ce dont.'), 9, [
        'When “what” means “the thing that”, French says ce qui (subject), ce que (object) or ce dont (with de): Je comprends ce qui se passe. Dis-moi ce que tu veux. C’est ce dont j’ai besoin.',
        'To stress something, start with it and pick it up with c’est: Ce qui m’étonne, c’est son courage. Ce que j’aime, c’est marcher.',
        'You can also frame a word with c’est… qui or c’est… que: C’est Bayard qui a sauté. C’est à Bogny que l’histoire se passe. French does with words what English does with the voice.',
      ], [
        FG('ce-qui', 'ce qui + verbe', 'what, the thing that (subject)'),
        FG('ce-que', 'ce que + sujet', 'what, the thing that (object)'),
        FG('c-est-qui-que', 'c’est… qui / c’est… que', 'it is … who / it is … that (emphasis)'),
        F('se-passer', 'se passer', 'to happen, to go on'),
        F('etonner', 'étonner', 'to surprise, to amaze'),
        F('plaire', 'plaire à', 'to please, to appeal to'),
        F('compter', 'compter', 'to matter, to count'),
        F('la-liberte', 'la liberté', 'freedom'),
        F('l-essentiel', 'l’essentiel', 'the main thing'),
      ], [
        x('Ce qui me plaît dans cette région, c’est le calme de la forêt.', 'What I like about this region is the quiet of the forest.'),
        x('Je n’ai pas compris ce que le guide a dit.', 'I didn’t understand what the guide said.'),
      ], [
        fill(CHOOSE, '＿ compte, c’est d’arriver ensemble.', ['Ce qui', 'Ce que', 'Ce dont'], 'Subject of compte: ce qui.', 'What matters is arriving together.'),
        fill(CHOOSE, 'Tu sais ＿ je préfère ? La montagne.', ['ce que', 'ce qui', 'quoi'], 'Object of je préfère: ce que.', 'Do you know what I prefer? The mountains.'),
        order('It is in July that the festival takes place.', ['C’est', 'en juillet', 'que la fête', 'a lieu.'], 'C’est … que frames the part you want to stress.'),
        reply('Un voyageur', 'Qu’est-ce qui vous plaît le plus ici ?', 'A traveller asks what you like most.', ['Ce que j’aime, c’est la rivière.', 'S’il vous plaît, monsieur.', 'Je plais à la rivière.'], 'Ce que j’aime, c’est… puts the answer in the spotlight.'),
      ]),
  ]),
  CH('delfb1-w4-c2', ('Le grand saut', 'The great leap'), [
    LESSON('fr-doubles-pronoms', ('Je te le donne : deux pronoms ensemble', 'Je te le donne: two pronouns together'), ('Utiliser deux pronoms dans la bonne place.', 'Put two pronouns in the right order.'), 10, [
        'Before the verb, me, te, nous, vous come first, then le, la, les, then lui, leur, then y, en: Il me le donne, je te les envoie, je le lui dis, il y en a.',
        'With two third-person pronouns, the thing comes first: Je donne la clé à Paul → Je la lui donne. With a compound tense, both go before the auxiliary: Je la lui ai donnée. The participle agrees with la.',
        'In a positive order, they follow the verb, joined by hyphens, and me becomes moi: Donne-le-moi ! Dites-le-lui ! In the negative, back to normal: Ne me le donne pas.',
      ], [
        FG('me-le', 'il me le donne', 'he gives it to me'),
        FG('le-lui', 'je le lui dis', 'I tell him it, I tell her so'),
        FG('donne-le-moi', 'Donne-le-moi !', 'Give it to me!'),
        FG('je-t-en', 'je t’en donne', 'I give you some'),
        F('montrer', 'montrer', 'to show'),
        F('rendre', 'rendre', 'to give back'),
        F('offrir', 'offrir', 'to give (as a present), to offer'),
        F('emprunter', 'emprunter', 'to borrow'),
        F('l-objet', 'l’objet', 'the object, the item'),
      ], [
        x('Tu as rendu les livres à Claire ? — Oui, je les lui ai rendus hier.', 'Did you give Claire her books back? — Yes, I gave them back to her yesterday.'),
        x('Cette carte est magnifique. Tu me la montres ?', 'That map is magnificent. Will you show it to me?'),
      ], [
        fill(COMPLETE, 'La photo ? Je ＿ ai envoyée ce matin.', ['la leur', 'leur la', 'les leur'], 'Third person: the thing (la) comes before the person (leur).', 'The photo? I sent it to them this morning.'),
        fill(COMPLETE, 'Ce secret, il ne veut pas ＿ dire.', ['me le', 'le me', 'moi le'], 'Me comes before le, and both before the infinitive: me le dire.', 'He won’t tell me that secret.'),
        fill(COMPLETE, 'J’ai besoin de cette clé : ＿ !', ['donne-la-moi', 'donne-moi-la', 'me la donne'], 'Positive order: verb, thing, person.', 'I need that key: give it to me!'),
        order('I will talk to him about it tomorrow.', ['Je', 'lui en', 'parlerai', 'demain.'], 'Lui comes before en, and both before the verb.'),
      ]),
  ])])

# ═════════════════════════ 5 : Alsace — émotions et subjonctif ═════════════════════════
W5 = WORLD('delfb1-w5', ('La Cigogne d’Alsace', 'The Stork of Alsace'), REGION,
  ('Exprimer une nécessité, un souhait ou une émotion avec le subjonctif, et choisir entre subjonctif et indicatif.', 'Express need, wishes or emotions with the subjunctive, and choose between subjunctive and indicative.'),
  (('La Cigogne inquiète', 'The Anxious Stork'), 'æ', ('La Cigogne a peur que l’hiver arrive, que le nid tombe, que tu partes… Dis-lui ce qu’il faut qu’elle fasse et rassure-la : elle dormira enfin, sur une patte.', 'The Stork is afraid that winter will come, that the nest will fall, that you will leave… Tell her what she needs to do and reassure her: she will sleep at last, on one leg.')),
  [CH('delfb1-w5-c1', ('Le nid sur le toit', 'The nest on the roof'), [
    LESSON('fr-subjonctif', ('Il faut que tu viennes : le subjonctif', 'Il faut que tu viennes: the subjunctive'), ('Exprimer une nécessité ou une volonté.', 'Express a need or what you want someone to do.'), 11, [
        'After il faut que, vouloir que, il est important que…, French uses the subjunctive. Take the ils form of the present, drop -ent, add -e, -es, -e, -ions, -iez, -ent: ils finissent → que je finisse, ils prennent → que je prenne.',
        'Irregular: être → que je sois, avoir → que j’aie, aller → que j’aille, faire → que je fasse, pouvoir → que je puisse, savoir → que je sache.',
        'English often uses an infinitive: I want you to come = Je veux que tu viennes. If the subject is the same, French uses the infinitive too: Je veux venir.',
      ], [
        FG('il-faut-que', 'il faut que + subjonctif', '… must, it is necessary that …'),
        FG('vouloir-que', 'je veux que + subjonctif', 'I want (someone) to …'),
        FG('subj-etre', 'que je sois / que j’aie', '(that) I be / (that) I have (subjunctive)'),
        FG('subj-faire', 'que j’aille / que je fasse', '(that) I go / (that) I do (subjunctive)'),
        F('le-toit', 'le toit', 'the roof'),
        F('l-oiseau', 'l’oiseau / les oiseaux', 'the bird(s)'),
        F('necessaire', 'nécessaire', 'necessary'),
        F('important', 'important / importante', 'important'),
        F('proteger', 'protéger', 'to protect'),
      ], [
        x('Il faut que nous fassions quelque chose pour protéger ce nid.', 'We must do something to protect this nest.'),
        x('Je voudrais que tu sois là pour la fête.', 'I would like you to be there for the party.'),
      ], [
        fill(CHOOSE, 'Il faut que tu ＿ chez le médecin.', ['ailles', 'vas', 'iras'], 'Il faut que + subjunctive: aller → que tu ailles.', 'You must go to the doctor’s.'),
        fill(CHOOSE, 'Mes parents veulent que je ＿ mes études.', ['finisse', 'finis', 'finirai'], 'Vouloir que + subjunctive: que je finisse.', 'My parents want me to finish my studies.'),
        fill(CHOOSE, 'Je veux ＿ ce soir.', ['sortir', 'que je sorte', 'sors'], 'Same subject: infinitive, not que + subjunctive.', 'I want to go out tonight.'),
        tf('Il est important que vous soyez à l’heure.', 'Being on time matters.', True, 'Soyez is the subjunctive of être.'),
      ]),
    LESSON('fr-emotions', ('J’ai peur qu’elle parte : dire ses émotions', 'J’ai peur qu’elle parte: saying how you feel'), ('Exprimer la joie, la peur, la surprise ou la déception.', 'Express joy, fear, surprise or disappointment.'), 9, [
        'Feelings about what someone else does also take the subjunctive: Je suis content que tu sois là, J’ai peur qu’il soit malade, Je regrette que vous partiez.',
        'If you are talking about yourself, use de + infinitive: Je suis contente d’être là. J’ai peur de tomber.',
        'Adjectives: heureux (happy), déçu (disappointed), inquiet (worried), surpris (surprised), en colère (angry). Ça me rend triste = It makes me sad: rendre + adjective.',
      ], [
        FG('content-que', 'je suis content que + subjonctif', 'I’m glad that …'),
        FG('avoir-peur-que', 'j’ai peur que + subjonctif', 'I’m afraid that …'),
        F('heureux', 'heureux / heureuse', 'happy'),
        F('triste', 'triste', 'sad'),
        F('decu', 'déçu / déçue', 'disappointed'),
        F('inquiet', 'inquiet / inquiète', 'worried'),
        F('surpris', 'surpris / surprise', 'surprised'),
        F('en-colere', 'en colère', 'angry'),
        F('regretter', 'regretter', 'to regret, to be sorry'),
      ], [
        x('Je suis heureuse que vous ayez trouvé la maison !', 'I’m happy that you found the house!'),
        x('Elle est déçue de ne pas pouvoir venir.', 'She is disappointed that she can’t come.'),
      ], [
        fill(CHOOSE, 'Je suis triste que tu ＿ déjà.', ['partes', 'pars', 'partiras'], 'An emotion about someone else: subjunctive.', 'I’m sad that you are leaving already.'),
        fill(CHOOSE, 'Nous sommes contents ＿ vous voir.', ['de', 'que', 'à'], 'Same subject: de + infinitive.', 'We are glad to see you.'),
        fill(COMPLETE, 'Il n’a pas eu le poste : il est très ＿.', ['déçu', 'heureux', 'surprise'], 'Déçu = disappointed.', 'He didn’t get the job: he is very disappointed.'),
        reply('La Cigogne', 'J’ai peur que la tempête fasse tomber mon nid !', 'The Stork is worried.', ['Ne soyez pas inquiète, il est solide.', 'Je suis déçu de votre nid.', 'Oui, il faut qu’il tombe.'], 'Reassure her: Ne soyez pas inquiète (subjunctive form used as an order).'),
      ]),
  ]),
  CH('delfb1-w5-c2', ('Le retour du printemps', 'Spring is back'), [
    LESSON('fr-esperer', ('J’espère que…, je ne crois pas que… : quel mode ?', 'J’espère que…, je ne crois pas que…: which mood?'), ('Choisir entre l’indicatif et le subjonctif.', 'Choose between the indicative and the subjunctive.'), 10, [
        'Certainty takes the indicative: je sais que, je pense que, je crois que, il est clair que, and also espérer que: J’espère que tu viendras (not the subjunctive!).',
        'Doubt and the negative form of penser and croire take the subjunctive: Je ne pense pas que ce soit vrai. Je doute qu’il vienne. Il est possible qu’il pleuve. But Il est probable qu’il pleuvra.',
        'For wishes: souhaiter que + subjunctive (Je souhaite qu’il guérisse) and the set phrases Pourvu que… ! (Let’s hope…!), Que… ! as in Qu’il vienne !',
      ], [
        FG('esperer-que', 'j’espère que + indicatif', 'I hope that …'),
        FG('ne-pas-penser-que', 'je ne pense pas que + subjonctif', 'I don’t think that …'),
        FG('il-est-possible-que', 'il est possible que + subjonctif', '… may, it is possible that …'),
        FG('pourvu-que', 'pourvu que + subjonctif !', 'let’s hope …!'),
        F('souhaiter', 'souhaiter', 'to wish'),
        F('douter', 'douter', 'to doubt'),
        F('probable', 'probable', 'likely'),
        F('l-avenir', 'l’avenir', 'the future'),
        F('l-espoir', 'l’espoir', 'hope'),
      ], [
        x('Je ne crois pas que les cigognes reviennent avant mars.', 'I don’t think the storks will come back before March.'),
        x('J’espère que tu réussiras ton examen. — Pourvu que ce soit facile !', 'I hope you pass your exam. — Let’s hope it’s easy!'),
      ], [
        fill(CHOOSE, 'J’espère qu’il ＿ beau dimanche.', ['fera', 'fasse', 'faire'], 'Espérer que + indicative, here the future.', 'I hope the weather will be fine on Sunday.'),
        fill(CHOOSE, 'Je ne pense pas qu’elle ＿ raison.', ['ait', 'a', 'aura'], 'Ne pas penser que + subjunctive: avoir → qu’elle ait.', 'I don’t think she is right.'),
        fill(CHOOSE, 'Il est possible que nous ＿ en retard.', ['soyons', 'sommes', 'serons'], 'Il est possible que + subjunctive.', 'We may be late.'),
        tf('Je doute qu’il vienne.', 'The speaker is sure that he is coming.', False, 'Douter = to doubt, followed by the subjunctive.'),
      ]),
  ])])

# ═════════════════════════ 6 : Alpes — hypothèses ═════════════════════════
W6 = WORLD('delfb1-w6', ('Le Dahu des Alpes', 'The Dahu of the Alps'), REGION,
  ('Imaginer, faire des hypothèses, conseiller et exprimer un regret avec le conditionnel.', 'Imagine, make hypotheses, give advice and express regret with the conditional.'),
  (('Le Dahu farceur', 'The Prankster Dahu'), 'Ë', ('Avec ses pattes plus courtes d’un côté, le Dahu ne peut tourner que dans un sens autour de la montagne. Que ferait-il s’il se retournait ? Seules tes hypothèses peuvent l’attraper.', 'With shorter legs on one side, the Dahu can only go one way round the mountain. What would he do if he turned round? Only your hypotheses can catch him.')),
  [CH('delfb1-w6-c1', ('La montagne penchée', 'The sloping mountain'), [
    LESSON('fr-conditionnel', ('On pourrait, ce serait : le conditionnel', 'On pourrait, ce serait: the conditional'), ('Proposer, conseiller et donner une information non confirmée.', 'Suggest, advise and give unconfirmed information.'), 9, [
        'The conditional is the future stem + the imparfait endings: je partirai → je partirais, il sera → il serait, nous irons → nous irions.',
        'It makes a suggestion: On pourrait faire une randonnée. Ça te dirait de… ? (Would you fancy…?). It gives advice: À ta place, je prendrais un guide (If I were you…). It expresses a dream: J’adorerais vivre ici.',
        'In the news, it signals something not confirmed: Le dahu serait de retour = The dahu is reportedly back.',
      ], [
        FG('cond-present', 'je partirais / il serait', 'I would leave / he would be'),
        FG('a-ta-place', 'à ta place, je + conditionnel', 'if I were you, I would …'),
        FG('ca-te-dirait', 'Ça te dirait de… ?', 'Would you fancy …?'),
        F('proposer', 'proposer', 'to suggest'),
        F('conseiller', 'conseiller', 'to advise, to recommend'),
        F('la-randonnee', 'la randonnée', 'the hike'),
        F('le-sommet', 'le sommet', 'the summit, the top'),
        F('la-neige', 'la neige', 'the snow'),
        F('l-animal', 'l’animal / les animaux', 'the animal(s)'),
      ], [
        x('Ça te dirait de monter jusqu’au sommet demain ?', 'Would you fancy climbing to the summit tomorrow?'),
        x('À ta place, je ne partirais pas sans carte : il y a encore de la neige.', 'If I were you, I wouldn’t go without a map: there’s still snow.'),
      ], [
        fill(CHOOSE, 'À votre place, je ＿ un manteau.', ['prendrais', 'prendrai', 'prenais'], 'Advice: à votre place + conditional.', 'If I were you, I would take a coat.'),
        fill(CHOOSE, 'On ＿ partir à huit heures, non ?', ['pourrait', 'pourra', 'pouvait'], 'A suggestion: on pourrait + infinitive.', 'We could leave at eight, couldn’t we?'),
        reply('Une amie', 'Ça te dirait de faire une randonnée samedi ?', 'A friend suggests an outing.', ['Oui, ce serait super !', 'Oui, je lui dirais.', 'Samedi me dirait non.'], 'Ça te dirait de… ? = Would you fancy…? Accept with Ce serait super.'),
        tf('Le ministre serait malade.', 'The news has been officially confirmed.', False, 'The conditional marks unconfirmed information: he is reportedly ill.'),
      ]),
    LESSON('fr-si-imparfait', ('Si j’avais des ailes… : imaginer', 'Si j’avais des ailes…: imagining'), ('Faire une hypothèse sur le présent ou l’avenir.', 'Make a hypothesis about the present or the future.'), 9, [
        'To imagine something unreal: si + imparfait, then the conditional. Si j’avais le temps, je voyagerais = If I had time, I would travel.',
        'Never put the conditional right after si. The two halves can be swapped: Je voyagerais si j’avais le temps.',
        'Compare: Si tu viens, on ira au lac (it may well happen) and Si tu venais, on irait au lac (less likely). Si + imparfait alone is a suggestion: Et si on partait ? = How about leaving?',
      ], [
        FG('si-imparfait', 'si + imparfait, conditionnel', 'if I had …, I would …'),
        FG('et-si-on', 'Et si on + imparfait ?', 'How about …?'),
        F('imaginer', 'imaginer', 'to imagine'),
        F('le-reve', 'le rêve', 'the dream'),
        F('voler', 'voler', 'to fly (also: to steal)'),
        F('attraper', 'attraper', 'to catch'),
        F('possible', 'possible / impossible', 'possible / impossible'),
        F('la-montagne', 'la montagne', 'the mountain'),
        F('le-lac', 'le lac', 'the lake'),
      ], [
        x('Si le dahu se retournait, il tomberait de la montagne.', 'If the dahu turned round, he would fall off the mountain.'),
        x('Et si on se baignait dans le lac ? — Tu imagines ? L’eau est à dix degrés !', 'How about a swim in the lake? — Can you imagine? The water is ten degrees!'),
      ], [
        fill(CHOOSE, 'Si j’＿ plus d’argent, j’achèterais cette maison.', ['avais', 'aurais', 'aurai'], 'Si + imparfait, never the conditional.', 'If I had more money, I would buy that house.'),
        fill(CHOOSE, 'Si tu étais un animal, tu ＿ quoi ?', ['serais', 'étais', 'seras'], 'Si + imparfait → conditional in the other half.', 'If you were an animal, what would you be?'),
        fill(CHOOSE, 'Et si on ＿ au cinéma ce soir ?', ['allait', 'irait', 'ira'], 'Et si on + imparfait = How about…?', 'How about going to the cinema tonight?'),
        order('If I lived here, I would be happy.', ['Si', 'j’habitais ici,', 'je serais', 'heureux.'], 'Si + imparfait, then the conditional.'),
      ]),
  ]),
  CH('delfb1-w6-c2', ('Le demi-tour', 'The U-turn'), [
    LESSON('fr-regrets', ('J’aurais dû… : regrets et reproches', 'J’aurais dû…: regrets and reproaches'), ('Exprimer un regret ou un reproche sur le passé.', 'Express a regret or a reproach about the past.'), 10, [
        'The past conditional is avoir or être in the conditional + past participle: j’aurais aimé, elle serait venue. It talks about what did not happen.',
        'Regret or reproach: J’aurais dû partir plus tôt (I should have left earlier). Tu aurais pu m’appeler ! (You could have called me!). J’aurais voulu te voir (I would have liked to see you).',
        'A hypothesis about the past: si + plus-que-parfait, then the past conditional. Si j’avais su, je ne serais pas venu = If I had known, I wouldn’t have come.',
      ], [
        FG('aurais-du', 'j’aurais dû + infinitif', 'I should have …'),
        FG('aurais-pu', 'tu aurais pu + infinitif', 'you could have …'),
        FG('si-pqp', 'si + plus-que-parfait, conditionnel passé', 'if I had done …, I would have …'),
        F('le-regret', 'le regret', 'the regret'),
        F('l-erreur', 'l’erreur', 'the mistake'),
        F('se-tromper', 'se tromper', 'to be mistaken, to get it wrong'),
        F('tant-pis', 'Tant pis !', 'Too bad!, Never mind!'),
        F('eviter', 'éviter', 'to avoid'),
        F('la-prochaine-fois', 'la prochaine fois', 'next time'),
      ], [
        x('Nous aurions dû faire demi-tour avant la nuit.', 'We should have turned back before nightfall.'),
        x('Si tu m’avais prévenue, j’aurais évité cette erreur.', 'If you had warned me, I would have avoided that mistake.'),
      ], [
        fill(CHOOSE, 'Tu ＿ dû me le dire !', ['aurais', 'avais', 'auras'], 'A reproach: past conditional, tu aurais dû.', 'You should have told me!'),
        fill(CHOOSE, 'Si j’＿ su, je serais resté chez moi.', ['avais', 'aurais', 'ai'], 'Si + plus-que-parfait: si j’avais su.', 'If I had known, I would have stayed at home.'),
        tf('Elle aurait pu gagner.', 'She won.', False, 'Aurait pu gagner = could have won, but did not.'),
        reply('Un randonneur', 'Le refuge est fermé ! J’aurais dû téléphoner…', 'A hiker finds the mountain hut closed.', ['Tant pis ! La prochaine fois, on vérifiera.', 'Oui, vous auriez fermé.', 'J’ai déjà dîné, merci bien.'], 'Tant pis = never mind; la prochaine fois looks ahead.'),
      ]),
  ])])

# ═════════════════════════ 7 : Provence — but, conséquence, opposition ═════════════════════════
W7 = WORLD('delfb1-w7', ('La Tarasque de Provence', 'The Tarasque of Provence'), REGION,
  ('Exprimer un but, une conséquence ou une opposition, et parler de la nature à protéger.', 'Express purpose, consequence or contrast, and talk about protecting nature.'),
  (('La Tarasque', 'The Tarasque'), 'Ù', ('Tête de lion, carapace de tortue et six pattes : la Tarasque terrorisait Tarascon, jusqu’à ce que quelqu’un lui parle doucement. Explique-lui pourquoi, pour quoi et malgré quoi, et elle te suivra comme un agneau.', 'With a lion’s head, a turtle’s shell and six legs, the Tarasque terrorised Tarascon, until someone spoke to her gently. Explain the why, the what-for and the in-spite-of, and she will follow you like a lamb.')),
  [CH('delfb1-w7-c1', ('Au bord du Rhône', 'On the banks of the Rhône'), [
    LESSON('fr-but-consequence', ('Pour que tu comprennes : but et conséquence', 'Pour que tu comprennes: purpose and result'), ('Dire dans quel but on agit et avec quel résultat.', 'Say why you act and with what result.'), 9, [
        'Purpose, same subject: pour or afin de + infinitive: J’économise afin de voyager. Different subject: pour que or afin que + subjunctive: Je parle lentement pour que tu comprennes.',
        'Result: donc, alors, c’est pourquoi (that is why), si bien que + indicative (so that, with the result that): Il a plu, si bien que le fleuve a débordé.',
        'Intensity + result: si or tellement + adjective + que: Il fait si chaud que personne ne sort. With a noun, tellement de or tant de: Il y a tellement de bruit que je n’entends rien.',
      ], [
        FG('pour-que', 'pour que + subjonctif', 'so that (purpose)'),
        FG('afin-de', 'afin de + infinitif', 'in order to'),
        FG('si-bien-que', 'si bien que', 'with the result that'),
        FG('tellement-que', 'tellement… que', 'so … that'),
        F('c-est-pourquoi', 'c’est pourquoi', 'that is why'),
        F('le-but', 'le but', 'the goal, the aim'),
        F('le-resultat', 'le résultat', 'the result'),
        F('le-fleuve', 'le fleuve', 'the (large) river flowing to the sea'),
        F('empecher', 'empêcher', 'to prevent'),
      ], [
        x('Marthe chante doucement pour que la bête n’ait pas peur.', 'Martha sings softly so that the beast won’t be afraid.'),
        x('La Tarasque était tellement grande que les bateaux ne pouvaient plus passer.', 'The Tarasque was so big that boats could no longer get through.'),
      ], [
        fill(CHOOSE, 'Je t’explique pour que tu ＿ choisir.', ['puisses', 'peux', 'pourras'], 'Pour que + subjunctive: pouvoir → que tu puisses.', 'I’m explaining so that you can choose.'),
        fill(CHOOSE, 'Il s’entraîne ＿ gagner la course.', ['afin de', 'afin que', 'si bien que'], 'Same subject: afin de + infinitive.', 'He is training in order to win the race.'),
        fill(COMPLETE, 'J’étais ＿ fatigué que je me suis endormi dans le train.', ['tellement', 'très', 'beaucoup'], 'Tellement + adjective + que = so … that.', 'I was so tired that I fell asleep on the train.'),
        tf('Le pont est fermé, si bien que nous avons pris le bateau.', 'They took the boat because the bridge was closed.', True, 'Si bien que introduces the result.'),
      ]),
    LESSON('fr-opposition', ('Bien que, malgré, alors que : opposer', 'Bien que, malgré, alors que: contrasting'), ('Opposer deux idées ou faire une concession.', 'Contrast two ideas or make a concession.'), 10, [
        'In spite of a fact: malgré + noun (Malgré la chaleur, ils travaillent), bien que + subjunctive (Bien qu’il fasse chaud, ils travaillent), même si + indicative (Même s’il fait chaud…).',
        'To contrast two facts: alors que or tandis que (whereas): Il aime la mer, alors que sa sœur préfère la montagne. Au lieu de + infinitive = instead of.',
        'Between two sentences: cependant and pourtant (however), par contre and en revanche (on the other hand). Avoir beau + infinitive is very French: J’ai beau chercher, je ne trouve pas = However hard I look, I can’t find it.',
      ], [
        FG('bien-que', 'bien que + subjonctif', 'although'),
        FG('meme-si', 'même si + indicatif', 'even if, even though'),
        F('malgre', 'malgré', 'in spite of'),
        FG('alors-que', 'alors que', 'whereas'),
        FG('au-lieu-de', 'au lieu de', 'instead of'),
        F('cependant', 'cependant', 'nevertheless'),
        F('en-revanche', 'en revanche', 'on the other hand'),
        FG('avoir-beau', 'avoir beau + infinitif', 'however hard (one tries)'),
        F('la-chaleur', 'la chaleur', 'the heat'),
      ], [
        x('Bien qu’elle ait six pattes, la Tarasque marche lentement.', 'Although she has six legs, the Tarasque walks slowly.'),
        x('J’ai beau appeler, personne ne répond.', 'However much I call, nobody answers.'),
      ], [
        fill(CHOOSE, '＿ la pluie, la fête a eu lieu.', ['Malgré', 'Bien que', 'Même si'], 'Before a noun: malgré.', 'In spite of the rain, the festival took place.'),
        fill(CHOOSE, 'Bien qu’il ＿ riche, il vit simplement.', ['soit', 'est', 'sera'], 'Bien que + subjunctive.', 'Although he is rich, he lives simply.'),
        fill(CHOOSE, 'Tu devrais dormir ＿ regarder ton téléphone.', ['au lieu de', 'alors que', 'malgré'], 'Au lieu de + infinitive = instead of.', 'You should sleep instead of looking at your phone.'),
        tf('Il a beau essayer, il n’y arrive pas.', 'He succeeds because he tries.', False, 'Avoir beau: he tries hard, but in vain.'),
      ]),
  ]),
  CH('delfb1-w7-c2', ('La bête apprivoisée', 'The beast is tamed'), [
    LESSON('fr-environnement', ('Protéger la planète : nature et climat', 'Protéger la planète: nature and climate'), ('Parler d’un problème écologique et de gestes quotidiens.', 'Talk about an environmental problem and everyday actions.'), 9, [
        'Problems: la pollution, le réchauffement climatique (global warming), les déchets (waste), la sécheresse (drought). Il y a de plus en plus de touristes (more and more), de moins en moins d’eau (less and less).',
        'Solutions: trier ses déchets (to sort one’s rubbish), économiser l’eau, réduire (to reduce), éviter les emballages (packaging), prendre les transports en commun (public transport).',
        'To react: Il est urgent de + infinitive, Il suffit de + infinitive (All you need to do is…), Ça ne sert à rien de + infinitive (There’s no point in…).',
      ], [
        F('l-environnement', 'l’environnement', 'the environment'),
        F('la-pollution', 'la pollution', 'pollution'),
        F('les-dechets', 'les déchets', 'the waste, the rubbish'),
        F('trier', 'trier', 'to sort'),
        F('economiser', 'économiser', 'to save (money, water, energy)'),
        F('reduire', 'réduire', 'to reduce'),
        F('transports-commun', 'les transports en commun', 'public transport'),
        FG('de-plus-en-plus', 'de plus en plus / de moins en moins', 'more and more / less and less'),
        FG('il-suffit-de', 'il suffit de + infinitif', 'all you need to do is …'),
      ], [
        x('Il y a de plus en plus de déchets sur les plages.', 'There is more and more rubbish on the beaches.'),
        x('Pour économiser l’eau, il suffit de prendre des douches plus courtes.', 'To save water, all you need to do is take shorter showers.'),
      ], [
        fill(COMPLETE, 'Dans notre immeuble, on ＿ le verre et le papier.', ['trie', 'réduit', 'pollue'], 'Trier = to sort for recycling.', 'In our building, we sort glass and paper.'),
        fill(CHOOSE, 'Il suffit ＿ pousser la porte.', ['de', 'à', 'que'], 'Il suffit de + infinitive.', 'All you need to do is push the door.'),
        tf('Il pleut de moins en moins dans cette région.', 'It rains less than it used to.', True, 'De moins en moins = less and less.'),
        reply('Une voisine', 'Je voudrais moins polluer, mais comment faire ?', 'Your neighbour wants some ideas.', ['Vous pourriez prendre les transports en commun.', 'Il faudrait que vous polluiez plus.', 'La pollution est en retard.'], 'Suggest with the conditional: vous pourriez + infinitive.'),
      ]),
  ])])

# ═════════════════════════ 8 : Gévaudan — information, doute, argumentation ═════════════════════════
W8 = WORLD('delfb1-w8', ('La Bête du Gévaudan', 'The Beast of Gévaudan'), REGION,
  ('Comprendre une information, distinguer le certain du douteux, écrire une lettre et défendre un point de vue.', 'Understand the news, tell the certain from the doubtful, write a letter and defend a point of view.'),
  (('La Bête du Gévaudan', 'The Beast of Gévaudan'), 'Ï', ('Loup, hyène ou invention des journaux ? Depuis 1764, la Bête grandit chaque fois qu’on en parle. Vérifie les faits, pèse tes mots et conclus : elle retrouvera sa vraie taille.', 'Wolf, hyena or invention of the newspapers? Since 1764, the Beast has grown every time people talk about her. Check the facts, weigh your words and conclude: she will shrink back to her true size.')),
  [CH('delfb1-w8-c1', ('La gazette du matin', 'The morning gazette'), [
    LESSON('fr-medias', ('À la une : comprendre l’actualité', 'À la une: understanding the news'), ('Présenter une information et dire d’où elle vient.', 'Present a news item and say where it comes from.'), 9, [
        'The headline is le titre; what is on the front page is à la une. Headlines drop verbs and turn them into nouns: Ouverture d’un musée (ouvrir), Augmentation des prix (augmenter), Disparition d’un enfant (disparaître).',
        'Many of these nouns end in -tion or -age (feminine and masculine): la construction, la protection; le changement and other -ment nouns are masculine too.',
        'To give a source: selon or d’après (according to), Il paraît que… (I hear that…). Les actualités or les infos = the news; une information = one piece of news.',
      ], [
        F('les-actualites', 'les actualités', 'the news'),
        F('le-titre', 'le titre', 'the headline, the title'),
        F('le-journaliste', 'le journaliste / la journaliste', 'the journalist'),
        F('selon', 'selon', 'according to'),
        FG('il-parait-que', 'il paraît que', 'I hear that …, apparently'),
        F('l-evenement', 'l’événement', 'the event'),
        F('le-temoin', 'le témoin', 'the witness'),
        FG('nominalisation', '-tion / -ment / -age', 'noun endings made from verbs'),
        F('disparaitre', 'disparaître', 'to disappear'),
      ], [
        x('Selon un témoin, la Bête aurait disparu dans la forêt.', 'According to a witness, the Beast disappeared into the forest.'),
        x('Il paraît qu’un nouveau musée va ouvrir. — Oui, c’est à la une du journal.', 'I hear a new museum is going to open. — Yes, it’s on the front page of the paper.'),
      ], [
        fill(COMPLETE, '＿ les journaux, le magasin fermera en mai.', ['Selon', 'Malgré', 'Afin de'], 'Selon gives the source of the information.', 'According to the papers, the shop will close in May.'),
        fill(COMPLETE, 'Titre : « ＿ d’une école à Mende ».', ['Construction', 'Construire', 'Construite'], 'Headlines use nouns: construire → la construction.', 'Headline: “School built in Mende”.'),
        tf('Il paraît qu’ils vont se marier.', 'The speaker heard this from someone else.', True, 'Il paraît que = I hear that, people say that.'),
        fill(CHOOSE, '＿ changement est nécessaire.', ['Ce', 'Cette', 'Ces'], 'Nouns in -ment made from verbs are masculine: le changement.', 'This change is necessary.'),
      ]),
    LESSON('fr-certitude', ('C’est sûr ? Certitude et doute', 'C’est sûr? Certainty and doubt'), ('Dire si une information est certaine, probable ou fausse.', 'Say whether information is certain, likely or false.'), 9, [
        'Certain: C’est certain, Il est évident que + indicative, sans aucun doute (without any doubt). Careful: sans doute alone only means “probably”!',
        'Appearance: On dirait que… (It looks as if…), avoir l’impression que + indicative (to have the feeling that), sembler + infinitive: Il semble hésiter.',
        'Checking: vérifier (to check), prouver (to prove), une preuve (a piece of evidence), une fausse nouvelle or infox (fake news). To correct: En réalité,…, En fait,… (actually). Actuellement means “currently”, not “actually”.',
      ], [
        F('evident', 'évident / évidente', 'obvious'),
        F('sans-doute', 'sans doute', 'probably'),
        FG('on-dirait-que', 'on dirait que', 'it looks as if'),
        FG('avoir-l-impression', 'avoir l’impression que', 'to have the feeling that'),
        F('verifier', 'vérifier', 'to check'),
        F('la-preuve', 'la preuve', 'the proof, the evidence'),
        F('en-fait', 'en fait', 'in fact, actually'),
        F('actuellement', 'actuellement', 'currently'),
        F('vrai-faux', 'vrai / faux, fausse', 'true / false'),
      ], [
        x('On dirait que c’est un loup, mais il faut vérifier.', 'It looks as if it’s a wolf, but we need to check.'),
        x('J’avais l’impression qu’on me suivait ; en fait, c’était mon chien.', 'I had the feeling someone was following me; actually, it was my dog.'),
      ], [
        tf('Il viendra sans doute demain.', 'It is absolutely certain that he will come.', False, 'Sans doute = probably. Certain would be sans aucun doute.'),
        fill(COMPLETE, 'Avant de partager une photo, il faut ＿ d’où elle vient.', ['vérifier', 'mentir', 'disparaître'], 'Vérifier = to check.', 'Before sharing a photo, you should check where it comes from.'),
        fill(COMPLETE, 'Je croyais qu’il était italien ; ＿, il est suisse.', ['en fait', 'actuellement', 'sans doute'], 'En fait corrects a mistake. Actuellement = at the moment.', 'I thought he was Italian; actually, he is Swiss.'),
        reply('Un paysan', 'La Bête mesure cinq mètres, tout le monde le dit !', 'A farmer repeats a rumour.', ['Vous en avez la preuve ?', 'Je mesure un mètre soixante.', 'Oui, actuellement non.'], 'Ask for evidence: Vous en avez la preuve ?'),
      ]),
  ]),
  CH('delfb1-w8-c2', ('La plume et la Bête', 'The pen and the Beast'), [
    LESSON('fr-argumenter', ('D’une part, d’autre part : lettre et point de vue', 'D’une part, d’autre part: letters and points of view'), ('Écrire une lettre formelle et construire un texte d’opinion.', 'Write a formal letter and build an opinion text.'), 11, [
        'The DELF B1 asks for one text of at least 160 words giving your view. A clear plan: introduce the topic, give two arguments with an example each, conclude. Link them: d’une part… d’autre part, de plus (moreover), par exemple, en conclusion.',
        'In a formal letter: Madame, Monsieur, then Je vous écris pour… or Je me permets de vous écrire afin de…; ask with Je vous serais reconnaissant(e) de… (I would be grateful if you…).',
        'Close with a fixed formula: Je vous prie d’agréer, Madame, Monsieur, mes salutations distinguées. In an email, Cordialement is enough.',
      ], [
        F('d-une-part', 'd’une part… d’autre part', 'on the one hand … and on the other (adding)'),
        F('de-plus', 'de plus', 'moreover'),
        F('par-exemple', 'par exemple', 'for example'),
        F('en-conclusion', 'en conclusion', 'to conclude'),
        F('l-argument', 'l’argument', 'the argument (a reason)'),
        F('se-plaindre', 'se plaindre', 'to complain'),
        F('le-remboursement', 'le remboursement', 'the refund'),
        F('cordialement', 'Cordialement', 'Kind regards'),
        F('reconnaissant', 'Je vous serais reconnaissant de…', 'I would be grateful if you …'),
      ], [
        x('Je vous écris pour me plaindre du bruit et demander un remboursement.', 'I am writing to complain about the noise and to ask for a refund.'),
        x('D’une part, le train pollue moins ; d’autre part, on peut y travailler.', 'For one thing, the train pollutes less; for another, you can work on it.'),
      ], [
        fill(COMPLETE, 'Le vélo est bon pour la santé. ＿, il ne coûte presque rien.', ['De plus', 'Malgré', 'Au lieu de'], 'De plus adds a second argument.', 'Cycling is good for your health. Moreover, it costs almost nothing.'),
        fill(COMPLETE, 'Je vous ＿ reconnaissant de me répondre rapidement.', ['serais', 'suis', 'étais'], 'The polite formula uses the conditional: je vous serais reconnaissant de.', 'I would be grateful if you could reply quickly.'),
        tf('Cordialement, on peut l’écrire à la fin d’un courriel professionnel.', 'It is suitable for a work email.', True, 'Cordialement = Kind regards.'),
        order('I am writing to ask for a refund.', ['Je vous écris', 'pour', 'demander', 'un remboursement.'], 'Je vous écris pour + infinitive states the purpose at once.'),
      ]),
  ])])

write_level('DELFB1', ('DELF B1 : les Bottes de sept lieues', 'DELF B1: the Seven-League Boots'), REGION, 'French provinces', 58,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('DELFB1', REGION, ('La grande Veillée', 'The great Fireside Evening'))])
