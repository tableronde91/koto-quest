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
def STORY(slug, glyph, color, title, summary, chapters, level='CIMAA1'):
    ar, fr, en = title
    return {'slug': slug, 'glyph': glyph, 'level': level, 'color': color, 'title': {'jp': ar, 'fr': fr, 'en': en}, 'summary': {'fr': summary[0], 'en': summary[1]}, 'chapters': chapters}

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

# ─────────────────────────────── Niveau A2 : passé, futur, relatives, conseils ───────────────────────────────

# ═════════════════════════ Le pêcheur et l'Ifrit ═════════════════════════
SAYYAD = STORY('sayyad', 'ص', '#2F5E7A', ('الصَّيَّادُ وَالعِفْرِيت', 'Le pêcheur et l’Ifrit', 'The Fisherman and the Ifrit'),
  ('Un vieux pêcheur remonte un flacon scellé. Ce qui en sort veut sa mort… mais il est moins malin que lui.', 'An old fisherman pulls up a sealed flask. What comes out wants him dead… but is not as clever as he is.'), [
  CH('sayyad-1', ('الشَّبَكَةُ الثَّقِيلَة', 'Le filet lourd', 'The heavy net'), [
    [S('كَانَ هُنَاكَ صَيَّادٌ فَقِيرٌ يَسْكُنُ بِجَانِبِ البَحْر.', 'Il était un pauvre pêcheur qui habitait au bord de la mer.', 'There was once a poor fisherman who lived by the sea.'),
     S('كَانَ يَذْهَبُ إِلَى البَحْرِ كُلَّ صَبَاح، وَلَا يَرْمِي شَبَكَتَهُ أَكْثَرَ مِنْ أَرْبَعِ مَرَّات.', 'Il allait à la mer chaque matin, et ne jetait jamais son filet plus de quatre fois.', 'He went to the sea every morning, and never cast his net more than four times.'),
     S('فِي ذٰلِكَ اليَوْمِ وَجَدَ فِي المَرَّةِ الأُولَى حِمَارًا مَيِّتًا، وَفِي الثَّانِيَةِ جَرَّةً قَدِيمَة.', 'Ce jour-là, il trouva la première fois un âne mort, et la deuxième une vieille jarre.', 'That day, the first time he found a dead donkey, and the second time an old jar.')],
    [S('فِي المَرَّةِ الثَّالِثَةِ لَمْ يَجِدْ شَيْئًا.', 'La troisième fois, il ne trouva rien.', 'The third time he found nothing.'),
     S('قَالَ الصَّيَّاد: «هٰذِهِ هِيَ المَرَّةُ الأَخِيرَة.»', 'Le pêcheur dit : « Voici la dernière fois. »', 'The fisherman said: “This is the last time.”'),
     S('كَانَتِ الشَّبَكَةُ ثَقِيلَة، وَكَانَ فِيهَا قُمْقُمٌ مِنْ نُحَاس!', 'Le filet était lourd, et il contenait un flacon de cuivre !', 'The net was heavy, and in it was a copper flask!')],
  ], [W('شَبَكَة', 'filet', 'net'), W('ثَقِيل', 'lourd', 'heavy'), W('يَرْمِي', 'il jette', 'he throws'), W('جَرَّة', 'jarre', 'jar'), W('الأَخِيرَة', 'la dernière', 'the last'), W('قُمْقُم', 'flacon au long col', 'long-necked flask'), W('نُحَاس', 'cuivre', 'copper')], [
    Q(('Combien de fois le pêcheur jette-t-il son filet, au plus ?', 'How many times does the fisherman cast his net, at most?'), [('Quatre', 'Four'), ('Trois', 'Three'), ('Dix', 'Ten')]),
    Q(('Que trouve-t-il la dernière fois ?', 'What does he find the last time?'), [('Un flacon de cuivre', 'A copper flask'), ('Une jarre', 'A jar'), ('Un gros poisson', 'A big fish')])]),
  CH('sayyad-2', ('غَضَبُ العِفْرِيت', 'La colère de l’Ifrit', 'The Ifrit’s anger'), [
    [S('فَتَحَ الصَّيَّادُ القُمْقُم، وَخَرَجَ مِنْهُ دُخَانٌ أَسْوَد.', 'Le pêcheur ouvrit le flacon, et il en sortit une fumée noire.', 'The fisherman opened the flask, and black smoke came out of it.'),
     S('ثُمَّ أَصْبَحَ الدُّخَانُ عِفْرِيتًا، رَأْسُهُ فِي السَّمَاءِ وَرِجْلَاهُ عَلَى الأَرْض.', 'Puis la fumée devint un Ifrit, la tête dans le ciel et les pieds sur la terre.', 'Then the smoke became an Ifrit, his head in the sky and his feet on the ground.'),
     S('قَالَ العِفْرِيت: «سَوْفَ أَقْتُلُكَ أَيُّهَا الصَّيَّاد!»', 'L’Ifrit dit : « Je vais te tuer, pêcheur ! »', 'The Ifrit said: “I am going to kill you, fisherman!”')],
    [S('سَأَلَ الصَّيَّاد: «لِمَاذَا؟ أَنَا الَّذِي سَاعَدَكَ!»', 'Le pêcheur demanda : « Pourquoi ? C’est moi qui t’ai aidé ! »', 'The fisherman asked: “Why? I am the one who helped you!”'),
     S('قَالَ: «اِنْتَظَرْتُ مِئَاتِ السِّنِين، وَلَمْ يَأْتِ أَحَد.»', 'Il répondit : « J’ai attendu des centaines d’années, et personne n’est venu. »', 'He said: “I waited hundreds of years, and nobody came.”'),
     S('«لِذٰلِكَ غَضِبْتُ، وَقُلْتُ: سَأَقْتُلُ الرَّجُلَ الَّذِي يَفْتَحُ القُمْقُم.»', '« Alors je me suis mis en colère et j’ai dit : je tuerai l’homme qui ouvrira le flacon. »', '“So I grew angry and said: I will kill the man who opens the flask.”')],
  ], [W('دُخَان', 'fumée', 'smoke'), W('أَصْبَحَ', 'il est devenu', 'he became'), W('الأَرْض', 'la terre, le sol', 'the ground, the earth'), W('أَقْتُلُ', 'je tue', 'I kill'), W('سَأَلَ', 'il a demandé', 'he asked'), W('مِئَات', 'des centaines', 'hundreds'), W('غَضِبْتُ', 'je me suis mis en colère', 'I grew angry')], [
    Q(('Que sort-il d’abord du flacon ?', 'What comes out of the flask first?'), [('De la fumée noire', 'Black smoke'), ('De l’eau', 'Water'), ('De l’or', 'Gold')]),
    Q(('Pourquoi l’Ifrit est-il en colère ?', 'Why is the Ifrit angry?'), [('Il a attendu trop longtemps', 'He waited too long'), ('Le pêcheur l’a insulté', 'The fisherman insulted him'), ('Il a perdu son anneau', 'He lost his ring')])]),
  CH('sayyad-3', ('حِيلَةُ الصَّيَّاد', 'La ruse du pêcheur', 'The fisherman’s trick'), [
    [S('فَكَّرَ الصَّيَّادُ قَلِيلًا، ثُمَّ ضَحِك.', 'Le pêcheur réfléchit un peu, puis se mit à rire.', 'The fisherman thought for a moment, then laughed.'),
     S('قَالَ: «أَنْتَ كَبِيرٌ جِدًّا، وَالقُمْقُمُ أَصْغَرُ مِنْ يَدِكَ.»', 'Il dit : « Tu es immense, et le flacon est plus petit que ta main. »', 'He said: “You are huge, and the flask is smaller than your hand.”'),
     S('«أَنَا لَا أُصَدِّقُ أَنَّكَ كُنْتَ فِيه!»', '« Je ne crois pas que tu étais dedans ! »', '“I don’t believe you were in it!”')],
    [S('غَضِبَ العِفْرِيتُ وَقَالَ: «اُنْظُرْ!» وَدَخَلَ فِي القُمْقُم.', 'L’Ifrit se fâcha et dit : « Regarde ! », puis il entra dans le flacon.', 'The Ifrit got angry and said: “Look!” and he went into the flask.'),
     S('أَغْلَقَ الصَّيَّادُ القُمْقُمَ بِسُرْعَة.', 'Le pêcheur referma vite le flacon.', 'The fisherman quickly closed the flask.'),
     S('قَالَ العِفْرِيتُ بِصَوْتٍ صَغِير: «اِفْتَحْ، مِنْ فَضْلِكَ... سَأَكُونُ لَطِيفًا!»', 'L’Ifrit dit d’une petite voix : « Ouvre, s’il te plaît… je serai gentil ! »', 'The Ifrit said in a small voice: “Open up, please… I will be nice!”')],
  ], [W('حِيلَة', 'ruse', 'trick'), W('فَكَّرَ', 'il a réfléchi', 'he thought'), W('أُصَدِّقُ', 'je crois', 'I believe'), W('اُنْظُرْ', 'regarde !', 'look!'), W('أَغْلَقَ', 'il a fermé', 'he closed'), W('بِسُرْعَة', 'vite', 'quickly'), W('صَوْت', 'voix, son', 'voice, sound')], [
    Q(('Qu’est-ce que le pêcheur prétend ne pas croire ?', 'What does the fisherman claim not to believe?'), [('Que l’Ifrit tenait dans le flacon', 'That the Ifrit fitted in the flask'), ('Que l’Ifrit sait voler', 'That the Ifrit can fly'), ('Que le flacon est en cuivre', 'That the flask is made of copper')]),
    Q(('Comment l’histoire se termine-t-elle ?', 'How does the story end?'), [('L’Ifrit est de nouveau enfermé', 'The Ifrit is locked up again'), ('Le pêcheur s’enfuit', 'The fisherman runs away'), ('L’Ifrit devient pêcheur', 'The Ifrit becomes a fisherman')])]),
], level='CIMAA2')

# ═════════════════════════ Le rêve du Caire ═════════════════════════
HULM = STORY('hulm', 'ق', '#A8742A', ('حُلْمُ القَاهِرَة', 'Le rêve du Caire', 'The dream of Cairo'),
  ('Un homme de Bagdad traverse le désert pour un trésor vu en rêve. Il était plus près qu’il ne le croyait.', 'A man from Baghdad crosses the desert for a treasure seen in a dream. It was closer than he thought.'), [
  CH('hulm-1', ('سَافِرْ إِلَى القَاهِرَة!', 'Pars pour Le Caire !', 'Travel to Cairo!'), [
    [S('كَانَ فِي بَغْدَادَ رَجُلٌ غَنِيّ، لٰكِنَّهُ فَقَدَ كُلَّ مَالِه.', 'Il y avait à Bagdad un homme riche, mais il perdit tout son argent.', 'There was a rich man in Baghdad, but he lost all his money.'),
     S('لَمْ يَبْقَ لَهُ إِلَّا بَيْتٌ قَدِيم، وَحَدِيقَةٌ فِيهَا نَافُورَةٌ وَشَجَرَة.', 'Il ne lui resta qu’une vieille maison et un jardin avec une fontaine et un arbre.', 'All he had left was an old house, and a garden with a fountain and a tree.'),
     S('فِي لَيْلَةٍ سَمِعَ صَوْتًا فِي حُلْمِه: «كَنْزُكَ فِي القَاهِرَة. سَافِرْ!»', 'Une nuit, il entendit une voix dans son rêve : « Ton trésor est au Caire. Pars ! »', 'One night he heard a voice in his dream: “Your treasure is in Cairo. Travel!”')],
    [S('سَافَرَ الرَّجُلُ أَيَّامًا كَثِيرَةً فِي الصَّحْرَاء.', 'L’homme voyagea bien des jours dans le désert.', 'The man travelled for many days in the desert.'),
     S('وَصَلَ إِلَى القَاهِرَةِ فِي اللَّيْل، وَكَانَ تَعْبَانَ وَجَوْعَان.', 'Il arriva au Caire de nuit, fatigué et affamé.', 'He arrived in Cairo at night, tired and hungry.'),
     S('نَامَ فِي مَسْجِد، وَفِي الصَّبَاحِ أَخَذَهُ الحُرَّاسُ إِلَى الوَالِي.', 'Il dormit dans une mosquée et, au matin, les gardes l’emmenèrent chez le Wali.', 'He slept in a mosque, and in the morning the guards took him to the Wali.')],
  ], [W('غَنِيّ', 'riche', 'rich'), W('فَقَدَ', 'il a perdu', 'he lost'), W('نَافُورَة', 'fontaine, jet d’eau', 'fountain'), W('كَنْز', 'trésor', 'treasure'), W('صَحْرَاء', 'désert', 'desert'), W('مَسْجِد', 'mosquée', 'mosque'), W('حُرَّاس', 'gardes', 'guards')], [
    Q(('Que reste-t-il à l’homme ?', 'What does the man have left?'), [('Une maison et un jardin', 'A house and a garden'), ('Un bateau', 'A boat'), ('Un chameau', 'A camel')]),
    Q(('Pourquoi part-il au Caire ?', 'Why does he go to Cairo?'), [('À cause d’un rêve', 'Because of a dream'), ('Pour son travail', 'For his work'), ('Pour voir son frère', 'To see his brother')])]),
  CH('hulm-2', ('الحُلْمُ الثَّانِي', 'Le second rêve', 'The second dream'), [
    [S('سَأَلَهُ الوَالِي: «لِمَاذَا جِئْتَ إِلَى القَاهِرَة؟»', 'Le Wali lui demanda : « Pourquoi es-tu venu au Caire ? »', 'The Wali asked him: “Why did you come to Cairo?”'),
     S('حَكَى الرَّجُلُ حُلْمَه، وَضَحِكَ الوَالِي كَثِيرًا.', 'L’homme raconta son rêve, et le Wali rit beaucoup.', 'The man told his dream, and the Wali laughed a lot.'),
     S('قَالَ: «أَنَا أَيْضًا حَلَمْتُ ثَلَاثَ مَرَّاتٍ بِكَنْزٍ فِي بَغْدَاد!»', 'Il dit : « Moi aussi, j’ai rêvé trois fois d’un trésor, à Bagdad ! »', 'He said: “I too dreamt three times of a treasure in Baghdad!”')],
    [S('«هُوَ تَحْتَ نَافُورَة، فِي حَدِيقَةِ بَيْتٍ قَدِيم. لٰكِنَّنِي لَسْتُ مَجْنُونًا، وَلَمْ أُسَافِرْ!»', '« Il est sous une fontaine, dans le jardin d’une vieille maison. Mais moi, je ne suis pas fou : je n’y suis pas allé ! »', '“It is under a fountain, in the garden of an old house. But I am not crazy, and I didn’t go!”'),
     S('عَرَفَ الرَّجُلُ بَيْتَه! شَكَرَ الوَالِي وَرَجَعَ إِلَى بَغْدَاد.', 'L’homme reconnut sa maison ! Il remercia le Wali et rentra à Bagdad.', 'The man recognised his own house! He thanked the Wali and went back to Baghdad.'),
     S('وَهُنَاكَ، تَحْتَ النَّافُورَة، وَجَدَ الكَنْزَ الَّذِي كَانَ يَنْتَظِرُه.', 'Et là, sous la fontaine, il trouva le trésor qui l’attendait.', 'And there, under the fountain, he found the treasure that was waiting for him.')],
  ], [W('جِئْتَ', 'tu es venu', 'you came'), W('حَكَى', 'il a raconté', 'he told'), W('حَلَمْتُ', 'j’ai rêvé', 'I dreamt'), W('مَجْنُون', 'fou', 'crazy'), W('عَرَفَ', 'il a su, reconnu', 'he knew, recognised'), W('شَكَرَ', 'il a remercié', 'he thanked')], [
    Q(('Pourquoi le Wali rit-il ?', 'Why does the Wali laugh?'), [('Il ne croit pas aux rêves', 'He doesn’t believe in dreams'), ('L’homme est mal habillé', 'The man is badly dressed'), ('Il a trouvé le trésor', 'He has found the treasure')]),
    Q(('Où est le trésor ?', 'Where is the treasure?'), [('Dans le jardin de l’homme', 'In the man’s garden'), ('Au Caire', 'In Cairo'), ('Dans le désert', 'In the desert')])]),
], level='CIMAA2')

# ═════════════════════════ Le dormeur éveillé ═════════════════════════
NAIM = STORY('naim', 'ن', '#5A3F8F', ('النَّائِمُ اليَقْظَان', 'Le dormeur éveillé', 'The Sleeper Awakened'),
  ('Abou al-Hassan voudrait être calife pour un seul jour. Le marchand assis à sa table n’est pas celui qu’il croit.', 'Abu al-Hasan would like to be caliph for just one day. The merchant at his table is not who he thinks.'), [
  CH('naim-1', ('ضَيْفٌ غَرِيب', 'Un étrange invité', 'A strange guest'), [
    [S('كَانَ أَبُو الحَسَنِ يَدْعُو كُلَّ مَسَاءٍ ضَيْفًا غَرِيبًا إِلَى بَيْتِه.', 'Chaque soir, Abou al-Hassan invitait un étranger chez lui.', 'Every evening, Abu al-Hasan invited a stranger to his home.'),
     S('كَانَ يَطْبُخُ لَهُ الأَرُزَّ وَاللَّحْم، وَيَتَكَلَّمُ مَعَهُ حَتَّى اللَّيْل.', 'Il lui préparait du riz et de la viande, et bavardait avec lui jusqu’à la nuit.', 'He cooked him rice and meat, and talked with him until night.'),
     S('فِي مَسَاءٍ جَاءَ الخَلِيفَةُ هَارُونُ الرَّشِيد، وَكَانَ يَلْبَسُ ثَوْبَ تَاجِر.', 'Un soir vint le calife Haroun al-Rachid, vêtu en marchand.', 'One evening the caliph Harun al-Rashid came, dressed as a merchant.')],
    [S('لَمْ يَعْرِفْهُ أَبُو الحَسَن، وَأَكَلَا مَعًا.', 'Abou al-Hassan ne le reconnut pas, et ils mangèrent ensemble.', 'Abu al-Hasan did not recognise him, and they ate together.'),
     S('سَأَلَهُ الضَّيْف: «مَا هُوَ حُلْمُكَ؟»', 'L’invité lui demanda : « Quel est ton rêve ? »', 'The guest asked him: “What is your dream?”'),
     S('قَالَ: «أُرِيدُ أَنْ أَكُونَ الخَلِيفَةَ لِيَوْمٍ وَاحِدٍ فَقَط!»', 'Il répondit : « Je voudrais être calife, un seul jour ! »', 'He said: “I want to be the caliph for just one day!”')],
  ], [W('يَدْعُو', 'il invite', 'he invites'), W('يَطْبُخُ', 'il cuisine', 'he cooks'), W('خَلِيفَة', 'calife', 'caliph'), W('ثَوْب', 'vêtement, habit', 'garment, robe'), W('تَاجِر', 'marchand', 'merchant'), W('فَقَطْ', 'seulement', 'only')], [
    Q(('Qui est vraiment l’invité ?', 'Who is the guest really?'), [('Le calife', 'The caliph'), ('Un marchand', 'A merchant'), ('Un cuisinier', 'A cook')]),
    Q(('Que souhaite Abou al-Hassan ?', 'What does Abu al-Hasan wish for?'), [('Être calife un jour', 'To be caliph for a day'), ('Voyager loin', 'To travel far'), ('Un grand palais', 'A big palace')])]),
  CH('naim-2', ('صَبَاحُ الخَلِيفَة', 'Le matin du calife', 'The caliph’s morning'), [
    [S('وَضَعَ الخَلِيفَةُ دَوَاءً لِلنَّوْمِ فِي كَأْسِ أَبِي الحَسَن.', 'Le calife versa un somnifère dans la coupe d’Abou al-Hassan.', 'The caliph put a sleeping potion in Abu al-Hasan’s cup.'),
     S('نَامَ أَبُو الحَسَن، وَحَمَلَهُ الخُدَّامُ إِلَى القَصْر.', 'Abou al-Hassan s’endormit, et les serviteurs le portèrent au palais.', 'Abu al-Hasan fell asleep, and the servants carried him to the palace.'),
     S('فِي الصَّبَاحِ اِسْتَيْقَظَ فِي سَرِيرٍ مِنْ ذَهَب.', 'Au matin, il se réveilla dans un lit d’or.', 'In the morning he woke up in a golden bed.')],
    [S('قَالَ لَهُ الوَزِير: «صَبَاحَ الخَيْرِ يَا مَوْلَايَ الخَلِيفَة!»', 'Le vizir lui dit : « Bonjour, mon seigneur le calife ! »', 'The vizier said to him: “Good morning, my lord caliph!”'),
     S('نَظَرَ أَبُو الحَسَنِ إِلَى يَدَيْه: «هَلْ أَنَا نَائِمٌ أَمْ يَقْظَان؟»', 'Abou al-Hassan regarda ses mains : « Est-ce que je dors ou suis-je éveillé ? »', 'Abu al-Hasan looked at his hands: “Am I asleep or awake?”'),
     S('وَقَالَ لِخَادِم: «عُضَّ أُذُنِي!» آه! لَمْ يَكُنْ نَائِمًا.', 'Et il dit à un serviteur : « Mords-moi l’oreille ! » Aïe ! Il ne dormait pas.', 'And he said to a servant: “Bite my ear!” Ouch! He was not asleep.')],
  ], [W('كَأْس', 'coupe, verre', 'cup, glass'), W('حَمَلَ', 'il a porté', 'he carried'), W('خُدَّام', 'serviteurs', 'servants'), W('مَوْلَايَ', 'mon seigneur', 'my lord'), W('نَائِم', 'endormi', 'asleep'), W('يَقْظَان', 'éveillé', 'awake'), W('نَظَرَ', 'il a regardé', 'he looked')], [
    Q(('Où Abou al-Hassan se réveille-t-il ?', 'Where does Abu al-Hasan wake up?'), [('Au palais', 'In the palace'), ('Chez lui', 'At home'), ('Au souk', 'At the souk')]),
    Q(('Comment vérifie-t-il qu’il ne rêve pas ?', 'How does he check he isn’t dreaming?'), [('On lui mord l’oreille', 'Someone bites his ear'), ('Il boit de l’eau froide', 'He drinks cold water'), ('Il compte ses doigts', 'He counts his fingers')])]),
  CH('naim-3', ('خَلِيفَةٌ لِيَوْمٍ وَاحِد', 'Calife d’un jour', 'Caliph for a day'), [
    [S('جَلَسَ أَبُو الحَسَنِ عَلَى العَرْش، وَجَاءَ النَّاسُ إِلَيْه.', 'Abou al-Hassan s’assit sur le trône, et les gens vinrent à lui.', 'Abu al-Hasan sat on the throne, and people came to him.'),
     S('أَعْطَى مَالًا لِلْفُقَرَاء، وَأَرْسَلَ مِئَةَ دِينَارٍ إِلَى أُمِّه!', 'Il donna de l’argent aux pauvres, et envoya cent dinars à sa mère !', 'He gave money to the poor, and sent a hundred dinars to his mother!'),
     S('كَانَ الخَلِيفَةُ وَرَاءَ السِّتَارَة، يُشَاهِدُهُ وَيَضْحَك.', 'Le calife, derrière le rideau, le regardait et riait.', 'The caliph was behind the curtain, watching him and laughing.')],
    [S('فِي اليَوْمِ التَّالِي اِسْتَيْقَظَ أَبُو الحَسَنِ فِي بَيْتِه.', 'Le lendemain, Abou al-Hassan se réveilla chez lui.', 'The next day, Abu al-Hasan woke up in his own home.'),
     S('قَالَ: «كَانَ حُلْمًا جَمِيلًا...» لٰكِنَّ أُمَّهُ قَالَتْ: «مِنْ أَيْنَ هٰذِهِ الدَّنَانِير؟»', 'Il dit : « C’était un beau rêve… » Mais sa mère demanda : « D’où viennent ces dinars ? »', 'He said: “It was a beautiful dream…” But his mother said: “Where do these dinars come from?”'),
     S('وَدَخَلَ هَارُونُ الرَّشِيدِ وَقَالَ: «أَنْتَ كَرِيم. سَتَكُونُ صَدِيقِي.»', 'Haroun al-Rachid entra et dit : « Tu es généreux. Tu seras mon ami. »', 'Harun al-Rashid came in and said: “You are generous. You will be my friend.”')],
  ], [W('جَلَسَ', 'il s’est assis', 'he sat down'), W('عَرْش', 'trône', 'throne'), W('أَعْطَى', 'il a donné', 'he gave'), W('فُقَرَاء', 'pauvres', 'poor people'), W('أَرْسَلَ', 'il a envoyé', 'he sent'), W('وَرَاءَ', 'derrière', 'behind'), W('سِتَارَة', 'rideau', 'curtain')], [
    Q(('Que fait Abou al-Hassan de son pouvoir ?', 'What does Abu al-Hasan do with his power?'), [('Il aide les pauvres et sa mère', 'He helps the poor and his mother'), ('Il achète un navire', 'He buys a ship'), ('Il dort toute la journée', 'He sleeps all day')]),
    Q(('Qu’est-ce qui prouve que ce n’était pas un rêve ?', 'What proves it wasn’t a dream?'), [('Les dinars de sa mère', 'His mother’s dinars'), ('Le lit d’or', 'The golden bed'), ('Un anneau magique', 'A magic ring')])]),
], level='CIMAA2')

