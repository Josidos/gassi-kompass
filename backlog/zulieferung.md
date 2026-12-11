# Zulieferung durch andere Werkzeuge

Gehört zu `BACKLOG.md`, Abschnitt 3. Seit dem 3. Dezember 2026 lässt Joss Dokumente und Recherchen von anderen Werkzeugen holen (Manus, ChatGPT, Perplexity, Gemini, Grok) und schickt die Ergebnisse in eine Sitzung. Claude prüft jede Angabe selbst, bevor sie auf eine Seite kommt (Qualitätsregeln 1 und 2). Gelieferte PDF gelten wie in den Runden vom 29. November und 3. Dezember: Text lokal lesen, Scans am Bild prüfen, Herkunft über die amtliche Seite bestätigen, die das Dokument verlinkt.

**Regel für den Lauf:** Gemeinden und Dokumente aus einem offenen Paket (M1 bis M3, C1 bis C3, siehe «Bestellt am 10. Dezember 2026») nimmt der Lauf nicht vor. Das Abrufwerkzeug kommt an diese Dokumente nicht heran, ein Versuch kostet nur Guthaben. Eine Lieferung wertet Claude in einer Sitzung aus und hakt den Teil danach hier ab.

**Zuerst der Abholdienst** (seit 3. Dezember 2026, siehe «Abholdienst» im Handbuch): Dokumente, deren Adresse oder verlinkende Seite bekannt ist, kommen in `backlog/abholliste.json` und werden von einer GitHub Action geholt. An andere Werkzeuge oder auf die Klickliste für Joss geht nur, was der Abholdienst nicht bekommt (Stand «ROBOTS», «ABGEWIESEN», «KEIN LINK») oder dessen Adresse niemand kennt.

## Klickliste für Joss

Was der Abholdienst nicht holen darf oder kann. Joss öffnet die Adresse im Browser, speichert das Dokument als PDF und legt es in den Ordner `gassi-zulieferung` auf seinem Laptop. Claude holt es in einer Sitzung dort ab.

- [ ] Binningen (BL): Seite «Hunde» der Gemeinde auf binningen.ch (über die Suche der Website) und, falls dort verlinkt, die Gebührenordnung und die Ordnungsbussenliste (`binningen.ch/public/upload/assets/9443/…`). Gesucht: Betrag der Hundegebühr, Gebiete mit Leinenpflicht, Orte ohne Zutritt. robots.txt verbietet Programmen den Abruf.
- [ ] Horgen (ZH): Allgemeine Polizeiverordnung (`horgen.ch/public/upload/assets/445/2012_Polizeiverordnung.pdf`), Gebührentarif (`horgen.ch/public/upload/assets/1135/…`), Seiten «Hunde» und «Hundekontrolle: Anmeldung». robots.txt verbietet den Abruf (Abholdienst, 10. Dezember 2026).
- [ ] Weinfelden (TG): Broschüre «Hundewissen kompakt» (`weinfelden.ch/public/upload/assets/6107/…`), Anmeldeformular Hundekontrolle, Seite «Einwohnerdienste und Hundekontrolle». robots.txt verbietet den Abruf (Abholdienst, 10. Dezember 2026).
- [ ] Romanshorn (TG): Seite «Hundehaltung», Merkblatt Hundehaltung, Gebührentarif ab 1. Januar 2026, Platzordnung Hundewiese, Seite «Hundewiese» (alle auf romanshorn.ch). robots.txt verbietet den Abruf (Abholdienst, 10. Dezember 2026).
- [ ] Rorschach (SG): Online-Dienst «Hundehaltung und Anmeldung» (`rorschach.ch/onlinedienst/hundehaltung/`). Der Server wies den Abholdienst mit 403 ab (10. Dezember 2026). `sg_rorschach_v2` bleibt in der Abholliste.
- [ ] Naters (VS): Polizeireglement vom 17. September 2014 (`naters.ch/wp-content/uploads/2025/07/polizeireglement-17.09.pdf`), für eine Ergänzung der bestehenden Seite. robots.txt verbietet den Abruf (Abholdienst, 11. Dezember 2026).
- [ ] Stein am Rhein (SH): Polizeiverordnung 354.111 (`steinamrhein.ch/public/upload/assets/1943/354-111%20Polizeiverordnung.pdf`), Merkblatt Hundekontrolle (`steinamrhein.ch/public/upload/assets/2562/Merkblatt_Hundekontrolle.pdf`) und die Seite «Anmeldung Hund» im Online-Schalter. Gesucht: Betrag der Hundesteuer. robots.txt verbietet den Abruf (Abholdienst, 11. Dezember 2026).
- [ ] Leuk (VS): Polizeireglement der Gemeinde von 2020, Seite `leuk.ch/de/reglemente` (sie lädt ihre Inhalte mit einem Skript, der Abholdienst sah keinen Text). Gesucht: Betrag der Hundetaxe, Anmeldung, Orte mit Leinenpflicht. Die Seite der Regionalpolizei Leuk-Leukerbad mischt Aargauer Recht und taugt dafür nicht.

