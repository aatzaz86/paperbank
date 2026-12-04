"""Federal Board Mathematics 9 (NBF): units 9 (Geometry and Polygons: logic, similar figures, polygons, loci),
10 (Practical Geometry: constructions, concurrency) and 11 (Basic Statistics and probability)."""

U9 = dict(
MCQ=[
    ("9.1", 188, "B-14", "A statement accepted as true without proof is an:", ["Axiom", "Theorem", "Conjecture", "Corollary"], "Basic assumption."),
    ("9.1", 188, "B-14", "A statement that has been proved is a:", ["Theorem", "Axiom", "Conjecture", "Definition"], "Proved by logic."),
    ("9.1", 188, "B-14", "A statement believed to be true but not yet proved is a:", ["Conjecture", "Theorem", "Axiom", "Postulate"], "e.g. Goldbach's conjecture."),
    ("9.1", 187, "B-13", "Reasoning from general principles to a particular conclusion is:", ["Deductive reasoning", "Inductive reasoning", "Guessing", "Observation"], "Used in proofs."),
    ("9.2", 193, "B-16", "Two polygons are similar if their corresponding angles are equal and corresponding sides are:", ["Proportional", "Equal", "Parallel", "Perpendicular"], "Same shape."),
    ("9.2", 196, "B-17", "If the ratio of corresponding sides of two similar figures is k, the ratio of their areas is:", ["k²", "k", "k³", "√k"], "Area scales by k²."),
    ("9.2", 197, "B-17", "If the ratio of corresponding lengths of two similar solids is k, the ratio of their volumes is:", ["k³", "k²", "k", "3k"], "Volume scales by k³."),
    ("9.2", 196, "B-17", "Two similar triangles have sides in the ratio 2 : 3. Their areas are in the ratio:", ["4 : 9", "2 : 3", "8 : 27", "√2 : √3"], "Square the ratio."),
    ("9.2", 197, "B-17", "Two similar cubes have edges in the ratio 1 : 2. Their volumes are in the ratio:", ["1 : 8", "1 : 4", "1 : 2", "1 : 6"], "Cube the ratio."),
    ("9.3", 205, "B-18", "Each interior angle of a regular hexagon is:", ["120°", "108°", "135°", "60°"], "(6 − 2) × 180 ÷ 6."),
    ("9.3", 205, "B-18", "The sum of the interior angles of a pentagon is:", ["540°", "360°", "720°", "180°"], "(5 − 2) × 180."),
    ("9.3", 205, "B-18", "Each exterior angle of a regular octagon is:", ["45°", "135°", "40°", "60°"], "360 ÷ 8."),
    ("9.3", 208, "B-18", "The opposite sides of a parallelogram are:", ["Equal and parallel", "Perpendicular", "Unequal", "Always equal to the diagonals"], "Property."),
    ("9.3", 208, "B-18", "The diagonals of a parallelogram:", ["Bisect each other", "Are always equal", "Are always perpendicular", "Never meet"], "Property."),
    ("9.4", 219, "B-19", "The locus of points at a fixed distance from a fixed point is a:", ["Circle", "Straight line", "Parabola", "Square"], "Centre and radius."),
    ("9.4", 220, "B-19", "The locus of points equidistant from two fixed points A and B is the:", ["Perpendicular bisector of AB", "Line AB", "Circle with diameter AB", "Angle bisector"], "Equal distances."),
    ("9.4", 221, "B-19", "The locus of points equidistant from two intersecting lines is the pair of:", ["Angle bisectors", "Perpendicular bisectors", "Parallel lines", "Circles"], "Equal perpendicular distances."),
    ("9.4", 221, "B-19", "The locus of points at a fixed distance from a straight line is:", ["A pair of parallel lines", "A circle", "A single point", "A perpendicular line"], "One on each side."),
]
,
MCQ_S=[
    ("9.2", 197, "B-17", "Two similar metal spheres have radii in the ratio 5 : 2. The ratio of their volumes is:", ["125 : 8", "25 : 4", "5 : 2", "10 : 4"], "Cube the ratio."),
    ("9.2", 196, "B-17", "Two similar rectangles have lengths 6 cm and 9 cm. The ratio of their areas is:", ["4 : 9", "2 : 3", "8 : 27", "36 : 9"], "(6/9)² = 4/9."),
    ("9.2", 197, "B-17", "A model car is made to a scale of 1 : 20. If the model's door has area 15 cm², the real door has area:", ["6000 cm²", "300 cm²", "120000 cm²", "750 cm²"], "15 × 20²."),
    ("9.2", 197, "B-17", "Two similar bottles have heights 10 cm and 20 cm. The small one holds 250 ml. The large one holds:", ["2000 ml", "500 ml", "1000 ml", "1500 ml"], "250 × 2³."),
    ("9.2", 196, "B-17", "A photo 10 cm × 15 cm is enlarged so that its width becomes 20 cm. Its new area is:", ["600 cm²", "300 cm²", "450 cm²", "1200 cm²"], "Scale 2, area × 4."),
    ("9.4", 222, "B-19", "Power stations are at S(2, 0) and T(8, 0). A tower must be equidistant from both. It must lie on the line:", ["x = 5", "y = 5", "x = 10", "y = x"], "Perpendicular bisector of ST."),
    ("9.4", 223, "B-19", "A goat is tied to a peg with a 7 m rope. The region it can graze is bounded by a:", ["Circle of radius 7 m", "Square of side 7 m", "Line 7 m long", "Circle of radius 14 m"], "Locus at fixed distance."),
    ("9.3", 206, "B-18", "Floor tiles are regular polygons that fit together without gaps. Which shape can tile a floor on its own?", ["Regular hexagon", "Regular pentagon", "Regular octagon", "Regular heptagon"], "120° × 3 = 360°."),
    ("9.2", 197, "B-17", "A cone 6 cm high has volume 54 cm³. A similar cone 4 cm high has volume:", ["16 cm³", "36 cm³", "24 cm³", "81 cm³"], "54 × (2/3)³."),
]
,
SRQ=[
    ("9.1", 188, "B-14", "Differentiate between an axiom, a conjecture and a theorem with examples.", "Axiom: accepted without proof (a straight line can be drawn through two points). Conjecture: believed true but unproved (every even number > 2 is a sum of two primes). Theorem: proved statement (Pythagoras' theorem)."),
    ("9.1", 190, "B-15", "Prove deductively that (x − 3)² + 5 = x² − 6x + 14.", "LHS = x² − 6x + 9 + 5 = x² − 6x + 14 = RHS."),
    ("9.2", 196, "B-17", "Two similar rectangles have lengths 6 cm and 9 cm. (a) Find the ratio of corresponding sides. (b) Find the ratio of their areas.", "(a) 6 : 9 = 2 : 3. (b) 4 : 9."),
    ("9.2", 197, "B-17", "Two similar cylinders have heights 4 cm and 12 cm. The smaller has volume 20 cm³. Find the volume of the larger.", "Ratio 1 : 3, volumes 1 : 27; 20 × 27 = 540 cm³."),
    ("9.3", 205, "B-18", "Find the interior and exterior angles of a regular decagon.", "Exterior = 360 ÷ 10 = 36°; interior = 180 − 36 = 144°."),
    ("9.4", 222, "B-19", "Power stations S(2, 0) and T(8, 0). Find the locus of points equidistant from S and T and its equation.", "The perpendicular bisector of ST: it passes through the midpoint (5, 0) and is vertical, so x = 5."),
    ("9.4", 223, "B-19", "Describe the locus of a point that is always 3 cm from a fixed point O, and of a point 3 cm from a fixed line l.", "A circle of radius 3 cm with centre O; a pair of lines parallel to l, 3 cm on either side."),
    ("9.3", 206, "B-18", "A regular polygon has each exterior angle 24°. How many sides does it have and what is its interior angle?", "n = 360 ÷ 24 = 15 sides; interior = 156°."),
    ("9.2", 197, "B-17", "Two similar triangles have areas 16 cm² and 36 cm². A side of the smaller is 4 cm. Find the corresponding side of the larger.", "Area ratio 16 : 36 = 4 : 9, side ratio 2 : 3; side = 6 cm."),
]
,
ERQ=[
    ("9.2", 197, "B-17", "Two similar metal spheres have radii in the ratio 5 : 2. (a) Find the ratio of their surface areas. (b) Find the ratio of their volumes. (c) If the smaller sphere's volume is 40π cm³, find the larger sphere's volume.",
     "(a) 25 : 4. (b) 125 : 8. (c) 40π × 125/8 = 625π cm³."),
    ("9.4", 222, "B-19", "Two towns A(0, 0) and B(6, 0). (a) Find the locus of points equidistant from A and B. (b) Find the points on this locus that are 5 units from A. (c) Draw a sketch.",
     "(a) Perpendicular bisector x = 3. (b) 3² + y² = 25 → y = ±4: (3, 4) and (3, −4). (c) Vertical line x = 3 meeting the circle of radius 5 about A at two points."),
    ("9.3", 205, "B-18", "(a) Find the sum of interior angles of a hexagon. (b) A garden is a regular hexagon of side 10 m; find its perimeter and each interior angle. (c) Prove that the diagonals of a parallelogram bisect each other (outline).",
     "(a) 720°. (b) 60 m; 120°. (c) In ABCD with diagonals meeting at O, triangles AOB and COD are congruent (AB = CD, alternate angles equal), so AO = OC and BO = OD."),
    ("9.2", 196, "B-16", "(a) When are two polygons similar? (b) Two similar triangles have sides 3, 4, 5 cm and 6, 8, x cm. Find x and the ratio of their areas. (c) A map scale is 1 : 50000; a lake is 4 cm² on the map. Find its real area in km².",
     "(a) Corresponding angles equal and corresponding sides proportional. (b) x = 10; 1 : 4. (c) Area scale 50000² = 2.5 × 10⁹; 4 × 2.5 × 10⁹ cm² = 10¹⁰ cm² = 1 km²."),
]
)

