# Ausbauliste

Erledigtes abhaken und das Datum dahinter schreiben. Was sich nicht belegen lässt, mit Datum und Grund als «zurückgestellt» markieren und weitergehen.

Diese Datei liest jeder Lauf ganz. Darum steht hier nur, was den nächsten Lauf steuert. Die langen Listen liegen unter `backlog/`: `gemeinden.md` (Abschnitt 3), `luecken.md` (Abschnitt 4) und `spaeter.md` (Abschnitte 6 bis 8, 9.2 und 9.3). Abgehaktes verschiebt `python3 tools/archiv.py` nach `backlog/archiv.md`.

## Reihenfolge

Ziel: jede Seite auf Deutsch, Französisch, Italienisch und Englisch, dazu die Funktionen aus Abschnitt 11. Für jeden Lauf gilt die erste Zeile, die zutrifft:

1. **Sonderlauf.** Ist in Abschnitt 5 ein Punkt mit dem Vermerk «fällig» offen, macht der Lauf nur den obersten davon.
2. **Übersetzungen.** Fehlen laut `python3 build.py --fehlend` mehr als 12 Übersetzungen, macht der Lauf nur Übersetzungen, höchstens 12 Dateien. Englisch zählt seit dem 16.12.2026 mit wie jede andere Sprache.
3. **Neuer Kanton.** Der oberste offene Kanton aus Abschnitt 1. Dazu seine grösste Gemeinde oder sein Hauptort. Ist Abschnitt 1 erledigt und die Mehrsprachigkeit in Abschnitt 5 abgehakt: der oberste offene Eintrag aus Abschnitt 2.
4. **Themenfelder.** Ist kein Kanton offen und in Abschnitt 9 ein Themenfeld offen, dessen Umbau in Abschnitt 5 abgehakt ist: dieses Feld für bis zu 4 Kantone belegen, in der Reihenfolge der Liste dort. Die Übersetzungen der geänderten Dateien entstehen im selben Lauf.
5. **Gemeinden.** Ist nichts davon möglich, bis zu 4 Gemeinden: zuerst die, deren Dokumente der Abholdienst bereitgelegt hat (`python3 tools/abholen.py --stand`, Stand «BEREIT», siehe «Abholdienst» im Handbuch), dann aus `backlog/gemeinden.md`. Hat der Abholdienst für eine Gemeinde mit Seite ein Dokument bereitgelegt (Ergänzung), zählt sie dabei wie eine neue Gemeinde: zuerst die Gemeinden ohne Seite, dann die Ergänzungen, zusammen höchstens 4 pro Lauf. Reihenfolge innerhalb der Abholliste: nach dem Rang in `python3 tools/nachschub.py --liste`, Gemeinden ohne Rang danach. Rang 1 seit 10.12.2026: Illnau-Effretikon (Ergänzung, die Seite nennt vermutlich einen überholten Betrag), Zermatt, Interlaken, Grindelwald, Solothurn. Am Schluss des Laufs `python3 tools/nachschub.py`: Es füllt die Abholliste aus dem Vorrat `backlog/adressen.json` auf (Handbuch, «Abholdienst», Nachschub).

In jedem Lauf ausser den Sonderläufen zusätzlich höchstens eine Lücke aus `backlog/luecken.md`: zuerst eine, die Abschnitt 10 nennt, sonst eine zu einem Kanton oder einer Gemeinde, die der Lauf ohnehin bearbeitet. Mit grep nach dem Namen suchen, die Datei nicht ganz lesen. Die «Toten Links» in Abschnitt 4 zählen nicht als Lücke: Sie gehören zum Nachprüfen, höchstens vier pro Lauf.

Bleibt ein Kanton nach einem Lauf unvollständig (Entwurf unter `data/entwurf/`), bekommt er in der Liste den Vermerk «zurückgestellt» mit Datum und dem, was fehlt. Der nächste Lauf nimmt den nächsten offenen Kanton. Zurückgestellte Kantone kommen wieder dran, sobald in ihrem Abschnitt kein anderer mehr offen ist. Scheitert ein Kanton dabei ein zweites Mal, bleibt er zurückgestellt, der Bericht meldet ihn zuoberst, und der Abschnitt gilt für die Reihenfolge als erledigt.

## Kette

keine Kette

Die Kette Vorrat endete am 11. Dezember 2026 nach Glied 10. Den Rest des Vorrats hat die Sitzung von 03:50 bis 05:10 Uhr als Staffel von zehn Parallel-Läufen verarbeitet (`CHANGELOG.md` vom 11.12.2026, Erfahrungen in `handbuch/kette-parallel.md`): 24 neue Seiten, 6 Ergänzungen, 6 Gemeinden zu dünn. Stand: 226 Gemeinden, alle Übersetzungen sind da.

