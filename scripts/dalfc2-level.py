# Niveau DALF C2 (français, CECRL C2) : « La Bibliothèque de minuit ». Paris, XIXe siècle : le Cabinet des fées est resté inachevé,
# et sa suite s'écrit la nuit, chez les romantiques. Huit gardiens tiennent chacun un chapitre : Trilby (Nodier), la Cafetière
# (Gautier), la Vénus d'Ille (Mérimée), le Homard que Nerval promenait, dit-on, au Palais-Royal, la Fée aux gros yeux (Sand), la
# Stryge de Notre-Dame, le Fantôme de l'Opéra (Leroux) et la Lune de Méliès. Mode histoire : gen-story.py.
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/dalfc2-level.py   (réécrit content/dalfc2/dalfc2.json)
from fr_common import *

REGION = 'Paris romantique'

# ═════════════════════════ 1 : l'Arsenal — voix, temps, figures ═════════════════════════
W1 = WORLD('dalfc2-w1', ('Trilby au salon de l’Arsenal', 'Trilby at the Arsenal salon'), REGION,
  ('Entendre la voix d’un personnage dans le récit, sentir la valeur des temps et nommer les figures de style.', 'Hear a character’s voice inside the narration, sense the value of tenses and name figures of speech.'),
  (('Trilby le Lutin', 'Trilby the Goblin'), '∂', ('Trilby, lutin du foyer venu d’Écosse, s’est installé dans la cheminée de Charles Nodier, à la bibliothèque de l’Arsenal. Il souffle ses pensées dans la voix des autres : devine qui parle.', 'Trilby, a hearth goblin from Scotland, has moved into Charles Nodier’s fireplace at the Arsenal library. He whispers his thoughts into other people’s voices: guess who is speaking.')),
  [CH('dalfc2-w1-c1', ('Des voix dans la cheminée', 'Voices in the chimney'), [
    LESSON('fr-indirect-libre', ('Que lui voulait-on ? Le discours indirect libre', 'Que lui voulait-on? Free indirect speech'), ('Repérer les pensées d’un personnage glissées dans le récit.', 'Spot a character’s thoughts slipped into the narration.'), 11, [
        'Compare three ways to report a thought. Direct: Il se dit : « Je partirai demain. » Indirect: Il se dit qu’il partirait le lendemain. Free indirect: Il partirait demain. Assez de mensonges !',
        'Free indirect speech drops the introducing verb and the que, but keeps the third person and the past tenses of narration. What gives it away is the voice: exclamations, questions, spoken words, and markers such as demain or ici.',
        'Flaubert and Zola use it constantly. In an exam, always ask who is thinking this: the narrator, or the character? Many readers mistake a character’s prejudice for the author’s opinion.',
      ], [
        F('indirect-libre', 'le discours indirect libre', 'free indirect speech'),
        F('le-narrateur', 'le narrateur / la narratrice', 'the narrator'),
        F('monologue-interieur', 'le monologue intérieur', 'the interior monologue'),
        F('for-interieur', 'dans son for intérieur', 'deep down, in one’s heart of hearts'),
        F('se-raviser', 'se raviser', 'to think better of it'),
        F('songer-a', 'songer à', 'to think of, to contemplate (doing)'),
        F('ruminer', 'ruminer', 'to brood over'),
        F('preter-a', 'prêter une intention à', 'to ascribe an intention to'),
        F('a-son-insu', 'à son insu', 'without his / her knowing'),
      ], [
        x('Elle relut la lettre. Comment osait-il ? Elle ne répondrait pas, ah non !', 'She read the letter again. How dare he? She would not reply, oh no!'),
        x('Dans son for intérieur, il savait qu’elle avait raison.', 'Deep down, he knew she was right.'),
      ], [
        fill('Which sentence continues in free indirect speech?', 'Marc regarda sa montre. ＿', ['Encore en retard ! Elle ne changerait donc jamais.', 'Il pensa qu’elle était encore en retard.', '« Elle est encore en retard », pensa-t-il.'], 'No introducing verb and no quotation marks, but we hear Marc’s own exasperation.', 'Marc looked at his watch. Late again! So she would never change.'),
        tf('Le directeur sourit. Ces ouvriers étaient décidément de grands enfants.', 'We can be sure that the author looks down on the workers.', False, 'The second sentence is most likely the director’s thought in free indirect speech, not the author’s view.'),
        fill(COMPLETE, 'On l’avait filmée à son ＿.', ['insu', 'issue', 'intention'], 'À son insu = without her knowing. À son intention would mean “for her”.', 'She had been filmed without her knowledge.'),
        fill(COMPLETE, 'Il allait sonner, puis il se ＿ et redescendit l’escalier.', ['ravisa', 'ravit', 'raviva'], 'Se raviser = to change one’s mind. Raviver is to revive, ravir to delight.', 'He was about to ring, then thought better of it and went back down the stairs.'),
      ]),
    LESSON('fr-valeurs-temps', ('Le lendemain, il mourait : la valeur des temps', 'Le lendemain, il mourait: the value of tenses'), ('Comprendre pourquoi un auteur choisit un temps inattendu.', 'Understand why an author picks an unexpected tense.'), 11, [
        'Le présent de narration brings a past event before our eyes: En 1830, Paris se soulève. Le futur historique looks ahead from a point in the past: Il ne reverra jamais son pays.',
        'L’imparfait narratif (or “de rupture”) reports a single, dated event as if it were still unfolding: Trois jours plus tard, elle quittait la France. Newspapers love it for its dramatic effect.',
        'L’imparfait can also soften a request (Je voulais vous demander…) and, after si, launch a suggestion: Si on sortait ? With a near miss, it replaces the past conditional: Une minute de plus et le train partait.',
      ], [
        F('present-narration', 'le présent de narration', 'the historic present'),
        F('imparfait-narratif', 'l’imparfait narratif', 'the narrative imperfect'),
        F('la-valeur', 'la valeur', 'the value, the function'),
        F('le-recul-historique', 'avec le recul', 'with hindsight'),
        F('l-instantane', 'l’instantané', 'the snapshot'),
        F('se-soulever', 'se soulever', 'to rise up, to revolt'),
        F('au-lendemain-de', 'au lendemain de', 'in the aftermath of'),
        F('le-denouement', 'le dénouement', 'the outcome of a story'),
        F('tenir-en-haleine', 'tenir en haleine', 'to keep in suspense'),
      ], [
        x('Une minute de plus et la bibliothèque brûlait.', 'One more minute and the library would have burned down.'),
        x('En 1824, Nodier s’installe à l’Arsenal ; il y restera vingt ans.', 'In 1824, Nodier moved into the Arsenal; he was to stay there for twenty years.'),
      ], [
        tf('Un pas de plus et il tombait.', 'He fell.', False, 'The imperfect stands for the past conditional: he would have fallen, but he did not.'),
        fill('Choose the narrative imperfect.', 'Elle prit sa décision en mars ; six semaines plus tard, elle ＿ à Dakar.', ['débarquait', 'débarquerait', 'débarque'], 'A single dated event told in the imperfect for dramatic effect. The conditional would present it as still to come.', 'She made up her mind in March; six weeks later she was landing in Dakar.'),
        fill(COMPLETE, 'Le romancier nous tient en ＿ jusqu’à la dernière ligne.', ['haleine', 'laine', 'attente'], 'Tenir en haleine (literally: in breath) = to keep in suspense.', 'The novelist keeps us in suspense until the last line.'),
        fill(COMPLETE, 'Avec le ＿, je me dis que cet échec fut une chance.', ['recul', 'retard', 'reculement'], 'Avec le recul = with hindsight.', 'With hindsight, I tell myself that failure was a stroke of luck.'),
      ]),
  ]),
  CH('dalfc2-w1-c2', ('Le grenier des figures', 'The attic of figures'), [
    LESSON('fr-figures', ('Une obscure clarté : les figures de style', 'Une obscure clarté: figures of speech'), ('Nommer un procédé et dire l’effet qu’il produit.', 'Name a device and say what effect it has.'), 11, [
        'Figures of resemblance: la métaphore (no comme), la métaphore filée (carried on over several words), la personnification. Figures of replacement: la métonymie names a thing by something linked to it: boire un verre, l’Élysée a répondu.',
        'Figures of opposition: l’oxymore joins two contradictory words (cette obscure clarté, Corneille); le chiasme crosses them (Il faut manger pour vivre, et non vivre pour manger, Molière).',
        'Figures of insistence: l’anaphore repeats the opening words of a sentence; la gradation climbs step by step. Naming the figure earns little: say what it does. L’anaphore martèle, l’oxymore trouble, la gradation emporte.',
      ], [
        F('metaphore-filee', 'la métaphore filée', 'the extended metaphor'),
        F('la-metonymie', 'la métonymie', 'naming something by what it is linked to'),
        F('l-oxymore', 'l’oxymore', 'the oxymoron'),
        F('le-chiasme', 'le chiasme', 'the criss-cross pattern (A B B A)'),
        F('l-anaphore', 'l’anaphore', 'repetition at the start of sentences'),
        F('la-gradation', 'la gradation', 'the build-up of ever stronger words'),
        F('le-procede', 'le procédé', 'the (literary) device'),
        F('la-clarte', 'la clarté', 'clarity, brightness'),
        F('conferer', 'conférer', 'to lend, to confer (a quality)'),
      ], [
        x('« Un silence assourdissant » est un oxymore.', '“A deafening silence” is an oxymoron.'),
        x('L’anaphore confère au discours la force d’une prière.', 'The repetition gives the speech the force of a prayer.'),
      ], [
        fill('Name the figure.', '« Je vins, je vis, je vainquis, je régnai » : c’est une ＿.', ['gradation', 'métonymie', 'litote'], 'Each verb goes one step further than the last.', '“I came, I saw, I conquered, I reigned” is a build-up.'),
        fill('Name the figure.', '« Matignon refuse de commenter » : le lieu désigne le Premier ministre, c’est une ＿.', ['métonymie', 'gradation', 'hyperbole'], 'The place stands for the person who works there.', '“Matignon declines to comment”: the place stands for the Prime Minister.'),
        fill('Find the oxymoron.', 'Il régnait dans la salle un ＿.', ['tumulte silencieux', 'silence profond', 'bruit infernal'], 'Tumulte and silencieux contradict each other.', 'A silent uproar reigned in the room.'),
        tf('« Le navire de l’État prend l’eau, et le capitaine cherche encore la barre. »', 'This is an extended metaphor.', True, 'Navire, prendre l’eau, capitaine and barre all belong to the same image.'),
      ]),
  ])])

