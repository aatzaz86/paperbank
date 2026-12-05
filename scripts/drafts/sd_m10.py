"""Sindh boards Mathematics 10 (STBB Mathematics X Science; 16 units as in the ZUEB Grade X Mathematics exam syllabus 2025).
Format as in sd_m9_a.py (MCQ / SHORT 5 marks, English + Urdu; no long questions)."""

U = {}

U[1] = dict(MCQ=[
("1.1", "easy", "The modulus of z = 3 + 4i is:", "⟨z = 3 + 4i⟩ کا مقیاس (ماڈیولس) ہے:",
 ["5", "7", "1", "25"], ["⟨5⟩", "⟨7⟩", "⟨1⟩", "⟨25⟩"], "√(9 + 16)."),
("1.2", "medium", "The multiplicative inverse of i is:", "⟨i⟩ کا ضربی معکوس ہے:",
 ["−i", "i", "1", "−1"], ["⟨−i⟩", "⟨i⟩", "⟨1⟩", "⟨−1⟩"], "1/i = −i."),
("1.1", "medium", "The real part of (2 + 3i)(1 − i) is:", "⟨(2 + 3i)(1 − i)⟩ کا حقیقی حصہ ہے:",
 ["5", "1", "−1", "2"], ["⟨5⟩", "⟨1⟩", "⟨−1⟩", "⟨2⟩"], "2 − 2i + 3i + 3 = 5 + i."),
("1.2", "medium", "The additive inverse of 2 − 5i is:", "⟨2 − 5i⟩ کا جمعی معکوس ہے:",
 ["−2 + 5i", "2 + 5i", "−2 − 5i", "5 − 2i"], ["⟨−2 + 5i⟩", "⟨2 + 5i⟩", "⟨−2 − 5i⟩", "⟨5 − 2i⟩"], "Negate both parts."),
], SHORT=[
("1.2", "medium", "If z = 3 − 2i, find z̄, |z|, z + z̄ and z·z̄.", "اگر ⟨z = 3 − 2i⟩ ہو تو ⟨z̄⟩، ⟨|z|⟩، ⟨z + z̄⟩ اور ⟨z·z̄⟩ معلوم کیجیے۔",
 "z̄ = 3 + 2i; |z| = √(9 + 4) = √13; z + z̄ = 6; z·z̄ = 9 + 4 = 13 (= |z|²)."),
("1.3", "hard", "Solve for real x and y: (x + 2y) + (2x − y)i = 4 + 3i.", "حقیقی ⟨x⟩ اور ⟨y⟩ کے لیے حل کیجیے: ⟨(x + 2y) + (2x − y)i = 4 + 3i⟩",
 "Equate parts: x + 2y = 4 and 2x − y = 3. From the second y = 2x − 3; x + 4x − 6 = 4, x = 2, y = 1."),
], LONG=[])

U[2] = dict(MCQ=[
("2.1", "easy", "A matrix with only one row is called a:", "صرف ایک قطار والی میٹرکس کہلاتی ہے:",
 ["Row matrix", "Column matrix", "Square matrix", "Null matrix"], ["قطاری میٹرکس", "کالمی میٹرکس", "مربع میٹرکس", "صفری میٹرکس"], "Order 1 × n."),
("2.2", "medium", "The determinant of [[2, 3], [1, 4]] is:", "میٹرکس ⟨[[2, 3], [1, 4]]⟩ کا ڈیٹرمیننٹ ہے:",
 ["5", "11", "8", "−5"], ["⟨5⟩", "⟨11⟩", "⟨8⟩", "⟨−5⟩"], "8 − 3."),
("2.2", "medium", "A square matrix whose determinant is zero is called:", "وہ مربع میٹرکس جس کا ڈیٹرمیننٹ صفر ہو، کہلاتی ہے:",
 ["Singular", "Non-singular", "Identity", "Diagonal"], ["سنگولر", "نان سنگولر", "اکائی (آئیڈنٹٹی)", "قطری"], "No inverse."),
("2.1", "medium", "If A is of order 2 × 3 and B is of order 3 × 2, the order of AB is:", "اگر ⟨A⟩ کا درجہ ⟨2 × 3⟩ اور ⟨B⟩ کا ⟨3 × 2⟩ ہو تو ⟨AB⟩ کا درجہ ہے:",
 ["2 × 2", "3 × 3", "2 × 3", "3 × 2"], ["⟨2 × 2⟩", "⟨3 × 3⟩", "⟨2 × 3⟩", "⟨3 × 2⟩"], "Outer dimensions."),
], SHORT=[
("2.2", "medium", "Find the inverse of A = [[4, 3], [1, 1]].", "⟨A = [[4, 3], [1, 1]]⟩ کا معکوس معلوم کیجیے۔",
 "|A| = 4 − 3 = 1. Adj A = [[1, −3], [−1, 4]]. A⁻¹ = (1/|A|) adj A = [[1, −3], [−1, 4]]."),
("2.3", "hard", "Solve by Cramer's rule: 2x + y = 7, x − y = 2.", "کریمر کے اصول سے حل کیجیے: ⟨2x + y = 7، x − y = 2⟩",
 "|A| = (2)(−1) − (1)(1) = −3. |Aₓ| = (7)(−1) − (1)(2) = −9; |Aᵧ| = (2)(2) − (7)(1) = −3. x = −9/−3 = 3, y = −3/−3 = 1."),
], LONG=[])

