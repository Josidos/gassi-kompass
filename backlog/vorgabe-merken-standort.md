# Vorgabe: Gemerkte Orte und «Standort verwenden»

Auftrag von Joss: Rückmeldung vom 28. November 2026, Punkt 5 («Standort per GPS mit der Frage: Was gilt hier, wo ich gerade stehe?», «wichtige Gemeinden als Favoriten»), freigegeben mit «komplett» am 11. Dezember 2026 (`BACKLOG.md`, Abschnitt 11, Punkt 3). Geschrieben in der Sitzung vom 16. Dezember 2026.

Zwei Teile, zwei Commits. Teil 1 muss ohne Teil 2 bestehen können: Scheitert Teil 2 an den Daten, geht Teil 1 allein online.

## Was für beide Teile gilt

- Nichts verlässt den Browser. Kein Abruf ausser Dateien unter `/assets/` der eigenen Seite. Kein Cookie, kein Konto, keine Messung.
- Ohne Skript sieht die Seite aus wie heute: Knöpfe tragen `hidden`, das Skript nimmt es weg.
- Alle Texte in `TEXTE` für `de`, `fr`, `it`, `en`. Die Skripte kennen keine Sprache, ihre Texte kommen als data-Attribute.
- Bestehende Adressen, das Aussehen und die bisherige Suche bleiben. Das Suchverzeichnis `assets/orte.json` wird beim Tippen nicht grösser als heute plus 5 %.
- Tippflächen mit Finger mindestens 44 Pixel, sichtbarer Fokus, Zustand für Bildschirmleser (`aria-pressed`, `role="status"`).
- «Über diese Seite» sagt in jeder Sprache in zwei Sätzen: Gemerkte Orte speichert nur dein Browser auf deinem Gerät, und der Standort wird nur im Browser mit dem Ortsverzeichnis verglichen. Beides sendet die Seite nirgends hin.

## Teil 1: Gemerkte Orte

- **Knopf.** Jede Kantons- und jede Gemeindeseite hat im Kopf des Inhalts, nahe beim Titel, einen Knopf «Ort merken» (gedrückt: «Gemerkt»). Französisch «Mémoriser ce lieu» / «Mémorisé», italienisch «Salva questo luogo» / «Salvato», englisch «Save this place» / «Saved». Kein Stern ohne Text. Nicht auf Themenseiten, Bund, Karte, Quellen, Startseite.
- **Speicher.** `localStorage`, ein einziger Schlüssel `gk-orte`: eine JSON-Liste von Kennungen ohne Sprache (`zh`, `be/lyss`), zuletzt gemerkt zuerst, höchstens 12 (der älteste fällt weg). Jeder Zugriff in `try/catch`. Lässt sich nicht speichern (privates Fenster, gesperrter Speicher), bleibt der Knopf versteckt. Unlesbarer Inhalt zählt als leer.
- **Startseite jeder Sprache.** Direkt unter dem Suchfeld und seinen Treffern erscheint der Abschnitt «Meine Orte» («Mes lieux», «I miei luoghi», «My places»), nur wenn mindestens ein Ort gemerkt ist. Je Ort ein Link auf die Seite in der Sprache der Startseite, mit dem Namen wie im Kantonsraster und im Gemeindeverzeichnis. Gibt es die Seite in dieser Sprache nicht, führt der Link auf eine Fassung, die es gibt, und nennt die Sprache, so wie es die Suche tut. Neben jedem Ort ein Knopf «Entfernen» mit dem Namen des Orts im `aria-label`. Eine Kennung, zu der es keine Seite mehr gibt, zeigt die Liste nicht.
- **Woher die Namen.** Aus dem, was die Startseite schon lädt oder trägt. Kein zweites grosses Verzeichnis. Wenn nötig eine kleine Liste aller Seiten mit Kennung und Namen je Sprache, erzeugt von `build.py`.
- **Fehlerseite.** `404.html` bleibt, wie sie ist.

## Teil 2: «Standort verwenden»

