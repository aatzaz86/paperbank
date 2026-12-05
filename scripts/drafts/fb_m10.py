"""Federal Board Mathematics 10 (SSC-II, NCP 2022-23), FBISE Assessment Framework 2025 (SLOs M-10-A-01 ... M-10-C).
Units group the AF SLOs: 1 Complex Numbers, 2 Quadratic Equations and Inequalities, 3 Matrices and Determinants,
4 Functions and Absolute Value, 5 Rational Expressions and Equations, 6 Linear Inequalities and Graphs of Functions,
7 Vectors, 8 Trigonometry, 9 Circles: Chords, Arcs and Tangents, 10 Practical Geometry of Circles,
11 Statistics and Probability. SLO keys are the AF domain letter and a topic number of this bank.
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ (4 marks) / ERQ (8 marks): (slo, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("A-01", "easy", "If z = 3 - 4i, then |z| is:", ["5", "7", "1", "25"], "√(9 + 16)."),
("A-01", "easy", "The conjugate of 2 + 5i is:", ["2 - 5i", "-2 + 5i", "-2 - 5i", "5 + 2i"], "Change sign of imaginary part."),
("A-02", "medium", "i⁷ is equal to:", ["-i", "i", "1", "-1"], "i⁴ = 1, i³ = -i."),
("A-02", "medium", "(2 + 3i)(2 - 3i) equals:", ["13", "4 - 9i", "-5", "4 + 9i"], "4 + 9."),
("A-02", "medium", "The multiplicative inverse of i is:", ["-i", "i", "1", "-1"], "1/i = -i."),
("A-01", "medium", "The real part of (1 + i)² is:", ["0", "2", "1", "-2"], "(1 + i)² = 2i."),
], SRQ=[
("A-02", "medium", "Express (3 + 2i) ÷ (1 - i) in the form a + bi.", "Multiply by (1 + i)/(1 + i): (3 + 3i + 2i + 2i²) ÷ 2 = (1 + 5i) ÷ 2 = 1/2 + (5/2)i."),
("A-02", "medium", "If z₁ = 2 + 3i and z₂ = 1 - 2i, find z₁z₂ and z₁ + z̄₂.", "z₁z₂ = 2 - 4i + 3i - 6i² = 8 - i. z̄₂ = 1 + 2i, so z₁ + z̄₂ = 3 + 5i."),
("A-01", "easy", "Find the modulus and conjugate of z = -5 + 12i, and show that z·z̄ = |z|².", "|z| = √(25 + 144) = 13; z̄ = -5 - 12i; z·z̄ = 25 + 144 = 169 = 13²."),
("A-02", "medium", "Find the additive and multiplicative inverses of z = 4 - 3i.", "Additive inverse: -4 + 3i. Multiplicative inverse: 1/z = (4 + 3i)/25 = 4/25 + (3/25)i."),
("A-03", "medium", "Plot z₁ = 2 + i and z₂ = 1 + 3i on the Argand diagram and find z₁ + z₂ geometrically.", "Points (2, 1) and (1, 3); by the parallelogram rule the sum is (3, 4), i.e. 3 + 4i."),
], ERQ=[
("A-03", "hard", "Solve the simultaneous equations with complex coefficients: z + w = 3 + i and z - w = 1 + 3i.", "Adding: 2z = 4 + 4i → z = 2 + 2i. Subtracting: 2w = 2 - 2i → w = 1 - i. Check: (2 + 2i) + (1 - i) = 3 + i ✓."),
("A-03", "hard", "Solve: (1 + i)z + w = 3 + 2i and z - w = 1. Also find |z|.", "From the second, w = z - 1. Then (2 + i)z - 1 = 3 + 2i → z = (4 + 2i)/(2 + i) = 2. So z = 2, w = 1; |z| = 2."),
])

U[2] = dict(MCQ=[
("A-04", "easy", "The roots of x² - 5x + 6 = 0 are:", ["2 and 3", "-2 and -3", "1 and 6", "-1 and 6"], "(x - 2)(x - 3)."),
("A-04", "medium", "The discriminant of 2x² + 3x - 5 = 0 is:", ["49", "-31", "31", "1"], "9 + 40."),
("A-04", "medium", "If the discriminant is negative, the roots are:", ["Complex (imaginary)", "Real and equal", "Real and unequal", "Rational"], "b² - 4ac < 0."),
("A-04", "medium", "The sum of the roots of 3x² - 6x + 2 = 0 is:", ["2", "-2", "2/3", "6"], "-b/a."),
("A-04", "medium", "The product of the roots of x² + 7x - 8 = 0 is:", ["-8", "8", "7", "-7"], "c/a."),
("A-04", "medium", "The quadratic equation with roots 2 and -5 is:", ["x² + 3x - 10 = 0", "x² - 3x - 10 = 0", "x² + 3x + 10 = 0", "x² - 7x + 10 = 0"], "Sum -3, product -10."),
], SRQ=[
("A-04", "medium", "Square of two times a number equals the difference of four times the number and 1. Find the number.", "(2x)² = 4x - 1 → 4x² - 4x + 1 = 0 → (2x - 1)² = 0 → x = 1/2."),
("A-04", "medium", "Solve x² - 6x + 4 = 0 by completing the square.", "x² - 6x + 9 = 5 → (x - 3)² = 5 → x = 3 ± √5."),
("A-04", "medium", "Find k so that x² - kx + 9 = 0 has equal roots.", "Discriminant = k² - 36 = 0 → k = ±6."),
("A-04", "medium", "Solve the quadratic inequality x² - x - 6 < 0.", "(x - 3)(x + 2) < 0 → -2 < x < 3."),
("A-04", "medium", "If α and β are roots of x² - 4x + 1 = 0, find α² + β².", "α + β = 4, αβ = 1; α² + β² = 16 - 2 = 14."),
], ERQ=[
("A-04", "medium", "The area of a rectangular park is 1500 m² and its perimeter is 160 m. Find its length and width.", "l + w = 80, lw = 1500 → l² - 80l + 1500 = 0 → (l - 50)(l - 30) = 0 → length 50 m, width 30 m."),
("A-04", "hard", "Solve the system y = x² - 2x and y = x + 4 algebraically and verify.", "x² - 2x = x + 4 → x² - 3x - 4 = 0 → (x - 4)(x + 1) = 0 → (4, 8) and (-1, 3). Check: 16 - 8 = 8 ✓, 1 + 2 = 3 ✓."),
])

U[3] = dict(MCQ=[
("A-05", "easy", "The order of the matrix [[1, 2, 3], [4, 5, 6]] is:", ["2 × 3", "3 × 2", "2 × 2", "3 × 3"], "Rows × columns."),
("A-05", "medium", "The determinant of [[3, 2], [1, 4]] is:", ["10", "14", "5", "-10"], "12 - 2."),
("A-05", "medium", "A matrix whose determinant is zero is called:", ["Singular", "Non-singular", "Identity", "Diagonal"], "No inverse."),
("A-05", "medium", "If A = [[2, 0], [0, 2]], then 3A is:", ["[[6, 0], [0, 6]]", "[[5, 0], [0, 5]]", "[[6, 3], [3, 6]]", "[[2, 0], [0, 6]]"], "Multiply each element."),
("A-05", "medium", "The multiplicative identity of 2 × 2 matrices is:", ["[[1, 0], [0, 1]]", "[[0, 0], [0, 0]]", "[[1, 1], [1, 1]]", "[[0, 1], [1, 0]]"], "Identity matrix."),
], SRQ=[
("A-05", "medium", "If A = [[2, 1], [3, 4]] and B = [[1, -1], [0, 2]], find (a) A + B (b) AB.", "(a) [[3, 0], [3, 6]]. (b) [[2, 0], [3, 5]]."),
("A-05", "medium", "Find the inverse of A = [[4, 3], [3, 2]].", "|A| = 8 - 9 = -1; A⁻¹ = (1/-1)[[2, -3], [-3, 4]] = [[-2, 3], [3, -4]]."),
("A-05", "medium", "Solve by matrix inversion: 2x + y = 5, x - y = 1.", "A = [[2, 1], [1, -1]], |A| = -3, A⁻¹ = (1/3)[[1, 1], [1, -2]]; X = A⁻¹[5, 1] = [2, 1]: x = 2, y = 1."),
("A-05", "medium", "A shop sells pens at Rs. 20 and notebooks at Rs. 50. Ali buys 3 pens and 2 notebooks, Sara buys 5 pens and 1 notebook. Use matrices to find each total bill.", "[[3, 2], [5, 1]] × [20, 50] = [60 + 100, 100 + 50] = [160, 150]: Ali Rs. 160, Sara Rs. 150."),
], ERQ=[
("A-05", "hard", "Solve using Cramer's rule: 3x - 2y = 4, 5x + 3y = 13. Verify your answer.", "D = 9 + 10 = 19; Dx = 12 + 26 = 38; Dy = 39 - 20 = 19; x = 2, y = 1. Check: 6 - 2 = 4 ✓, 10 + 3 = 13 ✓."),
])

U[4] = dict(MCQ=[
("A-06", "medium", "If f(x) = 2x + 3, then f(-2) is:", ["-1", "1", "7", "-7"], "-4 + 3."),
("A-06", "medium", "If f(x) = x + 1 and g(x) = x², then (f ∘ g)(2) is:", ["5", "9", "4", "3"], "f(4) = 5."),
("A-06", "medium", "The inverse of f(x) = 3x - 6 is:", ["(x + 6)/3", "(x - 6)/3", "3x + 6", "x/3 - 6"], "Swap and solve."),
("A-06", "easy", "A function in which every element of the co-domain has a pre-image is:", ["Onto (surjective)", "Into", "Constant", "Identity only"], "Range = co-domain."),
("A-06", "medium", "The solution set of |x - 2| = 5 is:", ["{7, -3}", "{7, 3}", "{-7, 3}", "{3}"], "x - 2 = ±5."),
("A-06", "medium", "The graph of y = |x| is shaped like the letter:", ["V", "U", "S", "L"], "Two rays."),
], SRQ=[
("A-06", "medium", "If f(x) = 2x - 1 and g(x) = x² + 1, find (a) (f ∘ g)(x) (b) (g ∘ f)(x). Show that f ∘ g ≠ g ∘ f.", "(a) 2(x² + 1) - 1 = 2x² + 1. (b) (2x - 1)² + 1 = 4x² - 4x + 2. Different, so f ∘ g ≠ g ∘ f."),
("A-06", "medium", "For y = |x - 1|, construct a table of values for x = -2 to 4 and plot the graph.", "x: -2, -1, 0, 1, 2, 3, 4 → y: 3, 2, 1, 0, 1, 2, 3; V-shaped graph with vertex at (1, 0)."),
("A-06", "medium", "Solve the inequality |2x - 3| ≤ 5.", "-5 ≤ 2x - 3 ≤ 5 → -2 ≤ 2x ≤ 8 → -1 ≤ x ≤ 4."),
("A-06", "medium", "Find the solution set of |3x + 1| = 2x + 4.", "3x + 1 = 2x + 4 → x = 3; or 3x + 1 = -(2x + 4) → 5x = -5 → x = -1. Check: both give RHS ≥ 0 (10 and 2). Solution set {-1, 3}."),
("A-06", "medium", "Find f⁻¹(x) if f(x) = (2x + 1)/3 and verify f(f⁻¹(x)) = x.", "y = (2x + 1)/3 → x = (3y - 1)/2, so f⁻¹(x) = (3x - 1)/2. f(f⁻¹(x)) = (3x - 1 + 1)/3 = x ✓."),
], ERQ=[
("A-06", "medium", "Let f(x) = x + 2 and g(x) = 3x - 1. (a) Find f ∘ g and g ∘ f. (b) Find f⁻¹ and g⁻¹. (c) Verify (f ∘ g)⁻¹ = g⁻¹ ∘ f⁻¹ at x = 5.", "(a) f ∘ g = 3x + 1; g ∘ f = 3x + 5. (b) f⁻¹ = x - 2; g⁻¹ = (x + 1)/3. (c) (f ∘ g)⁻¹(x) = (x - 1)/3 → 4/3; g⁻¹(f⁻¹(5)) = g⁻¹(3) = 4/3 ✓."),
])

U[5] = dict(MCQ=[
("A-07", "medium", "(x² - 9)/(x + 3) simplifies to:", ["x - 3", "x + 3", "x² - 3", "1"], "Difference of squares."),
("A-07", "medium", "The solution of 2/x = 4/(x + 1) is:", ["1", "-1", "2", "1/2"], "2x + 2 = 4x."),
("A-07", "medium", "A rational expression is undefined when its:", ["Denominator is zero", "Numerator is zero", "Both are equal", "Denominator is one"], "Division by zero."),
("A-07", "medium", "Making r the subject of A = πr² gives:", ["r = √(A/π)", "r = A/π", "r = √(Aπ)", "r = A²/π"], "Square root."),
("A-07", "medium", "1/x + 1/(2x) equals:", ["3/(2x)", "2/(3x)", "1/(3x)", "2/x"], "Common denominator 2x."),
], SRQ=[
("A-07", "medium", "Two workers clean a warehouse: Saqib alone in 5 hours, Aqib alone in 7 hours. They work together for 2 hours, then Saqib leaves. How long does Aqib take to finish?", "In 2 h together: 2(1/5 + 1/7) = 24/35 done. Remaining 11/35 at 1/7 per hour: (11/35) × 7 = 11/5 h = 2 h 12 min."),
("A-07", "medium", "Solve the fractional equation 3/(x - 1) + 2/(x + 1) = 2.", "3(x + 1) + 2(x - 1) = 2(x² - 1) → 5x + 1 = 2x² - 2 → 2x² - 5x - 3 = 0 → (2x + 1)(x - 3) = 0 → x = 3 or x = -1/2."),
("A-07", "medium", "Simplify (x² - 4)/(x² + 5x + 6) ÷ (x - 2)/(x + 3).", "(x - 2)(x + 2)/((x + 2)(x + 3)) × (x + 3)/(x - 2) = 1 (x ≠ -3, -2, 2)."),
("A-07", "medium", "Make v the subject of the formula 1/f = 1/u + 1/v.", "1/v = 1/f - 1/u = (u - f)/(fu) → v = fu/(u - f)."),
("A-07", "medium", "Find the solution set of √(2x + 3) = x.", "2x + 3 = x² → x² - 2x - 3 = 0 → x = 3 or x = -1. x = -1 gives √1 = 1 ≠ -1 (rejected). Solution set {3}."),
], ERQ=[
("A-07", "hard", "A boat goes 24 km upstream and 24 km back downstream in 5 hours. If the speed of the stream is 2 km/h, find the speed of the boat in still water.", "24/(x - 2) + 24/(x + 2) = 5 → 48x = 5x² - 20 → 5x² - 48x - 20 = 0 → (5x + 2)(x - 10) = 0 → x = 10 km/h."),
])

U[6] = dict(MCQ=[
("A-08", "medium", "Which point satisfies the inequality 2x + y > 4?", ["(3, 1)", "(1, 1)", "(0, 2)", "(0, 0)"], "6 + 1 = 7 > 4."),
("A-08", "medium", "The graph of y = 2ˣ passes through:", ["(0, 1)", "(0, 0)", "(1, 0)", "(0, 2)"], "2⁰ = 1."),
("A-08", "medium", "y = 3 × 0.5ˣ represents:", ["Exponential decay", "Exponential growth", "A straight line", "A parabola opening downwards"], "Base less than 1."),
("A-08", "easy", "The boundary line of x + y ≤ 6 is drawn as a:", ["Solid line", "Dotted line", "Curve", "Circle"], "≤ includes the line."),
("A-08", "medium", "The graph of y = 1/x is called a:", ["Hyperbola", "Parabola", "Straight line", "Circle"], "Reciprocal function."),
], SRQ=[
("A-08", "medium", "Shade the solution region of x + y ≤ 5, x ≥ 0, y ≥ 0 and x - y ≥ -1.", "Draw x + y = 5 (solid), x - y = -1 (solid), axes; feasible region is the quadrilateral with corners (0, 0), (5, 0), (2, 3), (0, 1); shade it."),
("A-08", "medium", "Sketch and interpret the graph of y = 2ˣ for -2 ≤ x ≤ 3.", "Table: (-2, 0.25), (-1, 0.5), (0, 1), (1, 2), (2, 4), (3, 8). Curve always above x-axis, passes (0, 1), increases faster and faster (exponential growth); x-axis is an asymptote."),
("A-08", "medium", "Solve the inequality 3(x - 2) ≥ 2x + 1 and show it on a number line.", "3x - 6 ≥ 2x + 1 → x ≥ 7; solid dot at 7 with arrow to the right."),
("A-08", "medium", "A population of bacteria doubles every hour starting with 100. Write the function and find the population after 5 hours.", "P(t) = 100 × 2ᵗ; P(5) = 3200."),
], ERQ=[
("A-08", "hard", "Solve the system y = x² - 4 and y = x + 2 graphically. Draw both graphs for -3 ≤ x ≤ 4 and write the points of intersection.", "Parabola points (-3, 5), (-2, 0), (-1, -3), (0, -4), (1, -3), (2, 0), (3, 5), (4, 12); line through (-2, 0) and (0, 2). Intersections: (-2, 0) and (3, 5) (algebraically x² - x - 6 = 0)."),
("A-08", "hard", "Graph the inequalities x + 2y ≤ 8, 3x + y ≤ 9, x ≥ 0, y ≥ 0. Find the corner points of the solution region.", "Lines x + 2y = 8 (0, 4), (8, 0) and 3x + y = 9 (0, 9), (3, 0). Corners: (0, 0), (3, 0), (2, 3), (0, 4)."),
])

U[7] = dict(MCQ=[
("B-01", "easy", "The magnitude of the vector 3i + 4j is:", ["5", "7", "1", "25"], "√(9 + 16)."),
("B-01", "medium", "If A(1, 2) and B(4, 6), then the vector AB is:", ["3i + 4j", "5i + 8j", "-3i - 4j", "4i + 3j"], "B - A."),
("B-01", "medium", "If a = 2i - j and b = i + 3j, then a + b is:", ["3i + 2j", "i - 4j", "3i - 2j", "2i + 3j"], "Add components."),
("B-01", "medium", "Two vectors are parallel if one is a:", ["Scalar multiple of the other", "Unit vector", "Position vector", "Zero vector always"], "Same direction."),
("B-01", "medium", "The translation by vector 2i - 3j maps (1, 5) to:", ["(3, 2)", "(-1, 8)", "(3, 8)", "(2, -3)"], "Add components."),
], SRQ=[
("B-01", "medium", "Given A(2, 3) and B(6, 8), vector v = AB translates A to C(6, 8). Verify whether the same vector translates B to D(10, 13).", "v = (6 - 2, 8 - 3) = (4, 5). B + v = (10, 13) = D, so yes."),
("B-01", "medium", "Points A, B and C have position vectors a = i + 2j, b = 3i + 5j, c = 5i + 8j. Find AB and BC and determine whether A, B, C are collinear.", "AB = 2i + 3j, BC = 2i + 3j; BC = AB and they share B, so A, B, C are collinear."),
("B-01", "easy", "Find the unit vector in the direction of v = 6i - 8j.", "|v| = 10; unit vector = (6/10)i - (8/10)j = 0.6i - 0.8j."),
("B-01", "medium", "If a = 3i + 2j and b = -i + 4j, find 2a - b and its magnitude.", "2a - b = 7i + 0j = 7i; magnitude 7."),
], ERQ=[
("B-01", "hard", "A drone moving at 150 m/s at 30° above the horizontal (eastward) releases a package while a wind blows from the east at 40 m/s. (a) Write both velocities in component form. (b) Find the resultant velocity and its magnitude.", "(a) Drone: 150cos30° i + 150sin30° j = 129.9i + 75j; wind from east: -40i. (b) Resultant 89.9i + 75j; magnitude √(89.9² + 75²) ≈ 117.1 m/s at about 39.8° above horizontal."),
("B-01", "medium", "ABCD has A(1, 1), B(5, 2), C(6, 5), D(2, 4). Using vectors, show that ABCD is a parallelogram and find the lengths of its sides.", "AB = 4i + j, DC = 4i + j (equal); AD = i + 3j, BC = i + 3j (equal): parallelogram. |AB| = √17, |AD| = √10."),
])

U[8] = dict(MCQ=[
("B-02", "medium", "sin 150° is equal to:", ["1/2", "-1/2", "√3/2", "-√3/2"], "sin(180° - 30°)."),
("B-02", "medium", "In the sine rule, a/sin A equals:", ["b/sin B", "b/cos B", "sin B/b", "c/cos C"], "Law of sines."),
("B-02", "medium", "The angle of elevation of the top of a 20 m pole from a point 20 m away is:", ["45°", "30°", "60°", "90°"], "tan θ = 1."),
("B-02", "medium", "cos 120° is equal to:", ["-1/2", "1/2", "√3/2", "-√3/2"], "Second quadrant."),
("B-02", "medium", "The cosine rule for side c is:", ["c² = a² + b² - 2ab cos C", "c² = a² + b² + 2ab cos C", "c = a cos B + b", "c² = a² - b²"], "Law of cosines."),
], SRQ=[
("B-02", "medium", "A balloon is floating 60 m above the ground. From two points on the ground on opposite sides of the balloon, the angles of elevation are 60° and 45°. Find the distance between the two points.", "Distances from the point below the balloon: 60/tan60° = 20√3 ≈ 34.64 m and 60/tan45° = 60 m. Distance between points ≈ 94.64 m."),
("B-02", "medium", "In triangle ABC, a = 8 cm, B = 45°, C = 75°. Find b using the sine rule.", "A = 60°; b = a sin B / sin A = 8 × 0.7071 / 0.8660 ≈ 6.53 cm."),
("B-02", "medium", "Find the third side of a triangle with sides 5 cm and 7 cm and included angle 60°.", "c² = 25 + 49 - 2(5)(7)(1/2) = 39 → c = √39 ≈ 6.24 cm."),
("B-02", "medium", "From the top of a 50 m building, the angle of depression of a car is 30°. How far is the car from the building?", "tan 30° = 50/d → d = 50√3 ≈ 86.6 m."),
], ERQ=[
("B-02", "hard", "Two ships leave a port at the same time. One sails 12 km due north and the other 9 km due east. (a) Find the distance between them. (b) Find the bearing of the second ship from the first. (c) Find the angle at the port between their lines of sight if the first ship then moves 4 km further north.", "(a) √(12² + 9²) = 15 km. (b) From the first ship the second is 9 km east and 12 km south: angle south-of-east tan⁻¹(12/9) ≈ 53.1°, bearing = 90° + 53.1° = 143.1°. (c) The angle at the port is still 90° (north and east directions)."),
])

U[9] = dict(MCQ=[
("B-03", "medium", "The angle in a semicircle is:", ["90°", "180°", "60°", "45°"], "Thales' theorem."),
("B-03", "medium", "Opposite angles of a cyclic quadrilateral are:", ["Supplementary", "Equal", "Complementary", "Right angles"], "Sum 180°."),
("B-03", "medium", "A tangent to a circle is perpendicular to the:", ["Radius at the point of contact", "Diameter at any point", "Chord", "Arc"], "Tangent-radius."),
("B-03", "medium", "The perpendicular from the centre to a chord:", ["Bisects the chord", "Is equal to the chord", "Is a tangent", "Doubles the chord"], "Chord property."),
("B-03", "medium", "Two tangents drawn from an external point to a circle are:", ["Equal in length", "Perpendicular", "Parallel", "Unequal"], "Tangent property."),
("B-03", "medium", "The angle subtended by an arc at the centre is ___ the angle it subtends at the circumference.", ["Double", "Half", "Equal to", "Three times"], "Central angle."),
], SRQ=[
("B-03", "medium", "Two congruent chords of a circle of radius 10 cm are each 12 cm long. Find their distance from the centre.", "Half chord = 6; d = √(10² - 6²) = 8 cm (both equidistant)."),
("B-03", "medium", "ABCD is a cyclic quadrilateral with ∠A = 75° and ∠B = 110°. Find ∠C and ∠D.", "∠C = 180° - 75° = 105°; ∠D = 180° - 110° = 70°."),
("B-03", "medium", "A tangent from point P touches a circle of radius 5 cm at T. If OP = 13 cm, find PT.", "OT ⊥ PT; PT = √(13² - 5²) = 12 cm."),
("B-03", "medium", "An arc subtends 80° at the centre. Find the angle it subtends at any point on the remaining part of the circle.", "Inscribed angle = 80° ÷ 2 = 40°."),
("B-03", "medium", "Prove that the perpendicular from the centre of a circle to a chord bisects the chord.", "Let OM ⊥ AB. In right triangles OMA and OMB: OA = OB (radii), OM common, ∠OMA = ∠OMB = 90°; by RHS they are congruent, so AM = BM."),
], ERQ=[
("B-03", "medium", "Prove that the opposite angles of a cyclic quadrilateral are supplementary.", "Join O to B and D. Angle at centre is twice the angle at circumference: arc BCD gives ∠BOD (reflex side) = 2∠A and arc BAD gives ∠BOD = 2∠C; together 2∠A + 2∠C = 360° → ∠A + ∠C = 180°; similarly ∠B + ∠D = 180°."),
("B-03", "hard", "Prove that the tangents drawn from an external point to a circle are equal in length. Find the length of each tangent from a point 10 cm from the centre of a circle of radius 6 cm.", "OA ⊥ PA, OB ⊥ PB, OA = OB, OP common: ΔOAP ≅ ΔOBP (RHS) → PA = PB. Length = √(100 - 36) = 8 cm."),
])

U[10] = dict(MCQ=[
("B-04", "easy", "To locate the centre of a circle, we draw the perpendicular bisectors of:", ["Two chords", "Two tangents", "One radius", "The diameter only"], "Intersect at centre."),
("B-04", "medium", "The number of tangents that can be drawn from a point outside a circle is:", ["2", "1", "0", "Infinite"], "Two tangents."),
("B-04", "medium", "A circle passing through three non-collinear points has its centre at the intersection of the:", ["Perpendicular bisectors of the joining segments", "Angle bisectors", "Medians", "Altitudes"], "Circumcentre."),
("B-04", "medium", "To draw a tangent from an external point P to a circle with centre O, we first draw a circle on:", ["OP as diameter", "OP as radius", "A tangent line", "The chord"], "Angle in semicircle."),
], SRQ=[
("B-04", "medium", "Draw a tangent to a circle of radius 3 cm from a point 7 cm from its centre. Write the steps.", "Draw circle centre O, radius 3 cm; mark P with OP = 7 cm; bisect OP at M; with centre M radius MO draw an arc cutting the circle at T and T'; join PT and PT' (tangents). Length ≈ √(49 - 9) = 6.3 cm."),
("B-04", "medium", "Describe the steps to locate the centre of a given circle.", "Draw two non-parallel chords AB and CD; draw the perpendicular bisector of each; they meet at the centre O."),
("B-04", "medium", "Draw a circle passing through three points A, B, C with AB = 5 cm, BC = 6 cm, AC = 4 cm (steps).", "Construct triangle ABC; draw perpendicular bisectors of AB and BC; they meet at O; with centre O and radius OA draw the circle through A, B, C."),
], ERQ=[
("B-04", "medium", "Draw two tangents to a circle of radius 3 cm meeting each other at an angle of 60°. Write the steps of construction.", "Draw circle centre O, radius 3 cm. The angle between radii at the points of contact = 180° - 60° = 120°. Draw radii OA and OB with ∠AOB = 120°; draw perpendiculars to OA at A and to OB at B; they meet at P with ∠APB = 60°."),
("B-04", "medium", "Draw a circle of radius 2.5 cm. Draw tangents to it from a point P 6 cm from the centre. Measure the tangents and verify by calculation.", "Construction as by the OP-diameter method; tangent length = √(36 - 6.25) = √29.75 ≈ 5.45 cm; measured lengths are equal and about 5.5 cm."),
])

U[11] = dict(MCQ=[
("C-01", "easy", "The probability of an impossible event is:", ["0", "1", "1/2", "-1"], "Cannot happen."),
("C-01", "medium", "A die is rolled. The probability of getting a number greater than 4 is:", ["1/3", "1/2", "2/3", "1/6"], "5 or 6."),
("C-02", "medium", "A cumulative frequency polygon is also called an:", ["Ogive", "Histogram", "Pie chart", "Bar graph"], "Running total graph."),
("C-01", "medium", "A card is drawn from a pack of 52. The probability that it is a king is:", ["1/13", "1/52", "1/4", "4/13"], "4 kings."),
("C-01", "medium", "If P(A) = 0.35, then P(not A) is:", ["0.65", "0.35", "1.35", "0"], "Complement."),
("C-02", "medium", "In a cumulative frequency table, the last cumulative frequency equals the:", ["Total frequency", "Largest class", "Mean", "Mode"], "Running total."),
], SRQ=[
("C-01", "medium", "Two cards are drawn one after the other without replacement from a pack of 52. Find the probability that the first is the ace of spades and the second is a heart.", "P = (1/52) × (13/51) = 13/2652 = 1/204."),
("C-01", "medium", "A bag has 5 red and 3 blue balls. Two balls are drawn without replacement. Find the probability that both are red.", "(5/8) × (4/7) = 20/56 = 5/14."),
("C-02", "medium", "Construct a cumulative frequency table for marks 0-10: 4, 10-20: 7, 20-30: 10, 30-40: 6, 40-50: 3.", "Cumulative frequencies: 4, 11, 21, 27, 30 (upper boundaries 10, 20, 30, 40, 50)."),
("C-01", "easy", "Two coins are tossed. Write the sample space and find the probability of getting at least one head.", "S = {HH, HT, TH, TT}; at least one head: 3 outcomes; P = 3/4."),
], ERQ=[
("C-02", "medium", "The marks of 50 students are: 0-10: 5, 10-20: 8, 20-30: 12, 30-40: 10, 40-50: 9, 50-60: 6. (a) Construct a cumulative frequency table. (b) Draw a cumulative frequency polygon (ogive). (c) Estimate the median.", "(a) CF: 5, 13, 25, 35, 44, 50. (b) Plot (10, 5), (20, 13), (30, 25), (40, 35), (50, 44), (60, 50), starting at (0, 0). (c) Median at CF 25 → about 30 marks."),
("C-01", "medium", "A die is rolled and a coin is tossed. (a) List the sample space. (b) Find P(even number and head). (c) Find P(number > 4 or tail).", "(a) 12 outcomes: 1H ... 6H, 1T ... 6T. (b) 3/12 = 1/4. (c) Tails 6 + (5H, 6H) 2 = 8/12 = 2/3."),
])
