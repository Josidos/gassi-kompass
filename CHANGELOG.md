# Protokoll

Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

## 2026-12-30 (Sitzung, abends): Prüfungen repariert, Vorrat gefüllt

- Auftrag von Joss: Der Automatismus soll wieder laufen. Link-Prüfung (Grenze 20 Minuten) und Änderungswächter (Grenze 30 Minuten) brachen seit dem 18. und 21.12.2026 an der Zeitgrenze ab, zuletzt erfolgreich am 11. und 14.12.2026.
- Geändert: `tools/links.py` und `tools/wandel.py` mischen die Reihenfolge der Quellen (vorher standen die Quellen eines Servers hintereinander und seine Sperre blockierte alle Arbeiter), Zeitgrenze je 120 Minuten. Beide Actions laufen neu auch, wenn sich ihr Skript oder ihre Datei auf `main` ändert.
- Vorrat: neun Gemeinden aus der tiefen Suche vom 19.12.2026 in die Abholliste verschoben: Lauenen, Niederbipp, Dällikon, Hochfelden, Münsterlingen, Dägerlen, Savosa, Arogno, Henniez. Ob drei lokale Angaben belegt sind, ist offen: Der Lauf entscheidet nach den Qualitätsregeln.
- Bestellt: Baustein für Partner-Einträge als fälliger Sonderlauf (`backlog/vorgabe-partner.md`), weil erste Zusagen von Hundeschulen da sind.
- Keine Angabe auf der Website geändert.

## 2026-12-30 (Lauf 08:23): Arbon-Quelle ersetzt, Wächter und Link-Prüfung weiter abgebrochen

- Link-Prüfung vom 25.12.2026 und Wächter vom 28.12.2026: beide von GitHub abgebrochen («cancelled»). Link-Prüfung drei Durchgänge ohne Ergebnis (18.12., 25.12.), Wächter zwei (21.12., 28.12.). Nicht selbst ausgelöst, im Bericht an Joss.
- Geändert: Quelle `tg_arbon_broschuere` zeigt jetzt auf die Fassung «ab Januar 2025» (arbon.ch, assets/2787, abgerufen 30.12.2026). Angaben unverändert und bestätigt: CHF 100 erster, CHF 150 weiterer Hund, Wald 1. April bis 31. Juli, Anmeldung bei der Gemeinde innert 14 Tagen.
- Nachgeprüft: Volketswil Seite Hundeabgabe (CHF 180, davon Kantonsanteil CHF 30, halbe Abgabe nach 30. Juni) stimmt. Anmeldegebühr CHF 20 steht nicht auf dieser Seite und bleibt unaufgenommen. `geprueft` nicht gesetzt.
- Abholdienst: Bern (be_troupeaux_fr, be_wildtiere_mm) BEREIT, trägt `wild` weiter nicht. Vorrat ohne offene Gemeinde. Keine neuen Seiten.

## 2026-12-28 (Lauf 08:23): Stichprobe, Wächter und Link-Prüfung abgebrochen

- Link-Prüfung vom 25.12.2026 (Nr. 51778717958) und Änderungswächter vom 21.12.2026 (Nr. 50786992979): beide von GitHub abgebrochen («cancelled»). Link-Prüfung zum zweiten Mal hintereinander ohne Ergebnis (18.12. und 25.12.), letzter Wächter-Stand 14.12.2026. Nicht selbst ausgelöst, im Bericht an Joss.
- Nachgeprüft (nur Angaben, `geprueft` nicht gesetzt): Arbon: Die Broschüre «ab Januar 2025» (arbon.ch, assets/2787) bestätigt CHF 100 und CHF 150, Leinenorte, Wald 1. April bis 31. Juli und Anmeldung bei der Gemeinde, die Datei stimmt. Die Quelle `tg_arbon_broschuere` zeigt noch auf die Fassung von 2017, Austausch der Adresse offen. Volketswil: Polizeiverordnung (Art. 5, Art. 25) und Seite «Hundehaltung» (Wald 1. April bis 31. Juli, 50 m) stimmen. Die Seite Hundeabgabe liess WebFetch nicht zu (PROVENANCE_REQUIRED), darum nicht abgeglichen. Neu auf der Seite «Hundehaltung»: Anmeldegebühr CHF 20, in der Datei nicht vorhanden, noch nicht aufgenommen.
- Abholdienst: Bern (3 BEREIT) trägt `wild` weiter nicht, Vorrat ohne offene Gemeinde, nichts Neues. Keine Daten geändert.

## 2026-12-23 (Lauf 08:23): Bern `wild` nicht belegbar, Stichprobe

- Abholdienst: Bern `be_herdenschutz`, `be_troupeaux_fr`, `be_wildtiere_mm` sind BEREIT, die Wildtierschutzverordnung (`be_wtschv`, belex) bleibt FEHLER (robots.txt nicht lesbar), auch WebFetch auf belex wurde mit ROBOTS_UNREACHABLE abgewiesen. Der Text des Wächters ist vom 30.11.2026 (23 Tage) und gilt nicht als abgerufen.
- Bern `wild` bleibt zurückgestellt: Medienmitteilung vom 25.11.2024 (Leinenpflicht in Wildschutzgebieten, je Gebiet in Anhang 2) und Seite «Herdenschutz» tragen allein kein Feld, eine französische Originalfassung fehlt (keine französische Mitteilung gefunden). Keine Daten geändert.
- Stichprobe (Wächter meldete Änderungen): Kriens (CHF 120, Wachhund CHF 60, Hofhund CHF 40, Anmeldung Einwohnerkontrolle, halbe Steuer ab 6 Monaten nach 30. Juni) und Zofingen (Anmeldung innert 10 Tagen) stimmen. Andermatt: Seite nennt keine Beträge, sie stehen in der Verordnung (PDF, nicht neu abgerufen). Naters: Seite lieferte client_error. `geprueft` bei keiner Datei gesetzt, weil nicht jede Quelle abgerufen.
- Link-Prüfung vom 18.12.2026 weiter abgebrochen, kein neuer Durchgang vorhanden (letzter erfolgreicher 11.12.2026). Zweite Woche ohne Ergebnis: im Bericht.

## 2026-12-19: Fünf neue Gemeinden (Stapel neu6)

- Neu: Andeer und Untervaz (GR), Zeiningen (AG), Poliez-Pittet und Payerne (VD) in vier Sprachen. 617 Gemeinden.
- Nachgeprüft: 31 Kandidaten aus der tiefen Suche, 10 Entwürfe beim Prüfer, 5 freigegeben (3 mit Korrektur). Payerne: Genehmigung 6. Dezember 2022 am Stempelbild gelesen.
- Nicht gelungen: 26 Gemeinden mit weniger als 3 lokalen Angaben (u. a. Truttikon, Strengelbach, Altnau, Iseltwald, Wegenstetten nach Prüfer).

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

