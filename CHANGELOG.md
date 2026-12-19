# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

## 2026-12-19 (Lauf 08:23): Stichprobe, Link-Prüfung abgebrochen

- Link-Prüfung vom 18.12.2026 (Nr. 50277534885): von GitHub nach 20 Minuten abgebrochen («The operation was canceled»), kein Ergebnis. Vermutlich Zeitgrenze des Jobs bei 1827 Quellen. Nicht selbst ausgelöst; Joss entscheiden lassen (Zeitgrenze oder Aufteilung in `.github/workflows/quellen.yml`).
- Nachgeprüft (nur Angaben, `geprueft` nicht gesetzt, weil nicht jede Quelle der Datei abgerufen): Arbon (Taxe CHF 100 / CHF 150, Leinenorte, Anmeldung bei den Einwohnerdiensten) und Volketswil (CHF 180, Kantonsanteil CHF 30, halbe Abgabe nach 30. Juni) stimmen mit den Seiten der Gemeinden überein, keine Änderung.
- Abholdienst: nichts «BEREIT», Vorrat ohne offene Gemeinde. Bern und Schwyz weiter ROBOTS/FEHLER. Keine neuen Seiten, Daten unverändert.

## 2026-12-19: Audit-Korrekturen aller Kantone, drei neue Gemeinden

- Nachgeprüft: alle 609 Gemeindeseiten gegen die Gesetzestexte (Audit je Kantonsgruppe, Prüfer opus, je höchstens 2 Runden).
- Geändert: In den Karten ist Kantonsrecht jetzt mit genauem Artikel zitiert und vom Gemeinderecht getrennt (VD, GE, TI, GR, FR, NE, JU, VS, LU, SG, SO, TG, GL). FR: Bussenrahmen nach LCo Art. 84 Abs. 2 (neue Quelle `fr_lco`). Zuchwil nennt nur noch den belegten Betrag CHF 65. VS fr: amtliche Abkürzung LALPA.
- Neu: Andwil (SG), Laax und Jenaz (GR) in vier Sprachen. 612 Gemeinden.
- Nicht gelungen: Winznau und Hofstetten-Flüh (nur 2 lokale Angaben). Bernex und Onex unverändert (robots.txt sperrt ClaudeBot, Handprüfung Joss).

## 2026-12-19: Kantons- und Gemeindeseiten kürzer (Branch ux-kanton-gemeinde)

- Kantonsseite (alle Sprachen): feste, waagrecht wischbare Sprungleiste unter dem Titel (Leine, Gemeinden, Pflichten, Neu einen Hund, Mehr). Die sechs Pflichten sind Zeilen zum Aufklappen mit dem bisherigen ausführlichen Text und den Quellen; die zweite, ausführliche Kartenliste entfällt. «Neu einen Hund» ist eine Checkliste mit Link auf die Pflicht (der Anker öffnet sie, `assets/aufklappen.js`). Vermisst, Beruf, Wild und Weide, Besondere Aufgabe stehen zugeklappt unter «Weiteres» mit Titel und erstem Satz, der Umzugshinweis als Zeile bei den Pflichten, die Themenliste zugeklappt. Leine und Verbot zeigen zwei Punkte, der Rest steht hinter «Weitere N Punkte anzeigen».
- «Gemeinden im Kanton» steht nach der Leine, mit Filterfeld (`assets/filter.js`); ab 13 Gemeinden zwölf sichtbar, der Rest hinter «Alle N anzeigen». Alle Links stehen im HTML.
- Gemeindeseite: Die lokalen Regeln sind Zeilen zum Aufklappen direkt unter dem Titel (die Kopfliste «Auf einen Blick» ist damit verschmolzen, die Anker `#lokal-N` und `#freilauf` öffnen die Zeile). «Leine und Zutritt im Kanton» kurz, «Kein Zutritt» zugeklappt. «Weitere Orte im Kanton» zugeklappt mit Filterfeld.
- Höhe auf dem Telefon (375 px): /vd/ 14'953 auf rund 5'050 Pixel, /zh/ 11'134 auf 4'520, Corbières 7'274 auf 3'390, Meilen 5'809 auf 3'270.
- Neue Beschriftungen (`ux3`, `sprung.mehr`) in vier Sprachen, keine Übersetzungsdatei geändert. Tests angepasst (`tests/seiten.js`: Pflichten als Zeilen, Sprungleiste fest, Gemeindelinks und Filter, Anker öffnen Zeilen, lokale Regeln).

