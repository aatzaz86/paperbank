"""Sindh boards Mathematics 9 (STBB Mathematics IX Science Group, Sindh revised curriculum; units as in the ZUEB Grade IX
Mathematics exam syllabus 2025), units 1-8. MCQ: (sec, diff, q, q_ur, [correct, w, w, w], [ur...], why).
SHORT (5 marks, worked question): (sec, diff, q, q_ur, ans). LONG unused (empty)."""

U = {}

U[1] = dict(MCQ=[
("1.1", "easy", "√2 is a/an:", "⟨√2⟩ ہے:",
 ["Irrational number", "Rational number", "Natural number", "Whole number"], ["غیر ناطق عدد", "ناطق عدد", "طبعی عدد", "مکمل عدد"], "Non-terminating, non-recurring decimal."),
("1.1", "medium", "The property a + b = b + a is called the:", "خاصیت ⟨a + b = b + a⟩ کہلاتی ہے:",
 ["Commutative property of addition", "Associative property of addition", "Distributive property", "Additive identity"], ["جمع کی خاصیتِ مبادلہ", "جمع کی خاصیتِ تلازم", "خاصیتِ تقسیم", "جمعی ذاتی عنصر"], "Order does not matter."),
("1.2", "medium", "In ⁿ√a, n is called the:", "⟨ⁿ√a⟩ میں ⟨n⟩ کہلاتا ہے:",
 ["Index", "Radicand", "Radical", "Base of the power"], ["قوت نما (انڈیکس)", "ریڈیکنڈ", "ریڈیکل", "اساس"], "a is the radicand."),
("1.3", "medium", "The value of (27)^(2/3) is:", "⟨(27)^(2/3)⟩ کی قیمت ہے:",
 ["9", "3", "18", "6"], ["⟨9⟩", "⟨3⟩", "⟨18⟩", "⟨6⟩"], "(∛27)² = 3² = 9."),
("1.3", "easy", "a⁰ (a ≠ 0) equals:", "⟨a⁰ (a ≠ 0)⟩ برابر ہے:",
 ["1", "0", "a", "Undefined"], ["⟨1⟩", "⟨0⟩", "⟨a⟩", "غیر معین"], "Zero exponent law."),
("1.4", "easy", "The value of i² is:", "⟨i²⟩ کی قیمت ہے:",
 ["−1", "1", "i", "0"], ["⟨−1⟩", "⟨1⟩", "⟨i⟩", "⟨0⟩"], "i = √−1."),
("1.4", "medium", "The conjugate of 3 − 4i is:", "⟨3 − 4i⟩ کا مزدوج (کونجوگیٹ) ہے:",
 ["3 + 4i", "−3 + 4i", "−3 − 4i", "4 − 3i"], ["⟨3 + 4i⟩", "⟨−3 + 4i⟩", "⟨−3 − 4i⟩", "⟨4 − 3i⟩"], "Change the sign of the imaginary part."),
("1.4", "medium", "The value of i¹⁰ is:", "⟨i¹⁰⟩ کی قیمت ہے:",
 ["−1", "1", "i", "−i"], ["⟨−1⟩", "⟨1⟩", "⟨i⟩", "⟨−i⟩"], "i¹⁰ = (i²)⁵ = −1."),
], SHORT=[
("1.3", "medium", "Simplify using laws of exponents: (2⁵ × 3⁴ × 2⁻²) ÷ (6² × 3)", "قوت نما کے قوانین سے مختصر کیجیے: ⟨(2⁵ × 3⁴ × 2⁻²) ÷ (6² × 3)⟩",
 "Numerator = 2³ × 3⁴; denominator = 2² × 3² × 3 = 2² × 3³. Result = 2¹ × 3¹ = 6."),
("1.4", "medium", "If z₁ = 2 + 3i and z₂ = 1 − i, find (a) z₁ + z₂ (b) z₁z₂ (c) z₁/z₂.", "اگر ⟨z₁ = 2 + 3i⟩ اور ⟨z₂ = 1 − i⟩ ہوں تو معلوم کیجیے: (الف) ⟨z₁ + z₂⟩ (ب) ⟨z₁z₂⟩ (ج) ⟨z₁/z₂⟩",
 "(a) 3 + 2i. (b) (2 + 3i)(1 − i) = 2 − 2i + 3i − 3i² = 5 + i. (c) (2 + 3i)(1 + i)/((1 − i)(1 + i)) = (2 + 2i + 3i − 3)/2 = (−1 + 5i)/2 = −1/2 + (5/2)i."),
("1.1", "easy", "Name the property used: (a) 3(x + y) = 3x + 3y (b) 5 × 1/5 = 1 (c) a + 0 = a (d) (ab)c = a(bc) (e) if a > b then a + c > b + c.", "استعمال شدہ خاصیت کا نام لکھیے: (الف) ⟨3(x + y) = 3x + 3y⟩ (ب) ⟨5 × 1/5 = 1⟩ (ج) ⟨a + 0 = a⟩ (د) ⟨(ab)c = a(bc)⟩ (ہ) اگر ⟨a > b⟩ تو ⟨a + c > b + c⟩",
 "(a) Distributive property of multiplication over addition. (b) Multiplicative inverse. (c) Additive identity. (d) Associative property of multiplication. (e) Additive property of inequality."),
("1.2", "medium", "Simplify: ∛(−125/64) and express √(18) × √(8) in simplest form.", "مختصر کیجیے: ⟨∛(−125/64)⟩ اور ⟨√(18) × √(8)⟩ کو سادہ ترین شکل میں لکھیے۔",
 "∛(−125/64) = −5/4. √18 × √8 = √144 = 12."),
], LONG=[])

