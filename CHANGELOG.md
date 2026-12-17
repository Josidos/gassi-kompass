# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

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

## 2026-12-17, später Abend: Hundesteuer nach Gemeinde

- Neu auf `/thema/hundesteuer/` in allen vier Sprachen: Abschnitt «Hundesteuer nach Gemeinde» mit 222 Gemeinden in 23 Kantonen, Wert wörtlich aus der Karte der Gemeinde, ohne Rang (Auftrag von Joss: Gassi-Kompass in dieser Sitzung weiter ausbauen). Keine neue Angabe. Zweck: eine Übersicht, die andere Websites verlinken können. Gebaut von einem Agenten nach Vorgabe, Code, Sätze und Telefonbild von der Sitzung abgenommen.
- Es fehlen zwölf Gemeinden ohne eigene Steuerkarte: Baden, Bremgarten, Büttikon, Wettingen, Zofingen, Bonaduz, St. Margrethen, Chêne-Bougeries, Meyrin, Belmont-sur-Yverdon, Prilly, Martigny.

## 2026-12-17, Nacht: Staffel «Themenfelder», Welle 2 veröffentlicht, Staffel abgeschlossen

- Neu: `wild` für 17 weitere Kantone und `aufgabe` für 17 weitere, in allen Originalfassungen (BE, FR, VS deutsch und französisch, GR deutsch und italienisch, TI italienisch, VD, GE, NE, JU französisch) und übersetzt in alle vier Sprachen (51 Übersetzungen). Belegt sind jetzt `wild` für 23 und `aufgabe` für 23 von 26 Kantonen. Zurückgestellt: Bern und Schwyz (`robots.txt` sperrt den Abruf, keine Texte), Zürich `wild` (kein Erlasstext), Obwalden `aufgabe` (keine Regel in den Quellen).
- Aufträge `tf-a` bis `tf-j`: je ein Schreib-Lauf auf Opus mit eigenem Zweig. Ein unabhängiger Prüfer auf Opus fand in 9 von 10 Aufträgen Mängel, alle am Wortlaut gegenüber dem Zitat: fehlende Bedingung (GR, Zitat bis zum Satzende), «ausgenommen» statt «kann erlassen werden» (BS Blindenführhunde), Busse beim falschen Tatbestand (ZG), überholte Entwürfe als geltende Regel (VD Wildruhezonen), veraltete Gemeindeliste (JU Doubs). Alle behoben und neu mit `abnahme_feld.py` geprüft: alle Zitate stehen im Text.
- Übersetzungen: fünf Sonnet-Agenten, fünf Gegenleser auf Opus. Gefunden und berichtigt: vertauschte Rollen bei Führhunden (BS), falsche Hundeart (VS «Treibhunde», SH «braque»), «und» zu «oder», Hundesteuer als Gebühr (ZH), «Wildhüter» als «wardens» ausserhalb des Glossars und weitere Wortwahl. Nach der Anpassung des deutschen FR-Originals (Ausweis und jährliche Übungen) wurden FR it und en nachgeführt.
- Offen, bewusst nicht behoben: TI aufgabe «famiglie adottive» steht wörtlich (gemeint vermutlich Pflegefamilien, am Erlass nicht geklärt). FR wild: die beiden Originale stützen sich auf verschiedene Mitteilungen (2022 und 2024). Quellen ohne Zitat: zh_vet, zh_broschuere, vd_rlfaune, vd_laisse, vd_impot, vd_ricc, ge_promenade, ju_milieux_2026 (Angaben aus bestehenden Karten wiederholt, mit Schlüssel KARTE belegt oder Quelle ungelesen). VS: `vs_reglement_impot` zeigt auf die Kopie der Gemeinde Savièse. GR stützt sich auf lexfind, nicht auf gr-lex.gr.ch. Die Jagdverordnung OW endet am 31.12.2026.
- Aufgeräumt: Einträge der Abholliste mit `fuer: Kanton …` gestrichen (ausser Bern und Schwyz), Protokolle der Aufträge hier zusammengefasst und gelöscht, Vorgabe und Aufgaben der Staffel gelöscht, Backlog 9.6 und 9.7 nachgeführt.

## 2026-12-17, Abend: Staffel «Themenfelder», Welle 1 veröffentlicht

