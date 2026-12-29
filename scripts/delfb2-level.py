# Niveau DELF B2 (français, CECRL B2) : « La Querelle des Contes ». Paris, fin du XVIIe siècle : les partisans des Anciens
# jugent les contes indignes de la littérature. De salon en salon, on rassemble leurs défenseurs, sortis des contes de
# Mme d'Aulnoy (Oiseau bleu, Chatte blanche, Nain jaune, Serpentin vert, Biche au bois, Mouton, Grenouille bienfaisante),
# avant de répondre au Sphinx, champion des Anciens. Mode histoire : voir gen-story.py.
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/delfb2-level.py   (réécrit content/delfb2/delfb2.json)
from fr_common import *

REGION = 'Paris des salons'

# ═════════════════════════ 1 : rue Saint-Benoît — lire un récit, choisir son registre ═════════════════════════
W1 = WORLD('delfb2-w1', ('Le salon de l’Oiseau bleu', 'The Blue Bird’s salon'), REGION,
  ('Lire un récit littéraire au passé simple, situer un fait avant un autre dans l’avenir et choisir le registre qui convient.', 'Read a literary story in the passé simple, place one future event before another and choose the right register.'),
  (('L’Oiseau bleu', 'The Blue Bird'), '&', ('Rue Saint-Benoît, l’Oiseau bleu chante chaque nuit un récit que les savants jugent vulgaire. Lis-le jusqu’au bout et trouve le ton juste : il se posera sur ton épaule.', 'In the rue Saint-Benoît, the Blue Bird sings a story every night that the scholars call vulgar. Read it to the end and strike the right tone: he will settle on your shoulder.')),
  [CH('delfb2-w1-c1', ('Il chanta jusqu’à l’aube', 'He sang until dawn'), [
    LESSON('fr-passe-simple', ('Il fut, elle vit : le passé simple', 'Il fut, elle vit: the passé simple'), ('Reconnaître le temps des récits écrits.', 'Recognise the tense of written stories.'), 11, [
        'Novels, tales and history books use the passé simple where speech uses the passé composé: il entra = il est entré. You need to recognise it, not to say it.',
        'Verbs in -er: il parla, ils parlèrent. Most others: il finit, ils finirent; il voulut, ils voulurent. Venir and tenir are special: il vint, ils tinrent. The il and ils forms are by far the most common.',
        'Learn these on sight: il fut (être), il eut (avoir), il fit (faire), il vit (voir), il prit (prendre), il dut (devoir), il put (pouvoir). The imparfait still paints the background: Il pleuvait quand elle sortit.',
      ], [
        FG('ps-er', 'il parla / ils parlèrent', 'he spoke / they spoke (passé simple)'),
        FG('ps-fut', 'il fut / il eut', 'he was / he had (passé simple)'),
        FG('ps-fit', 'il fit / il vit', 'he did / he saw (passé simple)'),
        FG('ps-vint', 'il vint / il prit', 'he came / he took (passé simple)'),
        F('le-recit', 'le récit', 'the narrative, the account'),
        F('l-ecrivain', 'l’écrivain / l’écrivaine', 'the writer'),
        F('l-aube', 'l’aube', 'dawn'),
        F('s-ecrier', 's’écrier', 'to exclaim, to cry out'),
        F('s-emparer', 's’emparer de', 'to seize, to take hold of'),
      ], [
        x('L’oiseau se posa sur la fenêtre et attendit que la princesse s’éveille.', 'The bird settled on the window and waited for the princess to wake up.'),
        x('« Qui êtes-vous ? » s’écria-t-elle. Il ne répondit rien.', '“Who are you?” she cried. He made no reply.'),
      ], [
        fill('Which form means the same as « a fait » in a novel?', 'Le roi ＿ construire une tour.', ['fit', 'fut', 'faisait'], 'Faire → il fit. Il fut is être.', 'The king had a tower built.'),
        fill(COMPLETE, 'Elle ouvrit la porte et ＿ un oiseau bleu.', ['vit', 'vint', 'vécut'], 'Voir → elle vit. Vint is venir, vécut is vivre.', 'She opened the door and saw a blue bird.'),
        fill(COMPLETE, 'Ils se ＿ et eurent beaucoup d’enfants.', ['marièrent', 'marient', 'marier'], 'The classic ending of tales: -er verbs take -èrent with ils.', 'They got married and had many children.'),
        tf('Il fut roi pendant trente ans.', 'He is still king.', False, 'Fut is the passé simple of être: the reign is over.'),
      ]),
    LESSON('fr-futur-anterieur', ('Quand tu auras fini : le futur antérieur', 'Quand tu auras fini: the future perfect'), ('Dire ce qui sera déjà fait à un moment de l’avenir.', 'Say what will already be done by some point in the future.'), 9, [
        'The futur antérieur is avoir or être in the future + past participle: j’aurai fini, elle sera partie. It shows that one future action comes before another.',
        'After quand, lorsque, dès que, une fois que, French uses it where English uses the present perfect: Je t’appellerai quand j’aurai lu ton texte = when I have read your text.',
        'With d’ici, it sets a deadline: D’ici lundi, nous aurons terminé. It can also express a guess about the past: Il n’est pas là ? Il aura manqué son train (he must have missed his train).',
      ], [
        FG('fa-avoir', 'j’aurai fini', 'I will have finished'),
        FG('fa-etre', 'elle sera partie', 'she will have left'),
        FG('une-fois-que', 'une fois que', 'once (something is done)'),
        FG('d-ici', 'd’ici lundi / d’ici là', 'by Monday / by then'),
        F('lorsque', 'lorsque', 'when (written style)'),
        F('achever', 'achever', 'to complete, to bring to an end'),
        F('le-delai', 'le délai', 'the time limit, the deadline'),
        F('publier', 'publier', 'to publish'),
        F('le-manuscrit', 'le manuscrit', 'the manuscript'),
      ], [
        x('Dès que vous aurez signé, nous publierons le manuscrit.', 'As soon as you have signed, we will publish the manuscript.'),
        x('D’ici la fin du mois, elle aura achevé son troisième roman.', 'By the end of the month, she will have completed her third novel.'),
      ], [
        fill(CHOOSE, 'Tu pourras sortir quand tu ＿ tes devoirs.', ['auras fini', 'as fini', 'avais fini'], 'Two future actions, one before the other: futur antérieur.', 'You can go out when you have finished your homework.'),
        fill(CHOOSE, 'Une fois que les invités ＿ partis, nous rangerons.', ['seront', 'auront', 'étaient'], 'Partir takes être: seront partis.', 'Once the guests have left, we will tidy up.'),
        fill(COMPLETE, '＿ demain, le salon aura changé d’avis.', ['D’ici', 'Depuis', 'Pendant'], 'D’ici + a moment in the future = by.', 'By tomorrow, the salon will have changed its mind.'),
        tf('Il aura oublié notre rendez-vous.', 'The speaker is guessing why he is not there.', True, 'The futur antérieur can express a likely explanation: he must have forgotten.'),
      ]),
  ]),
  CH('delfb2-w1-c2', ('Le ton juste', 'The right tone'), [
    LESSON('fr-registres', ('Bouquin, livre, ouvrage : les registres', 'Bouquin, livre, ouvrage: registers'), ('Reconnaître un registre familier, courant ou soutenu.', 'Recognise casual, neutral and formal register.'), 9, [
        'The same thing can be said in three registers: un bouquin (familier), un livre (courant), un ouvrage (soutenu). Bosser, travailler, œuvrer. The exam expects neutral or formal French in writing.',
        'Casual speech drops the ne (Je sais pas), shortens words (t’as, y a) and uses fillers such as du coup, quoi, bref. You will hear them; do not write them in an essay.',
        'Formal signs: inverted questions (Puis-je… ?), nous rather than on, vouloir bien, veuillez + infinitive (please…), and ne without pas after pouvoir, savoir, oser: Je ne saurais vous dire.',
      ], [
        F('le-bouquin', 'le bouquin', 'the book (casual)'),
        F('l-ouvrage', 'l’ouvrage', 'the work, the book (formal)'),
        F('bosser', 'bosser', 'to work (casual)'),
        F('le-boulot', 'le boulot', 'the job (casual)'),
        F('le-type', 'le type', 'the guy (casual)'),
        FG('puis-je', 'Puis-je… ?', 'May I…? (formal)'),
        FG('veuillez', 'veuillez + infinitif', 'please … (formal instruction)'),
        F('du-coup', 'du coup', 'so, as a result (spoken)'),
        F('bref', 'bref', 'in short, anyway'),
      ], [
        x('T’as fini ton bouquin ? — Non, j’ai trop de boulot en ce moment.', 'Have you finished your book? — No, I’ve got too much work on just now.'),
        x('Veuillez patienter. Puis-je vous proposer un siège ?', 'Please wait. May I offer you a seat?'),
      ], [
        fill('Which word fits a formal letter?', 'Votre ＿ a retenu toute notre attention.', ['ouvrage', 'bouquin', 'truc'], 'Ouvrage is formal, bouquin and truc are casual.', 'We read your work with great interest.'),
        fill(COMPLETE, '＿ trouver ci-joint mon curriculum vitæ.', ['Veuillez', 'Voulez', 'Veux'], 'Veuillez + infinitive is the set phrase in letters.', 'Please find my CV attached.'),
        reply('Le directeur', 'Puis-je vous être utile ?', 'You are in a very formal office.', ['Volontiers. Pourriez-vous me renseigner ?', 'Ouais, vas-y, dis-moi tout.', 'T’inquiète, je bosse.'], 'Answer in the same register: vous, conditional, full forms.'),
        tf('Ce type bosse trop.', 'This sentence would suit an official report.', False, 'Type and bosser are casual. In a report: Cet homme travaille trop.'),
      ]),
  ])])

