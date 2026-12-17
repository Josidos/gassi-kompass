# Aufgabe des Schreib-Laufs «tf-d»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-d
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-d.json` an, wenn du sie zitierst.

## Freiburg (FR)
- Originalfassung de: `data/kantone/fr.json`
  Abholdienst: fr_hhg (bestehend: HHG), fr_hhr (neu: Reglement über die Hundehaltung FR (SGF 725.31)), fr_jagdg (neu: Jagdgesetz FR (SGF 922.1)), fr_jagdv (neu: Jagdverordnung FR (SGF 922.11)), fr_ruhezonen (neu: Staat Freiburg: Ruhezonen), fr_jagdbanngebiete (neu: Staat Freiburg: Jagdbanngebiete), fr_berra (neu: Staat Freiburg: Wildruhezone La Berra), fr_leine_news (neu: Staat Freiburg: Hunde an der Leine führen), fr_schutzdienst (neu: Staat Freiburg: Schutzdienst im Sportbereich)
- Originalfassung fr: `data/fr-ch/kantone/fr.json`
  Abholdienst: fr_ldch (bestehend: LDCh), fr_rdch (bestehend: RDCh), fr_lcha_fr (neu: Loi sur la chasse FR (RSF 922.1)), fr_ocha_fr (neu: Ordonnance concernant la chasse FR (RSF 922.11)), fr_berra_fr (neu: Etat de Fribourg: zone de tranquillité de la Berra), fr_laisse_fr (neu: Etat de Fribourg: obligation de tenir les chiens en laisse), fr_troupeaux_fr (neu: Grangeneuve: protection des troupeaux)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
