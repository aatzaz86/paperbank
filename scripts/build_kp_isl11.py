# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Islamiyat (Compulsory) Class 11 task bank, topics and (empty) Urdu from scripts/drafts/kp_isl11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_isl11 as d
from build_kp_task import build

UNITS = {1: "ایمانیات: توحید", 2: "ایمانیات: رسالت", 3: "ایمانیات: کتبِ سماوی اور آخرت", 4: "ارکانِ اسلام",
         5: "حقوق العباد", 6: "معاشرتی ذمہ داریاں", 7: "اخلاقی برائیاں", 8: "سیرتِ طیبہ",
         9: "تعارفِ قرآن اور منتخب آیات", 10: "حدیث و سنت اور منتخب احادیث"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-11-islamiat", "KP11IS", UNITS,
          "اسلامیات (لازمی) گیارھویں جماعت، خیبر پختونخوا ٹیکسٹ بک بورڈ پشاور؛ بورڈ آف انٹرمیڈیٹ اینڈ سیکنڈری ایجوکیشن پشاور کا ماڈل پیپر",
          "Islamiyat 11, KPTBB Peshawar")