U[2] = dict(MCQ=[
("2.1", "easy", "If a : b = c : d, then a, b, c, d are said to be in:", "اگر ⟨a : b = c : d⟩ ہو تو ⟨a, b, c, d⟩ کہلاتے ہیں:",
 ["Proportion", "Continued ratio", "Variation", "Inverse ratio"], ["تناسب میں", "مسلسل نسبت میں", "تغیر میں", "معکوس نسبت میں"], "Equality of two ratios."),
("2.1", "medium", "The fourth proportional to 2, 3, 4 is:", "⟨2, 3, 4⟩ کا چوتھا متناسب ہے:",
 ["6", "8", "5", "12"], ["⟨6⟩", "⟨8⟩", "⟨5⟩", "⟨12⟩"], "2 : 3 = 4 : x, x = 6."),
("2.1", "medium", "The mean proportional between 4 and 9 is:", "⟨4⟩ اور ⟨9⟩ کا وسطی متناسب ہے:",
 ["±6", "±13", "±36", "±5"], ["⟨±6⟩", "⟨±13⟩", "⟨±36⟩", "⟨±5⟩"], "x² = 36."),
("2.1", "medium", "A line parallel to one side of a triangle divides the other two sides:", "مثلث کے ایک ضلع کے متوازی خط باقی دو اضلاع کو تقسیم کرتا ہے:",
 ["Proportionally", "Equally always", "At right angles", "In the ratio 2 : 1 always"], ["متناسب طور پر", "ہمیشہ برابر", "قائمہ زاویے پر", "ہمیشہ ⟨2 : 1⟩ کی نسبت میں"], "Basic proportionality theorem."),
], SHORT=[
("2.1", "medium", "Find x if 3 : x = 12 : 20. Also find the third proportional to 4 and 6.", "⟨x⟩ معلوم کیجیے اگر ⟨3 : x = 12 : 20⟩ ہو۔ ⟨4⟩ اور ⟨6⟩ کا تیسرا متناسب بھی معلوم کیجیے۔",
 "12x = 60, x = 5. Third proportional: 4 : 6 = 6 : x, 4x = 36, x = 9."),
("2.1", "medium", "In ΔABC, DE ∥ BC with D on AB and E on AC. If AD = 3 cm, DB = 2 cm and AE = 4.5 cm, find EC.", "⟨ΔABC⟩ میں ⟨DE ∥ BC⟩ ہے جہاں ⟨D⟩ ضلع ⟨AB⟩ پر اور ⟨E⟩ ضلع ⟨AC⟩ پر ہے۔ اگر ⟨AD = 3 cm⟩، ⟨DB = 2 cm⟩ اور ⟨AE = 4.5 cm⟩ ہوں تو ⟨EC⟩ معلوم کیجیے۔",
 "By the basic proportionality theorem AD/DB = AE/EC: 3/2 = 4.5/EC, EC = 4.5 × 2 ÷ 3 = 3 cm."),
], LONG=[])

