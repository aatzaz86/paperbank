# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Mathematics 9 bank, topics and Urdu from scripts/drafts/bq_math9.py.
Bilingual (English + Urdu) chapter engine, so the app offers English / Urdu / Both. 11 units of the BTBB
Maths 9 book (National Curriculum 2022-23). Numericals verified by scripts/check_bq_math9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_math9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-mathematics", "BQ9M"
UNITS = {1: "Real Numbers", 2: "Logarithms", 3: "Sets and Functions", 4: "Factorization and Algebraic Manipulation",
         5: "Linear Equations and Inequalities", 6: "Trigonometry and Bearing", 7: "Coordinate Geometry",
         8: "Geometry of Straight Lines", 9: "Mathematical Logic and Polygons", 10: "Practical Geometry of Triangles",
         11: "Basic Statistics and Probability"}
SECS = {
 "1.1": "Rational and irrational numbers", "1.2": "Properties of real numbers", "1.3": "Radicals and exponents",
 "2.1": "Scientific notation", "2.2": "Logarithm and its laws", "2.3": "Common logarithm", "2.4": "Applications of logarithm",
 "3.1": "Sets and operations", "3.2": "Venn diagrams and De Morgan's laws", "3.3": "Relations and functions",
 "4.1": "Factorization", "4.2": "Remainder and factor theorem", "4.3": "HCF and LCM", "4.4": "Square root of algebraic expressions",
 "5.1": "Linear equations", "5.2": "Equations involving absolute value", "5.3": "Linear inequalities",
 "6.1": "Measurement of angles", "6.2": "Trigonometric ratios", "6.3": "Trigonometric identities",
 "6.4": "Angles of elevation and depression", "6.5": "Bearing",
 "7.1": "Distance formula", "7.2": "Midpoint formula", "7.3": "Collinear points",
 "8.1": "Properties of angles", "8.2": "Congruent triangles", "8.3": "Parallel lines and transversal",
 "9.1": "Mathematical logic", "9.2": "Polygons",
 "10.1": "Construction of triangles", "10.2": "Construction of angles",
 "11.1": "Frequency distribution", "11.2": "Measures of central tendency", "11.3": "Probability",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Mathematics 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Mathematics 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
