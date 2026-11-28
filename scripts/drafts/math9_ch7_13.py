# Class 9 Mathematics (Punjab, PCTB new curriculum; 2027 exam) - draft questions, chapters 7, 9-13 (chapter 8 Logic is removed in ALP).
# ALP removals avoided: 7.3 applications; 9.4 polygons; 10.2 exponential growth/gradients/real-life graphs;
# 11.5.2 intersection of loci and real-life loci; 12.2.4 weighted mean; 13.6 expected frequency.
def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind="numerical"):
    return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans, kind=kind)

MCQ = [
 # ---- Chapter 7: Coordinate Geometry
 M(7, "7.1", 124, "easy", "The distance between (0, 0) and (3, 4) is:", ["5", "7", "1", "25"], 0, "√(9 + 16) = 5."),
 M(7, "7.1", 125, "medium", "The distance between (1, 2) and (4, 6) is:", ["3", "4", "5", "7"], 2, "√(3² + 4²) = 5."),
 M(7, "7.1", 126, "easy", "The midpoint of (2, 4) and (6, 8) is:", ["(4, 6)", "(8, 12)", "(2, 2)", "(3, 4)"], 0, "((2 + 6)/2, (4 + 8)/2)."),
 M(7, "7.1", 127, "medium", "Points that lie on the same straight line are called:", ["concurrent", "collinear", "congruent", "coplanar"], 1, "Collinear points."),
 M(7, "7.2", 129, "easy", "The slope of the line through (1, 2) and (3, 6) is:", ["2", "1/2", "4", "−2"], 0, "(6 − 2)/(3 − 1) = 2."),
 M(7, "7.2", 130, "medium", "The slope of a horizontal line is:", ["0", "1", "undefined", "−1"], 0, "No rise."),
 M(7, "7.2", 130, "medium", "The slope of a vertical line is:", ["0", "1", "undefined", "−1"], 2, "Run is zero."),
 M(7, "7.2", 131, "medium", "Two non-vertical lines with slopes m₁ and m₂ are perpendicular if:", ["m₁ = m₂", "m₁m₂ = 1", "m₁m₂ = −1", "m₁ + m₂ = 0"], 2, "Product of slopes is −1."),
 M(7, "7.2", 133, "medium", "The slope and y-intercept of y = 3x − 5 are:", ["3, −5", "−5, 3", "3, 5", "−3, 5"], 0, "y = mx + c."),
 M(7, "7.2", 135, "medium", "The equation of the line with x-intercept 2 and y-intercept 3 is:", ["x/2 + y/3 = 1", "x/3 + y/2 = 1", "2x + 3y = 1", "3x + 2y = 1"], 0, "Two-intercept form x/a + y/b = 1."),
 M(7, "7.2", 132, "medium", "Lines y = 2x + 1 and y = 2x − 4 are:", ["perpendicular", "parallel", "intersecting at (0, 1)", "the same line"], 1, "Equal slopes."),

 # ---- Chapter 9: Similar Figures
 M(9, "9.1", 161, "easy", "Two figures having the same shape but not necessarily the same size are called:", ["congruent", "similar", "equal", "symmetric"], 1, "Similar figures."),
 M(9, "9.1", 162, "medium", "In similar triangles, corresponding angles are:", ["supplementary", "equal", "complementary", "proportional"], 1, "Equal angles, proportional sides."),
 M(9, "9.1", 163, "medium", "If ΔABC ~ ΔDEF with AB = 4 cm and DE = 8 cm, the scale factor from ΔABC to ΔDEF is:", ["1/2", "2", "4", "8"], 1, "8/4 = 2."),
 M(9, "9.2", 166, "medium", "If two similar figures have scale factor k, the ratio of their areas is:", ["k", "k²", "k³", "2k"], 1, "Areas scale by k²."),
 M(9, "9.2", 167, "medium", "Two similar triangles have sides in the ratio 2 : 3. The ratio of their areas is:", ["2 : 3", "4 : 9", "8 : 27", "3 : 2"], 1, "Square the ratio."),
 M(9, "9.3", 172, "medium", "If two similar solids have scale factor k, the ratio of their volumes is:", ["k", "k²", "k³", "3k"], 2, "Volumes scale by k³."),
 M(9, "9.3", 173, "hard", "Two similar cubes have edges 2 cm and 6 cm. The ratio of their volumes is:", ["1 : 3", "1 : 9", "1 : 27", "1 : 6"], 2, "(1/3)³ = 1/27."),
 M(9, "9.2", 168, "hard", "Two similar figures have areas 25 cm² and 100 cm². The ratio of their corresponding sides is:", ["1 : 4", "1 : 2", "5 : 100", "1 : 16"], 1, "√(25/100) = 1/2."),

 # ---- Chapter 10: Graphs of Functions
 M(10, "10.1", 185, "easy", "The graph of y = 2x + 1 is a:", ["parabola", "straight line", "hyperbola", "circle"], 1, "Linear function."),
 M(10, "10.1", 187, "easy", "The graph of y = x² is a:", ["straight line", "parabola", "hyperbola", "exponential curve"], 1, "Quadratic function."),
 M(10, "10.1", 188, "medium", "The vertex of the graph of y = x² − 4 is:", ["(0, −4)", "(0, 4)", "(2, 0)", "(−4, 0)"], 0, "Lowest point at x = 0."),
 M(10, "10.1", 188, "medium", "The graph of y = −x² opens:", ["upward", "downward", "to the right", "to the left"], 1, "Negative coefficient of x²."),
 M(10, "10.1", 190, "medium", "The graph of y = 1/x is called a:", ["parabola", "hyperbola", "straight line", "cubic curve"], 1, "Reciprocal function."),
 M(10, "10.1", 190, "medium", "For y = 1/x, y is not defined at:", ["x = 1", "x = 0", "x = −1", "y = 0"], 1, "Division by zero."),
 M(10, "10.1", 191, "medium", "The graph of y = 2ˣ cuts the y-axis at:", ["(0, 0)", "(0, 1)", "(0, 2)", "(1, 0)"], 1, "2⁰ = 1."),
 M(10, "10.1", 189, "medium", "The graph of y = x³ passes through:", ["(1, 3)", "(2, 8)", "(2, 6)", "(3, 9)"], 1, "2³ = 8."),
 M(10, "10.1", 186, "medium", "The point where the graph of y = 3x − 6 cuts the x-axis is:", ["(2, 0)", "(0, −6)", "(−2, 0)", "(6, 0)"], 0, "0 = 3x − 6 → x = 2."),

 # ---- Chapter 11: Loci and Construction
 M(11, "11.1", 200, "easy", "A triangle can be constructed when its three sides are given (SSS) if:", ["the sum of any two sides is greater than the third", "all sides are equal", "two sides are equal", "the sum of two sides equals the third"], 0, "Triangle inequality."),
 M(11, "11.2", 204, "easy", "The point of concurrency of the perpendicular bisectors of the sides of a triangle is the:", ["centroid", "incentre", "circumcentre", "orthocentre"], 2, "Equidistant from the vertices."),
 M(11, "11.3", 205, "easy", "The point of concurrency of the angle bisectors of a triangle is the:", ["centroid", "incentre", "circumcentre", "orthocentre"], 1, "Equidistant from the sides."),
 M(11, "11.4", 206, "easy", "The point of concurrency of the altitudes of a triangle is the:", ["centroid", "incentre", "circumcentre", "orthocentre"], 3, "Altitudes meet at the orthocentre."),
 M(11, "11.4", 207, "medium", "The point where the medians of a triangle meet is the:", ["centroid", "incentre", "circumcentre", "orthocentre"], 0, "Centroid."),
 M(11, "11.4", 207, "medium", "The centroid divides each median in the ratio:", ["1 : 1", "2 : 1", "3 : 1", "1 : 3"], 1, "2 : 1 from the vertex."),
 M(11, "11.5", 208, "medium", "The locus of points at a fixed distance from a fixed point is a:", ["straight line", "circle", "parabola", "angle bisector"], 1, "Circle with that centre."),
 M(11, "11.5", 208, "medium", "The locus of points equidistant from two fixed points A and B is the:", ["line AB", "perpendicular bisector of AB", "circle on AB", "midpoint of AB"], 1, "Perpendicular bisector."),
 M(11, "11.2", 204, "medium", "In a right triangle, the circumcentre lies:", ["inside the triangle", "outside the triangle", "at the midpoint of the hypotenuse", "at the right-angle vertex"], 2, "Hypotenuse is a diameter."),

 # ---- Chapter 12: Information Handling
 M(12, "12.1", 216, "easy", "Data that has not been arranged in groups or classes is called:", ["grouped data", "ungrouped data", "frequency", "class interval"], 1, "Raw (ungrouped) data."),
 M(12, "12.1", 217, "easy", "The difference between the largest and smallest values of data is the:", ["mean", "range", "mode", "median"], 1, "Range = x_max − x_min."),
 M(12, "12.1", 219, "medium", "The class mark (mid-point) of the class 20–29 is:", ["24", "24.5", "25", "49"], 1, "(20 + 29)/2."),
 M(12, "12.1", 219, "medium", "The class boundaries of the class 10–19 are:", ["10–19", "9.5–19.5", "10.5–19.5", "9–20"], 1, "Subtract and add 0.5."),
 M(12, "12.1", 221, "medium", "A histogram is a graph of:", ["a frequency distribution using adjacent bars", "a pie chart", "a line through class marks only", "cumulative frequencies"], 0, "Bars without gaps."),
 M(12, "12.2", 224, "easy", "The mean of 2, 4, 6, 8, 10 is:", ["5", "6", "8", "30"], 1, "30/5 = 6."),
 M(12, "12.2", 228, "easy", "The median of 3, 7, 5, 9, 1 is:", ["5", "7", "3", "25"], 0, "Arrange: 1, 3, 5, 7, 9."),
 M(12, "12.2", 231, "easy", "The mode of 2, 3, 3, 5, 7, 3, 5 is:", ["2", "3", "5", "7"], 1, "3 occurs most often."),
 M(12, "12.2", 228, "medium", "The median of 4, 8, 6, 10 is:", ["6", "7", "8", "14"], 1, "(6 + 8)/2 = 7."),

 # ---- Chapter 13: Probability
 M(13, "13.1", 244, "easy", "The probability of an impossible event is:", ["0", "1", "1/2", "−1"], 0, "It never happens."),
 M(13, "13.1", 244, "easy", "The probability of a sure event is:", ["0", "1", "1/2", "100"], 1, "It always happens."),
 M(13, "13.1", 245, "easy", "When a fair coin is tossed, the probability of getting a head is:", ["0", "1/2", "1", "2"], 1, "1 out of 2."),
 M(13, "13.1", 245, "medium", "When a fair die is rolled, the probability of getting an even number is:", ["1/6", "1/3", "1/2", "2/3"], 2, "3 out of 6."),
 M(13, "13.1", 244, "medium", "The sample space of tossing a coin twice has:", ["2 outcomes", "3 outcomes", "4 outcomes", "6 outcomes"], 2, "HH, HT, TH, TT."),
 M(13, "13.2", 246, "medium", "If P(A) = 0.3, then P(not A) is:", ["0.3", "0.7", "1.3", "0"], 1, "1 − 0.3."),
 M(13, "13.2", 247, "medium", "A card is drawn from a well-shuffled pack of 52 cards. The probability that it is a king is:", ["1/52", "1/13", "1/4", "4/13"], 1, "4/52."),
 M(13, "13.4", 252, "medium", "A die is rolled 60 times and 6 appears 12 times. The relative frequency of getting 6 is:", ["1/6", "1/5", "1/12", "12"], 1, "12/60."),
 M(13, "13.1", 245, "medium", "The probability of any event lies between:", ["−1 and 1", "0 and 1", "0 and 100", "1 and 2"], 1, "0 ≤ P(E) ≤ 1."),
]

