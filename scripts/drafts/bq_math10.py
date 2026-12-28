# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Mathematics 10 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Mathematics 10 book (National Curriculum 2006 edition, the edition prescribed for Class 10 in Balochistan;
units 1-13). Answers checked by scripts/check_bq_math10.py. Maths wrapped in ⟨ ⟩ for LTR in Urdu; answers English only.
MCQ: (sec, diff, q_en, q_ur, [en x4], [ur x4], why). SHORT: 3-mark questions (units 1-7).
LONG: whole questions; units 1-7 are 5-mark questions (Part III), units 8-13 are 7-mark theorems and constructions
(Part IV). (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Unit 1: Quadratic Equations ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "The standard form of a quadratic equation is:", "دو درجی مساوات کی معیاری شکل ہے:",
  ["ax² + bx + c = 0, a ≠ 0", "ax + b = 0", "ax³ + bx + c = 0", "ax² + bx = c², a = 0"], ["⟨ax² + bx + c = 0, a ≠ 0⟩", "⟨ax + b = 0⟩", "⟨ax³ + bx + c = 0⟩", "⟨ax² + bx = c², a = 0⟩"], "Highest power 2 and a must not be zero."),
 ("1.2", "easy", "The roots of x² − 9 = 0 are:", "⟨x² − 9 = 0⟩ کے جذر ہیں:",
  ["±3", "3 only", "9, −9", "±81"], ["⟨±3⟩", "صرف ⟨3⟩", "⟨9, −9⟩", "⟨±81⟩"], "x² = 9 gives x = ±3."),
 ("1.6", "medium", "An equation in which the variable appears under a radical sign is called a:", "وہ مساوات جس میں متغیر جذر کی علامت کے اندر ہو، کہلاتی ہے:",
  ["Radical equation", "Linear equation", "Exponential equation", "Reciprocal equation"], ["جذری مساوات", "خطی مساوات", "قوت نمائی مساوات", "معکوس مساوات"], "e.g. √(x + 3) = x − 3."),
], SHORT=[
 ("1.2", "easy", "Solve by factorization: x² − 5x + 6 = 0", "تجزی کے ذریعے حل کیجیے: ⟨x² − 5x + 6 = 0⟩",
  "(x − 2)(x − 3) = 0, so x = 2 or x = 3. Solution set {2, 3}."),
 ("1.2", "medium", "Solve by factorization: 2x² + 5x − 3 = 0", "تجزی کے ذریعے حل کیجیے: ⟨2x² + 5x − 3 = 0⟩",
  "2x² + 6x − x − 3 = 0 → 2x(x + 3) − 1(x + 3) = 0 → (2x − 1)(x + 3) = 0, so x = 1/2 or x = −3."),
 ("1.6", "easy", "Define a radical equation and give one example.", "جذری مساوات کی تعریف کیجیے اور ایک مثال دیجیے۔",
  "An equation in which the variable occurs under a radical sign is a radical equation, e.g. √(x + 7) = x + 1."),
], LONG=[
 ("1.3", "medium", "Solve by completing the square: x² + 6x − 7 = 0", "مربع مکمل کر کے حل کیجیے: ⟨x² + 6x − 7 = 0⟩",
  "x² + 6x = 7 → x² + 6x + 9 = 16 → (x + 3)² = 16 → x + 3 = ±4, so x = 1 or x = −7."),
 ("1.4", "medium", "Solve by using the quadratic formula: 3x² − 5x − 2 = 0", "دو درجی فارمولے سے حل کیجیے: ⟨3x² − 5x − 2 = 0⟩",
  "a = 3, b = −5, c = −2. x = [5 ± √(25 + 24)]/6 = (5 ± 7)/6, so x = 2 or x = −1/3."),
 ("1.6", "hard", "Solve the radical equation √(x + 7) = x + 1 and check the answers.", "جذری مساوات ⟨√(x + 7) = x + 1⟩ حل کیجیے اور جوابات کی پڑتال کیجیے۔",
  "Squaring: x + 7 = x² + 2x + 1 → x² + x − 6 = 0 → (x + 3)(x − 2) = 0, x = −3 or 2. Check: x = 2 gives √9 = 3 = 2 + 1 ✓; x = −3 gives √4 = 2 but −3 + 1 = −2 ✗ (extraneous). Solution set {2}."),
 ("1.5", "hard", "Solve: x⁴ − 13x² + 36 = 0", "حل کیجیے: ⟨x⁴ − 13x² + 36 = 0⟩",
  "Put y = x²: y² − 13y + 36 = 0 → (y − 4)(y − 9) = 0, y = 4 or 9. x² = 4 gives x = ±2; x² = 9 gives x = ±3. Solution set {±2, ±3}."),
])

