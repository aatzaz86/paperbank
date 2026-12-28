# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Physics 12 bank, topics and (empty) Urdu from scripts/drafts/kp_ph12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_ph12 as d
from build_kp_inter import build

KEY, PRE = "kpk-12-physics", "KP12PH"
UNITS = {11: "Electrostatics", 12: "Current Electricity", 13: "Electromagnetism", 14: "Electromagnetic Induction",
         15: "Alternating Current", 16: "Physics of Solids", 17: "Electronics", 18: "Dawn of Modern Physics",
         19: "Atomic Spectra", 20: "Nuclear Physics"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Physics 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Physics 12, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
