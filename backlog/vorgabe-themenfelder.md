# Vorgabe: Themen 3 bis 5 im Generator (Reisen, Wild und Weide, besondere Aufgabe)

Auftrag von Joss: Reihenfolge der neuen Themen vom 27. November 2026 (`BACKLOG.md`, Abschnitt 9), Ergänzung vom 11. Dezember 2026 (`backlog/spaeter.md`, «Vorgemerkt»), freigegeben mit «komplett» am 11. Dezember 2026 (`BACKLOG.md`, Abschnitt 11, Punkt 3). Geschrieben in der Sitzung vom 16. Dezember 2026.

Dieser Umbau baut nur das Gerüst. Er bringt keine einzige neue Angabe auf die Seite: Die Daten kommen danach, Thema für Thema und Kanton für Kanton, jede aus einer amtlichen Quelle. Nach dem Umbau sieht die veröffentlichte Website genau gleich aus wie vorher.

## Drei Themen

| `id` und Adresse | Art | Name (de / fr / it / en) |
|---|---|---|
| `reisen`, `/thema/reisen/` | nur Bund, mehrere Karten | Reisen und Einreise mit Hund / Voyager et entrer en Suisse avec un chien / Viaggiare ed entrare in Svizzera con il cane / Travelling and entering Switzerland with a dog |
| `wild`, `/thema/wild/` | Feld `wild` der Kantone, wahlweise Karte des Bundes | Hund, Wild und Weidetiere / Chiens, faune sauvage et pâturages / Cani, selvaggina e pascoli / Dogs, wildlife and grazing animals |
| `aufgabe`, `/thema/aufgabe/` | Feld `aufgabe` der Kantone, wahlweise Karte des Bundes | Hunde mit besonderer Aufgabe / Chiens d'assistance, de service et de travail / Cani d'assistenza, di servizio e da lavoro / Assistance, service and working dogs |

Sie stehen in `THEMEN` am Schluss, in dieser Reihenfolge.

## Ruhende Themen

Neu darf ein Thema ruhen: Hat es in einer Sprache keine Daten, gibt es in dieser Sprache nichts davon. Keine Seite, kein Eintrag in Sitemap, Suchverzeichnis, Themenleiste, Thementafeln der Startseite und `hreflang`, kein Abschnitt und kein Eintrag der Sprungleiste auf der Kantonsseite. Ein Thema hat Daten in einer Sprache, wenn

- bei `reisen`: `schweiz.json` dieser Sprache den Block `themen.reisen` hat,
- bei `wild` und `aufgabe`: `schweiz.json` dieser Sprache eine Karte mit dieser `id` hat oder mindestens ein Kanton dieser Sprache das Feld.

Für `vermisst` und `gewerbe` ändert sich nichts: Ihre Karte des Bundes bleibt Pflicht. Für `wild` und `aufgabe` ist sie wahlweise, höchstens eine je Fassung. Hat `/schweiz/` die Karte, bekommt sie wie `vermisst` ihre `id` als Anker.

## Felder `wild` und `aufgabe`

Gleiche Form und gleiche Bausteine wie `vermisst` und `gewerbe`: `{"text", "punkte", "quellen"}`, `punkte` wahlweise. Sie laufen über `FELDER`: Prüfung in `pruefe()`, Abschnitt der Kantonsseite mit `id` gleich dem Feldnamen (nach `gewerbe`, in der Reihenfolge von `THEMEN`), Eintrag der Sprungleiste, Zeile auf der Themenseite, Übersetzungen wie jedes Feld. Überschriften der Abschnitte: «Wild und Weidetiere», «Hunde mit besonderer Aufgabe» und ihre Entsprechungen, mit dem Geltungsbereich wie bei den bestehenden Feldern.

## Thema `reisen`: nur Bund

Neue Art in `THEMEN` (zum Beispiel `{"id": "reisen", "bund": "reisen"}`), gebaut von einer eigenen Funktion.

- **Daten.** In jeder Fassung von `schweiz.json` wahlweise `"themen": {"reisen": {"text": "…", "karten": [ … ]}}`. `text` ist wahlweise (ein bis drei Sätze Einleitung). `karten`: mindestens zwei, jede mit `titel`, `wert`, `text`, `quellen`, wahlweise `marke`, `ton`, `mehr`, also wie die Karten des Bundes. `pruefe()` prüft Form und Quellen. `pruefe_uebersetzung()` und `pruefsumme()` erfassen den Block, damit die englische Fassung des Bundes ihn mitführt. Die drei Originalfassungen dürfen verschieden viele Karten haben (jede entsteht aus den Seiten des Bundes in ihrer Sprache).
- **Seite.** Titel und Beschreibung aus `TEXTE`, darunter `text` aus den Daten, dann die Karten mit dem Baustein `karte()` in zwei Spalten wie auf `/schweiz/`, dann der Satz, dass Kantone und Gemeinden die Einreise nicht regeln und für den Aufenthalt die Regeln des Orts gelten (mit Link zur Startseite der Sprache), dann die Quellen im Fuss wie überall. Keine Liste der Kantone, keine Zählung.
- **Verweise.** `/schweiz/` verlinkt die Seite nach den Karten in einer Zeile, sobald es sie in der Sprache gibt.

