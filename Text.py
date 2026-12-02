# This one truly is the Heart of all the files. In this file every string is stored of which
# the game makes us in order to display an describe our world.


b_text = '''    Willkommen in der Simulation: 
        
    Dein Blick flackert – die Umgebung um dich herum formt sich langsam aus digitalen Artefakten, während das System lädt. 
    Der metallische Klang von klappernden Tasten verklingt, dann: Stille.

    Plötzlich bist du da. Kein kaltes Rechenzentrum, keine blinkenden Konsolen – sondern Stein, Holz und Nebel. 
    Ein Hauch von feuchter Erde dringt in deine Nase, während der Wind leise durch die Bäume säuselt. 
    Über dir ragen die Mauern einer düsteren Festung auf, die Türme von der Zeit gezeichnet.

    Ein kaltes, fremdes Gefühl kriecht deinen Rücken hinauf.

    Du bist gefangen.

    Die Simulation, einst ein harmloses Mittelalter-Programm, wurde kompromittiert. Jemand – oder etwas – versucht, dich hier drin zu halten. 
    
    Der Code ist beschädigt, die Welt instabil, doch eines ist sicher:

    Wenn du keinen Ausweg findest, wirst du gehackt.

    Ein schwaches Flackern in der Luft – eine Systemmeldung erscheint vor deinen Augen:

    'Zugriffsrechte eingeschränkt. Firewall kompromittiert. Sicherheitsprotokolle deaktiviert. Ausgang ungewiss.'

    Die Meldung verschwindet. Plötzlich ertönt eine Stimme:

            "\033[3mHallo....mhmhmhh. Willkommen in meiner kleinen Welt oder soll ich besser sagen deiner Welt. 
             Wie du bereits gemerkt hast bin ich in dein System eingedrungen
             und habe dafür gesorgt, dass wir beide Zeit haben ein kleines Spiel zu spielen....mhmhmhmhm: 
             Du musst 14 Ebenen durchschreiten und mich besiegen. Wenn du mich besiegst, dann logge ich mich aus 
             und hinterlasse dir eine Notiz mit der Schwachstelle, mit deren Hilfe ich hier rein gekommen bin.
             Damit dieses Spiel etwas spannender wird habe ich ein paar 'Überraschungen' eingeschleust. 
             Sollte eine dieser 'Überraschungen' auf deinem Weg dafür sorgen, dass deine HP auf 0 fallen gehört dein System und deine Seele mir....mhmhm
             Aber da ich ein gerechter Hacker bin wird dein erfolgreicher 'Umgang' mit diesen, mit Items belohnt.

             Nun denn, auf, auf. Ich bin gespannt wie weit du kommst.....hahahahahah.\033[0m"

    Das diabolische lachen verhallt im Nichts und in dir entbrennt ein Verlangen den Hacker aus deinem System zu verbannen.\n'''


#============================================================================================================================================

c_select = '''Wähle deinen Helden:
    
    1 = Krieger   | HP: 100 | Angriff: 10 | Verteidigung: 10 | Spezial-Fähigkeit: Berserker (Erhöht seinen Angriff für drei Runden um 10 Punkte.)
    2 = Magier    | HP: 100  | Angriff: 25 | Verteidigung: 3  | Spezial-Fähigkeit: Feuerball (Verursache sofort doppelt Schaden.)
    3 = Schurke   | HP: 85  | Angriff: 15 | Verteitidung: 5  | Spezial-Fahigkeit: Unsichtbarkeit (Erleide für drei Runden keinen Schaden.)\n'''


#============================================================================================================================================
#============================================================================================================================================

