# Gassi-Karte der Schweiz: Entwurf vom 17. Dezember 2026

Zweig `claude/gassi-karte-4d30c3`, nicht veröffentlicht. Lokal ansehen: `python -m http.server 8765` im Worktree, dann http://127.0.0.1:8765/karte/

## Was geht

- `/karte/` in vier Sprachen (`/fr-ch/karte/`, `/it-ch/karte/`, `/en/karte/`), Kachel auf jeder Startseite.
- Vor dem Klick lädt die Seite nichts Fremdes. Zwei Knöpfe: «Karte laden» und «Karte an meinem Standort laden».
- Kartenhintergrund wählbar: Luftbild (SWISSIMAGE, Vorgabe), grau oder farbig (Landeskarte).
- Ebenen zum Ein- und Ausschalten: Wald, Gemeindegrenzen, Wildruhezonen, Jagdbanngebiete, Vogelreservate.
- Ortssuche nach Name oder Postleitzahl (alle 2112 Gemeinden, 5699 Orte).
- Unter der Karte (am Desktop daneben) steht, was am Kreuz in der Kartenmitte gilt: Regeln der Gemeinde (293 Gemeinden mit Seite), Leine im Wald mit Tagesstatus, Orte mit Leine oder Verbot im Kanton, Wild und Schutzgebiete des Kantons, Regel des Bundes für Jagdbanngebiete und Vogelreservate. Mit Links auf Gemeinde- und Kantonsseite.
- Standort nur nach Klick, bleibt im Browser.
- Hinweis zuoberst: Die Karte fasst amtliche Regeln zusammen, vor Ort gelten die Tafeln.

## Was fehlt

1. Ob das Kreuz in einer Wildruhezone oder einem Jagdbanngebiet liegt, sagt die Seite nicht in Worten, nur die Karte zeigt es. Dafür müsste der Punkt an geo.admin.ch gesendet werden (siehe Entscheid 2).
2. Die Gemeinde ist der nächste Ort, nicht die Gemeinde nach Grenze. Nahe einer Grenze kann das falsch sein. Die Seite sagt das so.
3. Kantonale Naturschutzgebiete und Hundeverbote als Flächen gibt es nur für die Stadt Zürich. Ein amtlicher Datensatz für die ganze Schweiz existiert nicht.
4. Die Lizenz der BAFU-Ebenen ist nicht gelesen: opendata.swiss antwortet mit 403, dort habe ich gestoppt. Geo.admin nennt «BAFU» und «Kt. [BAFU]» als Nachweis.
5. Test auf einem echten Telefon steht aus.

## Entscheide für Joss

1. **Freigabe Karte**: Die Seite lädt nach dem Klick Kartenbilder von geo.admin.ch, wie die Zürcher Karte. Qualitätsregel 8 verlangt dafür eine Freigabe. Empfehlung: Ja.
2. **Punkt an geo.admin.ch senden?** Dann könnte die Seite sagen «Du stehst in der Wildruhezone X» und die Gemeinde nach Grenze bestimmen. Der Server erfährt dabei den Punkt (beim Kartenbild erfährt er ohnehin den Ausschnitt). Empfehlung: Nein für den Start.
3. **Veröffentlichen** nach Durchsicht. Empfehlung: Ja, nach Blick auf die Bilder in diesem Ordner.

## Datenquellen und Nutzungsbedingungen

| Daten | Herkunft | Bedingung | Quellenangabe auf der Seite |
|---|---|---|---|
| Grundkarte (Landeskarte grau, swissTLM grau) | swisstopo, wmts.geo.admin.ch | Frei, auch kommerziell, Quellenangabe Pflicht (swisstopo, Nutzungsbedingungen kostenlose Geodaten, Version 1.3.2021). Ohne Konto und Schlüssel. Fair Use: Webanwendungen bis im Schnitt 20'000 Nutzer pro Tag, bei übermässiger Nutzung kann der Zugang eingeschränkt werden (geo.admin.ch/terms-of-use, Stand 01.01.2025). | «© swisstopo» im Kartenbild und unter der Karte |
| Luftbild (`ch.swisstopo.swissimage`), farbige Landeskarte (`ch.swisstopo.pixelkarte-farbe`, `ch.swisstopo.swisstlm3d-karte-farbe`) | swisstopo | wie oben | © swisstopo |
| Wald (`ch.swisstopo.swisstlm3d-wald`) | swisstopo | wie oben | © swisstopo |
| Gemeindegrenzen (`ch.swisstopo.swissboundaries3d-gemeinde-flaeche.fill`) | swisstopo | wie oben | © swisstopo |
| Wildruhezonen (`ch.bafu.wrz-wildruhezonen_portal`) | BAFU und Kantone, Datenstand 10.11.2026 | Über geo.admin.ch frei abrufbar. Lizenz auf opendata.swiss nicht gelesen (403). Legende des BAFU: Datensatz hat Lücken, rechtsverbindliche und empfohlene Zonen. | «BAFU und Kantone», Link auf die Legende |
| Eidg. Jagdbanngebiete (`ch.bafu.bundesinventare-jagdbanngebiete`) | BAFU | wie Wildruhezonen | BAFU |
| Wasser- und Zugvogelreservate (`ch.bafu.bundesinventare-vogelreservate`) | BAFU | wie Wildruhezonen | BAFU |
| Orte, Postleitzahlen, Koordinaten | swisstopo, Amtliches Ortschaftenverzeichnis (schon im Repository) | frei, Quellenangabe | auf «Über diese Seite» |
| Regeln von Bund, Kantonen, Gemeinden | eigene Daten unter `data/`, jede Angabe mit amtlicher Quelle | | Links auf die Seiten mit den Quellen |

