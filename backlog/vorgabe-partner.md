# Vorgabe: Baustein Partner-Einträge von Hundeschulen

Sonderlauf nach `BACKLOG.md`, Abschnitt 5. Regeln: `handbuch/kontakt.md`, «Partner-Einträge von Hundeschulen» (ganz lesen, sie gehen dieser Datei vor).

- Neue Datei `data/partner.json`, beim Bau leer (`[]`). Je Eintrag: `id`, `name`, `ort`, `kanton`, wahlweise `gemeinde`, `link` (https), `angebote` (Liste fester Schlüssel, damit sie in vier Sprachen übersetzt sind), wahlweise `stichworte`, `bis` (Datum).
- Ein eigener Abschnitt auf der Kantonsseite und auf der Gemeindeseite, getrennt von den amtlichen Angaben, sichtbar als «Partner-Eintrag» gekennzeichnet, in allen vier Sprachen, geordnet nach Angebot. Links mit `rel="sponsored nofollow"`. Keine fremden Skripte, keine Wertung.
- Ohne Einträge erscheint nichts: Die Seiten bleiben gleich wie vorher. Ein Eintrag, dessen `bis` vorbei ist, erscheint beim nächsten Bau nicht mehr.
- `build.py --check` prüft Pflichtfelder, https, Kanton und Gemeinde. Dazu ein Test in `tests/seiten.js` mit einem Probe-Eintrag, der nicht veröffentlicht wird. `handbuch/generator.md` nachführen.
- Der Lauf trägt keine Hundeschule ein und erfindet keine. Die Einträge ergänzt Claude in einer Sitzung, nur mit schriftlicher Zusage.
