# Génère content/cimaa1/cimaa1.json (CIMA A1, arabe littéraire) : « Les Mille et Une Nuits », français + anglais.
# Îles 1 et 2 : l'alphabet, les voyelles et les formes liées. Îles 3 à 7 : premières phrases, entièrement vocalisées.
# Île 8 : lire sans voyelles brèves, comme dans un journal et comme à l'examen.
# Usage : python3 scripts/ar_alphabet.py && python3 scripts/cimaa1-level.py
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from ar_common import *
from ar_alphabet import *

begin('CIMAA1')
REGION = 'Bagdad'

# ═════════════════════════ Île 1 : l'alphabet ═════════════════════════
W1 = WORLD('cimaa1-w1', ('Les lettres de Bagdad', 'The letters of Baghdad'), REGION,
  ('Les 28 lettres de l’alphabet arabe, rangées par silhouette : on lit de droite à gauche !', 'The 28 letters of the Arabic alphabet, grouped by outline: you read from right to left!'),
  (('Le Perroquet du marchand', 'The Merchant’s Parrot'), 'ب', ('Ce perroquet répète tout ce qu’il entend, mais il mélange les lettres. Reprends-le à chaque erreur, et il te laissera passer.', 'This parrot repeats everything it hears, but it mixes up the letters. Correct it each time, and it will let you through.')),
  [CH('cimaa1-w1-c1', ('Points et courbes', 'Dots and curves'), [
    L('ar-lettres-l1', ('ا ب ت ث ن : une barque et des points', 'ا ب ت ث ن: a boat and some dots'), ('Reconnaître cinq lettres grâce à leurs points.', 'Recognise five letters by their dots.'), 5, [
      ('L’arabe s’écrit de droite à gauche. L’alphabet compte 28 lettres, toutes des consonnes ou des voyelles longues : il n’y a pas de majuscules.', 'Arabic is written from right to left. The alphabet has 28 letters, all consonants or long vowels: there are no capitals.'),
      ('ا (alif) est un simple trait : il allonge le son a. ب ت ث sont la même barque avec des points : un dessous (b), deux dessus (t), trois dessus (th, comme dans l’anglais « think »).', 'ا (alif) is a simple stroke: it lengthens the a sound. ب ت ث are the same boat with dots: one below (b), two above (t), three above (th, as in “think”).'),
      ('ن (n) est une barque plus creuse avec un point au milieu. Astuce : compte les points avant de lire !', 'ن (n) is a deeper boat with one dot in the middle. Tip: count the dots before reading!'),
    ], letters(G1), [], []),
    L('ar-lettres-l2', ('ج ح خ ه : les sons soufflés', 'ج ح خ ه: the breathy sounds'), ('Distinguer trois lettres jumelles et deux sortes de h.', 'Tell apart three twin letters and two kinds of h.'), 5, [
      ('ج ح خ ont le même corps : un point au milieu pour ج (j), aucun pour ح (ḥ), un point dessus pour خ (kh, comme la jota espagnole).', 'ج ح خ share the same body: a dot in the middle for ج (j), none for ح (ḥ), a dot above for خ (kh, as in Scottish “loch”).'),
      ('ح est un h très soufflé, comme quand on fait de la buée sur une vitre. ه est un h léger, comme dans l’anglais « hello ».', 'ح is a very breathy h, like fogging up a window. ه is a light h, as in “hello”.'),
      ('La lettre se note ḥ avec un point dessous quand on écrit l’arabe en lettres latines : c’est la translittération.', 'The letter is written ḥ, with a dot below, when Arabic is put into Latin letters: this is transliteration.'),
    ], letters(G2), [], []),
    L('ar-lettres-l3', ('د ذ ر ز و : les solitaires', 'د ذ ر ز و: the loners'), ('Reconnaître les lettres qui ne s’attachent pas à la suivante.', 'Recognise the letters that don’t join to the next one.'), 5, [
      ('د (d) et ذ (dh, comme dans l’anglais « this ») forment un angle. ر (r roulé) et ز (z) glissent sous la ligne. Un point change tout.', 'د (d) and ذ (dh, as in “this”) make an angle. ر (rolled r) and ز (z) slide below the line. One dot changes everything.'),
      ('و se lit w devant une voyelle, ou ū (ou long) après un u.', 'و is read w before a vowel, or ū (long oo) after a u.'),
      ('Avec ا, ces lettres ne s’attachent jamais à celle qui suit : دار (maison) laisse un petit blanc après chaque lettre.', 'Like ا, these letters never join to the one that follows: دار (house) leaves a small gap after each letter.'),
    ], letters(G3), [], []),
  ]),
  CH('cimaa1-w1-c2', ('Dents, gorge et boucles', 'Teeth, throat and loops'), [
    L('ar-lettres-l4', ('س ش ص ض : clair ou emphatique', 'س ش ص ض: plain or emphatic'), ('Opposer s, sh et les sons emphatiques.', 'Contrast s, sh and the emphatic sounds.'), 5, [
      ('س (s) a trois petites dents ; avec trois points, ش se lit sh, comme dans « chat ».', 'س (s) has three little teeth; with three dots, ش is read sh, as in “ship”.'),
      ('ص (ṣ) et ض (ḍ) sont emphatiques : la langue recule, la voix devient grave, et la voyelle voisine s’assombrit.', 'ص (ṣ) and ض (ḍ) are emphatic: the tongue pulls back, the voice deepens, and the neighbouring vowel darkens.'),
      ('On surnomme l’arabe « la langue du ḍād » (لُغَةُ الضَّاد), tant ce son paraissait unique aux anciens grammairiens.', 'Arabic is nicknamed “the language of the ḍād” (لُغَةُ الضَّاد), as early grammarians thought this sound was unique.'),
    ], letters(G4), [], []),
    L('ar-lettres-l5', ('ط ظ ع غ : le fond de la gorge', 'ط ظ ع غ: deep in the throat'), ('Lire deux emphatiques et deux sons de gorge.', 'Read two emphatics and two throat sounds.'), 5, [
      ('ط (ṭ) et ظ (ẓ) sont les versions emphatiques de ت et de ذ.', 'ط (ṭ) and ظ (ẓ) are the emphatic versions of ت and ذ.'),
      ('ع (ʿayn) n’existe pas en français : on serre la gorge, comme pour retenir sa voix. Écoute-le souvent avant de l’imiter.', 'ع (ʿayn) doesn’t exist in English: you tighten the throat, as if holding back your voice. Listen to it often before imitating it.'),
      ('غ (gh) est une bonne surprise : c’est à peu près le r de Paris !', 'غ (gh) sounds roughly like the French r, or like gargling very softly.'),
    ], letters(G5), [], []),
    L('ar-lettres-l6', ('ف ق ك ل م ي : l’alphabet au complet', 'ف ق ك ل م ي: the full alphabet'), ('Terminer l’alphabet.', 'Finish the alphabet.'), 6, [
      ('ف (f) porte un point, ق (q) en porte deux et descend sous la ligne. ق se prononce tout au fond de la gorge ; ك (k) se prononce comme en français.', 'ف (f) has one dot, ق (q) has two and dips below the line. ق is pronounced deep in the throat; ك (k) is like the English k.'),
      ('ل (l) monte haut et finit en crochet ; م (m) est une petite boucle ; ي (y, ou ī après un i) porte deux points dessous.', 'ل (l) rises high and ends in a hook; م (m) is a small loop; ي (y, or ī after an i) has two dots below.'),
      ('Voilà les 28 lettres ! Retrouve-les toutes, avec leurs formes, dans l’onglet Alphabet.', 'Those are the 28 letters! Find them all, with their forms, in the Alphabet tab.'),
    ], letters(G6), [], []),
  ])])

