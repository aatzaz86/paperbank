"""Federal Board Mathematics 9 (NBF): units 5 (Linear Equations and Inequalities), 6 (Trigonometry and Bearing),
7 (Coordinate Geometry), 8 (Geometry of Straight Lines). Same row format as fb_m9_u1_4.py."""

U5 = dict(
MCQ=[
    ("5.1", 100, "A-22", "The solution of 3x − 5 = 10 is:", ["x = 5", "x = 15", "x = 5/3", "x = −5"], "3x = 15."),
    ("5.1", 100, "A-22", "The solution of x/2 + x/3 = 5 is:", ["x = 6", "x = 5", "x = 30", "x = 10"], "5x/6 = 5."),
    ("5.1", 101, "A-22", "The solution of (2x − 1)/3 = (x + 2)/4 is:", ["x = 2", "x = 1", "x = 2/5", "x = −2"], "8x − 4 = 3x + 6."),
    ("5.2", 103, "A-22", "|−7| =", ["7", "−7", "0", "1/7"], "Absolute value is never negative."),
    ("5.2", 103, "A-22", "The solutions of |x| = 4 are:", ["x = 4 or x = −4", "x = 4 only", "x = −4 only", "No solution"], "Two values."),
    ("5.2", 104, "A-22", "The solutions of |x − 3| = 5 are:", ["x = 8 or x = −2", "x = 8 only", "x = 2 or x = −8", "x = −2 only"], "x − 3 = ±5."),
    ("5.2", 104, "A-22", "The equation |2x + 1| = −3 has:", ["No solution", "One solution", "Two solutions", "Infinitely many solutions"], "|·| cannot be negative."),
    ("5.3", 106, "A-22", "The solution of 2x − 3 < 7 is:", ["x < 5", "x > 5", "x < 2", "x < 10"], "2x < 10."),
    ("5.3", 106, "A-22", "Multiplying both sides of an inequality by a negative number:", ["Reverses the inequality sign", "Keeps the sign", "Makes it an equation", "Doubles it"], "Multiplicative property."),
    ("5.3", 107, "A-22", "The solution of −2x ≥ 8 is:", ["x ≤ −4", "x ≥ −4", "x ≤ 4", "x ≥ 4"], "Divide by −2, reverse."),
    ("5.3", 105, "A-22", "For real numbers a and b, exactly one of a < b, a = b, a > b is true. This is the:", ["Trichotomy property", "Transitive property", "Additive property", "Closure property"], "Law of trichotomy."),
    ("5.3", 108, "A-22", "On a number line, x ≥ 2 is shown with:", ["A solid dot at 2 and an arrow to the right", "An open circle at 2 and arrow left", "A solid dot at 2 and arrow left", "An open circle at 2 and arrow right"], "≥ includes 2."),
    ("5.1", 102, "A-22", "The solution of √(x + 3) = 4 is:", ["x = 13", "x = 1", "x = 19", "x = 16"], "x + 3 = 16."),
]
,
MCQ_S=[
    ("5.4", 109, "A-22", "Ahmed is 3 years older than Bilal and their ages add up to 27. Bilal's age is:", ["12 years", "15 years", "13.5 years", "10 years"], "x + x + 3 = 27."),
    ("5.4", 110, "A-22", "A taxi charges Rs. 150 plus Rs. 40 per km. Sara has Rs. 750. The greatest whole number of km she can travel is:", ["15", "18", "19", "14"], "150 + 40x ≤ 750."),
    ("5.4", 110, "A-22", "A student needs an average of at least 60 in three tests. He scored 55 and 58. The least score needed in the third test is:", ["67", "60", "65", "70"], "(55 + 58 + x)/3 ≥ 60."),
]
,
SRQ=[
    ("5.2", 104, "A-22", "Solve |2x − 3| = |x + 5|.", "2x − 3 = x + 5 → x = 8; or 2x − 3 = −(x + 5) → 3x = −2 → x = −2/3. Solutions: 8, −2/3."),
    ("5.3", 108, "A-22", "Solve −5 < (2x + 7)/3 ≤ 1 and show the solution on a number line.", "Multiply by 3: −15 < 2x + 7 ≤ 3; subtract 7: −22 < 2x ≤ −4; divide by 2: −11 < x ≤ −2. Open circle at −11, solid dot at −2, line between."),
    ("5.1", 101, "A-22", "Solve (x − 1)/3 − (x − 2)/4 = 1.", "Multiply by 12: 4(x − 1) − 3(x − 2) = 12 → x + 2 = 12 → x = 10."),
    ("5.1", 102, "A-22", "Solve √(2x + 1) = √(x + 6) and check.", "2x + 1 = x + 6 → x = 5. Check: √11 = √11."),
    ("5.3", 107, "A-22", "Solve 3(x − 2) ≥ 5x + 4 and show on a number line.", "3x − 6 ≥ 5x + 4 → −2x ≥ 10 → x ≤ −5. Solid dot at −5, arrow to the left."),
    ("5.3", 105, "A-22", "State the trichotomy, transitive, additive and multiplicative properties of inequalities.", "Trichotomy: a < b, a = b or a > b. Transitive: a > b, b > c ⇒ a > c. Additive: a > b ⇒ a + c > b + c. Multiplicative: a > b, c > 0 ⇒ ac > bc; c < 0 ⇒ ac < bc."),
    ("5.4", 110, "A-22", "The perimeter of a rectangle is 50 m and its length is 5 m more than its width. Find its dimensions.", "2(x + x + 5) = 50 → 4x + 10 = 50 → x = 10; width 10 m, length 15 m."),
    ("5.2", 104, "A-22", "Solve |3x − 6| = 9.", "3x − 6 = 9 → x = 5; 3x − 6 = −9 → x = −1."),
]
,
ERQ=[
    ("5.3", 108, "A-22", "(a) Solve 2x/3 − 1 ≤ (x + 4)/2 and show it on a number line. (b) Solve |x − 4| = 7. (c) A mobile package costs Rs. 300 plus Rs. 2 per minute. How many minutes can be used for at most Rs. 500?",
     "(a) Multiply by 6: 4x − 6 ≤ 3x + 12 → x ≤ 18; solid dot at 18, arrow left. (b) x = 11 or x = −3. (c) 300 + 2x ≤ 500 → x ≤ 100 minutes."),
    ("5.1", 101, "A-22", "(a) Solve (3x + 2)/5 − (x − 1)/2 = 1. (b) Solve √(x − 2) + 3 = 7. (c) The sum of three consecutive integers is 72. Find them.",
     "(a) Multiply by 10: 6x + 4 − 5x + 5 = 10 → x = 1. (b) √(x − 2) = 4 → x = 18. (c) n + n + 1 + n + 2 = 72 → n = 23: 23, 24, 25."),
    ("5.3", 107, "A-22", "(a) Solve −3 ≤ 2x − 5 < 7. (b) Show the solution on a number line. (c) Write two real-life situations modelled by inequalities.",
     "(a) 2 ≤ 2x < 12 → 1 ≤ x < 6. (b) Solid dot at 1, open circle at 6, line between. (c) Speed limit v ≤ 120 km/h; at least 33 marks to pass m ≥ 33; budget spending ≤ income."),
]
)