U[3] = dict(MCQ=[
("3.1", "medium", "If f(x) = 2x + 3, then f(2) is:", "اگر ⟨f(x) = 2x + 3⟩ ہو تو ⟨f(2)⟩ ہے:",
 ["7", "5", "4", "10"], ["⟨7⟩", "⟨5⟩", "⟨4⟩", "⟨10⟩"], "4 + 3."),
("3.2", "medium", "A function that is both one-one and onto is called:", "وہ تفاعل جو یک بہ یک اور اونٹو دونوں ہو، کہلاتا ہے:",
 ["Bijective", "Into", "Constant", "Identity only"], ["بائی جیکٹو", "اِنٹو", "مستقل", "صرف آئیڈنٹٹی"], "One-one correspondence."),
("3.3", "medium", "If f(x) = x + 1 and g(x) = 2x, then (f∘g)(x) is:", "اگر ⟨f(x) = x + 1⟩ اور ⟨g(x) = 2x⟩ ہوں تو ⟨(f∘g)(x)⟩ ہے:",
 ["2x + 1", "2x + 2", "x + 2", "2x"], ["⟨2x + 1⟩", "⟨2x + 2⟩", "⟨x + 2⟩", "⟨2x⟩"], "f(2x)."),
("3.4", "medium", "The graph of y = |x| is shaped like the letter:", "⟨y = |x|⟩ کا گراف کس حرف کی شکل کا ہوتا ہے؟",
 ["V", "U", "L", "S"], ["⟨V⟩", "⟨U⟩", "⟨L⟩", "⟨S⟩"], "Vertex at origin."),
], SHORT=[
("3.3", "medium", "If f(x) = 3x − 2, find f⁻¹(x) and verify f(f⁻¹(x)) = x.", "اگر ⟨f(x) = 3x − 2⟩ ہو تو ⟨f⁻¹(x)⟩ معلوم کیجیے اور ⟨f(f⁻¹(x)) = x⟩ کی تصدیق کیجیے۔",
 "y = 3x − 2 ⇒ x = (y + 2)/3, so f⁻¹(x) = (x + 2)/3. f(f⁻¹(x)) = 3(x + 2)/3 − 2 = x + 2 − 2 = x."),
("3.4", "medium", "Solve |2x − 1| < 5.", "حل کیجیے: ⟨|2x − 1| < 5⟩",
 "−5 < 2x − 1 < 5 ⇒ −4 < 2x < 6 ⇒ −2 < x < 3. Solution set {x | −2 < x < 3}."),
], LONG=[])

U[4] = dict(MCQ=[
("4.1", "easy", "√x + 2 is a/an:", "⟨√x + 2⟩ ہے:",
 ["Irrational expression", "Polynomial", "Rational expression", "Constant"], ["غیر ناطق عبارت", "کثیر رقمی", "ناطق عبارت", "مستقل"], "Variable under radical."),
("4.2", "medium", "(x² − 9)/(x − 3) in simplest form is:", "⟨(x² − 9)/(x − 3)⟩ کی سادہ ترین شکل ہے:",
 ["x + 3", "x − 3", "x² − 3", "9"], ["⟨x + 3⟩", "⟨x − 3⟩", "⟨x² − 3⟩", "⟨9⟩"], "Difference of squares."),
("4.3", "medium", "1/(x − 1) − 1/(x + 1) equals:", "⟨1/(x − 1) − 1/(x + 1)⟩ برابر ہے:",
 ["2/(x² − 1)", "0", "2x/(x² − 1)", "1/(x² − 1)"], ["⟨2/(x² − 1)⟩", "⟨0⟩", "⟨2x/(x² − 1)⟩", "⟨1/(x² − 1)⟩"], "Common denominator."),
("4.4", "medium", "If A can do a job in 6 days and B in 3 days, together they can do it in:", "اگر ⟨A⟩ ایک کام 6 دن اور ⟨B⟩ 3 دن میں کرے تو دونوں مل کر کریں گے:",
 ["2 days", "4.5 days", "9 days", "3 days"], ["2 دن میں", "4.5 دن میں", "9 دن میں", "3 دن میں"], "1/6 + 1/3 = 1/2."),
], SHORT=[
("4.3", "medium", "Simplify: (x + 2)/(x² − 4) + 3/(x − 2).", "مختصر کیجیے: ⟨(x + 2)/(x² − 4) + 3/(x − 2)⟩",
 "(x + 2)/((x − 2)(x + 2)) = 1/(x − 2). So 1/(x − 2) + 3/(x − 2) = 4/(x − 2)."),
("4.4", "medium", "A pipe fills a tank in 4 hours and another empties it in 6 hours. If both are opened together, in how many hours will the tank be filled?", "ایک پائپ ٹینکی 4 گھنٹے میں بھرتا ہے اور دوسرا 6 گھنٹے میں خالی کرتا ہے۔ دونوں اکٹھے کھولے جائیں تو ٹینکی کتنے گھنٹے میں بھرے گی؟",
 "Net rate = 1/4 − 1/6 = (3 − 2)/12 = 1/12 tank per hour, so the tank fills in 12 hours."),
], LONG=[])

