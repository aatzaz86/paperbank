# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Mathematics 12 bank, topics and (empty) Urdu from scripts/drafts/kp_math12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_math12 as d
from build_kp_inter import build

KEY, PRE = "kpk-12-mathematics", "KP12M"
UNITS = {1: "Introduction to Symbolic Package: Maple", 2: "Functions and Limits", 3: "Differentiation",
         4: "Higher Order Derivatives and Applications", 5: "Differentiation of Vector Functions", 6: "Integration",
         7: "Plane Analytic Geometry: Straight Line", 8: "Conics I", 9: "Conics II", 10: "Differential Equations",
         11: "Partial Differentiation", 12: "Introduction to Numerical Methods"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Mathematics 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Mathematics 12, KPTBB Peshawar", part_marks={"a": 5, "b": 5})
