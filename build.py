#!/usr/bin/env python3
"""Baut die ausgelieferte Fassung aus der Quelle im selben Repo.

    python3 build.py              # index.html, Teilen-Seiten, feed.xml, 404.html, sitemap.xml
    python3 build.py --assets     # zusätzlich die Bilder aus src/originals/

Ablauf für neue Inhalte: docs/Veroeffentlichen.md

Quelle ist `src/website.html`. Alles im Wurzelverzeichnis (`index.html`,
`assets/*.jpg`) ist daraus **abgeleitet** und wird bei jedem Lauf überschrieben —
niemals von Hand bearbeiten.

`--assets` erzeugt die Webfassungen aus `src/originals/` (längste Kante 1500 px,
JPEG 78) und entfernt anschließend alles, was `index.html` nicht referenziert.
Ohne den Schalter bleibt `assets/` unangetastet; das ist der Normalfall, weil
Bilder sich selten ändern. Braucht Pillow.
"""
import io, re, sys, os, shutil

# Adresse, unter der die Seite ausgeliefert wird. Beim Umzug auf die eigene
# Domain hier ändern — og:image muss absolut sein, sonst zeigen WhatsApp, Mail
# und die sozialen Netze beim Teilen kein Vorschaubild.
BASIS = "https://gemeinsamfuerwapa.de"

BREITE   = 1500   # längste Kante der Webfassung
QUALITAET = 78

# Luftbilder (Google Earth) auf der Karte unter „Über uns“. False nimmt sie
# samt Bilddateien aus der ausgelieferten Seite.
LUFTBILDER = True

def slug(t):
    for a, b in (("%20",""),("%28",""),("%29",""),(" ",""),("(",""),(")",""),(".","-")):
        t = t.replace(a, b)
    return t

def notizen_entfernen(s):
    """Arbeitsnotizen aus der ausgelieferten Fassung entfernen.

    `rn('…')` ist per CSS unsichtbar, stand aber bisher im Quelltext von
    index.html — für jeden lesbar, der „Seitenquelltext anzeigen“ wählt.
    In der Quelle bleiben die Notizen stehen; nur die Auslieferung ist frei davon.
    """
    vorher = s.count("rn('")
    s = re.sub(r"\$\{rn\('(?:[^'\\]|\\.)*'\)\}\s*", "", s)   # ${rn('…')}
    s = re.sub(r"\brn\('(?:[^'\\]|\\.)*'\)", "''", s)        # rn('…') in Ausdrücken
    s = re.sub(r'<section class="nurnotiz">.*?</section>\s*', "", s, flags=re.S)
    # Prüfliste der unbestätigten Angaben: nirgends verlinkt, nur Arbeitsstand
    s = re.sub(r"/\* =+ PRÜFLISTE.*?(?=/\* =+ PRESSE)", "", s, flags=re.S)
    if "rn('" in s or "PRUEFLISTE" in s:
        sys.exit("Arbeitsnotizen nicht vollständig entfernt — build.py prüfen.")
    print("  %d Arbeitsnotizen entfernt." % vorher)
    return s

def karte_einsetzen(s, hier):
    """Übersichtskarte (werkzeug/karte.svg.txt) und Luftbilder einfügen."""
    svgs = io.open(os.path.join(hier, "werkzeug", "karte.svg.txt"), encoding="utf-8").read().split("\n\n")
    texte = {"fern": "Karte: Westafrika mit der Strecke von Sigmaringen nach Burkina Faso",
             "land": "Karte: Burkina Faso mit der Provinz Sanguié",
             "nah":  "Karte: Provinz Sanguié mit den Projektorten"}
    for (name, text), svg in zip(texte.items(), svgs):
        s = s.replace("{{karte:%s}}" % name, svg.replace('aria-label="Karte"', 'aria-label="%s"' % text))
    ziel = os.path.join(hier, "assets", "karte")
    shutil.rmtree(ziel, ignore_errors=True)
    block = ""
    if LUFTBILDER:
        block = io.open(os.path.join(hier, "src", "karte-luftbilder.html"), encoding="utf-8").read()
        os.makedirs(ziel)
        for f in re.findall(r'href="assets/karte/([^"]+)"', block):
            shutil.copyfile(os.path.join(hier, "werkzeug", f), os.path.join(ziel, f))
    return s.replace("{{luftbilder}}", block)

