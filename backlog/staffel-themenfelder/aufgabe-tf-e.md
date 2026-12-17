# Aufgabe des Schreib-Laufs «tf-e»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-e
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-e.json` an, wenn du sie zitierst.

## Wallis (VS)
- Originalfassung de: `data/kantone/vs.json`
  Abholdienst: vs_agtschg (bestehend: AGTSchG VS), vs_kursv (bestehend: Ausbildungsverordnung VS), vs_steuerregl (bestehend: Hundesteuer-Reglement VS), vs_jagdg (neu: Jagdgesetz VS (SGS 922.1)), vs_jagdv (neu: Ausführungsreglement zum Jagdgesetz VS (SGS 922.100)), vs_jagdbeschluss (neu: Beschluss über die Ausübung der Jagd im Wallis 2026-2027 (SGS 922.110))
- Originalfassung fr: `data/fr-ch/kantone/vs.json`
  Abholdienst: vs_reglement_impot (bestehend: Règlement impôt chiens VS), vs_lalpa_fr (neu: Loi d'application de la loi fédérale sur la protection des animaux VS (RS 455.1)), vs_lchasse_fr (neu: Loi sur la chasse VS (RS 922.1)), vs_rchasse_fr (neu: Règlement d'exécution de la loi sur la chasse VS (RS 922.100)), vs_arrete_chasse_fr (neu: Arrêté sur l'exercice de la chasse en Valais 2026-2027 (RS 922.110))

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