# ═════════════════════════ Île 2 : voyelles et formes liées ═════════════════════════
W2 = WORLD('cimaa1-w2', ('Le jardin des voyelles', 'The garden of vowels'), REGION,
  ('Voyelles brèves et longues, petits signes et formes liées : les lettres se donnent la main et deviennent des mots.', 'Short and long vowels, small signs and joined forms: letters hold hands and become words.'),
  (('Le Cheval d’ébène', 'The Ebony Horse'), 'ح', ('Une cheville pour monter, une autre pour descendre : ce cheval volant n’obéit qu’à celui qui lit les signes placés au-dessus et au-dessous des lettres.', 'One peg to go up, another to come down: this flying horse only obeys those who read the signs above and below the letters.')),
  [CH('cimaa1-w2-c1', ('Les signes qui chantent', 'The signs that sing'), [
    L('ar-voyelles-1', ('Les trois voyelles brèves', 'The three short vowels'), ('Lire a, i et u sur n’importe quelle lettre.', 'Read a, i and u on any letter.'), 5, [
      ('Un petit trait au-dessus se lit a (بَ), un petit trait au-dessous se lit i (بِ), une petite boucle au-dessus se lit ou, noté u (بُ).', 'A small stroke above is read a (بَ), a small stroke below is read i (بِ), a small curl above is read u (بُ).'),
      ('Ces signes aident les débutants : dans un journal ou un roman, on ne les écrit presque jamais. Dans Koto Quest, tu peux les masquer quand tu te sens prêt·e.', 'These signs help beginners: in a newspaper or a novel they are almost never written. In Koto Quest you can hide them when you feel ready.'),
    ], S_SHORT, [], []),
    L('ar-voyelles-2', ('Les voyelles longues', 'Long vowels'), ('Entendre et lire la différence entre a et ā.', 'Hear and read the difference between a and ā.'), 5, [
      ('Pour allonger, on ajoute une lettre : ا après a (بَا = bā), ي après i (بِي = bī), و après u (بُو = bū).', 'To lengthen a vowel, add a letter: ا after a (بَا = bā), ي after i (بِي = bī), و after u (بُو = bū).'),
      ('La longueur change le sens : tiens la voyelle deux fois plus longtemps.', 'Length changes the meaning: hold the vowel twice as long.'),
      ('ل suivi de ا s’écrit d’un seul geste : لا (lā). C’est aussi le mot « non » !', 'ل followed by ا is written in one stroke: لا (lā). It is also the word “no”!'),
    ], S_LONG + S_LAMALIF, [], []),
    L('ar-voyelles-3', ('Sukūn, shadda, tanwīn', 'Sukūn, shadda, tanwīn'), ('Lire une consonne seule, doublée, et un n final.', 'Read a consonant alone, doubled, and a final n.'), 6, [
      ('Le petit rond ْ (sukūn) signifie « pas de voyelle » : هَلْ = hal. Le petit w ّ (shadda) double la lettre : أُمّ = umm, « mère ».', 'The small circle ْ (sukūn) means “no vowel”: هَلْ = hal. The small w ّ (shadda) doubles the letter: أُمّ = umm, “mother”.'),
      ('Une voyelle dessinée deux fois ajoute un n : دٌ = dun, دًا = dan, دٍ = din. C’est le tanwīn, qui marque souvent « un » ou « une ».', 'A vowel drawn twice adds an n: دٌ = dun, دًا = dan, دٍ = din. This is the tanwīn, which often marks “a” or “an”.'),
    ], S_CLOSED + S_DOUBLE + S_TANWIN, [], []),
  ]),
  CH('cimaa1-w2-c2', ('Les lettres se donnent la main', 'Letters hold hands'), [
    L('ar-formes-1', ('ء ة ى et les premières formes liées', 'ء ة ى and the first joined forms'), ('Reconnaître trois signes spéciaux et les formes de ب.', 'Recognise three special signs and the forms of ب.'), 6, [
      ('ء (hamza) est un petit arrêt de la gorge. Elle s’assoit souvent sur une lettre : أ, إ, ؤ, ئ.', 'ء (hamza) is a small stop in the throat. It often sits on another letter: أ, إ, ؤ, ئ.'),
      ('ة marque souvent le féminin et se lit a en fin de phrase ; ى se lit ā en fin de mot.', 'ة often marks the feminine and is read a at the end of a sentence; ى is read ā at the end of a word.'),
      ('Dans un mot, les lettres s’attachent : ب devient بـ au début, ـبـ au milieu et ـب à la fin. La queue ne reste qu’à la fin.', 'Inside a word, letters join: ب becomes بـ at the start, ـبـ in the middle and ـب at the end. The tail only stays at the end.'),
    ], list(SPECIAL.values()) + FORMS['ba'], [], []),
    L('ar-formes-2', ('Les formes de ج ع ه ك', 'The forms of ج ع ه ك'), ('Repérer les lettres qui changent le plus.', 'Spot the letters that change the most.'), 7, [
      ('ج perd son grand ventre : جـ, ـجـ, ـج. ح et خ font de même.', 'ج loses its big belly: جـ, ـجـ, ـج. ح and خ do the same.'),
      ('ع est la plus changeante : عـ au début, ـعـ (un petit nœud) au milieu, ـع à la fin. غ suit, avec son point.', 'ع changes the most: عـ at the start, ـعـ (a small knot) in the middle, ـع at the end. غ follows, with its dot.'),
      ('ه a trois visages : هـ, ـهـ et ـه. ك se couche : كـ, ـكـ, ـك.', 'ه has three faces: هـ, ـهـ and ـه. ك leans over: كـ, ـكـ, ـك.'),
    ], FORMS['jim'] + FORMS['ayn'] + FORMS['ha'] + FORMS['kaf'], [], []),
    L('ar-premiers-mots', ('Mes premiers mots', 'My first words'), ('Lire des mots entiers, lettre après lettre.', 'Read whole words, letter by letter.'), 7, [
      ('Lis de droite à gauche, consonne puis voyelle : كِتَاب = ki + tā + b, « livre ».', 'Read from right to left, consonant then vowel: كِتَاب = ki + tā + b, “book”.'),
      ('Dans بَاب (porte), les lettres ا et ب ne se touchent pas : ا ne s’attache jamais à la suivante.', 'In بَاب (door), the letters ا and ب don’t touch: ا never joins to the next letter.'),
      ('Le verbe « être » ne s’écrit pas au présent : هٰذَا بَاب signifie « c’est une porte ».', 'The verb “to be” is not written in the present: هٰذَا بَاب means “this is a door”.'),
    ], [A('bab', 'بَاب', ('porte', 'door')), A('kitab', 'كِتَاب', ('livre', 'book')), A('bayt', 'بَيْت', ('maison', 'house')), A('qalam', 'قَلَم', ('stylo', 'pen')), A('shams', 'شَمْس', ('soleil', 'sun')), A('qamar', 'قَمَر', ('lune', 'moon')), A('layl', 'لَيْل', ('nuit', 'night')), A('malik', 'مَلِك', ('roi', 'king'))],
    [x('هٰذَا كِتَاب.', 'C’est un livre.', 'This is a book.'), x('هٰذَا بَيْت.', 'C’est une maison.', 'This is a house.')],
    [FILL('هٰذَا ＿.', ['قَلَم', 'قَمَر', 'لَيْل'], 'قَلَم', ('قَلَم (qalam) est le stylo ; قَمَر (qamar) est la lune : seules les deux dernières lettres changent.', 'قَلَم (qalam) is the pen; قَمَر (qamar) is the moon: only the last two letters change.'), ('C’est un stylo.', 'This is a pen.')),
     YN('هٰذَا بَاب.', ('C’est une porte.', 'This is a door.'), VRAI, ('بَاب = bāb, « porte ».', 'بَاب = bāb, “door”.')),
     YN('هٰذَا بَيْت.', ('C’est un livre.', 'This is a book.'), FAUX, ('بَيْت = bayt, « maison ». Le livre se dit كِتَاب.', 'بَيْت = bayt, “house”. A book is كِتَاب.'))]),
  ])])

# ═════════════════════════ Île 3 : se présenter ═════════════════════════
W3 = WORLD('cimaa1-w3', ('La lampe des présentations', 'The lamp of introductions'), REGION,
  ('Saluer, dire son nom, son pays et son métier : l’arabe se passe du verbe « être ».', 'Greet, give your name, country and job: Arabic does without the verb “to be”.'),
  (('Le Génie de la lampe', 'The Genie of the Lamp'), 'ج', ('« Qui m’appelle ? » tonne le génie d’Aladin. Il n’obéit qu’à ceux qui savent se présenter poliment.', '“Who calls me?” thunders Aladdin’s genie. He only obeys those who can introduce themselves politely.')),
  [CH('cimaa1-w3-c1', ('Bonjour !', 'Hello!'), [
    L('ar-saluer', ('Saluer et remercier', 'Greeting and thanking'), ('Ouvrir et fermer une conversation.', 'Open and close a conversation.'), 6, [
      ('السَّلَامُ عَلَيْكُمْ (« que la paix soit sur vous ») est le salut le plus répandu. On répond en miroir : وَعَلَيْكُمُ السَّلَام.', 'السَّلَامُ عَلَيْكُمْ (“peace be upon you”) is the most widespread greeting. You answer in mirror image: وَعَلَيْكُمُ السَّلَام.'),
      ('À صَبَاحَ الخَيْرِ (« matin du bien ») on répond صَبَاحَ النُّور (« matin de la lumière »).', 'The answer to صَبَاحَ الخَيْرِ (“morning of goodness”) is صَبَاحَ النُّور (“morning of light”).'),
    ], [A('marhaban', 'مَرْحَبًا', ('bonjour ; salut', 'hello; hi')), A('salam', 'السَّلَامُ عَلَيْكُمْ', ('que la paix soit sur vous (bonjour)', 'peace be upon you (hello)')), A('sabah-khayr', 'صَبَاحَ الخَيْر', ('bonjour (le matin, en arabe)', 'good morning (in Arabic)')), A('masa-khayr', 'مَسَاءَ الخَيْر', ('bonsoir (en arabe)', 'good evening (in Arabic)')), A('shukran', 'شُكْرًا', ('merci', 'thank you')), A('afwan', 'عَفْوًا', ('de rien ; pardon', 'you’re welcome; excuse me')), A('naam', 'نَعَمْ', ('oui', 'yes')), A('la', 'لَا', ('non', 'no')), A('maa-salama', 'مَعَ السَّلَامَة', ('au revoir (« avec la paix »)', 'goodbye (“with peace”)'))],
    [x('صَبَاحَ الخَيْرِ يَا لَيْلَى!', 'Bonjour, Layla !', 'Good morning, Layla!'), x('شُكْرًا، مَعَ السَّلَامَة.', 'Merci, au revoir.', 'Thank you, goodbye.')],
    [SAY([('سَمِير', 'السَّلَامُ عَلَيْكُمْ!')], ('Que la paix soit sur vous !', 'Peace be upon you!'), ['وَعَلَيْكُمُ السَّلَام!', 'عَفْوًا!', 'مَعَ السَّلَامَة!'], 'وَعَلَيْكُمُ السَّلَام!', ('On retourne la formule : « et sur vous la paix ».', 'You return the greeting: “and upon you peace”.')),
     SAY([('لَيْلَى', 'شُكْرًا!')], ('Merci !', 'Thank you!'), ['عَفْوًا.', 'صَبَاحَ النُّور.', 'لَا.'], 'عَفْوًا.', ('عَفْوًا répond à un merci.', 'عَفْوًا answers a thank you.')),
     SAY([('المُعَلِّم', 'صَبَاحَ الخَيْر!')], ('Bonjour ! (le matin)', 'Good morning!'), ['صَبَاحَ النُّور!', 'مَسَاءَ النُّور!', 'نَعَمْ!'], 'صَبَاحَ النُّور!', ('Le matin, on répond « matin de la lumière ».', 'In the morning, you answer “morning of light”.')),
     FILL('＿ الخَيْر، يَا أُسْتَاذ! (٢٠:٠٠)', ['مَسَاءَ', 'صَبَاحَ', 'مَعَ'], 'مَسَاءَ', ('Il est vingt heures : مَسَاءَ الخَيْرِ, bonsoir.', 'It is eight in the evening: مَسَاءَ الخَيْرِ, good evening.'), ('Bonsoir, professeur ! (20 h)', 'Good evening, professor! (8 pm)'))]),
    L('ar-nom', ('Je m’appelle…', 'My name is…'), ('Dire son nom et demander celui de l’autre.', 'Say your name and ask someone else’s.'), 7, [
      ('« Mon, ton, son » se collent à la fin du nom : اِسْم (nom) → اِسْمِي (mon nom), اِسْمُكَ (ton nom, à un homme), اِسْمُكِ (ton nom, à une femme).', '“My, your” are attached to the end of the noun: اِسْم (name) → اِسْمِي (my name), اِسْمُكَ (your name, to a man), اِسْمُكِ (your name, to a woman).'),
      ('« Tu » change aussi : أَنْتَ pour un homme, أَنْتِ pour une femme. Seule la dernière voyelle les distingue.', '“You” changes too: أَنْتَ to a man, أَنْتِ to a woman. Only the last vowel tells them apart.'),
      ('مَا demande « quoi », مَنْ demande « qui » : مَا اسْمُكَ؟ (quel est ton nom ?), مَنْ أَنْتَ؟ (qui es-tu ?).', 'مَا asks “what”, مَنْ asks “who”: مَا اسْمُكَ؟ (what is your name?), مَنْ أَنْتَ؟ (who are you?).'),
    ], [A('ana', 'أَنَا', ('je ; moi', 'I; me')), A('anta', 'أَنْتَ', ('tu (à un homme)', 'you (to a man)')), A('anti', 'أَنْتِ', ('tu (à une femme)', 'you (to a woman)')), A('huwa', 'هُوَ', ('il ; lui', 'he; him')), A('hiya', 'هِيَ', ('elle', 'she')), A('ism', 'اِسْم', ('nom ; prénom', 'name; first name')), A('ma', 'مَا', ('quoi ; quel', 'what')), A('man', 'مَنْ', ('qui ?', 'who?')), AG('ismi', 'اِسْمِي', ('mon nom est (je m’appelle)', 'my name is'))],
    [x('اِسْمِي نُور.', 'Je m’appelle Nour.', 'My name is Nour.'), x('مَا اسْمُكَ؟', 'Comment t’appelles-tu ? (à un homme)', 'What is your name? (to a man)'), x('هُوَ سَمِير، وَهِيَ لَيْلَى.', 'Lui, c’est Samir, et elle, c’est Layla.', 'He is Samir, and she is Layla.')],
    [SAY([('سَمِير', 'مَا اسْمُكِ؟')], ('Comment t’appelles-tu ?', 'What is your name?'), ['اِسْمِي لَيْلَى.', 'هُوَ سَمِير.', 'شُكْرًا.'], 'اِسْمِي لَيْلَى.', ('On répond avec اِسْمِي, « mon nom est ».', 'You answer with اِسْمِي, “my name is”.')),
     FILL('＿ لَيْلَى، وَهُوَ سَمِير.', ['هِيَ', 'هُوَ', 'مَا'], 'هِيَ', ('Layla est une femme : هِيَ.', 'Layla is a woman: هِيَ.'), ('Elle, c’est Layla, et lui, c’est Samir.', 'She is Layla, and he is Samir.')),
     FILL('＿ هُوَ؟ هُوَ سَمِير.', ['مَنْ', 'مَا', 'نَعَمْ'], 'مَنْ', ('Pour une personne, on demande مَنْ, « qui ».', 'For a person, you ask مَنْ, “who”.'), ('Qui est-il ? C’est Samir.', 'Who is he? He is Samir.')),
     ORDER(('Demande son nom à un homme, puis dis merci.', 'Ask a man his name, then say thank you.'), ['مَا', 'اسْمُكَ؟', 'شُكْرًا!'], ('La question commence par مَا ; le possessif كَ est collé au nom.', 'The question starts with مَا; the possessive كَ is attached to the noun.'))]),
    L('ar-pays-metier', ('D’où viens-tu ?', 'Where are you from?'), ('Dire son pays et son métier, au masculin et au féminin.', 'Give your country and job, in the masculine and feminine.'), 8, [
      ('Pas de verbe « être » au présent : أَنَا طَالِب, mot à mot « moi étudiant ».', 'There is no verb “to be” in the present: أَنَا طَالِب, word for word “I student”.'),
      ('Le féminin s’obtient très souvent en ajoutant ة : طَالِب → طَالِبَة (étudiante), طَبِيب → طَبِيبَة (femme médecin).', 'The feminine is very often made by adding ة: طَالِب → طَالِبَة (female student), طَبِيب → طَبِيبَة (female doctor).'),
      ('مِنْ indique l’origine : أَنَا مِنْ فَرَنْسَا. Devant l’article, il devient مِنَ : مِنَ المَغْرِب.', 'مِنْ gives the origin: أَنَا مِنْ فَرَنْسَا. Before the article it becomes مِنَ: مِنَ المَغْرِب.'),
    ], [A('min', 'مِنْ', ('de, depuis (provenance)', 'from (origin)')), A('ayna', 'أَيْنَ', ('où ?', 'where?')), A('faransa', 'فَرَنْسَا', ('la France', 'France')), A('maghrib', 'المَغْرِب', ('le Maroc', 'Morocco')), A('misr', 'مِصْر', ('l’Égypte', 'Egypt')), A('talib', 'طَالِب', ('étudiant', 'student')), A('muallim', 'مُعَلِّم', ('enseignant', 'teacher')), A('tabib', 'طَبِيب', ('médecin', 'doctor')), AG('fem-a', 'ـَة', ('marque du féminin (en arabe)', 'feminine ending (in Arabic)'))],
    [x('أَنَا مِنْ فَرَنْسَا.', 'Je viens de France.', 'I am from France.'), x('هِيَ طَبِيبَةٌ مِنَ المَغْرِب.', 'Elle est médecin, du Maroc.', 'She is a doctor from Morocco.'), x('مِنْ أَيْنَ أَنْتَ؟', 'D’où viens-tu ? (à un homme)', 'Where are you from? (to a man)')],
    [FILL('لَيْلَى ＿.', ['طَالِبَة', 'طَالِب', 'مُعَلِّم'], 'طَالِبَة', ('Layla est une femme : on ajoute ة.', 'Layla is a woman: add ة.'), ('Layla est étudiante.', 'Layla is a student.')),
     FILL('أَنَا ＿ مِصْر.', ['مِنْ', 'مَا', 'مَنْ'], 'مِنْ', ('مِنْ (min) = de ; مَنْ (man) = qui. Une seule voyelle les sépare !', 'مِنْ (min) = from; مَنْ (man) = who. A single vowel separates them!'), ('Je viens d’Égypte.', 'I am from Egypt.')),
     SAY([('لَيْلَى', 'مِنْ أَيْنَ أَنْتَ؟')], ('D’où viens-tu ?', 'Where are you from?'), ['أَنَا مِنْ فَرَنْسَا.', 'أَنَا طَبِيب.', 'اِسْمِي سَمِير.'], 'أَنَا مِنْ فَرَنْسَا.', ('أَيْنَ demande un lieu.', 'أَيْنَ asks for a place.')),
     YN('سَمِيرٌ مُعَلِّمٌ مِنْ مِصْر.', ('Samir est un enseignant égyptien.', 'Samir is a teacher from Egypt.'), VRAI, ('مُعَلِّم = enseignant, مِنْ مِصْر = d’Égypte.', 'مُعَلِّم = teacher, مِنْ مِصْر = from Egypt.')),
     ORDER(('Dis : « Je suis étudiant, je viens du Maroc. »', 'Say: “I am a student from Morocco.”'), ['أَنَا', 'طَالِبٌ', 'مِنَ', 'المَغْرِب.'], ('Pas de verbe : sujet, métier, puis origine avec مِنَ.', 'No verb: subject, job, then origin with مِنَ.'))]),
  ])])