# ═════════════════════════ Maarouf le savetier ═════════════════════════
MARUF = STORY('maruf', 'ك', '#8F4A2E', ('مَعْرُوفٌ الإِسْكَافِيّ', 'Maarouf le savetier', 'Maaruf the Cobbler'),
  ('Un savetier sans le sou se fait passer pour un riche marchand : sa caravane arrive demain. Ou après-demain.', 'A penniless cobbler passes himself off as a rich merchant: his caravan arrives tomorrow. Or the day after.'), [
  CH('maruf-1', ('أَيْنَ القَافِلَة؟', 'Où est la caravane ?', 'Where is the caravan?'), [
    [S('كَانَ مَعْرُوفٌ إِسْكَافِيًّا فَقِيرًا، سَافَرَ إِلَى مَدِينَةٍ بَعِيدَة.', 'Maarouf était un pauvre savetier qui partit pour une ville lointaine.', 'Maaruf was a poor cobbler who travelled to a faraway city.'),
     S('قَالَ لِلنَّاس: «أَنَا تَاجِرٌ غَنِيّ، وَسَتَصِلُ قَافِلَتِي غَدًا.»', 'Il dit aux gens : « Je suis un riche marchand, et ma caravane arrivera demain. »', 'He told people: “I am a rich merchant, and my caravan will arrive tomorrow.”'),
     S('أَخَذَ مِنْهُمُ المَال، وَأَعْطَاهُ لِلْفُقَرَاءِ لِأَنَّهُ كَانَ كَرِيمًا.', 'Il leur emprunta de l’argent et le donna aux pauvres, car il était généreux.', 'He took money from them and gave it to the poor, because he was generous.')],
    [S('سَمِعَ المَلِكُ عَنْهُ وَقَالَ: «سَيَتَزَوَّجُ هٰذَا الرَّجُلُ الأَمِيرَة!»', 'Le roi entendit parler de lui et dit : « Cet homme épousera la princesse ! »', 'The king heard about him and said: “This man will marry the princess!”'),
     S('لٰكِنَّ الوَزِيرَ لَمْ يُصَدِّقْه: «أَيْنَ القَافِلَة؟ أَظُنُّ أَنَّهُ كَاذِب.»', 'Mais le vizir ne le crut pas : « Où est la caravane ? Je pense que c’est un menteur. »', 'But the vizier did not believe him: “Where is the caravan? I think he is a liar.”'),
     S('قَالَ مَعْرُوف: «غَدًا... أَوْ بَعْدَ غَد!»', 'Maarouf répondit : « Demain… ou après-demain ! »', 'Maaruf said: “Tomorrow… or the day after!”')],
  ], [W('إِسْكَافِيّ', 'savetier, cordonnier', 'cobbler'), W('قَافِلَة', 'caravane', 'caravan'), W('أَعْطَاهُ', 'il l’a donné', 'he gave it'), W('يَتَزَوَّجُ', 'il épouse, se marie', 'he marries'), W('كَاذِب', 'menteur', 'liar'), W('بَعْدَ غَد', 'après-demain', 'the day after tomorrow')], [
    Q(('Que fait Maarouf de l’argent emprunté ?', 'What does Maaruf do with the money he borrows?'), [('Il le donne aux pauvres', 'He gives it to the poor'), ('Il le cache', 'He hides it'), ('Il achète des chaussures', 'He buys shoes')]),
    Q(('Que pense le vizir ?', 'What does the vizier think?'), [('Que Maarouf ment', 'That Maaruf is lying'), ('Que Maarouf est roi', 'That Maaruf is a king'), ('Que la caravane est arrivée', 'That the caravan has arrived')])]),
  CH('maruf-2', ('الخَاتَمُ العَجِيب', 'L’anneau merveilleux', 'The wonderful ring'), [
    [S('قَالَ مَعْرُوفٌ لِلْأَمِيرَة: «لَيْسَ عِنْدِي قَافِلَة. أَنَا إِسْكَافِيّ.»', 'Maarouf dit à la princesse : « Je n’ai pas de caravane. Je suis savetier. »', 'Maaruf said to the princess: “I have no caravan. I am a cobbler.”'),
     S('ضَحِكَتِ الأَمِيرَةُ وَقَالَتْ: «يَجِبُ أَنْ تَخْرُجَ مِنَ المَدِينَةِ هٰذِهِ اللَّيْلَة.»', 'La princesse rit et dit : « Il faut que tu quittes la ville cette nuit. »', 'The princess laughed and said: “You must leave the city tonight.”'),
     S('فِي الطَّرِيقِ سَاعَدَ مَعْرُوفٌ فَلَّاحًا، وَوَجَدَ خَاتَمًا قَدِيمًا تَحْتَ الأَرْض.', 'En chemin, Maarouf aida un paysan et trouva un vieil anneau sous la terre.', 'On the way, Maaruf helped a farmer and found an old ring under the ground.')],
    [S('مَسَحَ الخَاتَم، وَظَهَرَ جِنِّيّ: «مَاذَا تُرِيدُ يَا سَيِّدِي؟»', 'Il frotta l’anneau, et un génie apparut : « Que désires-tu, mon maître ? »', 'He rubbed the ring, and a genie appeared: “What do you want, my master?”'),
     S('قَالَ مَعْرُوف: «قَافِلَةً كَبِيرَة، مِنْ فَضْلِكَ!»', 'Maarouf dit : « Une grande caravane, s’il te plaît ! »', 'Maaruf said: “A big caravan, please!”'),
     S('وَفِي الصَّبَاحِ وَصَلَتِ القَافِلَة، وَلَمْ يَقُلِ الوَزِيرُ شَيْئًا.', 'Et au matin, la caravane arriva, et le vizir ne dit plus rien.', 'And in the morning the caravan arrived, and the vizier said nothing.')],
  ], [W('فَلَّاح', 'paysan', 'farmer'), W('خَاتَم', 'anneau, bague', 'ring'), W('مَسَحَ', 'il a frotté, essuyé', 'he rubbed, wiped'), W('ظَهَرَ', 'il est apparu', 'he appeared'), W('سَيِّدِي', 'mon maître, monsieur', 'my master, sir'), W('شَيْئًا', 'quelque chose ; rien (après une négation)', 'something; nothing (after a negative)')], [
    Q(('Comment réagit la princesse à la vérité ?', 'How does the princess react to the truth?'), [('Elle rit et l’aide', 'She laughs and helps him'), ('Elle appelle les gardes', 'She calls the guards'), ('Elle pleure', 'She cries')]),
    Q(('Que demande Maarouf au génie ?', 'What does Maaruf ask the genie for?'), [('Une caravane', 'A caravan'), ('Un palais', 'A palace'), ('Un cheval', 'A horse')])]),
], level='CIMAA2')

# ═════════════════════════ CIMA B1 : Ali Cogia et la jarre d'olives ═════════════════════════
KHAWAJA = STORY('khawaja', 'ز', '#5E7A2E', ('جَرَّةُ الزَّيْتُون', 'La jarre d’olives', 'The jar of olives'),
  ('Mille pièces d’or cachées sous des olives, un ami qui jure n’avoir rien vu, et un tribunal d’enfants plus malin que le vrai.', 'A thousand gold coins hidden under olives, a friend who swears he saw nothing, and a court of children cleverer than the real one.'), [
  CH('khawaja-1', ('سَفَرٌ طَوِيل', 'Un long voyage', 'A long journey'), [
    [S('كَانَ عَلِيٌّ تَاجِرًا يَعِيشُ وَحْدَهُ فِي بَغْدَاد.', 'Ali était un marchand qui vivait seul à Bagdad.', 'Ali was a merchant who lived alone in Baghdad.'),
     S('قَبْلَ أَنْ يُسَافِرَ إِلَى مَكَّة، بَاعَ بَيْتَهُ وَكُلَّ مَا فِيه.', 'Avant de partir pour La Mecque, il vendit sa maison et tout ce qu’elle contenait.', 'Before travelling to Mecca, he sold his house and everything in it.'),
     S('بَقِيَ مَعَهُ أَلْفُ دِينَار، فَوَضَعَهَا فِي جَرَّةٍ وَغَطَّاهَا بِالزَّيْتُون.', 'Il lui resta mille dinars : il les mit dans une jarre et les recouvrit d’olives.', 'He had a thousand dinars left, so he put them in a jar and covered them with olives.'),
     S('ثُمَّ أَخَذَ الجَرَّةَ إِلَى صَدِيقِهِ التَّاجِرِ حَسَن.', 'Puis il porta la jarre chez son ami, le marchand Hassan.', 'Then he took the jar to his friend, the merchant Hasan.')],
    [S('قَالَ لَهُ: «هٰذِهِ جَرَّةُ زَيْتُون. هَلْ تَحْفَظُهَا لِي حَتَّى أَعُودَ؟»', 'Il lui dit : « Voici une jarre d’olives. Me la garderais-tu jusqu’à mon retour ? »', 'He said to him: “This is a jar of olives. Will you keep it for me until I return?”'),
     S('أَجَابَ حَسَن: «ضَعْهَا حَيْثُ تُرِيد، وَسَتَجِدُهَا فِي مَكَانِهَا.»', 'Hassan répondit : « Mets-la où tu veux, tu la retrouveras à sa place. »', 'Hasan answered: “Put it wherever you like, and you will find it in its place.”'),
     S('سَافَرَ عَلِيٌّ مَعَ القَافِلَة، وَأَعْجَبَهُ السَّفَرُ كَثِيرًا.', 'Ali partit avec la caravane, et le voyage lui plut beaucoup.', 'Ali left with the caravan, and he enjoyed travelling very much.'),
     S('زَارَ القَاهِرَةَ وَدِمَشْقَ وَبِلَادَ الهِنْد، وَلَمْ يَعُدْ إِلَّا بَعْدَ سَبْعِ سَنَوَات.', 'Il visita Le Caire, Damas et l’Inde, et ne revint qu’au bout de sept ans.', 'He visited Cairo, Damascus and India, and only came back after seven years.')],
  ], [W('وَحْدَهُ', 'seul', 'alone'), W('بَقِيَ', 'il est resté', 'it remained'), W('غَطَّى', 'il a recouvert', 'he covered'), W('تَحْفَظُ', 'tu gardes', 'you keep'), W('حَتَّى', 'jusqu’à ce que', 'until'), W('أَجَابَ', 'il a répondu', 'he answered'), W('قَافِلَة', 'caravane', 'caravan')], [
    Q(('Que cache Ali sous les olives ?', 'What does Ali hide under the olives?'), [('Mille dinars', 'A thousand dinars'), ('Une clé', 'A key'), ('Une lettre', 'A letter')]),
    Q(('Combien de temps dure son absence ?', 'How long is he away?'), [('Sept ans', 'Seven years'), ('Sept mois', 'Seven months'), ('Deux ans', 'Two years')])]),
  CH('khawaja-2', ('زَيْتُونٌ جَدِيد', 'Des olives trop fraîches', 'Olives that are too fresh'), [
    [S('ذَاتَ مَسَاءٍ قَالَتْ زَوْجَةُ حَسَن: «لَمْ نَأْكُلْ زَيْتُونًا مُنْذُ زَمَن.»', 'Un soir, la femme de Hassan dit : « Voilà longtemps que nous n’avons pas mangé d’olives. »', 'One evening Hasan’s wife said: “We haven’t eaten olives for a long time.”'),
     S('تَذَكَّرَ حَسَنٌ الجَرَّة، فَقَالَتْ لَهُ: «لَا تَلْمَسْهَا، إِنَّهَا لَيْسَتْ لَنَا!»', 'Hassan se souvint de la jarre, et elle lui dit : « N’y touche pas, elle n’est pas à nous ! »', 'Hasan remembered the jar, and she told him: “Don’t touch it, it isn’t ours!”'),
     S('لٰكِنَّهُ فَتَحَهَا، فَوَجَدَ الزَّيْتُونَ فَاسِدًا، وَتَحْتَهُ ذَهَبٌ كَثِير.', 'Mais il l’ouvrit : les olives étaient gâtées et, dessous, il y avait beaucoup d’or.', 'But he opened it, and found the olives rotten, and under them a lot of gold.'),
     S('أَخَذَ الذَّهَب، وَاشْتَرَى زَيْتُونًا جَدِيدًا، وَمَلَأَ الجَرَّةَ مَرَّةً أُخْرَى.', 'Il prit l’or, acheta des olives fraîches et remplit de nouveau la jarre.', 'He took the gold, bought fresh olives and filled the jar again.')],
    [S('بَعْدَ شَهْرٍ عَادَ عَلِيٌّ وَأَخَذَ جَرَّتَه، لٰكِنَّهُ لَمْ يَجِدِ الدَّنَانِير.', 'Un mois plus tard, Ali revint et reprit sa jarre, mais il n’y trouva pas les dinars.', 'A month later Ali came back and took his jar, but he did not find the dinars.'),
     S('ذَهَبَ إِلَى صَدِيقِهِ غَاضِبًا، فَأَنْكَرَ حَسَنٌ كُلَّ شَيْء.', 'Il alla furieux chez son ami, et Hassan nia tout.', 'He went angrily to his friend, and Hasan denied everything.'),
     S('قَالَ: «أَعْطَيْتَنِي زَيْتُونًا، وَأَعَدْتُ إِلَيْكَ زَيْتُونًا. لَمْ تَقُلْ إِنَّ فِيهَا ذَهَبًا!»', 'Il dit : « Tu m’as donné des olives, je t’ai rendu des olives. Tu n’as jamais dit qu’il y avait de l’or ! »', 'He said: “You gave me olives, and I gave you back olives. You never said there was gold in it!”'),
     S('وَأَمَامَ القَاضِي لَمْ يَكُنْ مَعَ عَلِيٍّ شَاهِدٌ وَاحِد، فَخَسِرَ القَضِيَّة.', 'Et devant le juge, Ali n’avait pas un seul témoin : il perdit le procès.', 'And before the judge Ali had not a single witness, so he lost the case.')],
  ], [W('تَلْمَسُ', 'tu touches', 'you touch'), W('فَاسِد', 'gâté, avarié', 'rotten'), W('ذَهَب', 'or', 'gold'), W('مَلَأَ', 'il a rempli', 'he filled'), W('عَادَ', 'il est revenu', 'he returned'), W('غَاضِب', 'furieux', 'angry'), W('خَسِرَ', 'il a perdu', 'he lost'), W('قَضِيَّة', 'procès, affaire', 'case')], [
    Q(('Pourquoi Hassan achète-t-il des olives ?', 'Why does Hasan buy olives?'), [('Pour cacher son vol', 'To hide his theft'), ('Pour les vendre', 'To sell them'), ('Pour les offrir à Ali', 'To give them to Ali')]),
    Q(('Pourquoi Ali perd-il devant le juge ?', 'Why does Ali lose before the judge?'), [('Il n’a pas de témoin', 'He has no witness'), ('Il a menti', 'He lied'), ('Il est arrivé en retard', 'He arrived late')])]),
  CH('khawaja-3', ('مَحْكَمَةُ الأَطْفَال', 'Le tribunal des enfants', 'The children’s court'), [
    [S('كَانَ الخَلِيفَةُ هَارُونُ الرَّشِيدِ يَمْشِي لَيْلًا فِي المَدِينَة، فَسَمِعَ أَطْفَالًا يَلْعَبُون.', 'Le calife Haroun al-Rachid se promenait la nuit en ville, quand il entendit des enfants jouer.', 'The caliph Harun al-Rashid was walking in the city at night when he heard children playing.'),
     S('قَالَ وَلَدٌ مِنْهُمْ: «أَنَا القَاضِي! أَحْضِرُوا عَلِيًّا وَحَسَنًا وَالجَرَّة!»', 'L’un d’eux disait : « C’est moi le juge ! Amenez Ali, Hassan et la jarre ! »', 'One of them said: “I am the judge! Bring Ali, Hasan and the jar!”'),
     S('ثُمَّ سَأَل: «كَمْ سَنَةً يَبْقَى الزَّيْتُونُ طَازَجًا؟»', 'Puis il demanda : « Combien d’années les olives restent-elles fraîches ? »', 'Then he asked: “How many years do olives stay fresh?”'),
     S('أَجَابَ وَلَدٌ يَلْعَبُ دَوْرَ البَائِع: «ثَلَاثَ سَنَوَاتٍ عَلَى الأَكْثَر!»', 'Un garçon qui jouait le marchand répondit : « Trois ans au plus ! »', 'A boy playing the seller answered: “Three years at most!”')],
    [S('ضَحِكَ الخَلِيفَة، وَطَلَبَ مِنَ الوَلَدِ أَنْ يَأْتِيَ إِلَى القَصْرِ فِي الصَّبَاح.', 'Le calife rit et demanda au garçon de venir au palais le lendemain matin.', 'The caliph laughed, and asked the boy to come to the palace in the morning.'),
     S('ذَاقَ البَائِعُونَ الزَّيْتُونَ وَقَالُوا: «هٰذَا الزَّيْتُونُ مِنْ هٰذِهِ السَّنَة!»', 'Les vendeurs goûtèrent les olives et dirent : « Ces olives sont de cette année ! »', 'The sellers tasted the olives and said: “These olives are from this year!”'),
     S('قَالَ الوَلَد: «كَيْفَ ذٰلِكَ، وَالجَرَّةُ هُنَا مُنْذُ سَبْعِ سَنَوَات؟»', 'Le garçon dit : « Comment est-ce possible, si la jarre est là depuis sept ans ? »', 'The boy said: “How can that be, if the jar has been here for seven years?”'),
     S('اِعْتَرَفَ حَسَن، وَأَعَادَ الأَلْفَ دِينَارٍ إِلَى عَلِيّ.', 'Hassan avoua, et rendit les mille dinars à Ali.', 'Hasan confessed, and gave the thousand dinars back to Ali.')],
  ], [W('مَحْكَمَة', 'tribunal', 'court'), W('أَحْضِرُوا', 'amenez !', 'bring!'), W('يَبْقَى', 'il reste', 'it stays'), W('طَازَج', 'frais', 'fresh'), W('دَوْر', 'rôle', 'role'), W('عَلَى الأَكْثَر', 'au plus', 'at most'), W('ذَاقَ', 'il a goûté', 'he tasted')], [
    Q(('Quel détail trahit Hassan ?', 'What detail gives Hasan away?'), [('Les olives sont trop fraîches', 'The olives are too fresh'), ('La jarre est cassée', 'The jar is broken'), ('Il manque des olives', 'Some olives are missing')]),
    Q(('Qui résout l’affaire ?', 'Who solves the case?'), [('Un enfant', 'A child'), ('Le vieux juge', 'The old judge'), ('La femme de Hassan', 'Hasan’s wife')])]),
], level='CIMAB1')