North = ["Vor dir erstreckt sich eine düstere Burgmauer, gespickt mit moosbewachsenen Zinnen. Ein kalter Windhauch trägt das entfernte Echo klappernder Ketten zu dir.",
         "Du betrittst einen nebligen Waldpfad, dessen knorrige Äste wie gierige Finger in die Dunkelheit ragen. Ein unheimliches Flüstern scheint aus den Schatten zu kommen.",
         "Ein verwittertes Stadttor versperrt den Weg. Die Torflügel hängen schief in ihren Angeln, und tiefe Kratzspuren zeugen von etwas, das verzweifelt hinein- oder hinauswollte.",
         "Vor dir öffnet sich eine verlassene Taverne, ihr Türschild schaukelt quietschend im Wind. Auf dem Boden liegen zerbrochene Krüge, und ein modriger Geruch erfüllt die Luft.",
         "Du stehst auf einer windgepeitschten Klippe, die scharf ins Nichts abfällt. Der Boden unter deinen Füßen ist rissig, als hätte die Zeit selbst an ihm genagt.",
         "Eine alte Schmiede erhebt sich aus der Dunkelheit, das rußige Dach halb eingestürzt. Kalte Asche bedeckt den Boden, doch auf dem Amboss liegt ein rostiges Schwert.",
         "Du erreichst einen Marktplatz, dessen Stände verlassen und geplündert sind. Zwischen den umgeworfenen Kisten raschelt etwas im Schatten.",
         "Ein schmaler Steg führt über einen trüben Burggraben. Die Holzbalken sind glitschig, und in der Tiefe darunter blubbert etwas, das besser ungestört bleibt.",
         "Vor dir liegt eine verfallene Kapelle. Das große Buntglasfenster ist zerbrochen, und der Boden ist mit alten Pergamenten übersät. Ein kaum hörbares Wispern liegt in der Luft.",
         "Ein enger Felstunnel erstreckt sich nach Norden. Die Wände sind mit unleserlichen Runen bedeckt, und ein seltsames, grünes Licht flackert in der Ferne."]

#============================================================================================================================================

South = ["Ein staubiger Pfad führt hinab in eine karge Einöde. Die Luft flimmert von Hitze, und in der Ferne siehst du die Überreste eines niedergebrannten Dorfes.",
         "Vor dir erstreckt sich eine sumpfige Lichtung. Der Boden gibt unter jedem Schritt leicht nach, und trübe Wasserlachen spiegeln verzerrt das fahle Licht der Umgebung.",
         "Ein massives Holztor, mit Eisen beschlagen, versperrt den Weg. Auf ihm sind seltsame Symbole eingeritzt, die in schwachem, roten Licht pulsieren.",
         "Du betrittst eine alte Arena, deren steinerne Ränge von der Zeit gezeichnet sind. Knochen und rostige Waffen liegen in der sandigen Mitte verstreut.",
         "Eine zerklüftete Schlucht öffnet sich vor dir, tief und undurchdringlich. Eine wackelige Hängebrücke führt hinüber, doch einige Seile sind bereits gerissen.",
         "Vor dir ragt ein verfallener Wachturm in den Himmel. Der Eingang ist nur ein dunkles Loch, aus dem ein kalter Luftzug dringt.",
         "Eine von Disteln überwucherte Straße schlängelt sich nach Süden. Alte Wagenräder stecken im Boden fest, als wäre ein ganzer Konvoi hier gestrandet.",
         "Ein endloser Friedhof erstreckt sich vor dir, seine Grabsteine von der Zeit zerfressen. Nebel kriecht über die feuchten Steine, und irgendwo tickt eine alte Uhr.",
         "Vor dir liegt ein alter Brunnen, um dessen Rand brüchige Steine liegen. Ein Blick hinab offenbart nur Dunkelheit, aber du meinst, ein leises Tropfen zu hören.",
         "Ein gewaltiges eiserne Tor steht offen, als wäre jemand in Eile geflohen. Dahinter liegt eine Festung, deren düstere Hallen von tiefer Stille erfüllt sind."]

#============================================================================================================================================

