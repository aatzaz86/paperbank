# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Computer Science 9 bank, topics and (empty) Urdu from scripts/drafts/kp_cs9.py.
Paper: KP boards SSC (BISE Malakand ToS + model paper): theory 55 = 11 MCQ + 7 of 9 short x4 + 2 of 3 whole long x8. English only."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_cs9 as d
from build_kp_inter import build

KEY, PRE = "kpk-9-computer", "KP9CS"
UNITS = {1: "Fundamentals of Computer", 2: "Fundamentals of Operating System", 3: "Office Automation", 4: "Data Communication", 5: "Computer Networks", 6: "Computer Security and Ethics"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Computer Science 9, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar (National Curriculum 2006)",
          "Computer Science 9, KPTBB Peshawar", part_marks={"a": 8})
