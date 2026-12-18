Neue Seite «Frage stellen» (`/frage/`, dazu `/fr-ch/frage/`, `/it-ch/frage/`, `/en/frage/`): Besucherinnen und Besucher tippen oder sprechen eine Frage, die Antwort zeigt die passende geprüfte Karte Wort für Wort, mit Link zur Seite und zur amtlichen Quelle.

- Kein Sprachmodell, kein Server, CHF 0. Die Frage verlässt den Browser nicht. Abgerufen werden nur `/assets/orte.json` und `/assets/frage-<Sprache>.json`.
- Mikrofon nur nach Klick und Hinweis, dass Chrome die Aufnahme an Google schickt.
- Links: Startseiten unter dem Suchfeld, Fuss jeder Seite.
- Test: 50 von 50 Beispielfragen in vier Sprachen (`entwurf-chatbot/ergebnis.md`), `tests/seiten.js` (1537 Seiten) und `tests/tippflaechen.js` fehlerfrei. Unabhängiger Prüfer: 9 Funde, alle behoben.
- Stufe 2 (echtes Sprachmodell) nur bewertet, nicht eingerichtet: `entwurf-chatbot/stufe2.md`.
- Handbuch: Abschnitt «Frage stellen» in `handbuch/generator.md`, Zeile in `CLAUDE.md`.

Zusammenführen = veröffentlichen. Hat `main` inzwischen neue Gemeinden, nach dem Zusammenführen `python build.py` laufen lassen, damit die Karten der neuen Gemeinden im Verzeichnis stehen (Konflikte in erzeugten Dateien nie von Hand lösen).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
