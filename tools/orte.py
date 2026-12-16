#!/usr/bin/env python3
"""Erzeugt data/orte.json aus dem Amtlichen Ortschaftenverzeichnis von swisstopo.

    python3 tools/orte.py PFAD/ZUR/DATEI.csv "Stand der Datei"

Die CSV-Datei (Trennzeichen Strichpunkt) kommt von der Action `orte.yml` (tools/orte_holen.py) auf den Zweig
`ortsdaten`. Spalten der Ausgabe vom 1. Dezember 2026: Ortschaftsname, PLZ4, Zusatzziffer, ZIP_ID, Gemeindename,
BFS-Nr, Kantonskürzel, Adressenanteil, E, N, Sprache, Validity. Ältere Ausgaben heissen die Spalte der
Postleitzahl `PLZ` und haben keinen Adressenanteil: Beides wird gelesen. Herausgeber ist das Bundesamt für
Landestopografie swisstopo, die Nutzung ist frei mit Quellenangabe. Zeilen ohne Kanton (Liechtenstein) fallen weg.

Eine Ortschaft mit Postleitzahl steht bei jeder Gemeinde, in die sie hineinreicht, mit dem Anteil ihrer Adressen
in dieser Gemeinde (`Adressenanteil`, zum Beispiel Lyss 3250: 99.09 % Lyss, 0.883 % Kappelen, 0.027 % Aarberg).
Jede dieser Zeilen bleibt ein Eintrag (Ort, Postleitzahl, Gemeinde), wie in den älteren Ausgaben. Welche Gemeinde
die Suche bei einem Ort nennt, entscheidet build.py (ortsindex()).

Koordinaten: Breite und Länge in Grad (WGS84) auf vier Stellen nach dem Komma, aus E (Länge) und N (Breite) der
Datei AMTOVZ_CSV_WGS84.csv. Bekommt das Programm die Datei in LV95 (E und N in Metern), rechnet es mit den
Näherungsformeln von swisstopo um und sagt das im Kopf von data/orte.json. Steht derselbe Eintrag mehrmals in der
Datei (Zusatzziffer), gilt die Zeile mit dem grössten Adressenanteil.

Die Ortssuche braucht aus dieser Datei: Ortsname, Postleitzahl, Gemeinde, Kanton und für «Standort verwenden»
die Koordinaten.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Kantonswechsel, die in der verwendeten Ausgabe des Verzeichnisses noch fehlen.
# BFS-Nummer der Gemeinde -> (neuer Kanton, Beleg). Leer, seit die Ausgabe vom 1. Dezember 2026 Moutier beim
# Kanton Jura führt (BFS-Nummer 6831).
KANTONSWECHSEL = {}


def lv95_zu_wgs84(e, n):
    """Näherungsformeln von swisstopo (Umrechnung LV95 nach WGS84, Genauigkeit rund 1 Meter)."""
    y, x = (e - 2600000) / 1000000, (n - 1200000) / 1000000
    lon = (2.6779094 + 4.728982 * y + 0.791484 * y * x + 0.1306 * y * x * x - 0.0436 * y ** 3) * 100 / 36
    lat = (16.9023892 + 3.238272 * x - 0.270978 * y * y - 0.002528 * x * x - 0.0447 * y * y * x
           - 0.0140 * x ** 3) * 100 / 36
    return lat, lon


def anteil(text):
    try:
        return float((text or "100").replace("%", "").strip())
    except ValueError:
        return 0.0


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 1
    pfad, stand = sys.argv[1], sys.argv[2]
    gemeinden, orte, nachgefuehrt, lv95 = {}, {}, [], False
    with open(pfad, encoding="utf-8-sig", newline="") as f:
        for z in csv.DictReader(f, delimiter=";"):
            kt = z["Kantonskürzel"].strip().lower()
            if not kt:
                continue
            bfs = int(z["BFS-Nr"])
            if bfs in KANTONSWECHSEL and kt != KANTONSWECHSEL[bfs][0]:
                kt = KANTONSWECHSEL[bfs][0]
                if KANTONSWECHSEL[bfs][1] not in nachgefuehrt:
                    nachgefuehrt.append(KANTONSWECHSEL[bfs][1])
            gemeinden[bfs] = [bfs, z["Gemeindename"].strip(), kt]
            e, n = float(z["E"]), float(z["N"])
            if e > 1000:  # LV95 in Metern
                lv95 = True
                lat, lon = lv95_zu_wgs84(e, n)
            else:
                lat, lon = n, e
            plz = (z.get("PLZ4") or z.get("PLZ") or "").strip()
            key = (z["Ortschaftsname"].strip(), plz, bfs)
            a = anteil(z.get("Adressenanteil"))
            if key not in orte or a > orte[key][0]:
                orte[key] = (a, round(lat, 4), round(lon, 4))
    g = [gemeinden[b] for b in sorted(gemeinden)]
    o = [[*k, v[1], v[2]] for k, v in sorted(orte.items(), key=lambda x: (x[0][1], x[0][0], x[0][2]))]
    koord = ("Breite und Länge in Grad (WGS84), umgerechnet aus LV95 mit den Näherungsformeln von swisstopo"
             if lv95 else "Breite und Länge in Grad (WGS84), aus der Datei des Verzeichnisses")
    zeilen = ["{",
              '"quelle": "Amtliches Ortschaftenverzeichnis, Bundesamt für Landestopografie swisstopo",',
              f'"stand": {json.dumps(stand, ensure_ascii=False)},',
              f'"koordinaten": {json.dumps(koord, ensure_ascii=False)},',
              f'"nachgefuehrt": {json.dumps(nachgefuehrt, ensure_ascii=False)},',
              '"gemeinden": [',
              ",\n".join(json.dumps(x, ensure_ascii=False) for x in g),
              "],",
              '"orte": [',
              ",\n".join(json.dumps(x, ensure_ascii=False) for x in o),
              "]",
              "}"]
    (ROOT / "data" / "orte.json").write_text("\n".join(zeilen) + "\n", "utf-8")
    kantone = sorted({x[2] for x in g})
    print(f"data/orte.json: {len(g)} Gemeinden, {len(o)} Orte mit Postleitzahl, {len(kantone)} Kantone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
