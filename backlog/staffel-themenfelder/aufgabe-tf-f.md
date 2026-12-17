# Aufgabe des Schreib-Laufs «tf-f»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-f
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-f.json` an, wenn du sie zitierst.

## Graubünden (GR)
- Originalfassung de: `data/kantone/gr.json`
  Abholdienst: gr_jagdg (bestehend: Jagdgesetz GR), gr_jagdv (bestehend: Jagdverordnung GR), gr_vetg (bestehend: Veterinärgesetz GR), gr_kjv (neu: Kantonale Jagdverordnung GR (BR 740.010)), gr_jagdhundev (neu: Kantonale Jagdhundeverordnung GR (BR 740.350)), gr_wildschutzv (neu: Verordnung über die Wildschutzgebiete GR (BR 740.200)), gr_jbv (neu: Jagdbetriebsvorschriften GR 2026), gr_herdenschutzhunde (neu: LBBZ GR: Herdenschutzhunde), gr_hsh_wegleitung (neu: Wegleitung Herdenschutzhunde GR 2025)
- Originalfassung it: `data/it-ch/kantone/gr.json`
  Abholdienst: gr_lcc_it (bestehend: Legge sulla caccia GR), gr_ogc_it (bestehend: Ordinanza sulla caccia GR), gr_lvet_it (bestehend: Legge sulla veterinaria GR), gr_occ_it (neu: Ordinanza cantonale sulla caccia GR (CSC 740.010)), gr_cani_caccia_it (neu: Ordinanza cantonale sui cani da caccia GR (CSC 740.350)), gr_ozps_it (neu: Ordinanza relativa alle zone di protezione della selvaggina GR (CSC 740.200)), gr_hsh_istruzioni_it (neu: Istruzioni cani da protezione del bestiame GR 2025)
  Hinweis: `gr_jagdg`, `gr_jagdv`, `gr_lcc_it`, `gr_ogc_it` kommen von LexFind (bestehende Quellen), die neuen Erlasse von gr-lex.gr.ch. Fehlt ein italienischer Text, lässt du die Angabe in beiden Fassungen weg.

## Tessin (TI)
- Originalfassung it: `data/it-ch/kantone/ti.json`
  Abholdienst: ti_lcani_rl (bestehend: LCani TI), ti_rcani (bestehend: RCani TI), ti_lcaccia (neu: Legge sulla caccia TI (Raccolta delle leggi, n. 493)), ti_rcaccia (neu: Regolamento sulla caccia TI (Raccolta delle leggi, n. 494)), ti_lcaccia_w3 (neu: Legge sulla caccia TI (www3)), ti_rcaccia_w3 (neu: Regolamento sulla caccia TI (www3)), ti_cane_greggi (neu: Cantone Ticino, Montagne sicure: cane da protezione delle greggi)
  Hinweis: `ti_lcaccia` und `ti_lcaccia_w3` sind dasselbe Gesetz von zwei Adressen, ebenso `ti_rcaccia` und `ti_rcaccia_w3`: Nimm die Fassung mit lesbarem Text und prüfe den Stand.

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
