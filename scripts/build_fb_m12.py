"""Build the Federal Board (FBISE) Mathematics 12 (HSSC-II) bank and topics from scripts/drafts/fb_m12.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj (1), srq (4), erq (8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_m12 as d
from fb12_build import build

UNITS = {1: "Functions and Graphs", 2: "Limits and Continuity", 3: "Differentiation", 4: "Applications of Derivatives",
         5: "Integration", 6: "Kinematics", 7: "Differential Equations", 8: "Numerical Methods", 9: "Analytical Geometry",
         10: "Vector Valued Functions", 11: "Inverse Trigonometric Functions", 12: "Conic Sections"}
LETTER = {**{u: "A" for u in range(1, 9)}, **{u: "B" for u in range(9, 13)}}
SLO = {
    "A-01": "Domain and range of functions", "A-03": "Inverse functions", "A-09": "Intersecting graphs",
    "A-11": "Algebraic and transcendental functions", "A-13": "Logarithmic functions", "A-15": "Graphs of exponential and logarithmic functions",
    "A-16": "Exponential growth", "A-17": "Exponential models", "A-18": "Modulus functions", "A-19": "Transformations of graphs",
    "A-20": "Graphs of transformed modulus functions",
    "A-21": "Limits by factorising", "A-22": "Limit theorems and standard limits", "A-23": "Continuity at a point", "A-24": "Making a function continuous",
    "A-29": "Gradient of a curve", "A-33": "Derivative from first principles", "A-36": "Product and quotient rules", "A-38": "Chain rule",
    "A-40": "Derivatives of trigonometric and inverse trigonometric functions", "A-41": "Derivatives of exponential functions",
    "A-42": "Derivatives of logarithmic functions", "A-44": "Implicit differentiation", "A-46": "Higher order derivatives",
    "A-47": "Tangents and normals", "A-48": "Critical points", "A-49": "Absolute extrema", "A-51": "Second derivative test",
    "A-54": "Maximum and minimum problems", "A-55": "Optimisation",
    "A-56": "Antiderivatives", "A-57": "Integration by substitution", "A-61": "Definite integrals", "A-62": "Properties of definite integrals",
    "A-63": "Fundamental theorem of calculus", "A-65": "Area between curves", "A-66": "Volume of revolution", "A-67": "Trapezium rule",
    "A-76": "Integration by parts", "A-78": "Trigonometric substitution", "A-79": "Partial fractions",
    "A-70": "Displacement-time and velocity-time graphs", "A-71": "Displacement, velocity and acceleration by calculus",
    "A-72": "Constant acceleration", "A-73": "Free fall",
    "A-81": "Order and degree of differential equations", "A-82": "Separable and homogeneous differential equations",
    "A-83": "Modelling with differential equations", "A-84": "Locating roots", "A-85": "Bisection method", "A-86": "Newton-Raphson method",
    "B-01": "Concurrency of lines", "B-02": "Altitudes, medians and right bisectors", "B-03": "Distance from a point to a line",
    "B-04": "Area of a triangular region", "B-05": "Homogeneous equations", "B-06": "Angle between a pair of lines", "B-07": "Real-life problems on lines",
    "B-08": "Vector valued functions", "B-10": "Domain of vector functions", "B-11": "Limits of vector functions",
    "B-12": "Derivative of a vector function", "B-13": "Velocity and acceleration vectors", "B-14": "Applications of vector functions",
    "B-15": "Principal values", "B-16": "Graphs, domains and ranges", "B-17": "Addition formulae of inverse functions",
    "B-20": "Trigonometric equations", "B-21": "Real-life applications of inverse functions",
    "B-23": "Equation of a circle", "B-24": "Circle through given points", "B-28": "Parabola", "B-29": "Equation of a parabola",
    "B-32": "Tangent and normal to a parabola", "B-34": "Equation of an ellipse", "B-35": "Tangent to an ellipse",
    "B-37": "Tangent and normal to an ellipse", "B-38": "Hyperbola", "B-39": "Equation of a hyperbola", "B-43": "Real-life applications of conics",
}

if __name__ == "__main__":
    build(d, "M", "mathematics", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Mathematics HSSC-II (NCP 2022-23); National Book Foundation Mathematics 12",
          "Mathematics 12 (FBISE HSSC-II, NCP 2022-23), topics = Assessment Framework content areas", "M")
