"""Build the KP (Khyber Pakhtunkhwa) boards Mathematics 9 bank, topics and Urdu text
from scripts/drafts/kp_math9_a.py (units 1-9) and kp_math9_b.py (units 10-17).
Book: Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar — Mathematics IX (English medium).
Paper: KP boards SSC pattern (75 marks): 15 MCQ x1 + 9 of 12 short (RRQ) x4 + 4 of 6 long (ERQ) x6.
Questions written in our own words from the book; numericals verified with code.
Outputs src/data/banks/kpk-9-mathematics.json, topics-kpk-9-mathematics.json, urdu/kpk-9-mathematics.json.
Reuses the generic build() from build_kp_ph9.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_math9_a as a, kp_math9_b as b

UNITS = {1: "Matrices", 2: "Real and Complex Numbers", 3: "Logarithm",
         4: "Algebraic Expressions and Formulas", 5: "Factorization",
         6: "Algebraic Manipulation", 7: "Linear Equations and Inequalities",
         8: "Linear Graphs and Their Applications", 9: "Introduction to Coordinate Geometry",
         10: "Congruent Triangles", 11: "Parallelograms and Triangles",
         12: "Line Bisectors and Angle Bisectors", 13: "Sides and Angles of a Triangle",
         14: "Ratio and Proportion", 15: "Pythagoras Theorem",
         16: "Theorems Related with Area", 17: "Practical Geometry — Triangles"}

SECS = {
    # Unit 1 Matrices
    "1.1": "Introduction to matrices and order", "1.2": "Types of matrices",
    "1.3": "Addition and subtraction of matrices", "1.4": "Scalar multiplication",
    "1.5": "Multiplication of matrices", "1.6": "Transpose of a matrix",
    "1.7": "Determinant and inverse of a matrix", "1.8": "Solution of simultaneous linear equations",
    # Unit 2 Real and Complex Numbers
    "2.1": "Real numbers and number sets", "2.2": "Properties of real numbers",
    "2.3": "Radicals and radicands", "2.4": "Laws of exponents / indices",
    "2.5": "Complex numbers", "2.6": "Conjugate and operations on complex numbers",
    # Unit 3 Logarithm
    "3.1": "Scientific notation", "3.2": "Logarithm and exponential form",
    "3.3": "Common and natural logarithm", "3.4": "Laws of logarithm",
    "3.5": "Characteristic and mantissa", "3.6": "Applications of logarithm",
    # Unit 4 Algebraic Expressions and Formulas
    "4.1": "Algebraic expressions and polynomials", "4.2": "Operations on algebraic expressions",
    "4.3": "Basic algebraic formulas", "4.4": "Cubic formulas",
    "4.5": "Surds and rationalization", "4.6": "Finding values of expressions",
    # Unit 5 Factorization
    "5.1": "Factorization by common factors and grouping", "5.2": "Factorization using formulas",
    "5.3": "Factorization of quadratic expressions", "5.4": "Remainder theorem", "5.5": "Factor theorem",
    # Unit 6 Algebraic Manipulation
    "6.1": "HCF and LCM of polynomials", "6.2": "Relation between HCF and LCM",
    "6.3": "Simplification of algebraic fractions", "6.4": "Square root of algebraic expressions",
    # Unit 7 Linear Equations and Inequalities
    "7.1": "Linear equations in one variable", "7.2": "Equations involving radicals",
    "7.3": "Absolute value equations", "7.4": "Linear inequalities",
    "7.5": "Solving inequalities and the number line",
    # Unit 8 Linear Graphs and Their Applications
    "8.1": "Cartesian plane and coordinates", "8.2": "Graph of linear equations",
    "8.3": "Horizontal and vertical lines", "8.4": "Simultaneous equations by graph",
    "8.5": "Applications of linear graphs",
    # Unit 9 Introduction to Coordinate Geometry
    "9.1": "Distance formula", "9.2": "Collinear points", "9.3": "Midpoint formula",
    "9.4": "Types of triangles", "9.5": "Quadrilaterals",
    # Unit 10 Congruent Triangles
    "10.1": "Congruence and CPCTC", "10.2": "S.A.S and A.S.A postulates",
    "10.3": "S.S.S and H.S postulates", "10.4": "Isosceles triangle theorem",
    # Unit 11 Parallelograms and Triangles
    "11.1": "Properties of a parallelogram", "11.2": "Special parallelograms",
    "11.3": "Midpoint theorem and intercepts", "11.4": "Medians and centroid",
    # Unit 12 Line Bisectors and Angle Bisectors
    "12.1": "Right (perpendicular) bisector of a segment", "12.2": "Bisector of an angle",
    "12.3": "Concurrency (circumcentre, incentre)",
    # Unit 13 Sides and Angles of a Triangle
    "13.1": "Angle-side relationship", "13.2": "Triangle inequality",
    "13.3": "Shortest distance (perpendicular)", "13.4": "Exterior angle of a triangle",
    # Unit 14 Ratio and Proportion
    "14.1": "Ratio and proportion", "14.2": "Basic proportionality theorem",
    "14.3": "Similar triangles",
    # Unit 15 Pythagoras Theorem
    "15.1": "Pythagoras theorem and applications", "15.2": "Converse of Pythagoras theorem",
    # Unit 16 Theorems Related with Area
    "16.1": "Area of parallelograms and triangles",
    "16.2": "Figures on the same base and between the same parallels",
    # Unit 17 Practical Geometry — Triangles
    "17.1": "Construction of triangles", "17.2": "Concurrency in triangles",
    "17.3": "Equal-area constructions",
}


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([a, b], UNITS, SECS, "kpk-9-mathematics", "KP9M",
          "Mathematics IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Mathematics IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=6)
