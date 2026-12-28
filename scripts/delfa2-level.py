# Niveau DELF A2 (français, CECRL A2) : 8 bosquets du Labyrinthe de Versailles, dont Charles Perrault écrivit le guide en 1675
# (des fontaines d'animaux tirées des fables d'Ésope). Mode histoire : le Chat botté et son ou sa secrétaire rendent la parole
# aux fontaines muettes (voir gen-story.py).
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/delfa2-level.py   (réécrit content/delfa2/delfa2.json)
from fr_common import *

REGION = 'Versailles'

# ═════════════════════════ 1 : raconter hier — le passé composé ═════════════════════════
W1 = WORLD('delfa2-w1', ('Le Hibou se souvient', 'The Owl remembers'), REGION,
  ('Raconter ce que l’on a fait au passé composé, avec avoir puis avec être, et situer un événement dans le temps.', 'Say what you did in the passé composé, with avoir then with être, and place an event in time.'),
  (('Le Grand Hibou', 'The Great Owl'), 'à', ('Perché à l’entrée du Labyrinthe, le Grand Hibou voit tout la nuit et oublie tout le jour. Raconte-lui ta journée d’hier au passé, et sa fontaine coulera de nouveau.', 'Perched at the entrance to the Labyrinth, the Great Owl sees everything at night and forgets everything by day. Tell him about your yesterday in the past tense, and his fountain will flow again.')),
  [CH('delfa2-w1-c1', ('La première fontaine', 'The first fountain'), [
    LESSON('fr-passe-avoir', ('Hier, j’ai visité… : le passé composé', 'Hier, j’ai visité…: the passé composé'), ('Raconter une action passée avec avoir.', 'Talk about a past action with avoir.'), 9, [
        'To say what happened, use avoir in the present + a past participle: J’ai visité = I visited, I have visited. French uses this one tense, the passé composé, for both.',
        'Regular participles: -er verbs end in -é (parler → parlé), many -ir verbs in -i (finir → fini), many -re verbs in -u (attendre → attendu).',
        'For the negative, wrap ne… pas around avoir, not around the participle: Je n’ai pas dormi. Time words: hier (yesterday), hier soir (last night), la semaine dernière (last week), il y a deux jours (two days ago).',
      ], [
        FG('passe-avoir', 'j’ai + participe passé', 'I did…, I have done… (passé composé)'),
        FG('n-ai-pas', 'je n’ai pas + participe passé', 'I didn’t…, I haven’t…'),
        F('hier', 'hier', 'yesterday'),
        F('dernier', 'dernier / dernière', 'last'),
        FG('il-y-a-temps', 'il y a + durée', '… ago'),
        F('visiter', 'visiter', 'to visit (a place)'),
        F('finir', 'finir', 'to finish'),
        F('attendre', 'attendre', 'to wait (for)'),
        F('rencontrer', 'rencontrer', 'to meet'),
      ], [
        x('Hier, nous avons visité les jardins de Versailles.', 'Yesterday we visited the gardens of Versailles.'),
        x('Tu as attendu longtemps ? — Non, je n’ai pas attendu.', 'Did you wait long? — No, I didn’t wait.'),
      ], [
        fill(CHOOSE, 'Hier soir, j’ai ＿ un film.', ['regardé', 'regarder', 'regarde'], 'After avoir you need the past participle: regarder → regardé.', 'Last night I watched a film.'),
        order('I haven’t finished the book.', ['Je', 'n’ai pas', 'fini', 'le livre.'], 'Ne… pas goes around avoir; the participle comes after.'),
        fill(COMPLETE, 'Il a visité Paris ＿ trois ans.', ['il y a', 'dans', 'hier'], 'Il y a + a length of time = ago.', 'He visited Paris three years ago.'),
        tf('Nous avons attendu le bus une heure.', 'They are still waiting for the bus.', False, 'Avons attendu is past: the wait is over.'),
      ]),
    LESSON('fr-participes', ('Vu, pris, fait : les participes irréguliers', 'Vu, pris, fait: irregular participles'), ('Utiliser les participes passés les plus fréquents.', 'Use the most common past participles.'), 9, [
        'The most common verbs have participles you must learn. In -u: voir → vu, boire → bu, lire → lu, vouloir → voulu, pouvoir → pu, devoir → dû.',
        'In -is or -it: prendre → pris, mettre → mis, dire → dit, écrire → écrit. And three very short ones: faire → fait, être → été, avoir → eu (said like “u” alone).',
        'Short adverbs go between avoir and the participle: J’ai déjà mangé (I have already eaten), Je n’ai pas encore mangé (I haven’t eaten yet), J’ai bien dormi (I slept well).',
      ], [
        FG('part-u', 'vu / lu / bu', 'seen / read / drunk'),
        FG('part-is', 'pris / mis', 'taken / put'),
        FG('part-it', 'dit / écrit', 'said / written'),
        FG('part-courts', 'fait / été / eu', 'done / been / had'),
        F('deja', 'déjà', 'already'),
        F('pas-encore', 'pas encore', 'not yet'),
        F('la-photo', 'la photo', 'the photo'),
        F('le-journal', 'le journal', 'the newspaper, the diary'),
        F('le-cadeau', 'le cadeau', 'the present, the gift'),
      ], [
        x('J’ai pris beaucoup de photos et j’ai écrit à mes parents.', 'I took a lot of photos and wrote to my parents.'),
        x('Tu as déjà vu ce film ? — Non, je n’ai pas encore eu le temps.', 'Have you seen this film yet? — No, I haven’t had time yet.'),
      ], [
        fill(CHOOSE, 'Nous avons ＿ le train de huit heures.', ['pris', 'prendu', 'prendre'], 'Prendre has an irregular participle: pris.', 'We took the eight o’clock train.'),
        fill(CHOOSE, 'Qu’est-ce que tu as ＿ ce week-end ?', ['fait', 'faire', 'fais'], 'Faire → fait.', 'What did you do this weekend?'),
        fill(COMPLETE, 'Je n’ai pas ＿ lu ce livre.', ['encore', 'déjà', 'hier'], 'Pas encore = not yet.', 'I haven’t read this book yet.'),
        reply('Le Hibou', 'Vous avez vu mes plumes quelque part ?', 'The Owl has lost some feathers.', ['Non, je n’ai rien vu.', 'Oui, je vais voir.', 'Non, je ne vois pas demain.'], 'The question is in the past, so you answer in the past: je n’ai rien vu = I saw nothing.'),
      ]),
  ]),
  CH('delfa2-w1-c2', ('Le fil d’Ariane', 'Ariadne’s thread'), [
    LESSON('fr-passe-etre', ('Je suis allé, elle est partie : le passé avec être', 'Je suis allé, elle est partie: the past with être'), ('Raconter un déplacement et une journée au passé.', 'Talk about a trip and a whole day in the past.'), 10, [
        'A small group of verbs, mostly about coming, going and changing state, use être instead of avoir: aller, venir, arriver, partir, entrer, sortir, monter, descendre, rester, tomber, naître, mourir, and their family (revenir, rentrer, devenir).',
        'With être, the participle agrees with the subject: il est parti, elle est partie, ils sont partis, elles sont parties. The endings are written but not heard here.',
        'All reflexive verbs also take être: Je me suis levé(e) à sept heures. Irregular participles: venir → venu, naître → né, mourir → mort.',
      ], [
        FG('passe-etre', 'je suis allé / je suis allée', 'I went (aller, passé composé)'),
        FG('passe-se', 'je me suis levé / levée', 'I got up (se lever, passé composé)'),
        F('arriver', 'arriver', 'to arrive'),
        F('partir', 'partir', 'to leave'),
        F('sortir', 'sortir', 'to go out'),
        F('rester', 'rester', 'to stay'),
        F('monter-descendre', 'monter / descendre', 'to go up / to go down'),
        F('tomber', 'tomber', 'to fall'),
        F('naitre-ne', 'je suis né / je suis née', 'I was born'),
      ], [
        x('Marie est née à Lyon et elle est venue à Paris en 2015.', 'Marie was born in Lyon and came to Paris in 2015.'),
        x('Nous sommes restés à la maison parce qu’il a plu.', 'We stayed at home because it rained.'),
      ], [
        fill(CHOOSE, 'Julie ＿ partie à midi.', ['est', 'a', 'es'], 'Partir takes être.', 'Julie left at noon.'),
        fill(CHOOSE, 'Mes sœurs sont ＿ hier.', ['arrivées', 'arrivé', 'arrivés'], 'With être the participle agrees: sœurs is feminine plural, so -ées.', 'My sisters arrived yesterday.'),
        fill(CHOOSE, 'Ce matin, je me ＿ levé à six heures.', ['suis', 'ai', 'est'], 'Reflexive verbs take être: je me suis levé.', 'This morning I got up at six.'),
        order('She went to the museum on foot.', ['Elle', 'est allée', 'au musée', 'à pied.'], 'Aller takes être, and allée agrees with elle.'),
      ]),
  ])])

