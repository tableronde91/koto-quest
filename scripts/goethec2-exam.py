# Banque de questions de l'examen blanc Goethe-Zertifikat C2 : Großes Deutsches Sprachdiplom (content/exams/goethec2.json),
# au format de l'épreuve du Goethe-Institut : Hören (30 questions en 3 parties : reportages, conversation informelle, interview d'expert),
# Lesen (30 questions en 4 parties : texte de fond, commentaire, reportage, annonces) et Schreiben (ici en format à choix :
# reformulation d'un exposé, lettre de lecteur ou recension). L'épreuve orale (Sprechen) n'est pas évaluée.
# 195 minutes (Lesen 80, Hören 35, Schreiben 80) ; chaque module est noté sur 100 et se valide séparément à partir de 60 points.
# Usage : python3 scripts/goethec2-exam.py
from goethe_exam import *

# ═════════════════════════ Hören ═════════════════════════
def TRIO(audio, aussagen):
    """Teil 1 : un reportage, trois affirmations vrai / faux."""
    return [LQ(audio, R if ok else F, a) for a, ok in aussagen]

T1 = [
  TRIO('N|Aus der Wissenschaft. Dass Zugvögel sich am Magnetfeld der Erde orientieren, gilt seit Langem als gesichert; unklar war bislang, wo der dafür zuständige Sinn sitzt. Ein Forschungsteam hat nun Hinweise darauf gefunden, dass ein lichtempfindliches Eiweiß in der Netzhaut die entscheidende Rolle spielt. Bei Rotkehlchen reagiert dieses Eiweiß deutlich stärker auf Magnetfelder als bei Hühnern, die bekanntlich nicht ziehen. Die Forscher warnen allerdings vor voreiligen Schlüssen: Der Nachweis sei im Reagenzglas gelungen, nicht im lebenden Tier.',
       [('Dass sich Zugvögel am Magnetfeld orientieren, wurde erst jetzt entdeckt.', False), ('Das untersuchte Eiweiß befindet sich im Auge der Vögel.', True), ('Die Forscher halten die Frage für endgültig geklärt.', False)]),
  TRIO('F|Kulturnachrichten. Das Stadttheater Lindenau wird in der kommenden Spielzeit auf feste Eintrittspreise verzichten. Stattdessen sollen die Besucherinnen und Besucher nach der Vorstellung selbst entscheiden, wie viel ihnen der Abend wert war. Die Intendantin beruft sich auf ein Pilotprojekt in Belgien, wo die Einnahmen entgegen den Befürchtungen nicht gesunken, die Zahl der Erstbesucher hingegen um ein Drittel gestiegen sei. Der Stadtrat hat dem Versuch nur unter der Bedingung zugestimmt, dass er nach einem Jahr ausgewertet und bei einem Defizit von mehr als zehn Prozent abgebrochen wird.',
       [('Die Zuschauer zahlen künftig erst nach der Vorstellung.', True), ('In Belgien gingen die Einnahmen des Theaters deutlich zurück.', False), ('Der Versuch kann vorzeitig beendet werden, wenn die Verluste zu hoch sind.', True)]),
  TRIO('M|Wirtschaft kompakt. Der Fachkräftemangel im Handwerk verschärft sich weiter. Nach Angaben des Zentralverbands blieben im vergangenen Jahr rund zwanzigtausend Lehrstellen unbesetzt, die meisten davon im Bau und in der Gebäudetechnik. Als Ursache nennt der Verband weniger die Bezahlung, die inzwischen mit vielen Büroberufen mithalten könne, als vielmehr das Ansehen: Eltern rieten ihren Kindern nach wie vor zum Studium. Einzelne Betriebe gehen deshalb neue Wege und bieten Auszubildenden eine Vier-Tage-Woche oder die Aussicht an, den Betrieb später zu übernehmen.',
       [('Die meisten offenen Lehrstellen gibt es im Büro.', False), ('Der Verband sieht das Hauptproblem im geringen Ansehen des Handwerks.', True), ('Manche Betriebe locken mit kürzeren Arbeitswochen.', True)]),
  TRIO('F|Reportage. Wer das Dorf Altenroda besucht, bemerkt zunächst nichts Ungewöhnliches. Erst der Blick auf die Dächer verrät, was den Ort bekannt gemacht hat: Seit über zwanzig Jahren erzeugt die Gemeinde ihren Strom und ihre Wärme vollständig selbst, aus Wind, Sonne, Wasser und Holzresten. Was heute als Vorbild gilt, entstand aus der Not: Nach der Schließung des nahen Kohlekraftwerks hatte der Ort ein Viertel seiner Arbeitsplätze verloren. Der damalige Bürgermeister, so erzählt man sich, habe die ersten Windräder gegen den erbitterten Widerstand der Älteren durchgesetzt, die darin eine Verschandelung der Landschaft sahen.',
       [('Das Dorf versorgt sich seit zwei Jahrzehnten selbst mit Energie.', True), ('Das Projekt war von Anfang an als Vorzeigemodell geplant.', False), ('Alle Einwohner unterstützten die Windräder sofort.', False)]),
  TRIO('M|Gesellschaft. Immer mehr Großstädter ziehen aufs Land, zumindest behaupten das die Schlagzeilen. Eine Auswertung der Meldedaten zeichnet ein differenzierteres Bild. Tatsächlich verlieren die Metropolen seit einigen Jahren Einwohner an ihr Umland, allerdings fast ausschließlich an Gemeinden, die höchstens eine halbe Stunde entfernt liegen. Entlegene Regionen schrumpfen weiter. Von einer Rückkehr aufs Land könne daher keine Rede sein, urteilt die Studie; treffender sei es, von einer Ausdehnung der Stadt zu sprechen. Den Ausschlag gäben nicht romantische Vorstellungen, sondern schlicht die Mieten.',
       [('Die Studie bestätigt die Schlagzeilen ohne Einschränkung.', False), ('Vor allem stadtnahe Gemeinden gewinnen Einwohner.', True), ('Der wichtigste Grund für den Umzug sind die Wohnkosten.', True)]),
]
H1 = PART('h-berichte', 'listening', 'Hören — Teil 1', 'Reportages : vrai ou faux', 'Sie hören fünf Berichte aus den Medien. Zu jedem Bericht gibt es drei Aussagen. Richtig oder falsch?', 15, [q for trio in T1 for q in trio], listening=True)