def html_bauen(quelle, hier):
    s = io.open(quelle, encoding="utf-8").read()
    s = karte_einsetzen(s, hier)

    s = re.sub(r'<link rel="preconnect"[^>]*>\s*', "", s)
    s = re.sub(r'<link href="https://fonts\.googleapis\.com[^"]*" rel="stylesheet">',
               '<link rel="stylesheet" href="fonts.css">', s)

    s = re.sub(r"N\('([^']+)'\)", lambda m: "'assets/fotos/%s.jpg'" % slug(m.group(1)), s)
    s = re.sub(r"const N = [^;]+;\s*", "", s)
    s = re.sub(r"P\('([^']+)'\)", lambda m: "'assets/fotos-2026/%s.jpg'" % m.group(1), s)
    s = re.sub(r"const P = [^;]+;\s*", "", s)
    s = re.sub(r"^(\s*)(\w+):\s*W\('[^']+'\)", r"\1\2: 'assets/archiv/\2.jpg'", s, flags=re.M)
    s = re.sub(r"const W = [^;]+;\s*", "", s)
    s = re.sub(r"https://gemeinsamfuerwapa\.de/wp-content/uploads/2018/07/gemeinsam-fuer-wapa-logo\.jpg",
               "assets/logo.jpg", s)

    s = notizen_entfernen(s)

    # og:image und canonical absolut setzen
    s = s.replace('<meta property="og:image" content="assets/',
                  '<meta property="og:image" content="%s/assets/' % BASIS)
    if '<link rel="canonical"' not in s:
        s = s.replace('<meta property="og:type"',
                      '<link rel="canonical" href="%s/">\n<meta property="og:url" content="%s/">\n<meta property="og:type"' % (BASIS, BASIS))

    io.open(os.path.join(hier, "index.html"), "w", encoding="utf-8").write(s)
    uebrig = re.findall(r'https?://(?!www\.betterplace|www\.instagram|www\.facebook|www\.linkedin'
                        r'|www\.schwaebische|www\.suedkurier|web\.archive)[^"\')\s]+', s)
    print("index.html geschrieben.")
    if uebrig:
        print("  noch extern (prüfen):", sorted(set(uebrig))[:5])

def bilder_bauen(quelle, hier):
    """Webfassungen aus den Originalen im Vault erzeugen."""
    try:
        from PIL import Image, ImageOps
    except ImportError:
        sys.exit("Pillow fehlt:  python3 -m pip install Pillow")

    vault = os.path.join(hier, "src", "originals")
    if not os.path.isdir(vault):
        sys.exit("Originalordner nicht gefunden: " + vault)

    uebersprungen = []

    def einpassen(src, dst):
        """Ein Original auf Webgröße bringen.

        Gibt 0 zurück, wenn die Datei nicht lesbar ist. Das kommt vor: macOS
        bindet Dateien aus iCloud per `com.apple.macl` an den Ort, an dem sie
        angelegt wurden. Wird eine solche Datei verschoben, verliert ein
        Hintergrundprozess den Zugriff — die Datei ist unversehrt, nur für uns
        nicht mehr zu öffnen. Dann bleibt die bereits erzeugte Webfassung stehen,
        statt dass der ganze Lauf abbricht."""
        try:
            im = Image.open(src); im = ImageOps.exif_transpose(im).convert("RGB")
        except (PermissionError, OSError) as e:
            uebersprungen.append((os.path.basename(src), type(e).__name__))
            return 0
        im.thumbnail((BREITE, BREITE), Image.LANCZOS)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        im.save(dst, "JPEG", quality=QUALITAET, optimize=True, progressive=True)
        return os.path.getsize(dst)

    gesamt = 0; anzahl = 0

    # Waldgarten-Fotos (August 2026)
    for f in os.listdir(vault):
        if f.startswith("WhatsApp Image 2026-08-12 at ") and f.endswith(".jpeg"):
            name = slug(f[len("WhatsApp Image 2026-08-12 at "):-len(".jpeg")])
            gesamt += einpassen(os.path.join(vault, f),
                                os.path.join(hier, "assets", "fotos", name + ".jpg")); anzahl += 1

    # Aufnahmen aus der Präsentation
    d = os.path.join(vault, "aus Projektbedarf 2026-08")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".jpg"):
                gesamt += einpassen(os.path.join(d, f),
                                    os.path.join(hier, "assets", "fotos-2026", f)); anzahl += 1

    # Archivbilder von der alten Website
    d = os.path.join(vault, "aus wp-content-uploads")
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.lower().endswith((".jpg", ".jpeg")):
                name = os.path.splitext(f)[0]
                gesamt += einpassen(os.path.join(d, f),
                                    os.path.join(hier, "assets", "archiv", name + ".jpg")); anzahl += 1

    # Neue Beiträge: je Beitrag ein Ordner src/originals/beitraege/<slug>/
    #   → assets/beitraege/<slug>/<name>.jpg   (Name klein, ohne Leerzeichen)
    d = os.path.join(vault, "beitraege")
    if os.path.isdir(d):
        for b in sorted(os.listdir(d)):
            bd = os.path.join(d, b)
            if not os.path.isdir(bd):
                continue
            for f in sorted(os.listdir(bd)):
                if f.lower().endswith((".jpg", ".jpeg", ".png", ".heic", ".webp")):
                    name = slug(os.path.splitext(f)[0].lower())
                    gesamt += einpassen(os.path.join(bd, f),
                                        os.path.join(hier, "assets", "beitraege", b, name + ".jpg")); anzahl += 1

    print("Bilder erzeugt: %d Dateien, %.1f MB" % (anzahl - len(uebersprungen), gesamt / 1048576))
    if uebersprungen:
        print("  %d Originale nicht lesbar, vorhandene Webfassung behalten:" % len(uebersprungen))
        for name, art in uebersprungen[:4]:
            print("    %s (%s)" % (name, art))
        if len(uebersprungen) > 4:
            print("    … und %d weitere" % (len(uebersprungen) - 4))
    aufraeumen(hier, schonen=bool(uebersprungen))