Nicht gefunden (Adresse neu suchen): Arosa, Reglement 610.110 (`gemeindearosa.ch/_doc/6876793` gibt 404). Zug, Adresse `zg_zug_v1` gibt 404 (Abholdienst, 10. Dezember 2026). Mendrisio, die alte Adresse der OMCani gibt 404, die geltende Fassung kam über die Dokumentenliste der Stadt. Wil, `stadtwil.ch/gkfinanzen/kapitel/147` gibt 404.

## Bestellt am 3. Dezember 2026

Stand 3. Dezember 2026, 15 Uhr: Der erste Durchgang des Abholdienstes hat 41 von 49 Einträgen geholt. Teil C und Teil D sind darum gekürzt auf das, was er nicht bekam oder dessen Adresse niemand kennt (Tramelan, La Tour-de-Peilz, Prilly Steuer, Marly, Losone, Gordola, Blenio, Caslano; Amriswil, Weinfelden, Solothurn, Biberist, Freienbach, St. Moritz, Arosa Reglement, Wil Hundesteuer, Uzwil, Horgen, Kloten, Richterswil Bussen, Muri bei Bern, Münsingen, Zug Stadtratsbeschluss, Infoblatt Kanton Zug, Thayngen, Beringen, Naters, Visp, Riehen, Tafers). Die Aufzählungen unten nennen noch den ersten Umfang.

- [ ] (ruht seit 10.12.2026: Neue Gemeinden braucht es vorerst nicht, der Vorrat reicht) Teil E (Perplexity): neue Gemeinden in VD, VS, FR, NE und GE (je 6) und im Misox, Bergell und Puschlav; dazu die Tabelle zum Berner Jura, die der Lieferung vom 3. Dezember fehlte.
- [ ] (ruht seit 10.12.2026, wie Teil E) Teil F (Gemini, Deep Research): neue Gemeinden, Durchgang 1 ZH, BE, AG, SG, LU, Durchgang 2 TG, SO, BL, SZ, ZG, SH, GR, FR, VS (je 5).

## Bestellt am 10. Dezember 2026

Joss hat je mehrere Konten bei Manus, ChatGPT, Grok und Gemini. Darum gibt es Pakete mit getrennten Listen, keine Gemeinde steht in zwei Paketen.

**Adress-Pakete (Manus, ChatGPT).** Die Werkzeuge liefern keine Dateien mehr, sondern je Dokument die Adresse und die Seite, die es verlinkt, als Semikolon-CSV im Text (Spalten: Paket, Kanton, Gemeinde, Titel, Art, Datum des Erlasses, In Kraft seit, Letzte Änderung, Adresse des Dokuments, Verlinkt auf Seite, Sprache, Artikel zu Hunden, Hundesteuer laut Dokument, Hinweise). Claude trägt die Adressen in einer Sitzung in `backlog/abholliste.json` ein, der Abholdienst holt und prüft sie. Was in der Lieferung zum Inhalt steht (Artikel, Beträge), ist nur ein Wegweiser.