SHORT = [
 # ---- Chapter 7
 S(7, "7.1", 124, "easy", "Find the distance between A(−2, 3) and B(4, −5).", "AB = √((4 + 2)² + (−5 − 3)²) = √(36 + 64) = √100 = 10 units."),
 S(7, "7.1", 126, "easy", "Find the midpoint of the line segment joining P(−3, 7) and Q(5, −1).", "M = ((−3 + 5)/2, (7 − 1)/2) = (1, 3)."),
 S(7, "7.1", 126, "medium", "M(2, 3) is the midpoint of AB where A is (−1, 5). Find B.", "(−1 + x)/2 = 2 → x = 5; (5 + y)/2 = 3 → y = 1. B = (5, 1)."),
 S(7, "7.1", 127, "medium", "Show that A(1, 2), B(3, 4) and C(5, 6) are collinear.", "AB = √8 = 2√2, BC = √8 = 2√2, AC = √32 = 4√2. AB + BC = AC, so the points are collinear."),
 S(7, "7.1", 128, "medium", "Show that A(0, 0), B(4, 0) and C(0, 3) form a right triangle.", "AB = 4, AC = 3, BC = √(16 + 9) = 5. AB² + AC² = 16 + 9 = 25 = BC², so ∠A = 90°."),
 S(7, "7.2", 129, "easy", "Find the slope of the line through (−2, 5) and (4, −7).", "m = (−7 − 5)/(4 + 2) = −12/6 = −2."),
 S(7, "7.2", 131, "medium", "Show that the line through (1, 1) and (3, 5) is parallel to the line through (0, 2) and (2, 6).", "m₁ = 4/2 = 2, m₂ = 4/2 = 2. Equal slopes, so the lines are parallel."),
 S(7, "7.2", 131, "medium", "Show that the lines with slopes 3/4 and −4/3 are perpendicular.", "m₁m₂ = (3/4)(−4/3) = −1, so the lines are perpendicular."),
 S(7, "7.2", 133, "easy", "Find the equation of the line with slope 2 and y-intercept −3.", "y = 2x − 3."),
 S(7, "7.2", 134, "medium", "Find the equation of the line through (2, −1) with slope 3.", "y + 1 = 3(x − 2) → y = 3x − 7."),
 S(7, "7.2", 136, "medium", "Find the slope and y-intercept of 4x + 2y − 6 = 0.", "2y = −4x + 6 → y = −2x + 3; slope −2, y-intercept 3."),

 # ---- Chapter 9
 S(9, "9.1", 161, "easy", "Differentiate between similar and congruent figures.", "Congruent figures have the same shape and size. Similar figures have the same shape; corresponding angles are equal and corresponding sides are proportional, but sizes may differ."),
 S(9, "9.1", 162, "easy", "State the conditions for two triangles to be similar.", "Corresponding angles are equal (AA), or corresponding sides are proportional (SSS), or two sides are proportional and the included angles are equal (SAS)."),
 S(9, "9.1", 163, "medium", "ΔABC ~ ΔPQR with AB = 6 cm, BC = 8 cm and PQ = 9 cm. Find QR.", "k = 9/6 = 1.5; QR = 8 × 1.5 = 12 cm."),
 S(9, "9.1", 164, "medium", "A 1.5 m tall boy casts a shadow of 2 m. At the same time a pole casts a shadow of 8 m. Find the height of the pole.", "Similar triangles: h/8 = 1.5/2 → h = 6 m."),
 S(9, "9.2", 166, "medium", "Two similar triangles have corresponding sides 3 cm and 5 cm. If the area of the smaller is 18 cm², find the area of the larger.", "Ratio of areas = (5/3)² = 25/9; area = 18 × 25/9 = 50 cm²."),
 S(9, "9.2", 167, "medium", "The areas of two similar squares are 16 cm² and 49 cm². Find the ratio of their sides.", "√16 : √49 = 4 : 7."),
 S(9, "9.2", 168, "medium", "A map has scale 1 : 1000. A park has area 6 cm² on the map. Find its actual area in m².", "Area factor = 1000² = 10⁶; actual = 6 × 10⁶ cm² = 600 m²."),
 S(9, "9.3", 172, "medium", "Two similar cylinders have heights 4 cm and 12 cm. Find the ratio of their volumes.", "k = 3; volume ratio = 1 : 27."),
 S(9, "9.3", 173, "medium", "Two similar spheres have volumes 8 cm³ and 125 cm³. Find the ratio of their radii.", "∛8 : ∛125 = 2 : 5."),
 S(9, "9.3", 174, "medium", "A model car is made with scale factor 1/20. If the real car's fuel tank holds 40 000 cm³, how much does the model's tank hold?", "Volume factor = (1/20)³ = 1/8000; 40 000/8000 = 5 cm³."),

 # ---- Chapter 10
 S(10, "10.1", 185, "easy", "Make a table of values for y = 2x − 1 for x = −1, 0, 1, 2.", "x: −1, 0, 1, 2 → y: −3, −1, 1, 3."),
 S(10, "10.1", 186, "medium", "Find the points where the graph of 2x + 3y = 6 cuts the axes.", "x-axis (y = 0): x = 3 → (3, 0). y-axis (x = 0): y = 2 → (0, 2)."),
 S(10, "10.1", 187, "medium", "Make a table of values for y = x² − 2x for x = −1, 0, 1, 2, 3.", "y: 3, 0, −1, 0, 3."),
 S(10, "10.1", 188, "medium", "Write the axis of symmetry and vertex of y = x² − 6x + 5.", "x = −b/2a = 3; y = 9 − 18 + 5 = −4. Axis x = 3, vertex (3, −4)."),
 S(10, "10.1", 188, "medium", "From the graph of y = x² − 4, read the roots of x² − 4 = 0.", "The curve cuts the x-axis at (−2, 0) and (2, 0), so x = −2 and x = 2."),
 S(10, "10.1", 189, "medium", "Make a table of values for y = x³ for x = −2, −1, 0, 1, 2.", "y: −8, −1, 0, 1, 8."),
 S(10, "10.1", 190, "medium", "Make a table of values for y = 4/x for x = 1, 2, 4, −1, −2.", "y: 4, 2, 1, −4, −2. (x = 0 is not allowed.)"),
 S(10, "10.1", 191, "medium", "Make a table of values for y = 2ˣ for x = −1, 0, 1, 2, 3.", "y: 0.5, 1, 2, 4, 8."),
 S(10, "10.1", 190, "medium", "Name the type of graph: (i) y = 5 − 2x (ii) y = 3x² (iii) y = 2/x.", "(i) straight line (ii) parabola (iii) hyperbola (reciprocal)."),

 # ---- Chapter 11
 S(11, "11.1", 200, "easy", "Can a triangle be constructed with sides 3 cm, 4 cm and 8 cm? Give a reason.", "No. 3 + 4 = 7 < 8, so the triangle inequality fails."),
 S(11, "11.1", 201, "medium", "Write the steps to construct ΔABC with AB = 5 cm, ∠A = 60° and ∠B = 45°.", "Draw AB = 5 cm; at A draw a 60° ray; at B draw a 45° ray; the rays meet at C. ΔABC is required."),
 S(11, "11.2", 204, "easy", "Define circumcentre.", "The point where the perpendicular bisectors of the sides of a triangle meet. It is equidistant from the three vertices."),
 S(11, "11.3", 205, "easy", "Define incentre.", "The point where the bisectors of the angles of a triangle meet. It is equidistant from the three sides."),
 S(11, "11.4", 206, "easy", "Define altitude and orthocentre.", "An altitude is the perpendicular from a vertex to the opposite side. The altitudes meet at the orthocentre."),
 S(11, "11.4", 207, "easy", "Define median and centroid.", "A median joins a vertex to the midpoint of the opposite side. The medians meet at the centroid."),
 S(11, "11.5", 208, "easy", "What is a locus? Give an example.", "The path traced by a point moving under a given condition, e.g. points 3 cm from a fixed point O form a circle of radius 3 cm."),
 S(11, "11.5", 208, "medium", "Describe the locus of points equidistant from two intersecting lines.", "The pair of lines bisecting the angles between the two lines."),
 S(11, "11.5", 208, "medium", "Describe the locus of points 2 cm from a straight line l.", "Two lines parallel to l, one on each side, each 2 cm from l."),

 # ---- Chapter 12
 S(12, "12.1", 217, "easy", "Find the range of 23, 45, 12, 67, 34, 56.", "67 − 12 = 55."),
 S(12, "12.1", 219, "medium", "Find the class marks and class boundaries of the classes 10–14 and 15–19.", "Class marks 12 and 17; boundaries 9.5–14.5 and 14.5–19.5."),
 S(12, "12.1", 221, "easy", "Differentiate between a histogram and a frequency polygon.", "A histogram shows class frequencies as adjacent bars over class boundaries. A frequency polygon joins the points (class mark, frequency) with straight lines."),
 S(12, "12.2", 224, "easy", "Find the mean of 12, 15, 18, 20, 25.", "Σx = 90; mean = 90/5 = 18."),
 S(12, "12.2", 225, "medium", "The mean of 5 numbers is 20. Four of them are 15, 18, 22 and 25. Find the fifth.", "Total = 100; 100 − 80 = 20."),
 S(12, "12.2", 226, "medium", "Find the mean: x = 1, 2, 3, 4 with f = 3, 5, 8, 4.", "Σfx = 3 + 10 + 24 + 16 = 53; Σf = 20; mean = 2.65."),
 S(12, "12.2", 228, "medium", "Find the median of 15, 9, 21, 12, 18, 6.", "Arrange: 6, 9, 12, 15, 18, 21; median = (12 + 15)/2 = 13.5."),
 S(12, "12.2", 231, "easy", "Find the mode of 4, 6, 6, 7, 8, 8, 8, 9.", "Mode = 8 (occurs 3 times)."),
 S(12, "12.2.5", 235, "medium", "Which average is best for the most common shoe size sold in a shop? Give a reason.", "The mode, because the shop wants the size that occurs most often."),

 # ---- Chapter 13
 S(13, "13.1", 244, "easy", "Define sample space and event.", "The set of all possible outcomes of an experiment is the sample space. Any subset of the sample space is an event."),
 S(13, "13.1", 245, "easy", "A die is rolled. Find the probability of getting a number greater than 4.", "Favourable {5, 6}; P = 2/6 = 1/3."),
 S(13, "13.1", 245, "medium", "Two coins are tossed. Find the probability of getting at least one head.", "S = {HH, HT, TH, TT}; favourable 3; P = 3/4."),
 S(13, "13.1", 245, "medium", "A bag has 5 red and 3 blue balls. One ball is drawn. Find P(red) and P(blue).", "P(red) = 5/8, P(blue) = 3/8."),
 S(13, "13.2", 246, "medium", "The probability that it will rain today is 0.35. Find the probability that it will not rain.", "1 − 0.35 = 0.65."),
 S(13, "13.2", 247, "medium", "A card is drawn from a pack of 52. Find the probability that it is not a heart.", "P(heart) = 13/52 = 1/4; P(not heart) = 3/4."),
 S(13, "13.3", 248, "medium", "A number is chosen from 1 to 20. Find the probability that it is a multiple of 3.", "{3, 6, 9, 12, 15, 18}: 6 numbers; P = 6/20 = 3/10."),
 S(13, "13.4", 252, "medium", "A coin is tossed 50 times and shows tails 28 times. Find the relative frequency of tails.", "28/50 = 0.56."),
 S(13, "13.4", 253, "medium", "Differentiate between theoretical probability and relative frequency.", "Theoretical probability is found from equally likely outcomes (favourable/total). Relative frequency is found from an experiment: number of times the event occurs ÷ number of trials."),
]