# ═════════════════════════ L'oiseau qui parle ═════════════════════════
FARIZAD = STORY('farizad', 'ه', '#2E6F8F', ('الطَّائِرُ المُتَكَلِّم', 'L’oiseau qui parle', 'The talking bird'),
  ('Trois merveilles au sommet d’une montagne, et mille voix qui crient dans le dos. Qui se retourne devient pierre.', 'Three wonders at the top of a mountain, and a thousand voices shouting behind you. Whoever turns round becomes stone.'), [
  CH('farizad-1', ('ثَلَاثُ عَجَائِب', 'Trois merveilles', 'Three wonders'), [
    [S('كَانَتْ فَرِيزَادُ تَعِيشُ مَعَ أَخَوَيْهَا فِي بَيْتٍ جَمِيلٍ حَوْلَهُ حَدِيقَةٌ كَبِيرَة.', 'Farizade vivait avec ses deux frères dans une belle maison entourée d’un grand jardin.', 'Farizad lived with her two brothers in a beautiful house with a big garden around it.'),
     S('ذَاتَ يَوْمٍ زَارَتْهُمْ عَجُوزٌ وَقَالَتْ: «حَدِيقَتُكُمْ رَائِعَة، لٰكِنْ تَنْقُصُهَا ثَلَاثُ عَجَائِب.»', 'Un jour, une vieille femme leur rendit visite et dit : « Votre jardin est magnifique, mais il lui manque trois merveilles. »', 'One day an old woman visited them and said: “Your garden is wonderful, but it lacks three wonders.”'),
     S('«الطَّائِرُ الَّذِي يَتَكَلَّم، وَالشَّجَرَةُ الَّتِي تُغَنِّي، وَالمَاءُ الذَّهَبِيّ.»', '« L’oiseau qui parle, l’arbre qui chante et l’eau couleur d’or. »', '“The bird that talks, the tree that sings, and the water that is the colour of gold.”'),
     S('«كُلُّهَا عَلَى جَبَلٍ بَعِيد، يُحِيطُ بِهِ الخَطَر.»', '« Elles sont toutes sur une montagne lointaine, cernée de dangers. »', '“They are all on a distant mountain, surrounded by danger.”')],
    [S('قَرَّرَ الأَخُ الأَكْبَرُ أَنْ يَبْحَثَ عَنْهَا، وَأَعْطَى أُخْتَهُ سِكِّينًا.', 'Le frère aîné décida de partir à leur recherche, et donna un couteau à sa sœur.', 'The elder brother decided to look for them, and gave his sister a knife.'),
     S('قَالَ لَهَا: «إِذَا بَقِيَ السِّكِّينُ نَظِيفًا فَأَنَا بِخَيْر.»', 'Il lui dit : « Si le couteau reste propre, je vais bien. »', 'He told her: “If the knife stays clean, I am well.”'),
     S('«وَإِذَا رَأَيْتِ عَلَيْهِ دَمًا، فَاعْرِفِي أَنَّنِي فِي خَطَر.»', '« Et si tu y vois du sang, sache que je suis en danger. »', '“And if you see blood on it, know that I am in danger.”'),
     S('بَعْدَ عِشْرِينَ يَوْمًا ظَهَرَ الدَّمُ عَلَى السِّكِّين، فَسَافَرَ الأَخُ الثَّانِي، وَلَمْ يَعُدْ أَيْضًا.', 'Au bout de vingt jours, le sang apparut sur le couteau ; le second frère partit, et ne revint pas non plus.', 'After twenty days blood appeared on the knife; the second brother left, and did not come back either.')],
  ], [W('عَجَائِب', 'merveilles', 'wonders'), W('عَجُوز', 'vieille femme, vieillard', 'old person'), W('تَنْقُصُ', 'il manque', 'it lacks'), W('تُغَنِّي', 'elle chante', 'it sings'), W('سِكِّين', 'couteau', 'knife'), W('دَم', 'sang', 'blood'), W('ظَهَرَ', 'il est apparu', 'it appeared')], [
    Q(('Que manque-t-il au jardin, selon la vieille femme ?', 'What does the garden lack, according to the old woman?'), [('Trois merveilles', 'Three wonders'), ('Un jardinier', 'A gardener'), ('Une fontaine', 'A fountain')]),
    Q(('Que signifie le sang sur le couteau ?', 'What does the blood on the knife mean?'), [('Le frère est en danger', 'The brother is in danger'), ('Le frère a trouvé l’oiseau', 'The brother has found the bird'), ('Le frère rentre', 'The brother is coming home')])]),
  CH('farizad-2', ('الجَبَلُ وَالأَصْوَات', 'La montagne et les voix', 'The mountain and the voices'), [
    [S('لَبِسَتْ فَرِيزَادُ ثِيَابَ رَجُل، وَرَكِبَتْ حِصَانَهَا.', 'Farizade mit des vêtements d’homme et monta à cheval.', 'Farizad put on a man’s clothes and mounted her horse.'),
     S('عَلَى الطَّرِيقِ قَابَلَتْ شَيْخًا قَالَ لَهَا: «إِنَّ الجَبَلَ مَلِيءٌ بِالحِجَارَةِ السَّوْدَاء.»', 'En chemin, elle rencontra un vieux sage qui lui dit : « La montagne est couverte de pierres noires. »', 'On the way she met an old sage who told her: “The mountain is full of black stones.”'),
     S('«كَانَتْ هٰذِهِ الحِجَارَةُ رِجَالًا، ثُمَّ سَمِعُوا أَصْوَاتًا فَنَظَرُوا وَرَاءَهُمْ.»', '« Ces pierres étaient des hommes ; puis ils ont entendu des voix, et ont regardé en arrière. »', '“These stones were men; then they heard voices and looked back.”'),
     S('«إِذَا نَظَرْتِ وَرَاءَكِ فَسَتُصْبِحِينَ حَجَرًا مِثْلَهُمْ!»', '« Si tu regardes derrière toi, tu deviendras une pierre comme eux ! »', '“If you look behind you, you will become a stone like them!”')],
    [S('فَكَّرَتْ فَرِيزَادُ قَلِيلًا، ثُمَّ وَضَعَتْ قُطْنًا فِي أُذُنَيْهَا.', 'Farizade réfléchit un peu, puis se mit du coton dans les oreilles.', 'Farizad thought for a moment, then put cotton in her ears.'),
     S('بَدَأَتِ الأَصْوَاتُ تَصْرُخ: «قِفْ! إِلَى أَيْنَ؟ اِرْجِعْ يَا كَسْلَان!»', 'Les voix se mirent à crier : « Halte ! Où vas-tu ? Reviens, fainéant ! »', 'The voices began to shout: “Stop! Where are you going? Come back, lazy one!”'),
     S('لَمْ تَسْمَعْ فَرِيزَادُ شَيْئًا تَقْرِيبًا، وَاسْتَمَرَّتْ فِي الصُّعُود.', 'Farizade n’entendait presque rien, et continua de monter.', 'Farizad heard almost nothing, and kept climbing.'),
     S('وَفِي أَعْلَى الجَبَلِ وَجَدَتْ قَفَصًا، وَفِيهِ الطَّائِرُ المُتَكَلِّم.', 'Et tout en haut de la montagne, elle trouva une cage, et dedans l’oiseau qui parle.', 'And at the top of the mountain she found a cage, and in it the talking bird.')],
  ], [W('ثِيَاب', 'vêtements', 'clothes'), W('حِصَان', 'cheval', 'horse'), W('مَلِيء', 'plein', 'full'), W('وَرَاءَكِ', 'derrière toi', 'behind you'), W('قُطْن', 'coton', 'cotton'), W('تَصْرُخُ', 'elle crie', 'she shouts'), W('تَقْرِيبًا', 'presque', 'almost'), W('قَفَص', 'cage', 'cage')], [
    Q(('Que sont les pierres noires ?', 'What are the black stones?'), [('Des hommes changés en pierre', 'Men turned to stone'), ('Des œufs d’oiseau', 'Bird’s eggs'), ('Du charbon', 'Coal')]),
    Q(('Comment Farizade résiste-t-elle aux voix ?', 'How does Farizad resist the voices?'), [('Elle se bouche les oreilles', 'She plugs her ears'), ('Elle chante plus fort', 'She sings louder'), ('Elle ferme les yeux', 'She closes her eyes')])]),
  CH('farizad-3', ('الحَدِيقَةُ الكَامِلَة', 'Le jardin complet', 'The complete garden'), [
    [S('قَالَ الطَّائِر: «أَنْتِ أَشْجَعُ مِنْ كُلِّ الَّذِينَ جَاؤُوا قَبْلَكِ. مَاذَا تُرِيدِين؟»', 'L’oiseau dit : « Tu es plus courageuse que tous ceux qui sont venus avant toi. Que désires-tu ? »', 'The bird said: “You are braver than all those who came before you. What do you want?”'),
     S('سَأَلَتْهُ عَنِ المَاءِ الذَّهَبِيّ، فَأَخَذَتْ مِنْهُ زُجَاجَة.', 'Elle l’interrogea sur l’eau d’or, et en prit une bouteille.', 'She asked him about the golden water, and took a bottle of it.'),
     S('ثُمَّ قَطَعَتْ غُصْنًا صَغِيرًا مِنَ الشَّجَرَةِ الَّتِي تُغَنِّي.', 'Puis elle coupa un petit rameau de l’arbre qui chante.', 'Then she cut a small branch from the singing tree.'),
     S('قَالَتْ: «وَأَخَوَايَ؟» أَجَابَ الطَّائِر: «ضَعِي مِنَ المَاءِ عَلَى كُلِّ حَجَر.»', 'Elle dit : « Et mes deux frères ? » L’oiseau répondit : « Verse un peu d’eau sur chaque pierre. »', 'She said: “And my two brothers?” The bird answered: “Put some of the water on every stone.”')],
    [S('نَزَلَتْ فَرِيزَادُ مِنَ الجَبَل، وَكُلَّمَا لَمَسَ المَاءُ حَجَرًا أَصْبَحَ رَجُلًا.', 'Farizade descendit la montagne et, chaque fois que l’eau touchait une pierre, celle-ci devenait un homme.', 'Farizad came down the mountain, and whenever the water touched a stone, it became a man.'),
     S('عَانَقَهَا أَخَوَاهَا، وَشَكَرَهَا أُمَرَاءُ مِنْ بِلَادٍ كَثِيرَة.', 'Ses deux frères l’embrassèrent, et des princes de nombreux pays la remercièrent.', 'Her two brothers hugged her, and princes from many countries thanked her.'),
     S('زُرِعَ الغُصْنُ فِي الحَدِيقَة، فَأَصْبَحَ شَجَرَةً تُغَنِّي كُلَّ مَسَاء.', 'Le rameau fut planté dans le jardin, et devint un arbre qui chante chaque soir.', 'The branch was planted in the garden, and became a tree that sings every evening.'),
     S('وَيُقَالُ إِنَّ الطَّائِرَ مَا زَالَ هُنَاك، يَحْكِي القِصَصَ لِمَنْ لَا يَلْتَفِت.', 'Et l’on dit que l’oiseau s’y trouve encore, et qu’il raconte des histoires à ceux qui ne se retournent pas.', 'And they say the bird is still there, telling stories to those who don’t turn round.')],
  ], [W('أَشْجَع', 'plus courageux', 'braver'), W('زُجَاجَة', 'bouteille', 'bottle'), W('غُصْن', 'rameau, branche', 'branch'), W('قَطَعَ', 'il a coupé', 'he cut'), W('لَمَسَ', 'il a touché', 'he touched'), W('عَانَقَ', 'il a embrassé (dans ses bras)', 'he hugged'), W('زُرِعَ', 'il a été planté', 'it was planted')], [
    Q(('Comment Farizade délivre-t-elle ses frères ?', 'How does Farizad free her brothers?'), [('Avec l’eau d’or', 'With the golden water'), ('Avec une chanson', 'With a song'), ('Avec le couteau', 'With the knife')]),
    Q(('Que devient le rameau ?', 'What becomes of the branch?'), [('Un arbre qui chante', 'A singing tree'), ('Une flûte', 'A flute'), ('Une pierre', 'A stone')])]),
], level='CIMAB1')

# ═════════════════════════ Le lac aux quatre couleurs ═════════════════════════
BUHAYRA = STORY('buhayra', 'ل', '#3A4F8F', ('الأَسْمَاكُ المُلَوَّنَة', 'Les poissons de quatre couleurs', 'The fish of four colours'),
  ('Des poissons qui parlent dans la poêle, un lac que personne n’avait vu, et un prince à moitié de marbre.', 'Fish that talk in the frying pan, a lake no one had ever seen, and a prince who is half marble.'), [
  CH('buhayra-1', ('سَمَكٌ يَتَكَلَّم', 'Des poissons qui parlent', 'Talking fish'), [
    [S('أَحْضَرَ صَيَّادٌ إِلَى السُّلْطَانِ أَرْبَعَ سَمَكَات: بَيْضَاءَ وَحَمْرَاءَ وَزَرْقَاءَ وَصَفْرَاء.', 'Un pêcheur apporta au sultan quatre poissons : un blanc, un rouge, un bleu et un jaune.', 'A fisherman brought the sultan four fish: a white one, a red one, a blue one and a yellow one.'),
     S('أُعْجِبَ السُّلْطَانُ بِهَا، وَأَرْسَلَهَا إِلَى المَطْبَخ.', 'Le sultan les admira, et les envoya à la cuisine.', 'The sultan admired them, and sent them to the kitchen.'),
     S('وَضَعَتِ الطَّبَّاخَةُ السَّمَكَ فِي الزَّيْت، وَفَجْأَةً اِنْفَتَحَ الجِدَار!', 'La cuisinière mit les poissons dans l’huile et, soudain, le mur s’ouvrit !', 'The cook put the fish in the oil, and suddenly the wall opened!'),
     S('خَرَجَتْ مِنْهُ فَتَاةٌ جَمِيلَةٌ تَحْمِلُ عَصًا فِي يَدِهَا.', 'Il en sortit une belle jeune fille, une baguette à la main.', 'Out came a beautiful girl with a wand in her hand.')],
    [S('سَأَلَتِ الفَتَاة: «يَا سَمَك، هَلْ مَا زِلْتَ عَلَى وَعْدِكَ؟»', 'La jeune fille demanda : « Poissons, tenez-vous toujours votre promesse ? »', 'The girl asked: “O fish, are you still keeping your promise?”'),
     S('رَفَعَ السَّمَكُ رُؤُوسَهُ وَقَالَ: «نَعَمْ، نَعَمْ!»', 'Les poissons levèrent la tête et dirent : « Oui, oui ! »', 'The fish raised their heads and said: “Yes, yes!”'),
     S('ثُمَّ اخْتَفَتِ الفَتَاة، وَأُغْلِقَ الجِدَار، وَأَصْبَحَ السَّمَكُ أَسْوَدَ كَالفَحْم.', 'Puis la jeune fille disparut, le mur se referma, et les poissons devinrent noirs comme du charbon.', 'Then the girl disappeared, the wall closed, and the fish turned as black as coal.'),
     S('قَالَ السُّلْطَان: «وَرَاءَ هٰذَا السَّمَكِ سِرّ. أَيْنَ وَجَدْتَهُ يَا صَيَّاد؟»', 'Le sultan dit : « Il y a un secret derrière ces poissons. Où les as-tu trouvés, pêcheur ? »', 'The sultan said: “There is a secret behind these fish. Where did you find them, fisherman?”')],
  ], [W('أَحْضَرَ', 'il a apporté', 'he brought'), W('أُعْجِبَ', 'il a admiré', 'he admired'), W('اِنْفَتَحَ', 'il s’est ouvert', 'it opened'), W('عَصًا', 'bâton, baguette', 'stick, wand'), W('وَعْد', 'promesse', 'promise'), W('رَفَعَ', 'il a levé', 'he raised'), W('فَحْم', 'charbon', 'coal')], [
    Q(('Que font les poissons dans la poêle ?', 'What do the fish do in the pan?'), [('Ils répondent', 'They answer'), ('Ils sautent dehors', 'They jump out'), ('Ils chantent', 'They sing')]),
    Q(('Que veut savoir le sultan ?', 'What does the sultan want to know?'), [('D’où viennent les poissons', 'Where the fish come from'), ('Qui les a volés', 'Who stole them'), ('Combien ils coûtent', 'How much they cost')])]),
  CH('buhayra-2', ('الأَمِيرُ الحَجَرِيّ', 'Le prince de marbre', 'The marble prince'), [
    [S('وَصَلَ السُّلْطَانُ إِلَى بُحَيْرَةٍ بَيْنَ أَرْبَعَةِ جِبَال، لَمْ يَسْمَعْ عَنْهَا أَحَدٌ مِنْ قَبْل.', 'Le sultan arriva à un lac entre quatre montagnes, dont personne n’avait jamais entendu parler.', 'The sultan reached a lake between four mountains that no one had ever heard of.'),
     S('مَشَى وَحْدَهُ حَتَّى وَجَدَ قَصْرًا مِنَ الحَجَرِ الأَسْوَد.', 'Il marcha seul jusqu’à trouver un palais de pierre noire.', 'He walked alone until he found a palace of black stone.'),
     S('سَمِعَ صَوْتَ بُكَاء، فَدَخَلَ وَرَأَى أَمِيرًا جَالِسًا عَلَى كُرْسِيّ.', 'Il entendit pleurer, entra et vit un prince assis sur un siège.', 'He heard someone crying, went in and saw a prince sitting on a chair.'),
     S('قَالَ الأَمِير: «سَامِحْنِي، لَا أَسْتَطِيعُ أَنْ أَقِف.» وَكَانَ نِصْفُهُ مِنْ حَجَر!', 'Le prince dit : « Pardonne-moi, je ne peux pas me lever. » La moitié de son corps était de pierre !', 'The prince said: “Forgive me, I cannot stand up.” Half of him was made of stone!')],
    [S('«كَانَتْ هُنَا مَدِينَةٌ كَبِيرَة، وَكُنْتُ مَلِكَهَا.»', '« Il y avait ici une grande ville, et j’en étais le roi. »', '“There was a great city here, and I was its king.”'),
     S('«كَانَتْ زَوْجَتِي سَاحِرَة، وَعِنْدَمَا عَرَفْتُ سِرَّهَا غَضِبَتْ عَلَيَّ.»', '« Ma femme était magicienne et, quand j’ai découvert son secret, elle s’est mise en colère contre moi. »', '“My wife was an enchantress, and when I learned her secret she was furious with me.”'),
     S('«حَوَّلَتْنِي إِلَى حَجَر، وَحَوَّلَتِ المَدِينَةَ إِلَى بُحَيْرَةٍ وَالسُّكَّانَ إِلَى سَمَك.»', '« Elle m’a changé en pierre, la ville en lac et les habitants en poissons. »', '“She turned me to stone, the city into a lake and the people into fish.”'),
     S('سَأَلَ السُّلْطَان: «وَأَيْنَ هِيَ الآن؟ سَأُسَاعِدُكَ!»', 'Le sultan demanda : « Et où est-elle à présent ? Je vais t’aider ! »', 'The sultan asked: “And where is she now? I will help you!”')],
  ], [W('بُكَاء', 'pleurs', 'crying'), W('جَالِس', 'assis', 'sitting'), W('سَامِحْنِي', 'pardonne-moi', 'forgive me'), W('أَقِفُ', 'je me lève, je me tiens debout', 'I stand'), W('سَاحِرَة', 'magicienne', 'enchantress'), W('غَضِبَتْ', 'elle s’est mise en colère', 'she got angry'), W('سُكَّان', 'habitants', 'inhabitants')], [
    Q(('Pourquoi le prince reste-t-il assis ?', 'Why does the prince stay seated?'), [('Il est à moitié de pierre', 'He is half stone'), ('Il est impoli', 'He is rude'), ('Il est très vieux', 'He is very old')]),
    Q(('Qui sont les poissons ?', 'Who are the fish?'), [('Les habitants de la ville', 'The people of the city'), ('Les frères du prince', 'The prince’s brothers'), ('Des génies', 'Genies')])]),
  CH('buhayra-3', ('عَوْدَةُ المَدِينَة', 'Le retour de la ville', 'The city returns'), [
    [S('اِخْتَبَأَ السُّلْطَانُ فِي غُرْفَةٍ مُظْلِمَةٍ وَانْتَظَرَ السَّاحِرَة.', 'Le sultan se cacha dans une pièce obscure et attendit la magicienne.', 'The sultan hid in a dark room and waited for the enchantress.'),
     S('عِنْدَمَا دَخَلَتْ، قَالَ بِصَوْتٍ غَرِيب: «أَنَا مَلِكُ الجِنّ، وَلَا أَسْتَطِيعُ النَّوْم!»', 'Quand elle entra, il dit d’une voix étrange : « Je suis le roi des djinns, et je n’arrive pas à dormir ! »', 'When she came in, he said in a strange voice: “I am the king of the djinn, and I cannot sleep!”'),
     S('«بُكَاءُ الأَمِيرِ يُتْعِبُنِي، وَأَصْوَاتُ السَّمَكِ تَمْلَأُ أُذُنَيَّ.»', '« Les pleurs du prince me fatiguent, et les voix des poissons me remplissent les oreilles. »', '“The prince’s crying tires me, and the voices of the fish fill my ears.”'),
     S('خَافَتِ السَّاحِرَةُ وَقَالَتْ: «سَأُعِيدُ كُلَّ شَيْءٍ كَمَا كَانَ، يَا مَوْلَاي!»', 'La magicienne prit peur et dit : « Je vais tout remettre comme avant, mon seigneur ! »', 'The enchantress was afraid and said: “I will put everything back as it was, my lord!”')],
    [S('أَخَذَتْ كَأْسَ مَاءٍ وَقَالَتْ كَلِمَاتٍ سِرِّيَّة، فَوَقَفَ الأَمِيرُ عَلَى قَدَمَيْه.', 'Elle prit une coupe d’eau, prononça des mots secrets, et le prince se dressa sur ses pieds.', 'She took a cup of water and said some secret words, and the prince stood up on his feet.'),
     S('ثُمَّ رَمَتِ المَاءَ فِي البُحَيْرَة، فَعَادَتِ البُيُوتُ وَالأَسْوَاقُ وَالنَّاس.', 'Puis elle jeta l’eau dans le lac, et les maisons, les souks et les gens réapparurent.', 'Then she threw the water into the lake, and the houses, the markets and the people came back.'),
     S('عِنْدَئِذٍ خَرَجَ السُّلْطَان، فَعَرَفَتِ السَّاحِرَةُ الخُدْعَةَ وَاخْتَفَتْ إِلَى الأَبَد.', 'Alors le sultan sortit : la magicienne comprit la ruse et disparut à jamais.', 'Then the sultan came out; the enchantress understood the trick and disappeared for ever.'),
     S('وَأَصْبَحَ الصَّيَّادُ الفَقِيرُ أَغْنَى رَجُلٍ فِي البِلَاد، بِفَضْلِ أَرْبَعِ سَمَكَات.', 'Et le pauvre pêcheur devint l’homme le plus riche du pays, grâce à quatre poissons.', 'And the poor fisherman became the richest man in the land, thanks to four fish.')],
  ], [W('اِخْتَبَأَ', 'il s’est caché', 'he hid'), W('مُظْلِم', 'obscur', 'dark'), W('خَافَتْ', 'elle a eu peur', 'she was afraid'), W('كَمَا كَانَ', 'comme avant', 'as it was'), W('رَمَى', 'il a jeté', 'he threw'), W('عِنْدَئِذٍ', 'alors, à ce moment-là', 'then, at that moment'), W('إِلَى الأَبَد', 'à jamais', 'for ever')], [
    Q(('Comment le sultan trompe-t-il la magicienne ?', 'How does the sultan trick the enchantress?'), [('Il imite le roi des djinns', 'He pretends to be the king of the djinn'), ('Il se change en poisson', 'He turns into a fish'), ('Il lui offre un anneau', 'He gives her a ring')]),
    Q(('Qu’arrive-t-il au lac ?', 'What happens to the lake?'), [('Il redevient une ville', 'It becomes a city again'), ('Il gèle', 'It freezes'), ('Il se vide', 'It empties')])]),
], level='CIMAB1')

