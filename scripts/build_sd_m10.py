"""Build the Sindh boards Mathematics 10 bank, topics and Urdu text (ZUEB Grade X Mathematics exam syllabus 2025, 16 units)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_m10 as a

UNITS = {1: "Complex Numbers", 2: "Matrices and Determinants", 3: "Functions and Graphs", 4: "Algebraic Fractions", 5: "Linear Inequalities in Two Variables",
         6: "Quadratic Equations", 7: "Co-ordinate Geometry", 8: "Angle between Lines", 9: "Vectors in Plane", 10: "Application of Trigonometry",
         11: "Chords and Arcs of a Circle", 12: "Tangent and Angles of a Circle", 13: "Practical Geometry of Circles", 14: "Tangent to the Circle",
         15: "Cumulative Frequency and Measures of Dispersion", 16: "Probability of Combined Events"}
SECS = {"1.1": "Complex numbers: z, conjugate, modulus", "1.2": "Operations and inverses", "1.3": "Equations with complex numbers",
        "2.1": "Types and operations of matrices", "2.2": "Determinant and inverse", "2.3": "Solving equations (inverse, Cramer's rule)",
        "3.1": "Function notation", "3.2": "Types of functions", "3.3": "Composite and inverse functions", "3.4": "Graphs and absolute value",
        "4.1": "Rational and irrational expressions", "4.2": "Simplifying rational expressions", "4.3": "Operations on algebraic fractions", "4.4": "Applications",
        "5.1": "Linear inequalities in two variables", "5.2": "Regions in the plane",
        "6.1": "Standard form", "6.2": "Solving quadratic equations", "6.3": "Roots and coefficients", "6.4": "Nature of roots",
        "7.1": "Gradient: parallel and perpendicular lines", "7.2": "Equations of a line", "8.1": "Angle between lines",
        "9.1": "Vectors and magnitude", "9.2": "Position vectors", "9.3": "Operations on vectors",
        "10.1": "Trigonometric ratios of 90°-180°", "10.2": "Laws of sines and cosines", "10.3": "Area of a triangle",
        "11.1": "Circle through three points", "11.2": "Chords and arcs", "12.1": "Tangents", "12.2": "Angles in a circle",
        "13.1": "Practical geometry of circles", "14.1": "Drawing tangents",
        "15.1": "Cumulative frequency and ogive", "15.2": "Quartiles, deciles, percentiles", "15.3": "Measures of dispersion",
        "16.1": "Permutations and combinations", "16.2": "Probability"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-10-mathematics", "SM10", "Sindh Textbook Board Mathematics X (Sindh revised curriculum); units as in the ZUEB Grade X syllabus 2025",
          "Mathematics X, Sindh Textbook Board")
