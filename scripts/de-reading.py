# Lecture en allemand : contes des frères Grimm (domaine public), réécrits en allemand simple.
# Ajoute (ou remplace) les contes allemands dans content/reading/stories.json, sans toucher aux autres langues.
# Usage : python3 scripts/de-reading.py
import json, os
ROOT = os.path.join(os.path.dirname(__file__), '..')
P = os.path.join(ROOT, 'content/reading/stories.json')

def S(de, fr, en):
    """Phrase : le texte à lire et à prononcer est le même."""
    return {'jp': de, 'fr': fr, 'en': en, 'kana': de}

def W(word, ipa, fr, en):
    return {'jp': word, 'reading': ipa, 'fr': fr, 'en': en}

def Q(q, choices, answer):
    return {'q': {'fr': q[0], 'en': q[1]}, 'choices': [{'fr': f, 'en': e} for f, e in choices], 'answer': answer}

def CH(slug, title, paragraphs, words, questions):
    de, fr, en = title
    return {'slug': slug, 'title': {'jp': de, 'fr': fr, 'en': en}, 'paragraphs': paragraphs, 'words': words, 'questions': questions}

def STORY(slug, glyph, level, color, title, summary, chapters):
    de, fr, en = title
    return {'slug': slug, 'glyph': glyph, 'level': level, 'color': color, 'title': {'jp': de, 'fr': fr, 'en': en}, 'summary': {'fr': summary[0], 'en': summary[1]}, 'chapters': chapters}

# ═════════════════════════ Die Bremer Stadtmusikanten ═════════════════════════
BREMER = STORY('bremer-stadtmusikanten', 'B', 'GOETHEA1', '#8A6A3A', ('Die Bremer Stadtmusikanten', 'Les Musiciens de Brême', 'The Bremen Town Musicians'),
  ('Un âne, un chien, un chat et un coq, trop vieux pour travailler, partent à Brême pour devenir musiciens.', 'A donkey, a dog, a cat and a rooster, too old to work, set off for Bremen to become musicians.'), [
  CH('bremer-stadtmusikanten-1', ('Vier alte Tiere', 'Quatre vieux animaux', 'Four old animals'), [
    [S('Ein Esel ist alt und kann nicht mehr arbeiten.', 'Un âne est vieux et ne peut plus travailler.', 'A donkey is old and can no longer work.'),
     S('Er sagt: „Ich gehe nach Bremen. Dort mache ich Musik.“', 'Il dit : « Je vais à Brême. Là-bas, je ferai de la musique. »', 'He says: “I’m going to Bremen. There I will make music.”'),
     S('Auf dem Weg trifft er einen Hund. Der Hund ist müde und traurig.', 'En chemin, il rencontre un chien. Le chien est fatigué et triste.', 'On the way he meets a dog. The dog is tired and sad.')],
    [S('„Komm mit nach Bremen!“, sagt der Esel.', '« Viens avec moi à Brême ! » dit l’âne.', '“Come with me to Bremen!” says the donkey.'),
     S('Dann treffen sie eine Katze und einen Hahn.', 'Ensuite, ils rencontrent un chat et un coq.', 'Then they meet a cat and a rooster.'),
     S('Jetzt sind sie vier Freunde, und sie gehen zusammen weiter.', 'Maintenant, ils sont quatre amis, et ils continuent ensemble.', 'Now they are four friends, and they walk on together.')],
  ], [
    W('der Esel', '/deːɐ̯ ˈeːzl̩/', 'l’âne', 'the donkey'),
    W('der Hund', '/deːɐ̯ hʊnt/', 'le chien', 'the dog'),
    W('die Katze', '/diː ˈkatsə/', 'le chat', 'the cat'),
    W('der Hahn', '/deːɐ̯ haːn/', 'le coq', 'the rooster'),
    W('müde', '/ˈmyːdə/', 'fatigué', 'tired'),
    W('zusammen', '/tsuˈzamən/', 'ensemble', 'together'),
  ], [
    Q(('Pourquoi l’âne part-il ?', 'Why does the donkey leave?'), [('Il est vieux et ne peut plus travailler', 'He is old and can no longer work'), ('Il veut voir la mer', 'He wants to see the sea'), ('Il cherche son maître', 'He is looking for his master')], 0),
    Q(('Combien d’amis sont-ils à la fin du chapitre ?', 'How many friends are there at the end of the chapter?'), [('Quatre', 'Four'), ('Deux', 'Two'), ('Sept', 'Seven')], 0),
  ]),
  CH('bremer-stadtmusikanten-2', ('Das Haus im Wald', 'La maison dans la forêt', 'The house in the forest'), [
    [S('Am Abend kommen die Tiere in einen Wald. Sie haben Hunger.', 'Le soir, les animaux arrivent dans une forêt. Ils ont faim.', 'In the evening the animals come to a forest. They are hungry.'),
     S('Sie sehen ein Haus mit Licht. Im Haus sitzen Räuber und essen.', 'Ils voient une maison éclairée. Dans la maison, des brigands sont à table et mangent.', 'They see a house with a light on. Inside, robbers are sitting and eating.'),
     S('Der Hund steht auf dem Esel, die Katze auf dem Hund und der Hahn auf der Katze.', 'Le chien monte sur l’âne, le chat sur le chien et le coq sur le chat.', 'The dog stands on the donkey, the cat on the dog and the rooster on the cat.')],
    [S('Dann machen sie Musik: Der Esel schreit, der Hund bellt, die Katze miaut und der Hahn kräht.', 'Puis ils font de la musique : l’âne brait, le chien aboie, le chat miaule et le coq chante.', 'Then they make music: the donkey brays, the dog barks, the cat miaows and the rooster crows.'),
     S('Die Räuber haben Angst und laufen schnell weg.', 'Les brigands ont peur et s’enfuient vite.', 'The robbers are frightened and quickly run away.'),
     S('Die vier Freunde essen gut und bleiben für immer im Haus.', 'Les quatre amis mangent bien et restent pour toujours dans la maison.', 'The four friends eat well and stay in the house for ever.')],
  ], [
    W('der Wald', '/deːɐ̯ valt/', 'la forêt', 'the forest'),
    W('das Licht', '/das lɪçt/', 'la lumière', 'the light'),
    W('der Räuber', '/deːɐ̯ ˈʁɔʏbɐ/', 'le brigand', 'the robber'),
    W('bellen', '/ˈbɛlən/', 'aboyer', 'to bark'),
    W('die Angst', '/diː aŋst/', 'la peur', 'the fear'),
    W('bleiben', '/ˈblaɪbn̩/', 'rester', 'to stay'),
  ], [
    Q(('Qui se trouve dans la maison ?', 'Who is in the house?'), [('Des brigands', 'Robbers'), ('Une sorcière', 'A witch'), ('Sept nains', 'Seven dwarfs')], 0),
    Q(('Que font les brigands en entendant la « musique » ?', 'What do the robbers do when they hear the “music”?'), [('Ils s’enfuient', 'They run away'), ('Ils dansent', 'They dance'), ('Ils invitent les animaux', 'They invite the animals in')], 0),
  ]),
])

# ═════════════════════════ Der süße Brei ═════════════════════════
BREI = STORY('suesser-brei', 'S', 'GOETHEA1', '#C8923A', ('Der süße Brei', 'La bouillie sucrée', 'Sweet Porridge'),
  ('Une petite fille pauvre reçoit une marmite magique qui cuit de la bouillie… mais il faut connaître les mots pour l’arrêter.', 'A poor little girl is given a magic pot that cooks porridge… but you need to know the words to stop it.'), [
  CH('suesser-brei-1', ('Der kleine Topf', 'La petite marmite', 'The little pot'), [
    [S('Ein Mädchen wohnt mit seiner Mutter in einem kleinen Haus.', 'Une fillette habite avec sa mère dans une petite maison.', 'A girl lives with her mother in a small house.'),
     S('Sie sind arm und haben nichts zu essen.', 'Elles sont pauvres et n’ont rien à manger.', 'They are poor and have nothing to eat.'),
     S('Das Mädchen geht in den Wald. Dort trifft es eine alte Frau.', 'La fillette va dans la forêt. Là, elle rencontre une vieille femme.', 'The girl goes into the forest. There she meets an old woman.')],
    [S('Die Frau gibt dem Mädchen einen kleinen Topf.', 'La femme donne à la fillette une petite marmite.', 'The woman gives the girl a little pot.'),
     S('Das Mädchen sagt: „Töpfchen, koche!“ Und der Topf kocht süßen Brei.', 'La fillette dit : « Petite marmite, cuis ! » Et la marmite cuit de la bouillie sucrée.', 'The girl says: “Little pot, cook!” And the pot cooks sweet porridge.'),
     S('Es sagt: „Töpfchen, steh!“ Und der Topf kocht nicht mehr.', 'Elle dit : « Petite marmite, arrête ! » Et la marmite ne cuit plus.', 'She says: “Little pot, stop!” And the pot stops cooking.')],
  ], [
    W('arm', '/aʁm/', 'pauvre', 'poor'),
    W('der Topf', '/deːɐ̯ tɔpf/', 'la marmite, la casserole', 'the pot'),
    W('kochen', '/ˈkɔxn̩/', 'cuire, cuisiner', 'to cook'),
    W('der Brei', '/deːɐ̯ bʁaɪ/', 'la bouillie', 'the porridge'),
    W('süß', '/zyːs/', 'sucré', 'sweet'),
    W('nichts', '/nɪçts/', 'rien', 'nothing'),
  ], [
    Q(('Que donne la vieille femme à la fillette ?', 'What does the old woman give the girl?'), [('Une petite marmite', 'A little pot'), ('Un gâteau', 'A cake'), ('Une pièce d’or', 'A gold coin')], 0),
    Q(('Que faut-il dire pour arrêter la marmite ?', 'What must you say to stop the pot?'), [('« Töpfchen, steh! »', '“Töpfchen, steh!”'), ('« Töpfchen, koche! »', '“Töpfchen, koche!”'), ('« Guten Appetit! »', '“Guten Appetit!”')], 0),
  ]),
  CH('suesser-brei-2', ('Brei in der ganzen Stadt', 'De la bouillie dans toute la ville', 'Porridge all over town'), [
    [S('Eines Tages ist das Mädchen nicht zu Hause.', 'Un jour, la fillette n’est pas à la maison.', 'One day the girl is not at home.'),
     S('Die Mutter hat Hunger und sagt: „Töpfchen, koche!“', 'La mère a faim et dit : « Petite marmite, cuis ! »', 'The mother is hungry and says: “Little pot, cook!”'),
     S('Sie isst und ist satt. Aber sie kennt das zweite Wort nicht!', 'Elle mange et n’a plus faim. Mais elle ne connaît pas le deuxième mot !', 'She eats and is full. But she doesn’t know the second word!')],
    [S('Der Topf kocht und kocht. Der Brei ist in der Küche, im Haus und dann auf der Straße.', 'La marmite cuit et cuit encore. La bouillie est dans la cuisine, dans la maison, puis dans la rue.', 'The pot cooks and cooks. The porridge is in the kitchen, in the house and then in the street.'),
     S('Am Abend kommt das Mädchen und sagt schnell: „Töpfchen, steh!“', 'Le soir, la fillette revient et dit vite : « Petite marmite, arrête ! »', 'In the evening the girl comes back and quickly says: “Little pot, stop!”'),
     S('Wer jetzt in die Stadt will, muss zuerst viel Brei essen.', 'Celui qui veut maintenant entrer dans la ville doit d’abord manger beaucoup de bouillie.', 'Anyone who now wants to enter the town must first eat a lot of porridge.')],
  ], [
    W('zu Hause', '/tsuː ˈhaʊzə/', 'à la maison', 'at home'),
    W('satt', '/zat/', 'rassasié', 'full (after eating)'),
    W('kennen', '/ˈkɛnən/', 'connaître', 'to know'),
    W('das Wort', '/das vɔʁt/', 'le mot', 'the word'),
    W('die Küche', '/diː ˈkʏçə/', 'la cuisine', 'the kitchen'),
    W('zuerst', '/tsuˈeːɐ̯st/', 'd’abord', 'first'),
  ], [
    Q(('Pourquoi la marmite ne s’arrête-t-elle pas ?', 'Why doesn’t the pot stop?'), [('La mère ne connaît pas le mot pour l’arrêter', 'The mother doesn’t know the word to stop it'), ('La marmite est cassée', 'The pot is broken'), ('La fillette l’a voulu', 'The girl wanted it to')], 0),
    Q(('Qui arrête enfin la marmite ?', 'Who finally stops the pot?'), [('La fillette', 'The girl'), ('La vieille femme', 'The old woman'), ('Le maire', 'The mayor')], 0),
  ]),
])

