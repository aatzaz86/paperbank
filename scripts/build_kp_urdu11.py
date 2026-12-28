# -*- coding: utf-8 -*-
"""Build the KP (BISE Peshawar / KPTBB) Urdu Class 11 task-paper bank from scripts/drafts/kp_urdu11.py.
Units: 1 نثر, 2 نظم و غزل, 3 قواعد و ادبی اصطلاحات, 4 تحریر. Prints in Urdu."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_urdu11 as d
from build_kp_task import build
UNITS = {1: "نثر", 2: "نظم و غزل", 3: "قواعد و ادبی اصطلاحات", 4: "تحریر"}
if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-11-urdu", "KP11UR", UNITS,
          "اردو (لازمی) گیارھویں جماعت، خیبر پختونخوا ٹیکسٹ بک بورڈ پشاور؛ بورڈ آف انٹرمیڈیٹ اینڈ سیکنڈری ایجوکیشن پشاور کا ماڈل پیپر",
          "Urdu 11, KPTBB Peshawar")