# ═════════════════════════ 2 : le théâtre — condenser, relier, critiquer ═════════════════════════
W2 = WORLD('delfb2-w2', ('Au théâtre de la Chatte blanche', 'At the White Cat’s theatre'), REGION,
  ('Condenser ses phrases avec le participe présent, relier avec lequel et auquel, et critiquer un spectacle.', 'Condense sentences with the present participle, link them with lequel and auquel, and review a show.'),
  (('La Chatte blanche', 'The White Cat'), ';', ('Des mains sans corps lèvent le rideau, et la Chatte blanche attend la critique. Pas de « j’aime » ni de « c’est nul » : elle exige des phrases bien liées et un jugement argumenté.', 'Bodiless hands raise the curtain, and the White Cat is waiting for the reviews. No “I like it” or “it’s rubbish”: she demands well-linked sentences and a reasoned judgement.')),
  [CH('delfb2-w2-c1', ('Le rideau se lève', 'The curtain rises'), [
    LESSON('fr-participe-present', ('Ayant faim, étant seul : les participes', 'Ayant faim, étant seul: participles'), ('Condenser une phrase avec un participe.', 'Condense a sentence with a participle.'), 10, [
        'The participe présent (nous stem + -ant, without en) replaces qui + verb: les personnes habitant ici = qui habitent ici. It also gives a reason: Étant malade, elle n’a pas joué. It never agrees and belongs to writing.',
        'For an earlier action, use ayant or étant + past participle: Ayant perdu son billet, il n’a pas pu entrer. Étant arrivée en retard, elle est restée debout. Étant is often dropped: Arrivée en retard, elle…',
        'Used as an adjective, the -ant form does agree: une histoire passionnante, des scènes surprenantes. Spelling may differ: fatiguant (tiring someone) but fatigant (tiring).',
      ], [
        FG('part-present', 'habitant / ayant / étant', 'living / having / being (participle, no agreement)'),
        FG('ayant-fini', 'ayant fini', 'having finished'),
        FG('adj-verbal', 'passionnant / passionnante', 'fascinating (adjective, agrees)'),
        F('le-comedien', 'le comédien / la comédienne', 'the actor / the actress'),
        F('la-scene', 'la scène', 'the stage, the scene'),
        F('la-piece-theatre', 'la pièce de théâtre', 'the play'),
        F('le-public', 'le public', 'the audience'),
        F('decevant', 'décevant / décevante', 'disappointing'),
        F('applaudir', 'applaudir', 'to applaud'),
      ], [
        x('Le comédien principal étant malade, la représentation est annulée.', 'As the lead actor is ill, the performance is cancelled.'),
        x('Ayant oublié son texte, elle a improvisé une scène surprenante.', 'Having forgotten her lines, she improvised a surprising scene.'),
      ], [
        fill(CHOOSE, 'Les spectateurs ＿ un billet peuvent entrer.', ['ayant', 'ayants', 'en ayant'], 'It replaces qui ont: participe présent, no agreement, no en.', 'Spectators with a ticket may go in.'),
        fill(CHOOSE, 'Quelle soirée ＿ !', ['fatigante', 'fatiguant', 'fatigué'], 'An adjective here: it agrees with soirée and loses the u.', 'What a tiring evening!'),
        fill(CHOOSE, '＿ raté le début, je n’ai rien compris.', ['Ayant', 'Étant', 'Avoir'], 'Rater takes avoir: ayant raté = having missed.', 'Having missed the beginning, I didn’t understand a thing.'),
        tf('Ne connaissant personne, il est parti tôt.', 'He left early because he knew nobody.', True, 'The participle gives the reason: as he knew nobody.'),
      ]),
    LESSON('fr-relatifs-composes', ('La raison pour laquelle… : lequel, auquel, duquel', 'La raison pour laquelle…: lequel, auquel, duquel'), ('Relier deux idées après une préposition.', 'Link two ideas after a preposition.'), 11, [
        'After a preposition, a thing is picked up by lequel, laquelle, lesquels, lesquelles: la scène sur laquelle il joue, l’outil avec lequel elle travaille. For a person, qui is more natural: l’ami avec qui je suis venu.',
        'With à and de they merge: à + lequel → auquel, à + lesquels → auxquels, de + lequel → duquel, de + lesquelles → desquelles. But à laquelle and de laquelle stay in two words. Le projet auquel je pense.',
        'For a plain de, keep dont (la pièce dont je parle). Use duquel after a longer preposition: près de, à côté de, au cours de: le théâtre à côté duquel j’habite.',
      ], [
        FG('sur-laquelle', 'sur lequel / sur laquelle', 'on which'),
        FG('auquel', 'auquel / à laquelle', 'to which, that … to'),
        FG('duquel', 'à côté duquel / de laquelle', 'next to which'),
        FG('raison-laquelle', 'la raison pour laquelle', 'the reason why'),
        F('le-decor', 'le décor', 'the set, the scenery'),
        F('le-metteur', 'le metteur en scène / la metteuse en scène', 'the stage director'),
        F('assister', 'assister à', 'to attend, to be present at'),
        F('faire-allusion', 'faire allusion à', 'to refer to, to hint at'),
        F('la-representation', 'la représentation', 'the performance'),
      ], [
        x('Voici le décor dans lequel l’histoire se déroule.', 'Here is the set in which the story takes place.'),
        x('La scène à laquelle vous faites allusion a été supprimée.', 'The scene you are referring to has been cut.'),
      ], [
        fill(CHOOSE, 'C’est un spectacle ＿ je m’intéresse beaucoup.', ['auquel', 'lequel', 'dont'], 'S’intéresser à + un spectacle → auquel.', 'It’s a show I’m very interested in.'),
        fill(CHOOSE, 'La chaise sur ＿ il est assis est cassée.', ['laquelle', 'lequel', 'que'], 'Sur + la chaise → sur laquelle.', 'The chair he is sitting on is broken.'),
        fill(CHOOSE, 'Le parc près ＿ nous habitons ferme à vingt heures.', ['duquel', 'dont', 'auquel'], 'After près de, dont is impossible: près duquel.', 'The park we live near closes at eight.'),
        order('That is the reason why I refused.', ['C’est', 'la raison', 'pour laquelle', 'j’ai refusé.'], 'La raison → pour laquelle, feminine.'),
      ]),
  ]),
  CH('delfb2-w2-c2', ('La plume du critique', 'The critic’s pen'), [
    LESSON('fr-critique', ('Un chef-d’œuvre ? : critiquer une œuvre', 'Un chef-d’œuvre?: reviewing a work'), ('Présenter une œuvre et donner un jugement nuancé.', 'Present a work and give a balanced judgement.'), 9, [
        'To present: Il s’agit de + noun (It is about…; the subject is always il), L’intrigue se déroule à… (the plot takes place in…), Le film traite de… (deals with…).',
        'To judge: un chef-d’œuvre, une réussite, bouleversant (deeply moving), captivant; or un échec, ennuyeux, prévisible (predictable), sans intérêt. Tone it down with plutôt, un tantinet, quelque peu.',
        'A balanced review praises, then qualifies: Si les acteurs sont excellents, le scénario, lui, manque de rythme. Here si does not mean if: it contrasts (while…).',
      ], [
        F('le-chef-d-oeuvre', 'le chef-d’œuvre', 'the masterpiece'),
        FG('il-s-agit-de', 'il s’agit de', 'it is about, it is a matter of'),
        F('l-intrigue', 'l’intrigue', 'the plot'),
        F('se-derouler', 'se dérouler', 'to take place, to unfold'),
        F('bouleversant', 'bouleversant / bouleversante', 'deeply moving'),
        F('previsible', 'prévisible', 'predictable'),
        F('l-echec', 'l’échec', 'the failure'),
        F('manquer-de', 'manquer de', 'to lack'),
        F('la-critique', 'la critique', 'the review, criticism'),
      ], [
        x('Il s’agit d’une comédie dont l’intrigue se déroule à Paris.', 'It’s a comedy whose plot is set in Paris.'),
        x('Si le début est captivant, la fin reste prévisible et manque de rythme.', 'While the beginning is gripping, the end is predictable and lacks pace.'),
      ], [
        fill(COMPLETE, 'Dans ce roman, ＿ d’une famille de musiciens.', ['il s’agit', 'le roman s’agit', 'ça agit'], 'Il s’agit de is impersonal: the subject can only be il.', 'This novel is about a family of musicians.'),
        fill(COMPLETE, 'On devine tout dès la première scène : c’est ＿.', ['prévisible', 'bouleversant', 'captivant'], 'If you can guess everything, it is predictable.', 'You can guess everything from the first scene: it’s predictable.'),
        tf('Si la musique est superbe, le texte, lui, est faible.', 'The speaker liked everything.', False, 'Here si contrasts: the music is superb, but the text is weak.'),
        reply('La Chatte blanche', 'Eh bien, qu’avez-vous pensé de ma pièce ?', 'She wants an honest but polite answer.', ['Elle est captivante, même si la fin manque un peu de rythme.', 'C’est nul, point final.', 'Il s’agit de moi.'], 'Praise first, then qualify: that is a balanced judgement.'),
      ]),
  ])])