U[3] = dict(MCQ=[
("3.1", "easy", "The degree of the polynomial 3x⁴ + 2x² − 7 is:", "کثیر رقمی ⟨3x⁴ + 2x² − 7⟩ کا درجہ ہے:",
 ["4", "2", "3", "7"], ["⟨4⟩", "⟨2⟩", "⟨3⟩", "⟨7⟩"], "Highest power."),
("3.2", "medium", "(a + b)² − (a − b)² equals:", "⟨(a + b)² − (a − b)²⟩ برابر ہے:",
 ["4ab", "2ab", "2(a² + b²)", "0"], ["⟨4ab⟩", "⟨2ab⟩", "⟨2(a² + b²)⟩", "⟨0⟩"], "Expand both."),
("3.2", "medium", "If a + b = 5 and ab = 6, then a² + b² equals:", "اگر ⟨a + b = 5⟩ اور ⟨ab = 6⟩ ہوں تو ⟨a² + b²⟩ برابر ہے:",
 ["13", "25", "19", "37"], ["⟨13⟩", "⟨25⟩", "⟨19⟩", "⟨37⟩"], "25 − 12."),
("3.2", "medium", "a³ + b³ equals:", "⟨a³ + b³⟩ برابر ہے:",
 ["(a + b)(a² − ab + b²)", "(a − b)(a² + ab + b²)", "(a + b)³", "(a + b)(a² + b²)"], ["⟨(a + b)(a² − ab + b²)⟩", "⟨(a − b)(a² + ab + b²)⟩", "⟨(a + b)³⟩", "⟨(a + b)(a² + b²)⟩"], "Sum of cubes."),
("3.3", "easy", "Which of the following is a surd?", "ان میں سے کون سا سرڈ ہے؟",
 ["√5", "√16", "∛27", "√(9/4)"], ["⟨√5⟩", "⟨√16⟩", "⟨∛27⟩", "⟨√(9/4)⟩"], "Irrational root of a rational number."),
("3.4", "medium", "The rationalising factor of 1/(√3 + √2) is:", "⟨1/(√3 + √2)⟩ کا ناطق بنانے والا جزو ہے:",
 ["√3 − √2", "√3 + √2", "√6", "3 − 2"], ["⟨√3 − √2⟩", "⟨√3 + √2⟩", "⟨√6⟩", "⟨3 − 2⟩"], "Conjugate surd."),
("3.2", "medium", "If x + 1/x = 3, then x² + 1/x² equals:", "اگر ⟨x + 1/x = 3⟩ ہو تو ⟨x² + 1/x²⟩ برابر ہے:",
 ["7", "9", "11", "5"], ["⟨7⟩", "⟨9⟩", "⟨11⟩", "⟨5⟩"], "9 − 2."),
("3.1", "easy", "An algebraic expression with three terms is called a:", "تین ارکان والی الجبری عبارت کہلاتی ہے:",
 ["Trinomial", "Binomial", "Monomial", "Polynomial of degree 3"], ["سہ رقمی", "دو رقمی", "یک رقمی", "تیسرے درجے کی کثیر رقمی"], "Tri = three."),
], SHORT=[
("3.2", "medium", "If x − 1/x = 4, find (a) x² + 1/x² (b) x⁴ + 1/x⁴.", "اگر ⟨x − 1/x = 4⟩ ہو تو معلوم کیجیے: (الف) ⟨x² + 1/x²⟩ (ب) ⟨x⁴ + 1/x⁴⟩",
 "(a) Square: x² − 2 + 1/x² = 16, so x² + 1/x² = 18. (b) Square again: x⁴ + 2 + 1/x⁴ = 324, so x⁴ + 1/x⁴ = 322."),
("3.2", "medium", "If a + b + c = 12 and a² + b² + c² = 64, find ab + bc + ca.", "اگر ⟨a + b + c = 12⟩ اور ⟨a² + b² + c² = 64⟩ ہوں تو ⟨ab + bc + ca⟩ معلوم کیجیے۔",
 "(a + b + c)² = a² + b² + c² + 2(ab + bc + ca): 144 = 64 + 2(ab + bc + ca), so ab + bc + ca = 40."),
("3.4", "medium", "Rationalise the denominator and simplify: (√5 + √3)/(√5 − √3).", "مخرج کو ناطق بنا کر مختصر کیجیے: ⟨(√5 + √3)/(√5 − √3)⟩",
 "Multiply by (√5 + √3)/(√5 + √3): (√5 + √3)²/(5 − 3) = (5 + 3 + 2√15)/2 = (8 + 2√15)/2 = 4 + √15."),
("3.2", "medium", "If x + y = 7 and xy = 12, find x³ + y³.", "اگر ⟨x + y = 7⟩ اور ⟨xy = 12⟩ ہوں تو ⟨x³ + y³⟩ معلوم کیجیے۔",
 "x³ + y³ = (x + y)³ − 3xy(x + y) = 343 − 3 × 12 × 7 = 343 − 252 = 91."),
("3.4", "hard", "If x = 2 + √3, find x + 1/x and x² + 1/x².", "اگر ⟨x = 2 + √3⟩ ہو تو ⟨x + 1/x⟩ اور ⟨x² + 1/x²⟩ معلوم کیجیے۔",
 "1/x = 1/(2 + √3) = (2 − √3)/(4 − 3) = 2 − √3. x + 1/x = 4. x² + 1/x² = (x + 1/x)² − 2 = 16 − 2 = 14."),
], LONG=[])

