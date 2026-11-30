"""Topics of the Class 10 Mathematics book (PCTB new curriculum, 2025-26 English medium), with ALP 2026-27 removals marked.
Page = printed page number (PDF page - 2). ALP = PECTAA notification 1266 (Grade 10 Mathematics, annual exam 2027).
Some exercises and examples inside live topics are also excluded by ALP (e.g. Ex 1.3 Q2-4, Ex 2.3 Q4, 8, 9, Ex 3.4 Q2);
the question bank does not use them."""
import json
X = "removed"
T = {
 1: [("1.1","Imaginary unit, powers of i, complex numbers and equality",1),("1.2","Operations on complex numbers and their properties",5),
     ("1.3","Argand diagram and conjugate of a complex number",9),("1.3.3","Properties of complex conjugate (with proofs)",11,X),
     ("1.4","Modulus of a complex number",14),("1.4.1","Properties of modulus (with proofs)",14,X),
     ("1.5","Real and imaginary parts of complex expressions",17),("1.6","Simultaneous linear equations with complex coefficients",19,X)],
 2: [("2.1","Quadratic equations: factorization, completing the square, quadratic formula",23),("2.1.1d","Solution of quadratic equations by graphs",27,X),
     ("2.2","Points of intersection of lines with the axes and with each other",29),("2.2.3","Intersection of a linear and a quadratic function graphically",31,X),
     ("2.3","Roots and coefficients; forming quadratic equations",32),("2.4","Discriminant and nature of roots",37),
     ("2.5","Quadratic inequalities in one unknown",39,X),("2.6","Changing the subject of a formula",41),("2.7","Applications of quadratic equations",43,X)],
 3: [("3.1","Matrices: notation, order, equal matrices",47),("3.2","Types of matrices and transpose",50),("3.3","Addition, subtraction and scalar multiplication",53),
     ("3.4","Multiplication of matrices",58),("3.4.2","Associative and distributive laws of multiplication",62,X),
     ("3.5","Determinant, singular matrices, adjoint and inverse",65),("3.6","Solving linear equations by matrices and Cramer's rule",71),
     ("3.7","Applications of matrices in real-world problems",75,X),("3.8","Role of mathematics in science and technology",77,X)],
 4: [("4.1","Functions: domain, range, operations, composition, inverse",81),("4.2","Absolute value functions and their graphs",89),
     ("4.3","Absolute value equations",90),("4.4","Absolute value inequalities",91),
     ("4.5","Real-life problems involving functions",92,X),("4.6","Real-life problems on absolute value functions",93,X)],
 5: [("5.1","Algebraic fractions and lowest form",97),("5.2","Operations on algebraic fractions",99),("5.3","Equations reducible to quadratic form",103),
     ("5.3.2","Exponential, reciprocal and (x+a)(x+b)(x+c)(x+d) = k equations",103,X),("5.4","Real-world problems on fractions and equations",107,X)],
 6: [("6.1","Plane and quadrants",112),("6.2","Vectors: types, magnitude, unit vectors, parallel vectors",112),("6.3","Addition of vectors",117),
     ("6.4","Subtraction of vectors",118),("6.5","Multiplication of a vector by a scalar",118),
     ("6.6","Translation by a vector",119,X),("6.7","Geometric problems involving vectors",120,X)],
 7: [("7.1","Trigonometric ratios of any angle, signs and allied angles",126),("7.2","Oblique triangles: law of sines, law of cosines, area",131),
     ("7.3","Trigonometric problems in three dimensions",134,X),("7.5","Three-figure bearings",138,X)],
 8: [("8.0","Circle: basic terms (chord, arc, sector, segment)",144),("8.1","Theorems on chords of a circle",147),
     ("8.1.6","Theorems on congruent arcs, chords and central angles",151,X)],
 9: [("9.1","Tangents and angle theorems of a circle",156),("9.2","Arc length and area of a sector",163)],
 10: [("10.1","Construction of a circle (centre, three points, completing with centre)",169),
      ("10.1.4","Complete a circle without finding its centre",170,X),("10.2","Tangents to arcs and circles",171)],
 11: [("11.1","Cumulative frequency table",177),("11.1.1","Ogive and its construction",178,X),
      ("11.2","Quartiles, deciles, percentiles; box-and-whisker plots",179),("11.3","Scatter diagram, correlation and line of best fit",183),
      ("11.4","Range, variance and standard deviation (ungrouped data)",188),("11.4.4","Variance and standard deviation for grouped data",191,X)],
 12: [("12.1","Probability: sample space, events, diagrams",197),("12.2","Addition law for mutually exclusive events",205),
      ("12.2.2","Addition law for non-mutually exclusive events",205,X),("12.3","Multiplication law (independent and dependent events)",208,X)],
}
out = {"book": "Mathematics 10 (PCTB new curriculum; 2025-26 English medium edition)",
       "note": "No chapter is removed for 2027; ALP 2026-27 (1266) removes the topics marked removed, and some exercises inside live topics.",
       "chapters": {str(c): [{"sec": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-mathematics.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