# ═════════════════════════ 3 : le Pont au Change — causes, conséquences, argent ═════════════════════════
W3 = WORLD('delfb2-w3', ('Le comptoir du Nain jaune', 'The Yellow Dwarf’s counter'), REGION,
  ('Nuancer une cause, montrer une conséquence et parler d’argent et de consommation.', 'Express shades of cause, show consequences and talk about money and consumption.'),
  (('Le Nain jaune', 'The Yellow Dwarf'), '…', ('Sur le Pont au Change, le Nain jaune prête à tout le monde et n’oublie aucune dette. Remonte de l’effet à la cause, lis les petites lignes, et il te rendra le conte qu’il gardait en gage.', 'On the Pont au Change, the Yellow Dwarf lends to everyone and never forgets a debt. Trace effects back to their causes, read the small print, and he will give back the tale he was holding as security.')),
  [CH('delfb2-w3-c1', ('À qui la faute ?', 'Whose fault is it?'), [
    LESSON('fr-cause-nuance', ('Faute de temps, à force d’efforts : nuancer la cause', 'Faute de temps, à force d’efforts: shades of cause'), ('Expliquer une cause avec précision.', 'Explain a cause precisely.'), 10, [
        'Each link word adds something: faute de (for lack of), à force de (by dint of repeating), en raison de (owing to, official), suite à (following), sous prétexte de or que (on the pretext of: you do not believe it).',
        'Known reason, placed first: comme, puisque (since, as you know), étant donné que, vu que (given that). Comme il pleuvait, nous sommes rentrés. Puisque tu insistes, j’accepte.',
        'D’autant plus que adds a stronger reason: Je suis content, d’autant plus que je ne m’y attendais pas (all the more so because…). Ce n’est pas que + subjunctive… mais rejects a reason: Ce n’est pas que je sois fatigué, mais…',
      ], [
        FG('faute-de', 'faute de', 'for lack of'),
        FG('a-force-de', 'à force de', 'by doing (something) again and again'),
        FG('en-raison-de', 'en raison de', 'owing to'),
        FG('sous-pretexte', 'sous prétexte que', 'on the pretext that'),
        FG('puisque', 'puisque', 'since, seeing that'),
        FG('etant-donne-que', 'étant donné que', 'given that'),
        FG('d-autant-plus-que', 'd’autant plus que', 'all the more so because'),
        F('la-dette', 'la dette', 'the debt'),
        F('insister', 'insister', 'to insist'),
      ], [
        x('Faute de moyens, le théâtre a fermé ses portes.', 'For lack of funds, the theatre has closed its doors.'),
        x('Il refuse de payer sous prétexte qu’il n’a rien signé.', 'He refuses to pay on the pretext that he signed nothing.'),
      ], [
        fill(CHOOSE, '＿ répéter, elle a fini par apprendre le poème.', ['À force de', 'Faute de', 'En raison de'], 'À force de + infinitive: repeated effort leads to a result.', 'By repeating it over and over, she ended up learning the poem.'),
        fill(CHOOSE, 'Le vol est retardé ＿ mauvais temps.', ['en raison du', 'à force du', 'faute du'], 'En raison de: neutral, official cause.', 'The flight is delayed owing to bad weather.'),
        fill(CHOOSE, '＿ tu sais tout, explique-nous !', ['Puisque', 'Faute de', 'À cause de'], 'Puisque gives a reason the other person already knows.', 'Since you know everything, explain it to us!'),
        tf('Il est parti sous prétexte qu’il était malade.', 'The speaker believes he was ill.', False, 'Sous prétexte que: the speaker doubts the reason given.'),
      ]),
    LESSON('fr-consequence-verbes', ('D’où, au point que, entraîner : la conséquence', 'D’où, au point que, entraîner: consequences'), ('Montrer l’effet d’un événement.', 'Show the effect of an event.'), 9, [
        'Verbs of consequence avoid repeating donc: causer, provoquer (to cause, suddenly), entraîner (to lead to), permettre de (to make possible). La hausse des prix a entraîné une baisse des ventes.',
        'Link words: par conséquent, de sorte que (so that), au point que (to such an extent that), d’où + noun, without a verb: Il a tout perdu, d’où sa colère (hence his anger).',
        'De sorte que + indicative is a result; + subjunctive is an aim: Il a parlé fort, de sorte que tout le monde a entendu (and they did) / de sorte que tout le monde entende (so that they would).',
      ], [
        F('entrainer', 'entraîner', 'to lead to, to bring about'),
        F('provoquer', 'provoquer', 'to cause, to trigger'),
        F('par-consequent', 'par conséquent', 'consequently'),
        FG('de-sorte-que', 'de sorte que', 'so that, in such a way that'),
        FG('au-point-que', 'au point que', 'to such an extent that'),
        FG('d-ou', 'd’où + nom', 'hence (+ noun)'),
        F('la-hausse', 'la hausse', 'the rise'),
        F('la-baisse', 'la baisse', 'the fall, the drop'),
        F('la-crise', 'la crise', 'the crisis'),
      ], [
        x('La crise a provoqué la fermeture de nombreuses boutiques.', 'The crisis caused many shops to close.'),
        x('Le pain a augmenté, d’où le mécontentement de la population.', 'Bread has gone up, hence the people’s discontent.'),
      ], [
        fill(COMPLETE, 'Ses retards répétés ont ＿ son renvoi.', ['entraîné', 'évité', 'empêché'], 'Entraîner = to lead to. Éviter and empêcher would mean he kept his job.', 'His repeated lateness led to his dismissal.'),
        fill(COMPLETE, 'Il n’avait pas mangé, ＿ sa mauvaise humeur.', ['d’où', 'donc', 'de sorte que'], 'Before a noun with no verb: d’où.', 'He hadn’t eaten, hence his bad mood.'),
        fill(CHOOSE, 'Il s’est tu, de sorte que personne n’＿ rien su.', ['a', 'ait', 'aura'], 'A real result: indicative.', 'He kept quiet, so nobody knew anything.'),
        tf('Elle travaille au point qu’elle en oublie de manger.', 'She works so much that she forgets to eat.', True, 'Au point que shows how far it goes.'),
      ]),
  ]),
  CH('delfb2-w3-c2', ('Les petites lignes', 'The small print'), [
    LESSON('fr-consommation', ('Consommer moins, consommer mieux : l’argent', 'Consommer moins, consommer mieux: money'), ('Parler de budget, d’achats et de publicité.', 'Talk about budgets, shopping and advertising.'), 9, [
        'Spending: dépenser, faire des économies, un budget, le pouvoir d’achat (purchasing power), être à découvert (overdrawn). Afford has no single verb: Je ne peux pas me permettre ce voyage, or Je n’ai pas les moyens.',
        'Consumer habits: acheter d’occasion (second-hand), faire réparer, la durée de vie (lifespan), le gaspillage (waste). Someone who rejects advertising may denounce la surconsommation.',
        'Numbers that sell: une réduction de 20 %, à moitié prix (half price), hors taxes. Coûter les yeux de la tête = to cost an arm and a leg.',
      ], [
        F('depenser', 'dépenser', 'to spend (money)'),
        F('le-pouvoir-d-achat', 'le pouvoir d’achat', 'purchasing power'),
        FG('avoir-les-moyens', 'avoir les moyens de', 'to be able to afford to'),
        F('d-occasion', 'd’occasion', 'second-hand'),
        F('le-gaspillage', 'le gaspillage', 'waste, wastefulness'),
        F('la-publicite', 'la publicité', 'advertising, the advert'),
        F('le-consommateur', 'le consommateur / la consommatrice', 'the consumer'),
        F('l-emprunt', 'l’emprunt', 'the loan'),
        F('les-yeux-de-la-tete', 'coûter les yeux de la tête', 'to cost an arm and a leg'),
      ], [
        x('Nous n’avons pas les moyens d’acheter une voiture neuve ; nous en cherchons une d’occasion.', 'We can’t afford to buy a new car; we are looking for a second-hand one.'),
        x('La publicité pousse les consommateurs à dépenser plus que nécessaire.', 'Advertising pushes consumers to spend more than they need to.'),
      ], [
        fill(COMPLETE, 'Ce sac coûte les yeux de la ＿ !', ['tête', 'main', 'bouche'], 'Coûter les yeux de la tête: literally, the eyes in your head.', 'This bag costs an arm and a leg!'),
        fill(COMPLETE, 'Les prix montent, mais pas les salaires : le ＿ diminue.', ['pouvoir d’achat', 'gaspillage', 'consommateur'], 'Purchasing power is what your wages allow you to buy.', 'Prices are rising but wages are not: purchasing power is falling.'),
        tf('Elle s’habille presque uniquement d’occasion.', 'She mostly buys used clothes.', True, 'D’occasion = second-hand.'),
        reply('Le Nain jaune', 'Signez ici ! Vous rembourserez… plus tard.', 'He hands you a contract with very small print.', ['Je préfère lire le contrat avant de m’engager.', 'Je l’ai déjà acheté d’occasion.', 'Mes yeux sont dans ma tête.'], 'S’engager = to commit yourself: read first.'),
      ]),
  ])])

