# -*- coding: utf-8 -*-
"""Build the KP (KPTBB / BISE Peshawar) Urdu 12 task-paper bank from scripts/drafts/kp_urdu12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_urdu12 as d
from build_kp_task import build
UNITS = {1: "نثر", 2: "نظم و غزل", 3: "قواعد و ادبی اصطلاحات", 4: "تحریر"}
if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-12-urdu", "KP12UR", UNITS,
          "اردو (لازمی) بارھویں جماعت، خیبر پختونخوا ٹیکسٹ بک بورڈ پشاور؛ بورڈ آف انٹرمیڈیٹ اینڈ سیکنڈری ایجوکیشن پشاور کا ماڈل پیپر",
          "Urdu 12, KPTBB Peshawar")
