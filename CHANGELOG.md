# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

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

## 2026-12-17, Nacht: Alle Gemeinden, Stapel 3

- Neu, in allen vier Sprachen, 26 Gemeinden: Bitsch, Ernen, Termen, Isérables, Vétroz (VS); Corminboeuf, Vuadens, Belmont-Broye, Tentlingen (FR); Villars-le-Terroir (VD); Leissigen, Münchenbuchsee, Perrefitte, Corcelles (BE); Eichberg (SG); Seelisberg (UR); Klingnau, Siglistorf, Schneisingen, Rüfenach, Riniken, Kaisten, Wölflinswil (AG); Braunau (TG); Langenbruck (BL); Büttenhardt (SH). Damit 293 Gemeinden.
- Münchenbuchsee: Der Gemeinderat hat am 14. Dezember 2026 die Hundetaxe ab 1. Januar 2027 auf CHF 175 erhöht (bisher CHF 125). Beides steht in der Karte, im Januar auf CHF 175 umstellen.
- Siglistorf und Schneisingen zeigen noch die Fassung 2025 des Polizeireglements im Zurzibiet. Massgebend ist die Fassung ab 28. Mai 2026 (Website Klingnau), die Hunderegeln sind unverändert.
- Braunau (Merkblatt CHF 150, Gemeindeseite CHF 120) und Langenbruck (Gebührenseite CHF 120, Reglement 2004 CHF 100): beide Beträge mit Quelle in der Karte.
- Zu wenig belegte lokale Angaben, keine Seite: Gossau (ZH), Pfäffikon (ZH), Schwarzhäusern (BE), Subingen (SO), Stalden (VS).

## 2026-12-17, Nacht: Alle Gemeinden, Stapel 2

- Neu, in allen vier Sprachen, 25 Gemeinden: Lengnau, Worben, Rüschegg, Lauterbrunnen, Unterseen, Zäziwil, Moosseedorf, Riggisberg (BE); Gränichen, Oeschgen, Untersiggenthal, Villigen, Staffelbach (AG); Buus, Tenniken (BL); Seuzach (ZH); Seedorf (UR); La Brévine (NE); Bretigny-sur-Morrens, Treycovagnes (VD); Cademario, Bissone, Neggio, Sant'Antonino, Lumino (TI). Damit 267 Gemeinden.
- Untersiggenthal: Die Gemeinde hat noch die Fassung 2016 des gemeinsamen Polizeireglements auf der Website. Massgebend ist die Fassung mit den Änderungen ab 1. Juli 2025 (Website Würenlingen), die Busse für eine nicht bezahlte Hundesteuer ist dort gestrichen.
- Buus: Das Hundereglement ist von 1996, der Stand steht in den Karten. Beträge bei Gelegenheit bei der Gemeinde bestätigen lassen.
- Zu wenig belegte lokale Angaben, keine Seite: Saules (BE), Mumpf (AG), Jorat-Menthue (VD), Bioggio (TI).
- Suchprogramm: Bremse je Anbieter. Viele Gemeinden liegen auf denselben Servern, ab 22:26 Uhr antwortete ein Anbieter mit Fehler 500. Der Lauf wurde gestoppt; jetzt mindestens 1,2 Sekunden zwischen zwei Abrufen je Server-Netz und zehn Minuten Ruhe nach vier Serverfehlern in Folge.

## 2026-12-17, spät: Alle Gemeinden, Stapel 1

- Neu, in allen vier Sprachen: Beinwil (Freiamt), Niederlenz, Birrhard, Würenlingen (AG), Penthaz, Bourg-en-Lavaux, Gimel (VD), Courtedoux (JU). Damit 242 Gemeinden.
- Quellen: heute von den Websites der Gemeinden geholt (Suchprogramm ohne Modell, robots.txt eingehalten). Entwürfe von Sonnet mit wörtlichen Zitaten, ein Skript hat Zitate und Zahlen im Text gesucht, die Sitzung hat jede Karte und jede Übersetzung gelesen.
- Zu wenig belegte lokale Angaben, keine Seite: Schötz (LU, nur Steuer und Anmeldung), Hauptwil-Gottshaus (TG, zwei widersprüchliche Steuerbeträge), Avry (FR), Corcelles-le-Jorat (VD, Reglemente nur als Scan).

## 2026-12-17, Nacht: Nachprüfung der fälligen Originalfassungen, Teil Bund und Kantone

