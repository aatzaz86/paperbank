# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Mathematics 9 — bilingual (English + Urdu). Written by PaperBank in our own words from
the BTBB Mathematics 9 book (National Curriculum 2022-23), 11 units. Numericals verified by
scripts/check_bq_math9.py. Built with the bilingual chapter-engine pipeline (build_sd_ph9.build); formulas,
numbers and English symbols read left-to-right, so they are wrapped in ⟨ ⟩ in the Urdu text. The English
answer (ans) is not translated.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Unit 1: Real Numbers ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "Which of the following is not a real number?", "درج ذیل میں سے کون سا حقیقی عدد نہیں ہے؟",
  ["√(−9)", "√16", "−5", "3.14"], ["⟨√(−9)⟩", "⟨√16⟩", "⟨−5⟩", "⟨3.14⟩"], "The square root of a negative number is not real (it is imaginary)."),
 ("1.1", "easy", "Which of the following is an irrational number?", "درج ذیل میں سے کون سا غیر ناطق عدد ہے؟",
  ["√2", "0.25", "−3", "1/8"], ["⟨√2⟩", "⟨0.25⟩", "⟨−3⟩", "⟨1/8⟩"], "√2 cannot be written as a simple fraction, so it is irrational."),
 ("1.2", "medium", "If a = b then a + c = b + c. This property is called the:", "اگر ⟨a = b⟩ ہو تو ⟨a + c = b + c⟩۔ یہ خاصیت کہلاتی ہے:",
  ["Additive property", "Reflexive property", "Symmetric property", "Transitive property"], ["جمعی خاصیت", "انعکاسی خاصیت", "تناظری خاصیت", "متعدی خاصیت"], "Adding the same quantity to equal numbers keeps them equal (additive property of equality)."),
 ("1.2", "medium", "If a < b and c < 0, then:", "اگر ⟨a < b⟩ اور ⟨c < 0⟩ ہو تو:",
  ["ac > bc", "ac < bc", "ac = bc", "ac ≤ bc"], ["⟨ac > bc⟩", "⟨ac < bc⟩", "⟨ac = bc⟩", "⟨ac ≤ bc⟩"], "Multiplying an inequality by a negative number reverses it."),
 ("1.2", "medium", "If a < b and b < c, then a < c. This property is called:", "اگر ⟨a < b⟩ اور ⟨b < c⟩ ہو تو ⟨a < c⟩۔ یہ خاصیت کہلاتی ہے:",
  ["Transitive property", "Reflexive property", "Trichotomy property", "Additive property"], ["متعدی خاصیت", "انعکاسی خاصیت", "تثلیثی خاصیت", "جمعی خاصیت"], "The transitive property links two inequalities."),
 ("1.3", "medium", "The simplified form of x⁵ ÷ x² is:", "⟨x⁵ ÷ x²⟩ کی سادہ شکل ہے:",
  ["x³", "x²", "x⁴", "x⁷"], ["⟨x³⟩", "⟨x²⟩", "⟨x⁴⟩", "⟨x⁷⟩"], "By the law of indices, x⁵/x² = x^(5−2) = x³."),
 ("1.3", "medium", "In the radical ⁿ√(x + y + z), the radicand is:", "جذر ⟨ⁿ√(x + y + z)⟩ میں تحتِ جذر ہے:",
  ["x + y + z", "x", "y", "n"], ["⟨x + y + z⟩", "⟨x⟩", "⟨y⟩", "⟨n⟩"], "The quantity under the radical sign is the radicand."),
], SHORT=[
 ("1.1", "easy", "Define a rational and an irrational number with one example of each.", "ناطق اور غیر ناطق عدد کی تعریف ایک ایک مثال سمیت کیجیے۔",
  "A rational number can be written as p/q with q ≠ 0 (e.g. 3/4); an irrational number cannot be written as such a fraction and has a non-terminating, non-repeating decimal (e.g. √2)."),
 ("1.2", "medium", "State the closure property of real numbers for addition and multiplication.", "حقیقی اعداد کی جمع اور ضرب کے لیے بندشی خاصیت (closure) بیان کیجیے۔",
  "For all real numbers a and b, a + b is a real number and a × b is a real number; the set of real numbers is closed under addition and multiplication."),
 ("1.2", "medium", "State the trichotomy property of real numbers.", "حقیقی اعداد کی تثلیثی خاصیت (trichotomy) بیان کیجیے۔",
  "For any two real numbers a and b, exactly one of the following is true: a < b, a = b or a > b."),
 ("1.3", "medium", "State any three laws of exponents (indices).", "اشاریوں (exponents) کے کوئی تین قوانین بیان کیجیے۔",
  "aᵐ·aⁿ = aᵐ⁺ⁿ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ (a ≠ 0); (aᵐ)ⁿ = aᵐⁿ. Also (ab)ⁿ = aⁿbⁿ and a⁻ⁿ = 1/aⁿ."),
 ("1.3", "medium", "Simplify (x⁴ · x⁻² )/x.", "⟨(x⁴ · x⁻²)/x⟩ کو سادہ کیجیے۔",
  "x⁴·x⁻² = x², and x²/x = x¹ = x."),
], LONG=[
 ("1.3", "hard", "Simplify (625 x⁴ y⁻⁸ / 81 x⁻⁸ y⁻⁴)^(1/4).", "⟨(625 x⁴ y⁻⁸ / 81 x⁻⁸ y⁻⁴)^(1/4)⟩ کو سادہ کیجیے۔",
  "Inside: (625/81) x^(4−(−8)) y^(−8−(−4)) = (625/81) x¹² y⁻⁴. Taking the 1/4 power: (625)^(1/4)/(81)^(1/4) × x³ y⁻¹ = (5/3) x³ / y. So the answer is 5x³/(3y)."),
 ("1.2", "medium", "Verify the distributive property a(b + c) = ab + ac for a = 2, b = 3, c = 5.", "⟨a = 2, b = 3, c = 5⟩ کے لیے تقسیمی خاصیت ⟨a(b + c) = ab + ac⟩ کی تصدیق کیجیے۔",
  "Left side: 2(3 + 5) = 2 × 8 = 16. Right side: 2×3 + 2×5 = 6 + 10 = 16. Both sides are equal, so the property is verified."),
])

