# Vorgabe: Rasse nachschlagen auf der Themenseite «Rasselisten und Hundeverbote»

Auftrag: Idee «Rassen-Check» aus `backlog/spaeter.md` («Ideen für später»), freigegeben mit «komplett» am 11. Dezember 2026 (`BACKLOG.md`, Abschnitt 11, Punkt 3) und dem Auftrag von Joss vom 16. Dezember 2026, bei den Funktionen Tempo zu machen. Geschrieben in der Sitzung vom 16. Dezember 2026.

## Wozu

Wer einen Hund einer bestimmten Rasse hat oder anschaffen will, muss heute 13 Kantonsseiten öffnen, um zu sehen, wo die Rasse auf einer Liste steht. Neu gibt es auf `/thema/rassen/` (und ihren Fassungen in `fr`, `it`, `en`) ein Feld «Rasse nachschlagen»: Name eintippen, und die Seite zeigt, in welchen Kantonen ein passender Eintrag auf der Liste oder im Text der Karte «Rassen» steht.

## Der wichtigste Satz dieser Vorgabe

Die Suche bringt **keine einzige neue Angabe** auf die Seite. Sie zeigt nur, was in den Kantonsdateien schon steht, wörtlich. Sie sagt nie «erlaubt», «nicht betroffen», «keine Einschränkung» oder etwas Gleichbedeutendes, auch nicht, wenn sie nichts findet. Ein falsches «erlaubt» kann jemanden den Hund kosten.

## Daten

Keine neuen Datenfelder, keine Änderung an einer Datei unter `data/`. Quelle ist je Kanton der Sprache die Karte «Rassen» (`karten[4]`, Anker `rassen`):

- Durchsucht werden nur Kantone, deren Karte `"ton": "must"` hat (Liste mit Bewilligung oder Verbot). Durchsucht wird `text` und, wenn es `mehr` gibt, jeder Eintrag von `mehr.punkte`.
- Kantone mit `ton` `none` oder `note` werden nie durchsucht (ihr Text kann Rassen in einem verneinten Satz nennen). Sie stehen in einer festen Zeile unter den Treffern, siehe unten.
- Der Generator legt die Daten als JSON in die Seite (ein `<script type="application/json">` oder data-Attribute), je Kanton: Kennung, Name, Adresse der Kantonsseite mit `#rassen` in der Sprache der Seite (oder der Fassung, auf die die Themenseite heute schon verlinkt), `marke`, `wert`, `text`, `punkte`. Text nur escapet einsetzen, im Skript nur mit `textContent`. Kein Abruf, nichts Fremdes.

## Suche

- Skript `assets/rassen.js`, kennt keine Sprache, Texte als data-Attribute aus `build.py` (wie `suche.js`, `zonenliste.js`).
- Normieren wie `such_norm()` (Kleinbuchstaben, Akzente weg, Satzzeichen weg). Ein Eintrag passt, wenn jedes Wort der Eingabe Anfang eines Worts im Eintrag ist, **oder** wenn die Eingabe ohne Leerzeichen in dem Eintrag ohne Leerzeichen vorkommt («pitbull» findet «Pit Bull Terrier», «bullterrier» findet «Bull Terrier»). Mindestens 3 Zeichen.
- Gleichbedeutende Namen: eine kleine Tabelle in `build.py` (`RASSEN_NAMEN`), je Gruppe gleichwertige Schreibweisen über alle Sprachen, zum Beispiel `["amstaff", "am staff", "american staffordshire terrier"]`, `["pitbull", "pit bull", "american pit bull terrier", "american pitbull"]`, `["dogo argentino", "argentinische dogge", "dogue argentin"]`, `["staffie", "staffy", "staffordshire bull terrier"]`. Nur Schreibweisen derselben Rasse, die in den Daten oder im Sprachgebrauch vorkommen. Vorher in allen vier Sprachen die Einträge aller Listen ausgeben und ansehen. Die Tabelle erweitert die Eingabe, sie ändert keinen Eintrag.
- Treffer in `mehr.punkte`: Der Eintrag wird wörtlich gezeigt. Treffer nur im `text`: Der Satz, der den Namen enthält, wird wörtlich gezeigt (Sätze an «. » trennen, Abkürzungen mit Punkt beachten: Im Zweifel den ganzen `text` zeigen).
- Die Suche vergleicht Namen, sie beurteilt keinen Hund. Das steht als fester Satz unter dem Feld, siehe «Texte».

## Darstellung

Abschnitt «Rasse nachschlagen» auf der Themenseite `rassen`, nach der Einleitung und vor dem Vergleich der Kantone. Vorhandene Bausteine und Farben (`DESIGN.md`), wie das Suchfeld der Zonenliste. Am Telefon zuerst prüfen.