# ═════════════════════════ 2 : décrire et comparer ═════════════════════════
W2 = WORLD('delfa2-w2', ('Le Paon et le Geai', 'The Peacock and the Jay'), REGION,
  ('Faire le portrait de quelqu’un, comparer des personnes et des choses, et dire qui est le plus beau ou le meilleur.', 'Describe someone, compare people and things, and say who is the most beautiful or the best.'),
  (('Le Paon vaniteux', 'The Vain Peacock'), 'è', ('Le Paon fait la roue depuis si longtemps qu’il ne regarde plus personne. Compare-le aux autres oiseaux du bosquet, avec des mots justes, et il repliera sa queue pour te laisser passer.', 'The Peacock has been showing off his tail for so long that he no longer looks at anyone. Compare him with the other birds of the grove, in the right words, and he will fold his tail to let you through.')),
  [CH('delfa2-w2-c1', ('Le miroir d’eau', 'The mirror of water'), [
    LESSON('fr-portrait', ('Elle a les yeux verts : faire un portrait', 'Elle a les yeux verts: describing someone'), ('Décrire l’apparence et le caractère d’une personne.', 'Describe someone’s appearance and personality.'), 8, [
        'For hair and eyes, use avoir with the definite article: Elle a les cheveux longs, il a les yeux bleus. Cheveux is plural in French.',
        'For clothes and accessories, use porter or avoir: Il porte des lunettes. For the general impression: Elle a l’air sympa (She looks nice), Il ressemble à son père (He looks like his father).',
        'Most adjectives of character follow the noun: une fille intelligente. Watch the feminine: sérieux / sérieuse, sportif / sportive, drôle does not change.',
      ], [
        F('les-cheveux', 'les cheveux', 'the hair'),
        F('les-yeux', 'les yeux', 'the eyes'),
        F('les-lunettes', 'les lunettes', 'the glasses'),
        F('mince-gros', 'mince / gros, grosse', 'slim / fat'),
        F('avoir-l-air', 'avoir l’air…', 'to look…, to seem…'),
        F('ressembler', 'ressembler à', 'to look like, to resemble'),
        F('drole', 'drôle', 'funny'),
        F('serieux', 'sérieux / sérieuse', 'serious'),
        F('timide', 'timide', 'shy'),
      ], [
        x('Mon frère est grand et mince ; il a les cheveux courts et il porte des lunettes.', 'My brother is tall and slim; he has short hair and wears glasses.'),
        x('Elle a l’air sérieuse, mais elle est très drôle.', 'She looks serious, but she is very funny.'),
      ], [
        fill(COMPLETE, 'Elle a ＿ cheveux noirs.', ['les', 'des', 'ses'], 'With avoir and parts of the body, French uses the definite article: les cheveux.', 'She has black hair.'),
        fill(CHOOSE, 'Ma sœur est plutôt ＿.', ['sérieuse', 'sérieux', 'sérieuses'], 'Adjectives in -eux become -euse in the feminine.', 'My sister is rather serious.'),
        tf('Paul ressemble beaucoup à sa mère.', 'Paul and his mother look alike.', True, 'Ressembler à = to look like.'),
        reply('Le Paon', 'Il est comment, votre ami ?', 'The Peacock asks what your friend is like.', ['Il est timide, mais très gentil.', 'Il va bien, merci.', 'Il est chez lui.'], 'Il est comment ? asks for a description. “How is he?” would be Comment va-t-il ?'),
      ]),
    LESSON('fr-comparatif', ('Plus grand que… : comparer', 'Plus grand que…: comparing'), ('Comparer deux personnes, deux lieux ou deux objets.', 'Compare two people, places or things.'), 9, [
        'With an adjective or adverb: plus… que (more… than), moins… que (less… than), aussi… que (as… as). Paul est plus grand que Léa. Le bus est moins rapide que le train.',
        'With a noun: plus de, moins de, autant de. J’ai plus de livres que toi. With a verb: Je travaille plus que toi, autant que toi.',
        'Good and well are irregular: bon → meilleur (better, adjective), bien → mieux (better, adverb). Ce pain est meilleur. Elle chante mieux que moi. Never say “plus bon”. After que, use the strong pronouns: moi, toi, lui, elle, nous, vous, eux, elles.',
      ], [
        FG('plus-que', 'plus… que', 'more… than'),
        FG('moins-que', 'moins… que', 'less… than'),
        FG('aussi-que', 'aussi… que', 'as… as'),
        F('meilleur', 'meilleur / meilleure', 'better (adjective)'),
        F('mieux', 'mieux', 'better (adverb)'),
        F('rapide', 'rapide', 'fast'),
        F('facile-difficile', 'facile / difficile', 'easy / difficult'),
        F('fort', 'fort / forte', 'strong'),
        FG('pronoms-forts', 'moi / toi / lui / eux', 'me / you / him / them (strong form)'),
      ], [
        x('Le train est plus rapide que la voiture, mais il est aussi cher.', 'The train is faster than the car, but it is just as expensive.'),
        x('Tu danses mieux que moi. — Oui, mais ta cuisine est meilleure !', 'You dance better than me. — Yes, but your cooking is better!'),
      ], [
        fill(CHOOSE, 'Ce gâteau est ＿ que l’autre.', ['meilleur', 'mieux', 'plus bon'], 'Gâteau is a noun, so you need the adjective: meilleur.', 'This cake is better than the other one.'),
        fill(CHOOSE, 'Elle parle ＿ français que moi.', ['mieux', 'meilleur', 'plus bien'], 'You describe the verb parler: mieux.', 'She speaks French better than me.'),
        tf('Lucie est aussi grande que son frère.', 'Lucie and her brother are the same height.', True, 'Aussi… que = as… as.'),
        order('Paris is bigger than Versailles.', ['Paris', 'est', 'plus grand', 'que Versailles.'], 'Plus + adjective + que.'),
      ]),
  ]),
  CH('delfa2-w2-c2', ('Les plumes empruntées', 'Borrowed feathers'), [
    LESSON('fr-superlatif', ('Le plus beau, la meilleure : le superlatif', 'Le plus beau, la meilleure: the superlative'), ('Dire qui est le premier dans un groupe.', 'Say who comes first in a group.'), 8, [
        'Put le, la or les in front of plus or moins: le plus grand, la moins chère, les plus beaux. The group comes after de: la plus belle ville de France.',
        'If the adjective normally follows the noun, repeat the article: le musée le plus intéressant. If it comes before the noun: la plus belle fontaine.',
        'Good: le meilleur, la meilleure (the best). Well: le mieux. To insist on a detail: surtout (above all), vraiment (really). Many adverbs add -ment to the feminine: lente → lentement.',
      ], [
        FG('le-plus', 'le plus / la plus / les plus', 'the most, the …-est'),
        FG('le-moins', 'le moins / la moins', 'the least'),
        FG('le-meilleur', 'le meilleur / la meilleure', 'the best'),
        FG('adverbe-ment', 'adjectif + -ment', '-ly (adverb ending)'),
        F('surtout', 'surtout', 'above all, especially'),
        F('vraiment', 'vraiment', 'really'),
        F('interessant', 'intéressant / intéressante', 'interesting'),
        F('celebre', 'célèbre', 'famous'),
        F('le-monde', 'le monde', 'the world'),
      ], [
        x('Versailles est le château le plus célèbre de France.', 'Versailles is the most famous palace in France.'),
        x('C’est la meilleure boulangerie de la ville, et la moins chère !', 'It’s the best bakery in town, and the cheapest!'),
      ], [
        fill(CHOOSE, 'C’est ＿ belle fontaine du jardin.', ['la plus', 'le plus', 'plus'], 'Fontaine is feminine: la plus belle.', 'It’s the most beautiful fountain in the garden.'),
        fill(CHOOSE, 'Marc est le plus grand ＿ la classe.', ['de', 'que', 'dans'], 'After a superlative, the group comes with de.', 'Marc is the tallest in the class.'),
        fill(CHOOSE, 'La tortue marche ＿.', ['lentement', 'lente', 'lent'], 'You describe the verb, so you need the adverb: lente + -ment.', 'The tortoise walks slowly.'),
        tf('Ce restaurant est le moins cher du quartier.', 'You pay more there than anywhere else nearby.', False, 'Le moins cher = the least expensive, the cheapest.'),
      ]),
  ])])