# ───────── Unit 2: Logarithms ─────────
U[2] = dict(MCQ=[
 ("2.2", "easy", "If log₁₀ x = 4, then x is:", "اگر ⟨log₁₀ x = 4⟩ ہو تو ⟨x⟩ ہے:",
  ["10000", "500", "100", "1000"], ["⟨10000⟩", "⟨500⟩", "⟨100⟩", "⟨1000⟩"], "log₁₀ x = 4 means x = 10⁴ = 10000."),
 ("2.3", "medium", "The characteristic of log 34.67 is:", "⟨log 34.67⟩ کا خاصہ (characteristic) ہے:",
  ["1", "0", "2", "4"], ["⟨1⟩", "⟨0⟩", "⟨2⟩", "⟨4⟩"], "For a number with two digits before the decimal, the characteristic is (2 − 1) = 1."),
 ("2.3", "easy", "The base of the common logarithm is:", "عام لاگرتھم کی اساس ہے:",
  ["10", "5", "e", "100"], ["⟨10⟩", "⟨5⟩", "⟨e⟩", "⟨100⟩"], "Common logarithms use base 10."),
 ("2.2", "medium", "log abc is equal to:", "⟨log abc⟩ برابر ہے:",
  ["log a + log b + log c", "log a · log b · log c", "log a − log b − log c", "log(a/bc)"], ["⟨log a + log b + log c⟩", "⟨log a · log b · log c⟩", "⟨log a − log b − log c⟩", "⟨log(a/bc)⟩"], "The logarithm of a product equals the sum of the logarithms."),
 ("2.1", "medium", "The scientific notation of 0.00675 is:", "⟨0.00675⟩ کا سائنسی اندازِ تحریر ہے:",
  ["6.75×10⁻³", "6.75×10³", "0.675×10⁻²", "67.5×10⁻⁴"], ["⟨6.75×10⁻³⟩", "⟨6.75×10³⟩", "⟨0.675×10⁻²⟩", "⟨67.5×10⁻⁴⟩"], "0.00675 = 6.75 × 10⁻³ in standard (scientific) form."),
 ("2.2", "medium", "log(a/b) is equal to:", "⟨log(a/b)⟩ برابر ہے:",
  ["log a − log b", "log a + log b", "log a · log b", "log b − log a"], ["⟨log a − log b⟩", "⟨log a + log b⟩", "⟨log a · log b⟩", "⟨log b − log a⟩"], "The logarithm of a quotient equals the difference of the logarithms."),
], SHORT=[
 ("2.2", "easy", "Define logarithm of a number.", "کسی عدد کے لاگرتھم کی تعریف کیجیے۔",
  "If aˣ = y (a > 0, a ≠ 1), then x is called the logarithm of y to the base a, written x = logₐ y."),
 ("2.3", "medium", "Differentiate between common and natural logarithm.", "عام اور قدرتی لاگرتھم میں فرق واضح کیجیے۔",
  "A common logarithm has base 10 (written log), while a natural logarithm has base e ≈ 2.718 (written ln)."),
 ("2.3", "medium", "Define the characteristic and mantissa of a logarithm.", "لاگرتھم کے خاصہ (characteristic) اور اعشاریہ (mantissa) کی تعریف کیجیے۔",
  "The characteristic is the integral (whole-number) part of a common logarithm and the mantissa is its decimal (fractional) part, which is always positive."),
 ("2.2", "medium", "State the three basic laws of logarithms.", "لاگرتھم کے تین بنیادی قوانین بیان کیجیے۔",
  "log(mn) = log m + log n; log(m/n) = log m − log n; log(mⁿ) = n log m."),
 ("2.3", "easy", "Write the characteristic of log 2.56 and of log 256.", "⟨log 2.56⟩ اور ⟨log 256⟩ کا خاصہ لکھیے۔",
  "log 2.56 has characteristic 0 (one digit before the decimal), and log 256 has characteristic 2 (three digits before the decimal)."),
], LONG=[
 ("2.2", "medium", "Using the laws of logarithms, write log(x² y / z³) as a sum and difference of logarithms.", "لاگرتھم کے قوانین کی مدد سے ⟨log(x² y / z³)⟩ کو لاگرتھموں کے مجموعے اور فرق کی صورت میں لکھیے۔",
  "log(x² y / z³) = log x² + log y − log z³ = 2 log x + log y − 3 log z."),
 ("2.4", "hard", "A saving account has a balance of Rs 60000. The bank pays 8% annual interest compounded annually. Find the balance at the end of 2 years.", "ایک بچت کھاتے میں ⟨60000⟩ روپے ہیں۔ بینک سالانہ ⟨8٪⟩ سود مرکب (compound) دیتا ہے۔ ⟨2⟩ سال کے اختتام پر رقم معلوم کیجیے۔",
  "Amount = P(1 + r)ⁿ = 60000 × (1 + 0.08)² = 60000 × 1.1664 = Rs 69984."),
])

