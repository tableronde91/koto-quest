# Lecture en arabe littéraire : contes des Mille et Une Nuits et anecdotes de Juha (domaine public), réécrits en arabe simple.
# Texte entièrement vocalisé (l'option « voyelles » du site permet de les masquer) ; la translittération est calculée.
# Ajoute (ou remplace) les contes arabes dans content/reading/stories.json, sans toucher aux autres langues.
# Usage : python3 scripts/ar-reading.py
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from ar_common import ROOT, translit
from reading_mix import mix
P = os.path.join(ROOT, 'content/reading/stories.json')

def S(ar, fr, en): return {'jp': ar, 'fr': fr, 'en': en, 'kana': ar, 'roman': translit(ar)}
def W(word, fr, en): return {'jp': word, 'reading': translit(word), 'fr': fr, 'en': en}
def Q(q, choices): return {'q': {'fr': q[0], 'en': q[1]}, 'choices': [{'fr': f, 'en': e} for f, e in choices], 'answer': 0}
def CH(slug, title, paragraphs, words, questions):
    ar, fr, en = title; translit(ar)
    return {'slug': slug, 'title': {'jp': ar, 'fr': fr, 'en': en}, 'paragraphs': paragraphs, 'words': words, 'questions': questions}
def STORY(slug, glyph, color, title, summary, chapters):
    ar, fr, en = title
    return {'slug': slug, 'glyph': glyph, 'level': 'CIMAA1', 'color': color, 'title': {'jp': ar, 'fr': fr, 'en': en}, 'summary': {'fr': summary[0], 'en': summary[1]}, 'chapters': chapters}

# ═════════════════════════ Shéhérazade ═════════════════════════
SHAHRAZAD = STORY('shahrazad', 'ش', '#3E2F6B', ('شَهْرَزَاد', 'Shéhérazade', 'Scheherazade'),
  ('Un roi qui ne fait plus confiance à personne, une jeune femme et mille histoires : le conte qui contient tous les autres.', 'A king who no longer trusts anyone, a young woman and a thousand stories: the tale that contains all the others.'), [
  CH('shahrazad-1', ('المَلِكُ الحَزِين', 'Le roi triste', 'The sad king'), [
    [S('شَهْرَيَارُ مَلِكٌ كَبِير.', 'Shahrayar est un grand roi.', 'Shahryar is a great king.'),
     S('عِنْدَهُ بَيْتٌ جَمِيلٌ وَمَالٌ كَثِير.', 'Il a une belle demeure et beaucoup d’argent.', 'He has a beautiful home and a lot of money.'),
     S('لٰكِنَّ المَلِكَ حَزِين.', 'Mais le roi est triste.', 'But the king is sad.')],
    [S('هُوَ لَا يُحِبُّ النَّاسَ الآن.', 'Il n’aime plus les gens.', 'He does not like people any more.'),
     S('كُلُّ النَّاسِ فِي المَدِينَةِ خَائِفُون.', 'Tous les gens de la ville ont peur.', 'Everyone in the city is afraid.'),
     S('وَفِي المَدِينَةِ بِنْتٌ ذَكِيَّة، اِسْمُهَا شَهْرَزَاد.', 'Et dans la ville, il y a une jeune fille intelligente nommée Shéhérazade.', 'And in the city there is a clever girl whose name is Scheherazade.')],
  ], [W('مَلِك', 'roi', 'king'), W('حَزِين', 'triste', 'sad'), W('كَثِير', 'beaucoup, nombreux', 'much, many'), W('النَّاس', 'les gens', 'people'), W('خَائِف', 'effrayé', 'afraid'), W('ذَكِيّ', 'intelligent', 'clever')], [
    Q(('Comment est le roi ?', 'How is the king?'), [('Triste', 'Sad'), ('Pauvre', 'Poor'), ('Malade', 'Ill')]),
    Q(('Qui est Shéhérazade ?', 'Who is Scheherazade?'), [('Une jeune fille intelligente', 'A clever girl'), ('La mère du roi', 'The king’s mother'), ('Une marchande', 'A merchant')])]),
  CH('shahrazad-2', ('أَلْفُ لَيْلَةٍ وَلَيْلَة', 'Mille et une nuits', 'A thousand and one nights'), [
    [S('ذَهَبَتْ شَهْرَزَادُ إِلَى المَلِكِ فِي اللَّيْل.', 'Shéhérazade alla chez le roi, la nuit.', 'Scheherazade went to the king at night.'),
     S('قَالَتْ: «عِنْدِي قِصَّةٌ جَمِيلَة.»', 'Elle dit : « J’ai une belle histoire. »', 'She said: “I have a beautiful story.”'),
     S('سَمِعَ المَلِكُ القِصَّةَ حَتَّى الصَّبَاح.', 'Le roi écouta l’histoire jusqu’au matin.', 'The king listened to the story until morning.')],
    [S('قَالَ المَلِك: «وَمَاذَا بَعْدَ ذٰلِكَ؟»', 'Le roi dit : « Et après cela ? »', 'The king said: “And what happens next?”'),
     S('قَالَتْ شَهْرَزَاد: «غَدًا، يَا مَلِكِي!»', 'Shéhérazade répondit : « Demain, mon roi ! »', 'Scheherazade said: “Tomorrow, my king!”'),
     S('وَبَعْدَ أَلْفِ لَيْلَةٍ وَلَيْلَة، أَحَبَّ المَلِكُ شَهْرَزَاد.', 'Et après mille et une nuits, le roi aimait Shéhérazade.', 'And after a thousand and one nights, the king loved Scheherazade.')],
  ], [W('لَيْلَة', 'nuit', 'night'), W('قَالَتْ', 'elle a dit', 'she said'), W('سَمِعَ', 'il a entendu', 'he heard'), W('حَتَّى', 'jusqu’à', 'until'), W('بَعْدَ', 'après', 'after'), W('أَلْف', 'mille', 'thousand')], [
    Q(('Quand le roi entend-il la suite ?', 'When does the king hear what happens next?'), [('Le lendemain', 'The next day'), ('Un an plus tard', 'A year later'), ('Jamais', 'Never')]),
    Q(('Comment l’histoire finit-elle ?', 'How does the story end?'), [('Le roi aime Shéhérazade', 'The king loves Scheherazade'), ('Shéhérazade quitte la ville', 'Scheherazade leaves the city'), ('Le roi s’endort pour toujours', 'The king falls asleep forever')])]),
])

