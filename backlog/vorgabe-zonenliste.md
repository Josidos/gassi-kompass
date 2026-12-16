# Vorgabe: Hundezonen der Stadt Zürich als Liste mit Filter

Auftrag von Joss: «Karte Zürich» vom 27. November 2026, offener Punkt «Alle Flächen auch als Liste mit Filter» (`backlog/spaeter.md`, «Gassi-Karte»), freigegeben mit «komplett» am 11. Dezember 2026 (`BACKLOG.md`, Abschnitt 11, Punkt 3). Geschrieben in der Sitzung vom 16. Dezember 2026.

Anlass: Auf der Karte sind 721 der 728 Flächen nur mit Zeiger oder Finger erreichbar, mit der Tastatur nur die 7 Freilaufzonen. Wer die Karte nicht laden will oder kann, sieht heute keine Fläche.

## Was entsteht

Auf der Seite der Karte (`/zh/zuerich/karte/` und ihre Fassungen in `fr-ch`, `it-ch`, `en`), unter dem Kartenfeld, ein Abschnitt mit allen Flächen aus `data/geo/zh-zuerich.json` als Liste. Er gilt für jede Gemeinde mit Geodatei, nicht nur für Zürich: Der Baustein liest, was `lade_geo()` liefert.

- **Ohne Karte benutzbar.** Die Liste steht im HTML der Seite. Sie braucht weder das Kartenprogramm noch `zonen.json` noch Kartenbilder. Vor dem Klick auf «Karte laden» ruft die Seite weiterhin nichts Fremdes ab.
- **Ohne Skript.** Die Flächen stehen nach Art gruppiert da (Freilauf, Leinenpflicht, Hundeverbot, in den Worten und der Reihenfolge der Legende der Karte), jede Gruppe in einem `details` mit der Zahl ihrer Flächen in der Zeile. Beim Laden sind die Gruppen zu, sonst wäre die Seite am Telefon über hundert Bildschirme lang.
- **Jeder Eintrag** nennt den Namen der Fläche, ihre Art als Marke in der Farbe der Karte und die Bemerkung aus dem Datensatz (`b`), unverändert und nicht übersetzt (sie ist amtlicher Wortlaut der Stadt auf Deutsch; in den anderen Sprachen sagt ein Satz über der Liste, dass Namen und Bemerkungen aus dem Datensatz der Stadt stammen und deutsch sind). Flächen ohne Namen stehen mit einem neutralen Wort («ohne Namen») da und zählen mit. Die Leinenpflicht, die nur zu bestimmten Zeiten gilt, bleibt so unterscheidbar wie auf der Karte.
- **Mit Skript** (eigenes kleines Skript ohne Sprache, Texte als data-Attribute, kein Abruf): ein Suchfeld für den Namen (jedes Wort muss vorkommen, Akzente und Gross- und Kleinschreibung zählen nicht), Knöpfe für die Art (`aria-pressed`, ein zweiter Druck hebt die Wahl auf) und eine Statuszeile mit `role="status"` («128 von 728 Flächen»). Mit Suchwort oder gewählter Art stehen die passenden Einträge offen da, ohne beides die Gruppen wie ohne Skript. Bedienung und Aussehen wie im Quellenverzeichnis (`assets/quellen.js`, `.q-wahl`): dieselben Bausteine, keine neuen Farben.
- **Zur Karte.** Ist die Karte geladen, hat jeder Eintrag einen Knopf «Auf der Karte zeigen»: Er rückt die Karte in den Blick, zeigt die Fläche und öffnet ihre Beschriftung. Ist die Karte nicht geladen, gibt es den Knopf nicht: Die Liste löst nie selbst das Laden der Kartenbilder aus.
- **Was auf der Seite stehen muss.** Über der Liste: Stand des Datensatzes und Quelle wie bei der Karte, und der Satz, dass die Liste nur die Flächen des Datensatzes zeigt, die Regeln des Kantons zusätzlich gelten und vor Ort die Tafeln gelten.
- **Gewicht.** Die Seite der Karte darf mit der Liste höchstens 200 kB gross sein (ungepackt). Reicht das nicht, die Einträge knapper auszeichnen, nicht Flächen weglassen.
- **Suche der Website.** Die Seite der Karte bleibt aus dem Suchverzeichnis, wie bisher.

## Test

`tests/seiten.js`, bei den Tests der Karte: Die Liste führt genau so viele Einträge wie die Geodatei Flächen hat, in jeder Sprache. Die Zahlen der Gruppen ergeben zusammen alle. Die Wahl «Freilauf» zeigt genau die Freilaufflächen der Daten, der zweite Druck führt zurück. Ein Name aus den Daten als Suchwort findet seinen Eintrag, «qqqq» keinen. Vor dem Klick auf «Karte laden» kein fremder Abruf, auch nach Suche und Wahl nicht. Nach dem Laden der Karte zeigt «Auf der Karte zeigen» die Fläche an. `node tests/tippflaechen.js` misst die Seite mit geöffneter Gruppe und mit Suchwort: kein Ziel unter 40 Pixeln.

## Ansehen

Die Seite vor dem Laden der Karte mit geschlossenen Gruppen, mit Suchwort und mit gewählter Art, bei 390 und 1280 Pixeln, hell und dunkel, deutsch und eine weitere Sprache. Mit der Emulation eines iPhone 13 messen, wie lang die Seite beim Laden ist, und die Zahl ins Handbuch schreiben.

## Handbuch

`handbuch/generator.md`: neuer Punkt «Liste der Flächen» am Ende von «Karte der Hundezonen», direkt vor `## Neu einen Hund und Sprunglink`. `CLAUDE.md`, Tabelle «Aufbau»: eine neue Zeile für das Skript direkt nach der Zeile `data/geo/<kt>-<gemeinde>.json`. `DESIGN.md` unter «Karte der Hundezonen». In `backlog/spaeter.md` den Punkt «Alle Flächen auch als Liste mit Filter» als erledigt vermerken.
