# Zulieferung durch andere Werkzeuge

Gehört zu `BACKLOG.md`, Abschnitt 3. Seit dem 3. Dezember 2026 lässt Joss Dokumente und Recherchen von anderen Werkzeugen holen (Manus, ChatGPT, Perplexity, Gemini, Grok) und schickt die Ergebnisse in eine Sitzung. Claude prüft jede Angabe selbst, bevor sie auf eine Seite kommt (Qualitätsregeln 1 und 2). Gelieferte PDF gelten wie in den Runden vom 29. November und 3. Dezember: Text lokal lesen, Scans am Bild prüfen, Herkunft über die amtliche Seite bestätigen, die das Dokument verlinkt.

**Regel für den Lauf:** Gemeinden und Dokumente aus einem offenen Paket (M1 bis M3, C1 bis C3, siehe «Bestellt am 10. Dezember 2026») nimmt der Lauf nicht vor. Das Abrufwerkzeug kommt an diese Dokumente nicht heran, ein Versuch kostet nur Guthaben. Eine Lieferung wertet Claude in einer Sitzung aus und hakt den Teil danach hier ab.

**Zuerst der Abholdienst** (seit 3. Dezember 2026, siehe «Abholdienst» im Handbuch): Dokumente, deren Adresse oder verlinkende Seite bekannt ist, kommen in `backlog/abholliste.json` und werden von einer GitHub Action geholt. An andere Werkzeuge oder auf die Klickliste für Joss geht nur, was der Abholdienst nicht bekommt (Stand «ROBOTS», «ABGEWIESEN», «KEIN LINK») oder dessen Adresse niemand kennt.

## Klickliste für Joss

Was der Abholdienst nicht holen darf oder kann. Joss öffnet die Adresse im Browser, speichert das Dokument als PDF und legt es in den Ordner `gassi-zulieferung` auf seinem Laptop. Claude holt es in einer Sitzung dort ab.

- [ ] Binningen (BL): Seite «Hunde» der Gemeinde auf binningen.ch (über die Suche der Website) und, falls dort verlinkt, die Gebührenordnung und die Ordnungsbussenliste (`binningen.ch/public/upload/assets/9443/…`). Gesucht: Betrag der Hundegebühr, Gebiete mit Leinenpflicht, Orte ohne Zutritt. robots.txt verbietet Programmen den Abruf.
- [ ] St. Margrethen (SG): Hundereglement, `https://www.stmargrethen.ch/public/upload/assets/1974/Hundereglement%20v3%20Druckexemplar.pdf`. Die robots.txt der Website verbietet Programmen den Abruf (Abholdienst, 10. Dezember 2026).

Nicht gefunden (Adresse neu suchen): Arosa, Reglement 610.110 (`gemeindearosa.ch/_doc/6876793` gibt 404). Mendrisio, die alte Adresse der OMCani gibt 404, die geltende Fassung kam über die Dokumentenliste der Stadt. Wil, `stadtwil.ch/gkfinanzen/kapitel/147` gibt 404.

## Bestellt am 3. Dezember 2026

Stand 3. Dezember 2026, 15 Uhr: Der erste Durchgang des Abholdienstes hat 41 von 49 Einträgen geholt. Teil C und Teil D sind darum gekürzt auf das, was er nicht bekam oder dessen Adresse niemand kennt (Tramelan, La Tour-de-Peilz, Prilly Steuer, Marly, Losone, Gordola, Blenio, Caslano; Amriswil, Weinfelden, Solothurn, Biberist, Freienbach, St. Moritz, Arosa Reglement, Wil Hundesteuer, Uzwil, Horgen, Kloten, Richterswil Bussen, Muri bei Bern, Münsingen, Zug Stadtratsbeschluss, Infoblatt Kanton Zug, Thayngen, Beringen, Naters, Visp, Riehen, Tafers). Die Aufzählungen unten nennen noch den ersten Umfang.

- [ ] (ruht seit 10.12.2026: Neue Gemeinden braucht es vorerst nicht, der Vorrat reicht) Teil E (Perplexity): neue Gemeinden in VD, VS, FR, NE und GE (je 6) und im Misox, Bergell und Puschlav; dazu die Tabelle zum Berner Jura, die der Lieferung vom 3. Dezember fehlte.
- [ ] (ruht seit 10.12.2026, wie Teil E) Teil F (Gemini, Deep Research): neue Gemeinden, Durchgang 1 ZH, BE, AG, SG, LU, Durchgang 2 TG, SO, BL, SZ, ZG, SH, GR, FR, VS (je 5).

## Bestellt am 10. Dezember 2026

Joss hat je mehrere Konten bei Manus, ChatGPT, Grok und Gemini. Darum gibt es Pakete mit getrennten Listen, keine Gemeinde steht in zwei Paketen.

**Adress-Pakete (Manus, ChatGPT).** Die Werkzeuge liefern keine Dateien mehr, sondern je Dokument die Adresse und die Seite, die es verlinkt, als Semikolon-CSV im Text (Spalten: Paket, Kanton, Gemeinde, Titel, Art, Datum des Erlasses, In Kraft seit, Letzte Änderung, Adresse des Dokuments, Verlinkt auf Seite, Sprache, Artikel zu Hunden, Hundesteuer laut Dokument, Hinweise). Claude trägt die Adressen in einer Sitzung in `backlog/abholliste.json` ein, der Abholdienst holt und prüft sie. Was in der Lieferung zum Inhalt steht (Artikel, Beträge), ist nur ein Wegweiser.