U[5] = dict(MCQ=[
("5.1", "medium", "The point (1, 1) satisfies the inequality:", "نقطہ ⟨(1, 1)⟩ کس عدم مساوات کو پورا کرتا ہے؟",
 ["x + y ≤ 3", "x + y > 3", "x − y > 1", "2x + y > 5"], ["⟨x + y ≤ 3⟩", "⟨x + y > 3⟩", "⟨x − y > 1⟩", "⟨2x + y > 5⟩"], "1 + 1 = 2 ≤ 3."),
("5.1", "medium", "The boundary line of the inequality 2x + y > 4 is drawn:", "عدم مساوات ⟨2x + y > 4⟩ کی سرحدی لکیر کھینچی جاتی ہے:",
 ["As a broken (dashed) line", "As a solid line", "Not at all", "Only as a point"], ["ٹوٹی ہوئی (ڈیشڈ) لکیر کی صورت میں", "مسلسل لکیر کی صورت میں", "بالکل نہیں", "صرف ایک نقطے کی صورت میں"], "Strict inequality."),
], SHORT=[
("5.2", "medium", "Shade the region satisfying x ≥ 0, y ≥ 0 and x + y ≤ 4. Name the corner points.", "اس علاقے کو سایہ دار کیجیے جو ⟨x ≥ 0⟩، ⟨y ≥ 0⟩ اور ⟨x + y ≤ 4⟩ کو پورا کرے۔ کونوں کے نقاط لکھیے۔",
 "Draw the solid line x + y = 4 through (4, 0) and (0, 4); test (0, 0): 0 ≤ 4 true, so shade towards the origin; with x ≥ 0 and y ≥ 0 the region is the triangle with vertices (0, 0), (4, 0) and (0, 4)."),
], LONG=[])

