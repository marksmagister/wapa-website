# Veröffentlichen — wie neue Inhalte auf die Website kommen

Die Website ist eine einzige Seite (`src/website.html`), gebaut von `build.py`,
ausgeliefert von GitHub Pages unter <https://gemeinsamfuerwapa.de>. Es gibt kein CMS.
Neue Inhalte kommen so rein: **Noah gibt Text + Fotos an Claude, Claude legt sie
nach den Regeln unten an, baut, prüft und pusht.** Nach etwa einer Minute ist es live.

## Was Noah liefert

| Art | Was nötig ist |
|---|---|
| **Neuer Beitrag** (Aktuelles) | Text (auch roh, Stichpunkte oder WhatsApp-Nachricht reichen), Datum, Bereich (Grundversorgung · Bildung · Infrastruktur · Umweltschutz), Autor/in, 1–10 Fotos mit kurzer Bildunterschrift, wenn bekannt. Wer hat den Text freigegeben? |
| **Projekt-Update** | Welches Projekt, was ist neu (Stand, Beträge, Fortschritt), ggf. Fotos |
| **Neues Projekt** | Titel, Ort, Jahr, Bereich, Stand, ein bis drei Sätze, Betrag falls relevant, Foto falls vorhanden |
| **Presse** | Medium, Datum, Titel, Link |
| **Kleine Änderung** | Was wo geändert werden soll (z. B. neue Telefonnummer, Vorstand) |

## Wo alles abgelegt wird

```
src/eingang/2026-12-24-titel-kurz.md     ← das Gelieferte, unverändert + Freigabe (Vorlage: src/eingang/_vorlage.md)
src/originals/beitraege/<slug>/           ← Original-Fotos des Beitrags
assets/beitraege/<slug>/*.jpg             ← Webfassungen (erzeugt, nicht anfassen)
src/website.html                          ← der Beitrag selbst (Eintrag in NEWS)
```

`src/eingang/` ist das Archiv: Was geliefert wurde, bleibt nachvollziehbar, auch
wenn der Text auf der Website später gekürzt oder korrigiert wird.

## Ablauf (für Claude)

1. **Eingang sichern:** `src/eingang/<datum>-<slug>.md` aus der Vorlage anlegen,
   Rohtext und Angaben unverändert hineinkopieren. Fotos nach
   `src/originals/beitraege/<slug>/` kopieren (JPG/PNG; Dateinamen einfach halten,
   z. B. `01.jpg`). Slug: klein, Bindestriche, ohne Umlaute (`ue`, `ae`, `oe`, `ss`).
2. **Text redigieren:** Kurz, konkret, nachrechenbare Zahlen statt Superlative.
   Nichts erfinden — fehlende Fakten bei Noah erfragen, nicht raten. Sprache wie
   die übrigen Beiträge (Wir-Form, sachlich-warm).
3. **Eintrag anlegen:** In `src/website.html` im Array `NEWS` **ganz oben**
   (neueste zuerst):
   ```js
   {slug:'slug', t:'Titel', k:'Umweltschutz', d:'24. Dezember 2026', a:'Vorstand',
    img:'assets/beitraege/slug/01.jpg',
    galerie:[['assets/beitraege/slug/02.jpg','Bildunterschrift'], …],
    x:'Ein bis zwei Sätze Anriss für die Übersicht und die Link-Vorschau.',
    body:`<p>…</p><p>…</p>`},
   ```
   Steht im Datum `d` kein Tag (`'November 2026'`) oder liegt es deutlich zurück,
   zusätzlich `pub:'2026-12-24'` (Tag der Veröffentlichung) setzen. Danach richtet
   sich `feed.xml`, aus dem der E-Mail-Dienst neue Beiträge erkennt.
   Bei Projekten den Eintrag in `REG` (Stand `s`, Text `u`) und ggf. `PTEXT` anpassen.
4. **Bauen:** `python3 build.py --assets` (mit neuen Fotos) bzw. `python3 build.py`.
   Das erzeugt auch die Teilen-Seite `/aktuelles/<slug>/` mit Vorschaubild.
5. **Prüfen:** lokal `python3 -m http.server 8899` und `http://localhost:8899/#/aktuelles/<slug>`
   ansehen — Desktop und Handybreite. Keine Arbeitsnotizen sichtbar?
6. **Veröffentlichen:** `git add -A && git commit -m "Beitrag: <Titel>" && git push`.
   Nach ~1 Minute live. Teilen-Link für WhatsApp:
   `https://gemeinsamfuerwapa.de/aktuelles/<slug>/`
7. **Melden:** Noah den Link und eine Zeile, was online ging.

## Regeln

- `index.html`, `assets/`, `aktuelles/`, `projekt/`, `404.html`, `sitemap.xml`, `feed.xml` sind
  **erzeugt** — nie von Hand ändern. `CNAME` nie löschen.
- Arbeitsnotizen nur mit `rn('…')` — die sind öffentlich unsichtbar. Nie als normalen Text.
- Personenfotos nur mit Einverständnis der Abgebildeten; Kinder nicht erkennbar zeigen,
  wenn keine Einwilligung der Eltern vorliegt.
- Keine Einbettungen von Drittanbietern (YouTube, Google Maps, Facebook-Plugins) —
  sonst muss die Datenschutzerklärung erweitert werden. Links sind in Ordnung.
- Alte WordPress-Adressen: neue Einträge in `src/weiterleitungen.csv` werden beim
  Bauen automatisch in `404.html` übernommen.

## Zugang

- **GitHub:** Repo `marksmagister/wapa-website`, Account von Noah. Lokale Kopie
  `~/Developer/wapa-website`.
- **Domain/DNS:** Strato, Konto des Vereins (Zugangsdaten beim Vorstand, nicht hier).
  Nur nötig, wenn sich am Hosting etwas ändert. DNS: A `185.199.108.153`,
  AAAA `2606:50c0:8000::153` (GitHub Pages), MX (Mail) nicht anfassen.
