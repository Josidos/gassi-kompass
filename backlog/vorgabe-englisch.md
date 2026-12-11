# Vorgabe: Englisch als vierte Sprache

Auftrag von Joss vom 11. Dezember 2026, 00:21 Uhr: «ebenfalls sollte noch alles auf englisch sein». Diese Vorgabe gilt für den Sonderlauf, den `BACKLOG.md` in Abschnitt 5 nennt. Lies vorher `handbuch/generator.md` (vor allem «Französisch und Italienisch», «Übersetzungen im Generator», «Bund, Themenseiten und Fehlerseite in drei Sprachen») und `handbuch/uebersetzungen.md` ganz. Der Sonderlauf baut nur das Gerüst und drei Probedateien. Die übrigen Übersetzungen macht danach eine Kette.

## Ziel

Jede Seite gibt es danach auch auf Englisch unter `/en/…`. Englisch ist nie eine Originalfassung: Es gibt keine amtlichen Quellen auf Englisch. Jede englische Datei ist eine gekennzeichnete Übersetzung, gebaut und geprüft wie die Übersetzungen ins Französische und Italienische.

## Entscheide

1. **Adressen.** Sprachcode `en`, Präfix `/en`, Ordner `en/`. Daten unter `data/en/kantone/`, `data/en/gemeinden/<kt>/` und `data/en/schweiz.json`. Bestehende Adressen bleiben, wie sie sind. `en` kommt zu den reservierten Namen und zu den erzeugten Ordnern (nie von Hand ändern).
2. **Woraus übersetzt wird.** Aus der Originalfassung der Datei. Hat eine Datei zwei Originalfassungen (BE, FR, VS, GR), aus der deutschen. Beim Bund aus `data/schweiz.json`: Die englische Fassung des Bundes ist als einzige eine Übersetzung, die Regel mit genau einer Karte `vermisst` und einer Karte `gewerbe` gilt auch für sie. Felder `uebersetzt_aus` und `original` wie bisher.
3. **Unvollständig erlaubt.** Solange die Kette läuft, fehlen englische Dateien. Der Bau darf daran nicht scheitern: Eine englische Seite entsteht nur, wenn ihre Datei da ist. Der Sprachumschalter und die `hreflang`-Verweise nennen Englisch auf einer Seite nur, wenn es die englische Fassung dieser Seite gibt. Die englische Startseite, die Seiten des Bundes, die Themenseiten, das Quellenverzeichnis, «About this site» und die Fehlerseite gibt es von Anfang an. Themenseiten und Listen führen auf Englisch nur Kantone und Gemeinden auf, deren englische Datei da ist.
4. **`python3 build.py --fehlend`** nennt englische Dateien wie die anderen, mit Zielsprache `en`. `python3 build.py --check` prüft sie wie jede Übersetzung (Aufbau, Quellen, Zahlen). Für «Reihenfolge», Punkt 2, zählen englische Zeilen nicht mit, solange in `BACKLOG.md`, Abschnitt 11, der Punkt 2 offen ist. Das steht schon so in der Ausbauliste.
5. **Feste Texte.** `TEXTE["en"]` mit allen Schlüsseln, die `de` hat, ohne Lücke. Dazu die englischen Kartentitel, über die die Themenseiten auf die Karten zugreifen: Liability insurance, Course, Registration, Dog tax, Breeds, Out and about (Reihenfolge wie im Deutschen, `build.py` erzwingt sie je Sprache). Suche (`assets/suche-en.json`), Ortssuche, Karte der Hundezonen, Quellenverzeichnis und Druckansicht bekommen ihre Texte wie bisher als data-Attribute.
6. **Hinweis auf jeder englischen Seite**, an der Stelle des bisherigen Hinweises auf eine Übersetzung: «This page is a translation. The official sources are in German, French or Italian. If in doubt, the original version applies.» Dazu wie in allen Sprachen der Hinweis, dass die Seite ein privates Angebot ist und kein amtliches.
7. **Seitentitel.** Nach dem Muster der deutschen Titel, mit den Wörtern, nach denen gesucht wird: «Dog rules in the canton of Zurich: leash, dog tax, courses, breeds», «Dog rules in Winterthur: dog tax, leash, off-limits areas». Nicht kürzen, nicht verspielter machen.
8. **Sprachwahl und Suchmaschinen.** Sprachumschalter mit Deutsch, Français, Italiano, English. `lang="en"`, `hreflang="en"`, `x-default` bleibt Deutsch. `sitemap.xml` führt die englischen Seiten. Vorschaubild `assets/teilen-en.png` mit `node tools/teilbild.js` erzeugen und ansehen, `build.py --check` verlangt es wie die anderen.
9. **Unteragent.** `.claude/agents/uebersetzer.md` um die Zielsprache Englisch ergänzen: gleiche Regeln, Wortwahl aus `handbuch/uebersetzungen.md`, Abschnitt «Englisch».
10. **Tests.** `tests/seiten.js` prüft die englischen Seiten wie die anderen, `tests/tippflaechen.js` bekommt eine englische Seite dazu. Vor dem Push je ein Seitenbild ansehen: englische Startseite, Kanton Zürich, Stadt Zürich, eine Themenseite, auf dem Telefon und am Bildschirm.