# ───────── Unit 3: Sets and Functions ─────────
U[3] = dict(MCQ=[
 ("3.1", "easy", "If A = {1, 2, 3} and B = {3, 4}, then A ∪ B is:", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ ہو تو ⟨A ∪ B⟩ ہے:",
  ["{1, 2, 3, 4}", "{3}", "{1, 2}", "{4}"], ["⟨{1, 2, 3, 4}⟩", "⟨{3}⟩", "⟨{1, 2}⟩", "⟨{4}⟩"], "The union contains every element of A or B."),
 ("3.1", "easy", "For A = {1, 2, 3} and B = {3, 4}, A ∩ B is:", "⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ کے لیے ⟨A ∩ B⟩ ہے:",
  ["{3}", "{1, 2, 3, 4}", "{ }", "{1, 2}"], ["⟨{3}⟩", "⟨{1, 2, 3, 4}⟩", "⟨{ }⟩", "⟨{1, 2}⟩"], "The intersection keeps the common element 3."),
 ("3.2", "medium", "The law (A ∪ B)′ = A′ ∩ B′ is called:", "قانون ⟨(A ∪ B)′ = A′ ∩ B′⟩ کہلاتا ہے:",
  ["De Morgan's law", "Commutative law", "Associative law", "Distributive law"], ["ڈی مورگن کا قانون", "تبادلے کا قانون", "ترتیب کا قانون", "تقسیمی قانون"], "This is one of De Morgan's laws."),
 ("3.3", "medium", "A relation in which every element of the domain has exactly one image is called a:", "وہ تعلق جس میں میدان (domain) کے ہر رکن کا بالکل ایک عکس ہو، کہلاتا ہے:",
  ["Function", "Set", "Subset", "Domain"], ["فنکشن", "سیٹ", "ذیلی سیٹ", "میدان"], "A function assigns exactly one output to each input."),
 ("3.3", "medium", "For the function f(x) = 2x + 1, the value of f(3) is:", "فنکشن ⟨f(x) = 2x + 1⟩ کے لیے ⟨f(3)⟩ کی قدر ہے:",
  ["7", "5", "6", "9"], ["⟨7⟩", "⟨5⟩", "⟨6⟩", "⟨9⟩"], "f(3) = 2×3 + 1 = 7."),
], SHORT=[
 ("3.1", "easy", "Define a set and give one example.", "سیٹ کی تعریف کیجیے اور ایک مثال دیجیے۔",
  "A set is a well-defined collection of distinct objects, e.g. the set of vowels {a, e, i, o, u}."),
 ("3.1", "medium", "If U = {1,2,…,8}, A = {2,4,6,8} and B = {1,2,3,4}, find A ∪ B and A ∩ B.", "اگر ⟨U = {1,…,8}⟩، ⟨A = {2,4,6,8}⟩ اور ⟨B = {1,2,3,4}⟩ ہو تو ⟨A ∪ B⟩ اور ⟨A ∩ B⟩ معلوم کیجیے۔",
  "A ∪ B = {1,2,3,4,6,8} and A ∩ B = {2,4}."),
 ("3.3", "medium", "Define domain and range of a relation.", "کسی تعلق کے میدان (domain) اور مدی (range) کی تعریف کیجیے۔",
  "The domain is the set of all first elements (inputs) of the ordered pairs, and the range is the set of all second elements (outputs)."),
 ("3.3", "medium", "Differentiate between a relation and a function.", "تعلق اور فنکشن میں فرق واضح کیجیے۔",
  "A relation is any set of ordered pairs; a function is a relation in which each element of the domain is paired with exactly one element of the range."),
], LONG=[
 ("3.2", "hard", "If U = {1,…,10}, A = {1,3,5,7,9} and B = {2,3,5,7}, verify that (A ∪ B)′ = A′ ∩ B′.", "اگر ⟨U = {1,…,10}⟩، ⟨A = {1,3,5,7,9}⟩ اور ⟨B = {2,3,5,7}⟩ ہو تو ⟨(A ∪ B)′ = A′ ∩ B′⟩ کی تصدیق کیجیے۔",
  "A ∪ B = {1,2,3,5,7,9}, so (A ∪ B)′ = {4,6,8,10}. A′ = {2,4,6,8,10}, B′ = {1,4,6,8,9,10}, so A′ ∩ B′ = {4,6,8,10}. Both sides are equal, verifying De Morgan's law."),
 ("3.3", "medium", "If f(x) = 3x − 2, find f(0), f(2) and f(−1).", "اگر ⟨f(x) = 3x − 2⟩ ہو تو ⟨f(0)⟩، ⟨f(2)⟩ اور ⟨f(−1)⟩ معلوم کیجیے۔",
  "f(0) = 3×0 − 2 = −2; f(2) = 3×2 − 2 = 4; f(−1) = 3×(−1) − 2 = −5."),
])

