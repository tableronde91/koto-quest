# Niveau DALF C1 (français, CECRL C1) : « Le Cabinet des fées ». Paris, 1785 : le chevalier de Mayer publie en quarante et un
# volumes tous les contes du siècle, rue et hôtel Serpente. Les pages du dernier volume se sont envolées ; on les retrouve chez les
# créatures du siècle des Lumières : Micromégas, le Phénix, la Chienne de la reine et le Taureau blanc (contes de Voltaire), le
# Canard de Vaucanson, le Joueur d'échecs, le Coq de la montgolfière, puis le Griffon de la censure royale. Mode histoire : gen-story.py.
# Explications, sens et traductions en anglais ; titres, objectifs et descriptions en français et en anglais (voir fr_common.py).
# Usage : python3 scripts/dalfc1-level.py   (réécrit content/dalfc1/dalfc1.json)
from fr_common import *

REGION = 'Paris des Lumières'

# ═════════════════════════ 1 : le café Procope — ironie, inversion, subjonctif imparfait ═════════════════════════
W1 = WORLD('dalfc1-w1', ('Le géant du café Procope', 'The giant at the Café Procope'), REGION,
  ('Reconnaître le subjonctif imparfait, déceler l’ironie et manier l’inversion du sujet.', 'Recognise the imperfect subjunctive, detect irony and handle subject inversion.'),
  (('Micromégas de Sirius', 'Micromegas of Sirius'), '∞', ('Micromégas, haut de huit lieues, s’est penché sur le café Procope pour écouter les philosophes. Il ne dit jamais tout à fait ce qu’il pense : entends ce qu’il sous-entend.', 'Micromegas, eight leagues tall, has bent down over the Café Procope to listen to the philosophers. He never says quite what he thinks: hear what he is hinting at.')),
  [CH('dalfc1-w1-c1', ('Vu de très haut', 'Seen from very high up'), [
    LESSON('fr-subjonctif-imparfait', ('Qu’il fût, qu’elle eût : le subjonctif imparfait', 'Qu’il fût, qu’elle eût: the imperfect subjunctive'), ('Reconnaître un temps réservé à l’écrit littéraire.', 'Recognise a tense kept for literary writing.'), 11, [
        'After a past-tense verb, classical French uses the imperfect subjunctive where modern French uses the present: Il voulait qu’elle vînt = Il voulait qu’elle vienne. You only need to recognise it; using it in an exam essay would sound odd.',
        'In practice you meet the il/elle form, which always has a circumflex: qu’il parlât, qu’il finît, qu’il fût, qu’il eût. Compare the passé simple without the accent: il fut, il eut, il finit.',
        'With a past participle, eût and fût have a second use: they stand for the past conditional. Il eût préféré se taire = Il aurait préféré se taire. Hence the set phrase Qui l’eût cru ? (Who would have thought it?).',
      ], [
        FG('si-fut', 'qu’il fût', '(that) he was / were (literary subjunctive)'),
        FG('si-eut', 'qu’elle eût', '(that) she had (literary subjunctive)'),
        FG('si-parlat', 'qu’il parlât', '(that) he spoke (literary subjunctive)'),
        FG('si-vint', 'qu’elle vînt', '(that) she came (literary subjunctive)'),
        FG('eut-prefere', 'il eût préféré', 'he would have preferred (literary)'),
        F('desuet', 'désuet / désuète', 'old-fashioned, quaint'),
        F('le-lecteur', 'le lecteur / la lectrice', 'the reader'),
        F('le-philosophe', 'le philosophe / la philosophe', 'the philosopher'),
        F('se-taire', 'se taire', 'to keep silent, to stop talking'),
      ], [
        x('Le géant attendit que le philosophe se tût.', 'The giant waited for the philosopher to stop talking.'),
        x('Bien qu’il fût minuscule, l’homme parlait avec assurance.', 'Although he was tiny, the man spoke with confidence.'),
      ], [
        fill('Which form is the imperfect subjunctive?', 'Il fallait qu’elle ＿ le lendemain.', ['partît', 'partit', 'parti'], 'The circumflex marks the subjunctive: qu’elle partît. Without it, partit is the passé simple.', 'She had to leave the next day.'),
        fill('Which everyday form means the same as « eût aimé »?', 'Elle ＿ rester au café.', ['aurait aimé', 'avait aimé', 'aura aimé'], 'Eût + past participle = past conditional.', 'She would have liked to stay at the café.'),
        fill('In modern French, « Je craignais qu’il ne fût malade » becomes:', 'Je craignais qu’il ne ＿ malade.', ['soit', 'était', 'serait'], 'Today the present subjunctive replaces the imperfect.', 'I was afraid he was ill.'),
        tf('Il eût mieux valu se taire.', 'It would have been better to say nothing.', True, 'Eût valu = aurait valu.'),
      ]),
    LESSON('fr-ironie', ('Ce n’est pas une lumière : ironie et litote', 'Ce n’est pas une lumière: irony and understatement'), ('Comprendre ce qu’un auteur veut dire sans le dire.', 'Understand what an author means without saying it.'), 10, [
        'La litote says less to mean more: Ce n’est pas mauvais = it is very good. L’euphémisme softens: il nous a quittés = he has died. L’hyperbole exaggerates: Je te l’ai dit mille fois.',
        'L’antiphrase says the opposite: Quel courage ! about someone who has just run away. The clues are a contradiction with the facts, praise that goes too far, or a tiny reason after a grand claim.',
        'To describe the tone in an exam answer: ironique, moqueur, admiratif, indigné, amer (bitter), détaché. Un clin d’œil au lecteur is a knowing wink; un sous-entendu is something hinted at.',
      ], [
        F('la-litote', 'la litote', 'understatement'),
        F('l-antiphrase', 'l’antiphrase', 'saying the opposite of what one means'),
        F('l-euphemisme', 'l’euphémisme', 'the euphemism'),
        F('le-sous-entendu', 'le sous-entendu', 'the insinuation, what is hinted at'),
        F('sous-entendre', 'sous-entendre', 'to imply'),
        F('moqueur', 'moqueur / moqueuse', 'mocking'),
        F('amer', 'amer / amère', 'bitter'),
        F('au-second-degre', 'au second degré', 'tongue in cheek, not literally'),
        F('au-pied-de-la-lettre', 'au pied de la lettre', 'literally (taking words at face value)'),
      ], [
        x('« Votre discours m’a beaucoup reposé », dit-il au second degré.', '“Your speech was most restful,” he said, tongue in cheek.'),
        x('Ne prends pas tout ce qu’il dit au pied de la lettre.', 'Don’t take everything he says literally.'),
      ], [
        fill('A litotes: choose the word that means it is far away.', 'Ce n’est pas tout ＿.', ['près', 'loin', 'droit'], 'Saying it is not very near = it is a long way. The litotes says less to mean more.', 'It’s not exactly next door.'),
        tf('Bravo, tu as encore cassé un verre !', 'The speaker is full of admiration.', False, 'An antiphrase: the praise contradicts the facts.'),
        fill(COMPLETE, '« Il n’est pas idiot » pour « il est très intelligent », c’est une ＿.', ['litote', 'antiphrase', 'hyperbole'], 'Less is said in order to suggest more: une litote. An antiphrase would say the exact opposite of what is meant.', '“He’s no fool” for “he is very clever” is an understatement.'),
        reply('Un philosophe', 'J’ai lu votre livre en une soirée : je n’avais plus de somnifères.', 'He is not paying a compliment.', ['Vous insinuez qu’il est ennuyeux ?', 'Merci, vous êtes trop aimable !', 'Vous devriez dormir davantage.'], 'He needed the book to fall asleep: the remark is ironic. Insinuer = to imply something unpleasant.'),
      ]),
  ]),
  CH('dalfc1-w1-c2', ('L’art de la phrase', 'The art of the sentence'), [
    LESSON('fr-inversion', ('À peine était-il assis : l’inversion', 'À peine était-il assis: inversion'), ('Placer le sujet après le verbe dans un style soutenu.', 'Put the subject after the verb in formal style.'), 10, [
        'At the head of a sentence, some words call for inversion in formal French: À peine était-il assis que…, Sans doute a-t-elle raison, Peut-être viendront-ils, Du moins le croit-il.',
        'Aussi at the start of a clause does not mean “also” but “therefore”: Il pleuvait ; aussi sommes-nous restés. For “also”, put aussi after the verb.',
        'With a noun, keep the noun and add a pronoun: Peut-être le roi viendra-t-il. The -t- only separates two vowels: viendra-t-il, a-t-elle. In speech, use que instead: Peut-être que le roi viendra.',
      ], [
        FG('a-peine-que', 'à peine… que', 'hardly … when'),
        FG('sans-doute-inv', 'sans doute a-t-elle…', 'she has probably … (formal inversion)'),
        FG('peut-etre-inv', 'peut-être viendra-t-il', 'perhaps he will come (formal inversion)'),
        FG('aussi-inv', 'aussi + inversion', 'therefore, and so (at the start of a clause)'),
        FG('du-moins', 'du moins', 'at least, or so (restricting a claim)'),
        FG('encore-inv', 'encore faut-il + infinitif', 'one still has to'),
        F('la-tournure', 'la tournure', 'the turn of phrase'),
        F('soutenu', 'soutenu / soutenue', 'formal, elevated (style)'),
        F('l-aisance', 'l’aisance', 'ease, fluency'),
      ], [
        x('À peine avait-il ouvert la bouche que tout le café éclata de rire.', 'Hardly had he opened his mouth when the whole café burst out laughing.'),
        x('Les pages s’étaient envolées ; aussi fallut-il les chercher dans tout Paris.', 'The pages had flown away; and so they had to be searched for all over Paris.'),
      ], [
        fill(CHOOSE, 'Sans doute ＿ oublié l’heure.', ['a-t-il', 'il a', 'a-il'], 'Sans doute at the head of a formal sentence: inversion, with -t- between two vowels.', 'He has probably forgotten the time.'),
        fill(CHOOSE, 'À peine étions-nous arrivés ＿ l’orage éclata.', ['que', 'quand même', 'lorsqu’il'], 'À peine… que: the second part starts with que.', 'Hardly had we arrived when the storm broke.'),
        tf('Il était fatigué ; aussi est-il rentré.', 'He went home because he was tired.', True, 'Aussi + inversion = therefore.'),
        order('Perhaps the king will change his mind.', ['Peut-être', 'le roi', 'changera-t-il', 'd’avis.'], 'The noun stays in front and a pronoun is added after the verb.'),
      ]),
  ])])

