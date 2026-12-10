#!/usr/bin/env python3
"""Nachschub für den Abholdienst.

Verschiebt Gemeinden aus dem Vorrat an Dokumentadressen (backlog/adressen.json)
in die Abholliste (backlog/abholliste.json). Der Vorrat stammt aus Lieferungen
anderer Werkzeuge. Was dort zum Inhalt steht, ist ein ungeprüfter Wegweiser.

Aufruf aus dem Wurzelordner:
  python3 tools/nachschub.py             füllt auf, wenn die Abholliste Dokumente für weniger als 12 Gemeinden hat
  python3 tools/nachschub.py 8           dasselbe mit 8 Gemeinden pro Schub (Vorgabe: 8)
  python3 tools/nachschub.py --immer 4   verschiebt die nächsten 4 Gemeinden, auch wenn die Liste voll ist
  python3 tools/nachschub.py --liste     zeigt den Vorrat nach Rang
  python3 tools/nachschub.py --zeige Zermatt   zeigt Dokumente und Hinweise einer Gemeinde

Braucht kein Modell und kein Netz. Danach: python3 tools/abholen.py --pruefe.
"""
import datetime
import json
import os
import re
import sys

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VORRAT = os.path.join(WURZEL, "backlog", "adressen.json")
LISTE = os.path.join(WURZEL, "backlog", "abholliste.json")
GRENZE = 12  # unter so vielen Gemeinden auf der Abholliste wird aufgefüllt
SCHUB = 8
ERLAUBT = re.compile(r"^https://[^/]+\.(ch|swiss)(/|$)")
UMLAUT = {"ä": "ae", "ö": "oe", "ü": "ue", "é": "e", "è": "e", "ê": "e", "à": "a", "â": "a", "ô": "o", "î": "i", "ç": "c"}


def lies(pfad):
    with open(pfad, encoding="utf-8") as f:
        return json.load(f)


def schreib(pfad, daten, einzug):
    with open(pfad, "w", encoding="utf-8") as f:
        f.write(json.dumps(daten, ensure_ascii=False, indent=einzug) + "\n")


def kuerzel(name):
    s = name.lower()
    for a, b in UMLAUT.items():
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]", "", s)


def gemeinden_der_liste(liste):
    return {e.get("fuer", "") for e in liste.values()}


def zeige_liste(vorrat, liste):
    auf_liste = gemeinden_der_liste(liste)
    print(f"Vorrat vom {vorrat.get('stand')}: {len(vorrat['gemeinden'])} Gemeinden. Abholliste: Dokumente für {len(auf_liste)} Gemeinden.")
    for g in sorted(vorrat["gemeinden"], key=lambda g: g["rang"]):
        art = "Ergänzung" if g.get("seite") else "neu"
        zusatz = g.get("grund") or g.get("seit") or ""
        print(f"Rang {g['rang']}\t{g['stand']}\t{g['gemeinde']} ({g['kanton']})\t{art}\t{len(g['dokumente'])} Dokumente\t{zusatz}")


def zeige(vorrat, name):
    for g in vorrat["gemeinden"]:
        if g["gemeinde"].lower() == name.lower():
            print(json.dumps(g, ensure_ascii=False, indent=1))
            return
    print("Nicht im Vorrat:", name)


def schub(vorrat, liste, anzahl):
    heute = datetime.date.today().isoformat()
    adressen = {e["url"] for e in liste.values()}
    offen = sorted((g for g in vorrat["gemeinden"] if g["stand"] == "offen"), key=lambda g: g["rang"])
    bewegt = []
    for g in offen[:anzahl]:
        fuer = f"{g['gemeinde']} ({g['kanton']})"
        stamm = f"{g['kanton'].lower()}_{kuerzel(g['gemeinde'])}_v"
        nr = 0
        for d in g["dokumente"]:
            url = d["url"].replace("http://", "https://", 1)
            if not ERLAUBT.match(url):
                d["nicht_abholbar"] = "Adresse ausserhalb von .ch und .swiss"
                continue
            if url in adressen:
                continue
            nr += 1
            while f"{stamm}{nr}" in liste:
                nr += 1
            eintrag = {"url": url, "fuer": fuer, "sprache": g.get("sprache", "de"), "titel": d["titel"][:140]}
            ueb = d.get("uebersicht", "").replace("http://", "https://", 1)
            if ueb and ERLAUBT.match(ueb) and ueb != url:
                eintrag["uebersicht"] = ueb
            if d.get("art") == "merkblatt":
                eintrag["art"] = "merkblatt"
            liste[f"{stamm}{nr}"] = eintrag
            adressen.add(url)
        g["stand"] = "abholliste"
        g["seit"] = heute
        bewegt.append(f"{fuer}: {nr} Dokumente")
    return bewegt


def main():
    arg = sys.argv[1:]
    vorrat, liste = lies(VORRAT), lies(LISTE)
    if arg[:1] == ["--liste"]:
        return zeige_liste(vorrat, liste)
    if arg[:1] == ["--zeige"] and len(arg) > 1:
        return zeige(vorrat, " ".join(arg[1:]))
    immer = arg[:1] == ["--immer"]
    zahlen = [a for a in arg if a.isdigit()]
    anzahl = int(zahlen[0]) if zahlen else SCHUB
    bestand = len(gemeinden_der_liste(liste))
    if not immer and bestand >= GRENZE:
        print(f"Kein Nachschub nötig: Die Abholliste hat Dokumente für {bestand} Gemeinden (Grenze {GRENZE}).")
        return
    bewegt = schub(vorrat, liste, anzahl)
    if not bewegt:
        print("Der Vorrat hat keine Gemeinde mit Stand «offen» mehr. Neue Adressen kommen aus Lieferungen (backlog/zulieferung.md).")
        return
    schreib(VORRAT, vorrat, 1)
    schreib(LISTE, liste, 2)
    print(f"In die Abholliste verschoben ({len(bewegt)} Gemeinden, {len(liste)} Einträge):")
    for b in bewegt:
        print(" ", b)
    print("Danach: python3 tools/abholen.py --pruefe, committen und pushen. Die Action «Dokumente abholen» holt sie.")


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        pass
