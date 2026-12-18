# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

## 2026-12-18: Alle Gemeinden, Stapel 10 und 11

- 17 weitere Gemeinden in vier Sprachen, jetzt 409: Schwaderloch, Densbüren, Böztal, Eiken, Zuzgen, Cornol, Froideville, Lonay, Riaz, Boécourt, Pfeffingen, Diegten, Domleschg, Silvaplana, Stetten (AG), Pompaples, Vucherens.
- Zu wenig lokale Angaben: Bougy-Villars, Bätterkinden, Hefenhofen, Hasle bei Burgdorf, Gebenstorf, Wileroltigen, Walliswil bei Niederbipp, Nidau, Randa, Vernayaz, Montagny (FR), Confignon, Dizy und Allaman (Reglement ohne lesbaren Genehmigungsvermerk), Champéry.

## 2026-12-18: Alle Gemeinden, Stapel 9

- 5 weitere Gemeinden in vier Sprachen, jetzt 392: Mandach, Tannay, Lausen, Dompierre (VD), Mervelier. Entwürfe teils von Codex, teils von Claude, Übersetzung von Codex, alles von Claude gelesen.
- Zu wenig lokale Angaben: Lully (VD), Rüegsau, Commugny, Vugelles-La Mothe, Jorat-Mézières, Zollikofen, Radelfingen, Frutigen, Rorschacherberg, Niederhasli, Saicourt.

## 2026-12-18: Alle Gemeinden, Stapel 8

- 6 weitere Gemeinden in vier Sprachen, jetzt 387: Pura, Renan (BE), Cureglia, Saxon, Manno, Echallens. Erstmals von Codex übersetzt, von Claude gelesen und vereinheitlicht.
- Zu wenig lokale Angaben: Rüschlikon, Kirchlindach, Oberburg, Aegerten, Fraubrunnen, Balsthal, Valbroye, Valeyres-sous-Rances, Grono (nur alte Erlasse vor der Fusion), Tartegnin (Polizeireglement 2024 ohne Genehmigungsvermerk).

## 2026-12-18: Alle Gemeinden, Stapel 7

- 18 weitere Gemeinden in vier Sprachen, jetzt 381: Frick, Tegerfelden, Recherswil, Sisikon, Moiry, Rue, Gelterkinden, Onsernone, Agno, Neyruz (FR), Morbio Inferiore, Bösingen, Vallorbe, Ormont-Dessous, Zurzach, Mellikon, Fisibach, Rorbas.
- Vallorbe: Gemeindeseite (30 Tage) und Polizeireglement 2011 (zwei Wochen) nennen verschiedene Meldefristen, beide stehen mit Quelle im Text.
- Zurzibiet: neuere Fassung des Polizeireglements vom 28. Mai 2026 (Website Klingnau) noch abgleichen.
- Zu wenig lokale Angaben: Romainmôtier-Envy, Ardon, Melchnau, Schwerzenbach, Fischenthal, Ursy, Laufenburg, Hittnau, Brügg, Mühleberg, Seftigen, Wichtrach, La Sagne, Le Cerneux-Péquignot.
## 2026-12-18: Punktkarte der Schweiz (Sitzung, Auftrag «Seite wirkt fad»)

- Neu: Startseiten mit einer Punktkarte der Schweiz aus dem Ortschaftenverzeichnis (swisstopo), jeder Kanton nach der Leine im Wald von heute eingefärbt; Kennzahlen gross. Kantons- und Gemeindeseiten am Bildschirm mit Lagekarte neben dem Titel. Neue Dateien `tools/punktkarte.py`, `assets/schweiz.js`, erzeugt `assets/schweiz.svg`.
- Zwei Varianten gebaut, Joss wählte die ruhige ohne 3D («b»). Die Variante mit 3D beim Scrollen war gekippt schlechter lesbar.
- Unabhängige Prüfung: freigeben mit Korrekturen, 8 Befunde behoben (unter anderem Obwalden als «je nach Gemeinde», Rost und Grün auch in der Punktgrösse verschieden, Dunkelmodus).
- `<lastmod>` neu nur für die vier Startseiten. Bau, `tests/seiten.js` und `tests/tippflaechen.js` fehlerfrei.

