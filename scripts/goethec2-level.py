# Niveau Goethe-Zertifikat C2 (allemand, CECRL C2) : 8 étapes à Berlin et dans les contes des romantiques (Hoffmann, Chamisso, Hauff, Kleist).
# Mode histoire : l'apprenti·e des frères Grimm franchit « la porte des maîtres » ; ici on n'apprend plus les règles, on joue avec (voir gen-story.py).
# Usage : python3 scripts/goethec2-level.py   (réécrit content/goethec2/goethec2.json ; les niveaux A1 à C1 doivent déjà exister)
from de_common import *
begin('GOETHEC2')

REGION = 'Berlin des maîtres'

# ═════════════════════════ 1 : Les subjonctifs figés, souhait et irréel, l'illusion ═════════════════════════
W1 = WORLD('goethec2-w1', ('La nuit du Marchand de sable', 'The Sandman’s night'), REGION,
  ('Employer les subjonctifs figés de la langue soutenue, exprimer le souhait et l’irréel avec finesse, parler de perception et d’illusion.', 'Use the fixed subjunctives of formal German, express wishes and the unreal with finesse, talk about perception and illusion.'),
  (('Le Marchand de sable', 'The Sandman'), '☽', ('À la nuit tombée, le Marchand de sable vend des lunettes qui font voir ce qui n’est pas. Quoi qu’il en soit, garde les yeux ouverts : distingue ce qui est, ce qui serait et ce qui aurait pu être.', 'At nightfall, the Sandman sells spectacles that show what is not there. Be that as it may, keep your eyes open: tell apart what is, what would be and what might have been.')),
  [CH('goethec2-w1-c1', ('Quoi qu’il en soit', 'Be that as it may'), [
    L('de-konj-formeln', ('Les subjonctifs figés : wie dem auch sei', 'Fixed subjunctives: wie dem auch sei'), ('Reconnaître et placer les formules au Konjunktiv I de la langue soutenue.', 'Recognise and use the Konjunktiv I set phrases of formal German.'), 9, [
        ('Concession figée : wie dem auch sei (quoi qu’il en soit), sei es… sei es / oder (que ce soit… ou), komme, was wolle (advienne que pourra), koste es, was es wolle (coûte que coûte), es sei denn (à moins que).', 'Fixed concession: wie dem auch sei (be that as it may), sei es… sei es / oder (be it… or), komme, was wolle (come what may), koste es, was es wolle (whatever the cost), es sei denn (unless).'),
        ('Souhait et consigne : Es lebe die Freiheit! (vive…). Gott sei Dank. Man nehme drei Eier (prendre…, style des recettes). Es sei hier nur erwähnt, dass… (qu’il suffise de mentionner). Dem sei, wie ihm wolle.', 'Wish and instruction: Es lebe die Freiheit! (long live…). Gott sei Dank. Man nehme drei Eier (take…, recipe style). Es sei hier nur erwähnt, dass… (suffice it to mention). Dem sei, wie ihm wolle.'),
        ('Hypothèse savante : Gegeben sei ein Dreieck (soit un triangle). Angenommen, es sei so… Es sei dahingestellt, ob… (reste à savoir si, laissons de côté la question de savoir si).', 'Scholarly hypothesis: Gegeben sei ein Dreieck (let there be a triangle). Angenommen, es sei so… Es sei dahingestellt, ob… (it remains open whether, leaving aside whether).'),
      ], [
        DG('wie-dem-auch-sei', 'wie dem auch sei', ('quoi qu’il en soit', 'be that as it may')),
        DG('sei-es-sei-es', 'sei es …, sei es …', ('que ce soit… ou…', 'be it… or…')),
        DG('komme-was-wolle', 'komme, was wolle', ('advienne que pourra', 'come what may')),
        DG('koste-es', 'koste es, was es wolle', ('coûte que coûte', 'whatever the cost')),
        DG('es-lebe', 'Es lebe …!', ('Vive… !', 'Long live…!')),
        DG('man-nehme', 'Man nehme …', ('Prendre… (consigne impersonnelle)', 'Take… (impersonal instruction)')),
        DG('dahingestellt', 'Es sei dahingestellt, ob …', ('Reste à savoir si…', 'It remains open whether…')),
        DG('es-sei-erwaehnt', 'Es sei erwähnt, dass …', ('Mentionnons que…', 'Let it be mentioned that…')),
      ], [
        x('Ob der Sandmann wirklich existierte, sei dahingestellt; Nathanael glaubte jedenfalls an ihn.', 'Que le Marchand de sable ait réellement existé, laissons la question ouverte ; Nathanaël, en tout cas, croyait en lui.', 'Whether the Sandman really existed remains open; Nathanael, at any rate, believed in him.'),
        x('Wie dem auch sei: Er wollte die Wahrheit erfahren, koste es, was es wolle.', 'Quoi qu’il en soit, il voulait connaître la vérité, coûte que coûte.', 'Be that as it may, he wanted to learn the truth, whatever the cost.'),
      ], [
        FB(CHOOSE, 'Wie dem auch ＿, wir müssen heute eine Entscheidung treffen.', ['sei', 'ist', 'wäre'], 'sei', ('Formule figée au Konjunktiv I : wie dem auch sei.', 'Fixed Konjunktiv I phrase: wie dem auch sei.'), ('Quoi qu’il en soit, nous devons prendre une décision aujourd’hui.', 'Be that as it may, we have to make a decision today.')),
        FB(CHOOSE, 'Ich halte mein Versprechen, ＿, was wolle.', ['komme', 'kommt', 'käme'], 'komme', ('Komme, was wolle.', 'Komme, was wolle.'), ('Je tiendrai ma promesse, advienne que pourra.', 'I will keep my promise, come what may.')),
        FB(CHOOSE, 'Ob das klug war, sei ＿.', ['dahingestellt', 'dahingestanden', 'dargestellt'], 'dahingestellt', ('Es sei dahingestellt, ob…', 'Es sei dahingestellt, ob…'), ('Était-ce judicieux ? La question reste ouverte.', 'Whether that was wise remains open.')),
        TF('Sei es aus Angst, sei es aus Neugier: Er öffnete die Tür nicht.', ('On sait précisément pourquoi il n’a pas ouvert.', 'We know exactly why he did not open the door.'), FAUX, ('Sei es… sei es = que ce soit… ou : la raison reste ouverte.', 'Sei es… sei es = be it… or: the reason is left open.')),
      ]),
    L('de-wunsch-irreal', ('Le souhait et le regret : wäre doch, hätte nur', 'Wishing and regretting: wäre doch, hätte nur'), ('Exprimer un souhait irréalisable et nuancer l’irréel.', 'Express an unrealisable wish and nuance the unreal.'), 9, [
        ('Souhait irréel avec doch, nur, bloß : Wenn er doch käme! ou, sans wenn, verbe en tête : Käme er doch! Au passé : Hätte ich bloß geschwiegen! Wäre ich nur zu Hause geblieben!', 'Unreal wish with doch, nur, bloß: Wenn er doch käme! or, without wenn, verb first: Käme er doch! In the past: Hätte ich bloß geschwiegen! Wäre ich nur zu Hause geblieben!'),
        ('Irréel après zu… als dass (trop… pour que) : Die Geschichte ist zu seltsam, als dass man sie glauben könnte. Après beinahe / fast (il s’en est fallu de peu) : Beinahe wäre er gefallen.', 'Unreal after zu… als dass (too… for): Die Geschichte ist zu seltsam, als dass man sie glauben könnte. After beinahe / fast (it nearly happened): Beinahe wäre er gefallen.'),
        ('Atténuation polie et prudente : Ich würde meinen… ; Das dürfte stimmen ; Dem wäre noch hinzuzufügen, dass… ; Es wäre zu überlegen, ob… Le Konjunktiv II marque ici la réserve, non l’irréel.', 'Polite, cautious softening: Ich würde meinen… ; Das dürfte stimmen; Dem wäre noch hinzuzufügen, dass… ; Es wäre zu überlegen, ob… Here Konjunktiv II marks reserve, not unreality.'),
      ], [
        DG('wunschsatz', 'Käme er doch! / Hätte ich bloß …!', ('souhait irréel (verbe en tête)', 'unreal wish (verb first)')),
        DG('zu-als-dass', 'zu …, als dass … könnte', ('trop… pour que…', 'too… for… to')),
        DG('beinahe-waere', 'Beinahe wäre er gefallen.', ('Il a failli tomber (irréel avec beinahe)', 'He nearly fell (unreal with beinahe)')),
        DG('waere-hinzuzufuegen', 'Dem wäre hinzuzufügen, dass …', ('Il faudrait ajouter que… (réserve polie)', 'One might add that… (polite reserve)')),
        D('schweigen-bloss', 'Hätte ich bloß geschwiegen!', ('Si seulement je m’étais tu !', 'If only I had kept quiet!')),
        D('taeuschen', 'täuschen', ('tromper, abuser', 'to deceive')),
        D('sich-irren', 'sich irren', ('se tromper', 'to be mistaken')),
        D('verhaengnisvoll', 'verhängnisvoll', ('funeste, lourd de conséquences', 'fateful, disastrous')),
      ], [
        x('Hätte Nathanael das Fernglas doch nie gekauft!', 'Si seulement Nathanaël n’avait jamais acheté cette lunette !', 'If only Nathanael had never bought the spyglass!'),
        x('Olimpia war zu vollkommen, als dass sie ein Mensch hätte sein können.', 'Olimpia était trop parfaite pour pouvoir être un être humain.', 'Olimpia was too perfect to have been a human being.'),
      ], [
        FB(CHOOSE, '＿ ich doch früher auf dich gehört!', ['Hätte', 'Wäre', 'Würde'], 'Hätte', ('Hören avec haben : Hätte ich… gehört!', 'Hören takes haben: Hätte ich… gehört!'), ('Si seulement je t’avais écouté plus tôt !', 'If only I had listened to you sooner!')),
        FB(CHOOSE, 'Das Angebot ist zu gut, als dass es wahr sein ＿.', ['könnte', 'kann', 'konnte'], 'könnte', ('Zu… als dass + Konjunktiv II.', 'Zu… als dass + Konjunktiv II.'), ('L’offre est trop belle pour être vraie.', 'The offer is too good to be true.')),
        FB(CHOOSE, 'Beinahe ＿ ich den Termin vergessen.', ['hätte', 'habe', 'wäre'], 'hätte', ('Beinahe + Konjunktiv II passé : hätte vergessen.', 'Beinahe + past Konjunktiv II: hätte vergessen.'), ('J’ai failli oublier le rendez-vous.', 'I nearly forgot the appointment.')),
        order(('Remets dans l’ordre : « Si seulement il était resté chez lui ! »', 'Put in order: “If only he had stayed at home!”'), ['Wäre', 'er', 'doch', 'zu', 'Hause', 'geblieben!'], ('Sans wenn, le verbe conjugué ouvre la phrase.', 'Without wenn, the conjugated verb opens the sentence.')),
      ]),
  ]),
  CH('goethec2-w1-c2', ('Ce que voient les yeux', 'What the eyes see'), [
    L('de-wahrnehmung', ('La perception et l’illusion', 'Perception and illusion'), ('Décrire ce que l’on croit voir, entendre ou deviner.', 'Describe what one thinks one sees, hears or guesses.'), 8, [
        ('Percevoir : wahrnehmen (percevoir), erblicken (apercevoir), vernehmen (entendre, soutenu), spüren (sentir), erahnen (pressentir), gewahr werden + génitif (s’aviser de), starren auf (fixer du regard).', 'Perceiving: wahrnehmen (to perceive), erblicken (to catch sight of), vernehmen (to hear, formal), spüren (to feel), erahnen (to sense), gewahr werden + genitive (to become aware of), starren auf (to stare at).'),
        ('L’illusion : die Täuschung (l’illusion, la tromperie), der Schein (l’apparence), der Wahn (le délire), das Trugbild (le mirage), die Einbildung (l’imagination, la chimère), vorgaukeln (faire miroiter), sich als… erweisen (se révéler).', 'Illusion: die Täuschung (illusion, deception), der Schein (appearance), der Wahn (delusion), das Trugbild (the mirage), die Einbildung (imagination, fancy), vorgaukeln (to conjure up falsely), sich als… erweisen (to turn out to be).'),
        ('Formules : Der Schein trügt (les apparences sont trompeuses). Mir war, als ob… (j’avais l’impression que). Es kam mir vor, als… Seinen Augen nicht trauen (ne pas en croire ses yeux).', 'Phrases: Der Schein trügt (appearances are deceptive). Mir war, als ob… (I felt as if). Es kam mir vor, als… Seinen Augen nicht trauen (not to believe one’s eyes).'),
      ], [
        D('wahrnehmen', 'wahrnehmen', ('percevoir', 'to perceive')),
        D('erblicken', 'erblicken', ('apercevoir', 'to catch sight of')),
        D('vernehmen', 'vernehmen', ('entendre, percevoir (soutenu)', 'to hear, to discern (formal)')),
        D('taeuschung', 'die Täuschung', ('l’illusion, la tromperie', 'illusion, deception')),
        D('schein', 'der Schein', ('l’apparence', 'appearance, semblance')),
        D('wahn', 'der Wahn', ('le délire, la folie', 'delusion, madness')),
        D('trugbild', 'das Trugbild', ('le mirage, la chimère', 'the mirage, the phantom')),
        D('sich-erweisen', 'sich erweisen als', ('se révéler, s’avérer', 'to turn out to be')),
        D('augen-trauen', 'seinen Augen nicht trauen', ('ne pas en croire ses yeux', 'not to believe one’s eyes')),
      ], [
        x('Die schöne Olimpia erwies sich als Automat aus Holz und Rädern.', 'La belle Olimpia se révéla être un automate de bois et de rouages.', 'The beautiful Olimpia turned out to be an automaton of wood and wheels.'),
        x('Nathanael traute seinen Augen nicht: Der Schein hatte ihn getäuscht.', 'Nathanaël n’en crut pas ses yeux : les apparences l’avaient trompé.', 'Nathanael could not believe his eyes: appearances had deceived him.'),
      ], [
        FB(COMPLETE, 'Der ＿ trügt: Das alte Haus ist innen ganz modern.', ['Schein', 'Wahn', 'Blick'], 'Schein', ('Der Schein trügt.', 'Der Schein trügt.'), ('Les apparences sont trompeuses : la vieille maison est très moderne à l’intérieur.', 'Appearances are deceptive: the old house is very modern inside.')),
        FB(CHOOSE, 'Die Nachricht erwies sich ＿ falsch.', ['als', 'für', 'wie'], 'als', ('Sich erweisen als.', 'Sich erweisen als.'), ('La nouvelle s’est révélée fausse.', 'The news turned out to be false.')),
        TF('In der Ferne vernahm sie leise Schritte.', ('Elle a vu quelqu’un au loin.', 'She saw someone in the distance.'), FAUX, ('Vernehmen = entendre.', 'Vernehmen = to hear.')),
        DC(ANSWER, [('Freundin', 'Hast du das Licht im leeren Haus auch gesehen?')], ('Une amie te demande si tu as vu la lumière (tu penses t’être trompé).', 'A friend asks whether you saw the light (you think you were mistaken).'), ['Mir war so, aber vielleicht habe ich mich getäuscht.', 'Mir war so, aber vielleicht habe ich mir getäuscht.', 'Ich war so, aber vielleicht habe ich mich erwiesen.'], 'Mir war so, aber vielleicht habe ich mich getäuscht.', ('Mir war so ; sich täuschen (accusatif).', 'Mir war so; sich täuschen (accusative).')),
      ]),
  ])])