# ═════════════════════════ Die Sterntaler ═════════════════════════
STERN = STORY('sterntaler', 'Z', 'GOETHEA1', '#3A5A8A', ('Die Sterntaler', 'Les Écus tombés du ciel', 'The Star Talers'),
  ('Une orpheline donne tout ce qu’elle possède à plus pauvre qu’elle… et les étoiles la récompensent.', 'An orphan girl gives away everything she owns to those poorer than her… and the stars reward her.'), [
  CH('sterntaler-1', ('Ein Stück Brot', 'Un morceau de pain', 'A piece of bread'), [
    [S('Ein kleines Mädchen hat keinen Vater und keine Mutter mehr.', 'Une petite fille n’a plus ni père ni mère.', 'A little girl no longer has a father or a mother.'),
     S('Es hat kein Haus und kein Bett. Es hat nur seine Kleidung und ein Stück Brot.', 'Elle n’a ni maison ni lit. Elle n’a que ses vêtements et un morceau de pain.', 'She has no house and no bed. She has only her clothes and a piece of bread.'),
     S('Aber das Mädchen ist gut und geht allein in die Welt.', 'Mais la fillette est bonne et s’en va seule dans le monde.', 'But the girl is good and goes out alone into the world.')],
    [S('Ein armer Mann sagt: „Ich habe Hunger. Gib mir bitte etwas zu essen!“', 'Un pauvre homme dit : « J’ai faim. Donne-moi quelque chose à manger, s’il te plaît ! »', 'A poor man says: “I’m hungry. Please give me something to eat!”'),
     S('Das Mädchen gibt ihm das ganze Brot.', 'La fillette lui donne tout le pain.', 'The girl gives him all the bread.'),
     S('Dann kommt ein Kind: „Mein Kopf ist so kalt.“ Das Mädchen gibt ihm seine Mütze.', 'Puis vient un enfant : « J’ai si froid à la tête. » La fillette lui donne son bonnet.', 'Then a child comes: “My head is so cold.” The girl gives him her cap.')],
  ], [
    W('das Stück', '/das ʃtʏk/', 'le morceau', 'the piece'),
    W('das Bett', '/das bɛt/', 'le lit', 'the bed'),
    W('allein', '/aˈlaɪn/', 'seul', 'alone'),
    W('die Welt', '/diː vɛlt/', 'le monde', 'the world'),
    W('geben', '/ˈɡeːbn̩/', 'donner', 'to give'),
    W('die Mütze', '/diː ˈmʏtsə/', 'le bonnet', 'the cap, the woolly hat'),
  ], [
    Q(('Que possède la fillette au début ?', 'What does the girl own at the beginning?'), [('Ses vêtements et un morceau de pain', 'Her clothes and a piece of bread'), ('Une maison et un lit', 'A house and a bed'), ('Une marmite magique', 'A magic pot')], 0),
    Q(('Que donne-t-elle à l’homme pauvre ?', 'What does she give the poor man?'), [('Tout son pain', 'All her bread'), ('Son bonnet', 'Her cap'), ('De l’argent', 'Money')], 0),
  ]),
  CH('sterntaler-2', ('Sterne im Wald', 'Des étoiles dans la forêt', 'Stars in the forest'), [
    [S('Am Abend ist das Mädchen im Wald. Es ist dunkel und sehr kalt.', 'Le soir, la fillette est dans la forêt. Il fait sombre et très froid.', 'In the evening the girl is in the forest. It is dark and very cold.'),
     S('Noch ein Kind kommt und möchte ein Hemd. Das Mädchen gibt auch sein Hemd.', 'Un autre enfant arrive et voudrait une chemise. La fillette donne aussi sa chemise.', 'Another child comes and would like a shirt. The girl gives her shirt too.'),
     S('Jetzt hat es nichts mehr.', 'Maintenant, elle n’a plus rien.', 'Now she has nothing left.')],
    [S('Da fallen die Sterne vom Himmel, und sie sind Geld aus Silber!', 'Alors les étoiles tombent du ciel, et ce sont des pièces d’argent !', 'Then the stars fall from the sky, and they are silver coins!'),
     S('Das Mädchen trägt plötzlich ein neues, schönes Hemd.', 'La fillette porte soudain une belle chemise neuve.', 'Suddenly the girl is wearing a beautiful new shirt.'),
     S('Es sammelt die Taler und ist reich für sein ganzes Leben.', 'Elle ramasse les écus et elle est riche pour toute sa vie.', 'She gathers the talers and is rich for the rest of her life.')],
  ], [
    W('dunkel', '/ˈdʊŋkl̩/', 'sombre', 'dark'),
    W('der Stern', '/deːɐ̯ ʃtɛʁn/', 'l’étoile', 'the star'),
    W('der Himmel', '/deːɐ̯ ˈhɪml̩/', 'le ciel', 'the sky'),
    W('fallen', '/ˈfalən/', 'tomber', 'to fall'),
    W('reich', '/ʁaɪç/', 'riche', 'rich'),
    W('das Leben', '/das ˈleːbn̩/', 'la vie', 'the life'),
  ], [
    Q(('Que donne encore la fillette dans la forêt ?', 'What else does the girl give away in the forest?'), [('Sa chemise', 'Her shirt'), ('Ses chaussures', 'Her shoes'), ('Son pain', 'Her bread')], 0),
    Q(('Que deviennent les étoiles ?', 'What do the stars turn into?'), [('Des pièces d’argent', 'Silver coins'), ('De la neige', 'Snow'), ('Des gâteaux', 'Cakes')], 0),
  ]),
])

# ═════════════════════════ Der Froschkönig (A2) ═════════════════════════
FROSCH = STORY('froschkoenig', 'F', 'GOETHEA2', '#3E7A4A', ('Der Froschkönig', 'Le Roi Grenouille', 'The Frog King'),
  ('Une princesse perd sa balle d’or dans un puits ; une grenouille la lui rend… contre une promesse qu’elle voudrait bien oublier.', 'A princess loses her golden ball in a well; a frog gives it back… in return for a promise she would rather forget.'), [
  CH('froschkoenig-1', ('Die goldene Kugel', 'La balle d’or', 'The golden ball'), [
    [S('Eine junge Prinzessin hat jeden Tag am Brunnen mit ihrer goldenen Kugel gespielt.', 'Une jeune princesse jouait chaque jour près du puits avec sa balle d’or.', 'A young princess played by the well every day with her golden ball.'),
     S('Eines Tages ist die Kugel ins Wasser gefallen.', 'Un jour, la balle est tombée dans l’eau.', 'One day the ball fell into the water.'),
     S('Die Prinzessin hat geweint, weil der Brunnen so tief war.', 'La princesse a pleuré, parce que le puits était si profond.', 'The princess cried because the well was so deep.')],
    [S('Da hat ein Frosch gefragt: „Was gibst du mir, wenn ich dir die Kugel hole?“', 'Alors une grenouille a demandé : « Que me donnes-tu si je vais te chercher la balle ? »', 'Then a frog asked: “What will you give me if I fetch the ball for you?”'),
     S('„Ich möchte mit dir essen und in deinem Bett schlafen.“', '« Je voudrais manger avec toi et dormir dans ton lit. »', '“I would like to eat with you and sleep in your bed.”'),
     S('Die Prinzessin hat alles versprochen, aber sie hat gedacht: „Ein Frosch kann doch nicht mitkommen!“', 'La princesse a tout promis, mais elle a pensé : « Une grenouille ne peut tout de même pas venir avec moi ! »', 'The princess promised everything, but she thought: “A frog can’t come along, surely!”')],
  ], [
    W('der Brunnen', '/deːɐ̯ ˈbʁʊnən/', 'le puits', 'the well'),
    W('die Kugel', '/diː ˈkuːɡl̩/', 'la balle, la boule', 'the ball'),
    W('weinen', '/ˈvaɪnən/', 'pleurer', 'to cry'),
    W('tief', '/tiːf/', 'profond', 'deep'),
    W('der Frosch', '/deːɐ̯ fʁɔʃ/', 'la grenouille', 'the frog'),
    W('versprechen', '/fɛɐ̯ˈʃpʁɛçn̩/', 'promettre', 'to promise'),
  ], [
    Q(('Pourquoi la princesse pleure-t-elle ?', 'Why does the princess cry?'), [('Sa balle est tombée dans un puits profond', 'Her ball has fallen into a deep well'), ('Elle a perdu son chemin', 'She has lost her way'), ('La grenouille l’a mordue', 'The frog bit her')], 0),
    Q(('Que demande la grenouille en échange ?', 'What does the frog ask for in return?'), [('Manger avec elle et dormir dans son lit', 'To eat with her and sleep in her bed'), ('De l’or et des bijoux', 'Gold and jewels'), ('Un baiser tout de suite', 'A kiss straight away')], 0),
  ]),
  CH('froschkoenig-2', ('Der Gast am Tisch', 'L’invité à table', 'The guest at the table'), [
    [S('Am nächsten Tag hat es an der Tür geklopft: Der Frosch war da.', 'Le lendemain, on a frappé à la porte : la grenouille était là.', 'The next day there was a knock at the door: the frog was there.'),
     S('Der König hat gesagt: „Was du versprochen hast, musst du auch halten.“', 'Le roi a dit : « Ce que tu as promis, tu dois le tenir. »', 'The king said: “What you have promised, you must keep.”'),
     S('Also hat der Frosch vom goldenen Teller gegessen, und die Prinzessin hat sich sehr geärgert.', 'La grenouille a donc mangé dans l’assiette d’or, et la princesse s’est beaucoup fâchée.', 'So the frog ate from the golden plate, and the princess was very annoyed.')],
    [S('Im Schlafzimmer hat sie den Frosch wütend an die Wand geworfen.', 'Dans la chambre, furieuse, elle a jeté la grenouille contre le mur.', 'In the bedroom she angrily threw the frog against the wall.'),
     S('Aber da war er kein Frosch mehr, sondern ein junger König mit freundlichen Augen.', 'Mais ce n’était plus une grenouille : c’était un jeune roi au regard bienveillant.', 'But he was no longer a frog: he was a young king with friendly eyes.'),
     S('Eine Hexe hatte ihn verzaubert. Am nächsten Morgen sind die beiden zusammen in sein Land gefahren.', 'Une sorcière l’avait ensorcelé. Le lendemain matin, ils sont partis ensemble pour son pays.', 'A witch had put a spell on him. The next morning the two of them travelled to his country together.')],
  ], [
    W('klopfen', '/ˈklɔpfn̩/', 'frapper (à la porte)', 'to knock'),
    W('halten', '/ˈhaltn̩/', 'tenir (une promesse)', 'to keep (a promise)'),
    W('der Teller', '/deːɐ̯ ˈtɛlɐ/', 'l’assiette', 'the plate'),
    W('wütend', '/ˈvyːtn̩t/', 'furieux', 'angry, furious'),
    W('werfen', '/ˈvɛʁfn̩/', 'jeter, lancer', 'to throw'),
    W('verzaubern', '/fɛɐ̯ˈtsaʊbɐn/', 'ensorceler', 'to put a spell on'),
  ], [
    Q(('Que dit le roi à sa fille ?', 'What does the king tell his daughter?'), [('Qu’elle doit tenir sa promesse', 'That she must keep her promise'), ('Qu’elle doit chasser la grenouille', 'That she must send the frog away'), ('Qu’elle doit retourner au puits', 'That she must go back to the well')], 0),
    Q(('Qui était vraiment la grenouille ?', 'Who was the frog really?'), [('Un jeune roi ensorcelé', 'A young king under a spell'), ('Une sorcière', 'A witch'), ('Le frère de la princesse', 'The princess’s brother')], 0),
  ]),
])

