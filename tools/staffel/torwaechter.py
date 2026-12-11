#!/usr/bin/env python3
"""Torwächter der Staffel: Kein Bau mit einer Originalfassung, die die Sitzung nicht abgenommen hat.

--start             merkt sich den gebauten Stand (alle Originalfassungen, deren Seite schon gebaut ist)
--abnehmen a b c    merkt sich die heutige Fassung dieser Gemeinden (Dateiname ohne .json) als abgenommen
--pruefe            Ende mit Fehler, wenn eine neue oder geänderte Originalfassung nicht abgenommen ist
--merke             nach einem gelungenen Bau: der heutige Stand gilt als gebaut
"""
import glob
import hashlib
import json
import os
import sys

S = os.environ.get("STAFFEL_ORDNER", "/tmp/staffel")   # Arbeitsordner der Sitzung, ausserhalb des Repositorys
R = os.environ.get("STAFFEL_REPO", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
GEBAUT = f"{S}/staffel/gebaut.json"
ABGENOMMEN = f"{S}/staffel/abgenommen.json"
os.chdir(R)


def originale():
    aus = {}
    for muster in ("data/gemeinden/*/*.json", "data/fr-ch/gemeinden/*/*.json", "data/it-ch/gemeinden/*/*.json"):
        for p in glob.glob(muster):
            roh = open(p, "rb").read()
            if b'"uebersetzt_aus"' in roh:
                continue
            aus[p] = hashlib.sha1(roh).hexdigest()
    return aus


def seite(p):
    teile = p.split("/")
    vor = "" if teile[1] == "gemeinden" else teile[1] + "/"
    return f"{vor}{teile[-2]}/{teile[-1][:-5]}/index.html"


def lade(pfad):
    return json.load(open(pfad)) if os.path.exists(pfad) else {}


jetzt = originale()
if "--start" in sys.argv:
    json.dump({p: h for p, h in jetzt.items() if os.path.exists(seite(p))}, open(GEBAUT, "w"))
    print(f"Torwächter: {len(lade(GEBAUT))} gebaute Originalfassungen gemerkt, {len(jetzt) - len(lade(GEBAUT))} noch ohne Seite.")
elif "--abnehmen" in sys.argv:
    ab = lade(ABGENOMMEN)
    for name in sys.argv[sys.argv.index("--abnehmen") + 1:]:
        treffer = [p for p in jetzt if os.path.basename(p)[:-5] == name]
        if not treffer:
            print(f"!! {name}: keine Originalfassung gefunden")
        for p in treffer:
            ab[p] = jetzt[p]
            print(f"abgenommen: {p}")
    json.dump(ab, open(ABGENOMMEN, "w"))
elif "--pruefe" in sys.argv:
    gebaut, ab = lade(GEBAUT), lade(ABGENOMMEN)
    offen = [p for p, h in jetzt.items() if gebaut.get(p) != h and ab.get(p) != h]
    if offen:
        print("TORWÄCHTER: nicht abgenommen: " + ", ".join(sorted(offen)))
        sys.exit(1)
    neu = [p for p, h in jetzt.items() if gebaut.get(p) != h]
    print(f"Torwächter: in Ordnung, {len(neu)} neue oder geänderte Originalfassungen im Bau.")
elif "--merke" in sys.argv:
    json.dump(jetzt, open(GEBAUT, "w"))