GESPRAECH = ('F|Sag mal, Jakob, stimmt es, dass du dein Auto verkauft hast?\n'
             'M|Ja, letzte Woche. Ich habe es mir lange überlegt, aber es stand ohnehin sechs Tage die Woche nur herum und hat Geld gekostet.\n'
             'F|Und wie kommst du jetzt zu deinen Eltern? Die wohnen doch am Ende der Welt.\n'
             'M|Das ist tatsächlich der Haken. Mit der Bahn brauche ich fast doppelt so lange. Dafür kann ich unterwegs lesen, was mir im Auto nie vergönnt war.\n'
             'F|Mir wäre das zu unsicher. Wenn ich nur an die Verspätungen denke! Letzten Monat habe ich deswegen einen Termin beim Notar verpasst.\n'
             'M|Geschenkt, die Bahn ist nicht zuverlässig. Aber im Stau stehst du genauso, nur dass du dich dort nicht einmal darüber ärgern darfst, weil du selbst Teil des Staus bist.\n'
             'F|Ein hübscher Gedanke. Trotzdem: Ich mag es, einfach losfahren zu können, ohne erst einen Fahrplan zu studieren. Diese Freiheit würde mir fehlen.\n'
             'M|Die habe ich auch geschätzt. Nur habe ich irgendwann nachgerechnet: Versicherung, Steuer, Werkstatt, Parkplatz, das waren über vierhundert Euro im Monat, für ein Gerät, das ich kaum benutze.\n'
             'F|So genau habe ich das nie ausgerechnet, und ehrlich gesagt will ich es auch gar nicht wissen.\n'
             'M|Verständlich. Für den Notfall habe ich mich übrigens bei einem Carsharing angemeldet. Ganz ohne geht es eben doch nicht.\n'
             'F|Siehst du! Dann sind wir uns ja wenigstens darin einig, dass man manchmal ein Auto braucht.\n'
             'M|Brauchen ja, besitzen nein. Das ist der ganze Unterschied.')
WER = ['Die Frau', 'Der Mann', 'Beide']
def WHO(first):
    return [first] + [w for w in WER if w != first]
H2 = PART('h-gespraech', 'listening', 'Hören — Teil 2', 'Une conversation informelle : qui pense quoi ?', 'Sie hören ein Gespräch. Wer vertritt welche Meinung: die Frau, der Mann oder beide?', 5, [
  LQ(GESPRAECH, WHO('Der Mann'), 'Ein Auto, das fast nie gefahren wird, ist zu teuer.'),
  LQ(GESPRAECH, WHO('Beide'), 'Auf die Bahn ist kein Verlass.'),
  LQ(GESPRAECH, WHO('Die Frau'), 'Die genauen Kosten des Autos möchte ich lieber nicht kennen.'),
  LQ(GESPRAECH, WHO('Beide'), 'Es ist angenehm, jederzeit spontan losfahren zu können.'),
  LQ(GESPRAECH, WHO('Der Mann'), 'Entscheidend ist nicht, ein Auto zu haben, sondern eines nutzen zu können.'),
], listening=True)