# ═════════════════════════ 2 : l'atelier de Vaucanson — insister, nier finement, sciences ═════════════════════════
W2 = WORLD('dalfc1-w2', ('Le Canard de Vaucanson', 'Vaucanson’s Duck'), REGION,
  ('Mettre une idée en relief, manier les négations fines et parler de démarche scientifique.', 'Emphasise an idea, handle subtle negatives and talk about scientific method.'),
  (('Le Canard automate', 'The Mechanical Duck'), '÷', ('Quatre cents pièces par aile : le Canard de Vaucanson bat des plumes de cuivre et prétend digérer comme un vrai. Démonte ses affirmations une à une, sans forcer le mécanisme.', 'Four hundred parts in each wing: Vaucanson’s Duck flaps its copper feathers and claims to digest like a real one. Take its claims apart one by one, without forcing the mechanism.')),
  [CH('dalfc1-w2-c1', ('Les rouages de la phrase', 'The cogs of the sentence'), [
    LESSON('fr-mise-en-relief', ('Ce n’est qu’en essayant que… : mettre en relief', 'Ce n’est qu’en essayant que…: emphasis'), ('Attirer l’attention sur un élément précis.', 'Draw attention to one precise element.'), 10, [
        'You know c’est… qui and c’est… que. Add a restriction: Ce n’est qu’en essayant que l’on comprend (Only by trying does one understand). Or a contrast: C’est moins un jouet qu’une expérience.',
        'Pull an element to the front and pick it up again: Ce mécanisme, je l’ai étudié. Pour ce qui est de + noun and En ce qui concerne + noun announce a topic; quant à often marks a contrast.',
        'To single something out: à savoir (namely), en l’occurrence (in this case), notamment (in particular), ne serait-ce que (if only): Essaie, ne serait-ce qu’une fois.',
      ], [
        FG('ce-n-est-que', 'ce n’est qu’en… que', 'only by doing … (does one)'),
        FG('c-est-moins-que', 'c’est moins… que', 'it is not so much … as'),
        FG('pour-ce-qui-est', 'pour ce qui est de', 'as far as … goes'),
        FG('en-ce-qui-concerne', 'en ce qui concerne', 'with regard to'),
        FG('ne-serait-ce-que', 'ne serait-ce que', 'if only (as a minimum)'),
        F('a-savoir', 'à savoir', 'namely, that is to say'),
        F('en-l-occurrence', 'en l’occurrence', 'in this case, as it happens'),
        F('notamment', 'notamment', 'in particular, notably'),
        F('le-rouage', 'le rouage', 'the cog, the inner workings'),
      ], [
        x('Ce n’est qu’en démontant la machine que l’on découvrit la supercherie.', 'Only by taking the machine apart did people discover the trick.'),
        x('Il manque une pièce, en l’occurrence la plus petite.', 'A part is missing, in this case the smallest one.'),
      ], [
        fill(COMPLETE, 'Ce n’est qu’après trois essais ＿ le canard a bougé.', ['que', 'qui', 'dont'], 'Ce n’est que… que: the emphasised element sits between the two.', 'It was only after three attempts that the duck moved.'),
        fill(COMPLETE, 'Viens nous voir, ne ＿-ce qu’une heure.', ['serait', 'sera', 'soit'], 'The set phrase ne serait-ce que = if only.', 'Come and see us, if only for an hour.'),
        fill(COMPLETE, 'Une seule personne connaît le code, à ＿ la directrice.', ['savoir', 'connaître', 'dire'], 'À savoir introduces a precise identification.', 'Only one person knows the code, namely the director.'),
        tf('C’est moins un échec qu’une étape.', 'The speaker sees it above all as a step.', True, 'C’est moins A que B: B is the better description.'),
      ]),
    LESSON('fr-negations-fines', ('Guère, nullement, non sans mal : négations fines', 'Guère, nullement, non sans mal: subtle negatives'), ('Doser une négation et repérer un « ne » qui ne nie rien.', 'Fine-tune a negative and spot a ne that negates nothing.'), 11, [
        'Degrees: ne… guère (hardly), ne… nullement or aucunement (not in the least), ne… point (literary for pas). Nul, at the head of a sentence, means nobody: Nul n’est parfait.',
        'Ne alone can negate after pouvoir, savoir, oser, cesser: Il ne cesse de parler. But after craindre, éviter, avant que, à moins que and comparisons, ne is explétif, an ornament: Il est plus rusé qu’il ne paraît (than he seems).',
        'Two negatives make a cautious positive: non sans mal (not without difficulty), Ce n’est pas impossible, On ne peut pas ne pas y penser (one can’t help thinking of it).',
      ], [
        FG('ne-guere', 'ne… guère', 'hardly, not much'),
        FG('ne-nullement', 'ne… nullement', 'not in the least'),
        FG('nul-ne', 'nul ne…', 'no one … (formal)'),
        FG('ne-cesse-de', 'il ne cesse de', 'he keeps on, he never stops'),
        FG('non-sans', 'non sans', 'not without'),
        FG('plus-que-ne', 'plus… qu’il ne paraît', 'more … than it seems'),
        F('la-piece-meca', 'le mécanisme', 'the mechanism'),
        F('la-supercherie', 'la supercherie', 'the trickery, the hoax'),
        F('ruse', 'rusé / rusée', 'cunning, crafty'),
      ], [
        x('Le public n’était guère convaincu, mais il applaudit.', 'The audience was hardly convinced, but it applauded.'),
        x('Il a réparé l’automate, non sans mal.', 'He repaired the automaton, not without difficulty.'),
      ], [
        fill(COMPLETE, '＿ n’est censé ignorer la loi.', ['Nul', 'Aucunement', 'Guère'], 'Nul ne… = no one. This is a well-known legal principle.', 'Ignorance of the law is no excuse.'),
        tf('Elle est moins naïve qu’il ne le croit.', 'He thinks she is more naive than she really is.', True, 'After a comparison, ne is explétif: it does not negate anything.'),
        tf('Je n’ai guère dormi.', 'The speaker slept well.', False, 'Ne… guère = hardly.'),
        fill(COMPLETE, 'Le téléphone ne ＿ de sonner.', ['cesse', 'finit', 'arrête'], 'With cesser, ne alone is enough: ne cesser de.', 'The phone keeps on ringing.'),
      ]),
  ]),
  CH('dalfc1-w2-c2', ('La preuve par l’expérience', 'Proof by experiment'), [
    LESSON('fr-sciences', ('Émettre une hypothèse : la démarche scientifique', 'Émettre une hypothèse: scientific method'), ('Présenter une recherche et en mesurer les limites.', 'Present a piece of research and assess its limits.'), 10, [
        'The steps: émettre une hypothèse (to put forward), mener une expérience (to conduct an experiment), recueillir des données (to collect), en tirer une conclusion. Un chercheur, une chercheuse; un échantillon is the sample.',
        'Strength of a result: l’étude démontre (proves), met en évidence (brings to light), laisse penser que, tend à montrer que. A careful writer picks the weakest verb that is true.',
        'Careful: une expérience is both an experiment and experience; expérimenté means experienced. Évidence in French is something obvious: evidence is la preuve or les données.',
      ], [
        F('l-hypothese', 'émettre une hypothèse', 'to put forward a hypothesis'),
        F('mener', 'mener une expérience', 'to conduct an experiment'),
        F('recueillir', 'recueillir', 'to collect, to gather'),
        F('l-echantillon', 'l’échantillon', 'the sample'),
        F('le-chercheur', 'le chercheur / la chercheuse', 'the researcher'),
        F('mettre-en-evidence', 'mettre en évidence', 'to bring to light, to highlight'),
        F('demontrer', 'démontrer', 'to demonstrate, to prove'),
        F('la-portee', 'la portée', 'the scope, the significance'),
        F('le-progres-sc', 'la percée', 'the breakthrough'),
      ], [
        x('L’échantillon étant réduit, la portée de l’étude reste limitée.', 'As the sample is small, the scope of the study remains limited.'),
        x('Ces travaux tendent à montrer que le sommeil favorise la mémoire.', 'This work tends to show that sleep helps memory.'),
      ], [
        fill(COMPLETE, 'Les chercheurs ont ＿ une expérience sur deux cents volontaires.', ['mené', 'émis', 'tiré'], 'Mener une expérience; émettre une hypothèse; tirer une conclusion.', 'The researchers conducted an experiment on two hundred volunteers.'),
        fill(COMPLETE, 'L’enquête ne porte que sur dix personnes : l’＿ est trop petit.', ['échantillon', 'évidence', 'hypothèse'], 'Un échantillon = a sample.', 'The survey covers only ten people: the sample is too small.'),
        tf('L’étude laisse penser que le bruit nuit à l’attention.', 'The study gives definite proof.', False, 'Laisser penser que = to suggest: this is a cautious claim.'),
        reply('Le Canard', 'Je digère, donc je vis : c’est scientifique !', 'Question his method.', ['Une seule observation ne suffit pas à le démontrer.', 'Votre échantillon est délicieux.', 'J’ai beaucoup d’expérience en cuisine.'], 'One observation is not a proof: you need repeated experiments.'),
      ]),
  ])])