# ═════════════════════════ Île 4 : la famille et les nombres ═════════════════════════
W4 = WORLD('cimaa1-w4', ('La caverne aux quarante jarres', 'The cave of forty jars'), REGION,
  ('Présenter sa famille, dire « mon, ton, son » et compter de zéro à dix.', 'Introduce your family, say “my, your, his” and count from zero to ten.'),
  (('Le Chef des quarante voleurs', 'The Chief of the Forty Thieves'), 'ل', ('« Sésame, ouvre-toi ! » Le chef compte et recompte ses voleurs et jamais il ne trouve quarante. Compte mieux que lui, et la caverne s’ouvrira.', '“Open, Sesame!” The chief counts his thieves again and again and never gets to forty. Count better than he does, and the cave will open.')),
  [CH('cimaa1-w4-c1', ('La maison d’Ali Baba', 'Ali Baba’s house'), [
    L('ar-famille', ('La famille', 'The family'), ('Nommer ses proches et dire « mon ».', 'Name your relatives and say “my”.'), 7, [
      ('« Mon » s’attache au nom sous la forme ـِي : أَخ → أَخِي (mon frère), أُمّ → أُمِّي (ma mère).', '“My” is attached to the noun as ـِي: أَخ → أَخِي (my brother), أُمّ → أُمِّي (my mother).'),
      ('اِبْن (fils) et بِنْت (fille) servent aussi dans les noms : اِبْن سِينَا est le « fils de Sina », Avicenne.', 'اِبْن (son) and بِنْت (daughter) are used in names too: اِبْن سِينَا is the “son of Sina”, Avicenna.'),
    ], [A('ab', 'أَب', ('père', 'father')), A('umm', 'أُمّ', ('mère', 'mother')), A('akh', 'أَخ', ('frère', 'brother')), A('ukht', 'أُخْت', ('sœur', 'sister')), A('ibn', 'اِبْن', ('fils', 'son')), A('bint', 'بِنْت', ('fille', 'girl; daughter')), A('zawj', 'زَوْج', ('mari', 'husband')), A('zawja', 'زَوْجَة', ('épouse', 'wife')), A('usra', 'أُسْرَة', ('famille', 'family')), AG('mon-i', 'ـِي', ('mon, ma (collé au nom arabe)', 'my (attached to the Arabic noun)'))],
    [x('هٰذَا أَبِي، وَهٰذِهِ أُمِّي.', 'Voici mon père, et voici ma mère.', 'This is my father, and this is my mother.'), x('أُخْتِي طَالِبَة.', 'Ma sœur est étudiante.', 'My sister is a student.')],
    [FILL('هٰذِهِ ＿، وَهِيَ طَبِيبَة.', ['أُمِّي', 'أَبِي', 'أَخِي'], 'أُمِّي', ('هٰذِهِ et هِيَ annoncent une femme : أُمِّي, ma mère.', 'هٰذِهِ and هِيَ point to a woman: أُمِّي, my mother.'), ('Voici ma mère, elle est médecin.', 'This is my mother, she is a doctor.')),
     SAY([('سَمِير', 'مَنْ هُوَ؟')], ('Qui est-ce ? (un homme)', 'Who is he?'), ['هُوَ أَخِي.', 'هِيَ أُخْتِي.', 'أَنَا مِنْ مِصْر.'], 'هُوَ أَخِي.', ('هُوَ : on parle d’un homme, donc du frère.', 'هُوَ: we are talking about a man, so the brother.')),
     YN('أُخْتِي مُعَلِّمَة.', ('Mon frère est enseignant.', 'My brother is a teacher.'), FAUX, ('أُخْتِي = ma sœur. Mon frère se dit أَخِي.', 'أُخْتِي = my sister. My brother is أَخِي.')),
     ORDER(('Présente ton père : « Voici mon père, il est médecin. »', 'Introduce your father: “This is my father, he is a doctor.”'), ['هٰذَا', 'أَبِي،', 'وَهُوَ', 'طَبِيب.'], ('هٰذَا présente un homme ; هُوَ le reprend.', 'هٰذَا introduces a man; هُوَ refers back to him.'))]),
    L('ar-possessifs', ('J’ai… et ses possessifs', 'I have… and possessives'), ('Dire ce qu’on a, et à qui sont les choses.', 'Say what you have, and whose things are.'), 8, [
      ('Il n’y a pas de verbe « avoir » : on dit عِنْدِي, « chez moi ». عِنْدِي أُخْت = j’ai une sœur.', 'There is no verb “to have”: you say عِنْدِي, “at my place”. عِنْدِي أُخْت = I have a sister.'),
      ('Les mêmes terminaisons servent partout : ـِي (mon), ـكَ / ـكِ (ton), ـهُ (son, à lui), ـهَا (son, à elle). كِتَابُهُ = son livre à lui, كِتَابُهَا = son livre à elle.', 'The same endings are used everywhere: ـِي (my), ـكَ / ـكِ (your), ـهُ (his), ـهَا (her). كِتَابُهُ = his book, كِتَابُهَا = her book.'),
      ('هَلْ placé en tête transforme une phrase en question : هَلْ عِنْدَكَ أَخ؟ (as-tu un frère ?).', 'هَلْ at the beginning turns a sentence into a question: هَلْ عِنْدَكَ أَخ؟ (do you have a brother?).'),
    ], [AG('indi', 'عِنْدِي', ('j’ai (« chez moi »)', 'I have (“at my place”)')), AG('indaka', 'عِنْدَكَ', ('tu as (à un homme)', 'you have (to a man)')), AG('hal', 'هَلْ', ('est-ce que… ? (en arabe)', 'yes/no question word (in Arabic)')), AG('hu', 'ـهُ', ('son, sa (à lui, collé au nom)', 'his (attached to the noun)')), AG('ha', 'ـهَا', ('son, sa (à elle, collé au nom)', 'her (attached to the noun)')), A('sadiq', 'صَدِيق', ('ami', 'friend')), A('walad', 'وَلَد', ('garçon', 'boy')), A('sura', 'صُورَة', ('photo ; image', 'photo; picture'))],
    [x('عِنْدِي أَخٌ وَأُخْت.', 'J’ai un frère et une sœur.', 'I have a brother and a sister.'), x('هَلْ عِنْدَكَ صُورَة؟', 'As-tu une photo ?', 'Do you have a photo?'), x('هٰذَا سَمِير، وَهٰذَا كِتَابُهُ.', 'Voici Samir, et voici son livre.', 'This is Samir, and this is his book.')],
    [FILL('هٰذِهِ لَيْلَى، وَهٰذَا ＿.', ['أَخُوهَا', 'أَخُوهُ', 'أَخِي أَنَا'], 'أَخُوهَا', ('Le frère de Layla, à elle : ـهَا. أَخ prend un و devant une terminaison.', 'Layla’s brother, so “her”: ـهَا. أَخ takes a و before an ending.'), ('Voici Layla, et voici son frère.', 'This is Layla, and this is her brother.')),
     FILL('＿ عِنْدَكَ أُخْت؟ نَعَمْ، عِنْدِي أُخْت.', ['هَلْ', 'مَا', 'أَيْنَ'], 'هَلْ', ('La réponse est « oui » : la question commence par هَلْ.', 'The answer is “yes”: the question starts with هَلْ.'), ('As-tu une sœur ? Oui, j’ai une sœur.', 'Do you have a sister? Yes, I have a sister.')),
     SAY([('لَيْلَى', 'هَلْ عِنْدَكَ أَخ؟')], ('As-tu un frère ?', 'Do you have a brother?'), ['لَا، عِنْدِي أُخْت.', 'اِسْمِي سَمِير.', 'هُوَ مِنْ فَرَنْسَا.'], 'لَا، عِنْدِي أُخْت.', ('À هَلْ, on répond par نَعَمْ ou لَا.', 'You answer هَلْ with نَعَمْ or لَا.')),
     YN('عِنْدِي صَدِيقٌ مِنَ المَغْرِب.', ('J’ai un ami marocain.', 'I have a friend from Morocco.'), VRAI, ('عِنْدِي = j’ai, صَدِيق = ami.', 'عِنْدِي = I have, صَدِيق = friend.'))]),
  ]),
  CH('cimaa1-w4-c2', ('Compter les voleurs', 'Counting the thieves'), [
    L('ar-nombres', ('De zéro à dix', 'From zero to ten'), ('Compter et lire les chiffres du monde arabe.', 'Count and read the numerals of the Arab world.'), 8, [
      ('Nos chiffres 1, 2, 3 viennent des Arabes, qui les ont reçus de l’Inde ! Le Maghreb les utilise ; du Caire à Bagdad, on écrit ٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩.', 'Our digits 1, 2, 3 came through the Arabs, who received them from India! North-west Africa uses them; from Cairo to Baghdad people write ٠ ١ ٢ ٣ ٤ ٥ ٦ ٧ ٨ ٩.'),
      ('Attention aux faux amis : ٥ est un cinq (pas un zéro), ٦ un six, ٧ un sept et ٨ un huit. Les nombres, eux, se lisent de gauche à droite.', 'Watch out for false friends: ٥ is a five (not a zero), ٦ a six, ٧ a seven and ٨ an eight. Numbers themselves are read from left to right.'),
      ('Pour l’âge : عُمْرِي (mon âge) + nombre + سَنَوَات (années) : عُمْرِي عَشْرُ سَنَوَات, j’ai dix ans.', 'For your age: عُمْرِي (my age) + number + سَنَوَات (years): عُمْرِي عَشْرُ سَنَوَات, I am ten years old.'),
    ], [A('sifr', 'صِفْر', ('zéro', 'zero')), A('wahid', 'وَاحِد', ('un (1)', 'one (1)')), A('ithnan', 'اِثْنَانِ', ('deux', 'two')), A('thalatha', 'ثَلَاثَة', ('trois', 'three')), A('arbaa', 'أَرْبَعَة', ('quatre', 'four')), A('khamsa', 'خَمْسَة', ('cinq', 'five')), A('sitta', 'سِتَّة', ('six', 'six')), A('saba', 'سَبْعَة', ('sept', 'seven')), A('thamaniya', 'ثَمَانِيَة', ('huit', 'eight')), A('tisa', 'تِسْعَة', ('neuf (9)', 'nine')), A('ashara', 'عَشَرَة', ('dix', 'ten'))],
    [x('وَاحِد، اِثْنَانِ، ثَلَاثَة!', 'Un, deux, trois !', 'One, two, three!'), x('عُمْرِي عَشْرُ سَنَوَات.', 'J’ai dix ans.', 'I am ten years old.'), x('رَقْمُ البَيْتِ خَمْسَة.', 'Le numéro de la maison est cinq.', 'The house number is five.')],
    [FILL('أَرْبَعَة، خَمْسَة، ＿، سَبْعَة.', ['سِتَّة', 'تِسْعَة', 'ثَلَاثَة'], 'سِتَّة', ('Quatre, cinq, six, sept.', 'Four, five, six, seven.'), ('Quatre, cinq, six, sept.', 'Four, five, six, seven.')),
     FILL('٧ = ＿', ['سَبْعَة', 'ثَمَانِيَة', 'وَاحِد'], 'سَبْعَة', ('٧ est un sept ; ٨, à l’envers, est un huit.', '٧ is a seven; ٨, upside down, is an eight.'), ('7 = sept', '7 = seven')),
     FILL('٥ = ＿', ['خَمْسَة', 'صِفْر', 'سِتَّة'], 'خَمْسَة', ('٥ ressemble à un zéro, mais c’est un cinq. Le zéro est un simple point : ٠.', '٥ looks like a zero, but it is a five. Zero is a simple dot: ٠.'), ('5 = cinq', '5 = five')),
     SAY([('الطَّبِيب', 'مَا عُمْرُكَ؟')], ('Quel âge as-tu ?', 'How old are you?'), ['عُمْرِي تِسْعُ سَنَوَات.', 'عِنْدِي تِسْعَةُ كُتُب.', 'اِسْمِي نُور.'], 'عُمْرِي تِسْعُ سَنَوَات.', ('عُمْر = âge : « mon âge est neuf ans ».', 'عُمْر = age: “my age is nine years”.')),
     ORDER(('Compte à rebours à partir de quatre.', 'Count down from four.'), ['أَرْبَعَة،', 'ثَلَاثَة،', 'اِثْنَانِ،', 'وَاحِد!'], ('Quatre, trois, deux, un !', 'Four, three, two, one!'))]),
  ])])