Offen aus dem Vorrat: Der Abholdienst erreicht Rorschach, Cortaillod, Zizers, Cornaux und Cressier nicht (`robots.txt` nicht lesbar, er versucht es von selbst wieder). Möhlin wartet auf `ag_moehlin_hundetaxe`. Solothurn und Wil sind zurückgestellt (Gründe in `backlog/gemeinden.md`), die gelieferten Texte zu Solothurn liegen bis zum 19. Dezember 2026 auf dem Zweig `geliefert`. Neu in der Abholliste seit dem 11.12.2026: fehlende Dokumente für Echallens, Klosters, Reconvilier und Péry-La Heutte. Stand 12.12.2026: Buchillon ergänzt (Plan der Hundezonen). Für Echallens holte der Eintrag nur Webseiten statt des Reglements, die Lettre 2026 sperrt `robots.txt`: neu eingetragen sind die beiden PDF des Règlement général de Police direkt. Reconvilier: Betrag CHF 80 (Ordonnance 2024) und Stichtag 1. August sind belegt, die Seite «Animaux» nennt die Anmeldung beim Gemeindebüro, neu eingetragen ist das Règlement de police administrative 2022 (der Lauf vom 11.12. las das Reglement von 1982). Péry-La Heutte: neu eingetragen die Ordonnance sur les émoluments. Der Lauf nimmt sie nach «Reihenfolge», Punkt 5, sobald sie «BEREIT» sind. Stand 13.12.2026: Cortaillod, Cornaux, Cressier und Zizers angelegt (230 Gemeinden). Bereit und offen für den nächsten Lauf: Möhlin (beide Dokumente «BEREIT»), Péry-La Heutte, Reconvilier. Echallens: beide PDF von `robots.txt` gesperrt. Bei diesen vier Gemeinden fehlt je ein Betrag oder ein Erlass: Reicht es auch mit dem neuen Dokument nicht für drei lokale Angaben, streicht der Lauf den Eintrag. Stand 14.12.2026: Möhlin, Péry-La Heutte, Reconvilier und Rorschach angelegt (234 Gemeinden). In der Abholliste bleiben Echallens (ROBOTS, beide PDF) und Klosters (KEIN LINK).

## 1. Deutschsprachige Kantone

Ungefähr nach Bevölkerung. Schon erfasst: Zürich, Bern, Luzern, Aargau, St. Gallen, Basel-Stadt, Basel-Landschaft, Thurgau, Solothurn, Schwyz, Appenzell Innerrhoden, Graubünden, Zug, Schaffhausen, Appenzell Ausserrhoden, Nidwalden, Glarus, Uri, Obwalden. Aus Abschnitt 2 schon deutsch erfasst: Freiburg.

## 2. Französisch und Italienisch

Der Generator baut Französisch und Italienisch seit dem 2026-11-18. Bei zweisprachigen Kantonen beide Fassungen im selben Lauf, weil die Quellen dieselben sind.

## 3. Gemeinden

Die Liste steht in `backlog/gemeinden.md`, ungefähr nach Grösse. Neue Kantone tragen dort ihre grössten Gemeinden ein. Was bei anderen Werkzeugen bestellt ist, steht in `backlog/zulieferung.md`: Diese Gemeinden und Dokumente nimmt der Lauf nicht vor.

## 4. Lücken in bestehenden Seiten

### Tote Links

Zuerst erledigen, höchstens vier pro Lauf. Vorgehen in `CLAUDE.md` unter «Link-Prüfung». Offene Fälle (Antwort 404 beim echten Abruf oder Verdacht) trägt der Lauf hier als Punkte ein.

Unklar, nur beobachten. Durchgang vom 18.11.2026: `bl_wald` (baselland.ch, Antwort 403), `zh_wetzikon_hundewesen`, `zh_wetzikon_pvo` und `zh_wetzikon_tarif` (wetzikon.ch, Zeitüberschreitung). Durchgang vom 19.11.2026: `bl_wald` (403, zum zweiten Mal), `tg_vet_rassen` (Zeitüberschreitung, zum ersten Mal). Die drei Quellen von Wetzikon waren in Ordnung. Durchgang vom 20.11.2026: `bl_wald` (403, zum dritten Mal hintereinander, steht im Bericht vom 20.11.2026). `tg_vet_rassen` war in Ordnung. Durchgang vom 21.11.2026: `bl_wald` (403, zum fünften Mal, Joss ist seit dem 20.11.2026 gebeten, die Adresse im Browser anzuklicken), Joss hat die Adresse am 21.11.2026 auf der Seite angeklickt: Sie funktioniert im Browser. `bl_wald` gilt damit als in Ordnung, ein 403 der Link-Prüfung kommt bei dieser Quelle nicht mehr in den Bericht. Dazu zum ersten Mal mit Zeitüberschreitung `lu_stadt`, `ow_leine_2022` und `zh_opfikon_hundeabgabe`. Durchgang vom 25.11.2026: `bl_wald` (403, gilt als in Ordnung), `sz_einsiedeln_formular` (503, zum ersten Mal). Die drei vom 21.11. waren in Ordnung. Durchgang vom 4.12.2026: 34 unklar, darunter alle Quellen auf baselland.ch (403, gilt als in Ordnung), belex.sites.be.ch, sg.ch, estavayer.ch und commune-gibloux.ch (Zeitüberschreitung, je zum ersten Mal), `sz_einsiedeln_formular` (503, zum zweiten Mal), `ge_races` (Verbindung abgewiesen), `ag_oftringen_einwohnerdienste` (500), `ag_lenzburg_polizeireglement` und `zh_waedenswil_hundewesen` (Zeitüberschreitung). Durchgang vom 11.12.2026: 45 unklar, darunter baselland.ch (403, gilt als in Ordnung), alle Quellen auf weu.be.ch, belex.sites.be.ch und police.be.ch (Zeitüberschreitung, belex zum zweiten Mal), pully.ch und police-el.ch, stadt-zuerich.ch, veterinaeramt.tg.ch, laneuveville.ch und freienbach.ch (Zeitüberschreitung, je zum ersten Mal), `vs_zermatt_hundehaltung` (429, zum ersten Mal), `sz_einsiedeln_formular` (503, zum dritten Mal hintereinander, steht im Bericht vom 12.12.2026).