# ═════════════════════════ 3 : le jardin du Luxembourg — chronologie fine, récit, patrimoine ═════════════════════════
W3 = WORLD('dalfc1-w3', ('Les cendres du Phénix', 'The ashes of the Phoenix'), REGION,
  ('Ordonner des actions passées, suivre une évolution et parler de mémoire et de patrimoine.', 'Order past actions, follow a development and talk about memory and heritage.'),
  (('Le Phénix de Babylone', 'The Phoenix of Babylon'), '≈', ('Au jardin du Luxembourg, le Phénix n’est plus qu’un tas de cendres tièdes. Il renaîtra si quelqu’un raconte sa vie dans l’ordre, sans confondre ce qui avait déjà brûlé et ce qui brûlait encore.', 'In the Luxembourg Gardens, the Phoenix is nothing but a heap of warm ashes. He will be reborn if someone tells his life in order, without mixing up what had already burned and what was still burning.')),
  [CH('dalfc1-w3-c1', ('Avant, pendant, après', 'Before, during, after'), [
    LESSON('fr-passe-anterieur', ('Quand il eut fini : le passé antérieur', 'Quand il eut fini: the past anterior'), ('Lire un récit à deux niveaux de passé.', 'Read a story with two layers of past.'), 9, [
        'In a story told in the passé simple, the action just before it takes the passé antérieur: avoir or être in the passé simple + past participle. Quand il eut fini, il sortit. Dès qu’elle fut partie, tout changea.',
        'You find it after quand, lorsque, dès que, après que, aussitôt que and à peine. In everyday French, use the plus-que-parfait or, more simply, après avoir + participle.',
        'Do not confuse il eut fini (indicative, no accent: he had finished) with qu’il eût fini (subjunctive, accent). The little hat changes the mood.',
      ], [
        FG('pa-eut', 'quand il eut fini', 'when he had finished (literary)'),
        FG('pa-fut', 'dès qu’elle fut partie', 'as soon as she had left (literary)'),
        FG('aussitot-que', 'aussitôt que', 'the moment that, immediately after'),
        FG('apres-que', 'après que + indicatif', 'after (someone has done)'),
        FG('sitot-dit', 'sitôt dit, sitôt fait', 'no sooner said than done'),
        F('renaitre', 'renaître', 'to be reborn, to revive'),
        F('la-cendre', 'la cendre', 'ash'),
        F('s-eteindre', 's’éteindre', 'to go out (fire), to pass away'),
        F('raviver', 'raviver', 'to revive, to rekindle'),
      ], [
        x('Lorsque le feu se fut éteint, un œuf apparut dans la cendre.', 'When the fire had gone out, an egg appeared in the ash.'),
        x('Après qu’il eut parlé, nul n’osa répondre.', 'After he had spoken, no one dared to answer.'),
      ], [
        fill(CHOOSE, 'Dès qu’il ＿ lu la lettre, il partit.', ['eut', 'eût', 'fut'], 'Dès que takes the indicative: eut, without the circumflex.', 'As soon as he had read the letter, he left.'),
        fill(CHOOSE, 'Quand les invités ＿ sortis, elle pleura.', ['furent', 'eurent', 'fussent'], 'Sortir takes être: furent sortis.', 'When the guests had gone out, she wept.'),
        fill('Say the same in everyday French.', '＿ dîné, il se coucha.', ['Après avoir', 'Après que', 'Avant de'], 'Après avoir + past participle, with the same subject.', 'After having dinner, he went to bed.'),
        order('Hardly had she closed the door when the wind rose.', ['À peine', 'eut-elle fermé', 'la porte', 'que le vent', 'se leva.'], 'À peine + inversion + que.'),
      ]),
    LESSON('fr-evolution', ('Au fur et à mesure, d’ores et déjà : suivre une évolution', 'Au fur et à mesure, d’ores et déjà: tracking change'), ('Situer finement une action dans la durée.', 'Place an action precisely in time.'), 10, [
        'Two changes that go together: au fur et à mesure que, à mesure que (as). À mesure que la ville grandit, les jardins rétrécissent. Plus… plus works too: Plus on lit, plus on doute.',
        'Points in time: d’emblée (from the outset), d’ores et déjà (already, as of now), désormais (from now on), jadis (in days gone by), naguère (not long ago), à l’heure actuelle (at present).',
        'Duration and limit: au fil des siècles (over the centuries), le temps de + infinitive (just long enough to), d’ici à ce que + subjunctive (by the time).',
      ], [
        FG('au-fur-et-a-mesure', 'au fur et à mesure que', 'as (gradually, at the same pace)'),
        FG('plus-plus', 'plus… plus…', 'the more … the more …'),
        F('d-emblee', 'd’emblée', 'from the outset, straight away'),
        F('d-ores-et-deja', 'd’ores et déjà', 'already, as of now'),
        F('desormais', 'désormais', 'from now on, henceforth'),
        F('jadis', 'jadis', 'in days gone by'),
        F('naguere', 'naguère', 'not so long ago'),
        F('au-fil-de', 'au fil de', 'over the course of'),
        F('a-l-heure-actuelle', 'à l’heure actuelle', 'at the present time'),
      ], [
        x('Au fil des siècles, le conte s’est transformé sans jamais disparaître.', 'Over the centuries, the tale has changed without ever dying out.'),
        x('Trente volumes sont d’ores et déjà imprimés.', 'Thirty volumes have already been printed.'),
      ], [
        fill(COMPLETE, 'Le magasin a changé de propriétaire : ＿, il ouvrira le dimanche.', ['désormais', 'jadis', 'naguère'], 'Désormais opens a new period; jadis and naguère look back.', 'The shop has changed hands: from now on it will open on Sundays.'),
        fill(COMPLETE, 'Elle a refusé d’＿, sans même lire le contrat.', ['emblée', 'ores', 'ici'], 'D’emblée = straight away.', 'She refused straight away, without even reading the contract.'),
        fill(COMPLETE, 'Au ＿ et à mesure que nous montions, l’air se rafraîchissait.', ['fur', 'fil', 'feu'], 'Fur only survives in this phrase.', 'As we climbed, the air grew cooler.'),
        tf('Naguère encore, on lisait ces contes à la veillée.', 'The speaker is talking about the recent past.', True, 'Naguère comes from “il n’y a guère” : it is not long ago. Jadis is much further back.'),
      ]),
  ]),
  CH('dalfc1-w3-c2', ('Ce qui mérite de durer', 'What deserves to last'), [
    LESSON('fr-patrimoine', ('Transmettre, restaurer, réinventer : le patrimoine', 'Transmettre, restaurer, réinventer: heritage'), ('Débattre de culture, de mémoire et de création.', 'Debate culture, memory and creation.'), 9, [
        'Le patrimoine is what a society inherits and passes on: monuments, but also recipes, songs and skills (un savoir-faire). To act on it: transmettre, préserver, restaurer, tomber dans l’oubli (to sink into oblivion).',
        'The debate: figer une œuvre (to freeze it) or la réinventer? Authentique, une copie conforme, une adaptation fidèle. À quel prix ? is a useful question to open a paragraph.',
        'Culture policy: une subvention (a grant), le mécénat (private patronage), l’accès à la culture. La culture de masse is opposed to la culture savante; the exam loves this contrast.',
      ], [
        F('le-patrimoine', 'le patrimoine', 'heritage'),
        F('transmettre', 'transmettre', 'to pass on, to hand down'),
        F('le-savoir-faire', 'le savoir-faire', 'know-how, craft skills'),
        F('tomber-dans-l-oubli', 'tomber dans l’oubli', 'to sink into oblivion'),
        F('figer', 'figer', 'to freeze, to fix in place'),
        F('la-subvention', 'la subvention', 'the grant, the subsidy'),
        F('le-mecenat', 'le mécénat', 'patronage, sponsorship of the arts'),
        F('la-posterite', 'la postérité', 'posterity'),
        F('perenne', 'pérenne', 'lasting, long-term'),
      ], [
        x('Sans subvention pérenne, ce musée finira par fermer.', 'Without lasting funding, this museum will end up closing.'),
        x('Ces artisans transmettent un savoir-faire vieux de trois siècles.', 'These craftspeople pass on know-how that is three centuries old.'),
      ], [
        fill(COMPLETE, 'Son œuvre est tombée dans l’＿ : plus personne ne la lit.', ['oubli', 'avenir', 'écrit'], 'Tomber dans l’oubli = to be forgotten.', 'Her work has sunk into oblivion: nobody reads it any more.'),
        fill(COMPLETE, 'Une banque finance la restauration : c’est du ＿.', ['mécénat', 'patrimoine', 'savoir-faire'], 'Private support for the arts = le mécénat.', 'A bank is funding the restoration: that is sponsorship.'),
        tf('À trop vouloir protéger une tradition, on risque de la figer.', 'Too much protection can stop a tradition from living.', True, 'Figer = to freeze.'),
        reply('Une spectatrice', 'Moderniser Molière ? Quel manque de respect !', 'You defend modern stagings.', ['Une œuvre que l’on cesse de réinventer finit par mourir.', 'Molière n’a pas répondu à ma lettre.', 'Je préfère les meubles modernes.'], 'Answer with a principle, not with a personal taste.'),
      ]),
  ])])

