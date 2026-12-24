"""Build PCTB Mathematics 8 (pctb-8-mathematics) bank, topics and Urdu from scripts/drafts/mid_math8.py.
Book: PCTB Mathematics Grade 8 (Single National Curriculum) — five domains split into 13 sub-domains
(used here as units 1-13). Standard middle-school term paper (60 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_math8 as d
from build_sd_ph9 import build

UNITS = {1: "Real Numbers", 2: "Estimation and Approximation", 3: "Square Roots and Cube Roots", 4: "Sets",
         5: "Ratio, Rate and Proportion", 6: "Percentage and Financial Arithmetic", 7: "Number Sequence and Patterns",
         8: "Expansion and Factorization", 9: "Linear Equations and Inequalities", 10: "Mensuration",
         11: "Congruency, Similarity and Transformation", 12: "Information Handling", 13: "Probability"}
SECS = {f"{u}.{s}": n for u, names in {
    1: ["Rational and irrational numbers", "Decimals, absolute value and ordering"],
    2: ["Rounding and significant figures", "Estimation"],
    3: ["Squares and square roots", "Cubes and cube roots"],
    4: ["Set operations", "Complement and De Morgan's laws"],
    5: ["Ratio and rate", "Direct and inverse proportion"],
    6: ["Percentage and Zakat", "Profit, loss and discount"],
    7: ["Arithmetic sequences", "Geometric sequences"],
    8: ["Expansion of expressions", "Factorization"],
    9: ["Linear equations", "Inequalities"],
    10: ["Area and volume", "Solids and the Pythagoras theorem"],
    11: ["Congruency and similarity", "Transformations"],
    12: ["Mean, median and mode", "Graphs and range"],
    13: ["Probability of simple events", "Dice, coins and balls"],
}.items() for s, n in enumerate(names, 1)}

if __name__ == "__main__":
    build([d], UNITS, SECS, "pctb-8-mathematics", "P8M",
          "PCTB Mathematics Grade 8 (Single National Curriculum); standard school term paper",
          "Mathematics 8, Punjab Curriculum and Textbook Board")
