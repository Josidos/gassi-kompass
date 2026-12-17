# Aufgabe des Schreib-Laufs «tf-b»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-b
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-b.json` an, wenn du sie zitierst.

## Schaffhausen (SH)
- Originalfassung de: `data/kantone/sh.json`
  Abholdienst: sh_jagdg (neu: Jagdgesetz SH (SHR 922.100)), sh_jagdv (neu: Jagdverordnung SH (SHR 922.101))
  Wächter: sh_hundeg (bestehend), sh_hundev (bestehend)

## Schwyz (SZ)
- Originalfassung de: `data/kantone/sz.json`
  Abholdienst: sz_hug (bestehend: Hundegesetz SZ), sz_jwg (neu: Jagd- und Wildschutzgesetz SZ (SRSZ 761.100)), sz_jwv (neu: Jagd- und Wildschutzverordnung SZ (SRSZ 761.111)), sz_jagdbann_mythen (neu: Kanton SZ: Jagdbanngebiet Mythen, Regeln), sz_jagdbann_silberen (neu: Kanton SZ: Jagdbanngebiet Silberen-Jägern-Bödmerenwald), sz_herdenschutz (neu: Amt für Landwirtschaft SZ: Herdenschutz), sz_hsh_wegleitung (neu: Kanton SZ: Wegleitung Herdenschutzhundewesen)
  Hinweis: `sz_jwv` kann den Stand einer künftigen Fassung tragen (1. Februar 2027). Verwende nur, was heute gilt. Ist das nicht erkennbar: weglassen und im Bericht melden.

## Uri (UR)
- Originalfassung de: `data/kantone/ur.json`
  Abholdienst: ur_kjsv (bestehend: Jagdverordnung UR), ur_vetv (bestehend: Veterinärverordnung UR), ur_vetr (bestehend: Veterinärreglement UR), ur_jbv (neu: Jagdbetriebsvorschriften UR (RB 40.3121)), ur_wildruhezonen (neu: Kanton UR: Wildruhezonen), ur_herdenschutz (neu: Kanton UR: Herdenschutz), ur_herdenschutzhund_mm (neu: Kanton UR: Der unbekannte Herdenschutzhund)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