# ═════════════════════════ 4 : le quai des Orfèvres — degrés de certitude, hypothèses, justice ═════════════════════════
W4 = WORLD('dalfc1-w4', ('Sur la piste de la Chienne de la reine', 'On the trail of the Queen’s Spaniel'), REGION,
  ('Doser sa certitude, construire des hypothèses et parler d’enquête et de justice.', 'Fine-tune certainty, build hypotheses and talk about investigations and justice.'),
  (('La Chienne de la reine', 'The Queen’s Spaniel'), '√', ('Quelques traces dans le sable, et Zadig décrivit la Chienne de la reine sans l’avoir jamais vue. On le jeta en prison pour cela. Déduis avec prudence, et dis toujours à quel point tu en es sûr.', 'A few tracks in the sand, and Zadig described the Queen’s Spaniel without ever having seen her. He was thrown into prison for it. Deduce with care, and always say how sure you are.')),
  [CH('dalfc1-w4-c1', ('Des traces dans le sable', 'Tracks in the sand'), [
    LESSON('fr-degres-certitude', ('Il se peut que, il y a fort à parier : doser sa certitude', 'Il se peut que, il y a fort à parier: degrees of certainty'), ('Affirmer ni trop, ni trop peu.', 'Claim neither too much nor too little.'), 10, [
        'Strong: Il ne fait aucun doute que, Force est de constater que (one has to admit that), both + indicative. Likely: Il y a fort à parier que (it’s a safe bet that) + indicative. Possible: Il se peut que + subjunctive.',
        'Devoir and pouvoir express deduction: Elle a dû passer par ici (she must have). Il a pu se tromper (he may have). Il ne peut pas avoir vu ça (he can’t have).',
        'The journalistic conditional reports without vouching: Le voleur serait en fuite (is reportedly on the run); Il aurait agi seul. It is not a condition: nothing has been confirmed.',
      ], [
        FG('il-se-peut-que', 'il se peut que + subjonctif', 'it may be that'),
        FG('fort-a-parier', 'il y a fort à parier que', 'it is a safe bet that'),
        FG('force-est-de', 'force est de constater que', 'one has to admit that'),
        FG('aucun-doute', 'il ne fait aucun doute que', 'there is no doubt that'),
        FG('a-du', 'elle a dû + infinitif', 'she must have (deduction)'),
        FG('a-pu', 'il a pu + infinitif', 'he may have (deduction)'),
        FG('cond-journal', 'il serait en fuite', 'he is reportedly on the run'),
        F('l-indice', 'l’indice', 'the clue'),
        F('deduire', 'déduire', 'to deduce'),
      ], [
        x('Les traces sont légères : l’animal a dû passer il y a une heure.', 'The tracks are light: the animal must have passed an hour ago.'),
        x('Selon la police, les tableaux auraient quitté le pays.', 'According to the police, the paintings have reportedly left the country.'),
      ], [
        fill(CHOOSE, 'Il se peut qu’elle ＿ déjà partie.', ['soit', 'est', 'serait'], 'Il se peut que + subjunctive.', 'She may already have left.'),
        fill(CHOOSE, 'La lumière est éteinte : ils ＿ dû sortir.', ['ont', 'auront', 'soient'], 'Avoir dû + infinitive: a deduction about the past.', 'The light is off: they must have gone out.'),
        tf('Le ministre aurait démissionné.', 'The news is confirmed.', False, 'The journalistic conditional: this is reported, not verified.'),
        fill(COMPLETE, '＿ est de constater que rien n’a changé.', ['Force', 'Faute', 'Fort'], 'The set phrase force est de + infinitive.', 'One has to admit that nothing has changed.'),
      ]),
    LESSON('fr-hypotheses', ('Quand bien même, pour peu que : hypothèses fines', 'Quand bien même, pour peu que: finer hypotheses'), ('Varier les hypothèses au-delà de « si ».', 'Go beyond si when making hypotheses.'), 11, [
        'With the subjunctive: à supposer que, en admettant que (supposing that), pour peu que (if only, it takes no more than): Pour peu qu’il pleuve, tout s’arrête. Si tant est que doubts: Je l’attends, si tant est qu’il vienne (if he comes at all).',
        'With the conditional in both halves: quand bien même (even if): Quand bien même on me paierait, je refuserais.',
        'Without any link word: Un mot de plus, et je pars. Sans toi, j’aurais échoué. Literary: N’eût été la pluie… (had it not been for the rain), fût-ce (even if it be): J’irai, fût-ce à pied.',
      ], [
        FG('a-supposer-que', 'à supposer que + subjonctif', 'supposing that'),
        FG('pour-peu-que', 'pour peu que + subjonctif', 'if only …, it only takes … for'),
        FG('si-tant-est-que', 'si tant est que + subjonctif', 'if indeed (with doubt)'),
        FG('quand-bien-meme', 'quand bien même + conditionnel', 'even if (however unlikely)'),
        FG('n-eut-ete', 'n’eût été + nom', 'had it not been for'),
        FG('fut-ce', 'fût-ce', 'even if it be, be it'),
        FG('faute-de-quoi', 'faute de quoi', 'failing which'),
        F('la-piste', 'la piste', 'the trail, the lead'),
        F('ecarter', 'écarter', 'to rule out, to set aside'),
      ], [
        x('Quand bien même il serait coupable, il aurait droit à un avocat.', 'Even if he were guilty, he would be entitled to a lawyer.'),
        x('Pour peu qu’on lui sourie, elle raconte toute sa vie.', 'You only have to smile at her and she tells you her whole life story.'),
      ], [
        fill(CHOOSE, 'À supposer que tu ＿ raison, que ferons-nous ?', ['aies', 'as', 'aurais'], 'À supposer que + subjunctive.', 'Supposing you are right, what will we do?'),
        fill(CHOOSE, 'Quand bien même il ＿ des excuses, je ne lui parlerais plus.', ['ferait', 'fasse', 'fera'], 'Quand bien même + conditional.', 'Even if he apologised, I wouldn’t speak to him any more.'),
        fill(COMPLETE, 'Répondez avant lundi, ＿ de quoi votre dossier sera refusé.', ['faute', 'force', 'cause'], 'Faute de quoi = otherwise, failing which.', 'Reply before Monday, failing which your application will be rejected.'),
        tf('Il nous aidera, si tant est qu’il en soit capable.', 'The speaker has doubts about his ability.', True, 'Si tant est que casts doubt on the condition itself.'),
      ]),
  ]),
  CH('dalfc1-w4-c2', ('Devant les juges', 'Before the judges'), [
    LESSON('fr-justice', ('Soupçonner, accuser, acquitter : la justice', 'Soupçonner, accuser, acquitter: justice'), ('Suivre une affaire et discuter d’une peine.', 'Follow a case and discuss a sentence.'), 10, [
        'The order of events: porter plainte (to press charges), une enquête, un suspect mis en examen (placed under formal investigation), un procès (a trial), un verdict: condamné or acquitté.',
        'People: le juge, l’avocat, le procureur (public prosecutor), les jurés (jurors), la victime. Une peine is a sentence, une amende a fine; purger sa peine = to serve one’s sentence.',
        'The principles of a debate: la présomption d’innocence, le bénéfice du doute, des circonstances atténuantes (mitigating circumstances), la récidive (reoffending), la réinsertion (return to society).',
      ], [
        F('porter-plainte', 'porter plainte', 'to press charges, to file a complaint'),
        F('l-enquete', 'l’enquête', 'the investigation, the inquiry'),
        F('soupconner', 'soupçonner', 'to suspect (someone)'),
        F('le-proces', 'le procès', 'the trial'),
        F('l-avocat', 'l’avocat / l’avocate', 'the lawyer'),
        F('la-peine', 'la peine', 'the sentence (punishment)'),
        F('acquitter', 'acquitter', 'to acquit'),
        F('coupable', 'coupable', 'guilty'),
        F('la-presomption', 'la présomption d’innocence', 'the presumption of innocence'),
      ], [
        x('Faute de preuves, la cour l’a acquitté au bénéfice du doute.', 'For lack of proof, the court acquitted him, giving him the benefit of the doubt.'),
        x('L’avocate a invoqué des circonstances atténuantes.', 'The lawyer pleaded mitigating circumstances.'),
      ], [
        fill(COMPLETE, 'Tant qu’il n’est pas jugé, la ＿ d’innocence s’applique.', ['présomption', 'peine', 'plainte'], 'A person is innocent until proved guilty.', 'Until he has been tried, the presumption of innocence applies.'),
        fill(COMPLETE, 'On lui a volé son sac : elle a porté ＿.', ['plainte', 'peine', 'procès'], 'Porter plainte = to go to the police and file a complaint.', 'Her bag was stolen: she filed a complaint.'),
        tf('L’accusé a été acquitté.', 'He has to go to prison.', False, 'Acquitter = to declare not guilty.'),
        reply('Le juge', 'Vous avez décrit l’animal sans l’avoir vu ? Voilà qui est suspect !', 'Explain your reasoning.', ['Je n’ai fait que déduire : les traces parlaient d’elles-mêmes.', 'Je voudrais acheter ce chien.', 'La peine, c’est triste.'], 'Ne faire que + infinitive = to do nothing but: I merely deduced.'),
      ]),
  ])])