- Damit sind alle 66 fälligen Originalfassungen verglichen: 48 ganz, 18 nur teilweise (siehe «Nicht gelungen» hier und im Eintrag zum Teil Gemeinden).
- Nachgeprüft, Datum auf heute gesetzt: Bund (Deutsch, Französisch, Italienisch), Graubünden, Nidwalden, Basel-Stadt, Wallis (Deutsch und Französisch), Genf. Neun Erlasse (BE, BS, VS, TG) waren über die Schnittstelle nicht erreichbar und wurden heute im Browser auf der amtlichen Gesetzessammlung gelesen. Im Wallis bleibt die Auskunft des Veterinäramts vom 26. November 2026 die Quelle für die Jagdbanngebiete.
- Geändert, in allen vier Sprachen:
  - Bund: Ausnahme für verbotene Hilfsmittel, alt «Fachpersonen mit kantonaler Bewilligung», neu nur therapeutischer Einsatz durch solche Fachpersonen (Deutsch und Englisch). Mehr als fünf Tiere aus einem Drittstaat: Bewilligung des BLV ergänzt.
  - Basel-Stadt: Busse bei Leinenpflicht und Hundeverbot, alt CHF 100, neu CHF 100 laut Veterinäramt (Oktober 2026) mit dem Hinweis, dass das Merkblatt Hundesteuer 2026/27 noch CHF 50 nennt.
  - Wallis: Meldepflicht auch, wenn der Hund ein anderes Tier erheblich verletzt. Verbotene Rassen bis 30 Tage: Leine und Maulkorb gelten ausserhalb des Privatbereichs, auch ein Zahnschutz genügt. Leinenpflicht in Schutzzonen gilt auch für Jagdhunde.
  - Genf: medizinische Ausnahme bei Leine, Maulkorb und Kastration. Ausnahmen bei auf Angriff abgerichteten Hunden (Polizei, Zoll, Armee, geprüfte Sicherheitsleute). Bewilligung ab mehr als drei Hunden: Das Veterinäramt rechnet die eigenen mit. Fourrière: Impfausweis und Nachweis der Registrierung laut Reglement (Art. 7) für jeden Hund.
  - Glarus: neues Merkblatt (Version 10.01 vom 4. November 2026, alt Version 9). Prüfung bei einem Hund, der mit über einem Jahr übernommen wird: innert eines Jahres. Name des Amtes nachgeführt.
  - Thurgau: «Sie sagt dir, was du bei ihr melden musst» war nicht belegt, neu «Erkundige dich bei ihr».
- Nicht gelungen, Prüfdatum unverändert, weil die robots.txt den Abruf verbietet: Schwyz (Hundegesetz und die Berichte zur Teilrevision, also fast die ganze Seite), Waadt (LPolC, RLPolC, RLFaune, RSFA), Glarus (Hüttenböschen, Jagdbanngebiete), Thurgau (vier Seiten und Formulare des Veterinäramts). Was mit anderen Quellen prüfbar war, stimmt.
- Abholliste: 295 Einträge der Nachprüfung gestrichen, die früheren bleiben.

## 2026-12-17, Nacht: Nachprüfung der fälligen Originalfassungen, Teil Gemeinden

- Auftrag von Joss: alle 66 fälligen Originalfassungen nachprüfen. 53 davon sind Gemeinden. Jede Angabe wurde mit den heute abgerufenen Texten verglichen (Abholdienst, Browser, WebFetch), eingescannte Dokumente am Seitenbild. Verglichen haben Sonnet-Agenten mit wörtlichen Zitaten, ein Skript hat die Zitate im Text gesucht, jede Abweichung hat die Sitzung am Original geprüft.
- Nachgeprüft, Datum auf heute gesetzt: 39 Gemeinden.
- Geändert, in allen vier Sprachen:
  - Thalwil: Gesuch um reduzierte Abgabe, alt bei der Sicherheitskommission, neu bei der Einwohnerkontrolle, jedes Jahr und mit Einsatzbescheinigung.
  - Horw: Leine in der Villa Krämerstein, alt «bei Anlässen», neu bei Benutzung des Sockelgeschosses mit der Terrasse.
  - Rheinfelden: Adresse Marktgasse 16 gestrichen (nicht belegt), Meldung von Abgabe und Tod alt als Pflicht, neu als Bitte der Stadt.
  - Monthey und Collombey-Muraz: Fourrière nur, wenn die öffentliche Sicherheit oder der Tierschutz es rechtfertigt (Bedingung fehlte).
  - Pully: Steuersätze gelten unverändert für 2026 und neu auch 2027.
  - Gland: Leinenpflicht im Wald und auf den benachbarten Wiesen vom 1. April bis 15. Juli ergänzt.
  - Thônex: Leine innerorts auf öffentlichem Grund ergänzt.
  - Murten: Leinenpflicht im Wald vom 1. April bis 15. Juli ergänzt.
  - Prilly: Verbot von Tieren im Friedhof ergänzt (Prescriptions, Art. 19).
  - Ostermundigen: Verbot des freien Laufenlassens, alt «Park- und Grünanlagen», neu «Parkanlagen und Spielplätze».
  - Oftringen: Leinenpflicht im Wald und am Waldrand vom 1. April bis 31. Juli und Stichtag 1. Mai ergänzt, nicht belegte Angaben zum Formular gestrichen. Prüfdatum bleibt alt (siehe unten).
- Neue Adressen von Quellen: Winterthur (drei), Pully (eine), Wallisellen (Gebührentarifreglement in der Fassung vom 8. Dezember 2026, Beträge unverändert).
- Nicht gelungen, Prüfdatum unverändert, weil mindestens eine Quelle gesperrt oder nicht abrufbar ist: Arbon, Volketswil, Nyon, Andermatt, Naters, Crans-Montana, Zofingen, Oftringen, Hochdorf, Kriens, Stäfa, Onex, Zürich (Vollzugsvorschriften). Yverdon-les-Bains: Das Datum des Beschlusses vom 30. Oktober 2025 steht in keinem abgerufenen Text, sonst stimmt alles.
- Zu beobachten: Reinach BL, das Polizeireglement gilt laut Quelle nur bis 31.12.2026. Meilen nennt für die Meldung 14 Tage, der Kanton 10. Prilly: Art. 10 der Prescriptions (1999) erlaubt Freilauf im Wald Montolivet, kantonal gilt vom 1. April bis 15. Juli die Leine, darum nicht aufgenommen; im Friedhof büsst das Reglement von 2018 auch Hunde ohne kurze Leine, obwohl Art. 19 Tiere verbietet.
- OmniRoute: Versuch mit Textvergleichen abgebrochen, das Gratis-Kontingent war nach wenigen Antworten aufgebraucht. Kein Ergebnis daraus verwendet.