Durchgang vom 1.1.2027 (Nr. 53141129865): 7 tot, 36 Verdacht, 404 unklar. Offen (tot): `ag_baden_polizeireglement` (Suche findet `…/50111/200.100%20Polizeireglement.pdf?fp=3`, WebFetch lässt es nicht zu, Stand der Datei `fp=5`), `ag_zofingen_friedhof`, `gl_sued_abfall`, `ju_cornol_taxes` (neu: «Taxes communales 2027», cornol.ch/_rtr/publikation_564049, PDF-Adresse nicht gefunden, Betrag prüfen), `ur_buerglen_hhv` (Seite Hundesteuer nennt Fr. 30 Berggebiet und Fr. 50 Talgebiet, keine Verordnung verlinkt), `ur_sisikon_hundeverordnung`. Erledigt am 2.1.2027: `ag_niederlenz_polizeireglement`. Verdacht (PDF erwartet, Webseite erhalten) bei 36 Quellen, vermutlich Abwehr von Programmen, darunter viele in UR, TI, BL: nur beobachten.

Zuletzt ausgewertet: der Durchgang der Link-Prüfung vom 1.1.2027, 12:52 Uhr. Der Lauf führt diese Zeile nach, wenn er einen neueren Durchgang ausgewertet hat.

### Lücken

Die offenen Lücken stehen in `backlog/luecken.md`, jede Zeile beginnt mit dem Kanton oder der Gemeinde. Nicht ganz lesen, sondern suchen: `grep -n "Kanton Thurgau" backlog/luecken.md`. Neue Lücken trägt der Lauf dort ein, unten angefügt.

## 5. Umbauten am Generator

Vorgaben in `CLAUDE.md` unter «Umbauten am Generator».

Reihenfolge seit dem 28.11.2026, 04:40 Uhr: zuerst der Umbau für bessere Benutzerfreundlichkeit in drei Teilen (Auftrag von Joss um 04:18 Uhr, Befund der Durchsicht gegen vier Regelsammlungen), dann Suche und Quellenverzeichnis, dann das Themenfeld. Steht bei einem Punkt eine Datei `backlog/vorgabe-….md`, liest der Sonderlauf sie zuerst ganz.

Seit dem 16.12.2026, 02:00 Uhr baut die Sitzung Umbauten gleichzeitig, jeden in einem eigenen Arbeitsordner und Zweig (`umbau-…`), Abnahme und Veröffentlichung durch die Sitzung (Auftrag von Joss: mehr Tempo bei den Funktionen). Alle vier vom 16.12.2026 sind veröffentlicht (Kantonsvergleich, Liste der Hundezonen, gemerkte Orte mit «Standort verwenden», Gerüst für die Themen 3 bis 5). Steht bei einem Punkt «in der Sitzung», fasst der automatische Lauf ihn nicht an. Bleibt einer liegen, setzt Claude in einer Sitzung den Vermerk «fällig», dann macht ihn der Lauf als Sonderlauf nach seiner Vorgabe.

- [ ] **Bedienung, Rest** (nicht fällig, in einer Sitzung). Erledigt am 28.11.2026: Tippflächen, Hover nur mit Maus, kleine Schrift, Test `tests/tippflaechen.js`, dazu (c) und (d) unten. Der Umbau des Aufbaus steht oben als drei fällige Punkte. Offen: (a) Rückmeldung von einem echten Telefon: Tastatur über den Treffern der Startseite, Lesbarkeit im Sonnenlicht, Treffsicherheit der Quellen-Links. (b) Erledigt am 16.12.2026: «Standort verwenden» und gemerkte Orte. (c) Erledigt am 28.11.2026: Karte der Hundezonen mit «© swisstopo» im Kartenbild, Name und `role="region"` am Kartenblatt. (d) Erledigt am 28.11.2026: Druckansicht (`handbuch/generator.md`, «Druckansicht»). (e) Lesen ohne Netz braucht einen Service Worker: neuer Baustein, nur nach einem Entscheid von Joss.

## 6. Ideen für später

Steht in `backlog/spaeter.md`.

## 7. Braucht Zugriff, den der Lauf nicht hat

Steht in `backlog/spaeter.md`.

## 8. Später, nur nach Freigabe von Joss

Steht in `backlog/spaeter.md`. Der automatische Lauf braucht es nicht.

## 9. Neue Themenfelder

Entscheid von Joss vom 27.11.2026: Die Seite bleibt ein Nachschlagewerk mit amtlichen Quellen und bekommt neue Themen. Reihenfolge: 1. Hund vermisst oder gefunden. 2. Hunde als Beruf und Gewerbe: betreuen und ausbilden. 3. Reisen und Einreise mit Hund. 4. Wild und Weide. 5. Hunde mit besonderer Aufgabe und Hundesport (siehe 9.7). Ein Thema nach dem anderen: Zuerst baut ein Sonderlauf das Feld in den Generator (Abschnitt 5), dann belegt jeder Lauf bis zu 4 Kantone. Ist ein Thema in allen Kantonen belegt oder zurückgestellt, meldet der Bericht das zuoberst. Das nächste Thema braucht zuerst eine Vorgabe in Abschnitt 5. Die schreibt Claude in einer Sitzung, der Lauf erfindet keine.

