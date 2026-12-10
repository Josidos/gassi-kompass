# Zulieferung durch andere Werkzeuge

Gehört zu `BACKLOG.md`, Abschnitt 3. Seit dem 3. Dezember 2026 lässt Joss Dokumente und Recherchen von anderen Werkzeugen holen (Manus, ChatGPT, Perplexity, Gemini, Grok) und schickt die Ergebnisse in eine Sitzung. Claude prüft jede Angabe selbst, bevor sie auf eine Seite kommt (Qualitätsregeln 1 und 2). Gelieferte PDF gelten wie in den Runden vom 29. November und 3. Dezember: Text lokal lesen, Scans am Bild prüfen, Herkunft über die amtliche Seite bestätigen, die das Dokument verlinkt.

**Regel für den Lauf:** Gemeinden und Dokumente aus einem offenen Teil C oder D nimmt der Lauf nicht vor. Das Abrufwerkzeug kommt an diese Dokumente nicht heran, ein Versuch kostet nur Guthaben. Eine Lieferung wertet Claude in einer Sitzung aus und hakt den Teil danach hier ab.

**Zuerst der Abholdienst** (seit 3. Dezember 2026, siehe «Abholdienst» im Handbuch): Dokumente, deren Adresse oder verlinkende Seite bekannt ist, kommen in `backlog/abholliste.json` und werden von einer GitHub Action geholt. An andere Werkzeuge oder auf die Klickliste für Joss geht nur, was der Abholdienst nicht bekommt (Stand «ROBOTS», «ABGEWIESEN», «KEIN LINK») oder dessen Adresse niemand kennt.

## Klickliste für Joss

Was der Abholdienst nicht holen darf oder kann. Joss öffnet die Adresse im Browser, speichert das Dokument als PDF und legt es in den Ordner `gassi-zulieferung` auf seinem Laptop. Claude holt es in einer Sitzung dort ab.

- [ ] Binningen (BL): Seite «Hunde» der Gemeinde auf binningen.ch (über die Suche der Website) und, falls dort verlinkt, die Gebührenordnung und die Ordnungsbussenliste (`binningen.ch/public/upload/assets/9443/…`). Gesucht: Betrag der Hundegebühr, Gebiete mit Leinenpflicht, Orte ohne Zutritt. robots.txt verbietet Programmen den Abruf.

Nicht gefunden (Adresse neu suchen): Arosa, Reglement 610.110 (`gemeindearosa.ch/_doc/6876793` gibt 404). Mendrisio, die alte Adresse der OMCani gibt 404, die geltende Fassung kam über die Dokumentenliste der Stadt. Wil, `stadtwil.ch/gkfinanzen/kapitel/147` gibt 404.

## Bestellt am 3. Dezember 2026

Stand 3. Dezember 2026, 15 Uhr: Der erste Durchgang des Abholdienstes hat 41 von 49 Einträgen geholt. Teil C und Teil D sind darum gekürzt auf das, was er nicht bekam oder dessen Adresse niemand kennt (Tramelan, La Tour-de-Peilz, Prilly Steuer, Marly, Losone, Gordola, Blenio, Caslano; Amriswil, Weinfelden, Solothurn, Biberist, Freienbach, St. Moritz, Arosa Reglement, Wil Hundesteuer, Uzwil, Horgen, Kloten, Richterswil Bussen, Muri bei Bern, Münsingen, Zug Stadtratsbeschluss, Infoblatt Kanton Zug, Thayngen, Beringen, Naters, Visp, Riehen, Tafers). Die Aufzählungen unten nennen noch den ersten Umfang.

- [ ] Teil C (Manus): PDF für JU (Courrendlin, Saignelégier, Courgenay, Le Noirmont, Courtételle, Alle), NE (La Grande Béroche, Boudry), BE (Tramelan), VD (Vevey, La Tour-de-Peilz, Prilly), VS (Sierre), FR (Marly) und TI (Ascona, Gambarogno, Collina d'Oro, Mendrisio, Minusio, Bellinzona, Chiasso; zweite Priorität Capriasca, Losone, Riva San Vitale, Gordola, Blenio, Caslano).
- [ ] Teil D (ChatGPT, Agent-Modus): PDF für Wohlen, Lenzburg (Friedhof), Pratteln, Binningen, Amriswil, Weinfelden, Solothurn, Grenchen, Biberist, Freienbach, St. Moritz, Arosa, Wil, Uzwil, Horgen, Kloten, Richterswil (Bussen, Schönenwirt), Muri bei Bern, Münsingen, Stadt und Kanton Zug, Glarus Nord, Thayngen, Beringen, Arth, Landquart, Naters, Visp, Sachseln, Riehen, Tafers, Düdingen.
- [ ] Teil E (Perplexity): neue Gemeinden in VD, VS, FR, NE und GE (je 6) und im Misox, Bergell und Puschlav; dazu die Tabelle zum Berner Jura, die der Lieferung vom 3. Dezember fehlte.
- [ ] Teil F (Gemini, Deep Research): neue Gemeinden, Durchgang 1 ZH, BE, AG, SG, LU, Durchgang 2 TG, SO, BL, SZ, ZG, SH, GR, FR, VS (je 5).
- [ ] Teil G (Grok): Hundesteuer 2027 aller Gemeindeseiten ausser Aargau (dort kantonal).

## Erfahrungen mit den bisherigen Lieferungen

- Teil A vom 3. Dezember 2026 (34 PDF zu 14 Gemeinden, Liste, Metadaten, Abschrift): sehr brauchbar. Adressen, Übersichtsseiten und Daten stimmten fast überall. Fehler: ein Dokument fehlte im ZIP (Versoix), eine «Übersicht» war die Datei selbst (Lenzburg), zwei Scans waren als Text bezeichnet (La Grande Béroche, Unterägeri), eine Aussage zum Inhalt war falsch (Wallisellen: Leinenpflicht im Gebiet Hinterem Grindel übersehen).
- Recherche JU, BE und TI vom 3. Dezember 2026 (Tabelle mit Zitaten und Adressen): als Wegweiser brauchbar, als Quelle nicht. Mehrere Erlasse waren veraltet (Arbedo-Castione 2022 statt 2026, Massagno ohne Revision 2026, Mendrisio mit alter Adresse), eine Behauptung war falsch (Courgenay, neues Reglement). Die meisten Reglemente gab das Abrufwerkzeug trotz Adresse nicht frei: Ohne die Datei selbst wurde aus 15 Gemeinden 7 Seiten.
- claude-omni über OmniRoute mit freien Modellen (3. Dezember 2026): 1 von 7 Aufträgen erledigt, und dieses Dokument war ein Doppel.
- Klickliste vom 3. Dezember 2026 (sechs PDF zu vier Gemeinden, im Browser gespeichert, ausgewertet am 10. Dezember 2026): alle brauchbar, drei neue Seiten und eine Ergänzung. Zwei Dateien waren Ausdrucke von Webseiten ohne Textschicht (Glarus Nord, Sierre): am Seitenbild gelesen, Adresse und Zeitpunkt stehen im Fuss des Ausdrucks. Bei Düdingen kannte niemand die Adressen der Dateien: Die Seite `duedingen.ch/reglemente/303185` wurde im Browser gelesen, sie verlinkt die drei Dateien mit denselben Grössen. Ein Ausdruck schneidet Text ab (Sierre: Betrag ohne Einheit).
