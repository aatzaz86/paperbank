"""Build PCTB Mathematics 7 (pctb-7-mathematics) bank, topics and Urdu from scripts/drafts/mid_math7.py.
Book: PCTB Mathematics Grade 7 (SNC 2022), 13 chapters. Standard middle-school term paper (60 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_math7 as d
from build_sd_ph9 import build

UNITS = {1: "Sets", 2: "Rational Numbers", 3: "Decimals", 4: "Squares and Square Roots", 5: "Ratio and Proportion",
         6: "Financial Arithmetic", 7: "Algebraic Expressions", 8: "Linear Equations", 9: "Distance, Time and Speed",
         10: "Angles and Polygons", 11: "Perimeter and Area", 12: "Surface Area and Volume", 13: "Data Handling"}
SECS = {f"{u}.{s}": n for u, names in {
    1: ["Sets and their notation", "Union, intersection and subsets"],
    2: ["Rational numbers and inverses", "Operations on rational numbers"],
    3: ["Decimals and fractions", "Operations on decimals"],
    4: ["Squares and perfect squares", "Square roots"],
    5: ["Ratio", "Proportion (direct and inverse)"],
    6: ["Profit, loss and discount", "Percentage, tax and profit percentage"],
    7: ["Algebraic terms and like terms", "Simplifying and evaluating expressions"],
    8: ["Solving simple equations", "Word problems and equations"],
    9: ["Speed, distance and time", "Problems on motion"],
    10: ["Angles and their pairs", "Polygons and interior angles"],
    11: ["Area of plane figures", "Circle and composite figures"],
    12: ["Volume of solids", "Surface area of solids"],
    13: ["Mean, mode and median", "Probability"],
}.items() for s, n in enumerate(names, 1)}

if __name__ == "__main__":
    build([d], UNITS, SECS, "pctb-7-mathematics", "P7M",
          "PCTB Mathematics Grade 7 (SNC 2022); standard school term paper, no board exam at this level",
          "Mathematics 7, Punjab Curriculum and Textbook Board")
