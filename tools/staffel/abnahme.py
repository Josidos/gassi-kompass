#!/usr/bin/env python3
"""Abnahme eines Parallel-Laufs der Staffel «Vorrat».

Sucht jedes Zitat aus S/staffel/<auftrag>.json im abgeholten Text, meldet Zahlen
auf der Seite, die in keinem Zitat stehen, und zeigt die Dateien knapp.
Aufruf: python3 abnahme.py <auftrag> [--kurz]
"""
import json
import os
import re
import subprocess
import sys

S = os.environ.get("STAFFEL_ORDNER", "/tmp/staffel")   # Arbeitsordner der Sitzung, ausserhalb des Repositorys
R = os.environ.get("STAFFEL_REPO", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
auftrag = sys.argv[1]
kurz = "--kurz" in sys.argv


def norm(t):
    t = t.replace("­", "").replace(" ", " ").replace(" ", " ")
    return re.sub(r"\s+", " ", t).strip()


def eng(t):
    return re.sub(r"[\s\-‐‑–]+", "", norm(t))


def locker(t):
    return re.sub(r"[^0-9a-zà-ÿ]+", "", norm(t).lower())


_texte = {}


def text(key):
    if key in _texte:
        return _texte[key]
    t = None
    for zweig in ("abholung", "geliefert"):
        env = dict(os.environ, ABHOL_ZWEIG=zweig)
        p = subprocess.run([sys.executable, "tools/abholen.py", "--text", key], cwd=R, env=env,
                           capture_output=True, text=True)
        if p.returncode == 0 and "Kein Text für" not in p.stdout and len(p.stdout) > 200:
            t = p.stdout
            break
    _texte[key] = t
    return t


def zahlen(t):
    aus = set()
    for z in re.findall(r"\d+(?:['’ ]\d{3})*(?:[.,:]\d+)?", t or ""):
        z = re.sub(r"['’ ]", "", z)
        z = re.sub(r"[.,]0+$", "", z)
        if len(re.sub(r"\D", "", z)) >= 2:
            aus.add(z)
    return aus


def felder(d):
    """Alle Texte einer Gemeindedatei, die Leserinnen und Leser sehen."""
    aus = [d.get("einleitung", ""), d.get("hinweis_heute", "")]
    for z in d.get("freilaufzonen", []) or []:
        aus += [z.get("name", ""), z.get("text", "")] + list(z.get("marken", []) or [])
    for k in d.get("karten", []) or []:
        aus += [k.get("wert", ""), k.get("text", "")]
        m = k.get("mehr") or {}
        aus += [m.get("titel", "")] + list(m.get("punkte", []) or [])
    return "\n".join(a for a in aus if a)


pfad = f"{S}/staffel/{auftrag}.json"
if not os.path.exists(pfad):
    sys.exit(f"Keine Zitate: {pfad} fehlt.")
try:
    liste = json.load(open(pfad, encoding="utf-8"))
except Exception as e:
    sys.exit(f"Zitate nicht lesbar: {e}")

nur = sys.argv[sys.argv.index("--nur") + 1].split(",") if "--nur" in sys.argv else None
if nur:
    liste = [e for e in liste if e.get("gemeinde") in nur]
zitate = [e for e in liste if "zitat" in e]
ergebnisse = [e for e in liste if "ergebnis" in e]
je_datei = {}
fehlt = 0
print(f"== Abnahme {auftrag}: {len(zitate)} Zitate, {len(ergebnisse)} Ergebnisse")
for e in zitate:
    t = text(e.get("schluessel", ""))
    z = e.get("zitat", "")
    if t is None:
        urteil = "KEIN TEXT"
    elif len(norm(z)) < 12:
        urteil = "ZU KURZ"
    elif norm(z) in norm(t):
        urteil = "ok"
    elif eng(z) in eng(t):
        urteil = "ok (Leerraum)"
    elif locker(z) in locker(t):
        urteil = "ok (locker)"
    else:
        urteil = "FEHLT"
    if not urteil.startswith("ok"):
        fehlt += 1
    scan = ""
    if t and "Scan" in t[:1500]:
        scan = " | Scan, am Bild geprüft" if e.get("scan_am_bild_geprueft") else " | SCAN OHNE BILDPRÜFUNG"
    je_datei.setdefault(e.get("datei"), []).append(e)
    if not kurz or not urteil == "ok" or "OHNE" in scan:
        print(f"[{urteil}{scan}] {e.get('gemeinde')} / {e.get('karte')}: {e.get('angabe')}  <= {e.get('schluessel')} {e.get('stelle', '')}: «{z[:150]}»")
print(f"== Zitate nicht gefunden: {fehlt}")

for e in ergebnisse:
    print(f"-- {e.get('gemeinde')} ({e.get('kanton')}): {e.get('ergebnis')} | {e.get('datei')} | {e.get('notiz')} | Abholliste: {', '.join(e.get('abholliste') or [])}")

quellen = {}
qp = f"{R}/data/quellen/{auftrag}.json"
if os.path.exists(qp):
    quellen = json.load(open(qp, encoding="utf-8"))
alle_q = {}
for f in [f"{R}/data/quellen.json"] + [os.path.join(f"{R}/data/quellen", x) for x in sorted(os.listdir(f"{R}/data/quellen"))]:
    try:
        alle_q.update(json.load(open(f, encoding="utf-8")))
    except Exception:
        pass

for e in ergebnisse:
    datei = e.get("datei")
    if not datei:
        continue
    voll = os.path.join(R, datei)
    if not os.path.exists(voll):
        print(f"!! {datei} liegt nicht im Arbeitsbaum der Sitzung (noch nicht gepullt?)")
        continue
    d = json.load(open(voll, encoding="utf-8"))
    sicht = felder(d)
    belegt = set()
    for q in je_datei.get(datei, []):
        belegt |= zahlen(q.get("zitat", ""))
    offen = sorted(zahlen(sicht) - belegt)
    print(f"\n#### {datei} | {d.get('name')} | bfs {d.get('bfs')} | geprueft {d.get('geprueft')} | {len(d.get('karten', []))} Karten")
    if offen:
        print(f"   Zahlen ohne Zitat: {', '.join(offen)}")
    if d.get("einleitung"):
        print(f"   Einleitung: {d['einleitung']}")
    if d.get("hinweis_heute"):
        print(f"   Hinweis heute: {d['hinweis_heute']}")
    for z in d.get("freilaufzonen", []) or []:
        print(f"   Zone {z.get('name')}: {z.get('text')}")
    benutzt = set(d.get("freilaufzonen_quellen", []) or [])
    for k in d.get("karten", []):
        benutzt |= set(k.get("quellen", []))
        mehr = k.get("mehr") or {}
        zus = (" || " + " | ".join(mehr.get("punkte", []))) if mehr else ""
        print(f"   [{k.get('titel')}] {k.get('wert')} :: {k.get('text')}{zus}  ({', '.join(k.get('quellen', []))})")
    for q in sorted(benutzt):
        qq = alle_q.get(q)
        if qq is None:
            print(f"   !! Quelle {q} fehlt in den Quellendateien")
        elif q in quellen:
            print(f"   Quelle {q}: {qq.get('lang')} | {qq.get('url')}" + (f" | Übersicht {qq.get('uebersicht')}" if qq.get("uebersicht") else ""))
