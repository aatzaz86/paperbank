# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Mathematics 11 bank, topics and (empty) Urdu from scripts/drafts/kp_math11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_math11 as d
from build_kp_inter import build

KEY, PRE = "kpk-11-mathematics", "KP11M"
UNITS = {1: "Complex Numbers", 2: "Matrices and Determinants", 3: "Vectors", 4: "Sequences and Series", 5: "Miscellaneous Series", 6: "Permutation, Combination and Probability", 7: "Mathematical Induction and Binomial Theorem", 8: "Functions and Graphs", 9: "Linear Programming", 10: "Trigonometric Identities of Sum and Difference of Angles", 11: "Application of Trigonometry", 12: "Graphs of Trigonometric and Inverse Trigonometric Functions and Solution of Trigonometric Equations"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Mathematics 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", "Mathematics 11, KPTBB Peshawar", part_marks={"a": 5, "b": 5})
