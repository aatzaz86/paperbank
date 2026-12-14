"""Build PCTB Mathematics 8 (pctb-8-mathematics) bank, topics and Urdu from scripts/drafts/mid_math8.py.
Book: PCTB Mathematics Grade 8 (SNC 2022), 12 chapters. Standard middle-school term paper (60 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_math8 as d
from build_sd_ph9 import build

UNITS = {1: "Operations on Sets", 2: "Real Numbers", 3: "Number Systems and Exponents", 4: "Financial Arithmetic",
         5: "Polynomials", 6: "Factorization", 7: "Simultaneous Linear Equations", 8: "Fundamentals of Geometry",
         9: "Practical Geometry", 10: "Perimeter, Area and Volume", 11: "Pythagoras Theorem", 12: "Data Handling"}
SECS = {f"{u}.{s}": n for u, names in {
    1: ["Set operations and complement", "Difference and disjoint sets"],
    2: ["Rational and irrational numbers", "Operations with real numbers"],
    3: ["Exponents and their laws", "Simplifying with exponents"],
    4: ["Zakat and profit", "Mark-up, discount and tax"],
    5: ["Polynomials and degree", "Adding and subtracting polynomials"],
    6: ["Common factors and identities", "Factorizing expressions"],
    7: ["Simultaneous equations", "Solving by substitution/elimination"],
    8: ["Angles and lines", "Parallel lines and transversals"],
    9: ["Geometry instruments and figures", "Constructions"],
    10: ["Area of plane figures", "Volume of solids"],
    11: ["Pythagoras theorem", "Using Pythagoras theorem"],
    12: ["Mean, median and mode", "Probability and graphs"],
}.items() for s, n in enumerate(names, 1)}

if __name__ == "__main__":
    build([d], UNITS, SECS, "pctb-8-mathematics", "P8M",
          "PCTB Mathematics Grade 8 (SNC 2022); standard school term paper, no board exam at this level",
          "Mathematics 8, Punjab Curriculum and Textbook Board")