# ═════════════════════════ 3 : voyager, le futur ═════════════════════════
W3 = WORLD('delfa2-w3', ('Le Lièvre et la Tortue', 'The Hare and the Tortoise'), REGION,
  ('Préparer un voyage, parler de l’avenir au futur simple et remplacer un lieu par y.', 'Plan a trip, talk about the future with the futur simple and replace a place with y.'),
  (('Le Lièvre pressé', 'The Hasty Hare'), 'ê', ('Le Lièvre part toujours sans billet, sans valise et dans la mauvaise direction. Prépare ton voyage pas à pas, comme la Tortue, et tu seras à la fontaine avant lui.', 'The Hare always sets off with no ticket, no suitcase and in the wrong direction. Plan your journey step by step, like the Tortoise, and you will be at the fountain before him.')),
  [CH('delfa2-w3-c1', ('Sur la ligne de départ', 'On the starting line'), [
    LESSON('fr-voyage', ('Un aller-retour, s’il vous plaît : voyager', 'Un aller-retour, s’il vous plaît: travelling'), ('Acheter un billet, réserver et comprendre une annonce.', 'Buy a ticket, book and understand an announcement.'), 8, [
        'At the ticket office: Je voudrais un aller simple (a one-way ticket) or un aller-retour (a return) pour Lyon. The clerk may ask: Vous partez quand ? En quelle classe ?',
        'Useful words: le quai or la voie (platform), la correspondance (connection), en retard (late), en avance (early), à l’heure (on time). Careful: en retard is for people and trains; tard means late in the day.',
        'To book: réserver une chambre, une table. To cancel: annuler. Ma réservation est au nom de Martin = My booking is under the name Martin.',
      ], [
        F('le-voyage', 'le voyage', 'the journey, the trip'),
        F('l-aller-retour', 'l’aller-retour', 'the return ticket'),
        F('la-valise', 'la valise', 'the suitcase'),
        F('l-avion', 'l’avion', 'the plane'),
        F('le-quai', 'le quai', 'the platform'),
        F('en-retard', 'en retard', 'late (not on time)'),
        F('a-l-heure', 'à l’heure', 'on time'),
        F('reserver', 'réserver', 'to book'),
        F('annuler', 'annuler', 'to cancel'),
      ], [
        x('Je voudrais un aller-retour pour Bordeaux, départ vendredi matin.', 'I would like a return ticket to Bordeaux, leaving Friday morning.'),
        x('Le train de Nantes a vingt minutes de retard.', 'The train from Nantes is twenty minutes late.'),
      ], [
        reply('L’employée', 'Un aller simple ou un aller-retour ?', 'The clerk asks what kind of ticket you want.', ['Un aller simple, je ne reviens pas.', 'Oui, je suis à l’heure.', 'Ma valise est rouge.'], 'Aller simple = one way; aller-retour = there and back.'),
        fill(COMPLETE, 'Le vol est ＿ : il part une heure plus tard.', ['en retard', 'à l’heure', 'en avance'], 'It leaves later than planned: en retard.', 'The flight is late: it leaves an hour later.'),
        tf('Nous avons annulé notre réservation.', 'They will stay at the hotel as planned.', False, 'Annuler = to cancel.'),
        order('I would like to book a room for two nights.', ['Je voudrais', 'réserver', 'une chambre', 'pour deux nuits.'], 'Je voudrais + infinitive + object.'),
      ]),
    LESSON('fr-futur', ('Je partirai demain : le futur simple', 'Je partirai demain: the future tense'), ('Parler de l’avenir et faire une promesse.', 'Talk about the future and make a promise.'), 9, [
        'The futur simple is one word. Take the infinitive (drop the final e of -re verbs) and add -ai, -as, -a, -ons, -ez, -ont: je parlerai, tu finiras, il prendra. You always hear an r before the ending.',
        'Common irregular stems: être → ser-, avoir → aur-, aller → ir-, faire → fer-, venir → viendr-, pouvoir → pourr-, voir → verr-, devoir → devr-. Je serai là, nous irons à la mer.',
        'Je vais partir is closer and more certain; je partirai suits promises, forecasts and distant plans. After quand, French uses the future too: Quand tu arriveras, appelle-moi.',
      ], [
        FG('futur-er', 'je parlerai / il parlera', 'I will speak / he will speak'),
        FG('futur-etre', 'je serai / tu seras', 'I will be / you will be'),
        FG('futur-avoir', 'j’aurai / tu auras', 'I will have / you will have'),
        FG('futur-aller', 'j’irai / nous irons', 'I will go / we will go'),
        FG('futur-faire', 'je ferai / il fera', 'I will do / he will do'),
        F('prochain', 'prochain / prochaine', 'next'),
        F('bientot', 'bientôt', 'soon'),
        F('l-annee', 'l’année', 'the year'),
        F('la-mer', 'la mer', 'the sea'),
      ], [
        x('L’année prochaine, nous irons en vacances à la mer.', 'Next year we will go on holiday to the seaside.'),
        x('Demain, il fera beau dans toute la France.', 'Tomorrow the weather will be fine all over France.'),
      ], [
        fill(CHOOSE, 'Demain, je ＿ à la maison.', ['serai', 'suis allé', 'étais'], 'Demain needs the future: être → je serai.', 'Tomorrow I will be at home.'),
        fill(CHOOSE, 'La semaine prochaine, nous ＿ à Marseille.', ['irons', 'allerons', 'allions'], 'Aller has an irregular stem in the future: ir-.', 'Next week we will go to Marseille.'),
        fill(CHOOSE, 'Quand tu ＿ là, on mangera.', ['seras', 'es', 'as été'], 'After quand, for something still to come, French uses the future.', 'When you are here, we will eat.'),
        tf('Il a dit : « Je t’écrirai. »', 'He has already written.', False, 'J’écrirai is a promise for the future.'),
      ]),
  ]),
  CH('delfa2-w3-c2', ('Rien ne sert de courir', 'No use running'), [
    LESSON('fr-pronom-y', ('J’y vais ! Le pronom y et les pays', 'J’y vais! The pronoun y and countries'), ('Dire où l’on va sans répéter le lieu et combien de temps on y reste.', 'Say where you are going without repeating the place, and how long you are staying.'), 9, [
        'Y replaces a place already mentioned with à, en, dans, chez…: Tu vas à Paris ? — Oui, j’y vais demain. It goes before the verb; in the passé composé, before the auxiliary: J’y suis allé hier.',
        'With two verbs, y goes before the infinitive: Je vais y aller. Negative: Je n’y vais pas. The everyday On y va ! means “Let’s go!”.',
        'Lengths of time: pendant = during, for (finished or planned): J’y suis resté pendant un mois. Depuis = for, since (still going on), with the present: J’habite ici depuis deux ans (I have lived here for two years).',
      ], [
        FG('pronom-y', 'j’y vais', 'I’m going there (y)'),
        F('on-y-va', 'On y va !', 'Let’s go!'),
        FG('depuis', 'depuis + présent', 'for, since (still going on)'),
        FG('pendant', 'pendant', 'during, for (a finished time)'),
        F('le-pays', 'le pays', 'the country'),
        F('l-etranger', 'à l’étranger', 'abroad'),
        F('la-frontiere', 'la frontière', 'the border'),
        F('le-passeport', 'le passeport', 'the passport'),
        F('les-vacances', 'les vacances', 'the holidays'),
      ], [
        x('Tu connais l’Espagne ? — Oui, j’y vais tous les étés.', 'Do you know Spain? — Yes, I go there every summer.'),
        x('Elle travaille à l’étranger depuis trois ans.', 'She has been working abroad for three years.'),
      ], [
        fill(CHOOSE, 'Vous allez au marché ? — Oui, nous ＿ allons.', ['y', 'en', 'le'], 'Y replaces au marché, a place with à.', 'Are you going to the market? — Yes, we’re going there.'),
        fill(CHOOSE, 'J’habite à Versailles ＿ 2019.', ['depuis', 'pendant', 'il y a'], 'You still live there: depuis with the present.', 'I have lived in Versailles since 2019.'),
        order('I’m not going there tomorrow.', ['Je', 'n’y', 'vais pas', 'demain.'], 'Ne + y comes before the verb, pas after it.'),
        reply('La Tortue', 'Alors, on y va ?', 'The Tortoise is ready to leave.', ['Oui, allons-y !', 'Oui, il y en a.', 'Non, c’est ici depuis hier.'], 'On y va ? = Shall we go? Allons-y ! means the same thing.'),
      ]),
  ])])

