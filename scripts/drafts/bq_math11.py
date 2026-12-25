# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Mathematics 11 (Grade XI / HSSC-I) — English only (Inter is English medium). Written by
PaperBank in our own words from the BTBB "A Textbook of Mathematics Grade 11" (Based on National Curriculum
2022-23), 12 units. All numericals verified by scripts/check_bq_math11.py.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT/LONG: (sec, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
 ("1.1", "easy", "The value of i² is:", ["-1", "1", "i", "0"], "By definition i = √(-1), so i² = -1."),
 ("1.2", "medium", "The modulus of the complex number 3 + 4i is:", ["5", "7", "1", "25"], "|3+4i| = √(3²+4²) = √25 = 5."),
 ("1.2", "medium", "The conjugate of (2 - 5i) is:", ["2 + 5i", "-2 + 5i", "-2 - 5i", "5 - 2i"], "The conjugate changes the sign of the imaginary part."),
], SHORT=[
 ("1.1", "easy", "Define a complex number and give one example.", "A complex number has the form a + bi, where a and b are real numbers and i = √(-1); a is the real part and b the imaginary part, e.g. 3 + 4i."),
 ("1.2", "medium", "Find the modulus of z = 5 - 12i.", "|z| = √(5² + (-12)²) = √(25 + 144) = √169 = 13."),
 ("1.2", "medium", "Find the sum and product of (2 + 3i) and (1 - i).", "Sum = (2+1) + (3-1)i = 3 + 2i. Product = 2 - 2i + 3i - 3i² = 2 + i + 3 = 5 + i."),
], LONG=[
 ("1.2", "hard", "If z = 3 + 2i, find z + z̄, z·z̄ and |z|.", "z̄ = 3 - 2i. z + z̄ = 6. z·z̄ = 3² + 2² = 9 + 4 = 13. |z| = √13."),
])

U[2] = dict(MCQ=[
 ("2.1", "easy", "A matrix with equal numbers of rows and columns is called a:", ["Square matrix", "Row matrix", "Null matrix", "Diagonal matrix"], "Rows = columns means a square matrix."),
 ("2.2", "medium", "The determinant of [[2, 3], [1, 4]] is:", ["5", "11", "8", "2"], "det = (2)(4) - (3)(1) = 8 - 3 = 5."),
 ("2.1", "medium", "The order of a matrix with 3 rows and 2 columns is:", ["3 × 2", "2 × 3", "6", "5"], "Order = rows × columns = 3 × 2."),
], SHORT=[
 ("2.1", "easy", "Define a square matrix and a diagonal matrix.", "A square matrix has an equal number of rows and columns; a diagonal matrix is a square matrix in which all non-diagonal elements are zero."),
 ("2.2", "medium", "Evaluate the determinant of [[3, 1], [2, 5]].", "det = (3)(5) - (1)(2) = 15 - 2 = 13."),
 ("2.2", "medium", "If A = [[1, 2], [3, 4]], find the determinant of A.", "det A = (1)(4) - (2)(3) = 4 - 6 = -2."),
], LONG=[])

U[3] = dict(MCQ=[
 ("3.1", "easy", "In an arithmetic progression, the difference between consecutive terms is called the:", ["Common difference", "Common ratio", "First term", "Sum"], "AP has a constant common difference."),
 ("3.2", "medium", "The 5th term of the AP 2, 5, 8, ... is:", ["14", "11", "17", "15"], "aₙ = a + (n-1)d = 2 + 4(3) = 14."),
 ("3.3", "medium", "In a geometric progression, the ratio of consecutive terms is the:", ["Common ratio", "Common difference", "Mean", "Sum"], "GP has a constant common ratio."),
], SHORT=[
 ("3.2", "easy", "Find the 10th term of the AP 3, 7, 11, ...", "a = 3, d = 4. a₁₀ = a + 9d = 3 + 9(4) = 3 + 36 = 39."),
 ("3.2", "medium", "Find the sum of the first 20 natural numbers.", "Sₙ = n(n+1)/2 = 20(21)/2 = 210."),
 ("3.3", "medium", "Find the 6th term of the GP 2, 6, 18, ...", "a = 2, r = 3. a₆ = a·r⁵ = 2·3⁵ = 2·243 = 486."),
], LONG=[
 ("3.2", "hard", "Find the sum of the first 15 terms of the AP 4, 9, 14, ...", "a = 4, d = 5, n = 15. Sₙ = n/2 [2a + (n-1)d] = 15/2 [8 + 14(5)] = 15/2 [8 + 70] = 15/2 (78) = 15 × 39 = 585."),
])