# ───────── Unit 4: Factorization and Algebraic Manipulation ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "The factors of x² − 16 are:", "⟨x² − 16⟩ کے اجزائے ضربی ہیں:",
  ["(x + 4)(x − 4)", "(x + 4)²", "(x + 4)(x + 5)", "(x − 4)²"], ["⟨(x + 4)(x − 4)⟩", "⟨(x + 4)²⟩", "⟨(x + 4)(x + 5)⟩", "⟨(x − 4)²⟩"], "x² − 16 is a difference of squares, x² − 4² = (x + 4)(x − 4)."),
 ("4.1", "medium", "The factors of x² + 8x + 15 are:", "⟨x² + 8x + 15⟩ کے اجزائے ضربی ہیں:",
  ["(x + 5)(x + 3)", "(x + 5)(x − 3)", "(x + 6)(x + 8)", "(x − 3)(x − 5)"], ["⟨(x + 5)(x + 3)⟩", "⟨(x + 5)(x − 3)⟩", "⟨(x + 6)(x + 8)⟩", "⟨(x − 3)(x − 5)⟩"], "5 + 3 = 8 and 5 × 3 = 15, so it factors as (x + 5)(x + 3)."),
 ("4.4", "medium", "The square root of 4x² + 4xy + y² is:", "⟨4x² + 4xy + y²⟩ کا جذر ہے:",
  ["2x + y", "2x − y", "2x + 6y", "x + 3y"], ["⟨2x + y⟩", "⟨2x − y⟩", "⟨2x + 6y⟩", "⟨x + 3y⟩"], "4x² + 4xy + y² = (2x + y)², so its square root is 2x + y."),
 ("4.3", "medium", "The HCF of x³ − y³ and x⁴ − y⁴ is:", "⟨x³ − y³⟩ اور ⟨x⁴ − y⁴⟩ کا ذواضعافِ اقل مشترک (HCF) ہے:",
  ["x − y", "x + y", "x² − y²", "x² + y²"], ["⟨x − y⟩", "⟨x + y⟩", "⟨x² − y²⟩", "⟨x² + y²⟩"], "Both expressions have the common factor (x − y)."),
 ("4.2", "medium", "By the factor theorem, (x − 2) is a factor of a polynomial p(x) if:", "جزو کلیہ (factor theorem) کے مطابق ⟨(x − 2)⟩، کثیر رقمی ⟨p(x)⟩ کا جزو ہے اگر:",
  ["p(2) = 0", "p(0) = 2", "p(−2) = 0", "p(2) = 2"], ["⟨p(2) = 0⟩", "⟨p(0) = 2⟩", "⟨p(−2) = 0⟩", "⟨p(2) = 2⟩"], "If (x − a) is a factor then p(a) = 0; here a = 2."),
], SHORT=[
 ("4.1", "easy", "Factorize x² − 9.", "⟨x² − 9⟩ کے اجزائے ضربی بنائیے۔",
  "x² − 9 is a difference of squares: x² − 3² = (x − 3)(x + 3)."),
 ("4.1", "medium", "Factorize x² + 7x + 12.", "⟨x² + 7x + 12⟩ کے اجزائے ضربی بنائیے۔",
  "Two numbers with product 12 and sum 7 are 3 and 4, so x² + 7x + 12 = (x + 3)(x + 4)."),
 ("4.2", "medium", "State the remainder theorem.", "باقی کلیہ (remainder theorem) بیان کیجیے۔",
  "When a polynomial p(x) is divided by (x − a), the remainder is p(a)."),
 ("4.4", "medium", "Find the square root of x² + 6x + 9.", "⟨x² + 6x + 9⟩ کا جذر معلوم کیجیے۔",
  "x² + 6x + 9 = (x + 3)², so its square root is (x + 3)."),
], LONG=[
 ("4.1", "hard", "Factorize 64x³ − 27y³.", "⟨64x³ − 27y³⟩ کے اجزائے ضربی بنائیے۔",
  "This is a difference of cubes: (4x)³ − (3y)³ = (4x − 3y)[(4x)² + (4x)(3y) + (3y)²] = (4x − 3y)(16x² + 12xy + 9y²)."),
 ("4.3", "medium", "Factorize completely: (a) x² − 10x + 21 (b) 9x² − 16.", "مکمل اجزائے ضربی بنائیے: ⟨(a) x² − 10x + 21 (b) 9x² − 16⟩۔",
  "(a) Two numbers with product 21 and sum −10 are −3 and −7, so x² − 10x + 21 = (x − 3)(x − 7). (b) 9x² − 16 = (3x)² − 4² = (3x − 4)(3x + 4)."),
])

# ───────── Unit 5: Linear Equations and Inequalities ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The solution of 2x + 3 = 11 is:", "⟨2x + 3 = 11⟩ کا حل ہے:",
  ["x = 4", "x = 7", "x = 5", "x = 8"], ["⟨x = 4⟩", "⟨x = 7⟩", "⟨x = 5⟩", "⟨x = 8⟩"], "2x = 11 − 3 = 8, so x = 4."),
 ("5.2", "medium", "The solution set of |x| = 5 is:", "⟨|x| = 5⟩ کا حل سیٹ ہے:",
  ["{−5, 5}", "{5}", "{−5}", "{0, 5}"], ["⟨{−5, 5}⟩", "⟨{5}⟩", "⟨{−5}⟩", "⟨{0, 5}⟩"], "The absolute value equation |x| = 5 gives x = 5 or x = −5."),
 ("5.3", "medium", "The solution of x − 4 > 2 is:", "⟨x − 4 > 2⟩ کا حل ہے:",
  ["x > 6", "x < 6", "x > 2", "x < 2"], ["⟨x > 6⟩", "⟨x < 6⟩", "⟨x > 2⟩", "⟨x < 2⟩"], "Adding 4 to both sides gives x > 6."),
 ("5.3", "medium", "Which value satisfies 2x ≤ 10?", "کون سی قدر ⟨2x ≤ 10⟩ کو پورا کرتی ہے؟",
  ["x = 5", "x = 6", "x = 7", "x = 8"], ["⟨x = 5⟩", "⟨x = 6⟩", "⟨x = 7⟩", "⟨x = 8⟩"], "At x = 5, 2x = 10 ≤ 10; larger values give 2x > 10."),
 ("5.1", "easy", "If 3x = 15, then x =", "اگر ⟨3x = 15⟩ ہو تو ⟨x⟩ =",
  ["5", "45", "12", "18"], ["⟨5⟩", "⟨45⟩", "⟨12⟩", "⟨18⟩"], "x = 15 ÷ 3 = 5."),
], SHORT=[
 ("5.1", "medium", "Solve 5x − 7 = 2x + 8.", "حل کیجیے: ⟨5x − 7 = 2x + 8⟩۔",
  "Bring like terms together: 5x − 2x = 8 + 7, so 3x = 15 and x = 5."),
 ("5.2", "medium", "Solve |2x − 1| = 7.", "حل کیجیے: ⟨|2x − 1| = 7⟩۔",
  "Either 2x − 1 = 7 giving x = 4, or 2x − 1 = −7 giving x = −3. The solution set is {−3, 4}."),
 ("5.3", "medium", "Solve 3x + 2 < 14 and give the greatest integer solution.", "⟨3x + 2 < 14⟩ حل کیجیے اور سب سے بڑا صحیح عددی حل بتائیے۔",
  "3x < 12, so x < 4; the greatest integer solution is 3."),
 ("5.1", "easy", "Solve the equation (x/2) + 3 = 7.", "مساوات ⟨(x/2) + 3 = 7⟩ حل کیجیے۔",
  "x/2 = 4, so x = 8."),
], LONG=[
 ("5.1", "hard", "Solve the simultaneous equations x + y = 10 and x − y = 4.", "یک وقتی مساوات ⟨x + y = 10⟩ اور ⟨x − y = 4⟩ حل کیجیے۔",
  "Adding the two equations: 2x = 14, so x = 7. Substituting in x + y = 10 gives y = 3. Check: 7 + 3 = 10 and 7 − 3 = 4."),
 ("5.3", "medium", "Solve the inequality 2x − 3 ≤ 5 and represent the solution on a number line.", "عدم مساوات ⟨2x − 3 ≤ 5⟩ حل کیجیے اور حل کو عددی لکیر پر دکھائیے۔",
  "2x ≤ 8, so x ≤ 4. On the number line this is shown by a filled circle at 4 with shading to the left (all values up to and including 4)."),
])