U10 = dict(
MCQ=[
    ("10.2", 233, "B-31", "In a triangle, the three medians meet at a point called the:", ["Centroid", "Circumcentre", "Orthocentre", "Incentre"], "Medians are concurrent at the centroid."),
    ("10.2", 233, "B-31", "The three angle bisectors of a triangle meet at the:", ["Incentre", "Centroid", "Orthocentre", "Circumcentre"], "Centre of the inscribed circle."),
    ("10.2", 234, "B-31", "The three perpendicular bisectors of the sides of a triangle meet at the:", ["Circumcentre", "Incentre", "Centroid", "Orthocentre"], "Equidistant from the vertices."),
    ("10.2", 235, "B-31", "The three altitudes of a triangle meet at the:", ["Orthocentre", "Centroid", "Incentre", "Circumcentre"], "Altitudes are concurrent."),
    ("10.2", 233, "B-31", "A line from a vertex to the midpoint of the opposite side is a:", ["Median", "Altitude", "Angle bisector", "Perpendicular bisector"], "Definition."),
    ("10.2", 235, "B-31", "A perpendicular from a vertex to the opposite side is an:", ["Altitude", "Median", "Angle bisector", "Diagonal"], "Height."),
    ("10.2", 236, "B-31", "The centroid divides each median in the ratio:", ["2 : 1", "1 : 1", "3 : 1", "1 : 2 from the vertex"], "From the vertex."),
    ("10.2", 235, "B-31", "In an obtuse-angled triangle, the orthocentre lies:", ["Outside the triangle", "Inside the triangle", "On a side", "At a vertex"], "Altitudes extended."),
    ("10.2", 235, "B-31", "In a right-angled triangle, the circumcentre lies:", ["At the midpoint of the hypotenuse", "Inside the triangle", "At the right-angle vertex", "Outside the triangle"], "Hypotenuse is a diameter."),
    ("10.1", 229, "B-28", "A triangle can be constructed when we know two sides and the:", ["Included angle", "Area only", "Perimeter only", "Colour"], "SAS."),
    ("10.2", 233, "B-31", "Lines that pass through one point are called:", ["Concurrent lines", "Parallel lines", "Collinear lines", "Skew lines"], "Meet at a point."),
]
,
MCQ_S=[]
,
SRQ=[
    ("10.2", 233, "B-31", "Define median, altitude, angle bisector and perpendicular bisector of a triangle.", "Median: vertex to midpoint of opposite side. Altitude: perpendicular from vertex to opposite side. Angle bisector: line dividing an angle into two equal parts. Perpendicular bisector: line through the midpoint of a side at right angles to it."),
    ("10.2", 234, "B-31", "Name the point of concurrency of (i) medians (ii) angle bisectors (iii) perpendicular bisectors (iv) altitudes.", "(i) Centroid (ii) Incentre (iii) Circumcentre (iv) Orthocentre."),
    ("10.2", 235, "B-31", "Where does the orthocentre lie in acute, right and obtuse triangles?", "Acute: inside; right: at the right-angle vertex; obtuse: outside the triangle."),
    ("10.2", 236, "B-31", "Why is the circumcentre equidistant from the three vertices?", "It lies on the perpendicular bisector of each side, and every point on a perpendicular bisector is equidistant from the ends of that side."),
    ("10.2", 236, "B-31", "Write the steps to construct the angle bisectors of a triangle and verify their concurrency.", "With each vertex as centre draw an arc cutting both sides; from the two cut points draw equal arcs meeting inside; join the vertex to this point. Repeat at all three vertices; the three bisectors pass through one point (incentre)."),
]
,
ERQ=[
    ("10.2", 233, "B-31", "Draw triangle ABC with AB = 4 cm, BC = 5 cm and CA = 6 cm. (a) Construct its three medians. (b) Verify that they are concurrent and name the point. (c) State whether the point lies inside, on or outside the triangle.",
     "(a) Bisect each side to find midpoints and join each to the opposite vertex. (b) The three medians meet at one point, the centroid. (c) Inside the triangle (always, for any triangle)."),
    ("10.2", 235, "B-31", "Draw a triangle with sides 5 cm, 6 cm and 7 cm. (a) Construct its altitudes. (b) Verify their concurrency and name the point. (c) Where would this point lie if the triangle were obtuse?",
     "(a) From each vertex draw the perpendicular to the opposite side. (b) They meet at the orthocentre. (c) Outside the triangle."),
    ("10.2", 234, "B-31", "Construct triangle PQR with PQ = 6 cm, ∠P = 60° and PR = 5 cm. (a) Draw the perpendicular bisectors of its sides. (b) Verify concurrency and name the point. (c) Draw the circle through P, Q and R.",
     "(a) Bisect each side with compass arcs. (b) They meet at the circumcentre O. (c) With O as centre and OP as radius draw the circumcircle; it passes through all three vertices."),
]
)

