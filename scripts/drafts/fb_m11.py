"""Federal Board Mathematics 11 (HSSC-I, NCP 2022-23, 50% MCQ pattern 2026), FBISE Assessment Framework topics.
Domain A: 1 Complex Numbers, 2 Matrices and Determinants, 3 Sequences and Series, 4 Mathematical Induction and Binomial
Theorem, 5 Division of Polynomials. Domain B: 6 Vectors in Space, 7 Fundamental Law of Trigonometry, 8 Trigonometric Functions.
Domain C: 9 Permutation and Combination.
MCQ (straight) / MCQS (situation-based): (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans).
Worked answers are checked by scripts/check_fb_m11.py."""

U = {}

U[1] = dict(MCQ=[
("A-01", "easy", "i⁷ equals:", ["−i", "i", "1", "−1"], "i⁴ = 1, i³ = −i."),
("A-02", "easy", "The conjugate of 3 − 4i is:", ["3 + 4i", "−3 + 4i", "−3 − 4i", "4 − 3i"], "Change sign of imaginary part."),
("A-02", "easy", "The modulus of 3 + 4i is:", ["5", "7", "1", "25"], "√(9 + 16)."),
("A-03", "medium", "(1 + i)² equals:", ["2i", "2", "0", "1 + 2i"], "1 + 2i + i²."),
("A-03", "medium", "1/i equals:", ["−i", "i", "1", "−1"], "Multiply by i/i."),
("A-02", "medium", "The argument of 1 + i is:", ["π/4", "π/2", "π/3", "0"], "tan⁻¹(1)."),
], MCQS=[
("A-04", "medium", "Consider the equation z² + 4 = 0. Its roots are:", ["±2i", "±2", "±4i", "2 ± i"], "z² = −4."),
("A-04", "medium", "For z² + 4 = 0, the sum of the roots is:", ["0", "4", "−4", "4i"], "2i + (−2i)."),
("A-04", "medium", "For z² + 4 = 0, the product of the roots is:", ["4", "−4", "0", "2i"], "(2i)(−2i)."),
("A-04", "medium", "The modulus of each root of z² + 4 = 0 is:", ["2", "4", "√2", "1"], "|2i|."),
("A-04", "medium", "The roots of z² − 2z + 5 = 0 are:", ["1 ± 2i", "−1 ± 2i", "2 ± i", "1 ± i"], "Quadratic formula."),
], SRQ=[
("A-03", "medium", "Find real x and y if (x + iy)(2 − 3i) = 4 + i.", "x + iy = (4 + i)/(2 − 3i) = (4 + i)(2 + 3i)/13 = (5 + 14i)/13, so x = 5/13, y = 14/13."),
("A-03", "medium", "Find the square roots of 5 + 12i.", "Let (a + bi)² = 5 + 12i: a² − b² = 5, 2ab = 12 ⇒ a = 3, b = 2. Square roots ±(3 + 2i)."),
("A-02", "easy", "If z = 2 + 3i, show that z·z̄ = |z|².", "z·z̄ = (2 + 3i)(2 − 3i) = 4 + 9 = 13 and |z|² = 2² + 3² = 13."),
], ERQ=[])