# ═════════════════════════ Hans im Glück (A2) ═════════════════════════
HANS = STORY('hans-im-glueck', 'U', 'GOETHEA2', '#B8902A', ('Hans im Glück', 'Jean le Chanceux', 'Lucky Hans'),
  ('Après sept ans de travail, Jean reçoit un lingot d’or… et l’échange, de troc en troc, jusqu’à n’avoir plus rien. Est-il fou ou heureux ?', 'After seven years’ work, Hans is given a lump of gold… and swaps it, deal after deal, until he has nothing left. Is he a fool or a happy man?'), [
  CH('hans-im-glueck-1', ('Gold, Pferd und Kuh', 'L’or, le cheval et la vache', 'Gold, horse and cow'), [
    [S('Hans hat sieben Jahre bei seinem Herrn gearbeitet. Jetzt wollte er nach Hause zu seiner Mutter.', 'Jean a travaillé sept ans chez son maître. Maintenant, il voulait rentrer chez sa mère.', 'Hans worked for his master for seven years. Now he wanted to go home to his mother.'),
     S('Der Herr hat ihm ein Stück Gold gegeben, so groß wie sein Kopf.', 'Le maître lui a donné un morceau d’or gros comme sa tête.', 'The master gave him a lump of gold as big as his head.'),
     S('Aber das Gold war schwer, und der Weg war lang.', 'Mais l’or était lourd, et le chemin était long.', 'But the gold was heavy, and the way was long.')],
    [S('Da ist ein Reiter gekommen. „Reiten ist besser als laufen“, hat Hans gedacht, und er hat das Gold gegen das Pferd getauscht.', 'Alors un cavalier est arrivé. « Aller à cheval vaut mieux que marcher », a pensé Jean, et il a échangé l’or contre le cheval.', 'Then a rider came along. “Riding is better than walking,” thought Hans, and he swapped the gold for the horse.'),
     S('Das Pferd ist zu schnell gelaufen, und Hans ist heruntergefallen.', 'Le cheval a couru trop vite, et Jean est tombé.', 'The horse ran too fast, and Hans fell off.'),
     S('Also hat er das Pferd gegen eine Kuh getauscht, weil eine Kuh ruhiger ist und Milch gibt.', 'Il a donc échangé le cheval contre une vache, parce qu’une vache est plus calme et donne du lait.', 'So he swapped the horse for a cow, because a cow is calmer and gives milk.')],
  ], [
    W('der Herr', '/deːɐ̯ hɛʁ/', 'le maître, le patron', 'the master'),
    W('schwer', '/ʃveːɐ̯/', 'lourd', 'heavy'),
    W('der Reiter', '/deːɐ̯ ˈʁaɪtɐ/', 'le cavalier', 'the rider'),
    W('das Pferd', '/das pfeːɐ̯t/', 'le cheval', 'the horse'),
    W('tauschen', '/ˈtaʊʃn̩/', 'échanger', 'to swap'),
    W('die Kuh', '/diː kuː/', 'la vache', 'the cow'),
  ], [
    Q(('Pourquoi Jean échange-t-il son or ?', 'Why does Hans swap his gold?'), [('Il est lourd et le chemin est long', 'It is heavy and the way is long'), ('Il veut acheter une maison', 'He wants to buy a house'), ('Son maître le lui demande', 'His master asks him to')], 0),
    Q(('Pourquoi préfère-t-il ensuite une vache au cheval ?', 'Why does he then prefer a cow to the horse?'), [('Elle est plus calme et donne du lait', 'It is calmer and gives milk'), ('Elle court plus vite', 'It runs faster'), ('Elle vaut plus cher', 'It is worth more')], 0),
  ]),
  CH('hans-im-glueck-2', ('Frei wie ein Vogel', 'Libre comme un oiseau', 'Free as a bird'), [
    [S('Die Kuh hat keine Milch gegeben. Hans hat sie gegen ein Schwein getauscht und das Schwein gegen eine Gans.', 'La vache n’a pas donné de lait. Jean l’a échangée contre un cochon, et le cochon contre une oie.', 'The cow gave no milk. Hans swapped it for a pig, and the pig for a goose.'),
     S('Für die Gans hat er am Ende einen schweren Stein bekommen.', 'Contre l’oie, il a fini par recevoir une lourde pierre.', 'For the goose he ended up with a heavy stone.'),
     S('„Ich habe immer Glück“, hat er gesagt. „Jeder Tausch war besser als der letzte.“', '« J’ai toujours de la chance, a-t-il dit. Chaque échange était meilleur que le précédent. »', '“I am always lucky,” he said. “Every swap was better than the last.”')],
    [S('An einem Brunnen wollte Hans trinken. Da ist der Stein ins Wasser gefallen.', 'Près d’un puits, Jean a voulu boire. Alors la pierre est tombée dans l’eau.', 'At a well Hans wanted to drink. Then the stone fell into the water.'),
     S('Hans hat gelacht: „Jetzt muss ich nichts mehr tragen. Ich bin der glücklichste Mensch der Welt!“', 'Jean a ri : « Maintenant, je n’ai plus rien à porter. Je suis l’homme le plus heureux du monde ! »', 'Hans laughed: “Now I don’t have to carry anything any more. I am the happiest person in the world!”'),
     S('Und er ist frei und leicht zu seiner Mutter nach Hause gelaufen.', 'Et il a couru, libre et léger, jusque chez sa mère.', 'And he ran home to his mother, free and light.')],
  ], [
    W('das Schwein', '/das ʃvaɪn/', 'le cochon', 'the pig'),
    W('die Gans', '/diː ɡans/', 'l’oie', 'the goose'),
    W('der Stein', '/deːɐ̯ ʃtaɪn/', 'la pierre', 'the stone'),
    W('das Glück', '/das ɡlʏk/', 'la chance ; le bonheur', 'luck; happiness'),
    W('frei', '/fʁaɪ/', 'libre', 'free'),
    W('leicht', '/laɪçt/', 'léger', 'light'),
  ], [
    Q(('Que reçoit Jean en échange de l’oie ?', 'What does Hans get in exchange for the goose?'), [('Une lourde pierre', 'A heavy stone'), ('Un cochon', 'A pig'), ('Un sac d’or', 'A bag of gold')], 0),
    Q(('Pourquoi Jean rit-il à la fin ?', 'Why does Hans laugh at the end?'), [('Il n’a plus rien à porter', 'He has nothing left to carry'), ('Il a retrouvé son or', 'He has found his gold again'), ('Sa mère lui offre un cheval', 'His mother gives him a horse')], 0),
  ]),
])

# ═════════════════════════ Vom Fischer und seiner Frau (B1) ═════════════════════════
FISCHER = STORY('fischer-und-frau', 'V', 'GOETHEB1', '#2E6A7A', ('Vom Fischer und seiner Frau', 'Le Pêcheur et sa femme', 'The Fisherman and His Wife'),
  ('Un pêcheur relâche un poisson enchanté ; sa femme, elle, veut une maison, puis un château, puis davantage encore.', 'A fisherman lets an enchanted fish go; his wife, however, wants a house, then a castle, then even more.'), [
  CH('fischer-und-frau-1', ('Der verzauberte Fisch', 'Le poisson enchanté', 'The enchanted fish'), [
    [S('Es war einmal ein Fischer, der mit seiner Frau Ilsebill in einer alten Hütte am Meer wohnte.', 'Il était une fois un pêcheur qui habitait avec sa femme Ilsebill dans une vieille cabane au bord de la mer.', 'Once upon a time there was a fisherman who lived with his wife Ilsebill in an old hut by the sea.'),
     S('Eines Tages fing er einen großen Fisch, der plötzlich zu sprechen begann.', 'Un jour, il attrapa un gros poisson qui se mit soudain à parler.', 'One day he caught a big fish that suddenly began to speak.'),
     S('„Lass mich leben“, bat der Fisch, „ich bin ein verzauberter Prinz.“ Da ließ der Fischer ihn wieder ins Wasser.', '« Laisse-moi la vie, pria le poisson, je suis un prince ensorcelé. » Alors le pêcheur le remit à l’eau.', '“Let me live,” begged the fish, “I am an enchanted prince.” So the fisherman put him back in the water.')],
    [S('Als die Frau das hörte, wurde sie böse: „Hättest du dir doch etwas gewünscht! Geh zurück und sag ihm, dass wir ein Haus haben wollen.“', 'Quand la femme entendit cela, elle se fâcha : « Si seulement tu avais fait un vœu ! Retourne lui dire que nous voulons une maison. »', 'When his wife heard this, she grew angry: “If only you had made a wish! Go back and tell him that we want a house.”'),
     S('Der Mann ging nicht gern, aber er rief den Fisch. Das Meer war grün und gelb und gar nicht mehr so klar.', 'L’homme n’y alla pas de bon cœur, mais il appela le poisson. La mer était verte et jaune, et plus du tout aussi claire.', 'The man did not go gladly, but he called the fish. The sea was green and yellow and no longer so clear.'),
     S('„Geh nur nach Hause“, sagte der Fisch, „sie hat es schon.“', '« Rentre donc chez toi, dit le poisson, elle l’a déjà. »', '“Just go home,” said the fish, “she already has it.”')],
  ], [
    W('fangen', '/ˈfaŋən/', 'attraper', 'to catch'),
    W('verzaubert', '/fɛɐ̯ˈtsaʊbɐt/', 'ensorcelé', 'enchanted'),
    W('bitten', '/ˈbɪtn̩/', 'prier, demander', 'to ask, to beg'),
    W('sich etwas wünschen', '/zɪç ˈɛtvas ˈvʏnʃn̩/', 'faire un vœu', 'to wish for something'),
    W('rufen', '/ˈʁuːfn̩/', 'appeler', 'to call'),
    W('klar', '/klaːɐ̯/', 'clair, limpide', 'clear'),
  ], [
    Q(('Pourquoi le pêcheur relâche-t-il le poisson ?', 'Why does the fisherman let the fish go?'), [('Le poisson dit qu’il est un prince ensorcelé', 'The fish says he is an enchanted prince'), ('Le poisson est trop petit', 'The fish is too small'), ('Sa femme le lui demande', 'His wife asks him to')], 0),
    Q(('Que reproche la femme à son mari ?', 'What does the wife reproach her husband for?'), [('De ne pas avoir fait de vœu', 'Not having made a wish'), ('D’être rentré trop tard', 'Coming home too late'), ('D’avoir mangé le poisson', 'Eating the fish')], 0),
  ]),
  CH('fischer-und-frau-2', ('Immer mehr', 'Toujours plus', 'More and more'), [
    [S('Das Haus war schön, doch nach zwei Wochen sagte die Frau: „Es ist zu klein. Ich möchte in einem Schloss wohnen.“', 'La maison était belle, mais au bout de deux semaines la femme dit : « Elle est trop petite. Je voudrais habiter dans un château. »', 'The house was lovely, but after two weeks the wife said: “It is too small. I would like to live in a castle.”'),
     S('Der Fischer ging wieder ans Meer, das jetzt dunkelgrau war, und sie bekam ihr Schloss.', 'Le pêcheur retourna à la mer, qui était maintenant gris foncé, et elle eut son château.', 'The fisherman went back to the sea, which was now dark grey, and she got her castle.'),
     S('Dann wollte sie Königin werden, danach Kaiserin, und jedes Mal wurde das Meer schwärzer und der Wind stärker.', 'Puis elle voulut devenir reine, ensuite impératrice, et à chaque fois la mer devenait plus noire et le vent plus fort.', 'Then she wanted to become queen, after that empress, and each time the sea grew blacker and the wind stronger.')],
    [S('Eines Morgens sah sie die Sonne aufgehen und dachte: „Wenn ich doch die Sonne und den Mond aufgehen lassen könnte!“', 'Un matin, elle vit le soleil se lever et pensa : « Si seulement je pouvais faire lever le soleil et la lune ! »', 'One morning she saw the sun rise and thought: “If only I could make the sun and the moon rise!”'),
     S('Der Fischer zitterte vor Angst, aber er ging. Ein Sturm tobte, und die Wellen waren so hoch wie Kirchtürme.', 'Le pêcheur tremblait de peur, mais il y alla. Une tempête faisait rage, et les vagues étaient aussi hautes que des clochers.', 'The fisherman trembled with fear, but he went. A storm was raging, and the waves were as high as church towers.'),
     S('„Geh nur nach Hause“, sagte der Fisch. „Sie sitzt wieder in der alten Hütte.“ Und dort sitzen die beiden noch heute.', '« Rentre donc chez toi, dit le poisson. Elle est de nouveau dans la vieille cabane. » Et ils y sont encore aujourd’hui.', '“Just go home,” said the fish. “She is sitting in the old hut again.” And there the two of them sit to this day.')],
  ], [
    W('die Kaiserin', '/diː ˈkaɪzəʁɪn/', 'l’impératrice', 'the empress'),
    W('aufgehen', '/ˈaʊfˌɡeːən/', 'se lever (astre)', 'to rise (sun, moon)'),
    W('zittern', '/ˈtsɪtɐn/', 'trembler', 'to tremble'),
    W('toben', '/ˈtoːbn̩/', 'faire rage', 'to rage'),
    W('die Welle', '/diː ˈvɛlə/', 'la vague', 'the wave'),
    W('der Kirchturm', '/deːɐ̯ ˈkɪʁçˌtʊʁm/', 'le clocher', 'the church tower'),
  ], [
    Q(('Comment la mer change-t-elle au fil des vœux ?', 'How does the sea change as the wishes go on?'), [('Elle devient de plus en plus sombre et agitée', 'It becomes darker and rougher'), ('Elle devient de plus en plus calme', 'It becomes calmer and calmer'), ('Elle se retire peu à peu', 'It gradually recedes')], 0),
    Q(('Quel dernier vœu fait tout perdre à la femme ?', 'Which last wish makes the wife lose everything?'), [('Commander au soleil et à la lune', 'To command the sun and the moon'), ('Devenir reine', 'To become queen'), ('Avoir un château en or', 'To have a castle of gold')], 0),
  ]),
])