West = ["Ein schmaler Gebirgspfad windet sich nach Westen. Lose Steine lösen sich unter deinen Füßen und poltern in die endlose Tiefe hinab.",
        "Vor dir erstreckt sich ein dorniges Dickicht. Die knorrigen Äste greifen nach dir, und der Wind trägt das entfernte Knarren von Holz mit sich.",
        "Du erreichst eine verlassene Mühle, deren Flügel langsam im Wind knarren. Der Boden ist mit Korn und alten Werkzeugen bedeckt – doch niemand scheint hier zu sein.",
        "Eine alte Karawanserei liegt am Wegesrand. Verwitterte Stoffdächer flattern im Wind, und in einer dunklen Ecke glimmt noch eine fast erloschene Laterne.",
        "Ein gewaltiges Heckenlabyrinth versperrt den Weg. Die Gänge sind eng, und aus den Tiefen ertönt das entfernte Kratzen von etwas Unbekanntem.",
        "Vor dir taucht eine halb eingestürzte Brücke auf. Die alten Seile knarzen bedrohlich, während unter ihr ein reißender Fluss gegen die Felsen tobt.",
        "Eine alte Gasse führt zwischen baufälligen Fachwerkhäusern hindurch. Fensterläden klappern im Wind, und eine Tür schwingt quietschend auf und zu.",
        "Du betrittst eine verlassene Schmugglerhöhle. Der Geruch von Salz und altem Schießpulver liegt in der Luft, und einige leere Kisten stehen noch am Rand des Raumes.",
        "Vor dir ragt ein gewaltiger Baum mit ausgehöhltem Stamm empor. Seine Äste wirken wie Arme, die in den Himmel greifen, und aus dem Inneren kommt ein leises Ticken.",
        "Ein nebliger Strand breitet sich vor dir aus. Die Reste eines uralten Schiffswracks ragen aus dem Sand, und Möwen kreischen in der Ferne."]

#============================================================================================================================================

East = ["Ein langer Fluss zieht sich durch das Land, sein Wasser träge und dunkel. Eine schmale Holzbrücke führt darüber, doch sie wirkt morsch und instabil.",  
        "Vor dir ragt ein alter Obelisk aus der Erde, übersät mit geheimnisvollen Runen. Die Luft um ihn vibriert leicht, als würde er eine uralte Energie speichern." , 
        "Du betrittst einen dichten Bambuswald. Der Wind pfeift zwischen den hohen Halmen, und irgendwo raschelt es – als würde dich jemand beobachten.",  
        "Eine verlassene Handelsstraße schlängelt sich nach Osten. Karrenreste und zerfetzte Stoffe zeugen von einem eiligen Aufbruch oder einer Plünderung.",
        "Ein endlos wirkendes Mohnblumenfeld breitet sich vor dir aus. Die Blüten wiegen sich im Wind, doch zwischen ihnen ragen vereinzelt verdorrte, schwarze Pflanzen auf.",  
        "Du erreichst eine tiefe Höhle, deren Eingang von riesigen Fledermäusen bewacht wird. Ihre Augen glühen rötlich im Halbdunkel, während Tropfen von der Decke fallen.",  
        "Ein Turm aus schwarzem Stein steht einsam in der Ferne. Kein Fenster ziert seine Wände, und doch hast du das unheimliche Gefühl, dass dich jemand beobachtet.",  
        "Vor dir erhebt sich eine seltsame Statue, halb verfallen und von Moos überwuchert. Ihr Gesicht ist kaum noch zu erkennen, doch ihre Haltung scheint eine Warnung auszusprechen.",  
        "Ein von Fackeln gesäumter Tunnel führt nach Osten. Die Flammen tanzen unruhig, als würden sie auf etwas reagieren, das noch verborgen liegt.",  
        "Eine Brache voller zerborstener Waffen und rostiger Rüstungen liegt vor dir. Der Wind trägt das Echo längst vergangener Schlachten, und ein einsames Banner flattert traurig im Staub."  ]

#============================================================================================================================================
#============================================================================================================================================