## 2026-12-19: Kantonsrecht gekennzeichnet, sachliche Fehler korrigiert

- Nach zwei Prüfer-Audits (ZH/AG, BL/BE): 114 Originaldateien in 113 Gemeinden geändert, 452 Dateien mit Übersetzungen, Prüfsummen nachgeführt.
- Kantonsrecht als solches gekennzeichnet (BL Waldleine und Kot, BE Art. 5, 7, 16, AG Hundetaxe CHF 120 und Kotbusse CHF 100, ZH § 10). Keine Karte und keine Seite entfernt.
- Sachlich korrigiert: Wittinsburg, Bennwil, Bubendorf (Waldleine 1.4. bis 31.7.), Hölstein und Seltisberg (Zitat Wildtier- und Jagdgesetz § 12), Taxe ab 6 Monaten (Bühl, Rüti bei Büren, Corgemont, Péry-La Heutte, Belprahon), Rüschegg (Kotbusse CHF 100), Interlaken (Kartentitel), Thalwil (Befreiung statt Ermässigung), Aarau (Kotbusse CHF 100).
- Prüfer-Korrekturen: Halbtaxe in Spreitenbach und Schöftland gestrichen (seit 1.3.2024 aufgehoben), Quellen (be_hug, be_kobv, bl_hug, bl_wjg, zh_hundeg, ag_hug, ag_huv, ag_obvv) bei jeder Karte mit Kantonssatz ergänzt, AG-Taxe mit Hundegesetz § 16 Abs. 2 und Hundeverordnung § 21 Abs. 2 (dazu Besenbüren, Möhlin, Schlossrued, Würenlingen), Aarau nennt CHF 40 und CHF 100, Eglisau ohne Widerspruch, Wortliste Taxhinterziehung.

## 2026-12-19: Oberentfelden, Eglisau, Bezeichnung «Version»

- 2 weitere Gemeinden, jetzt 609: Oberentfelden, Eglisau. Prüfer strich die Kot-Karten (Kantonsrecht AG HuV § 7, ZH HuG § 13); Niederglatt zurückgestellt (Friedhof und Kot sind ZH-Kantonsrecht).
- 18 FR/IT-Seiten schrieben «Stand:», jetzt «Version:» bzw. «Versione:»; Prüfsummen der 51 Übersetzungen nachgeführt (Prüfer: nur das Feld `original` geändert).
- Übersetzungen durch Sonnet, OmniRoute-Zweitfassung (4 von 6 geliefert) ohne Abweichung.
- Nicht gelungen: 33 weitere Kandidaten hatten zu wenig lokale Angaben.

## 2026-12-18 (nachts, 2): Grundsatz Inkrafttreten

- 6 weitere Gemeinden, jetzt 607: Cudrefin, Ferreyres, Rances, Grandfontaine, Les Bois, Montfaucon.
- Entscheid Joss: Ein Reglement mit lesbar datierter kantonaler Genehmigung zählt, auch wenn die Gemeinde das Inkrafttreten festlegt und das Datum fehlt; die Lücke steht in den offenen Punkten (festgehalten in auftrag.md).
- Übersetzungen durch Sonnet, Zahlen gegen OmniRoute abgeglichen, ohne Abweichung.

## 2026-12-18 (nachts): Stempel doppelt gelesen

- 10 weitere Gemeinden, jetzt 601: Ueberstorf, Mex, Morrens, Vaux-sur-Morges, Montanaire, Grens, L'Abergement, Sergey, Maracon, Mathod.
- Genehmigungsstempel von 43 Scans durch zwei unabhängige Leser (Sonnet-Agent und Prüfer) gelesen; ein Datum zählt nur, wenn beide es gleich und sicher lesen (20 von 43). Fontenais zählt nicht (Genehmigung «sous réserve»).
- Prüfer: Mathod ohne Steuerkarte (Kantonssteuer), Ueberstorf ohne Bussenkarte (allgemeiner Rahmen Art. 86 GG). Übersetzungen durch Sonnet, Zahlen gegen OmniRoute abgeglichen.

## 2026-12-18 (abends): Alle Gemeinden, OCR zweiter Lauf