# ═════════════════════════ 4 : les courses, la cuisine, le pronom en ═════════════════════════
W4 = WORLD('delfa2-w4', ('Le Renard et la Grue', 'The Fox and the Crane'), REGION,
  ('Faire les courses avec les bonnes quantités, remplacer un nom par en et suivre une recette.', 'Do the shopping with the right quantities, replace a noun with en and follow a recipe.'),
  (('Le Renard hospitalier', 'The Hospitable Fox'), 'œ', ('Le Renard invite volontiers, mais il sert la soupe dans une assiette plate à une Grue au long bec ! Fais les courses, suis la recette et choisis enfin le bon plat.', 'The Fox loves having guests, but he serves soup on a flat plate to a long-beaked Crane! Do the shopping, follow the recipe and choose the right dish at last.')),
  [CH('delfa2-w4-c1', ('L’assiette plate', 'The flat plate'), [
    LESSON('fr-courses', ('Un kilo de tomates : faire les courses', 'Un kilo de tomates: doing the shopping'), ('Demander une quantité et parler avec un commerçant.', 'Ask for a quantity and talk with a shopkeeper.'), 8, [
        'After a quantity, use only de (d’ before a vowel), never du, de la or des: un kilo de tomates, une bouteille d’eau, un paquet de pâtes, une tranche de jambon.',
        'The same goes for assez de (enough), trop de (too much, too many), un peu de (a little), beaucoup de. J’ai acheté trop de pain.',
        'At the market you hear: Et avec ça ? (Anything else?), Ce sera tout (That will be all), Je vous dois combien ? (How much do I owe you?).',
      ], [
        FG('quantite-de', 'un kilo de / une bouteille de', 'a kilo of / a bottle of'),
        FG('assez-trop', 'assez de / trop de', 'enough / too much, too many'),
        F('un-peu', 'un peu', 'a little'),
        F('la-tranche', 'la tranche', 'the slice'),
        F('le-supermarche', 'le supermarché', 'the supermarket'),
        F('la-liste', 'la liste', 'the list'),
        F('le-lait', 'le lait', 'the milk'),
        F('la-tomate', 'la tomate', 'the tomato'),
        F('ce-sera-tout', 'Ce sera tout.', 'That will be all.'),
      ], [
        x('Je voudrais un kilo de tomates et quatre tranches de jambon.', 'I would like a kilo of tomatoes and four slices of ham.'),
        x('Il n’y a pas assez de lait pour le petit déjeuner.', 'There isn’t enough milk for breakfast.'),
      ], [
        fill(CHOOSE, 'Une bouteille ＿ lait, s’il vous plaît.', ['de', 'du', 'des'], 'After a quantity, use de alone.', 'A bottle of milk, please.'),
        fill(COMPLETE, 'Je ne peux plus manger : il y a ＿ gâteau !', ['trop de', 'assez', 'un peu'], 'Trop de = too much.', 'I can’t eat any more: there’s too much cake!'),
        reply('La marchande', 'Et avec ça ?', 'The stallholder has given you your tomatoes.', ['Ce sera tout, merci.', 'Avec ma sœur.', 'Je suis au marché.'], 'Et avec ça ? = Anything else? Close with Ce sera tout.'),
        tf('Nous avons assez d’œufs.', 'They need to buy eggs.', False, 'Assez de = enough.'),
      ]),
    LESSON('fr-pronom-en', ('J’en prends deux : le pronom en', 'J’en prends deux: the pronoun en'), ('Répondre sur une quantité sans répéter le nom.', 'Answer about a quantity without repeating the noun.'), 9, [
        'En replaces a noun introduced by du, de la, des, un, une or a quantity: Tu veux du café ? — Oui, j’en veux. English often says “some”, “any” or nothing at all.',
        'If there is a number or a quantity, keep it after the verb: Tu as des frères ? — Oui, j’en ai deux. J’en voudrais un kilo.',
        'En goes before the verb: Je n’en veux pas. Il en a acheté. It also replaces de + thing: Tu parles de ton travail ? — Oui, j’en parle souvent. And il y en a = there is some, there are some.',
      ], [
        FG('pronom-en', 'j’en veux', 'I want some (en)'),
        FG('il-y-en-a', 'il y en a', 'there is some, there are some'),
        FG('je-n-en-ai-pas', 'je n’en ai pas', 'I don’t have any'),
        F('le-sucre', 'le sucre', 'the sugar'),
        F('le-sel', 'le sel', 'the salt'),
        F('le-the', 'le thé', 'the tea'),
        F('le-gateau', 'le gâteau', 'the cake'),
        F('encore-plus', 'encore', 'again, some more'),
        F('ca-suffit', 'Ça suffit.', 'That’s enough.'),
      ], [
        x('Vous voulez du sucre ? — Oui, j’en prends un peu.', 'Do you want sugar? — Yes, I’ll have a little.'),
        x('Il reste des pommes ? — Oui, il y en a trois.', 'Are there any apples left? — Yes, there are three.'),
      ], [
        fill(CHOOSE, 'Tu veux du thé ? — Non merci, je n’＿ veux pas.', ['en', 'y', 'le'], 'Du thé → en.', 'Do you want some tea? — No thanks, I don’t want any.'),
        fill(CHOOSE, 'Des enfants ? Oui, ils ＿ deux.', ['en ont', 'ont', 'y ont'], 'With a number, French still needs en: ils en ont deux.', 'Children? Yes, they have two.'),
        order('There are some in the kitchen.', ['Il', 'y en', 'a', 'dans la cuisine.'], 'Il y en a: y comes before en.'),
        reply('Le Renard', 'Encore un peu de soupe ?', 'The Fox offers you more soup.', ['Oui, j’en veux bien.', 'Oui, j’y vais bien.', 'Oui, je la suis.'], 'De la soupe → en. J’en veux bien = Yes, I’d love some.'),
      ]),
  ]),
  CH('delfa2-w4-c2', ('Le vase au long col', 'The long-necked vase'), [
    LESSON('fr-recette', ('Il faut mélanger : suivre une recette', 'Il faut mélanger: following a recipe'), ('Donner et comprendre des instructions dans l’ordre.', 'Give and understand instructions in order.'), 8, [
        'Il faut + infinitive means “you have to”, “it is necessary to”: Il faut ajouter du sel. Il faut + noun: Il faut trois œufs (You need three eggs). The negative il ne faut pas means “you must not”.',
        'Recipes use the infinitive or the vous order: Couper les légumes / Coupez les légumes. With tu: Coupe les légumes.',
        'Put the steps in order: d’abord (first), ensuite or puis (then), après (after that), enfin (finally). Minutes: laisser cuire vingt minutes = leave to cook for twenty minutes.',
      ], [
        FG('il-faut', 'il faut + infinitif', 'you have to, it is necessary to'),
        F('la-recette', 'la recette', 'the recipe'),
        F('melanger', 'mélanger', 'to mix'),
        F('ajouter', 'ajouter', 'to add'),
        F('couper', 'couper', 'to cut'),
        F('faire-cuire', 'faire cuire', 'to cook (something)'),
        F('d-abord', 'd’abord', 'first of all'),
        F('ensuite', 'ensuite', 'then, next'),
        F('enfin', 'enfin', 'finally'),
        F('l-assiette', 'l’assiette', 'the plate'),
      ], [
        x('D’abord, il faut couper les légumes ; ensuite, on ajoute l’eau.', 'First you have to cut the vegetables; then you add the water.'),
        x('Mélangez bien et faites cuire pendant dix minutes.', 'Mix well and cook for ten minutes.'),
      ], [
        fill(CHOOSE, 'Il faut ＿ un peu de sel.', ['ajouter', 'ajoutez', 'ajouté'], 'Il faut is followed by the infinitive.', 'You have to add a little salt.'),
        order('First, cut the cheese.', ['D’abord,', 'coupez', 'le fromage.'], 'D’abord opens the instructions; coupez is the vous order.'),
        fill(COMPLETE, 'D’abord on mélange, ＿ on fait cuire, et enfin on mange !', ['ensuite', 'hier', 'surtout'], 'D’abord, ensuite, enfin put the steps in order.', 'First you mix, then you cook, and finally you eat!'),
        tf('Il ne faut pas ouvrir la porte du four.', 'You should keep the oven door closed.', True, 'Il ne faut pas = you must not.'),
      ]),
  ])])

