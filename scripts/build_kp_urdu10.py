# -*- coding: utf-8 -*-
"""Build the KP (KPTBB / BISE Malakand pattern) Urdu 10 task-paper bank from scripts/drafts/kp_urdu10.py.
The KPTBB Urdu 10 lesson list could not be found online, so prose passages are original and verse is classical (pre-1929),
like KP Urdu 11 and 12."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_urdu10 as d
from build_kp_task import build
UNITS = {1: "نثر", 2: "نظم و غزل", 3: "قواعد و ادبی اصطلاحات", 4: "تحریر"}
if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-10-urdu", "KP10UR", UNITS,
          "اردو (لازمی) جماعت دہم، خیبر پختونخوا ٹیکسٹ بک بورڈ پشاور؛ کے پی بورڈز کا ٹیبل آف اسپیسیفیکیشن اور ماڈل پیپر",
          "Urdu 10, KPTBB Peshawar")
