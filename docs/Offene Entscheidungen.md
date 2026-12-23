---
type: reference
created: 2026-08-19
updated: 2026-12-16
maintained_by: noah
holds_state: true
tags: [wapa, website, entscheidungen]
---

# Offene Entscheidungen — Website Gemeinsam für Wapa

Die Liste, die Noah mit dem Vorstand durchgeht. **Eine Zeile je Entscheidung, hier
und sonst nirgends.** Entschiedenes wandert nach unten unter *Erledigt*, mit Datum
und Begründung — gelöscht wird nichts.

`Markenleitfaden.html` enthält noch eine ältere Fassung von sieben dieser Punkte
zum Vorlesen. Die beiden laufen auseinander, sobald hier etwas entschieden wird;
maßgeblich ist diese Datei.

Live: **<https://gemeinsamfuerwapa.de>** (seit 10.12.2026)

Legende: **⬜ offen** · **◐ teilweise** · **✅ entschieden** · **↺ zurückgestellt**


## Stand nach dem Start (16.12.2026)

Die Seite ist seit 10.12.2026 live. Die frühere Triage „was den Start blockiert“
ist damit überholt; was davon erledigt ist, steht unten unter *Erledigt*.
Was jetzt am meisten zählt, weil es öffentlich sichtbar ist:

| # | | Warum |
|---|---|---|
| **B20** | **Fotos zur Corona-Hilfe** | ⬜ | Noah sieht sie sich später an. |
| **B21** | **Betterplace** | ⬜ | Vorerst entfernt. Später ein neues Projekt für die Agrarschule anlegen und verlinken. |
| **B22** | **Einzugstermin der Beiträge** | ⬜ | Im Beitrittsformular steht vorerst „im März“. Monat bestätigen und möglichst einen Tag nennen. |
| **B12** | Register 2024/2025 bestätigen | Datierung der ersten Pumpe prüfen. |
| **B13** | Agrarschule-Zahlen freigeben | Aktuelle Beträge fehlen. |

---

## A · Marke und Gestaltung

| # | Entscheidung | Stand | Worum es geht |
|---|---|---|---|
| A1 | **Gibt es das Logo als Vektor?** | ⬜ | In der Mediathek der Website liegt kein SVG (geprüft 19.08.2026; die einzige Vektor-Suchtreffer-PNG war das Betterplace-Logo). Vorhanden ist nur `2018/07/gemeinsam-fuer-wapa-logo.jpg`, 300×158 px, mit eingebranntem schwarzem Rahmen und ohne Transparenz. **Bei Bateau Blanc nachfragen.** Ohne Vektor bleibt das Zeichen auf Stempel-Größe beschränkt und kann nicht in die Kopfzeile. |
| A2 | **Farbkorrektur annehmen?** | ⬜ | Ein Grün, ein Gold statt heute fünf Goldtönen. Vier der fünf bestehenden Goldtöne fallen bei WCAG AA auf Weiß durch, die Überschriften-Orange `#FF9800` mit 2,16:1 (nötig sind 4,5:1). Farb*richtung* bleibt, nur die Helligkeit wird korrigiert. |
| A3 | **Laterit als dritte Flächenfarbe?** | ⬜ | Neu vorgeschlagen: `#7E3A20`, das Rot des Bodens in Sanguié. Es ist auf jedem der 29 neuen Fotos zu sehen und ist die einzige Farbe, die aus dem Ort kommt statt aus einer Themenvorlage. Grün und Gold bleiben unverändert. |
| A4 | **Schriftwechsel?** | ⬜ | Montserrat/Raleway → **Fraunces** (Auszeichnung) + **Atkinson Hyperlegible** (Text), beide frei lizenziert (SIL OFL). Montserrat ist die Standardschrift unzähliger Vorlagen; Atkinson ist für Menschen mit Sehschwäche entworfen, was zur älteren Spenderschaft und zum WCAG-Befund passt. Es gibt keine Drucksachen, an die man gebunden wäre. |
| A5 | **Logo nur als Stempel?** | ⬜ | Im Entwurf steht das Logo im Fuß jeder Seite und neben dem Spendenkonto — nicht in der Kopfzeile, weil die zwei Textzeilen bei rund 40 px Höhe unleserlich werden. Der schwarze Rahmen ist bewusst stehengelassen. Hängt an A1: mit Vektor wäre die Kopfzeile möglich. |
| A6 | **Kurzclaim „Hilfe zur Selbsthilfe. Aus Wapa, für Sanguié."** | ⬜ | Übernehmen oder fallenlassen. Im aktuellen Entwurf **nicht** verwendet — dort trägt die Herkunftsgeschichte den Einstieg. |