# ═════════════════════════ 5 : les prés de la Villette — images, concessions fines, mots proches ═════════════════════════
W5 = WORLD('dalfc1-w5', ('Le secret du Taureau blanc', 'The White Bull’s secret'), REGION,
  ('Comprendre les expressions imagées, concéder avec élégance et éviter les mots qui se ressemblent.', 'Understand figurative expressions, concede elegantly and avoid words that look alike.'),
  (('Le Taureau blanc', 'The White Bull'), '≠', ('Dans les prés de la Villette broute un Taureau blanc qui fut roi. Il ne peut pas dire son nom, seulement des images. Prends-le par les cornes, mais pas au pied de la lettre.', 'In the meadows of La Villette grazes a White Bull who was once a king. He cannot say his name, only speak in images. Take him by the horns, but not literally.')),
  [CH('dalfc1-w5-c1', ('Parler par images', 'Speaking in images'), [
    LESSON('fr-images', ('Prendre le taureau par les cornes : les images', 'Prendre le taureau par les cornes: figurative language'), ('Comprendre des expressions figurées courantes à l’écrit.', 'Understand figurative expressions common in writing.'), 10, [
        'A dead metaphor hides in many press phrases: prendre le taureau par les cornes (to tackle a problem head-on), jeter de l’huile sur le feu (to add fuel to the fire), tirer la sonnette d’alarme (to sound the alarm).',
        'Risk and failure: marcher sur des œufs (to tread carefully), l’arroseur arrosé (the biter bit), une épée de Damoclès (a threat hanging over someone), le talon d’Achille (the weak spot).',
        'Do not change the words: idioms are fixed. In an essay, one image well placed is enough; two in the same sentence clash.',
      ], [
        F('le-taureau', 'prendre le taureau par les cornes', 'to tackle the problem head-on'),
        F('l-huile-sur-le-feu', 'jeter de l’huile sur le feu', 'to add fuel to the fire'),
        F('la-sonnette', 'tirer la sonnette d’alarme', 'to sound the alarm'),
        F('sur-des-oeufs', 'marcher sur des œufs', 'to tread very carefully'),
        F('le-talon-d-achille', 'le talon d’Achille', 'the weak spot, the Achilles heel'),
        F('la-partie-emergee', 'la partie émergée de l’iceberg', 'the tip of the iceberg'),
        F('faire-couler-de-l-encre', 'faire couler beaucoup d’encre', 'to be much written about'),
        F('passer-sous-silence', 'passer sous silence', 'to say nothing about, to keep quiet about'),
        F('voir-d-un-bon-oeil', 'voir d’un mauvais œil', 'to take a dim view of'),
      ], [
        x('Les médecins tirent la sonnette d’alarme depuis dix ans.', 'Doctors have been sounding the alarm for ten years.'),
        x('Cette affaire a fait couler beaucoup d’encre.', 'This affair has been much written about.'),
      ], [
        fill(COMPLETE, 'Au lieu de calmer les choses, il jette de l’huile sur le ＿.', ['feu', 'pain', 'taureau'], 'Jeter de l’huile sur le feu = to make a quarrel worse.', 'Instead of calming things down, he is adding fuel to the fire.'),
        fill(COMPLETE, 'Avec un client aussi susceptible, on marche sur des ＿.', ['œufs', 'cornes', 'lumières'], 'Marcher sur des œufs = to be extremely careful.', 'With such a touchy client, you have to tread very carefully.'),
        tf('Le rapport passe ce problème sous silence.', 'The report does not mention the problem.', True, 'Passer sous silence = to leave out on purpose.'),
        tf('Les voisins voient ce projet d’un mauvais œil.', 'The neighbours welcome the project.', False, 'Voir d’un mauvais œil = to disapprove of.'),
      ]),
    LESSON('fr-concession-c1', ('Si habile soit-il, il n’en est pas moins roi : concéder', 'Si habile soit-il, il n’en est pas moins roi: conceding'), ('Accorder un point tout en gardant l’avantage.', 'Grant a point while keeping the upper hand.'), 11, [
        'However + adjective: si + adjective + que + subjunctive: Si puissant qu’il soit, il a peur. Inverted and more elegant: Si puissant soit-il. Also aussi… que and, literary, quelque… que. Tout… que usually takes the indicative: Tout roi qu’il est…',
        'Ne pas en être moins: Il est riche, il n’en est pas moins seul (he is none the less lonely). Pour autant follows a negative: Il a gagné ; il n’est pas satisfait pour autant (for all that).',
        'Il a beau pleuvoir, nous sortons you already know. Add quoi qu’il en soit (be that as it may), en dépit de (in spite of), and au demeurant (for all that, as it happens).',
      ], [
        FG('si-que-soit', 'si puissant qu’il soit', 'however powerful he may be'),
        FG('n-en-pas-moins', 'il n’en est pas moins', 'he is nonetheless …'),
        FG('pour-autant', 'pour autant', 'for all that (after a negative)'),
        FG('tout-que', 'tout roi qu’il est', 'king though he is'),
        FG('quoi-qu-il-en-soit', 'quoi qu’il en soit', 'be that as it may'),
        F('en-depit-de', 'en dépit de', 'in spite of (formal)'),
        F('habile', 'habile', 'skilful, deft'),
        F('puissant', 'puissant / puissante', 'powerful'),
        F('l-emporter', 'l’emporter sur', 'to prevail over, to outweigh'),
      ], [
        x('Si brillante soit-elle, cette démonstration ne convainc personne.', 'However brilliant it may be, this demonstration convinces nobody.'),
        x('Le texte est court ; il n’en est pas moins difficile.', 'The text is short; it is difficult nonetheless.'),
      ], [
        fill(CHOOSE, 'Si riches qu’ils ＿, ils ne peuvent pas tout acheter.', ['soient', 'sont', 'seraient'], 'Si + adjective + que + subjunctive.', 'However rich they may be, they can’t buy everything.'),
        fill(COMPLETE, 'Il s’est excusé ; elle ne lui a pas pardonné pour ＿.', ['autant', 'moins', 'cela dit'], 'Pour autant, after a negative: for all that.', 'He apologised; she did not forgive him for all that.'),
        tf('L’exercice est ludique ; il n’en est pas moins exigeant.', 'The exercise is demanding.', True, 'Il n’en est pas moins = it is nonetheless.'),
        order('However talented she may be, she has to practise.', ['Si douée', 'soit-elle,', 'elle doit', 's’entraîner.'], 'Si + adjective + inverted subjunctive.'),
      ]),
  ]),
  CH('dalfc1-w5-c2', ('Des mots qui se ressemblent', 'Words that look alike'), [
    LESSON('fr-paronymes', ('Éminent ou imminent ? : les paronymes', 'Éminent or imminent?: lookalike words'), ('Choisir le mot exact entre deux voisins.', 'Pick the exact word from two lookalikes.'), 10, [
        'One letter changes everything: éminent (distinguished) / imminent (about to happen); la conjoncture (the economic situation) / la conjecture (a guess); recouvrir (to cover) / recouvrer (to regain: recouvrer la santé).',
        'Other pairs: une allusion / une illusion; l’affection / l’infection; effraction (breaking in) / infraction (offence); collision (crash) / collusion (secret agreement); acception (sense of a word) / acceptation.',
        'Careful with French–English lookalikes too: éventuellement = possibly, sensible = sensitive, achever = to finish off, délai = time allowed, not delay.',
      ], [
        F('eminent', 'éminent / éminente', 'eminent, distinguished'),
        F('imminent', 'imminent / imminente', 'imminent, about to happen'),
        F('la-conjoncture', 'la conjoncture', 'the economic situation, the current climate'),
        F('la-conjecture', 'la conjecture', 'the conjecture, the guess'),
        F('recouvrer', 'recouvrer', 'to regain, to recover (health, money)'),
        F('l-infraction', 'l’infraction', 'the offence, the breach of a rule'),
        F('l-effraction', 'l’effraction', 'breaking and entering'),
        F('eventuellement', 'éventuellement', 'possibly, if need be'),
        F('sensible', 'sensible', 'sensitive'),
      ], [
        x('Une éminente historienne a donné la conférence.', 'A distinguished historian gave the lecture.'),
        x('Elle a recouvré la vue après l’opération.', 'She regained her sight after the operation.'),
      ], [
        fill(COMPLETE, 'Le ciel est noir : l’orage est ＿.', ['imminent', 'éminent', 'émergent'], 'Imminent = about to happen.', 'The sky is black: a storm is imminent.'),
        fill(COMPLETE, 'Dans la ＿ actuelle, les entreprises n’embauchent plus.', ['conjoncture', 'conjecture', 'conjugaison'], 'La conjoncture = the economic climate.', 'In the current climate, companies are no longer hiring.'),
        fill(COMPLETE, 'Les voleurs sont entrés par ＿.', ['effraction', 'infraction', 'affection'], 'Entrer par effraction = to break in.', 'The burglars broke in.'),
        tf('Je passerai éventuellement demain.', 'The visit is certain.', False, 'Éventuellement = possibly. For “eventually”, say finalement.'),
      ]),
  ])])