# ═════════════════════════ Le cuisinier de Damas ═════════════════════════
BADR = STORY('badr', 'ب', '#A83A4A', ('طَبَّاخُ دِمَشْق', 'Le cuisinier de Damas', 'The cook of Damascus'),
  ('Endormi au Caire, réveillé à Damas : Badr al-Din devient cuisinier. Dix ans après, un plat de grenades le trahit.', 'Asleep in Cairo, awake in Damascus: Badr al-Din becomes a cook. Ten years later, a pomegranate dish gives him away.'), [
  CH('badr-1', ('عَلَى بَابِ المَدِينَة', 'Aux portes de la ville', 'At the city gate'), [
    [S('نَامَ بَدْرُ الدِّينِ فِي القَاهِرَةِ لَيْلَةَ عُرْسِه، وَهُوَ أَسْعَدُ رَجُلٍ فِي العَالَم.', 'Badr al-Din s’endormit au Caire le soir de ses noces, l’homme le plus heureux du monde.', 'Badr al-Din fell asleep in Cairo on his wedding night, the happiest man in the world.'),
     S('لٰكِنَّ جِنِّيَّةً حَمَلَتْهُ فِي اللَّيْل، وَتَرَكَتْهُ أَمَامَ بَابِ دِمَشْق.', 'Mais une djinnia l’emporta dans la nuit et le laissa devant une porte de Damas.', 'But a djinn woman carried him off in the night and left him in front of a gate of Damascus.'),
     S('اِسْتَيْقَظَ فِي الصَّبَاح، وَحَوْلَهُ نَاسٌ يَضْحَكُون.', 'Il se réveilla au matin, entouré de gens qui riaient.', 'He woke up in the morning with people laughing all around him.'),
     S('قَالَ لَهُمْ: «كُنْتُ أَمْسِ فِي القَاهِرَة!» فَقَالُوا: «هٰذَا الرَّجُلُ مَجْنُون.»', 'Il leur dit : « Hier, j’étais au Caire ! » Et ils dirent : « Cet homme est fou. »', 'He told them: “Yesterday I was in Cairo!” And they said: “This man is mad.”')],
    [S('هَرَبَ مِنْهُمْ وَدَخَلَ مَطْعَمَ طَبَّاخٍ عَجُوز.', 'Il leur échappa et entra dans l’échoppe d’un vieux cuisinier.', 'He ran away from them and went into an old cook’s restaurant.'),
     S('حَكَى لَهُ قِصَّتَه، فَقَالَ الطَّبَّاخ: «لَا تُخْبِرْ أَحَدًا، وَابْقَ مَعِي.»', 'Il lui raconta son histoire, et le cuisinier dit : « N’en parle à personne, et reste avec moi. »', 'He told him his story, and the cook said: “Tell no one, and stay with me.”'),
     S('لَمْ يَكُنْ لِلطَّبَّاخِ أَوْلَاد، فَأَحَبَّهُ كَابْنِهِ وَعَلَّمَهُ كُلَّ أَسْرَارِ المِهْنَة.', 'Le cuisinier n’avait pas d’enfants : il l’aima comme son fils et lui apprit tous les secrets du métier.', 'The cook had no children, so he loved him like a son and taught him all the secrets of the trade.'),
     S('وَمَرَّتْ عَشْرُ سَنَوَات، وَأَصْبَحَ بَدْرُ الدِّينِ أَشْهَرَ طَبَّاخٍ فِي المَدِينَة.', 'Dix années passèrent, et Badr al-Din devint le cuisinier le plus célèbre de la ville.', 'Ten years went by, and Badr al-Din became the most famous cook in the city.')],
  ], [W('عُرْس', 'noces', 'wedding'), W('جِنِّيَّة', 'djinnia, fée', 'djinn woman, fairy'), W('حَوْلَ', 'autour de', 'around'), W('مَجْنُون', 'fou', 'mad'), W('هَرَبَ', 'il s’est enfui', 'he ran away'), W('اِبْقَ', 'reste !', 'stay!'), W('مِهْنَة', 'métier', 'trade, profession'), W('مَرَّ', 'il est passé', 'it passed')], [
    Q(('Pourquoi les gens se moquent-ils de lui ?', 'Why do people laugh at him?'), [('Il dit qu’il était au Caire la veille', 'He says he was in Cairo the day before'), ('Il ne sait pas cuisiner', 'He can’t cook'), ('Il a perdu ses chaussures', 'He has lost his shoes')]),
    Q(('Qui l’accueille à Damas ?', 'Who takes him in, in Damascus?'), [('Un vieux cuisinier', 'An old cook'), ('Un juge', 'A judge'), ('Un sultan', 'A sultan')])]),
  CH('badr-2', ('الوَلَدُ الغَرِيب', 'L’enfant inconnu', 'The unknown boy'), [
    [S('فِي القَاهِرَةِ كَبِرَ عَجِيب، اِبْنُ بَدْرِ الدِّين، وَلَمْ يَكُنْ يَعْرِفُ أَبَاه.', 'Au Caire grandissait Ajib, le fils de Badr al-Din, qui ne connaissait pas son père.', 'In Cairo, Badr al-Din’s son Ajib was growing up, not knowing his father.'),
     S('كَانَ الأَوْلَادُ يَسْأَلُونَهُ فِي المَدْرَسَة: «أَيْنَ أَبُوكَ؟» فَيَبْكِي.', 'À l’école, les enfants lui demandaient : « Où est ton père ? », et il pleurait.', 'At school the children used to ask him: “Where is your father?”, and he would cry.'),
     S('فَقَرَّرَ جَدُّهُ الوَزِيرُ أَنْ يُسَافِرَ مَعَهُ لِكَيْ يَبْحَثَا عَنْه.', 'Alors son grand-père, le vizir, décida de voyager avec lui pour le chercher.', 'So his grandfather, the vizier, decided to travel with him to look for him.'),
     S('وَعِنْدَمَا وَصَلُوا إِلَى دِمَشْق، دَخَلَ عَجِيبٌ مَطْعَمَ بَدْرِ الدِّين!', 'Et lorsqu’ils arrivèrent à Damas, Ajib entra dans l’échoppe de Badr al-Din !', 'And when they reached Damascus, Ajib went into Badr al-Din’s restaurant!')],
    [S('شَعَرَ الطَّبَّاخُ بِحُبٍّ كَبِيرٍ لِلْوَلَد، وَلَمْ يَعْرِفِ السَّبَب.', 'Le cuisinier sentit un grand amour pour l’enfant, sans savoir pourquoi.', 'The cook felt a great love for the boy, and did not know why.'),
     S('قَدَّمَ لَهُ طَبَقَ الرُّمَّانِ مَعَ اللَّوْزِ وَالسُّكَّر، وَرَفَضَ أَنْ يَأْخُذَ المَال.', 'Il lui servit le plat de grenades aux amandes et au sucre, et refusa d’être payé.', 'He served him the pomegranate dish with almonds and sugar, and refused to take any money.'),
     S('رَجَعَ عَجِيبٌ إِلَى جَدَّتِه، وَكَانَتْ قَدْ طَبَخَتْ نَفْسَ الطَّبَق.', 'Ajib retourna auprès de sa grand-mère, qui avait préparé le même plat.', 'Ajib went back to his grandmother, who had cooked the same dish.'),
     S('ذَاقَهُ وَقَالَ: «طَعْمُهُ جَيِّد، لٰكِنَّ طَبَّاخَ السُّوقِ يَصْنَعُهُ أَفْضَلَ مِنْكِ!»', 'Il goûta et dit : « C’est bon, mais le cuisinier du souk le fait mieux que toi ! »', 'He tasted it and said: “It’s good, but the cook in the market makes it better than you!”')],
  ], [W('يَبْكِي', 'il pleure', 'he cries'), W('شَعَرَ', 'il a ressenti', 'he felt'), W('قَدَّمَ', 'il a servi, présenté', 'he served'), W('لَوْز', 'amandes', 'almonds'), W('رَفَضَ', 'il a refusé', 'he refused'), W('طَبَق', 'plat, assiette', 'dish, plate'), W('يَصْنَعُ', 'il fait, fabrique', 'he makes')], [
    Q(('Pourquoi Ajib voyage-t-il ?', 'Why is Ajib travelling?'), [('Pour retrouver son père', 'To find his father'), ('Pour étudier', 'To study'), ('Pour vendre des grenades', 'To sell pomegranates')]),
    Q(('Que dit Ajib à sa grand-mère ?', 'What does Ajib tell his grandmother?'), [('Un autre cuisine mieux qu’elle', 'Someone else cooks better than she does'), ('Il n’a plus faim', 'He is no longer hungry'), ('Il a perdu l’argent', 'He has lost the money')])]),
  CH('badr-3', ('سِرُّ الطَّبَق', 'Le secret du plat', 'The secret of the dish'), [
    [S('غَضِبَتِ الجَدَّة: «هٰذَا مُسْتَحِيل! لَا يَعْرِفُ هٰذِهِ الوَصْفَةَ إِلَّا أَنَا وَابْنِي!»', 'La grand-mère se fâcha : « Impossible ! Seuls mon fils et moi connaissons cette recette ! »', 'The grandmother was angry: “Impossible! Only my son and I know this recipe!”'),
     S('ثُمَّ سَكَتَتْ لَحْظَة، وَقَالَتْ بِصَوْتٍ ضَعِيف: «اِبْنِي... اِشْتَرُوا لِي هٰذَا الطَّبَق!»', 'Puis elle se tut un instant et dit d’une voix faible : « Mon fils… Achetez-moi ce plat ! »', 'Then she fell silent for a moment and said in a weak voice: “My son… Buy me that dish!”'),
     S('ذَاقَتْهُ وَبَكَتْ مِنَ الفَرَح: «إِنَّهُ هُوَ! إِنَّهُ بَدْرُ الدِّين!»', 'Elle goûta et pleura de joie : « C’est lui ! C’est Badr al-Din ! »', 'She tasted it and cried with joy: “It’s him! It’s Badr al-Din!”'),
     S('أَرَادَ الوَزِيرُ أَنْ يَمْزَحَ قَلِيلًا، فَأَمَرَ الحُرَّاسَ بِأَنْ يُحْضِرُوا الطَّبَّاخ.', 'Le vizir voulut plaisanter un peu : il ordonna aux gardes d’amener le cuisinier.', 'The vizier wanted to joke a little, so he ordered the guards to bring the cook.')],
    [S('قَالَ لَهُ: «أَنْتَ مُتَّهَم! لَقَدْ نَسِيتَ الفُلْفُلَ فِي طَبَقِ الرُّمَّان!»', 'Il lui dit : « Tu es accusé ! Tu as oublié le poivre dans le plat de grenades ! »', 'He told him: “You stand accused! You forgot the pepper in the pomegranate dish!”'),
     S('سَافَرُوا بِهِ إِلَى القَاهِرَةِ وَهُوَ نَائِم، وَوَضَعُوهُ فِي غُرْفَةِ عُرْسِه.', 'On l’emmena au Caire endormi, et on le déposa dans la chambre de ses noces.', 'They took him to Cairo asleep, and put him in his wedding chamber.'),
     S('اِسْتَيْقَظَ وَرَأَى زَوْجَتَهُ وَثِيَابَهُ فِي مَكَانِهَا، فَقَال: «هَلْ كَانَتْ دِمَشْقُ حُلْمًا؟»', 'Il se réveilla, vit sa femme, et ses vêtements à leur place, et dit : « Damas n’était-elle qu’un rêve ? »', 'He woke up, saw his wife and his clothes in their place, and said: “Was Damascus a dream?”'),
     S('ضَحِكَتْ زَوْجَتُه، وَدَخَلَ عَجِيبٌ يَحْمِلُ طَبَقًا وَقَال: «أَبِي، هَلْ أَضَفْتَ الفُلْفُل؟»', 'Sa femme rit, et Ajib entra, un plat à la main : « Père, as-tu mis le poivre ? »', 'His wife laughed, and Ajib came in carrying a dish and said: “Father, did you add the pepper?”')],
  ], [W('سَكَتَ', 'il s’est tu', 'he fell silent'), W('لَحْظَة', 'instant', 'moment'), W('فَرَح', 'joie', 'joy'), W('يَمْزَحُ', 'il plaisante', 'he jokes'), W('أَمَرَ', 'il a ordonné', 'he ordered'), W('مُتَّهَم', 'accusé', 'accused'), W('فُلْفُل', 'poivre', 'pepper')], [
    Q(('Comment la grand-mère reconnaît-elle son fils ?', 'How does the grandmother recognise her son?'), [('Au goût du plat', 'By the taste of the dish'), ('À sa voix', 'By his voice'), ('À sa bague', 'By his ring')]),
    Q(('De quoi le vizir accuse-t-il le cuisinier, pour rire ?', 'What does the vizier jokingly accuse the cook of?'), [('D’avoir oublié le poivre', 'Forgetting the pepper'), ('D’avoir volé des amandes', 'Stealing almonds'), ('D’être en retard', 'Being late')])]),
], level='CIMAB1')

# ═════════════════════════ CIMA B2 : le cheval d'ébène ═════════════════════════
FARAS = STORY('faras', 'ف', '#4A3324', ('حِصَانُ الأَبَنُوس', 'Le cheval d’ébène', 'The ebony horse'),
  ('Une machine qui vole, un prince trop pressé et un inventeur vexé : avant de décoller, mieux vaut savoir comment on descend.', 'A flying machine, a prince in too much of a hurry and an offended inventor: before taking off, better find out how to come down.'), [
  CH('faras-1', ('ثَلَاثُ هَدَايَا', 'Trois cadeaux', 'Three gifts'), [
    [S('فِي يَوْمِ العِيدِ اسْتَقْبَلَ مَلِكُ فَارِسَ ثَلَاثَةَ حُكَمَاء، وَكَانَ كُلٌّ مِنْهُمْ قَدْ صَنَعَ آلَةً عَجِيبَة.', 'Le jour de la fête, le roi de Perse reçut trois sages, et chacun d’eux avait fabriqué une machine étonnante.', 'On the day of the feast the king of Persia received three sages, and each of them had made an amazing machine.'),
     S('كَانَ مَعَ الثَّالِثِ حِصَانٌ مِنْ خَشَبِ الأَبَنُوس، أَسْوَدُ كَاللَّيْل.', 'Le troisième apportait un cheval en bois d’ébène, noir comme la nuit.', 'The third had brought a horse of ebony wood, as black as night.'),
     S('قَالَ الحَكِيم: «مَنْ يَرْكَبْ هٰذَا الحِصَانَ يَصِلْ إِلَى أَيِّ بَلَدٍ فِي يَوْمٍ وَاحِد.»', 'Le sage dit : « Celui qui monte ce cheval arrive en un seul jour dans n’importe quel pays. »', 'The sage said: “Whoever rides this horse reaches any country in a single day.”'),
     S('وَطَلَبَ مُقَابِلَ ذٰلِكَ أَنْ يَتَزَوَّجَ ابْنَةَ المَلِك، وَلَمْ يَسْأَلْهَا أَحَدٌ عَنْ رَأْيِهَا.', 'Et il demanda en échange d’épouser la fille du roi, sans que personne demandât son avis à celle-ci.', 'And in return he asked to marry the king’s daughter, and nobody asked for her opinion.')],
    [S('غَضِبَ الأَمِيرُ مِنْ أَجْلِ أُخْتِه، وَقَالَ إِنَّهُ لَا يُصَدِّقُ كَلَامَ الحَكِيم.', 'Le prince se mit en colère pour sa sœur, et dit qu’il ne croyait pas les paroles du sage.', 'The prince was angry for his sister’s sake, and said he did not believe the sage’s words.'),
     S('ثُمَّ رَكِبَ الحِصَانَ وَضَغَطَ عَلَى زِرٍّ صَغِيرٍ تَحْتَ العُنُق.', 'Puis il monta sur le cheval et appuya sur un petit bouton, sous l’encolure.', 'Then he mounted the horse and pressed a small button under its neck.'),
     S('مَا إِنْ فَعَلَ ذٰلِكَ حَتَّى ارْتَفَعَ الحِصَانُ فَوْقَ القَصْر، وَاخْتَفَى بَيْنَ الغُيُوم.', 'À peine l’eut-il fait que le cheval s’éleva au-dessus du palais et disparut entre les nuages.', 'No sooner had he done so than the horse rose above the palace and vanished among the clouds.'),
     S('صَاحَ المَلِك: «كَيْفَ يَنْزِل؟» فَأَجَابَ الحَكِيم: «لَمْ يَسْأَلْنِي، يَا سَيِّدِي!»', 'Le roi s’écria : « Comment redescend-il ? » Et le sage répondit : « Il ne me l’a pas demandé, sire ! »', 'The king cried: “How does he come down?” And the sage answered: “He didn’t ask me, sire!”')],
  ], [W('حُكَمَاء', 'sages (pluriel)', 'sages'), W('أَبَنُوس', 'ébène', 'ebony'), W('مُقَابِل', 'en échange de', 'in return for'), W('يُصَدِّقُ', 'il croit (quelqu’un)', 'he believes'), W('ضَغَطَ', 'il a appuyé', 'he pressed'), W('عُنُق', 'cou, encolure', 'neck'), W('غُيُوم', 'nuages', 'clouds')], [
    Q(('Que réclame l’inventeur en échange du cheval ?', 'What does the inventor ask for in return for the horse?'), [('La main de la princesse', 'The princess’s hand'), ('Mille dinars', 'A thousand dinars'), ('Un palais', 'A palace')]),
    Q(('Qu’a oublié de demander le prince ?', 'What did the prince forget to ask?'), [('Comment redescendre', 'How to come down'), ('Le prix du cheval', 'The price of the horse'), ('Le nom du sage', 'The sage’s name')])]),
  CH('faras-2', ('فَوْقَ صَنْعَاء', 'Au-dessus de Sanaa', 'Above Sanaa'), [
    [S('ظَلَّ الأَمِيرُ يَبْحَثُ بِيَدَيْهِ حَتَّى وَجَدَ زِرًّا ثَانِيًا خَلْفَ الأُذُن.', 'Le prince tâtonna longtemps, jusqu’à ce qu’il trouve un second bouton derrière l’oreille.', 'The prince kept feeling around with his hands until he found a second button behind the ear.'),
     S('ضَغَطَ عَلَيْهِ بِهُدُوء، فَبَدَأَ الحِصَانُ يَنْزِلُ شَيْئًا فَشَيْئًا.', 'Il appuya dessus doucement, et le cheval se mit à descendre peu à peu.', 'He pressed it gently, and the horse began to come down little by little.'),
     S('كَانَتِ الشَّمْسُ قَدْ غَابَتْ عِنْدَمَا وَصَلَ إِلَى سَطْحِ قَصْرٍ فِي صَنْعَاء.', 'Le soleil s’était couché quand il arriva sur la terrasse d’un palais, à Sanaa.', 'The sun had set when he reached the roof of a palace in Sanaa.'),
     S('هُنَاكَ كَانَتِ الأَمِيرَةُ شَمْسُ النَّهَارِ تَقْرَأُ كِتَابًا عَنِ النُّجُوم.', 'Là, la princesse Chams al-Nahar lisait un livre sur les étoiles.', 'There, Princess Shams al-Nahar was reading a book about the stars.')],
    [S('سَأَلَتْهُ دُونَ أَنْ تَخَاف: «هَلْ أَنْتَ جِنِّيٌّ أَمْ إِنْسَان؟»', 'Elle lui demanda, sans avoir peur : « Es-tu un djinn ou un être humain ? »', 'She asked him, without being afraid: “Are you a djinn or a human being?”'),
     S('أَجَابَ مُبْتَسِمًا: «لَسْتُ سِوَى أَمِيرٍ لَا يَعْرِفُ كَيْفَ يَقُودُ حِصَانَه.»', 'Il répondit en souriant : « Je ne suis qu’un prince qui ne sait pas conduire son cheval. »', 'He answered with a smile: “I am only a prince who doesn’t know how to steer his horse.”'),
     S('تَكَلَّمَا طَوِيلًا، وَأَحَبَّ كُلٌّ مِنْهُمَا عَقْلَ الآخَر.', 'Ils parlèrent longtemps, et chacun aima l’esprit de l’autre.', 'They talked for a long time, and each loved the other’s mind.'),
     S('وَقَبْلَ الفَجْرِ قَالَتْ لَهُ: «أُرِيدُ أَنْ أَرَى النُّجُومَ مِنْ قَرِيب. خُذْنِي مَعَك!»', 'Et avant l’aube, elle lui dit : « Je veux voir les étoiles de près. Emmène-moi ! »', 'And before dawn she told him: “I want to see the stars up close. Take me with you!”')],
  ], [W('ظَلَّ', 'il a continué à, il est resté', 'he kept on'), W('خَلْفَ', 'derrière', 'behind'), W('شَيْئًا فَشَيْئًا', 'peu à peu', 'little by little'), W('سَطْح', 'toit, terrasse', 'roof'), W('إِنْسَان', 'être humain', 'human being'), W('يَقُودُ', 'il conduit', 'he drives'), W('عَقْل', 'esprit, raison', 'mind')], [
    Q(('Que fait la princesse quand le prince arrive ?', 'What is the princess doing when the prince arrives?'), [('Elle lit un livre d’astronomie', 'She is reading a book on astronomy'), ('Elle dort', 'She is asleep'), ('Elle joue du oud', 'She is playing the oud')]),
    Q(('Pourquoi veut-elle partir avec lui ?', 'Why does she want to leave with him?'), [('Pour voir les étoiles de près', 'To see the stars up close'), ('Pour fuir un djinn', 'To escape a djinn'), ('Pour acheter le cheval', 'To buy the horse')])]),
  CH('faras-3', ('طَبِيبٌ مُزَيَّف', 'Un faux médecin', 'A fake doctor'), [
    [S('عِنْدَمَا عَادَا إِلَى فَارِس، تَرَكَ الأَمِيرُ شَمْسَ النَّهَارِ فِي حَدِيقَةٍ وَذَهَبَ لِيُخْبِرَ أَبَاه.', 'Quand ils revinrent en Perse, le prince laissa Chams al-Nahar dans un jardin et alla prévenir son père.', 'When they returned to Persia, the prince left Shams al-Nahar in a garden and went to tell his father.'),
     S('لٰكِنَّ الحَكِيمَ الغَاضِبَ كَانَ يَنْتَظِرُ هٰذِهِ اللَّحْظَة، فَخَطَفَ الأَمِيرَةَ وَطَارَ بِهَا.', 'Mais le sage furieux attendait cet instant : il enleva la princesse et s’envola avec elle.', 'But the angry sage had been waiting for this moment: he kidnapped the princess and flew away with her.'),
     S('أَنْقَذَهَا مِنْهُ مَلِكٌ آخَر، إِلَّا أَنَّهُ أَرَادَ أَنْ يَتَزَوَّجَهَا هُوَ أَيْضًا.', 'Un autre roi la sauva, si ce n’est qu’il voulut, lui aussi, l’épouser.', 'Another king rescued her from him, except that he too wanted to marry her.'),
     S('فَتَظَاهَرَتْ بِالجُنُونِ حَتَّى لَا يَقْتَرِبَ مِنْهَا أَحَد.', 'Alors elle fit semblant d’être folle, pour que personne ne l’approche.', 'So she pretended to be mad, so that nobody would come near her.')],
    [S('بَعْدَ شُهُورٍ وَصَلَ إِلَى القَصْرِ طَبِيبٌ شَابّ، وَكَانَ هُوَ الأَمِير.', 'Des mois plus tard, un jeune médecin arriva au palais : c’était le prince.', 'Months later a young doctor arrived at the palace, and it was the prince.'),
     S('قَالَ لِلْمَلِك: «لَنْ تُشْفَى إِلَّا إِذَا رَكِبَتِ الحِصَانَ الَّذِي جَاءَتْ عَلَيْه.»', 'Il dit au roi : « Elle ne guérira que si elle remonte sur le cheval qui l’a amenée. »', 'He told the king: “She will only be cured if she rides the horse she came on.”'),
     S('وَضَعُوا الحِصَانَ فِي السَّاحَة، فَرَكِبَا مَعًا وَضَغَطَ الأَمِيرُ عَلَى الزِّرّ.', 'On mit le cheval sur la place ; ils montèrent ensemble, et le prince appuya sur le bouton.', 'They put the horse in the square; the two of them mounted together, and the prince pressed the button.'),
     S('وَلَمْ يَرَ أَحَدٌ بَعْدَ ذٰلِكَ آلَةً تَطِير، حَتَّى جَاءَ زَمَنُنَا.', 'Et personne, après cela, ne revit de machine volante, jusqu’à notre époque.', 'And after that nobody saw a flying machine again, until our own time.')],
  ], [W('لَحْظَة', 'instant', 'moment'), W('خَطَفَ', 'il a enlevé', 'he kidnapped'), W('طَارَ', 'il s’est envolé', 'he flew'), W('أَنْقَذَ', 'il a sauvé', 'he saved'), W('تَظَاهَرَ', 'il a fait semblant', 'he pretended'), W('جُنُون', 'folie', 'madness'), W('سَاحَة', 'place, esplanade', 'square')], [
    Q(('Pourquoi la princesse joue-t-elle la folle ?', 'Why does the princess pretend to be mad?'), [('Pour éviter un mariage', 'To avoid a marriage'), ('Pour amuser le roi', 'To amuse the king'), ('Pour garder le cheval', 'To keep the horse')]),
    Q(('Quelle ruse le prince emploie-t-il ?', 'What trick does the prince use?'), [('Il se fait passer pour un médecin', 'He passes himself off as a doctor'), ('Il achète les gardes', 'He bribes the guards'), ('Il se cache dans le cheval', 'He hides inside the horse')])]),
], level='CIMAB2')