- Feld mit Beschriftung, darunter die Statuszeile (`aria-live="polite"`), darunter die Treffer.
- Je Kanton mit Treffer eine Zeile oder Tafel: Name des Kantons als Link auf die Kantonsseite (`#rassen`), die `marke` der Karte als Marke im Ton der Karte, `wert`, darunter die passenden Einträge wörtlich. Reihenfolge der Kantone wie in der Vergleichstabelle der Seite.
- Unter den Treffern, immer wenn gesucht wurde:
  1. Kantone mit `ton: must`, in denen nichts passt: «Auf der Liste dieser Kantone steht kein Eintrag mit diesem Namen: …» mit Links. Dazu der Satz, dass mehrere Kantone auch Mischlinge und Rassetypen erfassen und die Kantonsseite massgebend ist.
  2. Kantone ohne Liste: «Diese Kantone führen keine Rasseliste. Sie ordnen Massnahmen im Einzelfall an oder überlassen es den Gemeinden: …» nur wenn das für jeden dieser Kantone aus `wert` hervorgeht. Sicherer und darum verlangt: je Kanton den `wert` der Karte wörtlich zeigen («Bern: keine Einschränkungen», «Zug: Reglement der Gemeinde»), ohne eigenen zusammenfassenden Satz.
- Findet die Suche in keinem Kanton etwas: Statuszeile «Kein Eintrag mit «…» auf den durchsuchten Listen.» und darunter derselbe Block 1 und 2. Nie ein Satz, der wie eine Entwarnung klingt.
- Ohne JavaScript: Der Abschnitt zeigt statt des Felds einen Satz mit Link zum Vergleich der Kantone darunter (`<noscript>`), das Feld selbst ist ohne Skript versteckt.
- Leeres Feld: nur die Beschriftung, der Hinweis und zwei, drei Beispiele als Text («z. B. Rottweiler, Pitbull, Dobermann»: nur Namen, die in den Daten der Sprache vorkommen, der Generator prüft das).

## Texte

Alles in `TEXTE` für `de`, `fr`, `it`, `en` unter `themen.rassen` oder einem eigenen Schlüssel `rassensuche`. Sinngemäss:

- Überschrift: «Rasse nachschlagen».
- Beschriftung: «Name der Rasse».
- Hinweis unter dem Feld: «Die Suche vergleicht deinen Suchbegriff mit den Listen und Texten der Kantone. Sie beurteilt keinen Hund: Ob ein Hund als Mischling oder wegen seines Typs unter eine Regel fällt, steht auf der Seite des Kantons.»
- Status mit Treffern: «{n} Kantone mit einem passenden Eintrag» (Einzahl und Mehrzahl getrennt).
- Status ohne Treffer und die zwei Blöcke, siehe oben.
- Die festen Texte behaupten keine Regel.

## Test

`tests/seiten.js`, Erwartungen aus den Daten gerechnet, nichts fest verdrahtet ausser der Eingabe:

- `/thema/rassen/`: Eingabe «rottweiler» zeigt genau die Kantone, deren Karte (ton must) «rottweiler» in `text` oder `mehr.punkte` enthält (aus den Daten der Sprache berechnen), jeder mit Link auf seine Kantonsseite, und kein Kanton mit `ton` `none` oder `note` steht unter den Treffern.
- Eingabe «pitbull» findet auch Einträge «Pit Bull …».
- Eingabe «xyzxyz» zeigt den Satz ohne Treffer und beide Blöcke.
- Kein fremder Abruf, keine Meldung der Konsole. Dasselbe einmal auf `/fr-ch/thema/rassen/` mit einer Eingabe, die dort vorkommt.
- `tests/tippflaechen.js`: Zustand `/thema/rassen/|rasse:rottweiler` in `MUSTER`.

## Handbuch

`handbuch/generator.md`: neuer Abschnitt «Rasse nachschlagen» nach «Zwei Kantone vergleichen», mit dem wichtigsten Satz oben. `CLAUDE.md`: Zeile `assets/rassen.js` in «Aufbau». `DESIGN.md` nur, wenn ein Baustein dazukommt.

## Abgabe

Eigener Klon, Zweig `umbau-rassensuche`, Commits nur mit Quelldateien (nie erzeugte Seiten), Regeln in der Datei `bau-regeln.md` des Auftrags. Bilder bei 390 und 1280 Pixeln, hell und dunkel, je mit einem Treffer und ohne Treffer. Bericht: was gebaut ist, die Tabelle `RASSEN_NAMEN`, jede Abweichung von dieser Vorgabe, und jede Stelle, an der die Daten eine Rasse in zwei Schreibweisen führen, die die Suche nicht zusammenbringt.