# ═════════════════════════ Die Heinzelmännchen zu Köln (B1) ═════════════════════════
HEINZEL = STORY('heinzelmaennchen', 'K', 'GOETHEB1', '#8A4A6A', ('Die Heinzelmännchen zu Köln', 'Les Lutins de Cologne', 'The Elves of Cologne'),
  ('Autrefois, à Cologne, de petits lutins faisaient tout le travail pendant la nuit… jusqu’à ce qu’une curieuse veuille les voir.', 'Long ago in Cologne, little elves did all the work during the night… until a curious woman wanted to see them.'), [
  CH('heinzelmaennchen-1', ('Wie bequem es war', 'Comme c’était commode', 'How comfortable it was'), [
    [S('Früher war das Leben in Köln sehr bequem, denn in der Nacht kamen die Heinzelmännchen.', 'Autrefois, la vie à Cologne était très commode, car les lutins venaient pendant la nuit.', 'In the old days life in Cologne was very comfortable, for the elves came during the night.'),
     S('Während die Handwerker schliefen, wurde ihre ganze Arbeit von den kleinen Männern erledigt.', 'Pendant que les artisans dormaient, tout leur travail était fait par les petits hommes.', 'While the craftsmen slept, all their work was done by the little men.'),
     S('Beim Bäcker wurde das Brot gebacken, beim Zimmermann wurden Häuser gebaut, und beim Schneider wurden die Kleider genäht.', 'Chez le boulanger le pain était cuit, chez le charpentier les maisons étaient bâties, et chez le tailleur les habits étaient cousus.', 'At the baker’s the bread was baked, at the carpenter’s houses were built, and at the tailor’s the clothes were sewn.')],
    [S('Am Morgen war alles fertig, obwohl niemand einen Finger bewegt hatte.', 'Le matin, tout était prêt, bien que personne n’eût bougé le petit doigt.', 'In the morning everything was ready, although nobody had lifted a finger.'),
     S('Niemand wusste, wie die Heinzelmännchen aussahen, denn sie wollten nicht gesehen werden.', 'Personne ne savait à quoi ressemblaient les lutins, car ils ne voulaient pas être vus.', 'Nobody knew what the elves looked like, for they did not want to be seen.'),
     S('So lebten die Kölner viele Jahre lang faul und zufrieden.', 'C’est ainsi que les habitants de Cologne vécurent de longues années, paresseux et contents.', 'And so the people of Cologne lived for many years, lazy and content.')],
  ], [
    W('bequem', '/bəˈkveːm/', 'commode, confortable', 'comfortable, easy'),
    W('der Handwerker', '/deːɐ̯ ˈhantˌvɛʁkɐ/', 'l’artisan', 'the craftsman'),
    W('erledigen', '/ɛɐ̯ˈleːdɪɡn̩/', 'accomplir, régler', 'to get done'),
    W('der Zimmermann', '/deːɐ̯ ˈtsɪmɐˌman/', 'le charpentier', 'the carpenter'),
    W('der Schneider', '/deːɐ̯ ˈʃnaɪdɐ/', 'le tailleur', 'the tailor'),
    W('bewegen', '/bəˈveːɡn̩/', 'bouger', 'to move'),
  ], [
    Q(('Quand les lutins travaillaient-ils ?', 'When did the elves work?'), [('La nuit, pendant que les artisans dormaient', 'At night, while the craftsmen slept'), ('Le dimanche seulement', 'Only on Sundays'), ('Le jour, avec les artisans', 'By day, with the craftsmen')], 0),
    Q(('Pourquoi personne ne savait-il à quoi ils ressemblaient ?', 'Why did nobody know what they looked like?'), [('Ils ne voulaient pas être vus', 'They did not want to be seen'), ('Ils portaient des masques', 'They wore masks'), ('Ils vivaient dans une autre ville', 'They lived in another town')], 0),
  ]),
  CH('heinzelmaennchen-2', ('Die neugierige Frau', 'La femme curieuse', 'The curious woman'), [
    [S('Die Frau des Schneiders war jedoch sehr neugierig. Sie wollte unbedingt wissen, wer nachts in der Werkstatt arbeitete.', 'La femme du tailleur, cependant, était très curieuse. Elle voulait absolument savoir qui travaillait la nuit dans l’atelier.', 'The tailor’s wife, however, was very curious. She absolutely wanted to know who worked in the workshop at night.'),
     S('Eines Abends streute sie Erbsen auf die Treppe und versteckte sich mit einer Lampe.', 'Un soir, elle répandit des petits pois sur l’escalier et se cacha avec une lampe.', 'One evening she scattered peas on the stairs and hid with a lamp.'),
     S('Als die Heinzelmännchen kamen, rutschten sie auf den Erbsen aus und fielen mit großem Lärm die Treppe hinunter.', 'Quand les lutins arrivèrent, ils glissèrent sur les pois et dégringolèrent l’escalier à grand bruit.', 'When the elves came, they slipped on the peas and tumbled down the stairs with a great noise.')],
    [S('Die Frau lief mit der Lampe herbei, um sie zu sehen. Aber die Heinzelmännchen waren schon verschwunden.', 'La femme accourut avec la lampe pour les voir. Mais les lutins avaient déjà disparu.', 'The woman came running with the lamp to see them. But the elves had already vanished.'),
     S('Seit dieser Nacht sind sie nie wieder zurückgekommen.', 'Depuis cette nuit-là, ils ne sont plus jamais revenus.', 'Since that night they have never come back.'),
     S('Deshalb müssen die Kölner heute alles selbst machen — und wenn die Frau nicht so neugierig gewesen wäre, hätten sie es noch immer bequem.', 'C’est pourquoi les habitants de Cologne doivent aujourd’hui tout faire eux-mêmes — et si la femme n’avait pas été aussi curieuse, ils auraient encore la vie facile.', 'That is why the people of Cologne have to do everything themselves today — and if the woman had not been so curious, they would still have an easy life.')],
  ], [
    W('neugierig', '/ˈnɔʏˌɡiːʁɪç/', 'curieux', 'curious'),
    W('streuen', '/ˈʃtʁɔʏən/', 'répandre, semer', 'to scatter'),
    W('die Erbse', '/diː ˈɛʁpsə/', 'le petit pois', 'the pea'),
    W('sich verstecken', '/zɪç fɛɐ̯ˈʃtɛkn̩/', 'se cacher', 'to hide'),
    W('ausrutschen', '/ˈaʊsˌʁʊtʃn̩/', 'glisser', 'to slip'),
    W('verschwinden', '/fɛɐ̯ˈʃvɪndn̩/', 'disparaître', 'to disappear'),
  ], [
    Q(('Que fait la femme du tailleur pour surprendre les lutins ?', 'What does the tailor’s wife do to catch the elves?'), [('Elle répand des pois sur l’escalier', 'She scatters peas on the stairs'), ('Elle ferme la porte à clé', 'She locks the door'), ('Elle leur prépare un repas', 'She cooks them a meal')], 0),
    Q(('Quelle est la conséquence pour les habitants de Cologne ?', 'What is the consequence for the people of Cologne?'), [('Ils doivent désormais tout faire eux-mêmes', 'They now have to do everything themselves'), ('Ils deviennent riches', 'They become rich'), ('Ils quittent la ville', 'They leave the town')], 0),
  ]),
])