## Texte

Alles in `TEXTE` für `de`, `fr`, `it`, `en`: `themen.<id>` mit denselben Schlüsseln wie bei `gewerbe` (für `reisen` nur die, die die Seite braucht), `<feld>_h2`, `sprung.<feld>`. Die festen Texte behaupten nie eine Regel: Sie sagen, worum es geht, nicht, was gilt. Vorschlag für die Beschreibungen, sinngemäss in allen Sprachen:

- `reisen`: «Mit dem Hund über die Grenze: was der Bund für die Einreise in die Schweiz und für Reisen ins Ausland verlangt. Mit amtlichen Quellen.»
- `wild`: «Was gilt, wenn dein Hund Wild begegnet oder ihr an Weiden mit Vieh und Herdenschutzhunden vorbeikommt: Schutzgebiete, Wildruhezonen und die Regeln der Kantone. Mit amtlichen Quellen.»
- `aufgabe`: «Assistenzhunde, Dienst- und Rettungshunde, Jagdhunde, Herdenschutzhunde und Hundesport: welche Ausnahmen und Vorgaben die Kantone und der Bund kennen. Mit amtlichen Quellen.»

`SYNONYME`: je Thema und Sprache eine Gruppe, nach den Regeln in `handbuch/generator.md` («Gleichbedeutende Wörter»): vorher zählen, auf wie vielen Seiten jedes Wort steht, und kein Wort in zwei Gruppen. Wörter, die heute auf vielen Seiten stehen (zum Beispiel «Jagd» oder «Wald»), gehören nicht hinein.

## Probe mit Musterdaten

Weil die Themen ruhen, zeigt der Bau allein nichts. Darum im Arbeitsordner, ohne es zu committen: einem Kanton je Sprache die Felder `wild` und `aufgabe` mit Mustertext und einer bestehenden Quelle geben, in die Fassungen von `schweiz.json` den Block `themen.reisen` mit zwei Musterkarten und je eine Karte `wild` und `aufgabe` setzen (für Englisch die Übersetzungen dazu, damit `--check` stimmt). Bauen, testen, die drei Themenseiten, eine Kantonsseite und `/schweiz/` in jeder Sprache bei 390 und 1280 Pixeln ansehen und als Bild ablegen. Dann die Musterdaten restlos entfernen (`git checkout -- data/`), neu bauen und zeigen, dass die erzeugten Seiten Byte für Byte gleich sind wie vor dem Umbau (`git status --short` nennt nach dem Bau keine erzeugte Seite, oder `diff -rq` gegen einen Bau des alten Stands).

## Test

`tests/seiten.js` liest `FELDER` und die Themen weiterhin aus `build.py` und kommt mit ruhenden Themen zurecht: Für ein Thema ohne Daten prüft er, dass es in dieser Sprache keine Seite, keinen Link darauf und keinen Abschnitt gibt. Für ein Thema mit Daten gelten die bestehenden Prüfungen der Seiten nach Feld. Für `reisen` mit Daten: Die Seite zeigt so viele Karten wie der Block, jede mit Quelle, und `/schweiz/` verlinkt sie. Mit den Musterdaten laufen alle Prüfungen einmal durch.

## Handbuch

`handbuch/generator.md`: neuer Unterabschnitt «Ruhende Themen und Themen nur des Bundes» direkt vor `## Französisch und Italienisch`, dazu die Tabelle der Themenseiten um drei Zeilen ergänzen. `CLAUDE.md`: unter «Datenfelder Kanton» nach dem Punkt `gewerbe` je ein Punkt für `wild` und `aufgabe` (Form, wo gebaut, dass `BACKLOG.md`, Abschnitt 9, sagt, was zu belegen ist), in der Tabelle «Aufbau» die Zeile `data/schweiz.json` um `themen.reisen` und die wahlweisen Karten ergänzen. `handbuch/uebersetzungen.md`: die Überschriften und Kartentitel der neuen Abschnitte je Sprache, wo die Datei solche Listen führt.
