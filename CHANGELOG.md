# Protokoll

## 2027-01-01 (Lauf 08:23): drei neue Gemeinden aus dem Abholdienst

- Neu (620 Gemeinden, Originalfassung Deutsch, je drei Übersetzungen): Lauenen BE (Hundetaxe CHF 80, Tarif Stand 2020; ganzjährige Leinenpflicht Rohr–Lauenensee; kein Baden im Lauenensee; Kot), Münsterlingen TG (Hundesteuer CHF 80 und CHF 130; Meldung AMICUS 10 Tage, Einwohnerdienste 30 Tage; Kotsäcke gratis; Ordnungsbussenverfahren), Niederbipp BE (Hundetaxe CHF 90, Tarif Stand 2016; Kot Art. 32; Busse bis CHF 5'000, Reglement Stand 2009). Texte vom Abholdienst, Abruf 30.12.2026.
- Zurückgestellt: Savosa TI, dünn (Leine im Park Vira, Bellen, Busse; Hundesteuer und Ordinanza sui cani fehlen). Im Vorrat als «duenn», Einträge aus der Abholliste gestrichen.
- Übersetzungen durch den `uebersetzer`, Abnahme: ein Fehler (Parkanlagen als Parkplätze) behoben. Build und Test in Ordnung.
- Nachprüfen nicht gemacht: nichts älter als 120 Tage. Der Wächter meldet viele Quellen als geändert am 30.12.2026 (erster Durchgang nach der Reparatur, vermutlich Grundstand), Prüfung bleibt für die nächsten Läufe, zuerst Zürich (Betreuung und Ausbildung, Inhalt geändert).
- Link-Prüfung und Wächter: kein neuer Durchgang ausgewertet.


Neuster Eintrag zuoberst. Pro Lauf: nachgeprüft, geändert, neu, nicht gelungen.

## 2027-01-02 (Lauf 08:23): Link-Prüfung ausgewertet, eine Quelle ersetzt

- Link-Prüfung vom 1.1.2027 (Nr. 53141129865, erster vollständiger Durchgang seit dem 11.12.2026): 1853 Quellen, 1406 in Ordnung, 7 tot, 36 Verdacht, 404 unklar. Wächter vom 30.12.2026 läuft wieder (Grundstand, 40+ Dateien «fällig», unruhig).
- Geändert: `ag_niederlenz_polizeireglement` zeigt auf `Polizeireglement unterzeichnet 2026.pdf` (niederlenz.ch, abgerufen 2.1.2027, «vom 01.04.2026», § 17 Abs. 3 und 4 wie in der Datei, Busse G35 CHF 100). Angaben unverändert.
- Nicht gelungen: Baden (WebFetch liefert client_error), Cornol (neue «Taxes communales 2027», PDF-Adresse nicht gefunden, Betrag offen), Bürglen und Sisikon (keine Verordnung auf den Seiten). Zofingen Friedhof und Glarus Süd Abfall nicht versucht. Stand in `BACKLOG.md`, Abschnitt 4.
- Abholdienst: Bern und Schwyz weiter ohne Abruf (robots.txt), Vorrat ohne offene Gemeinde. Keine neuen Seiten, keine Gemeinde nachgeprüft.

## 2026-12-31 (Lauf 08:23): Sonderlauf Baustein Partner-Einträge

- Sonderlauf nach Abschnitt 5 (fällig): nur der Baustein, keine Einträge, keine Seite ändert sich (alle gebauten Seiten byte-gleich).
- Neu: `data/partner.json` (leer), Prüfung in `build.py` (`partner_pruefe`, auch bei `--check`), Abschnitt `#partner` auf Kantons- und Gemeindeseite in vier Sprachen (`abschnitt_partner`), geordnet nach Angebot, gekennzeichnet «Partner-Eintrag», Links `rel="sponsored nofollow noopener"`, ohne Skript. `bis` in der Vergangenheit blendet den Eintrag beim nächsten Bau aus.
- Test: `python3 build.py --partner-probe` (Seiten im Speicher mit Probe-Einträgen, nichts veröffentlicht) und neuer Block in `tests/seiten.js`. Handbuch nachgeführt (`generator.md`, `kontakt.md`, `CLAUDE.md`), Vorgabedatei gelöscht.
- Nicht geprüft in diesem Lauf: Nachprüfen und Ausbau (Sonderlauf macht nur den Umbau). Link-Prüfung und Wächter: kein neuer Durchgang abgefragt.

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

