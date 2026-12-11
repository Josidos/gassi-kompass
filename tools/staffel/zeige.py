#!/usr/bin/env python3
"""Zeigt Gemeindedateien knapp: nur die Texte, die Leserinnen und Leser sehen. Aufruf: zeige.py <Datei> …"""
import json, sys
for pfad in sys.argv[1:]:
    d = json.load(open(pfad, encoding="utf-8"))
    print(f"#### {pfad.split('/data/')[-1]} | {d.get('name')} | {d.get('in_ort')} | aus {d.get('uebersetzt_aus')} {d.get('original', '')}")
    for k in ("einleitung", "hinweis_heute"):
        if d.get(k):
            print(f"   {k}: {d[k]}")
    for z in d.get("freilaufzonen", []) or []:
        print(f"   Zone {z.get('name')} {z.get('marken')}: {z.get('text')}")
    for k in d.get("karten", []):
        m = k.get("mehr") or {}
        zus = (" || " + m.get("titel", "") + ": " + " | ".join(m.get("punkte", []))) if m else ""
        print(f"   [{k.get('titel')}] {k.get('wert')} :: {k.get('text')}{zus}")