# ═════════════════════════ La tour aux vingt-quatre serrures ═════════════════════════
BURJ = STORY('burj', 'ط', '#7A4A2B', ('بُرْجُ الأَقْفَال', 'La tour aux serrures', 'The tower of locks'),
  ('Vingt-quatre rois ont ajouté chacun une serrure à la même porte. Le vingt-cinquième veut savoir ce qu’il y a derrière.', 'Twenty-four kings each added a lock to the same door. The twenty-fifth wants to know what is behind it.'), [
  CH('burj-1', ('قُفْلٌ لِكُلِّ مَلِك', 'Une serrure par roi', 'A lock for every king'), [
    [S('يُحْكَى أَنَّهُ كَانَ فِي الأَنْدَلُسِ بُرْجٌ عَالٍ لَا يُفْتَحُ بَابُهُ أَبَدًا.', 'On raconte qu’il y avait en Andalousie une haute tour dont la porte ne s’ouvrait jamais.', 'It is told that in al-Andalus there was a high tower whose door was never opened.'),
     S('كُلَّمَا مَاتَ مَلِكٌ وَجَاءَ مَلِكٌ جَدِيد، وَضَعَ عَلَى البَابِ قُفْلًا جَدِيدًا.', 'Chaque fois qu’un roi mourait et qu’un nouveau roi venait, celui-ci mettait une nouvelle serrure à la porte.', 'Whenever a king died and a new king came, he put a new lock on the door.'),
     S('وَهٰكَذَا أَصْبَحَ عَلَى البَابِ أَرْبَعَةٌ وَعِشْرُونَ قُفْلًا.', 'Et c’est ainsi qu’il y eut vingt-quatre serrures à la porte.', 'And so there came to be twenty-four locks on the door.'),
     S('لَمْ يَكُنْ أَحَدٌ يَعْرِفُ السَّبَب، لٰكِنَّ الجَمِيعَ كَانُوا يَحْتَرِمُونَ العَادَة.', 'Personne n’en connaissait la raison, mais tout le monde respectait la coutume.', 'Nobody knew the reason, but everyone respected the custom.')],
    [S('ثُمَّ جَلَسَ عَلَى العَرْشِ مَلِكٌ لَمْ يَكُنْ مِنَ العَائِلَةِ المَلَكِيَّة.', 'Puis monta sur le trône un roi qui n’était pas de la famille royale.', 'Then there sat on the throne a king who was not of the royal family.'),
     S('قَالَ لَهُ الوُزَرَاء: «أَيْنَ قُفْلُكَ، يَا مَوْلَانَا؟ لَقَدْ حَانَ الوَقْت.»', 'Les vizirs lui dirent : « Où est votre serrure, seigneur ? Le moment est venu. »', 'The viziers said to him: “Where is your lock, our lord? The time has come.”'),
     S('ضَحِكَ المَلِكُ وَقَال: «لَنْ أُضِيفَ قُفْلًا، بَلْ سَأَفْتَحُ البَاب!»', 'Le roi rit et dit : « Je n’ajouterai pas de serrure : j’ouvrirai la porte ! »', 'The king laughed and said: “I will not add a lock; I will open the door!”'),
     S('عَرَضُوا عَلَيْهِ كُلَّ مَا يَمْلِكُونَ مِنَ الذَّهَبِ حَتَّى يُغَيِّرَ رَأْيَه، فَرَفَض.', 'Ils lui offrirent tout l’or qu’ils possédaient pour qu’il change d’avis : il refusa.', 'They offered him all the gold they owned to change his mind, but he refused.')],
  ], [W('بُرْج', 'tour', 'tower'), W('قُفْل', 'serrure, cadenas', 'lock'), W('عَادَة', 'coutume, habitude', 'custom'), W('عَرْش', 'trône', 'throne'), W('حَانَ', 'le moment est venu', 'the time has come'), W('أُضِيفُ', 'j’ajoute', 'I add'), W('يَمْلِكُونَ', 'ils possèdent', 'they own')], [
    Q(('Que fait chaque nouveau roi ?', 'What does each new king do?'), [('Il ajoute une serrure', 'He adds a lock'), ('Il ouvre la porte', 'He opens the door'), ('Il agrandit la tour', 'He makes the tower bigger')]),
    Q(('Pourquoi les vizirs offrent-ils leur or ?', 'Why do the viziers offer their gold?'), [('Pour que la porte reste fermée', 'So that the door stays shut'), ('Pour acheter la tour', 'To buy the tower'), ('Pour payer un serrurier', 'To pay a locksmith')])]),
  CH('burj-2', ('خَلْفَ البَاب', 'Derrière la porte', 'Behind the door'), [
    [S('أَمَرَ المَلِكُ بِكَسْرِ الأَقْفَالِ وَاحِدًا بَعْدَ الآخَر.', 'Le roi ordonna de briser les serrures l’une après l’autre.', 'The king ordered the locks to be broken one after another.'),
     S('لَمَّا سَقَطَ القُفْلُ الأَخِير، اِنْفَتَحَ البَابُ وَحْدَهُ بِصَوْتٍ خَافِت.', 'Quand la dernière serrure tomba, la porte s’ouvrit toute seule, dans un murmure.', 'When the last lock fell, the door opened by itself with a faint sound.'),
     S('دَخَلَ المَلِكُ حَامِلًا مِصْبَاحًا، وَالوُزَرَاءُ وَرَاءَهُ يَرْتَجِفُون.', 'Le roi entra, une lampe à la main, et derrière lui les vizirs tremblaient.', 'The king went in carrying a lamp, with the viziers trembling behind him.'),
     S('لَمْ يَجِدْ فِي الغُرْفَةِ ذَهَبًا وَلَا فِضَّة، بَلْ رُسُومًا عَلَى الجُدْرَان.', 'Il ne trouva dans la salle ni or ni argent, mais des peintures sur les murs.', 'In the room he found neither gold nor silver, but paintings on the walls.')],
    [S('كَانَتِ الرُّسُومُ تُمَثِّلُ فُرْسَانًا عَلَى خُيُولٍ سَرِيعَة، يَلْبَسُونَ عَمَائِمَ وَيَحْمِلُونَ السُّيُوف.', 'Les peintures représentaient des cavaliers sur des chevaux rapides, coiffés de turbans et portant des sabres.', 'The paintings showed horsemen on swift horses, wearing turbans and carrying swords.'),
     S('وَفِي وَسَطِ الغُرْفَةِ كَانَتْ هُنَاكَ وَرَقَةٌ وَاحِدَة، مَكْتُوبَةٌ بِخَطٍّ قَدِيم.', 'Et au milieu de la salle se trouvait une unique feuille, écrite d’une main ancienne.', 'And in the middle of the room there was a single sheet, written in an ancient hand.'),
     S('قَرَأَهَا المَلِكُ بِصَوْتٍ عَالٍ: «إِذَا فُتِحَ هٰذَا البَاب، دَخَلَ هٰؤُلَاءِ البِلَاد.»', 'Le roi la lut à voix haute : « Si cette porte est ouverte, ceux-là entreront dans le pays. »', 'The king read it aloud: “If this door is opened, these men will enter the country.”'),
     S('سَكَتَ الجَمِيع، وَلَمْ يُسْمَعْ سِوَى صَوْتِ الرِّيح.', 'Tous se turent, et l’on n’entendit plus que le bruit du vent.', 'Everyone fell silent, and nothing was heard but the sound of the wind.')],
  ], [W('كَسْر', 'fait de briser', 'breaking'), W('سَقَطَ', 'il est tombé', 'he fell'), W('خَافِت', 'faible (son, lumière)', 'faint'), W('يَرْتَجِفُونَ', 'ils tremblent', 'they tremble'), W('فِضَّة', 'argent (métal)', 'silver'), W('فُرْسَان', 'cavaliers', 'horsemen'), W('سُيُوف', 'sabres, épées', 'swords')], [
    Q(('Qu’y a-t-il dans la tour ?', 'What is in the tower?'), [('Des peintures et une feuille écrite', 'Paintings and a written sheet'), ('De l’or et de l’argent', 'Gold and silver'), ('Une armée endormie', 'A sleeping army')]),
    Q(('Que dit la feuille ?', 'What does the sheet say?'), [('Des cavaliers entreront dans le pays', 'Horsemen will enter the country'), ('Le roi deviendra riche', 'The king will become rich'), ('La tour s’écroulera', 'The tower will collapse')])]),
  CH('burj-3', ('مَا يَبْقَى', 'Ce qui reste', 'What remains'), [
    [S('قَبْلَ نِهَايَةِ السَّنَةِ وَصَلَ الفُرْسَانُ مِنَ البَحْر، وَخَسِرَ المَلِكُ عَرْشَه.', 'Avant la fin de l’année, les cavaliers arrivèrent par la mer, et le roi perdit son trône.', 'Before the end of the year the horsemen came from the sea, and the king lost his throne.'),
     S('قَالَ بَعْضُ النَّاسِ إِنَّ السَّبَبَ هُوَ البَابُ المَفْتُوح.', 'Certains dirent que la cause en était la porte ouverte.', 'Some people said that the cause was the open door.'),
     S('وَقَالَ آخَرُونَ إِنَّ المَلِكَ كَانَ ظَالِمًا، وَإِنَّ شَعْبَهُ كَانَ قَدْ تَعِبَ مِنْه.', 'D’autres dirent que le roi était injuste, et que son peuple s’était lassé de lui.', 'Others said that the king was unjust, and that his people had grown tired of him.'),
     S('أَمَّا الحَارِسُ العَجُوز، فَلَمْ يَقُلْ شَيْئًا، بَلْ جَمَعَ المَفَاتِيحَ فِي صُنْدُوق.', 'Quant au vieux gardien, il ne dit rien, et rassembla les clés dans un coffre.', 'As for the old guard, he said nothing, but gathered the keys in a chest.')],
    [S('بَعْدَ سَنَوَاتٍ طَوِيلَةٍ أَصْبَحَتِ المَدِينَةُ مَشْهُورَةً بِمَكْتَبَاتِهَا وَحَدَائِقِهَا.', 'De longues années plus tard, la ville était devenue célèbre pour ses bibliothèques et ses jardins.', 'Many years later the city had become famous for its libraries and gardens.'),
     S('سَأَلَ طِفْلٌ جَدَّهُ الحَارِس: «هَلْ كَانَ عَلَى المَلِكِ أَنْ يَفْتَحَ البَاب؟»', 'Un enfant demanda au gardien, son grand-père : « Le roi devait-il ouvrir la porte ? »', 'A child asked the guard, his grandfather: “Should the king have opened the door?”'),
     S('أَجَابَ الجَدّ: «كَانَ عَلَيْهِ أَوَّلًا أَنْ يَسْأَلَ لِمَاذَا أُغْلِق.»', 'Le grand-père répondit : « Il aurait d’abord dû demander pourquoi on l’avait fermée. »', 'The grandfather answered: “First he should have asked why it had been shut.”'),
     S('ثُمَّ أَعْطَاهُ مِفْتَاحًا صَغِيرًا، وَكَانَ مِفْتَاحَ المَكْتَبَة.', 'Puis il lui donna une petite clé : c’était celle de la bibliothèque.', 'Then he gave him a small key, and it was the key to the library.')],
  ], [W('خَسِرَ', 'il a perdu', 'he lost'), W('ظَالِم', 'injuste, tyran', 'unjust'), W('شَعْب', 'peuple', 'people'), W('حَارِس', 'gardien', 'guard'), W('جَمَعَ', 'il a rassemblé', 'he gathered'), W('مَشْهُور', 'célèbre', 'famous'), W('أُغْلِقَ', 'il a été fermé', 'it was shut')], [
    Q(('Les gens sont-ils d’accord sur la cause ?', 'Do people agree on the cause?'), [('Non, il y a deux explications', 'No, there are two explanations'), ('Oui, c’est la porte', 'Yes, it is the door'), ('Oui, c’est la mer', 'Yes, it is the sea')]),
    Q(('Que reproche le grand-père au roi ?', 'What does the grandfather blame the king for?'), [('De ne pas avoir demandé pourquoi', 'Not having asked why'), ('D’avoir perdu les clés', 'Having lost the keys'), ('D’avoir aimé les livres', 'Having loved books')])]),
], level='CIMAB2')

# ═════════════════════════ La reine des serpents ═════════════════════════
YAMLIKHA = STORY('yamlikha', 'ي', '#2F6B4A', ('مَلِكَةُ الحَيَّات', 'La reine des serpents', 'The queen of the serpents'),
  ('Abandonné au fond d’un puits de miel, Hasib découvre un royaume sous la terre et fait une promesse très difficile à tenir.', 'Abandoned at the bottom of a well of honey, Hasib discovers a kingdom under the earth and makes a promise that is very hard to keep.'), [
  CH('yamlikha-1', ('بِئْرُ العَسَل', 'Le puits de miel', 'The well of honey'), [
    [S('كَانَ حَاسِبٌ شَابًّا فَقِيرًا يَعْمَلُ مَعَ الحَطَّابِينَ فِي الجَبَل.', 'Hasib était un jeune homme pauvre qui travaillait avec les bûcherons dans la montagne.', 'Hasib was a poor young man who worked with the woodcutters in the mountains.'),
     S('ذَاتَ يَوْمٍ مَاطِرٍ وَجَدُوا بِئْرًا مَلِيئَةً بِالعَسَل، فَنَزَلَ حَاسِبٌ لِيَمْلَأَ الجِرَار.', 'Un jour de pluie, ils trouvèrent un puits plein de miel, et Hasib y descendit pour remplir les jarres.', 'One rainy day they found a well full of honey, and Hasib went down to fill the jars.'),
     S('وَحِينَ انْتَهَى العَسَل، تَرَكَهُ أَصْدِقَاؤُهُ فِي البِئْرِ طَمَعًا فِي حِصَّتِه.', 'Et quand il n’y eut plus de miel, ses amis l’abandonnèrent dans le puits, par avidité pour sa part.', 'And when the honey ran out, his friends left him in the well, out of greed for his share.'),
     S('ثُمَّ عَادُوا إِلَى أُمِّهِ بَاكِين، وَقَالُوا إِنَّ الذِّئْبَ أَكَلَه.', 'Puis ils retournèrent chez sa mère en pleurant, et dirent que le loup l’avait mangé.', 'Then they went back to his mother weeping, and said that the wolf had eaten him.')],
    [S('جَلَسَ حَاسِبٌ فِي الظَّلَامِ يَائِسًا، ثُمَّ رَأَى عَقْرَبًا يَخْرُجُ مِنْ شَقٍّ فِي الجِدَار.', 'Hasib s’assit dans le noir, désespéré, puis il vit un scorpion sortir d’une fissure dans le mur.', 'Hasib sat in the dark in despair, then he saw a scorpion come out of a crack in the wall.'),
     S('قَالَ لِنَفْسِه: «مِنْ أَيْنَ جَاء؟ لَا بُدَّ أَنَّ هُنَاكَ طَرِيقًا!»', 'Il se dit : « D’où vient-il ? Il y a forcément un chemin ! »', 'He said to himself: “Where did it come from? There must be a way!”'),
     S('أَخَذَ سِكِّينَهُ وَوَسَّعَ الشَّقّ، فَدَخَلَ مِنْهُ ضَوْءٌ أَخْضَر.', 'Il prit son couteau et élargit la fissure ; une lumière verte en jaillit.', 'He took his knife and widened the crack, and a green light came through it.'),
     S('مَشَى طَوِيلًا حَتَّى وَصَلَ إِلَى بُحَيْرَةٍ حَوْلَهَا كَرَاسِيُّ مِنْ ذَهَب.', 'Il marcha longtemps, jusqu’à un lac entouré de sièges d’or.', 'He walked for a long time until he reached a lake with golden seats around it.')],
  ], [W('حَطَّاب', 'bûcheron', 'woodcutter'), W('جِرَار', 'jarres', 'jars'), W('طَمَع', 'avidité', 'greed'), W('حِصَّة', 'part', 'share'), W('ذِئْب', 'loup', 'wolf'), W('ظَلَام', 'obscurité', 'darkness'), W('عَقْرَب', 'scorpion', 'scorpion'), W('شَقّ', 'fissure', 'crack')], [
    Q(('Pourquoi les bûcherons abandonnent-ils Hasib ?', 'Why do the woodcutters abandon Hasib?'), [('Pour garder sa part', 'To keep his share'), ('Parce qu’il est blessé', 'Because he is hurt'), ('À cause du loup', 'Because of the wolf')]),
    Q(('Qu’est-ce qui lui donne l’idée de chercher une sortie ?', 'What gives him the idea of looking for a way out?'), [('Un scorpion', 'A scorpion'), ('Une voix', 'A voice'), ('Une corde', 'A rope')])]),
  CH('yamlikha-2', ('الوَعْد', 'La promesse', 'The promise'), [
    [S('اِمْتَلَأَتِ الكَرَاسِيُّ بِالحَيَّات، وَفِي وَسَطِهَا حَيَّةٌ بَيْضَاءُ لَهَا وَجْهُ امْرَأَة.', 'Les sièges se remplirent de serpents et, au milieu d’eux, un serpent blanc avait un visage de femme.', 'The seats filled with serpents, and in the middle was a white serpent with a woman’s face.'),
     S('قَالَتْ لَهُ: «لَا تَخَفْ مِنَّا. أَنَا يَمْلِيخَا، مَلِكَةُ الحَيَّات.»', 'Elle lui dit : « N’aie pas peur de nous. Je suis Yamlikha, la reine des serpents. »', 'She said to him: “Do not be afraid of us. I am Yamlikha, the queen of the serpents.”'),
     S('أَكْرَمَتْهُ بِالفَوَاكِه، وَحَكَتْ لَهُ قِصَصًا لَمْ يَسْمَعْهَا إِنْسَانٌ مِنْ قَبْل.', 'Elle l’honora de fruits et lui raconta des histoires qu’aucun humain n’avait jamais entendues.', 'She honoured him with fruit, and told him stories no human had ever heard before.'),
     S('مَرَّتْ سَنَتَان، وَكَانَ حَاسِبٌ يَزْدَادُ شَوْقًا إِلَى أُمِّهِ كُلَّ يَوْم.', 'Deux années passèrent, et chaque jour Hasib se languissait davantage de sa mère.', 'Two years passed, and every day Hasib missed his mother more.')],
    [S('قَالَتِ المَلِكَة: «إِذَا خَرَجْتَ وَدَخَلْتَ حَمَّامًا، كَانَ ذٰلِكَ سَبَبَ مَوْتِي.»', 'La reine dit : « Si tu sors et que tu entres dans un hammam, cela causera ma mort. »', 'The queen said: “If you leave and enter a bathhouse, that will be the cause of my death.”'),
     S('وَعَدَهَا حَاسِبٌ بِأَلَّا يَدْخُلَ حَمَّامًا طُولَ حَيَاتِه، فَتَرَكَتْهُ يَذْهَب.', 'Hasib lui promit de ne jamais entrer dans un hammam de sa vie, et elle le laissa partir.', 'Hasib promised her that he would not enter a bathhouse in all his life, so she let him go.'),
     S('عَانَقَتْهُ أُمُّهُ غَيْرَ مُصَدِّقَة، وَجَاءَ الحَطَّابُونَ نَادِمِينَ يَطْلُبُونَ السَّمَاح.', 'Sa mère le serra dans ses bras sans y croire, et les bûcherons vinrent, pleins de remords, demander pardon.', 'His mother hugged him in disbelief, and the woodcutters came remorsefully to ask forgiveness.'),
     S('سَامَحَهُمْ حَاسِب، وَظَلَّ يَسْتَحِمُّ فِي بَيْتِهِ دُونَ أَنْ يَشْرَحَ السَّبَب.', 'Hasib leur pardonna, et continua de se laver chez lui sans expliquer pourquoi.', 'Hasib forgave them, and went on washing at home without explaining why.')],
  ], [W('حَيَّة', 'serpent', 'snake'), W('شَوْق', 'désir, nostalgie', 'longing'), W('حَمَّام', 'hammam, salle de bains', 'bathhouse'), W('وَعَدَ', 'il a promis', 'he promised'), W('نَادِم', 'plein de remords', 'remorseful'), W('سَامَحَ', 'il a pardonné', 'he forgave'), W('يَسْتَحِمُّ', 'il se lave', 'he bathes')], [
    Q(('Que promet Hasib ?', 'What does Hasib promise?'), [('De ne jamais entrer dans un hammam', 'Never to enter a bathhouse'), ('De revenir dans deux ans', 'To come back in two years'), ('De punir les bûcherons', 'To punish the woodcutters')]),
    Q(('Que fait-il avec les bûcherons ?', 'What does he do about the woodcutters?'), [('Il leur pardonne', 'He forgives them'), ('Il les dénonce', 'He reports them'), ('Il les évite', 'He avoids them')])]),
  CH('yamlikha-3', ('الكَأْسَان', 'Les deux coupes', 'The two cups'), [
    [S('مَرِضَ السُّلْطَانُ مَرَضًا شَدِيدًا، وَعَجَزَ الأَطِبَّاءُ عَنْ عِلَاجِه.', 'Le sultan tomba gravement malade, et les médecins furent incapables de le soigner.', 'The sultan fell seriously ill, and the doctors were unable to treat him.'),
     S('كَانَ الوَزِيرُ يَعْلَمُ أَنَّ الدَّوَاءَ عِنْدَ مَلِكَةِ الحَيَّات، فَأَجْبَرَ حَاسِبًا عَلَى دُخُولِ الحَمَّام.', 'Le vizir savait que le remède se trouvait chez la reine des serpents : il força Hasib à entrer au hammam.', 'The vizier knew that the cure lay with the queen of the serpents, so he forced Hasib to enter the bathhouse.'),
     S('ظَهَرَتْ عَلَى جِلْدِهِ عَلَامَةٌ سَوْدَاء، فَعَرَفَ الوَزِيرُ أَنَّهُ رَآهَا.', 'Une marque noire apparut sur sa peau, et le vizir sut qu’il l’avait vue.', 'A black mark appeared on his skin, and the vizier knew that he had seen her.'),
     S('خَرَجَتْ يَمْلِيخَا مِنَ البِئْرِ وَقَالَتْ لِحَاسِب: «لَا تَحْزَنْ، فَأَنْتَ لَمْ تَخُنِّي بِإِرَادَتِك.»', 'Yamlikha sortit du puits et dit à Hasib : « Ne sois pas triste, tu ne m’as pas trahie de ton plein gré. »', 'Yamlikha came out of the well and said to Hasib: “Do not be sad, you did not betray me of your own will.”')],
    [S('هَمَسَتْ لَهُ: «سَيُحَضِّرُ الوَزِيرُ كَأْسَيْنِ. اِشْرَبِ الثَّانِيَة، وَأَعْطِهِ الأُولَى.»', 'Elle lui murmura : « Le vizir préparera deux coupes. Bois la seconde, et donne-lui la première. »', 'She whispered to him: “The vizier will prepare two cups. Drink the second, and give him the first.”'),
     S('شَرِبَ الوَزِيرُ الكَأْسَ الأُولَى طَامِعًا فِي الحِكْمَة، فَسَقَطَ مَيِّتًا.', 'Le vizir but la première coupe, avide de sagesse, et tomba mort.', 'The vizier drank the first cup, greedy for wisdom, and fell dead.'),
     S('أَمَّا حَاسِبٌ فَفَهِمَ فَجْأَةً لُغَةَ النَّبَاتَاتِ وَأَسْرَارَ الطِّبّ.', 'Quant à Hasib, il comprit soudain la langue des plantes et les secrets de la médecine.', 'As for Hasib, he suddenly understood the language of plants and the secrets of medicine.'),
     S('عَالَجَ السُّلْطَان، وَظَلَّ طُولَ حَيَاتِهِ يَضَعُ كُلَّ لَيْلَةٍ كَأْسَ عَسَلٍ قُرْبَ البِئْر.', 'Il guérit le sultan et, toute sa vie, déposa chaque nuit une coupe de miel près du puits.', 'He cured the sultan, and all his life he left a cup of honey by the well every night.')],
  ], [W('عَجَزَ', 'il a été incapable', 'he was unable'), W('عِلَاج', 'traitement', 'treatment'), W('أَجْبَرَ', 'il a forcé', 'he forced'), W('جِلْد', 'peau', 'skin'), W('عَلَامَة', 'marque, signe', 'mark'), W('إِرَادَة', 'volonté', 'will'), W('هَمَسَ', 'il a murmuré', 'he whispered'), W('حِكْمَة', 'sagesse', 'wisdom')], [
    Q(('Pourquoi la reine pardonne-t-elle à Hasib ?', 'Why does the queen forgive Hasib?'), [('On l’a forcé', 'He was forced'), ('Il a oublié', 'He forgot'), ('Il lui a rapporté du miel', 'He brought her honey')]),
    Q(('Qu’arrive-t-il au vizir ?', 'What happens to the vizier?'), [('Il boit la mauvaise coupe', 'He drinks the wrong cup'), ('Il devient sultan', 'He becomes sultan'), ('Il est changé en serpent', 'He is turned into a serpent')])]),
], level='CIMAB2')