U[2] = dict(MCQ=[
("A-06", "easy", "The determinant of [[2, 3], [1, 4]] is:", ["5", "11", "−5", "8"], "8 − 3."),
("A-06", "easy", "A square matrix whose determinant is zero is called:", ["Singular", "Non-singular", "Identity", "Symmetric"], "No inverse."),
("A-05", "easy", "If A is 2 × 3 and B is 3 × 4, the order of AB is:", ["2 × 4", "3 × 3", "4 × 2", "Not defined"], "Rows of A × columns of B."),
("A-05", "medium", "(AB)ᵗ equals:", ["BᵗAᵗ", "AᵗBᵗ", "AB", "BA"], "Reversal law."),
("A-07", "medium", "The inverse of [[2, 1], [5, 3]] is:", ["[[3, −1], [−5, 2]]", "[[3, 1], [5, 2]]", "[[−3, 1], [5, −2]]", "[[2, −1], [−5, 3]]"], "det = 1."),
("A-08", "medium", "A homogeneous system AX = 0 has a non-trivial solution when:", ["|A| = 0", "|A| ≠ 0", "A is identity", "A is diagonal"], "Singular."),
], MCQS=[
("A-05", "medium", "A shop sells two items over two days. Sales matrix S = [[2, 3], [4, 1]] (rows: days, columns: items) and price matrix P = [[50], [20]] (rupees). Day 1 revenue is:", ["Rs 160", "Rs 220", "Rs 380", "Rs 100"], "2(50) + 3(20)."),
("A-05", "medium", "For the shop with S = [[2, 3], [4, 1]] and P = [[50], [20]], day 2 revenue is:", ["Rs 220", "Rs 160", "Rs 230", "Rs 120"], "4(50) + 1(20)."),
("A-05", "medium", "For the same shop, the total revenue over both days is:", ["Rs 380", "Rs 340", "Rs 400", "Rs 220"], "160 + 220."),
("A-06", "medium", "The determinant of the sales matrix S = [[2, 3], [4, 1]] is:", ["−10", "10", "14", "−14"], "2 − 12."),
("A-05", "medium", "The transpose of S = [[2, 3], [4, 1]] is:", ["[[2, 4], [3, 1]]", "[[1, 3], [4, 2]]", "[[2, 3], [4, 1]]", "[[3, 2], [1, 4]]"], "Rows become columns."),
], SRQ=[
("A-07", "hard", "Find A⁻¹ using row operations, where A = [[1, 2, 1], [0, 1, 3], [3, 7, 7]].", "|A| = 1. Reducing [A | I] gives A⁻¹ = [[−14, −7, 5], [9, 4, −3], [−3, −1, 1]]."),
("A-08", "medium", "Solve by Cramer's rule: 2x + y = 5, x − y = 1.", "D = −3, Dₓ = −6, D_y = −3 ⇒ x = 2, y = 1."),
("A-06", "medium", "Without expanding, show that the determinant [[1, a, b + c], [1, b, c + a], [1, c, a + b]] = 0.", "Add column 2 to column 3: column 3 becomes a + b + c in every row, a multiple of column 1, so the determinant is 0."),
], ERQ=[
("A-08", "hard", "For the system 3x + y − βz = 0, 4x − 2y − 3z = 0, 2x + 4y + βz = 0, find β so that the system has a non-trivial solution, and solve it.", "Determinant = 30 − 30β = 0 ⇒ β = 1. With β = 1: z = 3x + y and 4x − 2y − 3z = 0 give y = −x, z = 2x. Solution x = t, y = −t, z = 2t."),
("A-08", "medium", "Solve the system x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 by the matrix inverse method.", "|A| = 7 (non-singular); X = A⁻¹B gives x = 1, y = 2, z = 3 (check: 1 + 2 + 3 = 6; 2 − 2 + 3 = 3; 1 + 4 − 3 = 2)."),
])