LONG_A = [
 L(7, "7.1", 128, "medium", "Show that the points A(1, 1), B(4, 5), C(8, 2) and D(5, −2) are the vertices of a square.", "AB = BC = CD = DA = 5. AC = √(49 + 1) = √50, BD = √(1 + 49) = √50. Equal sides and equal diagonals, so ABCD is a square."),
 L(7, "7.1", 127, "medium", "Find the perimeter of the triangle with vertices A(0, 0), B(6, 0) and C(3, 4), and show it is isosceles.", "AB = 6, BC = √(9 + 16) = 5, AC = √(9 + 16) = 5. AC = BC, so isosceles; perimeter = 16 units."),
 L(7, "7.2", 135, "medium", "Find the equation of the line through A(−1, 3) and B(2, −3). Also find its x- and y-intercepts.", "m = −6/3 = −2; y − 3 = −2(x + 1) → y = −2x + 1 (2x + y − 1 = 0). y-intercept 1; x-intercept 1/2."),
 L(7, "7.2", 132, "medium", "Find the equation of the line through (3, 4) perpendicular to the line 2x − y + 5 = 0.", "Slope of given line = 2, so required slope = −1/2. y − 4 = −½(x − 3) → 2y − 8 = −x + 3 → x + 2y − 11 = 0."),
 L(10, "10.1", 187, "medium", "Draw the graph of y = x² − 2x − 3 for −2 ≤ x ≤ 4. From the graph find the roots of x² − 2x − 3 = 0.", "Table x: −2, −1, 0, 1, 2, 3, 4 → y: 5, 0, −3, −4, −3, 0, 5. Vertex (1, −4). The curve cuts the x-axis at x = −1 and x = 3."),
 L(10, "10.1", 186, "medium", "Draw the graphs of y = x + 1 and y = 5 − x on the same axes and find their point of intersection.", "y = x + 1: (0, 1), (2, 3), (4, 5). y = 5 − x: (0, 5), (2, 3), (5, 0). They meet at (2, 3)."),
 L(10, "10.1", 191, "medium", "Draw the graph of y = 2ˣ for −2 ≤ x ≤ 3. Use it to estimate the value of 2^1.5.", "Table x: −2, −1, 0, 1, 2, 3 → y: 0.25, 0.5, 1, 2, 4, 8. The curve passes through (0, 1); reading at x = 1.5 gives y ≈ 2.8 (exact 2.83)."),
 L(12, "12.2", 226, "medium", "Find the mean, median class and modal class of the following data: Marks 0–9, 10–19, 20–29, 30–39, 40–49 with frequencies 4, 6, 10, 7, 3.", "Class marks 4.5, 14.5, 24.5, 34.5, 44.5; Σf = 30; Σfx = 18 + 87 + 245 + 241.5 + 133.5 = 725; mean ≈ 24.17. n/2 = 15: cumulative 4, 10, 20, so the median class is 20–29. Modal class 20–29 (frequency 10)."),
 L(12, "12.1", 220, "medium", "The ages of 20 students are: 12, 13, 14, 12, 15, 13, 14, 14, 12, 13, 15, 14, 13, 12, 14, 15, 13, 14, 13, 14. Make a frequency table and find the mean, median and mode.", "12: 4, 13: 6, 14: 7, 15: 3. Mean = (48 + 78 + 98 + 45)/20 = 269/20 = 13.45. Median = average of the 10th and 11th values = (13 + 14)/2 = 13.5. Mode = 14."),
 L(12, "12.1", 221, "medium", "Draw a histogram and a frequency polygon for: classes 10–19, 20–29, 30–39, 40–49, 50–59 with frequencies 3, 8, 12, 5, 2.", "Use class boundaries 9.5, 19.5, …, 59.5 on the x-axis and draw bars of heights 3, 8, 12, 5, 2. For the polygon, plot (14.5, 3), (24.5, 8), (34.5, 12), (44.5, 5), (54.5, 2), join them, and close at (4.5, 0) and (64.5, 0).", kind="descriptive"),
]

