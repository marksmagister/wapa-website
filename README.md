# Gemeinsam für Wapa — Website

Website von **Gemeinsam für Wapa e. V.**, gehostet über GitHub Pages.

**Live:** <https://gemeinsamfuerwapa.de> seit 10.12.2026 (Domain bei Strato, DNS zeigt auf GitHub Pages; `CNAME`-Datei nicht löschen — auch nicht über die Pages-Einstellungen auf GitHub)

---

**Neue Inhalte veröffentlichen:** [`docs/Veroeffentlichen.md`](docs/Veroeffentlichen.md)

## Wo was liegt

| | |
|---|---|
| **Quelle** | `src/website.html` — hier wird inhaltlich gearbeitet |
| **Originalbilder** | `src/originals/` |
| **Abgeleitet** | `index.html` und `assets/*.jpg` entstehen daraus |

**`index.html` niemals von Hand ändern** — der nächste Build überschreibt sie.
Alle inhaltlichen Änderungen gehen in `src/website.html`.

## Bauen

```bash
python3 build.py
```

Das schreibt `index.html` neu, dazu die Teilen-Seiten unter `aktuelles/` und `projekt/` (Link-Vorschau für WhatsApp & Co.), `404.html` mit den Weiterleitungen der alten WordPress-Adressen, `sitemap.xml` und `feed.xml` (RSS der
Beiträge, für die E-Mail-Benachrichtigung). In `index.html`: Google Fonts raus, lokale Schriften rein,
Bildpfade auf `assets/`, `og:image` und `canonical` absolut auf `BASIS`.
Arbeitsnotizen (`rn('…')`, `nurnotiz`, die Prüfliste) werden dabei aus `index.html`
entfernt; sie stehen nur in `src/website.html`.

Wenn sich **Bilder** geändert haben, zusätzlich `--assets`. Dann werden die
Webfassungen aus `src/originals/` erzeugt (längste Kante 1500 px, JPEG 78) und
alles gelöscht, was die Seite nicht referenziert.

```bash
python3 build.py --assets
git add -A && git commit -m "…" && git push
```

Braucht Pillow: `python3 -m pip install Pillow`

## Was sonst noch erzeugt wird

| | |
|---|---|
| `werkzeug/karte.py` | Übersichtskarten als statisches SVG → `werkzeug/karte.svg.txt`. Geodaten vorher mit `werkzeug/holen.sh` holen (bewusst nicht eingecheckt). `build.py` setzt sie auf „Über uns“ ein; Luftbilder abschaltbar über `LUFTBILDER` in `build.py`. |
| `werkzeug/beitrittserklaerung.html` | Quelle der Beitrittserklärung. Rendern mit `node werkzeug/pdf.mjs` → `assets/dokumente/`; die ausfüllbaren Felder setzt danach `werkzeug/pdf_felder.py` (braucht PyMuPDF). Felder sind im HTML mit `data-feld`/`data-wahl` markiert. |
| `werkzeug/visitenkarte.html` | Visitenkarte. Rendern mit `node werkzeug/karte-pdf.mjs` → `druck/` |
| `src/weiterleitungen.csv` | Weiterleitungen der alten WordPress-Adressen. Formate erzeugen mit `python3 src/weiterleitungen_formate.py` |

Die PDF-Skripte brauchen einen laufenden lokalen Server
(`python3 -m http.server 8899`) und Playwright.

## Warum Quelle und Ableitung getrennt sind

Git bewahrt jede eingecheckte Fassung dauerhaft auf. Ein ausgetauschtes 4-MB-Foto
belegt für immer 8 MB. Deshalb liegen die Originale unter `src/originals/` und im
Wurzelverzeichnis nur, was die Seite wirklich zeigt — verkleinert und beschnitten.
Das Repo bleibt erzeugbar, ohne dass jede Zwischenfassung eines Fotos mitwächst.

## Aufbau

- `index.html` — die ganze Seite, eine Datei. Ansichten über `#/…`
- `fonts.css` + `assets/fonts/` — Fraunces und Atkinson Hyperlegible, selbst
  gehostet. Keine Verbindung zu Google.
- `assets/fotos/` — Waldgarten, August 2026
- `assets/fotos-2026/` — aus der Präsentation *Projektbedarf* (08/2026)
- `assets/archiv/` — von der alten Website
- `assets/dokumente/` — Satzung, Manifest, Beitrittserklärung

## Stand der Inhalte

- **24 Projekte** im Register, **22 Beiträge** — darunter alle 19 Beiträge der
  alten Website, *So sieht der Waldgarten heute aus* (08/2026) und der Bericht
  von der Reise im November 2026.
- **7 Projekte** stammen aus Unterlagen, die nicht auf der alten Website standen,
  und tragen im Register sichtbar die Marke **neu**, bis der Vorstand sie bestätigt.
- Besucherzahlen: GoatCounter, ohne Cookies (Datenschutzerklärung Nr. 3).

## Was man wissen muss

- **Veröffentlicht wird nur die gebaute Seite.** `.github/workflows/pages.yml`
  kopiert bei jedem Push auf `main` `index.html`, `404.html`, `sitemap.xml`, `feed.xml`,
  `robots.txt`, `favicon.svg`, `fonts.css`, `CNAME` sowie `assets/`,
  `aktuelles/` und `projekt/` nach GitHub Pages. `docs/`, `src/`, `werkzeug/`
  usw. sind unter gemeinsamfuerwapa.de nicht abrufbar. Kommt eine neue Datei im
  Wurzelverzeichnis dazu, die die Seite braucht, gehört sie in diese Liste.
- **Das Repo selbst ist öffentlich** (GitHub Pages aus einem privaten Repo
  braucht ein bezahltes Konto). Auf github.com ist also weiter alles lesbar.
- Die Seite ist für Suchmaschinen offen (kein `noindex`, `robots.txt` erlaubt alles).

Offene Punkte für den Vorstand: `docs/Offene Entscheidungen.md` — eine Zeile je
Entscheidung, dort und sonst nirgends.
Quellenlage und Presseberichte: `docs/Quellen und neue Inhalte.md`.
Weiterleitungen der alten Adressen: `docs/Weiterleitungskarte.md`.