# ═════════════════════════ 4 : le Palais-Royal — concessions, conditions, négociation ═════════════════════════
W4 = WORLD('delfb2-w4', ('Le pacte de Serpentin vert', 'The Green Serpent’s pact'), REGION,
  ('Faire une concession, poser des conditions et négocier un compromis.', 'Make a concession, set conditions and negotiate a compromise.'),
  (('Le Serpentin vert', 'The Green Serpent'), '±', ('Dans les jardins du Palais-Royal, le Serpentin vert veut bien t’aider, à condition que tu ne cherches pas à voir son visage. Concède, négocie, tiens parole : c’est ainsi que l’on convainc un serpent.', 'In the gardens of the Palais-Royal, the Green Serpent is willing to help you, provided that you don’t try to see his face. Concede, negotiate, keep your word: that is how you win over a serpent.')),
  [CH('delfb2-w4-c1', ('Quoi que l’on dise', 'Whatever people say'), [
    LESSON('fr-concession-b2', ('Quel que soit, quoique, quitte à : la concession', 'Quel que soit, quoique, quitte à: concession'), ('Reconnaître un fait sans changer d’avis.', 'Admit a fact without changing your mind.'), 11, [
        'Quoique + subjunctive = bien que. Do not confuse it with quoi que (two words, whatever): Quoi que tu fasses, il sera mécontent. Also: où que tu ailles (wherever), qui que ce soit (anyone at all).',
        'Whatever + noun is quel que soit, which agrees: quel que soit le prix, quelle que soit la raison, quels que soient les risques.',
        'Quitte à + infinitive accepts a risk: Je dirai la vérité, quitte à déplaire (even if it means upsetting people). Certes… mais admits a point first: Certes, c’est cher, mais c’est solide.',
      ], [
        FG('quoique', 'quoique + subjonctif', 'though, although (one word)'),
        FG('quoi-que', 'quoi que + subjonctif', 'whatever (one does)'),
        FG('quel-que-soit', 'quel que soit / quelle que soit', 'whatever the … may be'),
        FG('ou-que', 'où que + subjonctif', 'wherever'),
        FG('quitte-a', 'quitte à + infinitif', 'even if it means doing'),
        FG('certes-mais', 'certes… mais', 'admittedly … but'),
        F('le-risque', 'le risque', 'the risk'),
        F('les-apparences', 'les apparences', 'appearances'),
        F('mefiant', 'méfiant / méfiante', 'suspicious, wary'),
      ], [
        x('Quelles que soient les apparences, je lui fais confiance.', 'Whatever the appearances, I trust him.'),
        x('Il a décidé de tout dire, quitte à perdre ses amis.', 'He decided to tell all, even if it meant losing his friends.'),
      ], [
        fill(CHOOSE, '＿ soit la réponse, prévenez-moi.', ['Quelle que', 'Quel que', 'Quoique'], 'La réponse is feminine: quelle que soit.', 'Whatever the answer is, let me know.'),
        fill(CHOOSE, '＿ tu dises, je ne changerai pas d’avis.', ['Quoi que', 'Quoique', 'Quel que'], 'Whatever you say: quoi que, two words.', 'Whatever you say, I won’t change my mind.'),
        fill(CHOOSE, 'Où que nous ＿, il nous retrouve.', ['allions', 'allons', 'irons'], 'Où que + subjunctive.', 'Wherever we go, he finds us.'),
        tf('Partons plus tôt, quitte à attendre sur place.', 'The speaker accepts that they may have to wait.', True, 'Quitte à = even if it means waiting there.'),
      ]),
    LESSON('fr-conditions', ('À condition que, à moins que : poser ses conditions', 'À condition que, à moins que: setting conditions'), ('Accepter ou refuser sous conditions.', 'Accept or refuse on certain conditions.'), 10, [
        'With the subjunctive: à condition que (provided that), pourvu que (as long as), à moins que (unless, often with a ne that is not negative): Nous sortirons, à moins qu’il ne pleuve.',
        'Same subject: à condition de, à moins de + infinitive. Vous pouvez entrer à condition de vous taire.',
        'With the conditional: au cas où (in case): Prends un parapluie au cas où il pleuvrait. With the indicative: sauf si (except if). In speech: sinon (otherwise), autrement.',
      ], [
        FG('a-condition-que', 'à condition que + subjonctif', 'provided that'),
        FG('a-moins-que', 'à moins que + (ne) subjonctif', 'unless'),
        FG('au-cas-ou', 'au cas où + conditionnel', 'in case'),
        FG('sans-que', 'sans que + subjonctif', 'without (someone) doing'),
        F('sauf-si', 'sauf si', 'except if'),
        F('sinon', 'sinon', 'otherwise, or else'),
        F('exiger', 'exiger', 'to demand, to require'),
        F('s-engager', 's’engager à', 'to commit to'),
        F('tenir-parole', 'tenir parole', 'to keep one’s word'),
      ], [
        x('J’accepte, à condition que vous teniez parole.', 'I accept, provided that you keep your word.'),
        x('Note mon numéro au cas où tu aurais un problème.', 'Write down my number in case you have a problem.'),
      ], [
        fill(CHOOSE, 'Tu peux venir à condition que tu ＿ calme.', ['sois', 'es', 'serais'], 'À condition que + subjunctive.', 'You can come provided that you stay calm.'),
        fill(CHOOSE, 'Emporte un livre au cas où tu ＿ attendre.', ['devrais', 'doives', 'devais'], 'Au cas où + conditional, not subjunctive.', 'Take a book in case you have to wait.'),
        fill(CHOOSE, 'Il est entré sans que personne ne le ＿.', ['voie', 'voit', 'verra'], 'Sans que + subjunctive of voir.', 'He came in without anyone seeing him.'),
        tf('Nous partirons samedi, à moins qu’il ne neige.', 'If it snows, they will leave.', False, 'À moins que = unless: snow would stop them. This ne is not a negation.'),
      ]),
  ]),
  CH('delfb2-w4-c2', ('Trouver un terrain d’entente', 'Finding common ground'), [
    LESSON('fr-negocier', ('Couper la poire en deux : négocier', 'Couper la poire en deux: negotiating'), ('Défendre ses intérêts et trouver un compromis.', 'Stand up for your interests and find a compromise.'), 9, [
        'To open: Je comprends votre position, toutefois… To propose: Et si nous partagions les frais ? Que diriez-vous de… ? (What would you say to…?). To hold firm: Je ne peux pas aller plus loin.',
        'To give ground: céder (to give in), faire un geste (to make a goodwill gesture), trouver un terrain d’entente (to find common ground), couper la poire en deux (to split the difference, literally to cut the pear in two).',
        'To settle: Marché conclu ! (It’s a deal!), parvenir à un accord (to reach an agreement). À l’amiable = out of court, on friendly terms.',
      ], [
        F('negocier', 'négocier', 'to negotiate'),
        F('ceder', 'céder', 'to give in, to give way'),
        F('le-compromis', 'le compromis', 'the compromise'),
        F('terrain-d-entente', 'trouver un terrain d’entente', 'to find common ground'),
        F('couper-la-poire', 'couper la poire en deux', 'to split the difference'),
        F('parvenir', 'parvenir à', 'to manage to, to reach'),
        FG('que-diriez-vous', 'Que diriez-vous de… ?', 'What would you say to …?'),
        F('marche-conclu', 'Marché conclu !', 'It’s a deal!'),
        F('faire-un-geste', 'faire un geste', 'to make a goodwill gesture'),
      ], [
        x('Après trois heures de discussion, ils sont parvenus à un accord.', 'After three hours of talks, they reached an agreement.'),
        x('Vous demandez cent euros, j’en propose soixante : coupons la poire en deux.', 'You’re asking a hundred euros, I’m offering sixty: let’s split the difference.'),
      ], [
        reply('Un vendeur', 'Le meuble est à deux cents euros, je ne baisse pas le prix.', 'There is a scratch on the piece of furniture.', ['Il est abîmé : vous pourriez faire un geste, non ?', 'D’accord, coupons le meuble en deux.', 'Je suis parvenu au magasin.'], 'Give a reason, then ask politely for a gesture.'),
        fill(COMPLETE, 'Personne ne veut ＿ : la grève continue.', ['céder', 'exiger', 'insister'], 'Céder = to give in.', 'Nobody wants to give in: the strike goes on.'),
        fill(COMPLETE, 'Que ＿-vous d’un rendez-vous lundi ?', ['diriez', 'disiez', 'dirai'], 'The polite conditional: Que diriez-vous de… ?', 'What would you say to a meeting on Monday?'),
        tf('Ils ont fini par couper la poire en deux.', 'Each side gave up something.', True, 'Couper la poire en deux = to split the difference.'),
      ]),
  ])])