# ═════════════════════════ 2 : la Cafetière — registres et langues du français ═════════════════════════
W2 = WORLD('dalfc2-w2', ('Le bal de la Cafetière', 'The Coffee Pot’s ball'), REGION,
  ('Passer de l’argot au latin et reconnaître les français du monde.', 'Go from slang to Latin and recognise the many kinds of French around the world.'),
  (('La Cafetière enchantée', 'The Enchanted Coffee Pot'), '∴', ('À onze heures, la Cafetière de Théophile Gautier descend du buffet et invite les fauteuils à danser. Ses invités viennent de partout et parlent tous français, chacun à sa façon : réponds à chacun dans son registre.', 'At eleven o’clock, Théophile Gautier’s Coffee Pot climbs down from the sideboard and asks the armchairs to dance. Her guests come from all over and all speak French, each in their own way: answer each of them in their own register.')),
  [CH('dalfc2-w2-c1', ('Du trottoir au salon', 'From the pavement to the drawing room'), [
    LESSON('fr-argot', ('Chelou, relou, la flemme : argot et verlan', 'Chelou, relou, la flemme: slang and back slang'), ('Comprendre la langue familière sans l’employer à contretemps.', 'Understand casual language without using it at the wrong moment.'), 10, [
        'Verlan swaps the syllables: l’envers becomes verlan, louche becomes chelou, lourd becomes relou, fou becomes ouf, femme becomes meuf. Some words have entered dictionaries; others age within a few years.',
        'Older slang is understood by all generations: le fric (money), la baraque (house), piger (to get it), se planter (to get it wrong), avoir la flemme (can’t be bothered).',
        'At C2 you must understand these words and know when they jar. In an exam essay, use them only in quotation marks, as an example. A sudden drop in register is also a comic device.',
      ], [
        F('le-verlan', 'le verlan', 'back slang'),
        F('l-argot', 'l’argot', 'slang'),
        F('chelou', 'chelou', 'dodgy, weird (slang)'),
        F('relou', 'relou', 'annoying, a pain (slang)'),
        F('le-fric', 'le fric', 'dough, cash (slang)'),
        F('piger', 'piger', 'to get it, to twig (slang)'),
        F('se-planter', 'se planter', 'to mess up, to get it all wrong (casual)'),
        F('avoir-la-flemme', 'avoir la flemme de', 'can’t be bothered to'),
        F('ringard', 'ringard / ringarde', 'uncool, naff'),
      ], [
        x('J’ai la flemme de sortir, il fait un temps chelou.', 'I can’t be bothered to go out, the weather’s weird.'),
        x('Je me suis planté dans mes calculs.', 'I messed up my sums.'),
      ], [
        fill('Turn the verlan back into standard French: relou.', 'Arrête, tu es ＿ avec tes blagues !', ['lourd', 'louche', 'loup'], 'Lourd → relou. Louche gives chelou.', 'Stop it, you’re a pain with your jokes!'),
        tf('Laisse tomber, il a rien pigé.', 'He understood everything.', False, 'Piger = to understand; the ne of the negative is dropped in casual speech.'),
        fill('Choose the neutral equivalent of « le fric ».', 'Cette association manque d’＿.', ['argent', 'pognon', 'oseille'], 'Pognon and oseille are slang too. Only argent suits formal writing.', 'This charity is short of money.'),
        reply('Un collègue', 'Franchement, ton projet, c’est un peu ringard, non ?', 'He finds the idea out of date. Answer in the same casual register.', ['Peut-être, mais au moins ça marche !', 'Je vous saurais gré de préciser votre pensée.', 'Merci, je suis ravi qu’il soit si moderne !'], 'The second reply is far too formal between colleagues who use tu; the third misunderstands ringard.'),
      ]),
    LESSON('fr-francophonie', ('Septante, magasiner, drache : les français du monde', 'Septante, magasiner, drache: French around the world'), ('Reconnaître quelques mots de Belgique, de Suisse, du Québec et d’Afrique.', 'Recognise a few words from Belgium, Switzerland, Quebec and Africa.'), 10, [
        'In Belgium and Switzerland, septante = 70 and nonante = 90. A Belgian drache is a downpour. In Belgium, Switzerland and Quebec, the meals of the day are le déjeuner, le dîner and le souper: midday is dîner.',
        'Quebec French says la fin de semaine (weekend), magasiner (to go shopping), un dépanneur (corner shop; in France, a repairman) and C’est plate ! (It’s boring!).',
        'In West Africa, l’essencerie is the petrol station (Senegal) and s’enjailler, born in Abidjan, means to have fun; the word has since travelled to France. None of these words is a mistake: each belongs to a living norm.',
      ], [
        F('septante', 'septante', 'seventy (Belgium, Switzerland)'),
        F('nonante', 'nonante', 'ninety (Belgium, Switzerland)'),
        F('la-drache', 'la drache', 'the downpour (Belgium)'),
        F('magasiner', 'magasiner', 'to go shopping (Quebec)'),
        F('la-fin-de-semaine', 'la fin de semaine', 'the weekend (Quebec)'),
        F('le-depanneur', 'le dépanneur', 'the corner shop (Quebec)'),
        F('s-enjailler', 's’enjailler', 'to have fun (Ivory Coast)'),
        F('l-essencerie', 'l’essencerie', 'the petrol station (Senegal)'),
        F('le-francophone', 'le francophone / la francophone', 'the French speaker'),
      ], [
        x('Mon grand-père bruxellois a nonante-deux ans.', 'My grandfather from Brussels is ninety-two.'),
        x('On va magasiner en fin de semaine ?', 'Shall we go shopping at the weekend?'),
      ], [
        fill('You are in Montreal.', 'Il n’y a plus de lait : je descends au ＿.', ['dépanneur', 'garagiste', 'souper'], 'In Quebec, le dépanneur is the corner shop.', 'We’re out of milk: I’ll pop down to the corner shop.'),
        tf('« Septante-cinq euros, s’il vous plaît. »', 'It costs 65 euros.', False, 'Septante-cinq = 75.'),
        fill('You are in Brussels.', 'Prends ton parapluie, il va tomber une ＿ !', ['drache', 'essencerie', 'flemme'], 'Une drache is a heavy shower in Belgium.', 'Take your umbrella, it’s going to pour!'),
        reply('Une amie québécoise', 'Viens-tu dîner chez nous demain ? Ma mère sera là.', 'She is inviting you, and you want to know when to arrive.', ['Avec plaisir ! Vers midi ?', 'Avec plaisir ! Vers vingt heures ?', 'Avec plaisir ! Au petit matin ?'], 'In Quebec, le dîner is the midday meal; the evening meal is le souper.'),
      ]),
  ]),
  CH('dalfc2-w2-c2', ('La table des savants', 'The scholars’ table'), [
    LESSON('fr-latin', ('A priori, sine qua non : le latin de tous les jours', 'A priori, sine qua non: everyday Latin'), ('Employer à bon escient les locutions savantes.', 'Use learned phrases appropriately.'), 10, [
        'French keeps many Latin phrases in ordinary use. In speech, a priori simply means “in principle, on the face of it”: A priori, je suis libre. In philosophy, it means “before any experience”.',
        'Sine qua non follows condition: une condition sine qua non. Ad hoc means “made for the purpose”: une commission ad hoc. De facto (in fact) is opposed to de jure (in law).',
        'Use them sparingly and pronounce every letter: a posteriori, grosso modo, in extremis. Etc. already means “and the rest”: write it with a single full stop, never followed by three dots.',
      ], [
        F('a-priori', 'a priori', 'on the face of it'),
        F('a-posteriori', 'a posteriori', 'after the fact'),
        F('de-facto', 'de facto', 'in practice, if not in law'),
        F('in-extremis', 'in extremis', 'at the very last moment'),
        F('sine-qua-non', 'la condition sine qua non', 'the absolute prerequisite'),
        F('ad-hoc', 'ad hoc', 'set up for that specific purpose'),
        F('grosso-modo', 'grosso modo', 'roughly speaking'),
        F('le-statu-quo', 'le statu quo', 'the current state of affairs'),
        F('a-bon-escient', 'à bon escient', 'advisedly, wisely'),
      ], [
        x('Un accord a été trouvé in extremis.', 'An agreement was reached at the eleventh hour.'),
        x('La confiance est la condition sine qua non de toute négociation.', 'Trust is the absolute prerequisite for any negotiation.'),
      ], [
        fill(COMPLETE, 'Nous avons attrapé le dernier train ＿, dix secondes avant le départ.', ['in extremis', 'grosso modo', 'ad hoc'], 'At the very last moment.', 'We caught the last train just in time, ten seconds before it left.'),
        fill(COMPLETE, 'Personne n’ose réformer : on préfère le ＿.', ['statu quo', 'sine qua non', 'de facto'], 'Le statu quo, without an s at the end of statu in French.', 'Nobody dares to bring in reform: they prefer things as they are.'),
        tf('Grosso modo, le trajet dure deux heures.', 'The journey takes exactly two hours.', False, 'Grosso modo = roughly.'),
        fill(COMPLETE, 'Une citation, c’est comme le sel : à employer à bon ＿.', ['escient', 'conscient', 'essence'], 'À bon escient = advisedly, at the right moment.', 'A quotation is like salt: use it wisely.'),
      ]),
  ])])