U[4] = dict(MCQ=[
("4.1", "easy", "The factors of x² − 9 are:", "⟨x² − 9⟩ کے اجزائے ضربی ہیں:",
 ["(x − 3)(x + 3)", "(x − 3)²", "(x + 3)²", "(x − 9)(x + 1)"], ["⟨(x − 3)(x + 3)⟩", "⟨(x − 3)²⟩", "⟨(x + 3)²⟩", "⟨(x − 9)(x + 1)⟩"], "Difference of squares."),
("4.1", "medium", "The factors of x² + 5x + 6 are:", "⟨x² + 5x + 6⟩ کے اجزائے ضربی ہیں:",
 ["(x + 2)(x + 3)", "(x + 1)(x + 6)", "(x − 2)(x − 3)", "(x + 5)(x + 1)"], ["⟨(x + 2)(x + 3)⟩", "⟨(x + 1)(x + 6)⟩", "⟨(x − 2)(x − 3)⟩", "⟨(x + 5)(x + 1)⟩"], "2 × 3 = 6, 2 + 3 = 5."),
("4.2", "medium", "The remainder when x³ − 2x + 1 is divided by x − 1 is:", "⟨x³ − 2x + 1⟩ کو ⟨x − 1⟩ سے تقسیم کرنے پر باقی ہے:",
 ["0", "1", "2", "−1"], ["⟨0⟩", "⟨1⟩", "⟨2⟩", "⟨−1⟩"], "p(1) = 1 − 2 + 1 = 0."),
("4.2", "medium", "If x − 2 is a factor of x² + kx − 6, then k equals:", "اگر ⟨x − 2⟩، ⟨x² + kx − 6⟩ کا جزو ضربی ہو تو ⟨k⟩ برابر ہے:",
 ["1", "−1", "2", "3"], ["⟨1⟩", "⟨−1⟩", "⟨2⟩", "⟨3⟩"], "4 + 2k − 6 = 0."),
("4.1", "medium", "The factors of a³ − 8 are:", "⟨a³ − 8⟩ کے اجزائے ضربی ہیں:",
 ["(a − 2)(a² + 2a + 4)", "(a + 2)(a² − 2a + 4)", "(a − 2)³", "(a − 2)(a² + 4)"], ["⟨(a − 2)(a² + 2a + 4)⟩", "⟨(a + 2)(a² − 2a + 4)⟩", "⟨(a − 2)³⟩", "⟨(a − 2)(a² + 4)⟩"], "Difference of cubes."),
], SHORT=[
("4.1", "medium", "Factorise: (a) 6x² − 7x − 3 (b) x⁴ + 4.", "اجزائے ضربی معلوم کیجیے: (الف) ⟨6x² − 7x − 3⟩ (ب) ⟨x⁴ + 4⟩",
 "(a) 6x² − 9x + 2x − 3 = 3x(2x − 3) + 1(2x − 3) = (2x − 3)(3x + 1). (b) x⁴ + 4x² + 4 − 4x² = (x² + 2)² − (2x)² = (x² + 2x + 2)(x² − 2x + 2)."),
("4.3", "hard", "Use the factor theorem to factorise x³ − 6x² + 11x − 6.", "مسئلہ اجزائے ضربی کی مدد سے ⟨x³ − 6x² + 11x − 6⟩ کے اجزائے ضربی معلوم کیجیے۔",
 "p(1) = 1 − 6 + 11 − 6 = 0, so (x − 1) is a factor. Dividing: x³ − 6x² + 11x − 6 = (x − 1)(x² − 5x + 6) = (x − 1)(x − 2)(x − 3)."),
("4.2", "medium", "Find the remainder when 2x³ − 3x² + 4x − 5 is divided by (a) x − 2 (b) x + 1, using the remainder theorem.", "مسئلہ باقی کی مدد سے ⟨2x³ − 3x² + 4x − 5⟩ کو (الف) ⟨x − 2⟩ (ب) ⟨x + 1⟩ سے تقسیم کرنے پر باقی معلوم کیجیے۔",
 "(a) p(2) = 16 − 12 + 8 − 5 = 7. (b) p(−1) = −2 − 3 − 4 − 5 = −14."),
], LONG=[])