Obstacles = ["Ein massiver Baumstamm liegt quer über den Pfad, als wäre er mit brutaler Kraft gefällt worden.\nAls du näher trittst, verdichtet sich der Schatten dahinter – aus der Dunkelheit tritt eine vermummte Gestalt.",
            "Ein tiefer Riss klafft im Boden vor dir – als hätte die Erde selbst entschieden, den Weg zu verschlingen. Gerade als du einen Umweg suchst, steigt aus der Spalte eine dunkle Gestalt empor.", 
            "Ein schweres Gittertor ist plötzlich aus dem Boden gefahren, seine rostigen Stacheln versperren jeden Durchgang. Als du nach einem Mechanismus suchst, hörst du ein leises, heiseres Lachen.\nEine vermummte Gestalt lehnt lässig an den Gitterstäben. ",  
            "Dichter Nebel wallt auf und verschluckt den Weg – du kannst nicht einmal deine eigenen Hände sehen. Plötzlich zeichnet sich eine dunkle Silhouette im Nebel ab, ihre Augen glimmen schwach.",
            "Ein Berg von Knochen türmt sich vor dir auf, als wäre dies ein Ort, den niemand lebend verlassen hat. Dann, aus den Schatten zwischen den Schädeln, bewegt sich eine Gestalt langsam auf dich zu.",
            "Ein Schwarm wütender Krähen stürzt sich kreischend herab, ihre scharfen Schnäbel machen ein Weitergehen unmöglich. Sie kreisen um eine dunkle Gestalt, die sich inmitten des Chaos auf dich zubewegt.",
            "Der Boden unter deinen Füßen beginnt zu bröckeln, ein Abgrund öffnet sich und zwingt dich zum Stehenbleiben. Gerade als du zurückweichen willst, steht plötzlich eine Gestalt am Rand des Abgrunds, \nals wäre sie aus dem Nichts erschienen.",  
            "Eine Wand aus pechschwarzen Dornen ragt vor dir auf – jeder Zweig scheint sich nach deinem Fleisch zu sehnen. Zwischen den Ranken tritt langsam eine dunkle Gestalt hervor.", 
            "Ein unheilvolles Summen erfüllt die Luft, und plötzlich taucht eine riesige Insektenschwarm-Barriere vor dir auf. Doch mitten in der Bewegung verharren die Kreaturen, als eine Gestalt sich unter ihnen erhebt.",  
            "Runen auf dem Boden leuchten plötzlich auf, und eine unsichtbare Kraft schleudert dich zurück – Magie hält diesen Weg verschlossen. Neben den Zeichen formt sich eine Silhouette aus Schatten und tritt auf dich zu."]

#============================================================================================================================================

w_text = '''"Das Flackern der Welt wird stärker. Die Luft selbst scheint zu zerreißen, als der Code um dich herum in Fragmente zerbricht. Mit einem letzten, entschlossenen Schritt durchbrichst du die Simulation – ein blendendes Licht umhüllt dich, und plötzlich… Stille.

Ein Moment vergeht. Dann zwei.

Plötzlich bist du zurück. Der dumpfe Klang einer Tastatur, das leise Surren eines Prozessors – vertraute Geräusche dringen an dein Ohr. 
Die Simulation ist vorbei. Du hast dich durch die mittelalterliche Falle gekämpft, hast getäuscht, gehackt, überlebt.

Ein Systemfenster taucht vor dir auf:

"Sicherheitslücke geschlossen. Angriff abgewehrt. Verbindung zur Realität wiederhergestellt."

Du lehnst dich zurück. Dein Herz rast noch immer. Doch du hast es geschafft.

Du wurdest nicht gehackt. Du hast gewonnen."'''

#============================================================================================================================================

l_text = '''"Die Welt um dich beginnt zu verzerren. Pixel flackern, Texturen verschwimmen – ein Fehler im System? Nein. Es ist zu spät.

        Plötzlich friert alles ein. Die Luft wird schwer, als wäre sie mit unsichtbaren Ketten um dich geschlungen. 
        Dein Körper gehorcht nicht mehr, deine Gedanken verlangsamen sich. Kalte Zahlen und fremde Codes tauchen in deinem Sichtfeld auf,
        pulsierend wie der letzte Herzschlag eines sterbenden Systems.

        "Zugriffsrechte überschrieben."
        "Firewall zerstört."
        "Identität kompromittiert."

        Ein verzerrtes Flüstern kriecht durch die Dunkelheit – oder ist es eine Stimme? Kein Entkommen. Kein Neustart.

        Du wurdest gehackt.

        Alles verblasst."'''

#============================================================================================================================================

first_section = '''Die Umgebung engt dich mehr und mehr ein. Die kalte fast schon eisige Luft pfeift durch die Ritzen des alten gemäuers und schnürt dich förmlich zusammen. 
Fast so, als ob zwei riesige Hände dich umgreifen um dich festzuhalten.... Doch du weißt, wenn du dich nicht bewegst und einen Ausweg findest gewinnt der Hacker.... 
        
        Wohin führt dich dein erster Schritt? 
        
        Tippe:

        n für Norden
        o für Osten
        s für Süden
        w für Westen
        
        '''

#============================================================================================================================================

regular_input = '''Wohin möchtest du als nächstes? (n = Norden; o = Osten, s = Süden, w = Westen)
----------------------------------------------------------------------------------------------------'''

