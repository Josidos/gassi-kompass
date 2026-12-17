# Aufgabe des Schreib-Laufs «tf-c»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-c
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-c.json` an, wenn du sie zitierst.

## Bern (BE)
- Originalfassung de: `data/kantone/be.json`
  Abholdienst: be_hug (bestehend: Hundegesetz BE), be_thv (bestehend: Tierschutz- und Hundeverordnung BE), be_wtschv (bestehend: Wildtierschutzverordnung BE), be_jwg (neu: Gesetz über Jagd und Wildtierschutz BE (BSG 922.11)), be_jav (neu: Jagdverordnung BE (BSG 922.111)), be_jagd_dv (neu: Direktionsverordnung über die Jagd BE (BSG 922.111.1)), be_herdenschutz (neu: Kanton BE: Herdenschutz), be_wildtiere_mm (neu: Kanton BE: Wildtiere vor Störungen schützen (Medienmitteilung))
- Originalfassung fr: `data/fr-ch/kantone/be.json`
  Abholdienst: be_lchiens_fr (bestehend: Loi sur les chiens BE), be_opac_fr (bestehend: OPAC BE), be_opfs_fr (bestehend: OPFS BE), be_lch_fr (neu: Loi sur la chasse et la protection de la faune sauvage BE (RSB 922.11)), be_och_fr (neu: Ordonnance sur la chasse BE (RSB 922.111)), be_odch_fr (neu: Ordonnance de Direction sur la chasse BE (RSB 922.111.1)), be_troupeaux_fr (neu: Canton de Berne: protection des troupeaux)
  Hinweis: Für die französische Fassung zählen nur die französischen Texte, für die deutsche nur die deutschen.

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
