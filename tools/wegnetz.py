#!/usr/bin/env python3
"""Wegnetz für den Gassi-Planer der Gassi-Karte (Entwurf vom 18. Dezember 2026).

Grundlage ist swissTLM3D von swisstopo (frei, auch kommerziell, Quellenangabe «© swisstopo»), als GeoPackage für die
ganze Schweiz (rund 4,8 GB gepackt). Der Arbeitsplatz lädt das nicht herunter: Die Action .github/workflows/wegnetz.yml
holt die Datei, ruft dieses Skript auf und legt das Ergebnis auf den Zweig `wegnetz`.

  python3 tools/wegnetz.py --erkunden <datei.gpkg>
      druckt Ebenen, Spalten und die Werte von objektart: zum Prüfen des Schemas, bevor gebaut wird
  python3 tools/wegnetz.py --bauen <datei.gpkg> <ausgabe> [--gebiet E1,N1,E2,N2]
  python3 tools/wegnetz.py --grenze <swissboundaries3d.gpkg> <ausgabe>/grenze.json
      Landesgrenze der Schweiz aus swissBOUNDARIES3D, auf 25 m vereinfacht, in LV95 (ganze Meter):
      {"v": 1, "f": [[[E0, N0, dE1, dN1, ...], [Loch...]], ...]}  je Fläche Aussenring und Löcher
      schreibt je Kachel von 5 km (LV95) eine Datei <ausgabe>/<e>_<n>.json und <ausgabe>/index.json

Kachelformat (ganze Meter in LV95, Kachel = Lage des ersten Punkts einer Kante):
  {"v": 2, "k": [[id, flags, laenge, auf, ab, E0, N0, dE1, dN1, dE2, dN2, ...], ...]}
  id: Nummer der Kante. Eine Kante steht in jeder Kachel, die sie berührt; der Planer nimmt sie nur einmal.
  laenge: Länge der Linie vor dem Vereinfachen. auf/ab in Dezimetern.
  flags: 1 Wald, 2 am Wasser, 4 Park oder Grünanlage, 8 Wanderweg, 16 Naturbelag, 32 kleine Strasse, 64 grosse Strasse
  auf/ab: Höhenmeter bergauf und bergab in Richtung der Punkte, aus den Höhen von swissTLM3D.
Die Knoten des Netzes sind die Endpunkte der Kanten, auf den Meter gerundet. So passen die Kacheln am Rand zusammen.

Braucht: shapely (pip install shapely). Liest das GeoPackage mit sqlite3, ohne GDAL.
"""
import json
import math
import sqlite3
import struct
import sys
from collections import Counter, defaultdict
from pathlib import Path

KACHEL = 5000
# Was nicht zu Fuss geht. Die Namen prüft --erkunden, bevor gebaut wird.
OHNE = {"autobahn", "autostrasse", "ausfahrt", "einfahrt", "autozug", "faehre", "fähre", "raststaette", "raststätte",
        "dienstzufahrt", "verbindung", "klettersteig"}
GROSS = {"10m strasse", "8m strasse", "6m strasse"}
KLEIN = {"4m strasse", "3m strasse"}
WALD = {"wald", "wald offen", "gebueschwald", "gebüschwald"}
PARK = {"oeffentliches parkareal"}  # aus tlm_areale_nutzungsareal
WASSER_ABSTAND = 60  # Meter: so nah am Ufer zählt ein Weg als «am Wasser»


def ebene(con, *woerter):
    """Name der Ebene, deren Name alle Wörter enthält (Gross- und Kleinschreibung egal)."""
    namen = [r[0] for r in con.execute("SELECT table_name FROM gpkg_contents WHERE data_type='features'")]
    treffer = [n for n in namen if all(w in n.lower() for w in woerter)]
    if not treffer:
        raise SystemExit(f"Keine Ebene mit {woerter}. Vorhanden: {', '.join(sorted(namen))}")
    return min(treffer, key=len)


def geom_spalte(con, tabelle):
    return con.execute("SELECT column_name FROM gpkg_geometry_columns WHERE table_name=?", (tabelle,)).fetchone()[0]


def spalten(con, tabelle):
    return [r[1] for r in con.execute(f'PRAGMA table_info("{tabelle}")')]


def wkb(blob):
    """GeoPackage-Geometrie ohne Kopf, als WKB."""
    if blob is None or blob[:2] != b"GP":
        return None
    flags = blob[3]
    hull = {0: 0, 1: 32, 2: 48, 3: 48, 4: 64}[(flags >> 1) & 7]
    return blob[8 + hull:]