# ═════════════════════════ Île 5 : la maison et la ville ═════════════════════════
W5 = WORLD('cimaa1-w5', ('L’île du grand oiseau', 'The island of the great bird'), REGION,
  ('L’article الـ, montrer et décrire, et trouver son chemin entre la maison, l’école et le port.', 'The article الـ, pointing and describing, and finding your way between home, school and port.'),
  (('Le Rukh géant', 'The Giant Rukh'), 'ر', ('Sindbad a pris son œuf pour une coupole ! Le Rukh te déposera où tu veux, à condition que tu saches dire où.', 'Sindbad mistook its egg for a dome! The Rukh will drop you wherever you like, as long as you can say where.')),
  [CH('cimaa1-w5-c1', ('Autour de moi', 'Around me'), [
    L('ar-article', ('L’article الـ', 'The article الـ'), ('Dire « le, la, les » et bien prononcer le soleil et la lune.', 'Say “the” and pronounce the sun and the moon correctly.'), 8, [
      ('Un seul article pour tout : الـ (al-), collé au mot. كِتَاب (un livre) → الكِتَاب (le livre).', 'A single article for everything: الـ (al-), attached to the word. كِتَاب (a book) → الكِتَاب (the book).'),
      ('Devant une lettre « lunaire », le l s’entend : القَمَر (al-qamar). Devant une lettre « solaire », il se fond dans la suivante, qui se double : الشَّمْس se dit ash-shams.', 'Before a “moon” letter, the l is heard: القَمَر (al-qamar). Before a “sun” letter, it merges into the next one, which doubles: الشَّمْس is said ash-shams.'),
      ('Les solaires se prononcent avec la pointe de la langue : ت ث د ذ ر ز س ش ص ض ط ظ ل ن.', 'Sun letters are pronounced with the tip of the tongue: ت ث د ذ ر ز س ش ص ض ط ظ ل ن.'),
    ], [AG('al', 'الـ', ('le, la, les (article arabe)', 'the (Arabic article)')), A('ghurfa', 'غُرْفَة', ('chambre ; pièce', 'room')), A('kursi', 'كُرْسِيّ', ('chaise', 'chair')), A('tawila', 'طَاوِلَة', ('table', 'table')), A('miftah', 'مِفْتَاح', ('clé', 'key')), A('haqiba', 'حَقِيبَة', ('sac ; valise', 'bag; suitcase')), A('hatif', 'هَاتِف', ('téléphone', 'telephone')), A('sayyara', 'سَيَّارَة', ('voiture', 'car'))],
    [x('المِفْتَاحُ عَلَى الطَّاوِلَة.', 'La clé est sur la table.', 'The key is on the table.'), x('أَيْنَ الهَاتِف؟', 'Où est le téléphone ?', 'Where is the telephone?')],
    [FILL('أَيْنَ ＿؟ المِفْتَاحُ هُنَا.', ['المِفْتَاح', 'مِفْتَاح', 'مِفْتَاحًا'], 'المِفْتَاح', ('On parle de la clé précise : il faut l’article الـ.', 'We mean a specific key: the article الـ is needed.'), ('Où est la clé ? La clé est ici.', 'Where is the key? The key is here.')),
     FB(('Comment se prononce ce mot ?', 'How is this word pronounced?'), 'السَّيَّارَة = ＿', ['as-sayyāra', 'al-sayyāra', 'al-kayyāra'], 'as-sayyāra', ('س est une lettre solaire : le l de l’article s’efface.', 'س is a sun letter: the l of the article disappears.'), ('la voiture', 'the car')),
     FB(('Comment se prononce ce mot ?', 'How is this word pronounced?'), 'البَيْت = ＿', ['al-bayt', 'ab-bayt', 'as-bayt'], 'al-bayt', ('ب est une lettre lunaire : on entend le l.', 'ب is a moon letter: the l is heard.'), ('la maison', 'the house')),
     ORDER(('Dis : « Le sac est sur la chaise. »', 'Say: “The bag is on the chair.”'), ['الحَقِيبَةُ', 'عَلَى', 'الكُرْسِيّ.'], ('Sujet, puis عَلَى (sur), puis le lieu. Pas de verbe « être ».', 'Subject, then عَلَى (on), then the place. No verb “to be”.'))]),
    L('ar-decrire', ('Montrer et décrire', 'Pointing and describing'), ('Accorder un adjectif avec le nom.', 'Make an adjective agree with the noun.'), 8, [
      ('هٰذَا montre un masculin, هٰذِهِ un féminin : هٰذَا بَيْت, هٰذِهِ سَيَّارَة.', 'هٰذَا points to a masculine noun, هٰذِهِ to a feminine one: هٰذَا بَيْت, هٰذِهِ سَيَّارَة.'),
      ('L’adjectif se place après le nom et s’accorde : بَيْتٌ كَبِير (une grande maison), سَيَّارَةٌ كَبِيرَة (une grande voiture).', 'The adjective comes after the noun and agrees: بَيْتٌ كَبِير (a big house), سَيَّارَةٌ كَبِيرَة (a big car).'),
      ('Avec l’article des deux côtés, on dit « la grande maison » : البَيْتُ الكَبِير. Avec un seul article, on fait une phrase : البَيْتُ كَبِير, « la maison est grande ».', 'With the article on both, you say “the big house”: البَيْتُ الكَبِير. With only one article, you make a sentence: البَيْتُ كَبِير, “the house is big”.'),
    ], [AG('hadha', 'هٰذَا', ('ceci, voici (masculin, en arabe)', 'this (masculine, in Arabic)')), AG('hadhihi', 'هٰذِهِ', ('ceci, voici (féminin, en arabe)', 'this (feminine, in Arabic)')), A('kabir', 'كَبِير', ('grand', 'big')), A('saghir', 'صَغِير', ('petit', 'small')), A('jadid', 'جَدِيد', ('nouveau ; neuf', 'new')), A('qadim', 'قَدِيم', ('ancien', 'old, ancient')), A('jamil', 'جَمِيل', ('beau', 'beautiful')), A('jiddan', 'جِدًّا', ('très', 'very'))],
    [x('هٰذِهِ سَيَّارَةٌ جَدِيدَة.', 'C’est une voiture neuve.', 'This is a new car.'), x('البَيْتُ كَبِيرٌ جِدًّا.', 'La maison est très grande.', 'The house is very big.')],
    [FILL('＿ صُورَةٌ جَمِيلَة.', ['هٰذِهِ', 'هٰذَا', 'هُوَ'], 'هٰذِهِ', ('صُورَة finit par ة : c’est un féminin.', 'صُورَة ends in ة: it is feminine.'), ('C’est une belle photo.', 'This is a beautiful photo.')),
     FILL('هٰذَا بَيْتٌ ＿.', ['قَدِيم', 'قَدِيمَة', 'القَدِيمَة'], 'قَدِيم', ('بَيْت est masculin : l’adjectif reste sans ة.', 'بَيْت is masculine: the adjective stays without ة.'), ('C’est une vieille maison.', 'This is an old house.')),
     YN('السَّيَّارَةُ صَغِيرَة.', ('La voiture est petite.', 'The car is small.'), VRAI, ('Un seul article : c’est une phrase complète.', 'Only one article: it is a full sentence.')),
     SAY([('سَمِير', 'هَلْ هٰذَا كِتَابٌ جَدِيد؟')], ('Est-ce un livre neuf ?', 'Is this a new book?'), ['لَا، هُوَ قَدِيمٌ جِدًّا.', 'لَا، هِيَ سَيَّارَة.', 'نَعَمْ، عِنْدِي أَخ.'], 'لَا، هُوَ قَدِيمٌ جِدًّا.', ('كِتَاب est masculin : on le reprend par هُوَ.', 'كِتَاب is masculine: it is referred to as هُوَ.'))]),
  ]),
  CH('cimaa1-w5-c2', ('En ville', 'In town'), [
    L('ar-ville', ('Les lieux de la ville', 'Places in town'), ('Dire où se trouve un lieu.', 'Say where a place is.'), 8, [
      ('فِي = dans, عَلَى = sur, أَمَامَ = devant, قَرِيبٌ مِنْ = près de. Le nom qui suit prend un i final à l’intérieur de la phrase : فِي البَيْتِ الجَدِيد.', 'فِي = in, عَلَى = on, أَمَامَ = in front of, قَرِيبٌ مِنْ = near. The noun that follows takes a final i inside the sentence: فِي البَيْتِ الجَدِيد.'),
      ('Ces petites voyelles finales (u, a, i) indiquent le rôle du mot : ce sont les cas. À la fin d’une phrase, on ne les prononce pas. Pas de panique : au niveau A1, il suffit de les reconnaître.', 'These small final vowels (u, a, i) show the word’s role: they are the cases. At the end of a sentence they are not pronounced. Don’t panic: at A1 you only need to recognise them.'),
      ('هُنَا = ici, هُنَاكَ = là-bas.', 'هُنَا = here, هُنَاكَ = over there.'),
    ], [A('madina', 'مَدِينَة', ('ville', 'city')), A('madrasa', 'مَدْرَسَة', ('école', 'school')), A('mathaf', 'مَتْحَف', ('musée', 'museum')), A('mataam', 'مَطْعَم', ('restaurant', 'restaurant')), A('mustashfa', 'مُسْتَشْفَى', ('hôpital', 'hospital')), A('shari', 'شَارِع', ('rue', 'street')), A('bahr', 'بَحْر', ('mer', 'sea')), A('huna', 'هُنَا', ('ici', 'here')), AG('fi', 'فِي', ('dans, à (lieu, en arabe)', 'in, at (place, in Arabic)')), AG('ala', 'عَلَى', ('sur (en arabe)', 'on (in Arabic)')), AG('amama', 'أَمَامَ', ('devant (en arabe)', 'in front of (in Arabic)'))],
    [x('المَدْرَسَةُ فِي هٰذَا الشَّارِع.', 'L’école est dans cette rue.', 'The school is on this street.'), x('المَطْعَمُ أَمَامَ المَتْحَف.', 'Le restaurant est devant le musée.', 'The restaurant is in front of the museum.'), x('البَيْتُ قَرِيبٌ مِنَ البَحْر.', 'La maison est près de la mer.', 'The house is near the sea.')],
    [SAY([('السَّائِح', 'أَيْنَ المَتْحَفُ، مِنْ فَضْلِكَ؟')], ('Où est le musée, s’il vous plaît ?', 'Where is the museum, please?'), ['المَتْحَفُ أَمَامَ المَدْرَسَة.', 'المَتْحَفُ جَمِيل.', 'هُوَ طَبِيب.'], 'المَتْحَفُ أَمَامَ المَدْرَسَة.', ('أَيْنَ demande un lieu ; مِنْ فَضْلِكَ = s’il vous plaît.', 'أَيْنَ asks for a place; مِنْ فَضْلِكَ = please.')),
     FILL('الطَّبِيبُ فِي ＿.', ['المُسْتَشْفَى', 'الطَّاوِلَة', 'المِفْتَاح'], 'المُسْتَشْفَى', ('Le médecin est à l’hôpital.', 'The doctor is at the hospital.'), ('Le médecin est à l’hôpital.', 'The doctor is at the hospital.')),
     FILL('الكِتَابُ ＿ الطَّاوِلَة.', ['عَلَى', 'مَنْ', 'هَلْ'], 'عَلَى', ('عَلَى = sur.', 'عَلَى = on.'), ('Le livre est sur la table.', 'The book is on the table.')),
     ORDER(('Dis : « Le restaurant est dans une petite rue. »', 'Say: “The restaurant is on a small street.”'), ['المَطْعَمُ', 'فِي', 'شَارِعٍ', 'صَغِير.'], ('L’adjectif suit le nom : شَارِعٍ صَغِير.', 'The adjective follows the noun: شَارِعٍ صَغِير.'))]),
  ])])

