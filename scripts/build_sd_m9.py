"""Build the Sindh boards Mathematics 9 bank, topics and Urdu text from scripts/drafts/sd_m9_a.py and sd_m9_b.py.
Book: Sindh Textbook Board Mathematics IX (Science Group, Sindh revised curriculum); units as in the ZUEB Grade IX
Mathematics exam syllabus 2025. Paper: 75 marks (25 MCQs, 10 five-mark questions)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_m9_a as a, sd_m9_b as b

UNITS = {1: "Real and Complex Numbers", 2: "Ratio and Proportion", 3: "Algebraic Expressions and Algebraic Formulas", 4: "Factorization",
         5: "Linear Equations and Inequalities", 6: "Sets and Functions", 7: "Basic Statistics", 8: "Linear Graphs and their Applications",
         9: "Pythagoras' Theorem", 10: "Congruent Triangles", 11: "Parallelograms and Triangles", 12: "Line Bisectors and Angle Bisectors",
         13: "Sides and Angles of a Triangle", 14: "Projection of a Side of a Triangle", 15: "Practical Geometry (Triangles)"}
SECS = {"1.1": "Real numbers and their properties", "1.2": "Radicals and radicands", "1.3": "Laws of exponents", "1.4": "Complex numbers",
        "2.1": "Ratio and proportion", "3.1": "Algebraic expressions", "3.2": "Algebraic formulas", "3.3": "Surds", "3.4": "Rationalization",
        "4.1": "Factorization", "4.2": "Remainder and factor theorems", "4.3": "Factorization of cubic polynomials",
        "5.1": "Linear equations", "5.2": "Equations involving absolute value", "5.3": "Linear inequalities", "5.4": "Solving linear inequalities",
        "6.1": "Operations on sets", "6.2": "Properties of union and intersection", "6.3": "Venn diagrams", "6.4": "Cartesian product",
        "6.5": "Ordered pairs and binary relations", "6.6": "Functions", "7.1": "Frequency distribution", "7.2": "Cumulative frequency distribution",
        "7.3": "Measures of central tendency", "7.4": "Measures of dispersion", "8.1": "Cartesian plane and linear graphs", "8.2": "Conversion graphs",
        "8.3": "Graphic solution of equations", "9.1": "Pythagoras' theorem", "10.1": "Congruent triangles", "11.1": "Parallelograms and triangles",
        "12.1": "Line bisectors and angle bisectors", "13.1": "Sides and angles of a triangle", "14.1": "Projection of a side of a triangle",
        "15.1": "Construction of triangles", "15.2": "Figures with equal areas"}

if __name__ == "__main__":
    build([a, b], UNITS, SECS, "sindh-9-mathematics", "SM9", "Sindh Textbook Board Mathematics IX (Sindh revised curriculum); units as in the ZUEB Grade IX syllabus 2025",
          "Mathematics IX, Sindh Textbook Board")