U6 = dict(
MCQ=[
    ("6.1", 114, "B-20", "One radian is the angle subtended at the centre by an arc equal in length to the:", ["Radius", "Diameter", "Circumference", "Chord"], "Definition of radian."),
    ("6.1", 115, "B-20", "π radians =", ["180°", "360°", "90°", "57.3°"], "Half revolution."),
    ("6.1", 115, "B-20", "60° in radians is:", ["π/3", "π/6", "π/4", "2π/3"], "60 × π/180."),
    ("6.1", 115, "B-20", "3π/4 radians in degrees is:", ["135°", "45°", "120°", "270°"], "3 × 45°."),
    ("6.1", 116, "B-20", "The length of an arc of radius r subtending angle θ (radians) is:", ["l = rθ", "l = r/θ", "l = ½r²θ", "l = 2πrθ"], "Arc length."),
    ("6.1", 117, "B-20", "The area of a sector of radius r and angle θ (radians) is:", ["½r²θ", "rθ", "πr²θ", "2r²θ"], "Sector area."),
    ("6.2", 118, "B-20", "An angle is in standard position when its vertex is at the origin and its initial side lies along the:", ["Positive x-axis", "Positive y-axis", "Negative x-axis", "Line y = x"], "Definition."),
    ("6.2", 119, "B-20", "An angle of 200° in standard position lies in the:", ["Third quadrant", "Second quadrant", "Fourth quadrant", "First quadrant"], "180° < 200° < 270°."),
    ("6.3", 121, "B-21", "In a right triangle, sin θ =", ["Perpendicular / hypotenuse", "Base / hypotenuse", "Perpendicular / base", "Hypotenuse / base"], "Opposite over hypotenuse."),
    ("6.3", 123, "B-21", "The value of sin 30° is:", ["1/2", "√3/2", "1", "1/√2"], "Standard value."),
    ("6.3", 123, "B-21", "The value of tan 45° is:", ["1", "0", "√3", "1/√3"], "Opposite = adjacent."),
    ("6.3", 123, "B-21", "cos 60° =", ["1/2", "√3/2", "0", "1"], "Standard value."),
    ("6.4", 126, "B-23", "sin²θ + cos²θ =", ["1", "0", "2", "tan²θ"], "Fundamental identity."),
    ("6.4", 126, "B-23", "1 + tan²θ =", ["sec²θ", "cosec²θ", "cos²θ", "1"], "Pythagorean identity."),
    ("6.4", 126, "B-23", "1 + cot²θ =", ["cosec²θ", "sec²θ", "tan²θ", "sin²θ"], "Pythagorean identity."),
    ("6.5", 130, "B-22", "When we look up at an object above eye level, the angle with the horizontal is the angle of:", ["Elevation", "Depression", "Bearing", "Incidence"], "Looking up."),
    ("6.5", 130, "B-22", "The angle of depression from A to B equals the angle of elevation from B to A because they are:", ["Alternate angles", "Vertical angles", "Complementary", "Supplementary"], "Horizontal lines are parallel."),
    ("6.6", 136, "B-25", "Three-figure bearings are measured:", ["Clockwise from north", "Anticlockwise from north", "Clockwise from east", "From south"], "e.g. 045°."),
    ("6.6", 136, "B-25", "The bearing of due west is:", ["270°", "090°", "180°", "360°"], "Clockwise from north."),
    ("6.6", 137, "B-25", "The bearing of south-east is:", ["135°", "045°", "225°", "315°"], "Between south and east."),
    ("6.6", 138, "B-26", "If the bearing of B from A is 060°, the bearing of A from B is:", ["240°", "060°", "120°", "300°"], "Add 180°."),
]
,
MCQ_S=[
    ("6.5", 131, "B-22", "A ladder leans against a wall, its top 4 m up and its foot 3 m from the wall. The length of the ladder is:", ["5 m", "7 m", "1 m", "25 m"], "√(4² + 3²)."),
    ("6.5", 131, "B-22", "From 50 m away, the angle of elevation of a tower's top is 45°. The height of the tower is:", ["50 m", "25 m", "100 m", "50√3 m"], "tan 45° = h/50."),
    ("6.6", 138, "B-26", "A scout walks from camp on a bearing of 240°. The direction lies between:", ["South and west", "North and east", "South and east", "North and west"], "Third quadrant of bearings."),
]
,
SRQ=[
    ("6.1", 116, "B-20", "Find the length of an arc of a circle of radius 14 cm that subtends 60° at the centre. (π = 22/7)", "θ = π/3; l = rθ = 14 × 22/(7 × 3) = 44/3 ≈ 14.67 cm."),
    ("6.1", 117, "B-20", "Find the area of a sector of radius 10 cm and angle 1.2 radians.", "A = ½r²θ = ½ × 100 × 1.2 = 60 cm²."),
    ("6.1", 115, "B-20", "Convert (i) 225° into radians (ii) 5π/6 radians into degrees.", "(i) 225 × π/180 = 5π/4 (ii) 5 × 180/6 = 150°."),
    ("6.4", 127, "B-23", "Prove that (1 − sin²θ)(1 + tan²θ) = 1.", "1 − sin²θ = cos²θ and 1 + tan²θ = sec²θ = 1/cos²θ; product = 1."),
    ("6.4", 127, "B-23", "Prove that √((1 − cos θ)/(1 + cos θ)) = (1 − cos θ)/sin θ.", "Multiply inside by (1 − cos θ)/(1 − cos θ): √((1 − cos θ)²/(1 − cos²θ)) = (1 − cos θ)/sin θ."),
    ("6.5", 132, "B-24", "A ladder reaches 4 m up a wall with its foot 3 m from the wall, making angle θ with the ground. (a) Find sin θ and cos θ. (b) Verify sin²θ + cos²θ = 1.", "Ladder = 5 m. sin θ = 4/5, cos θ = 3/5. 16/25 + 9/25 = 1."),
    ("6.5", 131, "B-22", "From the top of a 60 m cliff, the angle of depression of a boat is 30°. How far is the boat from the foot of the cliff?", "tan 30° = 60/d → d = 60√3 ≈ 103.9 m."),
    ("6.6", 138, "B-26", "A scout walks from camp C to river R on a bearing of 240°. (a) In which quadrant is the bearing? (b) Find the acute angle from south.", "(a) Between south (180°) and west (270°): south-west quadrant. (b) 240° − 180° = 60°, i.e. S 60° W."),
    ("6.6", 138, "B-26", "The bearing of B from A is 125°. Find the bearing of A from B.", "125° + 180° = 305°."),
    ("6.3", 123, "B-21", "If sin θ = 3/5 and θ is acute, find cos θ and tan θ.", "cos θ = √(1 − 9/25) = 4/5; tan θ = 3/4."),
]
,
ERQ=[
    ("6.5", 132, "B-22", "From the top of a 100 m building, the angle of depression of the base of a second building is 30° and the angle of elevation of its top is 20°. (a) Draw a diagram. (b) Find the distance between the buildings. (c) Find the height of the second building. (tan 20° ≈ 0.364)",
     "(a) Horizontal from the top of building 1; 30° down to base, 20° up to top. (b) d = 100/tan 30° = 100√3 ≈ 173.2 m. (c) Extra height = d tan 20° ≈ 173.2 × 0.364 ≈ 63.0 m; height ≈ 100 + 63 = 163 m."),
    ("6.4", 127, "B-23", "Prove: (a) (sec θ − tan θ)(sec θ + tan θ) = 1 (b) sin⁴θ − cos⁴θ = sin²θ − cos²θ (c) tan θ + cot θ = sec θ cosec θ.",
     "(a) sec²θ − tan²θ = 1. (b) (sin²θ − cos²θ)(sin²θ + cos²θ) = sin²θ − cos²θ. (c) sin/cos + cos/sin = (sin² + cos²)/(sin cos) = 1/(sin cos) = sec θ cosec θ."),
    ("6.6", 138, "B-26", "A ship sails 30 km on a bearing of 090° and then 40 km on a bearing of 180°. (a) Draw a sketch. (b) Find its distance from the start. (c) Find its bearing from the start. (tan⁻¹(4/3) ≈ 53.1°)",
     "(a) East 30 km then south 40 km. (b) √(30² + 40²) = 50 km. (c) Angle from east towards south = 53.1°, bearing = 90° + 53.1° ≈ 143°."),
    ("6.1", 116, "B-20", "(a) Define radian. (b) A pendulum 50 cm long swings through an angle of 36°. Find the length of the arc described. (c) Find the area of the sector swept.",
     "(a) Angle at the centre subtended by an arc equal to the radius. (b) θ = π/5; l = 50 × π/5 = 10π ≈ 31.4 cm. (c) ½ × 2500 × π/5 = 250π ≈ 785 cm²."),
]
)