# ═════════════════════════ 3 : la Vénus d'Ille — grammaire de haute précision, art ═════════════════════════
W3 = WORLD('dalfc2-w3', ('L’anneau de la Vénus', 'The ring of the Venus'), REGION,
  ('Manier le « ne » littéraire, réussir les accords les plus difficiles et parler d’une œuvre d’art.', 'Handle the literary “ne”, get the trickiest agreements right and talk about a work of art.'),
  (('La Vénus d’Ille', 'The Venus of Ille'), '∆', ('La Vénus de bronze imaginée par Mérimée a quitté le Roussillon pour une salle fermée du Louvre. À son doigt, un anneau qu’elle n’entend pas rendre. Une faute d’accord, et sa main se referme.', 'The bronze Venus imagined by Mérimée has left Roussillon for a closed room in the Louvre. On her finger is a ring that she does not intend to give back. One agreement mistake, and her hand closes.')),
  [CH('dalfc2-w3-c1', ('Une main de bronze', 'A hand of bronze'), [
    LESSON('fr-ne-litteraire', ('Je ne saurais dire : le « ne » sans « pas »', 'Je ne saurais dire: “ne” without “pas”'), ('Distinguer le « ne » qui nie de celui qui ne nie pas.', 'Tell the “ne” that negates from the one that does not.'), 11, [
        'In formal French, pouvoir, savoir, oser and cesser can be negative with ne alone: Je ne puis répondre, Il n’ose parler, Elle ne cesse de rire. Je ne saurais… means “I could not possibly…”.',
        'The ne explétif, on the other hand, negates nothing. It appears after avant que, à moins que, de peur que, verbs of fear, and in unequal comparisons: Il est plus rusé qu’il ne le dit. You can leave it out.',
        'So be careful: Je crains qu’il ne vienne = I am afraid he will come. Je crains qu’il ne vienne pas = I am afraid he won’t. Two more fixed forms: si ce n’est (except), n’était (were it not for).',
      ], [
        FG('je-ne-saurais', 'je ne saurais + infinitif', 'I could not possibly …'),
        FG('je-ne-puis', 'je ne puis', 'I cannot (formal)'),
        FG('n-oser', 'il n’ose + infinitif', 'he does not dare to (formal)'),
        FG('ne-expletif', 'je crains qu’il ne vienne', 'I am afraid that he will come'),
        FG('si-ce-n-est', 'si ce n’est', 'except, if not'),
        FG('n-etait', 'n’était + nom', 'were it not for'),
        FG('de-peur-que', 'de peur que + (ne) subjonctif', 'for fear that'),
        F('le-bronze', 'le bronze', 'bronze'),
        F('l-anneau', 'l’anneau', 'the ring'),
      ], [
        x('Je ne saurais vous dire à quel point ce lieu m’a troublé.', 'I could not possibly tell you how much this place unsettled me.'),
        x('Il cacha l’anneau de peur qu’on ne le lui volât.', 'He hid the ring for fear it might be stolen from him.'),
      ], [
        tf('Je crains qu’il ne pleuve.', 'I am afraid it will not rain.', False, 'Ne alone is expletive here: I am afraid it will rain.'),
        fill('Say that you hope they come but fear they will not.', 'J’ai peur qu’ils ne viennent ＿.', ['pas', 'point du tout pas', 'ne'], 'To make it truly negative, you need pas.', 'I am afraid they won’t come.'),
        fill(COMPLETE, 'Je ne ＿ trop vous remercier.', ['saurais', 'saurai pas', 'savais pas'], 'Je ne saurais trop + infinitive: I cannot … enough.', 'I cannot thank you enough.'),
        fill(COMPLETE, 'La maison serait parfaite, ＿ le bruit de la route.', ['n’était', 'n’étant', 'ne soit'], 'N’était + noun = were it not for.', 'The house would be perfect, were it not for the noise of the road.'),
      ]),
    LESSON('fr-accords-difficiles', ('Ils se sont succédé : les accords difficiles', 'Ils se sont succédé: tricky agreements'), ('Éviter les fautes d’accord que même les Français commettent.', 'Avoid the agreement mistakes that even French people make.'), 12, [
        'Reflexive verbs agree with a direct object placed before them. Elle s’est lavée (herself), but Elle s’est lavé les mains (the object comes after). Se succéder, se plaire, se parler, se nuire take an indirect object: they never agree.',
        'Fait followed by an infinitive never changes: Elle s’est fait voler son sac. Impersonal verbs never do either: les efforts qu’il a fallu, la chaleur qu’il a fait.',
        'Tout as an adverb (completely) only agrees before a feminine word starting with a consonant: elle est tout étonnée, elle est toute surprise. Demi before a noun stays the same: une demi-heure, but une heure et demie.',
      ], [
        FG('se-succeder', 'ils se sont succédé', 'they followed one another'),
        FG('se-laver-accord', 'elle s’est lavé les mains', 'she washed her hands'),
        FG('s-est-fait', 'elle s’est fait avoir', 'she was taken in (casual)'),
        FG('qu-il-a-fallu', 'les efforts qu’il a fallu', 'the efforts that were needed'),
        FG('tout-etonnee', 'tout étonnée', 'quite astonished (said of a woman)'),
        FG('demi-heure', 'une demi-heure', 'half an hour'),
        FG('ci-joint', 'ci-joint', 'attached, enclosed'),
        F('se-plaire-a', 'se plaire à', 'to take pleasure in'),
        F('l-ecueil', 'l’écueil', 'the pitfall, the reef'),
      ], [
        x('Trois ministres se sont succédé en un an.', 'Three ministers followed one another in one year.'),
        x('Vous trouverez ci-joint les deux documents.', 'Please find the two documents attached.'),
      ], [
        fill(CHOOSE, 'Les générations se sont ＿ dans cette maison.', ['succédé', 'succédées', 'succédés'], 'On succède à quelqu’un: indirect object, no agreement.', 'Generation followed generation in this house.'),
        fill(CHOOSE, 'Elle s’est ＿ couper les cheveux.', ['fait', 'faite', 'faits'], 'Fait + infinitive never agrees.', 'She had her hair cut.'),
        fill(CHOOSE, 'Les années qu’il a ＿ pour bâtir ce pont furent nombreuses.', ['fallu', 'fallues', 'falloir'], 'Falloir is impersonal: its participle never changes.', 'The years it took to build this bridge were many.'),
        fill(CHOOSE, 'Elle était ＿ honteuse et tout émue.', ['toute', 'tout', 'toutes'], 'Before a feminine word beginning with a consonant or an aspirated h, tout becomes toute: toute honteuse.', 'She was thoroughly ashamed and quite moved.'),
      ]),
  ]),
  CH('dalfc2-w3-c2', ('La salle fermée', 'The closed room'), [
    LESSON('fr-art', ('L’ébauche, le socle, le clair-obscur : parler d’art', 'L’ébauche, le socle, le clair-obscur: talking about art'), ('Décrire une œuvre et l’émotion qu’elle suscite.', 'Describe a work and the emotion it arouses.'), 10, [
        'Move from the visible to the meaning. First the object: une statue en bronze, sur un socle de marbre. Then the technique: la facture (handling), le clair-obscur (light and shade), le trait (line). Finally the effect.',
        'Precise verbs avoid il y a: Une femme se détache du fond sombre. La lumière baigne la scène. Le regard est happé par… L’artiste donne à voir…, joue sur…, renouvelle…',
        'To judge without clichés, replace c’est beau with what makes it so: une grâce troublante, une œuvre dépouillée (stripped down), saisissante de vérité (strikingly true to life).',
      ], [
        F('la-sculpture', 'la sculpture', 'the sculpture'),
        F('le-socle', 'le socle', 'the plinth, the base'),
        F('l-ebauche', 'l’ébauche', 'the rough sketch, the first draft'),
        F('clair-obscur', 'le clair-obscur', 'the play of light and shade'),
        F('se-detacher', 'se détacher de', 'to stand out against'),
        F('depouille', 'dépouillé / dépouillée', 'stripped down, uncluttered'),
        F('saisissant', 'saisissant / saisissante', 'striking, gripping'),
        F('le-vernissage', 'le vernissage', 'the exhibition’s opening night'),
        F('donner-a-voir', 'donner à voir', 'to show, to make visible'),
      ], [
        x('Le visage se détache du fond noir, saisissant de vérité.', 'The face stands out against the black background, strikingly true to life.'),
        x('Le peintre donne à voir ce que l’on préfère ignorer.', 'The painter shows what people would rather ignore.'),
      ], [
        fill(COMPLETE, 'Ce n’est qu’une ＿ : l’artiste n’a jamais achevé la statue.', ['ébauche', 'embauche', 'débauche'], 'Une ébauche is an unfinished first version. Une embauche is a hiring.', 'It is only a rough sketch: the artist never finished the statue.'),
        fill(COMPLETE, 'La silhouette blanche se ＿ du mur sombre.', ['détache', 'dépouille', 'déroule'], 'Se détacher de = to stand out against.', 'The white figure stands out against the dark wall.'),
        tf('Un décor dépouillé : une chaise, une lampe, rien d’autre.', 'The set is richly decorated.', False, 'Dépouillé = stripped down to the essentials.'),
        order('The light bathes the whole scene in a strange gentleness.', ['La lumière', 'baigne', 'toute la scène', 'd’une étrange douceur.'], 'Baigner quelque chose de + noun.'),
      ]),
  ])])