INTERVIEW = ('F|Zu Gast im „Gespräch am Abend“ ist heute der Sprachwissenschaftler Professor Clemens Arendt, der sich seit dreißig Jahren mit dem Wandel der deutschen Sprache befasst. Herr Arendt, verfällt das Deutsche?\n'
             'M|Diese Klage ist so alt wie die Sprache selbst. Schon im siebzehnten Jahrhundert gründeten besorgte Gelehrte Gesellschaften, um das Deutsche vor dem Französischen zu retten. Es hat, wie Sie hören, überlebt. Ich würde also zur Gelassenheit raten.\n'
             'F|Aber es verändert sich doch etwas. Der Genitiv verschwindet, heißt es.\n'
             'M|Er zieht sich zurück, und zwar aus der gesprochenen Sprache; in der geschriebenen ist er lebendig wie eh und je, in Zeitungen hat er sogar zugenommen. Was wir beobachten, ist weniger ein Verfall als eine Arbeitsteilung zwischen Sprechen und Schreiben.\n'
             'F|Und die vielen englischen Wörter?\n'
             'M|Sie machen, je nach Zählung, ein bis drei Prozent des Wortschatzes aus. Das Lateinische und das Französische haben weit tiefere Spuren hinterlassen, ohne dass sich heute jemand an „Fenster“ oder „Büro“ stören würde. Interessanter finde ich, was mit den Lehnwörtern geschieht: Sie werden gebeugt, zusammengesetzt, eingedeutscht. Eine Sprache, die das kann, ist gesund.\n'
             'F|Gibt es denn gar nichts, was Ihnen Sorgen bereitet?\n'
             'M|Doch. Nicht der Wandel, sondern der Rückzug. Wenn ganze Fachgebiete, die Medizin etwa oder die Informatik, nur noch auf Englisch betrieben werden, fehlen dem Deutschen irgendwann die Wörter, um darüber zu sprechen. Dann können Fachleute ihr Wissen den Laien nicht mehr in deren Sprache vermitteln. Das halte ich für ein demokratisches Problem, kein ästhetisches.\n'
             'F|Wie stehen Sie zu den Rechtschreibfehlern, über die Lehrer klagen?\n'
             'M|Da muss man unterscheiden. Dass Jugendliche in Kurznachrichten anders schreiben als im Aufsatz, belegt eher ihre Fähigkeit, zwischen Registern zu wechseln. Bedenklich wird es erst, wenn sie den Unterschied nicht mehr kennen. Die Daten dazu sind widersprüchlich; ich wäre vorsichtig mit pauschalen Urteilen.\n'
             'F|Was wünschen Sie sich von Ihren Lesern?\n'
             'M|Neugier statt Empörung. Wer sich über ein neues Wort ärgert, könnte sich ebenso gut fragen, welche Lücke es füllt. Meistens gibt es eine.')
H3 = PART('h-experte', 'listening', 'Hören — Teil 3', 'Une interview d’expert', 'Sie hören ein Experteninterview. Wählen Sie die richtige Lösung.', 10, [
  LQ(INTERVIEW, ['Sie ist sehr alt und hat sich nie bewahrheitet.', 'Sie ist heute berechtigter denn je.', 'Sie kam erst im zwanzigsten Jahrhundert auf.'], 'Was sagt Professor Arendt über die Klage vom Verfall der Sprache?'),
  LQ(INTERVIEW, ['Um das Deutsche gegen den Einfluss des Französischen zu schützen.', 'Um das Lateinische als Gelehrtensprache zu erhalten.', 'Um eine einheitliche Rechtschreibung einzuführen.'], 'Wozu wurden im 17. Jahrhundert Sprachgesellschaften gegründet?'),
  LQ(INTERVIEW, ['Er wird seltener gesprochen, aber weiterhin geschrieben.', 'Er verschwindet aus der Schriftsprache.', 'Er wird in allen Bereichen häufiger.'], 'Wie steht es um den Genitiv?'),
  LQ(INTERVIEW, ['Als Arbeitsteilung zwischen gesprochener und geschriebener Sprache.', 'Als Zeichen mangelnder Bildung.', 'Als Folge des englischen Einflusses.'], 'Wie deutet er diese Entwicklung?'),
  LQ(INTERVIEW, ['Ihr Anteil am Wortschatz ist gering.', 'Sie machen bald die Hälfte des Wortschatzes aus.', 'Sie haben das Deutsche stärker geprägt als das Lateinische.'], 'Was sagt er über englische Wörter?'),
  LQ(INTERVIEW, ['Dass Lehnwörter grammatisch angepasst werden.', 'Dass Lehnwörter unverändert bleiben.', 'Dass keine neuen Wörter mehr entstehen.'], 'Was hält er für ein Zeichen einer gesunden Sprache?'),
  LQ(INTERVIEW, ['Dass das Deutsche aus manchen Fachgebieten verschwindet.', 'Dass sich die Aussprache verändert.', 'Dass zu viele Dialekte gesprochen werden.'], 'Was bereitet ihm tatsächlich Sorgen?'),
  LQ(INTERVIEW, ['Weil Fachwissen dann nicht mehr für alle verständlich vermittelt werden kann.', 'Weil die Sprache dadurch hässlicher wird.', 'Weil deutsche Forscher im Ausland benachteiligt werden.'], 'Warum nennt er dies ein demokratisches Problem?'),
  LQ(INTERVIEW, ['Es zeigt, dass sie verschiedene Schreibstile beherrschen.', 'Es beweist, dass die Schule versagt.', 'Es sollte verboten werden.'], 'Wie beurteilt er das Schreiben Jugendlicher in Kurznachrichten?'),
  LQ(INTERVIEW, ['Sich zu fragen, wozu ein neues Wort gebraucht wird.', 'Neue Wörter grundsätzlich zu vermeiden.', 'Sich öfter öffentlich zu beschweren.'], 'Was empfiehlt er seinen Lesern?'),
], listening=True)