# ═════════════════════════ Sindbad ═════════════════════════
SINDIBAD = STORY('sindibad', 'س', '#1F6F8B', ('سِنْدِبَاد البَحْرِيّ', 'Sindbad le marin', 'Sinbad the Sailor'),
  ('Une île qui bouge, un œuf grand comme une maison, une vallée de diamants : Sindbad ne sait pas rester chez lui.', 'An island that moves, an egg as big as a house, a valley of diamonds: Sinbad can’t stay at home.'), [
  CH('sindibad-1', ('الجَزِيرَةُ العَجِيبَة', 'L’île étrange', 'The strange island'), [
    [S('سِنْدِبَادُ يَسْكُنُ فِي بَغْدَاد.', 'Sindbad habite à Bagdad.', 'Sinbad lives in Baghdad.'),
     S('هُوَ يُحِبُّ البَحْرَ جِدًّا.', 'Il aime beaucoup la mer.', 'He loves the sea very much.'),
     S('ذَهَبَ مَعَ أَصْدِقَائِهِ فِي سَفِينَةٍ كَبِيرَة.', 'Il partit avec ses amis sur un grand navire.', 'He set off with his friends on a big ship.')],
    [S('شَاهَدُوا جَزِيرَةً صَغِيرَةً خَضْرَاء.', 'Ils virent une petite île verte.', 'They saw a small green island.'),
     S('أَكَلُوا هُنَاكَ، وَشَرِبُوا المَاء.', 'Ils y mangèrent et burent de l’eau.', 'They ate there and drank water.'),
     S('لٰكِنَّ الجَزِيرَةَ تَتَحَرَّك... هِيَ سَمَكَةٌ كَبِيرَةٌ جِدًّا!', 'Mais l’île bouge… c’est un poisson gigantesque !', 'But the island is moving… it is an enormous fish!')],
  ], [W('سَفِينَة', 'navire', 'ship'), W('جَزِيرَة', 'île', 'island'), W('أَصْدِقَاء', 'amis', 'friends'), W('شَاهَدُوا', 'ils ont vu', 'they saw'), W('تَتَحَرَّكُ', 'elle bouge', 'it moves'), W('سَمَكَة', 'un poisson', 'a fish')], [
    Q(('Où habite Sindbad ?', 'Where does Sinbad live?'), [('À Bagdad', 'In Baghdad'), ('Sur une île', 'On an island'), ('Au Caire', 'In Cairo')]),
    Q(('Qu’est-ce que l’île, en réalité ?', 'What is the island, really?'), [('Un énorme poisson', 'A huge fish'), ('Un navire', 'A ship'), ('Un nuage', 'A cloud')])]),
  CH('sindibad-2', ('بَيْضَةُ الرُّخّ', 'L’œuf du Rukh', 'The Rukh’s egg'), [
    [S('سِنْدِبَادُ الآنَ وَحِيد.', 'Sindbad est maintenant seul.', 'Sinbad is now alone.'),
     S('شَاهَدَ قُبَّةً بَيْضَاءَ كَبِيرَة، بِلَا بَاب.', 'Il vit une grande coupole blanche, sans porte.', 'He saw a big white dome with no door.'),
     S('«هَلْ هٰذَا بَيْت؟ لَا، هٰذِهِ بَيْضَة!»', '« Est-ce une maison ? Non, c’est un œuf ! »', '“Is this a house? No, it is an egg!”')],
    [S('جَاءَ طَائِرٌ أَسْوَد، كَبِيرٌ مِثْلَ اللَّيْل.', 'Un oiseau noir arriva, grand comme la nuit.', 'A black bird came, as big as the night.'),
     S('هٰذَا الطَّائِرُ اِسْمُهُ الرُّخّ.', 'Cet oiseau s’appelle le Rukh.', 'This bird is called the Rukh.'),
     S('ذَهَبَ سِنْدِبَادُ مَعَ الطَّائِرِ فَوْقَ البَحْر.', 'Sindbad partit avec l’oiseau au-dessus de la mer.', 'Sinbad went off with the bird over the sea.')],
  ], [W('وَحِيد', 'seul', 'alone'), W('قُبَّة', 'coupole', 'dome'), W('بَيْضَة', 'œuf', 'egg'), W('طَائِر', 'oiseau', 'bird'), W('مِثْلَ', 'comme', 'like'), W('فَوْقَ', 'au-dessus de', 'above')], [
    Q(('Que prend Sindbad pour une maison ?', 'What does Sinbad mistake for a house?'), [('Un œuf', 'An egg'), ('Un rocher', 'A rock'), ('Un bateau', 'A boat')]),
    Q(('De quelle couleur est l’oiseau ?', 'What colour is the bird?'), [('Noir', 'Black'), ('Blanc', 'White'), ('Bleu', 'Blue')])]),
  CH('sindibad-3', ('وَادِي المَاس', 'La vallée des diamants', 'The valley of diamonds'), [
    [S('الطَّائِرُ فِي وَادٍ كَبِيرٍ الآن.', 'L’oiseau est à présent dans une grande vallée.', 'The bird is now in a big valley.'),
     S('فِي الوَادِي مَاسٌ كَثِير!', 'Dans la vallée, il y a beaucoup de diamants !', 'In the valley there are many diamonds!'),
     S('أَخَذَ سِنْدِبَادُ المَاسَ فِي حَقِيبَتِه.', 'Sindbad prit les diamants dans son sac.', 'Sinbad took the diamonds in his bag.')],
    [S('جَاءَ الرُّخُّ مَرَّةً ثَانِيَة.', 'Le Rukh revint une seconde fois.', 'The Rukh came a second time.'),
     S('عَادَ سِنْدِبَادُ إِلَى بَغْدَاد، وَعِنْدَهُ مَالٌ كَثِير.', 'Sindbad rentra à Bagdad avec une grande fortune.', 'Sinbad returned to Baghdad with great wealth.'),
     S('قَالَ لِأُسْرَتِه: «البَيْتُ جَمِيل... لٰكِنْ أَيْنَ البَحْر؟»', 'Il dit à sa famille : « La maison est belle… mais où est la mer ? »', 'He said to his family: “The house is beautiful… but where is the sea?”')],
  ], [W('وَادٍ', 'vallée', 'valley'), W('مَاس', 'diamants', 'diamonds'), W('أَخَذَ', 'il a pris', 'he took'), W('جَاءَ', 'il est venu', 'he came'), W('عَادَ', 'il est rentré', 'he returned'), W('لٰكِنْ', 'mais', 'but')], [
    Q(('Que trouve Sindbad dans la vallée ?', 'What does Sinbad find in the valley?'), [('Des diamants', 'Diamonds'), ('Des dattes', 'Dates'), ('Des livres', 'Books')]),
    Q(('Que cherche-t-il une fois rentré ?', 'What does he look for once he is back?'), [('La mer', 'The sea'), ('Son sac', 'His bag'), ('Le roi', 'The king')])]),
])