U[6] = dict(MCQ=[
("6.1", "easy", "The standard form of a quadratic equation is:", "دو درجی مساوات کی معیاری شکل ہے:",
 ["ax² + bx + c = 0, a ≠ 0", "ax + b = 0", "ax³ + bx = 0", "a/x + b = 0"], ["⟨ax² + bx + c = 0، a ≠ 0⟩", "⟨ax + b = 0⟩", "⟨ax³ + bx = 0⟩", "⟨a/x + b = 0⟩"], "Degree 2."),
("6.2", "medium", "The roots of x² − 5x + 6 = 0 are:", "⟨x² − 5x + 6 = 0⟩ کے جذر ہیں:",
 ["2, 3", "−2, −3", "1, 6", "−1, 6"], ["⟨2، 3⟩", "⟨−2، −3⟩", "⟨1، 6⟩", "⟨−1، 6⟩"], "(x − 2)(x − 3)."),
("6.3", "medium", "The sum of the roots of 2x² − 6x + 3 = 0 is:", "⟨2x² − 6x + 3 = 0⟩ کے جذروں کا مجموعہ ہے:",
 ["3", "−3", "3/2", "6"], ["⟨3⟩", "⟨−3⟩", "⟨3/2⟩", "⟨6⟩"], "−b/a."),
("6.4", "medium", "If the discriminant b² − 4ac < 0, the roots are:", "اگر ممیز ⟨b² − 4ac < 0⟩ ہو تو جذر ہوتے ہیں:",
 ["Complex (imaginary)", "Real and equal", "Real and unequal", "Rational"], ["مختلط (خیالی)", "حقیقی اور برابر", "حقیقی اور غیر مساوی", "ناطق"], "No real roots."),
("6.3", "medium", "The quadratic equation whose roots are 2 and −3 is:", "وہ دو درجی مساوات جس کے جذر 2 اور ⟨−3⟩ ہیں:",
 ["x² + x − 6 = 0", "x² − x − 6 = 0", "x² + x + 6 = 0", "x² − 5x + 6 = 0"], ["⟨x² + x − 6 = 0⟩", "⟨x² − x − 6 = 0⟩", "⟨x² + x + 6 = 0⟩", "⟨x² − 5x + 6 = 0⟩"], "x² − (sum)x + product."),
], SHORT=[
("6.2", "medium", "Solve x² + 4x − 5 = 0 by completing the square.", "مربع مکمل کر کے حل کیجیے: ⟨x² + 4x − 5 = 0⟩",
 "x² + 4x = 5; add 4: (x + 2)² = 9; x + 2 = ±3; x = 1 or x = −5."),
("6.2", "medium", "Solve 3x² − 5x − 2 = 0 by the quadratic formula.", "دو درجی فارمولے سے حل کیجیے: ⟨3x² − 5x − 2 = 0⟩",
 "x = [5 ± √(25 + 24)]/6 = (5 ± 7)/6; x = 2 or x = −1/3."),
("6.4", "medium", "Find the value of k for which x² + kx + 9 = 0 has equal roots.", "⟨k⟩ کی وہ قیمت معلوم کیجیے جس کے لیے ⟨x² + kx + 9 = 0⟩ کے جذر برابر ہوں۔",
 "Equal roots when b² − 4ac = 0: k² − 36 = 0, k = ±6."),
("6.3", "hard", "If α and β are the roots of x² − 7x + 10 = 0, find α² + β² and 1/α + 1/β.", "اگر ⟨α⟩ اور ⟨β⟩، ⟨x² − 7x + 10 = 0⟩ کے جذر ہوں تو ⟨α² + β²⟩ اور ⟨1/α + 1/β⟩ معلوم کیجیے۔",
 "α + β = 7, αβ = 10. α² + β² = (α + β)² − 2αβ = 49 − 20 = 29. 1/α + 1/β = (α + β)/αβ = 7/10."),
], LONG=[])

U[7] = dict(MCQ=[
("7.1", "medium", "The slope of the line through (1, 2) and (3, 6) is:", "نقاط ⟨(1, 2)⟩ اور ⟨(3, 6)⟩ سے گزرنے والے خط کا سلوپ ہے:",
 ["2", "4", "1/2", "3"], ["⟨2⟩", "⟨4⟩", "⟨1/2⟩", "⟨3⟩"], "(6 − 2)/(3 − 1)."),
("7.1", "medium", "Two lines are perpendicular if the product of their slopes is:", "دو خطوط عمود ہوتے ہیں اگر ان کے سلوپس کا حاصل ضرب ہو:",
 ["−1", "1", "0", "Undefined"], ["⟨−1⟩", "⟨1⟩", "⟨0⟩", "غیر معین"], "m₁m₂ = −1."),
("7.2", "medium", "The slope of the line 3x − y + 5 = 0 is:", "خط ⟨3x − y + 5 = 0⟩ کا سلوپ ہے:",
 ["3", "−3", "5", "1/3"], ["⟨3⟩", "⟨−3⟩", "⟨5⟩", "⟨1/3⟩"], "y = 3x + 5."),
("7.2", "medium", "The y-intercept of y = 2x − 7 is:", "⟨y = 2x − 7⟩ کا ⟨y⟩ قطع (انٹرسیپٹ) ہے:",
 ["−7", "2", "7", "7/2"], ["⟨−7⟩", "⟨2⟩", "⟨7⟩", "⟨7/2⟩"], "c in y = mx + c."),
], SHORT=[
("7.2", "medium", "Find the equation of the line through (2, 3) with slope 4. Write it in general form.", "⟨(2, 3)⟩ سے گزرنے والے اور سلوپ 4 والے خط کی مساوات معلوم کیجیے اور اسے عمومی شکل میں لکھیے۔",
 "Point-slope form: y − 3 = 4(x − 2) ⇒ y − 3 = 4x − 8 ⇒ 4x − y − 5 = 0."),
("7.1", "medium", "Show that the lines through (1, 2), (3, 4) and through (0, 5), (2, 3) are perpendicular.", "ثابت کیجیے کہ ⟨(1, 2)، (3, 4)⟩ سے گزرنے والا خط اور ⟨(0, 5)، (2, 3)⟩ سے گزرنے والا خط عمود ہیں۔",
 "m₁ = (4 − 2)/(3 − 1) = 1; m₂ = (3 − 5)/(2 − 0) = −1; m₁m₂ = −1, so the lines are perpendicular."),
], LONG=[])

