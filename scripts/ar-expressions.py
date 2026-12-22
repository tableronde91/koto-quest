# Onglet Expressions en arabe littéraire (content/expressions/expressions-ar.json), français + anglais.
# Politesse, vie quotidienne, expressions imagées et proverbes. Tout est vocalisé ; la translittération est calculée.
# Usage : python3 scripts/ar-expressions.py
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from ar_common import ROOT, DICO, P_DICT, t, translit
import kq_content

def E(slug, front, meaning, note, register, example=None):
    it = {'slug': 'arx-' + slug, 'kind': 'vocabulary', 'front': front, 'reading': translit(front), 'romaji': None,
          'meaning': t(meaning), 'note': t(note), 'register': register}
    if example:
        ar, fr, en = example
        it['example'] = {'jp': ar, 'reading': translit(ar), 'fr': t((fr, en))}
    return it

def TH(slug, glyph, title, description, expressions):
    return {'slug': slug, 'glyph': glyph, 'title': t(title), 'description': t(description), 'expressions': expressions}

THEMES = [
  TH('ar-politesse', '❀', ('Politesse et souhaits', 'Politeness and wishes'), ('En arabe, chaque politesse appelle sa réponse, souvent plus généreuse que la première.', 'In Arabic, every courtesy calls for a reply, often more generous than the first.'), [
    E('ahlan', 'أَهْلًا وَسَهْلًا!', ('bienvenue ! (en arabe)', 'welcome! (in Arabic)'), ('Mot à mot : « [tu es venu chez] les tiens, et [ta route est] facile ». Réponse : أَهْلًا بِكَ.', 'Literally: “[you have come to] your own people, and [your road is] easy”. Reply: أَهْلًا بِكَ.'), 'polite', ('أَهْلًا وَسَهْلًا فِي بَيْتِي!', 'Bienvenue chez moi !', 'Welcome to my home!')),
    E('kayfa', 'كَيْفَ الحَال؟', ('comment ça va ? (en arabe)', 'how are you? (in Arabic)'), ('On répond بِخَيْر (« en bien »), souvent suivi de الحَمْدُ لِلّٰه.', 'The answer is بِخَيْر (“in good”), often followed by الحَمْدُ لِلّٰه.'), 'neutral', ('كَيْفَ الحَالُ يَا سَمِير؟', 'Comment ça va, Samir ?', 'How are you, Samir?')),
    E('tasharraftu', 'تَشَرَّفْنَا!', ('enchanté·e ! (« nous voilà honorés »)', 'pleased to meet you! (“we are honoured”)'), ('On le dit en apprenant le nom de quelqu’un, la main sur le cœur.', 'Said when you learn someone’s name, hand on heart.'), 'polite'),
    E('hana', 'بِالهَنَاءِ وَالشِّفَاء!', ('bon appétit ! (« joie et santé »)', 'enjoy your meal! (“joy and health”)'), ('Se dit à ceux qui mangent ou qui viennent de manger.', 'Said to people who are eating or have just eaten.'), 'polite'),
    E('mabruk', 'مَبْرُوك!', ('félicitations ! (en arabe)', 'congratulations! (in Arabic)'), ('Pour un examen, un mariage, une voiture neuve ou même une coupe de cheveux.', 'For an exam, a wedding, a new car or even a haircut.'), 'casual', ('مَبْرُوك! السَّيَّارَةُ جَمِيلَةٌ جِدًّا.', 'Félicitations ! La voiture est très belle.', 'Congratulations! The car is very beautiful.')),
    E('liqa', 'إِلَى اللِّقَاء!', ('à la prochaine ! (en arabe)', 'until we meet again! (in Arabic)'), ('Mot à mot « jusqu’à la rencontre ». Plus neutre que مَعَ السَّلَامَة.', 'Literally “until the meeting”. More neutral than مَعَ السَّلَامَة.'), 'neutral'),
  ]),
  TH('ar-quotidien', '☕', ('Au quotidien', 'Everyday life'), ('Des mots qu’on entend dans tous les pays arabes, quel que soit le dialecte.', 'Words you hear in every Arab country, whatever the dialect.'), [
    E('inshallah', 'إِنْ شَاءَ اللّٰه', ('si Dieu le veut ; je l’espère', 'God willing; hopefully'), ('Accompagne tout ce qui concerne l’avenir. Selon le ton, c’est un oui sincère… ou un « on verra ».', 'Goes with anything about the future. Depending on the tone, it is a sincere yes… or a “we’ll see”.'), 'neutral', ('غَدًا أَذْهَبُ إِلَى البَحْر، إِنْ شَاءَ اللّٰه.', 'Demain, je vais à la mer, si tout va bien.', 'Tomorrow I am going to the sea, God willing.')),
    E('hamdulillah', 'الحَمْدُ لِلّٰه', ('Dieu merci ; tout va bien', 'thank God; all is well'), ('Mot à mot « louange à Dieu ». La réponse la plus courante à « comment ça va ? », quelle que soit la religion.', 'Literally “praise be to God”. The most common answer to “how are you?”, whatever one’s religion.'), 'neutral'),
    E('yalla', 'هَيَّا بِنَا!', ('allons-y ! (en arabe)', 'let’s go! (in Arabic)'), ('La forme littéraire. Dans la rue, on entend plutôt « yalla ! ».', 'The literary form. In the street you will hear “yalla!” instead.'), 'casual', ('هَيَّا بِنَا إِلَى السُّوق!', 'Allons au souk !', 'Let’s go to the souk!')),
    E('tafaddal', 'تَفَضَّلْ!', ('je t’en prie ! ; tiens ! ; entre !', 'please, go ahead!; here you are!; come in!'), ('Un seul mot pour inviter à entrer, à s’asseoir, à se servir ou à passer devant. À une femme : تَفَضَّلِي.', 'A single word to invite someone to come in, sit down, help themselves or go first. To a woman: تَفَضَّلِي.'), 'polite', ('تَفَضَّلْ، هٰذَا الشَّايُ لَكَ.', 'Tiens, ce thé est pour toi.', 'Here you are, this tea is for you.')),
    E('mumtaz', 'مُمْتَاز!', ('excellent ! (en arabe)', 'excellent! (in Arabic)'), ('Le mot que les professeurs écrivent en haut des bonnes copies.', 'The word teachers write at the top of good papers.'), 'neutral'),
    E('la-bas', 'لَا بَأْس', ('ce n’est rien ; pas de souci', 'never mind; no problem'), ('Mot à mot « pas de mal ». Au Maghreb, « labas ? » sert aussi à demander comment ça va.', 'Literally “no harm”. In north-west Africa, “labas?” is also used to ask how someone is.'), 'neutral'),
  ]),
  TH('ar-images', '☾', ('Expressions imagées', 'Colourful expressions'), ('La lune, les yeux et le cœur : l’arabe aime les images tendres.', 'The moon, the eyes and the heart: Arabic loves tender images.'), [
    E('ala-ayni', 'عَلَى عَيْنِي وَرَأْسِي', ('avec grand plaisir (« sur mon œil et ma tête »)', 'with great pleasure (“on my eye and my head”)'), ('On porte la demande sur ce qu’on a de plus précieux.', 'You carry the request on what is most precious to you.'), 'polite'),
    E('mithl-qamar', 'مِثْلُ القَمَر', ('beau comme la lune', 'as beautiful as the moon'), ('Le plus grand compliment des contes : un visage rond et lumineux comme la pleine lune.', 'The highest compliment in the tales: a face as round and bright as the full moon.'), 'neutral', ('هِيَ جَمِيلَةٌ مِثْلُ القَمَر.', 'Elle est belle comme la lune.', 'She is as beautiful as the moon.')),
    E('qalb-abyad', 'قَلْبُهُ أَبْيَض', ('il a bon cœur (« son cœur est blanc »)', 'he is kind-hearted (“his heart is white”)'), ('Un cœur blanc ne garde pas rancune ; un cœur noir (أَسْوَد), si.', 'A white heart holds no grudges; a black one (أَسْوَد) does.'), 'neutral'),
    E('ibn-battuta', 'مِثْلُ ابْنِ بَطُّوطَة', ('grand voyageur (« comme Ibn Battûta »)', 'a great traveller (“like Ibn Battuta”)'), ('Parti de Tanger en 1325, Ibn Battûta voyagea près de trente ans, jusqu’en Chine.', 'Leaving Tangier in 1325, Ibn Battuta travelled for nearly thirty years, as far as China.'), 'neutral'),
    E('alf-layla', 'مِنْ أَلْفِ لَيْلَةٍ وَلَيْلَة', ('digne des Mille et Une Nuits', 'like something out of the Arabian Nights'), ('Pour un palais, un mariage ou un repas d’un luxe incroyable.', 'For a palace, a wedding or a meal of unbelievable luxury.'), 'neutral'),
    E('damuhu-khafif', 'دَمُهُ خَفِيف', ('il est drôle (« son sang est léger »)', 'he is funny (“his blood is light”)'), ('À l’inverse, quelqu’un de lourd a « le sang pesant » : دَمُهُ ثَقِيل.', 'On the other hand, a tiresome person has “heavy blood”: دَمُهُ ثَقِيل.'), 'casual'),
  ]),
  TH('ar-proverbes', '❁', ('Proverbes (أَمْثَال)', 'Proverbs (أَمْثَال)'), ('Courts et rythmés, les proverbes arabes se retiennent comme des vers.', 'Short and rhythmic, Arabic proverbs are remembered like lines of verse.'), [
    E('sabr', 'الصَّبْرُ مِفْتَاحُ الفَرَج', ('la patience est la clé de la délivrance', 'patience is the key to relief'), ('Le proverbe le plus cité. Tu connais déjà مِفْتَاح, la clé !', 'The most quoted proverb. You already know مِفْتَاح, the key!'), 'neutral'),
    E('waqt', 'الوَقْتُ مِنْ ذَهَب', ('le temps, c’est de l’or', 'time is made of gold'), ('Mot à mot « le temps est d’or ».', 'Literally “time is of gold”.'), 'neutral'),
    E('jar', 'الجَارُ قَبْلَ الدَّار', ('le voisin compte plus que la maison', 'the neighbour matters more than the house'), ('« Le voisin avant la maison » : choisis d’abord tes voisins. Écoute la rime jār / dār.', '“The neighbour before the house”: choose your neighbours first. Listen to the rhyme jār / dār.'), 'neutral'),
    E('ilm', 'العِلْمُ نُور', ('le savoir est lumière', 'knowledge is light'), ('Souvent complété par : وَالجَهْلُ ظَلَام, « et l’ignorance est ténèbres ».', 'Often followed by: وَالجَهْلُ ظَلَام, “and ignorance is darkness”.'), 'neutral'),
    E('ajala', 'فِي العَجَلَةِ النَّدَامَة', ('qui se hâte le regrette', 'haste brings regret'), ('Suite : وَفِي التَّأَنِّي السَّلَامَة, « et dans la lenteur, la sécurité ».', 'It continues: وَفِي التَّأَنِّي السَّلَامَة, “and in taking your time, safety”.'), 'neutral'),
    E('man-jadda', 'مَنْ جَدَّ وَجَدَ', ('qui s’applique finit par trouver', 'those who strive will find'), ('Trois mots, un jeu de sons parfait : à se répéter avant l’examen !', 'Three words with a perfect play on sounds: repeat it to yourself before the exam!'), 'neutral'),
  ]),
]

DATA = {
  'contentVersion': '2026.12.22',
  'language': 'ar',
  'notice': t(('Expressions sélectionnées par Koto Quest, en arabe littéraire ; beaucoup s’entendent aussi dans les dialectes, avec une autre prononciation. Le registre (poli, familier…) aide à choisir la bonne formule.', 'Expressions selected by Koto Quest, in literary Arabic; many are also heard in the dialects, pronounced differently. The register (polite, casual…) helps you choose the right phrase.')),
  'themes': THEMES,
}
slugs = [e['slug'] for th in THEMES for e in th['expressions']]
assert len(slugs) == len(set(slugs)), 'slug en double'
json.dump(DATA, open(os.path.join(ROOT, 'content/expressions/expressions-ar.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
DICO.update(kq_content.EN)
json.dump(DICO, open(P_DICT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'Expressions arabes : {len(THEMES)} thèmes, {len(slugs)} expressions')