U[3] = dict(MCQ=[
("A-09", "easy", "The nth term of the A.P. 3, 7, 11, ... is:", ["4n − 1", "3n + 4", "4n + 3", "n + 3"], "a + (n − 1)d."),
("A-10", "easy", "The sum of the first 10 natural numbers is:", ["55", "45", "50", "100"], "n(n + 1)/2."),
("A-12", "easy", "The geometric mean of 4 and 9 is:", ["6", "6.5", "13", "36"], "√36."),
("A-13", "medium", "The sum to infinity of 1 + ½ + ¼ + ... is:", ["2", "1", "∞", "1.5"], "a/(1 − r)."),
("A-14", "easy", "A sequence is a harmonic progression if the reciprocals of its terms form a(n):", ["A.P.", "G.P.", "Constant sequence", "Fibonacci sequence"], "Definition."),
("A-11", "medium", "The 10th term of the G.P. 2, 4, 8, ... is:", ["1024", "512", "2048", "20"], "2 × 2⁹."),
("A-10", "easy", "The arithmetic mean of 6 and 14 is:", ["10", "8", "20", "84"], "(6 + 14)/2."),
], MCQS=[
("A-10", "medium", "Ali saves Rs 100 in the first week and Rs 20 more each week than the week before. His savings in the 10th week are:", ["Rs 280", "Rs 300", "Rs 200", "Rs 260"], "100 + 9 × 20."),
("A-10", "medium", "With the same plan (Rs 100, increasing Rs 20 a week), Ali's total savings in 10 weeks are:", ["Rs 1900", "Rs 2800", "Rs 1000", "Rs 1800"], "(10/2)(200 + 180)."),
("A-10", "medium", "In which week will Ali (starting Rs 100, +Rs 20 weekly) save exactly Rs 400?", ["16th", "15th", "20th", "14th"], "100 + 20(n − 1) = 400."),
("A-09", "easy", "Ali's weekly savings 100, 120, 140, ... form a(n):", ["Arithmetic progression", "Geometric progression", "Harmonic progression", "Constant sequence"], "Common difference 20."),
("A-11", "medium", "Sara instead doubles her savings each week, starting with Rs 10. In the 6th week she saves:", ["Rs 320", "Rs 640", "Rs 60", "Rs 160"], "10 × 2⁵."),
], SRQ=[
("A-14", "medium", "The 2nd term of an H.P. is 1/5 and the 5th term is 1/11. Find its 12th term.", "Reciprocals form an A.P.: a + d = 5, a + 4d = 11 ⇒ d = 2, a = 3. 12th A.P. term = 3 + 11(2) = 25, so the 12th H.P. term is 1/25."),
("A-10", "medium", "In an A.P., Sₙ = 3n + tn². If S₄ = 28, find t, the first term and the common difference.", "12 + 16t = 28 ⇒ t = 1. a = S₁ = 4; S₂ = 10 ⇒ a₂ = 6 ⇒ d = 2."),
("A-12", "easy", "Insert three arithmetic means between 2 and 18.", "18 = 2 + 4d ⇒ d = 4: the means are 6, 10, 14."),
], ERQ=[
("A-13", "hard", "For the series 1 + 4/5 + 7/5² + 10/5³ + ...: (i) write its nth term (ii) find its sum to infinity.", "(i) Numerators form an A.P. (1, 4, 7, ...) and denominators a G.P., so Tₙ = (3n − 2)/5ⁿ⁻¹. (ii) S = 1 + 4/5 + 7/25 + ...; S/5 = 1/5 + 4/25 + ...; S − S/5 = 1 + 3(1/5 + 1/25 + ...) = 1 + 3/4 = 7/4 ⇒ (4/5)S = 7/4 ⇒ S = 35/16."),
("A-11", "medium", "Three numbers in G.P. have sum 26 and product 216. Find them.", "Take a/r, a, ar: a³ = 216 ⇒ a = 6. 6/r + 6 + 6r = 26 ⇒ 6r² − 20r + 6 = 0 ⇒ r = 3 or 1/3. The numbers are 2, 6, 18."),
])