U7 = dict(
MCQ=[
    ("7.2", 147, "B-01", "The distance between (1, 2) and (4, 6) is:", ["5", "7", "25", "√7"], "√(9 + 16)."),
    ("7.2", 146, "B-01", "The distance between points (x₁, y₁) and (x₂, y₂) is:", ["√((x₂ − x₁)² + (y₂ − y₁)²)", "(x₂ − x₁) + (y₂ − y₁)", "√(x₂² + y₂²)", "((x₁ + x₂)/2, (y₁ + y₂)/2)"], "Distance formula."),
    ("7.3", 150, "B-02", "The midpoint of the segment joining (2, 4) and (6, 8) is:", ["(4, 6)", "(8, 12)", "(2, 2)", "(3, 4)"], "Average the coordinates."),
    ("7.3", 150, "B-02", "If the midpoint of AB is (3, 5) and A is (1, 2), then B is:", ["(5, 8)", "(2, 3)", "(4, 7)", "(−1, −1)"], "2M − A."),
    ("7.2", 147, "B-01", "The distance of the point (−3, 4) from the origin is:", ["5", "7", "1", "25"], "√(9 + 16)."),
    ("7.1", 145, "B-01", "Points that lie on the same straight line are called:", ["Collinear", "Concyclic", "Concurrent", "Coplanar only"], "Same line."),
    ("7.1", 145, "B-01", "The point (−2, −5) lies in the:", ["Third quadrant", "Second quadrant", "Fourth quadrant", "First quadrant"], "Both negative."),
    ("7.2", 148, "B-01", "A triangle with sides 3, 4 and 5 units is:", ["Right-angled", "Equilateral", "Isosceles", "Obtuse"], "3² + 4² = 5²."),
]
,
MCQ_S=[
    ("7.4", 152, "B-06", "On a map grid, Ali's house is at (2, 3) and his school at (8, 11) (units in km). The straight-line distance is:", ["10 km", "14 km", "8 km", "6 km"], "√(36 + 64)."),
    ("7.4", 152, "B-06", "A lamp post is to be placed midway between houses at (−2, 4) and (6, 0). Its position is:", ["(2, 2)", "(4, 4)", "(2, 4)", "(8, 4)"], "Midpoint."),
    ("7.4", 153, "B-07", "A ship sails from port (0, 0) to (12, 5) on a grid in nautical miles. It has travelled:", ["13 nautical miles", "17 nautical miles", "7 nautical miles", "60 nautical miles"], "√(144 + 25)."),
    ("7.4", 153, "B-07", "A drone flies from (1, 1) to (7, 9) (units in km) at 20 km/h. It takes:", ["30 minutes", "1 hour", "20 minutes", "2 hours"], "Distance 10 km ÷ 20 km/h."),
    ("7.4", 153, "B-07", "Two cities are at (−3, 2) and (5, 8) on a map (1 unit = 10 km). The actual distance between them is:", ["100 km", "10 km", "140 km", "50 km"], "√(64 + 36) = 10 units."),
    ("7.4", 152, "B-06", "A hospital is to be built at the midpoint of villages at (4, −2) and (10, 6). Its coordinates are:", ["(7, 2)", "(14, 4)", "(3, 4)", "(7, 4)"], "Average."),
    ("7.4", 153, "B-07", "A rescue boat at (2, −1) must reach a swimmer at (5, 3). The distance is:", ["5 units", "7 units", "25 units", "√7 units"], "√(9 + 16)."),
]
,
SRQ=[
    ("7.2", 147, "B-01", "Derive the distance formula between two points P(x₁, y₁) and Q(x₂, y₂).", "Draw PR horizontal and QR vertical: PR = x₂ − x₁, QR = y₂ − y₁. By Pythagoras, PQ² = PR² + QR², so PQ = √((x₂ − x₁)² + (y₂ − y₁)²)."),
    ("7.2", 148, "B-01", "Show that the points (0, 0), (3, 4) and (6, 8) are collinear.", "Distances: 5, 5, 10. Since 5 + 5 = 10, the points are collinear."),
    ("7.3", 150, "B-02", "Find the midpoint of the segment joining (−4, 6) and (8, −2) and show that it divides the segment into equal parts.", "M = (2, 2). AM = √(36 + 16) = √52, MB = √(36 + 16) = √52. Equal."),
    ("7.2", 148, "B-01", "Show that the triangle with vertices A(0, 0), B(4, 0) and C(0, 3) is right-angled.", "AB = 4, AC = 3, BC = 5; 4² + 3² = 5², so it is right-angled at A."),
    ("7.4", 152, "B-06", "Two houses are at (−2, 4) and (6, 0). Where should a lamp post be placed to be equidistant from both on the line joining them? Find the distance from each house.", "Midpoint (2, 2); distance = √(16 + 4) = √20 ≈ 4.47 units."),
    ("7.3", 151, "B-02", "If (2, 3) is the midpoint of the segment joining (x, 5) and (−1, y), find x and y.", "(x − 1)/2 = 2 → x = 5; (5 + y)/2 = 3 → y = 1."),
    ("7.4", 153, "B-07", "On a grid map with 1 unit = 5 km, a car goes from (1, 2) to (7, 10). Find the actual distance.", "√(36 + 64) = 10 units = 50 km."),
]
,
ERQ=[
    ("7.2", 148, "B-01", "Points A(2, 1), B(5, 5) and C(9, 2). (a) Find AB, BC and AC. (b) Show that the triangle is isosceles and right-angled. (c) Find the midpoint of the hypotenuse.",
     "(a) AB = 5, BC = 5, AC = √50 = 5√2. (b) AB = BC (isosceles); AB² + BC² = 50 = AC² (right angle at B). (c) Midpoint of AC = (5.5, 1.5)."),
    ("7.4", 153, "B-07", "A plane flies from city A(−4, 3) to city B(8, −2) on a map grid (1 unit = 50 km). (a) Find the map distance. (b) Find the actual distance. (c) A refuelling point is at the midpoint; find its coordinates.",
     "(a) √(144 + 25) = 13 units. (b) 13 × 50 = 650 km. (c) (2, 0.5)."),
    ("7.3", 151, "B-02", "(a) Derive the midpoint formula. (b) Find the midpoint of (a, b) and (3a, 5b). (c) Show that the diagonals of the parallelogram with vertices (0, 0), (4, 0), (5, 3), (1, 3) bisect each other.",
     "(a) M divides PQ equally: x = (x₁ + x₂)/2, y = (y₁ + y₂)/2 (by similar triangles). (b) (2a, 3b). (c) Midpoint of (0,0)-(5,3) = (2.5, 1.5); midpoint of (4,0)-(1,3) = (2.5, 1.5); same point, so they bisect each other."),
]
)