# ═════════════════════════ Lesen ═════════════════════════
SACH = ('DIE VERMESSUNG DER AUFMERKSAMKEIT\n'
        'Es gehört zu den Gemeinplätzen unserer Zeit, dass die Fähigkeit zur Konzentration schwinde. Als Beleg wird gern eine Studie angeführt, der zufolge die durchschnittliche Aufmerksamkeitsspanne des Menschen auf acht Sekunden gesunken sei und damit unter der eines Goldfischs liege. Die Zahl hat eine bemerkenswerte Karriere gemacht, obgleich sich ihre Herkunft nicht zurückverfolgen lässt: Die angebliche Quelle verweist auf eine weitere, die ihrerseits keine Messung enthält. Über Goldfische ist in diesem Zusammenhang nie geforscht worden.\n'
        'Dass eine erfundene Zahl so bereitwillig geglaubt wird, sagt mehr über unser Unbehagen als über unser Gehirn. Denn die Psychologie kennt „die“ Aufmerksamkeitsspanne gar nicht. Wie lange jemand bei einer Sache bleibt, hängt von der Aufgabe ab, von ihrer Schwierigkeit, vom Interesse, von der Tageszeit. Derselbe Jugendliche, der einer Schulstunde nach zehn Minuten nicht mehr folgt, verbringt Stunden hochkonzentriert mit einem Computerspiel, das ihm ungleich mehr abverlangt.\n'
        'Was sich hingegen messen lässt, ist die Häufigkeit, mit der Menschen ihre Tätigkeit von sich aus unterbrechen. Eine amerikanische Informatikerin hat Büroangestellte über zwei Jahrzehnte hinweg beobachtet. Blieben sie 2004 im Schnitt zweieinhalb Minuten bei einem Bildschirmfenster, ehe sie zu einem anderen wechselten, so waren es zuletzt noch siebenundvierzig Sekunden. Bemerkenswert ist dabei weniger die Zahl als ihr Ursprung: Rund die Hälfte der Unterbrechungen ging nicht auf eingehende Nachrichten zurück, sondern auf die Beobachteten selbst. Man unterbricht sich, auch wenn niemand stört.\n'
        'Die Forscherin deutet dies als erlernte Gewohnheit. Wer jahrelang in kurzen Abständen unterbrochen wurde, verinnerlicht den Rhythmus und stellt ihn schließlich selbst her. Daraus folgt eine unbequeme Einsicht: Das Abschalten von Benachrichtigungen, so sinnvoll es ist, behebt das Problem nur zur Hälfte.\n'
        'Voreilig wäre es freilich, hieraus auf einen allgemeinen Niedergang zu schließen. Häufiges Wechseln ist nicht in jedem Fall schädlich; bei Routinearbeiten kann es Ermüdung vorbeugen. Kostspielig wird es dort, wo eine Aufgabe einen langen Anlauf verlangt, beim Schreiben etwa oder beim Programmieren. Nach einer Unterbrechung, so ihre Messungen, dauert es im Mittel über zwanzig Minuten, bis die ursprüngliche Tätigkeit wieder aufgenommen wird, und zwar deshalb, weil dazwischen meist zwei weitere begonnen werden.\n'
        'Die eigentliche Frage lautet demnach nicht, ob wir uns noch konzentrieren können, sondern unter welchen Bedingungen wir es uns gestatten.')
L1 = PART('l-sachtext', 'reading', 'Lesen — Teil 1', 'Un texte de fond', 'Lesen Sie den Text und wählen Sie die richtige Lösung.', 10, [
  RP(SACH, 'Die Behauptung von den acht Sekunden …', ['beruht auf keiner nachweisbaren Messung.', 'stammt aus einer Studie über Goldfische.', 'wurde mehrfach wissenschaftlich bestätigt.']),
  RP(SACH, 'Der Autor erklärt den Erfolg dieser Zahl damit, dass sie …', ['einem verbreiteten Unbehagen entspricht.', 'leicht zu merken ist.', 'von Psychologen verbreitet wurde.']),
  RP(SACH, 'Nach Ansicht der Psychologie ist die Aufmerksamkeitsspanne …', ['keine feste Größe, sondern von der Situation abhängig.', 'bei allen Menschen etwa gleich.', 'bei Jugendlichen grundsätzlich kürzer.']),
  RP(SACH, 'Das Beispiel des Computerspiels soll zeigen, dass …', ['Konzentration vom Interesse an der Aufgabe abhängt.', 'Spiele der Konzentration schaden.', 'die Schule zu wenig fordert.']),
  RP(SACH, 'Die Informatikerin hat untersucht, …', ['wie oft Büroangestellte zwischen Tätigkeiten wechseln.', 'wie lange Schüler dem Unterricht folgen.', 'wie viele Nachrichten Angestellte täglich erhalten.']),
  RP(SACH, 'Überraschend an ihren Ergebnissen ist, dass …', ['etwa jede zweite Unterbrechung von den Personen selbst ausging.', 'die Zahl der Unterbrechungen gesunken ist.', 'Nachrichten kaum eine Rolle spielten.']),
  RP(SACH, 'Die Selbstunterbrechung erklärt die Forscherin als …', ['angewöhntes Verhalten.', 'angeborene Schwäche.', 'bewusste Entscheidung.']),
  RP(SACH, 'Benachrichtigungen abzuschalten …', ['löst das Problem nur teilweise.', 'ist nach Ansicht der Forscherin wirkungslos.', 'macht alles noch schlimmer.']),
  RP(SACH, 'Häufiges Wechseln der Tätigkeit ist vor allem dann nachteilig, wenn …', ['die Aufgabe eine lange Einarbeitung erfordert.', 'man Routinearbeiten erledigt.', 'man müde ist.']),
  RP(SACH, 'Dass die Rückkehr zur Aufgabe so lange dauert, liegt daran, dass …', ['man in der Zwischenzeit anderes anfängt.', 'man die Aufgabe vergessen hat.', 'man eine Pause einlegt.']),
])

