#!/usr/bin/env python3
"""Sammelt einen Parallel-Lauf der Staffel «Vorrat» ein (handbuch/kette-parallel.md, «Einsammeln»).

- Teil «Protokoll» wird ein Eintrag zuoberst in CHANGELOG.md
- Vorrat backlog/adressen.json: Stand und Grund je Gemeinde
- backlog/gemeinden.md: Zeilen mit genau dieser Gemeinde abhaken oder zurückstellen
- Schlüssel der Abholliste merken (S/staffel/streichen.txt), gestrichen wird am Schluss der Staffel
- Protokoll und Zeile in auftraege.md löschen

Aufruf im Arbeitsbaum der Sitzung: python3 einsammeln.py <auftrag> "<Satz zur Abnahme>"
"""
import json
import os
import re
import sys

S = os.environ.get("STAFFEL_ORDNER", "/tmp/staffel")   # Arbeitsordner der Sitzung, ausserhalb des Repositorys
R = os.environ.get("STAFFEL_REPO", os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
HEUTE = os.environ.get("STAFFEL_TAG") or __import__("datetime").date.today().isoformat()
auftrag = sys.argv[1]
abnahme = sys.argv[2] if len(sys.argv) > 2 else ""
os.chdir(R)

prot_pfad = f"data/protokoll/{auftrag}.md"
prot = open(prot_pfad, encoding="utf-8").read() if os.path.exists(prot_pfad) else ""
teile = re.split(r"(?m)^#+\s*(Protokoll|Backlog)\s*$", prot)
teil = {}
for i in range(1, len(teile) - 1, 2):
    teil[teile[i]] = teile[i + 1].strip()
if not teil and prot.strip():
    teil["Protokoll"] = prot.strip()

liste = []
zp = f"{S}/staffel/{auftrag}.json"
if os.path.exists(zp):
    liste = json.load(open(zp, encoding="utf-8"))
ergebnisse = [e for e in liste if "ergebnis" in e]
n_zitate = len([e for e in liste if "zitat" in e])

wort = {"neu": "neu", "ergaenzt": "ergänzt", "keine_ergaenzung": "keine Ergänzung", "duenn": "zu dünn"}
gruppen = {}
for e in ergebnisse:
    gruppen.setdefault(e["ergebnis"], []).append(e["gemeinde"])
kurz = ", ".join(f"{', '.join(v)} {wort.get(k, k)}" for k, v in gruppen.items()) or "nichts geliefert"

# 1. CHANGELOG
cl = open("CHANGELOG.md", encoding="utf-8").read()
eintrag = f"## {HEUTE}, Parallel-Lauf {auftrag}: {kurz}\n\n"
eintrag += f"- Parallel-Lauf der Staffel «Vorrat» (Unteragent auf Opus, nur aus den Texten des Abholdienstes), eingesammelt von der Sitzung.\n"
if teil.get("Protokoll"):
    eintrag += teil["Protokoll"].rstrip() + "\n"
if abnahme:
    eintrag += f"- Abnahme durch die Sitzung: {abnahme}\n"
pos = cl.index("\n## ") + 1
cl = cl[:pos] + eintrag + "\n" + cl[pos:]
open("CHANGELOG.md", "w", encoding="utf-8").write(cl)

# 2. Vorrat
vor = json.load(open("backlog/adressen.json", encoding="utf-8"))
streichen = []
for e in ergebnisse:
    eintraege = vor["gemeinden"].values() if isinstance(vor["gemeinden"], dict) else vor["gemeinden"]
    treffer = [v for v in eintraege
               if v.get("gemeinde") == e["gemeinde"] and (not e.get("kanton") or v.get("kanton") == e.get("kanton"))]
    if not treffer:
        print(f"!! {e['gemeinde']}: nicht im Vorrat gefunden")
    for v in treffer:
        v["stand"] = "duenn" if e["ergebnis"] == "duenn" else "erledigt"
        v["seit"] = HEUTE
        v["grund"] = (f"{HEUTE}: " if e["ergebnis"] != "duenn" else "") + (e.get("notiz") or wort.get(e["ergebnis"], ""))
    streichen += e.get("abholliste") or []
json.dump(vor, open("backlog/adressen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open("backlog/adressen.json", "a", encoding="utf-8").write("\n")
with open(f"{S}/staffel/streichen.txt", "a", encoding="utf-8") as f:
    for k in streichen:
        f.write(k + "\n")

# 3. backlog/gemeinden.md
gm = open("backlog/gemeinden.md", encoding="utf-8").read().split("\n")
for e in ergebnisse:
    name = e["gemeinde"]
    for i, z in enumerate(gm):
        if not z.startswith("- [ ]") or name not in z:
            continue
        if re.match(rf"- \[ \] {re.escape(name)} \(", z):
            if e["ergebnis"] == "neu":
                gm[i] = z.replace("- [ ]", "- [x]", 1) + f" Erledigt {HEUTE} (Parallel-Lauf {auftrag})."
                print(f"gemeinden.md abgehakt: {name}")
            elif e["ergebnis"] == "duenn":
                gm[i] = z + f" Zurückgestellt {HEUTE}: {e.get('notiz')}"
                print(f"gemeinden.md zurückgestellt: {name}")
        else:
            print(f"?? gemeinden.md Zeile {i + 1} nennt {name} mit anderen zusammen, von Hand: {z[:160]}")
open("backlog/gemeinden.md", "w", encoding="utf-8").write("\n".join(gm))

# 4. Protokoll und Auftrag löschen
if os.path.exists(prot_pfad):
    os.remove(prot_pfad)
am = open("data/protokoll/auftraege.md", encoding="utf-8").read().split("\n")
am = [z for z in am if not z.startswith(f"- {auftrag}:")]
open("data/protokoll/auftraege.md", "w", encoding="utf-8").write("\n".join(am))

print(f"Eingesammelt {auftrag}: {kurz}. Zitate: {n_zitate}. Zu streichen gemerkt: {len(streichen)}.")
if teil.get("Backlog"):
    with open(f"{S}/staffel/backlog-teile.md", "a", encoding="utf-8") as f:
        f.write("\n## " + auftrag + "\n" + teil["Backlog"] + "\n")
    print("--- Teil «Backlog» des Protokolls:")
    print(teil["Backlog"])