- [ ] Paket M1 (Manus, 14 Gemeinden): La Tour-de-Peilz (VD), Prilly (VD), Montreux (VD), Blonay - Saint-Légier (VD), Corsier-sur-Vevey (VD), Chardonne (VD), Bex (VD), Echallens (VD), Buchillon (VD), Baulmes (VD), Chavannes-des-Bois (VD), Belmont-sur-Yverdon (VD), Chalais (VS), Aire-la-Ville (GE).
- [ ] Paket M2 (Manus, 14 Gemeinden): Tramelan (BE), La Neuveville (BE), Valbirse (BE), Tavannes (BE), Reconvilier (BE), Plateau de Diesse (BE), Péry-La Heutte (BE), Sonceboz-Sombeval (BE), Sauge (BE), Val Terbi (JU), Cortaillod (NE), Cressier (NE), Cornaux (NE), Marly (FR).
- [ ] Paket M3 (Manus, 14 Gemeinden): Losone (TI), Gordola (TI), Blenio (TI), Caslano (TI), Paradiso (TI), Muralto (TI), Agno (TI), Stabio (TI), Morbio Inferiore (TI), Balerna (TI), Cadenazzo (TI), Tenero-Contra (TI), Monteceneri (TI), Brissago (TI).
- [ ] Paket C1 (ChatGPT, 20 Gemeinden): Horgen (ZH), Kloten (ZH), Hinwil (ZH), Wil (SG), Uzwil (SG), Rorschach (SG), Amriswil (TG), Weinfelden (TG), Romanshorn (TG), St. Moritz (GR), Arosa (GR), Thusis (GR), Zizers (GR), Klosters (GR), Herisau (AR), Teufen (AR), Heiden (AR), Speicher (AR), Thayngen (SH), Stein am Rhein (SH).
- [ ] Paket C2 (ChatGPT, 22 Gemeinden): Solothurn (SO), Biberist (SO), Gerlafingen (SO), Derendingen (SO), Trimbach (SO), Dornach (SO), Birsfelden (BL), Oberwil (BL), Therwil (BL), Arlesheim (BL), Münchenstein (BL), Bettingen (BS), Riehen (BS), Muri bei Bern (BE), Münsingen (BE), Zollikofen (BE), Interlaken (BE), Grindelwald (BE), Nidau (BE), Evilard/Leubringen (BE), Aarau (AG), Bremgarten (AG).
- [ ] Paket C3 (ChatGPT, 20 Gemeinden): Stadt Zug (ZG), Kanton Zug, Menzingen (ZG), Freienbach (SZ), Stans (NW), Hergiswil (NW), Buochs (NW), Ennetbürgen (NW), Stansstad (NW), Giswil (OW), Bezirk Appenzell (AI), Schwende-Rüte (AI), Oberegg (AI), Gonten (AI), Schlatt-Haslen (AI), Tafers (FR), Zermatt (VS), Leuk (VS), Naters (VS), Visp (VS).

**Pakete zur Hundesteuer 2027 (Grok S1 bis S3, Gemini S4 bis S6).** Je 27 oder 28 Gemeinden, zusammen alle 167 Gemeindeseiten ausser Aargau (Stand der Seiten: 10. Dezember 2026, 20:55 Uhr, ohne die vier Gemeinden des zweiten Durchgangs der Kette). Die Werkzeuge melden je Gemeinde, ob ein amtlicher Beschluss oder eine amtliche Seite für 2027 einen anderen Betrag nennt, mit Adresse und Zitat. Claude prüft jeden Treffer an der Quelle. Für den Kalender im Januar («alle Karten zu Hundesteuer und Hundetaxe») heisst das: zuerst die gemeldeten Gemeinden.

- [ ] Pakete S1 bis S6: Hundesteuer 2027.

## Erfahrungen mit den bisherigen Lieferungen

- Teil A vom 3. Dezember 2026 (34 PDF zu 14 Gemeinden, Liste, Metadaten, Abschrift): sehr brauchbar. Adressen, Übersichtsseiten und Daten stimmten fast überall. Fehler: ein Dokument fehlte im ZIP (Versoix), eine «Übersicht» war die Datei selbst (Lenzburg), zwei Scans waren als Text bezeichnet (La Grande Béroche, Unterägeri), eine Aussage zum Inhalt war falsch (Wallisellen: Leinenpflicht im Gebiet Hinterem Grindel übersehen).
- Recherche JU, BE und TI vom 3. Dezember 2026 (Tabelle mit Zitaten und Adressen): als Wegweiser brauchbar, als Quelle nicht. Mehrere Erlasse waren veraltet (Arbedo-Castione 2022 statt 2026, Massagno ohne Revision 2026, Mendrisio mit alter Adresse), eine Behauptung war falsch (Courgenay, neues Reglement). Die meisten Reglemente gab das Abrufwerkzeug trotz Adresse nicht frei: Ohne die Datei selbst wurde aus 15 Gemeinden 7 Seiten.
- claude-omni über OmniRoute mit freien Modellen (3. Dezember 2026): 1 von 7 Aufträgen erledigt, und dieses Dokument war ein Doppel.
- Klickliste vom 3. Dezember 2026 (sechs PDF zu vier Gemeinden, im Browser gespeichert, ausgewertet am 10. Dezember 2026): alle brauchbar, drei neue Seiten und eine Ergänzung. Zwei Dateien waren Ausdrucke von Webseiten ohne Textschicht (Glarus Nord, Sierre): am Seitenbild gelesen, Adresse und Zeitpunkt stehen im Fuss des Ausdrucks. Bei Düdingen kannte niemand die Adressen der Dateien: Die Seite `duedingen.ch/reglemente/303185` wurde im Browser gelesen, sie verlinkt die drei Dateien mit denselben Grössen. Ein Ausdruck schneidet Text ab (Sierre: Betrag ohne Einheit).
