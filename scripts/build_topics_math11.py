"""Topics of the Class 11 Mathematics book (PECTAA 1st edition 2025, English medium), with ALP 2026-27 (Notification 1239)
removals marked. Page = printed page number (PDF page - 3)."""
import json
X = "removed"
T = {
 1: [("1.1","Complex numbers, operations and Argand diagram",1),("1.2","Square root of a complex number",6),("1.3","Complex polynomials as a product of linear factors; quadratic equations",8),
     ("1.4","Cube roots and fourth roots of unity",12),("1.4P","Polar form of a complex number and operations in polar form",14,X),("1.5","Complex numbers in the real world",19,X)],
 2: [("2.1","Concept and types of function",22),("2.2","Finding intersecting points graphically",27),("2.3","Graph of the square root function",30),("2.5","Real life applications",31,X)],
 3: [("3.1","Quadratic function, maximum and minimum values",34),("3.2","Inverse of a quadratic function",36),("3.3","Quadratic and absolute value inequalities",37),
     ("3.4","Equations reducible to quadratic form",40),("3.5","Real world problems of quadratic equations and inequalities",41,X)],
 4: [("4.1","Matrices and their types",44),("4.2","Operations on matrices",49),("4.4","Determinants, minors and cofactors",53),("4.5","Adjoint and inverse of a square matrix",57),
     ("4.6","Elementary row operations",61,X),("4.7","Echelon and reduced echelon forms",62,X),("4.8R","Non-homogeneous systems by reduced echelon form",64,X),
     ("4.8","Matrix inversion method and Cramer's rule",67),("4.9","Homogeneous linear equations",71,X),("4.10","Applications of matrices in real world",74,X)],
 5: [("5.1","Rational fractions and partial fractions",79)],
 6: [("6.1","Sequences",88),("6.2","Arithmetic progression",90),("6.3","Arithmetic mean",94),("6.4","Arithmetic series",96),("6.5","Geometric progression",99),
     ("6.6","Geometric mean",102),("6.7","Geometric series",104),("6.8","Arithmetico-geometric progression",106,X),("6.9","Harmonic progression and harmonic mean",110),
     ("6.10","Miscellaneous series (sums of powers of natural numbers)",114),("6.11","Real life problems involving sequences and series",117,X)],
 7: [("7.1","Fundamental principle of counting and factorial",123),("7.2","Permutations",126),("7.3","Permutations of objects not all different",130),("7.4","Combinations and their applications",133)],
 8: [("8.1","Mathematical induction",141,X),("8.2","Binomial theorem and its applications",151,X)],
 9: [("9.1","Remainder theorem, factor theorem and synthetic division",169),("9.2","Real life applications of remainder and factor theorems",174)],
 10: [("10.1","Fundamental law of trigonometry and its deductions",177),("10.2","Trigonometric ratios of allied angles",182),("10.3","Further applications of basic identities",186),
      ("10.4","Double angle identities",191),("10.5","Half angle identities",192),("10.6","Triple angle identities",192,X),("10.7","Product to sum and sum to product",195)],
 11: [("11.1","Domains and ranges of trigonometric functions",200),("11.2","Even and odd functions",202),("11.3","Period of trigonometric functions",203),
      ("11.4","Graphs of trigonometric functions",205,X),("11.5","Maximum and minimum values of trigonometric functions",211)],
 12: [("12.1","Limit of a function and theorems on limits",218),("12.2","Limits of important functions",222),("12.3","Continuity and discontinuity of functions",231),
      ("12.4","Application of transcendental functions to limits and continuity",234,X)],
 13: [("13.1","Tangent to a curve",237),("13.2","Derivative as the limit of a difference quotient",238),("13.3","Finding derivative by definition",241),("13.4","Derivative of xⁿ",245),
      ("13.5","Derivatives and continuity",247),("13.6","Theorems on differentiation",248),("13.7","Applications of differentiation",255,X)],
 14: [("14.1","Vectors in space, magnitude and direction cosines",258),("14.2","Dot or scalar product",266),("14.3","Cross or vector product",274),("14.4","Scalar triple product",283,X)],
}
out = {"book": "Mathematics 11 (PECTAA 1st edition 2025, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1239); unit 8 is wholly excluded; some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("RP"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-11-mathematics.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics")