# ═════════════════════════ Boudour, roi et princesse ═════════════════════════
BUDUR = STORY('budur', 'ر', '#8A3B5E', ('بُدُورُ المَلِكَة', 'Boudour, roi et princesse', 'Budur, king and princess'),
  ('Son mari a disparu. Boudour met son turban, prend son nom, et se retrouve à gouverner un royaume.', 'Her husband has vanished. Budur puts on his turban, takes his name, and finds herself ruling a kingdom.'), [
  CH('budur-1', ('خَيْمَةٌ فَارِغَة', 'Une tente vide', 'An empty tent'), [
    [S('كَانَتِ الأَمِيرَةُ بُدُورُ مُسَافِرَةً مَعَ زَوْجِهَا قَمَرِ الزَّمَان.', 'La princesse Boudour voyageait avec son mari, Qamar al-Zaman.', 'Princess Budur was travelling with her husband, Qamar al-Zaman.'),
     S('ذَاتَ صَبَاحٍ اسْتَيْقَظَتْ فَوَجَدَتِ الخَيْمَةَ فَارِغَة، وَخَاتَمَهَا مَفْقُودًا.', 'Un matin, elle se réveilla et trouva la tente vide, et sa bague disparue.', 'One morning she woke up to find the tent empty and her ring missing.'),
     S('كَانَ طَائِرٌ قَدْ سَرَقَ الخَاتَم، فَجَرَى قَمَرُ الزَّمَانِ وَرَاءَهُ وَضَلَّ الطَّرِيق.', 'Un oiseau avait volé la bague ; Qamar al-Zaman avait couru derrière lui et s’était perdu.', 'A bird had stolen the ring, and Qamar al-Zaman had run after it and lost his way.'),
     S('لَمْ تَكُنْ بُدُورُ تَعْلَمُ ذٰلِك، وَلَمْ يَكُنْ عِنْدَهَا وَقْتٌ لِلْبُكَاء.', 'Boudour ne le savait pas, et elle n’avait pas le temps de pleurer.', 'Budur did not know this, and she had no time to cry.')],
    [S('فَكَّرَتْ: «إِذَا عَرَفَ الجُنُودُ أَنَّ الأَمِيرَ اخْتَفَى، فَلَنْ يُطِيعُونِي.»', 'Elle réfléchit : « Si les soldats apprennent que le prince a disparu, ils ne m’obéiront pas. »', 'She thought: “If the soldiers learn that the prince has vanished, they will not obey me.”'),
     S('فَلَبِسَتْ ثِيَابَ زَوْجِهَا وَعِمَامَتَه، وَخَرَجَتْ تَتَكَلَّمُ بِصَوْتٍ عَمِيق.', 'Elle mit donc les vêtements et le turban de son mari, et sortit en parlant d’une voix grave.', 'So she put on her husband’s clothes and turban, and went out speaking in a deep voice.'),
     S('كَانَتْ تُشْبِهُهُ كَثِيرًا، حَتَّى إِنَّ أَحَدًا لَمْ يَشُكَّ فِي شَيْء.', 'Elle lui ressemblait tellement que personne ne se douta de rien.', 'She looked so much like him that nobody suspected anything.'),
     S('قَالَتْ لِلْجُنُود: «نُكْمِلُ الطَّرِيق!» وَرَكِبَتْ حِصَانَهَا دُونَ أَنْ تَلْتَفِت.', 'Elle dit aux soldats : « Nous poursuivons la route ! » et monta à cheval sans se retourner.', 'She told the soldiers: “We carry on!” and mounted her horse without looking back.')],
  ], [W('خَيْمَة', 'tente', 'tent'), W('فَارِغ', 'vide', 'empty'), W('مَفْقُود', 'perdu, disparu', 'missing'), W('ضَلَّ الطَّرِيق', 'il s’est égaré', 'he lost his way'), W('بُكَاء', 'pleurs', 'crying'), W('يُطِيعُونَ', 'ils obéissent', 'they obey'), W('تُشْبِهُ', 'elle ressemble à', 'she looks like')], [
    Q(('Pourquoi Qamar al-Zaman a-t-il disparu ?', 'Why has Qamar al-Zaman disappeared?'), [('Il a poursuivi un oiseau voleur', 'He chased a thieving bird'), ('Il a fui les soldats', 'He fled the soldiers'), ('Il est parti au marché', 'He went to the market')]),
    Q(('Pourquoi Boudour se déguise-t-elle ?', 'Why does Budur disguise herself?'), [('Pour être obéie', 'To be obeyed'), ('Pour s’amuser', 'For fun'), ('Pour acheter une bague', 'To buy a ring')])]),
  CH('budur-2', ('مَلِكٌ جَدِيد', 'Un nouveau roi', 'A new king'), [
    [S('وَصَلَتْ بُدُورُ إِلَى جَزِيرَةٍ يَحْكُمُهَا مَلِكٌ عَجُوزٌ لَيْسَ لَهُ ابْن.', 'Boudour arriva dans une île gouvernée par un vieux roi qui n’avait pas de fils.', 'Budur came to an island ruled by an old king who had no son.'),
     S('أُعْجِبَ المَلِكُ بِذَكَاءِ الأَمِيرِ الشَّابّ، وَعَرَضَ عَلَيْهِ العَرْشَ وَالزَّوَاجَ مِنِ ابْنَتِه.', 'Le roi admira l’intelligence du jeune prince, et lui offrit le trône et la main de sa fille.', 'The king admired the young prince’s intelligence, and offered him the throne and his daughter’s hand.'),
     S('لَمْ تَسْتَطِعْ بُدُورُ أَنْ تَرْفُض، فَأَخْبَرَتِ العَرُوسَ حَيَاةَ النُّفُوسِ بِالحَقِيقَة.', 'Boudour ne put refuser, et elle révéla la vérité à la mariée, Hayat al-Nufus.', 'Budur could not refuse, so she told the bride, Hayat al-Nufus, the truth.'),
     S('ضَحِكَتْ حَيَاةُ النُّفُوسِ وَقَالَتْ: «سِرُّكِ فِي بِئْرٍ عَمِيقَة، يَا أُخْتِي.»', 'Hayat al-Nufus rit et dit : « Ton secret est au fond d’un puits, ma sœur. »', 'Hayat al-Nufus laughed and said: “Your secret is at the bottom of a deep well, my sister.”')],
    [S('حَكَمَتْ بُدُورُ بِالعَدْل، فَخَفَّضَتِ الضَّرَائِبَ وَفَتَحَتِ المَدَارِس.', 'Boudour gouverna avec justice : elle baissa les impôts et ouvrit des écoles.', 'Budur ruled justly: she lowered taxes and opened schools.'),
     S('كَانَ النَّاسُ يَقُولُون: «لَمْ نَعْرِفْ مَلِكًا أَفْضَلَ مِنْهُ!»', 'Les gens disaient : « Nous n’avons jamais connu de meilleur roi ! »', 'People would say: “We have never known a better king!”'),
     S('وَكَانَتْ تَسْأَلُ كُلَّ تَاجِرٍ يَصِلُ إِلَى المِينَاءِ عَمَّا إِذَا كَانَ قَدْ رَأَى زَوْجَهَا.', 'Et à chaque marchand qui arrivait au port, elle demandait s’il avait vu son mari.', 'And she would ask every merchant who reached the port whether he had seen her husband.'),
     S('ذَاتَ يَوْمٍ اشْتَرَتْ جَرَّةَ زَيْتُون، فَوَجَدَتْ فِيهَا خَاتَمَهَا الضَّائِع.', 'Un jour, elle acheta une jarre d’olives, et y trouva sa bague perdue.', 'One day she bought a jar of olives, and found her lost ring in it.')],
  ], [W('يَحْكُمُ', 'il gouverne', 'he rules'), W('ذَكَاء', 'intelligence', 'intelligence'), W('عَرُوس', 'mariée', 'bride'), W('عَدْل', 'justice', 'justice'), W('خَفَّضَ', 'il a baissé (un prix)', 'he lowered'), W('ضَرَائِب', 'impôts', 'taxes'), W('مِينَاء', 'port', 'port')], [
    Q(('Que fait Hayat al-Nufus quand elle apprend le secret ?', 'What does Hayat al-Nufus do when she learns the secret?'), [('Elle le garde', 'She keeps it'), ('Elle prévient son père', 'She tells her father'), ('Elle se fâche', 'She gets angry')]),
    Q(('Que trouve Boudour dans la jarre ?', 'What does Budur find in the jar?'), [('Sa bague', 'Her ring'), ('Une lettre', 'A letter'), ('De l’or', 'Gold')])]),
  CH('budur-3', ('مَنِ المَلِك؟', 'Qui est le roi ?', 'Who is the king?'), [
    [S('سَأَلَتْ عَنْ صَاحِبِ الزَّيْتُون، فَقِيلَ لَهَا إِنَّهُ بُسْتَانِيٌّ فَقِيرٌ فِي مَدِينَةٍ بَعِيدَة.', 'Elle demanda à qui étaient ces olives, et on lui dit que c’était à un pauvre jardinier, dans une ville lointaine.', 'She asked who the olives belonged to, and was told it was a poor gardener in a distant city.'),
     S('أَمَرَتْ بِإِحْضَارِهِ فَوْرًا، وَجَلَسَتْ عَلَى العَرْشِ تُخْفِي فَرَحَهَا.', 'Elle ordonna qu’on l’amène aussitôt, et s’assit sur le trône en cachant sa joie.', 'She ordered him to be brought at once, and sat on the throne hiding her joy.'),
     S('دَخَلَ قَمَرُ الزَّمَانِ خَائِفًا، وَلَمْ يَعْرِفْ زَوْجَتَه.', 'Qamar al-Zaman entra, inquiet, et ne reconnut pas sa femme.', 'Qamar al-Zaman came in, frightened, and did not recognise his wife.'),
     S('قَالَتْ لَهُ بِصَوْتِهَا العَمِيق: «سَتُصْبِحُ وَزِيرِي، سَوَاءٌ أَرَدْتَ أَمْ لَمْ تُرِدْ.»', 'Elle lui dit de sa voix grave : « Tu seras mon vizir, que tu le veuilles ou non. »', 'She told him in her deep voice: “You will become my vizier, whether you like it or not.”')],
    [S('قَال: «يَا مَوْلَايَ، أَنَا لَا أَسْتَحِقُّ هٰذَا، إِنَّمَا أَبْحَثُ عَنْ زَوْجَتِي.»', 'Il dit : « Seigneur, je ne mérite pas cela : je ne fais que chercher ma femme. »', 'He said: “My lord, I do not deserve this; I am only looking for my wife.”'),
     S('عِنْدَئِذٍ ضَحِكَتْ بُدُور، وَوَضَعَتِ العِمَامَةَ عَلَى رَأْسِه.', 'Alors Boudour éclata de rire, et lui posa le turban sur la tête.', 'Then Budur laughed, and put the turban on his head.'),
     S('عَرَفَ الشَّعْبُ الحَقِيقَة، فَطَلَبُوا أَنْ تَسْتَمِرَّ بُدُورُ فِي الحُكْم.', 'Le peuple apprit la vérité, et demanda que Boudour continue de gouverner.', 'The people learned the truth, and asked for Budur to go on ruling.'),
     S('وَهٰكَذَا كَانَ لِلْجَزِيرَةِ مَلِكَة، وَكَانَ لِلْمَلِكَةِ وَزِيرٌ يُحِبُّ الحَدَائِق.', 'Et c’est ainsi que l’île eut une reine, et la reine un vizir qui aimait les jardins.', 'And so the island had a queen, and the queen had a vizier who loved gardens.')],
  ], [W('بُسْتَانِيّ', 'jardinier', 'gardener'), W('فَوْرًا', 'aussitôt', 'at once'), W('تُخْفِي', 'elle cache', 'she hides'), W('سَوَاء', 'que… ou non, égal', 'whether'), W('أَسْتَحِقُّ', 'je mérite', 'I deserve'), W('عِنْدَئِذٍ', 'alors, à ce moment-là', 'at that moment'), W('حُكْم', 'gouvernement, pouvoir', 'rule')], [
    Q(('Que fait Boudour quand son mari entre ?', 'What does Budur do when her husband comes in?'), [('Elle joue encore son rôle', 'She keeps playing her part'), ('Elle le renvoie', 'She sends him away'), ('Elle pleure', 'She cries')]),
    Q(('Que veut le peuple à la fin ?', 'What do the people want in the end?'), [('Que Boudour continue de gouverner', 'For Budur to go on ruling'), ('Un autre roi', 'Another king'), ('Le retour du vieux roi', 'The old king’s return')])]),
], level='CIMAB2')

# ═════════════════════════ Le bossu et ses quatre coupables ═════════════════════════
AHDAB = STORY('ahdab', 'خ', '#8A3B2E', ('الأَحْدَبُ وَالخَيَّاط', 'Le bossu et le tailleur', 'The hunchback and the tailor'),
  ('Une arête, un dîner trop gai, et voilà quatre innocents qui se disputent le droit d’être coupables.', 'A fishbone, too merry a dinner, and now four innocent men are arguing over the right to be guilty.'), [
  CH('ahdab-1', ('شَوْكَةٌ فِي الحَلْق', 'Une arête dans la gorge', 'A bone in the throat'), [
    [S('كَانَ خَيَّاطٌ وَزَوْجَتُهُ عَائِدَيْنِ مِنْ نُزْهَة، فَالْتَقَيَا بِأَحْدَبَ لَا مَثِيلَ لَهُ فِي المَرَح.', 'Un tailleur et sa femme rentraient de promenade quand ils rencontrèrent un bossu d’une gaieté sans pareille.', 'A tailor and his wife were coming back from an outing when they met a hunchback of unrivalled cheerfulness.'),
     S('ضَحِكَا مِنْ نُكَتِهِ حَتَّى كَادَا يَبْكِيَان، فَدَعَوَاهُ إِلَى العَشَاء.', 'Ils rirent tant de ses plaisanteries qu’ils faillirent en pleurer, et ils l’invitèrent à dîner.', 'They laughed at his jokes until they almost cried, and invited him to dinner.'),
     S('وَبَيْنَمَا كَانَ الأَحْدَبُ يَأْكُلُ السَّمَكَ وَيَحْكِي، سَكَتَ فَجْأَة.', 'Tandis que le bossu mangeait du poisson en bavardant, il se tut soudain.', 'While the hunchback was eating fish and telling stories, he suddenly fell silent.'),
     S('كَانَتْ فِي حَلْقِهِ شَوْكَةٌ كَبِيرَة، فَسَقَطَ وَلَمْ يَتَحَرَّك.', 'Il avait une grosse arête dans la gorge : il tomba et ne bougea plus.', 'There was a big bone in his throat; he fell and did not move.')],
    [S('صَاحَ الخَيَّاط: «يَا لَهَا مِنْ مُصِيبَة! سَيُحْكَمُ عَلَيْنَا بِالمَوْت!»', 'Le tailleur s’écria : « Quel malheur ! On va nous condamner à mort ! »', 'The tailor cried: “What a disaster! We will be sentenced to death!”'),
     S('لَفَّتْهُ الزَّوْجَةُ بِغِطَاءٍ كَأَنَّهُ طِفْلٌ مَرِيض، وَحَمَلَاهُ إِلَى بَيْتِ الطَّبِيب.', 'La femme l’enveloppa dans une couverture comme un enfant malade, et ils le portèrent chez le médecin.', 'The wife wrapped him in a blanket as if he were a sick child, and they carried him to the doctor’s house.'),
     S('وَضَعَاهُ عَلَى الدَّرَجِ فِي الظَّلَام، ثُمَّ هَرَبَا خَوْفًا مِنَ العِقَاب.', 'Ils le déposèrent sur l’escalier, dans le noir, puis s’enfuirent par peur du châtiment.', 'They put him on the stairs in the dark, then fled for fear of punishment.'),
     S('خَرَجَ الطَّبِيبُ مُسْرِعًا، فَاصْطَدَمَ بِالأَحْدَبِ فَإِذَا بِهِ يَتَدَحْرَجُ إِلَى أَسْفَل.', 'Le médecin sortit en hâte, heurta le bossu, et voilà que celui-ci roula jusqu’en bas.', 'The doctor came out in a hurry, bumped into the hunchback, and lo and behold, he rolled all the way down.')],
  ], [W('نُزْهَة', 'promenade', 'outing'), W('مَرَح', 'gaieté', 'cheerfulness'), W('نُكَت', 'plaisanteries', 'jokes'), W('حَلْق', 'gorge', 'throat'), W('شَوْكَة', 'arête', 'fishbone'), W('مُصِيبَة', 'malheur', 'disaster'), W('لَفَّتْ', 'elle enveloppa', 'she wrapped'), W('يَتَدَحْرَجُ', 'il roule', 'he rolls')], [
    Q(('Pourquoi le bossu tombe-t-il ?', 'Why does the hunchback fall?'), [('Une arête est coincée dans sa gorge', 'A bone is stuck in his throat'), ('Il a trop ri', 'He has laughed too much'), ('Le tailleur l’a frappé', 'The tailor has hit him')]),
    Q(('Que fait le couple ensuite ?', 'What does the couple do next?'), [('Il l’abandonne chez le médecin', 'They leave him at the doctor’s'), ('Il appelle le juge', 'They call the judge'), ('Il le ramène chez lui', 'They take him home')])]),
  CH('ahdab-2', ('مِنْ سَطْحٍ إِلَى سُوق', 'D’un toit au marché', 'From a roof to the market'), [
    [S('قَالَ الطَّبِيبُ لِنَفْسِه: «لَوْلَا عَجَلَتِي لَبَقِيَ هٰذَا الرَّجُلُ حَيًّا!»', 'Le médecin se dit : « Sans ma précipitation, cet homme serait encore en vie ! »', 'The doctor said to himself: “But for my haste, this man would still be alive!”'),
     S('كَانَ جَارُهُ مُدِيرَ مَطْبَخِ السُّلْطَان، وَكَانَتِ القِطَطُ تَسْرِقُ لَحْمَهُ كُلَّ لَيْلَة.', 'Son voisin était l’intendant des cuisines du sultan, et les chats lui volaient sa viande chaque nuit.', 'His neighbour was the steward of the sultan’s kitchens, and cats stole his meat every night.'),
     S('فَأَنْزَلَ الطَّبِيبُ الأَحْدَبَ مِنَ السَّطْحِ إِلَى مَطْبَخِ الجَار، وَأَوْقَفَهُ أَمَامَ الجِدَار.', 'Le médecin descendit donc le bossu du toit dans la cuisine du voisin, et l’adossa au mur.', 'So the doctor lowered the hunchback from the roof into the neighbour’s kitchen, and stood him against the wall.'),
     S('رَأَى الجَارُ ظِلًّا فَظَنَّهُ لِصًّا، وَضَرَبَهُ بِعَصًا ضَرْبَةً وَاحِدَة.', 'Le voisin aperçut une ombre, la prit pour un voleur et lui donna un seul coup de bâton.', 'The neighbour saw a shadow, took it for a thief and hit it once with a stick.')],
    [S('وَلَمَّا اكْتَشَفَ أَنَّ «اللِّصَّ» لَا يَتَنَفَّس، حَمَلَهُ إِلَى السُّوقِ قَبْلَ الفَجْر.', 'Quand il découvrit que le « voleur » ne respirait plus, il le porta au marché avant l’aube.', 'When he found that the “thief” was not breathing, he carried him to the market before dawn.'),
     S('أَسْنَدَهُ إِلَى بَابِ دُكَّانٍ مُغْلَقٍ وَانْصَرَف.', 'Il l’appuya contre la porte d’une boutique fermée et s’en alla.', 'He propped him against the door of a closed shop and left.'),
     S('مَرَّ تَاجِرٌ كَانَ لَيْلُهُ طَوِيلًا وَشَرَابُهُ كَثِيرًا، فَتَوَهَّمَ أَنَّ الأَحْدَبَ يُرِيدُ سَرِقَةَ عِمَامَتِه.', 'Passa un marchand dont la nuit avait été longue et bien arrosée ; il se figura que le bossu voulait lui voler son turban.', 'A merchant came by, after a long night and much drinking; he imagined that the hunchback wanted to steal his turban.'),
     S('دَفَعَهُ وَصَرَخ، فَجَاءَ الحَارِسُ وَقَبَضَ عَلَى التَّاجِرِ قَبْلَ أَنْ يَفْهَمَ شَيْئًا.', 'Il le poussa et cria : le garde accourut et arrêta le marchand avant qu’il ait rien compris.', 'He pushed him and shouted; the guard came and arrested the merchant before he had understood a thing.')],
  ], [W('عَجَلَة', 'précipitation', 'haste'), W('سَطْح', 'toit, terrasse', 'roof'), W('ظِلّ', 'ombre', 'shadow'), W('عَصًا', 'bâton', 'stick'), W('يَتَنَفَّسُ', 'il respire', 'he breathes'), W('أَسْنَدَ', 'il appuya', 'he propped'), W('تَوَهَّمَ', 'il se figura à tort', 'he imagined'), W('قَبَضَ عَلَى', 'il arrêta', 'he arrested')], [
    Q(('Pour qui l’intendant prend-il le bossu ?', 'Who does the steward take the hunchback for?'), [('Pour un voleur', 'A thief'), ('Pour un chat', 'A cat'), ('Pour le médecin', 'The doctor')]),
    Q(('Qui est arrêté ?', 'Who is arrested?'), [('Le marchand', 'The merchant'), ('Le tailleur', 'The tailor'), ('Le garde', 'The guard')])]),
  CH('ahdab-3', ('أَنَا المُذْنِب!', 'C’est moi le coupable !', 'I am the guilty one!'), [
    [S('حُكِمَ عَلَى التَّاجِرِ بِالمَوْت، وَاجْتَمَعَ النَّاسُ فِي السَّاحَة.', 'Le marchand fut condamné à mort, et la foule se rassembla sur la place.', 'The merchant was sentenced to death, and people gathered in the square.'),
     S('عِنْدَئِذٍ صَاحَ مُدِيرُ المَطْبَخ: «أَطْلِقُوا سَرَاحَه! أَنَا الَّذِي ضَرَبَ الأَحْدَب!»', 'Alors l’intendant s’écria : « Relâchez-le ! C’est moi qui ai frappé le bossu ! »', 'Then the steward shouted: “Let him go! I am the one who hit the hunchback!”'),
     S('فَقَالَ الطَّبِيب: «بَلْ أَنَا المُذْنِب!» وَقَالَ الخَيَّاط: «لَا، أَنَا!»', 'Le médecin dit : « Non, c’est moi le coupable ! » Et le tailleur : « Non, moi ! »', 'The doctor said: “No, I am the guilty one!” And the tailor said: “No, I am!”'),
     S('لَمْ يَعْرِفِ القَاضِي مَاذَا يَفْعَل، فَلَمْ يَرَ فِي حَيَاتِهِ هٰذَا العَدَدَ مِنَ المُذْنِبِين.', 'Le juge ne savait que faire : de sa vie, il n’avait vu autant de coupables.', 'The judge did not know what to do: never in his life had he seen so many guilty men.')],
    [S('وَكَانَ بَيْنَ الحَاضِرِينَ حَلَّاقٌ عَجُوز، فَاقْتَرَبَ مِنَ الأَحْدَبِ وَنَظَرَ فِي فَمِهِ وَضَحِك.', 'Il y avait dans l’assistance un vieux barbier ; il s’approcha du bossu, regarda dans sa bouche et rit.', 'Among those present was an old barber; he went up to the hunchback, looked into his mouth and laughed.'),
     S('أَخْرَجَ مِنْ حَلْقِهِ الشَّوْكَة، فَعَطَسَ الأَحْدَبُ وَسَأَل: «هَلْ بَقِيَ سَمَك؟»', 'Il lui retira l’arête de la gorge : le bossu éternua et demanda : « Il reste du poisson ? »', 'He pulled the bone out of his throat; the hunchback sneezed and asked: “Is there any fish left?”'),
     S('ضَحِكَ السُّلْطَانُ نَفْسُه، وَأَمَرَ بِكِتَابَةِ القِصَّةِ بِمَاءِ الذَّهَب.', 'Le sultan lui-même éclata de rire, et ordonna qu’on écrive l’histoire en lettres d’or.', 'The sultan himself laughed, and ordered the story to be written in gold ink.'),
     S('وَمُنْذُ ذٰلِكَ اليَوْمِ يُقَالُ فِي المَدِينَة: لَا تَعْتَرِفْ قَبْلَ أَنْ تَسْأَلَ الحَلَّاق.', 'Et depuis ce jour, on dit en ville : n’avoue rien avant d’avoir demandé au barbier.', 'And since that day they say in the city: do not confess before asking the barber.')],
  ], [W('سَاحَة', 'place', 'square'), W('أَطْلِقُوا سَرَاحَه', 'relâchez-le', 'let him go'), W('مُذْنِب', 'coupable', 'guilty'), W('الحَاضِرُون', 'l’assistance', 'those present'), W('حَلَّاق', 'barbier, coiffeur', 'barber'), W('عَطَسَ', 'il éternua', 'he sneezed'), W('مَاءُ الذَّهَب', 'encre d’or', 'gold ink')], [
    Q(('Pourquoi le juge est-il perplexe ?', 'Why is the judge puzzled?'), [('Tout le monde s’accuse', 'Everyone confesses'), ('Personne ne parle', 'Nobody will talk'), ('Le bossu a disparu', 'The hunchback has vanished')]),
    Q(('Que découvre le barbier ?', 'What does the barber discover?'), [('Le bossu est vivant', 'The hunchback is alive'), ('Le marchand a menti', 'The merchant lied'), ('Le sultan est malade', 'The sultan is ill')])]),
], level='CIMAC1')