## B · Inhalt und Recht

| # | Entscheidung | Stand | Worum es geht |
|---|---|---|---|
| B1 | **Welche Zahlen dürfen veröffentlicht werden?** | ⬜ | Betrifft „120 Frauen", „4 Wasseranlagen" und vor allem **„100 % der Spenden in Projekte"** — letzteres trägt rechtliches Gewicht und müsste belegbar sein. Der neue Entwurf verzichtet auf alle drei und nennt stattdessen nachrechenbare Einzelbeträge (2 € ein Baum, 150 € ein Monatslohn). **Wenn der Vorstand zustimmt, erledigt sich die Frage.** |
| B2 | **Gendern: Doppelpunkt, Paarform oder neutral?** | ⬜ | Heute uneinheitlich: der Beitrag von 2024 schreibt „Bewohner:innen", ältere Texte nutzen die Paarform, wieder andere nur die männliche Form. Einmal festlegen und beim Übertragen durchziehen. |
| B3 | **Brunnentiefe: 81 m oder 83 m?** | ⬜ | Widerspruch in den eigenen Quellen — Beitrag *Brunnenbau2* schreibt 81 m, das Portfolio *Wasser für Wapa* schreibt 83 m. Im Entwurf steht 81 m. |
| B4 | **Vier Säulenseiten auflösen?** | ⬜ | Grundversorgung, Bildung, Infrastruktur und Umweltschutz haben **wörtlich denselben** Einleitungstext und unterscheiden sich nur in der Projektliste. Der Entwurf ersetzt sie durch einen Filter über dem Projektregister. Braucht dann eine Weiterleitungskarte. |
| B5 | **18 verwaiste `slide-page`-Einträge ersatzlos streichen?** | ⬜ | Demo-Reste des Avada-Themes (`charity-blog-post-1`, `charity-farming`, `charity-shelter` …), stehen in der Sitemap und sind indexierbar. Vorschlag: ohne Weiterleitung entfernen. |
| B7 | **Beitrag „So sieht der Waldgarten heute aus" veröffentlichen?** | ⬜ | Die Fotos vom 12.08.2026 sind als erster neuer Beitrag seit Januar 2024 angelegt. **Den Text hat der Entwurf beigesteuert** — er gehört vom Verein geschrieben oder wenigstens abgenommen, bevor er online geht. Er wäre zugleich der Testlauf für den neuen Weg: eine Markdown-Datei plus ein Ordner Bilder. |
| B8 | **Bildzuordnung prüfen** | ⬜ | Zuordnung der alten Archivfotos zu den Projekten bestätigen. |
| B9 | **Datenschutzerklärung neu fassen** | ◐ | **Stand 12.12.2026:** neu gefasst für statisches Hosting (10.12.) und um GoatCounter ergänzt (12.12.). Offen ist nur noch, ob jemand mit Sachkenntnis drübergeschaut hat. Bisheriger Text: Die bestehende beschreibt eine WordPress-Installation mit Cookies, Analysewerkzeugen und PayPal — auf einer statischen Seite trifft davon fast nichts mehr zu. Sie unverändert zu übernehmen wäre falsch. Im Entwurf steht deshalb eine Seite, die auflistet, was sich ändert; die Endfassung gehört von jemandem geprüft, der sich damit auskennt. **Nebenbefund:** Die alte Erklärung behauptet schon heute, die Google Fonts seien lokal installiert — auf der Live-Seite stimmt das nicht, auf der neuen jetzt schon. |

