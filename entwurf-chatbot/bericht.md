# Bericht an Joss: Chatbot «Frage stellen», Stufe 1

Du kannst jetzt entscheiden, ob «Frage stellen» live geht. Die Seite liegt fertig auf dem Branch `claude/gassi-chatbot-95fe5a`, nichts ist veröffentlicht.

**Schwäche zuerst:** Der Bot versteht nur Fragen mit einem Ort und einem Stichwort aus seiner Liste. Quartiere wie «Oerlikon» kennt er nicht, und zu Themen ohne geprüfte Angabe sagt er «keine Angabe». Er erfindet nichts, er kann aber auch nichts, was nicht auf den Seiten steht. [Sicher]

## Was funktioniert

- Adresse nach der Freigabe: gassi-kompass.ch/frage/ (dazu /fr-ch/frage/, /it-ch/frage/, /en/frage/).
- Frage tippen oder sprechen, zum Beispiel «Muss mein Hund in Worben an die Leine?». Die Antwort zeigt die passende Karte Wort für Wort, mit Link zur Seite und zur amtlichen Quelle.
- Kosten CHF 0, kein Server, kein Konto, kein Sprachmodell. Die Frage verlässt den Browser nicht. [Sicher]
- Mikrofon nur nach Klick und Hinweis, dass Chrome die Aufnahme an Google schickt. [Sicher]
- Test: 41 von 41 Beispielfragen in vier Sprachen richtig, keine fremden Abrufe, keine Skriptfehler. Liste: `entwurf-chatbot/ergebnis.md`, Bilder: `entwurf-chatbot/bilder/`.

## Was du entscheiden musst

1. **Live schalten?** Empfehlung: ja. Antwort «Frage live».
2. **Wo verlinken?** Heute verlinkt keine Seite /frage/. Empfehlung: ein Link unter dem Suchfeld der Startseite und einer im Fuss jeder Seite. Antwort «Link Start und Fuss».
3. **Stufe 2 mit echtem Sprachmodell?** Empfehlung: jetzt nicht. Kostet ein neues Konto, einen Zwischenserver und eine Datenschutzerklärung, bringt nur bei ungewöhnlichen Fragen etwas. Begründung: `entwurf-chatbot/stufe2.md`. Antwort «Stufe 2 nein».

## Vermerk OmniRoute

Die Anweisung, Textarbeit an OmniRoute zu geben, kam erst, als alle Texte schon fertig waren. Ein Gegenlesen über OmniRoute hat der Auto-Modus gesperrt («Unsanctioned Communication»). Die fr/it/en-Texte stammen darum von Claude und sind im Browser-Test geprüft.

## Stand

Schritt 5 von 5 fertig: gebaut, getestet, Handbuch nachgeführt, Commit auf dem Branch.

Nächster Schritt (1 Minute): Antworte mit «Frage live» oder «Frage nein».
