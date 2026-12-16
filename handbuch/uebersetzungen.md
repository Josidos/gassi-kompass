# Handbuch: Übersetzungen und Sprachfassungen

Teil des Arbeitshandbuchs `CLAUDE.md` und genauso verbindlich. Lies diese Datei ganz, bevor du eine Datei übersetzt oder eine französische oder italienische Originalfassung schreibst. Nennt ein Verweis einen Abschnitt ohne Datei, steht er in `CLAUDE.md` oder in einer anderen Datei unter `handbuch/`: Die Tabelle «Weitere Teile des Handbuchs» in `CLAUDE.md` sagt, was wo steht.

## Alle Sprachen überall

Entscheid von Joss vom 18. November 2026: Wer in der Schweiz wohnt, soll die Regeln seines Ortes in seiner Sprache lesen können, egal welche Amtssprache am Ort gilt. Jede Seite gibt es deshalb auf Deutsch, Französisch und Italienisch: Kantone, Gemeinden, Bund, Themenseiten, Startseite und «Über diese Seite». Dieser Abschnitt geht älteren Sätzen im Handbuch vor, die Übersetzungen ausschliessen. Seit dem 11. Dezember 2026 gibt es dazu jede Seite auf Englisch, immer als Übersetzung, siehe «Englisch» am Ende dieser Datei.

### Originalfassung und Übersetzung