# ───────── Unit 6: Trigonometry and Bearing ─────────
U[6] = dict(MCQ=[
 ("6.2", "easy", "sin 30° is equal to:", "⟨sin 30°⟩ برابر ہے:",
  ["1/2", "√3/2", "1/√3", "2"], ["⟨1/2⟩", "⟨√3/2⟩", "⟨1/√3⟩", "⟨2⟩"], "sin 30° = 1/2."),
 ("6.2", "medium", "If tan θ = 3/4, then sin θ =", "اگر ⟨tan θ = 3/4⟩ ہو تو ⟨sin θ⟩ =",
  ["3/5", "2/5", "4/5", "1"], ["⟨3/5⟩", "⟨2/5⟩", "⟨4/5⟩", "⟨1⟩"], "For a 3-4-5 right triangle, sin θ = opposite/hypotenuse = 3/5."),
 ("6.2", "medium", "If sin 30° = 1/2, then cos 30° =", "اگر ⟨sin 30° = 1/2⟩ ہو تو ⟨cos 30°⟩ =",
  ["√3/2", "1/√2", "√3", "1/2"], ["⟨√3/2⟩", "⟨1/√2⟩", "⟨√3⟩", "⟨1/2⟩"], "cos 30° = √3/2."),
 ("6.5", "medium", "A bearing is always measured from the:", "سمت (bearing) ہمیشہ ناپی جاتی ہے:",
  ["North", "East", "West", "South"], ["شمال سے", "مشرق سے", "مغرب سے", "جنوب سے"], "Bearings are measured clockwise from the north direction."),
 ("6.5", "medium", "A bearing is written using:", "سمت (bearing) لکھی جاتی ہے:",
  ["Three figures", "Two figures", "Four figures", "Five figures"], ["تین ہندسوں سے", "دو ہندسوں سے", "چار ہندسوں سے", "پانچ ہندسوں سے"], "Bearings are written as three-figure angles, e.g. 075°."),
], SHORT=[
 ("6.1", "medium", "Define a radian.", "ریڈین کی تعریف کیجیے۔",
  "A radian is the angle subtended at the centre of a circle by an arc whose length is equal to the radius of the circle."),
 ("6.2", "easy", "Write the values of sin 60°, cos 60° and tan 45°.", "⟨sin 60°⟩، ⟨cos 60°⟩ اور ⟨tan 45°⟩ کی قدریں لکھیے۔",
  "sin 60° = √3/2, cos 60° = 1/2 and tan 45° = 1."),
 ("6.3", "medium", "State the fundamental Pythagorean trigonometric identity.", "بنیادی فیثا غورثی مثلثی اصول (identity) بیان کیجیے۔",
  "sin²θ + cos²θ = 1 for any angle θ."),
 ("6.4", "medium", "Define the angle of elevation.", "زاویہ ارتفاع (angle of elevation) کی تعریف کیجیے۔",
  "The angle of elevation of an object is the angle between the horizontal and the line of sight when the object is above the observer's eye level."),
], LONG=[
 ("6.4", "hard", "A person standing 30 m from a tower has an eye level 1.5 m above the ground. The angle of elevation of the top of the tower is 45°. Find the height of the tower.", "ایک شخص کسی مینار سے ⟨30 m⟩ دور کھڑا ہے اور اس کی آنکھ کی سطح زمین سے ⟨1.5 m⟩ اوپر ہے۔ مینار کی چوٹی کا زاویہ ارتفاع ⟨45°⟩ ہے۔ مینار کی اونچائی معلوم کیجیے۔",
  "Height above eye level = 30 × tan 45° = 30 × 1 = 30 m. Adding the eye level, the tower's height = 30 + 1.5 = 31.5 m."),
 ("6.3", "medium", "If sin θ = 3/5, find cos θ and tan θ.", "اگر ⟨sin θ = 3/5⟩ ہو تو ⟨cos θ⟩ اور ⟨tan θ⟩ معلوم کیجیے۔",
  "Using sin²θ + cos²θ = 1: cos θ = √(1 − 9/25) = √(16/25) = 4/5. Then tan θ = sin θ/cos θ = (3/5)/(4/5) = 3/4."),
])