# ═════════════════════════ 5 : le bois de Vincennes — subjonctif passé, relatives, bien-être ═════════════════════════
W5 = WORLD('delfb2-w5', ('La Biche au bois', 'The Doe in the Wood'), REGION,
  ('Exprimer une réaction à un fait passé, employer le subjonctif dans les relatives et parler de santé et de stress.', 'React to a past event, use the subjunctive in relative clauses and talk about health and stress.'),
  (('La Biche au bois', 'The Doe in the Wood'), 'Ÿ', ('Princesse la nuit, Biche le jour, elle fuit dès qu’on l’approche dans le bois de Vincennes. Elle attend quelqu’un qui sache l’écouter et qui soit désolé de ce qu’elle a vécu.', 'A princess by night, a Doe by day, she flees as soon as anyone comes near in the woods of Vincennes. She is waiting for someone who knows how to listen and who is sorry for what she has been through.')),
  [CH('delfb2-w5-c1', ('Sous les arbres', 'Under the trees'), [
    LESSON('fr-subjonctif-passe', ('Je suis désolé qu’elle soit partie : le subjonctif passé', 'Je suis désolé qu’elle soit partie: the past subjunctive'), ('Réagir à ce qui s’est déjà passé.', 'React to something that has already happened.'), 10, [
        'When the action after que is already over, use the past subjunctive: avoir or être in the subjunctive + past participle. Je regrette que tu aies refusé. Je suis ravie qu’il soit venu.',
        'Compare: J’ai peur qu’il parte (that he may leave) and J’ai peur qu’il soit parti (that he has left).',
        'Also after avant que and jusqu’à ce que: Rentrons avant qu’il ne soit trop tard. But après que takes the indicative: après qu’elle est partie.',
      ], [
        FG('subj-passe-avoir', 'que tu aies refusé', '(that) you refused (past subjunctive)'),
        FG('subj-passe-etre', 'qu’elle soit partie', '(that) she has left (past subjunctive)'),
        FG('avant-que', 'avant que + (ne) subjonctif', 'before (someone does)'),
        FG('jusqu-a-ce-que', 'jusqu’à ce que + subjonctif', 'until (something happens)'),
        F('ravi', 'ravi / ravie', 'delighted'),
        F('le-soulagement', 'le soulagement', 'relief'),
        F('la-honte', 'la honte', 'shame'),
        F('deplorer', 'déplorer', 'to deplore, to be very sorry about'),
        F('blesser', 'blesser', 'to hurt, to wound'),
      ], [
        x('Quel soulagement que vous l’ayez retrouvée !', 'What a relief that you have found her!'),
        x('Attends ici jusqu’à ce que je revienne.', 'Wait here until I come back.'),
      ], [
        fill(CHOOSE, 'Je suis étonné qu’il ＿ tout dépensé hier.', ['ait', 'a', 'soit'], 'Dépenser takes avoir: qu’il ait dépensé.', 'I’m surprised that he spent everything yesterday.'),
        fill(CHOOSE, 'Nous regrettons que vous ne ＿ pas venus.', ['soyez', 'ayez', 'êtes'], 'Venir takes être: que vous soyez venus.', 'We are sorry that you didn’t come.'),
        fill(CHOOSE, 'Partons avant qu’il ne ＿ trop tard.', ['soit', 'est', 'sera'], 'Avant que + subjunctive.', 'Let’s go before it’s too late.'),
        tf('J’ai peur qu’elle se soit perdue.', 'The speaker fears that she has already got lost.', True, 'The past subjunctive refers to something that may have already happened.'),
      ]),
    LESSON('fr-subjonctif-relatives', ('Quelqu’un qui sache écouter : le subjonctif après qui et que', 'Quelqu’un qui sache écouter: the subjunctive after qui and que'), ('Décrire ce que l’on cherche ou ce qui est unique.', 'Describe what you are looking for or what is unique.'), 9, [
        'If you do not know whether the person or thing exists, use the subjunctive: Je cherche un guide qui sache l’arabe (any such guide). If it is real, use the indicative: J’ai un guide qui sait l’arabe.',
        'After a superlative, le seul, le premier, l’unique, the subjunctive marks a personal judgement: C’est le plus beau conte que j’aie lu. C’est la seule qui me comprenne.',
        'After a negative: Il n’y a personne qui puisse m’aider. Je ne connais rien qui soit aussi beau.',
      ], [
        FG('chercher-qui-subj', 'je cherche quelqu’un qui + subjonctif', 'I’m looking for someone who … (may not exist)'),
        FG('le-plus-que-subj', 'le plus beau que j’aie vu', 'the most beautiful I have ever seen'),
        FG('le-seul-qui', 'le seul qui + subjonctif', 'the only one who …'),
        FG('personne-qui', 'il n’y a personne qui + subjonctif', 'there is nobody who …'),
        F('unique', 'unique', 'unique, only'),
        F('rare', 'rare', 'rare, uncommon'),
        F('fiable', 'fiable', 'reliable'),
        F('la-qualite', 'la qualité', 'the quality'),
        F('le-defaut', 'le défaut', 'the flaw, the shortcoming'),
      ], [
        x('Nous cherchons une personne qui ait de la patience et qui soit fiable.', 'We are looking for a person who has patience and who is reliable.'),
        x('C’est le bois le plus calme que je connaisse.', 'It’s the quietest wood I know.'),
      ], [
        fill(CHOOSE, 'Je voudrais un appartement qui ＿ un balcon.', ['ait', 'a', 'aura'], 'You do not have it yet, and it may not exist: subjunctive.', 'I would like a flat with a balcony.'),
        fill(CHOOSE, 'J’ai trouvé un appartement qui ＿ un balcon !', ['a', 'ait', 'aie'], 'It exists: indicative.', 'I’ve found a flat with a balcony!'),
        fill(CHOOSE, 'Tu es le seul à qui je ＿ parler.', ['puisse', 'pouvoir', 'pu'], 'Le seul… + subjunctive: que je puisse.', 'You’re the only one I can talk to.'),
        order('It’s the best film I have ever seen.', ['C’est', 'le meilleur film', 'que j’aie', 'jamais vu.'], 'Superlative + que + subjunctive.'),
      ]),
  ]),
  CH('delfb2-w5-c2', ('Reprendre son souffle', 'Catching one’s breath'), [
    LESSON('fr-sante-stress', ('Prendre du recul : santé, stress et sommeil', 'Prendre du recul: health, stress and sleep'), ('Parler de bien-être et conseiller avec tact.', 'Talk about well-being and give tactful advice.'), 9, [
        'Symptoms: être épuisé (exhausted), débordé (snowed under), l’insomnie, l’angoisse (anxiety). Causes: le surmenage (overwork), le manque de sommeil.',
        'Remedies: prendre du recul (to step back), se détendre (to relax), lever le pied (to ease off), se confier à quelqu’un (to open up to someone), consulter un médecin.',
        'Tactful advice: Tu ferais mieux de + infinitive (You’d better…), Il vaudrait mieux que + subjunctive, Et si tu essayais de… ? Avoid Il faut que with someone who is already under pressure.',
      ], [
        F('epuise', 'épuisé / épuisée', 'exhausted'),
        F('deborde', 'débordé / débordée', 'snowed under'),
        F('le-surmenage', 'le surmenage', 'overwork'),
        F('le-sommeil', 'le sommeil', 'sleep'),
        F('se-detendre', 'se détendre', 'to relax'),
        F('prendre-du-recul', 'prendre du recul', 'to step back, to get some perspective'),
        F('se-confier', 'se confier à', 'to open up to, to confide in'),
        FG('ferais-mieux-de', 'tu ferais mieux de + infinitif', 'you had better …'),
        FG('il-vaudrait-mieux', 'il vaudrait mieux que + subjonctif', 'it would be better if …'),
      ], [
        x('Tu as l’air épuisée. Tu ferais mieux de lever le pied quelques jours.', 'You look exhausted. You’d better ease off for a few days.'),
        x('Il vaudrait mieux que vous consultiez un médecin.', 'It would be better if you saw a doctor.'),
      ], [
        fill(CHOOSE, 'Il vaudrait mieux que tu te ＿ tôt.', ['couches', 'coucherais', 'coucher'], 'Il vaudrait mieux que + subjunctive.', 'It would be better if you went to bed early.'),
        fill(COMPLETE, 'Avec trois dossiers à rendre demain, je suis ＿.', ['débordé', 'détendu', 'ravi'], 'Débordé = snowed under.', 'With three files due tomorrow, I’m snowed under.'),
        reply('Un collègue', 'Je ne dors plus, je pense au travail toute la nuit…', 'Your colleague needs tactful advice.', ['Tu ferais mieux d’en parler à un médecin.', 'Tu ferais mieux de dormir au travail.', 'Moi, je dors très bien, merci.'], 'Tu ferais mieux de + infinitive.'),
        tf('Elle devrait prendre du recul.', 'She should think about it from a certain distance.', True, 'Prendre du recul = to step back and get some perspective.'),
      ]),
  ])])