ZAUBER = STORY('zauberlehrling', 'W', 'GOETHEB2', '#3F4A6B', ('Der Zauberlehrling', 'L’Apprenti sorcier', 'The Sorcerer’s Apprentice'),
  ('Le maître est sorti, et l’apprenti veut enfin essayer la magie tout seul. D’après la ballade de Goethe.', 'The master is out, and the apprentice finally wants to try magic on his own. After Goethe’s ballad.'), [
  CH('zauberlehrling-1', ('Der Meister ist fort', 'Le maître est sorti', 'The master is away'), [
    [S('Kaum hatte der alte Meister das Haus verlassen, beschloss sein Lehrling, die Gelegenheit zu nutzen.', 'À peine le vieux maître avait-il quitté la maison que son apprenti décida de profiter de l’occasion.', 'Hardly had the old master left the house when his apprentice decided to seize the opportunity.'),
     S('Er hatte oft genug beobachtet, wie der Meister zauberte, und war überzeugt, es genauso gut zu können.', 'Il avait observé assez souvent comment le maître pratiquait la magie, et il était convaincu de pouvoir en faire autant.', 'He had watched the master work magic often enough and was convinced he could do it just as well.'),
     S('Statt selbst Wasser für das Bad zu holen, sprach er die Worte, die er gehört hatte, und der alte Besen in der Ecke begann sich zu bewegen.', 'Au lieu d’aller chercher lui-même l’eau du bain, il prononça les mots qu’il avait entendus, et le vieux balai, dans son coin, se mit à bouger.', 'Instead of fetching the bath water himself, he spoke the words he had heard, and the old broom in the corner began to move.')],
    [S('Dem Besen wuchsen zwei Beine und ein Kopf, und er lief zum Fluss, als hätte er nie etwas anderes getan.', 'Deux jambes et une tête poussèrent au balai, et il courut à la rivière comme s’il n’avait jamais rien fait d’autre.', 'The broom grew two legs and a head, and it ran to the river as if it had never done anything else.'),
     S('Eimer um Eimer wurde herbeigetragen, und bald war die Wanne gefüllt.', 'Seau après seau fut apporté, et la baignoire fut bientôt remplie.', 'Bucket after bucket was carried in, and soon the tub was full.'),
     S('Der Lehrling war stolz: Wozu sollte man jahrelang lernen, wenn sich alles so leicht erledigen ließ?', 'L’apprenti était fier : à quoi bon étudier pendant des années, si tout se réglait aussi facilement ?', 'The apprentice was proud: why study for years if everything could be done so easily?')],
  ], [
    W('die Gelegenheit', '/diː ɡəˈleːɡn̩haɪt/', 'l’occasion', 'the opportunity'),
    W('beobachten', '/bəˈʔoːbaxtn̩/', 'observer', 'to watch, to observe'),
    W('überzeugt', '/yːbɐˈtsɔʏkt/', 'convaincu', 'convinced'),
    W('der Eimer', '/deːɐ̯ ˈaɪmɐ/', 'le seau', 'the bucket'),
    W('die Wanne', '/diː ˈvanə/', 'la baignoire', 'the tub'),
    W('stolz', '/ʃtɔlts/', 'fier', 'proud'),
  ], [
    Q(('Pourquoi l’apprenti pense-t-il pouvoir faire de la magie ?', 'Why does the apprentice think he can work magic?'), [('Il a souvent observé le maître', 'He has often watched the master'), ('Le maître lui a tout appris', 'The master has taught him everything'), ('Il a trouvé un livre de formules', 'He has found a book of spells')], 0),
    Q(('Que fait le balai ensorcelé ?', 'What does the enchanted broom do?'), [('Il va chercher de l’eau à la rivière', 'It fetches water from the river'), ('Il balaie tout l’atelier', 'It sweeps the whole workshop'), ('Il s’envole par la fenêtre', 'It flies out of the window')], 0),
  ]),
  CH('zauberlehrling-2', ('Die Geister, die ich rief', 'Les esprits que j’ai appelés', 'The spirits I summoned'), [
    [S('Doch der Besen hörte nicht auf: Das Wasser lief über den Rand der Wanne und stand bald im ganzen Zimmer.', 'Mais le balai ne s’arrêtait pas : l’eau déborda de la baignoire et monta bientôt dans toute la pièce.', 'But the broom did not stop: the water ran over the edge of the tub and soon stood in the whole room.'),
     S('Erst jetzt wurde dem Lehrling klar, dass er das Wort vergessen hatte, mit dem sich der Zauber beenden ließ.', 'C’est seulement alors que l’apprenti comprit qu’il avait oublié le mot qui permettait de mettre fin au sortilège.', 'Only now did the apprentice realise that he had forgotten the word with which the spell could be ended.'),
     S('In seiner Verzweiflung griff er zum Beil und schlug den Besen entzwei, aber nun liefen zwei Besen zum Fluss, und das Wasser stieg doppelt so schnell.', 'Dans son désespoir, il saisit la hache et fendit le balai en deux, mais voilà que deux balais couraient à la rivière, et l’eau monta deux fois plus vite.', 'In his despair he seized the axe and split the broom in two, but now two brooms ran to the river, and the water rose twice as fast.')],
    [S('Wäre der Meister nicht in diesem Augenblick zurückgekehrt, wäre das ganze Haus überschwemmt worden.', 'Si le maître n’était pas revenu à cet instant, toute la maison aurait été inondée.', 'Had the master not returned at that moment, the whole house would have been flooded.'),
     S('Mit einem einzigen Satz schickte er die Besen in die Ecke zurück und erklärte, nur der Meister dürfe sie rufen.', 'D’une seule phrase, il renvoya les balais dans leur coin et déclara que seul le maître avait le droit de les appeler.', 'With a single sentence he sent the brooms back to their corner and declared that only the master might call them.'),
     S('Der Lehrling soll danach geschworen haben, nie wieder etwas zu beginnen, was er nicht auch beenden könne.', 'On dit que l’apprenti jura ensuite de ne plus jamais commencer ce qu’il ne saurait pas aussi terminer.', 'The apprentice is said to have sworn afterwards never again to start anything he could not also finish.')],
  ], [
    W('der Rand', '/deːɐ̯ ʁant/', 'le bord', 'the edge'),
    W('der Zauber', '/deːɐ̯ ˈtsaʊbɐ/', 'le sortilège, la magie', 'the spell, magic'),
    W('die Verzweiflung', '/diː fɛɐ̯ˈtsvaɪflʊŋ/', 'le désespoir', 'despair'),
    W('das Beil', '/das baɪl/', 'la hache', 'the axe'),
    W('zurückkehren', '/tsuˈʁʏkˌkeːʁən/', 'revenir', 'to return'),
    W('schwören', '/ˈʃvøːʁən/', 'jurer', 'to swear'),
  ], [
    Q(('Quel est le problème de l’apprenti ?', 'What is the apprentice’s problem?'), [('Il a oublié le mot qui arrête le sortilège', 'He has forgotten the word that stops the spell'), ('Il ne trouve plus le balai', 'He cannot find the broom any more'), ('Le maître a emporté la baignoire', 'The master has taken the tub away')], 0),
    Q(('Que se passe-t-il quand il fend le balai ?', 'What happens when he splits the broom?'), [('Deux balais apportent de l’eau', 'Two brooms bring water'), ('Le balai s’arrête enfin', 'The broom finally stops'), ('L’eau disparaît', 'The water disappears')], 0),
  ]),
])

ERLKOENIG = STORY('erlkoenig', 'E', 'GOETHEB2', '#2F4F4A', ('Der Erlkönig', 'Le Roi des Aulnes', 'The Erlking'),
  ('Un père chevauche dans la nuit avec son fils malade, et l’enfant voit ce que le père ne voit pas. D’après la ballade de Goethe.', 'A father rides through the night with his sick son, and the child sees what the father does not. After Goethe’s ballad.'), [
  CH('erlkoenig-1', ('Der Ritt durch die Nacht', 'La chevauchée dans la nuit', 'The ride through the night'), [
    [S('Spät in der Nacht ritt ein Vater durch den Wind, seinen kranken Sohn fest im Arm.', 'Tard dans la nuit, un père chevauchait dans le vent, son fils malade serré dans ses bras.', 'Late at night a father rode through the wind, his sick son held tight in his arms.'),
     S('Plötzlich verbarg das Kind sein Gesicht und fragte, ob der Vater den Erlkönig mit Krone und Mantel nicht sehe.', 'Soudain, l’enfant cacha son visage et demanda si le père ne voyait pas le Roi des Aulnes avec sa couronne et son manteau.', 'Suddenly the child hid his face and asked whether his father did not see the Erlking with his crown and cloak.'),
     S('Der Vater antwortete ruhig, das sei nur ein Streifen Nebel über den Wiesen.', 'Le père répondit calmement que ce n’était qu’une traînée de brouillard au-dessus des prés.', 'The father answered calmly that it was only a streak of mist over the meadows.')],
    [S('Doch das Kind hörte eine leise Stimme, die ihm schöne Spiele und bunte Blumen am Ufer versprach.', 'Mais l’enfant entendait une voix douce qui lui promettait de beaux jeux et des fleurs de toutes les couleurs sur la rive.', 'But the child heard a soft voice that promised him lovely games and bright flowers on the shore.'),
     S('„Hörst du nicht, was er mir zuflüstert?“, rief es. Der Vater meinte, es sei bloß der Wind in den trockenen Blättern.', '« N’entends-tu pas ce qu’il me chuchote ? » s’écria-t-il. Le père estima que ce n’était que le vent dans les feuilles sèches.', '“Do you not hear what he whispers to me?” he cried. The father said it was merely the wind in the dry leaves.'),
     S('Er tat so, als ob er keine Angst hätte, und trieb das Pferd dennoch schneller an.', 'Il faisait comme s’il n’avait pas peur, et pourtant il pressa son cheval.', 'He acted as if he were not afraid, and yet he urged the horse on faster.')],
  ], [
    W('verbergen', '/fɛɐ̯ˈbɛʁɡn̩/', 'cacher', 'to hide'),
    W('die Krone', '/diː ˈkʁoːnə/', 'la couronne', 'the crown'),
    W('der Streifen', '/deːɐ̯ ˈʃtʁaɪfn̩/', 'la bande, la traînée', 'the streak, the strip'),
    W('die Wiese', '/diː ˈviːzə/', 'le pré', 'the meadow'),
    W('das Ufer', '/das ˈuːfɐ/', 'la rive', 'the shore, the bank'),
    W('antreiben', '/ˈanˌtʁaɪbn̩/', 'presser, pousser en avant', 'to urge on'),
  ], [
    Q(('Que voit l’enfant ?', 'What does the child see?'), [('Le Roi des Aulnes avec une couronne', 'The Erlking with a crown'), ('Un loup au bord du chemin', 'A wolf by the roadside'), ('Sa mère qui l’attend', 'His mother waiting for him')], 0),
    Q(('Comment le père explique-t-il ce que l’enfant voit et entend ?', 'How does the father explain what the child sees and hears?'), [('Par le brouillard et le vent', 'By the mist and the wind'), ('Par un rêve', 'By a dream'), ('Par des voyageurs sur la route', 'By travellers on the road')], 0),
  ]),
  CH('erlkoenig-2', ('Die Stimme im Wind', 'La voix dans le vent', 'The voice in the wind'), [
    [S('Die Stimme wurde lockender: Die Töchter des Königs würden das Kind wiegen und für es tanzen und singen.', 'La voix se fit plus enjôleuse : les filles du roi berceraient l’enfant, danseraient et chanteraient pour lui.', 'The voice grew more enticing: the king’s daughters would rock the child and dance and sing for him.'),
     S('Der Vater behauptete, dort hinten stünden nur alte, graue Weiden, obwohl ihm selbst unheimlich zumute war.', 'Le père affirma qu’il n’y avait là-bas que de vieux saules gris, alors que lui-même se sentait mal à l’aise.', 'The father claimed that only old grey willows stood over there, although he himself felt uneasy.'),
     S('Da drohte die Stimme: Wenn das Kind nicht freiwillig komme, werde sie Gewalt gebrauchen.', 'Alors la voix menaça : si l’enfant ne venait pas de son plein gré, elle emploierait la force.', 'Then the voice threatened: if the child did not come willingly, it would use force.')],
    [S('Das Kind schrie auf, der Erlkönig habe ihm wehgetan, und dem Vater lief es kalt über den Rücken.', 'L’enfant poussa un cri : le Roi des Aulnes lui avait fait mal ; et le père sentit un frisson lui courir dans le dos.', 'The child cried out that the Erlking had hurt him, and a shiver ran down the father’s back.'),
     S('Er ritt, so schnell er konnte, und erreichte den Hof mit letzter Kraft.', 'Il chevaucha aussi vite qu’il le put et atteignit la ferme à bout de forces.', 'He rode as fast as he could and reached the farm with his last strength.'),
     S('Als er aber in seine Arme blickte, war es zu spät: Hätte er dem Kind doch nur früher geglaubt!', 'Mais quand il baissa les yeux vers ses bras, il était trop tard : si seulement il avait cru l’enfant plus tôt !', 'But when he looked down into his arms, it was too late: if only he had believed the child sooner!')],
  ], [
    W('wiegen', '/ˈviːɡn̩/', 'bercer', 'to rock'),
    W('die Weide', '/diː ˈvaɪdə/', 'le saule', 'the willow'),
    W('unheimlich', '/ˈʊnhaɪmlɪç/', 'inquiétant, sinistre', 'eerie, uncanny'),
    W('drohen', '/ˈdʁoːən/', 'menacer', 'to threaten'),
    W('die Gewalt', '/diː ɡəˈvalt/', 'la force, la violence', 'force, violence'),
    W('der Hof', '/deːɐ̯ hoːf/', 'la ferme, la cour', 'the farm, the yard'),
  ], [
    Q(('Que promet la voix à l’enfant ?', 'What does the voice promise the child?'), [('Que les filles du roi s’occuperont de lui', 'That the king’s daughters will look after him'), ('Qu’il deviendra roi à son tour', 'That he will become king in turn'), ('Que son père sera riche', 'That his father will be rich')], 0),
    Q(('Que regrette le père à la fin ?', 'What does the father regret at the end?'), [('De ne pas avoir cru l’enfant plus tôt', 'Not having believed the child sooner'), ('D’avoir pris le mauvais chemin', 'Having taken the wrong road'), ('D’être parti sans manteau', 'Having left without a cloak')], 0),
  ]),
])

