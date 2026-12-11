# Ausbauliste

Erledigtes abhaken und das Datum dahinter schreiben. Was sich nicht belegen lässt, mit Datum und Grund als «zurückgestellt» markieren und weitergehen.

Diese Datei liest jeder Lauf ganz. Darum steht hier nur, was den nächsten Lauf steuert. Die langen Listen liegen unter `backlog/`: `gemeinden.md` (Abschnitt 3), `luecken.md` (Abschnitt 4) und `spaeter.md` (Abschnitte 6 bis 8, 9.2 und 9.3). Abgehaktes verschiebt `python3 tools/archiv.py` nach `backlog/archiv.md`.

## Reihenfolge

Ziel: jede Seite auf Deutsch, Französisch und Italienisch, dazu 60 Gemeinden. Für jeden Lauf gilt die erste Zeile, die zutrifft:

1. **Sonderlauf.** Ist in Abschnitt 5 ein Punkt mit dem Vermerk «fällig» offen, macht der Lauf nur den obersten davon.
2. **Übersetzungen.** Fehlen laut `python3 build.py --fehlend` mehr als 12 Übersetzungen, macht der Lauf nur Übersetzungen, höchstens 12 Dateien. Zeilen mit der Zielsprache `en` zählen dabei nicht mit, solange in Abschnitt 11 der Punkt 2 offen ist: Englisch holt die Kette «Englisch» nach.
3. **Neuer Kanton.** Der oberste offene Kanton aus Abschnitt 1. Dazu seine grösste Gemeinde oder sein Hauptort. Ist Abschnitt 1 erledigt und die Mehrsprachigkeit in Abschnitt 5 abgehakt: der oberste offene Eintrag aus Abschnitt 2.
4. **Themenfelder.** Ist kein Kanton offen und in Abschnitt 9 ein Themenfeld offen, dessen Umbau in Abschnitt 5 abgehakt ist: dieses Feld für bis zu 4 Kantone belegen, in der Reihenfolge der Liste dort. Die Übersetzungen der geänderten Dateien entstehen im selben Lauf.
5. **Gemeinden.** Ist nichts davon möglich, bis zu 4 Gemeinden: zuerst die, deren Dokumente der Abholdienst bereitgelegt hat (`python3 tools/abholen.py --stand`, Stand «BEREIT», siehe «Abholdienst» im Handbuch), dann aus `backlog/gemeinden.md`. Hat der Abholdienst für eine Gemeinde mit Seite ein Dokument bereitgelegt (Ergänzung), zählt sie dabei wie eine neue Gemeinde: zuerst die Gemeinden ohne Seite, dann die Ergänzungen, zusammen höchstens 4 pro Lauf. Reihenfolge innerhalb der Abholliste: nach dem Rang in `python3 tools/nachschub.py --liste`, Gemeinden ohne Rang danach. Rang 1 seit 10.12.2026: Illnau-Effretikon (Ergänzung, die Seite nennt vermutlich einen überholten Betrag), Zermatt, Interlaken, Grindelwald, Solothurn. Am Schluss des Laufs `python3 tools/nachschub.py`: Es füllt die Abholliste aus dem Vorrat `backlog/adressen.json` auf (Handbuch, «Abholdienst», Nachschub).

In jedem Lauf ausser den Sonderläufen zusätzlich höchstens eine Lücke aus `backlog/luecken.md`: zuerst eine, die Abschnitt 10 nennt, sonst eine zu einem Kanton oder einer Gemeinde, die der Lauf ohnehin bearbeitet. Mit grep nach dem Namen suchen, die Datei nicht ganz lesen. Die «Toten Links» in Abschnitt 4 zählen nicht als Lücke: Sie gehören zum Nachprüfen, höchstens vier pro Lauf.

Bleibt ein Kanton nach einem Lauf unvollständig (Entwurf unter `data/entwurf/`), bekommt er in der Liste den Vermerk «zurückgestellt» mit Datum und dem, was fehlt. Der nächste Lauf nimmt den nächsten offenen Kanton. Zurückgestellte Kantone kommen wieder dran, sobald in ihrem Abschnitt kein anderer mehr offen ist. Scheitert ein Kanton dabei ein zweites Mal, bleibt er zurückgestellt, der Bericht meldet ihn zuoberst, und der Abschnitt gilt für die Reihenfolge als erledigt.

## Kette