KOMM = ('KOMMENTAR: Das Museum gehört nicht den Kuratoren\n\n'
        '[A] Als das Stadtmuseum im Frühjahr ankündigte, künftig keine erläuternden Texte mehr neben die Bilder zu hängen, war die Empörung absehbar. Die Besucher sollten, so die Direktorin, „unvoreingenommen schauen“, statt Jahreszahlen zu lesen. Der Gedanke hat Charme. Er ist dennoch falsch.\n\n'
        '[B] Richtig ist, dass viele Menschen im Museum mehr lesen als sehen. Untersuchungen zufolge verweilt der durchschnittliche Besucher weniger als dreißig Sekunden vor einem Werk und verbringt die Hälfte davon mit dem Schild. Wer das beklagt, hat einen Punkt.\n\n'
        '[C] Nur zieht die Direktion daraus den verkehrten Schluss. Unvoreingenommen schaut niemand; jeder bringt mit, was er weiß. Wer die Texte entfernt, beseitigt nicht das Vorwissen, sondern verteilt es ungleich: Die Kunsthistorikerin erkennt die Anspielung auch ohne Schild, der Schüler aus der Vorstadt steht ratlos davor.\n\n'
        '[D] Hinzu kommt ein Verdacht, den die Direktion nicht ausräumen konnte. Texte zu schreiben, zu übersetzen und zu pflegen kostet Geld. Dass die Entscheidung in dasselbe Jahr fällt wie die Kürzung des Vermittlungsetats um ein Fünftel, mag Zufall sein. Glauben muss man es nicht.\n\n'
        '[E] Andere Häuser zeigen, dass es klüger geht. In einem niederländischen Museum hängen die Texte nicht neben, sondern gegenüber den Bildern; wer lesen will, muss sich umdrehen. In einem Schweizer Haus lassen sich die Erläuterungen auf Knopfdruck ein- und ausblenden. Beide Lösungen überlassen die Wahl dem Publikum.\n\n'
        '[F] Darum geht es letztlich. Ein öffentliches Museum wird von allen bezahlt und hat allen zu dienen, nicht nur denen, die ohnehin wissen, was sie sehen. Wer Wissen vorenthält und dies Freiheit nennt, verwechselt Großzügigkeit mit Bequemlichkeit.')
def AB(aussage, letter):
    return RP(KOMM, aussage, ['Abschnitt ' + letter] + ['Abschnitt ' + l for l in 'ABCDEF' if l != letter][:3])
L2 = PART('l-kommentar', 'reading', 'Lesen — Teil 2', 'Un commentaire : quel paragraphe ?', 'Lesen Sie den Kommentar. In welchem Abschnitt findet sich diese Aussage?', 6, [
  AB('Der Autor räumt ein, dass die Kritik am Leseverhalten der Besucher berechtigt ist.', 'B'),
  AB('Ohne Erläuterungen sind Besucher mit weniger Vorbildung im Nachteil.', 'C'),
  AB('Hinter der Maßnahme könnten finanzielle Gründe stehen.', 'D'),
  AB('Es gibt Museen, die den Besuchern die Entscheidung überlassen.', 'E'),
  AB('Der Autor nennt die Idee reizvoll, lehnt sie aber ab.', 'A'),
  AB('Eine von der Allgemeinheit finanzierte Einrichtung ist allen verpflichtet.', 'F'),
])

