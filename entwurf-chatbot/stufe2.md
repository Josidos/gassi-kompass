# Stufe 2: Was ein echtes Sprachmodell bringen würde (nur auf dem Papier)

Stand 17. Dezember 2026. Nichts davon ist eingerichtet.

**Schwäche zuerst:** Ein Sprachmodell kann Sätze erfinden. Auf dieser Seite kann ein falscher Satz eine Busse kosten. Ein Modell darf darum höchstens die Frage verstehen, nie die Antwort schreiben.

## Was es besser könnte als Stufe 1

- Freie Formulierungen, Tippfehler, Mundart («Mues min Hund z Bärn a d Leine?») und Fragen mit zwei Orten. [Wahrscheinlich]
- Stufe 1 hat 41 von 41 Testfragen richtig zugeordnet. Der Gewinn liegt also bei ungewöhnlichen Fragen, nicht bei den häufigen. [Sicher, für die getesteten Fragen]

## Möglichkeiten

| Weg | Laufende Kosten | Datenschutz | Server nötig | Urteil |
|---|---|---|---|---|
| A. Modell im Browser (WebLLM, transformers.js) | CHF 0 | gut, alles bleibt im Gerät | nein | Download 300 MB bis 2 GB, am Telefon langsam, schwach auf Schweizerdeutsch. Nicht empfohlen. [Wahrscheinlich] |
| B. Bezahlte API (zum Beispiel Claude Haiku) über einen kleinen Zwischenserver | etwa 0,1 bis 0,5 Rappen je Frage, bei 1000 Fragen im Monat etwa CHF 1 bis 5 [Geschätzt] | Frage geht an den Anbieter (USA), Datenschutzerklärung nötig | ja | Gut, wenn das Modell nur Ort und Thema herausliest und Stufe 1 die Antwort zeigt. |
| C. Offenes Modell auf eigenem Server (VPS) | etwa CHF 5 bis 20 im Monat [Geschätzt] | gut, Server in der Schweiz oder EU möglich | ja, mit Wartung | Zu viel Pflege für ein Nebenprojekt. |

## Was B konkret bräuchte

1. Einen Zwischenserver, weil GitHub Pages nur statische Dateien ausliefert und der API-Schlüssel nicht in den Browser darf. Gratis-Stufen gibt es bei Cloudflare Workers, Netlify oder Vercel, jedes mit eigenem Konto. [Sicher]
2. Ein API-Konto beim Modellanbieter mit Zahlungsmittel und einer festen Ausgabengrenze. [Sicher]
3. Eine Begrenzung pro Besucher gegen Missbrauch, sonst kann ein einzelnes Skript die Kosten hochtreiben. [Sicher]
4. Eine Datenschutzerklärung, die sagt, dass Fragen an den Anbieter gehen. Die Seite hat heute keine, weil sie nichts sendet. [Sicher]
5. Einen Rückfall auf Stufe 1, wenn der Server nicht antwortet. [Sicher]

## Empfehlung

Stufe 1 veröffentlichen und erst nach einigen Wochen entscheiden. Weil die Seite nichts misst, zeigen sich Lücken nur über Rückmeldungen an kontakt@gassi-kompass.ch. Kommt Stufe 2, dann als Weg B, und das Modell liest nur Ort und Thema heraus. Die Antwort kommt weiter Wort für Wort aus den geprüften Karten. [Wahrscheinlich die beste Abwägung]
