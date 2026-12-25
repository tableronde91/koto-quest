# Enregistrements arabes du site : fabrique un petit MP3 par texte lu, avec Supertonic 3 (voix de synthèse libre).
# La plupart des ordinateurs n'ont pas de voix arabe : sans ces fichiers, le navigateur se tait.
#
# Préparation : pip install sherpa-onnx numpy ; ffmpeg ; archive « sherpa-onnx-supertonic-3-tts-int8-2026-05-11 »
#   (publication « tts-models » de github.com/k2-fsa/sherpa-onnx), dossier indiqué dans SUPERTONIC_DIR.
# Usage, après chaque changement d'un texte arabe :
#   node scripts/ar-audio-texts.mjs > /tmp/textes.json
#   SUPERTONIC_DIR=… python3 scripts/ar-audio.py /tmp/textes.json
# Seuls les fichiers manquants sont fabriqués, ceux des textes disparus sont supprimés. « --part 0/4 » partage le travail
# entre plusieurs processus ; l'index et le ménage se font au passage sans « --part ».
# Licence de la voix : OpenRAIL-M. Elle demande de signaler que les sons sont générés par une machine (mentions légales).
import base64, json, os, re, subprocess, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'apps/web/public/assets/ar-voix-1')
INDEX = os.path.join(ROOT, 'apps/web/src/audio/arabic.json')
LETTERS = os.path.join(ROOT, 'apps/web/src/audio/arabic-letters.json')  # embarqués dans la version hors ligne
SPEAKER = {'m': 5, 'f': 0}