# ═════════════════════════ 2 : L'ordre des mots expressif, la mise en relief, le souvenir ═════════════════════════
W2 = WORLD('goethec2-w2', ('La bataille du Roi des souris', 'The Mouse King’s battle'), REGION,
  ('Jouer avec l’ordre des mots pour mettre en relief, rejeter un élément après le verbe final, parler d’enfance et de souvenir.', 'Play with word order for emphasis, move an element after the final verb, talk about childhood and memory.'),
  (('Le Roi des souris', 'The Mouse King'), '✹', ('La nuit de Noël, sous le sapin, le Roi des souris aux sept couronnes mène son armée contre les jouets. Ce n’est pas la force qui le vaincra, mais l’ordre de tes mots : place en tête ce qui doit frapper.', 'On Christmas night, under the tree, the seven-crowned Mouse King leads his army against the toys. It is not strength that will defeat him but the order of your words: put first what must strike.')),
  [CH('goethec2-w2-c1', ('En tête, ce qui compte', 'What matters comes first'), [
    L('de-vorfeld', ('La première place : mettre en relief', 'First position: emphasis'), ('Placer en tête de phrase l’élément que l’on veut souligner.', 'Put the element you want to stress at the start of the sentence.'), 9, [
        ('Presque tout peut ouvrir la phrase, le verbe conjugué restant deuxième : Den Nussknacker hatte Marie sofort ins Herz geschlossen (objet). Gesehen habe ich ihn nicht, aber gehört (participe). Schön ist das nicht (attribut).', 'Almost anything can open the sentence, with the conjugated verb staying second: Den Nussknacker hatte Marie sofort ins Herz geschlossen (object). Gesehen habe ich ihn nicht, aber gehört (participle). Schön ist das nicht (complement).'),
        ('Mise en relief par extraction : Es war Marie, die ihn rettete (c’est Marie qui…). Was mich wundert, ist seine Ruhe. Nicht der Lärm stört mich, sondern die Unhöflichkeit.', 'Emphasis by clefting: Es war Marie, die ihn rettete (it was Marie who…). Was mich wundert, ist seine Ruhe. Nicht der Lärm stört mich, sondern die Unhöflichkeit.'),
        ('Une négation ou une restriction en tête frappe plus fort : Nie hätte ich das gedacht. Kaum war er fort, da begann der Streit. Nur selten gelingt das. Umso mehr überraschte mich seine Antwort.', 'A negation or restriction in first position hits harder: Nie hätte ich das gedacht. Kaum war er fort, da begann der Streit. Nur selten gelingt das. Umso mehr überraschte mich seine Antwort.'),
      ], [
        DG('vorfeld-objekt', 'Den Brief habe ich nie bekommen.', ('objet en tête (mise en relief)', 'object first (emphasis)')),
        DG('vorfeld-partizip', 'Gesehen habe ich ihn nicht.', ('participe en tête (contraste)', 'participle first (contrast)')),
        DG('spaltsatz', 'Es war …, der / die …', ('c’est… qui (phrase clivée)', 'it was… who (cleft sentence)')),
        DG('was-ist', 'Was mich wundert, ist …', ('ce qui m’étonne, c’est…', 'what surprises me is…')),
        DG('nie-vorfeld', 'Nie hätte ich das gedacht.', ('négation en tête (emphase)', 'negation first (emphasis)')),
        DG('kaum-da', 'Kaum …, da …', ('à peine…, que…', 'hardly… when…')),
        D('ins-herz-schliessen', 'ins Herz schließen', ('prendre en affection', 'to take to one’s heart')),
        D('umso-mehr', 'umso mehr', ('d’autant plus', 'all the more')),
      ], [
        x('Kaum hatte die Uhr zwölf geschlagen, da krochen die Mäuse aus allen Ecken.', 'À peine l’horloge avait-elle sonné minuit que les souris sortirent de tous les coins.', 'Hardly had the clock struck twelve when the mice crept out of every corner.'),
        x('Nicht das Schwert besiegte den Mausekönig, sondern Maries Pantoffel.', 'Ce n’est pas l’épée qui vainquit le Roi des souris, mais la pantoufle de Marie.', 'It was not the sword that defeated the Mouse King but Marie’s slipper.'),
      ], [
        order(('Remets dans l’ordre en mettant l’objet en relief : « Ce livre, je ne l’ai jamais lu. »', 'Put in order, stressing the object: “That book I have never read.”'), ['Dieses', 'Buch', 'habe', 'ich', 'nie', 'gelesen.'], ('L’objet en tête, le verbe conjugué reste deuxième.', 'The object comes first; the conjugated verb stays second.')),
        FB(CHOOSE, 'Kaum war er angekommen, ＿ klingelte das Telefon.', ['da', 'dass', 'als'], 'da', ('Kaum…, da…', 'Kaum…, da…'), ('À peine était-il arrivé que le téléphone sonna.', 'Hardly had he arrived when the telephone rang.')),
        FB(CHOOSE, 'Es war meine Schwester, ＿ mir geholfen hat.', ['die', 'der', 'was'], 'die', ('Phrase clivée, antécédent féminin : die.', 'Cleft sentence, feminine antecedent: die.'), ('C’est ma sœur qui m’a aidé.', 'It was my sister who helped me.')),
        FB(CHOOSE, 'Nie ＿ so etwas erlebt.', ['habe ich', 'ich habe', 'ich hätte'], 'habe ich', ('Négation en tête : le verbe suit immédiatement.', 'Negation first: the verb follows immediately.'), ('Je n’ai jamais rien vécu de pareil.', 'Never have I experienced such a thing.')),
      ]),
    L('de-nachfeld', ('Après le verbe final : rejet et incise', 'After the final verb: postposition and parenthesis'), ('Alléger une phrase longue en rejetant un élément après le verbe.', 'Lighten a long sentence by moving an element after the verb.'), 8, [
        ('Rejet (Ausklammerung) : un complément lourd peut suivre le verbe final. Sie hat länger gewartet als ich (comparaison). Er ist gestern angekommen mit seiner ganzen Familie. Ich habe mich gefreut über deinen Brief.', 'Postposition (Ausklammerung): a heavy complement can follow the final verb. Sie hat länger gewartet als ich (comparison). Er ist gestern angekommen mit seiner ganzen Familie. Ich habe mich gefreut über deinen Brief.'),
        ('Les subordonnées et les infinitives se rejettent presque toujours : Er hat versucht, das Schloss zu öffnen (plutôt que : Er hat das Schloss zu öffnen versucht). Ich habe den Mann getroffen, von dem du erzählt hast.', 'Subordinate and infinitive clauses are almost always postposed: Er hat versucht, das Schloss zu öffnen (rather than: Er hat das Schloss zu öffnen versucht). Ich habe den Mann getroffen, von dem du erzählt hast.'),
        ('Incise et apposition, entre virgules ou tirets : Der Pate, ein seltsamer alter Herr, baute Uhren. Marie — so viel sei verraten — behielt recht. L’apposition prend le cas du nom qu’elle précise.', 'Parenthesis and apposition, between commas or dashes: Der Pate, ein seltsamer alter Herr, baute Uhren. Marie — so viel sei verraten — behielt recht. The apposition takes the case of the noun it specifies.'),
      ], [
        DG('ausklammerung', 'Sie hat länger gewartet als ich.', ('rejet après le verbe final (comparaison)', 'postposition after the final verb (comparison)')),
        DG('ausklammerung-praep', 'Ich habe mich gefreut über deinen Brief.', ('rejet d’un groupe prépositionnel', 'postposition of a prepositional phrase')),
        DG('apposition', 'Der Pate, ein alter Herr, …', ('apposition (même cas que le nom)', 'apposition (same case as the noun)')),
        DG('parenthese', '— so viel sei verraten —', ('incise entre tirets', 'parenthesis between dashes')),
        D('pate', 'der Pate', ('le parrain', 'the godfather')),
        D('recht-behalten', 'recht behalten', ('avoir raison au bout du compte', 'to be proved right')),
        D('verraten-sagen', 'so viel sei verraten', ('disons seulement ceci', 'this much may be revealed')),
        D('schwerfaellig', 'schwerfällig', ('lourd, pesant', 'ponderous, clumsy')),
      ], [
        x('Der Pate Droßelmeier, ein kleiner Mann mit einer Glasperücke, brachte jedes Jahr ein Kunstwerk mit.', 'Le parrain Drosselmeier, un petit homme à la perruque de verre, apportait chaque année un chef-d’œuvre.', 'Godfather Drosselmeier, a small man with a glass wig, brought a work of art every year.'),
        x('Niemand hat Marie geglaubt außer ihrem Paten.', 'Personne n’a cru Marie, à part son parrain.', 'Nobody believed Marie except her godfather.'),
      ], [
        FB(CHOOSE, 'Ich habe mit Herrn Weiß, ＿, gesprochen.', ['dem neuen Direktor', 'der neue Direktor', 'den neuen Direktor'], 'dem neuen Direktor', ('L’apposition suit le cas de Herrn Weiß (datif après mit).', 'The apposition follows the case of Herrn Weiß (dative after mit).'), ('J’ai parlé avec M. Weiß, le nouveau directeur.', 'I spoke to Mr Weiß, the new director.')),
        order(('Remets dans l’ordre : « Il a travaillé plus longtemps que tous les autres. »', 'Put in order: “He worked longer than all the others.”'), ['Er', 'hat', 'länger', 'gearbeitet', 'als', 'alle', 'anderen.'], ('La comparaison est rejetée après le participe.', 'The comparison is placed after the participle.')),
        FB(CHOOSE, 'Sie hat versucht, ＿.', ['ihn zu überzeugen', 'ihn überzeugen zu', 'zu ihn überzeugen'], 'ihn zu überzeugen', ('Infinitive rejetée : zu juste avant l’infinitif.', 'Postposed infinitive: zu right before the infinitive.'), ('Elle a essayé de le convaincre.', 'She tried to convince him.')),
        TF('Das Buch — übrigens sein bestes — erschien erst nach seinem Tod.', ('L’incise donne une information secondaire.', 'The parenthesis gives secondary information.'), VRAI, ('Entre tirets : une remarque ajoutée en passant.', 'Between dashes: a remark added in passing.')),
      ]),
  ]),
  CH('goethec2-w2-c2', ('La nuit de Noël', 'Christmas night'), [
    L('de-erinnerung', ('L’enfance et le souvenir', 'Childhood and memory'), ('Évoquer un souvenir, la nostalgie et l’oubli.', 'Evoke a memory, nostalgia and forgetting.'), 8, [
        ('Se souvenir : sich erinnern an, sich entsinnen + génitif (soutenu), einfallen (venir à l’esprit), im Gedächtnis bleiben (rester en mémoire), sich etwas einprägen (graver dans sa mémoire), verdrängen (refouler).', 'Remembering: sich erinnern an, sich entsinnen + genitive (formal), einfallen (to occur to), im Gedächtnis bleiben (to stay in one’s memory), sich etwas einprägen (to commit to memory), verdrängen (to repress).'),
        ('L’enfance : die Kindheit, aufwachsen (grandir), die Geborgenheit (le sentiment de sécurité), unbeschwert (insouciant), die Bescherung (la distribution des cadeaux), staunen (s’émerveiller), die Sehnsucht.', 'Childhood: die Kindheit, aufwachsen (to grow up), die Geborgenheit (the feeling of security), unbeschwert (carefree), die Bescherung (the giving of presents), staunen (to marvel), die Sehnsucht.'),
        ('Formules : Wenn ich daran zurückdenke… Soweit ich mich entsinne… Es ist mir entfallen (cela m’a échappé). Das weckt Erinnerungen. Damals schien alles größer.', 'Phrases: Wenn ich daran zurückdenke… Soweit ich mich entsinne… Es ist mir entfallen (it has slipped my mind). Das weckt Erinnerungen. Damals schien alles größer.'),
      ], [
        D('sich-entsinnen', 'sich entsinnen', ('se souvenir (soutenu)', 'to recollect (formal)')),
        D('einfallen', 'einfallen', ('venir à l’esprit', 'to occur to, to come to mind')),
        D('entfallen', 'entfallen', ('échapper (de la mémoire)', 'to slip one’s mind')),
        D('verdraengen', 'verdrängen', ('refouler ; évincer', 'to repress; to displace')),
        D('aufwachsen', 'aufwachsen', ('grandir (quelque part)', 'to grow up')),
        D('geborgenheit', 'die Geborgenheit', ('le sentiment de sécurité, le cocon', 'the feeling of security')),
        D('unbeschwert', 'unbeschwert', ('insouciant', 'carefree')),
        D('staunen', 'staunen', ('s’émerveiller, s’étonner', 'to marvel, to be amazed')),
        D('zurueckdenken', 'zurückdenken an', ('repenser à', 'to think back to')),
      ], [
        x('Wenn ich an die Weihnachtsabende meiner Kindheit zurückdenke, sehe ich zuerst die Kerzen.', 'Quand je repense aux soirs de Noël de mon enfance, je vois d’abord les bougies.', 'When I think back to the Christmas Eves of my childhood, I first see the candles.'),
        x('Der Name des Paten ist mir entfallen, sein Gesicht aber nicht.', 'Le nom du parrain m’a échappé, mais pas son visage.', 'The godfather’s name has slipped my mind, but not his face.'),
      ], [
        FB(CHOOSE, 'Wie hieß der Film? Der Titel fällt ＿ nicht ein.', ['mir', 'mich', 'ich'], 'mir', ('Einfallen + datif.', 'Einfallen + dative.'), ('Comment s’appelait le film ? Le titre ne me revient pas.', 'What was the film called? The title will not come to me.')),
        FB(COMPLETE, 'Sie ist in einem kleinen Dorf an der Ostsee ＿.', ['aufgewachsen', 'eingefallen', 'entfallen'], 'aufgewachsen', ('Grandir : aufwachsen.', 'To grow up: aufwachsen.'), ('Elle a grandi dans un petit village au bord de la Baltique.', 'She grew up in a small village on the Baltic.')),
        TF('Er hat die Niederlage lange verdrängt.', ('Il a beaucoup parlé de sa défaite.', 'He talked a great deal about his defeat.'), FAUX, ('Verdrängen = refouler, ne pas vouloir y penser.', 'Verdrängen = to repress, to refuse to think about.')),
        DC(ANSWER, [('Bekannter', 'Wissen Sie noch, wie das Café an der Ecke früher hieß?')], ('Une connaissance te demande l’ancien nom d’un café (tu ne t’en souviens plus).', 'An acquaintance asks the old name of a café (you no longer remember).'), ['Leider nicht, der Name ist mir entfallen.', 'Leider nicht, der Name ist mich eingefallen.', 'Leider nicht, ich habe den Namen aufgewachsen.'], 'Leider nicht, der Name ist mir entfallen.', ('Etwas ist mir entfallen.', 'Etwas ist mir entfallen.')),
      ]),
  ])])

