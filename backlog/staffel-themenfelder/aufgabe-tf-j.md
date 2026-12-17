# Aufgabe des Schreib-Laufs «tf-j»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-j
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-j.json` an, wenn du sie zitierst.

## Neuenburg (NE)
- Originalfassung fr: `data/fr-ch/kantone/ne.json`
  Abholdienst: ne_lchiens (bestehend: LChiens NE), ne_relchiens (bestehend: RELChiens NE), ne_lfs (bestehend: LFS NE), ne_relfs (neu: Règlement d'exécution de la loi sur la faune sauvage NE (RSN 922.101)), ne_rch (neu: Règlement de chasse NE (RSN 922.101.1)), ne_rch_2020 (neu: Règlement de chasse NE (RSN 922.101.1), édition RSN2020), ne_reserves (neu: Arrêté fixant le statut des réserves naturelles neuchâteloises (RSN 461.12)), ne_protection_faune (neu: SFFN NE: protection de la faune sauvage), ne_hiver_laisse (neu: Canton NE: période hivernale, tenir les chiens en laisse)
  Hinweis: `ne_rch` und `ne_relfs` sind die geltenden PDF, `ne_rch_2020` ist eine ältere Ausgabe: nur als Wegweiser, nie als Quelle.

## Jura (JU)
- Originalfassung fr: `data/fr-ch/kantone/ju.json`
  Abholdienst: ju_ochasse (bestehend: Ordonnance sur la chasse JU), ju_opa (bestehend: Ordonnance protection des animaux JU), ju_rsju_taxe (bestehend: RSJU 645: taxe des chiens), ju_lchasse (neu: Loi sur la chasse et la protection de la faune sauvage JU (RSJU 922.11)), ju_doubs (neu: Arrêté sur la réserve naturelle du Doubs JU (RSJU 451.311)), ju_reserves (neu: Canton du Jura: réserves naturelles et monuments naturels)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