# ═════════════════════════ Le marchand et le djinn ═════════════════════════
TAJIR = STORY('tajir', 'ت', '#4B6B3A', ('التَّاجِرُ وَالجِنِّيّ', 'Le marchand et le djinn', 'The merchant and the djinn'),
  ('Un noyau jeté sans regarder, un an de répit, et trois vieillards qui savent ce que vaut une bonne histoire.', 'A stone thrown without looking, a year’s respite, and three old men who know what a good story is worth.'), [
  CH('tajir-1', ('نَوَاةُ تَمْرَة', 'Un noyau de datte', 'A date stone'), [
    [S('سَافَرَ تَاجِرٌ ثَرِيٌّ فِي يَوْمٍ شَدِيدِ الحَرّ، وَجَلَسَ يَسْتَرِيحُ تَحْتَ شَجَرَةِ جَوْز.', 'Un riche marchand voyageait par un jour de grande chaleur ; il s’assit pour se reposer sous un noyer.', 'A wealthy merchant was travelling on a scorching day, and sat down to rest under a walnut tree.'),
     S('أَكَلَ خُبْزًا وَتَمْرًا، وَرَمَى النَّوَاةَ بَعِيدًا دُونَ أَنْ يَنْظُر.', 'Il mangea du pain et des dattes, et jeta le noyau au loin sans regarder.', 'He ate some bread and dates, and threw the stone far away without looking.'),
     S('وَمَا لَبِثَ أَنِ ارْتَفَعَ مِنَ الأَرْضِ دُخَان، وَخَرَجَ مِنْهُ جِنِّيٌّ يَحْمِلُ سَيْفًا.', 'Bientôt une fumée s’éleva du sol, et il en sortit un djinn qui portait un sabre.', 'Before long smoke rose from the ground, and out of it came a djinn carrying a sword.'),
     S('قَالَ بِصَوْتٍ كَالرَّعْد: «قُمْ لِأَقْتُلَكَ كَمَا قَتَلْتَ ابْنِي!»', 'Il dit d’une voix de tonnerre : « Lève-toi, que je te tue comme tu as tué mon fils ! »', 'He said in a voice like thunder: “Get up, so that I may kill you as you killed my son!”')],
    [S('اِرْتَجَفَ التَّاجِر: «وَكَيْفَ قَتَلْتُهُ وَأَنَا لَمْ أَرَهُ؟»', 'Le marchand trembla : « Et comment l’aurais-je tué, moi qui ne l’ai pas vu ? »', 'The merchant trembled: “And how did I kill him, when I never saw him?”'),
     S('أَجَابَ الجِنِّيّ: «كَانَ يَمُرُّ مِنْ هُنَا، فَأَصَابَتْهُ النَّوَاةُ فِي صَدْرِه.»', 'Le djinn répondit : « Il passait par ici, et le noyau l’a frappé en pleine poitrine. »', 'The djinn answered: “He was passing by here, and the stone struck him in the chest.”'),
     S('أَدْرَكَ التَّاجِرُ أَنَّهُ لَا مَفَرَّ مِنَ المَوْت، فَطَلَبَ مُهْلَةً لِيَدْفَعَ دُيُونَهُ وَيُوَدِّعَ أَوْلَادَه.', 'Le marchand comprit qu’il n’échapperait pas à la mort ; il demanda un délai pour payer ses dettes et dire adieu à ses enfants.', 'The merchant realised there was no escaping death; he asked for time to pay his debts and bid his children farewell.'),
     S('فَكَّرَ الجِنِّيُّ ثُمَّ قَال: «لَكَ سَنَةٌ كَامِلَة، شَرِيطَةَ أَنْ تَعُودَ إِلَى هٰذِهِ الشَّجَرَةِ نَفْسِهَا.»', 'Le djinn réfléchit, puis dit : « Tu as une année entière, à condition de revenir à cet arbre même. »', 'The djinn thought, then said: “You have a whole year, on condition that you come back to this very tree.”')],
  ], [W('ثَرِيّ', 'riche', 'wealthy'), W('جَوْز', 'noix, noyer', 'walnut'), W('نَوَاة', 'noyau', 'stone, pit'), W('رَعْد', 'tonnerre', 'thunder'), W('صَدْر', 'poitrine', 'chest'), W('دُيُون', 'dettes', 'debts'), W('مُهْلَة', 'délai', 'respite'), W('شَرِيطَةَ أَنْ', 'à condition que', 'on condition that')], [
    Q(('De quoi le djinn accuse-t-il le marchand ?', 'What does the djinn accuse the merchant of?'), [('D’avoir tué son fils', 'Killing his son'), ('D’avoir volé des dattes', 'Stealing dates'), ('D’avoir coupé l’arbre', 'Cutting down the tree')]),
    Q(('Que demande le marchand ?', 'What does the merchant ask for?'), [('Un délai', 'More time'), ('De l’argent', 'Money'), ('Un sabre', 'A sword')])]),
  CH('tajir-2', ('الوَعْدُ دَيْن', 'Une promesse est une dette', 'A promise is a debt'), [
    [S('عَادَ التَّاجِرُ إِلَى بَيْتِه، فَدَفَعَ دُيُونَهُ وَوَزَّعَ مَالَهُ عَلَى الفُقَرَاء.', 'Le marchand rentra chez lui, paya ses dettes et distribua ses biens aux pauvres.', 'The merchant went home, paid his debts and gave his money to the poor.'),
     S('كُلَّمَا اقْتَرَبَ المَوْعِدُ زَادَ حُزْنُ أَوْلَادِه.', 'Plus la date approchait, plus la tristesse de ses enfants grandissait.', 'The closer the day came, the sadder his children grew.'),
     S('قَالَتْ زَوْجَتُه: «اِبْقَ! فَلَنْ يَجِدَكَ الجِنِّيُّ فِي هٰذِهِ المَدِينَةِ الكَبِيرَة.»', 'Sa femme lui dit : « Reste ! Le djinn ne te trouvera pas dans cette grande ville. »', 'His wife said: “Stay! The djinn will never find you in this big city.”'),
     S('أَجَاب: «رُبَّمَا، غَيْرَ أَنَّنِي سَأَجِدُ نَفْسِي كُلَّ صَبَاحٍ فِي المِرْآة.»', 'Il répondit : « Peut-être, mais moi, je me trouverai chaque matin dans le miroir. »', 'He answered: “Perhaps, but I will find myself in the mirror every morning.”')],
    [S('وَفِي اليَوْمِ المَوْعُودِ جَلَسَ تَحْتَ الشَّجَرَةِ يَبْكِي.', 'Au jour dit, il s’assit sous l’arbre en pleurant.', 'On the appointed day he sat under the tree, weeping.'),
     S('فَمَرَّ بِهِ ثَلَاثَةُ شُيُوخ: الأَوَّلُ مَعَهُ غَزَالَة، وَالثَّانِي مَعَهُ كَلْبَانِ أَسْوَدَان، وَالثَّالِثُ مَعَهُ بَغْلَة.', 'Trois vieillards passèrent : le premier avec une gazelle, le deuxième avec deux chiens noirs, le troisième avec une mule.', 'Three old men came by: the first with a gazelle, the second with two black dogs, the third with a mule.'),
     S('سَأَلُوهُ عَنْ حَالِه، فَلَمَّا سَمِعُوا قِصَّتَهُ قَالُوا: «لَا أَحَدَ يَفِي بِوَعْدٍ كَهٰذَا!»', 'Ils l’interrogèrent, et quand ils eurent entendu son histoire, ils dirent : « Personne ne tient une promesse pareille ! »', 'They asked what was wrong, and when they had heard his story they said: “Nobody keeps a promise like that!”'),
     S('ثُمَّ جَلَسُوا بِجَانِبِه، اِحْتِرَامًا لَهُ وَفُضُولًا.', 'Puis ils s’assirent à ses côtés, par respect pour lui et par curiosité.', 'Then they sat down beside him, out of respect and curiosity.')],
  ], [W('وَزَّعَ', 'il distribua', 'he gave out'), W('مَوْعِد', 'date, rendez-vous', 'appointed day'), W('مَوْعُود', 'promis, convenu', 'appointed'), W('شُيُوخ', 'vieillards', 'old men'), W('غَزَالَة', 'gazelle', 'gazelle'), W('بَغْلَة', 'mule', 'mule'), W('يَفِي', 'il tient (une promesse)', 'he keeps (a promise)')], [
    Q(('Pourquoi le marchand retourne-t-il vers l’arbre ?', 'Why does the merchant go back to the tree?'), [('Pour rester fidèle à lui-même', 'To stay true to himself'), ('Parce que sa femme l’exige', 'Because his wife insists'), ('Pour chercher un trésor', 'To look for treasure')]),
    Q(('Pourquoi les vieillards s’assoient-ils ?', 'Why do the old men sit down?'), [('Par respect et par curiosité', 'Out of respect and curiosity'), ('Parce qu’ils sont blessés', 'Because they are hurt'), ('Pour vendre leurs bêtes', 'To sell their animals')])]),
  CH('tajir-3', ('ثَلَاثُ قِصَصٍ وَحَيَاة', 'Trois histoires pour une vie', 'Three stories for one life'), [
    [S('ظَهَرَ الجِنِّيُّ وَالسَّيْفُ فِي يَدِه، فَقَبَّلَ الشَّيْخُ الأَوَّلُ الأَرْضَ أَمَامَه.', 'Le djinn parut, le sabre à la main ; le premier vieillard baisa la terre devant lui.', 'The djinn appeared, sword in hand; the first old man kissed the ground before him.'),
     S('قَال: «يَا مَلِكَ الجِنّ، إِذَا أَعْجَبَتْكَ قِصَّتِي فَهَلْ تَهَبُنِي ثُلُثَ حَيَاةِ هٰذَا الرَّجُل؟»', 'Il dit : « Roi des djinns, si mon histoire te plaît, m’accorderas-tu un tiers de la vie de cet homme ? »', 'He said: “King of the djinn, if you like my story, will you grant me a third of this man’s life?”'),
     S('وَافَقَ الجِنِّيُّ ضَاحِكًا، إِذْ لَمْ يَكُنْ يَخَافُ مِنَ القِصَص.', 'Le djinn accepta en riant, car il ne craignait pas les histoires.', 'The djinn agreed with a laugh, since he was not afraid of stories.'),
     S('حَكَى الشَّيْخُ أَنَّ الغَزَالَةَ كَانَتِ امْرَأَةً مَسَخَهَا السِّحْر، فَنَسِيَ الجِنِّيُّ سَيْفَه.', 'Le vieillard raconta que la gazelle était une femme métamorphosée par un sortilège : le djinn en oublia son sabre.', 'The old man told how the gazelle was a woman transformed by magic, and the djinn forgot his sword.')],
    [S('وَحَكَى الثَّانِي عَنْ أَخَوَيْهِ الخَائِنَيْنِ اللَّذَيْنِ أَصْبَحَا كَلْبَيْنِ، فَقَالَ الجِنِّيّ: «لَكَ الثُّلُثُ الثَّانِي.»', 'Le deuxième parla de ses deux frères perfides, devenus chiens, et le djinn dit : « Le deuxième tiers est à toi. »', 'The second told of his two treacherous brothers who became dogs, and the djinn said: “The second third is yours.”'),
     S('أَمَّا الثَّالِثُ فَكَانَتْ قِصَّتُهُ أَغْرَبَ مِنَ القِصَّتَيْنِ مَعًا.', 'Quant au troisième, son histoire était plus étrange que les deux autres réunies.', 'As for the third, his story was stranger than the other two put together.'),
     S('سَكَتَ الجِنِّيُّ طَوِيلًا ثُمَّ قَال: «خُذُوه! لَقَدْ دَفَعْتُمْ ثَمَنَهُ كَلَامًا.»', 'Le djinn resta longtemps silencieux, puis il dit : « Prenez-le ! Vous l’avez payé en paroles. »', 'The djinn was silent for a long time, then said: “Take him! You have paid for him in words.”'),
     S('وَهٰكَذَا نَجَا التَّاجِر، وَلَمْ يَرْمِ بَعْدَ ذٰلِكَ اليَوْمِ نَوَاةً دُونَ أَنْ يَعْتَذِرَ لِلْهَوَاء.', 'C’est ainsi que le marchand fut sauvé ; et depuis ce jour, il ne jeta plus un noyau sans s’excuser auprès de l’air.', 'And so the merchant was saved; and from that day on, he never threw a date stone without apologising to the air.')],
  ], [W('قَبَّلَ', 'il baisa', 'he kissed'), W('تَهَبُ', 'tu accordes', 'you grant'), W('ثُلُث', 'tiers', 'third'), W('مَسَخَ', 'il métamorphosa', 'he transformed'), W('خَائِن', 'traître', 'treacherous'), W('أَغْرَب', 'plus étrange', 'stranger'), W('نَجَا', 'il en réchappa', 'he was saved')], [
    Q(('Que propose le premier vieillard ?', 'What does the first old man suggest?'), [('Une histoire contre un tiers de vie', 'A story for a third of a life'), ('Sa gazelle contre le sabre', 'His gazelle for the sword'), ('De mourir à sa place', 'To die in his place')]),
    Q(('Comment les vieillards ont-ils « payé » ?', 'How did the old men “pay”?'), [('Avec des mots', 'With words'), ('Avec de l’or', 'With gold'), ('Avec leurs bêtes', 'With their animals')])]),
], level='CIMAC1')