SIEGFRIED = STORY('siegfried-drache', 'N', 'GOETHEC1', '#5A3A4A', ('Siegfried und der Drache', 'Siegfried et le dragon', 'Siegfried and the Dragon'),
  ('Comment le jeune Siegfried devint invulnérable, à un endroit près. D’après la Chanson des Nibelungen.', 'How young Siegfried became invulnerable, save for one spot. After the Song of the Nibelungs.'), [
  CH('siegfried-drache-1', ('Der Kampf auf der Heide', 'Le combat sur la lande', 'The fight on the heath'), [
    [S('Von dem jungen Siegfried, dem Sohn eines Königs am Niederrhein, wird berichtet, er habe schon früh jede Gefahr gesucht, statt ihr auszuweichen.', 'Du jeune Siegfried, fils d’un roi du Rhin inférieur, on rapporte qu’il chercha très tôt le danger au lieu de l’éviter.', 'Of young Siegfried, the son of a king on the Lower Rhine, it is reported that from an early age he sought out every danger instead of avoiding it.'),
     S('Auf einer einsamen Heide hauste ein Drache, der einen unermesslichen Schatz bewachte und vor dem selbst erfahrene Krieger zurückschreckten.', 'Sur une lande solitaire vivait un dragon qui gardait un trésor incommensurable et devant lequel même des guerriers aguerris reculaient.', 'On a lonely heath dwelt a dragon that guarded an immeasurable treasure and from which even seasoned warriors shrank back.'),
     S('Ungeachtet aller Warnungen ritt Siegfried hinaus, zumal ihn weniger das Gold als der Ruhm lockte.', 'En dépit de tous les avertissements, Siegfried partit à cheval, d’autant que c’était moins l’or que la gloire qui l’attirait.', 'Regardless of all warnings, Siegfried rode out, especially as it was fame rather than gold that drew him.')],
    [S('Der Kampf, über dessen Dauer die Quellen schweigen, endete mit dem Tod des Ungeheuers.', 'Le combat, sur la durée duquel les sources se taisent, s’acheva par la mort du monstre.', 'The fight, on whose length the sources are silent, ended with the monster’s death.'),
     S('Indem Siegfried anschließend im Blut des Drachen badete, wurde seine Haut so hart wie Horn.', 'En se baignant ensuite dans le sang du dragon, Siegfried eut la peau aussi dure que la corne.', 'By bathing afterwards in the dragon’s blood, Siegfried made his skin as hard as horn.'),
     S('Kein Schwert, so scharf es auch sein mochte, konnte ihn fortan verwunden.', 'Aucune épée, si tranchante fût-elle, ne pouvait désormais le blesser.', 'No sword, however sharp it might be, could wound him from then on.')],
  ], [
    W('ausweichen', '/ˈaʊsˌvaɪçn̩/', 'éviter, esquiver', 'to avoid, to dodge'),
    W('die Heide', '/diː ˈhaɪdə/', 'la lande', 'the heath'),
    W('unermesslich', '/ʊnʔɛɐ̯ˈmɛslɪç/', 'incommensurable', 'immeasurable'),
    W('zurückschrecken', '/tsuˈʁʏkˌʃʁɛkn̩/', 'reculer (d’effroi)', 'to shrink back'),
    W('das Horn', '/das hɔʁn/', 'la corne', 'horn'),
    W('verwunden', '/fɛɐ̯ˈvʊndn̩/', 'blesser', 'to wound'),
  ], [
    Q(('Qu’est-ce qui attire surtout Siegfried vers le dragon ?', 'What chiefly draws Siegfried to the dragon?'), [('La gloire, plus que l’or', 'Fame, more than gold'), ('L’ordre de son père', 'His father’s order'), ('La peur des habitants', 'The inhabitants’ fear')], 0),
    Q(('Comment devient-il presque invulnérable ?', 'How does he become almost invulnerable?'), [('En se baignant dans le sang du dragon', 'By bathing in the dragon’s blood'), ('En mangeant le cœur du dragon', 'By eating the dragon’s heart'), ('En portant une armure d’or', 'By wearing golden armour')], 0),
  ]),
  CH('siegfried-drache-2', ('Das Lindenblatt', 'La feuille de tilleul', 'The linden leaf'), [
    [S('Was Siegfried nicht bemerkt hatte: Während des Bades war ihm ein Lindenblatt zwischen die Schultern gefallen.', 'Ce que Siegfried n’avait pas remarqué : pendant le bain, une feuille de tilleul lui était tombée entre les épaules.', 'What Siegfried had not noticed: during the bath a linden leaf had fallen between his shoulders.'),
     S('An dieser einen, von dem Blatt bedeckten Stelle blieb er verwundbar wie jeder andere Mensch.', 'À ce seul endroit, recouvert par la feuille, il resta vulnérable comme n’importe quel homme.', 'At this one spot, covered by the leaf, he remained as vulnerable as any other man.'),
     S('Er vertraute das Geheimnis nur seiner Frau Kriemhild an, die es aus Sorge um ihn nicht für sich behielt.', 'Il ne confia le secret qu’à sa femme Kriemhild, qui, par inquiétude pour lui, ne le garda pas pour elle.', 'He entrusted the secret only to his wife Kriemhild, who, out of concern for him, did not keep it to herself.')],
    [S('Hagen von Tronje, der ihr versichert hatte, er wolle den Helden im Kampf beschützen, bat sie, die Stelle mit einem kleinen Kreuz auf dem Gewand zu kennzeichnen.', 'Hagen de Tronje, qui lui avait assuré vouloir protéger le héros au combat, la pria de marquer l’endroit d’une petite croix sur le vêtement.', 'Hagen of Tronje, who had assured her that he wished to protect the hero in battle, asked her to mark the spot with a small cross on his garment.'),
     S('Hätte Kriemhild geahnt, wozu dieses Zeichen dienen sollte, wäre es nie genäht worden.', 'Si Kriemhild avait deviné à quoi ce signe devait servir, il n’aurait jamais été cousu.', 'Had Kriemhild suspected what this mark was to be used for, it would never have been sewn.'),
     S('So aber wurde ausgerechnet ihre Fürsorge dem Unverwundbaren zum Verhängnis, als er sich bei einer Jagd über eine Quelle beugte.', 'Mais c’est ainsi que sa sollicitude, précisément, fut fatale à l’invulnérable, lorsqu’il se pencha sur une source au cours d’une chasse.', 'As it was, her very care proved the undoing of the invulnerable man when he bent over a spring during a hunt.')],
  ], [
    W('das Lindenblatt', '/das ˈlɪndn̩ˌblat/', 'la feuille de tilleul', 'the linden leaf'),
    W('verwundbar', '/fɛɐ̯ˈvʊntbaːɐ̯/', 'vulnérable', 'vulnerable'),
    W('anvertrauen', '/ˈanfɛɐ̯ˌtʁaʊən/', 'confier', 'to entrust, to confide'),
    W('das Gewand', '/das ɡəˈvant/', 'le vêtement, l’habit', 'the garment'),
    W('ahnen', '/ˈaːnən/', 'se douter de, pressentir', 'to suspect, to sense'),
    W('das Verhängnis', '/das fɛɐ̯ˈhɛŋnɪs/', 'la fatalité, la perte', 'doom, undoing'),
  ], [
    Q(('Pourquoi Siegfried reste-t-il vulnérable à un endroit ?', 'Why does Siegfried remain vulnerable in one spot?'), [('Une feuille de tilleul y était tombée', 'A linden leaf had fallen there'), ('Le sang du dragon manquait', 'There was not enough dragon’s blood'), ('Il avait gardé son armure', 'He had kept his armour on')], 0),
    Q(('Pourquoi Kriemhild marque-t-elle l’endroit d’une croix ?', 'Why does Kriemhild mark the spot with a cross?'), [('Elle croit que Hagen veut protéger son mari', 'She believes Hagen wants to protect her husband'), ('Elle veut se venger de Siegfried', 'She wants revenge on Siegfried'), ('Le roi le lui ordonne', 'The king orders her to')], 0),
  ]),
])

AUGUSTIN = STORY('lieber-augustin', 'O', 'GOETHEC1', '#8A5A2A', ('Der liebe Augustin', 'Le Cher Augustin', 'Dear Augustin'),
  ('Vienne, 1679 : un musicien de taverne tombe dans la fosse aux pestiférés… et en ressort en chantant. Légende viennoise.', 'Vienna, 1679: a tavern musician falls into the plague pit… and comes out singing. A Viennese legend.'), [
  CH('lieber-augustin-1', ('Die Stadt im Pestjahr', 'La ville, l’année de la peste', 'The city in the plague year'), [
    [S('Im Jahr 1679 wütete in Wien die Pest, der binnen weniger Monate Zehntausende zum Opfer fielen.', 'En 1679, la peste sévissait à Vienne ; en quelques mois, des dizaines de milliers de personnes en furent victimes.', 'In 1679 the plague raged in Vienna; within a few months tens of thousands fell victim to it.'),
     S('Wer es sich leisten konnte, hatte die Stadt längst verlassen; die Zurückgebliebenen mieden einander, soweit es eben ging.', 'Ceux qui en avaient les moyens avaient quitté la ville depuis longtemps ; ceux qui restaient s’évitaient autant que faire se pouvait.', 'Those who could afford it had long since left the city; those who stayed behind avoided one another as far as was possible.'),
     S('Nur in einem Wirtshaus am Fleischmarkt ging es noch laut zu, denn dort spielte Abend für Abend der Sackpfeifer Augustin.', 'Seule une taverne du Fleischmarkt restait bruyante, car le joueur de cornemuse Augustin y jouait soir après soir.', 'Only in one tavern on the Fleischmarkt was it still noisy, for there the bagpiper Augustin played evening after evening.')],
    [S('Man nannte ihn den lieben Augustin, weil er selbst den Verzweifelten ein Lachen entlockte.', 'On l’appelait le Cher Augustin, parce qu’il arrachait un rire même aux désespérés.', 'They called him Dear Augustin because he coaxed a laugh even from the despairing.'),
     S('Die Seuche schien ihn nicht im Geringsten zu kümmern: „Es ist ja doch alles hin“, pflegte er zu sagen, „da kann man ruhig noch eins trinken.“', 'L’épidémie ne semblait pas le préoccuper le moins du monde : « De toute façon, tout est fichu, avait-il coutume de dire, alors on peut bien en boire encore un. »', 'The epidemic did not seem to trouble him in the least: “It is all gone anyway,” he used to say, “so one may as well have another drink.”'),
     S('Eines Nachts hatte er jedoch dermaßen viel getrunken, dass er auf dem Heimweg im Rinnstein einschlief.', 'Une nuit, cependant, il avait tellement bu qu’il s’endormit dans le caniveau en rentrant chez lui.', 'One night, however, he had drunk so much that he fell asleep in the gutter on his way home.')],
  ], [
    W('wüten', '/ˈvyːtn̩/', 'sévir, faire rage', 'to rage'),
    W('meiden', '/ˈmaɪdn̩/', 'éviter, fuir', 'to avoid, to shun'),
    W('das Wirtshaus', '/das ˈvɪʁtsˌhaʊs/', 'la taverne, l’auberge', 'the tavern, the inn'),
    W('entlocken', '/ɛntˈlɔkn̩/', 'arracher, soutirer', 'to coax out of'),
    W('die Seuche', '/diː ˈzɔʏçə/', 'l’épidémie', 'the epidemic'),
    W('der Rinnstein', '/deːɐ̯ ˈʁɪnˌʃtaɪn/', 'le caniveau', 'the gutter'),
  ], [
    Q(('Pourquoi appelle-t-on le musicien « le Cher Augustin » ?', 'Why is the musician called “Dear Augustin”?'), [('Il fait rire même les désespérés', 'He makes even the despairing laugh'), ('Il soigne les malades', 'He tends the sick'), ('Il offre à boire à tout le monde', 'He buys everyone drinks')], 0),
    Q(('Que lui arrive-t-il une nuit ?', 'What happens to him one night?'), [('Il s’endort ivre dans la rue', 'He falls asleep drunk in the street'), ('Il quitte Vienne', 'He leaves Vienna'), ('Il perd sa cornemuse', 'He loses his bagpipes')], 0),
  ]),
  CH('lieber-augustin-2', ('Das Lied aus der Grube', 'La chanson dans la fosse', 'The song from the pit'), [
    [S('Die Pestknechte, die im Morgengrauen die Toten einsammelten, hielten den reglosen Mann für eines ihrer Opfer.', 'Les croque-morts de la peste, qui ramassaient les morts à l’aube, prirent l’homme inerte pour l’une des victimes.', 'The plague carriers who collected the dead at dawn took the motionless man for one of the victims.'),
     S('Ohne lange zu prüfen, luden sie ihn samt seinem Dudelsack auf den Karren und warfen ihn vor der Stadtmauer in eine offene Grube.', 'Sans vérifier longtemps, ils le chargèrent sur la charrette avec sa cornemuse et le jetèrent dans une fosse ouverte, devant les remparts.', 'Without checking for long, they loaded him and his bagpipes onto the cart and threw him into an open pit outside the city wall.'),
     S('Als Augustin erwachte, begriff er nicht sogleich, wo er sich befand, wohl aber, dass er allein nicht hinauskommen würde.', 'Quand Augustin se réveilla, il ne comprit pas tout de suite où il se trouvait, mais bien qu’il n’en sortirait pas seul.', 'When Augustin awoke, he did not grasp at once where he was, but he did grasp that he would not get out alone.')],
    [S('Anstatt zu schreien, was ohnehin niemand gehört hätte, griff er nach seinem Instrument und spielte, so laut er konnte.', 'Au lieu de crier, ce que personne n’aurait entendu de toute façon, il saisit son instrument et joua aussi fort qu’il le put.', 'Instead of shouting, which nobody would have heard anyway, he reached for his instrument and played as loudly as he could.'),
     S('Vorübergehende, denen die Musik aus der Erde unheimlich vorkam, holten schließlich Hilfe und zogen ihn heraus.', 'Des passants, à qui cette musique sortie de terre parut inquiétante, finirent par aller chercher de l’aide et le tirèrent de là.', 'Passers-by, to whom the music from the earth seemed uncanny, finally fetched help and pulled him out.'),
     S('Entgegen allen Erwartungen blieb er gesund, was die Wiener als Zeichen deuteten: Wer den Humor nicht verliere, den hole so schnell nichts.', 'Contre toute attente, il resta en bonne santé, ce que les Viennois interprétèrent comme un signe : celui qui ne perd pas son humour, rien ne l’emporte si vite.', 'Contrary to all expectations he stayed healthy, which the Viennese took as a sign: whoever keeps his sense of humour is not so easily carried off.')],
  ], [
    W('das Morgengrauen', '/das ˈmɔʁɡn̩ˌɡʁaʊən/', 'l’aube', 'dawn'),
    W('reglos', '/ˈʁeːkloːs/', 'inerte, immobile', 'motionless'),
    W('der Karren', '/deːɐ̯ ˈkaʁən/', 'la charrette', 'the cart'),
    W('die Grube', '/diː ˈɡʁuːbə/', 'la fosse', 'the pit'),
    W('begreifen', '/bəˈɡʁaɪfn̩/', 'comprendre, saisir', 'to grasp'),
    W('der Dudelsack', '/deːɐ̯ ˈduːdl̩ˌzak/', 'la cornemuse', 'the bagpipes'),
  ], [
    Q(('Pourquoi Augustin est-il jeté dans la fosse ?', 'Why is Augustin thrown into the pit?'), [('On le croit mort de la peste', 'He is thought to have died of the plague'), ('Il doit de l’argent à l’aubergiste', 'He owes the innkeeper money'), ('Il a insulté les gardes', 'He insulted the guards')], 0),
    Q(('Comment parvient-il à sortir ?', 'How does he manage to get out?'), [('Il joue de la cornemuse jusqu’à ce qu’on l’entende', 'He plays his bagpipes until he is heard'), ('Il escalade la paroi', 'He climbs the wall'), ('Il attend la nuit suivante', 'He waits for the next night')], 0),
  ]),
])