def aufraeumen(hier, schonen=False):
    """Bilder entfernen, die index.html nicht referenziert.

    Die Originale liegen im Vault; hier gehört nur hinein, was die Seite braucht.
    Git bewahrt jede je eingecheckte Fassung für immer auf — ungenutzte Dateien
    wären dauerhafter Ballast."""
    idx = os.path.join(hier, "index.html")
    if not os.path.exists(idx):
        return
    s = io.open(idx, encoding="utf-8").read()
    genutzt = set(re.findall(r"['\"](assets/[^'\"]+\.jpg)['\"]", s))
    if schonen:
        print("  Aufräumen übersprungen — es waren nicht alle Originale lesbar.")
        return
    weg = 0
    for ordner in ("fotos", "fotos-2026", "archiv", "beitraege"):
        d = os.path.join(hier, "assets", ordner)
        for wurzel, _, dateien in os.walk(d):
            for f in sorted(dateien):
                rel = os.path.relpath(os.path.join(wurzel, f), hier).replace(os.sep, "/")
                if f.endswith(".jpg") and rel not in genutzt:
                    os.remove(os.path.join(hier, rel)); weg += 1
    if weg:
        print("  %d ungenutzte Bilder entfernt" % weg)

# ---------------------------------------------------------------------------
# Teilen-Seiten, Weiterleitungen, Sitemap
#
# Die Seite selbst arbeitet mit Hash-Adressen (#/aktuelles/x). WhatsApp, Mail und
# Suchmaschinen sehen davon nur die Startseite. Deshalb bekommt jeder Beitrag und
# jedes Projekt eine kleine statische Seite unter /aktuelles/<slug>/ bzw.
# /projekt/<slug>/ mit eigenem Titel, Text und Vorschaubild, die sofort zur
# richtigen Stelle weiterleitet. Der „Link teilen"-Knopf verwendet diese Adressen.
# Alles hier ist abgeleitet und wird bei jedem Lauf neu geschrieben.
# ---------------------------------------------------------------------------
import json, subprocess, csv, datetime, html as _html
from email.utils import format_datetime

MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]
FEED_ANZAHL = 20   # neueste Beiträge im Feed

TEILEN = "assets/teilen"
ICON = "assets/icon-180.png"

