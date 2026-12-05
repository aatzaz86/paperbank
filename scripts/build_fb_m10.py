"""Build the Federal Board (FBISE) Mathematics 10 (SSC-II) bank and topics from scripts/drafts/fb_m10.py.
Units group the FBISE AF 2025 SLOs (NCP 2022-23). Kinds: obj (MCQ, 1 mark), srq (4 marks), erq (8 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_m10 as d
from fb12_build import build

UNITS = {1: "Complex Numbers", 2: "Quadratic Equations and Inequalities", 3: "Matrices and Determinants", 4: "Functions and Absolute Value",
         5: "Rational Expressions and Equations", 6: "Linear Inequalities and Graphs of Functions", 7: "Vectors", 8: "Trigonometry",
         9: "Circles: Chords, Arcs and Tangents", 10: "Practical Geometry of Circles", 11: "Statistics and Probability"}
LETTER = {u: ("A" if u <= 6 else "B" if u <= 10 else "C") for u in UNITS}
SLO = {"A-01": "Complex numbers: conjugate, modulus, real and imaginary parts (SLO M-10-A-01 to 06)",
       "A-02": "Operations and inverses of complex numbers (SLO M-10-A-02 to 06)",
       "A-03": "Argand diagram and simultaneous equations with complex coefficients (SLO M-10-A-08 to 11)",
       "A-04": "Quadratic equations, roots and coefficients, quadratic inequalities (SLO M-10-A-12 to 21, 46, 51)",
       "A-05": "Matrices, determinants, inverse and simultaneous equations (SLO M-10-A-22 to 28)",
       "A-06": "Functions, composition, inverse and absolute value (SLO M-10-A-29 to 38)",
       "A-07": "Rational expressions, fractional and radical equations, changing the subject (SLO M-10-A-39 to 43, 47 to 49)",
       "A-08": "Linear inequalities, exponential and other graphs (SLO M-10-A-44, 45, 50 to 57)",
       "B-01": "Vectors and translations (SLO M-10-B-01 to 10)", "B-02": "Trigonometry: sine and cosine rules, heights and distances (SLO M-10-B-11 to 14)",
       "B-03": "Chords, arcs, cyclic quadrilaterals and tangents (SLO M-10-B-15 to 33)", "B-04": "Practical geometry of circles (SLO M-10-B-34 to 40)",
       "C-01": "Probability", "C-02": "Cumulative frequency and ogives"}

if __name__ == "__main__":
    build(d, "M", "mathematics", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Mathematics SSC-II (NCP 2022-23, 2025)",
          "Mathematics 10 (FBISE SSC-II, NCP 2022-23), units group the FBISE SLOs", "M", cls=10)