LONG_B = [
 L(9, "9.1", 164, "medium", "In ΔABC, DE ∥ BC with D on AB and E on AC. If AD = 3 cm, DB = 2 cm and AE = 4.5 cm, find EC. Also find DE if BC = 10 cm.", "ΔADE ~ ΔABC. AD/DB = AE/EC → 3/2 = 4.5/EC → EC = 3 cm. DE/BC = AD/AB = 3/5 → DE = 6 cm."),
 L(9, "9.2", 167, "medium", "Two similar triangles have areas 36 cm² and 81 cm². (a) Find the ratio of their sides. (b) If a side of the smaller is 8 cm, find the corresponding side of the larger.", "(a) √36 : √81 = 6 : 9 = 2 : 3. (b) 8 × 3/2 = 12 cm."),
 L(9, "9.3", 173, "medium", "Two similar jugs have heights 15 cm and 20 cm. The smaller holds 540 cm³. Find the capacity of the larger. Also find the ratio of their surface areas.", "k = 20/15 = 4/3; capacity = 540 × (4/3)³ = 540 × 64/27 = 1280 cm³. Surface areas 9 : 16."),
 L(11, "11.2", 204, "medium", "Construct ΔABC with AB = 6 cm, BC = 5 cm and CA = 4.5 cm. Draw the perpendicular bisectors of its sides and verify that they are concurrent. Draw the circumcircle.", "Draw AB = 6 cm; arcs of 5 cm from B and 4.5 cm from A meet at C. Bisect each side with equal arcs above and below; the three bisectors meet at one point O (circumcentre). With centre O and radius OA draw the circle through A, B and C.", kind="descriptive"),
 L(11, "11.3", 205, "medium", "Construct ΔPQR with PQ = 5.5 cm, ∠P = 60° and ∠Q = 50°. Draw its angle bisectors and verify that they are concurrent. Draw the incircle.", "Draw PQ, angles 60° at P and 50° at Q meet at R (∠R = 70°). Bisect each angle; the bisectors meet at I (incentre). Draw a perpendicular from I to PQ; with that radius draw the circle touching all three sides.", kind="descriptive"),
 L(11, "11.4", 206, "medium", "Construct ΔLMN with LM = 5 cm, MN = 6 cm and ∠M = 75°. Draw its altitudes and verify that they are concurrent.", "Draw MN = 6 cm, angle 75° at M, cut 5 cm for L, join LN. From each vertex draw a perpendicular to the opposite side; the three altitudes meet at one point H (orthocentre).", kind="descriptive"),
 L(13, "13.1", 245, "medium", "Two dice are rolled. Find the probability that (a) the sum is 7 (b) the sum is greater than 9 (c) both show the same number.", "36 outcomes. (a) 6 ways → 1/6. (b) sum 10: 3, 11: 2, 12: 1 → 6 ways → 1/6. (c) 6 doubles → 1/6."),
 L(13, "13.3", 248, "medium", "A bag contains 4 red, 5 green and 6 yellow balls. One ball is drawn. Find the probability that it is (a) green (b) not yellow (c) red or green.", "Total 15. (a) 5/15 = 1/3. (b) 9/15 = 3/5. (c) 9/15 = 3/5."),
 L(13, "13.4", 252, "medium", "A spinner with 4 equal parts (A, B, C, D) is spun 80 times: A 18, B 22, C 25, D 15. Find the relative frequency of each outcome and compare it with the theoretical probability.", "A 18/80 = 0.225, B 0.275, C 0.3125, D 0.1875. Theoretical probability of each is 0.25; with more spins the relative frequencies are expected to come closer to 0.25."),
]