# ───────── Unit 7: Coordinate Geometry ─────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "The distance between the points (0, 0) and (3, 4) is:", "نقطوں ⟨(0, 0)⟩ اور ⟨(3, 4)⟩ کے درمیان فاصلہ ہے:",
  ["5", "7", "4", "25"], ["⟨5⟩", "⟨7⟩", "⟨4⟩", "⟨25⟩"], "Distance = √(3² + 4²) = √25 = 5."),
 ("7.2", "medium", "The midpoint of the segment joining (2, 4) and (6, 8) is:", "⟨(2, 4)⟩ اور ⟨(6, 8)⟩ کو ملانے والے قطعے کا وسطی نقطہ ہے:",
  ["(4, 6)", "(8, 12)", "(2, 2)", "(3, 6)"], ["⟨(4, 6)⟩", "⟨(8, 12)⟩", "⟨(2, 2)⟩", "⟨(3, 6)⟩"], "Midpoint = ((2+6)/2, (4+8)/2) = (4, 6)."),
 ("7.1", "medium", "The distance formula between points (x₁, y₁) and (x₂, y₂) is:", "نقطوں ⟨(x₁, y₁)⟩ اور ⟨(x₂, y₂)⟩ کے درمیان فاصلہ کلیہ ہے:",
  ["√((x₂−x₁)² + (y₂−y₁)²)", "(x₂−x₁) + (y₂−y₁)", "√((x₂+x₁)² + (y₂+y₁)²)", "(x₂−x₁)(y₂−y₁)"], ["⟨√((x₂−x₁)² + (y₂−y₁)²)⟩", "⟨(x₂−x₁) + (y₂−y₁)⟩", "⟨√((x₂+x₁)² + (y₂+y₁)²)⟩", "⟨(x₂−x₁)(y₂−y₁)⟩"], "The distance is the square root of the sum of the squares of the differences of coordinates."),
 ("7.1", "easy", "The point (0, 5) lies on the:", "نقطہ ⟨(0, 5)⟩ واقع ہے:",
  ["y-axis", "x-axis", "origin", "line y = x"], ["⟨y⟩ محور پر", "⟨x⟩ محور پر", "مبدأ پر", "خط ⟨y = x⟩ پر"], "A point with x-coordinate 0 lies on the y-axis."),
], SHORT=[
 ("7.1", "easy", "Write the distance formula between two points.", "دو نقطوں کے درمیان فاصلہ کلیہ لکھیے۔",
  "The distance between (x₁, y₁) and (x₂, y₂) is d = √((x₂ − x₁)² + (y₂ − y₁)²)."),
 ("7.2", "medium", "Find the midpoint of the segment joining (−2, 3) and (4, 7).", "⟨(−2, 3)⟩ اور ⟨(4, 7)⟩ کو ملانے والے قطعے کا وسطی نقطہ معلوم کیجیے۔",
  "Midpoint = ((−2 + 4)/2, (3 + 7)/2) = (1, 5)."),
 ("7.1", "medium", "Find the distance between the points (1, 2) and (4, 6).", "نقطوں ⟨(1, 2)⟩ اور ⟨(4, 6)⟩ کے درمیان فاصلہ معلوم کیجیے۔",
  "d = √((4 − 1)² + (6 − 2)²) = √(9 + 16) = √25 = 5."),
], LONG=[
 ("7.3", "hard", "Show that the points A(1, 2), B(4, 6) and C(7, 10) are collinear.", "ثابت کیجیے کہ نقطے ⟨A(1, 2)⟩، ⟨B(4, 6)⟩ اور ⟨C(7, 10)⟩ ہم خط (collinear) ہیں۔",
  "AB = √((4−1)² + (6−2)²) = √(9+16) = 5. BC = √((7−4)² + (10−6)²) = √(9+16) = 5. AC = √((7−1)² + (10−2)²) = √(36+64) = 10. Since AB + BC = 5 + 5 = 10 = AC, the three points are collinear."),
])

# ───────── Unit 8: Geometry of Straight Lines ─────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "Two angles whose sum is 90° are called:", "وہ دو زاویے جن کا مجموعہ ⟨90°⟩ ہو، کہلاتے ہیں:",
  ["Complementary angles", "Supplementary angles", "Vertical angles", "Adjacent angles"], ["متتم زاویے", "تکملی زاویے", "راسی زاویے", "متصل زاویے"], "Complementary angles add up to 90°."),
 ("8.1", "easy", "Two angles whose sum is 180° are called:", "وہ دو زاویے جن کا مجموعہ ⟨180°⟩ ہو، کہلاتے ہیں:",
  ["Supplementary angles", "Complementary angles", "Right angles", "Reflex angles"], ["تکملی زاویے", "متتم زاویے", "قائمہ زاویے", "منعکس زاویے"], "Supplementary angles add up to 180°."),
 ("8.2", "medium", "If two triangles are congruent, then their corresponding sides are:", "اگر دو مثلثیں مطابق (congruent) ہوں تو ان کے متناظر اضلاع ہوتے ہیں:",
  ["Equal", "Proportional", "Parallel", "Unequal"], ["برابر", "متناسب", "متوازی", "غیر برابر"], "Congruent triangles have equal corresponding sides and angles."),
 ("8.3", "medium", "When a transversal cuts two parallel lines, the alternate angles are:", "جب کوئی قاطع دو متوازی خطوط کو کاٹے تو متبادل (alternate) زاویے ہوتے ہیں:",
  ["Equal", "Supplementary", "Complementary", "Right angles"], ["برابر", "تکملی", "متتم", "قائمہ"], "Alternate angles between parallel lines are equal."),
], SHORT=[
 ("8.1", "easy", "Define complementary and supplementary angles.", "متتم اور تکملی زاویوں کی تعریف کیجیے۔",
  "Two angles are complementary if their sum is 90°, and supplementary if their sum is 180°."),
 ("8.2", "medium", "State any two conditions for the congruence of two triangles.", "دو مثلثوں کے مطابق (congruent) ہونے کی کوئی دو شرائط بیان کیجیے۔",
  "Two triangles are congruent if their three sides are equal (SSS) or if two sides and the included angle are equal (SAS). Other conditions are ASA and RHS."),
 ("8.1", "medium", "If two angles of a linear pair are equal, find each angle.", "اگر کسی خطی جوڑے (linear pair) کے دونوں زاویے برابر ہوں تو ہر زاویہ معلوم کیجیے۔",
  "A linear pair is supplementary (sum 180°); if the angles are equal, each is 180° ÷ 2 = 90°."),
 ("8.3", "medium", "What are corresponding angles when a transversal cuts two parallel lines?", "جب کوئی قاطع دو متوازی خطوط کو کاٹے تو متناظر (corresponding) زاویے کیا ہوتے ہیں؟",
  "Corresponding angles are the pair of angles in the same position at each intersection; between parallel lines they are equal."),
], LONG=[
 ("8.1", "medium", "Two supplementary angles are in the ratio 2 : 3. Find the two angles.", "دو تکملی زاویے نسبت ⟨2 : 3⟩ میں ہیں۔ دونوں زاویے معلوم کیجیے۔",
  "Let the angles be 2x and 3x. Then 2x + 3x = 180°, so 5x = 180° and x = 36°. The angles are 2×36 = 72° and 3×36 = 108°."),
])