### 9.1 Hund vermisst oder gefunden

Feld `vermisst`, gebaut mit dem Sonderlauf in Abschnitt 5. Je Kanton zu belegen, jede Angabe aus einer amtlichen Quelle, die im Lauf abgerufen wurde:

- wo man einen entlaufenen Hund meldet (Stelle des Kantons, Polizei, Datenbank AMICUS),
- wo man einen gefundenen Hund meldet (die Meldestelle, die der Kanton nach Art. 720a ZGB bezeichnet),
- was die Quelle sonst zum Vorgehen sagt (Fristen, Kosten, Tierheim).

Einstiege: Seite des Veterinärdiensts, Seite der Kantonspolizei, kantonale Gesetzessammlung (Einführungsgesetz zum ZGB, Verordnung über die Meldestelle für Findeltiere). Nennt der Kanton eine private Meldestelle als seine amtliche, ist die Seite oder der Erlass des Kantons die Quelle, nicht die Website der Meldestelle. Findet sich nach zwei Suchversuchen keine amtliche Quelle: Feld weglassen und den Kanton hier als «zurückgestellt» mit Datum und Grund vermerken. Bei zweisprachigen Kantonen kommt das Feld in beide Originalfassungen.

### 9.4 Thema 2: Hunde betreuen und ausbilden als Beruf

Feld `gewerbe`, gebaut mit dem Sonderlauf vom 28.11.2026 (Abschnitt 5). Der Lauf belegt die Kantone, bis zu 4 pro Lauf, in dieser Reihenfolge (nach Einwohnerzahl). Je Kanton zu belegen, jede Angabe aus einer amtlichen Quelle des Kantons, die im Lauf abgerufen wurde:

- Betreuen gegen Entgelt (Pension, Tagesstätte, Hundesitting): bei welcher Stelle des Kantons man die Bewilligung beantragt, ab wann sie nötig ist und was die Seite des Amts zu Ausbildung, Gesuch und Gebühr sagt.
- Fremde Hunde ausführen: Bewilligung für Hundeausführdienste und Höchstzahl gleichzeitig geführter Hunde, wenn der Kanton das regelt.
- Ausbilden: Bewilligung, Anerkennung oder Meldepflicht für Hundeschulen und Kursleitende, auch für die obligatorischen Kurse des Kantons. Genau sagen, wofür sie gilt: nur für die obligatorischen Kurse des Kantons oder für jede Hundeausbildung. Zürich (Abnahme vom 28.11.2026): Die Bewilligung gilt nur für die obligatorischen Kurse, der Lauf hatte «wer Hunde ausbildet» geschrieben. Eine Liste nur so nennen, wie die Seite des Amts sie nennt. Schwelle beim Betreuen: Der Bund zählt pro Tag (24 Stunden), nicht gleichzeitig. Schreibt eine Kantonsseite «gleichzeitig», das Wort weglassen (Solothurn, Abnahme vom 28.11.2026). Kriterien, die eine Seite als Aufzählung ohne «und» oder «oder» nennt, nicht zu einer Bedingung zusammenziehen, die nur gemeinsam gilt (Basel-Stadt, ebenso).
- Weitere Pflichten für diese Tätigkeiten (zum Beispiel Haftpflicht oder Meldung an die Gemeinde), nur wenn sie in einem Erlass oder auf der Seite des Amts stehen.

Die Karte des Bundes (`schweiz.json`, `"id": "gewerbe"`) nennt schon die Regeln der Tierschutzverordnung (Bewilligung ab mehr als 5 fremden Tieren pro Tag, Ausbildung nach Zahl der Plätze, Zucht ab mehr als 20 Hunden oder mehr als drei Würfen pro Jahr): im Feld des Kantons nicht wiederholen, ausser die Seite des Kantons sagt es selbst. Handel ist auf der Karte des Bundes noch nicht belegt (Fachinformation 12.1 des BLV nicht gelesen), Hundeschulen regelt der Bund dort nicht. Nicht dazu gehören Empfehlungen, Regeln von Verbänden, Preise und einzelne Anbieter. Zucht und Handel nur, wenn der Kanton über das Bundesrecht hinausgeht. Sagt der Kanton nur, dass das Bundesrecht gilt, und nennt die Stelle für das Gesuch: genau das schreiben. Steht eine Angabe schon in einer Karte des Kantons (zum Beispiel die Höchstzahl geführter Hunde unter «Unterwegs»): im Feld wiederholen, mit derselben Quelle, nichts Neues daraus ableiten. Einstiege: Seite des Veterinärdiensts unter «Bewilligungen», «Tierschutz» oder «Tierhaltung», das Hundegesetz des Kantons (`python3 tools/wandel.py --text <Schlüssel> --suche Bewilligung`), Merkblätter und Gesuchsformulare des Amts. Findet sich nach zwei Suchanläufen keine amtliche Quelle des Kantons: Feld weglassen und den Kanton hier als «zurückgestellt» mit Datum und Grund vermerken. Bei zweisprachigen Kantonen kommt das Feld in beide Originalfassungen.