# ═════════════════════════ Ali Baba ═════════════════════════
ALIBABA = STORY('ali-baba', 'ع', '#A8642A', ('عَلِي بَابَا', 'Ali Baba et les quarante voleurs', 'Ali Baba and the Forty Thieves'),
  ('Un bûcheron pauvre entend la formule qui ouvre une caverne pleine d’or. Morgiane, elle, a l’œil sur tout.', 'A poor woodcutter overhears the words that open a cave full of gold. Morgiana, meanwhile, keeps an eye on everything.'), [
  CH('ali-baba-1', ('اِفْتَحْ يَا سِمْسِم!', 'Sésame, ouvre-toi !', 'Open, Sesame!'), [
    [S('عَلِي بَابَا رَجُلٌ فَقِير.', 'Ali Baba est un homme pauvre.', 'Ali Baba is a poor man.'),
     S('يَذْهَبُ كُلَّ يَوْمٍ إِلَى الجَبَل.', 'Il va chaque jour à la montagne.', 'He goes to the mountain every day.'),
     S('أَمْسِ شَاهَدَ أَرْبَعِينَ لِصًّا أَمَامَ بَابٍ كَبِير.', 'Hier, il a vu quarante voleurs devant une grande porte.', 'Yesterday he saw forty thieves in front of a big door.')],
    [S('قَالَ لِصّ: «اِفْتَحْ يَا سِمْسِم!»', 'Un voleur dit : « Sésame, ouvre-toi ! »', 'One thief said: “Open, Sesame!”'),
     S('اِنْفَتَحَ البَاب، وَدَخَلَ اللُّصُوص.', 'La porte s’ouvrit et les voleurs entrèrent.', 'The door opened and the thieves went in.'),
     S('قَالَ عَلِي بَابَا: «الآنَ أَعْرِفُ الكَلِمَة!»', 'Ali Baba dit : « Maintenant, je connais le mot ! »', 'Ali Baba said: “Now I know the word!”')],
  ], [W('رَجُل', 'homme', 'man'), W('فَقِير', 'pauvre', 'poor'), W('جَبَل', 'montagne', 'mountain'), W('لِصّ', 'voleur', 'thief'), W('اِفْتَحْ', 'ouvre !', 'open!'), W('كَلِمَة', 'mot', 'word')], [
    Q(('Combien y a-t-il de voleurs ?', 'How many thieves are there?'), [('Quarante', 'Forty'), ('Quatre', 'Four'), ('Quatorze', 'Fourteen')]),
    Q(('Que fait la formule du voleur ?', 'What do the thief’s words do?'), [('Elle ouvre la porte', 'They open the door'), ('Elle allume un feu', 'They light a fire'), ('Elle appelle un génie', 'They call a genie')])]),
  CH('ali-baba-2', ('الذَّهَب', 'L’or', 'The gold'), [
    [S('ذَهَبَ اللُّصُوص، وَدَخَلَ عَلِي بَابَا.', 'Les voleurs partirent, et Ali Baba entra.', 'The thieves left, and Ali Baba went in.'),
     S('هُنَا ذَهَبٌ كَثِير، وَهُنَاكَ أَقْمِشَةٌ حَمْرَاء.', 'Ici, beaucoup d’or, et là des étoffes rouges.', 'Here is a lot of gold, and there are red fabrics.'),
     S('أَخَذَ الذَّهَبَ إِلَى البَيْت.', 'Il emporta l’or à la maison.', 'He took the gold home.')],
    [S('قَالَ لِزَوْجَتِه: «هٰذَا سِرّ!»', 'Il dit à sa femme : « C’est un secret ! »', 'He said to his wife: “This is a secret!”'),
     S('لٰكِنَّ أَخَاهُ قَاسِمًا سَمِعَ السِّرّ.', 'Mais son frère Cassim entendit le secret.', 'But his brother Cassim heard the secret.'),
     S('ذَهَبَ قَاسِمٌ إِلَى الجَبَل، وَنَسِيَ الكَلِمَة!', 'Cassim alla à la montagne… et oublia le mot !', 'Cassim went to the mountain… and forgot the word!')],
  ], [W('ذَهَب', 'or', 'gold'), W('أَقْمِشَة', 'étoffes', 'fabrics'), W('سِرّ', 'secret', 'secret'), W('دَخَلَ', 'il est entré', 'he went in'), W('نَسِيَ', 'il a oublié', 'he forgot'), W('هُنَاكَ', 'là-bas', 'over there')], [
    Q(('Qu’est-ce qu’Ali Baba rapporte chez lui ?', 'What does Ali Baba bring home?'), [('De l’or', 'Gold'), ('Du pain', 'Bread'), ('Un livre', 'A book')]),
    Q(('Qu’arrive-t-il à Cassim ?', 'What happens to Cassim?'), [('Il oublie le mot', 'He forgets the word'), ('Il perd son sac', 'He loses his bag'), ('Il trouve un trésor plus grand', 'He finds a bigger treasure')])]),
  CH('ali-baba-3', ('مُرْجَانَةُ الذَّكِيَّة', 'Morgiane la maligne', 'Clever Morgiana'), [
    [S('فِي بَيْتِ عَلِي بَابَا بِنْتٌ ذَكِيَّة، اِسْمُهَا مُرْجَانَة.', 'Dans la maison d’Ali Baba vit une jeune fille intelligente nommée Morgiane.', 'In Ali Baba’s house lives a clever girl named Morgiana.'),
     S('جَاءَ لِصٌّ وَكَتَبَ عَلَامَةً عَلَى البَاب.', 'Un voleur vint et traça un signe sur la porte.', 'A thief came and drew a mark on the door.'),
     S('كَتَبَتْ مُرْجَانَةُ العَلَامَةَ عَلَى كُلِّ الأَبْوَاب!', 'Morgiane traça le même signe sur toutes les portes !', 'Morgiana drew the mark on all the doors!')],
    [S('فِي اللَّيْلِ قَالَ اللُّصُوص: «أَيْنَ البَيْت؟»', 'La nuit, les voleurs dirent : « Où est la maison ? »', 'At night the thieves said: “Where is the house?”'),
     S('هٰذَا البَابُ مِثْلُ ذٰلِكَ البَاب.', 'Cette porte-ci est comme cette porte-là.', 'This door is like that door.'),
     S('قَالَ عَلِي بَابَا: «شُكْرًا يَا مُرْجَانَة! أَنْتِ الآنَ مِنْ أُسْرَتِي.»', 'Ali Baba dit : « Merci, Morgiane ! Tu es désormais de ma famille. »', 'Ali Baba said: “Thank you, Morgiana! You are now part of my family.”')],
  ], [W('عَلَامَة', 'signe, marque', 'mark'), W('كَتَبَ', 'il a écrit', 'he wrote'), W('كُلّ', 'tout, chaque', 'all, every'), W('أَبْوَاب', 'portes', 'doors'), W('ذٰلِكَ', 'ce… -là', 'that'), W('أُسْرَة', 'famille', 'family')], [
    Q(('Que fait Morgiane ?', 'What does Morgiana do?'), [('Elle marque toutes les portes', 'She marks all the doors'), ('Elle ferme la caverne', 'She closes the cave'), ('Elle appelle le roi', 'She calls the king')]),
    Q(('Pourquoi les voleurs ne trouvent-ils pas la maison ?', 'Why can’t the thieves find the house?'), [('Toutes les portes se ressemblent', 'All the doors look alike'), ('La maison a disparu', 'The house has disappeared'), ('Ils ont perdu leur clé', 'They have lost their key')])]),
])

