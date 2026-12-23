#!/usr/bin/env python3
"""Rechnet die Geodaten für die Karte auf „Über uns“.

    sh werkzeug/holen.sh                 # Umrisse holen (nicht eingecheckt)
    python3 werkzeug/karte.py            # schreibt src/karte-daten.js

Die Karte ist EIN Bild mit einer Kamera, die von Sigmaringen bis auf die Dächer
der Schulen fliegt. Dafür braucht die Seite Koordinaten statt fertiger Bilder:
Umrisse, Orte und die Eckpunkte der Luftbilder, alles in Längen- und
Breitengrad. Gezeichnet wird in src/website.html (Abschnitt „Karte“).
Keine externen Kacheln, zur Laufzeit wird nichts von Dritten geladen.

Quellen der Umrisse (beide frei):
  Ländergrenzen   Natural Earth via world.geo.json — public domain
  Provinz Sanguié geoBoundaries gbOpen ADM2 — CC BY 4.0
"""
import json, math, os, io

HIER = os.path.dirname(os.path.abspath(__file__))
ROH  = HIER  # hier liegen die heruntergeladenen GeoJSON-Dateien

# ---------------------------------------------------------------- Geometrie

def ringe(geom):
    """Alle äußeren Ringe einer Polygon/MultiPolygon-Geometrie."""
    if geom["type"] == "Polygon":
        return [geom["coordinates"][0]]
    return [p[0] for p in geom["coordinates"]]

def vereinfachen(punkte, tol):
    """Douglas-Peucker. Halbiert die Dateigröße, ohne dass man es sieht."""
    if len(punkte) < 3:
        return punkte
    a, b = punkte[0], punkte[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    laenge = math.hypot(dx, dy)
    weit, idx = 0.0, 0
    for i in range(1, len(punkte) - 1):
        p = punkte[i]
        if laenge == 0:
            d = math.hypot(p[0] - a[0], p[1] - a[1])
        else:
            d = abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0]) / laenge
        if d > weit:
            weit, idx = d, i
    if weit > tol:
        links  = vereinfachen(punkte[:idx + 1], tol)
        rechts = vereinfachen(punkte[idx:], tol)
        return links[:-1] + rechts
    return [a, b]

def umriss(geom, tol, dez, mindest=0):
    """Ringe als flache Listen [lon, lat, lon, lat, …]. `mindest` (Grad) wirft
    Inseln weg, die man ohnehin nicht sieht, aber voll bezahlt."""
    aus = []
    for ring in ringe(geom):
        r = vereinfachen(ring, tol)
        if len(r) < 3:
            continue
        xs = [p[0] for p in r]; ys = [p[1] for p in r]
        if max(xs) - min(xs) < mindest and max(ys) - min(ys) < mindest:
            continue
        aus.append([round(v, dez) for p in r for v in p[:2]])
    return aus

_WELT = None
def welt():
    """Alle Länderumrisse aus einer Datei. Einmal einlesen, nach Namen greifen."""
    global _WELT
    if _WELT is None:
        d = json.load(io.open(os.path.join(ROH, "welt.json"), encoding="utf-8"))
        _WELT = {f["properties"]["name"]: f["geometry"] for f in d["features"]}
    return _WELT

def im_fenster(geom, lon0, lon1, lat0, lat1):
    """Grobprüfung, ob ein Land überhaupt ins Bild ragt. Spart Pfade für
    Länder, die vollständig außerhalb liegen."""
    for r in ringe(geom):
        for x, y in r:
            if lon0 <= x <= lon1 and lat0 <= y <= lat1:
                return True
    return False

def sanguie():
    d = json.load(io.open(os.path.join(ROH, "adm2.json"), encoding="utf-8"))
    for f in d["features"]:
        if f["properties"].get("shapeName") == "Sanguie":
            return f["geometry"]
    raise SystemExit("Sanguié nicht gefunden")


def liegt_in(lon, lat, ring):
    """Punkt-in-Polygon. Fängt ab, dass eine falsch eingetippte Koordinate
    unbemerkt außerhalb der Provinz landet — beim letzten Stand traf das auf
    zwei der geschätzten Orte zu, und im fertigen Bild sieht man es kaum."""
    drin, n = False, len(ring)
    for i in range(n):
        x1, y1 = ring[i]
        x2, y2 = ring[(i + 1) % n]
        if ((y1 > lat) != (y2 > lat)) and (lon < (x2-x1)*(lat-y1)/(y2-y1) + x1):
            drin = not drin
    return drin

def entfernung(a, b):
    """Großkreis in km."""
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2-la1)/2)**2 + math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2 * 6371 * math.asin(math.sqrt(h))

# ---------------------------------------------------------------- Orte
# Koordinaten von Noah, 23.12.2026. `seite` = wo die Beschriftung steht.
ORTE = [
    # Réo: Standort der Frauenschule
    {"id": "frauenschule", "label": "Frauenschule", "lat": 12.318975, "lon": -2.462366, "seite": "r"},
    # Agrarschule: Schwerpunkt der Parzelle aus dem (vorläufigen) Lageplan
    {"id": "agrarschule", "label": "Agrarschule", "lat": 12.342645, "lon": -2.472828, "seite": "r"},
    {"id": "tukon", "label": "Tukon", "lat": 12.309301, "lon": -2.487854, "seite": "l"},
    {"id": "banakio", "label": "Banakio", "lat": 12.329537, "lon": -2.452870, "seite": "r"},
    # Wapa: Standort des Waldgartens
    {"id": "wapa", "label": "Wapa · Waldgarten", "lat": 12.374374, "lon": -2.490352, "seite": "r"},
]
SIGMARINGEN = (48.087, 9.218)
OUAGADOUGOU = (12.3714, -1.5197)