U[5] = dict(MCQ=[
("5.1", "easy", "The solution of 3x − 7 = 8 is:", "⟨3x − 7 = 8⟩ کا حل ہے:",
 ["x = 5", "x = 1/3", "x = 15", "x = −5"], ["⟨x = 5⟩", "⟨x = 1/3⟩", "⟨x = 15⟩", "⟨x = −5⟩"], "3x = 15."),
("5.2", "medium", "The solution set of |x| = 4 is:", "⟨|x| = 4⟩ کا حل سیٹ ہے:",
 ["{−4, 4}", "{4}", "{−4}", "{0, 4}"], ["⟨{−4, 4}⟩", "⟨{4}⟩", "⟨{−4}⟩", "⟨{0, 4}⟩"], "Two values."),
("5.3", "medium", "If −2x > 6, then:", "اگر ⟨−2x > 6⟩ ہو تو:",
 ["x < −3", "x > −3", "x > 3", "x < 3"], ["⟨x < −3⟩", "⟨x > −3⟩", "⟨x > 3⟩", "⟨x < 3⟩"], "Dividing by a negative reverses the sign."),
("5.2", "medium", "|−7| + |3| equals:", "⟨|−7| + |3|⟩ برابر ہے:",
 ["10", "−4", "4", "−10"], ["⟨10⟩", "⟨−4⟩", "⟨4⟩", "⟨−10⟩"], "7 + 3."),
], SHORT=[
("5.1", "medium", "Solve: (x − 1)/3 − (x − 2)/4 = 1 and verify the answer.", "حل کیجیے اور جواب کی تصدیق کیجیے: ⟨(x − 1)/3 − (x − 2)/4 = 1⟩",
 "Multiply by 12: 4(x − 1) − 3(x − 2) = 12 → 4x − 4 − 3x + 6 = 12 → x = 10. Check: 9/3 − 8/4 = 3 − 2 = 1."),
("5.2", "medium", "Solve |2x − 3| = 7.", "حل کیجیے: ⟨|2x − 3| = 7⟩",
 "2x − 3 = 7 gives x = 5; 2x − 3 = −7 gives x = −2. Solution set {−2, 5}."),
("5.4", "medium", "Solve the inequality −3 < 2x + 1 ≤ 7 and show the solution on a number line.", "عدم مساوات ⟨−3 < 2x + 1 ≤ 7⟩ حل کیجیے اور حل کو عددی خط پر ظاہر کیجیے۔",
 "Subtract 1: −4 < 2x ≤ 6; divide by 2: −2 < x ≤ 3. Number line: open circle at −2, closed circle at 3, shaded between."),
], LONG=[])