# ═════════════════════════ 3 : Faux amis, nuances de synonymes, l'argent ═════════════════════════
W3 = WORLD('goethec2-w3', ('Le marché de l’Homme gris', 'The Grey Man’s bargain'), REGION,
  ('Déjouer les faux amis entre le français et l’allemand, choisir le mot juste parmi des synonymes, parler d’argent et de valeur.', 'Avoid false friends between French and German, choose the right word among synonyms, talk about money and worth.'),
  (('L’Homme gris', 'The Grey Man'), '✵', ('Dans un jardin, un inconnu en habit gris propose à Peter Schlemihl une bourse inépuisable contre son ombre. L’Homme gris joue sur les mots qui se ressemblent : ne signe rien avant d’avoir pesé chacun d’eux.', 'In a garden, a stranger in a grey coat offers Peter Schlemihl a bottomless purse in exchange for his shadow. The Grey Man plays on words that look alike: sign nothing before weighing each one.')),
  [CH('goethec2-w3-c1', ('Les mots qui trompent', 'Words that deceive'), [
    L('de-falsche-freunde', ('Les faux amis français-allemand', 'French-German false friends'), ('Ne plus confondre les mots allemands qui ressemblent au français.', 'Stop confusing German words that look like French ones.'), 9, [
        ('Objets et lieux : das Regal = l’étagère (le régal = der Genuss) ; die Garderobe = le vestiaire ; der Tresor = le coffre-fort (le trésor = der Schatz) ; das Parterre = le rez-de-chaussée ; die Kaution = la caution locative ; das Etikett = l’étiquette collée (la bienséance = die Etikette).', 'Objects and places: das Regal = the shelf (le régal = der Genuss); die Garderobe = the cloakroom; der Tresor = the safe (le trésor = der Schatz); das Parterre = the ground floor; die Kaution = the rental deposit; das Etikett = the label (etiquette = die Etikette).'),
        ('Adjectifs : ordinär = vulgaire (ordinaire = gewöhnlich) ; eventuell = peut-être (éventuel) mais jamais « finalement » ; genial = de génie ; seriös = sérieux, fiable (mais pas « grave » = ernst) ; apart = original, qui a du cachet ; brav = sage, gentil (brave = tapfer).', 'Adjectives: ordinär = vulgar (ordinary = gewöhnlich); eventuell = possibly, never “finally”; genial = brilliant; seriös = reputable (but “serious, grave” = ernst); apart = distinctive, striking; brav = well-behaved (brave = tapfer).'),
        ('Verbes et noms : sich blamieren = se ridiculiser (blâmer = tadeln) ; sich revanchieren = rendre la pareille, en bien aussi ; die Demonstration = la manifestation ; der Konkurs = la faillite (le concours = der Wettbewerb) ; die Phantasie = l’imagination ; das Baiser = la meringue.', 'Verbs and nouns: sich blamieren = to make a fool of oneself (to blame = tadeln); sich revanchieren = to return the favour, also in a good sense; die Demonstration = the demonstration, the march; der Konkurs = bankruptcy (the competition = der Wettbewerb); die Phantasie = imagination; das Baiser = the meringue.'),
      ], [
        D('regal', 'das Regal', ('l’étagère', 'the shelf')),
        D('tresor', 'der Tresor', ('le coffre-fort', 'the safe, the vault')),
        D('ordinaer', 'ordinär', ('vulgaire', 'vulgar, coarse')),
        D('serioes', 'seriös', ('sérieux, fiable, digne de confiance', 'reputable, trustworthy')),
        D('sich-blamieren', 'sich blamieren', ('se ridiculiser', 'to make a fool of oneself')),
        D('sich-revanchieren', 'sich revanchieren', ('rendre la pareille', 'to return the favour')),
        D('konkurs', 'der Konkurs', ('la faillite', 'bankruptcy')),
        D('phantasie', 'die Phantasie', ('l’imagination', 'imagination')),
        D('brav', 'brav', ('sage, obéissant', 'well-behaved, good')),
      ], [
        x('Das Angebot des grauen Herrn klang seriös, war es aber keineswegs.', 'L’offre du monsieur en gris semblait sérieuse, mais elle ne l’était nullement.', 'The grey gentleman’s offer sounded reputable but was nothing of the kind.'),
        x('Schlemihl legte das Gold in den Tresor und blamierte sich doch bei jedem Schritt in der Sonne.', 'Schlemihl mit l’or au coffre-fort et se ridiculisa pourtant à chaque pas au soleil.', 'Schlemihl put the gold in the safe and yet made a fool of himself with every step in the sun.'),
      ], [
        FB(COMPLETE, 'Die Bücher stehen alle im ＿ neben dem Fenster.', ['Regal', 'Tresor', 'Etikett'], 'Regal', ('Das Regal = l’étagère.', 'Das Regal = the shelf.'), ('Les livres sont tous sur l’étagère à côté de la fenêtre.', 'The books are all on the shelf by the window.')),
        FB(COMPLETE, 'Nach drei schlechten Jahren musste die Firma ＿ anmelden.', ['Konkurs', 'Wettbewerb', 'Kaution'], 'Konkurs', ('Der Konkurs = la faillite.', 'Der Konkurs = bankruptcy.'), ('Après trois mauvaises années, l’entreprise a dû déposer le bilan.', 'After three bad years, the company had to file for bankruptcy.')),
        TF('Danke für die Einladung! Ich werde mich bald revanchieren.', ('La personne veut se venger.', 'The speaker wants revenge.'), FAUX, ('Sich revanchieren = rendre la pareille, ici inviter à son tour.', 'Sich revanchieren = to return the favour, here by inviting in turn.')),
        FB(CHOOSE, 'Die Kinder waren den ganzen Abend sehr ＿ und haben still gespielt.', ['brav', 'tapfer', 'ordinär'], 'brav', ('Brav = sage ; tapfer = courageux.', 'Brav = well-behaved; tapfer = brave.'), ('Les enfants ont été très sages toute la soirée et ont joué en silence.', 'The children were very good all evening and played quietly.')),
      ]),
    L('de-synonyme', ('Le mot juste : nuances de synonymes', 'The right word: shades of synonyms'), ('Choisir entre des verbes proches selon le contexte et le registre.', 'Choose between near-synonymous verbs according to context and register.'), 9, [
        ('Dire : äußern (exprimer), behaupten (prétendre), erwähnen (mentionner), andeuten (laisser entendre), murmeln (marmonner), stammeln (balbutier), einwerfen (lancer en passant), entgegnen (rétorquer).', 'Saying: äußern (to voice), behaupten (to claim), erwähnen (to mention), andeuten (to hint), murmeln (to mutter), stammeln (to stammer), einwerfen (to interject), entgegnen (to retort).'),
        ('Voir et marcher : blicken (porter le regard), mustern (toiser, examiner), spähen (guetter), anstarren (dévisager) ; schlendern (flâner), eilen (se hâter), schleichen (se glisser), stapfen (marcher lourdement), taumeln (tituber).', 'Seeing and walking: blicken (to glance), mustern (to eye, to scrutinise), spähen (to peer), anstarren (to stare at); schlendern (to stroll), eilen (to hurry), schleichen (to creep), stapfen (to trudge), taumeln (to stagger).'),
        ('Changer : ändern (modifier), verändern (transformer), wechseln (remplacer par un autre), tauschen (échanger), umstellen (réorganiser), wandeln (métamorphoser, soutenu). Das Wetter ändert sich ; den Reifen wechseln ; die Plätze tauschen.', 'Changing: ändern (to alter), verändern (to transform), wechseln (to replace with another), tauschen (to swap), umstellen (to rearrange), wandeln (to transform, formal). Das Wetter ändert sich; den Reifen wechseln; die Plätze tauschen.'),
      ], [
        D('aeussern', 'äußern', ('exprimer, formuler', 'to voice, to express')),
        D('entgegnen', 'entgegnen', ('rétorquer, répliquer', 'to retort, to reply')),
        D('stammeln', 'stammeln', ('balbutier', 'to stammer')),
        D('mustern', 'mustern', ('toiser, examiner du regard', 'to eye, to scrutinise')),
        D('schlendern', 'schlendern', ('flâner', 'to stroll')),
        D('schleichen', 'schleichen', ('se glisser, marcher à pas de loup', 'to creep, to sneak')),
        D('taumeln', 'taumeln', ('tituber, chanceler', 'to stagger')),
        D('eilen', 'eilen', ('se hâter', 'to hurry, to hasten')),
        D('wechseln', 'wechseln', ('changer (remplacer)', 'to change (to replace)')),
      ], [
        x('Der graue Herr musterte Schlemihls Schatten wie ein Kenner ein Gemälde.', 'Le monsieur en gris toisa l’ombre de Schlemihl comme un connaisseur examine un tableau.', 'The grey gentleman eyed Schlemihl’s shadow as a connoisseur eyes a painting.'),
        x('„Ich würde ihn gern tauschen“, warf er ein, „gegen diesen Beutel.“', '« Je l’échangerais volontiers, lança-t-il, contre cette bourse. »', '“I would gladly swap it,” he interjected, “for this purse.”'),
      ], [
        FB(CHOOSE, 'Wir haben Zeit. Lass uns ein wenig durch die Altstadt ＿.', ['schlendern', 'eilen', 'schleichen'], 'schlendern', ('Sans hâte : schlendern.', 'Unhurried: schlendern.'), ('Nous avons le temps. Flânons un peu dans la vieille ville.', 'We have time. Let us stroll through the old town for a while.')),
        FB(CHOOSE, 'Um die Kinder nicht zu wecken, ＿ er auf Zehenspitzen ins Zimmer.', ['schlich', 'stapfte', 'eilte'], 'schlich', ('Sans bruit : schleichen.', 'Noiselessly: schleichen.'), ('Pour ne pas réveiller les enfants, il se glissa dans la chambre sur la pointe des pieds.', 'So as not to wake the children, he crept into the room on tiptoe.')),
        FB(CHOOSE, 'Können wir die Plätze ＿? Ich sitze lieber am Fenster.', ['tauschen', 'ändern', 'verändern'], 'tauschen', ('Échanger l’un contre l’autre : tauschen.', 'To swap one for the other: tauschen.'), ('Pouvons-nous échanger nos places ? Je préfère être côté fenêtre.', 'Can we swap seats? I prefer to sit by the window.')),
        FB(CHOOSE, '„Das stimmt nicht“, ＿ sie scharf.', ['entgegnete', 'stammelte', 'erwähnte'], 'entgegnete', ('Répliquer : entgegnen.', 'To retort: entgegnen.'), ('« Ce n’est pas vrai », rétorqua-t-elle sèchement.', '“That is not true,” she retorted sharply.')),
      ]),
  ]),
  CH('goethec2-w3-c2', ('Une ombre contre de l’or', 'A shadow for gold'), [
    L('de-geld-wert', ('L’argent et la valeur', 'Money and worth'), ('Parler de richesse, de prix et de ce qui ne s’achète pas.', 'Talk about wealth, price and what cannot be bought.'), 8, [
        ('La richesse : das Vermögen (la fortune), wohlhabend (aisé), der Reichtum, der Besitz (la possession), verschwenden (gaspiller), verprassen (dilapider), geizen mit (lésiner sur), die Gier (l’avidité), bescheiden (modeste).', 'Wealth: das Vermögen (the fortune), wohlhabend (well-off), der Reichtum, der Besitz (property), verschwenden (to waste), verprassen (to squander), geizen mit (to be stingy with), die Gier (greed), bescheiden (modest).'),
        ('Le marché : der Handel (le marché conclu, le commerce), einen Handel abschließen, feilschen (marchander), der Preis, etwas einbüßen (perdre, y laisser), auf etwas hereinfallen (se laisser prendre à), jemanden übers Ohr hauen (rouler quelqu’un).', 'The deal: der Handel (the deal, trade), einen Handel abschließen, feilschen (to haggle), der Preis, etwas einbüßen (to forfeit), auf etwas hereinfallen (to fall for), jemanden übers Ohr hauen (to rip someone off).'),
        ('La valeur : wertvoll (précieux), unbezahlbar (inestimable), der Wert (la valeur), sich lohnen (valoir la peine), etwas zu schätzen wissen (savoir apprécier), der Ruf ist mehr wert als Gold.', 'Worth: wertvoll (valuable), unbezahlbar (priceless), der Wert (value), sich lohnen (to be worthwhile), etwas zu schätzen wissen (to know how to appreciate), der Ruf ist mehr wert als Gold.'),
      ], [
        D('vermoegen', 'das Vermögen', ('la fortune', 'the fortune, wealth')),
        D('wohlhabend', 'wohlhabend', ('aisé, fortuné', 'well-off, affluent')),
        D('verprassen', 'verprassen', ('dilapider, flamber', 'to squander, to blow (money)')),
        D('gier', 'die Gier', ('l’avidité, la cupidité', 'greed')),
        D('feilschen', 'feilschen', ('marchander', 'to haggle')),
        D('einbuessen', 'einbüßen', ('perdre, y laisser', 'to forfeit, to lose')),
        D('hereinfallen', 'hereinfallen auf', ('se laisser prendre à, tomber dans le panneau', 'to fall for')),
        D('uebers-ohr-hauen', 'jemanden übers Ohr hauen', ('rouler quelqu’un, arnaquer', 'to rip someone off')),
        D('schaetzen-wissen', 'zu schätzen wissen', ('savoir apprécier', 'to know how to appreciate')),
      ], [
        x('Schlemihl fiel auf den Handel herein und büßte dabei mehr ein, als er gewann.', 'Schlemihl se laissa prendre au marché et y perdit plus qu’il ne gagna.', 'Schlemihl fell for the deal and forfeited more than he gained.'),
        x('Erst als er keinen Schatten mehr hatte, wusste er zu schätzen, was unbezahlbar ist.', 'Ce n’est qu’une fois privé d’ombre qu’il sut apprécier ce qui n’a pas de prix.', 'Only when he had no shadow left did he appreciate what is priceless.'),
      ], [
        FB(CHOOSE, 'Sei vorsichtig: Auf solche Angebote fällt man leicht ＿.', ['herein', 'ein', 'über'], 'herein', ('Auf etwas hereinfallen.', 'Auf etwas hereinfallen.'), ('Sois prudent : on se laisse facilement prendre à ce genre d’offres.', 'Be careful: it is easy to fall for offers like that.')),
        FB(COMPLETE, 'Er hat sein ganzes ＿ in zwei Jahren verschwendet.', ['Vermögen', 'Gier', 'Handel'], 'Vermögen', ('La fortune : das Vermögen.', 'The fortune: das Vermögen.'), ('Il a dilapidé toute sa fortune en deux ans.', 'He squandered his whole fortune in two years.')),
        TF('Der Händler hat mich übers Ohr gehauen: Die Uhr war nur die Hälfte wert.', ('Le marchand a été honnête.', 'The dealer was honest.'), FAUX, ('Übers Ohr hauen = rouler, arnaquer.', 'Übers Ohr hauen = to rip off.')),
        DC(ANSWER, [('Der graue Herr', 'Nun, mein Herr? Ein Beutel voll Gold gegen einen bloßen Schatten!')], ('L’Homme gris te presse d’accepter (refuse : certaines choses n’ont pas de prix).', 'The Grey Man urges you to accept (refuse: some things are priceless).'), ['Ich verzichte: Manches ist unbezahlbar.', 'Ich verzichte: Manches ist wohlhabend.', 'Ich verschwende: Manches ist eingebüßt.'], 'Ich verzichte: Manches ist unbezahlbar.', ('Unbezahlbar = qui n’a pas de prix.', 'Unbezahlbar = priceless.')),
      ]),
  ])])