| B11 | **Vorstandsseite: wer, mit Foto, mit Lebenslauf?** | ⬜ | Vorgemerkt für später, nicht für diesen Durchgang (Einordnung siehe Overview). Zu klären, bevor irgendetwas gebaut wird: **(a) Einwilligung** jeder abgebildeten Person zu Foto und Lebenslauf — das sind personenbezogene Daten auf einer öffentlichen Seite. **(b) Wer wird aufgenommen?** Satzung und „Über uns“ nennen drei Vorstandsmitglieder, das Impressum zusätzlich Anne Schmitz als Kassenprüferin — die Quellen sind sich heute uneins. **(c) Marlis Schmitt-Sickinger**, Mitgründerin, 2020 verstorben: eigener Eintrag, Erwähnung in der Vereinsgeschichte oder nur der bestehende Nachruf? Das ist eine Frage für den Vorstand, nicht für die Gestaltung. **(d) Porträtfotos** existieren bisher nicht und müssten gemacht werden. |

| B12 | **Projektregister** | ◐ | Stand und Zuordnung am 23.12.2026 aktualisiert. Datierung der ersten Pumpe in Wapa noch prüfen (2017 laut Präsentation, 2016 laut Website). |
| B13 | **Agrarschule** | ◐ | Als größtes laufendes Vorhaben aufgenommen. Aktuelle Finanzierung noch zu bestätigen, keine Summe veröffentlicht. |
| **B14** | **Mitgliedsbeitrag** | ✅ | 23.12.2026 (Noah): gleicher Beitrag, jetzt monatlich dargestellt. 2/5/10 € im Monat (24/60/120 € im Jahr) oder eigener Betrag, kein Mindestbetrag, Abbuchung einmal jährlich. Kein Beschluss der Mitgliederversammlung nötig. |
| **B16** | **Unterrichtsraum** | ✅ | 23.12.2026 (Noah): 3.600 € stimmen weiterhin. |
| **B18** | **Beitrittserklärung** | ✅ | 23.12.2026: PDF auf Monatsbeträge mit Jahressummen umgestellt. |
| B20 | **Fotos zur Corona-Hilfe** | ⬜ | Noah sieht sie sich später an. |
| B21 | **Betterplace** | ⬜ | Vorerst entfernt. Später ein neues Projekt für die Agrarschule anlegen und verlinken. |
| B19 | **„e. V.“ und Registernummer** | ✅ | 23.12.2026 (Noah): Kein Eintrag bei handelsregister.de, Satzung 2021 sieht keinen vor. „e. V.“ von der Seite genommen. |
| B22 | **Einzugstermin der Beiträge** | ⬜ | Vorerst „im März“ (Noah, 23.12.2026). Monat bestätigen, möglichst mit Tag; steht so als Vorabankündigung im Beitrittsformular. |
| B17 | **Serverraum** | ✅ | Gebaut und heute Verkaufsraum der Frauenschule. |

## C · Betrieb

| # | Entscheidung | Stand | Worum es geht |
|---|---|---|---|
| C1 | **Wer veröffentlicht künftig?** | ⬜ | Eine Person plus Vertretung. Beim gewählten Weg (Markdown im Repository) kann nur veröffentlichen, wer Zugriff hat — praktisch Noah. **Decap CMS** ist der Rückfallweg, falls Caro oder Bertrand ein Login brauchen. |
| C2 | **Wer verfügt über Domain und DNS?** | ✅ | Siehe *Erledigt*. |

---

## Erledigt

*Stand vor Noahs Antworten am 23.12.2026:*

- B14 · **Mitgliedsbeitrag** · ⬜ · 23.12.2026, ersetzt die bisherige Regelung im Entwurf. 25/50/100 € oder eigener Jahresbeitrag, ohne Mindestbetrag. Klären, ob die Mitgliederversammlung nach § 8 noch förmlich darüber beschließen muss.
- B16 · **Unterrichtsraum** · ⬜ · Prüfen, ob der veröffentlichte Preis von 3.600 € pro Unterrichtsraum wegen der Inflation angepasst werden muss. Bis dahin bleibt er sichtbar.
- B18 · **Beitrittserklärung** · ◐ · Am 23.12.2026 angepasst, PDF neu erzeugt. Beschluss zum Beitrag offen (B14).