- [ ] Zug: zurückgestellt am 2026-11-28. Auf zg.ch nennt keine Seite eine Bewilligung für Betreuung, Ausführen oder Ausbildung von Hunden (Seiten «Hunde» und «Tiermedizinische Berufe, Praxen und Betriebe», Suche nach Tierheim, Tierpension, gewerbsmässig, Art. 101 TSchV). Das Hundegesetz auf bgs.zg.ch lieferte WebFetch nur als Hülle. Nächster Ansatz: Seite «Bewilligungen für Berufsausübung» des Veterinärdiensts (lieferte client_error) und das Hundegesetz in einer Sitzung im Browser von Joss lesen.
- [ ] Schaffhausen: zurückgestellt am 2026-11-28. Hundegesetz und Hundeverordnung (Wortlaut vom Wächter, Abruf 27.11.2026) regeln nur Rassentypen mit erhöhtem Gefährdungspotenzial, nichts zu Betreuung, Ausführen oder Ausbildung. Die Seite «Haltung und Betreuung von Hunden» des Veterinäramts lädt ihren Inhalt mit Skript, WebFetch sah nur Metadaten. Nächster Ansatz: diese Seite in einer Sitzung im Browser von Joss lesen.
- [ ] Glarus: zurückgestellt am 2026-11-28. Keine amtliche Quelle für Glarus nennt eine Bewilligung für Betreuung, Ausführen oder Ausbildung. Die Seite «Bewilligungswesen» des ALT Graubünden gilt laut Text nicht ausdrücklich für Glarus (Glarus nur bei den Tiergesundheitsberufen), das Merkblatt auf gr.ch betrifft nur Hunde mit erhöhtem Gefährdungspotenzial, EG TSchG und Verordnung (Wortlaut vom Wächter) regeln nur Kaution für Handel und Wildtiere. Die Seite «Hundewesen» auf gr.ch liess sich nicht abrufen. Nächster Ansatz: die Seiten «Hundewesen» und «Tierschutz» des ALT in einer Sitzung im Browser von Joss lesen und nur verwenden, was ausdrücklich auch für Glarus gilt.
- [ ] Appenzell Innerrhoden: zurückgestellt am 2026-11-29. Die Seite «Tierheime, Tierpensionen, Tierbetreuung» des Veterinäramts auf ar.ch lieferte zweimal client_error, die Seiten «Bewilligungen» und «Heimtiere» ebenso. Auf ai.ch steht nur, dass das Veterinäramt beider Appenzell einen Grossteil der Aufgaben in der Tierhaltung bewältigt, und die Seite «Hundehalterausbildung» sagt nichts zu Hundeschulen. Keine Quelle sagt ausdrücklich, dass die Bewilligungsregeln von ar.ch für Innerrhoden gelten. Hundegesetz und Verordnung (ai.clex.ch) lieferte WebFetch nur als Hülle, der Wächter hat keinen Text. Nächster Ansatz: die Seite auf ar.ch in einer Sitzung im Browser von Joss lesen.

### 9.5 Thema 3: Reisen und Einreise mit Hund

Erledigt am 16.12.2026 in der Sitzung. Das Thema hat nur Angaben des Bundes: Block `themen.reisen` in den drei Fassungen von `schweiz.json`, je 9 Karten aus den Seiten von BLV und Zoll (BAZG) in der Sprache der Fassung, Englisch übersetzt. Für den Lauf gibt es hier nichts zu belegen. Nachgeprüft wird der Block mit der Fassung von `schweiz.json`, in der er steht. Nicht belegt und darum nicht auf der Seite: welche Länder als Länder mit Tollwutrisiko gelten und wie lange die Wartefristen sind (Länderliste des BLV, PDF, nicht gelesen), Regeln von Fluggesellschaften und Bahnen, die Vorschriften einzelner Zielländer. Im Dezember 2027 die Karte «Ausreise und Rückkehr» prüfen: Ab dem 1. Januar 2028 gilt ein neues Modell des Heimtierpasses.

### 9.6 Thema 4: Hund, Wild und Weidetiere

**Stand 17.12.2026, Staffel «Themenfelder» abgeschlossen:** `wild` ist für 23 von 26 Kantonen belegt, zurückgestellt sind Bern, Schwyz und Zürich (siehe unten). Die Einträge der Abholliste für Bern und Schwyz bleiben, die der übrigen Kantone sind gestrichen.

Feld `wild`, Gerüst vom 16.12.2026 (Abschnitt 5). Der Lauf belegt die Kantone, bis zu 4 pro Lauf, in der Reihenfolge der Liste unten (Berg- und Jagdkantone zuerst). Je Kanton zu belegen, jede Angabe aus einer amtlichen Quelle des Kantons, die im Lauf abgerufen wurde:

- Hunde, die Wild jagen oder hetzen: was Jagdgesetz und Jagdverordnung des Kantons von Halterinnen und Haltern verlangen (Hunde nicht wildern, jagen oder unbeaufsichtigt laufen lassen), was die Wildhut tun darf und welche Busse der Erlass nennt. Nur was im Erlass steht, mit Artikel.
- Schutzgebiete des Kantons und Wildruhezonen: wo und wann Hunde an die Leine müssen oder nicht hineindürfen, und wo der Kanton die Gebiete zeigt (Karte, Liste). Zeiten und Daten ausschreiben.
- Brut- und Setzzeit: eine Leinenpflicht oder eine amtliche Empfehlung des Kantons, die nicht schon im Feld `wald` steht. Steht sie dort, hier in einem Satz wiederholen, mit derselben Quelle, nichts Neues daraus ableiten.
- Weiden, Alpen und Herdenschutzhunde: nur was eine Seite des Kantons sagt (Amt für Jagd, Landwirtschaft oder Veterinärdienst): Verhaltensregeln, Leinenpflicht auf Weiden, Karte der Alpen mit Herdenschutzhunden. Eine Empfehlung bleibt eine Empfehlung («der Kanton empfiehlt»), nie «muss».

Form: `text` nennt in ein bis drei Sätzen das Wichtigste, die strengste Pflicht zuerst. `punkte` nennt die Einzelheiten, je Punkt ein Sachverhalt. Die Karte des Bundes (`schweiz.json`, `"id": "wild"`) sagt schon: Leine in den eidgenössischen Jagdbanngebieten und in den Wasser- und Zugvogelreservaten, die Kantone ergänzen das Netz, Herdenschutzhunde. Im Feld des Kantons nicht wiederholen, ausser die Seite des Kantons sagt es selbst für ein Gebiet im Kanton. Nicht dazu gehören: Regeln für Jägerinnen, Jäger und Jagdhunde (Thema 5), Jagdzeiten, Empfehlungen von Verbänden und Vereinen (Wanderwege, Mutterkuh Schweiz, Agridea, BUL) ohne amtliche Seite des Kantons, Regeln einzelner Gemeinden (die gehören auf die Gemeindeseite). Das Portal wildruhezonen.ch ist ein Wegweiser, Quelle ist die Seite oder der Erlass des Kantons.

Einstiege: Jagdgesetz und Jagdverordnung in der Gesetzessammlung, Seite des Amts für Jagd und Fischerei unter «Wildruhezonen», «Wildschutzgebiete», «Hunde», «Herdenschutz». Texte vom Änderungswächter gibt es schon für (`python3 tools/wandel.py --text <Schlüssel> --suche Hund`): Aargau `ag_jagdv`, Bern `be_wtschv`, Basel-Landschaft `bl_wjg` und `bl_wjv`, Glarus `gl_jagdv` und `gl_wrzv`, Luzern `lu_kjsv`, Nidwalden `nw_jsv` und `nw_wrg`, St. Gallen `sg_jagdg`, `sg_jagdv` und `sg_jagdvorschriften`. Für ein Themenfeld mit mehreren Kantonen darf der Lauf den `quellenleser` einsetzen. Findet sich nach zwei Suchversuchen keine amtliche Quelle: Feld weglassen und den Kanton hier als «zurückgestellt» mit Datum und Grund vermerken. Bei zweisprachigen Kantonen kommt das Feld in beide Originalfassungen, jede aus den Quellen ihrer Sprache. Ist ein Kanton belegt, hakt der Lauf ihn ab.

- [ ] Bern (de, fr): zurückgestellt am 17.12.2026. Der Abholdienst meldet für alle 15 Einträge FEHLER «robots.txt nicht lesbar» (belex.sites.be.ch, weu.be.ch), die Texte des Wächters sind von 30.11.2026 und zu alt. Stand 23.12.2026: Herdenschutz, Troupeaux und Medienmitteilung 2024 sind BEREIT, die Verordnung (`be_wtschv`) nicht (robots.txt von belex nicht lesbar), eine französische Mitteilung fehlt: weiter zurückgestellt. Nächster Ansatz: Browser von Joss für Art. 3 und Anhang 2 der Wildtierschutzverordnung, dann `wild` und `aufgabe` belegen (Art. 3 Kat. E und Art. 7 der Wildtierschutzverordnung stehen im alten Text).
- [ ] Schwyz: zurückgestellt am 17.12.2026. sz.ch sperrt den Abruf (7 Einträge), es gibt keinen Text. Nächster Ansatz: Browser von Joss oder die Klickliste (`backlog/zulieferung.md`).
- [ ] Zürich: nur `wild` zurückgestellt am 17.12.2026. Es liegt kein Erlasstext zu Jagdgesetz und Wildruhezonen vor (der Abholdienst holte nur eine Webseite und ein PDF von 154 Bytes). `aufgabe` ist belegt, stützt sich aber teils nur auf die Karte «Hundesteuer».
- Belegt am 17.12.2026: AG, AI, AR, BL, BS, FR, GE, GL, GR, JU, LU, NE, NW, OW, SG, SH, SO, TG, TI, UR, VD, VS, ZG. Im Protokoll (`CHANGELOG.md`) stehen die Lücken je Kanton, zum Beispiel Quellen ohne Zitat.

### 9.7 Thema 5: Hunde mit besonderer Aufgabe