U[8] = dict(MCQ=[
("8.1", "medium", "If θ is the angle between lines with slopes m₁ and m₂, then tan θ equals:", "اگر ⟨θ⟩ سلوپس ⟨m₁⟩ اور ⟨m₂⟩ والے خطوط کے درمیان زاویہ ہو تو ⟨tan θ⟩ برابر ہے:",
 ["(m₂ − m₁)/(1 + m₁m₂)", "(m₁ + m₂)/(1 − m₁m₂)", "m₁m₂", "(m₂ − m₁)/(1 − m₁m₂)"], ["⟨(m₂ − m₁)/(1 + m₁m₂)⟩", "⟨(m₁ + m₂)/(1 − m₁m₂)⟩", "⟨m₁m₂⟩", "⟨(m₂ − m₁)/(1 − m₁m₂)⟩"], "Formula."),
("8.1", "medium", "The angle between the lines y = x and y = −x is:", "خطوط ⟨y = x⟩ اور ⟨y = −x⟩ کے درمیان زاویہ ہے:",
 ["90°", "45°", "60°", "0°"], ["⟨90°⟩", "⟨45°⟩", "⟨60°⟩", "⟨0°⟩"], "m₁m₂ = −1."),
], SHORT=[
("8.1", "hard", "Find the acute angle between the lines y = 2x + 1 and y = −3x + 4.", "خطوط ⟨y = 2x + 1⟩ اور ⟨y = −3x + 4⟩ کے درمیان حادہ زاویہ معلوم کیجیے۔",
 "m₁ = 2, m₂ = −3. tan θ = |(m₂ − m₁)/(1 + m₁m₂)| = |(−3 − 2)/(1 − 6)| = |−5/−5| = 1, so θ = 45°."),
], LONG=[])

U[9] = dict(MCQ=[
("9.1", "easy", "The magnitude of the vector 3i + 4j is:", "ویکٹر ⟨3i + 4j⟩ کی مقدار ہے:",
 ["5", "7", "1", "12"], ["⟨5⟩", "⟨7⟩", "⟨1⟩", "⟨12⟩"], "√(9 + 16)."),
("9.2", "medium", "If A(1, 2) and B(4, 6), then vector AB is:", "اگر ⟨A(1, 2)⟩ اور ⟨B(4, 6)⟩ ہوں تو ویکٹر ⟨AB⟩ ہے:",
 ["3i + 4j", "5i + 8j", "−3i − 4j", "4i + 3j"], ["⟨3i + 4j⟩", "⟨5i + 8j⟩", "⟨−3i − 4j⟩", "⟨4i + 3j⟩"], "B − A."),
("9.3", "medium", "A vector of magnitude 1 is called a:", "اکائی مقدار والا ویکٹر کہلاتا ہے:",
 ["Unit vector", "Null vector", "Position vector", "Free vector"], ["یونٹ ویکٹر", "نل ویکٹر", "پوزیشن ویکٹر", "فری ویکٹر"], "|u| = 1."),
], SHORT=[
("9.3", "medium", "If a = 2i − 3j and b = i + 2j, find 2a + 3b and its magnitude.", "اگر ⟨a = 2i − 3j⟩ اور ⟨b = i + 2j⟩ ہوں تو ⟨2a + 3b⟩ اور اس کی مقدار معلوم کیجیے۔",
 "2a = 4i − 6j, 3b = 3i + 6j; 2a + 3b = 7i + 0j = 7i; magnitude = 7."),
("9.3", "medium", "Find a unit vector in the direction of v = 6i − 8j.", "ویکٹر ⟨v = 6i − 8j⟩ کی سمت میں یونٹ ویکٹر معلوم کیجیے۔",
 "|v| = √(36 + 64) = 10. Unit vector = v/|v| = (6/10)i − (8/10)j = 0.6i − 0.8j."),
], LONG=[])