U[6] = dict(MCQ=[
("6.1", "easy", "If A = {1, 2, 3} and B = {3, 4}, then A ∪ B is:", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ ہوں تو ⟨A ∪ B⟩ ہے:",
 ["{1, 2, 3, 4}", "{3}", "{1, 2}", "{4}"], ["⟨{1, 2, 3, 4}⟩", "⟨{3}⟩", "⟨{1, 2}⟩", "⟨{4}⟩"], "All elements."),
("6.1", "easy", "If A = {1, 2, 3} and B = {3, 4}, then A − B is:", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ ہوں تو ⟨A − B⟩ ہے:",
 ["{1, 2}", "{3}", "{4}", "{1, 2, 3, 4}"], ["⟨{1, 2}⟩", "⟨{3}⟩", "⟨{4}⟩", "⟨{1, 2, 3, 4}⟩"], "In A but not in B."),
("6.2", "medium", "A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C) is the:", "⟨A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C)⟩ کہلاتا ہے:",
 ["Distributive law", "Commutative law", "De Morgan's law", "Associative law"], ["قانونِ تقسیم", "قانونِ مبادلہ", "ڈی مارگن کا قانون", "قانونِ تلازم"], "Union over intersection."),
("6.2", "medium", "(A ∪ B)′ equals:", "⟨(A ∪ B)′⟩ برابر ہے:",
 ["A′ ∩ B′", "A′ ∪ B′", "A ∩ B", "A′ ∪ B"], ["⟨A′ ∩ B′⟩", "⟨A′ ∪ B′⟩", "⟨A ∩ B⟩", "⟨A′ ∪ B⟩"], "De Morgan."),
("6.4", "medium", "If A has 2 elements and B has 3 elements, the number of elements in A × B is:", "اگر ⟨A⟩ میں 2 اور ⟨B⟩ میں 3 ارکان ہوں تو ⟨A × B⟩ میں ارکان کی تعداد ہے:",
 ["6", "5", "8", "9"], ["⟨6⟩", "⟨5⟩", "⟨8⟩", "⟨9⟩"], "2 × 3."),
("6.6", "medium", "A function in which every element of the range has exactly one pre-image is called:", "وہ تفاعل جس میں ریاضی (رینج) کے ہر رکن کا صرف ایک ابتدائی عکس ہو، کہلاتا ہے:",
 ["One-one (injective)", "Onto only", "Constant", "Into"], ["یک بہ یک (انجیکٹو)", "صرف اونٹو", "مستقل", "اِنٹو"], "Distinct elements have distinct images."),
("6.5", "medium", "If (x − 1, 3) = (4, y + 1), then x and y are:", "اگر ⟨(x − 1, 3) = (4, y + 1)⟩ ہو تو ⟨x⟩ اور ⟨y⟩ ہیں:",
 ["5, 2", "3, 2", "5, 4", "4, 3"], ["⟨5, 2⟩", "⟨3, 2⟩", "⟨5, 4⟩", "⟨4, 3⟩"], "Equal ordered pairs."),
], SHORT=[
("6.2", "medium", "If U = {1, 2, …, 10}, A = {2, 4, 6, 8, 10} and B = {1, 2, 3, 4, 5}, verify De Morgan's law (A ∪ B)′ = A′ ∩ B′.", "اگر ⟨U = {1, 2, …, 10}⟩، ⟨A = {2, 4, 6, 8, 10}⟩ اور ⟨B = {1, 2, 3, 4, 5}⟩ ہوں تو ڈی مارگن کے قانون ⟨(A ∪ B)′ = A′ ∩ B′⟩ کی تصدیق کیجیے۔",
 "A ∪ B = {1, 2, 3, 4, 5, 6, 8, 10}; (A ∪ B)′ = {7, 9}. A′ = {1, 3, 5, 7, 9}, B′ = {6, 7, 8, 9, 10}; A′ ∩ B′ = {7, 9}. Both equal, verified."),
("6.5", "medium", "If A = {1, 2} and B = {a, b, c}, find A × B and B × A. Is A × B = B × A?", "اگر ⟨A = {1, 2}⟩ اور ⟨B = {a, b, c}⟩ ہوں تو ⟨A × B⟩ اور ⟨B × A⟩ معلوم کیجیے۔ کیا ⟨A × B = B × A⟩ ہے؟",
 "A × B = {(1, a), (1, b), (1, c), (2, a), (2, b), (2, c)}. B × A = {(a, 1), (a, 2), (b, 1), (b, 2), (c, 1), (c, 2)}. Not equal, since ordered pairs differ (e.g. (1, a) ≠ (a, 1))."),
("6.6", "medium", "Let A = {1, 2, 3}, B = {4, 5, 6} and f = {(1, 4), (2, 5), (3, 6)}. Is f a function? State its domain and range and whether it is one-one and onto.", "فرض کیجیے ⟨A = {1, 2, 3}⟩، ⟨B = {4, 5, 6}⟩ اور ⟨f = {(1, 4), (2, 5), (3, 6)}⟩۔ کیا ⟨f⟩ تفاعل ہے؟ اس کا ڈومین اور رینج بتائیے اور یہ بھی کہ یہ یک بہ یک اور اونٹو ہے یا نہیں۔",
 "Yes, each element of A has exactly one image. Domain = {1, 2, 3}, range = {4, 5, 6}. Distinct elements have distinct images, so one-one; range = B, so onto. Hence a bijective function."),
("6.3", "medium", "Draw Venn diagrams to show (a) A ∩ B (b) A − B (c) A′ for overlapping sets A and B in U.", "یونیورسل سیٹ ⟨U⟩ میں دو مشترک سیٹس ⟨A⟩ اور ⟨B⟩ کے لیے وین اشکال بنا کر ظاہر کیجیے: (الف) ⟨A ∩ B⟩ (ب) ⟨A − B⟩ (ج) ⟨A′⟩",
 "Draw a rectangle U with two overlapping circles A and B. (a) Shade only the common (overlapping) region. (b) Shade the part of A outside B. (c) Shade everything in U outside circle A."),
], LONG=[])

