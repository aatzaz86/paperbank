"""Topics of the Class 12 Mathematics book (PECTAA 2026, English medium), with ALP 2026-27 (Notification 1258)
removals marked. Page = printed page number (PDF page - 2)."""
import json
X = "removed"
T = {
 1: [("1.1","Graph of a quadratic function using factors",1),("1.2","Predicting a quadratic function from its graph",3),("1.3","Algebraic and transcendental functions",4),
     ("1.4","Exponential functions and their graphs",5),("1.5","Hyperbolic functions and identities",9),("1.5.2","Graphs of hyperbolic functions",10,X),
     ("1.5.3","Inverse hyperbolic functions",12),("1.6","Logarithmic function and its graph",15),("1.6.1","Graphical behaviour of logarithmic functions",15,X),
     ("1.8","One-to-one functions and graphs of inverse functions",18),("1.9","Transformation of graphs of functions",19),
     ("1.10","Exponential and logarithmic equations and inequalities",24),("1.11","Applications of exponential and logarithmic functions",28)],
 2: [("2.1","Review of differentiation basics",34),("2.2","Derivatives of trigonometric functions",35),("2.3","Chain rule, parametric and implicit differentiation",36),
     ("2.4","Derivatives of inverse trigonometric functions",38),("2.5","Derivatives of exponential functions",41),("2.6","Derivatives of logarithmic functions",42),
     ("2.7","Equations of tangent and normal lines",44),("2.8","Higher-order derivatives",45),("2.9","Increasing and decreasing functions, stationary points",48),
     ("2.10","Relative and absolute extrema, second derivative test",52),("2.11","Local linear approximation",56),("2.12","Differentials",59),
     ("2.13","Errors in differential approximations",61),("2.14","Applying extrema to real-world problems",64)],
 3: [("3.1","Antiderivatives and the indefinite integral",71),("3.2","Method of substitution",77),("3.3","Trigonometric substitution",80),("3.4","Integration by parts",84),
     ("3.5","Integration by partial fractions",90),("3.6","The definite integral and its properties",94),("3.7.1","Area under a curve",103),
     ("3.7.2","Consumer and producer surplus",107),("3.7.3","Solids of revolution",111),("3.8","Real-life applications of integration",115)],
 4: [("4.1","Differential equations: order, degree and formation",124),("4.1E","Differential equations of electric circuits (RC, RL)",127,X),
     ("4.2","Separable and homogeneous first-order equations",129),("4.3","Applications of first-order differential equations",134)],
 5: [("5.1","Equations of straight lines",140),("5.2","General linear equation and its standard forms",142),("5.3","Medians, altitudes and right bisectors",146),
     ("5.4","Concurrency of three lines",148),("5.5","Lines through the intersection of two lines",149),("5.6","Angle between two lines",155),
     ("5.7","Area of a triangular region",157),("5.8","Homogeneous second-degree equations (pair of lines)",159),("5.9","Angle between the pair of lines",160),
     ("5.10","Applications of analytical geometry",161)],
 6: [("6.1","Circle: standard, general and parametric forms",164),("6.2","Tangents and normals to a circle",173),("6.3","Parabola",183),("6.4","Ellipse",188),
     ("6.5","Hyperbola",199),("6.6","Applications of conics",211)],
 7: [("7.1","Scalars, vectors, displacement, velocity and acceleration",218),("7.1G","Displacement-time and velocity-time graphs",220,X),
     ("7.1.6","Motion with constant acceleration",226),("7.1.7","Motion under gravity along a vertical line",229)],
 8: [("8.1","Location of root theorem",232),("8.2","Graphical method for approximating roots",234),("8.3","Bisection, Regula-Falsi and Newton–Raphson methods",236),
     ("8.4","Trapezium rule for definite integrals",244),("8.5","Real-life applications of nonlinear equations",249,X)],
 9: [("9.1","Inverse trigonometric functions: domains and principal values",254),("9.1G","Graphs of inverse trigonometric functions",254,X),
     ("9.2","Sum and difference formulas for inverse trigonometric functions",269)],
 10: [("10.1","Solution of trigonometric equations",274),("10.2","Graphical solution of trigonometric equations",278,X),("10.3","Real-life problems",282)],
 11: [("11.1","Scalar and vector-valued functions",287),("11.2","Domain and range of a vector-valued function",288),("11.3","Identifying scalar and vector functions",289),
      ("11.4","Derivative of a vector-valued function",291),("11.5","Velocity and acceleration",292,X)],
}
out = {"book": "Mathematics 12 (PECTAA 2026, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1258); some examples and exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("EG"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-12-mathematics.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
