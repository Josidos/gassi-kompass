# Vorgabe: Zwei Kantone vergleichen

Aus `backlog/spaeter.md`, «Ideen für später»: «Kantone direkt vergleichen: zwei Kantone wählen und nur die Unterschiede sehen (für den Umzug).» Alle Kantone sind erfasst, damit ist der Punkt an der Reihe. Entscheid von Claude nach «Strategie» im Handbuch, Auftrag von Joss vom 16. Dezember 2026, mehr Funktionen zu bauen. Geschrieben in der Sitzung vom 16. Dezember 2026.

Keine neuen Angaben: Die Seite zeigt nur, was in `karten`, `vergleich` und `wald` der Kantonsdateien steht.

## Was entsteht

Eine Seite je Sprache: `/vergleich/`, `/fr-ch/vergleich/`, `/it-ch/vergleich/`, `/en/vergleich/`. `vergleich` kommt in `RESERVIERT`. In der Sitemap, mit Sprachwahl und `hreflang`, Reiter «Vergleich» («Comparer», «Confronto», «Compare»).

- **Titel.** «Zwei Kantone vergleichen: Hunderegeln nebeneinander», Beschreibung für den Umzug mit Hund. Entsprechend in den anderen Sprachen.
- **Wahl.** Zwei Auswahlfelder mit sichtbarer Beschriftung («Kanton», «Vergleichen mit»), darin die Kantone, die es in der Sprache der Seite gibt, nach Namen in dieser Sprache.
- **Ergebnis.** Sieben Zeilen in fester Reihenfolge: Leine im Wald, Haftpflicht, Kurs, Anmeldung, Hundesteuer, Rassen, Unterwegs. Je Zeile und Kanton: die Marke in ihrem Ton, der Kurztext aus `vergleich` unverändert (für «Unterwegs» der `wert` der Karte, für den Wald Marke und Ton aus `wald_karte()`) und ein Link «Einzelheiten und Quellen» auf den Anker der Kantonsseite in derselben Sprache (`KARTEN_ANKER`, `#wald`). Am Bildschirm drei Spalten (Thema, Kanton A, Kanton B), am Telefon je Thema ein Block mit beiden Kantonen untereinander. Die Bausteine und Farben der Themenseiten, keine neuen.
- **Unterschied ehrlich.** Eine Zeile bekommt den Vermerk «unterschiedlich geregelt» nur, wenn sich die Daten unterscheiden, die der Generator sicher vergleichen kann: bei Haftpflicht, Kurs und Rassen der `ton`, beim Wald `saison`, `ganzjaehrig`, `von` und `bis`. Bei Anmeldung, Hundesteuer und Unterwegs gibt es keinen Vermerk. Die Seite schreibt nie «gleich»: Zwei gleiche Marken können verschiedene Einzelheiten haben. Ein Satz unter dem Ergebnis sagt das, und dass Gemeinden zusätzliche Regeln haben können (mit Link zur Suche).
- **Adresse zum Teilen.** `/vergleich/#zh-be` wählt beide Kantone vor, `/vergleich/#zh` nur den ersten. Eine Wahl schreibt die Adresse nach (`history.replaceState`), ohne die Seite neu zu laden.
- **Ohne Skript.** Die Auswahlfelder sind versteckt. Die Seite zeigt dann Titel, Einleitung und die Liste der Themenseiten («Alle Kantone je Thema im Vergleich»).
- **Daten.** Von `build.py` in die Seite geschrieben oder als eine kleine erzeugte Datei je Sprache unter `/assets/`. Kein fremder Abruf. Das Skript kennt keine Sprache.
- **Verweise.** Jede Kantonsseite verlinkt die Seite mit ihrem Kanton vorgewählt («Mit einem anderen Kanton vergleichen», beim Kasten zum Umzug, hat der Kanton keinen, bei der Liste der Themen). Die Startseite führt die Seite bei den Themen auf. Im Suchverzeichnis steht sie wie das Quellenverzeichnis nur mit Titel und Einleitung.
- **Übersetzte Kantone.** Der Hinweis zur Übersetzung folgt den bestehenden Regeln (`hinweis_seite()` auf Englisch).
- **Druck.** Der gewählte Vergleich druckt sauber, die Auswahlfelder fallen weg, die Namen der beiden Kantone stehen als Überschrift da.

## Test

`tests/seiten.js`: Die Seite gibt es in jeder Sprache mit Startseite. `#zh-be` zeigt sieben Zeilen, jede mit zwei Kurztexten, die Wort für Wort in den Daten der beiden Kantone stehen, und zwei Links auf Anker, die es auf den Kantonsseiten gibt. Der Vermerk steht genau bei den Zeilen, bei denen sich `ton` oder die Daten zum Wald unterscheiden (aus den Daten nachgerechnet, für zwei Paare). Zweimal derselbe Kanton zeigt einen Hinweis statt eines Vergleichs. Ohne Wahl kein Ergebnis. Kein fremder Abruf, kein seitliches Überlaufen bei 390 Pixeln. Jede Kantonsseite verlinkt `/vergleich/#<kt>` in ihrer Sprache. `node tests/tippflaechen.js` misst die Seite mit gewähltem Paar.

## Ansehen

`/vergleich/#zh-be`, `/fr-ch/vergleich/#vd-ge`, `/it-ch/vergleich/#ti-gr` und die Seite ohne Wahl, bei 390 und 1280 Pixeln, hell und dunkel.

## Handbuch

`handbuch/generator.md`: neuer Abschnitt «Zwei Kantone vergleichen» direkt vor `## Druckansicht`. `CLAUDE.md`, Tabelle «Aufbau»: eine neue Zeile für Skript und Seite direkt nach der Zeile `tools/staffel/`, und `vergleich/` in die Liste «Erzeugte Dateien nie von Hand ändern». `DESIGN.md`: der Baustein. In `backlog/spaeter.md` den Punkt als erledigt vermerken.