# ───────── Unit 2: Theory of Quadratic Equations ─────────
U[2] = dict(MCQ=[
 ("2.2", "easy", "The sum of the cube roots of unity is:", "اکائی کے مکعب جذروں کا مجموعہ ہے:",
  ["0", "1", "2", "3"], ["⟨0⟩", "⟨1⟩", "⟨2⟩", "⟨3⟩"], "1 + ω + ω² = 0."),
 ("2.1", "medium", "The discriminant of ax² + bx + c = 0 is:", "⟨ax² + bx + c = 0⟩ کا ممیز ہے:",
  ["b² − 4ac", "b² + 4ac", "4ac − b²", "√(b² − 4ac)"], ["⟨b² − 4ac⟩", "⟨b² + 4ac⟩", "⟨4ac − b²⟩", "⟨√(b² − 4ac)⟩"], "Disc = b² − 4ac decides the nature of the roots."),
 ("2.3", "medium", "The sum of the roots of 3x² − 6x + 2 = 0 is:", "⟨3x² − 6x + 2 = 0⟩ کے جذروں کا مجموعہ ہے:",
  ["2", "−2", "2/3", "−6"], ["⟨2⟩", "⟨−2⟩", "⟨2/3⟩", "⟨−6⟩"], "Sum = −b/a = 6/3 = 2."),
 ("2.3", "medium", "The product of the roots of ax² + bx + c = 0 is:", "⟨ax² + bx + c = 0⟩ کے جذروں کا حاصل ضرب ہے:",
  ["c/a", "−b/a", "b/a", "−c/a"], ["⟨c/a⟩", "⟨−b/a⟩", "⟨b/a⟩", "⟨−c/a⟩"], "αβ = c/a."),
], SHORT=[
 ("2.1", "medium", "Discuss the nature of the roots of 2x² − 7x + 3 = 0.", "⟨2x² − 7x + 3 = 0⟩ کے جذروں کی نوعیت معلوم کیجیے۔",
  "Disc = b² − 4ac = 49 − 24 = 25 > 0 and a perfect square, so the roots are real, rational and unequal."),
 ("2.1", "medium", "Find k if the roots of x² + kx + 16 = 0 are equal.", "اگر ⟨x² + kx + 16 = 0⟩ کے جذر برابر ہوں تو ⟨k⟩ معلوم کیجیے۔",
  "For equal roots b² − 4ac = 0: k² − 64 = 0, so k = ±8."),
 ("2.2", "medium", "Evaluate ω²⁵ + ω²⁶ + 1, where ω is a complex cube root of unity.", "قیمت معلوم کیجیے: ⟨ω²⁵ + ω²⁶ + 1⟩، جہاں ⟨ω⟩ اکائی کا مختلط مکعب جذر ہے۔",
  "ω³ = 1, so ω²⁵ = (ω³)⁸·ω = ω and ω²⁶ = (ω³)⁸·ω² = ω². Then ω + ω² + 1 = 0."),
], LONG=[
 ("2.5", "medium", "Form the quadratic equation whose roots are 3 and −5.", "وہ دو درجی مساوات بنائیے جس کے جذر ⟨3⟩ اور ⟨−5⟩ ہوں۔",
  "S = 3 + (−5) = −2, P = 3 × (−5) = −15. x² − Sx + P = 0 → x² + 2x − 15 = 0."),
 ("2.4", "medium", "If α and β are the roots of x² − 5x + 6 = 0, find the value of α² + β².", "اگر ⟨α⟩ اور ⟨β⟩ مساوات ⟨x² − 5x + 6 = 0⟩ کے جذر ہوں تو ⟨α² + β²⟩ کی قیمت معلوم کیجیے۔",
  "α + β = 5, αβ = 6. α² + β² = (α + β)² − 2αβ = 25 − 12 = 13."),
 ("2.6", "hard", "Solve the simultaneous equations: x + y = 7, x² + y² = 25", "ہمزاد مساواتیں حل کیجیے: ⟨x + y = 7, x² + y² = 25⟩",
  "y = 7 − x. x² + (7 − x)² = 25 → 2x² − 14x + 24 = 0 → x² − 7x + 12 = 0 → x = 3 or 4. Then y = 4 or 3. Solution set {(3, 4), (4, 3)}."),
])