## Wortwahl (kommt als Abschnitt «Englisch» in `handbuch/uebersetzungen.md`)

- Britische Rechtschreibung (licence, metres, neighbour, programme), Anrede «you», kurze Sätze, keine Werbesprache.
- «leash» ist das Hauptwort. Beim ersten Vorkommen je Seite steht «leash (lead)», danach nur «leash». Leinenpflicht: «dogs must be kept on a leash» oder «leash requirement». Freilaufzone: «off-leash area».
- Beträge «CHF 120», Daten «1 April», Zeiträume «1 April to 31 July», Entfernungen «50 metres». Jede Zahl mit denselben Ziffern wie im Original.
- Kantone: Zurich, Bern, Lucerne, Uri, Schwyz, Obwalden, Nidwalden, Glarus, Zug, Fribourg, Solothurn, Basel-Stadt, Basel-Landschaft, Schaffhausen, Appenzell Ausserrhoden, Appenzell Innerrhoden, St Gallen, Graubünden, Aargau, Thurgau, Ticino, Vaud, Valais, Neuchâtel, Geneva, Jura. «im Kanton Zürich» heisst «in the canton of Zurich».
- Gemeinden behalten ihren Namen in der Sprache des Ortes. Ausnahmen, weil auf Englisch üblich: Zurich, Geneva, Lucerne. Die Adressen ändern sich dadurch nicht.
- Feste Wörter: Hundesteuer, Hundetaxe, Hundeabgabe = dog tax. Haftpflichtversicherung = liability insurance. Maulkorb = muzzle. Busse = fine. Ordnungsbusse = fixed penalty. Gemeinde = municipality. Veterinärdienst, Veterinäramt = cantonal veterinary office. Hundekontrolle = dog registration office. Bewilligung = permit. Rassen mit Bewilligungspflicht = breeds that require a permit. Verbotene Rassen = banned breeds. Wald = forest. Setz- und Brutzeit = breeding and nesting season. Friedhof = cemetery. Spielplatz = playground. AMICUS bleibt AMICUS.
- Namen von Gesetzen, Verordnungen, Reglementen und Ämtern bleiben in der Originalsprache, beim ersten Vorkommen mit kurzer englischer Übersetzung in Klammern, zum Beispiel «Hundegesetz (Dog Act)».
- Keine Auskunft, die im Original nicht steht, und keine Erklärung des Schweizer Rechts für Ausländer. Übersetzt wird, was da steht.

## Umfang des Sonderlaufs

- Gerüst in `build.py`, `assets/`, `tests/` und im Handbuch (CLAUDE.md: Aufbau, erzeugte Ordner, «Sprachfassungen»; `handbuch/generator.md`: neuer Abschnitt «Englisch»; `handbuch/uebersetzungen.md`: Abschnitt «Englisch»).
- Drei Probedateien: `data/en/schweiz.json`, `data/en/kantone/zh.json`, `data/en/gemeinden/zh/zuerich.json`. Mehr nicht.
- Nach dem Push in `BACKLOG.md`: den Punkt in Abschnitt 5 abhaken, diese Datei löschen und unter «Kette» nichts eintragen. Die Kette «Englisch» richtet Claude in einer Sitzung ein.
- Gelingt der Umbau nicht, gilt «Umbauten am Generator» im Handbuch: alles zurücknehmen, im Protokoll festhalten, woran es lag.

## Danach: Kette «Englisch» (zur Kenntnis, nicht Teil des Sonderlaufs)

Je Glied bis zu 48 Dateien, vier Unteragenten `uebersetzer` gleichzeitig mit je 12 Dateien. Reihenfolge: Kantone, dann Gemeinden nach Kanton. Abnahme durch das Glied: `python3 build.py --check` für alle Dateien, dazu je Unteragent zwei Dateien ganz lesen. Was nicht stimmt, wird nachgearbeitet oder verworfen.