**B16 · Unterrichtsraum** — entschieden 16.12.2026 (Noah): überall **3.600 €**.
Die 3.050 € aus der ersten Bauphase 2018 stehen nicht mehr auf der Seite; die
Gesamtsumme 10.600 € für drei Räume plus Sanitär bleibt als Geschichte stehen.
*23.12.2026: Preis wegen Inflation erneut zu prüfen, siehe B16 oben.*

**B18 · Beitrittserklärung** — erledigt 16.12.2026 (Noah). Das PDF nennt jetzt den
Mindestbeitrag von 12 € im Jahr und bietet 25/50/100 € oder einen eigenen Betrag
an — bewusst höher verankert. Es ist am Rechner ausfüllbar (Unterschrift von Hand).
Das unterschriebene Mandat per Foto oder Scan zurückzuschicken bleibt so; der
Verein macht das seit Jahren.
*23.12.2026: PDF ohne Mindestbeitrag neu erzeugt.*

**B14 · Mitgliedsbeitrag** — umgesetzt 10.12.2026 als Mindestbeitrag **12 € im
Jahr** („beschlossene 12 EUR“, Commit zum Livebetrieb). Die Stufen 25/50/100 €
stehen nicht mehr auf der Seite, wohl aber noch im PDF (B18).
*Ersetzt durch das Feedback vom 23.12.2026, siehe B14 oben (Mitgliederversammlung offen).*

**C2 · Domain und DNS** — erledigt 10.12.2026. gemeinsamfuerwapa.de (Strato)
zeigt auf GitHub Pages; die Seite ist dort live. Die `CNAME`-Datei im Repo
gehört dazu und darf nicht gelöscht werden.

**Impressum: Kassenprüferin** — erledigt 10.12.2026. Das Impressum wurde für den
Start neu gefasst; Anne Schmitz steht dort nicht mehr. Offen bleibt die
Registernummer (B19, erledigt 23.12.2026).

**B6 · Herkunftsgeschichte und Urheberschaft des Zitats** — erteilt 21.08.2026.
Bertrand Bazie hat bestätigt, dass der Text auf der Projektseite *Wasser für Wapa*
von ihm stammt und dass der Verein die Geschichte über seinen Vater so erzählen
darf. Das Zitat auf der Startseite ist ihm seither **namentlich** zugeschrieben;
vorher stand dort die Quelle. *(Falls die Freigabe enger gemeint war als beide
Teilfragen, hier korrigieren — die Zuschreibung hängt daran.)*

**B10 · Facebook und LinkedIn** — erledigt 21.08.2026. Die LinkedIn-Seite des Vereins
existiert und wird bespielt: <https://www.linkedin.com/company/gemeinsam-für-wapa/>.
Ich hatte sie zuvor fälschlich entfernt — die Adresse mit „ü“ antwortete von Anfang an
mit 200, ich hatte das wegen der 404 der ASCII-Schreibweise verworfen. Wieder im Fuß.
Die Facebook-Gruppe bleibt wie auf der Live-Seite übernommen; sie ließ sich maschinell
nicht prüfen, weil Facebook solche Abrufe blockt. Einmal von Hand anklicken.

**C3 · Schriften selbst hosten** — erledigt 21.08.2026. Die gehostete Fassung lädt
Fraunces und Atkinson Hyperlegible von ihrem eigenen Server; es besteht keine
Verbindung mehr zu Google. Damit stimmt endlich, was die Datenschutzerklärung
ohnehin schon behauptet. Die Dateien liegen unter `assets/fonts/`, eingebunden
über `fonts.css`. *(Betrifft weiterhin B9: die Erklärung selbst muss trotzdem neu.)*

**B15 · Banakio oder Bankio** — erledigt 14.09.2026. Richtig ist **Banakio**
(Noah). Im Register standen Titel, Ortsfeld, Projekttext und der Slug auf
„Bankio“. Alle vier sind berichtigt, der Slug heißt jetzt `wasser-banakio`.
Die Abwägung „richtige Schreibweise gegen geteilte Links“ war keine: eine
Zeile im Generator (`SLUG_ALT`) löst die alte Adresse auf die neue auf, beide
führen auf dieselbe Seite. Geprüft — `#/projekt/wasser-bankio` und
`#/projekt/wasser-banakio` zeigen beide *Solar-Wasseranlage Banakio*.