# ═════════════════════════ 6 : la place Royale — rapporter, faire faire, vivre en société ═════════════════════════
W6 = WORLD('delfb2-w6', ('Le Mouton de la place Royale', 'The Ram of the place Royale'), REGION,
  ('Rapporter une position avec le verbe juste, dire qui fait faire quoi, et parler de citoyenneté.', 'Report a position with the right verb, say who gets what done, and talk about citizenship.'),
  (('Le Mouton royal', 'The Royal Ram'), '=', ('Ce Mouton était roi avant qu’une fée ne le punisse. Il en a gardé une idée : une loi doit être la même pour tous. Rapporte fidèlement chaque voix de la place, et il donnera la sienne aux contes.', 'This Ram was a king before a fairy punished him. He kept one idea from it: a law must be the same for all. Report every voice on the square faithfully, and he will give his own to the tales.')),
  [CH('delfb2-w6-c1', ('Chacun sa version', 'Everyone has a version'), [
    LESSON('fr-verbes-introducteurs', ('Il nie, elle reconnaît : le verbe juste', 'Il nie, elle reconnaît: choosing the right verb'), ('Rapporter une position en montrant l’intention.', 'Report a position and show the intention behind it.'), 10, [
        'Dire says little. Prétendre = to claim (you have doubts; it does not mean “pretend”, which is faire semblant). Reconnaître = to admit, nier = to deny, souligner = to stress, rappeler = to point out again.',
        'Constructions: nier avoir fait (deny doing), reprocher à quelqu’un de + infinitive, accuser quelqu’un de + infinitive, inciter quelqu’un à + infinitive. If the action is over: Il l’accuse d’avoir menti.',
        'A named source with a neutral tone: d’après, aux yeux de (in the eyes of), l’auteur estime que… (the author considers that…). Your summary must not add your own opinion.',
      ], [
        F('pretendre', 'prétendre', 'to claim (without proof)'),
        F('nier', 'nier', 'to deny'),
        F('souligner', 'souligner', 'to stress, to underline'),
        F('estimer', 'estimer', 'to consider, to be of the opinion'),
        FG('reprocher-de', 'reprocher à quelqu’un de', 'to blame someone for'),
        FG('accuser-de', 'accuser quelqu’un de', 'to accuse someone of'),
        F('inciter', 'inciter à', 'to encourage to, to urge to'),
        FG('faire-semblant', 'faire semblant de', 'to pretend to'),
        FG('aux-yeux-de', 'aux yeux de', 'in the eyes of'),
      ], [
        x('Le ministre nie avoir reçu cette lettre.', 'The minister denies having received this letter.'),
        x('On lui reproche de ne pas avoir consulté les habitants.', 'He is blamed for not having consulted the residents.'),
      ], [
        fill(COMPLETE, 'Il ＿ être médecin, mais personne ne l’a jamais vu soigner.', ['prétend', 'reconnaît', 'nie'], 'Prétendre: he claims it, and the speaker doubts it.', 'He claims to be a doctor, but nobody has ever seen him treat anyone.'),
        fill(CHOOSE, 'Elle l’accuse ＿ copié son texte.', ['d’avoir', 'avoir', 'à avoir'], 'Accuser quelqu’un de + past infinitive.', 'She accuses him of having copied her text.'),
        fill(CHOOSE, 'Cette campagne incite les jeunes ＿ voter.', ['à', 'de', 'pour'], 'Inciter quelqu’un à + infinitive.', 'This campaign encourages young people to vote.'),
        tf('Le voleur a nié.', 'The thief confessed.', False, 'Nier = to deny. He did the opposite.'),
      ]),
    LESSON('fr-faire-faire', ('Faire faire, se faire voler, laisser dire', 'Faire faire, se faire voler, laisser dire'), ('Dire qui fait agir qui.', 'Say who makes whom do what.'), 10, [
        'Faire + infinitive = to have something done, or to make someone do something: Je fais réparer ma voiture. Il fait rire tout le monde. The participle fait never agrees here: Je les ai fait attendre.',
        'Se faire + infinitive often has a passive meaning, usually unpleasant: Il s’est fait voler son téléphone (He had his phone stolen). Se voir is its formal cousin: Elle s’est vu refuser l’entrée (She was refused entry).',
        'Laisser + infinitive = to let: Laisse-le parler. With pronouns, they go before faire: Je le lui ferai lire (I’ll have him read it).',
      ], [
        FG('faire-inf', 'faire + infinitif', 'to have (something) done, to make (someone) do'),
        FG('se-faire-inf', 'se faire + infinitif', 'to get (something done to you)'),
        FG('se-voir-inf', 'se voir refuser', 'to be refused (formal)'),
        FG('laisser-inf', 'laisser + infinitif', 'to let (someone) do'),
        F('obliger', 'obliger à', 'to force to'),
        F('autoriser', 'autoriser à', 'to authorise to, to allow to'),
        F('soigner', 'soigner', 'to treat, to look after (a patient)'),
        F('respecter', 'respecter', 'to respect, to comply with'),
        F('la-loi', 'la loi', 'the law'),
      ], [
        x('La mairie fait planter cent arbres sur la place.', 'The city council is having a hundred trees planted on the square.'),
        x('Il s’est fait arrêter pour excès de vitesse.', 'He got pulled over for speeding.'),
      ], [
        fill(CHOOSE, 'Je me suis ＿ couper les cheveux.', ['fait', 'faite', 'faits'], 'Before an infinitive, fait never agrees.', 'I had my hair cut.'),
        fill(CHOOSE, 'Ne ＿ pas les enfants jouer sur la route.', ['laisse', 'fais', 'vois'], 'Laisser + infinitive = to let.', 'Don’t let the children play on the road.'),
        tf('Nous faisons construire une maison.', 'They are building it with their own hands.', False, 'Faire construire: someone else builds it for them.'),
        order('She had her bag stolen on the train.', ['Elle s’est fait', 'voler', 'son sac', 'dans le train.'], 'Se faire + infinitive for something that happens to you.'),
      ]),
  ]),
  CH('delfb2-w6-c2', ('La voix de chacun', 'Everyone’s voice'), [
    LESSON('fr-citoyen', ('Voter, manifester, débattre : la vie citoyenne', 'Voter, manifester, débattre: civic life'), ('Parler de droits, de lois et d’engagement.', 'Talk about rights, laws and commitment.'), 9, [
        'Institutions: le maire (mayor), le député (MP), l’Assemblée nationale (the parliament that votes on laws). Les élections, un électeur, un parti. Citizens have des droits (rights) and des devoirs (duties).',
        'To act: voter, signer une pétition, manifester (to demonstrate), faire grève (to go on strike), s’engager pour une cause.',
        'Careful with false friends: une manifestation is a demonstration (or an event), la politique is politics or a policy, un syndicat is a trade union.',
      ], [
        F('le-citoyen', 'le citoyen / la citoyenne', 'the citizen'),
        F('le-droit', 'le droit', 'the right, the law (as a subject)'),
        F('le-devoir', 'le devoir', 'the duty'),
        F('l-egalite', 'l’égalité', 'equality'),
        F('voter', 'voter', 'to vote'),
        F('l-electeur', 'l’électeur / l’électrice', 'the voter'),
        F('manifester', 'manifester', 'to demonstrate, to protest'),
        F('la-greve', 'la grève', 'the strike'),
        F('le-syndicat', 'le syndicat', 'the trade union'),
      ], [
        x('Des milliers de citoyens ont manifesté pour défendre leurs droits.', 'Thousands of citizens demonstrated to defend their rights.'),
        x('Les syndicats appellent à la grève à partir de lundi.', 'The unions are calling for a strike from Monday.'),
      ], [
        fill(COMPLETE, 'Les conducteurs de bus sont en ＿ : il faut marcher.', ['grève', 'devoir', 'droit'], 'Être en grève = to be on strike.', 'The bus drivers are on strike: we have to walk.'),
        fill(COMPLETE, 'En France, on a le ＿ de vote à dix-huit ans.', ['droit', 'devoir', 'syndicat'], 'Le droit de vote = the right to vote.', 'In France you have the right to vote at eighteen.'),
        tf('Une grande manifestation a bloqué le centre-ville.', 'People were protesting in the streets.', True, 'Une manifestation = a demonstration.'),
        reply('Une voisine', 'De toute façon, voter ne sert à rien.', 'You disagree, politely.', ['Je ne partage pas votre avis : chaque voix compte.', 'J’ai une belle voix, merci.', 'Oui, la grève est à midi.'], 'Une voix is a voice and also a vote.'),
      ]),
  ])])

