#!/usr/bin/env python3
"""Abnahme der Staffel «Themenfelder» (Felder `wild` und `aufgabe` der Kantone).

Sucht jedes Zitat eines Schreib-Laufs aus S/staffel/<auftrag>.json im Text (Abholdienst, Änderungswächter
oder bestehende Karte der Kantonsdatei) und zeigt jedes neue Feld mit seinen Belegen, damit die Sitzung
Satz für Satz vergleichen kann.

Aufruf: python3 tools/staffel/abnahme_feld.py <auftrag> [--kurz] [--nur ZH,SO]
Umgebung: STAFFEL_ORDNER (Arbeitsordner der Sitzung ausserhalb des Repositorys), STAFFEL_REPO (Repository der Sitzung).
Die Felder liest das Programm aus der Arbeitskopie des Schreib-Laufs: S/ak/<auftrag>.
"""
import glob
import json
import os
import re
import subprocess
import sys

S = os.environ.get("STAFFEL_ORDNER", "/tmp/staffel")
R = os.environ.get("STAFFEL_REPO", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
auftrag = sys.argv[1]
AK = f"{S}/ak/{auftrag}"
kurz = "--kurz" in sys.argv
nur = [k.upper() for k in sys.argv[sys.argv.index("--nur") + 1].split(",")] if "--nur" in sys.argv else None
FELDER = ("wild", "aufgabe")


def norm(t):
    t = t.replace("\u00ad", "").replace("\u00a0", " ").replace("\u202f", " ").replace("’", "'")
    return re.sub(r"\s+", " ", t).strip()


def eng(t):
    return re.sub(r"[\s\-‐‑–]+", "", norm(t))


def locker(t):
    return re.sub(r"[^0-9a-zà-ÿ]+", "", norm(t).lower())


_texte = {}


def text(key):
    """(Text, Herkunft, alt): Abholdienst zuerst, dann der Wächter."""
    if key in _texte:
        return _texte[key]
    aus = (None, None, False)
    for zweig in ("abholung", "geliefert"):
        p = subprocess.run([sys.executable, "tools/abholen.py", "--text", key], cwd=R,
                           env=dict(os.environ, ABHOL_ZWEIG=zweig), capture_output=True, text=True)
        if p.returncode == 0 and "Kein Text für" not in p.stdout and len(p.stdout) > 200:
            aus = (p.stdout, "Abholdienst", "ACHTUNG" in p.stdout[:1500])
            break
    if aus[0] is None:
        p = subprocess.run([sys.executable, "tools/wandel.py", "--text", key], cwd=R, capture_output=True, text=True)
        if p.returncode == 0 and "Kein Text für" not in p.stdout and len(p.stdout) > 200:
            aus = (p.stdout, "Wächter", "ACHTUNG" in p.stdout[:1500])
    _texte[key] = aus
    return aus


def zahlen(t):
    aus = set()
    for z in re.findall(r"\d+(?:['’ ]\d{3})*(?:[.,:]\d+)?", t or ""):
        z = re.sub(r"['’ ]", "", z)
        z = re.sub(r"[.,]0+$", "", z)
        if len(re.sub(r"\D", "", z)) >= 2:
            aus.add(z)
    return aus


def sichtbar(o, ohne=()):
    """Alle Texte einer Kantonsdatei ausser den genannten Feldern."""
    aus = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ohne or k in ("quellen", "id", "geprueft", "original", "uebersetzt_aus"):
                continue
            aus += sichtbar(v)
    elif isinstance(o, list):
        for v in o:
            aus += sichtbar(v)
    elif isinstance(o, str):
        aus.append(o)
    return aus


pfad = f"{S}/staffel/{auftrag}.json"
if not os.path.exists(pfad):
    sys.exit(f"Keine Zitate: {pfad} fehlt.")
liste = json.load(open(pfad, encoding="utf-8"))
if nur:
    liste = [e for e in liste if str(e.get("kanton", "")).upper() in nur]
zitate = [e for e in liste if "zitat" in e]
ergebnisse = [e for e in liste if "ergebnis" in e]

quellen = {}
for f in [f"{AK}/data/quellen.json"] + sorted(glob.glob(f"{AK}/data/quellen/*.json")):
    try:
        quellen.update(json.load(open(f, encoding="utf-8")))
    except Exception as e:
        print(f"!! Quellendatei nicht lesbar: {f} ({e})")

print(f"== Abnahme {auftrag}: {len(zitate)} Zitate, {len(ergebnisse)} Ergebnisse")
fehlt = 0
gruppen = {}
for e in zitate:
    gruppen.setdefault((e.get("datei"), e.get("feld")), []).append(e)

for (datei, feld), eintraege in sorted(gruppen.items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
    voll = os.path.join(AK, datei or "")
    if not os.path.exists(voll):
        print(f"\n#### {datei} {feld}: Datei fehlt in der Arbeitskopie")
        continue
    d = json.load(open(voll, encoding="utf-8"))
    f = d.get(feld)
    if not isinstance(f, dict):
        print(f"\n#### {datei} {feld}: Feld fehlt in der Datei, aber {len(eintraege)} Zitate")
        continue
    alt = {}
    try:
        alt = json.loads(subprocess.run(["git", "show", f"HEAD:{datei}"], cwd=R, capture_output=True, text=True).stdout)
    except Exception:
        pass
    karte = norm("\n".join(sichtbar(alt, ohne=FELDER)))
    print(f"\n#### {d.get('kurz')} | {datei} | {feld} | Quellen: {', '.join(f.get('quellen', []))}")
    fremd = set(f) - {"text", "punkte", "quellen"}
    if fremd:
        print(f"   !! unbekannte Schlüssel im Feld: {sorted(fremd)}")
    print(f"   T: {f.get('text')}")
    for i, p in enumerate(f.get("punkte", []) or [], 1):
        print(f"   P{i}: {p}")
    belegt = set()
    benutzt = set()
    for e in eintraege:
        key, z = e.get("schluessel", ""), e.get("zitat", "")
        hinweis = ""
        if key == "KARTE":
            t, woher = karte, "bestehende Karte"
        else:
            t, woher, altert = text(key)
            benutzt.add(key)
            if altert:
                hinweis = " | TEXT ZU ALT (ACHTUNG)"
            if key not in (f.get("quellen") or []):
                hinweis += " | Schlüssel nicht in den Quellen des Felds"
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
        if not urteil.startswith("ok") or hinweis:
            fehlt += 1
        belegt |= zahlen(z)
        if not kurz or not urteil == "ok" or hinweis:
            print(f"   [{urteil}{hinweis}] {e.get('angabe')}\n        <= {key} {e.get('stelle', '')} ({woher}): «{z[:320]}»")
    offen = sorted(zahlen(" ".join([f.get("text", "")] + list(f.get("punkte", []) or []))) - belegt)
    if offen:
        print(f"   !! Zahlen ohne Zitat: {', '.join(offen)}")
    for q in f.get("quellen", []) or []:
        if q not in quellen:
            print(f"   !! Quelle {q} steht in keiner Quellendatei der Arbeitskopie")
        elif q not in benutzt:
            print(f"   !! Quelle {q} hat kein Zitat")
        else:
            print(f"   Q {q}: {quellen[q].get('kurz')} | {quellen[q].get('lang')} | {quellen[q].get('url')}")
    saetze = len(re.findall(r"[.!?](?:\s|$)", f.get("text", ""))) + len(f.get("punkte", []) or [])
    if len(eintraege) < saetze:
        print(f"   !! {saetze} Sätze und Punkte, aber nur {len(eintraege)} Zitate")

print(f"\n== Zitate nicht in Ordnung: {fehlt}")
for e in ergebnisse:
    print(f"-- {e.get('kanton')} {e.get('feld')}: {e.get('ergebnis')} | {', '.join(e.get('dateien') or [])} | {e.get('notiz')}")