Feld `aufgabe`, Gerüst vom 16.12.2026 (Abschnitt 5). **Stand 17.12.2026: belegt für 23 von 26 Kantonen** (Staffel «Themenfelder»), die Karte des Bundes trägt die `id` und die Themenseite `/thema/aufgabe/` steht. Offen: Bern und Schwyz (zurückgestellt, Gründe in 9.6) und Obwalden (die Quellen des Kantons regeln dazu nichts, kein `aufgabe`). Je Kanton zu belegen, jede Angabe aus einer amtlichen Quelle des Kantons:

- Ausnahmen für Assistenz- und Blindenführhunde, Dienst- und Rettungshunde, Jagdhunde, Herdenschutz-, Hüte- und Treibhunde: von Leinenpflicht, Zutrittsverboten, Maulkorb, Hundesteuer des Kantons, Kurs- oder Bewilligungspflicht. Immer mit der Bedingung, die der Erlass nennt (im Einsatz, in Ausbildung, mit Ausweis).
- Jagdhunde: was das Jagdrecht des Kantons zu Ausbildung, Prüfung und Einsatz verlangt (zum Beispiel Nachsuche, Hunde auf der Jagd).
- Schutzdienst: bei welcher Stelle des Kantons man den Beginn der Ausbildung meldet, wenn die Seite des Amts das sagt.
- Hundesport und Übungsplätze: nur wenn der Kanton etwas regelt.

Steht eine Ausnahme schon in einer Karte des Kantons (zum Beispiel «befreit sind Blindenführhunde» unter Hundesteuer): im Feld wiederholen, mit derselben Quelle, nichts Neues daraus ableiten. Nicht dazu gehören: Befreiungen einzelner Gemeinden (Gemeindeseite), Regeln von Verbänden, Empfehlungen, Angebote von Vereinen. Die Karte des Bundes nennt Schutzdienst, Jagdhunde und Zughunde: im Feld des Kantons nicht wiederholen. Zu Assistenz-, Rettungs- und Herdenschutzhunden sagt die Seite «Hunde» des BLV nichts (gelesen am 16.12.2026).

### 9.2 und 9.3

Die vorgemerkten Themen und die Themenlandkarte stehen in `backlog/spaeter.md`.

## 10. Ausbau vor der Verbreitung

Stand 17.12.2026 (Search Console, Durchsicht «SEO»): Fast keine andere Website verlinkt die Seite. Für die Suche ist die Verbreitung damit der grösste Hebel. Wege und Stand: `backlog/spaeter.md`, «Links von anderen Websites». Die zweite Runde an Hundeschulen läuft: Tag 1 am 17.12.2026 verschickt, Tag 2 am 18.12.2026, in einer Sitzung (`CHANGELOG.md`). Der Lauf schreibt niemanden an.

Entscheid von Joss vom 27.11.2026, 01:50 Uhr: zuerst die Seite so vollständig und gut wie möglich machen, dann die Tierheime und die zweite Runde an Hundeschulen anschreiben. Damit das ein Ende hat, gilt dieses Programm. Stehen die Punkte 1 bis 4, meldet der Bericht zuoberst «bereit für die Verbreitung». Empfänger und Texte liegen bereit (Seiten «Hundeschulen Runde 2» und «Tierheime Runde 1» von Joss). Die Adressen der Hundeschulen stammen aus der Liste vom 20.11.2026 und werden vor dem Versand noch einmal geprüft. Spätestens Ende Februar 2027 gehen die Mails raus, auch wenn nicht alles steht: Am 1. April beginnt in vielen Kantonen die Leinenpflicht im Wald, dann wird am meisten gesucht.

1. [x] Themenfeld «Hund vermisst oder gefunden»: Sonderlauf (Abschnitt 5), dann alle Kantone (Abschnitt 9.1). Macht der Lauf. Stand 2026-11-29: alle 26 Kantone belegt.
2. [x] Lücke «Kursanbieter finden»: am 27.11.2026 in der Sitzung erledigt für sechs der acht Kantone mit Kurspflicht. Für Luzern und Thurgau gibt es keine amtliche Liste.
3. [ ] Tote Links und Quellen, die dreimal «UNKLAR» waren, bereinigen (Abschnitt 4). Macht der Lauf beim Nachprüfen.
   Dazu der Änderungswächter für Quellen (Abschnitt 5, zweiter Sonderlauf): Er zeigt, welche Quelle sich geändert hat, damit der Lauf nicht blind nachprüft.
4. [ ] Seite «Für Hundeschulen» mit dem Angebot in drei Sprachen und der Baustein für Partner-Einträge samt Ordnung nach Angebot. Macht Claude in einer Sitzung, der Lauf nicht. Stand 28.11.2026: Die Seite mit dem Angebot wartet auf das Impressum (Punkt 6), weil sie einen Preis nennt. Der Baustein für Partner-Einträge hängt nicht daran: Er entsteht, sobald die erste Hundeschule zusagt.
5. [x] (erledigt 28.11.2026, Sonderlauf: `https://gassi-kompass.ch/<kt>/#neuer-hund`) «Neu einen Hund»: je Kanton die Schritte nach der Übernahme, zusammengestellt aus den vorhandenen Angaben, ohne neue Recherche. Braucht zuerst eine Vorgabe in Abschnitt 5, die Claude in einer Sitzung schreibt. Wichtig für die Tierheime.
6. [ ] Impressum und Datenschutzerklärung. Braucht den Entscheid von Joss, welche Angaben zu seiner Person erscheinen. Vor dem ersten bezahlten Eintrag nötig. Entscheid von Joss vom 27.11.2026, 12:33 Uhr: «Impressum für später, ja». Vor dem Bau legt Claude ihm den Wortlaut vor, mit genau den Angaben zu seiner Person, die erscheinen würden. In die Datenschutzerklärung gehören die Karte der Hundezonen (Kartenbilder von swisstopo) und GitHub Pages als Hoster. Stand 28.11.2026: Der Wortlaut von Impressum und Datenschutzerklärung liegt Joss vor (private Seite «Impressum-Entwurf»). Sein Entscheid von 03:00 Uhr: «Ich will noch kein Impressum.» Nichts veröffentlichen, nicht nachfragen, bis er es wieder aufnimmt.