# ═════════════════════════ Île 6 : le souk ═════════════════════════
W6 = WORLD('cimaa1-w6', ('Le souk aux mille épices', 'The souk of a thousand spices'), REGION,
  ('Nommer les aliments, dire ce qu’on veut, demander un prix et choisir une couleur.', 'Name foods, say what you want, ask a price and choose a colour.'),
  (('Le Portefaix de Bagdad', 'The Porter of Baghdad'), 'ك', ('Pommes de Syrie, amandes, fromage, fleurs d’oranger… Son panier déborde et il a oublié la liste ! Dicte-la-lui sans te tromper.', 'Syrian apples, almonds, cheese, orange blossom… His basket is overflowing and he has forgotten the list! Dictate it to him without a mistake.')),
  [CH('cimaa1-w6-c1', ('Manger et boire', 'Eating and drinking'), [
    L('ar-aliments', ('Au marché', 'At the market'), ('Nommer aliments et boissons, et dire « je veux ».', 'Name foods and drinks, and say “I want”.'), 8, [
      ('أُرِيدُ (urīdu) = je veux. La chose voulue prend un a final : أُرِيدُ قَهْوَةً (je veux un café). C’est tout à fait poli, surtout avec مِنْ فَضْلِكَ.', 'أُرِيدُ (urīdu) = I want. What you want takes a final a: أُرِيدُ قَهْوَةً (I want a coffee). It is perfectly polite, especially with مِنْ فَضْلِكَ.'),
      ('« Café », « sucre » et « abricot » viennent de l’arabe : قَهْوَة (qahwa), سُكَّر (sukkar), البَرْقُوق (al-barqūq).', '“Coffee”, “sugar” and “apricot” come from Arabic: قَهْوَة (qahwa), سُكَّر (sukkar), البَرْقُوق (al-barqūq).'),
      ('وَ (et) se colle au mot suivant : خُبْزٌ وَجُبْن, du pain et du fromage.', 'وَ (and) is attached to the next word: خُبْزٌ وَجُبْن, bread and cheese.'),
    ], [A('khubz', 'خُبْز', ('pain', 'bread')), A('ma-eau', 'مَاء', ('eau', 'water')), A('qahwa', 'قَهْوَة', ('café', 'coffee')), A('shay', 'شَاي', ('thé', 'tea')), A('halib', 'حَلِيب', ('lait', 'milk')), A('tuffah', 'تُفَّاح', ('pommes', 'apples')), A('tamr', 'تَمْر', ('dattes', 'dates (fruit)')), A('samak', 'سَمَك', ('poisson', 'fish')), A('jubn', 'جُبْن', ('fromage', 'cheese')), AG('uridu', 'أُرِيدُ', ('je veux (en arabe)', 'I want (in Arabic)')), A('min-fadlika', 'مِنْ فَضْلِكَ', ('s’il vous plaît', 'please'))],
    [x('أُرِيدُ قَهْوَةً مِنْ فَضْلِكَ.', 'Je voudrais un café, s’il vous plaît.', 'I would like a coffee, please.'), x('هٰذَا خُبْزٌ وَهٰذَا جُبْن.', 'Voici du pain et voici du fromage.', 'Here is some bread and here is some cheese.')],
    [SAY([('البَائِع', 'مَاذَا تُرِيد؟')], ('Que veux-tu ?', 'What do you want?'), ['أُرِيدُ خُبْزًا.', 'أَنَا مِنَ المَغْرِب.', 'عُمْرِي سِتُّ سَنَوَات.'], 'أُرِيدُ خُبْزًا.', ('مَاذَا تُرِيدُ = que veux-tu ? On répond avec أُرِيدُ.', 'مَاذَا تُرِيدُ = what do you want? You answer with أُرِيدُ.')),
     FILL('أُرِيدُ ＿ مِنْ فَضْلِكَ.', ['مَاءً', 'هُوَ', 'أَيْنَ'], 'مَاءً', ('On demande une chose : de l’eau.', 'You are asking for a thing: water.'), ('Je voudrais de l’eau, s’il vous plaît.', 'I would like some water, please.')),
     YN('أُرِيدُ شَايًا، لَا قَهْوَة.', ('Je veux du café.', 'I want coffee.'), FAUX, ('« Je veux du thé, pas du café » : شَاي = thé.', '“I want tea, not coffee”: شَاي = tea.')),
     ORDER(('Commande : « Je veux du pain et du fromage. »', 'Order: “I want bread and cheese.”'), ['أُرِيدُ', 'خُبْزًا', 'وَجُبْنًا.'], ('وَ se colle au second mot ; les deux aliments prennent le -an de l’objet.', 'وَ attaches to the second word; both foods take the -an of the object.'))]),
    L('ar-prix', ('Combien ça coûte ?', 'How much is it?'), ('Demander et comprendre un prix.', 'Ask for and understand a price.'), 8, [
      ('بِكَمْ هٰذَا؟ = combien coûte ceci ? Mot à mot « pour combien ceci ? ». On répond avec بِـ : بِخَمْسَةِ دَنَانِير (cinq dinars).', 'بِكَمْ هٰذَا؟ = how much is this? Literally “for how much this?”. The answer uses بِـ: بِخَمْسَةِ دَنَانِير (five dinars).'),
      ('Le dinar vient du latin denarius ; il est toujours la monnaie de l’Irak, de la Tunisie ou de la Jordanie.', 'The dinar comes from Latin denarius; it is still the currency of Iraq, Tunisia and Jordan, among others.'),
      ('غَالٍ = cher, رَخِيص = bon marché. Marchander un peu, avec le sourire, fait partie du jeu.', 'غَالٍ = expensive, رَخِيص = cheap. Haggling a little, with a smile, is part of the game.'),
    ], [AG('bikam', 'بِكَمْ', ('à combien ? (prix, en arabe)', 'how much? (price, in Arabic)')), A('kam', 'كَمْ', ('combien', 'how many')), A('dinar', 'دِينَار', ('dinar (monnaie)', 'dinar (currency)')), A('suq', 'سُوق', ('souk ; marché', 'souk; market')), A('bai', 'بَائِع', ('vendeur', 'seller')), A('rakhis', 'رَخِيص', ('bon marché', 'cheap')), A('ghalin', 'غَالٍ', ('cher (prix)', 'expensive')), A('mal', 'مَال', ('argent (monnaie)', 'money'))],
    [x('بِكَمْ هٰذَا الكِتَاب؟', 'Combien coûte ce livre ?', 'How much is this book?'), x('السَّمَكُ رَخِيصٌ فِي هٰذَا السُّوق.', 'Le poisson est bon marché dans ce souk.', 'Fish is cheap in this souk.'), x('هٰذَا غَالٍ جِدًّا!', 'C’est très cher !', 'This is very expensive!')],
    [SAY([('لَيْلَى', 'بِكَمْ هٰذِهِ الحَقِيبَة؟')], ('Combien coûte ce sac ?', 'How much is this bag?'), ['بِعَشَرَةِ دَنَانِير.', 'هِيَ جَدِيدَة.', 'أَمَامَ السُّوق.'], 'بِعَشَرَةِ دَنَانِير.', ('بِكَمْ demande un prix : dix dinars.', 'بِكَمْ asks for a price: ten dinars.')),
     FILL('＿ هٰذَا؟ بِأَرْبَعَةِ دَنَانِير.', ['بِكَمْ', 'أَيْنَ', 'مَنْ'], 'بِكَمْ', ('La réponse est un prix.', 'The answer is a price.'), ('Combien ça coûte ? Quatre dinars.', 'How much is it? Four dinars.')),
     FILL('هٰذَا الجُبْنُ بِمِئَةِ دِينَار! هٰذَا ＿ جِدًّا!', ['غَالٍ', 'رَخِيصٌ', 'صَغِيرٌ'], 'غَالٍ', ('مِئَة = cent. Cent dinars pour un fromage, c’est cher !', 'مِئَة = a hundred. A hundred dinars for cheese is expensive!'), ('Ce fromage est à cent dinars ! C’est très cher !', 'This cheese costs a hundred dinars! That is very expensive!')),
     ORDER(('Demande : « Combien coûte ce poisson ? »', 'Ask: “How much is this fish?”'), ['بِكَمْ', 'هٰذَا', 'السَّمَك؟'], ('بِكَمْ ouvre la question ; هٰذَا se place devant le nom avec article.', 'بِكَمْ opens the question; هٰذَا comes before the noun with its article.'))]),
  ]),
  CH('cimaa1-w6-c2', ('Étoffes et couleurs', 'Fabrics and colours'), [
    L('ar-couleurs', ('Les couleurs', 'Colours'), ('Accorder les couleurs, qui ont leur propre féminin.', 'Make colours agree: they have their own feminine.'), 8, [
      ('Les couleurs suivent un moule à part : masculin أَحْمَر, féminin حَمْرَاء (rouge). De même أَزْرَق / زَرْقَاء (bleu) et أَخْضَر / خَضْرَاء (vert).', 'Colours follow their own pattern: masculine أَحْمَر, feminine حَمْرَاء (red). Likewise أَزْرَق / زَرْقَاء (blue) and أَخْضَر / خَضْرَاء (green).'),
      ('L’arabe construit ses mots sur des racines de trois lettres : ح-م-ر donne « rouge », et ك-ت-ب donne كِتَاب (livre), كَاتِب (écrivain) et مَكْتَبَة (bibliothèque).', 'Arabic builds its words on three-letter roots: ح-م-ر gives “red”, and ك-ت-ب gives كِتَاب (book), كَاتِب (writer) and مَكْتَبَة (library).'),
    ], [A('ahmar', 'أَحْمَر', ('rouge', 'red')), A('azraq', 'أَزْرَق', ('bleu', 'blue')), A('akhdar', 'أَخْضَر', ('vert', 'green')), A('abyad', 'أَبْيَض', ('blanc', 'white')), A('aswad', 'أَسْوَد', ('noir', 'black')), A('lawn', 'لَوْن', ('couleur', 'colour')), A('qamis', 'قَمِيص', ('chemise', 'shirt')), A('hidha', 'حِذَاء', ('chaussures', 'shoes')), AG('couleur-fem', 'حَمْرَاء', ('rouge (féminin d’أَحْمَر)', 'red (feminine of أَحْمَر)'))],
    [x('عِنْدِي قَمِيصٌ أَزْرَق.', 'J’ai une chemise bleue.', 'I have a blue shirt.'), x('هٰذِهِ سَيَّارَةٌ حَمْرَاء.', 'C’est une voiture rouge.', 'This is a red car.'), x('مَا لَوْنُ الحِذَاء؟', 'De quelle couleur sont les chaussures ?', 'What colour are the shoes?')],
    [FILL('هٰذِهِ حَقِيبَةٌ ＿.', ['حَمْرَاء', 'أَحْمَر', 'الأَحْمَر'], 'حَمْرَاء', ('حَقِيبَة est féminin : la couleur prend la forme حَمْرَاء.', 'حَقِيبَة is feminine: the colour takes the form حَمْرَاء.'), ('C’est un sac rouge.', 'This is a red bag.')),
     FILL('البَحْرُ ＿.', ['أَزْرَق', 'زَرْقَاء', 'قَمِيص'], 'أَزْرَق', ('بَحْر est masculin : أَزْرَق.', 'بَحْر is masculine: أَزْرَق.'), ('La mer est bleue.', 'The sea is blue.')),
     SAY([('البَائِع', 'مَا لَوْنُ القَمِيص؟')], ('De quelle couleur est la chemise ?', 'What colour is the shirt?'), ['القَمِيصُ أَبْيَض.', 'القَمِيصُ غَالٍ.', 'القَمِيصُ هُنَا.'], 'القَمِيصُ أَبْيَض.', ('لَوْن = couleur : on répond par une couleur.', 'لَوْن = colour: you answer with a colour.')),
     YN('عِنْدِي حِذَاءٌ أَسْوَد.', ('J’ai des chaussures blanches.', 'I have white shoes.'), FAUX, ('أَسْوَد = noir ; blanc se dit أَبْيَض.', 'أَسْوَد = black; white is أَبْيَض.'))]),
  ])])