# ═════════════════════════ 6 : le café de la Régence — stratégies d'argumentation, travail, sophismes ═════════════════════════
W6 = WORLD('dalfc1-w6', ('L’automate du café de la Régence', 'The automaton of the Café de la Régence'), REGION,
  ('Anticiper une objection, débattre du travail et démasquer un raisonnement trompeur.', 'Anticipate an objection, debate work and unmask misleading reasoning.'),
  (('Le Joueur d’échecs', 'The Chess Player'), '½', ('Au café de la Régence, le Joueur d’échecs mécanique bat tout le monde, même les machines qui lui parlent. Quelqu’un se cache-t-il dans le meuble ? Prévois trois coups d’avance, et ouvre le tiroir.', 'At the Café de la Régence, the mechanical Chess Player beats everyone, even the machines that talk to him. Is someone hiding in the cabinet? Think three moves ahead, and open the drawer.')),
  [CH('dalfc1-w6-c1', ('Trois coups d’avance', 'Three moves ahead'), [
    LESSON('fr-strategies', ('On m’objectera que… : devancer l’adversaire', 'On m’objectera que…: getting ahead of your opponent'), ('Annoncer une objection pour mieux y répondre.', 'Raise an objection the better to answer it.'), 10, [
        'Raise the objection yourself: On m’objectera que…, D’aucuns diront que… (some will say, formal), Il est de bon ton de dire que… (it is fashionable to say). Then turn: Soit. Il n’empêche que…, Toujours est-il que… (the fact remains).',
        'The rhetorical question carries the reader along: Qui oserait prétendre le contraire ? À quoi bon ? But do not leave a real question unanswered in an essay.',
        'Encore que + subjunctive corrects yourself: C’est utile, encore que le coût soit élevé. A fortiori (all the more so), en l’état (as things stand) and a contrario give a scholarly tone.',
      ], [
        FG('on-m-objectera', 'on m’objectera que', 'people will object that'),
        FG('d-aucuns', 'd’aucuns', 'some people (formal)'),
        FG('il-n-empeche-que', 'il n’empêche que', 'all the same, that does not alter the fact that'),
        FG('toujours-est-il', 'toujours est-il que', 'the fact remains that'),
        FG('encore-que', 'encore que + subjonctif', 'although, then again (correcting oneself)'),
        FG('a-quoi-bon', 'à quoi bon + infinitif ?', 'what is the point of …?'),
        F('a-fortiori', 'a fortiori', 'all the more so, a fortiori'),
        F('devancer', 'devancer', 'to get ahead of, to forestall'),
        F('l-adversaire', 'l’adversaire', 'the opponent'),
      ], [
        x('On m’objectera que la mesure coûte cher ; il n’empêche que l’inaction coûte davantage.', 'People will object that the measure is expensive; all the same, doing nothing costs more.'),
        x('D’aucuns y voient un progrès, encore que les preuves manquent.', 'Some see it as progress, although proof is lacking.'),
      ], [
        fill(COMPLETE, 'Il a peut-être raison ; ＿ est-il qu’il n’a rien prouvé.', ['toujours', 'jamais', 'encore'], 'Toujours est-il que = the fact remains that.', 'He may be right; the fact remains that he has proved nothing.'),
        fill(CHOOSE, 'C’est une bonne idée, encore qu’elle ＿ difficile à appliquer.', ['soit', 'est', 'sera'], 'Encore que + subjunctive.', 'It’s a good idea, although it is hard to put into practice.'),
        tf('À quoi bon se plaindre ?', 'The speaker thinks complaining is useful.', False, 'À quoi bon… ? is a rhetorical question: there is no point.'),
        reply('Le Joueur d’échecs', 'Une machine ne se trompe jamais. Échec !', 'Concede, then answer.', ['Soit. Toujours est-il que quelqu’un l’a construite.', 'D’aucuns jouent aux cartes.', 'À quoi bon les échecs ? Je rentre.'], 'Soit = granted. Then toujours est-il que brings in your decisive point.'),
      ]),
    LESSON('fr-sophismes', ('Amalgame et cercle vicieux : raisonnements trompeurs', 'Amalgame and cercle vicieux: misleading reasoning'), ('Démasquer un argument qui ne tient pas.', 'Unmask an argument that does not hold up.'), 10, [
        'Common faults: une généralisation abusive (one case becomes a rule), un amalgame (lumping different things together), un faux dilemme (only two choices offered), un procès d’intention (judging motives, not facts).',
        'Corrélation n’est pas causalité: ice cream and sunburn both rise in summer. A cercle vicieux is a vicious circle; tourner en rond, to go round in circles.',
        'To say so politely: Votre raisonnement ne tient pas (does not hold), C’est un raccourci (an oversimplification), Vous extrapolez, Cela ne va pas de soi (that is not self-evident).',
      ], [
        F('la-generalisation', 'la généralisation abusive', 'the sweeping generalisation'),
        F('l-amalgame', 'l’amalgame', 'lumping different things together'),
        F('le-proces-d-intention', 'le procès d’intention', 'judging someone on assumed motives'),
        F('le-raccourci', 'le raccourci', 'the shortcut, the oversimplification'),
        F('le-cercle-vicieux', 'le cercle vicieux', 'the vicious circle'),
        F('le-prejuge', 'le préjugé', 'prejudice, the preconceived idea'),
        FG('aller-de-soi', 'aller de soi', 'to be self-evident, to go without saying'),
        F('tenir-debout', 'ne pas tenir debout', 'not to hold water, to make no sense'),
        F('fallacieux', 'fallacieux / fallacieuse', 'fallacious, misleading'),
      ], [
        x('Confondre fraudeurs et chômeurs, c’est faire un amalgame.', 'Confusing benefit cheats with the unemployed is lumping different things together.'),
        x('Que la technique libère l’homme, cela ne va pas de soi.', 'It is by no means self-evident that technology sets people free.'),
      ], [
        fill('Name the faulty reasoning.', '« Mon voisin conduit mal, donc tous les gens du Nord conduisent mal. » C’est une ＿ abusive.', ['généralisation', 'conjoncture', 'présomption'], 'One case turned into a rule: une généralisation abusive.', '“My neighbour drives badly, so everyone from the north drives badly.” That is a sweeping generalisation.'),
        fill(COMPLETE, 'Il invente sans cesse des excuses qui ne tiennent pas ＿.', ['debout', 'parole', 'compte'], 'Ne pas tenir debout = to make no sense.', 'He keeps making up excuses that don’t hold water.'),
        tf('Sans expérience, pas d’emploi ; sans emploi, pas d’expérience.', 'This describes a vicious circle.', True, 'Each problem causes the other: un cercle vicieux.'),
        reply('Un joueur', 'Vous critiquez cette loi ? C’est que vous détestez votre pays !', 'He attacks your motives, not your arguments.', ['C’est un procès d’intention : parlons plutôt des faits.', 'Oui, la loi est très longue.', 'Mon pays préféré est la Belgique.'], 'Un procès d’intention = judging assumed motives. Bring the debate back to the facts.'),
      ]),
  ]),
  CH('dalfc1-w6-c2', ('Qui fait tourner la machine ?', 'Who keeps the machine running?'), [
    LESSON('fr-travail-c1', ('Précarité, reconversion, sens : le travail', 'Précarité, reconversion, sens: work'), ('Débattre du monde du travail et de l’automatisation.', 'Debate the world of work and automation.'), 9, [
        'The market: le chômage (unemployment), embaucher / licencier (to hire / to lay off), un CDI (permanent contract), un CDD (fixed-term contract), la précarité (job insecurity), la main-d’œuvre (labour force).',
        'Change: l’automatisation, une reconversion (a career change), la formation continue (lifelong learning), une tâche répétitive. La pénibilité is how hard on the body a job is.',
        'Meaning: s’épanouir (to thrive), la reconnaissance (recognition), le partage du travail. A classic question for the DALF: Le travail nous rend-il libres ou dépendants ?',
      ], [
        F('le-chomage', 'le chômage', 'unemployment'),
        F('embaucher', 'embaucher', 'to hire, to take on'),
        F('licencier', 'licencier', 'to lay off, to dismiss'),
        F('la-precarite', 'la précarité', 'job insecurity, precariousness'),
        F('la-main-d-oeuvre', 'la main-d’œuvre', 'the labour force'),
        F('la-reconversion', 'la reconversion', 'the career change, retraining'),
        F('la-tache', 'la tâche', 'the task'),
        F('s-epanouir', 's’épanouir', 'to thrive, to blossom'),
        F('la-reconnaissance', 'la reconnaissance', 'recognition, gratitude'),
      ], [
        x('À quarante ans, il a entamé une reconversion et s’épanouit enfin.', 'At forty, he embarked on a career change and is thriving at last.'),
        x('L’automatisation supprime des tâches plutôt que des métiers.', 'Automation does away with tasks rather than jobs.'),
      ], [
        fill(COMPLETE, 'L’usine ferme : trois cents ouvriers seront ＿.', ['licenciés', 'embauchés', 'épanouis'], 'Licencier = to lay off.', 'The factory is closing: three hundred workers will be laid off.'),
        fill(COMPLETE, 'Enchaîner des contrats de deux semaines, c’est vivre dans la ＿.', ['précarité', 'reconnaissance', 'pérennité'], 'Précarité = insecurity.', 'Going from one two-week contract to another means living in insecurity.'),
        tf('L’entreprise manque de main-d’œuvre.', 'The company has trouble finding enough workers.', True, 'La main-d’œuvre = workers, the labour force.'),
        reply('Une collègue', 'Les robots finiront par prendre tous nos emplois.', 'Qualify her statement.', ['C’est un raccourci : ils remplacent des tâches, rarement un métier entier.', 'Mon robot est en panne depuis mardi.', 'Alors, licencions les robots !'], 'Point out the oversimplification, then draw a distinction.'),
      ]),
  ])])

