# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Computer Science 10 bank, topics and (empty) Urdu from scripts/drafts/kp_cs10.py.
Paper: KP boards SSC (BISE Malakand ToS + model paper): theory 55 = 11 MCQ + 7 of 9 short x4 + 2 of 3 whole long x8. English only."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_cs10 as d
from build_kp_inter import build

KEY, PRE = "kpk-10-computer", "KP10CS"
UNITS = {1: "Programming Techniques", 2: "Programming in C", 3: "Input and Output Handling", 4: "Control Structure", 5: "Loop Structure", 6: "Computer Logic and Gates", 7: "World Wide Web and HTML"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Computer Science 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar (National Curriculum 2006)",
          "Computer Science 10, KPTBB Peshawar", part_marks={"a": 8})