# ───────── Unit 9: Mathematical Logic and Polygons ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "A sentence that is either true or false but not both is called a:", "وہ جملہ جو یا تو سچ ہو یا جھوٹ مگر دونوں نہیں، کہلاتا ہے:",
  ["Statement (proposition)", "Question", "Command", "Phrase"], ["قضیہ (statement)", "سوال", "حکم", "فقرہ"], "In logic, a statement (proposition) has a definite truth value."),
 ("9.2", "easy", "The sum of the interior angles of a triangle is:", "مثلث کے داخلی زاویوں کا مجموعہ ہے:",
  ["180°", "360°", "90°", "270°"], ["⟨180°⟩", "⟨360°⟩", "⟨90°⟩", "⟨270°⟩"], "The interior angles of a triangle add up to 180°."),
 ("9.2", "medium", "The sum of the interior angles of a quadrilateral is:", "رباعی (quadrilateral) کے داخلی زاویوں کا مجموعہ ہے:",
  ["360°", "180°", "540°", "720°"], ["⟨360°⟩", "⟨180°⟩", "⟨540°⟩", "⟨720°⟩"], "A quadrilateral's interior angles add up to 360°."),
 ("9.2", "medium", "A polygon with five sides is called a:", "پانچ اضلاع والا کثیر الاضلاع کہلاتا ہے:",
  ["Pentagon", "Hexagon", "Quadrilateral", "Octagon"], ["پنج ضلعی (pentagon)", "شش ضلعی (hexagon)", "رباعی", "ہشت ضلعی (octagon)"], "A five-sided polygon is a pentagon."),
], SHORT=[
 ("9.1", "easy", "What is a proposition (statement) in logic?", "منطق میں قضیہ (proposition) کیا ہوتا ہے؟",
  "A proposition is a declarative sentence that is either true or false, but not both at the same time."),
 ("9.1", "medium", "Define conjunction and disjunction of two statements.", "دو قضیوں کے عطف (conjunction) اور فصل (disjunction) کی تعریف کیجیے۔",
  "The conjunction (p ∧ q) is true only when both p and q are true; the disjunction (p ∨ q) is true when at least one of p or q is true."),
 ("9.2", "medium", "Write the formula for the sum of interior angles of a polygon with n sides.", "⟨n⟩ اضلاع والے کثیر الاضلاع کے داخلی زاویوں کے مجموعے کا کلیہ لکھیے۔",
  "The sum of the interior angles of an n-sided polygon is (n − 2) × 180°."),
 ("9.2", "medium", "Find the sum of the interior angles of a hexagon.", "شش ضلعی (hexagon) کے داخلی زاویوں کا مجموعہ معلوم کیجیے۔",
  "For n = 6, sum = (6 − 2) × 180° = 4 × 180° = 720°."),
], LONG=[
 ("9.2", "medium", "Each interior angle of a regular polygon is 108°. Find the number of its sides.", "کسی باقاعدہ کثیر الاضلاع کا ہر داخلی زاویہ ⟨108°⟩ ہے۔ اس کے اضلاع کی تعداد معلوم کیجیے۔",
  "Each interior angle = (n − 2)×180°/n = 108°. So (n − 2)×180 = 108n → 180n − 360 = 108n → 72n = 360 → n = 5. The polygon is a pentagon."),
])

# ───────── Unit 10: Practical Geometry of Triangles ─────────
U[10] = dict(MCQ=[
 ("10.1", "easy", "The instrument used to draw and measure angles in constructions is the:", "تشکیلات میں زاویے بنانے اور ناپنے کے لیے استعمال ہونے والا آلہ ہے:",
  ["Protractor", "Ruler", "Divider", "Set square"], ["منقلہ (protractor)", "رُولر", "ڈیوائیڈر", "سیٹ اسکوائر"], "A protractor is used to measure and draw angles."),
 ("10.1", "medium", "To construct a triangle, the minimum number of independent measurements required is:", "مثلث بنانے کے لیے درکار کم از کم آزاد پیمائشوں کی تعداد ہے:",
  ["Three", "Two", "One", "Four"], ["تین", "دو", "ایک", "چار"], "Three suitable measurements (such as SSS, SAS or ASA) fix a triangle."),
 ("10.2", "medium", "An angle of 60° can be constructed using only a:", "⟨60°⟩ کا زاویہ صرف اس سے بنایا جا سکتا ہے:",
  ["Compass and straight edge", "Protractor only", "Ruler only", "Set square only"], ["پرکار اور سیدھے کنارے سے", "صرف منقلہ سے", "صرف رُولر سے", "صرف سیٹ اسکوائر سے"], "A 60° angle is constructed with compass and straight edge by drawing an equilateral arc."),
], SHORT=[
 ("10.1", "medium", "What three measurements are needed to construct a triangle by the SAS method?", "⟨SAS⟩ طریقے سے مثلث بنانے کے لیے کون سی تین پیمائشیں درکار ہوتی ہیں؟",
  "Two sides and the angle included between them (side-angle-side) are needed."),
 ("10.2", "medium", "How is a right angle (90°) bisected to obtain 45°?", "⟨45°⟩ حاصل کرنے کے لیے قائمہ زاویہ ⟨(90°)⟩ کو کیسے نصف کیا جاتا ہے؟",
  "First construct the 90° angle, then bisect it with a compass; each half is 45°."),
 ("10.1", "easy", "Name any two instruments used in practical geometry.", "عملی ہندسہ میں استعمال ہونے والے کوئی دو آلات کے نام لکھیے۔",
  "A compass and a straight edge (ruler); a protractor and set squares are also used."),
], LONG=[
 ("10.1", "medium", "Describe the steps to construct a triangle with sides 4 cm, 5 cm and 6 cm (SSS).", "⟨4 cm, 5 cm, 6 cm⟩ اضلاع والی مثلث ⟨(SSS)⟩ بنانے کے مراحل بیان کیجیے۔",
  "Draw the longest side BC = 6 cm. With centre B and radius 5 cm draw an arc, and with centre C and radius 4 cm draw another arc; let them meet at A. Join AB and AC to complete the triangle ABC."),
])