U11 = dict(
MCQ=[
    ("11.2", 242, "C-02", "The arithmetic mean of 4, 6, 8, 10, 12 is:", ["8", "6", "10", "40"], "40 ÷ 5."),
    ("11.2", 245, "C-02", "The median of 3, 7, 9, 12, 15 is:", ["9", "7", "12", "9.2"], "Middle value."),
    ("11.2", 247, "C-02", "The mode of 2, 3, 3, 5, 7, 3, 8 is:", ["3", "5", "7", "2"], "Most frequent."),
    ("11.2", 245, "C-02", "The median of 2, 4, 6, 8 is:", ["5", "4", "6", "20"], "(4 + 6) ÷ 2."),
    ("11.2", 248, "C-02", "In a grouped frequency table, the class with the highest frequency is the:", ["Modal class", "Median class", "Mean class", "Class mark"], "Mode lies there."),
    ("11.2", 243, "C-02", "The midpoint of the class 10-20 is the:", ["Class mark, 15", "Class width, 10", "Lower limit, 10", "Upper limit, 20"], "(10 + 20)/2."),
    ("11.3", 258, "C-04", "The probability of an impossible event is:", ["0", "1", "0.5", "−1"], "It never happens."),
    ("11.3", 258, "C-04", "The probability of a sure (certain) event is:", ["1", "0", "0.5", "100"], "It always happens."),
    ("11.3", 259, "C-04", "If P(A) = 0.3, then P(not A) =", ["0.7", "0.3", "1.3", "0"], "1 − 0.3."),
    ("11.3", 259, "C-05", "The probability of getting a 6 on one throw of a fair die is:", ["1/6", "1/2", "1/3", "6"], "One favourable of six."),
    ("11.3", 259, "C-05", "A coin is tossed. The probability of a head is:", ["1/2", "1", "0", "1/4"], "Two equally likely outcomes."),
    ("11.4", 261, "C-06", "Relative frequency of an event =", ["Number of times it occurs ÷ total trials", "Total trials ÷ occurrences", "Occurrences × trials", "1 − probability"], "Experimental probability."),
    ("11.4", 263, "C-07", "Expected frequency =", ["Probability × number of trials", "Probability ÷ trials", "Trials − probability", "Probability + trials"], "Np."),
    ("11.4", 263, "C-07", "A fair die is thrown 60 times. The expected number of 3s is:", ["10", "6", "20", "3"], "60 × 1/6."),
]
,
MCQ_S=[
    ("11.2", 250, "C-03", "A student scores 70 in a test worth weight 2 and 85 in an exam worth weight 3. His weighted mean is:", ["79", "77.5", "155", "80"], "(140 + 255) ÷ 5."),
    ("11.2", 250, "C-03", "Daily sales of a shop for 5 days are Rs. 1200, 1500, 900, 1500 and 1400. The modal sale is:", ["Rs. 1500", "Rs. 1300", "Rs. 1400", "Rs. 900"], "Appears twice."),
    ("11.2", 250, "C-03", "Monthly salaries (thousand rupees) of 5 workers are 30, 32, 35, 40 and 120. Which average best represents a typical worker?", ["Median (35 thousand)", "Mean (51.4 thousand)", "Maximum (120 thousand)", "Range (90 thousand)"], "The mean is pulled up by the outlier."),
    ("11.2", 251, "C-03", "A cricketer scores 45, 30, 60 and 25 in four innings. His mean score is:", ["40", "160", "45", "37.5"], "160 ÷ 4."),
    ("11.4", 262, "C-08", "Of 200 people surveyed, 85 prefer tea. The relative frequency of preferring tea is:", ["0.425", "0.85", "0.115", "2.35"], "85 ÷ 200."),
    ("11.4", 263, "C-08", "The probability that a bulb is defective is 0.02. In a batch of 500 bulbs, the expected number of defective bulbs is:", ["10", "25", "2", "50"], "500 × 0.02."),
    ("11.3", 260, "C-05", "A bag has 3 red, 5 blue and 2 green balls. The probability of drawing a blue ball is:", ["1/2", "1/3", "1/5", "5/8"], "5 out of 10."),
    ("11.3", 260, "C-05", "In a class of 40, 16 are girls. A student is chosen at random. The probability that it is a boy is:", ["3/5", "2/5", "1/2", "16/40"], "24/40."),
]
,
SRQ=[
    ("11.4", 262, "C-08", "Of 200 people surveyed, 85 prefer tea. Find the relative frequency of preferring tea and of not preferring tea.", "85/200 = 0.425; not tea = 115/200 = 0.575."),
    ("11.2", 242, "C-02", "Find the mean, median and mode of 5, 8, 8, 10, 12, 15, 18.", "Mean = 76/7 ≈ 10.86; median = 10; mode = 8."),
    ("11.2", 250, "C-03", "Find the weighted mean of marks 60, 75 and 90 with weights 1, 2 and 3.", "(60 + 150 + 270) ÷ 6 = 480 ÷ 6 = 80."),
    ("11.3", 259, "C-04", "A card is drawn from a well-shuffled pack of 52. Find the probability that it is (i) a king (ii) not a king.", "(i) 4/52 = 1/13 (ii) 12/13."),
    ("11.4", 263, "C-07", "A spinner has P(red) = 0.25. It is spun 80 times. How many reds are expected?", "80 × 0.25 = 20."),
    ("11.2", 243, "C-02", "Find the mean from the table: x = 1, 2, 3, 4; f = 3, 5, 8, 4.", "Σfx = 3 + 10 + 24 + 16 = 53; Σf = 20; mean = 2.65."),
    ("11.3", 260, "C-05", "Two coins are tossed. Find the probability of getting at least one head.", "Outcomes HH, HT, TH, TT; at least one head in 3: P = 3/4."),
    ("11.2", 247, "C-03", "When is the median a better average than the mean? Give an example.", "When the data have extreme values (outliers). For salaries 30, 32, 35, 40, 120 thousand, the median 35 is typical while the mean 51.4 is not."),
]
,
ERQ=[
    ("11.2", 250, "C-03", "A college gets Rs. 700,000 to share among four departments by enrolment: Science 200, Maths 150, English 180 and Arts 120, so that each student gets an equal share. (a) Find the share per student. (b) Find each department's share. (c) Which department gets the most?",
     "(a) Total students 650; 700000 ÷ 650 ≈ Rs. 1076.92. (b) Science ≈ 215,385; Maths ≈ 161,538; English ≈ 193,846; Arts ≈ 129,231 (total 700,000). (c) Science."),
    ("11.2", 244, "C-02", "Marks of 30 students: 0-10: 3, 10-20: 5, 20-30: 10, 30-40: 8, 40-50: 4. (a) Find the mean. (b) Find the modal class. (c) Find the median class.",
     "(a) Class marks 5, 15, 25, 35, 45; Σfx = 15 + 75 + 250 + 280 + 180 = 800; mean = 800/30 ≈ 26.67. (b) 20-30. (c) 15th/16th values: cumulative 3, 8, 18 → 20-30."),
    ("11.4", 262, "C-08", "A die is thrown 120 times: 1 came 18 times, 2: 22, 3: 20, 4: 25, 5: 15, 6: 20. (a) Find the relative frequency of getting 4. (b) Find the expected frequency of 4 for a fair die. (c) Is the die likely to be fair? Explain.",
     "(a) 25/120 ≈ 0.208. (b) 120 × 1/6 = 20. (c) Frequencies are close to 20 each, so it is probably fair; more trials would confirm."),
    ("11.3", 260, "C-05", "A bag has 4 red, 6 white and 5 black balls. One ball is drawn. (a) Find P(red), P(white), P(black). (b) Find P(not black). (c) If the experiment is done 300 times, how many reds are expected?",
     "(a) 4/15, 6/15 = 2/5, 5/15 = 1/3. (b) 2/3. (c) 300 × 4/15 = 80."),
]
)
