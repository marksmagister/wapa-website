#!/usr/bin/env python3
"""Erzeugt die QR-Codes für Überweisungen (EPC-Standard, „GiroCode“) nach src/spendencodes/.

    python3 -m pip install segno
    python3 werkzeug/spendencodes.py

Nur nötig, wenn sich Konto, Beträge oder Verwendungszweck ändern. Dann auch
spendenBlock() in src/website.html anpassen. build.py kopiert die Dateien nach assets/.
"""
import os
import segno

EMPFAENGER = "Mudawane Wapa Yila Sigmaringen"   # wie im SEPA-Mandat der Beitrittserklärung
IBAN = "DE18653510500000038728"
BIC = "SOLADES1SIG"
CODES = {"frei": ("", "Spende"), "2": ("EUR2", "Spende"),
         "15": ("EUR15", "Patenschaft"), "150": ("EUR150", "Spende")}

ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "spendencodes")
os.makedirs(ziel, exist_ok=True)
for name, (betrag, zweck) in CODES.items():
    inhalt = "\n".join(["BCD", "002", "1", "SCT", BIC, EMPFAENGER, IBAN, betrag, "", "", zweck])
    segno.make(inhalt, error="m", micro=False).save(
        os.path.join(ziel, name + ".svg"), border=4, dark="#231D18", light="#FFFFFF", xmldecl=False,
        svgclass=None, lineclass=None, omitsize=True)