# Luftbilder: `ecken` = West, Süd, Ost, Nord. `umriss` = Grundstück in Bildpunkten.
# `umgebung` = weiterer Ausschnitt aus derselben Aufnahme, an der Nahaufnahme ausgerichtet.
# Die Parzelle der Agrarschule passt mit diesen Ecken auf ein bis zwei Bildpunkte
# zu den Vermessungspunkten aus dem Lageplan.
QUELLE = "Google Earth · © Airbus · 17.05.2025"
LUFTBILDER = {
    "frauenschule": {"datei": "frauenschule-satellit.jpg", "groesse": [1200, 800],
            "ecken": [-2.462864, 12.318609, -2.461972, 12.319197],
            "umriss": [620, 170, 730, 170, 736, 626, 464, 620, 464, 254, 620, 244],
            "umgebung": {"datei": "frauenschule-umgebung.jpg", "ecken": [-2.465533, 12.316834, -2.459302, 12.321376]},
            "quelle": QUELLE},
    "agrarschule": {"datei": "agrarschule-satellit.jpg", "groesse": [1530, 1020],
                    "ecken": [-2.474344, 12.341503, -2.470932, 12.343735],
                    "umriss": [776, 723, 1349, 352, 685, 71, 334, 364, 215, 962, 372, 983],
                    "umgebung": {"datei": "agrarschule-umgebung.jpg", "ecken": [-2.478983, 12.337222, -2.466286, 12.347399]},
                    "quelle": QUELLE},
}

# Satellitenbild der Gegend um Réo: Sentinel-2, 30.10.2025 (freie Copernicus-Daten,
# Kachel S2B_30PWU_20251030_0_L2A, TCI), 10 m je Bildpunkt, etwas aufgehellt.
LANDSCHAFT = {"datei": "reo-sentinel2.jpg", "ecken": [-2.556, 12.271, -2.381, 12.413], "quelle": "Copernicus Sentinel-2 · 30.10.2025"}

# Die Länder der Region bekommen Fläche, alles andere nur einen Umriss.
WESTAFRIKA = {
    "Mali", "Niger", "Nigeria", "Ghana", "Ivory Coast",
    "Benin", "Togo", "Senegal", "Guinea", "Guinea Bissau", "Sierra Leone",
    "Liberia", "Gambia", "Mauritania",
}
# Beschriftung: Name, lon, lat
LAENDER = [("Mali", -3.6, 18.2), ("Niger", 9.4, 17.4), ("Nigeria", 8.2, 9.2), ("Ghana", -1.2, 7.9),
           ("Elfenbeinküste", -5.6, 7.6), ("Senegal", -14.6, 14.7), ("Mauretanien", -10.6, 20.4),
           ("Guinea", -11.2, 10.8), ("Benin", 2.3, 9.6)]
UNTERWEGS = [("Algerien", 2.4, 27.8), ("Spanien", -3.9, 40.0),
             ("Frankreich", 2.4, 46.8), ("Italien", 12.6, 42.8), ("Libyen", 17.5, 27.0)]
# Was die Kamera höchstens zu sehen bekommt (breite Bildschirme inbegriffen)
FENSTER = (-45.0, 50.0, -8.0, 62.0)

# ---------------------------------------------------------------- Ausgabe
if __name__ == "__main__":
    gs = sanguie()
    ring = ringe(gs)[0]
    ausserhalb = [o["id"] for o in ORTE if not liegt_in(o["lon"], o["lat"], ring)]
    if ausserhalb:
        raise SystemExit("FEHLER — außerhalb der Provinz Sanguié: " + ", ".join(ausserhalb))
    W = welt()
    region, durch = [], []
    for name, geom in sorted(W.items()):
        if name in ("Burkina Faso", "Germany") or not im_fenster(geom, *FENSTER):
            continue
        if name in WESTAFRIKA:
            region += umriss(geom, .03, 2, .3)
        else:
            durch += umriss(geom, .14, 1, .5)
    km = entfernung(SIGMARINGEN, (ORTE[0]["lat"], ORTE[0]["lon"]))
    daten = {
        "region": region, "durch": durch,
        "de": umriss(W["Germany"], .05, 2), "bf": umriss(W["Burkina Faso"], .01, 3),
        "sanguie": umriss(gs, .0015, 4),
        "laender": LAENDER, "unterwegs": UNTERWEGS,
        "sigmaringen": [SIGMARINGEN[1], SIGMARINGEN[0]], "ouaga": [OUAGADOUGOU[1], OUAGADOUGOU[0]],
        "km": int(round(km / 10.0) * 10),
        "orte": ORTE, "bilder": LUFTBILDER, "landschaft": LANDSCHAFT,
    }
    ziel = os.path.join(HIER, "..", "src", "karte-daten.js")
    text = json.dumps(daten, ensure_ascii=False, separators=(",", ":"))
    io.open(ziel, "w", encoding="utf-8").write(text + "\n")
    print("geschrieben: src/karte-daten.js, %d Zeichen, %d km" % (len(text), daten["km"]))