- **Originalfassung:** die Datei in einer Amtssprache des Ortes, ohne das Feld `uebersetzt_aus`. Ihre Texte stammen aus den amtlichen Quellen in dieser Sprache. Zweisprachige Kantone haben zwei Originalfassungen (BE, FR und VS deutsch und französisch, GR deutsch und italienisch). Für den Bund gibt es drei: `data/schweiz.json`, `data/fr-ch/schweiz.json` und `data/it-ch/schweiz.json`, jede aus den Seiten des Bundes in ihrer Sprache.
- **Übersetzung:** die Datei in einer Sprache, die am Ort nicht Amtssprache ist. Sie liegt dort, wo auch eine Originalfassung dieser Sprache läge (`data/fr-ch/kantone/zh.json`, `data/it-ch/gemeinden/zh/zuerich.json`, `data/kantone/vd.json`). Sie trägt `uebersetzt_aus` (Sprache der Originalfassung: `de`, `fr` oder `it`) und `original` (Prüfsumme der Originalfassung zum Zeitpunkt der Übersetzung). Gibt es zwei Originalfassungen, wird aus der deutschen übersetzt.
- **Gleicher Aufbau.** Eine Übersetzung hat dieselben Felder wie ihre Originalfassung, in jeder Liste gleich viele Einträge in derselben Reihenfolge und dieselben Werte in `id`, `kanton`, `kurz`, `bfs`, `ton`, `saison`, `von`, `bis` und in allen Quellenlisten. Sie braucht keine eigene Recherche und keine neuen Quellen.
- **Was die Übersetzung nicht enthält:** `geprueft` (der Generator nimmt das Prüfdatum der Originalfassung) und bei Kantonen `name`, `im`, `des` (der Generator setzt sie aus `kantonsformen()` in `build.py` ein: «Canton de Zurich», «dans le canton de Zurich», «du canton de Zurich», «Cantone di Zurigo», «Kanton Waadt»).
- **Zahlen bleiben Ziffern.** Jeder Betrag, jedes Datum, jede Frist, jeder Abstand und jede Artikelnummer steht in der Übersetzung mit denselben Ziffern wie im Original, im Format der Zielsprache («1er avril», «1° aprile», «CHF 120»). `build.py` vergleicht die Zahlen Feld für Feld und meldet jede Abweichung als Fehler. Darum: Steht im Original eine Ziffer, steht sie auch in der Übersetzung («1 Jahr» wird «1 an», nicht «un an»). Steht im Original ein Zahlwort, bleibt es ein Zahlwort. Ein Datum in Ziffern bleibt in Ziffern («1.4. bis 31.7.» wird «du 1.4. au 31.7.» oder «dal 1.4. al 31.7.»).
- **Eigennamen.** Namen von Gesetzen, Verordnungen, Reglementen, Ämtern und amtlichen Listen bleiben in der Originalsprache. Beim ersten Vorkommen darf eine kurze Übersetzung in Klammern folgen: «selon le Hundegesetz (loi sur les chiens)», «Stadtpolizei Zürich (police municipale)». Namen von Hunderassen bleiben, wie sie sind. Kantone heissen wie in `KANTONSNAMEN`. Orte behalten den amtlichen Namen, ausser die Zielsprache hat einen gebräuchlichen eigenen (Zurich, Zurigo, Bâle, Basilea, Lucerne, Lucerna, Saint-Gall, San Gallo, Coire, Coira, Berne, Berna, Genf, Ginevra, Neuenburg, Freiburg, Friburgo, Sitten, Soleure, Soletta, Schaffhouse, Sciaffusa, Winterthour). Heisst eine Gemeinde wie ihr Kanton, heisst sie wie in `KANTONSNAMEN` (Glaris, Glarona, Schwytz, Svitto, Zoug, Zugo). Im Zweifel der amtliche Name.
- **Gemeinden:** `name`, `ort` und `in_ort` stehen in der Zielsprache, so wie die Originalfassungen dieser Sprache sie schreiben: «Ville de Zurich», «Zurich», «à Zurich». «Città di Zurigo», «Zurigo», «a Zurigo». «Stadt Lausanne», «Lausanne», «in Lausanne». Die Kartentitel folgen den üblichen Titeln der Zielsprache (siehe «Französische und italienische Daten»), bei Kantonen den sechs festen Titeln.
- **Sprache.** Übersetze den Sinn Satz für Satz, ohne etwas wegzulassen, zu ergänzen oder zu verschärfen. Aus «kann» wird nie «muss». Französisch mit «vous», Italienisch mit «tu», Deutsch mit «du» und Schweizer Rechtschreibung. Kurze Sätze wie im Original. `wald.wo` muss in die festen Sätze der Zielsprache passen: «Gilt jedes Jahr {wo}», «S'applique chaque année {wo}», «Vale ogni anno {wo}».
- **Wortwahl**, damit alle Seiten gleich klingen:

  | Deutsch | Français | Italiano |
  |---|---|---|
  | Leinenpflicht | laisse obligatoire | obbligo di guinzaglio |
  | Hundehaltende | détenteurs de chiens | chi detiene un cane, detentori di cani |
  | Haftpflichtversicherung | assurance responsabilité civile | assicurazione di responsabilità civile |
  | Hundesteuer, Hundetaxe | impôt sur les chiens | imposta sui cani |
  | Anmeldung, anmelden | annonce, annoncer | notifica, annunciare |
  | Übernahme des Hundes | prise en charge du chien | presa a carico del cane |
  | Wohngemeinde | commune de domicile | Comune di domicilio |
  | Zuzug in den Kanton | arrivée dans le canton | trasferimento nel Cantone |
  | Waldrand | lisière | margine del bosco |
  | Freilaufzone | espace de liberté pour chiens | area di svago per cani |
  | Zutrittsverbot | accès interdit | divieto di accesso |
  | Maulkorb | muselière | museruola |
  | Bewilligung | autorisation | autorizzazione |
  | Rasseliste | liste de races | elenco delle razze |
  | Kot | crottes | escrementi |
  | Schilder vor Ort | signalisation sur place | segnaletica sul posto |
  | Busse | amende | multa |
  | Wild und Weidetiere | faune sauvage et pâturages | selvaggina e animali al pascolo |
  | Wildruhezone | zone de tranquillité pour la faune | zona di tranquillità per la fauna |
  | Herdenschutzhund | chien de protection des troupeaux | cane da protezione del bestiame (so das UFAM, Seite «Protezione del bestiame») |
  | Assistenz-, Dienst- und Arbeitshunde | chiens d'assistance, de service et de travail | cani d'assistenza, di servizio e da lavoro |
  | Einreise in die Schweiz | entrée en Suisse | entrata in Svizzera |
  | Pflicht, keine Pflicht (Marke) | Obligatoire, Pas d'obligation | Obbligo, Nessun obbligo |
  | Gemeinde, Kanton, Bund | commune, canton, Confédération | Comune, Cantone, Confederazione |
  | Listenhunde | chiens de la liste | cani dell'elenco |
  | potenziell gefährliche Hunde | chiens potentiellement dangereux | cani potenzialmente pericolosi |
  | bewilligungspflichtig | soumis à autorisation | soggetto ad autorizzazione |
  | Halteberechtigung | autorisation de détention | autorizzazione di detenzione |
  | Ordnungsbusse | amende d'ordre | multa disciplinare |
  | Wesenstest, Wesensprüfung | test de comportement | test caratteriale |
  | Sachkundenachweis | attestation de compétences | attestato di competenza |
  | Wildruhezone, Wildruhegebiet | zone de tranquillité pour la faune | zona di tranquillità per la selvaggina |
  | Jagdbanngebiet | district franc fédéral | bandita federale di caccia |
  | Nutzhund, Hofhund | chien d'utilité, chien de ferme | cane da utilità, cane da fattoria |
  | Gebühr | émolument | tassa |
  | Merkblatt | notice | promemoria |
  | Ersthaltende | personnes qui détiennent un chien pour la première fois | chi detiene un cane per la prima volta |

  Weitere Entscheide zur Wortwahl stehen in den Einträgen der «Kette Übersetzungen» vom 18. November 2026 im Archiv des Protokolls. Wer unsicher ist, sucht dort: `grep -n "Wortwahl" changelog/2026-11.md`.