U[4] = dict(MCQ=[
("A-16", "easy", "The number of terms in the expansion of (a + b)⁸ is:", ["9", "8", "7", "16"], "n + 1."),
("A-17", "medium", "The middle term of (x + y)⁶ is:", ["20x³y³", "15x²y⁴", "6x⁵y", "20x²y⁴"], "T₄ = ⁶C₃x³y³."),
("A-17", "medium", "The sum of the binomial coefficients of (1 + x)⁵ is:", ["32", "25", "10", "16"], "2⁵."),
("A-16", "easy", "The general term of (a + b)ⁿ is:", ["ⁿCᵣ aⁿ⁻ʳ bʳ", "ⁿPᵣ aⁿ⁻ʳ bʳ", "ⁿCᵣ aʳ bʳ", "n! aⁿ bⁿ"], "Tᵣ₊₁."),
("A-15", "easy", "The first step of mathematical induction is to:", ["Verify the statement for n = 1", "Assume it for all n", "Prove it for n = 0 only", "Check a large n"], "Base case."),
("A-17", "medium", "The coefficient of x² in (1 + x)⁵ is:", ["10", "5", "20", "1"], "⁵C₂."),
("A-18", "medium", "For small x, (1 + x)ⁿ is approximately:", ["1 + nx", "1 + x", "nx", "1 − nx"], "First two terms."),
], SRQ=[
("A-15", "medium", "Prove by mathematical induction that 1 + 2 + 3 + ... + n = n(n + 1)/2.", "n = 1: 1 = 1(2)/2. Assume true for n = k. Then 1 + ... + k + (k + 1) = k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2, true for k + 1. Hence true for all n."),
("A-17", "medium", "Find the term independent of x in (x + 1/x)⁶.", "Tᵣ₊₁ = ⁶Cᵣ x⁶⁻²ʳ; 6 − 2r = 0 ⇒ r = 3; term = ⁶C₃ = 20."),
], ERQ=[
("A-17", "medium", "Expand (3 + x)⁵ by the Binomial Theorem and use it with x = 0.1 to evaluate (3.1)⁵ without a calculator.", "(3 + x)⁵ = 243 + 405x + 270x² + 90x³ + 15x⁴ + x⁵. With x = 0.1: 243 + 40.5 + 2.7 + 0.09 + 0.0015 + 0.00001 = 286.29151."),
("A-15", "medium", "Prove by mathematical induction that (a) 1 + 3 + 5 + ... + (2n − 1) = n² (b) 5ⁿ − 1 is divisible by 4 for all natural numbers n.", "(a) n = 1: 1 = 1². If true for k, adding 2k + 1 gives k² + 2k + 1 = (k + 1)². (b) n = 1: 4. If 5ᵏ − 1 = 4m, then 5ᵏ⁺¹ − 1 = 5(5ᵏ − 1) + 4 = 4(5m + 1), divisible by 4."),
])

U[5] = dict(MCQ=[
("A-20", "easy", "The remainder when x³ − 2x + 1 is divided by x − 1 is:", ["0", "1", "2", "−1"], "f(1) = 0."),
("A-20", "easy", "By the Remainder Theorem, when f(x) is divided by x − a, the remainder is:", ["f(a)", "f(−a)", "a", "0"], "Statement."),
("A-21", "easy", "If f(2) = 0, then a factor of f(x) is:", ["x − 2", "x + 2", "2x", "x² − 2"], "Factor Theorem."),
("A-20", "medium", "The remainder when x² + 3x + 5 is divided by x + 1 is:", ["3", "9", "1", "5"], "f(−1) = 1 − 3 + 5."),
("A-19", "easy", "Synthetic division is used when the divisor is of the form:", ["x − a", "x² + a", "ax² + bx", "Any polynomial"], "Linear, monic."),
("A-19", "medium", "When a polynomial of degree 4 is divided by a polynomial of degree 1, the quotient has degree:", ["3", "4", "5", "1"], "4 − 1."),
], SRQ=[
("A-19", "hard", "Divide 3x⁴ − 2x³ + 4x² − x + 5 by x² − x + 1.", "Quotient 3x² + x + 2, remainder 0·x + 3 = 3. (Check: (x² − x + 1)(3x² + x + 2) + 3 = 3x⁴ − 2x³ + 4x² − x + 5.)"),
("A-19", "medium", "Use synthetic division to divide x³ − 7x + 6 by x − 2.", "Coefficients 1, 0, −7, 6 with 2: 1, 2, −3, remainder 0. Quotient x² + 2x − 3."),
], ERQ=[
("A-21", "medium", "For Q(x) = x³ − 6x² + 11x − 6, use the Factor Theorem to find a linear factor, divide Q(x) by it and factorise completely.", "Q(1) = 1 − 6 + 11 − 6 = 0, so x − 1 is a factor. Dividing: x² − 5x + 6 = (x − 2)(x − 3). Q(x) = (x − 1)(x − 2)(x − 3)."),
("A-21", "medium", "Find k if x + 2 is a factor of x³ + kx² − x + 6. Then factorise the polynomial as far as possible.", "f(−2) = −8 + 4k + 2 + 6 = 4k = 0 ⇒ k = 0. x³ − x + 6 = (x + 2)(x² − 2x + 3); the quadratic has no real factors (discriminant −8)."),
])