U[10] = dict(MCQ=[
("10.1", "medium", "sin 150° equals:", "⟨sin 150°⟩ برابر ہے:",
 ["1/2", "−1/2", "√3/2", "−√3/2"], ["⟨1/2⟩", "⟨−1/2⟩", "⟨√3/2⟩", "⟨−√3/2⟩"], "sin(180° − 30°)."),
("10.1", "medium", "cos 120° equals:", "⟨cos 120°⟩ برابر ہے:",
 ["−1/2", "1/2", "√3/2", "−√3/2"], ["⟨−1/2⟩", "⟨1/2⟩", "⟨√3/2⟩", "⟨−√3/2⟩"], "−cos 60°."),
("10.2", "medium", "The law of sines states that a/sin A equals:", "قانونِ جیب کے مطابق ⟨a/sin A⟩ برابر ہے:",
 ["b/sin B", "b/cos B", "sin B/b", "a/cos A"], ["⟨b/sin B⟩", "⟨b/cos B⟩", "⟨sin B/b⟩", "⟨a/cos A⟩"], "= c/sin C."),
("10.3", "medium", "The area of a triangle with sides b, c and included angle A is:", "اضلاع ⟨b⟩، ⟨c⟩ اور درمیانی زاویہ ⟨A⟩ والی مثلث کا رقبہ ہے:",
 ["½bc sin A", "bc sin A", "½bc cos A", "bc cos A"], ["⟨½bc sin A⟩", "⟨bc sin A⟩", "⟨½bc cos A⟩", "⟨bc cos A⟩"], "Area formula."),
], SHORT=[
("10.2", "hard", "In ΔABC, b = 5, c = 7 and A = 60°. Find a using the law of cosines.", "⟨ΔABC⟩ میں ⟨b = 5⟩، ⟨c = 7⟩ اور ⟨A = 60°⟩ ہیں۔ قانونِ جیبِ تمام (کوسائن) سے ⟨a⟩ معلوم کیجیے۔",
 "a² = b² + c² − 2bc cos A = 25 + 49 − 2(5)(7)(½) = 74 − 35 = 39; a = √39 ≈ 6.24."),
("10.3", "medium", "Find the area of a triangle with sides 8 cm and 10 cm and included angle 30°.", "اس مثلث کا رقبہ معلوم کیجیے جس کے دو اضلاع ⟨8 cm⟩ اور ⟨10 cm⟩ اور ان کا درمیانی زاویہ ⟨30°⟩ ہو۔",
 "Area = ½ × 8 × 10 × sin 30° = ½ × 80 × ½ = 20 cm²."),
], LONG=[])

U[11] = dict(MCQ=[
("11.1", "medium", "The number of circles that can pass through three non-collinear points is:", "تین غیر ہم خط نقاط سے گزرنے والے دائروں کی تعداد ہے:",
 ["One", "Two", "Three", "Infinite"], ["ایک", "دو", "تین", "لامحدود"], "Circumcircle."),
("11.2", "medium", "The perpendicular from the centre of a circle to a chord:", "دائرے کے مرکز سے وتر پر گرایا گیا عمود:",
 ["Bisects the chord", "Is equal to the chord", "Is parallel to the chord", "Is a tangent"], ["وتر کی تنصیف کرتا ہے", "وتر کے برابر ہوتا ہے", "وتر کے متوازی ہوتا ہے", "مماس ہوتا ہے"], "Theorem."),
("11.2", "medium", "Equal chords of a circle are:", "دائرے کے برابر وتر:",
 ["Equidistant from the centre", "Parallel", "Perpendicular", "Diameters"], ["مرکز سے برابر فاصلے پر ہوتے ہیں", "متوازی ہوتے ہیں", "عمود ہوتے ہیں", "قطر ہوتے ہیں"], "Theorem."),
], SHORT=[
("11.2", "medium", "A chord of length 16 cm is at a distance of 6 cm from the centre of a circle. Find the radius.", "⟨16 cm⟩ لمبا وتر دائرے کے مرکز سے ⟨6 cm⟩ کے فاصلے پر ہے۔ رداس معلوم کیجیے۔",
 "The perpendicular bisects the chord: half chord = 8 cm. r² = 8² + 6² = 64 + 36 = 100, r = 10 cm."),
], LONG=[])

