# Parallel-Lauf vorrat-6 (Staffel «Vorrat», 11. Dezember 2026)

## Protokoll

- Neu: Thusis (GR), `data/gemeinden/gr/thusis.json`. Hundesteuer CHF 100 und CHF 180 (Webseite Finanzen), Leine und Verbot aus Art. 22 Polizeigesetz (in Kraft 1. Januar 2024), Anmeldung innert 30 Tagen, Ordnungsbussen CHF 50 und CHF 100 (Liste vom 17. August 2026). Abholdienst, Abruf vom 11. Dezember 2026. Neue Quellen: `gr_thusis_polg`, `gr_thusis_hundesteuer`, `gr_thusis_obl`.
- Zu dünn: Klosters (GR). Das Gemeindesteuergesetz (Stand 1. Januar 2021) belegt nur die Hundesteuer (CHF 100, weiterer Hund CHF 150, Vorstand kann der Teuerung anpassen) und die Meldung innert 30 Tagen, die Seite der Einwohnerdienste nur die Zuständigkeit. Keine Regeln zu Leine, Verboten oder Bussen. Keine Datei.
- Ergänzt: Riehen (BS), `data/gemeinden/bs/riehen.json`. Neue Karte Hundetaxe: CHF 150 pro Jahr, weiterer Hund doppelt, 70 Prozent Reduktion bei EL oder Sozialhilfe (Merkblatt Hundesteuer 2026/27, Quelle `bs_steuer`). Karte Wegegebot: Satz aus § 1 Reglement Wildtierschutz Riehen vom 27. Februar 2024 (befestigte Wege nicht verlassen, Hund abseits nicht laufen lassen), neue Quelle `bs_riehen_wildtierschutz`. Der Plan im Anhang ist nur ein Bild ohne lesbare Gebietsnamen, «tagsüber» und Bussen bleiben offen. `geprueft` nicht geändert, Übersetzungen fr und it nachführen.
- Ergänzt: Zug (ZG), `data/gemeinden/zg/zug.json`. Neue Karten Hundetaxe (seit 1. Januar 2020 keine Hundesteuer) und Anmeldung (Erstregistrierung am Empfang Stadthaus, Gubelstrasse 22, oder per E-Mail), neue Quelle `zg_zug_hunde`. `geprueft` nicht geändert, Übersetzungen fr und it nachführen.

## Backlog

- Thusis (GR): Seite angelegt: Hundesteuer, Leine, Verbot auf Spielplätzen und Friedhöfen, Anmeldung und Ordnungsbussen. Abholliste: gr_thusis_v1, gr_thusis_v2, gr_thusis_v3.
- Klosters (GR): zu dünn: Nur Hundesteuer und Meldefrist belegt, Leine, Verbote und Bussen fehlen (Polizeigesetz der Gemeinde nicht abgeholt). Abholliste: gr_klosters_v1, gr_klosters_v2.
  Klickliste: Polizeigesetz der Gemeinde Klosters, Reglemente-Seite https://www.gemeindeklosters.ch/reglemente
- Riehen (BS): Seite ergänzt: Karte Hundetaxe (CHF 150, Merkblatt 2026/27) und Wortlaut des Reglements Wildtierschutz im Wegegebot; Lücke «tagsüber», Bussen und Gebiete laut Plan bleibt offen. Abholliste: bs_riehen_v1, bs_riehen_v2.
- Zug (ZG): Seite ergänzt: Karten Hundetaxe (keine Steuer seit 1. Januar 2020) und Anmeldung; der Stadtratsbeschluss Nr. 20.19 (Leinenpflicht Spielplätze und Seeuferanlagen) bleibt offen, er war nicht abgeholt. Abholliste: zg_zug_v2.
  Klickliste: Stadt Zug, Amtliche Sammlung der Ratsbeschlüsse, Band 15, Stadtratsbeschluss Nr. 20.19 vom 15. Januar 2019