U8 = dict(
MCQ=[
    ("8.1", 159, "B-03", "The gradient of the line through (3, 7) and (3, −5) is:", ["Undefined", "0", "−2", "13"], "Vertical line: x₂ − x₁ = 0."),
    ("8.1", 159, "B-03", "The gradient of the line through (1, 2) and (3, 8) is:", ["3", "1/3", "6", "2"], "(8 − 2)/(3 − 1)."),
    ("8.1", 160, "B-03", "The gradient of a horizontal line is:", ["0", "1", "Undefined", "−1"], "No rise."),
    ("8.2", 162, "B-05", "Two non-vertical lines are parallel if their gradients are:", ["Equal", "Negative reciprocals", "Zero", "Opposite"], "m₁ = m₂."),
    ("8.2", 162, "B-05", "Two lines are perpendicular if:", ["m₁m₂ = −1", "m₁ = m₂", "m₁ + m₂ = 0", "m₁m₂ = 1"], "Negative reciprocals."),
    ("8.2", 163, "B-05", "A line perpendicular to a line of gradient 2/3 has gradient:", ["−3/2", "3/2", "2/3", "−2/3"], "Negative reciprocal."),
    ("8.3", 165, "B-04", "In y = mx + c, c is the:", ["y-intercept", "x-intercept", "Gradient", "Origin"], "Where the line cuts the y-axis."),
    ("8.3", 165, "B-04", "The gradient of the line y = −4x + 7 is:", ["−4", "7", "4", "−7"], "Coefficient of x."),
    ("8.3", 166, "B-08", "The equation of a line through (1, 2) with gradient 3 is:", ["y = 3x − 1", "y = 3x + 2", "y = x + 3", "y = 3x + 1"], "y − 2 = 3(x − 1)."),
    ("8.3", 168, "B-08", "The intercept form of a line with x-intercept a and y-intercept b is:", ["x/a + y/b = 1", "ax + by = 1", "y = ax + b", "x/b + y/a = 1"], "Intercept form."),
    ("8.4", 171, "B-09", "The general equation ax + by + c = 0 represents a:", ["Straight line", "Circle", "Parabola", "Point"], "Linear in x and y."),
    ("8.4", 171, "B-09", "The gradient of the line 2x + 3y − 6 = 0 is:", ["−2/3", "2/3", "−3/2", "3/2"], "y = −2x/3 + 2."),
    ("8.5", 175, "B-10", "The angle θ between lines with gradients m₁ and m₂ is given by tan θ =", ["(m₂ − m₁)/(1 + m₁m₂)", "(m₁ + m₂)/(1 − m₁m₂)", "m₁m₂", "(m₂ − m₁)/(1 − m₁m₂)"], "Angle formula."),
    ("8.5", 175, "B-10", "The acute angle between y = √3x + 2 and the x-axis is:", ["60°", "30°", "45°", "90°"], "tan θ = √3."),
    ("8.6", 178, "B-11", "The family of lines through the intersection of L₁ = 0 and L₂ = 0 is:", ["L₁ + kL₂ = 0", "L₁L₂ = 0", "L₁ − L₂ = 1", "kL₁L₂ = 0"], "k is a parameter."),
    ("8.7", 180, "B-12", "If the gradients of two sides of a triangle are 1 and −1, the angle between them is:", ["90°", "45°", "60°", "30°"], "m₁m₂ = −1."),
]
,
MCQ_S=[]
,
SRQ=[
    ("8.3", 168, "B-08", "A line's x-intercept is three times its y-intercept and it passes through (3, 2). Write its equation in standard form.", "x/(3b) + y/b = 1 → x + 3y = 3b; through (3, 2): 3 + 6 = 3b → b = 3. Equation: x + 3y − 9 = 0."),
    ("8.5", 175, "B-10", "Find the acute angle between the line y = √3x + 2 and the x-axis.", "Gradient √3 = tan θ → θ = 60°."),
    ("8.2", 163, "B-05", "Show that the line through (1, 2) and (3, 6) is parallel to the line through (0, 1) and (2, 5).", "Gradients (6 − 2)/(3 − 1) = 2 and (5 − 1)/(2 − 0) = 2; equal, so parallel."),
    ("8.2", 163, "B-05", "Show that the lines 2x − y + 3 = 0 and x + 2y − 5 = 0 are perpendicular.", "Gradients 2 and −1/2; product −1, so perpendicular."),
    ("8.3", 166, "B-08", "Find the equation of the line through (2, −1) and (4, 3) in slope-intercept form.", "m = (3 + 1)/(4 − 2) = 2; y + 1 = 2(x − 2) → y = 2x − 5."),
    ("8.4", 172, "B-09", "Reduce 3x − 4y + 12 = 0 to slope-intercept and intercept forms.", "y = (3/4)x + 3; x/(−4) + y/3 = 1."),
    ("8.5", 176, "B-10", "Find the acute angle between the lines y = 2x + 1 and y = −3x + 4.", "tan θ = |(−3 − 2)/(1 − 6)| = 1 → θ = 45°."),
    ("8.6", 178, "B-11", "Find the equation of the line through the intersection of x + y − 4 = 0 and x − y − 2 = 0 and the origin.", "Intersection (3, 1); line through (0, 0): y = x/3, i.e. x − 3y = 0."),
]
,
ERQ=[
    ("8.7", 180, "B-12", "A(0, 0), B(4, 0) and C(2, 4) are vertices of a triangle. (a) Find the gradients of its sides. (b) Find its angles using the gradients. (c) What type of triangle is it?",
     "(a) AB: 0; BC: (4 − 0)/(2 − 4) = −2; AC: 2. (b) Angle A: tan A = 2 → 63.4°; angle B: 63.4°; angle C: 180 − 126.9 = 53.1°. (c) Isosceles (AC = BC = √20)."),
    ("8.3", 166, "B-08", "(a) Find the equation of the line through (1, 3) parallel to 2x − y + 5 = 0. (b) Find the equation of the line through (1, 3) perpendicular to it. (c) Find the point where the two lines meet the x-axis.",
     "(a) m = 2: y − 3 = 2(x − 1) → 2x − y + 1 = 0. (b) m = −1/2: y − 3 = −(x − 1)/2 → x + 2y − 7 = 0. (c) First: (−1/2, 0); second: (7, 0)."),
    ("8.5", 175, "B-10", "(a) Derive tan θ = (m₂ − m₁)/(1 + m₁m₂) for the angle between two lines. (b) Find the angle between x − 2y + 3 = 0 and 3x + y − 1 = 0. (c) When are two lines perpendicular?",
     "(a) θ = θ₂ − θ₁, tan(θ₂ − θ₁) = (tan θ₂ − tan θ₁)/(1 + tan θ₁ tan θ₂). (b) m₁ = 1/2, m₂ = −3: tan θ = |(−3 − 1/2)/(1 − 3/2)| = 7 → θ ≈ 81.9°. (c) When m₁m₂ = −1."),
]
)