U[12] = dict(MCQ=[
("12.1", "medium", "A tangent to a circle is ___ to the radius at the point of contact:", "دائرے کا مماس نقطۂ تماس پر رداس سے:",
 ["Perpendicular to it", "Parallel to it", "Equal to it", "Inclined at 45° to it"], ["عمود ہوتا ہے", "متوازی ہوتا ہے", "برابر ہوتا ہے", "⟨45°⟩ پر جھکا ہوتا ہے"], "Theorem."),
("12.2", "medium", "The angle in a semicircle is:", "نیم دائرے میں زاویہ ہوتا ہے:",
 ["90°", "180°", "60°", "45°"], ["⟨90°⟩", "⟨180°⟩", "⟨60°⟩", "⟨45°⟩"], "Right angle."),
("12.2", "medium", "Opposite angles of a cyclic quadrilateral are:", "دائروی چوکور کے مقابل زاویے ہوتے ہیں:",
 ["Supplementary", "Equal", "Complementary", "Right angles"], ["سپلیمنٹری (مجموعہ ⟨180°⟩)", "برابر", "کمپلیمنٹری", "قائمہ زاویے"], "Sum 180°."),
("12.1", "medium", "The two tangents drawn from an external point to a circle are:", "بیرونی نقطے سے دائرے پر کھینچے گئے دو مماس:",
 ["Equal in length", "Perpendicular", "Parallel", "Unequal"], ["لمبائی میں برابر ہوتے ہیں", "عمود ہوتے ہیں", "متوازی ہوتے ہیں", "غیر مساوی ہوتے ہیں"], "Theorem."),
], SHORT=[
("12.2", "medium", "Prove that the angle subtended by an arc at the centre is double the angle subtended at any point on the remaining part of the circle.", "ثابت کیجیے کہ کسی قوس کا مرکز پر بنایا گیا زاویہ دائرے کے باقی حصے کے کسی نقطے پر بنائے گئے زاویے کا دوگنا ہوتا ہے۔",
 "Let arc AB subtend ∠AOB at centre O and ∠ACB at C. Join CO and extend to D. In ΔAOC, OA = OC so ∠OAC = ∠OCA; exterior ∠AOD = ∠OAC + ∠OCA = 2∠OCA. Similarly ∠BOD = 2∠OCB. Adding: ∠AOB = 2(∠OCA + ∠OCB) = 2∠ACB."),
("12.1", "medium", "Find the length of the tangent drawn from a point 13 cm from the centre of a circle of radius 5 cm.", "⟨5 cm⟩ رداس والے دائرے کے مرکز سے ⟨13 cm⟩ دور نقطے سے کھینچے گئے مماس کی لمبائی معلوم کیجیے۔",
 "Tangent ⊥ radius, so tangent length = √(13² − 5²) = √(169 − 25) = √144 = 12 cm."),
], LONG=[])

U[13] = dict(MCQ=[
("13.1", "medium", "The centre of a circle can be located by the intersection of the:", "دائرے کا مرکز کس کے نقطۂ تقاطع سے معلوم کیا جا سکتا ہے؟",
 ["Right bisectors of two chords", "Two tangents", "Two radii only", "Two arcs"], ["دو وتروں کے عمودی ناصف", "دو مماس", "صرف دو رداس", "دو قوسیں"], "Construction."),
("13.1", "medium", "To draw a circle through three points, we draw the right bisectors of:", "تین نقاط سے دائرہ کھینچنے کے لیے کس کے عمودی ناصف کھینچتے ہیں؟",
 ["Two line segments joining the points", "The angles", "The tangents", "The diameters"], ["نقاط کو ملانے والے دو قطعات", "زاویوں", "مماسوں", "قطروں"], "Meet at the centre."),
], SHORT=[
("13.1", "medium", "Describe the steps to draw a circle passing through three non-collinear points A, B and C.", "تین غیر ہم خط نقاط ⟨A⟩، ⟨B⟩ اور ⟨C⟩ سے گزرنے والا دائرہ کھینچنے کے مراحل بیان کیجیے۔",
 "Join AB and BC. Draw the right bisectors of AB and BC with compasses; they meet at O. With centre O and radius OA (= OB = OC) draw the circle; it passes through A, B and C."),
], LONG=[])

U[14] = dict(MCQ=[
("14.1", "medium", "The number of tangents that can be drawn to a circle from an external point is:", "بیرونی نقطے سے دائرے پر کتنے مماس کھینچے جا سکتے ہیں؟",
 ["Two", "One", "Three", "Infinite"], ["دو", "ایک", "تین", "لامحدود"], "Equal in length."),
("14.1", "medium", "The number of tangents that can be drawn to a circle at a point on it is:", "دائرے پر واقع کسی نقطے پر کتنے مماس کھینچے جا سکتے ہیں؟",
 ["One", "Two", "None", "Infinite"], ["ایک", "دو", "کوئی نہیں", "لامحدود"], "Perpendicular to radius."),
], SHORT=[
("14.1", "medium", "Describe how to draw two tangents to a circle from an external point P.", "بیرونی نقطے ⟨P⟩ سے دائرے پر دو مماس کھینچنے کا طریقہ بیان کیجیے۔",
 "Join P to the centre O; bisect OP at M; with centre M and radius MO draw a circle cutting the given circle at T₁ and T₂; join PT₁ and PT₂. These are the required tangents (∠OT₁P = 90° as it is an angle in a semicircle)."),
], LONG=[])