# ═════════════════════════ 5 : les souvenirs — l'imparfait ═════════════════════════
W5 = WORLD('delfa2-w5', ('Le Dragon et la Lime', 'The Dragon and the File'), REGION,
  ('Évoquer des souvenirs à l’imparfait, dire ce qui a changé et raconter une histoire en mêlant les deux temps du passé.', 'Recall memories in the imparfait, say what has changed and tell a story using both past tenses.'),
  (('Le vieux Dragon', 'The Old Dragon'), 'â', ('Il a mille ans, une dent cassée sur une lime et des souvenirs plein les écailles. Aide le vieux Dragon à raconter le temps d’avant, quand les fontaines chantaient encore.', 'He is a thousand years old, with a tooth broken on a file and scales full of memories. Help the Old Dragon tell of the old days, when the fountains still sang.')),
  [CH('delfa2-w5-c1', ('Quand j’étais petit dragon', 'When I was a little dragon'), [
    LESSON('fr-imparfait', ('Quand j’étais petit : l’imparfait', 'Quand j’étais petit: the imperfect'), ('Décrire une situation passée et une habitude.', 'Describe a past situation and a habit.'), 9, [
        'The imparfait describes how things were or what used to happen. Take the nous form of the present, drop -ons and add -ais, -ais, -ait, -ions, -iez, -aient: nous parlons → je parlais; nous faisons → je faisais.',
        'Être is the only exception: j’étais, tu étais, il était, nous étions, vous étiez, ils étaient. The endings -ais, -ait and -aient all sound the same.',
        'Use it for habits (Tous les étés, nous allions à la mer = we used to go), for descriptions (Il faisait froid) and for feelings (J’étais contente). Markers: avant, autrefois, quand j’étais petit.',
      ], [
        FG('imparfait-er', 'je parlais / ils parlaient', 'I used to speak / they used to speak'),
        FG('imparfait-etre', 'j’étais / il était', 'I was / he was'),
        FG('imparfait-avoir', 'j’avais / il y avait', 'I had / there was, there were'),
        F('avant', 'avant', 'before, in the past'),
        F('autrefois', 'autrefois', 'long ago, in the old days'),
        F('l-enfance', 'l’enfance', 'childhood'),
        F('le-souvenir', 'le souvenir', 'the memory'),
        F('le-village', 'le village', 'the village'),
        F('content', 'content / contente', 'happy, pleased'),
      ], [
        x('Quand j’étais petite, j’habitais dans un village près de la mer.', 'When I was little, I lived in a village near the sea.'),
        x('Autrefois, il y avait un labyrinthe dans ce jardin.', 'Long ago there was a maze in this garden.'),
      ], [
        fill(CHOOSE, 'Avant, nous ＿ à Lille.', ['habitions', 'habitons', 'habiterons'], 'Avant points to a past situation: imparfait, -ions with nous.', 'Before, we lived in Lille.'),
        fill(CHOOSE, 'Quand il ＿ jeune, il jouait au football.', ['était', 'a été', 'est'], 'A past description: il était.', 'When he was young, he played football.'),
        tf('Tous les dimanches, mon grand-père préparait le repas.', 'The grandfather cooked every Sunday.', True, 'The imparfait and tous les dimanches show a habit.'),
        order('There was a big tree in the garden.', ['Il y avait', 'un grand arbre', 'dans', 'le jardin.'], 'Il y a becomes il y avait in the imparfait.'),
      ]),
    LESSON('fr-changements', ('Je ne fume plus : ce qui a changé', 'Je ne fume plus: what has changed'), ('Comparer hier et aujourd’hui avec ne… plus, ne… rien et ne… personne.', 'Compare past and present with ne… plus, ne… rien and ne… personne.'), 8, [
        'French has several two-part negatives: ne… plus (not any more), ne… rien (nothing), ne… personne (nobody), ne… jamais (never). Je ne travaille plus ici. Je ne vois personne.',
        'Rien and personne can also be the subject, still with ne: Personne ne parle. Rien ne change. In the passé composé: Je n’ai rien vu, but Je n’ai vu personne.',
        'The positive partners: encore or toujours (still), quelque chose (something), quelqu’un (someone). Tu habites toujours ici ? — Non, je n’habite plus ici.',
      ], [
        FG('ne-plus', 'ne… plus', 'not… any more'),
        FG('ne-rien', 'ne… rien', 'nothing, not anything'),
        FG('ne-personne', 'ne… personne', 'nobody, not anybody'),
        F('quelqu-un', 'quelqu’un', 'someone'),
        F('quelque-chose', 'quelque chose', 'something'),
        F('toujours', 'toujours', 'always, still'),
        F('changer', 'changer', 'to change'),
        F('oublier', 'oublier', 'to forget'),
        F('se-souvenir', 'se souvenir de', 'to remember'),
      ], [
        x('Avant, je mangeais de la viande ; maintenant, je n’en mange plus.', 'I used to eat meat; now I don’t eat it any more.'),
        x('Il y a quelqu’un ? — Non, il n’y a personne.', 'Is anyone there? — No, there’s nobody.'),
      ], [
        fill(CHOOSE, 'Elle n’habite ＿ à Paris : elle est partie à Nice.', ['plus', 'rien', 'personne'], 'Ne… plus = not any more.', 'She doesn’t live in Paris any more: she has moved to Nice.'),
        fill(CHOOSE, 'J’ai faim : je n’ai ＿ mangé ce matin.', ['rien', 'personne', 'quelque chose'], 'Ne… rien = nothing.', 'I’m hungry: I didn’t eat anything this morning.'),
        reply('Le Dragon', 'Vous avez vu quelqu’un dans le bosquet ?', 'The Dragon asks whether you saw anyone.', ['Non, je n’ai vu personne.', 'Non, je n’ai vu rien.', 'Oui, je ne vois plus.'], 'Quelqu’un → ne… personne. Personne comes after the participle.'),
        tf('Il travaille toujours au musée.', 'He no longer works at the museum.', False, 'Toujours means “still” here. “No longer” would be ne… plus.'),
      ]),
  ]),
  CH('delfa2-w5-c2', ('Le feu sous l’eau', 'Fire under the water'), [
    LESSON('fr-recit', ('Il dormait quand… : raconter une histoire', 'Il dormait quand…: telling a story'), ('Combiner imparfait et passé composé dans un récit.', 'Combine the imparfait and the passé composé in a story.'), 10, [
        'Think of a film. The imparfait is the background: Il faisait nuit, le chat dormait. The passé composé is the action that moves the story on: Soudain, quelqu’un a frappé à la porte.',
        'Typical words with the passé composé: soudain (suddenly), tout à coup, un jour, alors (so, then). With the imparfait: pendant que (while), souvent, tous les jours.',
        'Two useful tricks: être en train de + infinitive = to be in the middle of doing: J’étais en train de lire. Venir de + infinitive = to have just done: Il vient de partir (He has just left).',
      ], [
        FG('imparfait-pc', 'je dormais quand il est arrivé', 'I was sleeping when he arrived'),
        FG('en-train-de', 'être en train de + infinitif', 'to be in the middle of doing'),
        FG('venir-de', 'venir de + infinitif', 'to have just done'),
        F('soudain', 'soudain', 'suddenly'),
        F('un-jour', 'un jour', 'one day'),
        F('pendant-que', 'pendant que', 'while'),
        F('l-histoire', 'l’histoire', 'the story, history'),
        F('raconter', 'raconter', 'to tell (a story)'),
        F('le-bruit', 'le bruit', 'the noise'),
      ], [
        x('Nous étions dans le jardin quand il a commencé à pleuvoir.', 'We were in the garden when it started to rain.'),
        x('Pendant que je dormais, le Chat a mangé le poisson.', 'While I was sleeping, the Cat ate the fish.'),
      ], [
        fill(CHOOSE, 'Il ＿ nuit quand nous sommes partis.', ['faisait', 'a fait', 'fera'], 'Il faisait nuit is the background: imparfait.', 'It was dark when we left.'),
        fill(CHOOSE, 'Je lisais tranquillement. Soudain, le téléphone ＿.', ['a sonné', 'sonnait', 'sonnera'], 'Soudain introduces an action that breaks in: passé composé.', 'I was reading quietly. Suddenly the phone rang.'),
        fill(COMPLETE, 'Paul n’est plus là : il ＿ de sortir.', ['vient', 'va', 'est'], 'Venir de + infinitive = to have just done.', 'Paul is no longer here: he has just gone out.'),
        tf('Elle est en train de manger.', 'She has finished her meal.', False, 'Être en train de = to be in the middle of doing.'),
      ]),
  ])])