U[6] = dict(MCQ=[
("B-01", "easy", "The magnitude of 2i − j + 2k is:", ["3", "5", "9", "√5"], "√(4 + 1 + 4)."),
("B-02", "easy", "i · j equals:", ["0", "1", "k", "−1"], "Perpendicular."),
("B-03", "easy", "i × j equals:", ["k", "−k", "0", "1"], "Right-hand rule."),
("B-01", "medium", "The unit vector along 3i + 4k is:", ["(3i + 4k)/5", "(3i + 4k)/7", "3i + 4k", "(3i + 4k)/25"], "Divide by magnitude."),
("B-02", "easy", "Two non-zero vectors are perpendicular if their:", ["Dot product is zero", "Cross product is zero", "Magnitudes are equal", "Sum is zero"], "cos 90° = 0."),
("B-04", "medium", "The scalar triple product i · (j × k) equals:", ["1", "0", "−1", "k"], "j × k = i."),
("B-04", "medium", "The volume of a parallelepiped with edges a, b, c is:", ["|a · (b × c)|", "|a × b|", "a · b", "|a| + |b| + |c|"], "Triple product."),
("B-01", "medium", "The direction cosines l, m, n of a vector satisfy:", ["l² + m² + n² = 1", "l + m + n = 1", "lmn = 1", "l² + m² + n² = 0"], "Unit vector."),
("B-03", "medium", "The area of a parallelogram with adjacent sides a and b is:", ["|a × b|", "a · b", "|a||b|", "½|a × b|"], "Cross product."),
], MCQS=[
("B-01", "medium", "A drone hovers at position vector 2i + 3j + 6k metres from its base. Its distance from the base is:", ["7 m", "11 m", "√13 m", "49 m"], "√(4 + 9 + 36)."),
("B-01", "medium", "A drone moves from A(2i + 3j + 6k) to B(5i + 7j + 6k). Its displacement vector is:", ["3i + 4j", "7i + 10j + 12k", "−3i − 4j", "3i + 4j + 6k"], "B − A."),
("B-01", "medium", "The distance flown by the drone from A(2, 3, 6) to B(5, 7, 6) is:", ["5 m", "7 m", "25 m", "12 m"], "|3i + 4j|."),
("B-02", "medium", "The drone's displacement 3i + 4j and the wind 4i − 3j are:", ["Perpendicular", "Parallel", "Equal", "Opposite"], "Dot product 0."),
("B-01", "medium", "The unit vector in the drone's direction of travel 3i + 4j is:", ["0.6i + 0.8j", "3i + 4j", "0.75i + j", "0.8i + 0.6j"], "Divide by 5."),
], SRQ=[
("B-04", "hard", "The vectors u = pi + j + k, v = i + qj + k and w = i + j + rk (p, q, r ≠ 1) are coplanar. Prove that 1/(1 − p) + 1/(1 − q) + 1/(1 − r) = 1.", "Coplanar ⇒ det[[p, 1, 1], [1, q, 1], [1, 1, r]] = 0. Subtract row 1 from rows 2 and 3 and divide by (1 − p)(1 − q)(1 − r): p/(1 − p) + 1/(1 − q) + 1/(1 − r) = 0, i.e. 1/(1 − p) − 1 + 1/(1 − q) + 1/(1 − r) = 0, giving the result."),
("B-02", "medium", "Resolve a = 3i + 7j + 2k into components parallel and perpendicular to b = 5i + j + 8k.", "a·b = 38, |b|² = 90. Parallel: (38/90)b = (19/45)(5i + j + 8k). Perpendicular: a − (19/45)(5i + j + 8k) = (40i + 296j − 62k)/45."),
("B-02", "medium", "Find the angle between 2i + j − k and i − j + 2k.", "Dot product = 2 − 1 − 2 = −1; magnitudes √6 and √6; cos θ = −1/6 ⇒ θ ≈ 99.6°."),
], ERQ=[
("B-04", "hard", "For a = 3i − j + 5k, b = 4i + 3j − 2k and c = 2i + 5j + k, verify that a · (b × c) = b · (c × a) = c · (a × b).", "b × c = 13i − 8j + 14k; a · (b × c) = 39 + 8 + 70 = 117. c × a = 26i − 7j − 17k; b · (c × a) = 104 − 21 + 34 = 117. a × b = −13i + 26j + 13k; c · (a × b) = −26 + 130 + 13 = 117. All equal 117."),
("B-03", "medium", "(a) Find the area of the triangle with vertices A(1, 1, 1), B(2, 3, 4) and C(4, 3, 2). (b) Find the work done by F = 2i + 3j + k moving a particle from (1, 0, 0) to (3, 2, 1).", "(a) AB = i + 2j + 3k, AC = 3i + 2j + k; AB × AC = −4i + 8j − 4k, magnitude √96 = 4√6; area = 2√6 ≈ 4.90. (b) d = 2i + 2j + k; W = F · d = 4 + 6 + 1 = 11 units."),
])