# ═════════════════════════ 4 : Proverbes, langue imagée, le caractère ═════════════════════════
W4 = WORLD('goethec2-w4', ('La sapinière de Michel le Hollandais', 'Dutch Michael’s fir wood'), REGION,
  ('Comprendre et employer proverbes et métaphores, décrire un caractère avec précision.', 'Understand and use proverbs and metaphors, describe a character precisely.'),
  (('Michel le Hollandais', 'Dutch Michael'), '❃', ('Au fond de la Forêt-Noire, Michel le Hollandais échange les cœurs de chair contre des cœurs de pierre. Avec lui, tout se dit en images : prends-les au pied de la lettre, et tu y laisseras le tien.', 'Deep in the Black Forest, Dutch Michael trades hearts of flesh for hearts of stone. With him everything is said in images: take them literally and you will leave your own behind.')),
  [CH('goethec2-w4-c1', ('Un cœur de pierre', 'A heart of stone'), [
    L('de-sprichwoerter', ('Les proverbes', 'Proverbs'), ('Reconnaître un proverbe et en saisir la leçon.', 'Recognise a proverb and grasp its lesson.'), 8, [
        ('Sagesse courante : Aller Anfang ist schwer (tout début est difficile). Übung macht den Meister (c’est en forgeant qu’on devient forgeron). Ende gut, alles gut. Wer A sagt, muss auch B sagen (quand le vin est tiré, il faut le boire).', 'Everyday wisdom: Aller Anfang ist schwer (every beginning is hard). Übung macht den Meister (practice makes perfect). Ende gut, alles gut. Wer A sagt, muss auch B sagen (in for a penny, in for a pound).'),
        ('Argent et prudence : Geld allein macht nicht glücklich. Es ist nicht alles Gold, was glänzt. Lieber den Spatz in der Hand als die Taube auf dem Dach (un tiens vaut mieux que deux tu l’auras). Hochmut kommt vor dem Fall.', 'Money and prudence: Geld allein macht nicht glücklich. Es ist nicht alles Gold, was glänzt. Lieber den Spatz in der Hand als die Taube auf dem Dach (a bird in the hand is worth two in the bush). Hochmut kommt vor dem Fall.'),
        ('Les proverbes gardent une syntaxe ancienne : pas d’article (Morgenstund hat Gold im Mund), relative en tête (Wer zuletzt lacht, lacht am besten), rime ou rythme. On les introduit par : Wie heißt es so schön: … ; Nicht umsonst sagt man: …', 'Proverbs keep an old syntax: no article (Morgenstund hat Gold im Mund), relative clause first (Wer zuletzt lacht, lacht am besten), rhyme or rhythm. They are introduced by: Wie heißt es so schön: … ; Nicht umsonst sagt man: …'),
      ], [
        D('aller-anfang', 'Aller Anfang ist schwer.', ('Tout début est difficile.', 'Every beginning is hard.')),
        D('uebung-meister', 'Übung macht den Meister.', ('C’est en forgeant qu’on devient forgeron.', 'Practice makes perfect.')),
        D('nicht-alles-gold', 'Es ist nicht alles Gold, was glänzt.', ('Tout ce qui brille n’est pas or.', 'All that glitters is not gold.')),
        D('spatz-in-der-hand', 'Lieber den Spatz in der Hand als die Taube auf dem Dach.', ('Un tiens vaut mieux que deux tu l’auras.', 'A bird in the hand is worth two in the bush.')),
        D('hochmut-fall', 'Hochmut kommt vor dem Fall.', ('L’orgueil précède la chute.', 'Pride comes before a fall.')),
        D('wer-zuletzt-lacht', 'Wer zuletzt lacht, lacht am besten.', ('Rira bien qui rira le dernier.', 'He who laughs last laughs longest.')),
        D('morgenstund', 'Morgenstund hat Gold im Mund.', ('L’avenir appartient à ceux qui se lèvent tôt.', 'The early bird catches the worm.')),
        D('wer-a-sagt', 'Wer A sagt, muss auch B sagen.', ('Quand le vin est tiré, il faut le boire.', 'In for a penny, in for a pound.')),
      ], [
        x('Peter wollte reich werden, doch wie heißt es so schön: Es ist nicht alles Gold, was glänzt.', 'Peter voulait devenir riche, mais comme le dit si bien le proverbe : tout ce qui brille n’est pas or.', 'Peter wanted to become rich, but as the saying goes: all that glitters is not gold.'),
        x('Er hatte den Handel begonnen; wer A sagt, muss auch B sagen, meinte der Holländer-Michel.', 'Il avait commencé le marché ; quand le vin est tiré, il faut le boire, estima Michel le Hollandais.', 'He had begun the bargain; in for a penny, in for a pound, said Dutch Michael.'),
      ], [
        FB(COMPLETE, 'Du spielst erst seit einem Monat Klavier? Keine Sorge: Übung macht den ＿.', ['Meister', 'Anfang', 'Spatz'], 'Meister', ('Übung macht den Meister.', 'Übung macht den Meister.'), ('Tu ne joues du piano que depuis un mois ? Pas d’inquiétude : c’est en forgeant qu’on devient forgeron.', 'You have only been playing the piano for a month? Do not worry: practice makes perfect.')),
        FB(COMPLETE, 'Nimm die sichere Stelle. Lieber den ＿ in der Hand als die Taube auf dem Dach.', ['Spatz', 'Fall', 'Mund'], 'Spatz', ('Lieber den Spatz in der Hand…', 'Lieber den Spatz in der Hand…'), ('Prends le poste sûr. Un tiens vaut mieux que deux tu l’auras.', 'Take the secure job. A bird in the hand is worth two in the bush.')),
        TF('„Hochmut kommt vor dem Fall“, sagte sie, als der arrogante Kollege entlassen wurde.', ('Elle trouve le licenciement injuste.', 'She thinks the dismissal is unfair.'), FAUX, ('Le proverbe dit que l’orgueil est puni.', 'The proverb says that pride is punished.')),
        DC(ANSWER, [('Kollegin', 'Die ersten Wochen im neuen Job sind so anstrengend!')], ('Une collègue trouve ses débuts difficiles (encourage-la avec le proverbe qui convient).', 'A colleague finds her first weeks hard (encourage her with the fitting proverb).'), ['Aller Anfang ist schwer, das wird schon.', 'Hochmut kommt vor dem Fall, das wird schon.', 'Wer zuletzt lacht, ist aller Anfang.'], 'Aller Anfang ist schwer, das wird schon.', ('Pour un début difficile : Aller Anfang ist schwer.', 'For a hard start: Aller Anfang ist schwer.')),
      ]),
    L('de-metaphern', ('La langue imagée : métaphores et comparaisons', 'Figurative language: metaphors and similes'), ('Comprendre une image et l’employer sans la prendre au pied de la lettre.', 'Understand an image and use it without taking it literally.'), 9, [
        ('Le cœur et la tête : ein Herz aus Stein haben (avoir un cœur de pierre), das Herz auf dem rechten Fleck haben (avoir bon cœur), sich ein Herz fassen (prendre son courage à deux mains), den Kopf verlieren, mit dem Kopf durch die Wand wollen (foncer tête baissée).', 'Heart and head: ein Herz aus Stein haben (to have a heart of stone), das Herz auf dem rechten Fleck haben (to have one’s heart in the right place), sich ein Herz fassen (to pluck up courage), den Kopf verlieren, mit dem Kopf durch die Wand wollen (to be pig-headed).'),
        ('Comparaisons figées : arm wie eine Kirchenmaus (pauvre comme Job), stur wie ein Esel (têtu comme une mule), kalt wie Eis, schlau wie ein Fuchs, wie ein Fels in der Brandung (inébranlable), wie Pilze aus dem Boden schießen (pousser comme des champignons).', 'Fixed similes: arm wie eine Kirchenmaus (poor as a church mouse), stur wie ein Esel (stubborn as a mule), kalt wie Eis, schlau wie ein Fuchs, wie ein Fels in der Brandung (steady as a rock), wie Pilze aus dem Boden schießen (to spring up like mushrooms).'),
        ('Images abstraites de la presse : eine Brücke schlagen (jeter un pont), auf Eis legen (mettre en suspens), grünes Licht geben (donner le feu vert), die Weichen stellen (poser les jalons), im Sande verlaufen (tourner court), Öl ins Feuer gießen.', 'Abstract images from the press: eine Brücke schlagen (to build a bridge), auf Eis legen (to put on hold), grünes Licht geben (to give the green light), die Weichen stellen (to set the course), im Sande verlaufen (to come to nothing), Öl ins Feuer gießen.'),
      ], [
        D('herz-aus-stein', 'ein Herz aus Stein haben', ('avoir un cœur de pierre', 'to have a heart of stone')),
        D('herz-rechter-fleck', 'das Herz auf dem rechten Fleck haben', ('avoir bon cœur', 'to have one’s heart in the right place')),
        D('herz-fassen', 'sich ein Herz fassen', ('prendre son courage à deux mains', 'to pluck up courage')),
        D('kopf-durch-wand', 'mit dem Kopf durch die Wand wollen', ('vouloir foncer tête baissée', 'to be bent on getting one’s way')),
        D('kirchenmaus', 'arm wie eine Kirchenmaus', ('pauvre comme Job', 'poor as a church mouse')),
        D('auf-eis-legen', 'auf Eis legen', ('mettre en suspens, geler', 'to put on hold')),
        D('weichen-stellen', 'die Weichen stellen', ('poser les jalons, orienter', 'to set the course')),
        D('im-sande-verlaufen', 'im Sande verlaufen', ('tourner court, finir en queue de poisson', 'to come to nothing, to peter out')),
        D('oel-ins-feuer', 'Öl ins Feuer gießen', ('jeter de l’huile sur le feu', 'to add fuel to the fire')),
      ], [
        x('Der Kohlenbrenner war arm wie eine Kirchenmaus, hatte aber das Herz auf dem rechten Fleck.', 'Le charbonnier était pauvre comme Job, mais il avait bon cœur.', 'The charcoal burner was poor as a church mouse but had his heart in the right place.'),
        x('Mit dem steinernen Herzen wurde er reich, kalt wie Eis und einsam.', 'Avec son cœur de pierre, il devint riche, froid comme la glace et solitaire.', 'With the stone heart he became rich, cold as ice and lonely.'),
      ], [
        FB(COMPLETE, 'Wegen fehlender Mittel wurde das Projekt vorerst auf ＿ gelegt.', ['Eis', 'Sand', 'Feuer'], 'Eis', ('Auf Eis legen = mettre en suspens.', 'Auf Eis legen = to put on hold.'), ('Faute de moyens, le projet a été mis en suspens pour l’instant.', 'For lack of funds, the project has been put on hold for now.')),
        FB(COMPLETE, 'Die Verhandlungen sind leider im ＿ verlaufen.', ['Sande', 'Eis', 'Feuer'], 'Sande', ('Im Sande verlaufen = tourner court.', 'Im Sande verlaufen = to come to nothing.'), ('Les négociations ont malheureusement tourné court.', 'The negotiations unfortunately came to nothing.')),
        TF('Mit seiner Bemerkung hat er nur Öl ins Feuer gegossen.', ('Sa remarque a calmé la dispute.', 'His remark calmed the argument.'), FAUX, ('Öl ins Feuer gießen = envenimer.', 'Öl ins Feuer gießen = to make things worse.')),
        FB(CHOOSE, 'Nach langem Zögern ＿ sie sich ein Herz und sprach ihn an.', ['fasste', 'nahm', 'machte'], 'fasste', ('Sich ein Herz fassen.', 'Sich ein Herz fassen.'), ('Après une longue hésitation, elle prit son courage à deux mains et lui adressa la parole.', 'After long hesitation, she plucked up courage and spoke to him.')),
      ]),
  ]),
  CH('goethec2-w4-c2', ('Le portrait de Peter', 'Peter’s portrait'), [
    L('de-charakter', ('Décrire un caractère', 'Describing character'), ('Nommer qualités et défauts avec précision.', 'Name virtues and faults precisely.'), 8, [
        ('Qualités : großzügig (généreux), aufrichtig (sincère), gewissenhaft (consciencieux), besonnen (réfléchi, posé), einfühlsam (empathique), bescheiden, zuvorkommend (prévenant), standhaft (ferme).', 'Virtues: großzügig (generous), aufrichtig (sincere), gewissenhaft (conscientious), besonnen (level-headed), einfühlsam (empathetic), bescheiden, zuvorkommend (obliging), standhaft (steadfast).'),
        ('Défauts : geizig (avare), knauserig (pingre), hartherzig (dur, sans cœur), eitel (vaniteux), überheblich (hautain), leichtsinnig (étourdi, imprudent), nachtragend (rancunier), launisch (lunatique), hinterlistig (sournois).', 'Faults: geizig (miserly), knauserig (tight-fisted), hartherzig (hard-hearted), eitel (vain), überheblich (arrogant), leichtsinnig (reckless), nachtragend (resentful), launisch (moody), hinterlistig (devious).'),
        ('Nuancer un portrait : Er neigt dazu, … zu… (il a tendance à). Ihr fehlt es an Geduld (elle manque de). Er zeichnet sich durch Ehrgeiz aus. Sie gilt als schwierig, erweist sich aber als verlässlich.', 'Qualifying a portrait: Er neigt dazu, … zu… (he tends to). Ihr fehlt es an Geduld (she lacks). Er zeichnet sich durch Ehrgeiz aus. Sie gilt als schwierig, erweist sich aber als verlässlich.'),
      ], [
        D('grosszuegig', 'großzügig', ('généreux', 'generous')),
        D('aufrichtig', 'aufrichtig', ('sincère', 'sincere')),
        D('gewissenhaft', 'gewissenhaft', ('consciencieux', 'conscientious')),
        D('besonnen', 'besonnen', ('réfléchi, posé', 'level-headed')),
        D('knauserig', 'knauserig', ('pingre, radin', 'tight-fisted')),
        D('hartherzig', 'hartherzig', ('dur, sans cœur', 'hard-hearted')),
        D('ueberheblich', 'überheblich', ('hautain, arrogant', 'arrogant, supercilious')),
        D('nachtragend', 'nachtragend', ('rancunier', 'resentful, unforgiving')),
        D('neigen-zu', 'dazu neigen, … zu', ('avoir tendance à', 'to tend to')),
      ], [
        x('Je reicher Peter wurde, desto geiziger und hartherziger behandelte er die Armen.', 'Plus Peter s’enrichissait, plus il traitait les pauvres avec avarice et dureté.', 'The richer Peter grew, the more miserly and hard-hearted he was towards the poor.'),
        x('Seine Frau dagegen blieb großzügig und aufrichtig, was ihn nur noch mehr reizte.', 'Sa femme, en revanche, resta généreuse et sincère, ce qui ne fit que l’irriter davantage.', 'His wife, by contrast, remained generous and sincere, which only irritated him more.'),
      ], [
        FB(COMPLETE, 'Er verzeiht nie etwas: Er ist sehr ＿.', ['nachtragend', 'großzügig', 'besonnen'], 'nachtragend', ('Rancunier : nachtragend.', 'Resentful: nachtragend.'), ('Il ne pardonne jamais rien : il est très rancunier.', 'He never forgives anything: he is very unforgiving.')),
        FB(COMPLETE, 'In der Krise blieb die Direktorin ruhig und ＿.', ['besonnen', 'leichtsinnig', 'launisch'], 'besonnen', ('Posé, réfléchi : besonnen.', 'Level-headed: besonnen.'), ('Pendant la crise, la directrice est restée calme et posée.', 'During the crisis, the director stayed calm and level-headed.')),
        FB(CHOOSE, 'Er neigt ＿, alles zu dramatisieren.', ['dazu', 'darauf', 'daran'], 'dazu', ('Dazu neigen, … zu.', 'Dazu neigen, … zu.'), ('Il a tendance à tout dramatiser.', 'He tends to dramatise everything.')),
        TF('Sie gilt als überheblich, ist aber in Wirklichkeit nur schüchtern.', ('Elle est réellement hautaine.', 'She really is arrogant.'), FAUX, ('Gilt als = passe pour ; in Wirklichkeit = en réalité.', 'Gilt als = is considered; in Wirklichkeit = in reality.')),
      ]),
  ])])