U[7] = dict(MCQ=[
("7.3", "easy", "The arithmetic mean of 2, 4, 6, 8, 10 is:", "⟨2, 4, 6, 8, 10⟩ کا حسابی اوسط ہے:",
 ["6", "5", "30", "8"], ["⟨6⟩", "⟨5⟩", "⟨30⟩", "⟨8⟩"], "30 ÷ 5."),
("7.3", "easy", "The median of 3, 7, 5, 9, 1 is:", "⟨3, 7, 5, 9, 1⟩ کا میڈین (وسطانیہ) ہے:",
 ["5", "7", "3", "9"], ["⟨5⟩", "⟨7⟩", "⟨3⟩", "⟨9⟩"], "Arrange: 1, 3, 5, 7, 9."),
("7.3", "easy", "The most frequent value in a data set is called the:", "ڈیٹا میں سب سے زیادہ بار آنے والی قیمت کہلاتی ہے:",
 ["Mode", "Mean", "Median", "Range"], ["عادہ (موڈ)", "اوسط", "وسطانیہ (میڈین)", "حد (رینج)"], "Definition."),
("7.4", "medium", "The range of 12, 7, 20, 15, 9 is:", "⟨12, 7, 20, 15, 9⟩ کی رینج ہے:",
 ["13", "20", "7", "8"], ["⟨13⟩", "⟨20⟩", "⟨7⟩", "⟨8⟩"], "20 − 7."),
("7.1", "medium", "The difference between the upper and lower class boundaries of a class is the:", "کسی جماعت کی بالائی اور زیریں حدود کا فرق کہلاتا ہے:",
 ["Class interval (size)", "Class mark", "Frequency", "Cumulative frequency"], ["جماعت کا وقفہ (سائز)", "جماعتی نشان", "تعدد", "مجموعی تعدد"], "h."),
("7.2", "medium", "The midpoint of the class 10-19 is:", "جماعت ⟨10-19⟩ کا درمیانی نقطہ (جماعتی نشان) ہے:",
 ["14.5", "15", "9.5", "19.5"], ["⟨14.5⟩", "⟨15⟩", "⟨9.5⟩", "⟨19.5⟩"], "(10 + 19)/2."),
], SHORT=[
("7.3", "medium", "Find the mean, median and mode of: 5, 8, 6, 8, 9, 4, 8, 6.", "درج ذیل کا اوسط، وسطانیہ اور عادہ معلوم کیجیے: ⟨5, 8, 6, 8, 9, 4, 8, 6⟩",
 "Sum = 54, n = 8, mean = 6.75. Arranged: 4, 5, 6, 6, 8, 8, 8, 9; median = (6 + 8)/2 = 7. Mode = 8."),
("7.4", "medium", "Find the variance and standard deviation of 2, 4, 6, 8, 10.", "⟨2, 4, 6, 8, 10⟩ کا ویریئنس اور معیاری انحراف معلوم کیجیے۔",
 "Mean = 6. Deviations: −4, −2, 0, 2, 4; squares: 16, 4, 0, 4, 16; sum = 40. Variance = 40/5 = 8. S.D. = √8 ≈ 2.83."),
("7.2", "medium", "Marks of 20 students: 12, 15, 11, 18, 14, 16, 13, 19, 17, 15, 12, 14, 16, 18, 11, 13, 15, 17, 14, 16. Make a frequency distribution with classes 11-13, 14-16, 17-19 and a cumulative frequency column.", "20 طلبہ کے نمبر: ⟨12, 15, 11, 18, 14, 16, 13, 19, 17, 15, 12, 14, 16, 18, 11, 13, 15, 17, 14, 16⟩۔ جماعتوں ⟨11-13⟩، ⟨14-16⟩، ⟨17-19⟩ کے ساتھ تعددی تقسیم اور مجموعی تعدد کا کالم بنائیے۔",
 "11-13: 11, 11, 12, 12, 13, 13 → f = 6, c.f. = 6. 14-16: 14, 14, 14, 15, 15, 15, 16, 16, 16 → f = 9, c.f. = 15. 17-19: 17, 17, 18, 18, 19 → f = 5, c.f. = 20."),
], LONG=[])