- Neu: Feld `aufgabe` für AG, LU, SG, BL, GL, NW in allen vier Sprachen, dazu die Karte des Bundes «Schutzdienst, Jagd und Zug» auf `/thema/aufgabe/`. Abnahme: 133 Zitate maschinell im Text gefunden, jeder Satz von einem zweiten Agenten gegen seine Belege gelesen, Korrekturen eingearbeitet (BL: Punkt Schutzdienst gestrichen, Ausnahmen der Fachstelle ergänzt; AG: Liste der Befreiungen abschliessend formuliert; SG: Liste der Jagdhunde offen formuliert; GL: Prüfung als eine von mehreren Voraussetzungen; LU: Nachweise und Brevet-Pflicht ergänzt).
- Übersetzt (18 Dateien, zwei Sonnet-Agenten) und von einem dritten Agenten gegengelesen: drei Sinnfehler behoben (LU fr und it «Hundegespann», NW en «Vorbehalten bleiben»), weitere Wortwahl angepasst.
- Die Texte von Bern und Schwyz fehlen weiter (`robots.txt`), Welle 2 liegt auf Zweigen und wird abgenommen.
- Technik: `tests/seiten.js` lief auf diesem Laptop mit Playwright aus einem Ordner ausserhalb des Repositorys (`NODE_PATH`). `abnahme_feld.py` braucht unter Windows `PYTHONUTF8=1`.

## 2026-12-17, Sitzung am späten Nachmittag: Staffel «Themenfelder» begonnen und an Claude Code übergeben