# ═════════════════════════ 4 : le Homard — jeux de mots, images, nuances ═════════════════════════
W4 = WORLD('dalfc2-w4', ('La promenade du Homard', 'The Lobster’s walk'), REGION,
  ('Goûter les jeux de mots, comprendre les expressions animalières et choisir entre des synonymes.', 'Enjoy wordplay, understand animal idioms and choose between synonyms.'),
  (('Le Homard de Nerval', 'Nerval’s Lobster'), '@', ('On raconte que Gérard de Nerval promenait un Homard au bout d’un ruban bleu dans les jardins du Palais-Royal : « Il n’aboie pas, et il connaît les secrets de la mer. » Le Homard, lui, ne parle que par jeux de mots.', 'They say that Gérard de Nerval used to walk a Lobster on a blue ribbon in the gardens of the Palais-Royal: “He does not bark, and he knows the secrets of the sea.” The Lobster himself speaks only in puns.')),
  [CH('dalfc2-w4-c1', ('Au bout du ruban bleu', 'At the end of the blue ribbon'), [
    LESSON('fr-jeux-de-mots', ('Calembours et mots-valises : jouer avec la langue', 'Calembours et mots-valises: playing with language'), ('Comprendre d’où vient le rire dans un titre ou une réplique.', 'Understand where the laugh comes from in a headline or a line.'), 10, [
        'Le calembour plays on two words that sound alike: Entre deux maux (evils), il faut choisir le moindre ; entre deux mots, le plus court. Headlines depend on it, so say them aloud.',
        'Le mot-valise merges two words: franglais (français + anglais), courriel (courrier + électronique). Le pléonasme repeats an idea already contained in the word: monter en haut; it is a mistake unless it is intentional.',
        'Le double sens plays on literal and figurative meaning: Ce boulanger a du pain sur la planche (he has a lot of work to do). Un lapsus is a slip of the tongue, often more honest than its speaker.',
      ], [
        F('le-calembour', 'le calembour', 'the pun'),
        F('mot-valise', 'le mot-valise', 'the blend of two words'),
        F('le-pleonasme', 'le pléonasme', 'saying the same thing twice (pleonasm)'),
        F('le-lapsus', 'le lapsus', 'the slip of the tongue'),
        F('au-sens-propre', 'au sens propre', 'in the literal sense'),
        F('au-sens-figure', 'au sens figuré', 'in the figurative sense'),
        F('l-homonyme', 'l’homonyme', 'the word that sounds the same'),
        F('la-boutade', 'la boutade', 'the quip'),
        F('du-pain-sur-la-planche', 'avoir du pain sur la planche', 'to have a lot on one’s plate'),
      ], [
        x('Ce n’était qu’une boutade, ne le prenez pas mal.', 'It was only a quip, don’t take it badly.'),
        x('« Courriel » est un mot-valise né au Québec.', '“Courriel” is a blend of two words that was born in Quebec.'),
      ], [
        fill('Find the pleonasm.', '« ＿ » est un pléonasme.', ['Prévoir à l’avance', 'Partir à l’aube', 'Voir de loin'], 'Prévoir already means to see ahead: à l’avance is redundant.', '“To foresee in advance” is a pleonasm.'),
        fill('Which word is hidden in this blend?', '« Clavarder » vient de « clavier » et de « ＿ ».', ['bavarder', 'garder', 'regarder'], 'Clavarder is the Quebec word for chatting online: clavier (keyboard) + bavarder (to chat).', '“Clavarder” comes from “clavier” and “bavarder”.'),
        tf('Un coiffeur nommé « Diminu’tif » joue sur le mot « tif », qui veut dire « cheveu » en argot.', 'The shop’s name is a pun.', True, 'Diminutif + tif (slang for hair): shorter hair, shorter word.'),
        fill(COMPLETE, 'En disant « ma mère » au lieu de « ma chef », il a fait un ＿.', ['lapsus', 'calembour', 'pléonasme'], 'An unintentional slip is a lapsus; a calembour is deliberate.', 'By saying “my mother” instead of “my boss”, he made a slip of the tongue.'),
      ]),
    LESSON('fr-animaux', ('Noyer le poisson, poser un lapin : le bestiaire des expressions', 'Noyer le poisson, poser un lapin: a menagerie of idioms'), ('Comprendre les images animalières de la conversation.', 'Understand the animal images used in conversation.'), 10, [
        'Animals to avoid people: poser un lapin (to stand someone up), noyer le poisson (to cloud the issue), avoir d’autres chats à fouetter (to have bigger fish to fry).',
        'Animals for moods: avoir le cafard (to feel blue), monter sur ses grands chevaux (to get on one’s high horse), être comme un poisson dans l’eau (to be in one’s element).',
        'Animals for situations: mettre la puce à l’oreille (to arouse suspicion), ménager la chèvre et le chou (to sit on the fence), finir en queue de poisson (to fizzle out). Do not change the words: idioms are fixed.',
      ], [
        F('poser-un-lapin', 'poser un lapin à', 'to stand (someone) up'),
        F('noyer-le-poisson', 'noyer le poisson', 'to cloud the issue'),
        F('chats-a-fouetter', 'avoir d’autres chats à fouetter', 'to have bigger fish to fry'),
        F('avoir-le-cafard', 'avoir le cafard', 'to feel blue'),
        F('grands-chevaux', 'monter sur ses grands chevaux', 'to get on one’s high horse'),
        F('puce-a-l-oreille', 'mettre la puce à l’oreille', 'to arouse someone’s suspicions'),
        F('chevre-et-chou', 'ménager la chèvre et le chou', 'to sit on the fence'),
        F('queue-de-poisson', 'finir en queue de poisson', 'to fizzle out'),
        F('poisson-dans-l-eau', 'comme un poisson dans l’eau', 'in one’s element'),
      ], [
        x('Il m’a encore posé un lapin : deux heures d’attente sous la pluie !', 'He stood me up again: two hours waiting in the rain!'),
        x('C’est son silence qui m’a mis la puce à l’oreille.', 'It was his silence that made me suspicious.'),
      ], [
        fill('The minister talks about everything except the question.', 'Le ministre ne répond pas : il ＿.', ['noie le poisson', 'pose un lapin', 'a le cafard'], 'Noyer le poisson = to confuse the matter so as to avoid answering.', 'The minister is not answering: he is clouding the issue.'),
        fill(COMPLETE, 'Il refuse de choisir : il ménage la chèvre et le ＿.', ['chou', 'loup', 'chat'], 'The goat would eat the cabbage: he tries to keep both safe.', 'He refuses to choose: he is sitting on the fence.'),
        tf('Sa colère a fini en queue de poisson.', 'It ended with a great explosion.', False, 'It petered out, like a body that ends in a fish’s tail.'),
        reply('Une amie', 'Depuis qu’il est parti, je dors mal et rien ne me fait envie.', 'She is feeling down. Show that you understand.', ['Tu as le cafard, viens dîner à la maison.', 'Tu as d’autres chats à fouetter, tant mieux !', 'Ne monte pas sur tes grands chevaux !'], 'Avoir le cafard = to feel blue.'),
      ]),
  ]),
  CH('dalfc2-w4-c2', ('Le mot et sa nuance', 'The word and its nuance'), [
    LESSON('fr-nuances', ('Frôler, effleurer, entrevoir : le mot exact', 'Frôler, effleurer, entrevoir: the exact word'), ('Choisir entre des synonymes qui ne disent pas la même chose.', 'Choose between synonyms that do not say the same thing.'), 11, [
        'Two synonyms are never quite equal. Touch: effleurer (to touch lightly), frôler (to brush past, often by accident). Look: scruter (to examine closely), entrevoir (to glimpse), dévisager (to stare at a face).',
        'Walk: flâner is a pleasure, errer has no goal, déambuler has no hurry. Talk: chuchoter is to whisper, marmonner to mumble, bredouiller to stammer with embarrassment.',
        'Synonyms also differ in intensity (inquiet < angoissé), register (se tromper / se planter), and what they combine with: une peur bleue, une faim de loup, un silence de mort.',
      ], [
        F('effleurer', 'effleurer', 'to touch lightly, to skim'),
        F('froler', 'frôler', 'to brush past, to come close to'),
        F('scruter', 'scruter', 'to examine closely, to scan'),
        F('entrevoir', 'entrevoir', 'to catch a glimpse of'),
        F('devisager', 'dévisager', 'to stare at (someone’s face)'),
        F('flaner', 'flâner', 'to stroll for pleasure'),
        F('errer', 'errer', 'to wander aimlessly'),
        F('bredouiller', 'bredouiller', 'to stammer out'),
        F('la-peur-bleue', 'une peur bleue', 'a terrible fright'),
      ], [
        x('L’idée ne m’a même pas effleuré l’esprit.', 'The idea did not even cross my mind.'),
        x('Nous avons frôlé la catastrophe.', 'We came within an inch of disaster.'),
      ], [
        fill('Pick the verb of pleasure.', 'Rien ne vaut de ＿ sur les quais un dimanche de mai.', ['flâner', 'errer', 'bredouiller'], 'Flâner = to stroll for the pleasure of it. Errer suggests being lost.', 'Nothing beats strolling along the quays on a Sunday in May.'),
        fill('He could barely see her, for a second.', 'Je n’ai fait que l’＿ dans la foule.', ['entrevoir', 'scruter', 'dévisager'], 'Entrevoir = to glimpse. The other two mean looking hard.', 'I only caught a glimpse of her in the crowd.'),
        tf('La balle l’a frôlé.', 'The bullet hit him.', False, 'It passed very close without hitting him.'),
        fill(COMPLETE, 'Le tonnerre lui a fait une peur ＿.', ['bleue', 'noire', 'verte'], 'The fixed pair is une peur bleue.', 'The thunder gave her a terrible fright.'),
      ]),
  ])])