# ═════════════════════════ 5 : Particules séparables ou non, mots savants, la langue ═════════════════════════
W5 = WORLD('goethec2-w5', ('Le palais du Calife Cigogne', 'Caliph Stork’s palace'), REGION,
  ('Distinguer les verbes à préfixe séparable ou non selon l’accent, comprendre les mots savants, parler de la langue elle-même.', 'Tell separable from inseparable prefix verbs by their stress, understand learned words, talk about language itself.'),
  (('Le Calife Cigogne', 'Caliph Stork'), '✶', ('Un mot latin a changé le Calife en cigogne, et il a ri : le voilà incapable de s’en souvenir. Avec le Calife Cigogne, une syllabe accentuée ou non change tout le sens. Écoute bien avant de prononcer « mutabor ».', 'A Latin word turned the Caliph into a stork, and he laughed: now he cannot remember it. With Caliph Stork, a stressed or unstressed syllable changes the whole meaning. Listen carefully before you say “mutabor”.')),
  [CH('goethec2-w5-c1', ('Une syllabe de trop', 'One syllable too many'), [
    L('de-trennbar-untrennbar', ('Séparable ou non : úmfahren / umfáhren', 'Separable or not: úmfahren / umfáhren'), ('Reconnaître les préfixes à double emploi et leur sens.', 'Recognise dual-use prefixes and their meanings.'), 10, [
        ('Durch-, über-, um-, unter-, wider-, wieder- sont séparables quand ils portent l’accent (sens concret) et inséparables quand le verbe le porte (sens figuré). Er fährt den Baum um (il renverse l’arbre). Er umfährt den Baum (il le contourne).', 'Durch-, über-, um-, unter-, wider-, wieder- are separable when stressed (concrete meaning) and inseparable when the verb is stressed (figurative meaning). Er fährt den Baum um (he knocks the tree down). Er umfährt den Baum (he drives round it).'),
        ('Paires utiles : übersetzen (traduire) / über|setzen (faire traverser) ; unterstellen (insinuer) / unter|stellen (mettre à l’abri) ; wiederholen (répéter) / wieder|holen (aller rechercher) ; durchschauen (percer à jour) / durch|schauen (regarder à travers).', 'Useful pairs: übersetzen (to translate) / über|setzen (to ferry across); unterstellen (to insinuate) / unter|stellen (to put under cover); wiederholen (to repeat) / wieder|holen (to fetch back); durchschauen (to see through someone) / durch|schauen (to look through).'),
        ('Au parfait : séparable → ge- au milieu (umgefahren, übergesetzt) ; inséparable → pas de ge- (umfahren, übersetzt). À l’infinitif avec zu : umzufahren / zu umfahren.', 'In the perfect: separable → ge- in the middle (umgefahren, übergesetzt); inseparable → no ge- (umfahren, übersetzt). In the infinitive with zu: umzufahren / zu umfahren.'),
      ], [
        DG('doppelpraefix', 'úmfahren (trennbar) / umfáhren (untrennbar)', ('préfixe séparable si accentué, sinon inséparable', 'prefix separable if stressed, otherwise inseparable')),
        DG('partizip-doppelpraefix', 'umgefahren / umfahren', ('participe avec ou sans ge- selon le sens', 'participle with or without ge- depending on meaning')),
        D('uebersetzen-trad', 'übersetzen (untrennbar)', ('traduire', 'to translate')),
        D('uebersetzen-faehre', 'übersetzen (trennbar)', ('faire traverser, passer sur l’autre rive', 'to ferry across')),
        D('unterstellen-vorwurf', 'jemandem etwas unterstellen', ('prêter (une intention) à quelqu’un, insinuer', 'to impute something to someone')),
        D('durchschauen', 'durchschauen (untrennbar)', ('percer à jour', 'to see through (someone)')),
        D('umgehen-meiden', 'umgehen (untrennbar)', ('contourner, éluder', 'to get round, to evade')),
        D('umgehen-mit', 'umgehen mit (trennbar)', ('manier, se comporter avec', 'to handle, to deal with')),
        D('widersprechen-sich', 'sich widersprechen', ('se contredire', 'to contradict oneself')),
      ], [
        x('Der Zauberer hatte den Kalifen längst durchschaut: Er wusste, dass dieser lachen würde.', 'Le sorcier avait depuis longtemps percé le calife à jour : il savait qu’il rirait.', 'The sorcerer had long since seen through the Caliph: he knew he would laugh.'),
        x('Der Wesir versuchte, das lateinische Wort zu übersetzen, aber es fiel ihm nicht mehr ein.', 'Le vizir essaya de traduire le mot latin, mais il ne lui revenait plus.', 'The vizier tried to translate the Latin word, but it would not come back to him.'),
      ], [
        FB(CHOOSE, 'Sie hat den Roman ins Französische ＿.', ['übersetzt', 'übergesetzt', 'übersetzen'], 'übersetzt', ('Traduire, inséparable : pas de ge-.', 'To translate, inseparable: no ge-.'), ('Elle a traduit le roman en français.', 'She translated the novel into French.')),
        FB(CHOOSE, 'Der Fährmann hat uns ans andere Ufer ＿.', ['übergesetzt', 'übersetzt', 'geübersetzt'], 'übergesetzt', ('Faire traverser, séparable : ge- au milieu.', 'To ferry across, separable: ge- in the middle.'), ('Le passeur nous a fait traverser jusqu’à l’autre rive.', 'The ferryman took us across to the other bank.')),
        FB(CHOOSE, 'Er weiß nicht, wie man mit Kritik ＿.', ['umgeht', 'umgehen', 'geht um'], 'umgeht', ('Umgehen mit, séparable, mais réuni en fin de subordonnée.', 'Umgehen mit, separable, but joined at the end of a subordinate clause.'), ('Il ne sait pas comment gérer la critique.', 'He does not know how to handle criticism.')),
        TF('Sie hat die Regel geschickt umgangen.', ('Elle a respecté la règle.', 'She obeyed the rule.'), FAUX, ('Umgehen (inséparable) = contourner.', 'Umgehen (inseparable) = to get round.')),
      ]),
    L('de-fremdwoerter', ('Les mots savants et leurs doublets allemands', 'Learned words and their German doublets'), ('Comprendre un mot d’origine latine ou grecque et connaître son équivalent germanique.', 'Understand a word of Latin or Greek origin and know its Germanic equivalent.'), 8, [
        ('Beaucoup de mots savants ont un doublet allemand : das Resultat / das Ergebnis ; die Differenz / der Unterschied ; die Konsequenz / die Folge ; das Motiv / der Beweggrund ; präzise / genau ; relevant / bedeutsam ; akzeptieren / annehmen.', 'Many learned words have a German doublet: das Resultat / das Ergebnis; die Differenz / der Unterschied; die Konsequenz / die Folge; das Motiv / der Beweggrund; präzise / genau; relevant / bedeutsam; akzeptieren / annehmen.'),
        ('Les verbes en -ieren sont réguliers et sans ge- au participe : diskutieren → diskutiert ; analysieren, definieren, interpretieren, kritisieren, reduzieren, sich konzentrieren. Noms : -tion, -ität, -ismus, -enz (féminins sauf -ismus).', 'Verbs in -ieren are regular and take no ge- in the participle: diskutieren → diskutiert; analysieren, definieren, interpretieren, kritisieren, reduzieren, sich konzentrieren. Nouns: -tion, -ität, -ismus, -enz (feminine except -ismus).'),
        ('Le mot savant sonne plus technique, le mot allemand plus concret. Dans un texte soigné, on varie : Die Analyse ergab… Diese Untersuchung zeigt ferner… Trop de mots étrangers passe pour du jargon (das Kauderwelsch).', 'The learned word sounds more technical, the German word more concrete. In careful writing you vary: Die Analyse ergab… Diese Untersuchung zeigt ferner… Too many foreign words comes across as jargon (das Kauderwelsch).'),
      ], [
        DG('ieren', '-ieren (diskutiert, analysiert)', ('verbes en -ieren : participe sans ge-', 'verbs in -ieren: participle without ge-')),
        D('beweggrund', 'der Beweggrund', ('le mobile, le motif', 'the motive')),
        D('bedeutsam', 'bedeutsam', ('important, significatif', 'significant')),
        D('unterschied-differenz', 'die Differenz', ('la différence, l’écart', 'the difference, the gap')),
        D('praezise', 'präzise', ('précis', 'precise')),
        D('kauderwelsch', 'das Kauderwelsch', ('le charabia, le jargon', 'gibberish, jargon')),
        D('fachbegriff', 'der Fachbegriff', ('le terme technique', 'the technical term')),
        D('verdeutschen', 'verdeutschen', ('germaniser, dire en bon allemand', 'to put into plain German')),
        D('gelaeufig', 'geläufig', ('courant, familier (mot)', 'familiar, in common use')),
      ], [
        x('„Mutabor“ war dem Kalifen als Fachbegriff nicht geläufig, und gerade deshalb vergaß er ihn.', '« Mutabor » n’était pas un terme familier au calife, et c’est justement pourquoi il l’oublia.', '“Mutabor” was not a term the Caliph was familiar with, and that is precisely why he forgot it.'),
        x('Der Gelehrte sprach ein solches Kauderwelsch, dass niemand seine Beweggründe verstand.', 'Le savant parlait un tel charabia que personne ne comprit ses mobiles.', 'The scholar spoke such gibberish that nobody understood his motives.'),
      ], [
        FB(CHOOSE, 'Wir haben das Problem lange ＿.', ['diskutiert', 'gediskutiert', 'diskutieren'], 'diskutiert', ('-ieren : pas de ge- au participe.', '-ieren: no ge- in the participle.'), ('Nous avons longuement discuté du problème.', 'We discussed the problem at length.')),
        FB(COMPLETE, 'Welche ＿ hatte der Täter? Die Polizei kennt sein Motiv noch nicht.', ['Beweggründe', 'Fachbegriffe', 'Differenzen'], 'Beweggründe', ('Das Motiv = der Beweggrund.', 'Das Motiv = der Beweggrund.'), ('Quels étaient les mobiles du coupable ? La police ne connaît pas encore son motif.', 'What were the perpetrator’s motives? The police do not yet know his motive.')),
        TF('Das Wort ist mir nicht geläufig.', ('La personne utilise souvent ce mot.', 'The speaker often uses this word.'), FAUX, ('Nicht geläufig = pas familier.', 'Nicht geläufig = not familiar.')),
        DC(ANSWER, [('Studentin', 'Der Text ist voller Fremdwörter. Ich verstehe nur Bahnhof!')], ('Une étudiante ne comprend rien à un texte plein de mots savants (propose de le reformuler simplement).', 'A student cannot follow a text full of learned words (offer to put it simply).'), ['Soll ich es dir in einfachem Deutsch erklären?', 'Soll ich es dir in einfachem Kauderwelsch erklären?', 'Soll ich es dich in präzise Fachbegriff umgehen?'], 'Soll ich es dir in einfachem Deutsch erklären?', ('Reformuler simplement : in einfachem Deutsch.', 'Putting it simply: in einfachem Deutsch.')),
      ]),
  ]),
  CH('goethec2-w5-c2', ('La langue des oiseaux', 'The language of birds'), [
    L('de-sprache', ('Parler de la langue', 'Talking about language'), ('Décrire un mot, un accent, un style ou un malentendu.', 'Describe a word, an accent, a style or a misunderstanding.'), 8, [
        ('Les mots : der Ausdruck (l’expression), die Bedeutung (le sens), die Redewendung, mehrdeutig (ambigu), wörtlich / im übertragenen Sinn (au sens propre / figuré), die Aussprache, die Betonung (l’accent tonique), die Mundart (le dialecte).', 'Words: der Ausdruck (the expression), die Bedeutung (the meaning), die Redewendung, mehrdeutig (ambiguous), wörtlich / im übertragenen Sinn (literally / figuratively), die Aussprache, die Betonung (stress), die Mundart (the dialect).'),
        ('Maîtriser : eine Sprache beherrschen (maîtriser), fließend sprechen, sich ausdrücken, sich verständigen (se faire comprendre), den richtigen Ton treffen (trouver le ton juste), um Worte ringen (chercher ses mots).', 'Mastering: eine Sprache beherrschen (to have a command of), fließend sprechen, sich ausdrücken, sich verständigen (to make oneself understood), den richtigen Ton treffen (to strike the right note), um Worte ringen (to struggle for words).'),
        ('Les malentendus : das Missverständnis, aneinander vorbeireden (parler sans se comprendre), etwas falsch auffassen (mal interpréter), zwischen den Zeilen lesen (lire entre les lignes), das Sprachgefühl (le sens de la langue).', 'Misunderstandings: das Missverständnis, aneinander vorbeireden (to talk at cross purposes), etwas falsch auffassen (to take something the wrong way), zwischen den Zeilen lesen (to read between the lines), das Sprachgefühl (a feel for language).'),
      ], [
        D('mehrdeutig', 'mehrdeutig', ('ambigu, à plusieurs sens', 'ambiguous')),
        D('uebertragener-sinn', 'im übertragenen Sinn', ('au sens figuré', 'in the figurative sense')),
        D('betonung', 'die Betonung', ('l’accent tonique, l’accentuation', 'stress, emphasis')),
        D('mundart', 'die Mundart', ('le dialecte, le parler', 'the dialect')),
        D('beherrschen', 'beherrschen', ('maîtriser', 'to master, to have a command of')),
        D('sich-verstaendigen', 'sich verständigen', ('se faire comprendre, communiquer', 'to make oneself understood')),
        D('vorbeireden', 'aneinander vorbeireden', ('parler sans se comprendre', 'to talk at cross purposes')),
        D('zwischen-den-zeilen', 'zwischen den Zeilen lesen', ('lire entre les lignes', 'to read between the lines')),
        D('sprachgefuehl', 'das Sprachgefühl', ('le sens de la langue', 'a feel for language')),
      ], [
        x('Als Störche konnten der Kalif und sein Wesir die Sprache der Vögel verstehen.', 'Changés en cigognes, le calife et son vizir pouvaient comprendre la langue des oiseaux.', 'As storks, the Caliph and his vizier could understand the language of birds.'),
        x('Wer eine Sprache wirklich beherrscht, liest auch zwischen den Zeilen.', 'Qui maîtrise vraiment une langue lit aussi entre les lignes.', 'Whoever truly masters a language also reads between the lines.'),
      ], [
        FB(COMPLETE, 'Der Satz ist ＿: Man kann ihn auf zwei Arten verstehen.', ['mehrdeutig', 'geläufig', 'fließend'], 'mehrdeutig', ('À plusieurs sens : mehrdeutig.', 'With several meanings: mehrdeutig.'), ('La phrase est ambiguë : on peut la comprendre de deux manières.', 'The sentence is ambiguous: it can be understood in two ways.')),
        FB(COMPLETE, 'Wir haben eine Stunde diskutiert und doch nur aneinander ＿.', ['vorbeigeredet', 'verständigt', 'beherrscht'], 'vorbeigeredet', ('Aneinander vorbeireden.', 'Aneinander vorbeireden.'), ('Nous avons discuté une heure et n’avons pourtant fait que parler sans nous comprendre.', 'We talked for an hour and yet were only at cross purposes.')),
        TF('„Ein Herz aus Stein“ ist im übertragenen Sinn gemeint.', ('Il s’agit d’un vrai cœur en pierre.', 'It refers to an actual heart made of stone.'), FAUX, ('Im übertragenen Sinn = au sens figuré.', 'Im übertragenen Sinn = in the figurative sense.')),
        DC(ANSWER, [('Tourist', 'Entschuldigung, ich spreche kaum Deutsch. Verstehen Sie mich?')], ('Un touriste s’excuse de son allemand (rassure-le : vous arrivez à vous comprendre).', 'A tourist apologises for his German (reassure him: you can understand each other).'), ['Keine Sorge, wir können uns gut verständigen.', 'Keine Sorge, wir können uns gut vorbeireden.', 'Keine Sorge, wir können uns gut mehrdeutig.'], 'Keine Sorge, wir können uns gut verständigen.', ('Sich verständigen = se faire comprendre.', 'Sich verständigen = to make oneself understood.')),
      ]),
  ])])

