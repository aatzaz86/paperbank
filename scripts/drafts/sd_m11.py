# -*- coding: utf-8 -*-
"""Sindh boards Mathematics XI (HSSC-I) — STBB Mathematics for Class XI, Sindh revised curriculum.
Chapters and section names follow the ZUEB Grade XI Mathematics exam syllabus 2025 (12 chapters). Written in our own
words from the standard HSSC-I Mathematics curriculum; every item carries English and Urdu (⟨ ⟩ = text that reads LTR;
nearly all mathematics is wrapped so it reads left-to-right inside the Urdu line).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (10 marks each — the two parts of an extended-response question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 1: Complex Number ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The value of i² is:", "⟨i²⟩ کی قیمت ہے:",
 ["−1", "1", "i", "0"], ["⟨−1⟩", "⟨1⟩", "⟨i⟩", "⟨0⟩"], "By definition i = √(−1), so i² = −1."),
("1.3", "easy", "The conjugate of the complex number 3 + 4i is:", "مخلوط عدد ⟨3 + 4i⟩ کا مرافق (conjugate) ہے:",
 ["3 − 4i", "−3 + 4i", "4 + 3i", "−3 − 4i"], ["⟨3 − 4i⟩", "⟨−3 + 4i⟩", "⟨4 + 3i⟩", "⟨−3 − 4i⟩"], "Conjugate of a + bi is a − bi."),
("1.3", "medium", "The modulus of 3 + 4i is:", "⟨3 + 4i⟩ کا معیار (modulus) ہے:",
 ["5", "7", "1", "25"], ["⟨5⟩", "⟨7⟩", "⟨1⟩", "⟨25⟩"], "|a + bi| = √(a² + b²) = √(9 + 16) = 5."),
("1.2", "medium", "(1 + i)² equals:", "⟨(1 + i)²⟩ برابر ہے:",
 ["2i", "2", "1 + i", "−2i"], ["⟨2i⟩", "⟨2⟩", "⟨1 + i⟩", "⟨−2i⟩"], "1 + 2i + i² = 1 + 2i − 1 = 2i."),
("1.1", "medium", "The value of i⁴ is:", "⟨i⁴⟩ کی قیمت ہے:",
 ["1", "−1", "i", "−i"], ["⟨1⟩", "⟨−1⟩", "⟨i⟩", "⟨−i⟩"], "i⁴ = (i²)² = (−1)² = 1."),
("1.1", "easy", "The real part of the complex number 5 − 2i is:", "مخلوط عدد ⟨5 − 2i⟩ کا حقیقی حصہ ہے:",
 ["5", "−2", "2", "−5"], ["⟨5⟩", "⟨−2⟩", "⟨2⟩", "⟨−5⟩"], "In a + bi, the real part is a = 5."),
], SHORT=[
("1.1", "easy", "Define a complex number and write the real and imaginary parts of 7 − 3i.", "مخلوط عدد کی تعریف کیجیے اور ⟨7 − 3i⟩ کے حقیقی اور تخیلی حصے لکھیے۔",
 "A complex number has the form z = a + bi, where a and b are real numbers and i = √(−1). For 7 − 3i the real part is 7 and the imaginary part is −3."),
("1.2", "easy", "Simplify (2 + 3i) + (4 − i) and (2 + 3i)(4 − i).", "⟨(2 + 3i) + (4 − i)⟩ اور ⟨(2 + 3i)(4 − i)⟩ کو سادہ کیجیے۔",
 "Sum = (2 + 4) + (3 − 1)i = 6 + 2i. Product = 8 − 2i + 12i − 3i² = 8 + 10i + 3 = 11 + 10i."),
("1.3", "medium", "Find the modulus and conjugate of −5 + 12i.", "⟨−5 + 12i⟩ کا معیار اور مرافق معلوم کیجیے۔",
 "Modulus = √((−5)² + 12²) = √(25 + 144) = √169 = 13. Conjugate = −5 − 12i."),
("1.2", "medium", "Express (1 + i)/(1 − i) in the form a + bi.", "⟨(1 + i)/(1 − i)⟩ کو ⟨a + bi⟩ کی صورت میں لکھیے۔",
 "Multiply top and bottom by (1 + i): ((1 + i)²)/((1 − i)(1 + i)) = (2i)/(1 − i²) = 2i/2 = i, i.e. 0 + 1i."),
("1.1", "medium", "Find the value of i¹⁰.", "⟨i¹⁰⟩ کی قیمت معلوم کیجیے۔",
 "i¹⁰ = (i⁴)² · i² = 1 × (−1) = −1."),
], LONGA=[
("1.3", "medium", "For z = 2 + 3i, find its real and imaginary parts, modulus, conjugate and multiplicative inverse.", "⟨z = 2 + 3i⟩ کے لیے اس کا حقیقی اور تخیلی حصہ، معیار، مرافق اور ضربی معکوس (multiplicative inverse) معلوم کیجیے۔",
 "Real part = 2, imaginary part = 3. Modulus |z| = √(2² + 3²) = √13. Conjugate z̄ = 2 − 3i. The multiplicative inverse is 1/z = z̄/|z|² = (2 − 3i)/13 = 2/13 − (3/13)i. Check: z × (z̄/|z|²) = |z|²/|z|² = 1."),
("1.2", "medium", "Prove that for any two complex numbers z₁ and z₂, the conjugate of their product equals the product of their conjugates, and verify it for z₁ = 1 + i, z₂ = 2 − i.", "ثابت کیجیے کہ کسی بھی دو مخلوط اعداد ⟨z₁⟩ اور ⟨z₂⟩ کے لیے ان کے حاصل ضرب کا مرافق ان کے مرافقوں کے حاصل ضرب کے برابر ہوتا ہے، اور اسے ⟨z₁ = 1 + i، z₂ = 2 − i⟩ کے لیے جانچیے۔",
 "Let z₁ = a + bi and z₂ = c + di. Then z₁z₂ = (ac − bd) + (ad + bc)i, so conjugate(z₁z₂) = (ac − bd) − (ad + bc)i. Also z̄₁z̄₂ = (a − bi)(c − di) = (ac − bd) − (ad + bc)i. The two are equal, so conjugate(z₁z₂) = z̄₁ z̄₂. Verify: z₁z₂ = (1 + i)(2 − i) = 2 − i + 2i − i² = 3 + i, conjugate = 3 − i. z̄₁z̄₂ = (1 − i)(2 + i) = 2 + i − 2i − i² = 3 − i. Both give 3 − i."),
], LONGB=[
("1.4", "medium", "Express z = 1 + √3 i in polar (trigonometric) form r(cos θ + i sin θ).", "⟨z = 1 + √3 i⟩ کو قطبی (مثلثی) صورت ⟨r(cos θ + i sin θ)⟩ میں لکھیے۔",
 "r = |z| = √(1² + (√3)²) = √(1 + 3) = 2. The argument θ satisfies cos θ = 1/2 and sin θ = √3/2, so θ = 60° (π/3). Hence z = 2(cos 60° + i sin 60°)."),
("1.2", "medium", "Show that (1 + i)/(1 − i) + (1 − i)/(1 + i) = 0.", "ثابت کیجیے کہ ⟨(1 + i)/(1 − i) + (1 − i)/(1 + i) = 0⟩۔",
 "(1 + i)/(1 − i) = (1 + i)²/((1 − i)(1 + i)) = 2i/2 = i. Similarly (1 − i)/(1 + i) = (1 − i)²/((1 + i)(1 − i)) = (−2i)/2 = −i. Adding: i + (−i) = 0."),
])

# ───────────── Chapter 2: Matrices and Determinants ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "A matrix with an equal number of rows and columns is called a:", "جس میٹرکس میں قطاروں اور کالموں کی تعداد برابر ہو کہلاتا ہے:",
 ["square matrix", "row matrix", "null matrix", "diagonal matrix"], ["مربع (square) میٹرکس", "قطاری میٹرکس", "صفری میٹرکس", "قطری میٹرکس"], "Square matrix: order n × n."),
("2.3", "medium", "The determinant of the matrix [[2, 3], [1, 4]] is:", "میٹرکس ⟨[[2, 3], [1, 4]]⟩ کا ڈیٹرمیننٹ ہے:",
 ["5", "11", "8", "−5"], ["⟨5⟩", "⟨11⟩", "⟨8⟩", "⟨−5⟩"], "ad − bc = 2×4 − 3×1 = 8 − 3 = 5."),
("2.1", "easy", "A square matrix in which every element off the main diagonal is zero is a:", "ایسا مربع میٹرکس جس میں مرکزی قطر کے علاوہ ہر عنصر صفر ہو کہلاتا ہے:",
 ["diagonal matrix", "row matrix", "singular matrix", "symmetric matrix"], ["قطری (diagonal) میٹرکس", "قطاری میٹرکس", "مفرد (singular) میٹرکس", "متماثل میٹرکس"], "Only diagonal entries may be non-zero."),
("2.4", "medium", "A square matrix A is singular if:", "مربع میٹرکس ⟨A⟩ مفرد (singular) ہوتا ہے اگر:",
 ["|A| = 0", "|A| = 1", "|A| ≠ 0", "A = I"], ["⟨|A| = 0⟩", "⟨|A| = 1⟩", "⟨|A| ≠ 0⟩", "⟨A = I⟩"], "A singular matrix has determinant zero and no inverse."),
("2.2", "medium", "The transpose of a matrix is obtained by interchanging its:", "کسی میٹرکس کا منقلب (transpose) حاصل ہوتا ہے باہم بدل کر اس کی:",
 ["rows and columns", "diagonals", "signs", "determinant and inverse"], ["قطاروں اور کالموں کو", "قطروں کو", "نشانات کو", "ڈیٹرمیننٹ اور معکوس کو"], "Rows become columns and vice versa."),
("2.1", "easy", "The order of the matrix [[1, 2, 3], [4, 5, 6]] is:", "میٹرکس ⟨[[1, 2, 3], [4, 5, 6]]⟩ کا درجہ (order) ہے:",
 ["2 × 3", "3 × 2", "2 × 2", "3 × 3"], ["⟨2 × 3⟩", "⟨3 × 2⟩", "⟨2 × 2⟩", "⟨3 × 3⟩"], "2 rows, 3 columns → 2 × 3."),
], SHORT=[
("2.1", "easy", "Define a square matrix, a diagonal matrix and an identity matrix.", "مربع میٹرکس، قطری میٹرکس اور شناختی (identity) میٹرکس کی تعریف کیجیے۔",
 "A square matrix has the same number of rows and columns. A diagonal matrix is a square matrix whose non-diagonal elements are all zero. An identity matrix is a diagonal matrix whose diagonal elements are all 1 (written I)."),
("2.3", "medium", "Evaluate the determinant |[[3, −2], [4, 5]]|.", "ڈیٹرمیننٹ ⟨|[[3, −2], [4, 5]]|⟩ معلوم کیجیے۔",
 "|A| = (3)(5) − (−2)(4) = 15 + 8 = 23."),
("2.2", "medium", "If A = [[1, 2], [3, 4]], find A + Aᵀ.", "اگر ⟨A = [[1, 2], [3, 4]]⟩ ہو تو ⟨A + Aᵀ⟩ معلوم کیجیے۔",
 "Aᵀ = [[1, 3], [2, 4]]. A + Aᵀ = [[1+1, 2+3], [3+2, 4+4]] = [[2, 5], [5, 8]]."),
("2.4", "medium", "When does the inverse of a square matrix exist? Write the inverse of a 2 × 2 matrix [[a, b], [c, d]].", "مربع میٹرکس کا معکوس کب موجود ہوتا ہے؟ ⟨2 × 2⟩ میٹرکس ⟨[[a, b], [c, d]]⟩ کا معکوس لکھیے۔",
 "The inverse exists only if the matrix is non-singular, i.e. |A| = ad − bc ≠ 0. Then A⁻¹ = (1/(ad − bc)) [[d, −b], [−c, a]]."),
("2.1", "medium", "Define symmetric and skew-symmetric matrices.", "متماثل (symmetric) اور متخالف متماثل (skew-symmetric) میٹرکس کی تعریف کیجیے۔",
 "A matrix is symmetric if Aᵀ = A (it equals its own transpose). It is skew-symmetric if Aᵀ = −A; in a skew-symmetric matrix the diagonal elements are all zero."),
], LONGA=[
("2.4", "medium", "Find the inverse of A = [[2, 1], [5, 3]] and verify that A A⁻¹ = I.", "⟨A = [[2, 1], [5, 3]]⟩ کا معکوس معلوم کیجیے اور تصدیق کیجیے کہ ⟨A A⁻¹ = I⟩۔",
 "|A| = (2)(3) − (1)(5) = 6 − 5 = 1 ≠ 0, so A⁻¹ exists. A⁻¹ = (1/1)[[3, −1], [−5, 2]] = [[3, −1], [−5, 2]]. Verify: A A⁻¹ = [[2, 1], [5, 3]][[3, −1], [−5, 2]] = [[6 − 5, −2 + 2], [15 − 15, −5 + 6]] = [[1, 0], [0, 1]] = I."),
("2.5", "medium", "Solve the system 2x + y = 5, 3x − y = 5 using Cramer's rule.", "⟨2x + y = 5، 3x − y = 5⟩ کے نظام کو کریمر کے اصول (Cramer's rule) سے حل کیجیے۔",
 "The coefficient determinant D = |[[2, 1], [3, −1]]| = (2)(−1) − (1)(3) = −2 − 3 = −5. Dx = |[[5, 1], [5, −1]]| = (5)(−1) − (1)(5) = −10, so x = Dx/D = −10/−5 = 2. Dy = |[[2, 5], [3, 5]]| = (2)(5) − (5)(3) = 10 − 15 = −5, so y = Dy/D = −5/−5 = 1. Hence x = 2, y = 1."),
], LONGB=[
("2.2", "medium", "If A = [[1, 2], [3, 1]] and B = [[2, 0], [1, 4]], find AB and BA and show that AB ≠ BA.", "اگر ⟨A = [[1, 2], [3, 1]]⟩ اور ⟨B = [[2, 0], [1, 4]]⟩ ہوں تو ⟨AB⟩ اور ⟨BA⟩ معلوم کیجیے اور ظاہر کیجیے کہ ⟨AB ≠ BA⟩۔",
 "AB = [[1×2 + 2×1, 1×0 + 2×4], [3×2 + 1×1, 3×0 + 1×4]] = [[4, 8], [7, 4]]. BA = [[2×1 + 0×3, 2×2 + 0×1], [1×1 + 4×3, 1×2 + 4×1]] = [[2, 4], [13, 6]]. Since [[4, 8], [7, 4]] ≠ [[2, 4], [13, 6]], AB ≠ BA; matrix multiplication is not commutative."),
("2.3", "medium", "Evaluate the determinant of the 3 × 3 matrix [[1, 2, 3], [0, 1, 4], [5, 6, 0]] by expansion along the first row.", "⟨3 × 3⟩ میٹرکس ⟨[[1, 2, 3], [0, 1, 4], [5, 6, 0]]⟩ کا ڈیٹرمیننٹ پہلی قطار کے ساتھ پھیلاؤ (expansion) سے معلوم کیجیے۔",
 "|A| = 1×|[[1, 4], [6, 0]]| − 2×|[[0, 4], [5, 0]]| + 3×|[[0, 1], [5, 6]]| = 1×(0 − 24) − 2×(0 − 20) + 3×(0 − 5) = −24 + 40 − 15 = 1."),
])

# ───────────── Chapter 3: Sequences and Series ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The nth term of an arithmetic progression with first term a and common difference d is:", "پہلی رقم ⟨a⟩ اور مشترک فرق ⟨d⟩ والی حسابی ترقی کی ⟨n⟩ ویں رقم ہے:",
 ["a + (n − 1)d", "a + nd", "ar^(n−1)", "a + (n + 1)d"], ["⟨a + (n − 1)d⟩", "⟨a + nd⟩", "⟨ar^(n−1)⟩", "⟨a + (n + 1)d⟩"], "AP nth term: aₙ = a + (n − 1)d."),
("3.2", "easy", "The nth term of a geometric progression with first term a and common ratio r is:", "پہلی رقم ⟨a⟩ اور مشترک نسبت ⟨r⟩ والی ہندسی ترقی کی ⟨n⟩ ویں رقم ہے:",
 ["ar^(n−1)", "a + (n − 1)r", "a + nr", "ar^n"], ["⟨ar^(n−1)⟩", "⟨a + (n − 1)r⟩", "⟨a + nr⟩", "⟨ar^n⟩"], "GP nth term: aₙ = ar^(n−1)."),
("3.1", "medium", "The 10th term of the AP 3, 7, 11, … is:", "حسابی ترقی ⟨3، 7، 11، …⟩ کی دسویں رقم ہے:",
 ["39", "40", "43", "36"], ["⟨39⟩", "⟨40⟩", "⟨43⟩", "⟨36⟩"], "a = 3, d = 4; a₁₀ = 3 + 9×4 = 39."),
("3.4", "medium", "The arithmetic mean between 8 and 20 is:", "⟨8⟩ اور ⟨20⟩ کے درمیان حسابی وسط (arithmetic mean) ہے:",
 ["14", "12", "10", "28"], ["⟨14⟩", "⟨12⟩", "⟨10⟩", "⟨28⟩"], "AM = (8 + 20)/2 = 14."),
("3.2", "medium", "The common ratio of the GP 2, 6, 18, 54, … is:", "ہندسی ترقی ⟨2، 6، 18، 54، …⟩ کی مشترک نسبت ہے:",
 ["3", "2", "4", "1/3"], ["⟨3⟩", "⟨2⟩", "⟨4⟩", "⟨1/3⟩"], "r = 6/2 = 3."),
("3.4", "medium", "The geometric mean between 4 and 9 is:", "⟨4⟩ اور ⟨9⟩ کے درمیان ہندسی وسط (geometric mean) ہے:",
 ["6", "6.5", "36", "13"], ["⟨6⟩", "⟨6.5⟩", "⟨36⟩", "⟨13⟩"], "GM = √(4 × 9) = √36 = 6."),
], SHORT=[
("3.1", "easy", "Find the 15th term of the arithmetic progression 5, 9, 13, …", "حسابی ترقی ⟨5، 9، 13، …⟩ کی پندرہویں رقم معلوم کیجیے۔",
 "a = 5, d = 4. a₁₅ = a + 14d = 5 + 14×4 = 5 + 56 = 61."),
("3.1", "medium", "Find the sum of the first 20 terms of the AP 2, 5, 8, …", "حسابی ترقی ⟨2، 5، 8، …⟩ کی پہلی بیس رقوم کا مجموعہ معلوم کیجیے۔",
 "a = 2, d = 3, n = 20. Sₙ = n/2[2a + (n − 1)d] = 20/2[4 + 19×3] = 10[4 + 57] = 10 × 61 = 610."),
("3.2", "medium", "Find the 6th term of the GP 3, 6, 12, …", "ہندسی ترقی ⟨3، 6، 12، …⟩ کی چھٹی رقم معلوم کیجیے۔",
 "a = 3, r = 2. a₆ = ar⁵ = 3 × 2⁵ = 3 × 32 = 96."),
("3.4", "medium", "Insert two arithmetic means between 3 and 18.", "⟨3⟩ اور ⟨18⟩ کے درمیان دو حسابی وسط داخل کیجیے۔",
 "The four terms form an AP: 3, A₁, A₂, 18. Here a = 3 and a + 3d = 18, so 3d = 15, d = 5. The means are 3 + 5 = 8 and 8 + 5 = 13."),
("3.2", "medium", "Find the sum of the first 5 terms of the GP 1, 3, 9, …", "ہندسی ترقی ⟨1، 3، 9، …⟩ کی پہلی پانچ رقوم کا مجموعہ معلوم کیجیے۔",
 "a = 1, r = 3, n = 5. Sₙ = a(rⁿ − 1)/(r − 1) = (3⁵ − 1)/(3 − 1) = (243 − 1)/2 = 242/2 = 121."),
], LONGA=[
("3.1", "medium", "Derive the formula for the sum of the first n terms of an arithmetic progression and use it to find the sum of the first 30 natural numbers.", "حسابی ترقی کی پہلی ⟨n⟩ رقوم کے مجموعے کا فارمولا اخذ کیجیے اور اس سے پہلے ⟨30⟩ قدرتی اعداد کا مجموعہ معلوم کیجیے۔",
 "Let Sₙ = a + (a + d) + … + [a + (n − 1)d]. Writing the same sum in reverse and adding term by term, each of the n pairs sums to [2a + (n − 1)d]. So 2Sₙ = n[2a + (n − 1)d], giving Sₙ = n/2[2a + (n − 1)d] = n/2(a + l), where l is the last term. For the first 30 natural numbers a = 1, d = 1, n = 30: S = 30/2[2 + 29] = 15 × 31 = 465."),
("3.2", "medium", "Derive the formula for the sum of the first n terms of a geometric progression (r ≠ 1) and apply it to 2 + 6 + 18 + … to 6 terms.", "ہندسی ترقی (⟨r ≠ 1⟩) کی پہلی ⟨n⟩ رقوم کے مجموعے کا فارمولا اخذ کیجیے اور اسے ⟨2 + 6 + 18 + …⟩ کی چھ رقوم پر لاگو کیجیے۔",
 "Let Sₙ = a + ar + ar² + … + ar^(n−1). Multiply by r: rSₙ = ar + ar² + … + arⁿ. Subtract: Sₙ − rSₙ = a − arⁿ, so Sₙ(1 − r) = a(1 − rⁿ), giving Sₙ = a(1 − rⁿ)/(1 − r) = a(rⁿ − 1)/(r − 1). For 2 + 6 + 18 + … (a = 2, r = 3, n = 6): S₆ = 2(3⁶ − 1)/(3 − 1) = 2(729 − 1)/2 = 728."),
], LONGB=[
("3.2", "medium", "The third term of a GP is 12 and the sixth term is 96. Find the first term and the common ratio.", "ایک ہندسی ترقی کی تیسری رقم ⟨12⟩ اور چھٹی رقم ⟨96⟩ ہے۔ پہلی رقم اور مشترک نسبت معلوم کیجیے۔",
 "a₃ = ar² = 12 and a₆ = ar⁵ = 96. Dividing: ar⁵/ar² = r³ = 96/12 = 8, so r = 2. Then ar² = 12 gives a × 4 = 12, so a = 3. First term 3, common ratio 2."),
("3.1", "medium", "How many terms of the AP 3, 6, 9, … add up to 165?", "حسابی ترقی ⟨3، 6، 9، …⟩ کی کتنی رقوم کا مجموعہ ⟨165⟩ بنتا ہے؟",
 "a = 3, d = 3. Sₙ = n/2[2a + (n − 1)d] = n/2[6 + 3(n − 1)] = n/2[3n + 3] = (3n(n + 1))/2. Set equal to 165: 3n(n + 1) = 330, so n(n + 1) = 110 = 10 × 11, giving n = 10. Ten terms add up to 165."),
])

# ───────────── Chapter 4: Mathematical Induction ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "In mathematical induction, after proving the statement true for n = 1, we assume it true for n = k and then prove it for:", "ریاضیاتی استقرا میں ⟨n = 1⟩ کے لیے درست ثابت کرنے کے بعد ہم اسے ⟨n = k⟩ کے لیے درست مان کر ثابت کرتے ہیں:",
 ["n = k + 1", "n = k − 1", "n = 2k", "n = k²"], ["⟨n = k + 1⟩", "⟨n = k − 1⟩", "⟨n = 2k⟩", "⟨n = k²⟩"], "Inductive step proves truth for k + 1."),
("4.1", "easy", "The first step of mathematical induction is to verify the statement for:", "ریاضیاتی استقرا کا پہلا قدم ہے بیان کی تصدیق:",
 ["n = 1", "n = k", "n = k + 1", "all n"], ["⟨n = 1⟩ کے لیے", "⟨n = k⟩ کے لیے", "⟨n = k + 1⟩ کے لیے", "تمام ⟨n⟩ کے لیے"], "Base step: check n = 1."),
("4.2", "medium", "By a standard result, 1 + 2 + 3 + … + n equals:", "ایک معیاری نتیجے کے مطابق ⟨1 + 2 + 3 + … + n⟩ برابر ہے:",
 ["n(n + 1)/2", "n(n − 1)/2", "n²", "n(n + 1)"], ["⟨n(n + 1)/2⟩", "⟨n(n − 1)/2⟩", "⟨n²⟩", "⟨n(n + 1)⟩"], "Sum of first n natural numbers."),
("4.2", "medium", "The sum 1 + 3 + 5 + … + (2n − 1) of the first n odd numbers equals:", "پہلے ⟨n⟩ طاق اعداد کا مجموعہ ⟨1 + 3 + 5 + … + (2n − 1)⟩ برابر ہے:",
 ["n²", "n(n + 1)", "2n", "n(2n − 1)"], ["⟨n²⟩", "⟨n(n + 1)⟩", "⟨2n⟩", "⟨n(2n − 1)⟩"], "Sum of first n odd numbers is n²."),
("4.1", "medium", "The step in which we assume the statement is true for n = k is called the:", "وہ قدم جس میں ہم فرض کرتے ہیں کہ بیان ⟨n = k⟩ کے لیے درست ہے کہلاتا ہے:",
 ["inductive hypothesis", "base step", "conclusion", "deduction"], ["استقرائی مفروضہ (inductive hypothesis)", "بنیادی قدم", "نتیجہ", "استخراج"], "Assuming truth for k = inductive hypothesis."),
("4.2", "medium", "By induction, 2 + 4 + 6 + … + 2n equals:", "استقرا سے ⟨2 + 4 + 6 + … + 2n⟩ برابر ہے:",
 ["n(n + 1)", "n²", "2n", "n(n − 1)"], ["⟨n(n + 1)⟩", "⟨n²⟩", "⟨2n⟩", "⟨n(n − 1)⟩"], "Sum of first n even numbers = n(n + 1)."),
], SHORT=[
("4.1", "easy", "State the principle of mathematical induction.", "ریاضیاتی استقرا کا اصول بیان کیجیے۔",
 "A statement P(n) is true for all positive integers n if: (1) P(1) is true (base step), and (2) whenever P(k) is true, P(k + 1) is also true (inductive step). Then by the principle of induction P(n) holds for every natural number n."),
("4.2", "medium", "Verify the statement 1 + 2 + 3 + … + n = n(n + 1)/2 for n = 1 and n = 2.", "بیان ⟨1 + 2 + 3 + … + n = n(n + 1)/2⟩ کو ⟨n = 1⟩ اور ⟨n = 2⟩ کے لیے جانچیے۔",
 "For n = 1: LHS = 1; RHS = 1(2)/2 = 1. True. For n = 2: LHS = 1 + 2 = 3; RHS = 2(3)/2 = 3. True."),
("4.1", "medium", "What are the two steps of a proof by mathematical induction?", "ریاضیاتی استقرا سے ثبوت کے دو قدم کون سے ہیں؟",
 "(1) Base step: show the statement is true for n = 1. (2) Inductive step: assume it is true for n = k (inductive hypothesis) and then prove it is true for n = k + 1."),
("4.2", "medium", "Write the statement to be proved by induction for the sum of the first n cubes.", "پہلے ⟨n⟩ مکعبوں کے مجموعے کے لیے استقرا سے ثابت کیا جانے والا بیان لکھیے۔",
 "1³ + 2³ + 3³ + … + n³ = [n(n + 1)/2]², i.e. the sum of the first n cubes equals the square of the sum of the first n natural numbers."),
("4.2", "medium", "For P(n): 3ⁿ > n, verify the base step P(1).", "⟨P(n): 3ⁿ > n⟩ کے لیے بنیادی قدم ⟨P(1)⟩ کی تصدیق کیجیے۔",
 "For n = 1: 3¹ = 3 and n = 1, and 3 > 1 is true. So the base step P(1) holds."),
], LONGA=[
("4.2", "medium", "Using mathematical induction, prove that 1 + 2 + 3 + … + n = n(n + 1)/2 for all natural numbers n.", "ریاضیاتی استقرا کی مدد سے ثابت کیجیے کہ تمام قدرتی اعداد ⟨n⟩ کے لیے ⟨1 + 2 + 3 + … + n = n(n + 1)/2⟩۔",
 "Base step: for n = 1, LHS = 1 and RHS = 1(2)/2 = 1, so P(1) is true. Inductive step: assume P(k) is true, i.e. 1 + 2 + … + k = k(k + 1)/2. Add (k + 1) to both sides: 1 + 2 + … + k + (k + 1) = k(k + 1)/2 + (k + 1) = (k + 1)[k/2 + 1] = (k + 1)(k + 2)/2. This is P(k + 1). Since the base step holds and P(k) ⇒ P(k + 1), by induction the formula is true for all natural numbers n."),
("4.2", "medium", "Using mathematical induction, prove that 1 + 3 + 5 + … + (2n − 1) = n² for all natural numbers n.", "ریاضیاتی استقرا سے ثابت کیجیے کہ تمام قدرتی اعداد ⟨n⟩ کے لیے ⟨1 + 3 + 5 + … + (2n − 1) = n²⟩۔",
 "Base step: for n = 1, LHS = 1 and RHS = 1² = 1, so P(1) is true. Inductive step: assume 1 + 3 + … + (2k − 1) = k². Add the next odd number (2k + 1): 1 + 3 + … + (2k − 1) + (2k + 1) = k² + (2k + 1) = (k + 1)². This is P(k + 1). By the principle of induction the result holds for all natural numbers n."),
], LONGB=[
("4.2", "medium", "Using mathematical induction, prove that 2 + 4 + 6 + … + 2n = n(n + 1) for all natural numbers n.", "ریاضیاتی استقرا سے ثابت کیجیے کہ تمام قدرتی اعداد ⟨n⟩ کے لیے ⟨2 + 4 + 6 + … + 2n = n(n + 1)⟩۔",
 "Base step: for n = 1, LHS = 2 and RHS = 1(2) = 2, so P(1) is true. Inductive step: assume 2 + 4 + … + 2k = k(k + 1). Add 2(k + 1): sum = k(k + 1) + 2(k + 1) = (k + 1)(k + 2). This is P(k + 1), of the form n(n + 1) with n = k + 1. Hence by induction the result is true for all natural numbers n."),
("4.2", "medium", "Using mathematical induction, prove that n² + n is divisible by 2 for every natural number n.", "ریاضیاتی استقرا سے ثابت کیجیے کہ ہر قدرتی عدد ⟨n⟩ کے لیے ⟨n² + n⟩، ⟨2⟩ سے تقسیم پذیر ہے۔",
 "Base step: for n = 1, n² + n = 1 + 1 = 2, which is divisible by 2. Inductive step: assume k² + k is divisible by 2, say k² + k = 2m. For n = k + 1: (k + 1)² + (k + 1) = k² + 2k + 1 + k + 1 = (k² + k) + (2k + 2) = 2m + 2(k + 1) = 2(m + k + 1), which is divisible by 2. By induction n² + n is divisible by 2 for all natural numbers n."),
])

# ───────────── Chapter 5: Binomial Theorem ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The number of terms in the expansion of (a + b)ⁿ is:", "⟨(a + b)ⁿ⟩ کے پھیلاؤ میں رقوم کی تعداد ہے:",
 ["n + 1", "n", "n − 1", "2n"], ["⟨n + 1⟩", "⟨n⟩", "⟨n − 1⟩", "⟨2n⟩"], "A binomial of index n has n + 1 terms."),
("5.2", "medium", "The general (r + 1)th term in the expansion of (a + b)ⁿ is:", "⟨(a + b)ⁿ⟩ کے پھیلاؤ میں عمومی ⟨(r + 1)⟩ویں رقم ہے:",
 ["C(n, r) a^(n−r) bʳ", "C(n, r) aʳ b^(n−r)", "C(n, r) a^n bʳ", "n! a^(n−r) bʳ"], ["⟨C(n, r) a^(n−r) bʳ⟩", "⟨C(n, r) aʳ b^(n−r)⟩", "⟨C(n, r) a^n bʳ⟩", "⟨n! a^(n−r) bʳ⟩"], "Tr+1 = C(n, r) a^(n−r) bʳ."),
("5.1", "easy", "The sum of the binomial coefficients in the expansion of (1 + x)ⁿ is:", "⟨(1 + x)ⁿ⟩ کے پھیلاؤ میں ذو رقمی عددی سروں (coefficients) کا مجموعہ ہے:",
 ["2ⁿ", "n", "nⁿ", "0"], ["⟨2ⁿ⟩", "⟨n⟩", "⟨nⁿ⟩", "⟨0⟩"], "Put x = 1: sum of coefficients = 2ⁿ."),
("5.1", "medium", "The middle term in the expansion of (a + b)⁶ is the:", "⟨(a + b)⁶⟩ کے پھیلاؤ میں درمیانی رقم ہے:",
 ["4th term", "3rd term", "6th term", "7th term"], ["چوتھی رقم", "تیسری رقم", "چھٹی رقم", "ساتویں رقم"], "n = 6 even → one middle term, the (n/2 + 1) = 4th."),
("5.3", "medium", "The expansion of (1 + x)⁻¹ (for |x| < 1) begins:", "⟨(1 + x)⁻¹⟩ (⟨|x| < 1⟩) کا پھیلاؤ شروع ہوتا ہے:",
 ["1 − x + x² − …", "1 + x + x² + …", "1 − x² + x⁴ − …", "1 + 2x + 3x² + …"], ["⟨1 − x + x² − …⟩", "⟨1 + x + x² + …⟩", "⟨1 − x² + x⁴ − …⟩", "⟨1 + 2x + 3x² + …⟩"], "(1 + x)⁻¹ = 1 − x + x² − x³ + …"),
("5.1", "medium", "The value of C(5, 2) is:", "⟨C(5, 2)⟩ کی قیمت ہے:",
 ["10", "20", "5", "25"], ["⟨10⟩", "⟨20⟩", "⟨5⟩", "⟨25⟩"], "C(5, 2) = 5!/(2!3!) = 10."),
], SHORT=[
("5.1", "easy", "State the binomial theorem for a positive integral index n.", "مثبت صحیح اشاریہ (positive integral index) ⟨n⟩ کے لیے ذو رقمی مسئلہ (binomial theorem) بیان کیجیے۔",
 "(a + b)ⁿ = C(n,0)aⁿ + C(n,1)a^(n−1)b + C(n,2)a^(n−2)b² + … + C(n,n)bⁿ = Σ C(n,r) a^(n−r) bʳ for r = 0 to n."),
("5.2", "medium", "Write the general term in the expansion of (2x + 3)⁵.", "⟨(2x + 3)⁵⟩ کے پھیلاؤ میں عمومی رقم لکھیے۔",
 "The general term Tr+1 = C(5, r)(2x)^(5−r)(3)ʳ = C(5, r) 2^(5−r) 3ʳ x^(5−r)."),
("5.1", "medium", "Expand (1 + x)⁴ using the binomial theorem.", "ذو رقمی مسئلے سے ⟨(1 + x)⁴⟩ کو پھیلائیے۔",
 "(1 + x)⁴ = 1 + 4x + 6x² + 4x³ + x⁴ (coefficients 1, 4, 6, 4, 1)."),
("5.1", "medium", "Find the value of C(7, 3) and C(7, 4), and show they are equal.", "⟨C(7, 3)⟩ اور ⟨C(7, 4)⟩ کی قیمت معلوم کیجیے اور ظاہر کیجیے کہ یہ برابر ہیں۔",
 "C(7, 3) = 7!/(3!4!) = (7×6×5)/(3×2×1) = 35. C(7, 4) = 7!/(4!3!) = 35. They are equal because C(n, r) = C(n, n − r)."),
("5.2", "medium", "Find the 4th term in the expansion of (x + 2)⁶.", "⟨(x + 2)⁶⟩ کے پھیلاؤ میں چوتھی رقم معلوم کیجیے۔",
 "T₄ = T(3+1) = C(6, 3) x^(6−3) 2³ = 20 × x³ × 8 = 160x³."),
], LONGA=[
("5.2", "medium", "Find the term independent of x in the expansion of (x² + 1/x)⁶.", "⟨(x² + 1/x)⁶⟩ کے پھیلاؤ میں ⟨x⟩ سے آزاد رقم معلوم کیجیے۔",
 "The general term is Tr+1 = C(6, r)(x²)^(6−r)(1/x)ʳ = C(6, r) x^(12 − 2r) x^(−r) = C(6, r) x^(12 − 3r). For the term independent of x, the power must be zero: 12 − 3r = 0, so r = 4. The term is C(6, 4) = 15. Hence the term independent of x is 15."),
("5.1", "medium", "Using the binomial theorem, expand (2 + x)⁵ fully.", "ذو رقمی مسئلے کی مدد سے ⟨(2 + x)⁵⟩ کو مکمل پھیلائیے۔",
 "(2 + x)⁵ = C(5,0)2⁵ + C(5,1)2⁴x + C(5,2)2³x² + C(5,3)2²x³ + C(5,4)2x⁴ + C(5,5)x⁵ = 32 + 5×16x + 10×8x² + 10×4x³ + 5×2x⁴ + x⁵ = 32 + 80x + 80x² + 40x³ + 10x⁴ + x⁵."),
], LONGB=[
("5.2", "medium", "Find the coefficient of x⁵ in the expansion of (x + 2)⁸.", "⟨(x + 2)⁸⟩ کے پھیلاؤ میں ⟨x⁵⟩ کا عددی سرا (coefficient) معلوم کیجیے۔",
 "General term Tr+1 = C(8, r) x^(8−r) 2ʳ. For x⁵ we need 8 − r = 5, so r = 3. The term is C(8, 3) x⁵ 2³ = 56 × 8 × x⁵ = 448x⁵. The coefficient of x⁵ is 448."),
("5.3", "medium", "Using the binomial series, write the expansion of (1 − x)⁻² up to the term in x³ (|x| < 1).", "ذو رقمی سلسلے (binomial series) سے ⟨(1 − x)⁻²⟩ کا پھیلاؤ ⟨x³⟩ تک لکھیے (⟨|x| < 1⟩)۔",
 "(1 + y)ⁿ = 1 + ny + n(n−1)/2! y² + n(n−1)(n−2)/3! y³ + … With n = −2 and y = −x: (1 − x)⁻² = 1 + (−2)(−x) + [(−2)(−3)/2](x²) + [(−2)(−3)(−4)/6](−x)³ + … = 1 + 2x + 3x² + 4x³ + … "),
])

# ───────────── Chapter 6: Division of Polynomial ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "By the remainder theorem, the remainder when f(x) is divided by (x − a) is:", "باقی ماندہ مسئلے کے مطابق جب ⟨f(x)⟩ کو ⟨(x − a)⟩ سے تقسیم کیا جائے تو باقی ماندہ ہے:",
 ["f(a)", "f(−a)", "f(0)", "a"], ["⟨f(a)⟩", "⟨f(−a)⟩", "⟨f(0)⟩", "⟨a⟩"], "Remainder theorem: remainder = f(a)."),
("6.2", "easy", "By the factor theorem, (x − a) is a factor of f(x) if:", "عامل مسئلے (factor theorem) کے مطابق ⟨(x − a)⟩، ⟨f(x)⟩ کا عامل ہے اگر:",
 ["f(a) = 0", "f(a) = 1", "f(0) = a", "f(a) ≠ 0"], ["⟨f(a) = 0⟩", "⟨f(a) = 1⟩", "⟨f(0) = a⟩", "⟨f(a) ≠ 0⟩"], "(x − a) is a factor ⇔ f(a) = 0."),
("6.1", "medium", "The remainder when f(x) = x² + 2x + 3 is divided by (x − 1) is:", "جب ⟨f(x) = x² + 2x + 3⟩ کو ⟨(x − 1)⟩ سے تقسیم کیا جائے تو باقی ماندہ ہے:",
 ["6", "3", "0", "1"], ["⟨6⟩", "⟨3⟩", "⟨0⟩", "⟨1⟩"], "f(1) = 1 + 2 + 3 = 6."),
("6.2", "medium", "Which of these is a factor of f(x) = x² − 5x + 6?", "ان میں سے کون ⟨f(x) = x² − 5x + 6⟩ کا عامل ہے؟",
 ["(x − 2)", "(x + 2)", "(x − 1)", "(x + 3)"], ["⟨(x − 2)⟩", "⟨(x + 2)⟩", "⟨(x − 1)⟩", "⟨(x + 3)⟩"], "f(2) = 4 − 10 + 6 = 0, so (x − 2) is a factor."),
("6.1", "medium", "The remainder when f(x) = 2x³ − 3x + 1 is divided by (x + 1) is:", "جب ⟨f(x) = 2x³ − 3x + 1⟩ کو ⟨(x + 1)⟩ سے تقسیم کیا جائے تو باقی ماندہ ہے:",
 ["2", "0", "−4", "6"], ["⟨2⟩", "⟨0⟩", "⟨−4⟩", "⟨6⟩"], "f(−1) = −2 + 3 + 1 = 2."),
("6.3", "medium", "Synthetic division is a short method to divide a polynomial by a linear factor of the form:", "سنتھیٹک تقسیم (synthetic division) کثیر رقمی کو اس صورت کے خطی عامل سے تقسیم کرنے کا مختصر طریقہ ہے:",
 ["(x − a)", "(x² − a)", "(ax + b)²", "a constant"], ["⟨(x − a)⟩", "⟨(x² − a)⟩", "⟨(ax + b)²⟩", "ایک مستقل"], "Synthetic division works for divisors (x − a)."),
], SHORT=[
("6.1", "easy", "State the remainder theorem.", "باقی ماندہ مسئلہ بیان کیجیے۔",
 "If a polynomial f(x) is divided by a linear divisor (x − a), then the remainder is equal to f(a), the value of the polynomial at x = a."),
("6.2", "easy", "State the factor theorem.", "عامل مسئلہ (factor theorem) بیان کیجیے۔",
 "If f(x) is a polynomial and f(a) = 0, then (x − a) is a factor of f(x); conversely, if (x − a) is a factor then f(a) = 0."),
("6.1", "medium", "Find the remainder when x³ − 4x² + 2x − 1 is divided by (x − 2).", "جب ⟨x³ − 4x² + 2x − 1⟩ کو ⟨(x − 2)⟩ سے تقسیم کیا جائے تو باقی ماندہ معلوم کیجیے۔",
 "By the remainder theorem the remainder = f(2) = 2³ − 4(2²) + 2(2) − 1 = 8 − 16 + 4 − 1 = −5."),
("6.2", "medium", "Show that (x + 1) is a factor of f(x) = x³ + 2x² − x − 2.", "ظاہر کیجیے کہ ⟨(x + 1)⟩، ⟨f(x) = x³ + 2x² − x − 2⟩ کا عامل ہے۔",
 "f(−1) = (−1)³ + 2(−1)² − (−1) − 2 = −1 + 2 + 1 − 2 = 0. Since f(−1) = 0, by the factor theorem (x + 1) is a factor."),
("6.2", "medium", "Find the value of k if (x − 1) is a factor of f(x) = x² + kx + 2.", "⟨k⟩ کی قیمت معلوم کیجیے اگر ⟨(x − 1)⟩، ⟨f(x) = x² + kx + 2⟩ کا عامل ہو۔",
 "If (x − 1) is a factor then f(1) = 0: 1 + k + 2 = 0, so k = −3."),
], LONGA=[
("6.2", "medium", "Using the factor theorem, factorise f(x) = x³ − 6x² + 11x − 6 completely.", "عامل مسئلے کی مدد سے ⟨f(x) = x³ − 6x² + 11x − 6⟩ کو مکمل طور پر عاملوں میں تحلیل کیجیے۔",
 "Try x = 1: f(1) = 1 − 6 + 11 − 6 = 0, so (x − 1) is a factor. Dividing, f(x) = (x − 1)(x² − 5x + 6). Factorising the quadratic: x² − 5x + 6 = (x − 2)(x − 3). Therefore f(x) = (x − 1)(x − 2)(x − 3)."),
("6.1", "medium", "If f(x) = x³ + ax² + bx + 6 leaves remainder 8 when divided by (x − 1) and remainder 0 when divided by (x − 2), find a and b.", "اگر ⟨f(x) = x³ + ax² + bx + 6⟩ کو ⟨(x − 1)⟩ سے تقسیم کرنے پر باقی ماندہ ⟨8⟩ اور ⟨(x − 2)⟩ سے تقسیم کرنے پر ⟨0⟩ ہو تو ⟨a⟩ اور ⟨b⟩ معلوم کیجیے۔",
 "f(1) = 1 + a + b + 6 = 8, so a + b = 1. f(2) = 8 + 4a + 2b + 6 = 0, so 4a + 2b = −14, i.e. 2a + b = −7. Subtracting the first from this: a = −8. Then b = 1 − a = 1 − (−8) = 9. So a = −8, b = 9."),
], LONGB=[
("6.3", "medium", "Using synthetic division, divide f(x) = 2x³ − 3x² + 4x − 5 by (x − 2) and state the quotient and remainder.", "سنتھیٹک تقسیم سے ⟨f(x) = 2x³ − 3x² + 4x − 5⟩ کو ⟨(x − 2)⟩ سے تقسیم کیجیے اور خارج قسمت (quotient) اور باقی ماندہ بتائیے۔",
 "Coefficients: 2, −3, 4, −5; divisor root a = 2. Bring down 2. Multiply 2×2 = 4, add to −3 → 1. Multiply 1×2 = 2, add to 4 → 6. Multiply 6×2 = 12, add to −5 → 7. So the quotient is 2x² + x + 6 and the remainder is 7. (Check: f(2) = 16 − 12 + 8 − 5 = 7.)"),
("6.2", "medium", "Factorise f(x) = x³ − 7x + 6 using the factor theorem.", "عامل مسئلے کی مدد سے ⟨f(x) = x³ − 7x + 6⟩ کو عاملوں میں تحلیل کیجیے۔",
 "Try x = 1: f(1) = 1 − 7 + 6 = 0, so (x − 1) is a factor. Dividing, f(x) = (x − 1)(x² + x − 6). Factorise the quadratic: x² + x − 6 = (x + 3)(x − 2). Therefore f(x) = (x − 1)(x − 2)(x + 3)."),
])

# ───────────── Chapter 7: Vectors in Space ─────────────
U[7] = dict(MCQ=[
("7.2", "easy", "The scalar product of the unit vectors î and î (î·î) is:", "وحدانی ویکٹروں ⟨î⟩ اور ⟨î⟩ کا اسکیلر ضرب (⟨î·î⟩) ہے:",
 ["1", "0", "î", "−1"], ["⟨1⟩", "⟨0⟩", "⟨î⟩", "⟨−1⟩"], "î·î = 1 (same unit vectors)."),
("7.3", "medium", "The vector product î × ĵ equals:", "ویکٹر ضرب ⟨î × ĵ⟩ برابر ہے:",
 ["k̂", "−k̂", "î", "0"], ["⟨k̂⟩", "⟨−k̂⟩", "⟨î⟩", "⟨0⟩"], "î × ĵ = k̂ (right-hand rule)."),
("7.2", "medium", "If a = 2î + 3ĵ + k̂ and b = î − ĵ + 2k̂, then a·b is:", "اگر ⟨a = 2î + 3ĵ + k̂⟩ اور ⟨b = î − ĵ + 2k̂⟩ ہوں تو ⟨a·b⟩ ہے:",
 ["1", "7", "6", "−1"], ["⟨1⟩", "⟨7⟩", "⟨6⟩", "⟨−1⟩"], "2×1 + 3×(−1) + 1×2 = 2 − 3 + 2 = 1."),
("7.1", "medium", "The magnitude of the vector 3î + 4ĵ is:", "ویکٹر ⟨3î + 4ĵ⟩ کی مقدار ہے:",
 ["5", "7", "12", "25"], ["⟨5⟩", "⟨7⟩", "⟨12⟩", "⟨25⟩"], "√(3² + 4²) = 5."),
("7.2", "medium", "If a·b = 0 and neither vector is zero, then the vectors are:", "اگر ⟨a·b = 0⟩ ہو اور کوئی ویکٹر صفر نہ ہو تو ویکٹر ہیں:",
 ["perpendicular", "parallel", "equal", "opposite"], ["عمودی", "متوازی", "برابر", "مخالف"], "Zero dot product → perpendicular."),
("7.3", "medium", "The magnitude of a × b is maximum when the angle between a and b is:", "⟨a × b⟩ کی مقدار زیادہ سے زیادہ ہوتی ہے جب ⟨a⟩ اور ⟨b⟩ کے درمیان زاویہ ہو:",
 ["90°", "0°", "180°", "45°"], ["⟨90°⟩", "⟨0°⟩", "⟨180°⟩", "⟨45°⟩"], "|a × b| = ab sin θ, maximum at 90°."),
], SHORT=[
("7.2", "easy", "Define the scalar (dot) product of two vectors and give its geometric meaning.", "دو ویکٹروں کے اسکیلر (ڈاٹ) ضرب کی تعریف اور اس کا ہندسی مفہوم بتائیے۔",
 "The scalar product a·b = |a||b| cos θ, where θ is the angle between the vectors; the result is a scalar. Geometrically it equals the magnitude of one vector times the projection of the other on it."),
("7.2", "medium", "Find a·b if a = î + 2ĵ − k̂ and b = 3î − ĵ + 2k̂.", "اگر ⟨a = î + 2ĵ − k̂⟩ اور ⟨b = 3î − ĵ + 2k̂⟩ ہوں تو ⟨a·b⟩ معلوم کیجیے۔",
 "a·b = (1)(3) + (2)(−1) + (−1)(2) = 3 − 2 − 2 = −1."),
("7.1", "medium", "Find the magnitude and a unit vector in the direction of a = 2î − ĵ + 2k̂.", "⟨a = 2î − ĵ + 2k̂⟩ کی مقدار اور اس کی سمت میں وحدانی ویکٹر معلوم کیجیے۔",
 "|a| = √(2² + (−1)² + 2²) = √(4 + 1 + 4) = √9 = 3. Unit vector = a/|a| = (2î − ĵ + 2k̂)/3 = (2/3)î − (1/3)ĵ + (2/3)k̂."),
("7.2", "medium", "Find the angle between the vectors a = î + ĵ and b = î − ĵ.", "ویکٹروں ⟨a = î + ĵ⟩ اور ⟨b = î − ĵ⟩ کے درمیان زاویہ معلوم کیجیے۔",
 "a·b = (1)(1) + (1)(−1) = 0. Since the dot product is zero, cos θ = 0, so θ = 90°; the vectors are perpendicular."),
("7.3", "medium", "Define the vector (cross) product of two vectors.", "دو ویکٹروں کے ویکٹر (کراس) ضرب کی تعریف کیجیے۔",
 "The vector product a × b has magnitude |a||b| sin θ and direction perpendicular to the plane of a and b given by the right-hand rule; the result is a vector."),
], LONGA=[
("7.3", "medium", "If a = î + 2ĵ + 3k̂ and b = 2î − ĵ + k̂, find a × b and verify that it is perpendicular to a.", "اگر ⟨a = î + 2ĵ + 3k̂⟩ اور ⟨b = 2î − ĵ + k̂⟩ ہوں تو ⟨a × b⟩ معلوم کیجیے اور تصدیق کیجیے کہ یہ ⟨a⟩ پر عمودی ہے۔",
 "a × b = |î ĵ k̂; 1 2 3; 2 −1 1| = î(2×1 − 3×(−1)) − ĵ(1×1 − 3×2) + k̂(1×(−1) − 2×2) = î(2 + 3) − ĵ(1 − 6) + k̂(−1 − 4) = 5î + 5ĵ − 5k̂. Check perpendicularity: (a × b)·a = 5(1) + 5(2) + (−5)(3) = 5 + 10 − 15 = 0, so a × b is perpendicular to a."),
("7.4", "medium", "Define the scalar triple product and use it to find the volume of the parallelepiped with edges a = î, b = ĵ and c = k̂.", "اسکیلر سہ رقمی ضرب (scalar triple product) کی تعریف کیجیے اور اس سے ⟨a = î، b = ĵ، c = k̂⟩ کناروں والے متوازی مستطیلی جسم (parallelepiped) کا حجم معلوم کیجیے۔",
 "The scalar triple product a·(b × c) equals the determinant with the three vectors as rows, and its absolute value is the volume of the parallelepiped formed by the three vectors as edges. For a = î, b = ĵ, c = k̂: a·(b × c) = |1 0 0; 0 1 0; 0 0 1| = 1. So the volume is |1| = 1 cubic unit."),
], LONGB=[
("7.2", "medium", "Find the value of λ for which the vectors a = 2î + λĵ + k̂ and b = î − 2ĵ + 3k̂ are perpendicular.", "⟨λ⟩ کی وہ قیمت معلوم کیجیے جس کے لیے ویکٹر ⟨a = 2î + λĵ + k̂⟩ اور ⟨b = î − 2ĵ + 3k̂⟩ عمودی ہوں۔",
 "Perpendicular vectors have a·b = 0. a·b = (2)(1) + (λ)(−2) + (1)(3) = 2 − 2λ + 3 = 5 − 2λ. Setting 5 − 2λ = 0 gives λ = 5/2."),
("7.1", "medium", "Find a vector of magnitude 6 in the direction of a = î − 2ĵ + 2k̂.", "⟨a = î − 2ĵ + 2k̂⟩ کی سمت میں ⟨6⟩ مقدار والا ویکٹر معلوم کیجیے۔",
 "|a| = √(1 + 4 + 4) = √9 = 3. The unit vector is a/|a| = (î − 2ĵ + 2k̂)/3. A vector of magnitude 6 in this direction is 6 × (unit vector) = 6/3 (î − 2ĵ + 2k̂) = 2î − 4ĵ + 4k̂."),
])

# ───────────── Chapter 8: Fundamental Law of Trigonometry ─────────────
U[8] = dict(MCQ=[
("8.3", "easy", "sin(A + B) equals:", "⟨sin(A + B)⟩ برابر ہے:",
 ["sin A cos B + cos A sin B", "sin A cos B − cos A sin B", "cos A cos B − sin A sin B", "cos A cos B + sin A sin B"], ["⟨sin A cos B + cos A sin B⟩", "⟨sin A cos B − cos A sin B⟩", "⟨cos A cos B − sin A sin B⟩", "⟨cos A cos B + sin A sin B⟩"], "Standard sum formula for sine."),
("8.3", "medium", "cos(A − B) equals:", "⟨cos(A − B)⟩ برابر ہے:",
 ["cos A cos B + sin A sin B", "cos A cos B − sin A sin B", "sin A cos B − cos A sin B", "sin A sin B − cos A cos B"], ["⟨cos A cos B + sin A sin B⟩", "⟨cos A cos B − sin A sin B⟩", "⟨sin A cos B − cos A sin B⟩", "⟨sin A sin B − cos A cos B⟩"], "Fundamental law gives cos(A − B)."),
("8.2", "easy", "sin(90° − θ) equals:", "⟨sin(90° − θ)⟩ برابر ہے:",
 ["cos θ", "sin θ", "−cos θ", "tan θ"], ["⟨cos θ⟩", "⟨sin θ⟩", "⟨−cos θ⟩", "⟨tan θ⟩"], "Allied angle: sin(90° − θ) = cos θ."),
("8.2", "medium", "cos(180° − θ) equals:", "⟨cos(180° − θ)⟩ برابر ہے:",
 ["−cos θ", "cos θ", "−sin θ", "sin θ"], ["⟨−cos θ⟩", "⟨cos θ⟩", "⟨−sin θ⟩", "⟨sin θ⟩"], "In the second quadrant cosine is negative."),
("8.3", "medium", "The value of tan(A + B) is:", "⟨tan(A + B)⟩ کی قیمت ہے:",
 ["(tan A + tan B)/(1 − tan A tan B)", "(tan A − tan B)/(1 + tan A tan B)", "tan A + tan B", "(1 − tan A tan B)/(tan A + tan B)"], ["⟨(tan A + tan B)/(1 − tan A tan B)⟩", "⟨(tan A − tan B)/(1 + tan A tan B)⟩", "⟨tan A + tan B⟩", "⟨(1 − tan A tan B)/(tan A + tan B)⟩"], "Sum formula for tangent."),
("8.2", "easy", "One radian is equal to approximately:", "ایک ریڈین تقریباً برابر ہے:",
 ["57.3°", "60°", "45°", "90°"], ["⟨57.3°⟩", "⟨60°⟩", "⟨45°⟩", "⟨90°⟩"], "1 rad = 180°/π ≈ 57.3°."),
], SHORT=[
("8.1", "medium", "State the fundamental law of trigonometry.", "مثلثیات کا بنیادی قانون (fundamental law) بیان کیجیے۔",
 "The fundamental law of trigonometry states that for any two angles A and B, cos(A − B) = cos A cos B + sin A sin B. All the other sum and difference formulae can be derived from it."),
("8.3", "medium", "Find the exact value of sin 75° using a sum formula.", "ایک جمع فارمولے کی مدد سے ⟨sin 75°⟩ کی صحیح قیمت معلوم کیجیے۔",
 "sin 75° = sin(45° + 30°) = sin 45° cos 30° + cos 45° sin 30° = (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2)."),
("8.2", "easy", "Write the values of sin(180° + θ) and cos(360° − θ).", "⟨sin(180° + θ)⟩ اور ⟨cos(360° − θ)⟩ کی قیمتیں لکھیے۔",
 "sin(180° + θ) = −sin θ; cos(360° − θ) = cos θ."),
("8.3", "medium", "Find cos 105° using cos(60° + 45°).", "⟨cos(60° + 45°)⟩ کی مدد سے ⟨cos 105°⟩ معلوم کیجیے۔",
 "cos 105° = cos(60° + 45°) = cos 60° cos 45° − sin 60° sin 45° = (1/2)(1/√2) − (√3/2)(1/√2) = (1 − √3)/(2√2)."),
("8.2", "medium", "Convert 150° into radians.", "⟨150°⟩ کو ریڈین میں تبدیل کیجیے۔",
 "Angle in radians = degrees × π/180 = 150 × π/180 = 5π/6 radians."),
], LONGA=[
("8.3", "medium", "Prove that sin(A + B) = sin A cos B + cos A sin B.", "ثابت کیجیے کہ ⟨sin(A + B) = sin A cos B + cos A sin B⟩۔",
 "Start from the fundamental law cos(A − B) = cos A cos B + sin A sin B. Replace A by (90° − A): cos(90° − A − B) = cos(90° − A)cos B + sin(90° − A) sin B. Now cos(90° − (A + B)) = sin(A + B), cos(90° − A) = sin A and sin(90° − A) = cos A. Substituting gives sin(A + B) = sin A cos B + cos A sin B."),
("8.3", "medium", "Prove that cos(A + B) = cos A cos B − sin A sin B and hence find cos 120°.", "ثابت کیجیے کہ ⟨cos(A + B) = cos A cos B − sin A sin B⟩ اور اس سے ⟨cos 120°⟩ معلوم کیجیے۔",
 "In the fundamental law cos(A − B) = cos A cos B + sin A sin B, replace B by (−B). Since cos(−B) = cos B and sin(−B) = −sin B, we get cos(A + B) = cos A cos B + sin A(−sin B) = cos A cos B − sin A sin B. For cos 120° = cos(60° + 60°) = cos 60° cos 60° − sin 60° sin 60° = (1/2)(1/2) − (√3/2)(√3/2) = 1/4 − 3/4 = −1/2."),
], LONGB=[
("8.3", "medium", "If sin A = 3/5 and cos B = 5/13, where A and B are acute, find sin(A + B).", "اگر ⟨sin A = 3/5⟩ اور ⟨cos B = 5/13⟩ ہوں، جہاں ⟨A⟩ اور ⟨B⟩ حادہ (acute) ہیں، تو ⟨sin(A + B)⟩ معلوم کیجیے۔",
 "Since A is acute, cos A = √(1 − 9/25) = 4/5. Since B is acute, sin B = √(1 − 25/169) = 12/13. Then sin(A + B) = sin A cos B + cos A sin B = (3/5)(5/13) + (4/5)(12/13) = 15/65 + 48/65 = 63/65."),
("8.2", "medium", "Prove that sin(90° + θ) = cos θ and cos(90° + θ) = −sin θ using the sum formulae.", "جمع فارمولوں سے ثابت کیجیے کہ ⟨sin(90° + θ) = cos θ⟩ اور ⟨cos(90° + θ) = −sin θ⟩۔",
 "sin(90° + θ) = sin 90° cos θ + cos 90° sin θ = (1)cos θ + (0)sin θ = cos θ. cos(90° + θ) = cos 90° cos θ − sin 90° sin θ = (0)cos θ − (1)sin θ = −sin θ."),
])

# ───────────── Chapter 9: Trigonometric Functions ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "The value of sin²θ + cos²θ is:", "⟨sin²θ + cos²θ⟩ کی قیمت ہے:",
 ["1", "0", "2", "sin 2θ"], ["⟨1⟩", "⟨0⟩", "⟨2⟩", "⟨sin 2θ⟩"], "Fundamental identity."),
("9.2", "medium", "sin 2θ equals:", "⟨sin 2θ⟩ برابر ہے:",
 ["2 sin θ cos θ", "2 cos θ", "sin²θ − cos²θ", "2 sin θ"], ["⟨2 sin θ cos θ⟩", "⟨2 cos θ⟩", "⟨sin²θ − cos²θ⟩", "⟨2 sin θ⟩"], "Double angle formula."),
("9.2", "medium", "cos 2θ is equal to:", "⟨cos 2θ⟩ برابر ہے:",
 ["2cos²θ − 1", "2sin²θ − 1", "2 sin θ cos θ", "1 − 2cos²θ"], ["⟨2cos²θ − 1⟩", "⟨2sin²θ − 1⟩", "⟨2 sin θ cos θ⟩", "⟨1 − 2cos²θ⟩"], "cos 2θ = 2cos²θ − 1."),
("9.1", "easy", "1 + tan²θ equals:", "⟨1 + tan²θ⟩ برابر ہے:",
 ["sec²θ", "cosec²θ", "cot²θ", "cos²θ"], ["⟨sec²θ⟩", "⟨cosec²θ⟩", "⟨cot²θ⟩", "⟨cos²θ⟩"], "Pythagorean identity."),
("9.4", "medium", "In any triangle ABC, the law of cosines gives a² equal to:", "کسی بھی مثلث ⟨ABC⟩ میں قانونِ جیب التمام (law of cosines) کے مطابق ⟨a²⟩ برابر ہے:",
 ["b² + c² − 2bc cos A", "b² + c² + 2bc cos A", "b² − c²", "b² + c²"], ["⟨b² + c² − 2bc cos A⟩", "⟨b² + c² + 2bc cos A⟩", "⟨b² − c²⟩", "⟨b² + c²⟩"], "Law of cosines."),
("9.1", "medium", "The value of 2 sin 30° cos 30° is:", "⟨2 sin 30° cos 30°⟩ کی قیمت ہے:",
 ["√3/2", "1/2", "1", "√3"], ["⟨√3/2⟩", "⟨1/2⟩", "⟨1⟩", "⟨√3⟩"], "= sin 60° = √3/2."),
], SHORT=[
("9.1", "easy", "Prove the identity 1 + tan²θ = sec²θ.", "شناخت ⟨1 + tan²θ = sec²θ⟩ ثابت کیجیے۔",
 "Start from sin²θ + cos²θ = 1. Divide every term by cos²θ: sin²θ/cos²θ + cos²θ/cos²θ = 1/cos²θ, i.e. tan²θ + 1 = sec²θ. Hence 1 + tan²θ = sec²θ."),
("9.2", "medium", "Write the double-angle formulae for sin 2θ and cos 2θ.", "⟨sin 2θ⟩ اور ⟨cos 2θ⟩ کے لیے دو زاویہ (double-angle) فارمولے لکھیے۔",
 "sin 2θ = 2 sin θ cos θ. cos 2θ = cos²θ − sin²θ = 2cos²θ − 1 = 1 − 2sin²θ."),
("9.1", "medium", "If sin θ = 4/5 and θ is acute, find cos θ and tan θ.", "اگر ⟨sin θ = 4/5⟩ ہو اور ⟨θ⟩ حادہ ہو تو ⟨cos θ⟩ اور ⟨tan θ⟩ معلوم کیجیے۔",
 "cos θ = √(1 − sin²θ) = √(1 − 16/25) = √(9/25) = 3/5. tan θ = sin θ / cos θ = (4/5)/(3/5) = 4/3."),
("9.3", "medium", "Express 2 sin 3θ cos θ as a sum.", "⟨2 sin 3θ cos θ⟩ کو مجموعے کی صورت میں لکھیے۔",
 "Using 2 sin A cos B = sin(A + B) + sin(A − B): 2 sin 3θ cos θ = sin 4θ + sin 2θ."),
("9.4", "medium", "State the law of sines for a triangle ABC.", "مثلث ⟨ABC⟩ کے لیے قانونِ جیب (law of sines) بیان کیجیے۔",
 "In any triangle ABC with sides a, b, c opposite angles A, B, C: a/sin A = b/sin B = c/sin C = 2R, where R is the circumradius."),
], LONGA=[
("9.2", "medium", "Prove that cos 2θ = 1 − 2 sin²θ and use it to find cos 2θ when sin θ = 1/3.", "ثابت کیجیے کہ ⟨cos 2θ = 1 − 2 sin²θ⟩ اور اس سے ⟨cos 2θ⟩ معلوم کیجیے جب ⟨sin θ = 1/3⟩ ہو۔",
 "From the sum formula, cos 2θ = cos(θ + θ) = cos θ cos θ − sin θ sin θ = cos²θ − sin²θ. Replace cos²θ by (1 − sin²θ): cos 2θ = (1 − sin²θ) − sin²θ = 1 − 2 sin²θ. When sin θ = 1/3: cos 2θ = 1 − 2(1/9) = 1 − 2/9 = 7/9."),
("9.1", "medium", "Prove the identity (1 − cos θ)/sin θ = sin θ/(1 + cos θ).", "شناخت ⟨(1 − cos θ)/sin θ = sin θ/(1 + cos θ)⟩ ثابت کیجیے۔",
 "Take the left side and multiply top and bottom by (1 + cos θ): (1 − cos θ)(1 + cos θ) / [sin θ(1 + cos θ)] = (1 − cos²θ)/[sin θ(1 + cos θ)]. Since 1 − cos²θ = sin²θ, this is sin²θ/[sin θ(1 + cos θ)] = sin θ/(1 + cos θ), which is the right side. Hence proved."),
], LONGB=[
("9.3", "medium", "Prove that sin 3θ = 3 sin θ − 4 sin³θ.", "ثابت کیجیے کہ ⟨sin 3θ = 3 sin θ − 4 sin³θ⟩۔",
 "sin 3θ = sin(2θ + θ) = sin 2θ cos θ + cos 2θ sin θ = (2 sin θ cos θ)cos θ + (1 − 2 sin²θ)sin θ = 2 sin θ cos²θ + sin θ − 2 sin³θ. Replace cos²θ by (1 − sin²θ): = 2 sin θ(1 − sin²θ) + sin θ − 2 sin³θ = 2 sin θ − 2 sin³θ + sin θ − 2 sin³θ = 3 sin θ − 4 sin³θ."),
("9.4", "medium", "In a triangle ABC, a = 7, b = 8 and C = 60°. Find the side c using the law of cosines.", "ایک مثلث ⟨ABC⟩ میں ⟨a = 7، b = 8⟩ اور ⟨C = 60°⟩ ہیں۔ قانونِ جیب التمام سے ضلع ⟨c⟩ معلوم کیجیے۔",
 "By the law of cosines c² = a² + b² − 2ab cos C = 7² + 8² − 2(7)(8)cos 60° = 49 + 64 − 112 × (1/2) = 113 − 56 = 57. So c = √57 ≈ 7.55."),
])

# ───────────── Chapter 10: Graphs of Trigonometric Functions ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "The period of the function sin x is:", "تفاعل ⟨sin x⟩ کا دور (period) ہے:",
 ["2π", "π", "π/2", "4π"], ["⟨2π⟩", "⟨π⟩", "⟨π/2⟩", "⟨4π⟩"], "sin x repeats every 2π."),
("10.1", "easy", "The range of the function cos x is:", "تفاعل ⟨cos x⟩ کا مدی (range) ہے:",
 ["[−1, 1]", "[0, 1]", "(−∞, ∞)", "[0, 2π]"], ["⟨[−1, 1]⟩", "⟨[0, 1]⟩", "⟨(−∞, ∞)⟩", "⟨[0, 2π]⟩"], "Cosine values lie between −1 and 1."),
("10.1", "medium", "The period of tan x is:", "⟨tan x⟩ کا دور ہے:",
 ["π", "2π", "π/2", "3π"], ["⟨π⟩", "⟨2π⟩", "⟨π/2⟩", "⟨3π⟩"], "tan x repeats every π."),
("10.1", "medium", "The period of the function sin 2x is:", "تفاعل ⟨sin 2x⟩ کا دور ہے:",
 ["π", "2π", "4π", "π/2"], ["⟨π⟩", "⟨2π⟩", "⟨4π⟩", "⟨π/2⟩"], "Period of sin bx = 2π/b = 2π/2 = π."),
("10.3", "medium", "The domain of the inverse function sin⁻¹x is:", "معکوس تفاعل ⟨sin⁻¹x⟩ کا میدان (domain) ہے:",
 ["[−1, 1]", "[−π/2, π/2]", "all reals", "[0, π]"], ["⟨[−1, 1]⟩", "⟨[−π/2, π/2]⟩", "تمام حقیقی اعداد", "⟨[0, π]⟩"], "Domain of sin⁻¹ is [−1, 1]."),
("10.1", "easy", "The maximum value of the function cos x is:", "تفاعل ⟨cos x⟩ کی زیادہ سے زیادہ قیمت ہے:",
 ["1", "0", "−1", "2π"], ["⟨1⟩", "⟨0⟩", "⟨−1⟩", "⟨2π⟩"], "cos x reaches a maximum of 1."),
], SHORT=[
("10.1", "easy", "Write the domain and range of y = sin x.", "⟨y = sin x⟩ کا میدان (domain) اور مدی (range) لکھیے۔",
 "Domain: all real numbers (−∞, ∞). Range: [−1, 1]. Its period is 2π."),
("10.1", "medium", "Find the period of (a) cos 3x and (b) tan 2x.", "⟨(a) cos 3x⟩ اور ⟨(b) tan 2x⟩ کا دور معلوم کیجیے۔",
 "(a) Period of cos bx = 2π/b = 2π/3. (b) Period of tan bx = π/b = π/2."),
("10.1", "medium", "State the maximum and minimum values of y = 3 sin x and the values of x (in [0, 2π]) where they occur.", "⟨y = 3 sin x⟩ کی زیادہ سے زیادہ اور کم سے کم قیمتیں اور وہ ⟨x⟩ (⟨[0, 2π]⟩ میں) بتائیے جہاں یہ واقع ہوتی ہیں۔",
 "Since sin x lies between −1 and 1, the maximum of 3 sin x is 3 (at x = π/2) and the minimum is −3 (at x = 3π/2)."),
("10.3", "medium", "Write the domain and range of y = cos⁻¹x.", "⟨y = cos⁻¹x⟩ کا میدان اور مدی لکھیے۔",
 "Domain: [−1, 1]. Range (principal values): [0, π]."),
("10.1", "medium", "What is meant by a periodic function? Give the period of sin x and cos x.", "دوری (periodic) تفاعل سے کیا مراد ہے؟ ⟨sin x⟩ اور ⟨cos x⟩ کا دور بتائیے۔",
 "A periodic function repeats its values after a fixed interval called its period: f(x + T) = f(x). Both sin x and cos x are periodic with period 2π."),
], LONGA=[
("10.2", "medium", "Describe how to draw the graph of y = sin x for 0 ≤ x ≤ 2π, giving its key features.", "⟨0 ≤ x ≤ 2π⟩ کے لیے ⟨y = sin x⟩ کا گراف بنانے کا طریقہ اور اس کی اہم خصوصیات بیان کیجیے۔",
 "Make a table of values at x = 0, π/2, π, 3π/2, 2π, giving y = 0, 1, 0, −1, 0. Plot these points and join them with a smooth curve. Key features: the curve starts at the origin, rises to a maximum of 1 at x = π/2, falls back to 0 at x = π, reaches a minimum of −1 at x = 3π/2, and returns to 0 at x = 2π. The domain is all reals, the range is [−1, 1], and the function is periodic with period 2π."),
("10.1", "medium", "Compare the graphs of y = sin x and y = cos x, stating their periods, ranges and the shift between them.", "⟨y = sin x⟩ اور ⟨y = cos x⟩ کے گرافوں کا موازنہ کیجیے، ان کے دور، مدی اور ان کے درمیان کھسکاؤ (shift) بیان کیجیے۔",
 "Both y = sin x and y = cos x are smooth wave-like curves with the same shape, period 2π and range [−1, 1]. The sine curve passes through the origin (0, 0) and the cosine curve through (0, 1). The cosine graph is the sine graph shifted to the left by π/2, so cos x = sin(x + π/2). Where one is at a maximum the other is zero, and both oscillate between +1 and −1."),
], LONGB=[
("10.1", "medium", "Find the period, amplitude and range of y = 2 cos 3x.", "⟨y = 2 cos 3x⟩ کا دور، سعت (amplitude) اور مدی معلوم کیجیے۔",
 "For y = a cos bx: the amplitude is |a| = 2, the period is 2π/b = 2π/3, and the range is [−a, a] = [−2, 2]. So the curve oscillates between −2 and 2 and repeats every 2π/3."),
("10.3", "medium", "Evaluate (a) sin⁻¹(1/2) and (b) cos⁻¹(−1), giving principal values in radians.", "⟨(a) sin⁻¹(1/2)⟩ اور ⟨(b) cos⁻¹(−1)⟩ کی قیمت (اصولی قیمت، ریڈین میں) معلوم کیجیے۔",
 "(a) sin⁻¹(1/2) is the angle in [−π/2, π/2] whose sine is 1/2, which is π/6. (b) cos⁻¹(−1) is the angle in [0, π] whose cosine is −1, which is π."),
])

# ───────────── Chapter 11: Permutation and Combination ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "The value of 5! is:", "⟨5!⟩ کی قیمت ہے:",
 ["120", "25", "60", "20"], ["⟨120⟩", "⟨25⟩", "⟨60⟩", "⟨20⟩"], "5! = 5×4×3×2×1 = 120."),
("11.2", "medium", "The number of permutations of n different things taken r at a time is:", "⟨n⟩ مختلف اشیاء میں سے ⟨r⟩ کو بیک وقت لے کر ترتیبوں (permutations) کی تعداد ہے:",
 ["n!/(n − r)!", "n!/(r!(n − r)!)", "r!/(n − r)!", "n!/r!"], ["⟨n!/(n − r)!⟩", "⟨n!/(r!(n − r)!)⟩", "⟨r!/(n − r)!⟩", "⟨n!/r!⟩"], "nPr = n!/(n − r)!."),
("11.3", "medium", "The number of combinations of n things taken r at a time is:", "⟨n⟩ اشیاء میں سے ⟨r⟩ کو بیک وقت لے کر امتزاج (combinations) کی تعداد ہے:",
 ["n!/(r!(n − r)!)", "n!/(n − r)!", "r!/n!", "n! r!"], ["⟨n!/(r!(n − r)!)⟩", "⟨n!/(n − r)!⟩", "⟨r!/n!⟩", "⟨n! r!⟩"], "nCr = n!/(r!(n − r)!)."),
("11.2", "medium", "The value of ⁶P₂ is:", "⟨⁶P₂⟩ کی قیمت ہے:",
 ["30", "15", "36", "720"], ["⟨30⟩", "⟨15⟩", "⟨36⟩", "⟨720⟩"], "6P2 = 6!/4! = 6×5 = 30."),
("11.3", "medium", "The value of ⁵C₃ is:", "⟨⁵C₃⟩ کی قیمت ہے:",
 ["10", "15", "20", "60"], ["⟨10⟩", "⟨15⟩", "⟨20⟩", "⟨60⟩"], "5C3 = 10."),
("11.1", "easy", "The value of 0! is:", "⟨0!⟩ کی قیمت ہے:",
 ["1", "0", "undefined", "∞"], ["⟨1⟩", "⟨0⟩", "غیر معین", "⟨∞⟩"], "By definition 0! = 1."),
], SHORT=[
("11.1", "easy", "Define a permutation and a combination, and state the key difference.", "ترتیب (permutation) اور امتزاج (combination) کی تعریف کیجیے اور بنیادی فرق بتائیے۔",
 "A permutation is an arrangement of objects in which order matters; a combination is a selection in which order does not matter. For example, choosing 2 letters from A, B, C: permutations count AB and BA separately, combinations count them as one."),
("11.2", "medium", "In how many ways can 4 books be arranged on a shelf?", "⟨4⟩ کتابوں کو ایک شیلف پر کتنے طریقوں سے ترتیب دیا جا سکتا ہے؟",
 "The number of arrangements = 4! = 4 × 3 × 2 × 1 = 24 ways."),
("11.2", "medium", "How many 3-digit numbers can be formed from the digits 1, 2, 3, 4, 5 without repetition?", "ہندسوں ⟨1، 2، 3، 4، 5⟩ سے بغیر تکرار کے کتنے تین ہندسی اعداد بنائے جا سکتے ہیں؟",
 "This is a permutation: ⁵P₃ = 5!/(5 − 3)! = 5 × 4 × 3 = 60 numbers."),
("11.3", "medium", "In how many ways can a committee of 3 be chosen from 7 people?", "⟨7⟩ افراد میں سے ⟨3⟩ کی کمیٹی کتنے طریقوں سے چنی جا سکتی ہے؟",
 "Order does not matter, so this is a combination: ⁷C₃ = 7!/(3!4!) = (7 × 6 × 5)/(3 × 2 × 1) = 35 ways."),
("11.3", "medium", "Show that ⁸C₅ = ⁸C₃.", "ظاہر کیجیے کہ ⟨⁸C₅ = ⁸C₃⟩۔",
 "By the property nCr = nC(n − r): ⁸C₅ = ⁸C(8 − 5) = ⁸C₃. Numerically ⁸C₃ = (8 × 7 × 6)/(3 × 2 × 1) = 56 = ⁸C₅."),
], LONGA=[
("11.2", "medium", "In how many ways can the letters of the word 'EQUATION' be arranged? How many of these begin with a vowel?", "لفظ ⟨'EQUATION'⟩ کے حروف کو کتنے طریقوں سے ترتیب دیا جا سکتا ہے؟ ان میں سے کتنے کسی حرفِ علت (vowel) سے شروع ہوتے ہیں؟",
 "'EQUATION' has 8 different letters, so the total arrangements = 8! = 40320. The vowels are E, U, A, I, O (5 of them). If an arrangement must begin with a vowel, choose the first letter in 5 ways and arrange the remaining 7 letters in 7! = 5040 ways. So the number beginning with a vowel = 5 × 7! = 5 × 5040 = 25200."),
("11.3", "medium", "From 6 men and 4 women, in how many ways can a committee of 5 be formed that contains exactly 3 men and 2 women?", "⟨6⟩ مردوں اور ⟨4⟩ عورتوں میں سے ⟨5⟩ کی کمیٹی کتنے طریقوں سے بنائی جا سکتی ہے جس میں بالکل ⟨3⟩ مرد اور ⟨2⟩ عورتیں ہوں؟",
 "Choose 3 men from 6: ⁶C₃ = 20. Choose 2 women from 4: ⁴C₂ = 6. Since both choices must be made together, multiply: 20 × 6 = 120 ways."),
], LONGB=[
("11.1", "medium", "State the fundamental principle of counting and use it to find how many 4-digit even numbers can be formed from 1, 2, 3, 4, 5 without repetition.", "گنتی کا بنیادی اصول بیان کیجیے اور اس سے معلوم کیجیے کہ ⟨1، 2، 3، 4، 5⟩ سے بغیر تکرار کے کتنے چار ہندسی جفت (even) اعداد بنائے جا سکتے ہیں۔",
 "The fundamental principle of counting: if one task can be done in m ways and another in n ways, then both together can be done in m × n ways. For a 4-digit even number the last digit must be even (2 or 4), giving 2 choices. The remaining three positions are filled from the other 4 digits without repetition: 4 × 3 × 2 = 24 ways. So the total = 2 × 24 = 48 even numbers."),
("11.3", "medium", "Prove that nCr = nC(n − r) and verify it for n = 9, r = 2.", "ثابت کیجیے کہ ⟨nCr = nC(n − r)⟩ اور اسے ⟨n = 9، r = 2⟩ کے لیے جانچیے۔",
 "nCr = n!/(r!(n − r)!). Replacing r by (n − r): nC(n − r) = n!/((n − r)!(n − (n − r))!) = n!/((n − r)! r!), which is the same expression. Hence nCr = nC(n − r). Verify for n = 9, r = 2: ⁹C₂ = (9 × 8)/(2 × 1) = 36 and ⁹C₇ = 9!/(7!2!) = (9 × 8)/2 = 36. Both equal 36."),
])

# ───────────── Chapter 12: Laws of Probability ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "The probability of a certain (sure) event is:", "کسی یقینی (sure) واقعے کا امکان ہے:",
 ["1", "0", "0.5", "∞"], ["⟨1⟩", "⟨0⟩", "⟨0.5⟩", "⟨∞⟩"], "A sure event has probability 1."),
("12.1", "easy", "The probability of getting a head when a fair coin is tossed is:", "ایک منصفانہ سکہ اچھالنے پر چِت (head) آنے کا امکان ہے:",
 ["1/2", "1", "1/4", "2"], ["⟨1/2⟩", "⟨1⟩", "⟨1/4⟩", "⟨2⟩"], "One favourable out of two outcomes."),
("12.1", "medium", "When a die is rolled, the probability of getting an even number is:", "ایک پانسہ (die) پھینکنے پر جفت عدد آنے کا امکان ہے:",
 ["1/2", "1/3", "1/6", "2/3"], ["⟨1/2⟩", "⟨1/3⟩", "⟨1/6⟩", "⟨2/3⟩"], "Even numbers 2,4,6 → 3/6 = 1/2."),
("12.2", "medium", "For mutually exclusive events A and B, P(A ∪ B) equals:", "باہم مانع (mutually exclusive) واقعات ⟨A⟩ اور ⟨B⟩ کے لیے ⟨P(A ∪ B)⟩ برابر ہے:",
 ["P(A) + P(B)", "P(A) P(B)", "P(A) − P(B)", "P(A) + P(B) − P(A∩B)"], ["⟨P(A) + P(B)⟩", "⟨P(A) P(B)⟩", "⟨P(A) − P(B)⟩", "⟨P(A) + P(B) − P(A∩B)⟩"], "Mutually exclusive: P(A∩B) = 0."),
("12.3", "medium", "For two independent events A and B, P(A ∩ B) equals:", "دو آزاد (independent) واقعات ⟨A⟩ اور ⟨B⟩ کے لیے ⟨P(A ∩ B)⟩ برابر ہے:",
 ["P(A) P(B)", "P(A) + P(B)", "P(A)/P(B)", "P(A) − P(B)"], ["⟨P(A) P(B)⟩", "⟨P(A) + P(B)⟩", "⟨P(A)/P(B)⟩", "⟨P(A) − P(B)⟩"], "Independent events: multiply probabilities."),
("12.1", "medium", "The probability of drawing a king from a standard pack of 52 cards is:", "⟨52⟩ پتوں کی معیاری گڈی سے بادشاہ (king) نکالنے کا امکان ہے:",
 ["4/52", "1/52", "13/52", "12/52"], ["⟨4/52⟩", "⟨1/52⟩", "⟨13/52⟩", "⟨12/52⟩"], "There are 4 kings in 52 cards."),
], SHORT=[
("12.1", "easy", "Define probability of an event and state its range of values.", "کسی واقعے کے امکان کی تعریف کیجیے اور اس کی قیمتوں کا مدی (range) بتائیے۔",
 "The probability of an event = (number of favourable outcomes) ÷ (total number of equally likely outcomes). Its value always lies between 0 and 1 (0 for an impossible event, 1 for a certain event)."),
("12.1", "medium", "A die is rolled. Find the probability of getting a number greater than 4.", "ایک پانسہ پھینکا جاتا ہے۔ ⟨4⟩ سے بڑا عدد آنے کا امکان معلوم کیجیے۔",
 "Favourable outcomes are 5 and 6 (2 outcomes) out of 6. Probability = 2/6 = 1/3."),
("12.2", "medium", "State the addition law of probability for two events A and B.", "دو واقعات ⟨A⟩ اور ⟨B⟩ کے لیے امکان کا جمع قانون (addition law) بیان کیجیے۔",
 "For any two events, P(A ∪ B) = P(A) + P(B) − P(A ∩ B). If A and B are mutually exclusive, P(A ∩ B) = 0, so P(A ∪ B) = P(A) + P(B)."),
("12.3", "medium", "A coin is tossed and a die is rolled. Find the probability of a head and a six.", "ایک سکہ اچھالا اور ایک پانسہ پھینکا جاتا ہے۔ چِت (head) اور چھکا (six) آنے کا امکان معلوم کیجیے۔",
 "The two events are independent. P(head) = 1/2 and P(six) = 1/6, so P(head and six) = 1/2 × 1/6 = 1/12."),
("12.1", "medium", "A card is drawn from a pack of 52. Find the probability that it is a red card.", "⟨52⟩ پتوں کی گڈی سے ایک پتا نکالا جاتا ہے۔ اس کے سرخ (red) ہونے کا امکان معلوم کیجیے۔",
 "There are 26 red cards (hearts and diamonds) out of 52. Probability = 26/52 = 1/2."),
], LONGA=[
("12.2", "medium", "State the addition law of probability and use it: a card is drawn from 52; find the probability it is a king or a heart.", "امکان کا جمع قانون بیان کیجیے اور اسے استعمال کیجیے: ⟨52⟩ پتوں سے ایک پتا نکالا جاتا ہے؛ اس کے بادشاہ (king) یا پان (heart) ہونے کا امکان معلوم کیجیے۔",
 "The addition law: P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Let A = king, B = heart. P(A) = 4/52, P(B) = 13/52, and P(A ∩ B) = 1/52 (the king of hearts). So P(king or heart) = 4/52 + 13/52 − 1/52 = 16/52 = 4/13."),
("12.3", "medium", "State the multiplication law of probability and apply it: a bag has 5 red and 3 green balls; two balls are drawn one after another without replacement. Find the probability that both are red.", "امکان کا ضرب قانون (multiplication law) بیان کیجیے اور اسے لاگو کیجیے: ایک تھیلے میں ⟨5⟩ سرخ اور ⟨3⟩ سبز گیندیں ہیں؛ دو گیندیں بغیر واپسی کے یکے بعد دیگرے نکالی جاتی ہیں۔ دونوں کے سرخ ہونے کا امکان معلوم کیجیے۔",
 "The multiplication law for dependent events: P(A and B) = P(A) × P(B | A). P(first red) = 5/8. After removing one red, 4 red remain out of 7, so P(second red | first red) = 4/7. Therefore P(both red) = 5/8 × 4/7 = 20/56 = 5/14."),
], LONGB=[
("12.1", "medium", "Two dice are thrown together. Find the probability that the sum of the numbers shown is 7.", "دو پانسے اکٹھے پھینکے جاتے ہیں۔ آنے والے اعداد کا مجموعہ ⟨7⟩ ہونے کا امکان معلوم کیجیے۔",
 "The total number of outcomes is 6 × 6 = 36. The outcomes giving a sum of 7 are (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) — 6 outcomes. So the probability = 6/36 = 1/6."),
("12.3", "medium", "The probability that a student passes Mathematics is 0.8 and that she passes Physics is 0.7. If the two events are independent, find the probability that she passes both and the probability that she passes at least one.", "ایک طالبہ کے ریاضی میں کامیاب ہونے کا امکان ⟨0.8⟩ اور طبیعیات میں ⟨0.7⟩ ہے۔ اگر دونوں واقعات آزاد ہوں تو دونوں میں کامیابی اور کم از کم ایک میں کامیابی کا امکان معلوم کیجیے۔",
 "For independent events, P(both) = P(Maths) × P(Physics) = 0.8 × 0.7 = 0.56. P(at least one) = P(Maths) + P(Physics) − P(both) = 0.8 + 0.7 − 0.56 = 0.94."),
])
