# Website Gemeinsam für Wapa — Hinweise für Claude

Live: https://gemeinsamfuerwapa.de (GitHub Pages, Domain bei Strato). Noah pflegt die Seite.

- Quelle ist `src/website.html`; `python3 build.py` (`--assets` bei neuen Fotos) erzeugt alles andere.
  Erzeugtes (`index.html`, `assets/`, `aktuelles/`, `projekt/`, `404.html`, `sitemap.xml`, `feed.xml`) nie von Hand ändern.
- Neue Inhalte (Beitrag, Projekt-Update, Presse): Ablauf und Ablageorte stehen in
  `docs/Veroeffentlichen.md` — genau so vorgehen.
- Dieses Repository ist öffentlich. Notizen, Rohtexte, Freigaben und offene Fragen ausschließlich privat außerhalb von Git ablegen. Keine Fakten erfinden.
- Keine Drittanbieter-Einbettungen ohne Anpassung der Datenschutzerklärung.
- Vor dem Push: im Browser prüfen (Desktop + Handybreite), dann commit + push. Kein Force-Push.