# ═════════════════════════ 5 : la Fée aux gros yeux — suffixes, savoir, éthique ═════════════════════════
W5 = WORLD('dalfc2-w5', ('La lampe de la Fée aux gros yeux', 'The lamp of the Big-Eyed Fairy'), REGION,
  ('Saisir la nuance d’un suffixe, débattre du savoir et des limites de la science.', 'Catch the nuance of a suffix, debate knowledge and the limits of science.'),
  (('La Fée aux gros yeux', 'The Big-Eyed Fairy'), 'µ', ('George Sand a connu cette Fée : une gouvernante si myope qu’elle se cognait aux portes, et qui voyait pourtant l’infiniment petit. Elle reçoit chaque nuit des invités de la taille d’un grain de sable. Regarde de plus près.', 'George Sand knew this Fairy: a governess so short-sighted that she bumped into doors, and who could nevertheless see the infinitely small. Every night she receives guests the size of a grain of sand. Look more closely.')),
  [CH('dalfc2-w5-c1', ('L’infiniment petit', 'The infinitely small'), [
    LESSON('fr-suffixes', ('Bleuâtre, paperasse, rêvasser : la nuance des suffixes', 'Bleuâtre, paperasse, rêvasser: the nuance of suffixes'), ('Deviner un jugement caché à la fin d’un mot.', 'Guess the judgement hidden at the end of a word.'), 10, [
        'A suffix can pass judgement. -âtre means “more or less”, often unpleasantly: bleuâtre, jaunâtre. -asse and -ard run things down: la paperasse (tiresome paperwork), un chauffard (a dangerous driver).',
        'On verbs, -asser, -oter and -icher make the action weaker or annoying: rêvasser (to daydream), vivoter (to scrape by), pleurnicher (to whine), toussoter (to cough slightly).',
        'Diminutives are gentler: une maisonnette, un garçonnet, un livret. But beware of traps: une fourchette is no longer a small fork, and an omelette is not a small anything.',
      ], [
        F('bleuatre', 'bleuâtre', 'bluish'),
        F('la-paperasse', 'la paperasse', 'tiresome paperwork'),
        F('le-chauffard', 'le chauffard', 'the reckless driver'),
        F('revasser', 'rêvasser', 'to daydream'),
        F('vivoter', 'vivoter', 'to scrape by'),
        F('pleurnicher', 'pleurnicher', 'to whine, to snivel'),
        F('la-maisonnette', 'la maisonnette', 'the little cottage'),
        F('pejoratif', 'péjoratif / péjorative', 'derogatory'),
        F('le-diminutif', 'le diminutif', 'the pet name, the diminutive'),
      ], [
        x('Au lieu de rêvasser, aide-moi à remplir cette paperasse.', 'Instead of daydreaming, help me fill in this wretched paperwork.'),
        x('Une lueur bleuâtre filtrait sous la porte.', 'A bluish glow was filtering under the door.'),
      ], [
        fill('Which word shows contempt?', 'Un ＿ a encore grillé le feu rouge.', ['chauffard', 'chauffeur', 'conducteur'], 'The suffix -ard is derogatory: a dangerous driver.', 'Some reckless driver has run the red light again.'),
        fill(COMPLETE, 'Le magasin ne marche pas fort : il ＿.', ['vivote', 'vit', 'survole'], 'Vivoter = to live from hand to mouth.', 'The shop is not doing very well: it is scraping by.'),
        tf('Elle a le teint jaunâtre.', 'The speaker finds her complexion healthy.', False, '-âtre suggests an unclear, unpleasant colour.'),
        fill(COMPLETE, 'Arrête de ＿ pour un rien !', ['pleurnicher', 'pleuvoir', 'pleuvoter'], 'Pleurnicher = to whine, from pleurer.', 'Stop snivelling over nothing!'),
      ]),
    LESSON('fr-savoir', ('Érudition, vulgarisation, esprit critique : le savoir', 'Érudition, vulgarisation, esprit critique: knowledge'), ('Débattre de l’école et de la transmission des connaissances.', 'Debate school and the passing on of knowledge.'), 10, [
        'Vulgariser is a compliment: it means making science accessible to all, with nothing vulgar about it. L’érudit knows a great deal; l’autodidacte learned alone.',
        'For debates about school: la méritocratie (reward by merit), le décrochage scolaire (dropping out), l’égalité des chances, le bachotage (cramming), les lacunes (gaps in knowledge).',
        'Useful openings: L’école a-t-elle encore le monopole du savoir ? Encore faut-il s’entendre sur ce que l’on nomme savoir. The best exam essays begin by defining the word everyone else takes for granted.',
      ], [
        F('l-erudition', 'l’érudition', 'deep learning, scholarship'),
        F('vulgariser', 'vulgariser', 'to make accessible to the general public'),
        F('l-autodidacte', 'l’autodidacte', 'the self-taught person'),
        F('l-esprit-critique', 'l’esprit critique', 'critical thinking'),
        F('la-meritocratie', 'la méritocratie', 'meritocracy'),
        F('le-decrochage', 'le décrochage scolaire', 'dropping out of school'),
        F('la-lacune', 'la lacune', 'the gap (in knowledge)'),
        F('egalite-des-chances', 'l’égalité des chances', 'equal opportunity'),
        F('s-entendre-sur', 's’entendre sur', 'to agree on (terms)'),
      ], [
        x('Elle vulgarise la physique sans jamais la trahir.', 'She makes physics accessible without ever betraying it.'),
        x('Autodidacte, il a comblé ses lacunes à la bibliothèque.', 'Self-taught, he filled the gaps in his knowledge at the library.'),
      ], [
        tf('Ce livre de vulgarisation est remarquable.', 'The book is criticised for being vulgar.', False, 'La vulgarisation = popular science writing.'),
        fill(COMPLETE, 'Il a tout appris seul : c’est un ＿.', ['autodidacte', 'érudit', 'décrocheur'], 'Autodidacte = self-taught. An érudit may have had many teachers.', 'He learned everything on his own: he is self-taught.'),
        fill(COMPLETE, 'Des cours de soutien l’ont aidée à ＿ ses lacunes.', ['combler', 'remplir', 'boucher'], 'The verb that goes with lacune is combler.', 'Extra lessons helped her fill the gaps in her knowledge.'),
        fill(COMPLETE, 'Avant de débattre, ＿-nous sur les mots.', ['entendons', 'écoutons', 'entendez'], 'S’entendre sur = to agree on.', 'Before we debate, let us agree on the words.'),
      ]),
  ]),
  CH('dalfc2-w5-c2', ('Jusqu’où regarder ?', 'How far should we look?'), [
    LESSON('fr-ethique', ('Garde-fous et dérives : science et éthique', 'Garde-fous et dérives: science and ethics'), ('Discuter des limites à fixer aux techniques.', 'Discuss the limits to set on technology.'), 10, [
        'The words of limits: un garde-fou (a safeguard, literally a rail that stops madmen from falling), le principe de précaution, le consentement éclairé (informed consent), la déontologie (professional ethics).',
        'The words of danger: une dérive (a drift, an abuse), une arme à double tranchant (a double-edged sword), ouvrir la boîte de Pandore (to open Pandora’s box), faire fi de (to disregard).',
        'Avoid the two easy positions, blind faith and blanket refusal. Ask instead: qui décide, qui profite, qui répond des erreurs ? The question of responsibility gives your argument its backbone.',
      ], [
        F('la-bioethique', 'la bioéthique', 'bioethics'),
        F('le-consentement', 'le consentement', 'consent'),
        F('principe-de-precaution', 'le principe de précaution', 'the precautionary principle'),
        F('la-derive', 'la dérive', 'the drift, the abuse (of a system)'),
        F('le-garde-fou', 'le garde-fou', 'the safeguard'),
        F('la-deontologie', 'la déontologie', 'professional ethics'),
        F('faire-fi-de', 'faire fi de', 'to disregard, to flout'),
        F('double-tranchant', 'à double tranchant', 'double-edged'),
        F('repondre-de', 'répondre de', 'to be accountable for'),
      ], [
        x('Sans garde-fou, la moindre innovation peut donner lieu à des dérives.', 'Without safeguards, the slightest innovation can lead to abuse.'),
        x('Qui répondra des erreurs d’un algorithme ?', 'Who will be accountable for the mistakes of an algorithm?'),
      ], [
        fill('Répondre à or répondre de?', 'Le capitaine répond ＿ la vie de ses passagers.', ['de', 'à', 'sur'], 'Répondre de = to be accountable for. Répondre à = to answer.', 'The captain is responsible for the lives of his passengers.'),
        fill(COMPLETE, 'Le laboratoire a fait ＿ des avertissements.', ['fi', 'foi', 'feu'], 'Faire fi de = to disregard. Faire foi means to be valid as proof.', 'The laboratory disregarded the warnings.'),
        tf('C’est une arme à double tranchant.', 'It can also hurt the person who uses it.', True, 'Like a blade that cuts on both sides.'),
        fill(COMPLETE, 'Le comité réclame des ＿ pour empêcher les abus.', ['garde-fous', 'garde-robes', 'gardes-malades'], 'Un garde-fou (plural garde-fous) = a safeguard.', 'The committee is calling for safeguards to prevent abuse.'),
      ]),
  ])])