- 38 weitere Gemeinden in vier Sprachen, jetzt 591. Vor allem Tessin (Cadenazzo, Isone, Faido, Tresa, Balerna, Vacallo, Riviera, Cevio u. a.), Berner Jura (Corgémont, Courtelary, Sonceboz-Sombeval, Belprahon, Champoz, Crémines, Eschert), Jura (Movelier, Les Breuleux, Les Genevez, La Baroche), Waadt (Denens, Préverenges, Démoret), Wallis (Collonges, Evionnaz, Icogne), La Côte-aux-Fées und Aefligen, Schwadernau.
- Prüfer-Stichprobe (14 Gemeinden): Bussenkarten mit blossem Höchstrahmen der Verordnung gestrichen (Cadenazzo, Isone, Personico), bei Brusino Arsizio, weil die Beträge der Staatsrat festlegt. Avegno Gordevio und Les Breuleux nicht strenger als die Quelle. Grundsatz JU: Reglement mit lesbar datierter kantonaler Genehmigung zählt, auch wenn der Gemeinderat das Inkrafttreten festlegt; die Lücke steht in den offenen Punkten.
- Übersetzungen durch drei Sonnet-Agenten (Codex bis 23.12. gesperrt), Zahlen in 44 Dateien gegen die Zweitfassung von OmniRoute abgeglichen, ohne Abweichung (67 Aufträge vom Anbieter mit 403 abgewiesen).
## 2026-12-18: Menü im Kopf, Gemeinden auf eigener Seite (Branch ux-menue-startseite)

- Neu: feste Kopfzeile auf jeder Seite mit Suche, Orten, Themen, Vergleichen, Karte und «Hund vermisst», auf dem Telefon als Menü. Dazu ein Knopf «Nach oben». Vier Sprachen.
- Neu: `/gemeinden/` (Suche, Kantonsfilter über `#ag`, Buchstabenleiste) und `/thema/` (Übersicht der Themenseiten, vorher 404), in allen Sprachen, mit Sitemap und hreflang.
- Startseite ohne die lange Gemeindeliste: vier Kacheln, Kantone und Themen kompakt. Höhe auf dem Telefon von 13'475 auf rund 3'250 Pixel. Anker `#vergleich` bleibt.
- Tests angepasst: `tests/seiten.js` (Startseite hat keine Gemeindeliste mehr, neue Prüfungen für Kopfzeile, `/gemeinden/`, `/thema/`), `tests/tippflaechen.js` (neue Muster).

## 2026-12-18: Alle Gemeinden, OCR und Stempel am Bild

- 38 weitere Gemeinden in vier Sprachen, jetzt 553. Neu dank Texterkennung: Isenthal, Nuvilly, Mézières (FR), Haut-Intyamon, Vaulruz, Bas-Intyamon, Autigny, Belfaux, Prez, Grolley-Ponthaux, Courgevaux, Remaufens, Witterswil, Zwingen, Läufelfingen, Rümlingen, Albula/Alvra, Zillis-Reischen, Ferrera, Felsberg, Bever, Rossa, Soazza, Bossonnens.
- Neu: `stempel.py` legt die Seite mit dem Genehmigungsvermerk als Bild ab, das Datum wird am Bild gelesen (`stempel/daten.json`). Damit zählen Reglemente, deren Stempel die OCR zerreisst: Les Montets, Romont, Crésuz, Pont-la-Ville, La Roche, Val-de-Charmey, Villaz, Botterens, Corbières, Misery-Courtion, Chénens, Matran, Surpierre, Vaulion. Jedes verwendete Datum ist von der Sitzung oder vom Prüfer selbst am Bild bestätigt; ein vom Lese-Agenten erfundenes Datum (Sullens) wurde dabei gefunden und verworfen.
- Prüfer-Stichprobe vor dem Einbau: La Punt Chamues-ch auf zu wenig, Felsberg ohne Freilauf-Karte (strenger als die Quelle), Zwingen Steuer mit «Stand 2021», Soazza Busse wörtlicher. FR-Waldleine (1. April bis 15. Juli) ist Kantonsrecht und hat keine Karte.
- Übersetzungen durch Codex (Wochenlimit am 18.12. um 17:40 erreicht, gesperrt bis 23.12.), 5 Dateien durch einen Sonnet-Agenten. Zahlen in 47 Dateien gegen OmniRoute abgeglichen, ohne Abweichung.
- Offen: Zwei ältere FR-Seiten (u. a. Montagny) schreiben «Stand:» statt «Version du règlement:».