# ═════════════════════════ Les trois cadeaux ═════════════════════════
HADAYA = STORY('hadaya', 'ث', '#6A4C93', ('الهَدَايَا الثَّلَاث', 'Les trois cadeaux', 'The three gifts'),
  ('Un tapis, un tube et une pomme sauvent la même princesse. Lequel des trois princes a le plus de mérite ?', 'A carpet, a tube and an apple save the same princess. Which of the three princes deserves the most credit?'), [
  CH('hadaya-1', ('أَعْجَبُ شَيْءٍ فِي الدُّنْيَا', 'La chose la plus étonnante du monde', 'The most amazing thing in the world'), [
    [S('كَانَ لِسُلْطَانِ الهِنْدِ ثَلَاثَةُ أَبْنَاءٍ يُحِبُّونَ الأَمِيرَةَ نَفْسَهَا، نُورَ النَّهَار.', 'Le sultan de l’Inde avait trois fils qui aimaient la même princesse, Lumière-du-Jour.', 'The sultan of India had three sons who loved the same princess, Light of Day.'),
     S('قَالَ لَهُمْ أَبُوهُم: «مَنْ يَعُدْ بِأَعْجَبِ شَيْءٍ فِي الدُّنْيَا يَتَزَوَّجْهَا.»', 'Leur père leur dit : « Celui qui reviendra avec la chose la plus étonnante du monde l’épousera. »', 'Their father told them: “Whoever comes back with the most amazing thing in the world shall marry her.”'),
     S('لَمْ يَسْأَلْ أَحَدٌ الأَمِيرَةَ عَنْ رَأْيِهَا، وَكَانَ ذٰلِكَ أَوَّلَ خَطَأ.', 'Personne ne demanda son avis à la princesse, et ce fut la première erreur.', 'Nobody asked the princess what she thought, and that was the first mistake.'),
     S('سَافَرَ الإِخْوَةُ مَعًا، ثُمَّ افْتَرَقُوا عِنْدَ خَانٍ وَاتَّفَقُوا عَلَى اللِّقَاءِ فِيهِ بَعْدَ سَنَة.', 'Les frères partirent ensemble, puis se séparèrent devant une auberge, où ils convinrent de se retrouver un an plus tard.', 'The brothers set out together, then parted at an inn where they agreed to meet a year later.')],
    [S('اِشْتَرَى حُسَيْنٌ بِسَاطًا قَدِيمًا، يَنْقُلُ صَاحِبَهُ إِلَى حَيْثُ يُرِيدُ فِي لَحْظَة.', 'Hussein acheta un vieux tapis qui transporte son propriétaire où il veut, en un instant.', 'Hussein bought an old carpet that takes its owner wherever they want in a moment.'),
     S('وَوَجَدَ عَلِيٌّ أُنْبُوبًا مِنَ العَاج، مَنْ يَنْظُرْ فِيهِ يَرَ مَا يَتَمَنَّى وَلَوْ كَانَ فِي آخِرِ الأَرْض.', 'Ali trouva un tube d’ivoire : qui regarde dedans voit ce qu’il souhaite, fût-ce au bout de la terre.', 'Ali found an ivory tube: whoever looks through it sees whatever they wish, even at the end of the earth.'),
     S('أَمَّا أَحْمَدُ فَدَفَعَ كُلَّ مَالِهِ ثَمَنًا لِتُفَّاحَةٍ تَشْفِي رَائِحَتُهَا كُلَّ مَرِيض.', 'Quant à Ahmed, il dépensa tout son argent pour une pomme dont l’odeur guérit tous les malades.', 'As for Ahmed, he spent all his money on an apple whose scent heals the sick.'),
     S('وَكَانَ كُلٌّ مِنْهُمْ وَاثِقًا بِأَنَّهُ سَيَفُوز.', 'Et chacun d’eux était certain de gagner.', 'And each of them was sure he would win.')],
  ], [W('أَعْجَب', 'plus étonnant', 'more amazing'), W('خَطَأ', 'erreur', 'mistake'), W('خَان', 'auberge (de caravane)', 'inn, caravanserai'), W('اِفْتَرَقُوا', 'ils se séparèrent', 'they parted'), W('بِسَاط', 'tapis', 'carpet'), W('أُنْبُوب', 'tube', 'tube'), W('عَاج', 'ivoire', 'ivory'), W('تَشْفِي', 'elle guérit', 'it heals')], [
    Q(('Quelle est la première erreur ?', 'What is the first mistake?'), [('N’avoir pas consulté la princesse', 'Not asking the princess'), ('Être partis ensemble', 'Setting out together'), ('Avoir dépensé trop d’argent', 'Spending too much money')]),
    Q(('Que fait le tube d’ivoire ?', 'What does the ivory tube do?'), [('Il montre ce qu’on souhaite voir', 'It shows what you wish to see'), ('Il guérit les malades', 'It heals the sick'), ('Il vole', 'It flies')])]),
  CH('hadaya-2', ('سَاعَةٌ وَاحِدَة', 'Une seule heure', 'A single hour'), [
    [S('بَعْدَ سَنَةٍ اجْتَمَعَ الإِخْوَةُ فِي الخَان، وَأَخَذَ كُلُّ وَاحِدٍ يَفْتَخِرُ بِهَدِيَّتِه.', 'Un an après, les frères se retrouvèrent à l’auberge, et chacun se mit à vanter son cadeau.', 'A year later the brothers met at the inn, and each began to boast about his gift.'),
     S('نَظَرَ أَحْمَدُ فِي الأُنْبُوبِ فَاصْفَرَّ وَجْهُه: كَانَتْ نُورُ النَّهَارِ عَلَى وَشْكِ المَوْت.', 'Ahmed regarda dans le tube et pâlit : Lumière-du-Jour était sur le point de mourir.', 'Ahmed looked through the tube and turned pale: Light of Day was about to die.'),
     S('قَال: «لَنْ تَعِيشَ أَكْثَرَ مِنْ سَاعَة! تُفَّاحَتِي تَشْفِيهَا، لٰكِنَّنَا عَلَى بُعْدِ أَلْفِ مِيل!»', 'Il dit : « Elle ne vivra pas plus d’une heure ! Ma pomme peut la guérir, mais nous sommes à mille lieues ! »', 'He said: “She will not live more than an hour! My apple can heal her, but we are a thousand miles away!”'),
     S('فَفَرَشَ حُسَيْنٌ بِسَاطَهُ دُونَ أَنْ يَقُولَ كَلِمَة.', 'Alors Hussein, sans dire un mot, étendit son tapis.', 'Then Hussein spread out his carpet without saying a word.')],
    [S('جَلَسَ ثَلَاثَتُهُمْ عَلَيْه، وَأَغْمَضُوا عُيُونَهُم، فَإِذَا بِهِمْ فِي غُرْفَةِ الأَمِيرَة.', 'Tous trois s’y assirent, fermèrent les yeux, et les voilà dans la chambre de la princesse.', 'All three sat on it and closed their eyes, and there they were in the princess’s room.'),
     S('كَانَ الأَطِبَّاءُ قَدْ خَرَجُوا، وَلَا أَحَدَ يَتَكَلَّم.', 'Les médecins étaient déjà sortis, et personne ne parlait.', 'The doctors had already left, and nobody was speaking.'),
     S('قَرَّبَ أَحْمَدُ التُّفَّاحَةَ مِنْ وَجْهِهَا، فَتَنَفَّسَتْ وَفَتَحَتْ عَيْنَيْهَا.', 'Ahmed approcha la pomme de son visage : elle respira et ouvrit les yeux.', 'Ahmed held the apple close to her face; she breathed and opened her eyes.'),
     S('نَظَرَتْ إِلَى الثَّلَاثَةِ وَقَالَتْ: «لِمَاذَا تَجْلِسُونَ عَلَى البِسَاطِ بِأَحْذِيَتِكُمْ؟»', 'Elle regarda les trois frères et dit : « Pourquoi êtes-vous assis sur le tapis avec vos chaussures ? »', 'She looked at the three of them and said: “Why are you sitting on the carpet with your shoes on?”')],
  ], [W('يَفْتَخِرُ', 'il se vante', 'he boasts'), W('اِصْفَرَّ', 'il pâlit (jaunit)', 'he turned pale'), W('عَلَى وَشْكِ', 'sur le point de', 'about to'), W('فَرَشَ', 'il étendit', 'he spread out'), W('أَغْمَضُوا', 'ils fermèrent (les yeux)', 'they closed (their eyes)'), W('قَرَّبَ', 'il approcha', 'he brought close'), W('أَحْذِيَة', 'chaussures', 'shoes')], [
    Q(('Comment les frères apprennent-ils la maladie de la princesse ?', 'How do the brothers learn that the princess is ill?'), [('Grâce au tube', 'Thanks to the tube'), ('Par une lettre', 'From a letter'), ('Par un médecin', 'From a doctor')]),
    Q(('Que fait la princesse en se réveillant ?', 'What does the princess do when she wakes up?'), [('Elle leur reproche leurs chaussures', 'She tells them off about their shoes'), ('Elle choisit un mari', 'She chooses a husband'), ('Elle se met à pleurer', 'She starts to cry')])]),
  CH('hadaya-3', ('لِمَنِ الفَضْل؟', 'À qui le mérite ?', 'Who gets the credit?'), [
    [S('قَالَ عَلِيّ: «لَوْلَا أُنْبُوبِي لَمَا عَرَفْنَا شَيْئًا.»', 'Ali dit : « Sans mon tube, nous n’aurions rien su. »', 'Ali said: “But for my tube, we would have known nothing.”'),
     S('قَالَ حُسَيْن: «وَلَوْلَا بِسَاطِي لَوَصَلْنَا بَعْدَ مَوْتِهَا.»', 'Hussein dit : « Et sans mon tapis, nous serions arrivés après sa mort. »', 'Hussein said: “And but for my carpet, we would have arrived after her death.”'),
     S('قَالَ أَحْمَد: «وَلَوْلَا التُّفَّاحَةُ لَمَا نَفَعَنَا هٰذَا وَلَا ذَاك.»', 'Ahmed dit : « Et sans la pomme, ni l’un ni l’autre ne nous aurait servi. »', 'Ahmed said: “And but for the apple, neither of them would have been any use.”'),
     S('حَارَ السُّلْطَان: فَالهَدَايَا الثَّلَاثُ مُتَسَاوِيَة، وَالحُجَجُ أَيْضًا.', 'Le sultan resta perplexe : les trois cadeaux se valaient, et les arguments aussi.', 'The sultan was perplexed: the three gifts were equal, and so were the arguments.')],
    [S('عِنْدَئِذٍ قَالَتْ نُورُ النَّهَار: «نَسِيتُمْ سُؤَالًا وَاحِدًا: مَاذَا أُرِيدُ أَنَا؟»', 'Alors Lumière-du-Jour dit : « Vous avez oublié une question : et moi, qu’est-ce que je veux ? »', 'Then Light of Day said: “You have forgotten one question: what do I want?”'),
     S('سَادَ الصَّمْتُ فِي القَاعَة، ثُمَّ ابْتَسَمَ السُّلْطَانُ وَتَرَكَ لَهَا القَرَار.', 'Le silence se fit dans la salle ; puis le sultan sourit et lui laissa la décision.', 'Silence fell in the hall; then the sultan smiled and left the decision to her.'),
     S('طَلَبَتِ البِسَاطَ لِتَرَى العَالَم، وَالأُنْبُوبَ لِتَرَى أَهْلَهَا مِنْ بَعِيد.', 'Elle demanda le tapis pour voir le monde, et le tube pour voir sa famille de loin.', 'She asked for the carpet to see the world, and the tube to see her family from afar.'),
     S('أَمَّا التُّفَّاحَةُ فَأَعْطَتْهَا لِلْمُسْتَشْفَى، إِذْ لَا يَحِقُّ لِأَحَدٍ أَنْ يَحْتَفِظَ بِالشِّفَاءِ لِنَفْسِه.', 'Quant à la pomme, elle la donna à l’hôpital, car nul n’a le droit de garder la guérison pour soi.', 'As for the apple, she gave it to the hospital, since nobody has the right to keep healing to themselves.')],
  ], [W('فَضْل', 'mérite', 'credit, merit'), W('لَوْلَا', 'sans, n’eût été', 'but for'), W('نَفَعَ', 'il servit, fut utile', 'it was of use'), W('حَارَ', 'il fut perplexe', 'he was perplexed'), W('مُتَسَاوٍ', 'égal', 'equal'), W('سَادَ', 'il régna', 'it prevailed'), W('شِفَاء', 'guérison', 'healing')], [
    Q(('Pourquoi le sultan ne peut-il pas choisir ?', 'Why can’t the sultan choose?'), [('Les trois cadeaux étaient nécessaires', 'All three gifts were needed'), ('Il a perdu la mémoire', 'He has lost his memory'), ('Les princes sont partis', 'The princes have left')]),
    Q(('Que décide la princesse pour la pomme ?', 'What does the princess decide about the apple?'), [('Elle la donne à l’hôpital', 'She gives it to the hospital'), ('Elle la mange', 'She eats it'), ('Elle la rend à Ahmed', 'She gives it back to Ahmed')])]),
], level='CIMAC1')

# ═════════════════════════ La montagne d'aimant ═════════════════════════
JABAL = STORY('jabal', 'ج', '#2F5D73', ('جَبَلُ المَغْنَاطِيس', 'La montagne d’aimant', 'The magnetic mountain'),
  ('Au milieu de la mer, une montagne arrache les clous des navires. Un seul homme en revient, et il en rapporte une énigme.', 'In the middle of the sea, a mountain pulls the nails out of ships. Only one man comes back, and he brings a riddle with him.'), [
  CH('jabal-1', ('المَسَامِيرُ تَطِير', 'Les clous s’envolent', 'The nails fly away'), [
    [S('كَانَ عَجِيبٌ مَلِكًا مُولَعًا بِالبَحْر، يَعْرِفُ مِنَ السُّفُنِ أَكْثَرَ مِمَّا يَعْرِفُ مِنَ النَّاس.', 'Ajib était un roi passionné de la mer ; il connaissait mieux les navires que les gens.', 'Ajib was a king who was passionate about the sea; he knew more about ships than about people.'),
     S('أَبْحَرَ يَوْمًا بِعَشْرِ سُفُن، فَهَبَّتْ عَاصِفَةٌ أَبْعَدَتْهُ عَنْ طَرِيقِه.', 'Un jour, il prit la mer avec dix navires ; une tempête se leva et l’écarta de sa route.', 'One day he set sail with ten ships; a storm blew up and drove him off course.'),
     S('وَفِي الصَّبَاحِ صَعِدَ البَحَّارُ إِلَى أَعْلَى السَّارِيَةِ ثُمَّ نَزَلَ يَبْكِي.', 'Au matin, le marin grimpa en haut du mât, puis redescendit en pleurant.', 'In the morning the sailor climbed to the top of the mast, then came down weeping.'),
     S('قَال: «أَرَى جَبَلًا أَسْوَد. إِنَّهُ جَبَلُ المَغْنَاطِيس، وَلَا نَجَاةَ لَنَا مِنْه!»', 'Il dit : « Je vois une montagne noire. C’est la montagne d’aimant, et nous n’y échapperons pas ! »', 'He said: “I see a black mountain. It is the magnetic mountain, and there is no escape for us!”')],
    [S('كُلَّمَا اقْتَرَبَتِ السُّفُنُ زَادَتْ سُرْعَتُهَا، وَلَوْ أَنَّ الرِّيحَ كَانَتْ سَاكِنَة.', 'Plus les navires approchaient, plus leur vitesse augmentait, alors même que le vent était tombé.', 'The closer the ships came, the faster they went, even though the wind had dropped.'),
     S('وَفَجْأَةً خَرَجَتِ المَسَامِيرُ مِنَ الخَشَبِ وَطَارَتْ نَحْوَ الجَبَلِ كَأَنَّهَا نَحْل.', 'Soudain, les clous sortirent du bois et s’envolèrent vers la montagne comme des abeilles.', 'Suddenly the nails came out of the wood and flew towards the mountain like bees.'),
     S('تَفَكَّكَتِ السُّفُنُ فِي لَحْظَة، مِمَّا أَدَّى إِلَى غَرَقِ الجَمِيعِ مَا عَدَا المَلِك.', 'Les navires se disloquèrent en un instant, ce qui causa la noyade de tous, sauf du roi.', 'The ships fell apart in a moment, which caused everyone to drown except the king.'),
     S('تَمَسَّكَ عَجِيبٌ بِلَوْحٍ خَشَبِيّ، وَدَفَعَتْهُ الأَمْوَاجُ إِلَى الصُّخُور.', 'Ajib s’agrippa à une planche, et les vagues le poussèrent contre les rochers.', 'Ajib clung to a wooden plank, and the waves pushed him to the rocks.')],
  ], [W('مُولَع', 'passionné', 'passionate'), W('أَبْحَرَ', 'il prit la mer', 'he set sail'), W('سَارِيَة', 'mât', 'mast'), W('مَغْنَاطِيس', 'aimant', 'magnet'), W('مَسَامِير', 'clous', 'nails'), W('تَفَكَّكَ', 'il se disloqua', 'it fell apart'), W('تَمَسَّكَ', 'il s’agrippa', 'he clung'), W('أَمْوَاج', 'vagues', 'waves')], [
    Q(('Pourquoi les navires se disloquent-ils ?', 'Why do the ships fall apart?'), [('La montagne attire leurs clous', 'The mountain attracts their nails'), ('Ils heurtent un rocher', 'They hit a rock'), ('Le bois est trop vieux', 'The wood is too old')]),
    Q(('Comment Ajib survit-il ?', 'How does Ajib survive?'), [('Il s’agrippe à une planche', 'He clings to a plank'), ('Il vole avec les clous', 'He flies with the nails'), ('Un marin le porte', 'A sailor carries him')])]),
  CH('jabal-2', ('فَارِسُ النُّحَاس', 'Le cavalier de cuivre', 'The copper horseman'), [
    [S('صَعِدَ المَلِكُ دَرَجًا ضَيِّقًا حَتَّى الذِّرْوَة، وَكَانَ يَتَوَقَّفُ عِنْدَ كُلِّ خُطْوَةٍ خَوْفًا مِنَ السُّقُوط.', 'Le roi monta un escalier étroit jusqu’au sommet, s’arrêtant à chaque pas par peur de tomber.', 'The king climbed a narrow staircase to the summit, stopping at every step for fear of falling.'),
     S('وَجَدَ هُنَاكَ قُبَّةً عَلَيْهَا فَارِسٌ مِنْ نُحَاس، وَعَلَى صَدْرِهِ كَلِمَاتٌ مَحْفُورَة.', 'Il y trouva une coupole surmontée d’un cavalier de cuivre qui portait des mots gravés sur la poitrine.', 'There he found a dome topped by a copper horseman, with words carved on his chest.'),
     S('نَامَ مِنَ التَّعَب، فَسَمِعَ فِي الحُلْمِ صَوْتًا يَقُول: «اُحْفُرْ تَحْتَ قَدَمَيْك!»', 'Il s’endormit de fatigue et entendit en rêve une voix lui dire : « Creuse sous tes pieds ! »', 'He fell asleep from exhaustion, and in a dream he heard a voice say: “Dig beneath your feet!”'),
     S('«سَتَجِدُ قَوْسًا وَثَلَاثَةَ سِهَام. مَا دَامَ الفَارِسُ وَاقِفًا فَسَتَغْرَقُ السُّفُن.»', '« Tu trouveras un arc et trois flèches. Tant que le cavalier sera debout, les navires sombreront. »', '“You will find a bow and three arrows. As long as the horseman stands, ships will sink.”')],
    [S('اِسْتَيْقَظَ وَحَفَر، فَإِذَا بِالقَوْسِ وَالسِّهَامِ تَحْتَ التُّرَاب.', 'Il se réveilla, creusa, et voilà l’arc et les flèches sous la terre.', 'He woke and dug, and there were the bow and arrows beneath the soil.'),
     S('أَخْطَأَ السَّهْمُ الأَوَّل، وَكَادَ الثَّانِي يُصِيبُ الهَدَف.', 'La première flèche manqua son but, et la deuxième faillit le toucher.', 'The first arrow missed, and the second almost hit the target.'),
     S('تَذَكَّرَ عَجِيبٌ بَحَّارَتَهُ وَاحِدًا وَاحِدًا، ثُمَّ أَطْلَقَ السَّهْمَ الثَّالِث.', 'Ajib se rappela ses marins, un par un, puis décocha la troisième flèche.', 'Ajib remembered his sailors one by one, then shot the third arrow.'),
     S('سَقَطَ الفَارِسُ فِي البَحْر، وَبَدَأَتِ المِيَاهُ تَرْتَفِعُ تَدْرِيجِيًّا نَحْوَ القِمَّة.', 'Le cavalier tomba dans la mer, et les eaux se mirent à monter peu à peu vers le sommet.', 'The horseman fell into the sea, and the waters began to rise gradually towards the peak.')],
  ], [W('ذِرْوَة', 'sommet', 'summit'), W('قُبَّة', 'coupole', 'dome'), W('نُحَاس', 'cuivre', 'copper'), W('مَحْفُور', 'gravé, creusé', 'carved'), W('سِهَام', 'flèches', 'arrows'), W('مَا دَامَ', 'tant que', 'as long as'), W('أَخْطَأَ', 'il manqua, se trompa', 'it missed'), W('قِمَّة', 'cime', 'peak')], [
    Q(('Que lui conseille la voix ?', 'What does the voice advise?'), [('De creuser', 'To dig'), ('De sauter', 'To jump'), ('De prier le cavalier', 'To beg the horseman')]),
    Q(('Combien de flèches Ajib tire-t-il ?', 'How many arrows does Ajib shoot?'), [('Trois', 'Three'), ('Une', 'One'), ('Dix', 'Ten')])]),
  CH('jabal-3', ('الشَّرْطُ الأَخِير', 'La dernière condition', 'The last condition'), [
    [S('ظَهَرَ عَلَى المَاءِ زَوْرَقٌ يُجَدِّفُ فِيهِ رَجُلٌ مِنْ نُحَاس، لَا يَنْظُرُ وَلَا يَتَكَلَّم.', 'Une barque parut sur l’eau, où ramait un homme de cuivre qui ne regardait ni ne parlait.', 'A boat appeared on the water, rowed by a copper man who neither looked nor spoke.'),
     S('كَانَ الصَّوْتُ قَدْ حَذَّرَهُ فِي الحُلْم: «اِرْكَبْ مَعَه، شَرِيطَةَ أَلَّا تَقُولَ كَلِمَةً وَاحِدَة.»', 'La voix l’avait prévenu en rêve : « Embarque avec lui, à condition de ne pas dire un seul mot. »', 'The voice had warned him in the dream: “Go with him, on condition that you do not say a single word.”'),
     S('مَرَّتْ عَشَرَةُ أَيَّامٍ وَالمَلِكُ صَامِت، حَتَّى رَأَى مِنْ بَعِيدٍ شَاطِئَ بِلَادِه.', 'Dix jours passèrent, le roi gardant le silence, jusqu’à ce qu’il aperçût au loin le rivage de son pays.', 'Ten days went by with the king silent, until he saw the shore of his country in the distance.'),
     S('مِنْ فَرَحِهِ نَسِيَ الشَّرْطَ وَصَاح: «شُكْرًا، يَا صَدِيقِي!»', 'Dans sa joie, il oublia la condition et s’écria : « Merci, mon ami ! »', 'In his joy he forgot the condition and cried: “Thank you, my friend!”')],
    [S('اِنْقَلَبَ الزَّوْرَقُ عَلَى الفَوْر، وَغَاصَ الرَّجُلُ النُّحَاسِيُّ إِلَى الأَعْمَاق.', 'Aussitôt la barque se retourna, et l’homme de cuivre s’enfonça dans les profondeurs.', 'At once the boat overturned, and the copper man sank to the depths.'),
     S('سَبَحَ عَجِيبٌ يَوْمًا وَلَيْلَة، وَوَصَلَ إِلَى الشَّاطِئِ وَهُوَ لَا يَكَادُ يَتَنَفَّس.', 'Ajib nagea un jour et une nuit, et atteignit le rivage respirant à peine.', 'Ajib swam for a day and a night, and reached the shore hardly breathing.'),
     S('وَمُنْذُ ذٰلِكَ العَام، تَمُرُّ السُّفُنُ هُنَاكَ بِسَلَام، وَلَا يَعْرِفُ البَحَّارَةُ لِمَنِ الفَضْل.', 'Depuis cette année-là, les navires y passent en paix, et les marins ne savent pas à qui ils le doivent.', 'Since that year, ships have passed there in peace, and sailors do not know whom to thank.'),
     S('أَمَّا المَلِكُ فَكَانَ يَقُول: «لَا أَنْدَمُ عَلَى كَلِمَةِ شُكْر، وَلَوْ كَلَّفَتْنِي زَوْرَقًا.»', 'Quant au roi, il disait : « Je ne regrette pas un mot de remerciement, m’eût-il coûté une barque. »', 'As for the king, he used to say: “I do not regret a word of thanks, even if it cost me a boat.”')],
  ], [W('زَوْرَق', 'barque', 'small boat'), W('يُجَدِّفُ', 'il rame', 'he rows'), W('أَلَّا', 'de ne pas', 'not to'), W('شَاطِئ', 'rivage', 'shore'), W('اِنْقَلَبَ', 'il se retourna', 'it overturned'), W('غَاصَ', 'il s’enfonça, plongea', 'he sank'), W('أَعْمَاق', 'profondeurs', 'depths'), W('كَلَّفَ', 'il coûta', 'it cost')], [
    Q(('Pourquoi la barque se retourne-t-elle ?', 'Why does the boat overturn?'), [('Le roi a parlé', 'The king spoke'), ('Une vague l’a frappée', 'A wave hit it'), ('Le rameur s’est endormi', 'The rower fell asleep')]),
    Q(('Que pense le roi à la fin ?', 'What does the king think in the end?'), [('Remercier valait bien une barque', 'Giving thanks was worth a boat'), ('Il aurait dû se taire', 'He should have kept quiet'), ('La mer est trop dangereuse', 'The sea is too dangerous')])]),
], level='CIMAC1')

AR_STORIES = [SHAHRAZAD, SINDIBAD, ALIBABA, ALADDIN, JUHA, SAYYAD, HULM, NAIM, MARUF, KHAWAJA, FARIZAD, BUHAYRA, BADR, FARAS, BURJ, YAMLIKHA, BUDUR, AHDAB, TAJIR, HADAYA, JABAL]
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
