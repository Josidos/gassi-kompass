# Bericht an Joss: Chatbot «Frage stellen», Stufe 1

Live geht «Frage stellen», sobald du den Pull Request öffnest und zusammenführst: https://github.com/Josidos/gassi-kompass/pull/new/claude/gassi-chatbot-95fe5a . Bis dahin ist nichts veröffentlicht. Titel und Text für den Pull Request stehen in `entwurf-chatbot/pull-request.md`.

**Schwäche zuerst:** Der Bot versteht nur Fragen mit einem Ort und einem Stichwort aus seiner Liste. Quartiere wie «Oerlikon» kennt er nicht, und zu Themen ohne geprüfte Angabe sagt er «keine Angabe». Er erfindet nichts, er kann aber auch nichts, was nicht auf den Seiten steht. [Sicher]

## Was funktioniert

- Adresse nach dem Zusammenführen: gassi-kompass.ch/frage/ (dazu /fr-ch/frage/, /it-ch/frage/, /en/frage/).
- Links: auf jeder Startseite direkt unter dem Suchfeld («Lieber eine Frage stellen») und im Fuss jeder Seite («Frage stellen»).
- Frage tippen oder sprechen, zum Beispiel «Muss mein Hund in Worben an die Leine?». Die Antwort zeigt die passende Karte Wort für Wort, mit Link zur Seite und zur amtlichen Quelle.
- Kosten CHF 0, kein Server, kein Konto, kein Sprachmodell. Die Frage verlässt den Browser nicht. Das Mikrofon nimmt erst nach Klick und Hinweis auf, dass Chrome die Aufnahme an Google schickt. [Sicher]
- Test: 50 von 50 Beispielfragen in vier Sprachen richtig, keine fremden Abrufe, keine Skriptfehler. Liste: `entwurf-chatbot/ergebnis.md`, Bilder: `entwurf-chatbot/bilder/`.

## Prüfung

Ein unabhängiger Prüfer hat den Code gelesen und 9 Punkte gefunden, keinen zu Sicherheit oder Datenschutz. Alle 9 sind behoben, zum Beispiel: Jahreszahlen wie «2025» galten als Postleitzahl, «im Zug» als Gemeinde Zug, und bei «Wald» fehlte die Leinenregel der Gemeinde.

## Entscheide (dein Wort «das was am sinnvollsten ist»)

1. Live: ja, über den Pull Request. Zusammenführen = veröffentlichen.
2. Links: Startseite unter der Suche und Fuss jeder Seite.
3. Stufe 2 mit Sprachmodell: jetzt nicht. Begründung: `entwurf-chatbot/stufe2.md`.

## Vermerk OmniRoute

Die Anweisung, Textarbeit an OmniRoute zu geben, kam erst, als alle Texte schon fertig waren. Ein Gegenlesen über OmniRoute hat der Auto-Modus gesperrt («Unsanctioned Communication»). Die fr/it/en-Texte stammen darum von Claude und sind im Browser-Test geprüft.

## Stand

Schritt 5 von 5 fertig: gebaut, getestet, geprüft, Handbuch nachgeführt, Branch gepusht. Den Pull Request konnte Claude nicht selbst öffnen, weil das Werkzeug `gh` hier fehlt.

Nächster Schritt (2 Minuten): Link oben öffnen, «Create pull request», dann «Merge».
