"""Topics of the Class 9 Mathematics book (PCTB new curriculum, 2025-26 English medium), with ALP 2026-27 removals marked.
Page = printed page number (part 1: PDF page - 2; part 2: PDF page + 145).
The ALP list numbers the square-root section 4.4; in this edition it is 4.3 (same pages 77-79)."""
import json
X = "removed"
T = {
 1: [("1.1","Rational and irrational numbers, decimal representation, number line",3),("1.1.5","Properties of real numbers",6),
     ("1.2","Radicals and surds, laws of indices",11),("1.2.3","Rationalization of the denominator",13),
     ("1.3","Applications: temperature conversion, profit and loss",14,X)],
 2: [("2.1","Scientific notation",21),("2.2","Logarithm of a real number",23),("2.3","Common logarithm, characteristic, mantissa, antilogarithm",25),
     ("2.3.4","Natural logarithm",29),("2.4","Laws of logarithm and their applications",30,X)],
 3: [("3.1","Patterns, structures and relationships (introduction)",37,X),("3.1.1","Sets: basic definitions and types",39),
     ("3.2","Operations on sets and Venn diagrams (two and three sets)",42),("3.2.3","Real-world applications of sets",49),
     ("3.3","Binary relations and functions (domain, range, linear and quadratic functions)",55,X)],
 4: [("4.1","Factorization (common factors, grouping, quadratic and cubic expressions)",65),("4.2","HCF and LCM of algebraic expressions",74),
     ("4.3","Square root of an algebraic expression",77,X),("4.3.1","Real-world problems of factorization",78,X)],
 5: [("5.1","Linear equations in one variable",82),("5.2","Linear inequalities and their graphs",85),("5.3","Feasible solution, maximum and minimum values",91,X)],
 6: [("6.1","Angles: degrees, minutes, seconds and circular measure",97),("6.2","Trigonometric ratios of acute and complementary angles",104),
     ("6.3","Trigonometric identities",107),("6.4","Trigonometric ratios of special angles",111),("6.5","Solution of a right-angled triangle",113),
     ("6.6","Angles of elevation and depression",118,X)],
 7: [("7.1","Distance formula and midpoint formula",124),("7.2","Slope and equations of a straight line",129),("7.3","Applications of coordinate geometry in real life",141,X)],
 9: [("9.1","Similar triangles and quadrilaterals",161),("9.2","Areas of similar figures",166),("9.3","Volumes of similar solids",172),
     ("9.4","Geometrical properties of polygons and their applications",177,X)],
 10: [("10.1","Graphs of linear, quadratic, cubic, reciprocal and exponential functions",185),("10.2","Exponential growth and decay; gradients; real-life graphs",193,X)],
 11: [("11.1","Construction of triangles",200),("11.2","Perpendicular bisectors of the sides of a triangle",204),("11.3","Angle bisectors of a triangle",205),
      ("11.4","Altitudes of a triangle",206),("11.5","Loci in two dimensions",208),("11.5.2","Intersection of loci; real-life loci",209,X)],
 12: [("12.1","Frequency distribution, histogram and frequency polygon",216),("12.2","Mean, median and mode",224),("12.2.4","Weighted mean",234,X),
      ("12.2.5","Real-life situations using mean, median and mode",235)],
 13: [("13.1","Probability of a single event",244),("13.2","Events occurring and not occurring",246),("13.3","Real-life problems on probability",248),
      ("13.4","Relative frequency as an estimate of probability",252),("13.6","Expected frequency and its applications",255,X)],
}
out = {"book": "Mathematics 9 (PCTB new curriculum; 2025-26 English medium edition)",
       "note": "Chapter 8 (Logic) is removed completely for 2027. Some exercises and examples inside live sections are also excluded (see the exclusions file).",
       "chapters": {str(c): [{"sec": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-9-mathematics.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