# ═════════════════════════ 7 : la montgolfière de Versailles — verbes précis, écologie, société ═════════════════════════
W7 = WORLD('dalfc1-w7', ('L’envol du Coq', 'The Rooster’s flight'), REGION,
  ('Remplacer les verbes passe-partout, parler d’écologie et analyser les fractures d’une société.', 'Replace all-purpose verbs, talk about ecology and analyse the divides in a society.'),
  (('Le Coq de la montgolfière', 'The Balloon Rooster'), '↑', ('En 1783, un mouton, un canard et un Coq s’envolèrent de Versailles devant le roi. Depuis, le Coq raconte ce qu’il a vu d’en haut, mais avec toujours les mêmes mots. Offre-lui les verbes justes.', 'In 1783, a sheep, a duck and a Rooster took off from Versailles before the king. Ever since, the Rooster has been telling what he saw from above, but always in the same words. Give him the right verbs.')),
  [CH('dalfc1-w7-c1', ('Lâcher du lest', 'Dropping ballast'), [
    LESSON('fr-verbes-precis', ('Faire, dire, avoir, mettre : trouver le verbe juste', 'Faire, dire, avoir, mettre: finding the right verb'), ('Enrichir un texte en évitant les verbes passe-partout.', 'Enrich a text by avoiding all-purpose verbs.'), 10, [
        'Faire: commettre une erreur, exercer un métier, accomplir un exploit, dresser une liste. Avoir: éprouver un sentiment, jouir d’une bonne réputation, bénéficier d’une aide. Mettre: consacrer du temps, instaurer une règle.',
        'Il y a: replace it with a verb that shows something. Il y a un problème → Un problème se pose, subsiste (remains), surgit (crops up). Il y a beaucoup de touristes → Les touristes affluent.',
        'The noun decides: relever un défi (to take up a challenge), susciter l’intérêt (to arouse), remédier à un problème (to remedy), assouvir sa curiosité (to satisfy). Learn the pair, not the verb alone.',
      ], [
        F('commettre', 'commettre une erreur', 'to make a mistake (formal)'),
        F('exercer', 'exercer un métier', 'to practise a profession'),
        F('eprouver', 'éprouver', 'to feel, to experience (an emotion)'),
        F('beneficier', 'bénéficier de', 'to benefit from, to enjoy (a right)'),
        F('consacrer', 'consacrer du temps à', 'to devote time to'),
        F('relever-un-defi', 'relever un défi', 'to take up a challenge'),
        F('susciter', 'susciter', 'to arouse, to give rise to'),
        F('remedier', 'remédier à', 'to remedy, to put right'),
        F('subsister', 'subsister', 'to remain, to persist'),
      ], [
        x('Ce premier vol suscita un enthousiasme immense.', 'This first flight aroused immense enthusiasm.'),
        x('Des doutes subsistent, auxquels il faudra remédier.', 'Doubts remain, and they will have to be dealt with.'),
      ], [
        fill('Replace « a fait ».', 'Il a ＿ une grave erreur.', ['commis', 'exercé', 'suscité'], 'Commettre une erreur, un crime, une faute.', 'He made a serious mistake.'),
        fill('Replace « a ».', 'Elle ＿ de la honte à l’idée de mentir.', ['éprouve', 'bénéficie', 'consacre'], 'Éprouver un sentiment. Bénéficier needs de + an advantage.', 'She feels ashamed at the idea of lying.'),
        fill('Replace « met ».', 'Il ＿ ses soirées à l’étude des nuages.', ['consacre', 'remédie', 'subsiste'], 'Consacrer du temps à quelque chose.', 'He devotes his evenings to the study of clouds.'),
        tf('Cette annonce a suscité la colère.', 'The announcement calmed people down.', False, 'Susciter = to give rise to.'),
      ]),
    LESSON('fr-ecologie-c1', ('Sobriété, biodiversité, greenwashing : l’écologie', 'Sobriété, biodiversité, greenwashing: ecology'), ('Discuter d’un choix écologique sans slogans.', 'Discuss an ecological choice without slogans.'), 10, [
        'The facts: le réchauffement climatique, la biodiversité, une espèce menacée, la sécheresse (drought), l’empreinte carbone (carbon footprint), épuiser les ressources (to use up).',
        'The answers: la sobriété (using less by choice), les énergies renouvelables, taxer, inciter, interdire. L’écoblanchiment, or greenwashing, makes a company look greener than it is.',
        'The debate: Qui doit payer ? Les petits gestes suffisent-ils ? Useful phrases: être tributaire de (to depend on), faire peser sur (to place the burden on), à long terme, coûte que coûte (at all costs).',
      ], [
        F('le-rechauffement', 'le réchauffement climatique', 'global warming'),
        F('la-secheresse', 'la sécheresse', 'drought'),
        F('l-empreinte', 'l’empreinte carbone', 'the carbon footprint'),
        F('epuiser', 'épuiser les ressources', 'to use up resources'),
        F('l-espece-menacee', 'l’espèce menacée', 'the endangered species'),
        F('la-sobriete', 'la sobriété', 'sobriety, using less by choice'),
        F('renouvelable', 'renouvelable', 'renewable'),
        F('l-ecoblanchiment', 'l’écoblanchiment', 'greenwashing'),
        F('coute-que-coute', 'coûte que coûte', 'at all costs'),
      ], [
        x('Peindre un avion en vert relève de l’écoblanchiment.', 'Painting a plane green is a case of greenwashing.'),
        x('La sobriété ne saurait peser sur les seuls ménages modestes.', 'The effort of using less cannot fall on low-income households alone.'),
      ], [
        fill(COMPLETE, 'Il n’a pas plu depuis avril : la ＿ menace les récoltes.', ['sécheresse', 'sobriété', 'biodiversité'], 'La sécheresse = drought.', 'It hasn’t rained since April: drought is threatening the crops.'),
        fill(COMPLETE, 'Le vent et le soleil sont des énergies ＿.', ['renouvelables', 'menacées', 'épuisées'], 'Renouvelable = renewable.', 'Wind and sun are renewable energies.'),
        tf('Cette marque a été accusée d’écoblanchiment.', 'Its green image is considered misleading.', True, 'Écoblanchiment = greenwashing.'),
        reply('Un passant', 'Trier mes déchets ? Une goutte d’eau dans l’océan !', 'Answer without lecturing.', ['Certes, mais les gestes individuels préparent les choix collectifs.', 'L’océan est à deux heures d’ici.', 'Vous êtes un égoïste, voilà tout.'], 'Concede, then widen the point. An insult is never an argument.'),
      ]),
  ]),
  CH('dalfc1-w7-c2', ('Vu d’en haut, vu d’en bas', 'Seen from above, seen from below'), [
    LESSON('fr-societe', ('Fracture, mixité, lien social : lire une société', 'Fracture, mixité, lien social: reading a society'), ('Analyser les inégalités avec un vocabulaire neutre.', 'Analyse inequality with neutral vocabulary.'), 9, [
        'The divides: les inégalités, la fracture numérique (the digital divide), l’exclusion, être défavorisé (disadvantaged), un clivage (a split in opinion). Le fossé se creuse = the gap is widening.',
        'What holds things together: le lien social (the social bond), la solidarité, la mixité sociale (a social mix), l’intégration, vivre ensemble, used as a noun: le vivre-ensemble.',
        'Neutral writing avoids eux and nous. Prefer les ménages modestes (low-income households), les personnes âgées, les pouvoirs publics (the authorities) and say who measures what.',
      ], [
        F('l-inegalite', 'l’inégalité', 'inequality'),
        F('la-fracture-numerique', 'la fracture numérique', 'the digital divide'),
        F('defavorise', 'défavorisé / défavorisée', 'disadvantaged, underprivileged'),
        F('le-clivage', 'le clivage', 'the split, the division (of opinion)'),
        F('le-fosse', 'le fossé', 'the gap, the ditch'),
        F('le-lien-social', 'le lien social', 'the social bond, social cohesion'),
        F('la-mixite', 'la mixité sociale', 'social mix, diversity of backgrounds'),
        F('les-pouvoirs-publics', 'les pouvoirs publics', 'the public authorities'),
        F('le-menage', 'le ménage', 'the household'),
      ], [
        x('Le fossé se creuse entre les métropoles et les campagnes.', 'The gap is widening between big cities and the countryside.'),
        x('Un café qui ferme, c’est un peu de lien social qui disparaît.', 'When a café closes, a little social cohesion disappears.'),
      ], [
        fill(COMPLETE, 'Sans ordinateur ni réseau, ces villages subissent la fracture ＿.', ['numérique', 'sociable', 'publique'], 'La fracture numérique = the digital divide.', 'With neither computers nor a network, these villages suffer from the digital divide.'),
        fill(COMPLETE, 'Entre riches et pauvres, le fossé se ＿.', ['creuse', 'monte', 'tombe'], 'Creuser = to dig: a gap that deepens.', 'The gap between rich and poor is widening.'),
        tf('Ce quartier favorise la mixité sociale.', 'People of different backgrounds live there together.', True, 'La mixité sociale = a mix of social backgrounds.'),
        fill(COMPLETE, 'Les habitants réclament l’aide des ＿ publics.', ['pouvoirs', 'clivages', 'ménages'], 'Les pouvoirs publics = the authorities.', 'The residents are asking for help from the authorities.'),
      ]),
  ])])