# ═════════════════════════ 6 : communiquer — pronoms compléments, politesse ═════════════════════════
W6 = WORLD('delfa2-w6', ('Le Perroquet et le Singe', 'The Parrot and the Monkey'), REGION,
  ('Téléphoner, laisser un message, utiliser le, la, les, lui, leur et demander un service poliment.', 'Phone, leave a message, use le, la, les, lui, leur and ask a favour politely.'),
  (('Le Perroquet bavard', 'The Chattering Parrot'), 'ô', ('Le Perroquet répète tout, mot pour mot, avec les noms en entier : c’est interminable ! Apprends-lui les pronoms et la politesse, et ses messages arriveront enfin.', 'The Parrot repeats everything, word for word, with every name in full: it goes on forever! Teach him pronouns and politeness, and his messages will finally get through.')),
  [CH('delfa2-w6-c1', ('Allô, la volière ?', 'Hello, is that the aviary?'), [
    LESSON('fr-telephone', ('Allô, c’est de la part de qui ? Le téléphone', 'Allô, c’est de la part de qui? On the phone'), ('Téléphoner et laisser un message.', 'Make a phone call and leave a message.'), 8, [
        'Allô ? is only for the phone. Introduce yourself: Bonjour, c’est Anna or Anna Hill à l’appareil. Ask for someone: Je voudrais parler à madame Roy, s’il vous plaît.',
        'You may hear: C’est de la part de qui ? (Who’s calling?), Ne quittez pas (Hold on), Elle n’est pas là (She isn’t in), Vous voulez laisser un message ?',
        'Appeler doubles its l when the ending is silent: j’appelle, but nous appelons. Rappeler = to call back. A text is un message or un SMS; an email is un courriel or, in everyday speech, un mail.',
      ], [
        F('allo', 'Allô ?', 'Hello? (on the phone)'),
        F('appeler', 'appeler', 'to call'),
        F('rappeler', 'rappeler', 'to call back'),
        F('laisser-message', 'laisser un message', 'to leave a message'),
        F('ne-quittez-pas', 'Ne quittez pas.', 'Hold on, please.'),
        F('de-la-part-de', 'C’est de la part de qui ?', 'Who’s calling?'),
        F('le-courriel', 'le courriel', 'the email'),
        F('envoyer', 'envoyer', 'to send'),
        F('recevoir', 'recevoir', 'to receive'),
      ], [
        x('Allô, bonjour, je voudrais parler à monsieur Petit. — Ne quittez pas.', 'Hello, I would like to speak to Mr Petit. — Hold on, please.'),
        x('J’ai reçu ton courriel ; je te rappelle ce soir.', 'I got your email; I’ll call you back tonight.'),
      ], [
        reply('Une secrétaire', 'C’est de la part de qui ?', 'You asked to speak to the manager.', ['De Tom Hill.', 'De Paris.', 'Oui, ne quittez pas.'], 'The secretary wants your name: De la part de Tom Hill, or just Tom Hill.'),
        fill(COMPLETE, 'Il n’est pas là ? Je peux laisser un ＿ ?', ['message', 'téléphone', 'numéro'], 'Laisser un message = to leave a message.', 'He isn’t in? Can I leave a message?'),
        fill(CHOOSE, 'Je t’＿ demain matin.', ['appelle', 'appele', 'appeller'], 'Before a silent ending, the l doubles: j’appelle.', 'I’ll call you tomorrow morning.'),
        tf('Ne quittez pas, je vous la passe.', 'You should hang up.', False, 'Ne quittez pas = hold on; je vous la passe = I’m putting you through to her.'),
      ]),
    LESSON('fr-cod', ('Je le connais : les pronoms le, la, les', 'Je le connais: the pronouns le, la, les'), ('Remplacer une personne ou une chose par un pronom.', 'Replace a person or a thing with a pronoun.'), 9, [
        'Le (him, it), la (her, it), l’ (before a vowel) and les (them) replace a direct object, a person or a thing: Tu connais Paul ? — Oui, je le connais.',
        'Me, te, nous, vous work for the other persons: Il m’appelle. Je t’attends. The pronoun goes before the verb, even in the negative: Je ne la vois pas. With an infinitive, just before it: Je vais les acheter.',
        'In the passé composé, the pronoun goes before avoir, and the participle agrees with it: Ta lettre ? Je l’ai reçue. Les clés ? Je les ai prises. Connaître (to know a person or place) is not savoir (to know a fact or how to).',
      ], [
        FG('cod-3', 'je le / la / les vois', 'I see him / her / them'),
        FG('cod-12', 'il me / te / nous / vous voit', 'he sees me / you / us / you'),
        FG('cod-passe', 'je l’ai vu / je l’ai vue', 'I saw him / I saw her'),
        F('connaitre', 'connaître', 'to know (a person, a place)'),
        F('savoir', 'savoir', 'to know (a fact), to know how to'),
        F('perdre', 'perdre', 'to lose'),
        F('trouver', 'trouver', 'to find'),
        F('garder', 'garder', 'to keep, to look after'),
        F('jeter', 'jeter', 'to throw (away)'),
      ], [
        x('Tu as trouvé tes lunettes ? — Oui, je les ai trouvées dans la cuisine.', 'Did you find your glasses? — Yes, I found them in the kitchen.'),
        x('Cette ville est belle ; nous la connaissons bien.', 'This town is beautiful; we know it well.'),
      ], [
        fill(CHOOSE, 'Ce livre est à toi ? Je ＿ prends.', ['le', 'lui', 'en'], 'Ce livre is a precise, masculine object: le.', 'Is this book yours? I’ll take it.'),
        fill(CHOOSE, 'Tu ＿ nager ?', ['sais', 'connais', 'sait'], 'To know how to do something: savoir + infinitive.', 'Can you swim?'),
        order('I don’t see them.', ['Je', 'ne', 'les', 'vois pas.'], 'The pronoun stays right before the verb: ne + les + verb + pas.'),
        fill(CHOOSE, 'La clé ? Je l’ai ＿.', ['perdue', 'perdu', 'perdre'], 'The pronoun l’ stands for la clé, before avoir: the participle agrees, perdue.', 'The key? I’ve lost it.'),
      ]),
  ]),
  CH('delfa2-w6-c2', ('Le mot de passe', 'The password'), [
    LESSON('fr-coi-politesse', ('Pourriez-vous lui dire… : lui, leur et la politesse', 'Pourriez-vous lui dire…: lui, leur and politeness'), ('Transmettre un message et demander un service.', 'Pass on a message and ask a favour.'), 10, [
        'Some verbs take à before a person: parler à, téléphoner à, écrire à, donner à, dire à, demander à. The pronoun is then lui (to him, to her) or leur (to them): Je téléphone à Marie → Je lui téléphone.',
        'Me, te, nous, vous keep the same form: Il me parle, je vous écris. Do not mix up leur (to them, never with -s) and leur, leurs (their): Je leur donne leurs clés.',
        'For polite requests, use the conditional: Je voudrais…, Pourriez-vous… ? (Could you…?, formal), Tu pourrais… ? (Could you…?, casual), J’aimerais… (I would like to…). Reply: Bien sûr ! or Avec plaisir.',
      ], [
        FG('coi-lui', 'je lui parle', 'I speak to him, to her'),
        FG('coi-leur', 'je leur parle', 'I speak to them'),
        FG('pourriez-vous', 'Pourriez-vous… ?', 'Could you…? (polite)'),
        FG('j-aimerais', 'j’aimerais + infinitif', 'I would like to…'),
        F('demander', 'demander', 'to ask (for)'),
        F('repondre', 'répondre', 'to answer'),
        F('donner', 'donner', 'to give'),
        F('preter', 'prêter', 'to lend'),
        F('bien-sur', 'bien sûr', 'of course'),
      ], [
        x('Pourriez-vous lui dire que je suis arrivé ?', 'Could you tell him that I have arrived?'),
        x('Mes parents sont loin : je leur écris chaque semaine.', 'My parents are far away: I write to them every week.'),
      ], [
        fill(CHOOSE, 'C’est l’anniversaire de Lina : je ＿ donne un cadeau.', ['lui', 'la', 'leur'], 'Donner à quelqu’un → lui, for a man or a woman.', 'It’s Lina’s birthday: I’m giving her a present.'),
        fill(CHOOSE, 'Tes amis attendent. Tu ＿ as répondu ?', ['leur', 'les', 'lui'], 'Répondre à + several people → leur.', 'Your friends are waiting. Have you answered them?'),
        reply('Un voisin', 'Tu pourrais me prêter ton vélo ?', 'A neighbour asks you a favour.', ['Bien sûr, prends-le !', 'Oui, je pourrais un vélo.', 'Non, je lui prête.'], 'Accept with Bien sûr. After an order the pronoun follows with a hyphen: prends-le.'),
        fill('Make the request polite.', '＿-vous m’aider, s’il vous plaît ?', ['Pourriez', 'Voulez', 'Pouvoir'], 'The conditional pourriez-vous is the most polite form.', 'Could you help me, please?'),
      ]),
  ])])