# ═════════════════════════ 6 : La langue administrative, les longues périodes, le droit ═════════════════════════
W6 = WORLD('goethec2-w6', ('Le procès de Michael Kohlhaas', 'Michael Kohlhaas’s trial'), REGION,
  ('Lire la langue des administrations, démêler une longue période à subordonnées emboîtées, parler de droit et de procédure.', 'Read the language of officialdom, untangle a long period with nested clauses, talk about law and procedure.'),
  (('Michael Kohlhaas', 'Michael Kohlhaas'), '⚙', ('On a saisi sans droit les deux chevaux du maquignon, et Michael Kohlhaas réclame justice jusqu’à mettre le pays à feu. Sa plainte tient en une seule phrase d’une page : trouve le verbe principal, et tu trouveras l’issue.', 'The horse dealer’s two horses were seized unlawfully, and Michael Kohlhaas demands justice until he sets the land ablaze. His complaint is a single sentence a page long: find the main verb and you will find the way out.')),
  [CH('goethec2-w6-c1', ('La plainte', 'The complaint'), [
    L('de-amtsdeutsch', ('La langue administrative', 'Officialese'), ('Comprendre un courrier officiel et le traduire en langue courante.', 'Understand an official letter and put it into plain language.'), 9, [
        ('Formules d’ouverture et de renvoi : hiermit (par la présente), anbei / beiliegend (ci-joint), bezugnehmend auf (en référence à), oben genannt / o. g. (susmentionné), nachstehend (ci-après), umgehend (sans délai), fristgerecht (dans les délais).', 'Opening and reference formulas: hiermit (hereby), anbei / beiliegend (enclosed), bezugnehmend auf (with reference to), oben genannt / o. g. (above-mentioned), nachstehend (below), umgehend (without delay), fristgerecht (within the deadline).'),
        ('Prépositions de réserve : vorbehaltlich + génitif (sous réserve de), unbeschadet + génitif (sans préjudice de), zuzüglich (en sus), nebst (ainsi que), in Ermangelung + génitif (à défaut de). Verbes : erfolgen (avoir lieu), entfallen (être supprimé), obliegen + datif (incomber à).', 'Prepositions of reservation: vorbehaltlich + genitive (subject to), unbeschadet + genitive (without prejudice to), zuzüglich (plus), nebst (together with), in Ermangelung + genitive (in the absence of). Verbs: erfolgen (to take place), entfallen (to cease to apply), obliegen + dative (to be incumbent on).'),
        ('Traduire en clair : Die Zahlung hat bis zum 1. Mai zu erfolgen = Sie müssen bis zum 1. Mai zahlen. Es wird um Rückmeldung gebeten = Bitte antworten Sie. Der Antrag wurde abschlägig beschieden = Der Antrag wurde abgelehnt.', 'Putting it plainly: Die Zahlung hat bis zum 1. Mai zu erfolgen = Sie müssen bis zum 1. Mai zahlen. Es wird um Rückmeldung gebeten = Bitte antworten Sie. Der Antrag wurde abschlägig beschieden = Der Antrag wurde abgelehnt.'),
      ], [
        DG('hiermit', 'hiermit', ('par la présente', 'hereby')),
        DG('anbei', 'anbei / beiliegend', ('ci-joint', 'enclosed')),
        DG('bezugnehmend', 'bezugnehmend auf + Akkusativ', ('en référence à', 'with reference to')),
        DG('vorbehaltlich', 'vorbehaltlich + Genitiv', ('sous réserve de', 'subject to')),
        DG('unbeschadet', 'unbeschadet + Genitiv', ('sans préjudice de', 'without prejudice to')),
        DG('hat-zu-erfolgen', 'hat … zu erfolgen', ('doit avoir lieu (obligation administrative)', 'must take place (official obligation)')),
        D('umgehend', 'umgehend', ('sans délai, immédiatement', 'without delay, promptly')),
        D('fristgerecht', 'fristgerecht', ('dans les délais', 'within the deadline, on time')),
        D('obliegen', 'obliegen', ('incomber à', 'to be incumbent on')),
      ], [
        x('Hiermit erhebe ich Beschwerde gegen die Beschlagnahme der oben genannten Pferde.', 'Par la présente, je forme un recours contre la saisie des chevaux susmentionnés.', 'I hereby lodge a complaint against the seizure of the above-mentioned horses.'),
        x('Die Rückgabe hat umgehend zu erfolgen; der Nachweis des Schadens obliegt dem Kläger.', 'La restitution doit avoir lieu sans délai ; la preuve du dommage incombe au plaignant.', 'The return must take place without delay; proof of the damage is incumbent on the claimant.'),
      ], [
        FB(CHOOSE, '＿ übersende ich Ihnen die gewünschten Unterlagen.', ['Anbei', 'Umgehend', 'Vorbehaltlich'], 'Anbei', ('Ci-joint : anbei.', 'Enclosed: anbei.'), ('Veuillez trouver ci-joint les documents demandés.', 'Please find enclosed the documents requested.')),
        FB(CHOOSE, 'Die Zusage gilt vorbehaltlich ＿.', ['der Zustimmung des Vorstands', 'die Zustimmung des Vorstands', 'dem Vorstand zustimmt'], 'der Zustimmung des Vorstands', ('Vorbehaltlich + génitif.', 'Vorbehaltlich + genitive.'), ('L’accord vaut sous réserve de l’approbation du directoire.', 'The commitment is subject to the board’s approval.')),
        FB(CHOOSE, 'Die Anmeldung hat bis zum 15. März zu ＿.', ['erfolgen', 'erfolgt', 'erfolgend'], 'erfolgen', ('Hat… zu + infinitif.', 'Hat… zu + infinitive.'), ('L’inscription doit avoir lieu avant le 15 mars.', 'Registration must take place by 15 March.')),
        TF('Ihr Antrag wurde abschlägig beschieden.', ('La demande a été acceptée.', 'The application was approved.'), FAUX, ('Abschlägig bescheiden = refuser.', 'Abschlägig bescheiden = to reject.')),
      ]),
    L('de-schachtelsatz', ('Démêler une longue période', 'Untangling a long period'), ('Repérer la principale et les subordonnées emboîtées d’une phrase à la Kleist.', 'Spot the main clause and the nested subordinate clauses of a sentence in the manner of Kleist.'), 10, [
        ('Une période emboîte les subordonnées les unes dans les autres : Der Mann, der das Pferd, das ihm gehörte, zurückverlangte, wurde abgewiesen. Pour lire : repérer d’abord le sujet et le verbe de la principale (Der Mann… wurde abgewiesen), puis ouvrir chaque virgule.', 'A period nests subordinate clauses inside one another: Der Mann, der das Pferd, das ihm gehörte, zurückverlangte, wurde abgewiesen. To read it: first find the subject and verb of the main clause (Der Mann… wurde abgewiesen), then open each comma.'),
        ('Chaque subordonnée se ferme par son verbe, dans l’ordre inverse de l’ouverture : …, weil er, als er ankam, niemanden fand, … Les verbes s’accumulent donc à la fin. À l’écrit moderne, on préfère dénouer : rejet après le verbe ou deux phrases.', 'Each subordinate clause closes with its verb, in the reverse order of opening: …, weil er, als er ankam, niemanden fand, … Verbs therefore pile up at the end. Modern writing prefers to untangle: postposition after the verb or two sentences.'),
        ('Repères de structure : dergestalt, dass (de telle sorte que), nachdem… und bevor…, insofern… als, je nachdem, ob (selon que), sodann (ensuite), mithin (par conséquent). Un point-virgule sépare deux principales étroitement liées.', 'Structural markers: dergestalt, dass (in such a way that), nachdem… und bevor…, insofern… als, je nachdem, ob (depending on whether), sodann (thereupon), mithin (consequently). A semicolon separates two closely linked main clauses.'),
      ], [
        DG('schachtelsatz', 'Der Mann, der …, das …, …, wurde …', ('période à subordonnées emboîtées', 'period with nested subordinate clauses')),
        DG('dergestalt-dass', 'dergestalt, dass', ('de telle sorte que', 'in such a way that')),
        DG('je-nachdem-ob', 'je nachdem, ob', ('selon que', 'depending on whether')),
        DG('mithin', 'mithin', ('par conséquent (soutenu)', 'consequently (formal)')),
        DG('sodann', 'sodann', ('ensuite, puis (soutenu)', 'thereupon, then (formal)')),
        D('abweisen', 'abweisen', ('débouter, repousser', 'to turn away, to dismiss')),
        D('zurueckverlangen', 'zurückverlangen', ('réclamer (la restitution de)', 'to demand back')),
        D('rosshaendler', 'der Rosshändler', ('le maquignon', 'the horse dealer')),
        D('unrecht', 'das Unrecht', ('l’injustice, le tort', 'injustice, wrong')),
      ], [
        x('Der Rosshändler, dem man die Pferde, die er als Pfand zurückgelassen hatte, verdorben zurückgab, verlangte Gerechtigkeit.', 'Le maquignon, à qui l’on rendit en piteux état les chevaux qu’il avait laissés en gage, réclama justice.', 'The horse dealer, to whom the horses he had left as a pledge were returned ruined, demanded justice.'),
        x('Je nachdem, ob das Gericht ihn anhörte oder abwies, wollte er schweigen oder zu den Waffen greifen.', 'Selon que le tribunal l’entendrait ou le débouterait, il voulait se taire ou prendre les armes.', 'Depending on whether the court heard him or turned him away, he meant to keep silent or take up arms.'),
      ], [
        TF('Der Bauer, der dem Ritter, der ihn betrogen hatte, nie verzieh, starb verbittert.', ('C’est le chevalier qui est mort amer.', 'It is the knight who died embittered.'), FAUX, ('Principale : Der Bauer… starb verbittert.', 'Main clause: Der Bauer… starb verbittert.')),
        TF('Die Frau, deren Sohn, der in Wien studierte, ihr selten schrieb, wartete jeden Tag auf Post.', ('C’est la mère qui attendait le courrier.', 'It is the mother who waited for the post.'), VRAI, ('Principale : Die Frau… wartete auf Post ; le fils étudiait et écrivait rarement.', 'Main clause: Die Frau… wartete auf Post; the son studied and seldom wrote.')),
        FB(CHOOSE, 'Je nachdem, ＿ es regnet oder nicht, findet das Fest drinnen oder draußen statt.', ['ob', 'dass', 'wenn'], 'ob', ('Je nachdem, ob…', 'Je nachdem, ob…'), ('Selon qu’il pleut ou non, la fête a lieu à l’intérieur ou dehors.', 'Depending on whether it rains or not, the party takes place inside or outside.')),
        order(('Remets dans l’ordre : « La lettre que l’homme qui habitait là a écrite est perdue. »', 'Put in order: “The letter written by the man who lived there is lost.”'), ['Der', 'Brief,', 'den', 'der', 'Mann,', 'der', 'dort', 'wohnte,', 'schrieb,', 'ist', 'verloren.'], ('Les subordonnées se ferment dans l’ordre inverse : wohnte, schrieb, puis ist.', 'The subordinate clauses close in reverse order: wohnte, schrieb, then ist.')),
      ]),
  ]),
  CH('goethec2-w6-c2', ('Devant les juges', 'Before the judges'), [
    L('de-rechtssprache', ('Le droit et la procédure', 'Law and procedure'), ('Parler d’un litige, d’un recours et d’un jugement.', 'Talk about a dispute, an appeal and a judgment.'), 8, [
        ('Agir en justice : Klage erheben gegen (porter plainte contre, intenter une action), der Kläger / der Beklagte (le demandeur / le défendeur), Berufung einlegen (faire appel), Einspruch erheben (former opposition), der Rechtsstreit (le litige).', 'Going to court: Klage erheben gegen (to bring an action against), der Kläger / der Beklagte (the claimant / the defendant), Berufung einlegen (to appeal), Einspruch erheben (to lodge an objection), der Rechtsstreit (the dispute).'),
        ('Juger : ein Urteil fällen (rendre un jugement), das Verfahren einstellen (classer l’affaire), rechtskräftig (définitif), die Entschädigung (l’indemnisation), haften für (répondre de), verjährt (prescrit), der Vergleich (la transaction).', 'Judging: ein Urteil fällen (to pass judgment), das Verfahren einstellen (to drop the case), rechtskräftig (final, legally binding), die Entschädigung (compensation), haften für (to be liable for), verjährt (time-barred), der Vergleich (the settlement).'),
        ('Principes : die Gerechtigkeit (la justice), der Rechtsstaat (l’État de droit), die Selbstjustiz (la justice privée), im Recht sein (être dans son droit), sein Recht einfordern, das Maß verlieren (perdre toute mesure).', 'Principles: die Gerechtigkeit (justice), der Rechtsstaat (the rule of law), die Selbstjustiz (vigilante justice), im Recht sein (to be in the right), sein Recht einfordern, das Maß verlieren (to lose all sense of proportion).'),
      ], [
        D('klage-erheben', 'Klage erheben gegen', ('intenter une action contre', 'to bring an action against')),
        D('berufung-einlegen', 'Berufung einlegen', ('faire appel', 'to lodge an appeal')),
        D('urteil-faellen', 'ein Urteil fällen', ('rendre un jugement', 'to pass judgment')),
        D('rechtskraeftig', 'rechtskräftig', ('définitif, ayant force de chose jugée', 'final, legally binding')),
        D('entschaedigung', 'die Entschädigung', ('l’indemnisation', 'compensation')),
        D('haften', 'haften für', ('répondre de, être responsable de', 'to be liable for')),
        D('rechtsstaat', 'der Rechtsstaat', ('l’État de droit', 'the rule of law, the constitutional state')),
        D('selbstjustiz', 'die Selbstjustiz', ('la justice privée', 'vigilante justice')),
        D('im-recht-sein', 'im Recht sein', ('être dans son droit', 'to be in the right')),
      ], [
        x('Kohlhaas war im Recht, doch indem er zur Selbstjustiz griff, setzte er sich selbst ins Unrecht.', 'Kohlhaas était dans son droit, mais en recourant à la justice privée, il se mit lui-même dans son tort.', 'Kohlhaas was in the right, but by resorting to vigilante justice he put himself in the wrong.'),
        x('Das Gericht fällte ein doppeltes Urteil: Entschädigung für die Pferde und Strafe für den Aufruhr.', 'Le tribunal rendit un double jugement : indemnisation pour les chevaux et peine pour la sédition.', 'The court passed a double judgment: compensation for the horses and punishment for the uprising.'),
      ], [
        FB(CHOOSE, 'Gegen das Urteil will der Anwalt Berufung ＿.', ['einlegen', 'erheben', 'fällen'], 'einlegen', ('Berufung einlegen.', 'Berufung einlegen.'), ('L’avocat veut faire appel du jugement.', 'The lawyer intends to appeal against the judgment.')),
        FB(CHOOSE, 'Wer haftet ＿ den Schaden?', ['für', 'auf', 'an'], 'für', ('Haften für.', 'Haften für.'), ('Qui est responsable du dommage ?', 'Who is liable for the damage?')),
        TF('Das Urteil ist noch nicht rechtskräftig.', ('Il n’y a plus aucun recours possible.', 'No further appeal is possible.'), FAUX, ('Nicht rechtskräftig = un recours reste possible.', 'Nicht rechtskräftig = an appeal is still possible.')),
        DC(ANSWER, [('Nachbar', 'Die Behörde reagiert nicht. Ich reiße den Zaun jetzt einfach selbst ab!')], ('Ton voisin veut se faire justice lui-même (déconseille-le-lui : il est dans son droit, mais…).', 'Your neighbour wants to take the law into his own hands (advise against it: he is in the right, but…).'), ['Sie mögen im Recht sein, aber Selbstjustiz schadet Ihnen nur.', 'Sie mögen im Recht sein, aber Rechtsstaat schadet Ihnen nur.', 'Sie mögen rechtskräftig sein, aber Berufung haftet Ihnen nur.'], 'Sie mögen im Recht sein, aber Selbstjustiz schadet Ihnen nur.', ('Im Recht sein ; die Selbstjustiz.', 'Im Recht sein; die Selbstjustiz.')),
      ]),
  ])])