# ═════════════════════════ 6 : la Stryge de Notre-Dame — la période, la ponctuation, la mémoire ═════════════════════════
W6 = WORLD('dalfc2-w6', ('La Stryge et la grande phrase', 'The Stryge and the great sentence'), REGION,
  ('Bâtir une longue phrase qui tient debout, ponctuer avec finesse et parler d’histoire et de mémoire.', 'Build a long sentence that stands up, punctuate with finesse and talk about history and memory.'),
  (('La Stryge de Notre-Dame', 'The Stryge of Notre-Dame'), '⌂', ('Accoudée à la galerie de Notre-Dame, la Stryge de pierre tire la langue à Paris depuis le chantier de Viollet-le-Duc. Elle méprise les phrases courtes : bâtis-lui en une comme on bâtit une cathédrale.', 'Leaning on the gallery of Notre-Dame, the stone Stryge has been sticking her tongue out at Paris since Viollet-le-Duc’s building works. She despises short sentences: build her one the way a cathedral is built.')),
  [CH('dalfc2-w6-c1', ('Piliers et arcs-boutants', 'Pillars and flying buttresses'), [
    LESSON('fr-periode', ('Soit que, tantôt, non seulement : bâtir une longue phrase', 'Soit que, tantôt, non seulement: building a long sentence'), ('Équilibrer une phrase complexe sans perdre le lecteur.', 'Balance a complex sentence without losing the reader.'), 12, [
        'A long sentence stands thanks to symmetry. Pair your clauses: tantôt… tantôt (now… now), non seulement… mais encore, soit que… soit que + subjunctive, que… ou que + subjunctive.',
        'Que can replace any repeated conjunction: Quand il fait nuit et que tout dort… After a repeated si, que takes the subjunctive: Si tu viens et qu’il soit là, préviens-moi.',
        'Keep subject and verb within sight of each other, put the longest element last, and let a short sentence follow a long one. The famous last sentence hits harder when it is brief.',
      ], [
        FG('tantot-tantot', 'tantôt… tantôt', 'now … now, sometimes … sometimes'),
        FG('non-seulement', 'non seulement… mais encore', 'not only … but also'),
        FG('soit-que', 'soit que… soit que + subjonctif', 'whether because … or because'),
        FG('que-ou-que', 'que… ou que + subjonctif', 'whether … or …'),
        FG('et-que-reprise', 'quand… et que', 'when … and (when)'),
        FG('d-autant-moins', 'd’autant moins que', 'all the less because'),
        F('l-apposition', 'l’apposition', 'the noun phrase placed alongside a noun'),
        F('la-cadence', 'la cadence', 'the rhythm (of a sentence)'),
        F('la-symetrie', 'la symétrie', 'symmetry'),
      ], [
        x('Que l’on s’en réjouisse ou que l’on s’en plaigne, la ville change.', 'Whether we welcome it or complain about it, the city is changing.'),
        x('Elle ne répondit pas, soit qu’elle n’eût pas entendu, soit qu’elle fût vexée.', 'She did not answer, whether because she had not heard or because she was offended.'),
      ], [
        fill(CHOOSE, 'Si tu passes par là et que la porte ＿ ouverte, entre.', ['soit', 'est', 'sera'], 'Que replacing a second si takes the subjunctive.', 'If you go that way and the door is open, go in.'),
        fill(COMPLETE, 'Qu’il vente ou qu’il ＿, la Stryge ne bouge pas.', ['pleuve', 'pleut', 'pleuvra'], 'Que… ou que + subjunctive.', 'Whether it blows or rains, the Stryge does not move.'),
        fill(COMPLETE, 'Il est ＿ aimable, tantôt odieux.', ['tantôt', 'soit', 'non seulement'], 'Tantôt always comes in pairs.', 'He is sometimes pleasant, sometimes horrible.'),
        order('Not only did she read everything, but she also remembered it all.', ['Non seulement', 'elle avait tout lu,', 'mais encore', 'elle avait tout retenu.'], 'Non seulement… mais encore: two balanced clauses.'),
      ]),
    LESSON('fr-ponctuation', ('Point-virgule, tiret, guillemets : la ponctuation fine', 'Point-virgule, tiret, guillemets: fine punctuation'), ('Faire entendre une pause, une réserve ou un sourire.', 'Make a pause, a reservation or a smile heard.'), 10, [
        'The deux-points announces a cause, a consequence or a list: Il a réussi : il avait travaillé. The point-virgule separates two sentences that belong together: Lui parlait ; elle écoutait.',
        'Les tirets highlight an aside, les parenthèses play it down. Les guillemets can keep a word at a distance: sa « générosité » implies that he is not generous at all. This is called using ironic quotation marks.',
        'A comma can change everything: Les élèves, qui avaient triché, furent punis (all of them) / Les élèves qui avaient triché furent punis (only those). Never put a single comma between a subject and its verb.',
      ], [
        F('point-virgule', 'le point-virgule', 'the semicolon'),
        F('deux-points', 'les deux-points', 'the colon'),
        F('le-tiret', 'le tiret', 'the dash'),
        F('points-de-suspension', 'les points de suspension', 'the three dots'),
        F('entre-guillemets', 'entre guillemets', 'in quotation marks'),
        F('la-virgule', 'la virgule', 'the comma'),
        F('l-incise', 'l’incise', 'the short inserted clause (such as “he said”)'),
        F('mettre-un-bemol', 'mettre un bémol', 'to tone down (a statement)'),
        F('la-reticence', 'la réticence', 'the reluctance to speak out'),
      ], [
        x('Son « ami », entre guillemets, l’a dénoncé.', 'His so-called “friend” turned him in.'),
        x('Je mettrais un bémol : tout le monde n’a pas été consulté.', 'I would qualify that: not everyone was consulted.'),
      ], [
        tf('Les tableaux, qui étaient faux, ont été détruits.', 'All the paintings were fakes.', True, 'With commas, the clause describes all of them. Without commas, only the fake ones would have been destroyed.'),
        fill('Choose the right punctuation.', 'Il n’avait qu’un défaut ＿ il avait toujours raison.', [':', ',', '?'], 'The colon announces the explanation.', 'He had only one fault: he was always right.'),
        fill('What do the quotation marks do?', 'Écrire « leur “aide” nous a ruinés », c’est ＿ le mot aide.', ['mettre à distance', 'traduire', 'admirer'], 'Ironic quotation marks show that you do not take the word at face value.', 'Writing “their ‘help’ ruined us” keeps the word help at a distance.'),
        fill(COMPLETE, 'C’est vrai, mais je mettrais un ＿.', ['bémol', 'dièse', 'accent'], 'Mettre un bémol (a flat, in music) = to tone down.', 'It’s true, but I would qualify it.'),
      ]),
  ]),
  CH('dalfc2-w6-c2', ('Ce que la pierre a vu', 'What the stone has seen'), [
    LESSON('fr-memoire', ('Relater, occulter, commémorer : histoire et mémoire', 'Relater, occulter, commémorer: history and memory'), ('Parler du passé avec la précision d’un historien.', 'Talk about the past with a historian’s precision.'), 10, [
        'L’histoire seeks to understand, la mémoire seeks to remember: the first is a method, the second a bond. Le devoir de mémoire, the duty to remember, is a common topic in French public debate.',
        'What people do with the past: relater (to recount), commémorer, réhabiliter (to clear someone’s name), occulter (to conceal), instrumentaliser (to exploit). Each verb carries a judgement.',
        'Judging the past by today’s standards is un anachronisme. To place it in time: une époque révolue (bygone), une tradition séculaire (centuries old), à l’aube de (at the dawn of).',
      ], [
        F('devoir-de-memoire', 'le devoir de mémoire', 'the duty to remember'),
        F('relater', 'relater', 'to recount'),
        F('occulter', 'occulter', 'to conceal, to pass over'),
        F('commemorer', 'commémorer', 'to commemorate'),
        F('rehabiliter', 'réhabiliter', 'to restore the good name of'),
        F('instrumentaliser', 'instrumentaliser', 'to exploit for one’s own ends'),
        F('l-anachronisme', 'l’anachronisme', 'the anachronism'),
        F('revolu', 'révolu / révolue', 'bygone, over and done with'),
        F('seculaire', 'séculaire', 'centuries old'),
      ], [
        x('Le manuel relate la bataille, mais occulte le sort des prisonniers.', 'The textbook recounts the battle but passes over the fate of the prisoners.'),
        x('Le temps des certitudes est révolu.', 'The time of certainties is over.'),
      ], [
        fill(COMPLETE, 'Donner une montre à Jules César dans un film, c’est un ＿.', ['anachronisme', 'archaïsme', 'antagonisme'], 'An anachronism puts something in the wrong period.', 'Giving Julius Caesar a watch in a film is an anachronism.'),
        fill('He was wrongly convicted and has now been cleared.', 'Condamné à tort, il a été ＿ cent ans plus tard.', ['réhabilité', 'occulté', 'instrumentalisé'], 'Réhabiliter = to restore someone’s good name.', 'Wrongly convicted, he had his name cleared a hundred years later.'),
        tf('Un chêne séculaire se dresse dans la cour.', 'The oak is very old.', True, 'Séculaire = at least a century old. Do not confuse it with séculier (secular).'),
        fill(COMPLETE, 'Le discours a ＿ les responsabilités de l’État : pas un mot à ce sujet.', ['occulté', 'relaté', 'commémoré'], 'Occulter = to conceal, to keep quiet about.', 'The speech passed over the State’s responsibility: not a word on the subject.'),
      ]),
  ])])