# Textes affichés sans voyelles (entraînement du A2) : la voix a besoin des voyelles pour les lire juste.
VOCALISED = {
  'المكتبة مغلقة اليوم.': 'المَكْتَبَةُ مُغْلَقَةٌ اليَوْم.',
  'السوق مفتوح من الصباح إلى المساء.': 'السُّوقُ مَفْتُوحٌ مِنَ الصَّبَاحِ إِلَى المَسَاء.',
  'هنا المحطة: قطارات كثيرة.': 'هُنَا المَحَطَّة: قِطَارَاتٌ كَثِيرَة.',
  'ممنوع الدخول.': 'مَمْنُوعٌ الدُّخُول.',
  'ذهبت إلى البحر أمس.': 'ذَهَبْتُ إِلَى البَحْرِ أَمْس.',
  'شاهدت فيلما مع أختي.': 'شَاهَدْتُ فِيلْمًا مَعَ أُخْتِي.',
  'أسكن في القاهرة، وأحب السباحة.': 'أَسْكُنُ فِي القَاهِرَة، وَأُحِبُّ السِّبَاحَة.',
  'أحب القراءة، وعندي كتب كثيرة.': 'أُحِبُّ القِرَاءَة، وَعِنْدِي كُتُبٌ كَثِيرَة.',
  'العربية لغة جميلة.': 'العَرَبِيَّةُ لُغَةٌ جَمِيلَة.',
  'الدخول إلى المتحف مجانا يوم الأحد.': 'الدُّخُولُ إِلَى المَتْحَفِ مَجَّانًا يَوْمَ الأَحَد.',
  'شركة كبيرة تبحث عن مهندسين.': 'شَرِكَةٌ كَبِيرَةٌ تَبْحَثُ عَنْ مُهَنْدِسِين.',
  'عزيزي كريم، وصلت إلى القاهرة أمس.': 'عَزِيزِي كَرِيم، وَصَلْتُ إِلَى القَاهِرَةِ أَمْس.',
  'للمعلومات، اتصل بالرقم ٠١٢٣٤٥.': 'لِلْمَعْلُومَات، اِتَّصِلْ بِالرَّقْم: صِفْر، وَاحِد، اِثْنَان، ثَلَاثَة، أَرْبَعَة، خَمْسَة.',
  'لم أقرأ الجريدة اليوم، ما هي الأخبار؟': 'لَمْ أَقْرَأِ الجَرِيدَةَ اليَوْم، مَا هِيَ الأَخْبَار؟',
  'في رأيي، الدرس صعب، لكنه مفيد.': 'فِي رَأْيِي، الدَّرْسُ صَعْب، لٰكِنَّهُ مُفِيد.',
  'اخلط البصل مع اللحم، ثم أضف الرمان.': 'اِخْلِطِ البَصَلَ مَعَ اللَّحْم، ثُمَّ أَضِفِ الرُّمَّان.',
  'عندي اجتماع مهم مع المدير اليوم.': 'عِنْدِي اِجْتِمَاعٌ مُهِمٌّ مَعَ المُدِيرِ اليَوْم.',
  'التعلم ضروري، والعدل ضروري أيضا.': 'التَّعَلُّمُ ضَرُورِيّ، وَالعَدْلُ ضَرُورِيٌّ أَيْضًا.',
  'لا تعيش الأسماك في الصحراء، لأنها بدون ماء.': 'لَا تَعِيشُ الأَسْمَاكُ فِي الصَّحْرَاءِ، لِأَنَّهَا بِدُونِ مَاء.',
  'الشمس طاقة نظيفة، لكن السيارات تلوث الهواء.': 'الشَّمْسُ طَاقَةٌ نَظِيفَة، لٰكِنَّ السَّيَّارَاتِ تُلَوِّثُ الهَوَاء.',
  'الدخول مسموح للجميع، أهلا بكم.': 'الدُّخُولُ مَسْمُوحٌ لِلْجَمِيع، أَهْلًا بِكُمْ.',
  'للإيجار: شقة مفروشة قريبة من الجامعة.': 'لِلْإِيجَار: شَقَّةٌ مَفْرُوشَةٌ قَرِيبَةٌ مِنَ الجَامِعَة.',
  'لا أستطيع النوم بسبب ضجيج الجيران.': 'لَا أَسْتَطِيعُ النَّوْمَ بِسَبَبِ ضَجِيجِ الجِيرَان.',
  'كان مريضا، ومع ذلك ذهب إلى العمل.': 'كَانَ مَرِيضًا، وَمَعَ ذٰلِكَ ذَهَبَ إِلَى العَمَل.',
  'نجحت سلمى في الامتحان وحصلت على الشهادة.': 'نَجَحَتْ سَلْمَى فِي الاِمْتِحَانِ وَحَصَلَتْ عَلَى الشَّهَادَة.',
  'المحاضرة الأولى يوم الاثنين في الساعة العاشرة.': 'المُحَاضَرَةُ الأُولَى يَوْمَ الاِثْنَيْنِ فِي السَّاعَةِ العَاشِرَة.',
  'هذه الصورة سيئة، سأحذفها.': 'هٰذِهِ الصُّورَةُ سَيِّئَة، سَأَحْذِفُهَا.',
  'ربحت ألف دينار! اضغط هنا وأرسل كلمة السر.': 'رَبِحْتَ أَلْفَ دِينَار! اِضْغَطْ هُنَا وَأَرْسِلْ كَلِمَةَ السِّرّ.',
  'حسب الجريدة، الجو سيكون حارا غدا.': 'حَسَبَ الجَرِيدَة، الجَوُّ سَيَكُونُ حَارًّا غَدًا.',
  'افتتاح مستشفى جديد في جنوب المدينة.': 'اِفْتِتَاحُ مُسْتَشْفَى جَدِيدٍ فِي جَنُوبِ المَدِينَة.',
  'انتهت الحرب وبدأ السلام.': 'اِنْتَهَتِ الحَرْبُ وَبَدَأَ السَّلَام.',
  'نبحث عن موظفة نشيطة، ولا نطلب خبرة.': 'نَبْحَثُ عَنْ مُوَظَّفَةٍ نَشِيطَة، وَلَا نَطْلُبُ خِبْرَة.',
  'أرجو أن تكتب اسمك على الاستمارة.': 'أَرْجُو أَنْ تَكْتُبَ اسْمَكَ عَلَى الاِسْتِمَارَة.',
  'أكتب إليكم بخصوص شكوى من خدمة المطعم.': 'أَكْتُبُ إِلَيْكُمْ بِخُصُوصِ شَكْوَى مِنْ خِدْمَةِ المَطْعَم.',
  'لست متأكدا أن هذا صحيح.': 'لَسْتُ مُتَأَكِّدًا أَنَّ هٰذَا صَحِيح.',
  'كتب نجيب محفوظ روايات كثيرة عن القاهرة.': 'كَتَبَ نَجِيبُ مَحْفُوظ رِوَايَاتٍ كَثِيرَةً عَنِ القَاهِرَة.',
  'كان الفيلم مملا، لذلك نمت في السينما.': 'كَانَ الفِيلْمُ مُمِلًّا، لِذٰلِكَ نِمْتُ فِي السِّينَمَا.',
  'عندي صديق يتكلم ثلاث لغات.': 'عِنْدِي صَدِيقٌ يَتَكَلَّمُ ثَلَاثَ لُغَات.',
  'الصديق الذي سافرت معه يسكن في دمشق.': 'الصَّدِيقُ الَّذِي سَافَرْتُ مَعَهُ يَسْكُنُ فِي دِمَشْق.',
}