U[7] = dict(MCQ=[
("B-05", "easy", "cos(α − β) equals:", ["cos α cos β + sin α sin β", "cos α cos β − sin α sin β", "sin α cos β − cos α sin β", "cos α − cos β"], "Fundamental law."),
("B-06", "easy", "sin 2θ equals:", ["2 sin θ cos θ", "sin²θ − cos²θ", "2 sin θ", "1 − 2 sin²θ"], "Double angle."),
("B-06", "easy", "cos 2θ equals:", ["1 − 2 sin²θ", "2 sin θ cos θ", "1 + 2 sin²θ", "2 cos θ"], "Double angle."),
("B-05", "medium", "sin 75° equals:", ["(√6 + √2)/4", "(√6 − √2)/4", "√3/2", "(√3 + 1)/2"], "sin(45° + 30°)."),
("B-05", "medium", "tan(45° + θ) equals:", ["(1 + tan θ)/(1 − tan θ)", "(1 − tan θ)/(1 + tan θ)", "1 + tan θ", "tan θ"], "tan 45° = 1."),
("B-07", "medium", "2 sin A cos B equals:", ["sin(A + B) + sin(A − B)", "cos(A + B) + cos(A − B)", "sin(A + B) − sin(A − B)", "cos(A − B) − cos(A + B)"], "Product to sum."),
("B-05", "medium", "cos 15° equals:", ["(√6 + √2)/4", "(√6 − √2)/4", "(√3 − 1)/2", "1/2"], "cos(45° − 30°)."),
("B-06", "medium", "sin 3θ equals:", ["3 sin θ − 4 sin³θ", "4 sin³θ − 3 sin θ", "3 sin θ", "sin θ (3 − sin²θ)"], "Triple angle."),
("B-06", "medium", "tan 2θ equals:", ["2 tan θ/(1 − tan²θ)", "2 tan θ/(1 + tan²θ)", "tan²θ", "(1 − tan²θ)/2 tan θ"], "Double angle."),
], SRQ=[
("B-07", "medium", "Given y = 2 cos 5x cos x + 2 sin 3x sin x, (i) write y as a sum or difference of cosines (ii) find y when x = 15°.", "2 cos 5x cos x = cos 6x + cos 4x; 2 sin 3x sin x = cos 2x − cos 4x. y = cos 6x + cos 2x. At 15°: cos 90° + cos 30° = √3/2."),
("B-05", "medium", "Prove that sin(α + β) sin(α − β) = sin²α − sin²β.", "LHS = (sin α cos β)² − (cos α sin β)² = sin²α(1 − sin²β) − (1 − sin²α) sin²β = sin²α − sin²β."),
("B-07", "easy", "Express sin 3x cos x as a sum of sines.", "sin 3x cos x = ½[sin 4x + sin 2x]."),
], ERQ=[
("B-07", "hard", "Show that cos 5θ + 2 cos 3θ + cos θ = 4 cos²θ cos 3θ, and verify it for θ = 20°.", "cos 5θ + cos θ = 2 cos 3θ cos 2θ; adding 2 cos 3θ: 2 cos 3θ(cos 2θ + 1) = 2 cos 3θ(2 cos²θ) = 4 cos²θ cos 3θ. θ = 20°: LHS = cos 100° + 2 cos 60° + cos 20° ≈ −0.1736 + 1 + 0.9397 = 1.7660; RHS = 4(0.9397)²(0.5) ≈ 1.7660."),
("B-07", "medium", "(a) Prove that (sin 7x + sin 5x)/(cos 7x + cos 5x) = tan 6x. (b) Find the exact value of sin 105°.", "(a) Numerator = 2 sin 6x cos x, denominator = 2 cos 6x cos x; ratio = tan 6x. (b) sin(60° + 45°) = (√3/2)(√2/2) + (1/2)(√2/2) = (√6 + √2)/4."),
])

