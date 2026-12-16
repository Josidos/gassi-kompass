#!/usr/bin/env python3
"""Holt das Amtliche Ortschaftenverzeichnis von swisstopo für die Ortssuche und «Standort verwenden».

    python3 tools/orte_holen.py ORDNER

Der Arbeitsplatz des Laufs erreicht data.geo.admin.ch nicht, die Action `orte.yml` schon. Das Skript fragt die
STAC-Schnittstelle des Bundes nach den Dateien des Datensatzes «ch.swisstopo-vd.ortschaftenverzeichnis_plz»,
lädt die CSV-Fassungen des neusten Eintrags (auch aus ZIP-Dateien) und legt sie samt der Antwort der
Schnittstelle (`items.json`) und einer Übersicht (`uebersicht.txt`) in ORDNER. Nur lesend, mit eigener Kennung,
nur von data.geo.admin.ch. Herausgeber: Bundesamt für Landestopografie swisstopo, freie Nutzung mit
Quellenangabe (https://www.swisstopo.admin.ch/ogd-conditions). Aufbereitet wird danach mit tools/orte.py.
"""
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

SERVER = "https://data.geo.admin.ch/"
STAC = SERVER + "api/stac/v0.9/collections/ch.swisstopo-vd.ortschaftenverzeichnis_plz/items"
KOPF = {"User-Agent": "gassi-kompass.ch (Ortsverzeichnis, kontakt@gassi-kompass.ch)"}
GRENZE = 60 * 1024 * 1024  # grössere Dateien (Geodatenbanken) braucht die Ortssuche nicht


def hole(url):
    if not url.startswith(SERVER):
        raise ValueError("fremde Adresse: " + url)
    with urllib.request.urlopen(urllib.request.Request(url, headers=KOPF), timeout=120) as antwort:
        daten = antwort.read(GRENZE + 1)
    if len(daten) > GRENZE:
        raise ValueError("zu gross: " + url)
    return daten


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 1
    ziel = Path(sys.argv[1])
    ziel.mkdir(parents=True, exist_ok=True)
    roh = hole(STAC)
    (ziel / "items.json").write_bytes(roh)
    eintraege = json.loads(roh).get("features", [])
    eintraege.sort(key=lambda e: str(e.get("properties", {}).get("datetime") or e.get("id")), reverse=True)
    zeilen = [f"Abgefragt: {STAC}", f"Einträge: {len(eintraege)}"]
    geholt = 0
    for eintrag in eintraege:
        eigenschaften = eintrag.get("properties", {})
        zeilen.append(f"Eintrag {eintrag.get('id')}, Datum {eigenschaften.get('datetime')}, "
                      f"nachgeführt {eigenschaften.get('updated')}")
        for name, datei in sorted(eintrag.get("assets", {}).items()):
            adresse = datei.get("href", "")
            zeilen.append(f"  Datei {name} ({datei.get('type')}): {adresse}")
            if geholt or "csv" not in (name + adresse).lower():
                continue
            try:
                daten = hole(adresse)
            except Exception as fehler:  # eine Datei, die nicht kommt, hält die anderen nicht auf
                zeilen.append(f"    nicht geholt: {fehler}")
                continue
            inhalte = {}
            if daten[:2] == b"PK":
                with zipfile.ZipFile(io.BytesIO(daten)) as paket:
                    for mitglied in paket.namelist():
                        if mitglied.lower().endswith((".csv", ".txt", ".pdf")) and not mitglied.endswith("/"):
                            inhalte[Path(mitglied).name] = paket.read(mitglied)
            else:
                inhalte[Path(name).name] = daten
            for dateiname, inhalt in sorted(inhalte.items()):
                (ziel / dateiname).write_bytes(inhalt)
                zeilen.append(f"    gespeichert: {dateiname}, {len(inhalt)} Bytes")
                if dateiname.lower().endswith(".csv"):
                    kopf = inhalt[:600].decode("utf-8-sig", "replace").splitlines()[:3]
                    zeilen.extend("      " + z for z in kopf)
        if any(z.strip().startswith("gespeichert") for z in zeilen):
            geholt = 1  # nur der neuste Eintrag mit CSV-Dateien, ältere werden nur genannt
    (ziel / "uebersicht.txt").write_text("\n".join(zeilen) + "\n", "utf-8")
    print("\n".join(zeilen))
    return 0 if geholt else 2


if __name__ == "__main__":
    sys.exit(main())