- [ ] Paket M3 (Manus), Rest: Agno, Stabio, Morbio Inferiore, Balerna, Cadenazzo, Tenero-Contra, Monteceneri, Brissago (TI). Geliefert am 10.12.2026 und im Vorrat sind Losone, Gordola, Blenio, Caslano, Paradiso, Muralto. Am 11.12.2026 kam dieselbe Lieferung nochmals: Manus hat die acht Gemeinden nicht bearbeitet, Joss startet den Auftrag neu.

**Pakete zur Hundesteuer 2027 (Grok S1 bis S3, Gemini S4 bis S6).** Je 27 oder 28 Gemeinden, zusammen alle 167 Gemeindeseiten ausser Aargau (Stand der Seiten: 10. Dezember 2026, 20:55 Uhr, ohne die vier Gemeinden des zweiten Durchgangs der Kette). Die Werkzeuge melden je Gemeinde, ob ein amtlicher Beschluss oder eine amtliche Seite für 2027 einen anderen Betrag nennt, mit Adresse und Zitat. Claude prüft jeden Treffer an der Quelle. Für den Kalender im Januar («alle Karten zu Hundesteuer und Hundetaxe») heisst das: zuerst die gemeldeten Gemeinden.

## Erfahrungen mit den bisherigen Lieferungen

- Teil A vom 3. Dezember 2026 (34 PDF zu 14 Gemeinden, Liste, Metadaten, Abschrift): sehr brauchbar. Adressen, Übersichtsseiten und Daten stimmten fast überall. Fehler: ein Dokument fehlte im ZIP (Versoix), eine «Übersicht» war die Datei selbst (Lenzburg), zwei Scans waren als Text bezeichnet (La Grande Béroche, Unterägeri), eine Aussage zum Inhalt war falsch (Wallisellen: Leinenpflicht im Gebiet Hinterem Grindel übersehen).
- Recherche JU, BE und TI vom 3. Dezember 2026 (Tabelle mit Zitaten und Adressen): als Wegweiser brauchbar, als Quelle nicht. Mehrere Erlasse waren veraltet (Arbedo-Castione 2022 statt 2026, Massagno ohne Revision 2026, Mendrisio mit alter Adresse), eine Behauptung war falsch (Courgenay, neues Reglement). Die meisten Reglemente gab das Abrufwerkzeug trotz Adresse nicht frei: Ohne die Datei selbst wurde aus 15 Gemeinden 7 Seiten.
- claude-omni über OmniRoute mit freien Modellen (3. Dezember 2026): 1 von 7 Aufträgen erledigt, und dieses Dokument war ein Doppel.
- Klickliste vom 3. Dezember 2026 (sechs PDF zu vier Gemeinden, im Browser gespeichert, ausgewertet am 10. Dezember 2026): alle brauchbar, drei neue Seiten und eine Ergänzung. Zwei Dateien waren Ausdrucke von Webseiten ohne Textschicht (Glarus Nord, Sierre): am Seitenbild gelesen, Adresse und Zeitpunkt stehen im Fuss des Ausdrucks. Bei Düdingen kannte niemand die Adressen der Dateien: Die Seite `duedingen.ch/reglemente/303185` wurde im Browser gelesen, sie verlinkt die drei Dateien mit denselben Grössen. Ein Ausdruck schneidet Text ab (Sierre: Betrag ohne Einheit).
- Lieferung vom 10. Dezember 2026 (Adressen statt Dateien, zwölf Pakete auf mehreren Konten): 175 Zeilen zu 76 Gemeinden in rund 90 Minuten. 55 Gemeinden haben Aussicht auf eine Seite oder eine Ergänzung, 21 sind zu dünn (Nidwalden, Appenzell Innerrhoden und Ausserrhoden: Steuer und Kontrolle beim Kanton). Das Format hielt, einzelne Zeilen hatten verschobene Spalten oder zwei verklebte Adressen: Das Einlesen sucht die Adressen nach Muster. Bei der Hundesteuer 2027 meldete Grok meist «nicht gefunden», Gemini fand die Änderung in Bellinzona und mehrere Beschlüsse für 2027. ChatGPT öffnete mit dem Connector TinyFish Dokumente, die vorher nicht erreichbar waren. Regel 9 der Prompts (robots.txt und Sperren beachten) gilt auch dafür.
