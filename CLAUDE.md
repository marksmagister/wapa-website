# Website Gemeinsam für Wapa e. V. — Hinweise für Claude

Live: https://gemeinsamfuerwapa.de (GitHub Pages, Domain bei Strato). Noah pflegt die Seite.

- Quelle ist `src/website.html`; `python3 build.py` (`--assets` bei neuen Fotos) erzeugt alles andere.
  Erzeugtes (`index.html`, `assets/`, `aktuelles/`, `projekt/`, `404.html`, `sitemap.xml`, `feed.xml`) nie von Hand ändern.
- Neue Inhalte (Beitrag, Projekt-Update, Presse): Ablauf und Ablageorte stehen in
  `docs/Veroeffentlichen.md` — genau so vorgehen, auch den Eingang in `src/eingang/` ablegen.
- Arbeitsnotizen nur über `rn('…')` (öffentlich unsichtbar). Keine Fakten erfinden — nachfragen.
- Keine Drittanbieter-Einbettungen ohne Anpassung der Datenschutzerklärung.
- Vor dem Push: im Browser prüfen (Desktop + Handybreite), dann commit + push. Kein Force-Push.
- Offene Entscheidungen des Vorstands: `docs/Offene Entscheidungen.md`.
