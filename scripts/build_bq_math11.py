# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Mathematics 11 (Grade XI) bank, topics and (empty) Urdu from
scripts/drafts/bq_math11.py. English-only Inter bank. 12 units of the BTBB "A Textbook of Mathematics Grade 11"
(Based on National Curriculum 2022-23). Numericals verified by scripts/check_bq_math11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_math11 as d
from build_inter import build

KEY, PRE = "balochistan-11-mathematics", "BQ11M"
UNITS = {1: "Complex Numbers", 2: "Matrices and Determinants", 3: "Sequences and Series", 4: "Miscellaneous Series",
         5: "Permutation, Combination and Probability", 6: "Mathematical Induction and Binomial Theorem",
         7: "Division of Polynomials", 8: "Vectors in Space", 9: "Fundamental Law of Trigonometry",
         10: "Trigonometric Functions and Their Graphs", 11: "Inverse Trigonometric Functions",
         12: "Solution of Trigonometric Equations"}
SECS = {
 "1.1": "Complex numbers", "1.2": "Operations and modulus", "1.3": "Polynomial equations and cube roots of unity",
 "2.1": "Matrices", "2.2": "Determinants", "2.3": "Inverse of a matrix and systems of linear equations",
 "3.1": "Arithmetic progression", "3.2": "AP terms and sums", "3.3": "Geometric progression", "3.4": "Means and infinite geometric series",
 "4.1": "Miscellaneous series", "4.2": "Sums of natural numbers, squares and cubes",
 "5.1": "Factorial", "5.2": "Permutations and combinations", "5.3": "Probability",
 "6.1": "Mathematical induction", "6.2": "Binomial theorem",
 "7.1": "Remainder theorem", "7.2": "Factor theorem", "7.3": "Synthetic and long division",
 "8.1": "Vectors", "8.2": "Magnitude and dot product", "8.3": "Cross product and scalar triple product",
 "9.1": "Measurement of angles", "9.2": "Trigonometric ratios and identities", "9.3": "Compound, double and half angles",
 "10.1": "Periods and graphs", "10.2": "Domain and range",
 "11.1": "Inverse trigonometric functions", "11.2": "Principal values",
 "12.1": "Trigonometric equations", "12.2": "Solutions in an interval",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Mathematics Grade 11 (Based on National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Mathematics Grade 11, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