- Entscheid von Joss (16:31 Uhr): Staffel von Unteragenten. Ziel: `wild` für die 20 offenen Kantone und `aufgabe` für alle 26, übersetzt und veröffentlicht.
- Erledigt: Fünf `quellenleser` haben die amtlichen Adressen gesucht (je rund 45'000 Token, rund eine Minute). 165 Einträge in der Abholliste, der Abholdienst hat 125 Texte geholt. Bern (15 Einträge, `robots.txt` nicht lesbar) und Schwyz (7, gesperrt) fehlen ganz, bei Graubünden die sechs Erlasse von gr-lex.gr.ch.
- Geschrieben, nicht abgenommen: `aufgabe` für AG, LU, SG und BL, GL, NW (zwei Agenten auf Opus, je 5 bis 6 Minuten, 133 Zitate). Liegt auf den Zweigen `staffel-tf-w1a` und `staffel-tf-w1b`, nicht auf `main`. Auf der Website ist davon nichts.
- Neu: `tools/staffel/auftrag-themenfeld.md` (Auftrag der Schreib-Läufe) und `tools/staffel/abnahme_feld.py` (sucht jedes Zitat im Text und zeigt jedes Feld mit seinen Belegen).
- Übergabe (Entscheid von 16:51 Uhr, Sitzungen laufen ab jetzt in Claude Code): `backlog/vorgabe-themenfelder.md` nennt Stand, Schritte und Aufträge, `backlog/staffel-themenfelder/` die zehn Aufgaben der Welle 2. Diese Sitzung arbeitet nicht weiter an der Staffel.
- Handbuch: `CLAUDE.md`, neuer Abschnitt «So schreibst du Joss».

## 2026-12-17, Sitzung am Nachmittag: Mails an Ämter und Hundeschulen

- Neue Regel: Claude verschickt die Mails wieder selbst, über das Webmail im Browser von Joss, jede Runde nach seinem Ja (Wortlaut in `handbuch/freigaben.md`, 02:48 und 13:58 Uhr). Handbuch nachgeführt: `CLAUDE.md` («Was nur Joss tun kann», «Verbreitung und Kontakt nach aussen»), `handbuch/kontakt.md` («Senden», «Versand im Webmail», «Zustellung», «Wer schreibt», «Zweite Runde»).
- Verschickt: die Bitte um einen Link an die Ämter von Luzern, beiden Appenzell und Bern, je als Antwort in der bestehenden Unterhaltung. Bern hat den Eingang automatisch bestätigt.
- Verschickt: Tag 1 der zweiten Runde an Hundeschulen, 33 von 34 Mails, jede einzeln. Nachgezählt im Ordner der gesendeten Nachrichten. Drei kamen zurück: zwei Adressen gibt es nicht mehr, bei einer wies das Postfach hinter einer Weiterleitung die Mail ab («DMARC validation failed»). Eine Adresse lehnte der Server schon beim Senden ab, die Mail liegt unter den Entwürfen.
- Fehler: Nach einem Unterbruch ging um 13:47 Uhr eine Mail an zwei Hundeschulen zugleich, mit vermischtem Betreff und Text. Auf das Wort von Joss («Ja, Korrektur senden.») bekamen beide um 14:22 und 14:23 Uhr einzeln die richtige Fassung mit einer Entschuldigung. Seither prüft vor jedem Füllen ein Skript, dass genau ein leeres Schreibfenster offen ist, und nach dem Senden, dass es zu ist (`handbuch/kontakt.md`, «Versand im Webmail»).
- Geprüft: DKIM, SPF und DMARC von gassi-kompass.ch sind eingerichtet (öffentliche DNS-Einträge). Der Rückläufer wegen DMARC liegt an der Weiterleitung beim Empfänger.
- Offen: Tag 2 mit 32 Mails am 18.12.2026. Der Stand je Hundeschule steht auf der Seite «Hundeschulen Runde 2» von Joss, nicht im Repository.

## 2026-12-17, Lauf: Themenfeld «Wild» für Graubünden, Wallis, Bern, Tessin nicht gelungen

- Takt: Arbeitstag, weil in 9.6 noch Kantone offen sind. Keine Daten geändert, nichts nachgeprüft (Abrufe scheiterten, siehe unten).
- Graubünden: gr-lex.gr.ch lieferte «robots.txt nicht lesbar». Wallis: Das Ausführungsreglement (Stand 1.7.2024) enthält nichts zu wildernden Hunden, Leine oder Ruhezonen. Bern: Text der Wildtierschutzverordnung vom 30.11.2026 ist zu alt für Qualitätsregel 2. Tessin: nur die alte Fassung des Jagdreglements (2021/2022) abrufbar. Im Zweifel nichts ins Feld geschrieben. Einzelheiten in `BACKLOG.md`, 9.6.
- Der Wächter nennt viele fällige Dateien (Stand 14.12.2026, unter anderem bs, gr, vs, Gemeinden ZH und LU): im nächsten Lauf nachprüfen.
- Link-Prüfung: Durchgang vom 11.12.2026 war schon ausgewertet, kein neuer.

## 2026-12-17, Sitzung in der Nacht: Durchsicht für Suchmaschinen («SEO»)

- Auftrag von Joss um 01:14 Uhr: «Continue with SEO.» Das Stichwort war seit dem 28.11.2026 vorgemerkt: fünf Skills aus `coreyhaines31/marketingskills` lesen, die Seiten damit durchgehen, Befunde an Joss.
- Gelesen: die fünf Skills (seo-audit, programmatic-seo, schema, site-architecture, ai-seo) und ihre Beilagen im Original, Stand 14.12.2026. Nichts eingebaut, kein Skript ausgeführt, die Aufforderung der Sammlung an Agenten (nach neuen Fassungen suchen, Hinweis an die Antwort hängen) nicht befolgt. Gemessen: alle 1104 erzeugten Seiten mit einem Skript der Sitzung statt eines Unteragenten an einer Stichprobe. Search Console zum zweiten Mal ausgelesen, nur gelesen, im Chrome von Joss (der eingebaute Browser ist bei Google nicht angemeldet). Die Zahlen stehen nicht im Repository.
- Befund Technik, alle Seiten: Sitemap und Dateien stimmen überein, jede Seite hat Titel, Beschreibung, genau eine Hauptüberschrift, eine kanonische Adresse auf sich selbst und `hreflang` in beide Richtungen. Nichts doppelt, kein Link ohne Ziel, jede Seite in höchstens zwei Klicks erreichbar, kein fremdes Skript. Labormessung wie auf einem gedrosselten Telefon: grösstes Element nach rund 1 Sekunde, keine Verschiebung beim Laden, rund 170 kB je Seite.
- Befund Search Console: Gesucht wird nach «Leinenpflicht», «Hundesteuer», «Hundegesetz», «Listenhunde» und «obligatorischer Hundekurs» mit Kanton oder Ort, auf Französisch nach «chien» mit dem Kanton. Nach «Hunderegeln», dem ersten Wort fast aller Titel, sucht niemand. Gemeindeseiten stehen für ihren Ort oft auf der ersten Seite, Kantons- und Themenseiten weit hinten. Ein spürbarer Teil der Klicks kommt über die KI-Antworten von Google. Zwei Engpässe, beide ausserhalb der Seiten: Fast keine andere Website verlinkt gassi-kompass.ch, und Google hat einen Teil der Seiten gefunden, aber noch nicht abgeholt, darunter die Kantonsseite Bern und die Themenseiten zu Hundesteuer und Haftpflicht.
- Geändert, Titel: Kantonsseiten heissen «Hunde im Kanton Zürich: Leinenpflicht, Hundesteuer, Hundegesetz» (vorher «Hunderegeln im Kanton Zürich: Leinenpflicht, Haftpflicht, Hundesteuer»). «Hundegesetz» steht nur bei den 15 Kantonen, deren Seite einen Erlass dieses Namens zitiert, die übrigen 11 heissen «…: Leinenpflicht, Hundesteuer, Kurs, Rassen». Französisch «Chiens dans le canton de Vaud : laisse obligatoire, impôt, cours, races», italienisch «Cani nel Cantone Ticino: obbligo di guinzaglio, imposta, corsi, razze». Die französischen und italienischen Titel waren bis 126 Zeichen lang, die Themen standen hinter dem Rand. Auf Deutsch neu ohne «Hunderegeln»: Startseite und Seite des Bundes. Eigene Titel für die sechs Vergleichsseiten auf Deutsch («Listenhunde in der Schweiz: verbotene Hunderassen nach Kanton», «Obligatorische Hundekurse in der Schweiz: Kurspflicht nach Kanton», «Hund anmelden: Gemeinde, AMICUS und Fristen in allen Kantonen», «Hundesteuer in der Schweiz: alle Kantone im Vergleich», «Leinenpflicht im Wald: alle Kantone der Schweiz im Vergleich», «Hundehaftpflicht in der Schweiz: wo sie Pflicht ist, nach Kanton»). Zwei Themen heissen auf Deutsch neu «Obligatorische Hundekurse» und «Listenhunde und verbotene Hunderassen», auch in den Themenlisten und im Pfad: «Hundekurs» stand vorher in keinem Titel, «Listenhunde» in keinem Titel und nur auf zwei Kantonsseiten (Aargau, Basel-Landschaft). Gemeindeseiten und alle Adressen sind unverändert.
- Geändert, Beschreibung: Kantons- und Gemeindeseiten tragen statt eines festen Satzes die Angaben aus den Daten, zum Beispiel «Winterthur: geprüft am 17.11.2026, mit amtlichen Quellen. Hundetaxe: CHF 190 pro Hund und Jahr. Anmeldung: …» (`beschr_aus()`). Keine neue Angabe, jeder Teil steht so in der Datei. Das Prüfdatum steht vorn, weil Leute mit Jahreszahl suchen («Leinenpflicht Zürich 2024»).
- Geändert, Sitemap: `<lastmod>` nennt den Tag der letzten Änderung der Seite statt des Prüfdatums und steht bei jeder Adresse. Vorher trug die Startseite den 17.11.2026, obwohl sie sich am 16.12.2026 geändert hatte, und Themenseiten das älteste Prüfdatum aller Kantone. Der Stand liegt in `data/lastmod.json` (neu, entsteht beim Bauen, gehört in jeden Commit, verträgt Konfliktmarken).
- Geändert, Tafel «Leine im Wald»: Der Stand von heute («Heute keine Leinenpflicht im Wald») und das Datum tragen `data-nosnippet`. Google führt das Skript aus und hätte den Satz noch Tage später als Auszug zeigen können, wenn er nicht mehr stimmt. Das Aussehen ist gleich.
- Neu: `favicon.ico` an der Wurzel (`tools/favicon.js`), weil Googlebot die Adresse abfragte und 404 bekam. Neue Prüfungen in `tests/seiten.js` (Sitemap, Beschreibung, kanonische Adresse, `data-nosnippet`).
- Bewusst nicht gebaut: `x-default`, `llms.txt` (Google: die Suche nutzt solche Dateien nicht), weitere strukturierte Daten, neue Seitenarten. Gründe in `handbuch/generator.md`, «Suchmaschinen».
- Geprüft: `build.py --check` in Ordnung (26 Kantone, 234 Gemeinden, 987 Quellen, keine Übersetzung offen). `node tests/seiten.js`: «In Ordnung: 1105 Seiten in 2 Breiten und die Suche geprüft». `node tests/tippflaechen.js`: 27 Seiten, 3191 Ziele, keines unter 40 Pixeln. 52 Seitenbilder vor und nach dem Umbau: geändert nur deutsche Seiten mit den zwei neuen Themennamen, drei davon bei 390 Pixeln angesehen. Kein Titel und keine Beschreibung doppelt.
- Offen, klein: `/quellen/` verschiebt sich beim Laden stark (0,38 in der Labormessung), `backlog/spaeter.md`.
- Nachtrag 02:31 Uhr, Auftrag von Joss: In der Search Console Indexierung beantragt für elf Seiten: `/be/`, `/zg/`, `/ju/`, `/ow/`, `/ai/`, `/thema/hundesteuer/`, `/thema/haftpflicht/`, `/fr-ch/`, `/fr-ch/thema/hundesteuer/`, `/sg/st-gallen/`, `/vs/sion/` (`/zg/`, `/ow/`, `/vs/sion/` und `/fr-ch/thema/hundesteuer/` kannte Google noch gar nicht). Showcase bei opendata.swiss eingereicht. Mails an die drei Ämter mit Durchsicht (Bern, beide Appenzell, Luzern) mit der Bitte um einen Link entworfen, Joss verschickt sie.