# ═════════════════════════ 7 : l'Observatoire — données, noms, technologies ═════════════════════════
W7 = WORLD('delfb2-w7', ('L’Observatoire de la Grenouille', 'The Frog’s Observatory'), REGION,
  ('Commenter des chiffres, écrire avec des noms plutôt qu’avec des verbes, et débattre du progrès et du numérique.', 'Comment on figures, write with nouns rather than verbs, and debate progress and digital life.'),
  (('La Grenouille bienfaisante', 'The Kindly Frog'), '%', ('Sur le toit de l’Observatoire, la Grenouille compte les étoiles et vérifie tout deux fois. « Combien de lecteurs aiment les contes ? » Apporte-lui des chiffres, et une conclusion qui ne leur fasse pas dire n’importe quoi.', 'On the roof of the Observatory, the Frog counts the stars and checks everything twice. “How many readers like fairy tales?” Bring her figures, and a conclusion that doesn’t make them say just anything.')),
  [CH('delfb2-w7-c1', ('Compter les étoiles', 'Counting the stars'), [
    LESSON('fr-donnees', ('La plupart, un tiers, le double : commenter des chiffres', 'La plupart, un tiers, le double: commenting on figures'), ('Présenter des données et une évolution.', 'Present data and trends.'), 10, [
        'Proportions: la moitié (half), un tiers (a third), un quart, les trois quarts, la plupart des + a plural noun and verb (most), la majorité, une minorité. La plupart des gens pensent que…',
        'Trends: augmenter de 10 % (by), passer de 20 à 30 % (from… to), doubler, diminuer, stagner, atteindre (to reach). The preposition matters: augmenter de 10 = by ten, augmenter à 10 = to ten.',
        'Caution: environ (about), près de (nearly), plus d’un Français sur deux (more than one in two), selon un sondage (a poll). A figure is not a cause: say est lié à (is linked to) unless it is proven.',
      ], [
        F('la-moitie', 'la moitié', 'half'),
        F('un-tiers', 'un tiers / un quart', 'a third / a quarter'),
        FG('la-plupart', 'la plupart des', 'most (of the)'),
        F('augmenter', 'augmenter de', 'to increase by'),
        F('diminuer', 'diminuer', 'to decrease'),
        F('atteindre', 'atteindre', 'to reach'),
        F('environ', 'environ', 'about, roughly'),
        F('le-sondage', 'le sondage', 'the opinion poll'),
        FG('un-sur-deux', 'un Français sur deux', 'one French person in two'),
      ], [
        x('Selon un sondage, près d’un jeune sur trois lit tous les jours.', 'According to a poll, nearly one young person in three reads every day.'),
        x('Le nombre de visiteurs est passé de mille à deux mille : il a doublé.', 'The number of visitors went from a thousand to two thousand: it doubled.'),
      ], [
        fill(CHOOSE, 'La plupart des élèves ＿ réussi.', ['ont', 'a', 'est'], 'La plupart des + plural noun takes a plural verb.', 'Most of the pupils passed.'),
        fill(CHOOSE, 'Le prix, de 100 €, a augmenté ＿ 10 € : il est de 110 €.', ['de', 'à', 'par'], 'By ten: augmenter de.', 'The price, 100 €, went up by 10 €: it is now 110 €.'),
        fill(COMPLETE, 'Vingt-cinq pour cent, c’est un ＿.', ['quart', 'tiers', 'demi'], '25% = a quarter.', 'Twenty-five per cent is a quarter.'),
        tf('Deux habitants sur dix ont répondu.', 'Twenty per cent of the residents answered.', True, 'Deux sur dix = two in ten.'),
      ]),
    LESSON('fr-nominaliser', ('L’arrivée, la hausse, le refus : écrire avec des noms', 'L’arrivée, la hausse, le refus: writing with nouns'), ('Transformer un verbe ou un adjectif en nom pour condenser.', 'Turn a verb or an adjective into a noun to condense a text.'), 10, [
        'Written French loves nouns. Parce que les prix ont baissé → la baisse des prix. Quand elle est arrivée → à son arrivée. This helps you summarise and avoid strings of que.',
        'From verbs: arriver → l’arrivée, départ from partir, refuser → le refus, choisir → le choix, échouer → l’échec, découvrir → la découverte, croître → la croissance.',
        'From adjectives, usually feminine: beau → la beauté, libre → la liberté, lent → la lenteur, juste → la justice, fragile → la fragilité, riche → la richesse.',
      ], [
        F('la-decouverte', 'la découverte', 'the discovery'),
        F('le-choix', 'le choix', 'the choice'),
        F('le-refus', 'le refus', 'the refusal'),
        F('la-croissance', 'la croissance', 'growth'),
        F('la-lenteur', 'la lenteur', 'slowness'),
        F('la-richesse', 'la richesse', 'wealth, richness'),
        F('la-fiabilite', 'la fiabilité', 'reliability'),
        FG('a-son-arrivee', 'à son arrivée', 'on his arrival, when he arrived'),
        FG('des-son-retour', 'dès son retour', 'as soon as he is back'),
      ], [
        x('La découverte de cette étoile a surpris les savants.', 'The discovery of this star surprised the scholars.'),
        x('Dès son retour, elle a annoncé son refus.', 'As soon as she was back, she announced her refusal.'),
      ], [
        fill('Turn the verb into a noun: « découvrir ».', 'La ＿ d’un vaccin a sauvé des millions de vies.', ['découverte', 'découvrement', 'découvrance'], 'Découvrir → la découverte.', 'The discovery of a vaccine saved millions of lives.'),
        fill('Turn the adjective into a noun: « lent ».', 'On critique la ＿ des travaux.', ['lenteur', 'lentesse', 'lentité'], 'Lent → la lenteur.', 'People criticise how slow the building work is.'),
        fill(COMPLETE, 'Quand il a refusé, tout le monde a été surpris. → Son ＿ a surpris tout le monde.', ['refus', 'choix', 'retour'], 'Refuser → le refus.', 'His refusal surprised everyone.'),
        tf('À leur arrivée, la salle était pleine.', 'The room was full when they arrived.', True, 'À leur arrivée = quand ils sont arrivés.'),
      ]),
  ]),
  CH('delfb2-w7-c2', ('Le progrès en question', 'Progress in question'), [
    LESSON('fr-numerique', ('Écrans, données, robots : le numérique en débat', 'Écrans, données, robots: debating digital life'), ('Peser les avantages et les risques d’une technologie.', 'Weigh up the advantages and risks of a technology.'), 9, [
        'Le numérique is digital technology; digital in French is about fingers. Un logiciel (software), un fil d’actualité (news feed), l’intelligence artificielle (IA), les données personnelles (personal data), la vie privée (privacy).',
        'To weigh up: un atout or un avantage (an advantage), un inconvénient (a drawback), un enjeu (what is at stake), le revers de la médaille (the other side of the coin).',
        'To go beyond for and against: Tout dépend de l’usage que l’on en fait. Encore faut-il que + subjunctive (provided, however, that…): L’outil est utile, encore faut-il que chacun y ait accès.',
      ], [
        F('le-numerique', 'le numérique', 'digital technology'),
        F('les-donnees', 'les données personnelles', 'personal data'),
        F('la-vie-privee', 'la vie privée', 'privacy, private life'),
        F('l-ecran', 'l’écran', 'the screen'),
        F('l-atout', 'l’atout', 'the asset, the strong point'),
        F('l-inconvenient', 'l’inconvénient', 'the drawback'),
        F('l-enjeu', 'l’enjeu', 'what is at stake, the issue'),
        F('le-revers', 'le revers de la médaille', 'the other side of the coin'),
        FG('tout-depend-de', 'tout dépend de', 'it all depends on'),
      ], [
        x('Le télétravail a des atouts ; le revers de la médaille, c’est l’isolement.', 'Remote work has its strong points; the other side of the coin is isolation.'),
        x('La protection des données personnelles est un enjeu majeur.', 'Protecting personal data is a major issue.'),
      ], [
        fill(COMPLETE, 'Le principal ＿ de cette application, c’est son prix : elle est trop chère.', ['inconvénient', 'atout', 'écran'], 'Too expensive is a drawback: un inconvénient.', 'The main drawback of this app is its price: it is too expensive.'),
        fill(COMPLETE, 'Sans mot de passe, votre vie ＿ n’est pas protégée.', ['privée', 'publique', 'chère'], 'La vie privée = privacy.', 'Without a password, your privacy is not protected.'),
        fill(CHOOSE, 'Encore faut-il que tout le monde y ＿ accès.', ['ait', 'a', 'aura'], 'Encore faut-il que + subjunctive.', 'Provided, however, that everyone has access to it.'),
        tf('L’enjeu, c’est notre liberté.', 'Our freedom is at stake.', True, 'Un enjeu = what is at stake.'),
      ]),
  ])])

