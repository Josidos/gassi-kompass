"""Punktkarte der Schweiz aus dem Amtlichen Ortschaftenverzeichnis (data/orte.json, swisstopo).

Kein Kartenbild, keine fremde Quelle: Ein Raster aus Quadraten, jedes Feld gehört zum Kanton des nächsten
Orts im Verzeichnis, wenn einer nah genug liegt. So entsteht ein Umriss der Schweiz und ihrer Kantone, der
nur zeigt, wo etwas liegt. Grenzen sind nicht genau und nie eine Aussage über eine Grenze.

    raster(orte)          -> (breite, hoehe, {kanton: [(x, y), ...]})
    svg_datei(orte)       -> Text von assets/schweiz.svg: je Kanton eine Gruppe mit id, dazu «alle»
    lage(orte, bfs)       -> (x, y) der Gemeinde im Raster (Mittel ihrer Orte) oder None
    lagen(orte)           -> {bfs: (x, y)} für alle Gemeinden auf einmal

build.py ruft svg_datei() bei jedem Bau auf. Die Seiten zeigen die Gruppen mit <use href="/assets/schweiz.svg#zh">,
die Datei liegt einmal im Zwischenspeicher des Browsers.
"""
import math

ZELLE = 3.0    # Kantenlänge eines Feldes in km
REICH = 5.2    # ein Feld gehört zu einem Ort, wenn er höchstens so weit von der Mitte entfernt liegt (km)
LAT0, LON0, LAT1, LON1 = 47.84, 5.94, 45.80, 10.52
KX = 111.32 * math.cos(math.radians(46.8))
KY = 111.32


def _km(lat, lon):
    return (lon - LON0) * KX, (LAT0 - lat) * KY


def _gemeinde_kanton(orte):
    return {g[0]: g[2] for g in orte["gemeinden"]}


_CACHE = {}


def raster(orte):
    if id(orte) in _CACHE:
        return _CACHE[id(orte)]
    kt = _gemeinde_kanton(orte)
    punkte = []
    for o in orte["orte"]:
        if len(o) >= 5 and o[2] in kt:
            punkte.append((*_km(o[3], o[4]), kt[o[2]]))
    breite = math.ceil(((LON1 - LON0) * KX) / ZELLE)
    hoehe = math.ceil(((LAT0 - LAT1) * KY) / ZELLE)
    # Orte in Eimer der Grösse REICH, damit jede Zelle nur die Nachbarn prüft
    eimer = {}
    for x, y, k in punkte:
        eimer.setdefault((int(x // REICH), int(y // REICH)), []).append((x, y, k))
    felder = {}
    for j in range(hoehe):
        for i in range(breite):
            cx, cy = (i + .5) * ZELLE, (j + .5) * ZELLE
            bx, by = int(cx // REICH), int(cy // REICH)
            best, bd = None, REICH * REICH
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for x, y, k in eimer.get((bx + dx, by + dy), ()):
                        d = (x - cx) ** 2 + (y - cy) ** 2
                        if d <= bd:
                            best, bd = k, d
            if best:
                felder.setdefault(best, []).append((i, j))
    _CACHE[id(orte)] = (breite, hoehe, felder)
    return breite, hoehe, felder


def _pfad(zellen):
    """Felder einer Zeile als eine Strecke ab x = i + 0.14 auf der Mitte der Zeile. Die Seite zeichnet sie mit
    stroke-width s, stroke-dasharray «s 1-s» und stroke-dashoffset -(0.36 - s/2) (assets/site.css): So wird jedes
    Feld ein Quadrat der Seite s in der Mitte des Feldes, und die Datei bleibt klein."""
    zeilen = {}
    for i, j in zellen:
        zeilen.setdefault(j, []).append(i)
    teile = []
    for j in sorted(zeilen):
        xs = sorted(zeilen[j])
        anfang = vorher = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == vorher + 1:
                vorher = x
                continue
            n = vorher - anfang + 1
            teile.append(f"M{anfang}.14 {j}.5h{n - .28:g}")
            if x is not None:
                anfang = vorher = x
    return "".join(teile)


def svg_datei(orte):
    breite, hoehe, felder = raster(orte)
    gruppen = "".join(f'<path id="{k}" d="{_pfad(z)}" fill="none"/>' for k, z in sorted(felder.items()))
    alle = "".join(f'<use href="#{k}"/>' for k in sorted(felder))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {breite} {hoehe}">'
            f'<!-- Punktkarte aus dem Amtlichen Ortschaftenverzeichnis (swisstopo), erzeugt von build.py. '
            f'Nicht von Hand ändern. -->'
            f'<defs>{gruppen}<g id="alle">{alle}</g></defs></svg>\n')


def masse(orte):
    breite, hoehe, _ = raster(orte)
    return breite, hoehe


def lagen(orte):
    """{bfs: (x, y)} aller Gemeinden im Raster (Mittel ihrer Orte)."""
    je = {}
    for o in orte["orte"]:
        if len(o) >= 5:
            je.setdefault(o[2], []).append(_km(o[3], o[4]))
    return {bfs: (round(sum(p[0] for p in xs) / len(xs) / ZELLE, 2), round(sum(p[1] for p in xs) / len(xs) / ZELLE, 2))
            for bfs, xs in je.items()}


def lage(orte, bfs):
    xs = [_km(o[3], o[4]) for o in orte["orte"] if len(o) >= 5 and o[2] == bfs]
    if not xs:
        return None
    x = sum(p[0] for p in xs) / len(xs) / ZELLE
    y = sum(p[1] for p in xs) / len(xs) / ZELLE
    return round(x, 2), round(y, 2)


def mitte(orte, kid):
    """Schwerpunkt der Felder eines Kantons im Raster."""
    _, _, felder = raster(orte)
    z = felder.get(kid, [])
    if not z:
        return None
    return round(sum(i for i, _ in z) / len(z) + .5, 2), round(sum(j for _, j in z) / len(z) + .5, 2)