# ═════════════════════════ Île 7 : le temps et les journées ═════════════════════════
W7 = WORLD('cimaa1-w7', ('Le salon du barbier', 'The barber’s shop'), REGION,
  ('Le présent, les jours de la semaine, l’heure et les moments de la journée.', 'The present tense, the days of the week, telling the time and the parts of the day.'),
  (('Le Barbier bavard', 'The Chatty Barber'), 'ق', ('Il parle, il parle… et son client va manquer son rendez-vous ! Dis l’heure, raconte ta journée et coupe-lui la parole, poliment.', 'He talks and talks… and his client is going to miss his appointment! Tell the time, describe your day and interrupt him, politely.')),
  [CH('cimaa1-w7-c1', ('Une journée', 'A day'), [
    L('ar-present', ('Le présent', 'The present tense'), ('Conjuguer aux personnes du singulier.', 'Conjugate in the singular.'), 9, [
      ('Au présent, la personne se lit au début du verbe : أَكْتُبُ (j’écris), تَكْتُبُ (tu écris, à un homme ; elle écrit), يَكْتُبُ (il écrit).', 'In the present, the person shows at the start of the verb: أَكْتُبُ (I write), تَكْتُبُ (you write, to a man; she writes), يَكْتُبُ (he writes).'),
      ('Le pronom est donc inutile : أَذْهَبُ suffit pour dire « je vais ». Dans le dictionnaire, on cherche la forme « il » au passé : ذَهَبَ, كَتَبَ.', 'So the pronoun isn’t needed: أَذْهَبُ is enough to say “I go”. In a dictionary, you look up the “he” form in the past: ذَهَبَ, كَتَبَ.'),
      ('Pour nier, on met لَا devant : لَا أَشْرَبُ القَهْوَة, je ne bois pas de café.', 'To make it negative, put لَا in front: لَا أَشْرَبُ القَهْوَة, I don’t drink coffee.'),
    ], [A('adhhabu', 'أَذْهَبُ', ('je vais', 'I go')), A('aktubu', 'أَكْتُبُ', ('j’écris', 'I write')), A('aqrau', 'أَقْرَأُ', ('je lis', 'I read')), A('ashrabu', 'أَشْرَبُ', ('je bois', 'I drink')), A('akulu', 'آكُلُ', ('je mange', 'I eat')), A('askunu', 'أَسْكُنُ', ('j’habite', 'I live (in a place)')), A('adrusu', 'أَدْرُسُ', ('j’étudie', 'I study')), AG('ya', 'يَكْتُبُ', ('il écrit (يَـ = il)', 'he writes (يَـ = he)')), AG('ta', 'تَكْتُبُ', ('elle écrit ; tu écris (à un homme)', 'she writes; you write (to a man)')), AG('la-neg', 'لَا أَشْرَبُ', ('je ne bois pas (لَا + présent)', 'I don’t drink (لَا + present)')), AG('ila', 'إِلَى', ('vers, à (direction, en arabe)', 'to, towards (in Arabic)'))],
    [x('أَذْهَبُ إِلَى المَدْرَسَة.', 'Je vais à l’école.', 'I go to school.'), x('لَيْلَى تَقْرَأُ كِتَابًا.', 'Layla lit un livre.', 'Layla is reading a book.'), x('أَسْكُنُ فِي بَارِيس، وَأَدْرُسُ العَرَبِيَّة.', 'J’habite à Paris et j’étudie l’arabe.', 'I live in Paris and I study Arabic.')],
    [FILL('سَمِيرٌ ＿ الشَّاي.', ['يَشْرَبُ', 'أَشْرَبُ', 'تَشْرَبُ'], 'يَشْرَبُ', ('Samir = il : le verbe commence par يَـ.', 'Samir = he: the verb starts with يَـ.'), ('Samir boit le thé.', 'Samir drinks tea.')),
     FILL('أَنَا ＿ إِلَى السُّوق.', ['أَذْهَبُ', 'يَذْهَبُ', 'تَذْهَبُ'], 'أَذْهَبُ', ('أَنَا : le verbe commence par أَ.', 'أَنَا: the verb starts with أَ.'), ('Je vais au souk.', 'I go to the souk.')),
     SAY([('الصَّدِيق', 'أَيْنَ تَسْكُن؟')], ('Où habites-tu ?', 'Where do you live?'), ['أَسْكُنُ فِي مِصْر.', 'أَقْرَأُ كِتَابًا.', 'لَا أَشْرَبُ القَهْوَة.'], 'أَسْكُنُ فِي مِصْر.', ('تَسْكُنُ (tu habites) → أَسْكُنُ (j’habite).', 'تَسْكُنُ (you live) → أَسْكُنُ (I live).')),
     YN('لَا آكُلُ السَّمَك.', ('Je mange du poisson.', 'I eat fish.'), FAUX, ('لَا devant le verbe le rend négatif.', 'لَا before the verb makes it negative.')),
     ORDER(('Dis : « J’écris un livre à la maison. »', 'Say: “I am writing a book at home.”'), ['أَكْتُبُ', 'كِتَابًا', 'فِي', 'البَيْت.'], ('Verbe, objet, puis lieu.', 'Verb, object, then place.'))]),
    L('ar-heure', ('Quelle heure est-il ?', 'What time is it?'), ('Demander et donner l’heure.', 'Ask for and tell the time.'), 8, [
      ('السَّاعَة signifie à la fois « l’heure » et « la montre ». كَمِ السَّاعَة؟ = quelle heure est-il ?', 'السَّاعَة means both “the hour” and “the watch”. كَمِ السَّاعَة؟ = what time is it?'),
      ('On répond avec « la première, la deuxième… » : السَّاعَةُ الوَاحِدَة (1 h), الثَّانِيَة (2 h), الثَّالِثَة (3 h), الخَامِسَة (5 h).', 'You answer with “the first, the second…”: السَّاعَةُ الوَاحِدَة (1 o’clock), الثَّانِيَة (2), الثَّالِثَة (3), الخَامِسَة (5).'),
      ('« Et demie » se dit وَالنِّصْف : السَّاعَةُ الثَّالِثَةُ وَالنِّصْف, trois heures et demie.', '“Half past” is وَالنِّصْف: السَّاعَةُ الثَّالِثَةُ وَالنِّصْف, half past three.'),
    ], [A('saa', 'سَاعَة', ('heure ; montre', 'hour; watch')), A('alan', 'الآنَ', ('maintenant', 'now')), A('sabah', 'صَبَاح', ('matin', 'morning')), A('masa', 'مَسَاء', ('soir', 'evening')), A('yawm', 'يَوْم', ('jour', 'day')), A('alyawm', 'اليَوْمَ', ('aujourd’hui', 'today')), A('ghadan', 'غَدًا', ('demain', 'tomorrow')), A('mawid', 'مَوْعِد', ('rendez-vous', 'appointment')), AG('nisf', 'وَالنِّصْف', ('et demie (heure, en arabe)', 'half past (in Arabic)'))],
    [x('كَمِ السَّاعَةُ الآن؟', 'Quelle heure est-il maintenant ?', 'What time is it now?'), x('السَّاعَةُ الخَامِسَةُ وَالنِّصْف.', 'Il est cinq heures et demie.', 'It is half past five.'), x('عِنْدِي مَوْعِدٌ فِي المَسَاء.', 'J’ai un rendez-vous ce soir.', 'I have an appointment in the evening.')],
    [SAY([('الحَلَّاق', 'كَمِ السَّاعَة؟')], ('Quelle heure est-il ?', 'What time is it?'), ['السَّاعَةُ الثَّانِيَة.', 'السَّاعَةُ جَمِيلَة.', 'عِنْدِي سَاعَة.'], 'السَّاعَةُ الثَّانِيَة.', ('« La deuxième heure » : il est deux heures.', '“The second hour”: it is two o’clock.')),
     FILL('السَّاعَةُ الثَّالِثَةُ ＿. (٣:٣٠)', ['وَالنِّصْف', 'وَالصَّبَاح', 'وَالبَيْت'], 'وَالنِّصْف', ('نِصْف = moitié : trois heures et demie.', 'نِصْف = half: half past three.'), ('Il est trois heures et demie. (3 h 30)', 'It is half past three. (3:30)')),
     FILL('أَذْهَبُ إِلَى المَدْرَسَةِ فِي ＿ (٨:٠٠).', ['الصَّبَاح', 'اللَّيْل', 'المَسَاء'], 'الصَّبَاح', ('Huit heures, c’est le matin.', 'Eight o’clock is in the morning.'), ('Je vais à l’école le matin (8 h).', 'I go to school in the morning (8 am).')),
     YN('عِنْدِي مَوْعِدٌ غَدًا.', ('J’ai un rendez-vous demain.', 'I have an appointment tomorrow.'), VRAI, ('غَدًا = demain ; اليَوْمَ = aujourd’hui.', 'غَدًا = tomorrow; اليَوْمَ = today.'))]),
  ]),
  CH('cimaa1-w7-c2', ('La semaine', 'The week'), [
    L('ar-jours', ('Les jours de la semaine', 'The days of the week'), ('Situer une activité dans la semaine.', 'Place an activity in the week.'), 8, [
      ('Les jours sont presque des nombres : الأَحَد (le premier, dimanche), الاِثْنَيْن (le deuxième, lundi), الثُّلَاثَاء, الأَرْبِعَاء, الخَمِيس (le cinquième, jeudi).', 'The days are almost numbers: الأَحَد (the first, Sunday), الاِثْنَيْن (the second, Monday), الثُّلَاثَاء, الأَرْبِعَاء, الخَمِيس (the fifth, Thursday).'),
      ('الجُمُعَة (vendredi) est le jour du rassemblement, souvent férié ; السَّبْت (samedi) a la même origine que « sabbat ».', 'الجُمُعَة (Friday) is the day of gathering, often a day off; السَّبْت (Saturday) has the same origin as “sabbath”.'),
      ('On met souvent يَوْمَ (jour) devant : يَوْمَ الجُمُعَة, le vendredi.', 'You often put يَوْمَ (day) in front: يَوْمَ الجُمُعَة, on Friday.'),
    ], [A('ahad', 'الأَحَد', ('dimanche', 'Sunday')), A('ithnayn', 'الاِثْنَيْن', ('lundi', 'Monday')), A('thulatha', 'الثُّلَاثَاء', ('mardi', 'Tuesday')), A('arbia', 'الأَرْبِعَاء', ('mercredi', 'Wednesday')), A('khamis', 'الخَمِيس', ('jeudi', 'Thursday')), A('jumua', 'الجُمُعَة', ('vendredi', 'Friday')), A('sabt', 'السَّبْت', ('samedi', 'Saturday')), A('usbu', 'أُسْبُوع', ('semaine', 'week'))],
    [x('أَذْهَبُ إِلَى السُّوقِ يَوْمَ السَّبْت.', 'Je vais au souk le samedi.', 'I go to the souk on Saturday.'), x('اليَوْمُ هُوَ الخَمِيس.', 'Aujourd’hui, c’est jeudi.', 'Today is Thursday.')],
    [FILL('الأَحَد، ＿، الثُّلَاثَاء.', ['الاِثْنَيْن', 'السَّبْت', 'الخَمِيس'], 'الاِثْنَيْن', ('Entre dimanche et mardi : lundi.', 'Between Sunday and Tuesday: Monday.'), ('Dimanche, lundi, mardi.', 'Sunday, Monday, Tuesday.')),
     FILL('اليَوْمَ الخَمِيس، وَغَدًا ＿.', ['الجُمُعَة', 'الأَرْبِعَاء', 'الأَحَد'], 'الجُمُعَة', ('Après jeudi vient vendredi.', 'After Thursday comes Friday.'), ('Aujourd’hui c’est jeudi, et demain vendredi.', 'Today is Thursday, and tomorrow is Friday.')),
     SAY([('لَيْلَى', 'مَاذَا تَفْعَلُ يَوْمَ الجُمُعَة؟')], ('Que fais-tu le vendredi ?', 'What do you do on Friday?'), ['أَقْرَأُ فِي البَيْت.', 'السَّاعَةُ الثَّانِيَة.', 'هُوَ أَخِي.'], 'أَقْرَأُ فِي البَيْت.', ('مَاذَا تَفْعَلُ = que fais-tu ? On répond par un verbe.', 'مَاذَا تَفْعَلُ = what do you do? You answer with a verb.')),
     ORDER(('Dis : « J’étudie l’arabe le lundi. »', 'Say: “I study Arabic on Monday.”'), ['أَدْرُسُ', 'العَرَبِيَّةَ', 'يَوْمَ', 'الاِثْنَيْن.'], ('Verbe, objet, puis le moment avec يَوْمَ.', 'Verb, object, then the time with يَوْمَ.'))]),
  ])])