# ───────── Unit 3: Variations ─────────
U[3] = dict(MCQ=[
 ("3.2", "easy", "If y varies directly as x, then:", "اگر ⟨y⟩ راست تغیر کرے ⟨x⟩ کے ساتھ تو:",
  ["y = kx", "y = k/x", "xy = 1", "y = x + k"], ["⟨y = kx⟩", "⟨y = k/x⟩", "⟨xy = 1⟩", "⟨y = x + k⟩"], "Direct variation: y ∝ x, y = kx."),
 ("3.1", "medium", "The third proportional to 4 and 6 is:", "⟨4⟩ اور ⟨6⟩ کا تیسرا متناسب ہے:",
  ["9", "8", "12", "24"], ["⟨9⟩", "⟨8⟩", "⟨12⟩", "⟨24⟩"], "4 : 6 :: 6 : c gives c = 36/4 = 9."),
 ("3.1", "medium", "The mean proportional between 4 and 9 is:", "⟨4⟩ اور ⟨9⟩ کا وسطی متناسب ہے:",
  ["6", "13", "36", "6.5"], ["⟨6⟩", "⟨13⟩", "⟨36⟩", "⟨6.5⟩"], "√(4 × 9) = 6."),
], SHORT=[
 ("3.1", "easy", "Find x if 3 : x :: 12 : 20.", "⟨x⟩ معلوم کیجیے اگر ⟨3 : x :: 12 : 20⟩",
  "Product of means = product of extremes: 12x = 3 × 20 = 60, so x = 5."),
 ("3.2", "medium", "If y varies directly as x and y = 12 when x = 4, find y when x = 7.", "اگر ⟨y⟩ راست تغیر کرے ⟨x⟩ کے ساتھ اور ⟨x = 4⟩ پر ⟨y = 12⟩ ہو تو ⟨x = 7⟩ پر ⟨y⟩ معلوم کیجیے۔",
  "y = kx → 12 = 4k → k = 3. When x = 7, y = 3 × 7 = 21."),
 ("3.1", "easy", "Find the mean proportional between 9 and 16.", "⟨9⟩ اور ⟨16⟩ کا وسطی متناسب معلوم کیجیے۔",
  "Mean proportional = √(9 × 16) = √144 = 12 (or −12)."),
], LONG=[
 ("3.2", "medium", "If y varies inversely as x² and y = 4 when x = 3, find y when x = 6.", "اگر ⟨y⟩ معکوس تغیر کرے ⟨x²⟩ کے ساتھ اور ⟨x = 3⟩ پر ⟨y = 4⟩ ہو تو ⟨x = 6⟩ پر ⟨y⟩ معلوم کیجیے۔",
  "y = k/x² → 4 = k/9 → k = 36. When x = 6, y = 36/36 = 1."),
 ("3.4", "medium", "z varies jointly as x and y. If z = 24 when x = 2 and y = 3, find z when x = 5 and y = 6.", "⟨z⟩ مشترکہ تغیر کرتا ہے ⟨x⟩ اور ⟨y⟩ کے ساتھ۔ اگر ⟨x = 2, y = 3⟩ پر ⟨z = 24⟩ ہو تو ⟨x = 5, y = 6⟩ پر ⟨z⟩ معلوم کیجیے۔",
  "z = kxy → 24 = k × 2 × 3 → k = 4. z = 4 × 5 × 6 = 120."),
 ("3.5", "hard", "If a : b = c : d, use the k-method to show that (a + b)/(a − b) = (c + d)/(c − d).", "اگر ⟨a : b = c : d⟩ ہو تو ⟨k⟩ طریقے سے ثابت کیجیے کہ ⟨(a + b)/(a − b) = (c + d)/(c − d)⟩",
  "Let a/b = c/d = k, so a = bk and c = dk. LHS = (bk + b)/(bk − b) = (k + 1)/(k − 1). RHS = (dk + d)/(dk − d) = (k + 1)/(k − 1). LHS = RHS."),
])