SCHLEMIHL = STORY('peter-schlemihl', 'X', 'GOETHEC2', '#4A4A52', ('Peter Schlemihls Schatten', 'L’ombre de Peter Schlemihl', 'Peter Schlemihl’s Shadow'),
  ('Un jeune homme sans le sou vend son ombre à un inconnu en habit gris. D’après le récit d’Adelbert von Chamisso.', 'A penniless young man sells his shadow to a stranger in a grey coat. After the tale by Adelbert von Chamisso.'), [
  CH('peter-schlemihl-1', ('Der Handel im Garten', 'Le marché dans le jardin', 'The bargain in the garden'), [
    [S('Peter Schlemihl, eben erst von einer beschwerlichen Seereise zurückgekehrt und ohne einen Taler in der Tasche, suchte einen reichen Herrn auf, von dem er sich eine Anstellung erhoffte.', 'Peter Schlemihl, tout juste rentré d’une pénible traversée et sans un thaler en poche, alla trouver un riche monsieur dont il espérait un emploi.', 'Peter Schlemihl, only just back from an arduous sea voyage and without a thaler in his pocket, called on a rich gentleman from whom he hoped for a position.'),
     S('In dessen Garten fiel ihm ein hagerer Mann in grauem Rock auf, der auf jeden Wunsch der Gäste in seine Tasche griff und daraus hervorholte, was eben verlangt wurde: ein Fernrohr, einen Teppich, zuletzt gar drei gesattelte Pferde.', 'Dans le jardin de celui-ci, il remarqua un homme maigre en habit gris qui, à chaque souhait des invités, plongeait la main dans sa poche et en tirait ce que l’on venait de demander : une longue-vue, un tapis, et pour finir trois chevaux sellés.', 'In the latter’s garden he noticed a gaunt man in a grey coat who, at every wish of the guests, reached into his pocket and drew out whatever had just been asked for: a telescope, a carpet, and finally even three saddled horses.'),
     S('Sonderbarer noch als das Kunststück selbst erschien es Schlemihl, dass sich niemand darüber zu wundern schien.', 'Plus étrange encore que le tour lui-même parut à Schlemihl le fait que personne ne semblait s’en étonner.', 'Stranger still than the trick itself, it seemed to Schlemihl, was that nobody appeared to be surprised by it.')],
    [S('Als er sich davonstehlen wollte, trat der Graue an ihn heran und erklärte mit ausgesuchter Höflichkeit, er habe selten einen so schönen Schatten gesehen und wäre glücklich, ihn erwerben zu dürfen.', 'Comme il voulait s’éclipser, l’homme gris s’approcha de lui et déclara, avec une politesse exquise, qu’il avait rarement vu une si belle ombre et serait heureux de pouvoir l’acquérir.', 'As he was about to slip away, the grey man approached him and declared with exquisite politeness that he had seldom seen so fine a shadow and would be happy to be allowed to acquire it.'),
     S('Zum Tausch bot er einen unscheinbaren Lederbeutel an, aus dem sich, sooft man hineingriff, zehn Goldstücke ziehen ließen.', 'En échange, il proposa une bourse de cuir sans apparence dont on pouvait, chaque fois qu’on y plongeait la main, tirer dix pièces d’or.', 'In exchange he offered an unremarkable leather purse from which, as often as one reached in, ten gold pieces could be drawn.'),
     S('Schlemihl, dem ein Schatten bis dahin als das Entbehrlichste von der Welt gegolten hatte, schlug ein, und der Fremde rollte den Schatten mit geübtem Griff vom Rasen auf und steckte ihn ein.', 'Schlemihl, pour qui une ombre avait jusqu’alors passé pour la chose la plus superflue du monde, topa, et l’étranger, d’un geste exercé, roula l’ombre sur le gazon et l’empocha.', 'Schlemihl, to whom a shadow had until then seemed the most dispensable thing in the world, agreed, and the stranger rolled the shadow up from the lawn with a practised hand and pocketed it.')],
  ], [
    W('beschwerlich', '/bəˈʃveːɐ̯lɪç/', 'pénible, fatigant', 'arduous'),
    W('hager', '/ˈhaːɡɐ/', 'maigre, décharné', 'gaunt'),
    W('sich davonstehlen', '/zɪç daˈfɔnˌʃteːlən/', 's’éclipser', 'to slip away'),
    W('erwerben', '/ɛɐ̯ˈvɛʁbn̩/', 'acquérir', 'to acquire'),
    W('unscheinbar', '/ˈʊnʃaɪnbaːɐ̯/', 'sans apparence, discret', 'unremarkable, inconspicuous'),
    W('entbehrlich', '/ɛntˈbeːɐ̯lɪç/', 'superflu, dont on peut se passer', 'dispensable'),
  ], [
    Q(('Qu’est-ce qui étonne le plus Schlemihl dans le jardin ?', 'What surprises Schlemihl most in the garden?'), [('Que personne ne s’étonne des tours de l’homme gris', 'That nobody is surprised by the grey man’s tricks'), ('Que les invités soient si pauvres', 'That the guests are so poor'), ('Que son hôte ne le reconnaisse pas', 'That his host does not recognise him')], 0),
    Q(('Pourquoi accepte-t-il le marché ?', 'Why does he accept the bargain?'), [('Une ombre lui paraît ne servir à rien', 'A shadow seems of no use to him'), ('L’homme gris le menace', 'The grey man threatens him'), ('Il veut impressionner les invités', 'He wants to impress the guests')], 0),
  ]),
  CH('peter-schlemihl-2', ('Der Mann ohne Schatten', 'L’homme sans ombre', 'The man without a shadow'), [
    [S('Kaum war er auf die sonnige Straße hinausgetreten, da riefen ihm die Kinder nach, anständige Leute pflegten ihren Schatten mitzunehmen, wenn sie in die Sonne gingen.', 'À peine était-il sorti dans la rue ensoleillée que les enfants lui crièrent que les honnêtes gens avaient coutume d’emporter leur ombre quand ils allaient au soleil.', 'Hardly had he stepped out into the sunny street when the children called after him that decent people were in the habit of taking their shadow with them when they went into the sun.'),
     S('Was ihm eben noch als Kleinigkeit erschienen war, erwies sich als das, woran die Menschen ihresgleichen erkennen.', 'Ce qui lui avait paru l’instant d’avant une bagatelle se révéla être ce à quoi les hommes reconnaissent leurs semblables.', 'What had seemed a trifle a moment before turned out to be the very thing by which people recognise their own kind.'),
     S('So unermesslich sein Reichtum auch war, er wagte sich fortan nur noch bei Dämmerung aus dem Haus und verlor, als sein Geheimnis ruchbar wurde, die Frau, die er liebte.', 'Si immense que fût sa richesse, il ne s’aventura plus désormais hors de chez lui qu’au crépuscule et perdit, lorsque son secret s’ébruita, la femme qu’il aimait.', 'Immeasurable though his wealth was, from then on he ventured out only at dusk and, when his secret became known, lost the woman he loved.')],
    [S('Nach Jahr und Tag stellte sich der Graue wieder ein und erbot sich, den Schatten zurückzugeben, vorausgesetzt, Schlemihl überschreibe ihm dafür seine Seele.', 'Au bout d’un an et un jour, l’homme gris reparut et offrit de rendre l’ombre, à condition que Schlemihl lui cède son âme en échange.', 'After a year and a day the grey man reappeared and offered to return the shadow, provided Schlemihl signed his soul over to him in exchange.'),
     S('Diesmal schlug Schlemihl aus; er warf den Beutel in einen Abgrund und zog es vor, arm und schattenlos zu bleiben, als sich ein zweites Mal übers Ohr hauen zu lassen.', 'Cette fois, Schlemihl refusa ; il jeta la bourse dans un gouffre et préféra rester pauvre et sans ombre plutôt que de se laisser rouler une seconde fois.', 'This time Schlemihl refused; he threw the purse into an abyss and preferred to remain poor and shadowless rather than be cheated a second time.'),
     S('Mit einem Paar alter Stiefel, die sich als Siebenmeilenstiefel entpuppten, durchwanderte er fortan die Erde und widmete den Rest seines Lebens der Erforschung der Natur.', 'Chaussé d’une paire de vieilles bottes qui se révélèrent être des bottes de sept lieues, il parcourut désormais la terre et consacra le reste de sa vie à l’étude de la nature.', 'With a pair of old boots that turned out to be seven-league boots, he roamed the earth from then on and devoted the rest of his life to the study of nature.')],
  ], [
    W('anständig', '/ˈanʃtɛndɪç/', 'honnête, convenable', 'decent, respectable'),
    W('ihresgleichen', '/ˈiːʁəsˌɡlaɪçn̩/', 'leurs semblables', 'their own kind'),
    W('die Dämmerung', '/diː ˈdɛməʁʊŋ/', 'le crépuscule', 'dusk, twilight'),
    W('ruchbar werden', '/ˈʁuːxbaːɐ̯ ˈveːɐ̯dn̩/', 's’ébruiter', 'to become known'),
    W('ausschlagen', '/ˈaʊsˌʃlaːɡn̩/', 'refuser, décliner', 'to turn down'),
    W('sich entpuppen als', '/zɪç ɛntˈpʊpn̩ als/', 'se révéler être', 'to turn out to be'),
  ], [
    Q(('Que découvre Schlemihl une fois dans la rue ?', 'What does Schlemihl discover once he is in the street?'), [('Que l’ombre est ce à quoi les hommes se reconnaissent', 'That a shadow is how people recognise one another'), ('Que la bourse est vide', 'That the purse is empty'), ('Que l’homme gris l’a suivi', 'That the grey man has followed him')], 0),
    Q(('Que répond-il à la seconde offre de l’homme gris ?', 'How does he answer the grey man’s second offer?'), [('Il refuse et jette la bourse', 'He refuses and throws the purse away'), ('Il cède son âme pour retrouver son ombre', 'He gives up his soul to get his shadow back'), ('Il demande un délai', 'He asks for more time')], 0),
  ]),
])

