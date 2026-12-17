# Aufgabe des Schreib-Laufs «tf-h»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-h
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-h.json` an, wenn du sie zitierst.

## Appenzell Ausserrhoden (AR)
- Originalfassung de: `data/kantone/ar.json`
  Abholdienst: ar_hug (bestehend: Hundegesetz AR), ar_huv (bestehend: Hundeverordnung AR), ar_jag (bestehend: Jagdgesetz AR), ar_jav (bestehend: Jagdverordnung AR), ar_wrz (bestehend: Schutzverordnung Wildruhezone AR), ar_wildruhezone (neu: Kanton AR: Wildruhezone), ar_herdenschutz (neu: Amt für Landwirtschaft AR: Herdenschutz), ar_grossraubtiere (neu: Amt für Landwirtschaft AR: Merkblatt Grossraubtiere), ar_leinenpflicht (neu: Veterinäramt AR/AI: Leinenpflicht in beiden Appenzell)

## Appenzell Innerrhoden (AI)
- Originalfassung de: `data/kantone/ai.json`
  Abholdienst: ai_hug (bestehend: Hundegesetz AI), ai_huv (bestehend: Verordnung zum Hundegesetz AI), ai_jav (bestehend: Verordnung zum Jagdgesetz AI), ai_alpv (bestehend: Alpverordnung AI), ai_jagdg (neu: Jagdgesetz AI (GS 922.000)), ai_herdenschutz (neu: Kanton AI: Herdenschutz), ai_wildernde_hunde (neu: Jagdverwaltung AI: Wildernde Hunde)
  Hinweis: Die Seite `ar_leinenpflicht` des Veterinäramts beider Appenzell darfst du für Innerrhoden nur verwenden, wo sie Innerrhoden ausdrücklich nennt.

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