REPO = ('DER LETZTE SETZER\n'
        'Um halb sechs, wenn die Stadt noch schläft, schließt Wilhelm Kroll die Werkstatt in der Sedanstraße auf. Der Geruch von Öl und Druckfarbe, der einem entgegenschlägt, hat sich in achtzig Jahren nicht verändert, ebenso wenig wie die Maschine, die den halben Raum einnimmt: eine Setzmaschine aus dem Jahr 1938, vier Tonnen schwer, die aus flüssigem Blei Zeile um Zeile gießt.\n'
        'Kroll ist dreiundachtzig und nach eigener Auskunft der Letzte im Land, der dieses Handwerk noch gewerblich ausübt. Gelernt hat er es bei seinem Vater, der die Werkstatt nach dem Krieg aus Trümmern wieder aufgebaut hatte. Als in den Siebzigerjahren der Fotosatz kam, gaben die Kollegen einer nach dem anderen auf. Kroll blieb, weniger aus Überzeugung, wie er einräumt, als aus Mangel an Alternativen: „Ich konnte ja nichts anderes.“\n'
        'Dass er heute mehr Aufträge hat, als er annehmen kann, verdankt er einer Kundschaft, die sein Vater nicht für möglich gehalten hätte. Kleine Verlage lassen bei ihm Gedichtbände setzen, Brautpaare ihre Einladungen, eine Brauerei ihre Etiketten. Sie alle suchen, was der Bildschirm nicht bietet: Buchstaben, die sich ins Papier drücken und die man mit dem Finger ertasten kann.\n'
        'Kroll betrachtet diese Begeisterung mit freundlicher Skepsis. Die jungen Leute, die ihn besuchen und fotografieren, nennt er „Liebhaber“, was aus seinem Mund nicht nur als Lob gemeint ist. Für ihn war das Setzen nie Kunst, sondern Arbeit, bei der es auf Schnelligkeit und Fehlerlosigkeit ankam. Schönheit, sagt er, sei dabei herausgekommen, wenn man es richtig gemacht habe; gesucht habe sie niemand.\n'
        'Einen Nachfolger hat er nicht. Zwei Lehrlinge haben es versucht und nach wenigen Monaten aufgegeben, der eine wegen der Bleidämpfe, die andere, weil sich von den Aufträgen keine Familie ernähren lasse. Ein Museum hat angeboten, die Maschine zu übernehmen. Kroll hat abgelehnt. Eine Maschine, die nicht läuft, sei keine Maschine mehr, sondern ein Möbel.\n'
        'So wird er, wie er sagt, weitermachen, solange die Hände mitspielen. Und wenn nicht mehr? Er zuckt mit den Schultern und schaltet den Schmelzofen ein. Bis das Blei flüssig ist, dauert es eine Stunde. Zeit genug für einen Kaffee.')
L3 = PART('l-reportage', 'reading', 'Lesen — Teil 3', 'Un reportage', 'Lesen Sie die Reportage und wählen Sie die richtige Lösung.', 6, [
  RP(REPO, 'Wilhelm Kroll blieb bei seinem Handwerk, weil …', ['er nichts anderes gelernt hatte.', 'er von dessen Zukunft überzeugt war.', 'sein Vater es von ihm verlangte.']),
  RP(REPO, 'Seine heutigen Kunden schätzen an seiner Arbeit vor allem, dass …', ['man die Schrift fühlen kann.', 'sie besonders preiswert ist.', 'sie schneller geht als am Computer.']),
  RP(REPO, 'Die Bezeichnung „Liebhaber“ für seine jungen Besucher ist …', ['nicht ohne leisen Spott gemeint.', 'als höchstes Lob gedacht.', 'ein Fachbegriff des Handwerks.']),
  RP(REPO, 'Schönheit war für Kroll beim Setzen …', ['ein Nebenergebnis sorgfältiger Arbeit.', 'das eigentliche Ziel.', 'ohne jede Bedeutung.']),
  RP(REPO, 'Seine Lehrlinge gaben auf, …', ['aus gesundheitlichen und aus finanziellen Gründen.', 'weil ihnen die Arbeit zu langweilig war.', 'weil Kroll zu streng war.']),
  RP(REPO, 'Das Angebot des Museums lehnte er ab, weil …', ['eine stillstehende Maschine für ihn ihren Sinn verliert.', 'das Museum zu wenig zahlen wollte.', 'er die Maschine seinem Sohn vererben will.']),
])

ANZ = ('WEITERBILDUNG — Angebote des Herbstsemesters\n\n'
       'A — Schreibwerkstatt „Der klare Satz“: Für alle, die beruflich Berichte, Gutachten oder Anträge verfassen und es leid sind, nicht verstanden zu werden. Sechs Abende, eigene Texte sind mitzubringen. Keine literarischen Vorhaben.\n\n'
       'B — Rhetorik für Zurückhaltende: Kein Auftrittstraining für geborene Redner, sondern ein Kurs für Menschen, denen das Sprechen vor Gruppen schwerfällt. Kleine Gruppe, Videoaufnahmen nur auf Wunsch. Zwei Wochenenden.\n\n'
       'C — Lesekreis „Kleist und die Folgen“: Gemeinsame Lektüre von „Michael Kohlhaas“ und zwei modernen Bearbeitungen. Vorkenntnisse sind nicht erforderlich, wohl aber die Bereitschaft, wöchentlich fünfzig Seiten zu lesen. Zehn Termine, vormittags.\n\n'
       'D — Verwaltungsdeutsch verstehen: Bescheide, Formulare, Fristen: Der Kurs richtet sich an Zugewanderte mit guten Deutschkenntnissen (ab C1) sowie an Ehrenamtliche, die andere bei Behördengängen begleiten. Mit Übungen an echten Schreiben. Samstags.\n\n'
       'E — Stimme und Aussprache: Einzelunterricht bei einer ausgebildeten Sprecherin für alle, die häufig gebeten werden, sich zu wiederholen, oder deren Stimme rasch ermüdet. Termine nach Vereinbarung; ein ärztliches Attest ist nicht nötig.\n\n'
       'F — Literarisches Übersetzen aus dem Französischen: Werkstatt unter Leitung einer preisgekrönten Übersetzerin. Voraussetzung: sehr gute Kenntnisse beider Sprachen und eine Probeübersetzung von zwei Seiten. Blockseminar in den Herbstferien.\n')
