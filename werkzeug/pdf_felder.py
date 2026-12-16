#!/usr/bin/env python3
"""Setzt ausfüllbare Formularfelder in die gerenderte Beitrittserklärung.

Aufruf über werkzeug/pdf.mjs. Braucht PyMuPDF:  python3 -m pip install pymupdf
Die Unterschrift bleibt bewusst ohne Feld — sie wird von Hand gesetzt.
"""
import json, sys
import pymupdf

pdf, lage = sys.argv[1], sys.argv[2]
PT = 0.75  # 1 CSS-Pixel = 0,75 pt

doc = pymupdf.open(pdf)
seite = doc[0]
wahl = []
for f in json.load(open(lage)):
    r = pymupdf.Rect(f["x"] * PT, f["y"] * PT, (f["x"] + f["w"]) * PT, (f["y"] + f["h"]) * PT)
    w = pymupdf.Widget()
    w.rect = r
    w.border_width = 0
    if f["wahl"]:
        w.field_type = pymupdf.PDF_WIDGET_TYPE_RADIOBUTTON
        w.field_name = "beitrag"
        w.button_caption = f["wahl"]
        w.on_state = f["wahl"]
        w.field_value = False
    else:
        w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
        w.field_name = f["feld"]
        w.text_fontsize = 10
        w.text_font = "Helv"
        if f["feld"] == "plz":
            w.text_maxlen = 5
    w = seite.add_widget(w)
    if f["wahl"]:
        wahl.append((w.xref, f["wahl"]))

# PyMuPDF nennt den Ein-Zustand jedes Optionsfelds „False“ und kreuzt das erste
# vor. Zustände nach dem Betrag benennen und alles auf „aus“ setzen.
for xref, wert in wahl:
    n = doc.xref_get_key(xref, "AP/N")[1]
    doc.xref_set_key(xref, "AP/N", n.replace("/False", "/" + wert))
    doc.xref_set_key(xref, "AS", "/Off")
eltern = doc.xref_get_key(wahl[0][0], "Parent")[1].split()[0]
doc.xref_set_key(int(eltern), "V", "/Off")
doc.save(pdf, incremental=True, encryption=pymupdf.PDF_ENCRYPT_KEEP)
print("  %d Felder gesetzt" % len(seite.widgets() and list(seite.widgets())))