U[4] = dict(MCQ=[
 ("4.1", "easy", "A series in which each term is formed by a definite rule but is neither purely AP nor GP is called a:", ["Miscellaneous series", "Arithmetic series", "Geometric series", "Constant series"], "Such series are studied as miscellaneous series."),
 ("4.2", "medium", "The sum of the squares of the first n natural numbers is:", ["n(n+1)(2n+1)/6", "n(n+1)/2", "[n(n+1)/2]²", "n²"], "Standard formula for Σn²."),
 ("4.2", "medium", "The sum of the cubes of the first n natural numbers is:", ["[n(n+1)/2]²", "n(n+1)/2", "n(n+1)(2n+1)/6", "n³"], "Σn³ = (Σn)²."),
], SHORT=[
 ("4.2", "easy", "Write the formula for the sum of the squares of the first n natural numbers.", "Σn² = n(n+1)(2n+1)/6."),
 ("4.2", "medium", "Find the sum of the squares of the first 5 natural numbers.", "Σn² = n(n+1)(2n+1)/6 = 5(6)(11)/6 = 330/6 = 55."),
 ("4.2", "medium", "Find the sum of the cubes of the first 4 natural numbers.", "Σn³ = [n(n+1)/2]² = [4(5)/2]² = (10)² = 100."),
], LONG=[])

U[5] = dict(MCQ=[
 ("5.1", "easy", "The value of 5! (factorial 5) is:", ["120", "25", "60", "720"], "5! = 5×4×3×2×1 = 120."),
 ("5.2", "medium", "The number of ways to arrange 3 different books on a shelf is:", ["6", "3", "9", "27"], "3! = 6 arrangements."),
 ("5.3", "medium", "The probability of getting a head in a single toss of a fair coin is:", ["1/2", "1", "1/4", "0"], "One favourable out of two outcomes."),
], SHORT=[
 ("5.1", "easy", "Evaluate 6! ÷ 4!.", "6!/4! = (6×5×4!)/4! = 6×5 = 30."),
 ("5.2", "medium", "In how many ways can the letters of the word 'CAT' be arranged?", "3 distinct letters, so 3! = 6 ways."),
 ("5.2", "medium", "Evaluate C(5,2) (the number of combinations of 5 things taken 2 at a time).", "C(5,2) = 5!/(2!·3!) = (5×4)/(2×1) = 10."),
], LONG=[
 ("5.3", "medium", "A fair die is rolled once. Find the probability of getting (a) an even number and (b) a number greater than 4.", "(a) Even numbers are 2, 4, 6 → 3 outcomes, P = 3/6 = 1/2. (b) Numbers greater than 4 are 5, 6 → 2 outcomes, P = 2/6 = 1/3."),
])

