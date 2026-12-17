# Vorgabe: Staffel «Themenfelder» weiterführen (Übergabe vom 17. Dezember 2026, 17:00 Uhr)

Für eine Sitzung mit Joss in Claude Code. Der automatische Lauf liest diese Datei nicht und fasst die Staffel nicht an (`BACKLOG.md`, Abschnitt 9.6). Entscheide von Joss vom 17. Dezember 2026 (`handbuch/freigaben.md`): 16:31 Uhr Staffel von Unteragenten («swarm it», sparsam, schnell, mit Qualität), 16:51 Uhr «alles soll auf claude code. nicht mehr hier». Die Sitzung, die begonnen hat, arbeitet an der Staffel nicht weiter.

## Ziel

Feld `wild` (`BACKLOG.md`, 9.6) für die 20 offenen Kantone und Feld `aufgabe` (9.7) für alle 26 Kantone, in allen Originalfassungen, übersetzt in alle Sprachen und veröffentlicht. Danach hat Abschnitt 9 kein offenes Themenfeld mehr, und der Lauf arbeitet nur noch mittwochs und samstags.

## Stand bei der Übergabe

1. **Adressen gesucht (erledigt).** Fünf `quellenleser` (Sonnet, je rund 45'000 Token, rund eine Minute) haben für 20 Kantone die amtlichen Adressen von Jagdgesetz, Jagdverordnung, Wildruhezonen, Herdenschutz und Schutzdienst gesucht. Daraus und aus den Hundeerlassen der bestehenden Quellen sind 165 Einträge in `backlog/abholliste.json` entstanden (`fuer: Kanton …`).
2. **Texte geholt (erledigt um 16:57 Uhr).** 125 von 165 Dokumenten sind «BEREIT», keines wartet. Nicht geholt: Bern ganz (15 Einträge, `robots.txt` von belex.sites.be.ch und weu.be.ch war nicht lesbar, der Abholdienst versucht es am nächsten Tag von selbst wieder), Schwyz ganz (7 Einträge, sz.ch sperrt den Abruf), Graubünden die sechs neuen Erlasse von gr-lex.gr.ch (die LexFind-Quellen sind da), dazu einzelne Amtsseiten: Thurgau 3, Appenzell Innerrhoden 2, Tessin 1 (alle `robots.txt`), Obwalden 1 und Uri 1 (Fehler beim Abruf). Vier Adressen gibt es nicht mehr (404): `ar_leinenpflicht`, `gr_hsh_wegleitung`, `gr_hsh_istruzioni_it`, `zg_herdenschutz`.
3. **Welle 1 geschrieben, nicht abgenommen.** `aufgabe` für AG, LU, SG (Auftrag `tf-w1a`) und BL, GL, NW (Auftrag `tf-w1b`), aus den Texten des Wächters (Abruf 14. Dezember 2026, gültig bis 22. Dezember). Je Auftrag ein Agent auf Opus, 5 bis 6 Minuten, 200'000 bis 230'000 Token. Alles liegt auf den Zweigen `staffel-tf-w1a` und `staffel-tf-w1b`: die Kantonsdateien, `data/protokoll/<auftrag>.md` und die Zitate in `staffel/<auftrag>.json`. Auf `main` ist davon nichts.
4. **Werkzeuge (auf `main`).** `tools/staffel/auftrag-themenfeld.md` ist der Auftrag jedes Schreib-Laufs. `tools/staffel/abnahme_feld.py` sucht jedes Zitat im Text (Abholdienst, Wächter oder bestehende Karte) und zeigt jedes Feld mit seinen Belegen. `backlog/staffel-themenfelder/aufgabe-tf-a.md` bis `aufgabe-tf-j.md` sind die zehn Aufgaben der Welle 2, `plan.json` nennt je Kanton und Sprache die Schlüssel.

## Schritte

Arbeitsordner der Sitzung ausserhalb des Repositorys: `S` (frei gewählt). Arbeitskopien der Agenten: `S/ak/<auftrag>`, Zitate: `S/staffel/<auftrag>.json`. Für die Werkzeuge: `export STAFFEL_ORDNER=S STAFFEL_REPO=<Repository der Sitzung>`.

1. **Welle 1 abnehmen und veröffentlichen.**
   - Holen: `for a in tf-w1a tf-w1b; do git clone -q --depth 8 -b staffel-$a https://github.com/Josidos/gassi-kompass S/ak/$a; cp S/ak/$a/staffel/$a.json S/staffel/; done`
   - `python3 tools/staffel/abnahme_feld.py tf-w1a` (ebenso `tf-w1b`): Jedes Zitat muss «ok» sein. Dann jedes Feld Satz für Satz gegen seine Zitate lesen, siehe «Worauf die Abnahme achtet». Korrigieren in der Arbeitskopie oder nach dem Übernehmen.
   - Bekannt aus den Berichten: Drei Zitate von `tf-w1a` gehen über einen Zeilenumbruch. Bei BL wiederholt Punkt 6 die Karte «Anmeldung» (Schutzhundeausbildung melden), die Quelle `bl_vet_hunde` hat kein eigenes Zitat: als Zitat mit Schlüssel `KARTE` nachtragen oder den Punkt streichen. Weggelassen wurden bewusst die Übergangsbestimmung § 45 der Luzerner Jagdverordnung und die Prüfungspflicht für Bau- und Wildschweinjagd in St. Gallen (Beginn unklar).
   - Übernehmen: `git fetch -q S/ak/<auftrag> HEAD && git checkout FETCH_HEAD -- <abgenommene Kantonsdateien> data/protokoll/<auftrag>.md` (und `data/quellen/<auftrag>.json`, wenn es sie gibt). Der Ordner `staffel/` der Zweige kommt nie auf `main`.
   - Langnamen in `data/quellen.json` um die Artikel ergänzen, auf die sich die Felder stützen (sie stehen im Feld `stelle` der Zitate).
   - Karte des Bundes wecken: In `data/schweiz.json`, `data/fr-ch/schweiz.json`, `data/it-ch/schweiz.json` und `data/en/schweiz.json` bekommt die Karte «Schutzdienst, Jagd und Zug» («Travail de défense, chasse et trait», «Servizi di difesa, caccia e traino», «Protection-dog training, hunting and pulling») die Zeile `"id": "aufgabe",` vor `"titel"`. Danach `original` in `data/en/schweiz.json` auf die Prüfsumme setzen, die `python3 build.py --fehlend` nennt.
   - Übersetzen, bauen, testen, veröffentlichen: Schritte 4 und 5.
2. **Abholdienst auswerten.** `python3 tools/abholen.py --stand | grep "Kanton"` zeigt den Stand oben. Bern und Schwyz bleiben zurück, bis ihre Texte da sind: Bern nach dem nächsten Versuch des Abholdienstes (ein Durchgang von Hand: `gh api -X POST repos/Josidos/gassi-kompass/actions/workflows/abholen.yml/dispatches -f ref=main`, in einer Sitzung erlaubt), Schwyz nur über den Browser von Joss oder die Klickliste (`backlog/zulieferung.md`). «ROBOTS», «ABGEWIESEN», «TOT»: nicht umgehen, der Kanton arbeitet mit den übrigen Texten, Graubünden also mit den LexFind-Fassungen. Waadt: Die vier Einträge `vd_lex_…` sind LexFind-Fassungen, deren Titel erst der Text zeigt. Für das Hundegesetz der Waadt (LPolC, BLV 133.75, und RLPolC) nannte die Suche die LexFind-Nummern 189799, 134942, 134802, 194414 und 236234 (`https://www.lexfind.ch/tolv/<Nummer>/fr`), ungeprüft: bei Bedarf eintragen und am Titel und am Datum «Entrée en vigueur» prüfen. Die Texte gelten 8 Tage als abgerufen.
3. **Welle 2 vergeben.** Zehn Aufträge, je ein Agent auf Opus, höchstens fünf gleichzeitig, nie neben einem laufenden automatischen Lauf (08:23 Uhr). Nachricht an jeden Agenten: «Du bist der Schreib-Lauf `tf-a` der Staffel Themenfelder von gassi-kompass.ch. Lies zuerst ganz und befolge genau `tools/staffel/auftrag-themenfeld.md`, danach deine Aufgabe `backlog/staffel-themenfelder/aufgabe-tf-a.md` (beide aus deiner frischen Arbeitskopie). S = …, Schluss-Zeit: …, Schlusszeile für Commits: …» Die Agenten pushen nur auf ihren Zweig `staffel-<auftrag>`, nie auf `main`. Abnehmen und übernehmen wie in Schritt 1, jeden Auftrag einzeln.

   | Auftrag | Kantone |
   |---|---|
   | `tf-a` | ZH, SO, TG |
   | `tf-b` | SH, SZ, UR |
   | `tf-c` | BE (de, fr) |
   | `tf-d` | FR (de, fr) |
   | `tf-e` | VS (de, fr) |
   | `tf-f` | GR (de, it), TI |
   | `tf-g` | OW, ZG, BS |
   | `tf-h` | AR, AI |
   | `tf-i` | VD, GE |
   | `tf-j` | NE, JU |

4. **Übersetzen.** Nach jedem Übernehmen nennt `python3 build.py --fehlend` die veralteten Übersetzungen. Sie gehen an den `uebersetzer` (Sonnet), höchstens 12 Dateien je Auftrag, mit dem Hinweis, dass nur die Felder `wild` und `aufgabe` neu sind. Je Stapel liest ein zweiter Unteragent gegen. Die Sitzung liest Stichproben: «kann» und «muss», Verneinungen, Ausnahmen, Namen von Erlassen.
5. **Bauen, testen, veröffentlichen.** Nach Schritt 4 bis 6 des Wochenlaufs in `CLAUDE.md`, je Welle oder je zwei bis drei Aufträge. Beim ersten Mal die neue Themenseite `/thema/aufgabe/` als Bild ansehen (`node tests/seiten.js thema/aufgabe/ bild.png`).
6. **Aufräumen, wenn alle Kantone belegt oder zurückgestellt sind.**
   - `backlog/abholliste.json`: alle Einträge mit `fuer: Kanton …` streichen.
   - `BACKLOG.md`: 9.6 und 9.7 abhaken oder mit Grund zurückstellen, die Zeile «In der Sitzung seit 17.12.2026» entfernen, Abschnitt 11 Punkt 3 nachführen.
   - `data/protokoll/`: die Protokolle der Aufträge in `CHANGELOG.md` übernehmen und löschen, die Zeile der Staffel in `auftraege.md` löschen.
   - Diese Vorgabe und den Ordner `backlog/staffel-themenfelder/` löschen.
   - Handbuch: Erfahrung der Staffel in `handbuch/kette-parallel.md` (Zahlen oben und was die Abnahme fand), die Werkzeuge in der Tabelle «Aufbau» von `CLAUDE.md`, der neue Takt in «Der Wochenlauf».
   - Bericht an Joss: Zahl der belegten und der zurückgestellten Kantone je Feld.

## Worauf die Abnahme achtet

- «Kann», «darf», «ist befugt» ist nie «muss». Bedingungen stehen vollständig da («im Einsatz», «in Ausbildung», «mit Ausweis», «wenn die Halterin oder der Halter verwarnt wurde»).
- Geltende Fassung: Schwyz (`sz_jwv` kann den Stand 1. Februar 2027 tragen), Zürich (Seiten mit «in Kraft bis»), Waadt (LexFind), Neuenburg (`ne_rch_2020` ist eine alte Ausgabe), Tessin (zwei Adressen je Erlass).
- Eine Empfehlung bleibt eine Empfehlung. Medienmitteilungen und Seiten ohne Datum tragen keine Pflicht, die im Erlass anders steht.
- Zweisprachige Kantone: beide Fassungen mit denselben Punkten, jede aus den Texten ihrer Sprache.
- `wild` wiederholt die Karte des Bundes nicht und das Feld `wald` nur in einem Satz mit derselben Quelle. `aufgabe` wiederholt Schutzdienst, Jagd- und Zughunde nach Bundesrecht nicht.
- Regeln für Jägerinnen und Jäger gehören nur ins Feld `aufgabe` (Jagdhunde), nie ins Feld `wild`.
- Keine Namen von Personen, keine Telefonnummern, nichts über den Stand des Projekts.