TEILSEITE = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titel)s · Gemeinsam für Wapa</title>
<meta name="description" content="%(text)s">
<link rel="canonical" href="%(url)s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:site_name" content="Gemeinsam für Wapa">
<meta property="og:type" content="article">
<meta property="og:locale" content="de_DE">
<meta property="og:url" content="%(url)s">
<meta property="og:title" content="%(titel)s">
<meta property="og:description" content="%(text)s">
<meta property="og:image" content="%(bild)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0; url=/#/%(ziel)s">
<script>location.replace("/#/%(ziel)s")</script>
</head><body style="font-family:Georgia,serif;padding:2rem;max-width:40rem">
<h1>%(titel)s</h1><p>%(text)s</p>
<p><a href="/#/%(ziel)s">Weiter zur Seite</a></p>
</body></html>
"""

def teilbild(hier, quelle, ziel):
    """1200×630, unter 200 KB — WhatsApp zeigt größere Bilder (über ~300 KB) nicht an."""
    from PIL import Image, ImageOps
    src = os.path.join(hier, quelle); dst = os.path.join(hier, ziel)
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im = ImageOps.fit(im, (1200, 630), Image.LANCZOS, centering=(0.5, 0.45))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    for q in (82, 74, 66, 58):
        im.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
        if os.path.getsize(dst) < 200_000:
            break

def listenbilder(hier, bilder):
    """320×240 für die Projekt- und Beitragslisten (Pfad wie klein() in website.html)."""
    from PIL import Image, ImageOps
    d = os.path.join(hier, "assets", "klein"); os.makedirs(d, exist_ok=True)
    namen = {b.replace("assets/", "", 1).replace("/", "-"): b for b in bilder}
    for name, quelle in namen.items():
        src = os.path.join(hier, quelle); dst = os.path.join(d, name)
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        ImageOps.fit(im, (320, 240), Image.LANCZOS, centering=(0.5, 0.45)).save(
            dst, "JPEG", quality=76, optimize=True, progressive=True)
    for f in os.listdir(d):
        if f not in namen:
            os.remove(os.path.join(d, f))

def seiten_bauen(hier):
    os.makedirs(os.path.join(hier, TEILEN), exist_ok=True)
    vorschau = "wapa-vorschau.jpg"
    shutil.copyfile(os.path.join(hier, "src", vorschau), os.path.join(hier, TEILEN, vorschau))
    try:
        roh = subprocess.run(["node", os.path.join(hier, "werkzeug", "daten.mjs"),
                              os.path.join(hier, "index.html")],
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        print("  Teilen-Seiten übersprungen (node nicht verfügbar oder Fehler):", e)
        return
    daten = json.loads(roh)
    teilbild(hier, "assets/fotos/20-32-45.jpg", TEILEN + "/start.jpg")

    listenbilder(hier, {e["bild"] for e in daten["beitraege"] + daten["projekte"] if e["bild"]})
    codes = os.path.join(hier, "assets", "spendencodes")
    shutil.rmtree(codes, ignore_errors=True)
    shutil.copytree(os.path.join(hier, "src", "spendencodes"), codes)

    for ordner in ("aktuelles", "projekt"):
        shutil.rmtree(os.path.join(hier, ordner), ignore_errors=True)
    genutzt = {"start.jpg", vorschau}; urls = [BASIS + "/"]
    for art, ordner, liste in (("beitrag", "aktuelles", daten["beitraege"]),
                               ("projekt", "projekt", daten["projekte"])):
        for e in liste:
            if e["bild"] and os.path.exists(os.path.join(hier, e["bild"])):
                name = "%s-%s.jpg" % (art, e["slug"])
                teilbild(hier, e["bild"], TEILEN + "/" + name); genutzt.add(name)
            else:
                name = vorschau
            url = "%s/%s/%s/" % (BASIS, ordner, e["slug"])
            werte = {k: _html.escape(v or "", quote=True) for k, v in e.items()}
            werte.update(url=url, ziel="%s/%s" % (ordner, e["slug"]),
                         bild="%s/%s/%s" % (BASIS, TEILEN, name))
            d = os.path.join(hier, ordner, e["slug"]); os.makedirs(d, exist_ok=True)
            io.open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(TEILSEITE % werte)
            urls.append(url)
    # verwaiste Vorschaubilder entfernen
    for f in os.listdir(os.path.join(hier, TEILEN)):
        if f not in genutzt:
            os.remove(os.path.join(hier, TEILEN, f))

    io.open(os.path.join(hier, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n")
    io.open(os.path.join(hier, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASIS)
    feed_bauen(hier, daten["beitraege"])
    weiterleitungen_bauen(hier)
    print("Teilen-Seiten: %d Beiträge, %d Projekte · feed.xml · sitemap.xml · 404.html"
          % (len(daten["beitraege"]), len(daten["projekte"])))

def erschienen(e):
    """Erscheinungstag für den Feed: `pub:'2026-12-24'`, sonst das Datum `d`."""
    if e["online"]:
        tag = datetime.date.fromisoformat(e["online"])
    else:
        m = re.fullmatch(r"(?:(\d{1,2})\. )?(\w+) (\d{4})", e["datum"])
        if not m or m.group(2) not in MONATE:
            sys.exit("Datum im Beitrag %s nicht lesbar: %r" % (e["slug"], e["datum"]))
        tag = datetime.date(int(m.group(3)), MONATE.index(m.group(2)) + 1, int(m.group(1) or 1))
    return datetime.datetime(tag.year, tag.month, tag.day, 12, tzinfo=datetime.timezone.utc)

def feed_bauen(hier, beitraege):
    """feed.xml — daraus holt der E-Mail-Dienst neue Beiträge."""
    x = lambda t: _html.escape(t or "", quote=True)
    teile = []
    for e in sorted(beitraege, key=erschienen, reverse=True)[:FEED_ANZAHL]:
        url = "%s/aktuelles/%s/" % (BASIS, e["slug"])
        name = "%s/beitrag-%s.jpg" % (TEILEN, e["slug"])
        if not os.path.exists(os.path.join(hier, name)):
            name = TEILEN + "/start.jpg"
        teile.append(
            "<item>\n<title>%s</title>\n<link>%s</link>\n<guid isPermaLink=\"true\">%s</guid>\n"
            "<pubDate>%s</pubDate>\n<description>%s</description>\n"
            "<enclosure url=\"%s/%s\" length=\"%d\" type=\"image/jpeg\"/>\n</item>\n"
            % (x(e["titel"]), url, url, format_datetime(erschienen(e), usegmt=True), x(e["text"]),
               BASIS, name, os.path.getsize(os.path.join(hier, name))))
    io.open(os.path.join(hier, "feed.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
        "<title>Gemeinsam für Wapa – Aktuelles</title>\n<link>%s/</link>\n"
        "<description>Neue Beiträge aus unseren Projekten in Burkina Faso</description>\n"
        "<language>de-DE</language>\n"
        '<atom:link href="%s/feed.xml" rel="self" type="application/rss+xml"/>\n'
        % (BASIS, BASIS) + "".join(teile) + "</channel>\n</rss>\n")

SEITE404 = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Seite nicht gefunden · Gemeinsam für Wapa</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script>
/* Alte WordPress-Adressen → neue Seiten. Erzeugt aus src/weiterleitungen.csv. */
var KARTE = %(karte)s;
(function(){
  var p = location.pathname.toLowerCase().replace(/\\/(feed|amp|page\\/\\d+)\\/?$/, "").replace(/\\/+$/, "");
  var ziel = KARTE[p];
  if (!ziel && /^\\/(wp-|\\?|category|tag|author|portfolio)/.test(p)) ziel = "#/";
  if (ziel !== undefined) { location.replace("/" + ziel); return; }
  setTimeout(function(){ location.replace("/"); }, 6000);
})();
</script>
</head><body style="font-family:Georgia,serif;padding:2rem;max-width:40rem;color:#1E2626">
<h1>Diese Seite gibt es nicht mehr</h1>
<p>Unsere Website ist umgezogen. Sie werden gleich zur Startseite weitergeleitet.</p>
<p><a href="/">Zur Startseite</a> · <a href="/#/aktuelles">Aktuelles</a> · <a href="/#/projekte">Projekte</a> · <a href="/#/spenden">Spenden</a></p>
</body></html>
"""

def weiterleitungen_bauen(hier):
    karte = {}
    with io.open(os.path.join(hier, "src", "weiterleitungen.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            alt = r["alt"].strip().lower().rstrip("/")
            if alt and r["neu"]:
                karte[alt] = r["neu"].strip()
    io.open(os.path.join(hier, "404.html"), "w", encoding="utf-8").write(
        SEITE404 % {"karte": json.dumps(karte, ensure_ascii=False, indent=0)})

if __name__ == "__main__":
    hier = os.path.dirname(os.path.abspath(__file__))
    # Pfad ist optional — Vorgabe ist die Quelle im Repo
    argumente = [a for a in sys.argv[1:] if not a.startswith("--")]
    quelle = argumente[0] if argumente else os.path.join(hier, "src", "website.html")
    if not os.path.exists(quelle):
        sys.exit("Quelle nicht gefunden: " + quelle)
    html_bauen(quelle, hier)
    if "--assets" in sys.argv:
        bilder_bauen(quelle, hier)
    seiten_bauen(hier)
