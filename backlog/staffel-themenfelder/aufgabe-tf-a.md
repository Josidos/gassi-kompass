# Aufgabe des Schreib-Laufs «tf-a»

S = der Arbeitsordner der Sitzung ausserhalb des Repositorys (nennt die Nachricht, die dich startet)
Auftragsname: tf-a
Felder: `wild` (BACKLOG.md, Abschnitt 9.6) und `aufgabe` (Abschnitt 9.7), je Kanton beide.

Texte des Abholdienstes liest du mit `python3 tools/abholen.py --text <Schlüssel>` (lange zuerst mit `--auszug`), Texte des Wächters mit `python3 tools/wandel.py --text <Schlüssel> --suche <Wort>`. «bestehend» heisst: Der Schlüssel steht schon in data/quellen.json, du verwendest ihn, wie er ist. «neu» heisst: Du legst die Quelle in `data/quellen/tf-a.json` an, wenn du sie zitierst.

## Zürich (ZH)
- Originalfassung de: `data/kantone/zh.json`
  Abholdienst: zh_hundeg (bestehend: Hundegesetz ZH), zh_huv (neu: Hundeverordnung ZH (LS 554.51), Nachtrag 127), zh_jagdg (neu: Kantonales Jagdgesetz ZH (LS 922.1)), zh_jagdv (neu: Kantonale Jagdverordnung ZH (LS 922.11)), zh_jagd_seite (neu: Kanton ZH: Seite Jagd), zh_jagd_mm (neu: Kanton ZH: Medienmitteilung neues Jagdgesetz (November 2022)), zh_schutzhund (neu: Veterinäramt ZH: Schutzhund melden)
  Hinweis: Die Erlasse liegen als Seite von zh.ch mit verlinkten PDF vor (mehrere Teile im Text). Steht auf der Seite «in Kraft bis» oder ist der Nachtrag überholt, verwendest du die Fassung nicht und meldest es im Bericht.

## Solothurn (SO)
- Originalfassung de: `data/kantone/so.json`
  Abholdienst: so_hundeg (bestehend: Hundegesetz SO), so_hundev (bestehend: Hundeverordnung SO), so_jagdg (neu: Jagdgesetz SO (BGS 626.11)), so_jagdv (neu: Jagdverordnung SO (BGS 626.12)), so_hund_wald (neu: Amt für Wald, Jagd und Fischerei SO: Mit Hund im Wald), so_herdenschutzhunde (neu: Wallierhof SO: Herdenschutzhunde), so_schutzdienst (neu: Amt für Landwirtschaft SO: Schutzdienst mit Hunden)

## Thurgau (TG)
- Originalfassung de: `data/kantone/tg.json`
  Abholdienst: tg_jagdg (neu: Jagdgesetz TG (RB 922.1)), tg_jagdv (neu: Jagdverordnung TG (RB 922.11)), tg_waldzonen (neu: Forstamt TG: Ruhige Waldzonen), tg_herdenschutz (neu: Landwirtschaftsamt TG: Herdenschutz), tg_leine_flyer (neu: Veterinäramt TG: Flyer Leinenpflicht im Wald)
  Wächter: tg_hundeg (bestehend), tg_hundev (bestehend)

Fehlt ein Text (Stand nicht «BEREIT» in `python3 tools/abholen.py --stand`), arbeitest du mit den übrigen und nennst die fehlenden Schlüssel im Bericht.

Schluss-Zeit: nennt die Nachricht, die dich startet.
Schlusszeile für Commits: nennt die Nachricht, die dich startet.