# ═════════════════════════ 7 : La langue littéraire, formes anciennes, l'analyse de texte ═════════════════════════
W7 = WORLD('goethec2-w7', ('La bibliothèque de l’Archiviste', 'The Archivist’s library'), REGION,
  ('Lire la langue littéraire et ses formes anciennes, employer le génitif soutenu, analyser un texte.', 'Read literary German and its older forms, use the formal genitive, analyse a text.'),
  (('L’Archiviste Lindhorst', 'Archivist Lindhorst'), '❈', ('À Dresde, l’étudiant Anselme copie des manuscrits pour l’Archiviste Lindhorst, qui est aussi une salamandre. Une tache d’encre, et te voilà enfermé dans une fiole : lis chaque forme ancienne comme elle veut être lue.', 'In Dresden, the student Anselmus copies manuscripts for Archivist Lindhorst, who is also a salamander. One ink blot and you are shut in a flask: read each old form as it wishes to be read.')),
  [CH('goethec2-w7-c1', ('Les manuscrits', 'The manuscripts'), [
    L('de-literarisch', ('La langue des classiques', 'The language of the classics'), ('Reconnaître les formes et les mots anciens des textes littéraires.', 'Recognise the old forms and words of literary texts.'), 9, [
        ('Formes verbales anciennes : ward (= wurde), sprach (dit-il, en incise), hub an (= begann), frug (= fragte), stund (= stand). Le prétérit est le temps du récit ; le subjonctif en -e s’emploie plus largement : er spräche, er führe.', 'Old verb forms: ward (= wurde), sprach (said he, in parenthesis), hub an (= begann), frug (= fragte), stund (= stand). The preterite is the narrative tense; the subjunctive in -e is used more widely: er spräche, er führe.'),
        ('Mots nobles : das Antlitz (le visage), das Haupt (la tête, le chef), der Gemahl / die Gemahlin (l’époux / l’épouse), das Gemach (la chambre), der Jüngling (le jeune homme), alsbald (aussitôt), fürwahr (en vérité), gar (fort, très), einst (jadis).', 'Elevated words: das Antlitz (the countenance), das Haupt (the head), der Gemahl / die Gemahlin (the husband / the wife), das Gemach (the chamber), der Jüngling (the youth), alsbald (forthwith), fürwahr (truly), gar (very), einst (once).'),
        ('Tournures : datif en -e (im Walde, zu Hause, dem Manne), génitif placé avant le nom (des Königs Tochter), adjectif après le nom sans terminaison (Röslein rot), mich dünkt / mir scheint (il me semble), es begab sich, dass… (il advint que).', 'Constructions: dative in -e (im Walde, zu Hause, dem Manne), genitive before the noun (des Königs Tochter), uninflected adjective after the noun (Röslein rot), mich dünkt / mir scheint (methinks), es begab sich, dass… (it came to pass that).'),
      ], [
        DG('ward', 'ward (= wurde)', ('ancien prétérit de werden', 'old preterite of werden')),
        DG('dativ-e', 'im Walde / dem Manne', ('datif ancien en -e', 'old dative in -e')),
        DG('genitiv-voran', 'des Königs Tochter', ('génitif placé avant le nom', 'genitive placed before the noun')),
        DG('es-begab-sich', 'Es begab sich, dass …', ('Il advint que…', 'It came to pass that…')),
        D('antlitz', 'das Antlitz', ('le visage (noble)', 'the countenance')),
        D('haupt', 'das Haupt', ('la tête, le chef', 'the head (elevated)')),
        D('gemach', 'das Gemach', ('la chambre, l’appartement (ancien)', 'the chamber')),
        D('juengling', 'der Jüngling', ('le jeune homme (littéraire)', 'the youth')),
        D('alsbald', 'alsbald', ('aussitôt', 'forthwith, at once')),
      ], [
        x('Es begab sich, dass der Jüngling am Himmelfahrtstage durchs Schwarze Tor in Dresden rannte.', 'Il advint que le jeune homme, le jour de l’Ascension, franchit en courant la Porte Noire à Dresde.', 'It came to pass that the youth, on Ascension Day, ran through the Black Gate in Dresden.'),
        x('Alsbald ward ihm seltsam zumute, und er erblickte im Holunderbusch drei goldgrüne Schlänglein.', 'Aussitôt, il se sentit étrangement troublé et aperçut dans le sureau trois petits serpents vert et or.', 'Forthwith he felt strangely moved and caught sight of three little gold-green snakes in the elder bush.'),
      ], [
        FB(CHOOSE, '„Der König ward alt und müde“ heißt in heutigem Deutsch: Der König ＿ alt und müde.', ['wurde', 'war', 'wäre'], 'wurde', ('Ward = ancien prétérit de werden.', 'Ward = old preterite of werden.'), ('« Der König ward alt und müde » se dit en allemand d’aujourd’hui : le roi devint vieux et las.', '“Der König ward alt und müde” in present-day German: the king grew old and weary.')),
        FB(CHOOSE, '„Des Müllers Tochter“ heißt in heutigem Deutsch: die Tochter ＿.', ['des Müllers', 'dem Müller', 'der Müller'], 'des Müllers', ('Génitif antéposé : il passe après le nom.', 'Preposed genitive: it moves after the noun.'), ('« Des Müllers Tochter » se dit en allemand d’aujourd’hui : la fille du meunier.', '“Des Müllers Tochter” in present-day German: the miller’s daughter.')),
        FB(COMPLETE, 'Sie verbarg ihr ＿ hinter einem Schleier.', ['Antlitz', 'Gemach', 'Haupt'], 'Antlitz', ('Le visage : das Antlitz.', 'The countenance: das Antlitz.'), ('Elle dissimulait son visage derrière un voile.', 'She hid her countenance behind a veil.')),
        TF('Der Jüngling trat alsbald in das Gemach.', ('Le jeune homme attendit longtemps avant d’entrer.', 'The youth waited a long time before entering.'), FAUX, ('Alsbald = aussitôt.', 'Alsbald = at once.')),
      ]),
    L('de-genitiv-gehoben', ('Le génitif soutenu', 'The formal genitive'), ('Employer les verbes, adjectifs et locutions qui régissent le génitif.', 'Use the verbs, adjectives and phrases that govern the genitive.'), 9, [
        ('Verbes au génitif (soutenus) : sich einer Sache bedienen (se servir de), bedürfen (avoir besoin de), sich enthalten (s’abstenir de), sich erfreuen (jouir de), gedenken (commémorer), jemanden einer Sache bezichtigen / beschuldigen (accuser de).', 'Verbs with the genitive (formal): sich einer Sache bedienen (to make use of), bedürfen (to require), sich enthalten (to refrain from), sich erfreuen (to enjoy), gedenken (to commemorate), jemanden einer Sache bezichtigen / beschuldigen (to accuse of).'),
        ('Adjectifs au génitif : sich einer Sache bewusst sein (être conscient de), mächtig (maître de), würdig (digne de), überdrüssig (las de), gewiss (certain de), fähig. Er ist des Lateinischen mächtig. Sie ist sich der Gefahr bewusst.', 'Adjectives with the genitive: sich einer Sache bewusst sein (to be aware of), mächtig (in command of), würdig (worthy of), überdrüssig (weary of), gewiss (certain of), fähig. Er ist des Lateinischen mächtig. Sie ist sich der Gefahr bewusst.'),
        ('Génitifs adverbiaux figés : eines Tages (un jour), eines Abends, meines Erachtens (à mon avis), meines Wissens (à ma connaissance), guten Mutes (plein d’entrain), schweren Herzens (le cœur lourd), des Öfteren (à maintes reprises), letzten Endes (en fin de compte).', 'Fixed adverbial genitives: eines Tages (one day), eines Abends, meines Erachtens (in my opinion), meines Wissens (to my knowledge), guten Mutes (in good spirits), schweren Herzens (with a heavy heart), des Öfteren (frequently), letzten Endes (in the end).'),
      ], [
        DG('sich-bedienen', 'sich einer Sache bedienen', ('se servir de (génitif)', 'to make use of (genitive)')),
        DG('beduerfen', 'einer Sache bedürfen', ('avoir besoin de, requérir (génitif)', 'to require (genitive)')),
        DG('sich-bewusst', 'sich einer Sache bewusst sein', ('être conscient de (génitif)', 'to be aware of (genitive)')),
        DG('maechtig-gen', 'einer Sprache mächtig sein', ('maîtriser une langue (génitif)', 'to have command of a language (genitive)')),
        DG('ueberdruessig', 'einer Sache überdrüssig sein', ('être las de (génitif)', 'to be weary of (genitive)')),
        DG('meines-wissens', 'meines Wissens', ('à ma connaissance', 'to my knowledge')),
        DG('schweren-herzens', 'schweren Herzens', ('le cœur lourd, à contrecœur', 'with a heavy heart')),
        DG('letzten-endes', 'letzten Endes', ('en fin de compte', 'in the end, ultimately')),
        DG('des-oefteren', 'des Öfteren', ('à maintes reprises', 'frequently, on several occasions')),
      ], [
        x('Der Archivarius bediente sich einer Schrift, deren niemand in Dresden mächtig war.', 'L’archiviste se servait d’une écriture que personne à Dresde ne maîtrisait.', 'The archivist made use of a script that nobody in Dresden had command of.'),
        x('Anselmus war sich der Gefahr nicht bewusst und ging guten Mutes ans Werk.', 'Anselme n’avait pas conscience du danger et se mit à l’ouvrage plein d’entrain.', 'Anselmus was not aware of the danger and set to work in good spirits.'),
      ], [
        FB(CHOOSE, 'Diese Arbeit bedarf ＿.', ['großer Geduld', 'große Geduld', 'großen Geduld'], 'großer Geduld', ('Bedürfen + génitif : großer Geduld.', 'Bedürfen + genitive: großer Geduld.'), ('Ce travail exige une grande patience.', 'This work requires great patience.')),
        FB(CHOOSE, 'Sie ist sich ＿ durchaus bewusst.', ['ihrer Verantwortung', 'ihre Verantwortung', 'ihrer Verantwortungen an'], 'ihrer Verantwortung', ('Sich einer Sache (génitif) bewusst sein.', 'Sich einer Sache (genitive) bewusst sein.'), ('Elle a parfaitement conscience de sa responsabilité.', 'She is fully aware of her responsibility.')),
        FB(CHOOSE, '＿ Herzens verließ er seine Heimatstadt.', ['Schweren', 'Schwerem', 'Schweres'], 'Schweren', ('Génitif figé : schweren Herzens.', 'Fixed genitive: schweren Herzens.'), ('C’est le cœur lourd qu’il quitta sa ville natale.', 'With a heavy heart he left his home town.')),
        TF('Meines Wissens ist das Museum montags geschlossen.', ('La personne en est absolument certaine.', 'The speaker is absolutely certain.'), FAUX, ('Meines Wissens = à ma connaissance : une réserve.', 'Meines Wissens = to my knowledge: a reservation.')),
      ]),
  ]),
  CH('goethec2-w7-c2', ('Lire entre les lignes', 'Reading between the lines'), [
    L('de-textanalyse', ('Analyser un texte littéraire', 'Analysing a literary text'), ('Parler du narrateur, des motifs et des procédés d’un récit.', 'Talk about the narrator, motifs and devices of a story.'), 8, [
        ('Le récit : der Erzähler (le narrateur), die Erzählperspektive (le point de vue), die Handlung (l’intrigue), der Schauplatz (le lieu de l’action), die Figur (le personnage), der Wendepunkt (le tournant), die Rahmenhandlung (le récit-cadre).', 'The narrative: der Erzähler (the narrator), die Erzählperspektive (the point of view), die Handlung (the plot), der Schauplatz (the setting), die Figur (the character), der Wendepunkt (the turning point), die Rahmenhandlung (the frame story).'),
        ('Les procédés : das Motiv (le motif), das Leitmotiv, das Sinnbild (le symbole), die Ironie, die Anspielung (l’allusion), die Vorausdeutung (l’annonce, la prolepse), mehrdeutig, verfremden (rendre étrange).', 'Devices: das Motiv (the motif), das Leitmotiv, das Sinnbild (the symbol), die Ironie, die Anspielung (the allusion), die Vorausdeutung (foreshadowing), mehrdeutig, verfremden (to make strange).'),
        ('Formuler une interprétation : Der Text lässt offen, ob… Das Motiv des Auges zieht sich durch die ganze Erzählung. Dies lässt sich als Kritik an… deuten. Der Erzähler wahrt Distanz zu seiner Figur.', 'Wording an interpretation: Der Text lässt offen, ob… Das Motiv des Auges zieht sich durch die ganze Erzählung. Dies lässt sich als Kritik an… deuten. Der Erzähler wahrt Distanz zu seiner Figur.'),
      ], [
        D('erzaehler', 'der Erzähler', ('le narrateur', 'the narrator')),
        D('handlung', 'die Handlung', ('l’intrigue, l’action', 'the plot')),
        D('schauplatz', 'der Schauplatz', ('le lieu de l’action', 'the setting')),
        D('wendepunkt', 'der Wendepunkt', ('le tournant', 'the turning point')),
        D('sinnbild', 'das Sinnbild', ('le symbole, l’emblème', 'the symbol, the emblem')),
        D('anspielung', 'die Anspielung', ('l’allusion', 'the allusion')),
        D('vorausdeutung', 'die Vorausdeutung', ('l’annonce, la prolepse', 'foreshadowing')),
        D('offenlassen', 'offenlassen', ('laisser en suspens', 'to leave open')),
        D('sich-ziehen-durch', 'sich ziehen durch', ('traverser (tout un texte)', 'to run through')),
      ], [
        x('Der Erzähler lässt offen, ob Anselmus die Schlangen wirklich sah oder nur träumte.', 'Le narrateur laisse en suspens la question de savoir si Anselme a vraiment vu les serpents ou s’il a seulement rêvé.', 'The narrator leaves open whether Anselmus really saw the snakes or only dreamed.'),
        x('Das Motiv des Kristalls zieht sich als Sinnbild der Gefangenschaft durch das ganze Märchen.', 'Le motif du cristal, symbole de la captivité, traverse tout le conte.', 'The motif of the crystal runs through the whole tale as a symbol of captivity.'),
      ], [
        FB(COMPLETE, 'Dresden ist der ＿ der Erzählung.', ['Schauplatz', 'Erzähler', 'Wendepunkt'], 'Schauplatz', ('Le lieu de l’action : der Schauplatz.', 'The setting: der Schauplatz.'), ('Dresde est le lieu de l’action du récit.', 'Dresden is the setting of the story.')),
        FB(COMPLETE, 'Der Tintenfleck ist der ＿: Von da an geht alles schief.', ['Wendepunkt', 'Schauplatz', 'Erzähler'], 'Wendepunkt', ('Le tournant : der Wendepunkt.', 'The turning point: der Wendepunkt.'), ('La tache d’encre est le tournant : à partir de là, tout va de travers.', 'The ink blot is the turning point: from then on everything goes wrong.')),
        TF('Das Ende des Romans bleibt offen.', ('Le roman se termine par une conclusion claire.', 'The novel ends with a clear conclusion.'), FAUX, ('Offen bleiben = rester en suspens.', 'Offen bleiben = to remain open.')),
        DC(ANSWER, [('Dozentin', 'Wie deuten Sie die Schlange im Holunderbusch?')], ('En séminaire, on te demande d’interpréter le serpent (propose : un symbole de la poésie).', 'In a seminar, you are asked to interpret the snake (suggest: a symbol of poetry).'), ['Sie lässt sich als Sinnbild der Poesie deuten.', 'Sie lässt als Sinnbild der Poesie gedeutet.', 'Sie zieht sich als Schauplatz der Poesie offen.'], 'Sie lässt sich als Sinnbild der Poesie deuten.', ('Sich deuten lassen als.', 'Sich deuten lassen als.')),
      ]),
  ])])