Solange Punkt 1 offen ist, arbeitet der Lauf täglich (Handbuch, «Der Wochenlauf»).

## 11. «Komplett» nach Joss (11.12.2026)

Wortlaut in `handbuch/freigaben.md`, Eintrag vom 11.12.2026, 00:13 bis 00:21 Uhr. Reihenfolge:

1. [ ] Vorrat zu Seiten: Abholliste und `backlog/adressen.json` abarbeiten («Reihenfolge», Punkt 5, und Kette). Fertig, wenn `python3 tools/nachschub.py --liste` keine Gemeinde mit Stand «offen» mehr nennt und kein Dokument mehr «BEREIT» ist. Stand 11.12.2026, 05:30 Uhr: Der Vorrat hat keine Gemeinde mit Stand «offen» mehr, 226 Gemeinden haben eine Seite. Offen sind nur Dokumente, die der Abholdienst nicht erreicht, und die Nachträge vom 11.12.2026 in der Abholliste (Abschnitt «Kette»).
2. [x] (erledigt 16.12.2026: alle 26 Kantone, 234 Gemeinden und der Bund, 258 Dateien in einer Staffel der Sitzung mit Gegenlesern, `CHANGELOG.md` vom 16.12.2026) Englisch als vierte Sprache unter `/en/`, alle Seiten als gekennzeichnete Übersetzung. Zuerst ein Sonderlauf am Generator (Abschnitt 5), dann die Übersetzungen mit dem Unteragenten `uebersetzer`. Der Sonderlauf vom 11.12.2026 hat das Gerüst gebaut, drei Dateien sind übersetzt (Bund, Kanton Zürich, Stadt Zürich). Offen: 258 englische Dateien (`python3 build.py --fehlend | grep ' en '`). Seit dem 16.12.2026, 02:00 Uhr übersetzt statt einer Kette eine Staffel von Unteragenten in der Sitzung (Sonnet), mit einem zweiten Unteragenten als Gegenleser je Stapel und Stichproben der Sitzung. Der Lauf legt weiterhin keine englischen Dateien an, bis dieser Punkt abgehakt ist.
3. [ ] Funktionen der Ausbauliste, jede als eigener Umbau mit Vorgabe. Stand 16.12.2026: erledigt sind «Standort verwenden» und gemerkte Orte, die Hundezonen der Stadt Zürich als Liste mit Filter, der Kantonsvergleich (`/vergleich/`), die kurze Zusammenfassung zuoberst auf Gemeindeseiten (seit 28.11.2026) und das Gerüst der Themenfelder 3 bis 5 mit der Themenseite «Reisen und Einreise». Erledigt am 16.12.2026 ist auch «Rasse nachschlagen» auf `/thema/rassen/`. Offen: Bern, Schwyz und Zürich bei den Themenfeldern 4 und 5 (Abschnitt 9.6, 9.7) und die Anleitungen für besondere Lagen (`backlog/spaeter.md`, Rückmeldung aus Sicht eines Hundehalters, Punkt 7): Sie brauchen je Kanton amtliche Quellen für Meldestellen und Notrufnummern und kommen als Themenfeld nach 9.7, die Vorgabe schreibt Claude in einer Sitzung. Was dort ein eigenes Wort von Joss braucht («SEO», «Offline», Karten weiterer Städte, Hundeakte, Inhalte ohne amtliche Quelle, App) oder am Impressum hängt, bleibt, bis er es sagt.

## 12. Alle Gemeinden der Schweiz (Ziel von Joss, 17.12.2026)

Wortlaut in `handbuch/freigaben.md`. Stand 19.12.2026: 617 von 2112 Gemeinden haben eine Seite, 1495 fehlen. Das macht eine Sitzung mit Joss, nicht der automatische Lauf.

1. [ ] Suche ohne Modell auf den offiziellen Websites (ausserhalb des Repositorys, robots.txt gilt): je Gemeinde die Seiten und PDF zu Hunden.
2. [ ] Gemeinden mit mindestens drei belegten lokalen Angaben bekommen eine Seite, in Stapeln, mit Gegenprüfung und vier Sprachen.
3. [ ] Gemeinden mit ein oder zwei Angaben: Form festlegen, zum Beispiel eine Tabelle auf der Kantonsseite. Die Regel «keine eigene Seite unter drei Angaben» gilt weiter.
4. [ ] Gemeinden ohne auffindbare Angaben oder mit gesperrter Website: Anfrage per Mail, nach dem Ja von Joss zum Mustertext. Antworten nach `handbuch/kontakt.md`.