U[6] = dict(MCQ=[
 ("6.1", "easy", "Mathematical induction is a method used to prove statements true for all:", ["Positive integers", "Real numbers", "Negative integers", "Fractions"], "Induction proves statements for all natural (positive integer) n."),
 ("6.2", "medium", "In the binomial expansion of (a + b)ⁿ, the number of terms is:", ["n + 1", "n", "n - 1", "2n"], "The expansion of (a+b)ⁿ has (n+1) terms."),
 ("6.2", "medium", "The coefficient of the terms in the expansion of (a + b)³ are:", ["1, 3, 3, 1", "1, 2, 1", "1, 4, 6, 4, 1", "1, 1, 1"], "These are the binomial coefficients C(3,r)."),
], SHORT=[
 ("6.2", "easy", "Write the expansion of (a + b)².", "(a + b)² = a² + 2ab + b²."),
 ("6.2", "medium", "Write the expansion of (a + b)³.", "(a + b)³ = a³ + 3a²b + 3ab² + b³."),
 ("6.2", "medium", "How many terms are there in the expansion of (x + y)⁷?", "Number of terms = n + 1 = 7 + 1 = 8."),
], LONG=[
 ("6.2", "hard", "Expand (x + 2)⁴ using the binomial theorem.", "(x + 2)⁴ = x⁴ + 4x³(2) + 6x²(2²) + 4x(2³) + 2⁴ = x⁴ + 8x³ + 24x² + 32x + 16."),
])

U[7] = dict(MCQ=[
 ("7.1", "easy", "When a polynomial p(x) is divided by (x - a), the remainder is:", ["p(a)", "p(0)", "p(-a)", "a"], "Remainder theorem: remainder = p(a)."),
 ("7.2", "medium", "(x - 2) is a factor of a polynomial p(x) if:", ["p(2) = 0", "p(0) = 2", "p(-2) = 0", "p(2) = 2"], "Factor theorem: (x-a) is a factor if p(a) = 0."),
 ("7.1", "medium", "The remainder when x² + 3x + 2 is divided by (x - 1) is:", ["6", "0", "2", "5"], "p(1) = 1 + 3 + 2 = 6."),
], SHORT=[
 ("7.1", "easy", "State the remainder theorem.", "When a polynomial p(x) is divided by (x - a), the remainder equals p(a)."),
 ("7.2", "medium", "Use the factor theorem to check whether (x - 1) is a factor of x³ - 1.", "p(1) = 1³ - 1 = 0. Since p(1) = 0, (x - 1) is a factor of x³ - 1."),
 ("7.1", "medium", "Find the remainder when p(x) = x³ + 2x - 3 is divided by (x - 2).", "Remainder = p(2) = 8 + 4 - 3 = 9."),
], LONG=[])

U[8] = dict(MCQ=[
 ("8.1", "easy", "A vector has both:", ["Magnitude and direction", "Magnitude only", "Direction only", "Neither"], "A vector is defined by magnitude and direction."),
 ("8.2", "medium", "The magnitude of the vector 3i + 4j is:", ["5", "7", "1", "25"], "|3i+4j| = √(9+16) = √25 = 5."),
 ("8.2", "medium", "The dot product i · i equals:", ["1", "0", "i", "-1"], "i·i = |i||i|cos0 = 1."),
], SHORT=[
 ("8.2", "easy", "Find the magnitude of the vector 2i + 3j + 6k.", "|v| = √(2² + 3² + 6²) = √(4 + 9 + 36) = √49 = 7."),
 ("8.2", "medium", "Find the dot product of a = 2i + 3j and b = 4i - j.", "a·b = (2)(4) + (3)(-1) = 8 - 3 = 5."),
 ("8.1", "medium", "Differentiate between a scalar and a vector quantity.", "A scalar has only magnitude (e.g. mass, time); a vector has both magnitude and direction (e.g. force, velocity)."),
], LONG=[])

U[9] = dict(MCQ=[
 ("9.1", "easy", "The value of sin 30° is:", ["1/2", "√3/2", "1", "0"], "sin 30° = 1/2."),
 ("9.2", "medium", "cos 60° is equal to:", ["1/2", "√3/2", "1/√2", "1"], "cos 60° = 1/2."),
 ("9.1", "medium", "One radian is equal to approximately:", ["57.3°", "60°", "45°", "90°"], "1 radian ≈ 57.3 degrees."),
], SHORT=[
 ("9.1", "easy", "Convert 180° into radians.", "180° = π radians (since π radians = 180°)."),
 ("9.2", "medium", "Write the values of sin 60°, cos 30° and tan 45°.", "sin 60° = √3/2, cos 30° = √3/2, tan 45° = 1."),
 ("9.2", "medium", "State the fundamental Pythagorean identity of trigonometry.", "sin²θ + cos²θ = 1 for any angle θ."),
], LONG=[
 ("9.2", "medium", "If sin θ = 3/5 and θ is acute, find cos θ and tan θ.", "cos θ = √(1 - sin²θ) = √(1 - 9/25) = √(16/25) = 4/5. tan θ = sin θ / cos θ = (3/5)/(4/5) = 3/4."),
])