## 2026-12-18: Alle Gemeinden, Stapel 6

- Neu, in allen vier Sprachen, 23 Gemeinden: Uebeschi, Aarberg, Court, Grandval (BE); Bubendorf (BL); Kölliken, Kallern, Böttstein, Neuenhof (AG); Churwalden (GR); Buchs (SG); Bovernier, Mont-Noble, Val-d'Illiez (VS); Cuarnens, Ropraz, Saint-Sulpice, Hermenches (VD); Grandvillard, Saint-Aubin, Hauteville, Givisiez, Sâles (FR). Damit 363 Gemeinden.
- Ropraz: Leinenzeit im Wald aus dem Reglement 2004 (15. April bis 30. Juni) weggelassen, weil heute die längere Kantonsregel gilt.
- Bubendorf, Hermenches: zwei Beträge mit Beleg (Merkblatt und Reglement, Seite der Gemeinde mit Betrag 2026).
- Zu wenig belegte lokale Angaben, keine Seite: Saint-Prex, Essertines-sur-Yverdon, Chéserex, Saint-Livres (VD); Grimisuat (VS); Vinelz (BE); Oberhof, Gansingen (AG); Pfyn (TG).

## 2026-12-18, Nacht: Alle Gemeinden, Stapel 5

- Neu, in allen vier Sprachen, 26 Gemeinden: Konolfingen, Scheuren, Ipsach, Diemtigen, Cortébert, Bolligen, Lützelflüh (BE); Niederwil, Olsberg, Jonen, Schlossrued, Besenbüren, Oberwil-Lieli, Bözberg, Veltheim, Bünzen (AG); Chalais, Raron (VS); Gryon, Trey, Vich (VD); Courtepin, Cugy (FR); Basse-Vendline (JU); Les Ponts-de-Martel (NE); Airolo (TI). Damit 340 Gemeinden.
- Zwei Beträge mit Beleg: Cugy (Website CHF 60, Reglement 2008 CHF 100), Oberwil-Lieli (Kot-Busse Website CHF 100, Polizeireglement 2010 CHF 50), Trey (Gemeinde CHF 50 und Kanton CHF 60).
- Basse-Vendline: Bussen-Karte weggelassen, weil das Reglement der früheren Gemeinde Bonfol (2005) stammt und seine Geltung für die ganze Gemeinde unklar ist.
- Zu wenig belegte lokale Angaben, keine Seite: Arbaz (VS, neues Polizeireglement erst Entwurf); Ermatingen, Steckborn, Lommis, Sommeri (TG); Erlenbach (ZH); Hemishofen (SH).
- Versuch, die Übersetzungen über OmniRoute zu erstellen: 6 von 6 Aufträgen gescheitert (Anbieter mit 403 gesperrt oder Zeitüberschreitung). Übersetzt wie bisher mit Claude.

## 2026-12-17, Nacht: Alle Gemeinden, Stapel 4

- Neu, in allen vier Sprachen, 21 Gemeinden: Fiesch, Leytron (VS); Bois-d'Amont, Treyvaux, Siviriez (FR); Corbeyrier, Ogens, Borex, Essertines-sur-Rolle (VD); Schwarzenburg, Wilderswil, Hilterfingen, Laupen, Rüti bei Büren, Bühl, Zweisimmen (BE); Lantsch/Lenz (GR); Waldenburg, Seltisberg (BL); Herznach-Ueken (AG); Vezia (TI). Damit 314 Gemeinden.
- Bühl, Siviriez und Waldenburg: heutiger Betrag der Hundetaxe nicht lesbar oder nicht veröffentlicht, nur der Rahmen aus dem Reglement steht in der Karte.
- Herznach-Ueken: Polizeireglement Oberes Fricktal nach der Fassung auf der Website Kaisten (Stand 1. Juli 2023).
- Zu wenig belegte lokale Angaben, keine Seite: Mont-Tramelan, Lütschental, Wangen an der Aare, Bönigen (BE); Gletterens (FR); Lignières (NE); Céligny, Vandoeuvres, Collex-Bossy (GE); Hohentannen (TG); Ottenbach (ZH). In Genf wiederholen die Gemeindeseiten meist das Kantonsrecht.