#============================================================================================================================================
# From here on right to the bottom begins the in the functions.py file mentioned question and answer 
# which we make us of in the quiz and obstalce funciton

question_1 = 'Hallo, ich bin von der IT-Abteilung. Wir haben verdächtige Aktivitäten auf deinem Konto bemerkt. Um dein Konto zu schützen, brauche ich jetzt dein Passwort. Vertrau mir, ich helfe dir nur.'

answers_1 = [
    {"text": "Nein, ich gebe mein Passwort niemals weiter!", "richtig": True},
    {"text": "Natürlich, hier ist mein Passwort.", "falsch": False},
    {"text": "Okay, aber nur, wenn du mir versprichst, es nicht zu missbrauchen.", "falsch": False},
    {"text": "Ich schreibe es dir auf und lege es auf meinen Schreibtisch.", "falsch": False}
]

#============================================================================================================================================

question_2 = "„Oh, du hast einen USB-Stick auf dem Parkplatz gefunden? Er könnte geheime Unternehmensinformationen enthalten! Stecke ihn doch in deinen Rechner, um zu sehen, was darauf ist.“"

answers_2 = [
    {"text": "Niemals! Ein fremder USB-Stick kann Schadsoftware enthalten.", "richtig": True},
    {"text": "Gute Idee! Ich schaue sofort nach.", "richtig": False},
    {"text": "Ich frage meinen Kollegen, ob er es ausprobieren will.", "richtig": False},
    {"text": "Ich bringe ihn nach Hause und schaue dort nach.", "richtig": False}
]

#============================================================================================================================================

question_3 = "„Oh, du hast einen USB-Stick auf dem Parkplatz gefunden? Er könnte geheime Unternehmensinformationen enthalten! Stecke ihn doch in deinen Rechner, um zu sehen, was darauf ist.“"

answers_3 = [
    {"text": "Niemals! Ein fremder USB-Stick kann Schadsoftware enthalten.", "richtig": True},
    {"text": "Gute Idee! Ich schaue sofort nach.", "richtig": False},
    {"text": "Ich frage meinen Kollegen, ob er es ausprobieren will.", "richtig": False},
    {"text": "Ich bringe ihn nach Hause und schaue dort nach.", "richtig": False}
]

#============================================================================================================================================

question_4 = "„Ich bin ein neuer Mitarbeiter, aber meine Zugangskarte funktioniert nicht. Sei doch so nett und lass mich kurz mit dir ins Gebäude, ja?“"

answers_4 = [
    {"text": "Nein, jeder Mitarbeiter muss sich selbst ausweisen.", "richtig": True},
    {"text": "Klar, ich halte die Tür für dich auf.", "richtig": False},
    {"text": "Ich frage einfach nicht nach und lasse dich rein.", "richtig": False},
    {"text": "Ich nehme dich mit bis zu meinem Büro, dann kannst du alleine weitergehen.", "richtig": False}
]

#============================================================================================================================================

question_5 = "„Hey, schau mal! Ich habe hier einen Link, der eine super wichtige Nachricht für dich enthält. Klicke schnell drauf, bevor es zu spät ist!“"

answers_5 = [
    {"text": "Nein, ich überprüfe erst, ob der Link sicher ist.", "richtig": True},
    {"text": "Natürlich, ich klicke sofort!", "richtig": False},
    {"text": "Ich leite ihn an meine Freunde weiter, damit sie auch draufklicken können.", "richtig": False},
    {"text": "Ich kopiere den Link in eine E-Mail und sende ihn an meine private Adresse.", "richtig": False}
]

#============================================================================================================================================

question_6 = "„Dein Chef braucht dringend eine Überweisung an einen neuen Geschäftspartner. Er ist gerade nicht erreichbar, aber du kannst das sicher für ihn erledigen. Vertrau mir, das ist absolut wichtig!“"

answers_6 = [
    {"text": "Ich überprüfe die Anfrage direkt bei meinem Chef.", "richtig": True},
    {"text": "Kein Problem, ich überweise sofort das Geld.", "richtig": False},
    {"text": "Ich schicke die Bankdaten an meine Kollegen, damit sie auch Bescheid wissen.", "richtig": False},
    {"text": "Ich teile die Informationen auf Social Media, damit andere sehen, wie wichtig ich bin.", "richtig": False}
]

#============================================================================================================================================