# ───────── Unit 11: Basic Statistics and Probability ─────────
U[11] = dict(MCQ=[
 ("11.2", "easy", "The arithmetic mean of 4, 6, 8 and 10 is:", "⟨4، 6، 8، 10⟩ کا اوسط (arithmetic mean) ہے:",
  ["7", "6", "8", "28"], ["⟨7⟩", "⟨6⟩", "⟨8⟩", "⟨28⟩"], "Mean = (4 + 6 + 8 + 10) ÷ 4 = 28 ÷ 4 = 7."),
 ("11.2", "easy", "The median of 3, 5, 7, 9, 11 is:", "⟨3، 5، 7، 9، 11⟩ کا وسطانیہ (median) ہے:",
  ["7", "5", "9", "6"], ["⟨7⟩", "⟨5⟩", "⟨9⟩", "⟨6⟩"], "With five ordered values, the middle value is 7."),
 ("11.2", "medium", "The value that occurs most often in a data set is the:", "اعداد و شمار میں سب سے زیادہ بار آنے والی قدر ہے:",
  ["Mode", "Mean", "Median", "Range"], ["مود (mode)", "اوسط", "وسطانیہ", "مدی"], "The most frequent value is the mode."),
 ("11.1", "medium", "A graph of a frequency distribution using class boundaries on the x-axis is a:", "⟨x⟩ محور پر جماعتی حدود کے ساتھ تعددی تقسیم کا گراف کہلاتا ہے:",
  ["Histogram", "Pie chart", "Line graph", "Bar of dots"], ["ہسٹوگرام", "دائرہ نما گراف", "لکیری گراف", "نقطوں کی سلاخ"], "A histogram plots frequency against class boundaries."),
 ("11.3", "medium", "A fair die is rolled once. The probability of getting a 3 is:", "ایک منصفانہ پانسہ ایک بار پھینکا جاتا ہے۔ ⟨3⟩ آنے کا احتمال ہے:",
  ["1/6", "1/3", "1/2", "3"], ["⟨1/6⟩", "⟨1/3⟩", "⟨1/2⟩", "⟨3⟩"], "One favourable outcome out of six equally likely outcomes gives 1/6."),
], SHORT=[
 ("11.2", "medium", "Find the mean, median and mode of 2, 4, 4, 6, 9.", "⟨2، 4، 4، 6، 9⟩ کا اوسط، وسطانیہ اور مود معلوم کیجیے۔",
  "Mean = (2 + 4 + 4 + 6 + 9) ÷ 5 = 25 ÷ 5 = 5. The ordered middle value (median) is 4. The most frequent value (mode) is 4."),
 ("11.1", "medium", "Define frequency distribution and class boundaries.", "تعددی تقسیم اور جماعتی حدود کی تعریف کیجیے۔",
  "A frequency distribution groups data into classes showing how many observations fall in each; class boundaries are the true limits that remove the gap between consecutive classes."),
 ("11.2", "medium", "Write the formula for the median of ungrouped data with an odd number of values.", "طاق تعداد والے غیر مجتمع (ungrouped) اعداد کے وسطانیے کا کلیہ لکھیے۔",
  "For n (odd) arranged values, the median is the ((n + 1)/2)ᵗʰ value."),
 ("11.3", "easy", "A bag has 3 red and 5 green balls. Find the probability of drawing a red ball.", "ایک تھیلے میں ⟨3⟩ سرخ اور ⟨5⟩ سبز گیندیں ہیں۔ سرخ گیند نکلنے کا احتمال معلوم کیجیے۔",
  "Total balls = 8 and red = 3, so P(red) = 3/8."),
], LONG=[
 ("11.2", "hard", "For the data 5, 8, 8, 10, 14 find (a) the mean, (b) the median, (c) the mode and (d) the range.", "اعداد ⟨5، 8، 8، 10، 14⟩ کے لیے معلوم کیجیے: (a) اوسط، (b) وسطانیہ، (c) مود، (d) مدی۔",
  "(a) Mean = (5 + 8 + 8 + 10 + 14) ÷ 5 = 45 ÷ 5 = 9. (b) The middle of the five ordered values is 8. (c) The most frequent value (mode) is 8. (d) Range = 14 − 5 = 9."),
 ("11.3", "medium", "A box contains 4 red, 3 blue and 5 yellow balls. One ball is drawn at random. Find the probability that it is (a) red and (b) not yellow.", "ایک ڈبے میں ⟨4⟩ سرخ، ⟨3⟩ نیلی اور ⟨5⟩ زرد گیندیں ہیں۔ ایک گیند بے ترتیب نکالی جاتی ہے۔ احتمال معلوم کیجیے کہ وہ (a) سرخ ہو، (b) زرد نہ ہو۔",
  "Total = 12. (a) P(red) = 4/12 = 1/3. (b) Not yellow means 4 red + 3 blue = 7 balls, so P(not yellow) = 7/12."),
])