Nicht verwendet: OpenStreetMap-Kacheln (Policy), Pro-Natura-Ebene auf geo.admin.ch (kein Amt), kostenpflichtige Dienste.

## Bilder

`handy-*.png` (iPhone 13) und `desktop-*.png` (1280 Pixel), je mit einem Bild der Regeln. Echte Kartenbilder von geo.admin.ch.

## Hinweis zur Arbeitsteilung

Die Texte in Französisch, Italienisch und Englisch hat Claude selbst geschrieben. Die Anweisung, Textarbeit an OmniRoute zu geben, kam erst danach. Die Texte wurden darum nicht nochmals an OmniRoute gegeben.

## Amtliche Hunde-Spazierwege (Suche vom 18. Dezember 2026, Unteragent, noch nicht selbst geprüft)

Ergebnis: Grosse Städte veröffentlichen keine Hunderouten, nur Regeln und Freilaufzonen. Belegbare Treffer, vor dem Verlinken selbst abzurufen:

1. Allschwil (BL): Seite «Hundespazierwege» mit Karte (PDF), Wege im Wald mit roten Ringen markiert. https://www.allschwil.ch/de/verwaltung/dienstleistungen/detail/detail.php?i=268
2. Stadt Genf: Hundefreilauf entlang Arve und Rhône, sentier des Falaises (Seiten von 2022). https://www.geneve.ch/espace-liberte-chiens-sentier-falaises-non-cloture
3. Onex (GE): «Promener son chien», Wald am Rhône ohne Leine ausser 1. April bis 15. Juli. https://www.onex.ch/mes-loisirs/nature/promenades-parcours-didactiques/promener-son-chien-646
4. Arlesheim (BL): Hundekarte 2025 (PDF, Legende noch zu lesen).
5. Binningen und Allschwil: Waldkarte mit Hundefreilaufwegen, Stand 2009 (zu alt ohne Nachprüfung).

Gesucht und nichts gefunden: Zürich, Bern, Basel, Winterthur, St. Gallen, Luzern, Lausanne, Lugano und 20 weitere Städte.

## Gassi-Planer (Stand 18. Dezember 2026)

Was geht (lokal mit der Probe Bern, Lyss, Biel geprüft):

- Rundgang mit Länge 1 bis 15 km oder Weg zu einem Ziel, Wünsche Wald, Parks, Wasser und flach.
- Rechnung im Browser in rund 0,25 Sekunden. Beispiel Lyss, 5 km mit Wald gewünscht: 5,6 km, 38 Höhenmeter, 23 % im Wald.
- «Andere Route» zeigt die nächste Variante (bis 8).
- Bilder: `handy-5-rundgang-lyss-wald*.png`, `desktop-4-rundgang-biel-wasser-flach*.png`.

Wegnetz: swissTLM3D 2026-02 von swisstopo (frei, Quellenangabe «© swisstopo»), gebaut von der Action `wegnetz.yml` auf den Zweig `wegnetz`. Ohne Autobahnen, Autostrassen, Klettersteige und Alpinwanderwege. Parks: «Öffentliches Parkareal». Wasser: Seen und benannte Flüsse und Bäche bis 60 m Abstand.

Was fehlt:

1. Das Wegnetz der ganzen Schweiz. Probe: 1050 km² ergeben 5,6 MB. Hochgerechnet auf die Schweiz rund 100 MB [Geschätzt], je Planung lädt das Handy davon nur 0,5 bis 1 MB.
2. Ob ein Weg durch eine Wildruhezone oder ein Hundeverbot führt, weiss der Planer nicht. Der Hinweis unter jeder Route sagt das.
3. Grosse Strassen meidet der Planer, verbietet sie aber nicht. Die Route sagt es, wenn mehr als 10 % darüber führen.

Entscheid für Joss: Wo liegt das Wegnetz?

1. Im Repository der Website, Ordner `wegnetz/` (Empfehlung). Gratis, gleiche Adresse, keine fremden Server. Nachteil: rund 100 MB mehr im Repository bei jeder Erneuerung (einmal im Jahr).
2. In einem eigenen Repository nur für die Daten. Hält die Website schlank, braucht aber ein zweites Repository.