# ───────── Unit 4: Partial Fractions ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "A rational fraction P(x)/Q(x) is proper when:", "ناطق کسر ⟨P(x)/Q(x)⟩ واجب ہوتی ہے جب:",
  ["Degree of P(x) < degree of Q(x)", "Degree of P(x) > degree of Q(x)", "Degree of P(x) = degree of Q(x)", "Q(x) = 0"], ["⟨P(x)⟩ کا درجہ ⟨Q(x)⟩ کے درجے سے کم ہو", "⟨P(x)⟩ کا درجہ ⟨Q(x)⟩ سے زیادہ ہو", "دونوں کے درجے برابر ہوں", "⟨Q(x) = 0⟩ ہو"], "Proper: numerator degree less than denominator degree."),
 ("4.2", "medium", "The form of the partial fractions of x/((x + 1)(x + 2)) is:", "⟨x/((x + 1)(x + 2))⟩ کی جزوی کسور کی شکل ہے:",
  ["A/(x + 1) + B/(x + 2)", "A/(x + 1) + (Bx + C)/(x + 2)", "Ax/(x + 1)", "A/(x + 1)²"], ["⟨A/(x + 1) + B/(x + 2)⟩", "⟨A/(x + 1) + (Bx + C)/(x + 2)⟩", "⟨Ax/(x + 1)⟩", "⟨A/(x + 1)²⟩"], "Distinct linear factors give constant numerators."),
], SHORT=[
 ("4.2", "medium", "Resolve into partial fractions: 1/((x − 1)(x + 1))", "جزوی کسور میں تحلیل کیجیے: ⟨1/((x − 1)(x + 1))⟩",
  "1 = A(x + 1) + B(x − 1). x = 1: A = 1/2; x = −1: B = −1/2. So 1/((x − 1)(x + 1)) = 1/(2(x − 1)) − 1/(2(x + 1))."),
 ("4.1", "easy", "Define proper and improper rational fractions.", "واجب اور غیر واجب ناطق کسور کی تعریف کیجیے۔",
  "P(x)/Q(x) is proper if the degree of P(x) is less than the degree of Q(x), e.g. (x + 1)/(x² + 3). It is improper if the degree of P(x) is equal to or greater than that of Q(x), e.g. (x² + 1)/(x − 1)."),
], LONG=[
 ("4.2", "medium", "Resolve into partial fractions: (5x + 1)/((x − 1)(x + 1))", "جزوی کسور میں تحلیل کیجیے: ⟨(5x + 1)/((x − 1)(x + 1))⟩",
  "5x + 1 = A(x + 1) + B(x − 1). x = 1: 6 = 2A, A = 3. x = −1: −4 = −2B, B = 2. So (5x + 1)/((x − 1)(x + 1)) = 3/(x − 1) + 2/(x + 1)."),
 ("4.3", "hard", "Resolve into partial fractions: (2x + 3)/(x + 1)²", "جزوی کسور میں تحلیل کیجیے: ⟨(2x + 3)/(x + 1)²⟩",
  "2x + 3 = A(x + 1) + B. x = −1: B = 1. Comparing x: A = 2. So (2x + 3)/(x + 1)² = 2/(x + 1) + 1/(x + 1)²."),
])

# ───────── Unit 5: Sets and Functions ─────────
U[5] = dict(MCQ=[
 ("5.1", "medium", "(A ∪ B)ᶜ is equal to:", "⟨(A ∪ B)ᶜ⟩ برابر ہے:",
  ["Aᶜ ∩ Bᶜ", "Aᶜ ∪ Bᶜ", "A ∩ B", "A ∪ B"], ["⟨Aᶜ ∩ Bᶜ⟩", "⟨Aᶜ ∪ Bᶜ⟩", "⟨A ∩ B⟩", "⟨A ∪ B⟩"], "De Morgan's law."),
 ("5.1", "medium", "If A ⊆ B, then A ∩ B is:", "اگر ⟨A ⊆ B⟩ ہو تو ⟨A ∩ B⟩ ہے:",
  ["A", "B", "∅", "Bᶜ"], ["⟨A⟩", "⟨B⟩", "⟨∅⟩", "⟨Bᶜ⟩"], "Every element of A is in B, so the common part is A."),
 ("5.3", "easy", "If n(A) = 2 and n(B) = 3, then n(A × B) is:", "اگر ⟨n(A) = 2⟩ اور ⟨n(B) = 3⟩ ہو تو ⟨n(A × B)⟩ ہے:",
  ["6", "5", "8", "9"], ["⟨6⟩", "⟨5⟩", "⟨8⟩", "⟨9⟩"], "n(A × B) = n(A) × n(B) = 6."),
 ("5.5", "medium", "A function f: A → B in which every element of B is an image of some element of A is called:", "وہ تفاعل ⟨f: A → B⟩ جس میں ⟨B⟩ کا ہر رکن ⟨A⟩ کے کسی رکن کا عکس ہو، کہلاتا ہے:",
  ["Onto function", "Into function", "Constant function", "Identity function"], ["آن ٹو تفاعل", "اِن ٹو تفاعل", "مستقل تفاعل", "شناختی تفاعل"], "Range = B means onto."),
], SHORT=[
 ("5.1", "easy", "If A = {2, 4, 6, 8} and B = {1, 2, 3, 4}, find A ∩ B and A − B.", "اگر ⟨A = {2, 4, 6, 8}⟩ اور ⟨B = {1, 2, 3, 4}⟩ ہوں تو ⟨A ∩ B⟩ اور ⟨A − B⟩ معلوم کیجیے۔",
  "A ∩ B = {2, 4}; A − B = {6, 8}."),
 ("5.3", "easy", "If A = {1, 2} and B = {a, b}, find A × B.", "اگر ⟨A = {1, 2}⟩ اور ⟨B = {a, b}⟩ ہوں تو ⟨A × B⟩ معلوم کیجیے۔",
  "A × B = {(1, a), (1, b), (2, a), (2, b)}."),
], LONG=[
 ("5.1", "medium", "If U = {1, 2, 3, 4, 5, 6, 7, 8}, A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, verify De Morgan's law (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ.", "اگر ⟨U = {1, 2, 3, 4, 5, 6, 7, 8}⟩، ⟨A = {1, 2, 3, 4}⟩ اور ⟨B = {3, 4, 5, 6}⟩ ہوں تو ڈی مارگن کے قانون ⟨(A ∪ B)ᶜ = Aᶜ ∩ Bᶜ⟩ کی تصدیق کیجیے۔",
  "A ∪ B = {1, 2, 3, 4, 5, 6}, so (A ∪ B)ᶜ = {7, 8}. Aᶜ = {5, 6, 7, 8}, Bᶜ = {1, 2, 7, 8}, so Aᶜ ∩ Bᶜ = {7, 8}. Both sides are equal, so the law is verified."),
 ("5.4", "medium", "If A = {1, 2, 3} and B = {2, 4}, find the relation R = {(a, b) : a < b} in A × B, and write its domain and range.", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {2, 4}⟩ ہوں تو ⟨A × B⟩ میں رشتہ ⟨R = {(a, b) : a < b}⟩ معلوم کیجیے اور اس کا ڈومین اور رینج لکھیے۔",
  "A × B = {(1, 2), (1, 4), (2, 2), (2, 4), (3, 2), (3, 4)}. R = {(1, 2), (1, 4), (2, 4), (3, 4)}. Domain = {1, 2, 3}, range = {2, 4}."),
])