# ═════════════════════════ 7 : le logement, les voisins, les relatifs ═════════════════════════
W7 = WORLD('delfa2-w7', ('Les Grenouilles sans roi', 'The Frogs without a king'), REGION,
  ('Chercher un logement, relier deux phrases avec qui, que, où et vivre avec ses voisins.', 'Look for a place to live, join two sentences with qui, que, où and get on with your neighbours.'),
  (('La Grenouille du bassin', 'The Frog of the pool'), 'î', ('Les Grenouilles se plaignent de tout : du bassin, des voisins, du roi qu’on leur a envoyé. Lis les annonces, décris un logement qui leur convienne et rétablis la paix dans l’étang.', 'The Frogs complain about everything: the pool, the neighbours, the king they were sent. Read the ads, describe a home that suits them and bring peace back to the pond.')),
  [CH('delfa2-w7-c1', ('Bassin à louer', 'Pool to let'), [
    LESSON('fr-logement', ('À louer : chercher un logement', 'À louer: looking for a place to live'), ('Lire une annonce et poser des questions sur un appartement.', 'Read an ad and ask questions about a flat.'), 8, [
        'A French ad counts the main rooms, not the kitchen or bathroom: un trois-pièces has a living room and two bedrooms. Size is given in square metres: 45 m², quarante-cinq mètres carrés.',
        'Louer means both “to rent” and “to rent out”. Le loyer = the rent; les charges = service costs; charges comprises (CC) = included. Le rez-de-chaussée is the ground floor, so le premier étage is one floor up.',
        'Questions: Il y a un ascenseur ? C’est à quel étage ? Le loyer est de combien ? L’appartement est meublé ? To move house: déménager.',
      ], [
        F('le-logement', 'le logement', 'housing, a place to live'),
        F('louer', 'louer', 'to rent'),
        F('le-loyer', 'le loyer', 'the rent'),
        F('la-piece', 'la pièce', 'the room (in general)'),
        F('l-etage', 'l’étage', 'the floor, the storey'),
        F('le-rez', 'le rez-de-chaussée', 'the ground floor'),
        F('l-ascenseur', 'l’ascenseur', 'the lift'),
        F('demenager', 'déménager', 'to move house'),
        F('clair-sombre', 'clair / sombre', 'bright / dark (room)'),
      ], [
        x('Je cherche un deux-pièces clair, avec un ascenseur.', 'I’m looking for a bright one-bedroom flat with a lift.'),
        x('Le loyer est de six cents euros, charges comprises.', 'The rent is six hundred euros, bills included.'),
      ], [
        fill(COMPLETE, 'L’appartement est au cinquième étage. Il y a un ＿ ?', ['ascenseur', 'loyer', 'étage'], 'On the fifth floor, you want un ascenseur.', 'The flat is on the fifth floor. Is there a lift?'),
        reply('Le propriétaire', 'Vous avez des questions ?', 'You are visiting a flat.', ['Oui, le loyer est de combien ?', 'Oui, je suis au loyer.', 'Non, je déménage hier.'], 'Le loyer est de combien ? = How much is the rent?'),
        tf('Nous habitons au rez-de-chaussée.', 'They have to climb the stairs to get home.', False, 'Le rez-de-chaussée is the ground floor.'),
        fill(COMPLETE, 'Notre appartement est trop petit : nous allons ＿.', ['déménager', 'louer', 'monter'], 'Déménager = to move house.', 'Our flat is too small: we’re going to move.'),
      ]),
    LESSON('fr-relatifs', ('La maison qui, que, où : relier deux phrases', 'La maison qui, que, où: joining two sentences'), ('Donner une précision avec un pronom relatif.', 'Add a detail with a relative pronoun.'), 9, [
        'Qui (who, which, that) is the subject of what follows, so a verb comes right after it: L’homme qui parle est mon voisin.',
        'Que (whom, which, that) is the object, so a new subject follows: L’appartement que je loue est petit. Que becomes qu’ before a vowel; qui never changes. English can drop “that”; French never can.',
        'Où stands for a place or a time: La ville où je suis né. Le jour où je suis arrivé. A quick test: verb next → qui; subject next → que or où.',
      ], [
        FG('rel-qui', '…, qui + verbe', 'who…, which… (subject)'),
        FG('rel-que', '…, que + sujet', 'whom…, that… (object)'),
        FG('rel-ou', '…, où + sujet', 'where…, when… (relative)'),
        F('le-voisin', 'le voisin / la voisine', 'the neighbour'),
        F('l-immeuble', 'l’immeuble', 'the block of flats'),
        F('le-quartier', 'le quartier', 'the neighbourhood'),
        F('calme-bruyant', 'calme / bruyant', 'quiet / noisy'),
        F('le-salon', 'le salon', 'the living room'),
        F('la-salle-de-bains', 'la salle de bains', 'the bathroom'),
      ], [
        x('J’ai une voisine qui joue du piano toute la nuit.', 'I have a neighbour who plays the piano all night.'),
        x('Le quartier où j’habite est calme, et l’immeuble que tu vois est neuf.', 'The neighbourhood where I live is quiet, and the building you can see is new.'),
      ], [
        fill(CHOOSE, 'C’est une ville ＿ est très calme.', ['qui', 'que', 'où'], 'A verb follows: qui.', 'It’s a town that is very quiet.'),
        fill(CHOOSE, 'Le livre ＿ je lis est drôle.', ['que', 'qui', 'où'], 'A subject (je) follows and the book is what I read: que.', 'The book I’m reading is funny.'),
        fill(CHOOSE, 'Le village ＿ elle est née est tout petit.', ['où', 'que', 'qui'], 'You are born in a place: où.', 'The village where she was born is tiny.'),
        order('I have a friend who lives in Versailles.', ['J’ai', 'un ami', 'qui', 'habite à Versailles.'], 'Qui links un ami to the verb habite.'),
      ]),
  ]),
  CH('delfa2-w7-c2', ('Un roi de bois', 'A wooden king'), [
    LESSON('fr-voisins', ('Notre, votre, leur : vivre avec les voisins', 'Notre, votre, leur: living with neighbours'), ('Parler de ce qui est à plusieurs personnes et régler un problème.', 'Talk about what belongs to several people and sort out a problem.'), 8, [
        'For several owners: notre, votre, leur + a singular noun; nos, vos, leurs + a plural noun, whatever the gender: notre maison, nos enfants, leur chat, leurs clés.',
        'To point out one among several: celui-ci (this one, masculine), celle-là (that one, feminine), ceux and celles (plural). Celui de Paul = Paul’s one. Est-ce que c’est à vous ? — Oui, c’est à moi.',
        'To complain politely: Excusez-moi de vous déranger (Sorry to bother you). Il y a un problème : le chauffage ne marche pas. For a machine, marcher means “to work”.',
      ], [
        FG('notre-nos', 'notre / nos', 'our (one thing / several)'),
        FG('votre-vos', 'votre / vos', 'your (vous: one thing / several)'),
        FG('leur-leurs', 'leur / leurs', 'their (one thing / several)'),
        FG('celui-celle', 'celui-ci / celle-ci', 'this one'),
        F('c-est-a-moi', 'C’est à moi.', 'It’s mine.'),
        F('deranger', 'déranger', 'to disturb, to bother'),
        F('marcher', 'marcher', 'to walk, to work (machine)'),
        F('en-panne', 'en panne', 'broken down, out of order'),
        F('reparer', 'réparer', 'to repair'),
      ], [
        x('Nos voisins ont perdu leur chat et leurs clés le même jour.', 'Our neighbours lost their cat and their keys on the same day.'),
        x('L’ascenseur est en panne ; quelqu’un vient le réparer demain.', 'The lift is out of order; someone is coming to repair it tomorrow.'),
      ], [
        fill(CHOOSE, 'Monsieur et madame Roy vendent ＿ maison.', ['leur', 'leurs', 'son'], 'Two owners, one house: leur.', 'Mr and Mrs Roy are selling their house.'),
        fill(CHOOSE, 'Quelle robe préfères-tu ? — ＿, la verte.', ['Celle-ci', 'Celui-ci', 'Ceux-ci'], 'Robe is feminine singular: celle-ci.', 'Which dress do you prefer? — This one, the green one.'),
        reply('La voisine', 'Bonsoir. Il y a un problème ?', 'It is late and your neighbour’s music is loud.', ['Excusez-moi de vous déranger, mais la musique est trop forte.', 'Oui, je suis en panne.', 'Non, c’est à moi.'], 'Start politely with Excusez-moi de vous déranger, then explain.'),
        tf('Ma voiture ne marche pas.', 'The car needs repairing.', True, 'For a machine, marcher = to work.'),
      ]),
  ])])