- **Daten.** Die aktuelle Ausgabe des Amtlichen Ortschaftenverzeichnisses liegt auf dem Zweig `ortsdaten` (Action `orte.yml`, `tools/orte_holen.py`): `git fetch origin ortsdaten`, dann `git show FETCH_HEAD:ortsdaten/uebersicht.txt` und die CSV-Dateien dort. `tools/orte.py` liest sie neu ein und schreibt zu jedem Ort die Koordinaten mit (WGS84, Breite und Länge auf vier Stellen nach dem Komma; liefert swisstopo nur LV95, rechnet `tools/orte.py` mit den Näherungsformeln von swisstopo um und nennt das im Kopf der Datei). `data/orte.json` nennt den Stand der Ausgabe.
- **Neue Ausgabe, alte Seiten.** Vor dem Ersetzen vergleichen: Jede `bfs` einer bestehenden Gemeindedatei muss es im neuen Verzeichnis geben, mit demselben Kanton. Fehlt eine: Die Datei nur dann anpassen, wenn das neue Verzeichnis im selben Kanton genau eine Gemeinde mit demselben Namen führt, sonst die Datei nicht anfassen und den Fall im Bericht nennen. `KANTONSWECHSEL` in `tools/orte.py` leeren, wenn die Ausgabe Moutier schon beim Kanton Jura führt. Im Bericht: Zahl der Gemeinden und Orte alt und neu, jede betroffene Seite. `handbuch/generator.md` («Ortssuche») und `backlog/spaeter.md` (Ortsverzeichnis) nachführen.
- **Eigene Datei für Koordinaten.** `build.py` schreibt die Koordinaten in eine eigene erzeugte Datei (zum Beispiel `assets/orte-koord.json`), die erst nach dem Druck auf den Knopf lädt.
- **Knopf.** Auf jeder Startseite beim Suchfeld: «Standort verwenden» («Utiliser ma position», «Usa la mia posizione», «Use my location»). Nur wenn der Browser den Standort kennt (`navigator.geolocation`). Daneben oder darunter der Satz: «Dein Standort bleibt in deinem Browser.»
- **Ergebnis.** `getCurrentPosition` mit `enableHighAccuracy: false`, `timeout` 10 Sekunden, `maximumAge` 5 Minuten. Die Seite zeigt unter der Überschrift «In deiner Nähe» die fünf nächsten Orte aus fünf verschiedenen Gemeinden, jeden wie einen Treffer der Ortssuche (dieselbe Darstellung, dasselbe Ziel: Gemeindeseite, sonst Kanton mit Hinweis), dazu die Entfernung («rund 0,4 km», eine Stelle nach dem Komma, ab 10 km ohne). Darüber steht: «Die nächsten Orte zu deinem Standort. Der Standort ist ungefähr: Es gilt die Gemeinde, in der du stehst.» Die Seite behauptet nie, in welcher Gemeinde jemand steht.
- **Fälle.** Nächster Ort weiter als 15 km: «Dein Standort liegt ausserhalb der Schweiz oder ist zu ungenau. Tippe deinen Ort ein.» Freigabe verweigert: «Der Standort ist nicht freigegeben. Tippe deinen Ort ein.» Zeitüberschreitung oder Fehler: «Der Standort liess sich nicht bestimmen. Tippe deinen Ort ein.» Jeder Satz in der Statuszeile der Suche.
- **Entfernung.** Im Browser gerechnet, Näherung über Breite und Länge genügt (Unterschied der Breite mal 111,2 km, Unterschied der Länge mal 111,2 km mal Kosinus der Breite).

## Test

`tests/seiten.js`, mit Playwright:

- Auf `/be/lyss/` «Ort merken» drücken: Die Startseite zeigt «Meine Orte» mit einem Link auf `/be/lyss/`, nach dem Neuladen noch immer, nach «Entfernen» nicht mehr. Auf `/fr-ch/` führt derselbe Ort auf `/fr-ch/be/lyss/`. Ohne gemerkten Ort gibt es den Abschnitt nicht.
- Mit freigegebenem Standort in Lyss (47.074, 7.306) nennt «In deiner Nähe» zuerst einen Treffer auf `/be/lyss/`. Mit Standort Paris kommt der Satz zum Ausland. Mit verweigerter Freigabe kommt der Satz dazu. In keinem Fall ein fremder Abruf, und die Koordinatendatei lädt erst nach dem Druck auf den Knopf.
- `node tests/tippflaechen.js`: kein Ziel unter 40 Pixeln, auch die neuen Knöpfe und der Abschnitt «Meine Orte» (Zustand mit gemerktem Ort messen).

## Ansehen

Startseite mit zwei gemerkten Orten und Startseite nach «Standort verwenden» bei 390 und 1280 Pixeln, hell und dunkel. Eine Gemeindeseite und eine Kantonsseite mit dem Knopf, bei 390 Pixeln. Der Knopf darf den Titel nicht verdrängen und die Antwort der Seite nicht nach unten schieben.

## Handbuch

`handbuch/generator.md`: neuer Abschnitt «Gemerkte Orte und Standort» direkt vor `## Themenseiten`. `CLAUDE.md`, Tabelle «Aufbau»: eine neue Zeile für die neuen Skripte und Dateien direkt nach der Zeile `tests/seiten.js`, dazu `tools/orte_holen.py` und `orte.yml`; die erzeugte Koordinatendatei in die Liste «Erzeugte Dateien nie von Hand ändern». `DESIGN.md`: die neuen Bausteine. Qualitätsregel 8 bleibt, wie sie ist: Gemerkte Orte sind kein Cookie und keine Messung.