# ═════════════════════════ 8 : La rhétorique, l'ironie et la litote, l'art du discours ═════════════════════════
W8 = WORLD('goethec2-w8', ('Le concours de Maître Hans Sachs', 'Master Hans Sachs’s contest'), REGION,
  ('Reconnaître et employer les figures de rhétorique, manier l’ironie et la litote, construire un discours.', 'Recognise and use rhetorical figures, handle irony and understatement, build a speech.'),
  (('Maître Hans Sachs', 'Master Hans Sachs'), '❁', ('À Nuremberg, le cordonnier-poète préside le concours des maîtres chanteurs, marteau à la main : un coup par faute. Maître Hans Sachs connaît toutes les règles, et sait quand les enfreindre. Montre-lui que toi aussi.', 'In Nuremberg, the cobbler-poet presides over the mastersingers’ contest, hammer in hand: one stroke per mistake. Master Hans Sachs knows every rule, and knows when to break them. Show him that you do too.')),
  [CH('goethec2-w8-c1', ('Les règles de l’art', 'The rules of the art'), [
    L('de-stilmittel', ('Les figures de rhétorique', 'Rhetorical figures'), ('Nommer une figure et en dire l’effet.', 'Name a figure and say what it does.'), 9, [
        ('Répétition et construction : die Anapher (même mot en tête : Wir fordern… Wir fordern…), der Parallelismus, die Antithese (opposition : Heiß geliebt und kalt getrunken), die Klimax (gradation : Er kam, sah und siegte), die Aufzählung.', 'Repetition and structure: die Anapher (same word at the start: Wir fordern… Wir fordern…), der Parallelismus, die Antithese (contrast: Heiß geliebt und kalt getrunken), die Klimax (climax: Er kam, sah und siegte), die Aufzählung.'),
        ('Image et son : die Metapher, der Vergleich (avec wie), die Personifikation (Die Sonne lacht), die Alliteration (Milch macht müde Männer munter), die Hyperbel (Ich habe es dir tausendmal gesagt), das Wortspiel (le jeu de mots).', 'Image and sound: die Metapher, der Vergleich (with wie), die Personifikation (Die Sonne lacht), die Alliteration (Milch macht müde Männer munter), die Hyperbel (Ich habe es dir tausendmal gesagt), das Wortspiel (the pun).'),
        ('Adresse au public : die rhetorische Frage (Wer will das schon?), die Ellipse (Je früher, desto besser), der Appell, die Anrede. Dire l’effet : veranschaulichen (illustrer), hervorheben, zuspitzen (aiguiser), einprägsam (marquant).', 'Addressing the audience: die rhetorische Frage (Wer will das schon?), die Ellipse (Je früher, desto besser), der Appell, die Anrede. Stating the effect: veranschaulichen (to illustrate), hervorheben, zuspitzen (to sharpen), einprägsam (memorable).'),
      ], [
        D('anapher', 'die Anapher', ('l’anaphore', 'anaphora')),
        D('antithese', 'die Antithese', ('l’antithèse', 'antithesis')),
        D('klimax', 'die Klimax', ('la gradation', 'climax (rhetorical)')),
        D('rhetorische-frage', 'die rhetorische Frage', ('la question rhétorique', 'the rhetorical question')),
        D('alliteration', 'die Alliteration', ('l’allitération', 'alliteration')),
        D('wortspiel', 'das Wortspiel', ('le jeu de mots', 'the pun, the play on words')),
        D('veranschaulichen', 'veranschaulichen', ('illustrer, rendre concret', 'to illustrate')),
        D('zuspitzen', 'zuspitzen', ('aiguiser, pousser à l’extrême', 'to sharpen, to bring to a head')),
        D('einpraegsam', 'einprägsam', ('marquant, facile à retenir', 'memorable, catchy')),
      ], [
        x('„Verachtet mir die Meister nicht!“ Mit diesem Appell schließt Hans Sachs seine Rede.', '« Ne méprisez pas les maîtres ! » C’est par cet appel que Hans Sachs conclut son discours.', '“Do not scorn the masters!” With this appeal Hans Sachs closes his speech.'),
        x('Die Alliteration macht den Vers einprägsam, die Antithese spitzt den Gedanken zu.', 'L’allitération rend le vers marquant, l’antithèse aiguise la pensée.', 'The alliteration makes the line memorable; the antithesis sharpens the thought.'),
      ], [
        FB(CHOOSE, '„Er kam, sah und siegte“ ist ein Beispiel für eine ＿.', ['Klimax', 'Alliteration', 'Antithese'], 'Klimax', ('Gradation en trois temps.', 'A three-step climax.'), ('« Il vint, vit et vainquit » est un exemple de gradation.', '“He came, saw and conquered” is an example of a climax.')),
        FB(CHOOSE, '„Wer möchte schon für immer arbeiten?“ ist eine ＿ Frage.', ['rhetorische', 'indirekte', 'offene'], 'rhetorische', ('Une question qui n’attend pas de réponse.', 'A question that expects no answer.'), ('« Qui voudrait travailler éternellement ? » est une question rhétorique.', '“Who would want to work for ever?” is a rhetorical question.')),
        FB(CHOOSE, '„Wir wollen Frieden. Wir wollen Freiheit. Wir wollen Gerechtigkeit.“ Diese Wiederholung am Satzanfang heißt ＿.', ['Anapher', 'Hyperbel', 'Wortspiel'], 'Anapher', ('Même début répété : anaphore.', 'Same opening repeated: anaphora.'), ('« Nous voulons la paix. Nous voulons la liberté. Nous voulons la justice. » Cette répétition en début de phrase s’appelle une anaphore.', '“We want peace. We want freedom. We want justice.” This repetition at the start of the sentence is called anaphora.')),
        TF('Ein Beispiel veranschaulicht einen abstrakten Gedanken.', ('Un exemple rend une idée plus concrète.', 'An example makes an idea more concrete.'), VRAI, ('Veranschaulichen = rendre concret, illustrer.', 'Veranschaulichen = to make concrete, to illustrate.')),
      ]),
    L('de-ironie', ('L’ironie et la litote', 'Irony and understatement'), ('Comprendre ce qui est dit à demi-mot et le manier soi-même.', 'Understand what is said by implication and use it yourself.'), 9, [
        ('Litote (dire moins pour faire entendre plus) : nicht schlecht (très bien), nicht gerade billig (cher), nicht ohne (qui n’est pas rien), kein Unbekannter (quelqu’un de connu), nicht unbegabt (plutôt doué), das ist nicht von der Hand zu weisen (on ne peut pas l’écarter).', 'Understatement (saying less to imply more): nicht schlecht (very good), nicht gerade billig (expensive), nicht ohne (not to be sniffed at), kein Unbekannter (someone well known), nicht unbegabt (rather gifted), das ist nicht von der Hand zu weisen (it cannot be dismissed).'),
        ('Ironie : dire le contraire de ce qu’on pense, avec des marqueurs : Na toll! Das hast du ja fein gemacht. Schöne Bescherung! (quel gâchis !) Das fehlte gerade noch (il ne manquait plus que ça). Du bist mir ja ein Held!', 'Irony: saying the opposite of what one thinks, with markers: Na toll! Das hast du ja fein gemacht. Schöne Bescherung! (what a mess!) Das fehlte gerade noch (that is all we needed). Du bist mir ja ein Held!'),
        ('Euphémisme et réserve : entschlafen (s’éteindre, pour mourir), freisetzen (libérer, pour licencier), suboptimal, gewöhnungsbedürftig (qui demande un temps d’adaptation), ausbaufähig (perfectible), eigenwillig (très personnel), sozusagen, gewissermaßen (en quelque sorte).', 'Euphemism and reserve: entschlafen (to pass away), freisetzen (to release, for dismissing), suboptimal, gewöhnungsbedürftig (takes some getting used to), ausbaufähig (leaves room for improvement), eigenwillig (highly individual), sozusagen, gewissermaßen (so to speak).'),
      ], [
        DG('litotes', 'nicht schlecht / nicht gerade billig', ('litote : dire moins pour faire entendre plus', 'understatement: saying less to imply more')),
        DG('nicht-ohne', 'Das ist nicht ohne.', ('Ce n’est pas rien.', 'That is not to be sniffed at.')),
        DG('nicht-von-der-hand', 'Das ist nicht von der Hand zu weisen.', ('On ne peut pas l’écarter d’un revers de main.', 'That cannot be dismissed.')),
        DG('das-fehlte-noch', 'Das fehlte gerade noch!', ('Il ne manquait plus que ça !', 'That is all we needed!')),
        D('schoene-bescherung', 'Schöne Bescherung!', ('Quel gâchis ! Nous voilà bien !', 'What a mess!')),
        D('gewoehnungsbeduerftig', 'gewöhnungsbedürftig', ('qui demande un temps d’adaptation', 'takes some getting used to')),
        D('ausbaufaehig', 'ausbaufähig', ('perfectible', 'with room for improvement')),
        D('eigenwillig', 'eigenwillig', ('très personnel, original ; obstiné', 'highly individual; headstrong')),
        D('gewissermassen', 'gewissermaßen', ('en quelque sorte', 'so to speak, as it were')),
      ], [
        x('„Ihr Lied ist … eigenwillig“, sagte Sachs, und jeder im Saal verstand, was er meinte.', '« Votre chant est… très personnel », dit Sachs, et chacun dans la salle comprit ce qu’il voulait dire.', '“Your song is… highly individual,” said Sachs, and everyone in the hall understood what he meant.'),
        x('Der junge Ritter war kein Unbekannter mehr: Sein Preislied war nicht ohne.', 'Le jeune chevalier n’était plus un inconnu : son chant de concours n’était pas rien.', 'The young knight was no longer unknown: his prize song was not to be sniffed at.'),
      ], [
        TF('„Das Hotel war nicht gerade billig.“', ('L’hôtel était bon marché.', 'The hotel was cheap.'), FAUX, ('Litote : nicht gerade billig = cher.', 'Understatement: nicht gerade billig = expensive.')),
        TF('„Na toll, jetzt ist auch noch der Akku leer!“', ('La personne est contente.', 'The speaker is pleased.'), FAUX, ('Ironie : Na toll! exprime l’agacement.', 'Irony: Na toll! expresses annoyance.')),
        FB(COMPLETE, 'Dein Entwurf ist ein guter Anfang, aber noch ＿.', ['ausbaufähig', 'einprägsam', 'rechtskräftig'], 'ausbaufähig', ('Perfectible : ausbaufähig.', 'With room for improvement: ausbaufähig.'), ('Ton projet est un bon début, mais encore perfectible.', 'Your draft is a good start but still leaves room for improvement.')),
        DC(ANSWER, [('Gastgeber', 'Wie finden Sie die neue Farbe im Wohnzimmer? Neongrün!')], ('Ton hôte te montre son salon vert fluo (réponds avec tact, sans mentir).', 'Your host shows you his neon-green living room (answer tactfully, without lying).'), ['Sagen wir: Sie ist gewöhnungsbedürftig.', 'Sagen wir: Sie ist rechtskräftig.', 'Sagen wir: Sie ist nicht von der Hand ohne.'], 'Sagen wir: Sie ist gewöhnungsbedürftig.', ('Réserve polie : gewöhnungsbedürftig.', 'Polite reserve: gewöhnungsbedürftig.')),
      ]),
  ]),
  CH('goethec2-w8-c2', ('Le chant du maître', 'The master’s song'), [
    L('de-rede', ('Construire un discours', 'Building a speech'), ('Ouvrir, conduire et conclure une prise de parole devant un public.', 'Open, lead and close a speech before an audience.'), 8, [
        ('Ouvrir : Es ist mir eine Ehre, heute vor Ihnen zu sprechen. Lassen Sie mich mit einer Frage beginnen. Annoncer : Ich werde zunächst… , sodann… und abschließend… Mein Anliegen ist es, … (mon propos est de…).', 'Opening: Es ist mir eine Ehre, heute vor Ihnen zu sprechen. Lassen Sie mich mit einer Frage beginnen. Announcing: Ich werde zunächst… , sodann… und abschließend… Mein Anliegen ist es, … (my concern is to…).'),
        ('Conduire : Damit komme ich zum Kern der Sache. Erlauben Sie mir einen kurzen Exkurs. Um es auf den Punkt zu bringen (pour aller à l’essentiel). Wohlgemerkt (notez bien). Ich darf daran erinnern, dass…', 'Leading: Damit komme ich zum Kern der Sache. Erlauben Sie mir einen kurzen Exkurs. Um es auf den Punkt zu bringen (to get to the point). Wohlgemerkt (mind you). Ich darf daran erinnern, dass…'),
        ('Conclure : Lassen Sie mich zusammenfassen. Ich komme zum Schluss. Ich plädiere dafür, dass… (je plaide pour que). Würdigen : jemanden würdigen (rendre hommage à), jemandem Anerkennung zollen. Ich danke Ihnen für Ihre Aufmerksamkeit.', 'Closing: Lassen Sie mich zusammenfassen. Ich komme zum Schluss. Ich plädiere dafür, dass… (I plead for). Paying tribute: jemanden würdigen (to pay tribute to), jemandem Anerkennung zollen. Ich danke Ihnen für Ihre Aufmerksamkeit.'),
      ], [
        DG('es-ist-mir-eine-ehre', 'Es ist mir eine Ehre, …', ('C’est un honneur pour moi de…', 'It is an honour for me to…')),
        DG('auf-den-punkt', 'um es auf den Punkt zu bringen', ('pour aller à l’essentiel', 'to get to the point')),
        DG('wohlgemerkt', 'wohlgemerkt', ('notez bien, soit dit en passant', 'mind you')),
        DG('plaedieren', 'Ich plädiere dafür, dass …', ('Je plaide pour que…', 'I plead for…')),
        D('anliegen', 'das Anliegen', ('la préoccupation, la requête', 'the concern, the request')),
        D('kern-der-sache', 'der Kern der Sache', ('le cœur du sujet', 'the heart of the matter')),
        D('exkurs', 'der Exkurs', ('la digression', 'the digression')),
        D('wuerdigen', 'würdigen', ('rendre hommage à, apprécier à sa juste valeur', 'to pay tribute to, to appreciate')),
        D('anerkennung-zollen', 'jemandem Anerkennung zollen', ('témoigner sa reconnaissance à quelqu’un', 'to pay someone due recognition')),
      ], [
        x('Um es auf den Punkt zu bringen: Wer die Regeln kennt, darf sie auch brechen.', 'Pour aller à l’essentiel : qui connaît les règles a aussi le droit de les enfreindre.', 'To get to the point: whoever knows the rules may also break them.'),
        x('Ich plädiere dafür, das Neue zu wagen, ohne die alten Meister zu vergessen.', 'Je plaide pour que l’on ose la nouveauté sans oublier les anciens maîtres.', 'I plead for daring the new without forgetting the old masters.'),
      ], [
        FB(CHOOSE, 'Um es auf den Punkt zu ＿: Wir brauchen mehr Zeit.', ['bringen', 'kommen', 'stellen'], 'bringen', ('Auf den Punkt bringen.', 'Auf den Punkt bringen.'), ('Pour aller à l’essentiel : il nous faut plus de temps.', 'To get to the point: we need more time.')),
        FB(CHOOSE, 'Ich plädiere ＿, die Entscheidung zu vertagen.', ['dafür', 'darauf', 'daran'], 'dafür', ('Plädieren für → dafür.', 'Plädieren für → dafür.'), ('Je plaide pour que la décision soit reportée.', 'I plead for postponing the decision.')),
        FB(COMPLETE, 'In ihrer Rede ＿ die Präsidentin die Arbeit der Freiwilligen.', ['würdigte', 'verdrängte', 'umging'], 'würdigte', ('Rendre hommage : würdigen.', 'To pay tribute: würdigen.'), ('Dans son discours, la présidente a rendu hommage au travail des bénévoles.', 'In her speech, the president paid tribute to the volunteers’ work.')),
        DC(ANSWER, [('Moderator', 'Sie haben das Wort. Womit möchten Sie beginnen?')], ('On te donne la parole devant un public (ouvre ton discours avec élégance).', 'You are given the floor before an audience (open your speech gracefully).'), ['Es ist mir eine Ehre, heute vor Ihnen zu sprechen.', 'Es ist mich eine Ehre, heute vor Ihnen sprechen.', 'Es ist mir ein Exkurs, heute vor Sie zu würdigen.'], 'Es ist mir eine Ehre, heute vor Ihnen zu sprechen.', ('Es ist mir eine Ehre, … zu + infinitif.', 'Es ist mir eine Ehre, … zu + infinitive.')),
      ]),
  ])])

write_level('GOETHEC2', ('Goethe C2 : la porte des maîtres', 'Goethe C2: the masters’ gate'), REGION, 'Berlin of the masters', 45,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('GOETHEC2', REGION, ('Simulation Goethe C2 : le Grand Diplôme', 'Goethe C2 simulation: the Great Diploma'), 'Lesen, Hören et Schreiben (l’oral, Sprechen, n’est pas évalué)', 'Lesen, Hören and Schreiben (the speaking test, Sprechen, is not assessed)', modules=True)])