# ───────── Unit 6: Basic Statistics ─────────
U[6] = dict(MCQ=[
 ("6.1", "easy", "A histogram is a graph of a:", "ہسٹوگرام گراف ہے:",
  ["Frequency distribution", "Class limit", "Ungrouped data", "Cumulative angle"], ["تعددی تقسیم کا", "جماعتی حد کا", "غیر گروہ بند مواد کا", "مجموعی زاویے کا"], "A histogram shows a frequency distribution with bars."),
 ("6.3", "easy", "The value that occurs most often in data is the:", "وہ قیمت جو مواد میں سب سے زیادہ بار آئے، کہلاتی ہے:",
  ["Mode", "Mean", "Median", "Range"], ["عادہ (موڈ)", "اوسط", "وسطانیہ", "سعت"], "Mode = most frequent value."),
 ("6.5", "medium", "The range of 7, 3, 12, 9, 5 is:", "⟨7, 3, 12, 9, 5⟩ کی سعت ہے:",
  ["9", "12", "7", "5"], ["⟨9⟩", "⟨12⟩", "⟨7⟩", "⟨5⟩"], "Range = largest − smallest = 12 − 3 = 9."),
], SHORT=[
 ("6.2", "easy", "Find the arithmetic mean of 12, 15, 18, 21, 24.", "⟨12, 15, 18, 21, 24⟩ کا حسابی اوسط معلوم کیجیے۔",
  "Mean = (12 + 15 + 18 + 21 + 24)/5 = 90/5 = 18."),
 ("6.3", "easy", "Find the median of 3, 7, 9, 4, 6.", "⟨3, 7, 9, 4, 6⟩ کا وسطانیہ معلوم کیجیے۔",
  "Arranged: 3, 4, 6, 7, 9. n = 5, the middle (3rd) value is 6, so the median is 6."),
 ("6.4", "medium", "Find the geometric mean of 2 and 8, and the harmonic mean of 2, 3 and 6.", "⟨2⟩ اور ⟨8⟩ کا جیومیٹرک اوسط اور ⟨2, 3, 6⟩ کا ہارمونک اوسط معلوم کیجیے۔",
  "G.M. = √(2 × 8) = 4. H.M. = 3/(1/2 + 1/3 + 1/6) = 3/1 = 3."),
], LONG=[
 ("6.2", "medium", "Find the arithmetic mean of 12, 15, 18, 20, 25 by the direct method and by the indirect method (assumed mean 18).", "⟨12, 15, 18, 20, 25⟩ کا حسابی اوسط براہِ راست طریقے اور بالواسطہ طریقے (فرضی اوسط ⟨18⟩) سے معلوم کیجیے۔",
  "Direct: mean = 90/5 = 18. Indirect: deviations D = x − 18 are −6, −3, 0, 2, 7; ΣD = 0; mean = A + ΣD/n = 18 + 0 = 18."),
 ("6.5", "hard", "Find the variance and standard deviation of 2, 4, 4, 4, 5, 5, 7, 9.", "⟨2, 4, 4, 4, 5, 5, 7, 9⟩ کا تغیر (ویری اینس) اور معیاری انحراف معلوم کیجیے۔",
  "Mean = 40/8 = 5. Squared deviations: 9, 1, 1, 1, 0, 0, 4, 16; sum = 32. Variance = 32/8 = 4. Standard deviation = √4 = 2."),
])

