# Aufgabe des Schreib-Laufs «tf-g»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-g
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-g.json` an, wenn du sie zitierst.

## Obwalden (OW)
- Originalfassung de: `data/kantone/ow.json`
  Abholdienst: ow_hug (bestehend: Hundegesetz OW), ow_vetg (bestehend: Veterinärgesetz OW), ow_abvetg (bestehend: AB Veterinärgesetz OW), ow_wildruhe (bestehend: Wildruhezonen OW), ow_jagdg (neu: Gesetz über Jagd, Wild- und Vogelschutz OW (GDB 651.1)), ow_jagdv (neu: Jagdverordnung OW (GDB 651.11)), ow_wildschutzgebiete (neu: Kanton OW: Wildschutzgebiete), ow_schutz_wildtiere (neu: Kanton OW: Zum Schutz der Wildtiere), ow_herdenschutz (neu: Kanton OW: Herdenschutz bei Nutztieren), ow_leine_naturschutz (neu: Kanton OW: Leinenpflicht in Naturschutzzonen)

## Zug (ZG)
- Originalfassung de: `data/kantone/zg.json`
  Abholdienst: zg_vv_tsg (bestehend: VV Tierseuchengesetz ZG), zg_jagdg (neu: Jagdgesetz ZG (BGS 932.1)), zg_jagdv (neu: Jagdverordnung ZG (BGS 932.11)), zg_herdenschutz (neu: Kanton ZG: Herdenschutzmassnahmen), zg_herdenschutz_mb (neu: Kanton ZG: Merkblatt Herdenschutz), zg_hunde_seite (neu: Veterinärdienst ZG: Hunde)

## Basel-Stadt (BS)
- Originalfassung de: `data/kantone/bs.json`
  Abholdienst: bs_hug (bestehend: Hundegesetz BS), bs_huv (bestehend: Hundeverordnung BS), bs_wjg (bestehend: Wildtier- und Jagdgesetz BS), bs_wjv (neu: Wildtier- und Jagdverordnung BS (SG 912.210)), bs_leine_mm (neu: Kanton BS: Medienmitteilung Leinenpflicht 2026)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