# ═════════════════════════ 7 : le Fantôme de l'Opéra — éloquence, langue de bois, tonalités ═════════════════════════
W7 = WORLD('dalfc2-w7', ('Le Fantôme et l’art oratoire', 'The Phantom and the art of oratory'), REGION,
  ('Tenir un auditoire, démasquer la langue de bois et reconnaître le ton d’un texte.', 'Hold an audience, unmask empty rhetoric and recognise the tone of a text.'),
  (('Le Fantôme de l’Opéra', 'The Phantom of the Opera'), '♩', ('Cinq étages sous la scène du palais Garnier, au bord d’un lac noir, le Fantôme donne des leçons d’éloquence. Il exige la loge numéro cinq et un discours qui fasse trembler le lustre.', 'Five floors beneath the stage of the Palais Garnier, on the shore of a black lake, the Phantom gives lessons in eloquence. He demands box number five and a speech that will make the chandelier tremble.')),
  [CH('dalfc2-w7-c1', ('La voix derrière le masque', 'The voice behind the mask'), [
    LESSON('fr-eloquence', ('Haranguer, marteler, émouvoir : l’éloquence', 'Haranguer, marteler, émouvoir: eloquence'), ('Construire un discours qui touche autant qu’il convainc.', 'Build a speech that moves people as much as it convinces them.'), 11, [
        'Convaincre appeals to reason, persuader appeals to feelings; a good speech does both. The opening wins goodwill, the body argues, and la péroraison, the closing, lifts the audience.',
        'Devices for speaking: la question rhétorique (Qui oserait le nier ?), la prétérition, which says while claiming not to (Je ne parlerai pas de vos retards…), the rhythm in threes (liberté, égalité, fraternité).',
        'Address your listeners directly and vary the pace. Silence is punctuation too. Beware of emphase: a style that is too grand for its subject makes people smile. In French, emphatique is a criticism.',
      ], [
        F('l-eloquence', 'l’éloquence', 'eloquence'),
        F('l-auditoire', 'l’auditoire', 'the audience (of a speech)'),
        F('question-rhetorique', 'la question rhétorique', 'the rhetorical question'),
        F('la-preterition', 'la prétérition', 'mentioning something by claiming not to'),
        F('la-peroraison', 'la péroraison', 'the closing flourish of a speech'),
        F('haranguer', 'haranguer', 'to harangue'),
        F('marteler', 'marteler', 'to hammer home'),
        F('emphatique', 'emphatique', 'pompous, bombastic'),
        F('le-panache', 'le panache', 'flair, bravado'),
      ], [
        x('« Je ne dirai rien de son avarice » : quelle belle prétérition !', '“I shall say nothing of his meanness”: what a fine way of saying it!'),
        x('L’oratrice martela ses mots, et l’auditoire se leva.', 'The speaker hammered out her words, and the audience rose to its feet.'),
      ], [
        fill('Name the device.', '« Inutile de rappeler que vous étiez absent » : c’est une ＿.', ['prétérition', 'gradation', 'litote'], 'You say it while claiming there is no need to.', '“No need to recall that you were absent”: saying something by claiming not to.'),
        tf('Son style est un peu emphatique.', 'This is a compliment.', False, 'False friend: emphatique = pompous. For “emphatic”, say énergique or catégorique.'),
        fill('A question that expects no answer.', '« Qui voudrait vivre sans livres ? » est une question ＿.', ['rhétorique', 'emphatique', 'indirecte'], 'A rhetorical question already contains its answer.', '“Who would want to live without books?” is a rhetorical question.'),
        fill('Convaincre or persuader?', 'Il l’a ＿ par des larmes plus que par des preuves.', ['persuadée', 'convaincue', 'démontrée'], 'Persuader works on feelings; convaincre relies on evidence.', 'He persuaded her with tears rather than with proof.'),
      ]),
    LESSON('fr-langue-de-bois', ('Éluder, botter en touche : décoder la langue de bois', 'Éluder, botter en touche: decoding empty talk'), ('Traduire ce que cachent les formules officielles.', 'Translate what official phrases are hiding.'), 10, [
        'La langue de bois is speech that says nothing while sounding serious. It loves abstract nouns, the passive with no agent (des erreurs ont été commises: by whom?) and prepared phrases, les éléments de langage.',
        'It renames what is unpleasant: un plan social (mass redundancies), un redéploiement, une croissance négative (a recession), un dommage collatéral. Ask yourself what a child would call it.',
        'To describe someone who avoids answering: éluder la question, tergiverser (to dither), botter en touche (to kick the ball out of play). And the opposite: jeter un pavé dans la mare, mettre les pieds dans le plat.',
      ], [
        F('la-langue-de-bois', 'la langue de bois', 'empty official talk'),
        F('elements-de-langage', 'les éléments de langage', 'the prepared talking points'),
        F('le-plan-social', 'le plan social', 'the round of mass redundancies'),
        F('eluder', 'éluder', 'to dodge (a question)'),
        F('tergiverser', 'tergiverser', 'to dither, to stall'),
        F('botter-en-touche', 'botter en touche', 'to sidestep the issue'),
        F('pave-dans-la-mare', 'jeter un pavé dans la mare', 'to drop a bombshell'),
        F('pieds-dans-le-plat', 'mettre les pieds dans le plat', 'to blurt out an awkward truth'),
        F('edulcorer', 'édulcorer', 'to water down'),
      ], [
        x('Interrogé sur la date, le porte-parole a botté en touche.', 'Asked about the date, the spokesperson sidestepped the issue.'),
        x('Le rapport publié est une version édulcorée de l’original.', 'The published report is a watered-down version of the original.'),
      ], [
        fill('Decode the official phrase.', 'Dans la bouche d’un ministre, « croissance négative » veut dire ＿.', ['récession', 'prospérité', 'stabilité'], 'Growth that is negative is simply a decline.', 'Coming from a minister, “negative growth” means recession.'),
        fill(COMPLETE, 'Cessez de ＿ et prenez une décision !', ['tergiverser', 'édulcorer', 'marteler'], 'Tergiverser = to keep putting off a decision.', 'Stop dithering and make a decision!'),
        tf('« Des erreurs ont été commises. »', 'The speaker says who made the mistakes.', False, 'The passive with no agent hides the person responsible.'),
        reply('Une journaliste', 'Monsieur le Maire, allez-vous, oui ou non, fermer cette école ?', 'You want to answer clearly, without empty talk.', ['Oui, en juillet, et je vais vous dire pourquoi.', 'Toutes les options restent sur la table.', 'Je me réjouis de la qualité de nos écoles.'], 'The other two dodge the question.'),
      ]),
  ]),
  CH('dalfc2-w7-c2', ('Du rire aux larmes', 'From laughter to tears'), [
    LESSON('fr-tonalites', ('Lyrique, burlesque, polémique : reconnaître un ton', 'Lyrique, burlesque, polémique: recognising a tone'), ('Qualifier avec justesse la tonalité d’un texte.', 'Describe the tone of a text accurately.'), 10, [
        'Tones of emotion: lyrique (sings of personal feelings), pathétique (moves to pity), élégiaque (mourns what is lost), tragique (no way out). Pathétique is not an insult when applied to a text.',
        'Tones of laughter: burlesque treats a noble subject in a low style, satirique mocks to correct, truculent is colourful and earthy, pince-sans-rire keeps a straight face.',
        'Tones of combat and restraint: polémique (attacks), didactique (teaches), solennel (formal), laconique (says little). Support your label with two quoted words: a tone is something you prove.',
      ], [
        F('lyrique', 'lyrique', 'full of personal feeling (tone)'),
        F('pathetique', 'pathétique', 'moving, stirring pity'),
        F('elegiaque', 'élégiaque', 'mournful, elegiac'),
        F('burlesque', 'burlesque', 'grotesquely comic'),
        F('satirique', 'satirique', 'satirical'),
        F('polemique', 'polémique', 'combative, controversial'),
        F('laconique', 'laconique', 'terse, using few words'),
        F('solennel', 'solennel / solennelle', 'solemn'),
        F('pince-sans-rire', 'pince-sans-rire', 'deadpan'),
      ], [
        x('Sa réponse fut laconique : « Non. »', 'His answer was terse: “No.”'),
        x('Le poème, d’abord lyrique, devient franchement burlesque.', 'The poem, lyrical at first, becomes downright farcical.'),
      ], [
        fill('Which tone?', '« Ô saisons enfuies, visages que je ne reverrai plus… » : le ton est ＿.', ['élégiaque', 'satirique', 'laconique'], 'The speaker mourns what is lost.', '“O vanished seasons, faces I shall never see again…”: the tone is elegiac.'),
        fill('Which tone?', 'Raconter la guerre de Troie comme une dispute de cuisine, c’est ＿.', ['burlesque', 'solennel', 'élégiaque'], 'A noble subject in a low style.', 'Telling the Trojan War as a kitchen quarrel is burlesque.'),
        tf('Il raconte des horreurs drôles sans jamais sourire : il est très pince-sans-rire.', 'He laughs at his own jokes.', False, 'Pince-sans-rire = deadpan.'),
        fill(COMPLETE, 'Cet article ＿ attaque nommément trois ministres.', ['polémique', 'lyrique', 'élégiaque'], 'A polemical text attacks an opponent.', 'This combative article attacks three ministers by name.'),
      ]),
  ])])

