# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Physics Class 11 bank, topics and (empty) Urdu from scripts/drafts/kp_ph11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_ph11 as d
from build_kp_inter import build

KEY, PRE = "kpk-11-physics", "KP11PH"
UNITS = {1: "Measurement", 2: "Vectors and Equilibrium", 3: "Forces and Motion", 4: "Work and Energy",
         5: "Rotational and Circular Motion", 6: "Fluid Dynamics", 7: "Oscillations", 8: "Waves",
         9: "Physical Optics", 10: "Thermodynamics"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Physics 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Physics 11, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