# ═════════════════════════ Île 8 : lire sans voyelles ═════════════════════════
def BN(sentence, choices, answer, expl, tr, prompt=('Lis sans voyelles et complète.', 'Read without vowels and complete.')):
    """Phrase à compléter affichée sans voyelles brèves, comme dans un vrai texte."""
    translit(sentence.replace('＿', answer))
    return FB(prompt, bare(sentence), [bare(c) for c in choices], bare(answer), expl, tr)
def BT(sentence, claim, answer, expl):
    translit(sentence)
    return TF(bare(sentence), claim, answer, expl)

W8 = WORLD('cimaa1-w8', ('La ville d’airain', 'The City of Brass'), REGION,
  ('Lire sans voyelles brèves, comme dans la rue et dans les journaux : panneaux, messages et petits textes.', 'Read without short vowels, as in the street and in newspapers: signs, messages and short texts.'),
  (('Le Cavalier d’airain', 'The Brass Horseman'), 'ف', ('Sur son socle, une inscription sans une seule voyelle. Qui la lit fait tourner le cavalier de métal vers la porte de la ville endormie.', 'On his pedestal, an inscription without a single vowel. Whoever reads it makes the metal horseman turn towards the gate of the sleeping city.')),
  [CH('cimaa1-w8-c1', ('Panneaux et messages', 'Signs and messages'), [
    L('ar-panneaux', ('Lire les panneaux', 'Reading signs'), ('Reconnaître les mots de la rue sans leurs voyelles.', 'Recognise street words without their vowels.'), 8, [
      ('Dans la rue, مَدْخَل s’écrit simplement مدخل. Ne cherche pas les voyelles : reconnais la silhouette entière du mot.', 'In the street, مَدْخَل is simply written مدخل. Don’t look for the vowels: recognise the whole outline of the word.'),
      ('Beaucoup de noms de lieux commencent par مَـ : مدرسة (où l’on étudie), مطعم (où l’on mange), مكتبة (où sont les livres).', 'Many place names start with مَـ: مدرسة (where you study), مطعم (where you eat), مكتبة (where the books are).'),
      ('مَمْنُوع (interdit) est partout : ممنوع الدخول = entrée interdite.', 'مَمْنُوع (forbidden) is everywhere: ممنوع الدخول = no entry.'),
    ], [A('madkhal', 'مَدْخَل', ('entrée (d’un lieu)', 'entrance')), A('makhraj', 'مَخْرَج', ('sortie', 'exit')), A('maftuh', 'مَفْتُوح', ('ouvert', 'open')), A('mughlaq', 'مُغْلَق', ('fermé', 'closed')), A('mamnu', 'مَمْنُوع', ('interdit', 'forbidden')), A('maktaba', 'مَكْتَبَة', ('bibliothèque ; librairie', 'library; bookshop')), A('mahatta', 'مَحَطَّة', ('gare ; station', 'station')), A('hammam', 'حَمَّام', ('salle de bains ; toilettes', 'bathroom; toilets'))],
    [x('المَكْتَبَةُ مَفْتُوحَةٌ اليَوْم.', 'La bibliothèque est ouverte aujourd’hui.', 'The library is open today.'), x('المَتْحَفُ مُغْلَقٌ يَوْمَ الاِثْنَيْن.', 'Le musée est fermé le lundi.', 'The museum is closed on Monday.')],
    [BT('المَكْتَبَةُ مُغْلَقَةٌ اليَوْم.', ('La bibliothèque est ouverte aujourd’hui.', 'The library is open today.'), FAUX, ('مغلقة = fermée ; ouverte s’écrit مفتوحة.', 'مغلقة = closed; open is written مفتوحة.')),
     BN('السُّوقُ ＿ مِنَ الصَّبَاحِ إِلَى المَسَاء.', ['مَفْتُوحٌ', 'مَمْنُوعٌ', 'مَخْرَجٌ'], 'مَفْتُوحٌ', ('Un souk « ouvert du matin au soir ».', 'A souk “open from morning to evening”.'), ('Le souk est ouvert du matin au soir.', 'The souk is open from morning to evening.')),
     BN('هُنَا ＿: قِطَارَاتٌ كَثِيرَة.', ['المَحَطَّة', 'الحَمَّام', 'المَطْعَم'], 'المَحَطَّة', ('قطارات = des trains : on est à la gare.', 'قطارات = trains: we are at the station.'), ('Voici la gare : beaucoup de trains.', 'Here is the station: many trains.')),
     BT('مَمْنُوعُ الدُّخُول.', ('L’entrée est interdite.', 'Entry is forbidden.'), VRAI, ('ممنوع = interdit, الدخول = l’entrée, le fait d’entrer.', 'ممنوع = forbidden, الدخول = entering.'))]),
    L('ar-message', ('Lire un message : le passé', 'Reading a message: the past'), ('Comprendre « je suis allé, j’ai vu ».', 'Understand “I went, I saw”.'), 9, [
      ('Au passé, la personne se lit à la fin du verbe : ذَهَبْتُ (je suis allé), ذَهَبْتَ (tu es allé), ذَهَبَ (il est allé), ذَهَبَتْ (elle est allée).', 'In the past, the person shows at the end of the verb: ذَهَبْتُ (I went), ذَهَبْتَ (you went), ذَهَبَ (he went), ذَهَبَتْ (she went).'),
      ('Sans voyelles, ذهبت peut se lire de quatre façons ! C’est la phrase qui décide : أنا ذهبت (moi…), هي ذهبت (elle…).', 'Without vowels, ذهبت can be read four ways! The sentence decides: أنا ذهبت (I…), هي ذهبت (she…).'),
      ('أَمْسِ (hier) annonce souvent un passé, غَدًا (demain) un futur.', 'أَمْسِ (yesterday) often announces a past tense, غَدًا (tomorrow) a future.'),
    ], [A('dhahabtu', 'ذَهَبْتُ', ('je suis allé·e', 'I went')), A('katabtu', 'كَتَبْتُ', ('j’ai écrit', 'I wrote')), A('akaltu', 'أَكَلْتُ', ('j’ai mangé', 'I ate')), A('shahadtu', 'شَاهَدْتُ', ('j’ai vu ; j’ai regardé', 'I saw; I watched')), A('ams', 'أَمْسِ', ('hier', 'yesterday')), A('risala', 'رِسَالَة', ('lettre ; message', 'letter; message')), A('film', 'فِيلْم', ('film', 'film')), AG('passe-tu', 'ـْتُ', ('je (passé, fin du verbe arabe)', 'I (past, end of the Arabic verb)')), AG('passe-at', 'ـَتْ', ('elle (passé, fin du verbe arabe)', 'she (past, end of the Arabic verb)'))],
    [x('ذَهَبْتُ أَمْسِ إِلَى المَتْحَف.', 'Hier, je suis allé·e au musée.', 'Yesterday I went to the museum.'), x('كَتَبَتْ لَيْلَى رِسَالَة.', 'Layla a écrit une lettre.', 'Layla wrote a letter.')],
    [BN('ذَهَبْتُ إِلَى البَحْرِ ＿.', ['أَمْسِ', 'غَدًا', 'الآنَ'], 'أَمْسِ', ('Le verbe est au passé : hier.', 'The verb is in the past: yesterday.'), ('Je suis allé·e à la mer hier.', 'I went to the sea yesterday.')),
     FILL('أَنَا ＿ رِسَالَةً أَمْسِ.', ['كَتَبْتُ', 'كَتَبَتْ', 'يَكْتُبُ'], 'كَتَبْتُ', ('« Je », au passé : terminaison ـْتُ.', '“I” in the past: the ending ـْتُ.'), ('Hier, j’ai écrit une lettre.', 'Yesterday I wrote a letter.')),
     BT('شَاهَدْتُ فِيلْمًا مَعَ أُخْتِي.', ('J’ai vu un film avec mon frère.', 'I watched a film with my brother.'), FAUX, ('أختي = ma sœur ; مع = avec.', 'أختي = my sister; مع = with.')),
     SAY([('سَمِير', 'مَاذَا أَكَلْتَ أَمْسِ؟')], ('Qu’as-tu mangé hier ?', 'What did you eat yesterday?'), ['أَكَلْتُ سَمَكًا.', 'ذَهَبْتُ إِلَى السُّوق.', 'أَشْرَبُ المَاءَ الآن.'], 'أَكَلْتُ سَمَكًا.', ('أَكَلْتَ (tu as mangé) → أَكَلْتُ (j’ai mangé).', 'أَكَلْتَ (you ate) → أَكَلْتُ (I ate).'))]),
  ]),
  CH('cimaa1-w8-c2', ('Un petit texte', 'A short text'), [
    L('ar-loisirs', ('Ce que j’aime', 'What I like'), ('Parler de ses loisirs et lire un court portrait.', 'Talk about your hobbies and read a short portrait.'), 9, [
      ('أُحِبُّ (j’aime) se construit directement avec le nom de l’activité : أُحِبُّ القِرَاءَة (j’aime la lecture), أُحِبُّ السِّبَاحَة (j’aime la natation).', 'أُحِبُّ (I like) is followed directly by the name of the activity: أُحِبُّ القِرَاءَة (I like reading), أُحِبُّ السِّبَاحَة (I like swimming).'),
      ('Pour lire un texte sans voyelles, procède en trois temps : repère les mots connus, puis les petits mots (في, من, إلى, و), puis devine le reste.', 'To read a text without vowels, take three steps: spot the words you know, then the small words (في, من, إلى, و), then guess the rest.'),
      ('Lis à voix basse : اسمي نور. أسكن في القاهرة. أحب القراءة والموسيقى. Tu as compris ? Tu lis l’arabe !', 'Read under your breath: اسمي نور. أسكن في القاهرة. أحب القراءة والموسيقى. Did you understand? You can read Arabic!'),
    ], [A('uhibbu', 'أُحِبُّ', ('j’aime', 'I like')), A('qiraa', 'قِرَاءَة', ('lecture', 'reading')), A('sibaha', 'سِبَاحَة', ('natation', 'swimming')), A('musiqa', 'مُوسِيقَى', ('musique', 'music')), A('riyada', 'رِيَاضَة', ('sport', 'sport')), A('qissa', 'قِصَّة', ('histoire (récit)', 'story')), A('lugha', 'لُغَة', ('langue (parlée)', 'language')), A('maa', 'مَعَ', ('avec', 'with')), A('arabiyya', 'العَرَبِيَّة', ('l’arabe (la langue)', 'Arabic (the language)'))],
    [x('أُحِبُّ المُوسِيقَى وَالقِرَاءَة.', 'J’aime la musique et la lecture.', 'I like music and reading.'), x('العَرَبِيَّةُ لُغَةٌ جَمِيلَة.', 'L’arabe est une belle langue.', 'Arabic is a beautiful language.'), x('أَقْرَأُ قِصَّةً مَعَ أَخِي.', 'Je lis une histoire avec mon frère.', 'I am reading a story with my brother.')],
    [BT('أَسْكُنُ فِي القَاهِرَة، وَأُحِبُّ السِّبَاحَة.', ('Cette personne habite au Caire et aime nager.', 'This person lives in Cairo and likes swimming.'), VRAI, ('القاهرة = Le Caire, السباحة = la natation.', 'القاهرة = Cairo, السباحة = swimming.')),
     BN('أُحِبُّ ＿، وَعِنْدِي كُتُبٌ كَثِيرَة.', ['القِرَاءَة', 'السِّبَاحَة', 'الرِّيَاضَة'], 'القِرَاءَة', ('كتب كثيرة = beaucoup de livres : cette personne aime la lecture.', 'كتب كثيرة = many books: this person likes reading.'), ('J’aime la lecture, et j’ai beaucoup de livres.', 'I like reading, and I have many books.')),
     BN('العَرَبِيَّةُ ＿ جَمِيلَة.', ['لُغَةٌ', 'سَاعَةٌ', 'سَيَّارَةٌ'], 'لُغَةٌ', ('لغة = langue.', 'لغة = language.'), ('L’arabe est une belle langue.', 'Arabic is a beautiful language.')),
     SAY([('نُور', 'مَاذَا تُحِبُّ؟')], ('Qu’est-ce que tu aimes ?', 'What do you like?'), ['أُحِبُّ المُوسِيقَى.', 'أَسْكُنُ هُنَا.', 'السَّاعَةُ الخَامِسَة.'], 'أُحِبُّ المُوسِيقَى.', ('تُحِبُّ (tu aimes) → أُحِبُّ (j’aime).', 'تُحِبُّ (you like) → أُحِبُّ (I like).')),
     ORDER(('Dis : « J’aime la langue arabe. »', 'Say: “I like the Arabic language.”'), ['أُحِبُّ', 'اللُّغَةَ', 'العَرَبِيَّة.'], ('L’adjectif prend l’article lui aussi : اللغة العربية.', 'The adjective takes the article too: اللغة العربية.'))]),
  ])])

write_level('CIMAA1', ('CIMA A1 : les Mille et Une Nuits', 'CIMA A1: the Thousand and One Nights'), REGION, 'Baghdad', 46,
  [W1, W2, W3, W4, W5, W6, W7, W8, FINAL('CIMAA1', REGION, ('Le palais de Shahrayar', 'King Shahryar’s palace'))])