# ═════════════════════════ Aladin ═════════════════════════
ALADDIN = STORY('ala-ad-din', 'م', '#7A3F8F', ('عَلَاءُ الدِّين', 'Aladin et la lampe', 'Aladdin and the Lamp'),
  ('Une vieille lampe, un génie pressé d’obéir et une princesse : Aladin apprend ce qui compte vraiment.', 'An old lamp, a genie eager to obey and a princess: Aladdin learns what really matters.'), [
  CH('ala-ad-din-1', ('المِصْبَاحُ القَدِيم', 'La vieille lampe', 'The old lamp'), [
    [S('عَلَاءُ الدِّينِ وَلَدٌ فَقِير، يَسْكُنُ مَعَ أُمِّه.', 'Aladin est un garçon pauvre qui habite avec sa mère.', 'Aladdin is a poor boy who lives with his mother.'),
     S('جَاءَ رَجُلٌ غَرِيبٌ وَقَالَ: «أَنَا عَمُّكَ!»', 'Un homme étrange vint et dit : « Je suis ton oncle ! »', 'A strange man came and said: “I am your uncle!”'),
     S('«أُرِيدُ المِصْبَاحَ مِنْ هٰذَا الكَهْف.»', '« Je veux la lampe qui est dans cette grotte. »', '“I want the lamp from this cave.”')],
    [S('دَخَلَ عَلَاءُ الدِّينِ الكَهْف، وَوَجَدَ المِصْبَاح.', 'Aladin entra dans la grotte et trouva la lampe.', 'Aladdin entered the cave and found the lamp.'),
     S('لٰكِنَّ الرَّجُلَ لَيْسَ عَمَّه.', 'Mais l’homme n’est pas son oncle.', 'But the man is not his uncle.'),
     S('عَادَ الوَلَدُ إِلَى أُمِّهِ وَالمِصْبَاحُ مَعَه.', 'Le garçon rentra chez sa mère avec la lampe.', 'The boy went back to his mother with the lamp.')],
  ], [W('مِصْبَاح', 'lampe', 'lamp'), W('غَرِيب', 'étrange ; étranger', 'strange; stranger'), W('عَمّ', 'oncle (paternel)', 'uncle (father’s side)'), W('كَهْف', 'grotte', 'cave'), W('وَجَدَ', 'il a trouvé', 'he found'), W('لَيْسَ', 'il n’est pas', 'he is not')], [
    Q(('Que veut l’homme étrange ?', 'What does the strange man want?'), [('La lampe', 'The lamp'), ('De l’eau', 'Water'), ('Un ami', 'A friend')]),
    Q(('L’homme est-il vraiment son oncle ?', 'Is the man really his uncle?'), [('Non', 'No'), ('Oui', 'Yes'), ('C’est son père', 'He is his father')])]),
  CH('ala-ad-din-2', ('أَنَا خَادِمُ المِصْبَاح', 'Le serviteur de la lampe', 'The servant of the lamp'), [
    [S('المِصْبَاحُ قَدِيمٌ وَوَسِخ.', 'La lampe est vieille et sale.', 'The lamp is old and dirty.'),
     S('مَسَحَتِ الأُمُّ المِصْبَاحَ بِيَدِهَا...', 'La mère frotta la lampe de la main…', 'The mother rubbed the lamp with her hand…'),
     S('وَجَاءَ جِنِّيٌّ كَبِيرٌ أَزْرَق!', 'Et un grand génie bleu apparut !', 'And a big blue genie appeared!')],
    [S('قَالَ الجِنِّيّ: «أَنَا خَادِمُ المِصْبَاح. مَاذَا تُرِيد؟»', 'Le génie dit : « Je suis le serviteur de la lampe. Que veux-tu ? »', 'The genie said: “I am the servant of the lamp. What do you want?”'),
     S('قَالَ عَلَاءُ الدِّين: «أُرِيدُ خُبْزًا وَتَمْرًا، مِنْ فَضْلِكَ.»', 'Aladin répondit : « Je voudrais du pain et des dattes, s’il te plaît. »', 'Aladdin said: “I would like some bread and dates, please.”'),
     S('ضَحِكَ الجِنِّيّ: «هٰذَا سَهْلٌ جِدًّا!»', 'Le génie rit : « C’est très facile ! »', 'The genie laughed: “That is very easy!”')],
  ], [W('خَادِم', 'serviteur', 'servant'), W('وَسِخ', 'sale', 'dirty'), W('يَد', 'main', 'hand'), W('جِنِّيّ', 'génie', 'genie'), W('ضَحِكَ', 'il a ri', 'he laughed'), W('سَهْل', 'facile', 'easy')], [
    Q(('Qui frotte la lampe ?', 'Who rubs the lamp?'), [('La mère d’Aladin', 'Aladdin’s mother'), ('Le génie', 'The genie'), ('Le faux oncle', 'The false uncle')]),
    Q(('Que demande Aladin ?', 'What does Aladdin ask for?'), [('Du pain et des dattes', 'Bread and dates'), ('Un palais', 'A palace'), ('De l’or', 'Gold')])]),
  CH('ala-ad-din-3', ('الأَمِيرَةُ بَدْرُ البُدُور', 'La princesse Badr al-Boudour', 'Princess Badr al-Budur'), [
    [S('فِي السُّوقِ شَاهَدَ عَلَاءُ الدِّينِ الأَمِيرَة.', 'Au souk, Aladin vit la princesse.', 'At the souk, Aladdin saw the princess.'),
     S('اِسْمُهَا بَدْرُ البُدُور، وَهِيَ جَمِيلَةٌ مِثْلَ القَمَر.', 'Elle s’appelle Badr al-Boudour, et elle est belle comme la lune.', 'Her name is Badr al-Budur, and she is as beautiful as the moon.'),
     S('أَخَذَ الرَّجُلُ الغَرِيبُ المِصْبَاحَ وَالأَمِيرَة!', 'L’homme étrange s’empara de la lampe et de la princesse !', 'The strange man took the lamp and the princess!')],
    [S('ذَهَبَ عَلَاءُ الدِّينِ بِلَا جِنِّيٍّ وَبِلَا مَال.', 'Aladin partit sans génie et sans argent.', 'Aladdin set off without a genie and without money.'),
     S('وَجَدَ الأَمِيرَة، وَعَادَتْ مَعَهُ إِلَى المَدِينَة.', 'Il trouva la princesse, et elle rentra avec lui en ville.', 'He found the princess, and she came back to the city with him.'),
     S('قَالَتِ الأَمِيرَة: «المِصْبَاحُ جَمِيل، لٰكِنَّ قَلْبَكَ أَجْمَل.»', 'La princesse dit : « La lampe est belle, mais ton cœur l’est davantage. »', 'The princess said: “The lamp is beautiful, but your heart is more beautiful.”')],
  ], [W('أَمِيرَة', 'princesse', 'princess'), W('قَمَر', 'lune', 'moon'), W('بِلَا', 'sans', 'without'), W('عَادَتْ', 'elle est rentrée', 'she returned'), W('قَلْب', 'cœur', 'heart'), W('أَجْمَل', 'plus beau', 'more beautiful')], [
    Q(('Où Aladin voit-il la princesse ?', 'Where does Aladdin see the princess?'), [('Au souk', 'At the souk'), ('À l’école', 'At school'), ('Dans la grotte', 'In the cave')]),
    Q(('Qu’est-ce qui est plus beau que la lampe, selon la princesse ?', 'What is more beautiful than the lamp, according to the princess?'), [('Le cœur d’Aladin', 'Aladdin’s heart'), ('La lune', 'The moon'), ('Le palais', 'The palace')])]),
])

