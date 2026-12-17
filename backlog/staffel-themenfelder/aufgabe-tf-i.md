# Aufgabe des Schreib-Laufs «tf-i»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-i
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-i.json` an, wenn du sie zitierst.

## Waadt (VD)
- Originalfassung fr: `data/fr-ch/kantone/vd.json`
  Abholdienst: vd_lex_239863 (neu: Canton de Vaud, LexFind: acte sur la faune (identifier par le titre: LFaune 922.03 ou RLFaune 922.03.1)), vd_lex_239681 (neu: Canton de Vaud, LexFind: acte sur la faune (identifier par le titre: LFaune 922.03 ou RLFaune 922.03.1)), vd_lex_98668 (neu: Canton de Vaud, LexFind: acte sur la faune (identifier par le titre: LFaune 922.03 ou RLFaune 922.03.1)), vd_lex_184001 (neu: Canton de Vaud, LexFind: acte sur la faune (identifier par le titre: LFaune 922.03 ou RLFaune 922.03.1)), vd_sites_faune (neu: État de Vaud: sites de protection de la faune sauvage), vd_zones_tranquillite (neu: DGE VD: zones de tranquillité, notice explicative), vd_flyer_laisse (neu: DGE VD: flyer chien en laisse), vd_laisse_2026 (neu: État de Vaud, Canton-Communes: chiens en laisse (mars 2026))
  Hinweis: Die vier Texte `vd_lex_…` stammen von LexFind und sind nur nach der Nummer bekannt: Bestimme am Titel, welcher die Loi sur la faune (LFaune, BLV 922.03) und welcher das Règlement (RLFaune, BLV 922.03.1) ist. Vergleiche das Datum «Entrée en vigueur» im Kopf mit dem Stand im Langnamen der bestehenden Quelle `vd_rlfaune` in data/quellen.json. Eine Fassung mit «jusqu'au» oder mit älterem Stand verwendest du nicht. Im Langnamen der neuen Quelle steht «via LexFind». Die Loi sur la police des chiens liegt nicht als Text vor: Für `aufgabe` stützt du dich auf die bestehenden Karten (Schlüssel KARTE) und die Texte hier.

## Genf (GE)
- Originalfassung fr: `data/fr-ch/kantone/ge.json`
  Abholdienst: ge_lchiens (bestehend: LChiens GE), ge_rchiens (bestehend: RChiens GE), ge_lfaune (neu: Loi sur la faune GE (M 5 05)), ge_rfaune (neu: Règlement d'application de la loi sur la faune GE (M 5 05.01)), ge_chien_nature (neu: ge.ch: se promener avec un chien dans la nature)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
