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

AR_STORIES = [SHAHRAZAD, SINDIBAD, ALIBABA, ALADDIN, JUHA, SAYYAD, HULM, NAIM, MARUF]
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