# ───────── Unit 7: Introduction to Trigonometry ─────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "π radians is equal to:", "⟨π⟩ ریڈین برابر ہے:",
  ["180°", "90°", "360°", "57.3°"], ["⟨180°⟩", "⟨90°⟩", "⟨360°⟩", "⟨57.3°⟩"], "π rad = 180°."),
 ("7.4", "easy", "sin²θ + cos²θ is equal to:", "⟨sin²θ + cos²θ⟩ برابر ہے:",
  ["1", "0", "tan²θ", "sec²θ"], ["⟨1⟩", "⟨0⟩", "⟨tan²θ⟩", "⟨sec²θ⟩"], "Fundamental identity."),
 ("7.2", "medium", "The length of an arc of a circle of radius r subtending an angle θ (radians) at the centre is:", "رداس ⟨r⟩ والے دائرے کی اس قوس کی لمبائی جو مرکز پر ⟨θ⟩ ریڈین کا زاویہ بنائے:",
  ["l = rθ", "l = r/θ", "l = r²θ", "l = ½r²θ"], ["⟨l = rθ⟩", "⟨l = r/θ⟩", "⟨l = r²θ⟩", "⟨l = ½r²θ⟩"], "Arc length l = rθ."),
], SHORT=[
 ("7.1", "easy", "Convert 150° into radians.", "⟨150°⟩ کو ریڈین میں تبدیل کیجیے۔",
  "150° = 150 × π/180 = 5π/6 radians."),
 ("7.2", "medium", "Find the length of the arc of a circle of radius 10 cm that subtends an angle of 1.5 radians at the centre.", "⟨10 cm⟩ رداس والے دائرے کی اس قوس کی لمبائی معلوم کیجیے جو مرکز پر ⟨1.5⟩ ریڈین کا زاویہ بناتی ہے۔",
  "l = rθ = 10 × 1.5 = 15 cm."),
 ("7.2", "medium", "Find the area of a sector of a circle of radius 6 cm whose central angle is π/3 radians.", "⟨6 cm⟩ رداس والے دائرے کے اس قطاع کا رقبہ معلوم کیجیے جس کا مرکزی زاویہ ⟨π/3⟩ ریڈین ہے۔",
  "Area = ½r²θ = ½ × 36 × π/3 = 6π ≈ 18.85 cm²."),
], LONG=[
 ("7.4", "medium", "Prove that (1 − sin θ)/cos θ = cos θ/(1 + sin θ).", "ثابت کیجیے: ⟨(1 − sin θ)/cos θ = cos θ/(1 + sin θ)⟩",
  "Multiply numerator and denominator of the LHS by (1 + sin θ): (1 − sin θ)(1 + sin θ)/(cos θ(1 + sin θ)) = (1 − sin²θ)/(cos θ(1 + sin θ)) = cos²θ/(cos θ(1 + sin θ)) = cos θ/(1 + sin θ) = RHS."),
 ("7.5", "medium", "From a point 50 m from the foot of a tower on level ground, the angle of elevation of the top of the tower is 60°. Find the height of the tower.", "ہموار زمین پر مینار کے قدم سے ⟨50 m⟩ دور ایک نقطے سے مینار کی چوٹی کا زاویۂ بلندی ⟨60°⟩ ہے۔ مینار کی اونچائی معلوم کیجیے۔",
  "tan 60° = h/50 → h = 50 × √3 = 50 × 1.732 ≈ 86.6 m."),
])

# ───────── Unit 8: Projection of a Side of a Triangle ─────────
U[8] = dict(MCQ=[], SHORT=[], LONG=[
 ("8.1", "hard", "Prove that in an obtuse-angled triangle, the square on the side opposite the obtuse angle is equal to the sum of the squares on the other two sides plus twice the rectangle contained by one of those sides and the projection on it of the other.", "ثابت کیجیے کہ منفرجہ الزاویہ مثلث میں منفرجہ زاویے کے مقابل ضلع کا مربع باقی دو اضلاع کے مربعوں کے مجموعے اور ان میں سے ایک ضلع اور اس پر دوسرے ضلع کے ظل سے بنے مستطیل کے دوگنے کے برابر ہوتا ہے۔",
  "Given: △ABC with ∠ACB obtuse; AD ⟂ BC produced, so CD is the projection of AC on BC. To prove: AB² = AC² + BC² + 2BC·CD. Proof: In right △ADB, AB² = AD² + BD² = AD² + (BC + CD)² = AD² + BC² + CD² + 2BC·CD. In right △ADC, AD² + CD² = AC². So AB² = AC² + BC² + 2BC·CD."),
])