def AZ(person, letter):
    labels = {l: 'Angebot ' + l for l in 'ABCDEF'}
    others = [labels[l] for l in 'ABCDEF' if l != letter]
    return RP(ANZ, person, [labels[letter]] + others[:3])
L4 = PART('l-anzeigen', 'reading', 'Lesen — Teil 4', 'Des annonces : quelle offre pour qui ?', 'Lesen Sie die Anzeigen. Welches Angebot passt zu welcher Person?', 8, [
  AZ('Herr Tamm ist Ingenieur. Seine Gutachten gelten bei den Auftraggebern als schwer lesbar.', 'A'),
  AZ('Frau Okafor hilft in ihrer Freizeit Geflüchteten beim Ausfüllen von Anträgen und versteht die Antworten der Ämter selbst oft nicht.', 'D'),
  AZ('Herr Lindqvist soll bei der Hochzeit seiner Tochter eine Rede halten und bekommt schon beim Gedanken daran feuchte Hände.', 'B'),
  AZ('Frau Bertrand ist in Lyon aufgewachsen, lebt seit zwanzig Jahren in Köln und möchte endlich einen Roman ins Deutsche bringen.', 'F'),
  AZ('Herr Yıldız unterrichtet sechs Stunden am Tag und ist abends regelmäßig heiser.', 'E'),
  AZ('Frau Sommer ist seit Kurzem im Ruhestand, hat vormittags Zeit und möchte sich mit anderen über einen Klassiker austauschen.', 'C'),
  AZ('Herr Petit spricht fließend Deutsch, ist aber an einem Bescheid des Finanzamts verzweifelt.', 'D'),
  AZ('Frau Jansen wird von Kunden am Telefon häufig gebeten, deutlicher zu sprechen.', 'E'),
])