KALTESHERZ = STORY('das-kalte-herz', 'Y', 'GOETHEC2', '#3E5A4A', ('Das kalte Herz', 'Le Cœur froid', 'The Cold Heart'),
  ('Dans la Forêt-Noire, un charbonnier échange son cœur contre une pierre pour devenir riche. D’après le conte de Wilhelm Hauff.', 'In the Black Forest, a charcoal burner trades his heart for a stone in order to become rich. After the tale by Wilhelm Hauff.'), [
  CH('das-kalte-herz-1', ('Der Kohlenbrenner und das Glasmännlein', 'Le charbonnier et le Petit Homme de verre', 'The charcoal burner and the Little Glass Man'), [
    [S('Peter Munk, ein junger Kohlenbrenner im Schwarzwald, haderte mit seinem Los: Tagaus, tagein saß er rußgeschwärzt am Meiler, während die Glasmacher und Flößer in den Wirtshäusern das große Wort führten.', 'Peter Munk, jeune charbonnier de la Forêt-Noire, s’en prenait à son sort : jour après jour, il restait assis, noir de suie, près de sa meule, tandis que les verriers et les flotteurs tenaient le haut du pavé dans les auberges.', 'Peter Munk, a young charcoal burner in the Black Forest, railed against his lot: day in, day out he sat blackened with soot by his kiln while the glassmakers and raftsmen held forth in the taverns.'),
     S('Von einem Waldgeist, dem Glasmännlein, der Sonntagskindern drei Wünsche gewährte, hatte er als Kind reden hören.', 'Enfant, il avait entendu parler d’un esprit de la forêt, le Petit Homme de verre, qui accordait trois vœux aux enfants nés un dimanche.', 'As a child he had heard tell of a forest spirit, the Little Glass Man, who granted three wishes to children born on a Sunday.'),
     S('Er suchte ihn auf, vergeudete jedoch die ersten beiden Wünsche an Tanzkunst, volle Taschen und eine Glashütte, von deren Führung er nichts verstand.', 'Il alla le trouver, mais gaspilla ses deux premiers vœux pour savoir danser, avoir les poches pleines et posséder une verrerie qu’il ne savait nullement diriger.', 'He sought him out but squandered the first two wishes on skill at dancing, full pockets and a glassworks he had no idea how to run.')],
    [S('„Verstand hättest du dir wünschen sollen“, schalt ihn das Männlein und behielt den dritten Wunsch einstweilen zurück.', '« C’est du bon sens que tu aurais dû souhaiter », le gronda le petit homme, et il garda pour l’instant le troisième vœu en réserve.', '“It is good sense you should have wished for,” the little man scolded him, and for the time being held back the third wish.'),
     S('Es kam, wie es kommen musste: Binnen Jahresfrist war die Glashütte verspielt und Peter ärmer als zuvor.', 'Il arriva ce qui devait arriver : en moins d’un an, la verrerie était perdue au jeu et Peter plus pauvre qu’avant.', 'What had to happen happened: within a year the glassworks had been gambled away and Peter was poorer than before.'),
     S('In seiner Not wandte er sich an den anderen Geist des Waldes, den riesenhaften Holländer-Michel, von dem es hieß, er mache jeden reich, der ihm nur einen kleinen Gefallen tue.', 'Dans sa détresse, il se tourna vers l’autre esprit de la forêt, le gigantesque Michel le Hollandais, dont on disait qu’il enrichissait quiconque lui rendait seulement un petit service.', 'In his distress he turned to the forest’s other spirit, the gigantic Dutch Michael, of whom it was said that he made rich anyone who merely did him a small favour.')],
  ], [
    W('hadern mit', '/ˈhaːdɐn mɪt/', 's’en prendre à, être en conflit avec', 'to rail against'),
    W('der Meiler', '/deːɐ̯ ˈmaɪlɐ/', 'la meule (à charbon de bois)', 'the charcoal kiln'),
    W('gewähren', '/ɡəˈvɛːʁən/', 'accorder', 'to grant'),
    W('vergeuden', '/fɛɐ̯ˈɡɔʏdn̩/', 'gaspiller', 'to squander'),
    W('schelten', '/ˈʃɛltn̩/', 'gronder', 'to scold'),
    W('einstweilen', '/ˈaɪnstvaɪlən/', 'pour l’instant, en attendant', 'for the time being'),
  ], [
    Q(('Que reproche le Petit Homme de verre à Peter ?', 'What does the Little Glass Man reproach Peter with?'), [('De ne pas avoir souhaité du bon sens', 'Not having wished for good sense'), ('D’être né un dimanche', 'Having been born on a Sunday'), ('D’avoir quitté la forêt', 'Having left the forest')], 0),
    Q(('Pourquoi Peter va-t-il trouver Michel le Hollandais ?', 'Why does Peter go to Dutch Michael?'), [('Il a tout perdu et espère devenir riche', 'He has lost everything and hopes to become rich'), ('Il veut lui vendre sa verrerie', 'He wants to sell him his glassworks'), ('Le Petit Homme de verre le lui conseille', 'The Little Glass Man advises him to')], 0),
  ]),
  CH('das-kalte-herz-2', ('Das Herz aus Stein', 'Le cœur de pierre', 'The heart of stone'), [
    [S('Der Gefallen bestand darin, sein Herz herzugeben und sich stattdessen einen Stein in die Brust setzen zu lassen; ein Herz, so Michel, mache dem Menschen ohnehin nur Kummer.', 'Le service consistait à donner son cœur et à se faire mettre à la place une pierre dans la poitrine ; un cœur, selon Michel, ne causait de toute façon que du chagrin à l’homme.', 'The favour consisted in handing over his heart and having a stone set in his breast instead; a heart, according to Michael, only brought a man sorrow anyway.'),
     S('Peter willigte ein und wurde reich, doch weder Musik noch Landschaft noch der Anblick seiner Mutter vermochten ihn fortan zu rühren.', 'Peter consentit et devint riche, mais ni la musique, ni les paysages, ni la vue de sa mère ne purent désormais l’émouvoir.', 'Peter consented and grew rich, but neither music nor landscape nor the sight of his mother could move him from then on.'),
     S('Er trieb Schulden mit unerbittlicher Härte ein, wies Bettler von der Tür und erschlug im Jähzorn seine Frau, weil sie einem alten Mann zu trinken gegeben hatte.', 'Il recouvrait ses créances avec une dureté implacable, chassait les mendiants de sa porte et, dans un accès de colère, frappa à mort sa femme parce qu’elle avait donné à boire à un vieil homme.', 'He collected debts with relentless harshness, turned beggars from his door and in a fit of rage struck his wife dead because she had given an old man a drink.')],
    [S('Der Alte war kein anderer als das Glasmännlein, bei dem Peter nun, da ihn zum ersten Mal etwas wie Reue anwandelte, seinen dritten Wunsch einlöste: sein Herz zurückzubekommen.', 'Le vieillard n’était autre que le Petit Homme de verre, auprès de qui Peter, maintenant qu’une sorte de remords l’effleurait pour la première fois, fit valoir son troisième vœu : récupérer son cœur.', 'The old man was none other than the Little Glass Man, with whom Peter, now that something like remorse touched him for the first time, redeemed his third wish: to get his heart back.'),
     S('Mit einer List, zu der ihm der Geist geraten hatte, brachte er den Holländer-Michel dazu, ihm das echte Herz probeweise wieder einzusetzen, und hielt ihm dann ein Kreuz entgegen.', 'Par une ruse que l’esprit lui avait conseillée, il amena Michel le Hollandais à lui remettre à l’essai son vrai cœur, puis il brandit une croix devant lui.', 'By a ruse the spirit had advised, he induced Dutch Michael to put the real heart back on trial, and then held up a cross to him.'),
     S('Arm wie zuvor, aber um ein schlagendes Herz reicher, fand er Frau und Mutter lebend wieder, und es heißt, er habe fortan lieber wenig besessen als ein kaltes Herz.', 'Pauvre comme avant, mais plus riche d’un cœur qui battait, il retrouva sa femme et sa mère en vie, et l’on dit qu’il préféra désormais posséder peu plutôt qu’un cœur froid.', 'Poor as before but richer by a beating heart, he found his wife and mother alive again, and it is said that from then on he would rather own little than have a cold heart.')],
  ], [
    W('der Kummer', '/deːɐ̯ ˈkʊmɐ/', 'le chagrin', 'sorrow, grief'),
    W('einwilligen', '/ˈaɪnˌvɪlɪɡn̩/', 'consentir', 'to consent'),
    W('rühren', '/ˈʁyːʁən/', 'émouvoir', 'to move, to touch'),
    W('unerbittlich', '/ʊnʔɛɐ̯ˈbɪtlɪç/', 'implacable', 'relentless'),
    W('die Reue', '/diː ˈʁɔʏə/', 'le remords, le repentir', 'remorse'),
    W('die List', '/diː lɪst/', 'la ruse', 'the ruse'),
  ], [
    Q(('Que perd Peter en recevant le cœur de pierre ?', 'What does Peter lose when he receives the stone heart?'), [('La capacité d’être ému', 'The ability to be moved'), ('Toute sa fortune', 'His whole fortune'), ('La mémoire', 'His memory')], 0),
    Q(('À quoi emploie-t-il son troisième vœu ?', 'What does he use his third wish for?'), [('À récupérer son vrai cœur', 'To get his real heart back'), ('À devenir encore plus riche', 'To become even richer'), ('À se venger de Michel', 'To take revenge on Michael')], 0),
  ]),
])

DE_STORIES = [BREMER, BREI, STERN, FROSCH, HANS, FISCHER, HEINZEL, ZAUBER, ERLKOENIG, SIEGFRIED, AUGUSTIN, SCHLEMIHL, KALTESHERZ]

import sys
sys.path.insert(0, os.path.dirname(__file__))
from reading_mix import mix
mix(DE_STORIES)

data = json.load(open(P, encoding='utf-8'))
data['stories'] = [s for s in data['stories'] if not s['level'].startswith('GOETHE')] + DE_STORIES
data.setdefault('notices', {})['de'] = {'fr': 'Contes des frères Grimm, légendes d’Allemagne et d’Autriche, ballades de Goethe, épisodes des Nibelungen et récits de Chamisso et de Hauff (domaine public), réécrits en prose pour Koto Quest, dans un allemand adapté à chaque niveau. La prononciation des mots est notée en alphabet phonétique (allemand standard).', 'en': 'Tales by the Brothers Grimm, legends of Germany and Austria, ballads by Goethe, episodes from the Nibelungs and stories by Chamisso and Hauff (public domain), retold in prose for Koto Quest, in German suited to each level. Word pronunciation is given in the phonetic alphabet (standard German).'}
slugs = [c['slug'] for s in data['stories'] for c in s['chapters']]
assert len(slugs) == len(set(slugs)), 'slug de chapitre en double'
others = {s['glyph'] for s in data['stories'] if not s['level'].startswith('GOETHE')}
glyphs = [s['glyph'] for s in DE_STORIES]
assert len(glyphs) == len(set(glyphs)) and not others & set(glyphs), 'glyphe de conte en double'
for s in DE_STORIES:
    for c in s['chapters']:
        assert len(c['words']) >= 6, c['slug']
        for q in c['questions']:
            assert 0 <= q['answer'] < len(q['choices'])
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Contes allemands :', len(DE_STORIES), 'contes,', sum(len(s['chapters']) for s in DE_STORIES), 'chapitres')