def lies(con, tabelle, wo="", gebiet=None, extra=()):
    """Zeilen (Werte der Spalten in extra, WKB) einer Ebene, wahlweise nur im Rechteck gebiet (über den R-Baum)."""
    g = geom_spalte(con, tabelle)
    sp = ", ".join(f'"{s}"' for s in extra)
    sql = f'SELECT {sp + ", " if sp else ""}"{g}" FROM "{tabelle}" AS t'
    bed = [wo] if wo else []
    if gebiet:
        rtree = f"rtree_{tabelle}_{g}"
        pk = next(r[1] for r in con.execute(f'PRAGMA table_info("{tabelle}")') if r[5] == 1)
        sql += f' JOIN "{rtree}" AS r ON r.id = t."{pk}"'
        bed.append(f"r.maxx >= {gebiet[0]} AND r.minx <= {gebiet[2]} AND r.maxy >= {gebiet[1]} AND r.miny <= {gebiet[3]}")
    if bed:
        sql += " WHERE " + " AND ".join(bed)
    for zeile in con.execute(sql):
        yield zeile[:-1], wkb(zeile[-1])


def erkunden(pfad):
    con = sqlite3.connect(f"file:{pfad}?mode=ro", uri=True)
    for (n,) in con.execute("SELECT table_name FROM gpkg_contents WHERE data_type='features' ORDER BY 1"):
        anzahl = con.execute(f'SELECT count(*) FROM "{n}"').fetchone()[0]
        sp = spalten(con, n)
        print(f"\n== {n} ({anzahl} Objekte)\n   Spalten: {', '.join(sp)}")
        for s in sp:
            if s.lower() in ("objektart", "wanderwege", "belagsart", "kunstbaute", "verkehrsbeschraenkung", "verlauf"):
                werte = con.execute(f'SELECT "{s}", count(*) FROM "{n}" GROUP BY 1 ORDER BY 2 DESC LIMIT 40').fetchall()
                print(f"   {s}: " + "; ".join(f"{w}={c}" for w, c in werte))