Name: Kette Vorrat. Höchstens 30 Glieder. Schluss: 11. Dezember 2026, 06:00 Uhr Schweizer Zeit. Von Joss am 10. Dezember 2026 um 22:30 Uhr freigegeben («mache jetzt soviel bis kredit leer ist», `handbuch/freigaben.md`). Wie ein Glied arbeitet, steht in `handbuch/kette-parallel.md` unter «Kette». Ab Glied 10 gibt jedes Glied selbst weiter, wie `handbuch/kette-parallel.md` es unter «Weitergeben» beschreibt: nach dem Push und der Prüfung der Veröffentlichung genau ein Aufruf von `fire_trigger` für den Lauf `trig_015n6mwHpYhN2QPrgVksEm6x` mit dem Text «Glied N+1 der Kette «Vorrat». Du bist ein Glied dieser Kette und nicht der automatische Lauf. Arbeite nach BACKLOG.md, Abschnitt «Kette», und gib danach selbst weiter.» Nicht weitergeben, wenn die Höchstzahl erreicht ist, das Programm erledigt ist, die Schluss-Zeit vorbei ist oder Push, Build oder Test nicht gelungen sind. Bis Glied 9 löste die Sitzung jedes Glied aus. Entscheid von Joss vom 11.12.2026, 00:58 Uhr: «Gib vollgas maximum tempo»: darum Schluss 06:00 statt 03:00 Uhr, höchstens 30 statt 20 Glieder, und der ganze Vorrat liegt seit 01:05 Uhr beim Abholdienst.

Wer ein Glied ist: jeder Lauf, der zwischen dem 10. Dezember 2026, 22:35 Uhr, und dem 11. Dezember 2026, 06:00 Uhr, startet (prüfen mit `TZ=Europe/Zurich date '+%Y-%m-%d %H:%M'`). Die Zusatznachricht «Glied N» trifft oft erst später ein und ändert daran nichts. Für ein Glied gilt der Takt des automatischen Laufs nicht. Es prüft nichts nach, wertet keine Link-Prüfung aus und nimmt keine andere Lücke vor. Ein Lauf, der zu einer anderen Zeit startet, ist kein Glied. Nach der Schluss-Zeit gilt die Kette als beendet: Der nächste Lauf trägt hier wieder «keine Kette» ein, löscht eine liegengebliebene Zeile der Kette in `data/protokoll/auftraege.md` und arbeitet nach «Reihenfolge».

Programm:

- [ ] a) Gemeinden aus der Abholliste. Je Glied bis zu 4 Gemeinden, deren Dokumente `python3 tools/abholen.py --stand` als «BEREIT» nennt: zuerst nach Rang (`python3 tools/nachschub.py --liste`), dann Gemeinden ohne Rang in der Reihenfolge von `--stand`, zuerst Gemeinden ohne Seite, dann Ergänzungen bestehender Seiten. Reicht es bei einer Gemeinde nicht, kommt die nächste dazu, höchstens vier neue Seiten je Glied. Stand nach Glied 9 (11.12.2026), 201 Gemeinden. Erledigt: Interlaken, Arlesheim, St. Margrethen, Ergänzung Binningen, Bellinzona, Lenzburg, Grindelwald, Zermatt, Birsfelden, Münchenstein, Oberwil, Marly, Bonaduz, Broc, Oberägeri, Aesch, Sissach, Hochwald, Spreitenbach, Walchwil, Amriswil, Hinwil, St. Moritz, Bremgarten, Ergänzungen Sachseln, Arth, Alle, Boudry, Courroux, Courtételle, La Grande Béroche, Landquart, Minusio, Vevey. Zurückgestellt und in dieser Kette nicht nochmals dran: Solothurn (dritter Versuch mit den gelieferten Dateien, Betrag widersprüchlich, siehe `backlog/gemeinden.md`), Ehrendingen, Beringen, Richterswil, Wil, Willisau, Blonay - Saint-Légier, Möhlin (wartet auf `ag_moehlin_hundetaxe`), Ergänzung Aesch (Gebührenordnung gilt nur bis Ende 2026). Nächste Ergänzungen: Aarau, Riehen, Gland, Montreux, danach Zug. Jedes Glied führt diesen Stand in höchstens zwei Sätzen nach. Die Chronik steht im Protokoll, nicht hier. Einträge mit Stand «FEHLER» (die Website nahm keine Verbindung an: Illnau-Effretikon, Interlaken, Arlesheim, drei von Solothurn) und «OFFEN» bleiben in der Liste, der Abholdienst holt sie später. Was der Abholdienst als «ABGEWIESEN» oder «ROBOTS» meldet, ruft das Glied auch nicht mit WebFetch ab und sucht es nicht über WebSearch: streichen und auf die Klickliste in `backlog/zulieferung.md` setzen. Gelieferte Dateien (11.12.2026, `CLAUDE.md`, «Abholdienst», Gelieferte Dateien): Auf dem Zweig `geliefert` liegen `be_interlaken_polizei`, `be_interlaken_hundetaxe`, `be_interlaken_gebuehren`, `be_interlaken_registrierung`, `be_interlaken_formular`, `so_solothurn_seite1` (Seite «Hundekontrolle»), `so_solothurn_seite2` (Seite «Hundewesen»), `so_solothurn_merkblatt`, `bl_arlesheim_hundereglement`, `bl_binningen_gebuehren`, `zh_illnaueffretikon_beschluss`, `sg_stmargrethen_hundereglement` und `vs_zermatt_polizeireglement`. Lesen mit `ABHOL_ZWEIG=geliefert python3 tools/abholen.py --auszug <Schlüssel>`. Glied 9 hat Interlaken, Arlesheim, St. Margrethen und Binningen daraus erledigt, Solothurn blieb zurückgestellt. Das nächste Glied ergänzt Illnau-Effretikon (Hundeabgabe ab 2026) und Zermatt (Polizeireglement: Bestimmungen zu Hunden und Bussen), danach die Ergänzungen aus der Abholliste. Die Einträge dieser Gemeinden in `backlog/abholliste.json` (Stand «FEHLER») streicht das Glied, das die Gemeinde erledigt. Vorgehen nach «Abholdienst» in `CLAUDE.md`. Lesen: Dokumente, die nur von Hunden handeln, ganz mit `--text <Schlüssel>`. Lange allgemeine Erlasse (Polizeireglement, Gebührentarif, Sammlungen, über 15'000 Zeichen) zuerst mit `python3 tools/abholen.py --auszug <Schlüssel>`, danach gezielt mit `--text <Schlüssel> --suche <Wort>`, nie ganz. Geltende Fassung prüfen, bei einem Scan jede Zahl, jedes Datum, jede Artikelnummer und jeden Namen am Seitenbild prüfen. Die Hinweise aus `python3 tools/nachschub.py --zeige <Gemeinde>` sagen nur, wo etwas stehen soll. Eine Seite entsteht nur mit mindestens drei lokalen Angaben. Eine Angabe zählt nur mit Betrag oder Ort und aus der geltenden Fassung. Was nur das Recht des Kantons wiederholt, zählt nicht. Reicht es nicht: keine Datei, die Gemeinde in `backlog/gemeinden.md` als «zurückgestellt» mit Datum und Grund vermerken. Belegt der Text eine Ergänzung nicht, bleibt die Seite, wie sie ist, und der Grund steht in `backlog/luecken.md`. Verwendete und unbrauchbare Einträge aus `backlog/abholliste.json` streichen, erledigte Gemeinden in `backlog/gemeinden.md` und Lücken in `backlog/luecken.md` abhaken. Übersetzungen im selben Glied (Unteragent `uebersetzer`, alle Dateien in einem Auftrag, danach abnehmen). Vor dem Abschliessen `python3 tools/nachschub.py`, dann `python3 tools/abholen.py --pruefe`. Offen, bis die Abholliste keine Gemeinde mit Stand «BEREIT» mehr hat, die in dieser Kette noch nicht dran war, die Höchstzahl erreicht ist oder die Schluss-Zeit vorbei ist. Das Glied, das eines davon feststellt, trägt hier wieder «keine Kette» ein.

## 1. Deutschsprachige Kantone

Ungefähr nach Bevölkerung. Schon erfasst: Zürich, Bern, Luzern, Aargau, St. Gallen, Basel-Stadt, Basel-Landschaft, Thurgau, Solothurn, Schwyz, Appenzell Innerrhoden, Graubünden, Zug, Schaffhausen, Appenzell Ausserrhoden, Nidwalden, Glarus, Uri, Obwalden. Aus Abschnitt 2 schon deutsch erfasst: Freiburg.

## 2. Französisch und Italienisch

Der Generator baut Französisch und Italienisch seit dem 2026-11-18. Bei zweisprachigen Kantonen beide Fassungen im selben Lauf, weil die Quellen dieselben sind.

## 3. Gemeinden

Die Liste steht in `backlog/gemeinden.md`, ungefähr nach Grösse. Neue Kantone tragen dort ihre grössten Gemeinden ein. Was bei anderen Werkzeugen bestellt ist, steht in `backlog/zulieferung.md`: Diese Gemeinden und Dokumente nimmt der Lauf nicht vor.

## 4. Lücken in bestehenden Seiten

### Tote Links

Zuerst erledigen, höchstens vier pro Lauf. Vorgehen in `CLAUDE.md` unter «Link-Prüfung». Offene Fälle (Antwort 404 beim echten Abruf oder Verdacht) trägt der Lauf hier als Punkte ein.

- [ ] `ag_aarau_merkblatt` und `ag_aarau_anmeldung` (Aarau, Karten Anmeldung und Hundetaxe): TOT am 4.12.2026. Die Suche fand ein neueres Merkblatt (`aarau.ch/public/upload/assets/13067/…`, Juli 2024), aarau.ch gibt WebFetch nicht frei. Am 5.12.2026 in die Abholliste eingetragen (`ag_aarau_merkblatt_neu`), der Abholdienst meldet auch diese Adresse als TOT (404), Eintrag gestrichen. Zweiter Lauf ohne Ersatz (9.12.2026: Suche findet nur die toten Adressen und ein Merkblatt AMICUS von 2019).
- [ ] `vd_montreux_demarches` (Montreux, Karte Annonce): TOT am 4.12.2026, die Suche findet nur dieselbe Adresse, WebFetch liefert das PDF noch aus. Am 5.12.2026 in die Abholliste eingetragen (`vd_montreux_demarches_pruefen`): Der Abholdienst bestätigt 404, Eintrag gestrichen. Zweiter Lauf ohne Ersatz (9.12.2026: Suche findet nur die tote Adresse, die Seiten «Population» und «Administration générale et population» liessen sich nicht abrufen). Die Karte «Annonce» stützt sich auch auf `vd_montreux_population`. Nächster Ansatz: Angaben, die nur der Katalog trägt, streichen, wenn sich die Seite des Office de la population lesen lässt.

Unklar, nur beobachten. Durchgang vom 18.11.2026: `bl_wald` (baselland.ch, Antwort 403), `zh_wetzikon_hundewesen`, `zh_wetzikon_pvo` und `zh_wetzikon_tarif` (wetzikon.ch, Zeitüberschreitung). Durchgang vom 19.11.2026: `bl_wald` (403, zum zweiten Mal), `tg_vet_rassen` (Zeitüberschreitung, zum ersten Mal). Die drei Quellen von Wetzikon waren in Ordnung. Durchgang vom 20.11.2026: `bl_wald` (403, zum dritten Mal hintereinander, steht im Bericht vom 20.11.2026). `tg_vet_rassen` war in Ordnung. Durchgang vom 21.11.2026: `bl_wald` (403, zum fünften Mal, Joss ist seit dem 20.11.2026 gebeten, die Adresse im Browser anzuklicken), Joss hat die Adresse am 21.11.2026 auf der Seite angeklickt: Sie funktioniert im Browser. `bl_wald` gilt damit als in Ordnung, ein 403 der Link-Prüfung kommt bei dieser Quelle nicht mehr in den Bericht. Dazu zum ersten Mal mit Zeitüberschreitung `lu_stadt`, `ow_leine_2022` und `zh_opfikon_hundeabgabe`. Durchgang vom 25.11.2026: `bl_wald` (403, gilt als in Ordnung), `sz_einsiedeln_formular` (503, zum ersten Mal). Die drei vom 21.11. waren in Ordnung. Durchgang vom 4.12.2026: 34 unklar, darunter alle Quellen auf baselland.ch (403, gilt als in Ordnung), belex.sites.be.ch, sg.ch, estavayer.ch und commune-gibloux.ch (Zeitüberschreitung, je zum ersten Mal), `sz_einsiedeln_formular` (503, zum zweiten Mal), `ge_races` (Verbindung abgewiesen), `ag_oftringen_einwohnerdienste` (500), `ag_lenzburg_polizeireglement` und `zh_waedenswil_hundewesen` (Zeitüberschreitung).

Zuletzt ausgewertet: der Durchgang der Link-Prüfung vom 4.12.2026, 14:53 Uhr. Der Lauf führt diese Zeile nach, wenn er einen neueren Durchgang ausgewertet hat.

### Lücken

Die offenen Lücken stehen in `backlog/luecken.md`, jede Zeile beginnt mit dem Kanton oder der Gemeinde. Nicht ganz lesen, sondern suchen: `grep -n "Kanton Thurgau" backlog/luecken.md`. Neue Lücken trägt der Lauf dort ein, unten angefügt.

## 5. Umbauten am Generator

Vorgaben in `CLAUDE.md` unter «Umbauten am Generator».

Reihenfolge seit dem 28.11.2026, 04:40 Uhr: zuerst der Umbau für bessere Benutzerfreundlichkeit in drei Teilen (Auftrag von Joss um 04:18 Uhr, Befund der Durchsicht gegen vier Regelsammlungen), dann Suche und Quellenverzeichnis, dann das Themenfeld. Steht bei einem Punkt eine Datei `backlog/vorgabe-….md`, liest der Sonderlauf sie zuerst ganz.

- [ ] **Englisch als vierte Sprache** (fällig). Vorgabe: `backlog/vorgabe-englisch.md`. Auftrag von Joss vom 11.12.2026, 00:21 Uhr. Der Sonderlauf baut das Gerüst und drei Probedateien, die übrigen Übersetzungen macht danach die Kette «Englisch». Ein Glied der Kette «Vorrat» macht diesen Sonderlauf nicht.
- [ ] **Bedienung, Rest** (nicht fällig, in einer Sitzung). Erledigt am 28.11.2026: Tippflächen, Hover nur mit Maus, kleine Schrift, Test `tests/tippflaechen.js`, dazu (c) und (d) unten. Der Umbau des Aufbaus steht oben als drei fällige Punkte. Offen: (a) Rückmeldung von einem echten Telefon: Tastatur über den Treffern der Startseite, Lesbarkeit im Sonnenlicht, Treffsicherheit der Quellen-Links. (b) Aus der Rückmeldung vom 28.11.2026 in `backlog/spaeter.md`: «Standort verwenden», Favoriten. (c) Erledigt am 28.11.2026: Karte der Hundezonen mit «© swisstopo» im Kartenbild, Name und `role="region"` am Kartenblatt. (d) Erledigt am 28.11.2026: Druckansicht (`handbuch/generator.md`, «Druckansicht»). (e) Lesen ohne Netz braucht einen Service Worker: neuer Baustein, nur nach einem Entscheid von Joss.

## 6. Ideen für später

Steht in `backlog/spaeter.md`.

## 7. Braucht Zugriff, den der Lauf nicht hat

Steht in `backlog/spaeter.md`.

## 8. Später, nur nach Freigabe von Joss

Steht in `backlog/spaeter.md`. Der automatische Lauf braucht es nicht.

## 9. Neue Themenfelder

Entscheid von Joss vom 27.11.2026: Die Seite bleibt ein Nachschlagewerk mit amtlichen Quellen und bekommt neue Themen. Reihenfolge: 1. Hund vermisst oder gefunden. 2. Hunde als Beruf und Gewerbe: betreuen und ausbilden. 3. Reisen und Einreise mit Hund. 4. Wild und Weide. 5. Hunde mit besonderer Aufgabe und Hundesport (siehe 9.2). Ein Thema nach dem anderen: Zuerst baut ein Sonderlauf das Feld in den Generator (Abschnitt 5), dann belegt jeder Lauf bis zu 4 Kantone. Ist ein Thema in allen Kantonen belegt oder zurückgestellt, meldet der Bericht das zuoberst. Das nächste Thema braucht zuerst eine Vorgabe in Abschnitt 5. Die schreibt Claude in einer Sitzung, der Lauf erfindet keine.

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

### 9.2 und 9.3

Die vorgemerkten Themen und die Themenlandkarte stehen in `backlog/spaeter.md`.

## 10. Ausbau vor der Verbreitung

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

1. [ ] Vorrat zu Seiten: Abholliste und `backlog/adressen.json` abarbeiten («Reihenfolge», Punkt 5, und Kette). Fertig, wenn `python3 tools/nachschub.py --liste` keine Gemeinde mit Stand «offen» mehr nennt und kein Dokument mehr «BEREIT» ist.
2. [ ] Englisch als vierte Sprache unter `/en/`, alle Seiten als gekennzeichnete Übersetzung. Zuerst ein Sonderlauf am Generator (Abschnitt 5), dann die Übersetzungen mit dem Unteragenten `uebersetzer`. Die Vorgabe `backlog/vorgabe-englisch.md` liegt seit dem 11.12.2026 vor, der Sonderlauf ist in Abschnitt 5 fällig. Danach richtet Claude in einer Sitzung die Kette «Englisch» ein.
3. [ ] Funktionen der Ausbauliste, jede als eigener Sonderlauf mit Vorgabe, in dieser Reihenfolge: Themenfelder 3 bis 5 (Abschnitt 9), «Standort verwenden» und Favoriten, Hundezonen der Stadt Zürich als Liste mit Filter, kurze Zusammenfassung zuoberst auf Gemeindeseiten, Anleitungen für besondere Lagen (`backlog/spaeter.md`, Rückmeldung aus Sicht eines Hundehalters). Was dort ein eigenes Wort von Joss braucht («SEO», «Offline», Karten weiterer Städte, Hundeakte, Inhalte ohne amtliche Quelle, App) oder am Impressum hängt, bleibt, bis er es sagt.