# ───────── Unit 9: Chords of a Circle ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "A chord that passes through the centre of a circle is called a:", "وہ وتر جو دائرے کے مرکز سے گزرے، کہلاتا ہے:",
  ["Diameter", "Radius", "Secant", "Tangent"], ["قطر", "رداس", "قاطع", "مماس"], "The longest chord through the centre is the diameter."),
 ("9.2", "medium", "The perpendicular from the centre of a circle to a chord:", "دائرے کے مرکز سے وتر پر عمود:",
  ["Bisects the chord", "Is equal to the chord", "Is parallel to the chord", "Trisects the chord"], ["وتر کی تنصیف کرتا ہے", "وتر کے برابر ہوتا ہے", "وتر کے متوازی ہوتا ہے", "وتر کو تین حصوں میں بانٹتا ہے"], "Standard theorem."),
], SHORT=[], LONG=[
 ("9.2", "hard", "Prove that the perpendicular from the centre of a circle on a chord bisects it.", "ثابت کیجیے کہ دائرے کے مرکز سے کسی وتر پر عمود اس کی تنصیف کرتا ہے۔",
  "Given: circle with centre O, chord AB, OM ⟂ AB. To prove: AM = MB. Construction: join OA and OB. Proof: In right △OAM and △OBM, OA = OB (radii), OM = OM (common), ∠OMA = ∠OMB = 90°. So △OAM ≅ △OBM (H.S. postulate), hence AM = MB."),
 ("9.1", "hard", "Prove that one and only one circle can pass through three non-collinear points.", "ثابت کیجیے کہ تین غیر ہم خط نقاط سے ایک اور صرف ایک دائرہ گزر سکتا ہے۔",
  "Given: non-collinear points A, B, C. Join AB and BC; draw their right bisectors LM and PQ, which meet at O (they are not parallel since AB and BC are not parallel). Every point on LM is equidistant from A and B, so OA = OB; every point on PQ is equidistant from B and C, so OB = OC. Hence OA = OB = OC and the circle with centre O and radius OA passes through A, B and C. The two bisectors meet at only one point, so there is only one such circle."),
])

# ───────── Unit 10: Tangent to a Circle ─────────
U[10] = dict(MCQ=[
 ("10.1", "easy", "The tangent and the radius of a circle at the point of contact are:", "نقطۂ تماس پر دائرے کا مماس اور رداس:",
  ["Perpendicular", "Parallel", "Equal", "Collinear"], ["عمودی", "متوازی", "برابر", "ہم خط"], "A tangent is perpendicular to the radius at the point of contact."),
 ("10.2", "medium", "The length of a tangent from a point 13 cm from the centre of a circle of radius 5 cm is:", "⟨5 cm⟩ رداس والے دائرے کے مرکز سے ⟨13 cm⟩ دور نقطے سے کھینچے گئے مماس کی لمبائی ہے:",
  ["12 cm", "8 cm", "18 cm", "10 cm"], ["⟨12 cm⟩", "⟨8 cm⟩", "⟨18 cm⟩", "⟨10 cm⟩"], "√(13² − 5²) = 12."),
], SHORT=[], LONG=[
 ("10.2", "hard", "Prove that the two tangents drawn to a circle from an external point are equal in length.", "ثابت کیجیے کہ کسی بیرونی نقطے سے دائرے پر کھینچے گئے دونوں مماس لمبائی میں برابر ہوتے ہیں۔",
  "Given: circle with centre O; PA and PB tangents from P touching at A and B. To prove: PA = PB. Construction: join OA, OB and OP. Proof: ∠OAP = ∠OBP = 90° (radius ⟂ tangent). In right △OAP and △OBP, OP = OP (common), OA = OB (radii). So △OAP ≅ △OBP (H.S.), hence PA = PB."),
 ("10.1", "hard", "Prove that a tangent to a circle is perpendicular to the radius drawn to the point of contact.", "ثابت کیجیے کہ دائرے کا مماس نقطۂ تماس تک کھینچے گئے رداس پر عمود ہوتا ہے۔",
  "Given: circle with centre O, tangent AB touching at C. To prove: OC ⟂ AB. Proof: take any other point D on AB; D lies outside the circle (a tangent meets the circle at one point only), so OD > OC. Thus OC is the shortest distance from O to the line AB, and the shortest distance from a point to a line is the perpendicular. Hence OC ⟂ AB."),
])

