# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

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

## 2026-12-18: Alle Gemeinden, Texterkennung (OCR)

- Neu: gescannte Reglemente ohne Text werden mit Tesseract (deu, fra, ita) gelesen, Werkzeug `alle-gemeinden/ocr.py` im Arbeitsordner, robots.txt wie beim Abholdienst. 200 Gemeinden mit «zu wenig» und Scans geprüft, bei 70 brauchbarer Hundetext.
- 15 weitere Gemeinden in vier Sprachen, jetzt 515: Montagny (FR), Cheyres-Châbles, Vuisternens-devant-Romont, Cressier (FR), Dotzigen, Bottmingen, Roggenburg, Rorschacherberg, Cugnasco-Gerra, Vernate, Val Mara, Arnex-sur-Nyon, Saint-Cergue, Bogis-Bossey, Soyhières. Zitate wörtlich aus dem OCR-Text. Übersetzungen durch Codex, Zahlen in 32 von 45 Dateien gegen eine zweite Fassung von OmniRoute abgeglichen, ohne Abweichung (13 Aufträge abgewiesen, Anbieter Groq antwortete 403).
- Strenge Regel für VD, FR, JU: Genehmigungsvermerk nur mit Tag, Monat und Jahr. Deshalb weiter zu wenig: Billens-Hennens, Echarlens, Chénens, Matran, Mont-Vully, Pont-la-Ville (Jahr als «2097» gelesen), Forel (Lavaux), Vufflens-le-Château, Vaulion, Corcelles-le-Jorat, Bourrignon, Ederswiler. Rivaz: spätere Änderungen unlesbar. Ardon: Médaille hängt an der Steuer.

## 2026-12-18: Alle Gemeinden, Stapel 24 bis 29

- 22 weitere Gemeinden in vier Sprachen, jetzt 500: Känerkinden, Reigoldswil, Wintersingen, Rothenfluh, Cheseaux-Noréaz, Buttwil, Sils im Engadin/Segl, Bennwil, Zunzgen, Wallbach, Ammerswil, Holziken, Hölstein, Sorengo, Hemmiken, Gurtnellen, Les Verrières, Aarburg, Uerkheim, Remigen, Hausen (AG), Würenlos. Übersetzungen durch Codex, gelesen.
- Zu wenig lokale Angaben: 82 Gemeinden, darunter Wenslingen (Inkraftsetzung unklar), Zeneggen, Schmerikon, Montcherand und Signy-Avenex (Genehmigungsdatum unlesbar), Meiringen, Altstätten, Oensingen, Bottmingen, Grandson. Stapel 29 ergab keine einzige Gemeinde: Die verbleibenden Reglemente liegen meist nur als Scan ohne Text vor.

## 2026-12-18: Alle Gemeinden, Stapel 21 bis 23

- 17 weitere Gemeinden in vier Sprachen, jetzt 478: Lavertezzo, Giornico, Leuggern, Tägerig, Zufikon, Rudolfstetten-Friedlisberg, Röschenz, Brislach, Wassen, Realp, Bottens, Vufflens-la-Ville, Yvorne, Safenwil, Berikon, Ennetbaden, Wittinsburg (Übersetzung durch Codex, gelesen).
- Zu wenig lokale Angaben: 39 Gemeinden, darunter Aigle und Chavannes-de-Bogis (Genehmigungsdatum unlesbar), La Brillaz, Hermance, Villmergen, Lindau, Russikon. Bei mehreren liegt das Reglement nur als Scan ohne Text vor.

## 2026-12-18: Alle Gemeinden, Stapel 20

- 8 weitere Gemeinden in vier Sprachen, jetzt 461: Kaiseraugst, Hägglingen, Birmenstorf (AG), Fläsch, Roveredo (GR), Lauwil, Rickenbach (BL), Delley-Portalban.
- Zu wenig lokale Angaben: Holderbank (AG), Vaz/Obervaz, Langnau am Albis, Russin, Rossinière, Vullierens, Villars-Sainte-Croix, Moudon und Faoug (Reglement ohne Genehmigungsvermerk), Rivaz, Sullens, Damphreux-Lugnez (Genehmigungsvermerk leer).