U[15] = dict(MCQ=[
("15.1", "medium", "The graph of cumulative frequency is called a/an:", "مجموعی تعدد کا گراف کہلاتا ہے:",
 ["Ogive", "Histogram", "Pie chart", "Bar chart"], ["اوجائیو", "ہسٹوگرام", "پائی چارٹ", "بار چارٹ"], "Cumulative frequency polygon."),
("15.2", "medium", "The difference between the third and first quartiles is the:", "تیسرے اور پہلے کوارٹائل کا فرق کہلاتا ہے:",
 ["Interquartile range", "Range", "Mean deviation", "Variance"], ["انٹر کوارٹائل رینج", "رینج", "اوسط انحراف", "ویریئنس"], "Q₃ − Q₁."),
("15.3", "medium", "The square root of variance is the:", "ویریئنس کا جذر المربع ہے:",
 ["Standard deviation", "Mean", "Median", "Range"], ["معیاری انحراف", "اوسط", "وسطانیہ", "رینج"], "σ."),
("15.2", "medium", "The 50th percentile is equal to the:", "پچاسواں پرسنٹائل کس کے برابر ہوتا ہے؟",
 ["Median", "Mode", "Mean", "First quartile"], ["وسطانیہ", "عادہ", "اوسط", "پہلا کوارٹائل"], "Also 5th decile, Q₂."),
], SHORT=[
("15.3", "medium", "Find the mean and standard deviation of: 4, 8, 6, 10, 12.", "درج ذیل کا اوسط اور معیاری انحراف معلوم کیجیے: ⟨4, 8, 6, 10, 12⟩",
 "Mean = 40/5 = 8. Deviations: −4, 0, −2, 2, 4; squares 16, 0, 4, 4, 16; sum 40. Variance = 40/5 = 8; S.D. = √8 ≈ 2.83."),
("15.1", "medium", "Marks: 0-10 (5 students), 10-20 (8), 20-30 (12), 30-40 (5). Make a cumulative frequency table and find the median class.", "نمبر: ⟨0-10⟩ (5 طلبہ)، ⟨10-20⟩ (8)، ⟨20-30⟩ (12)، ⟨30-40⟩ (5)۔ مجموعی تعدد کا جدول بنائیے اور وسطانی جماعت معلوم کیجیے۔",
 "c.f.: 5, 13, 25, 30. n = 30, n/2 = 15; the 15th value lies in 20-30, so the median class is 20-30. Median = 20 + (15 − 13)/12 × 10 ≈ 21.67."),
], LONG=[])

U[16] = dict(MCQ=[
("16.1", "medium", "The value of ⁵P₂ is:", "⟨⁵P₂⟩ کی قیمت ہے:",
 ["20", "10", "25", "60"], ["⟨20⟩", "⟨10⟩", "⟨25⟩", "⟨60⟩"], "5 × 4."),
("16.1", "medium", "The value of ⁶C₂ is:", "⟨⁶C₂⟩ کی قیمت ہے:",
 ["15", "30", "12", "36"], ["⟨15⟩", "⟨30⟩", "⟨12⟩", "⟨36⟩"], "6 × 5 ÷ 2."),
("16.2", "medium", "The probability of getting a head when a fair coin is tossed is:", "ایک منصفانہ سکہ اچھالنے پر ⟨head⟩ آنے کا امکان ہے:",
 ["1/2", "1", "0", "1/4"], ["⟨1/2⟩", "⟨1⟩", "⟨0⟩", "⟨1/4⟩"], "Two equally likely outcomes."),
("16.2", "medium", "The probability of getting a sum of 7 with two dice is:", "دو پانسے پھینکنے پر مجموعہ 7 آنے کا امکان ہے:",
 ["1/6", "1/12", "7/36", "1/36"], ["⟨1/6⟩", "⟨1/12⟩", "⟨7/36⟩", "⟨1/36⟩"], "6 favourable of 36."),
], SHORT=[
("16.1", "medium", "In how many ways can a committee of 3 be chosen from 7 students? In how many ways can 3 of them be arranged in a row?", "7 طلبہ میں سے 3 افراد کی کمیٹی کتنے طریقوں سے چنی جا سکتی ہے؟ ان میں سے 3 کو ایک قطار میں کتنے طریقوں سے ترتیب دیا جا سکتا ہے؟",
 "Committee: ⁷C₃ = 7·6·5/(3·2·1) = 35. Arrangements: ⁷P₃ = 7 × 6 × 5 = 210."),
("16.2", "medium", "A bag has 4 red and 6 blue balls. Two balls are drawn one after another with replacement. Find the probability that both are red.", "ایک تھیلے میں 4 سرخ اور 6 نیلی گیندیں ہیں۔ دو گیندیں یکے بعد دیگرے واپس رکھ کر نکالی جاتی ہیں۔ دونوں کے سرخ ہونے کا امکان معلوم کیجیے۔",
 "P(red) = 4/10 = 2/5 each draw (independent). P(both red) = 2/5 × 2/5 = 4/25."),
], LONG=[])