# ═════════════════════════ 8 : le travail, la santé, l'opinion ═════════════════════════
W8 = WORLD('delfa2-w8', ('Le Singe juge', 'The Monkey judge'), REGION,
  ('Parler de ses études et de son travail, donner des conseils et défendre une opinion simple.', 'Talk about your studies and work, give advice and defend a simple opinion.'),
  (('Le Singe juge', 'The Monkey judge'), 'û', ('Entre le Loup et le Renard, le Singe ne croit personne et condamne tout le monde. Parle-lui de ton métier, donne de bons conseils et explique pourquoi : il n’écoute que ceux qui disent « parce que ».', 'Between the Wolf and the Fox, the Monkey believes nobody and condemns everyone. Tell him about your job, give good advice and explain why: he only listens to those who say “because”.')),
  [CH('delfa2-w8-c1', ('La salle d’audience', 'The courtroom'), [
    LESSON('fr-travail', ('Mon travail, mes études', 'My work, my studies'), ('Parler de son parcours et répondre à une offre d’emploi.', 'Talk about your background and answer a job ad.'), 9, [
        'To say what you did: J’ai étudié le droit pendant trois ans. J’ai travaillé comme serveuse. To say what you are doing now: Je suis en deuxième année, Je cherche un emploi, Je suis au chômage (unemployed).',
        'Useful pairs: un diplôme (a qualification), un stage (an internship), une entreprise (a company), un collègue, un patron (a boss), une réunion (a meeting). Un entretien d’embauche is a job interview.',
        'Careful with exams: passer un examen is to take it, réussir un examen is to pass it, rater un examen is to fail it.',
      ], [
        F('le-travail', 'le travail', 'work'),
        F('l-entreprise', 'l’entreprise', 'the company'),
        F('le-collegue', 'le collègue / la collègue', 'the colleague'),
        F('la-reunion', 'la réunion', 'the meeting'),
        F('l-entretien', 'l’entretien', 'the interview'),
        F('le-stage', 'le stage', 'the internship, the training course'),
        F('passer-examen', 'passer un examen', 'to take an exam'),
        F('reussir', 'réussir', 'to succeed, to pass (an exam)'),
        F('gagner', 'gagner', 'to earn, to win'),
      ], [
        x('J’ai fait un stage dans une petite entreprise, puis j’ai trouvé un travail.', 'I did an internship in a small company, then I found a job.'),
        x('Elle a passé son examen hier et elle l’a réussi !', 'She took her exam yesterday and passed it!'),
      ], [
        fill(COMPLETE, 'Il est très content : il a ＿ son examen !', ['réussi', 'passé', 'raté'], 'Réussir un examen = to pass it. Passer only means to take it.', 'He is very happy: he passed his exam!'),
        reply('La directrice', 'Qu’est-ce que vous avez fait avant ?', 'You are at a job interview.', ['J’ai travaillé dans un hôtel pendant deux ans.', 'Je travaillerai lundi.', 'Je suis avant vous.'], 'Avant asks about the past: passé composé + pendant.'),
        tf('Demain, j’ai une réunion avec mes collègues.', 'The speaker is meeting friends from school.', False, 'Une réunion is a meeting; les collègues are people from work.'),
        fill(COMPLETE, 'Elle cherche un ＿ de trois mois pour apprendre le métier.', ['stage', 'collègue', 'patron'], 'Un stage = an internship.', 'She is looking for a three-month internship to learn the trade.'),
      ]),
    LESSON('fr-conseils', ('Vous devriez vous reposer : santé et conseils', 'Vous devriez vous reposer: health and advice'), ('Expliquer un problème de santé et donner un conseil.', 'Explain a health problem and give advice.'), 9, [
        'At the doctor’s: Je me sens mal (I feel ill), J’ai de la fièvre (I have a temperature), Je tousse (I’m coughing), Je me suis cassé le bras (I broke my arm). Note the definite article: le bras, not “mon bras”.',
        'To give advice: Tu devrais / Vous devriez + infinitive (You should…), Il vaut mieux + infinitive (It’s better to…), or an order: Reposez-vous ! Ne fumez plus !',
        'Reflexive orders put the pronoun after the verb: Repose-toi ! Couche-toi ! In the negative it goes back in front: Ne te couche pas trop tard.',
      ], [
        FG('tu-devrais', 'tu devrais / vous devriez', 'you should'),
        FG('imperatif-se', 'Repose-toi ! / Reposez-vous !', 'Have a rest!'),
        F('se-sentir', 'se sentir', 'to feel'),
        F('la-fievre', 'la fièvre', 'the fever, a temperature'),
        F('tousser', 'tousser', 'to cough'),
        F('le-medicament', 'le médicament', 'the medicine'),
        F('l-ordonnance', 'l’ordonnance', 'the prescription'),
        F('guerir', 'guérir', 'to get better, to cure'),
        F('en-forme', 'en forme', 'fit, on good form'),
      ], [
        x('Vous avez de la fièvre : vous devriez rester au lit.', 'You have a temperature: you should stay in bed.'),
        x('Prenez ce médicament trois fois par jour et reposez-vous.', 'Take this medicine three times a day and get some rest.'),
      ], [
        reply('Un ami', 'Je suis très fatigué en ce moment.', 'A friend is not feeling well.', ['Tu devrais te coucher plus tôt.', 'Tu devais fatigué.', 'Tu vas une ordonnance.'], 'Give advice with tu devrais + infinitive.'),
        fill(CHOOSE, 'Tu es malade ? ＿ au lit !', ['Reste', 'Restes', 'Rester'], 'An order with tu: an -er verb drops its s.', 'Are you ill? Stay in bed!'),
        fill(COMPLETE, 'Le médecin m’a donné une ＿ pour la pharmacie.', ['ordonnance', 'réunion', 'fièvre'], 'Une ordonnance = a prescription.', 'The doctor gave me a prescription for the pharmacy.'),
        tf('Je me sens mieux, je suis presque guéri.', 'The speaker is getting worse.', False, 'Mieux = better; guéri = cured.'),
      ]),
  ]),
  CH('delfa2-w8-c2', ('Le jugement', 'The verdict'), [
    LESSON('fr-opinion', ('À mon avis… : dire ce que l’on pense', 'À mon avis…: saying what you think'), ('Dire ce que l’on pense, expliquer pourquoi et poser une condition.', 'Say what you think, explain why and set a condition.'), 9, [
        'To give an opinion: Je pense que…, Je trouve que…, À mon avis,… . The word que cannot be left out: Je pense que c’est vrai. To react: Je suis d’accord avec toi, Tu as raison (You’re right), Tu as tort (You’re wrong).',
        'To explain: parce que (because), à cause de + noun (because of, something bad), grâce à + noun (thanks to), donc (so), pourtant (yet). Pourquoi asks, parce que answers.',
        'A real condition uses si + present, then the present, the future or an order: S’il fait beau, on ira au parc. Si becomes s’ only before il and ils. Never put the future right after si.',
      ], [
        FG('je-pense-que', 'je pense que…', 'I think that…'),
        FG('si-present', 'si + présent, futur', 'if + present, … will…'),
        F('a-mon-avis', 'à mon avis', 'in my opinion'),
        F('avoir-raison', 'avoir raison', 'to be right'),
        F('avoir-tort', 'avoir tort', 'to be wrong'),
        F('parce-que', 'parce que', 'because'),
        F('grace-a', 'grâce à', 'thanks to'),
        F('a-cause-de', 'à cause de', 'because of'),
        F('donc', 'donc', 'so, therefore'),
        F('pourtant', 'pourtant', 'yet, however'),
      ], [
        x('Je trouve que tu as raison : ce film est trop long.', 'I think you’re right: this film is too long.'),
        x('S’il pleut demain, nous resterons à la maison.', 'If it rains tomorrow, we will stay at home.'),
      ], [
        fill(CHOOSE, 'Si tu ＿ demain, on mangera ensemble.', ['viens', 'viendras', 'venais'], 'After si, use the present, never the future.', 'If you come tomorrow, we will eat together.'),
        fill(COMPLETE, 'Je suis arrivé en retard ＿ la pluie.', ['à cause de', 'parce que', 'donc'], 'Before a noun, for a bad cause: à cause de.', 'I arrived late because of the rain.'),
        reply('Le Singe', 'À mon avis, le Loup dit la vérité. Et vous ?', 'The Monkey asks what you think.', ['Je ne suis pas d’accord : il ment souvent.', 'Oui, mon avis est au Loup.', 'Je pense à demain.'], 'To disagree: Je ne suis pas d’accord, then give a reason.'),
        order('I think that she is right.', ['Je pense', 'qu’', 'elle', 'a raison.'], 'Que becomes qu’ before elle. Avoir raison = to be right.'),
      ]),
  ])])

write_level('DELFA2', ('DELF A2 : le Labyrinthe de Versailles', 'DELF A2: the Labyrinth of Versailles'), REGION, 'Versailles', 59,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('DELFA2', REGION, ('Les Grandes Eaux', 'The Great Fountains'))])