# ═════════════════════════ 8 : la censure royale — reprises, synthèse, essai ═════════════════════════
W8 = WORLD('dalfc1-w8', ('Le Griffon de la censure', 'The Griffin of the censors'), REGION,
  ('Assurer la cohésion d’un texte, rédiger une synthèse de 220 mots et construire un essai ou un exposé.', 'Make a text hang together, write a 220-word synthesis and build an essay or a talk.'),
  (('Le Griffon censeur', 'The Censor Griffin'), '№', ('Rien ne s’imprime sans le sceau du Griffon. Il ne corrige pas les idées : il traque les redites, les copies et les opinions glissées en douce dans une synthèse. Rends-lui une page irréprochable.', 'Nothing is printed without the Griffin’s seal. He does not correct ideas: he hunts down repetitions, copying and opinions slipped quietly into a synthesis. Hand him a flawless page.')),
  [CH('dalfc1-w8-c1', ('Un seul fil, plusieurs voix', 'One thread, several voices'), [
    LESSON('fr-reprises', ('Ce dernier, une telle mesure, à cet égard : les reprises', 'Ce dernier, une telle mesure, à cet égard: referring back'), ('Relier les phrases sans se répéter.', 'Link sentences without repeating yourself.'), 9, [
        'Refer back without repeating: ce dernier / cette dernière (the latter), celui-ci, le premier… le second. Or name the idea with a summary noun: cette décision, ce constat (this observation), une telle mesure (such a measure).',
        'Set phrases that hook on: à cet égard (in this respect), en la matière (in this area), dans cette optique (with this in mind), ce faisant (in so doing), à ce titre (as such).',
        'A summary noun also judges: ce phénomène is neutral, ce fléau (this scourge) or cette aubaine (this godsend) is not. In a synthesis, stay neutral.',
      ], [
        FG('ce-dernier', 'ce dernier / cette dernière', 'the latter'),
        FG('un-tel', 'un tel / une telle', 'such a'),
        FG('a-cet-egard', 'à cet égard', 'in this respect'),
        FG('en-la-matiere', 'en la matière', 'in this area, on the subject'),
        FG('dans-cette-optique', 'dans cette optique', 'with this in mind'),
        FG('ce-faisant', 'ce faisant', 'in so doing'),
        F('le-constat', 'le constat', 'the observation, the assessment'),
        F('le-fleau', 'le fléau', 'the scourge'),
        F('l-aubaine', 'l’aubaine', 'the godsend, the windfall'),
      ], [
        x('La ville a interdit les voitures ; une telle mesure divise les commerçants.', 'The city has banned cars; such a measure divides the shopkeepers.'),
        x('L’autrice interroge un éditeur ; ce dernier reconnaît ses erreurs.', 'The author interviews a publisher; the latter admits his mistakes.'),
      ], [
        fill(COMPLETE, 'Le maire a reçu l’architecte. Cette ＿, venue de Lyon, a présenté son projet.', ['dernière', 'telle', 'égard'], 'Cette dernière = the latter, the last person mentioned.', 'The mayor received the architect. The latter, who had come from Lyon, presented her project.'),
        fill(COMPLETE, 'Il a tout avoué ; ＿ faisant, il a perdu son poste.', ['ce', 'en', 'se'], 'Ce faisant = in so doing.', 'He confessed everything; in so doing, he lost his job.'),
        fill('Choose the neutral noun.', 'De plus en plus de citadins partent à la campagne. Ce ＿ s’observe partout en Europe.', ['phénomène', 'fléau', 'scandale'], 'Fléau and scandale pass judgement; phénomène does not.', 'More and more city dwellers are moving to the country. This phenomenon can be seen all over Europe.'),
        tf('Pour les libraires, cette loi est une aubaine.', 'The law helps the booksellers.', True, 'Une aubaine = a godsend.'),
      ]),
    LESSON('fr-synthese', ('Reformuler sans juger : la synthèse', 'Reformuler sans juger: the synthesis'), ('Réunir deux ou trois textes en un seul, avec ses propres mots.', 'Combine two or three texts into one, in your own words.'), 12, [
        'The DALF C1 asks for a synthesis of about 220 words (200 to 240) from two or three documents. It is one new text with its own plan, not one summary after another. No opinion, no outside information, no copied sentences.',
        'Method: note the ideas of each text in a table, group them by theme, find what they share and where they part. Then write: a sentence that sets the topic, two or three parts, linked: Les deux auteurs s’accordent sur…, tandis que…',
        'Verbs to cross the sources: converger, se rejoindre (to agree), diverger, s’opposer, nuancer, compléter. L’un déplore… quand l’autre se félicite de… Keywords may be kept; whole phrases may not.',
      ], [
        F('la-synthese', 'la synthèse', 'the synthesis, the combined summary'),
        F('reformuler', 'reformuler', 'to rephrase'),
        F('s-accorder-sur', 's’accorder sur', 'to agree on'),
        F('converger', 'converger', 'to converge'),
        F('diverger', 'diverger', 'to differ, to diverge'),
        F('nuancer', 'nuancer', 'to qualify (a statement)'),
        F('se-feliciter-de', 'se féliciter de', 'to welcome, to be pleased about'),
        F('la-problematique', 'la problématique', 'the central question, the issue to discuss'),
        F('objectif', 'objectif / objective', 'objective, impartial'),
      ], [
        x('Les deux documents s’accordent sur le constat, mais divergent quant aux remèdes.', 'The two documents agree on the assessment but differ on the remedies.'),
        x('L’un se félicite de cette évolution, quand l’autre la déplore.', 'One welcomes this development, while the other deplores it.'),
      ], [
        fill('Which sentence opening belongs in a synthesis?', '＿, le télétravail modifie nos villes.', ['Selon les deux auteurs', 'À mon humble avis', 'Je suis convaincu que'], 'A synthesis reports the documents and never gives your own opinion.', 'According to both authors, remote work is changing our cities.'),
        fill(COMPLETE, 'Les textes ＿ : l’un défend la gratuité, l’autre la condamne.', ['divergent', 'convergent', 's’accordent'], 'Diverger = to differ. Converger and s’accorder mean the opposite.', 'The texts differ: one defends free access, the other condemns it.'),
        tf('Dans une synthèse, on résume le premier texte, puis le second.', 'This is the right method.', False, 'A synthesis follows its own plan and brings the documents together by idea.'),
        order('Both authors agree on the urgency of the problem.', ['Les deux auteurs', 's’accordent', 'sur l’urgence', 'du problème.'], 'S’accorder sur + noun.'),
      ]),
  ]),
  CH('dalfc1-w8-c2', ('Bon à tirer', 'Passed for press'), [
    LESSON('fr-essai', ('Amorce, thèse, ouverture : l’essai et l’exposé', 'Amorce, thèse, ouverture: the essay and the talk'), ('Construire un essai de 250 mots et un exposé oral.', 'Build a 250-word essay and an oral presentation.'), 12, [
        'After the synthesis comes an essay of at least 250 words on the same topic. This time your opinion is expected. Respect the situation given: an article, a letter or a contribution, with the right reader in mind.',
        'Introduction: une amorce (a fact or a scene that opens), the question, the plan. Development: une thèse per paragraph, an argument, an example, a transition. Conclusion: a clear answer, then une ouverture (a wider question).',
        'Speaking: one hour to prepare, an exposé of 8 to 10 minutes based on several documents, then a debate with the examiners. Announce your plan (Je m’attacherai d’abord à montrer que…), move on (J’en viens à présent à…), never read your notes.',
      ], [
        F('l-amorce', 'l’amorce', 'the opening, the hook (of a text)'),
        F('la-these', 'la thèse', 'the main claim, the thesis'),
        F('l-ouverture', 'l’ouverture', 'the opening, the wider question that ends an essay'),
        F('l-expose', 'l’exposé', 'the presentation, the talk'),
        F('etayer', 'étayer', 'to back up, to support (an argument)'),
        F('aborder', 'aborder', 'to tackle, to approach (a subject)'),
        FG('je-m-attacherai', 'je m’attacherai à montrer que', 'I shall endeavour to show that'),
        FG('j-en-viens-a', 'j’en viens à', 'I now come to'),
        FG('au-terme-de', 'au terme de', 'at the end of (a process)'),
      ], [
        x('J’en viens à présent à la question du financement.', 'I now come to the question of funding.'),
        x('Au terme de cette réflexion, il apparaît que la gratuité a un prix.', 'At the end of this discussion, it appears that free access has a price.'),
      ], [
        fill(COMPLETE, 'Deux exemples viennent ＿ cette thèse.', ['étayer', 'aborder', 'devancer'], 'Étayer une thèse = to support it with proof.', 'Two examples back up this claim.'),
        fill(COMPLETE, 'J’en ＿ maintenant à mon second point.', ['viens', 'vais', 'pars'], 'En venir à = to come to (the next point).', 'I now come to my second point.'),
        reply('L’examinatrice', 'Votre conclusion ne contredit-elle pas votre premier argument ?', 'Defend your presentation.', ['Elle le nuance plutôt : permettez-moi de préciser.', 'Je ne sais plus, c’est écrit sur ma feuille.', 'Oui. Au revoir, Madame.'], 'Accept the discussion and qualify: it is a debate, not an attack.'),
        tf('L’essai du DALF C1 doit rester neutre.', 'You must not give your opinion in it.', False, 'The synthesis is neutral; the essay asks for your reasoned opinion.'),
      ]),
  ])])

write_level('DALFC1', ('DALF C1 : le Cabinet des fées', 'DALF C1: the Fairies’ Cabinet'), REGION, 'Paris of the Enlightenment', 56,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('DALFC1', REGION, ('L’imprimerie de la rue Serpente', 'The printing house in the rue Serpente'))])