U[8] = dict(MCQ=[
("B-09", "easy", "The period of sin x is:", ["2π", "π", "π/2", "4π"], "Repeats every 2π."),
("B-09", "easy", "The period of tan x is:", ["π", "2π", "π/2", "3π"], "Repeats every π."),
("B-09", "medium", "The period of sin 3x is:", ["2π/3", "3π", "6π", "π/3"], "2π/k."),
("B-08", "easy", "The range of cos x is:", ["[−1, 1]", "[0, 1]", "All real numbers", "(−1, 1)"], "Bounded."),
("B-10", "medium", "sin x is an odd function because:", ["sin(−x) = −sin x", "sin(−x) = sin x", "sin x ≥ 0", "It is periodic"], "Odd."),
("B-10", "easy", "cos x is:", ["An even function", "An odd function", "Neither even nor odd", "Not periodic"], "cos(−x) = cos x."),
("B-11", "easy", "The amplitude of y = 3 sin 2x is:", ["3", "2", "6", "1"], "Coefficient."),
("B-08", "medium", "tan x is undefined at:", ["Odd multiples of π/2", "Multiples of π", "x = 0", "x = π/4"], "cos x = 0."),
], MCQS=[
("B-11", "medium", "The voltage in an AC circuit is V = 220 sin(100πt) volts. Its amplitude is:", ["220 V", "100 V", "110 V", "311 V"], "Coefficient."),
("B-09", "medium", "For V = 220 sin(100πt), the period is:", ["0.02 s", "0.01 s", "50 s", "100 s"], "2π/100π."),
("B-09", "medium", "For V = 220 sin(100πt), the frequency is:", ["50 Hz", "100 Hz", "220 Hz", "25 Hz"], "1/T."),
("B-11", "medium", "For V = 220 sin(100πt), the voltage at t = 0.005 s is:", ["220 V", "0 V", "110 V", "−220 V"], "sin(π/2) = 1."),
("B-11", "medium", "For V = 220 sin(100πt), the voltage at t = 0.01 s is:", ["0 V", "220 V", "−220 V", "110 V"], "sin π = 0."),
], SRQ=[
("B-10", "medium", "Determine whether f(x) = x sin x is even, odd or neither. Is it periodic?", "f(−x) = (−x) sin(−x) = x sin x = f(x), so f is even. It is not periodic, because the factor x makes the amplitude grow without bound."),
("B-11", "medium", "A Ferris wheel of radius 10 m has its centre 12 m above the ground and turns once every 40 s. A rider starts at the lowest point. Model the height as h(t) = a cos(kt) + c and find the height at t = 10 s.", "a = −10 (starts at the bottom), k = 2π/40 = π/20, c = 12: h(t) = −10 cos(πt/20) + 12. h(10) = −10 cos(π/2) + 12 = 12 m."),
("B-11", "easy", "Sketch y = 2 sin x for 0 ≤ x ≤ 2π and state its amplitude and period.", "Amplitude 2, period 2π; passes through (0, 0), (π/2, 2), (π, 0), (3π/2, −2), (2π, 0)."),
], ERQ=[])