def bauen(pfad, ziel, gebiet=None):
    from shapely import STRtree, from_wkb, force_2d, intersection, union_all
    from shapely.geometry import LineString

    con = sqlite3.connect(f"file:{pfad}?mode=ro", uri=True)
    t_str = ebene(con, "strasse")
    t_bb = ebene(con, "bodenbedeckung")
    t_fz = ebene(con, "nutzungsareal")
    t_see = ebene(con, "stehendes")
    sp = {s.lower(): s for s in spalten(con, t_str)}
    felder = [sp["objektart"]] + [sp[s] for s in ("wanderwege", "belagsart") if s in sp]

    def flaechen(tabelle, arten):
        s = {x.lower(): x for x in spalten(con, tabelle)}["objektart"]
        out = []
        for (art,), b in lies(con, tabelle, gebiet=gebiet, extra=[s]):
            if b and str(art).lower() in arten:
                out.append(force_2d(from_wkb(b)))
        return out

    wald = flaechen(t_bb, WALD)
    park = flaechen(t_fz, PARK)
    # Wasser auch knapp ausserhalb des Gebiets, sonst fehlt «am Wasser» am Rand
    wgebiet = None if gebiet is None else [gebiet[0] - WASSER_ABSTAND, gebiet[1] - WASSER_ABSTAND,
                                           gebiet[2] + WASSER_ABSTAND, gebiet[3] + WASSER_ABSTAND]
    wasser = [force_2d(from_wkb(b)).boundary for _, b in lies(con, t_see, gebiet=wgebiet) if b]
    t_fl = None
    try:
        t_fl = ebene(con, "fliessgewaesser")
    except SystemExit:
        pass
    if t_fl:  # nur Flüsse und Bäche mit Namen und an der Oberfläche, keine Trockenrinnen, Leitungen, Eindolungen
        sfl = {x.lower(): x for x in spalten(con, t_fl)}
        wasser += [force_2d(from_wkb(b)) for _, b in lies(con, t_fl, gebiet=wgebiet,
                   wo=f'"{sfl["objektart"]}" = \'Fliessgewaesser\' AND "{sfl["name"]}" IS NOT NULL'
                      f' AND lower(coalesce("{sfl["verlauf"]}", \'\')) NOT LIKE \'%unterirdisch%\''
                      f' AND lower(coalesce("{sfl["verlauf"]}", \'\')) NOT LIKE \'%eingedolt%\'') if b]
    print(f"Wald {len(wald)}, Park {len(park)}, Wasser {len(wasser)} Objekte")
    baum = {k: (STRtree(v) if v else None, v) for k, v in (("wald", wald), ("park", park), ("wasser", wasser))}

    def anteil(linie, k):
        tr, liste = baum[k]
        if tr is None:
            return 0
        laenge = linie.length or 1
        if k == "wasser":
            return 1 if len(tr.query(linie, predicate="dwithin", distance=WASSER_ABSTAND)) else 0
        ids = tr.query(linie, predicate="intersects")
        if not len(ids):
            return 0
        # Vereinigung, damit überlappende Flächen nicht doppelt zählen
        flaeche = liste[ids[0]] if len(ids) == 1 else union_all([liste[i] for i in ids])
        return intersection(linie, flaeche).length / laenge

    kacheln = defaultdict(list)
    arten = Counter()
    nummer = 0
    for werte, b in lies(con, t_str, gebiet=gebiet, extra=felder):
        if not b:
            continue
        art = str(werte[0]).lower()
        arten[art] += 1
        if art in OHNE:
            continue
        if str(dict(zip((f.lower() for f in felder), werte)).get("wanderwege") or "").lower() == "alpinwanderweg":
            continue  # Alpinwanderwege sind keine Gassiwege
        g = from_wkb(b)
        teile = list(g.geoms) if g.geom_type.startswith("Multi") else [g]
        for teil in teile:
            pkt = list(teil.coords)
            if len(pkt) < 2:
                continue
            auf = ab = 0.0
            if len(pkt[0]) > 2:
                for p, q in zip(pkt, pkt[1:]):
                    d = q[2] - p[2]
                    if d > 0:
                        auf += d
                    else:
                        ab -= d
            original = LineString([(p[0], p[1]) for p in pkt])
            flach = original.simplify(1.5)
            flags = 0
            if anteil(flach, "wald") > 0.5:
                flags |= 1
            if anteil(flach, "wasser"):
                flags |= 2
            if anteil(flach, "park") > 0.5:
                flags |= 4
            daten = dict(zip((f.lower() for f in felder), werte))
            ww, belag = daten.get("wanderwege"), daten.get("belagsart")
            if ww and str(ww).lower() not in ("keine", "k_w", "none", "0"):
                flags |= 8
            if belag and str(belag).lower().startswith("natur"):
                flags |= 16
            if art in KLEIN:
                flags |= 32
            if art in GROSS:
                flags |= 64
            xy = [(round(x), round(y)) for x, y in flach.coords]
            nummer += 1
            zeile = [nummer, flags, round(original.length), round(auf * 10), round(ab * 10), xy[0][0], xy[0][1]]
            for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
                zeile += [x1 - x0, y1 - y0]
            e1, n1, e2, n2 = flach.bounds
            for e in range(int(e1 // KACHEL), int(e2 // KACHEL) + 1):
                for n in range(int(n1 // KACHEL), int(n2 // KACHEL) + 1):
                    kacheln[(e, n)].append(zeile)
    ziel = Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    groesse = 0
    for (e, n), kanten in kacheln.items():
        text = json.dumps({"v": 2, "k": kanten}, separators=(",", ":"))
        (ziel / f"{e}_{n}.json").write_text(text, "utf-8")
        groesse += len(text)
    (ziel / "index.json").write_text(json.dumps({"v": 2, "kachel": KACHEL, "da": sorted(f"{e}_{n}" for e, n in kacheln)},
                                                separators=(",", ":")), "utf-8")
    print("Arten:", "; ".join(f"{a}={c}" for a, c in arten.most_common()))
    print(f"{len(kacheln)} Kacheln, {nummer} Kanten, {groesse / 1e6:.1f} MB")


def grenze(pfad, ziel):
    """Landesgebiet der Schweiz (ohne Liechtenstein, mit den Enklaven als Löcher) für die Gassi-Karte."""
    from shapely import from_wkb, force_2d, union_all
    con = sqlite3.connect(f"file:{pfad}?mode=ro", uri=True)
    t = ebene(con, "landesgebiet")
    sp = spalten(con, t)
    print("Spalten:", ", ".join(sp))
    textspalten = [c for c in sp if c.lower() in ("icc", "name", "objektart")]
    teile = []
    for werte, b in lies(con, t, extra=textspalten):
        print("  Objekt:", werte)
        if b and any(str(w).strip().upper() in ("CH", "SCHWEIZ") for w in werte):
            teile.append(force_2d(from_wkb(b)))
    if not teile:
        raise SystemExit("Kein Landesgebiet CH gefunden")
    g = union_all(teile).simplify(25)
    flaechen = list(g.geoms) if g.geom_type == "MultiPolygon" else [g]

    def ring(r):
        xy = [(round(x), round(y)) for x, y in r.coords]
        aus = [xy[0][0], xy[0][1]]
        for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
            aus += [x1 - x0, y1 - y0]
        return aus

    f = [[ring(p.exterior)] + [ring(i) for i in p.interiors] for p in flaechen if p.area > 1e4]
    text = json.dumps({"v": 1, "f": f}, separators=(",", ":"))
    Path(ziel).write_text(text, "utf-8")
    print(f"Landesgrenze: {len(f)} Flächen, {len(text) / 1e3:.0f} kB")


def main():
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "--erkunden":
        erkunden(a[1])
    elif len(a) >= 3 and a[0] == "--grenze":
        grenze(a[1], a[2])
    elif len(a) >= 3 and a[0] == "--bauen":
        gebiet = None
        if "--gebiet" in a:
            gebiet = [float(x) for x in a[a.index("--gebiet") + 1].split(",")]
        bauen(a[1], a[2], gebiet)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