# ═════════════════════════ Schreiben ═════════════════════════
S1 = PART('s-umformung', 'writing', 'Schreiben — Teil 1', 'Reformuler un exposé', 'Formulieren Sie den Satz um, ohne den Sinn zu verändern. Wählen Sie die korrekte Umformung.', 3, [
  RQ(['Trotz erheblicher Bedenken des Stadtrats wurde das Projekt genehmigt.',
      'Trotz der Stadtrat erhebliche Bedenken hatte, wurde das Projekt genehmigt.',
      'Wegen erheblicher Bedenken des Stadtrats wurde das Projekt genehmigt.',
      'Trotz erheblichen Bedenken dem Stadtrat wurde das Projekt genehmigt.'],
     '★ „Obwohl der Stadtrat erhebliche Bedenken hatte, wurde das Projekt genehmigt.“ — Formulieren Sie mit einer Präposition.'),
  RQ(['Die Ergebnisse lassen sich nicht ohne Weiteres auf andere Länder übertragen.',
      'Die Ergebnisse lassen nicht ohne Weiteres auf andere Länder übertragen werden.',
      'Die Ergebnisse sind nicht ohne Weiteres auf andere Länder übertragen.',
      'Die Ergebnisse lassen sich ohne Weiteres auf andere Länder übertragen.'],
     '★ „Man kann die Ergebnisse nicht ohne Weiteres auf andere Länder übertragen.“ — Formulieren Sie ohne „man“ und ohne „können“.'),
  RQ(['Der Minister erklärte, er habe von den Vorgängen nichts gewusst und werde den Bericht umgehend prüfen lassen.',
      'Der Minister erklärte, er hat von den Vorgängen nichts gewusst und wird den Bericht umgehend prüfen lassen.',
      'Der Minister erklärte, er sei von den Vorgängen nichts gewusst und würde den Bericht umgehend geprüft lassen.',
      'Der Minister erklärte, ich habe von den Vorgängen nichts gewusst und werde den Bericht umgehend prüfen lassen.'],
     '★ Der Minister: „Ich habe von den Vorgängen nichts gewusst und werde den Bericht umgehend prüfen lassen.“ — Geben Sie die Aussage in der indirekten Rede wieder.'),
])
S2 = PART('s-leserbrief', 'writing', 'Schreiben — Teil 2', 'Lettre de lecteur et recension', 'Lesen Sie die Aufgabe und wählen Sie den besten Text.', 2, [
  RQ(['Mit Interesse habe ich Ihren Kommentar zur Abschaffung der Museumstexte gelesen, dem ich in der Sache zustimme, in einem Punkt jedoch widersprechen möchte. Dass fehlende Erläuterungen weniger gebildete Besucher benachteiligen, ist nicht von der Hand zu weisen. Der Verdacht, es gehe lediglich ums Sparen, scheint mir allerdings voreilig: Die Direktion hat, soweit mir bekannt ist, zugleich Führungen für Schulklassen ausgebaut. Gerechter wäre es daher, das Haus an den Ergebnissen dieses Versuchs zu messen, statt ihm von vornherein unlautere Motive zu unterstellen.',
      'Mit Interesse habe ich Ihren Kommentar zur Abschaffung der Museumstexte gelesen, den ich in der Sache zustimme, in einem Punkt jedoch widersprechen möchte. Dass fehlende Erläuterungen benachteiligen weniger gebildete Besucher, ist nicht von der Hand zu weisen. Der Verdacht, es geht lediglich ums Sparen, scheint mich allerdings voreilig. Gerechter wäre es daher, das Haus an die Ergebnisse dieses Versuchs zu messen, statt es von vornherein unlautere Motive unterstellen.',
      'Ihr Kommentar ist totaler Unsinn. Ich gehe oft ins Museum und lese nie die Schilder, also braucht sie auch sonst keiner. Die Direktorin hat völlig recht, und Sie haben einfach keine Ahnung von Kunst.',
      'Ich habe Ihren Kommentar gelesen. Er handelt von einem Museum. Dort gibt es Bilder und Texte. Manche Leute lesen die Texte, andere nicht. Ich finde Museen schön. Am liebsten gehe ich sonntags hin.'],
     '★ Aufgabe: Schreiben Sie einen Leserbrief zum Kommentar über die Museumstexte. Nehmen Sie differenziert Stellung: Stimmen Sie in einem Punkt zu und widersprechen Sie in einem anderen.'),
  RQ(['Der Roman besticht weniger durch seine Handlung, die sich in wenigen Sätzen zusammenfassen ließe, als durch die Genauigkeit, mit der er das Schweigen einer Familie ausleuchtet. Dass der Erzähler bis zuletzt offenlässt, wer die Schuld trägt, mag manchen Leser unbefriedigt zurücklassen; mir scheint gerade darin die Stärke des Buches zu liegen.',
      'Der Roman besticht weniger durch seine Handlung, die sich in wenigen Sätzen zusammenfassen ließ, sondern durch die Genauigkeit, mit die er das Schweigen einer Familie ausleuchtet. Dass der Erzähler bis zuletzt offenlässt, wer trägt die Schuld, mag manchen Leser unbefriedigt zurückzulassen.',
      'Das Buch ist echt super, ich konnte gar nicht aufhören. Die Story ist mega spannend und das Ende total krass. Unbedingt lesen!',
      'Der Roman hat dreihundert Seiten und ist bei einem großen Verlag erschienen. Er kostet zweiundzwanzig Euro. Der Autor wurde 1975 geboren und lebt in Leipzig.'],
     '★ Aufgabe: Sie schreiben für eine Literaturzeitschrift eine Buchrezension. Welcher Abschnitt wertet das Buch begründet und in angemessenem Stil?'),
])

write_bank('GOETHEC2', [H1, H2, H3, L1, L2, L3, L4, S1, S2], (30, 30, 5),
  'Questions rédigées par Koto Quest au format de l’examen officiel Goethe-Zertifikat C2 : Großes Deutsches Sprachdiplom (Goethe-Institut : trois parties de Hören, quatre de Lesen, deux de Schreiben, consignes en allemand, modules notés sur 100 et validés séparément à 60 points). L’épreuve Schreiben se fait par choix multiple et l’épreuve orale (Sprechen) n’est pas évaluée. Ce ne sont pas des questions officielles.',
  'Questions written by Koto Quest in the format of the official Goethe-Zertifikat C2: Großes Deutsches Sprachdiplom exam (Goethe-Institut: three Hören parts, four Lesen parts, two Schreiben parts, instructions in German, modules marked out of 100 and passed separately at 60 points). The Schreiben test is multiple choice and the speaking test (Sprechen) is not assessed. They are not official questions.',
  {'Reportages : vrai ou faux': 'Reports: true or false', 'Une conversation informelle : qui pense quoi ?': 'An informal conversation: who thinks what?', 'Une interview d’expert': 'An interview with an expert',
   'Un texte de fond': 'An in-depth text', 'Un commentaire : quel paragraphe ?': 'A commentary: which paragraph?', 'Un reportage': 'A feature report', 'Des annonces : quelle offre pour qui ?': 'Advertisements: which offer for whom?',
   'Reformuler un exposé': 'Rephrasing a talk', 'Lettre de lecteur et recension': 'Reader’s letter and review'})