question_7 = "„Ich sehe, du hast ein Post-it mit deinem Passwort auf deinem Bildschirm kleben. Ich nehme es mal kurz, um dir mit deinem Konto zu helfen.“"

answers_7 = [
    {"text": "Ich speichere meine Passwörter sicher und teile sie mit niemandem.", "richtig": True},
    {"text": "Na klar, du scheinst vertrauenswürdig.", "richtig": False},
    {"text": "Ich schreibe mein Passwort gleich noch größer auf.", "richtig": False},
    {"text": "Ich teile es per E-Mail mit dir, damit du es immer hast.", "richtig": False}
]

#============================================================================================================================================

question_8 = "„Wir haben verdächtige Aktivitäten auf deinem Bankkonto festgestellt. Klicke auf diesen Link, um dein Konto zu verifizieren, sonst wird es gesperrt!“"

answers_8 = [
    {"text": "Ich prüfe direkt bei meiner Bank, ob das stimmt.", "richtig": True},
    {"text": "Schnell klicken, bevor mein Geld weg ist!", "richtig": False},
    {"text": "Ich teile den Link mit meinen Freunden, damit sie auch überprüfen können.", "richtig": False},
    {"text": "Ich gebe meine Daten ein, um das Problem sofort zu lösen.", "richtig": False}
]

#============================================================================================================================================

question_9 = "„Wow, dein Kollege hat geheime Firmenunterlagen im Mülleimer entsorgt. Lass uns mal reinschauen, vielleicht gibt es spannende Infos!“"

answers_9 = [
    {"text": "Ich werfe sensible Dokumente immer in den Schredder.", "richtig": True},
    {"text": "Guter Plan! Ich suche sofort danach.", "richtig": False},
    {"text": "Ich mache ein Foto davon und teile es in meiner Gruppe.", "richtig": False},
    {"text": "Ich nehme die Unterlagen mit nach Hause, um sie später anzusehen.", "richtig": False}
]

#============================================================================================================================================

question_10 = "„Ich bin dein Vorgesetzter und brauche dringend deine Zugangsdaten, um eine wichtige Präsentation abzurufen. Gib sie mir jetzt!“"

answers_10 = [
    {"text": "Ich teile meine Zugangsdaten niemals, egal wer fragt.", "richtig": True},
    {"text": "Natürlich, Chef! Hier sind sie.", "richtig": False},
    {"text": "Ich schicke sie per E-Mail an dich.", "richtig": False},
    {"text": "Ich rufe die IT-Abteilung an und frage, ob das in Ordnung ist.", "richtig": False}
]

#============================================================================================================================================

question_11 = "„Oh nein! Dein Computer wurde mit einem Virus infiziert! Lade sofort dieses Schutzprogramm herunter, um deinen PC zu retten!“"

answers_11 = [
    {"text": "Ich überprüfe erst, ob das wirklich von meiner IT-Abteilung kommt.", "richtig": True},
    {"text": "Schnell herunterladen, bevor mein PC kaputtgeht!", "richtig": False},
    {"text": "Ich leite die Nachricht an meine Kollegen weiter.", "richtig": False},
    {"text": "Ich schicke den Link an meine private E-Mail-Adresse, um ihn später zu prüfen.", "richtig": False}
]

#============================================================================================================================================

all_answers = [ 
    answers_1, 
    answers_2, 
    answers_3, 
    answers_4, 
    answers_5, 
    answers_6, 
    answers_7, 
    answers_8, 
    answers_9, 
    answers_10, 
    answers_11
]

#============================================================================================================================================

question_pool = [
    {
        "question": question_1,
        "answers": answers_1
    },
    {
        "question": question_2,
        "answers": answers_2
    },
    {
        "question": question_3,
        "answers": answers_3
    },
    {
        "question": question_4,
        "answers": answers_4
    },
    {
        "question": question_5,
        "answers": answers_5
    },
    {
        "question": question_6,
        "answers": answers_6
    },
    {
        "question": question_7,
        "answers": answers_7
    },
    {
        "question": question_8,
        "answers": answers_8
    },
    {
        "question": question_9,
        "answers": answers_9
    },
    {
        "question": question_10,
        "answers": answers_10
    },
    {
        "question": question_11,
        "answers": answers_11
    }
]

#============================================================================================================================================