# ═════════════════════════ Juha ═════════════════════════
JUHA = STORY('juha', 'ح', '#4F7A3A', ('جُحَا وَالحِمَار', 'Juha et son âne', 'Juha and his donkey'),
  ('Le sage un peu fou dont on rit du Maroc à l’Irak, avec deux de ses plus célèbres mésaventures.', 'The wise fool who makes people laugh from Morocco to Iraq, in two of his best-known misadventures.'), [
  CH('juha-1', ('كَمْ حِمَارًا عِنْدِي؟', 'Combien ai-je d’ânes ?', 'How many donkeys do I have?'), [
    [S('جُحَا فِي السُّوق، وَعِنْدَهُ عَشَرَةُ حَمِير.', 'Juha est au souk, et il a dix ânes.', 'Juha is at the souk, and he has ten donkeys.'),
     S('رَكِبَ حِمَارًا وَذَهَبَ إِلَى البَيْت.', 'Il monta sur un âne et partit vers sa maison.', 'He got on a donkey and set off for home.'),
     S('فِي الطَّرِيقِ قَالَ: «وَاحِد، اِثْنَانِ، ثَلَاثَة... تِسْعَة! أَيْنَ الحِمَارُ العَاشِر؟»', 'En chemin, il dit : « Un, deux, trois… neuf ! Où est le dixième âne ? »', 'On the way he said: “One, two, three… nine! Where is the tenth donkey?”')],
    [S('نَزَلَ جُحَا وَقَالَ: «... تِسْعَة، عَشَرَة!»', 'Juha descendit et dit : « … neuf, dix ! »', 'Juha got down and said: “… nine, ten!”'),
     S('رَكِبَ الحِمَارَ مَرَّةً ثَانِيَة: «تِسْعَة!»', 'Il remonta sur l’âne : « Neuf ! »', 'He got on the donkey again: “Nine!”'),
     S('قَالَ جُحَا: «أَمْشِي وَعِنْدِي عَشَرَة. هٰذَا أَحْسَن!»', 'Juha dit : « Je marche, et j’en ai dix. C’est mieux ! »', 'Juha said: “I walk, and I have ten. That is better!”')],
  ], [W('حِمَار', 'âne', 'donkey'), W('حَمِير', 'ânes', 'donkeys'), W('رَكِبَ', 'il est monté (sur)', 'he rode'), W('طَرِيق', 'chemin', 'road'), W('نَزَلَ', 'il est descendu', 'he got down'), W('أَمْشِي', 'je marche', 'I walk')], [
    Q(('Pourquoi Juha ne compte-t-il que neuf ânes ?', 'Why does Juha count only nine donkeys?'), [('Il oublie celui sur lequel il est assis', 'He forgets the one he is sitting on'), ('Un voleur en a pris un', 'A thief took one'), ('Il en a vendu un', 'He sold one')]),
    Q(('Que décide-t-il ?', 'What does he decide?'), [('De marcher', 'To walk'), ('D’acheter un âne', 'To buy a donkey'), ('De courir', 'To run')])]),
  CH('juha-2', ('كَلَامُ النَّاس', 'Ce que disent les gens', 'What people say'), [
    [S('ذَهَبَ جُحَا إِلَى المَدِينَةِ مَعَ ابْنِهِ وَالحِمَار.', 'Juha alla en ville avec son fils et l’âne.', 'Juha went to the city with his son and the donkey.'),
     S('رَكِبَ جُحَا. قَالَ النَّاس: «الوَلَدُ الصَّغِيرُ يَمْشِي!»', 'Juha monta sur l’âne. Les gens dirent : « Le petit garçon marche ! »', 'Juha rode. People said: “The little boy is walking!”'),
     S('رَكِبَ الوَلَد. قَالَ النَّاس: «أَبُوهُ يَمْشِي!»', 'Le garçon monta. Les gens dirent : « Son père marche ! »', 'The boy rode. People said: “His father is walking!”')],
    [S('رَكِبَ جُحَا وَالوَلَد. قَالَ النَّاس: «الحِمَارُ حَزِين!»', 'Juha et le garçon montèrent. Les gens dirent : « L’âne est triste ! »', 'Juha and the boy rode. People said: “The donkey is sad!”'),
     S('مَشَى جُحَا وَالوَلَد. ضَحِكَ النَّاس: «عِنْدَهُمَا حِمَار!»', 'Juha et le garçon marchèrent. Les gens rirent : « Ils ont pourtant un âne ! »', 'Juha and the boy walked. People laughed: “But they have a donkey!”'),
     S('قَالَ جُحَا: «يَا ابْنِي، كَلَامُ النَّاسِ كَثِير.»', 'Juha dit : « Mon fils, les gens parlent beaucoup. »', 'Juha said: “My son, people talk a lot.”')],
  ], [W('كَلَام', 'paroles', 'talk, words'), W('يَمْشِي', 'il marche', 'he walks'), W('أَبُوهُ', 'son père', 'his father'), W('مَشَى', 'il a marché', 'he walked'), W('عِنْدَهُمَا', 'ils ont (tous deux)', 'they both have'), W('مَدِينَة', 'ville', 'city')], [
    Q(('Que font les gens à chaque fois ?', 'What do people do each time?'), [('Ils critiquent', 'They criticise'), ('Ils aident Juha', 'They help Juha'), ('Ils ne disent rien', 'They say nothing')]),
    Q(('Quelle est la leçon de Juha ?', 'What is Juha’s lesson?'), [('On ne peut pas plaire à tout le monde', 'You can’t please everyone'), ('Il faut acheter un cheval', 'You should buy a horse'), ('La ville est trop loin', 'The city is too far')])]),
])