U[10] = dict(MCQ=[
 ("10.1", "easy", "The period of the function sin x is:", ["2π", "π", "π/2", "4π"], "sin x repeats every 2π."),
 ("10.1", "medium", "The maximum value of the function cos x is:", ["1", "0", "-1", "2"], "cos x has a maximum value of 1."),
 ("10.2", "medium", "The range of the function y = sin x is:", ["[-1, 1]", "[0, 1]", "all reals", "[0, ∞)"], "sin x lies between -1 and 1."),
], SHORT=[
 ("10.1", "easy", "What is the period of the functions sin x and cos x?", "Both sin x and cos x have a period of 2π (they repeat every 2π radians)."),
 ("10.1", "medium", "State the maximum and minimum values of cos x.", "The maximum value of cos x is 1 and the minimum value is -1."),
 ("10.2", "medium", "What is the period of tan x?", "The period of tan x is π (it repeats every π radians)."),
], LONG=[])

U[11] = dict(MCQ=[
 ("11.1", "easy", "The value of sin⁻¹(1) is:", ["90°", "0°", "45°", "180°"], "sin 90° = 1, so sin⁻¹(1) = 90° (π/2)."),
 ("11.2", "medium", "The principal value of cos⁻¹(0) is:", ["90°", "0°", "180°", "45°"], "cos 90° = 0, so cos⁻¹(0) = 90° (π/2)."),
 ("11.1", "medium", "The domain of sin⁻¹x is:", ["[-1, 1]", "all reals", "[0, 1]", "[0, π]"], "Inverse sine is defined for -1 ≤ x ≤ 1."),
], SHORT=[
 ("11.1", "easy", "Find the value of tan⁻¹(1).", "tan 45° = 1, so tan⁻¹(1) = 45° (π/4)."),
 ("11.1", "medium", "State the domain and range of y = sin⁻¹x (principal values).", "Domain: -1 ≤ x ≤ 1; range: -π/2 ≤ y ≤ π/2."),
 ("11.2", "medium", "Find the value of cos⁻¹(1/2).", "cos 60° = 1/2, so cos⁻¹(1/2) = 60° (π/3)."),
], LONG=[])

U[12] = dict(MCQ=[
 ("12.1", "easy", "The general solution of sin x = 0 is:", ["x = nπ", "x = (2n+1)π/2", "x = 2nπ", "x = nπ/2"], "sin x = 0 at integer multiples of π."),
 ("12.2", "medium", "A solution of the equation cos x = 1 in [0, 2π) is:", ["0", "π", "π/2", "3π/2"], "cos 0 = 1."),
 ("12.1", "medium", "The equation 2 sin x = 1 gives sin x = :", ["1/2", "2", "1", "0"], "Dividing both sides by 2 gives sin x = 1/2."),
], SHORT=[
 ("12.1", "easy", "Solve sin x = 1/2 for x in [0°, 360°].", "sin x = 1/2 at x = 30° and x = 150°."),
 ("12.2", "medium", "Solve cos x = 0 for x in [0°, 360°].", "cos x = 0 at x = 90° and x = 270°."),
 ("12.1", "medium", "Solve 2 cos x - 1 = 0 for x in [0°, 360°].", "cos x = 1/2, so x = 60° and x = 300°."),
], LONG=[
 ("12.1", "medium", "Solve the equation 2 sin²x = 1 for x in [0°, 360°].", "2 sin²x = 1 → sin²x = 1/2 → sin x = ±1/√2. So x = 45°, 135°, 225°, 315°."),
])