- **Muster:** `data/fr-ch/kantone/zh.json`, `data/it-ch/kantone/zh.json`, `data/fr-ch/gemeinden/zh/zuerich.json` und `data/it-ch/gemeinden/zh/zuerich.json`, jeweils neben der Originalfassung unter `data/kantone/` und `data/gemeinden/` zu lesen. Für die Wortwahl im Französischen und Italienischen zusätzlich eine Originalfassung dieser Sprache (`data/fr-ch/kantone/vd.json`, `data/it-ch/kantone/ti.json`).
- **Kennzeichnung.** Der Generator setzt unter den Titel jeder übersetzten Seite den Hinweis, dass sie eine Übersetzung ist und in welcher Sprache die amtlichen Quellen sind, mit Link zur Originalfassung. Die Namen der Quellen bleiben in der Originalsprache.
- **Veraltet.** Ändert sich die Originalfassung, stimmt die Prüfsumme nicht mehr. Der Generator zeigt dann auf der übersetzten Seite den Hinweis, dass die Originalfassung neuer ist. Eine veraltete Übersetzung wird nicht mehr mit dem Original verglichen, bis sie nachgeführt ist.

### So entsteht eine Übersetzung

1. `python3 build.py --fehlend` nennt pro Zeile: Stand (`veraltet` oder `fehlt`), Zielsprache, Zieldatei, Sprache und Datei der Originalfassung und deren Prüfsumme. Die Liste ist schon geordnet: veraltete zuerst, Kantone vor Gemeinden, grosse Kantone zuerst. Eine Gemeinde braucht die Kantonsdatei in derselben Sprache, darum zuerst die Kantone.
2. Die Originalfassung lesen. Die Zieldatei mit demselben Aufbau anlegen: `uebersetzt_aus` und `original` (die Prüfsumme aus der Liste) ergänzen, `geprueft` und bei Kantonen `name`, `im`, `des` weglassen, alle Texte übersetzen.
3. `python3 build.py --check`. Jede Meldung nennt Datei, Feld und was abweicht. Beheben, bis keine Meldung mehr kommt. Nie eine Zahl im Original ändern, um eine Meldung loszuwerden.
4. Veraltete Übersetzung: Originalfassung und Übersetzung nebeneinander lesen, die geänderten Stellen nachführen, `original` auf die neue Prüfsumme setzen.

### Im Lauf

- Jeder Lauf führt nach dem Ausbauen die Übersetzungen nach: zuerst veraltete, dann fehlende, höchstens 12 Dateien pro Lauf. Wer eine Originalfassung anlegt oder ändert, übersetzt sie im selben Lauf in die beiden anderen Sprachen.
- Nachgeprüft (Schritt 2 des Laufs) werden nur Originalfassungen. Ändert sich dabei eine Angabe, wird die Übersetzung im selben Lauf nachgeführt.
- Vor dem Übersetzen die Muster lesen und Wortwahl und Aufbau übernehmen.
- Nach dem Übersetzen: `python3 build.py` und `node tests/seiten.js`. Der Test prüft, dass jede übersetzte Seite den Hinweis trägt.

## Französische und italienische Daten

Seit dem Umbau vom 18. November 2026 baut der Generator die Dateien unter `data/fr-ch/` und `data/it-ch/` wie die deutschen. Für sie gilt, zusätzlich zum Abschnitt «Französisch und Italienisch» in `handbuch/generator.md`:

- Ablage: `data/fr-ch/kantone/<kt>.json` und `data/fr-ch/gemeinden/<kt>/<gemeinde>.json`, italienisch unter `data/it-ch/`. Gleiche Felder und gleiche `id` wie in den deutschen Mustern.
- Alle Texte stehen in der Sprache der Seite. In einer Amtssprache des Ortes stammen sie aus den amtlichen Quellen in dieser Sprache (Originalfassung). In den anderen Sprachen sind sie eine gekennzeichnete Übersetzung der Originalfassung, siehe «Alle Sprachen überall». `name`, `im` und `des` in der Sprache der Seite («Canton de Vaud», «dans le canton de Vaud», «du canton de Vaud»; «Cantone Ticino», «nel Cantone Ticino», «del Cantone Ticino»), bei Gemeinden `in_ort` («à Lausanne», «a Lugano»).
- Die Schlüssel der Felder (`wald`, `leine`, `verbot`, `karten`, `vergleich`, `ton` und so weiter) bleiben deutsch. Nur die Werte sind französisch oder italienisch.
- Sechs Karten in der Reihenfolge des deutschen Musters. Titel französisch: Responsabilité civile, Cours, Annonce, Impôt sur les chiens, Races, En promenade. Titel italienisch: Responsabilità civile, Corso, Notifica, Imposta sui cani, Razze, A passeggio. Übliche Titel bei Gemeinden französisch: Impôt sur les chiens, Laisse, Accès interdit, Annonce, Amendes. Italienisch: Imposta sui cani, Guinzaglio, Accesso vietato, Notifica, Multe.
- Die Felder `wild` und `aufgabe` (seit 16. Dezember 2026, wie `vermisst` und `gewerbe`) haben keinen Titel in den Daten. Die Überschriften ihrer Abschnitte setzt `build.py`: «Wild und Weidetiere», «Faune sauvage et pâturages», «Selvaggina e animali al pascolo», «Wildlife and grazing animals» und «Hunde mit besonderer Aufgabe», «Chiens d'assistance, de service et de travail», «Cani d'assistenza, di servizio e da lavoro», «Assistance, service and working dogs», je mit dem Geltungsbereich. Die Karten des Bundes mit `"id": "wild"` oder `"aufgabe"` und die Karten im Block `themen.reisen` von `schweiz.json` haben freie Titel wie alle Karten des Bundes.
- Prüfen wie bei deutschen Dateien: `python3 build.py`, dann `node tests/seiten.js`. `build.py` verlangt je Sprache die Kartentitel dieser Sprache. Eine Gemeinde braucht die Kantonsdatei in derselben Sprache.
- Bei einem zweisprachigen Kanton (BE, FR, VS) liegt die deutsche Fassung wie üblich unter `data/kantone/`. Eine Gemeinde hat Originalfassungen nur in ihren eigenen Amtssprachen, die übrigen Fassungen sind Übersetzungen. Dieselbe Gemeinde hat in jeder Sprache dieselbe `id` und dieselbe `bfs`: Darüber verbindet der Generator die Sprachfassungen.

## Englisch

Seit dem 11. Dezember 2026 (Auftrag von Joss vom 11. Dezember 2026, 00:21 Uhr: «ebenfalls sollte noch alles auf englisch sein»). Englisch ist nie eine Originalfassung, weil es keine amtlichen Quellen auf Englisch gibt. Jede englische Datei ist eine gekennzeichnete Übersetzung und folgt allen Regeln unter «Originalfassung und Übersetzung», dazu diesen:

- **Ablage.** `data/en/kantone/<kt>.json`, `data/en/gemeinden/<kt>/<gemeinde>.json`, `data/en/schweiz.json`. Übersetzt wird aus der Originalfassung, bei zwei Originalfassungen (BE, FR, VS, GR) aus der deutschen, beim Bund aus `data/schweiz.json`. Die englische Fassung des Bundes ist die einzige übersetzte `schweiz.json`: Sie trägt `uebersetzt_aus` und `original` und kein `geprueft`, und auch sie hat genau eine Karte `"id": "vermisst"` und eine `"id": "gewerbe"`. Hat `data/schweiz.json` eine Karte `"id": "wild"` oder `"id": "aufgabe"` oder den Block `themen.reisen`, führt die englische Fassung sie mit, mit gleich vielen Karten. `build.py` meldet eine englische Datei ohne `uebersetzt_aus` als Fehler.
- **Muster:** `data/en/schweiz.json`, `data/en/kantone/zh.json`, `data/en/gemeinden/zh/zuerich.json`, je neben der deutschen Originalfassung zu lesen.
- **Sprache.** Britische Rechtschreibung (licence, metres, neighbour, programme, colour), Anrede «you», kurze Sätze, keine Werbesprache. Keine Auskunft, die im Original nicht steht, und keine Erklärung des Schweizer Rechts für Ausländer.
- **Leine.** «leash» ist das Hauptwort. Beim ersten Vorkommen in einer Datei steht «leash (lead)», danach nur «leash». Leinenpflicht: «dogs must be kept on a leash» oder «leash requirement». Freilaufzone: «off-leash area».
- **Zahlen.** Beträge «CHF 120», Daten «1 April», Zeiträume «1 April to 31 July», Entfernungen «50 metres» (im Feld `wald.wo` und in Sätzen; «m» nur, wo das Original eine Fläche wie «20 m²» nennt). Weil `build.py` die Ziffern Feld für Feld vergleicht, bleibt ein Datum in Ziffern in Ziffern («1.4. to 31.7.», «since 1.1.2025») und eine Uhrzeit mit denselben Ziffern: «von 10 bis 22 Uhr» wird «from 10 to 22 h», «von 10 bis 12 Uhr» darf «from 10 am to 12 noon» werden. Nie «10 am to 10 pm» für «10 bis 22 Uhr»: Die Zahl 22 fehlte, und eine 10 käme dazu.
- **Kantone** wie in `KANTONSNAMEN["en"]`: Zurich, Bern, Lucerne, Uri, Schwyz, Obwalden, Nidwalden, Glarus, Zug, Fribourg, Solothurn, Basel-Stadt, Basel-Landschaft, Schaffhausen, Appenzell Ausserrhoden, Appenzell Innerrhoden, St Gallen, Graubünden, Aargau, Thurgau, Ticino, Vaud, Valais, Neuchâtel, Geneva, Jura. «im Kanton Zürich» heisst «in the canton of Zurich», «des Kantons» «of the canton of». `name`, `im` und `des` setzt der Generator ein.
- **Gemeinden** behalten ihren Namen in der Sprache des Ortes. Ausnahmen, weil auf Englisch üblich: Zurich, Geneva, Lucerne. `name`, `ort`, `in_ort`: «City of Zurich», «Zurich», «in the city of Zurich»; sonst «Winterthur», «Winterthur», «in Winterthur». Die Adressen ändern sich dadurch nicht.
- **Kartentitel.** Kantone: Liability insurance, Course, Registration, Dog tax, Breeds, Out and about (`build.py` erzwingt sie). Gemeinden üblich: Dog tax, Leash, No dogs allowed, Registration, Fines. Marken: «Compulsory», «Not compulsory», «Ban», «Bans», «Permit», «Rule», «Note», «yearly».
- **Feste Wörter.** Hundesteuer, Hundetaxe, Hundeabgabe: dog tax. Haftpflichtversicherung: liability insurance. Maulkorb: muzzle. Busse: fine. Ordnungsbusse: fixed penalty. Gemeinde: municipality. Wohngemeinde: municipality of residence. Veterinärdienst, Veterinäramt: cantonal veterinary office. Hundekontrolle: dog registration office. Bewilligung: permit. Rassen mit Bewilligungspflicht: breeds that require a permit. Verbotene Rassen: banned breeds. Wald: forest. Waldrand: forest edge. Setz- und Brutzeit: breeding and nesting season. Friedhof: cemetery. Spielplatz: playground. Kot: dog mess. Ersthaltende: first-time owners. Tierheim: animal shelter. Wildruhezone, Wildruhegebiet: wildlife quiet zone, beim ersten Vorkommen mit dem deutschen Wort in Klammern. Wildernder Hund: dog that is chasing or hunting game. Wildhut: game wardens. Herdenschutzhund: livestock guardian dog. Assistenzhund: assistance dog. Einreise: entry into Switzerland. AMICUS bleibt AMICUS.
- **Eigennamen.** Namen von Gesetzen, Verordnungen, Reglementen, Ämtern und amtlichen Listen bleiben in der Originalsprache, beim ersten Vorkommen in einer Datei mit kurzer englischer Übersetzung in Klammern: «Hundegesetz (Dog Act)», «Veterinäramt (cantonal veterinary office)», «Rassetypenliste II (breed type list II)», «Schweizerische Tiermeldezentrale (STMZ, Swiss animal reporting centre)». Erlasse des Bundes ebenso, mit dem englischen Namen in Klammern, wenn der Bund einen hat.
- **Glossar** (aus der Staffel vom 16. Dezember 2026, verbindlich, damit dasselbe Wort in allen Dateien gleich heisst). Kontrollmarke, Hundemarke, marque de contrôle, médaille: dog tag, beim ersten Mal mit dem Original in Klammern. Halterin, Halter, détenteur, detentore: owner. Freilaufzone, espace de liberté, area di sgambamento: off-leash area. mis à ban: placed off limits, nie «fenced». eingezäunt, clôturé, recintato: fenced. Einwohnerkontrolle, Einwohnerdienste, Contrôle des habitants: Name im Original, in Klammern «residents' registration office». Gemeinderat, Conseil communal: Name im Original, in Klammern «municipal council». Municipio: Municipio (municipal executive). Stadt, Gemeinde, Bezirk im Namen: City of …, Municipality of …, District of …. l'État, lo Stato (der Kanton): the canton. centimes additionnels: additional centimes (centimes additionnels). fourrière: pound. Nutzhund: working dog. Diensthund: service dog. Assistenzhund, Blindenführhund: assistance dog, guide dog. Sanitätshund: search and rescue dog, nie «medical dog». Schweisshund, chien de rouge: blood-tracking dog. Listenhunde: listed dogs. Wesenstest, Wesensprüfung: temperament test. Ein Hund wildert: dog chasing or hunting game, nie «poaching». Wildruhezone: wildlife quiet zone. Jagdbanngebiet: federal no-hunting area. Wildschutzgebiet: wildlife protection area. Naturschutzgebiet: nature reserve. Setzzeit allein: season when wild animals give birth (Setzzeit). Stichtag: reference date. Verfügung: order. Verzeigung, Strafanzeige: criminal report. Verweis: reprimand. Verwarnung: warning. Gebühr, émolument: fee. Steuer, taxe, impôt, imposta: tax. «bleiben vorbehalten», «sont réservées»: still apply, nie «are reserved». Eine Behörde «verfügt über den Hund»: decides what happens to the dog, nie «dispose of» (das steht nur für Kot und Beutel). «einzeln geführt»: led individually.
- **Verbote** heissen «must not», nie «may not»: «may not» liest sich auch als «vielleicht nicht». Ein Höchstbetrag («the fine may not exceed CHF 1000») bleibt.
- **«selon la commune», «secondo il Comune».** Zwei Bedeutungen, der Satz entscheidet. Berichtet er, was die Gemeinde sagt, ist es «according to the municipality». Sagt er, dass etwas von Gemeinde zu Gemeinde verschieden ist («CHF 50 à 150 selon la commune»), ist es «depending on the municipality». Deutsch ist eindeutig: «laut» ist «according to», «je nach» ist «depending on».
- **Rassennamen** stehen mit ihrem englischen Namen (Dogo Argentino, Neapolitan Mastiff, German Shepherd). Der Name einer amtlichen Liste bleibt im Original mit Klammer.
- **So entstand die englische Fassung** (16. Dezember 2026, Auftrag von Joss: mehr Tempo). 13 Unteragenten `uebersetzer` (Sonnet) übersetzten gleichzeitig je einen Stapel in einem eigenen Klon. Je Stapel las ein zweiter Agent gegen, der die Übersetzung nicht gesehen hatte (Opus für die 25 Kantone, Sonnet für die 233 Gemeinden): rund 380 Berichtigungen, davon 62 am Sinn, zum Beispiel «einzeln geführt» als «von einer Person», eine weggelassene Einschränkung («notamment») und «über den Hund verfügen» als «dispose of». Ein weiterer Agent glich danach die Wortwahl über alle Dateien an. Die Sitzung las die Befunde zum Sinn und Stichproben (Bern, Genf, Tessin, Lyss, Lugano). Lehren: Ohne Gegenleser wären 62 Sinnfehler online gegangen, bei den Kantonsdateien im Schnitt einer pro Datei. Eine Regel der Sitzung war zu eng («selon la commune» immer «according to») und hat Fehler erzeugt, die erst der Gegenleser fand: Regeln für Übersetzer mit dem Gegenbeispiel prüfen, bevor sie an 13 Agenten gehen. Ein Glossar gehört vor den Start, nicht dazwischen. Ein Gemeindestapel besteht `--check` nur, wenn die englische Datei seines Kantons im Klon liegt. Verbrauch: rund 3 Millionen Token auf Sonnet und 0,9 Millionen auf Opus, 35 Minuten.