AR_STORIES = [SHAHRAZAD, SINDIBAD, ALIBABA, ALADDIN, JUHA]
mix(AR_STORIES)
data = json.load(open(P, encoding='utf-8'))
data['stories'] = [s for s in data['stories'] if not s['level'].startswith('CIMA')] + AR_STORIES
data.setdefault('notices', {})['ar'] = {
  'fr': 'Contes des Mille et Une Nuits et anecdotes de Juha (domaine public), réécrits en arabe littéraire simple pour Koto Quest. Les voyelles brèves peuvent être masquées pour lire comme dans un vrai livre.',
  'en': 'Tales from the Thousand and One Nights and anecdotes of Juha (public domain), retold in simple literary Arabic for Koto Quest. Short vowels can be hidden to read as in a real book.'}
slugs = [c['slug'] for s in data['stories'] for c in s['chapters']]
assert len(slugs) == len(set(slugs)), 'slug de chapitre en double'
glyphs = [s['glyph'] for s in AR_STORIES]
assert len(glyphs) == len(set(glyphs))
for s in AR_STORIES:
    for c in s['chapters']: assert len(c['words']) >= 6, c['slug']
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Contes arabes :', len(AR_STORIES), 'contes,', sum(len(s['chapters']) for s in AR_STORIES), 'chapitres')
