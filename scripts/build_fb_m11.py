"""Build the Federal Board (FBISE) Mathematics 11 (HSSC-I) bank and topics from scripts/drafts/fb_m11.py.
Units are the topics of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj / obj_s (0.75), srq (4), erq (8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_m11 as d
from fb12_build import build

UNITS = {1: "Complex Numbers", 2: "Matrices and Determinants", 3: "Sequences and Series", 4: "Mathematical Induction and Binomial Theorem",
         5: "Division of Polynomials", 6: "Vectors in Space", 7: "Fundamental Law of Trigonometry", 8: "Trigonometric Functions",
         9: "Permutation and Combination"}
LETTER = {**{u: "A" for u in range(1, 6)}, 6: "B", 7: "B", 8: "B", 9: "C"}
SLO = {
    "A-01": "Powers of i", "A-02": "Conjugate, modulus and argument", "A-03": "Operations on complex numbers", "A-04": "Complex roots of equations",
    "A-05": "Matrix operations and transpose", "A-06": "Determinants and their properties", "A-07": "Inverse of a matrix",
    "A-08": "Systems of linear equations", "A-09": "Arithmetic progressions", "A-10": "Arithmetic series and applications",
    "A-11": "Geometric progressions", "A-12": "Arithmetic and geometric means", "A-13": "Infinite and arithmetico-geometric series",
    "A-14": "Harmonic progressions", "A-15": "Mathematical induction", "A-16": "Binomial theorem: general term",
    "A-17": "Binomial expansion and coefficients", "A-18": "Binomial approximation", "A-19": "Long and synthetic division",
    "A-20": "Remainder Theorem", "A-21": "Factor Theorem",
    "B-01": "Vectors in space, magnitude and direction", "B-02": "Scalar product", "B-03": "Vector product", "B-04": "Scalar triple product",
    "B-05": "Fundamental law and compound angles", "B-06": "Double and triple angle identities", "B-07": "Sum and product formulae",
    "B-08": "Domain and range of trigonometric functions", "B-09": "Periods of trigonometric functions", "B-10": "Even and odd functions",
    "B-11": "Graphs and modelling with trigonometric functions",
    "C-01": "Factorials", "C-02": "Permutations", "C-03": "Combinations", "C-04": "Counting principles",
}

if __name__ == "__main__":
    build(d, "M", "mathematics", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Mathematics HSSC-I, 50% MCQs (NCP 2022-23); National Book Foundation Mathematics 11",
          "Mathematics 11 (FBISE HSSC-I, NCP 2022-23), topics = Assessment Framework topics", "M", cls=11)