# ───────── Unit 11: Chords and Arcs ─────────
U[11] = dict(MCQ=[
 ("11.1", "medium", "Equal chords of a circle subtend ... angles at the centre:", "دائرے کے برابر وتر مرکز پر ... زاویے بناتے ہیں:",
  ["Equal", "Unequal", "Right", "Supplementary"], ["برابر", "غیر برابر", "قائمہ", "متمم (سپلیمنٹری)"], "Congruent chords subtend equal central angles."),
], SHORT=[], LONG=[
 ("11.1", "hard", "Prove that if two arcs of a circle are congruent, then the corresponding chords are equal.", "ثابت کیجیے کہ اگر دائرے کی دو قوسیں متماثل ہوں تو ان کے مطابق وتر برابر ہوتے ہیں۔",
  "Given: circle with centre O, arc AB ≅ arc CD. To prove: chord AB = chord CD. Construction: join OA, OB, OC, OD. Proof: congruent arcs subtend equal angles at the centre, so ∠AOB = ∠COD. In △AOB and △COD, OA = OC and OB = OD (radii) and the included angles are equal, so △AOB ≅ △COD (S.A.S.). Hence AB = CD."),
])

# ───────── Unit 12: Angle in a Segment of a Circle ─────────
U[12] = dict(MCQ=[
 ("12.1", "easy", "An angle inscribed in a semicircle is a ... angle:", "نصف دائرے میں بننے والا زاویہ ... زاویہ ہوتا ہے:",
  ["Right", "Acute", "Obtuse", "Straight"], ["قائمہ", "حادّہ", "منفرجہ", "مستقیم"], "The angle in a semicircle is 90°."),
 ("12.2", "medium", "The opposite angles of a cyclic quadrilateral are:", "دائروی چوکور کے مخالف زاویے ہوتے ہیں:",
  ["Supplementary", "Complementary", "Equal", "Right angles always"], ["متمم (سپلیمنٹری)", "مکمل کنندہ (کمپلیمنٹری)", "برابر", "ہمیشہ قائمہ"], "Their sum is 180°."),
], SHORT=[], LONG=[
 ("12.2", "hard", "Prove that the opposite angles of any quadrilateral inscribed in a circle are supplementary.", "ثابت کیجیے کہ دائرے میں بنی کسی بھی چوکور کے مخالف زاویے متمم ہوتے ہیں۔",
  "Given: ABCD inscribed in a circle with centre O. To prove: ∠B + ∠D = 180°. Construction: join OA and OC. Proof: the angle at the centre is twice the angle at the circumference on the same arc, so ∠AOC (reflex side) = 2∠B and ∠AOC (other side) = 2∠D. The two angles at O together make 360°, so 2∠B + 2∠D = 360°, i.e. ∠B + ∠D = 180°. Similarly ∠A + ∠C = 180°."),
 ("12.1", "hard", "Prove that the angle in a semicircle is a right angle.", "ثابت کیجیے کہ نصف دائرے میں بننے والا زاویہ قائمہ ہوتا ہے۔",
  "Given: AB is a diameter of a circle with centre O and C is any point on the circle. To prove: ∠ACB = 90°. Proof: the angle at the centre on arc AB is the straight angle ∠AOB = 180°, and the angle at the circumference on the same arc is half of it, so ∠ACB = 180°/2 = 90°. (Or: OA = OB = OC, so ∠OAC = ∠OCA and ∠OBC = ∠OCB; the angles of △ABC add to 180°, so 2∠ACB = 180°.)"),
])

# ───────── Unit 13: Practical Geometry: Circles ─────────
U[13] = dict(MCQ=[], SHORT=[], LONG=[
 ("13.1", "medium", "Draw a circle passing through the vertices of a triangle ABC with AB = 5 cm, BC = 6 cm and CA = 4 cm (circumscribe the triangle). Write the steps.", "ایک مثلث ⟨ABC⟩ بنائیے جس میں ⟨AB = 5 cm⟩، ⟨BC = 6 cm⟩ اور ⟨CA = 4 cm⟩ ہوں اور اس کے راسوں سے گزرنے والا دائرہ بنائیے (محیطی دائرہ)۔ مراحل لکھیے۔",
  "Steps: (1) draw BC = 6 cm; with centre B radius 5 cm and centre C radius 4 cm draw arcs meeting at A; join AB and AC. (2) Draw the right bisectors of AB and BC; let them meet at O. (3) With centre O and radius OA draw a circle; it passes through A, B and C. This is the circumcircle."),
 ("13.2", "medium", "Draw a circle of radius 3 cm and draw two tangents to it from a point P 7 cm from its centre. Write the steps.", "⟨3 cm⟩ رداس کا دائرہ بنائیے اور اس کے مرکز سے ⟨7 cm⟩ دور نقطے ⟨P⟩ سے اس پر دو مماس کھینچیے۔ مراحل لکھیے۔",
  "Steps: (1) draw a circle with centre O and radius 3 cm; mark P with OP = 7 cm. (2) Bisect OP at M. (3) With centre M and radius MO draw a circle cutting the given circle at A and B. (4) Join PA and PB; these are the tangents (∠OAP = ∠OBP = 90°, angles in semicircles). Each tangent is √(49 − 9) = √40 ≈ 6.32 cm long."),
])