U[8] = dict(MCQ=[
("8.1", "easy", "The point (−3, 4) lies in the:", "نقطہ ⟨(−3, 4)⟩ واقع ہے:",
 ["Second quadrant", "First quadrant", "Third quadrant", "Fourth quadrant"], ["دوسرے ربع میں", "پہلے ربع میں", "تیسرے ربع میں", "چوتھے ربع میں"], "x negative, y positive."),
("8.1", "medium", "The graph of y = 3 is a line:", "⟨y = 3⟩ کا گراف ایک خط ہے جو:",
 ["Parallel to the x-axis", "Parallel to the y-axis", "Through the origin", "Making 45° with the x-axis"], ["⟨x⟩ محور کے متوازی ہے", "⟨y⟩ محور کے متوازی ہے", "مبدا سے گزرتا ہے", "⟨x⟩ محور سے ⟨45°⟩ کا زاویہ بناتا ہے"], "Constant y."),
("8.1", "medium", "The line y = 2x passes through:", "خط ⟨y = 2x⟩ گزرتا ہے:",
 ["The origin", "(0, 2)", "(2, 0)", "(1, 3)"], ["مبدا سے", "⟨(0, 2)⟩ سے", "⟨(2, 0)⟩ سے", "⟨(1, 3)⟩ سے"], "x = 0 gives y = 0."),
("8.2", "medium", "Using F = 9C/5 + 32, 100 °C equals:", "⟨F = 9C/5 + 32⟩ کے مطابق ⟨100 °C⟩ برابر ہے:",
 ["212 °F", "180 °F", "100 °F", "132 °F"], ["⟨212 °F⟩", "⟨180 °F⟩", "⟨100 °F⟩", "⟨132 °F⟩"], "180 + 32."),
("8.3", "medium", "Two lines whose graphs intersect at one point give a system with:", "دو خطوط جن کے گراف ایک نقطے پر قطع کریں، ایسا نظام بناتے ہیں جس کا:",
 ["Exactly one solution", "No solution", "Infinitely many solutions", "Two solutions"], ["صرف ایک حل ہو", "کوئی حل نہ ہو", "لامحدود حل ہوں", "دو حل ہوں"], "Point of intersection."),
], SHORT=[
("8.1", "medium", "Draw the graph of y = 2x + 1 for x = −2 to 2.", "⟨x = −2⟩ سے ⟨2⟩ تک ⟨y = 2x + 1⟩ کا گراف بنائیے۔",
 "Table: x = −2, −1, 0, 1, 2 gives y = −3, −1, 1, 3, 5. Plot (−2, −3), (−1, −1), (0, 1), (1, 3), (2, 5) and join; a straight line with y-intercept 1 and slope 2."),
("8.3", "medium", "Solve graphically: x + y = 5 and x − y = 1.", "گراف کی مدد سے حل کیجیے: ⟨x + y = 5⟩ اور ⟨x − y = 1⟩",
 "x + y = 5: points (0, 5), (5, 0), (2, 3). x − y = 1: points (1, 0), (0, −1), (3, 2). The lines intersect at (3, 2), so x = 3, y = 2."),
("8.2", "medium", "Draw a conversion graph between kilometres and miles (1 mile ≈ 1.6 km) for 0-10 miles and use it to convert 40 km into miles.", "میلوں اور کلومیٹرز کا تبدیلی گراف ⟨0-10⟩ میل کے لیے بنائیے ⟨(1 mile ≈ 1.6 km)⟩ اور اس سے ⟨40 km⟩ کو میلوں میں تبدیل کیجیے۔",
 "Points: (0, 0), (5, 8), (10, 16) with miles on x-axis and km on y-axis; join with a straight line through the origin. 40 km = 40 ÷ 1.6 = 25 miles (extend the line or scale: 16 km ↔ 10 miles, so 40 km ↔ 25 miles)."),
], LONG=[])