# Extra long parts so that every chapter has both (a) and (b) parts (needed for chapter-wise tests).
LONG_A += [
 L(9, "9.1", 163, "medium", "ΔABC ~ ΔPQR with AB = 5 cm, BC = 7 cm, CA = 6 cm and PQ = 7.5 cm. Find QR, RP and the ratio of the perimeters.", "k = 7.5/5 = 1.5. QR = 10.5 cm, RP = 9 cm. Perimeters 18 cm and 27 cm, ratio 2 : 3."),
 L(9, "9.3", 173, "medium", "Two similar cones have radii 3 cm and 6 cm. (a) Find the ratio of their volumes. (b) If the larger cone has volume 480 cm³, find the volume of the smaller.", "(a) k = 2, volumes 1 : 8. (b) 480/8 = 60 cm³."),
 L(11, "11.1", 201, "medium", "Construct ΔABC with mAB = 5 cm, mBC = 4 cm and m∠B = 60°. Draw the medians and mark the centroid.", "Draw AB = 5 cm, angle 60° at B, cut BC = 4 cm, join AC. Bisect each side to find its midpoint; join each vertex to the midpoint of the opposite side. The medians meet at G, the centroid.", kind="descriptive"),
 L(11, "11.1", 202, "medium", "Construct ΔPQR with mPQ = 6 cm, m∠P = 45° and m∠Q = 75°. Measure ∠R and the side QR.", "Draw PQ = 6 cm; angles 45° at P and 75° at Q meet at R. ∠R = 180° − 120° = 60°. QR = 6 sin 45°/sin 60° ≈ 4.9 cm (measure to check).", kind="descriptive"),
 L(13, "13.1", 245, "medium", "A coin is tossed three times. (a) Write the sample space. (b) Find the probability of getting exactly two heads. (c) Find the probability of at least one tail.", "(a) {HHH, HHT, HTH, THH, HTT, THT, TTH, TTT}. (b) 3/8. (c) 1 − P(HHH) = 7/8."),
 L(13, "13.3", 249, "medium", "A number is chosen at random from 1 to 30. Find the probability that it is (a) even (b) a prime number (c) divisible by 5.", "(a) 15/30 = 1/2. (b) Primes: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29 → 10/30 = 1/3. (c) 6/30 = 1/5."),
]
LONG_B += [
 L(7, "7.1", 126, "medium", "The vertices of a triangle are A(2, 1), B(6, 1) and C(4, 5). (a) Find the midpoints of its sides. (b) Show that the triangle is isosceles.", "(a) AB: (4, 1); BC: (5, 3); CA: (3, 3). (b) CA = √(4 + 16) = √20, CB = √(4 + 16) = √20, so CA = CB: isosceles."),
 L(7, "7.2", 134, "medium", "Find the equation of the line through (1, 2) parallel to the line 3x − y + 4 = 0, and find where it cuts the x-axis.", "Slope 3. y − 2 = 3(x − 1) → y = 3x − 1 (3x − y − 1 = 0). x-intercept: 0 = 3x − 1 → x = 1/3, point (1/3, 0)."),
 L(10, "10.1", 190, "medium", "Draw the graph of y = 6/x for x = −6, −3, −2, −1, 1, 2, 3, 6. What happens to y as x gets close to 0?", "Table y: −1, −2, −3, −6, 6, 3, 2, 1. The graph is a hyperbola in the 1st and 3rd quadrants; as x → 0 the value of y grows without bound (it is not defined at x = 0)."),
 L(10, "10.1", 189, "medium", "Draw the graph of y = x³ − 4x for −3 ≤ x ≤ 3 and read where it cuts the x-axis.", "Table x: −3, −2, −1, 0, 1, 2, 3 → y: −15, 0, 3, 0, −3, 0, 15. It cuts the x-axis at x = −2, 0, 2."),
 L(12, "12.2", 228, "medium", "Find the mean, median and mode of: 7, 3, 9, 5, 3, 8, 6, 3, 10, 6.", "Sum = 60, mean = 6. Arranged: 3, 3, 3, 5, 6, 6, 7, 8, 9, 10; median = (6 + 6)/2 = 6. Mode = 3."),
 L(12, "12.2.5", 236, "medium", "The weekly wages (Rs. thousands) of 7 workers are 12, 15, 14, 13, 60, 15, 16. Find the mean and the median, and say which better represents a typical wage.", "Mean = 145/7 ≈ 20.71; median (12, 13, 14, 15, 15, 16, 60) = 15. The median is better: the one high wage of 60 pulls the mean up."),
]