# ═════════════════════════ 8 : la Lune de Méliès — réussir les épreuves du C2 ═════════════════════════
W8 = WORLD('dalfc2-w8', ('Le studio de la Lune', 'The Moon’s studio'), REGION,
  ('Rendre compte d’un document, écrire un éditorial, une tribune ou un discours, et polir son style.', 'Report on a document, write an editorial, an opinion piece or a speech, and polish your style.'),
  (('La Lune de Méliès', 'The Moon of Méliès'), '◐', ('Dans le studio de verre de Georges Méliès, à Montreuil, la Lune de carton a encore un obus dans l’œil. Elle ne signera ton dernier chapitre que s’il ne contient pas un mot de trop.', 'In Georges Méliès’s glass studio in Montreuil, the cardboard Moon still has a rocket in her eye. She will only sign your last chapter if it does not contain one word too many.')),
  [CH('dalfc2-w8-c1', ('Lumière, moteur', 'Lights, camera'), [
    LESSON('fr-compte-rendu', ('Restituer, hiérarchiser : le compte rendu', 'Restituer, hiérarchiser: the oral report'), ('Rendre compte d’un long document entendu deux fois.', 'Report on a long recording heard twice.'), 11, [
        'In the C2 oral, you hear a long recording twice, then have an hour to prepare. You report on it, develop your own view, and debate with the jury. In your notes, write down links (mais, donc, pourtant), not sentences.',
        'Do not follow the order of the recording: hiérarchisez. Start with the subject and the overall angle, then two or three main ideas, each with one example. Say who speaks and how sure they are.',
        'Useful phrases: L’intervenante part du constat que… ; elle émaille son propos d’exemples ; en filigrane, on devine… ; elle conclut sur une note d’espoir. Keep your opinion for the second part.',
      ], [
        F('compte-rendu', 'le compte rendu', 'the report, the account'),
        F('l-intervenant', 'l’intervenant / l’intervenante', 'the (guest) speaker'),
        F('restituer', 'restituer', 'to give a faithful account of'),
        F('hierarchiser', 'hiérarchiser', 'to rank by importance'),
        F('en-filigrane', 'en filigrane', 'between the lines, implicitly'),
        F('fil-conducteur', 'le fil conducteur', 'the common thread'),
        F('emailler', 'émailler son propos de', 'to pepper one’s talk with'),
        F('partir-du-constat', 'partir du constat que', 'to start from the observation that'),
        F('fidele-a', 'fidèle à', 'faithful to'),
      ], [
        x('L’intervenante part du constat que nous lisons moins, mais écrivons davantage.', 'The speaker starts from the observation that we read less but write more.'),
        x('En filigrane, c’est toute l’école qu’il critique.', 'Between the lines, it is the whole school system he is criticising.'),
      ], [
        tf('Un bon compte rendu suit l’ordre du document, minute par minute.', 'This advice is correct.', False, 'A report ranks the ideas; it does not follow the recording step by step.'),
        fill(COMPLETE, 'La peur du vide est le fil ＿ de son œuvre.', ['conducteur', 'électrique', 'barbelé'], 'Le fil conducteur = the common thread.', 'Fear of emptiness is the common thread of his work.'),
        fill(COMPLETE, 'Rien n’est dit clairement, mais la critique apparaît en ＿.', ['filigrane', 'vitrine', 'majuscules'], 'Un filigrane is a watermark: visible only if you look through the paper.', 'Nothing is said openly, but the criticism shows through.'),
        fill('Stay neutral: which phrase belongs in a report?', '＿ que la culture doit rester gratuite.', ['L’intervenant soutient', 'J’ai toujours pensé', 'Tout le monde sait bien'], 'Attribute the opinion to the speaker and keep yours for later.', 'The speaker maintains that culture must remain free.'),
      ]),
    LESSON('fr-genres', ('Éditorial, tribune, rapport, discours : quatre genres', 'Éditorial, tribune, rapport, discours: four genres'), ('Adapter sa plume au texte demandé à l’examen.', 'Adapt your writing to the text required in the exam.'), 12, [
        'At C2, a file of about 2,000 words serves as raw material for a structured text: article, editorial, report or speech. You may use its facts and ideas, but in your own words and in the service of your own line.',
        'L’éditorial takes a stand in the name of a newspaper: a striking title, un chapeau (summary under the title), a sharp ending. La tribune is signed in your own name. Le rapport dresse un bilan, then makes recommendations: Il conviendrait de…, Nous préconisons…',
        'Le discours is written for the ear: Mesdames et Messieurs, short sentences, repetition, direct address. In all four, one idea per paragraph, and the most important sentence at the start or at the end.',
      ], [
        F('l-editorial', 'l’éditorial', 'the editorial, the leader'),
        F('la-tribune', 'la tribune', 'the opinion piece'),
        F('le-chapeau', 'le chapeau', 'the summary under a headline'),
        F('le-rapport', 'le rapport', 'the (official) report'),
        F('dresser-un-bilan', 'dresser un bilan', 'to take stock'),
        F('preconiser', 'préconiser', 'to recommend, to advocate'),
        F('s-insurger', 's’insurger contre', 'to protest strongly against'),
        F('il-conviendrait', 'il conviendrait de', 'it would be advisable to'),
        F('la-chute', 'la chute', 'the punchline, the closing line'),
      ], [
        x('Le rapport dresse un bilan sévère et préconise trois mesures.', 'The report draws up a harsh assessment and recommends three measures.'),
        x('Tout éditorial se juge à sa chute.', 'Every editorial is judged by its closing line.'),
      ], [
        fill('You are writing an official report.', 'Il ＿ de rouvrir la salle de lecture le soir.', ['conviendrait', 'faudrait', 'serait super'], 'Il conviendrait de + infinitive. Il faudrait takes no de.', 'It would be advisable to reopen the reading room in the evening.'),
        fill('Which genre begins like this?', '« Mesdames et Messieurs, chers amis, ce soir est un commencement. » C’est ＿.', ['un discours', 'un rapport', 'un chapeau'], 'Direct address to an audience: a speech.', '“Ladies and gentlemen, dear friends, tonight is a beginning.” It is a speech.'),
        tf('Dans une tribune, l’auteur signe de son nom et défend son avis.', 'An opinion piece is personal.', True, 'Unlike the editorial, which speaks for the newspaper.'),
        fill(COMPLETE, 'Les libraires s’insurgent ＿ cette taxe.', ['contre', 'de', 'à'], 'S’insurger contre = to rise up against.', 'Booksellers are up in arms against this tax.'),
      ]),
  ]),
  CH('dalfc2-w8-c2', ('La dernière coupe', 'The final cut'), [
    LESSON('fr-style', ('Alléger, étoffer, ciseler : relire son texte', 'Alléger, étoffer, ciseler: revising your text'), ('Débusquer lourdeurs et clichés avant de rendre sa copie.', 'Track down clumsy wording and clichés before handing in your paper.'), 11, [
        'Revise three times. First the plan: does each paragraph move forward? Then the sentences: alléger what drags. Finally the spelling. Read aloud: where you run out of breath, the reader will too.',
        'To lighten: replace le fait que with a noun, delete au niveau de, cut chains of qui and que. Il y a beaucoup de gens qui pensent que → Beaucoup pensent que. To fill out, étoffer, add an example rather than an adverb.',
        'Hunt down le poncif, the ready-made idea: de tout temps, les hommes…; force est de constater at every line; le monde d’aujourd’hui. A plain, exact sentence is worth more than an ornate one.',
      ], [
        F('alleger', 'alléger', 'to lighten, to trim'),
        F('etoffer', 'étoffer', 'to flesh out'),
        F('ciseler', 'ciseler', 'to polish, to chisel (a text)'),
        F('peaufiner', 'peaufiner', 'to put the finishing touches to'),
        F('la-lourdeur', 'la lourdeur', 'the clumsy wording, heaviness'),
        F('la-redite', 'la redite', 'the needless repetition'),
        F('le-poncif', 'le poncif', 'the cliché, the ready-made idea'),
        F('la-concision', 'la concision', 'conciseness'),
        F('limpide', 'limpide', 'crystal clear'),
      ], [
        x('Allège ce paragraphe, étoffe la conclusion, et ton texte sera limpide.', 'Trim this paragraph, flesh out the conclusion, and your text will be crystal clear.'),
        x('Elle a passé la nuit à peaufiner son discours.', 'She spent the night putting the finishing touches to her speech.'),
      ], [
        fill('Which opening is a cliché to avoid?', '« ＿ » est un poncif.', ['De tout temps, les hommes ont voyagé', 'Mon père n’a écrit qu’une lettre dans sa vie', 'Ma grand-mère n’a jamais vu la mer'], 'A vague generality about all of humanity. The other two are concrete and make us want to read on.', '“Since the dawn of time, people have travelled” is a cliché.'),
        fill('The paragraph is too thin.', 'L’idée est bonne, mais il faut l’＿ d’un exemple.', ['étoffer', 'étouffer', 'alléger'], 'Étoffer = to flesh out. Étouffer = to smother.', 'The idea is good, but it needs fleshing out with an example.'),
        fill('Choose the lightest version.', '＿ inquiète les voisins.', ['La fermeture de l’école', 'Le fait que l’école va être fermée', 'Le fait qu’il y ait l’école qui ferme'], 'A noun replaces le fait que.', 'The closure of the school worries the neighbours.'),
        tf('Ce texte est plein de redites.', 'It says the same thing several times.', True, 'Une redite = a needless repetition.'),
      ]),
  ])])

FINAL_W = FINAL('DALFC2', REGION, ('Minuit, salle Labrouste', 'Midnight in the Labrouste Room'))

write_level('DALFC2', ('DALF C2 : la Bibliothèque de minuit', 'DALF C2: the Midnight Library'), REGION, 'Romantic Paris', 55, [W1, W2, W3, W4, W5, W6, W7, W8, FINAL_W])
save_translations()