def pronounced(text):
    """Ce que dit la voix : sans les heures entre parenthèses ni les « ٧ = » qui aident seulement à la lecture."""
    text = VOCALISED.get(text, text)
    text = re.sub(r'\s*\([^)]*\)', '', text)
    text = re.sub(r'^[٠-٩]+ = |\s*=$', '', text).strip()
    letters, marks = len(re.findall('[ء-ي]', text)), len(re.findall('[\u064b-\u0652\u0670]', text))
    if letters > 4 and marks < letters * 0.2: sys.exit(f'Texte sans voyelles, à ajouter à VOCALISED : {text}')
    if re.search('[٠-٩0-9=]', text): sys.exit(f'Chiffres à écrire en lettres dans VOCALISED : {text}')
    return text

def engine():
    import sherpa_onnx as so
    d = os.environ['SUPERTONIC_DIR'].rstrip('/') + '/'
    files = ['duration_predictor.int8.onnx', 'text_encoder.int8.onnx', 'vector_estimator.int8.onnx', 'vocoder.int8.onnx', 'tts.json', 'unicode_indexer.bin', 'voice.bin']
    tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(*[d + f for f in files]), num_threads=1)))
    def speak(text, voice):
        g = so.GenerationConfig()
        g.sid, g.speed, g.num_steps, g.extra = SPEAKER[voice], 0.9, 8, {'lang': 'ar'}
        a = tts.generate(text, g)
        return np.array(a.samples, dtype=np.float32), a.sample_rate
    return speak

def clean(x, sr):
    """Coupe les silences du début et de la fin, met tous les sons au même volume."""
    loud = np.where(np.abs(x) > 0.02 * np.abs(x).max())[0]
    x = x[max(0, loud[0] - sr // 50):loud[-1] + sr // 12]
    x = x / np.sqrt((x ** 2).mean()) * 0.1
    x = x / max(1.0, np.abs(x).max() / 0.95)
    fade = sr // 50
    x[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return x

def main():
    texts = json.load(open(sys.argv[1], encoding='utf8'))
    for t in texts: t['say'] = pronounced(t['text'])
    part = sys.argv[sys.argv.index('--part') + 1] if '--part' in sys.argv else None
    todo = texts
    if part:
        k, n = map(int, part.split('/'))
        todo = texts[k::n]
    os.makedirs(OUT, exist_ok=True)
    todo = [t for t in todo if not os.path.exists(f"{OUT}/{t['id']}.mp3")]
    speak = engine() if todo else None
    for t in todo:
        x, sr = speak(t['say'], t['voice'])
        path = f"{OUT}/{t['id']}.mp3"
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-ar', '24000', '-b:a', '32k', '-map_metadata', '-1', '-f', 'mp3', path + '.tmp'], input=clean(x, sr).tobytes(), check=True)
        os.replace(path + '.tmp', path)
    if part: return
    ids = sorted(t['id'] for t in texts)
    for f in os.listdir(OUT):
        if f.endswith('.mp3') and f[:-4] not in ids: os.remove(f'{OUT}/{f}')
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    open(INDEX, 'w', encoding='utf8').write(json.dumps(ids, separators=(',\n', ':')) + '\n')
    letters = {t['id']: base64.b64encode(open(f"{OUT}/{t['id']}.mp3", 'rb').read()).decode() for t in texts if t['group'] == 'lettres'}
    open(LETTERS, 'w', encoding='utf8').write(json.dumps(dict(sorted(letters.items())), indent=0) + '\n')
    print(len(ids), 'sons,', sum(os.path.getsize(f'{OUT}/{i}.mp3') for i in ids) // 1024, 'Ko')

main()