# ═════════════════════════ 8 : la cour du Louvre — argumenter, débattre, écrire ═════════════════════════
W8 = WORLD('delfb2-w8', ('Les énigmes du Sphinx', 'The Sphinx’s riddles'), REGION,
  ('Construire une argumentation, débattre avec courtoisie et écrire un texte formel de 250 mots.', 'Build an argument, debate courteously and write a formal text of 250 words.'),
  (('Le Sphinx des Anciens', 'The Sphinx of the Ancients'), '“', ('Dans la cour du Louvre, le Sphinx ne parle que par citations et dévore les arguments mal construits. Réponds avec ordre, concède ce qui est vrai, réfute le reste : il s’écartera de la porte de l’Académie.', 'In the courtyard of the Louvre, the Sphinx speaks only in quotations and devours badly built arguments. Answer in order, concede what is true, refute the rest: it will step aside from the door of the Academy.')),
  [CH('delfb2-w8-c1', ('L’ordre des idées', 'The order of ideas'), [
    LESSON('fr-connecteurs', ('Or, toutefois, d’ailleurs : les mots qui relient', 'Or, toutefois, d’ailleurs: linking words'), ('Enchaîner ses arguments avec précision.', 'Link arguments with precision.'), 10, [
        'To add: en outre, par ailleurs (besides, on another point), d’ailleurs (what is more, in passing), voire (or even). To contrast: toutefois, néanmoins (nevertheless), or. To rephrase: autrement dit (in other words).',
        'Or has no English equivalent: it brings in a fact that changes the picture, often before donc. Tous les hommes sont mortels ; or Socrate est un homme ; donc…',
        'To order: tout d’abord, ensuite, enfin. To finish: en somme, en définitive. One per idea is enough; piling them up does not make an argument.',
      ], [
        F('en-outre', 'en outre', 'furthermore'),
        F('d-ailleurs', 'd’ailleurs', 'as a matter of fact, by the way'),
        F('par-ailleurs', 'par ailleurs', 'in addition, on a different note'),
        F('toutefois', 'toutefois', 'however (formal)'),
        F('neanmoins', 'néanmoins', 'nonetheless'),
        F('or', 'or', 'now, and yet (introducing a decisive fact)'),
        F('autrement-dit', 'autrement dit', 'in other words'),
        F('voire', 'voire', 'or even, indeed'),
        F('en-somme', 'en somme', 'all in all, in short'),
      ], [
        x('On dit que les contes sont pour les enfants. Or, à la cour, tout le monde en lit.', 'People say that tales are for children. And yet, at court, everybody reads them.'),
        x('Ce projet est long, voire impossible ; toutefois, il mérite d’être étudié.', 'This project is long, or even impossible; however, it deserves to be studied.'),
      ], [
        fill(COMPLETE, 'Il jurait être resté chez lui. ＿, trois témoins l’ont vu au théâtre.', ['Or', 'Donc', 'Autrement dit'], 'Or brings in the fact that changes everything.', 'He swore he had stayed at home. And yet three witnesses saw him at the theatre.'),
        fill(COMPLETE, 'Il est bilingue, ＿ sa mère était traductrice.', ['d’ailleurs', 'toutefois', 'voire'], 'D’ailleurs adds a supporting remark in passing.', 'He’s bilingual; his mother was a translator, as a matter of fact.'),
        fill(COMPLETE, 'Cela prendra des mois, ＿ des années.', ['voire', 'or', 'néanmoins'], 'Voire goes one step further: or even.', 'It will take months, or even years.'),
        tf('Il a perdu son emploi. Autrement dit, il est au chômage.', 'The second sentence says the same thing differently.', True, 'Autrement dit = in other words.'),
      ]),
    LESSON('fr-debattre', ('Permettez-moi d’en douter : débattre', 'Permettez-moi d’en douter: debating'), ('Prendre la parole, réfuter et concéder à l’oral.', 'Take the floor, refute and concede in a discussion.'), 9, [
        'To come in: Si je peux me permettre… To keep the floor: Laissez-moi terminer. To check: Si je comprends bien, vous pensez que…, Qu’entendez-vous par là ? (What do you mean by that?).',
        'To concede, then answer: J’admets que…, mais; Vous n’avez pas tort, cela dit… (that said). To refute: Je ne partage pas ce point de vue, Permettez-moi d’en douter, C’est justement le contraire.',
        'The oral exam is a defended point of view, then a debate with the examiner. They will contradict you on purpose: hold your position calmly, with an example.',
      ], [
        FG('si-je-peux', 'Si je peux me permettre…', 'If I may say so, …'),
        FG('laissez-moi', 'Laissez-moi terminer.', 'Let me finish.'),
        FG('qu-entendez-vous', 'Qu’entendez-vous par là ?', 'What do you mean by that?'),
        FG('permettez-moi', 'Permettez-moi d’en douter.', 'Allow me to doubt it.'),
        F('cela-dit', 'cela dit', 'that said'),
        F('admettre', 'admettre', 'to accept, to acknowledge'),
        F('refuter', 'réfuter', 'to refute'),
        F('convaincre', 'convaincre', 'to convince'),
        F('le-point-de-vue', 'le point de vue', 'the point of view'),
      ], [
        x('Vous n’avez pas tort ; cela dit, votre exemple est un cas isolé.', 'You’re not wrong; that said, your example is an isolated case.'),
        x('Si je comprends bien, vous voudriez interdire les contes ?', 'If I understand you correctly, you would like to ban fairy tales?'),
      ], [
        reply('Le Sphinx', 'Tout ce qui est nouveau est mauvais !', 'Contradict it politely.', ['Permettez-moi d’en douter : l’imprimerie aussi fut nouvelle.', 'Oui, j’ai acheté du nouveau.', 'Laissez-moi dormir.'], 'Refute politely, then give an example.'),
        fill(COMPLETE, 'Laissez-moi ＿, je n’ai pas fini ma phrase.', ['terminer', 'convaincre', 'réfuter'], 'The set phrase to keep the floor.', 'Let me finish, I haven’t ended my sentence.'),
        fill(COMPLETE, 'Qu’＿-vous par « progrès » ?', ['entendez', 'écoutez', 'comprenez'], 'Entendre par = to mean by.', 'What do you mean by “progress”?'),
        tf('J’admets que c’est coûteux. Cela dit, c’est nécessaire.', 'The speaker has changed sides.', False, 'A concession: they accept one point but keep their opinion.'),
      ]),
  ]),
  CH('delfb2-w8-c2', ('La porte de l’Académie', 'The door of the Academy'), [
    LESSON('fr-texte-argumente', ('250 mots pour convaincre : lettre et article', '250 mots pour convaincre: letters and articles'), ('Rédiger une lettre de contestation ou un article d’opinion.', 'Write a formal letter of protest or an opinion piece.'), 12, [
        'The DELF B2 asks for one text of at least 250 words: a formal letter, a contribution to a debate or an article. Plan ten minutes: a position, three arguments with examples, one objection answered, a proposal.',
        'Opening a letter: Je me permets d’attirer votre attention sur… (I would like to draw your attention to…). Protesting: Je tiens à exprimer mon désaccord, Cette décision me paraît injustifiée, Il me semble inacceptable que + subjunctive.',
        'Requesting and closing: Je vous demande donc de bien vouloir réexaminer…, Dans l’attente de votre réponse, je vous prie d’agréer, Madame, Monsieur, l’expression de mes salutations distinguées.',
      ], [
        FG('attirer-attention', 'attirer l’attention sur', 'to draw attention to'),
        FG('je-tiens-a', 'je tiens à + infinitif', 'I am keen to, I wish to (stress)'),
        F('le-desaccord', 'le désaccord', 'the disagreement'),
        F('injustifie', 'injustifié / injustifiée', 'unjustified'),
        F('inacceptable', 'inacceptable', 'unacceptable'),
        F('la-mesure', 'la mesure', 'the measure (decision taken)'),
        F('la-solution', 'la solution', 'the solution'),
        FG('dans-l-attente', 'Dans l’attente de votre réponse,…', 'I look forward to your reply …'),
        FG('bien-vouloir', 'bien vouloir + infinitif', 'to be so kind as to'),
      ], [
        x('Je me permets d’attirer votre attention sur la fermeture de la bibliothèque.', 'I would like to draw your attention to the closure of the library.'),
        x('Je vous demande de bien vouloir réexaminer cette mesure, qui me paraît injustifiée.', 'I ask you to be so kind as to reconsider this measure, which seems to me unjustified.'),
      ], [
        fill(CHOOSE, 'Il me semble inacceptable que l’on ＿ ce lieu.', ['ferme', 'fermera', 'fermerait'], 'A judgement + que takes the subjunctive.', 'I find it unacceptable that this place should be closed.'),
        fill(COMPLETE, 'Je ＿ à exprimer mon désaccord.', ['tiens', 'veux', 'dois'], 'Tenir à + infinitive = to be keen to, to insist on.', 'I wish to express my disagreement.'),
        order('I look forward to your reply.', ['Dans', 'l’attente', 'de votre', 'réponse,'], 'The set phrase that leads into the closing formula.'),
        tf('Dans l’attente de votre réponse, je vous prie d’agréer mes salutations distinguées.', 'This sentence opens the letter.', False, 'It closes a formal letter.'),
      ]),
  ])])

write_level('DELFB2', ('DELF B2 : la Querelle des Contes', 'DELF B2: the Quarrel of the Tales'), REGION, 'Paris of the salons', 57,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('DELFB2', REGION, ('La séance à l’Académie', 'The session at the Academy'))])