U[9] = dict(MCQ=[
("C-01", "easy", "5! equals:", ["120", "60", "24", "720"], "5 × 4 × 3 × 2 × 1."),
("C-02", "easy", "⁶P₂ equals:", ["30", "15", "12", "36"], "6 × 5."),
("C-03", "easy", "⁶C₂ equals:", ["15", "30", "12", "6"], "30/2."),
("C-01", "easy", "0! equals:", ["1", "0", "Undefined", "∞"], "Convention."),
("C-02", "medium", "The number of arrangements of the letters of LEVEL is:", ["30", "120", "60", "20"], "5!/(2! 2!)."),
("C-02", "medium", "5 people can sit around a round table in:", ["24 ways", "120 ways", "60 ways", "5 ways"], "(n − 1)!."),
("C-03", "medium", "ⁿCᵣ equals:", ["ⁿCₙ₋ᵣ", "ⁿPᵣ", "ⁿCᵣ₋₁", "r!"], "Symmetry."),
("C-03", "easy", "¹⁰C₀ equals:", ["1", "0", "10", "Undefined"], "One way to choose none."),
("C-02", "medium", "The number of 3-digit numbers formed from 1, 2, 3, 4, 5 without repetition is:", ["60", "125", "10", "120"], "⁵P₃."),
], MCQS=[
("C-03", "medium", "A committee of 3 is chosen from a class of 6 boys and 4 girls. The number of possible committees is:", ["120", "720", "210", "60"], "¹⁰C₃."),
("C-03", "medium", "From 6 boys and 4 girls, the number of 3-member committees with only boys is:", ["20", "4", "120", "60"], "⁶C₃."),
("C-03", "medium", "From 6 boys and 4 girls, the number of 3-member committees with exactly one girl is:", ["60", "20", "40", "15"], "⁴C₁ × ⁶C₂."),
("C-03", "medium", "From 6 boys and 4 girls, the number of 3-member committees with at least one girl is:", ["100", "60", "116", "80"], "120 − 20."),
("C-02", "medium", "The committee of 3 chooses a president, secretary and treasurer from its members. The number of ways is:", ["6", "3", "9", "1"], "3!."),
], SRQ=[
("C-03", "medium", "In a lottery, a player picks 5 different numbers from 1 to 50. (i) How many combinations are possible? (ii) What is the probability of winning with 5 different tickets?", "(i) ⁵⁰C₅ = 2 118 760. (ii) 5/2 118 760 ≈ 2.36 × 10⁻⁶."),
("C-01", "medium", "Find n if 1/(2(n − 2)!) : 1/(4!(n − 4)!) = 2 : 1, n ≥ 4.", "4!(n − 4)!/(2(n − 2)!) = 2 ⇒ 12/((n − 2)(n − 3)) = 2 ⇒ (n − 2)(n − 3) = 6 ⇒ n = 5."),
("C-04", "medium", "In a class of 40, 25 passed Mathematics and 18 passed Science. Using the inclusion-exclusion principle, check the claim that at least 3 students passed both.", "|M ∪ S| ≤ 40 and |M ∪ S| = 25 + 18 − |M ∩ S| ⇒ |M ∩ S| ≥ 3. The claim is correct."),
("C-02", "medium", "In how many ways can 4 different books be arranged on a shelf if two particular books must be together?", "Treat the two as one unit: 3! arrangements × 2! within the unit = 12 ways."),
], ERQ=[])
