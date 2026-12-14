# -*- coding: utf-8 -*-
"""PCTB Mathematics Grade 8 (SNC 2022) — 12 units. Grade-8 level, own words. Numericals recomputed with code.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)   LONG (6 marks): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 1: Operations on Sets ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The set of elements in A but not in B is called:", "وہ ارکان جو ⟨A⟩ میں ہوں مگر ⟨B⟩ میں نہ ہوں ان کا سیٹ کہلاتا ہے:",
 ["A − B (difference)", "A ∪ B", "A ∩ B", "complement of A"], ["⟨A − B⟩ (فرق)", "⟨A ∪ B⟩", "⟨A ∩ B⟩", "⟨A⟩ کا متمم"], "A − B is the set of elements in A that are not in B."),
("1.1", "easy", "If U = {1,2,3,4,5} and A = {1,2}, the complement of A is:", "اگر ⟨U = {1,2,3,4,5}⟩ اور ⟨A = {1,2}⟩ ہو تو ⟨A⟩ کا متمم ہے:",
 ["{3,4,5}", "{1,2}", "{1,2,3,4,5}", "{ }"], ["⟨{3,4,5}⟩", "⟨{1,2}⟩", "⟨{1,2,3,4,5}⟩", "⟨{ }⟩"], "The complement is the universal set minus A: {3,4,5}."),
("1.2", "medium", "Sets with no common element are called:", "جن سیٹوں میں کوئی مشترک رکن نہ ہو کہلاتے ہیں:",
 ["disjoint sets", "equal sets", "universal sets", "power sets"], ["غیر متداخل سیٹ (ڈس جوائنٹ)", "مساوی سیٹ", "کلی سیٹ", "پاور سیٹ"], "Disjoint sets have no element in common."),
("1.2", "medium", "If A = {1,2,3} and B = {2,3,4}, then A − B is:", "اگر ⟨A = {1,2,3}⟩ اور ⟨B = {2,3,4}⟩ ہو تو ⟨A − B⟩ ہے:",
 ["{1}", "{2,3}", "{4}", "{1,2,3,4}"], ["⟨{1}⟩", "⟨{2,3}⟩", "⟨{4}⟩", "⟨{1,2,3,4}⟩"], "A − B keeps elements of A not in B: only 1."),
], SHORT=[
("1.1", "easy", "If A = {1,2,3,4} and B = {3,4,5}, find A − B and B − A.", "اگر ⟨A = {1,2,3,4}⟩ اور ⟨B = {3,4,5}⟩ ہو تو ⟨A − B⟩ اور ⟨B − A⟩ معلوم کیجیے۔",
 "A − B keeps the elements of A that are not in B: {1, 2}. B − A keeps the elements of B that are not in A: {5}."),
("1.2", "medium", "If U = {1,2,3,4,5,6} and A = {2,4,6}, find the complement of A.", "اگر ⟨U = {1,2,3,4,5,6}⟩ اور ⟨A = {2,4,6}⟩ ہو تو ⟨A⟩ کا متمم معلوم کیجیے۔",
 "The complement of A is the universal set minus A, i.e. the elements of U not in A. So A′ = {1, 3, 5}."),
], LONG=[
("1.1", "medium", "If U = {1,2,3,4,5,6,7,8}, A = {1,2,3,4} and B = {3,4,5,6}, find A ∪ B, A ∩ B, A − B and the complement of A.", "اگر ⟨U = {1..8}⟩، ⟨A = {1,2,3,4}⟩ اور ⟨B = {3,4,5,6}⟩ ہو تو ⟨A ∪ B، A ∩ B، A − B⟩ اور ⟨A⟩ کا متمم معلوم کیجیے۔",
 "A ∪ B is all elements in A or B: {1, 2, 3, 4, 5, 6}. A ∩ B is the elements common to both: {3, 4}. A − B is the elements of A not in B: {1, 2}. The complement of A (A′) is the universal set minus A: {5, 6, 7, 8}. These show the four main set operations on the given sets."),
])

# ───────────── Unit 2: Real Numbers ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "A number that cannot be written as a simple fraction is called:", "جس عدد کو سادہ کسر میں نہ لکھا جا سکے کہلاتا ہے:",
 ["irrational number", "rational number", "whole number", "even number"], ["ناطق کے علاوہ عدد (ایر ریشنل)", "ناطق عدد", "مکمل عدد", "جفت عدد"], "An irrational number cannot be written as a simple fraction, e.g. √2."),
("2.1", "easy", "Which of the following is an irrational number?", "درج ذیل میں سے غیر ناطق عدد کون سا ہے؟",
 ["√2", "1/2", "3", "0.25"], ["⟨√2⟩", "⟨1/2⟩", "⟨3⟩", "⟨0.25⟩"], "√2 cannot be written as a fraction, so it is irrational."),
("2.2", "medium", "The set of rational and irrational numbers together forms the:", "ناطق اور غیر ناطق اعداد مل کر بناتے ہیں:",
 ["real numbers", "whole numbers", "prime numbers", "even numbers"], ["حقیقی اعداد (ریئل)", "مکمل اعداد", "مفرد اعداد", "جفت اعداد"], "Rational and irrational numbers together make the real numbers."),
("2.2", "medium", "The value of √2 × √8 is:", "⟨√2 × √8⟩ کی قدر ہے:",
 ["4", "16", "10", "2"], ["⟨4⟩", "⟨16⟩", "⟨10⟩", "⟨2⟩"], "√2 × √8 = √16 = 4."),
], SHORT=[
("2.1", "easy", "What is the difference between a rational and an irrational number? Give one example of each.", "ناطق اور غیر ناطق عدد میں کیا فرق ہے؟ ہر ایک کی ایک مثال دیجیے۔",
 "A rational number can be written as a fraction p/q (q ≠ 0), for example 3/4 or 5. An irrational number cannot be written as a simple fraction and its decimal neither ends nor repeats, for example √2 or π."),
("2.2", "medium", "Simplify √2 × √18.", "آسان کیجیے: ⟨√2 × √18⟩۔",
 "√2 × √18 = √(2 × 18) = √36 = 6. So the answer is 6."),
], LONG=[
("2.2", "medium", "Define real numbers. Explain rational and irrational numbers with two examples each, and state whether √9 and √5 are rational or irrational.", "حقیقی اعداد کی تعریف کیجیے۔ ناطق اور غیر ناطق اعداد کو دو دو مثالوں سے واضح کیجیے، اور بتائیے کہ ⟨√9⟩ اور ⟨√5⟩ ناطق ہیں یا غیر ناطق۔",
 "Real numbers are all the numbers that can be placed on the number line; they are made up of rational and irrational numbers together. A rational number can be written as a fraction p/q where p and q are integers and q ≠ 0; its decimal form either ends or repeats. Examples are 1/2 and 7. An irrational number cannot be written as a simple fraction, and its decimal neither ends nor repeats. Examples are √2 and π. Now √9 = 3, which is a whole number and can be written as 3/1, so √9 is rational. But √5 cannot be written as an exact fraction (its value is 2.2360…, non-ending and non-repeating), so √5 is irrational."),
])

# ───────────── Unit 3: Number Systems and Exponents ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The value of 2³ × 2² is:", "⟨2³ × 2²⟩ کی قدر ہے:",
 ["32", "16", "64", "10"], ["⟨32⟩", "⟨16⟩", "⟨64⟩", "⟨10⟩"], "Add exponents: 2³⁺² = 2⁵ = 32."),
("3.1", "easy", "The value of 5⁰ is:", "⟨5⁰⟩ کی قدر ہے:",
 ["1", "0", "5", "50"], ["⟨1⟩", "⟨0⟩", "⟨5⟩", "⟨50⟩"], "Any non-zero number to the power 0 is 1."),
("3.2", "medium", "The value of (3²)³ is:", "⟨(3²)³⟩ کی قدر ہے:",
 ["729", "243", "27", "18"], ["⟨729⟩", "⟨243⟩", "⟨27⟩", "⟨18⟩"], "Multiply exponents: 3^(2×3) = 3⁶ = 729."),
("3.2", "medium", "2⁵ ÷ 2³ equals:", "⟨2⁵ ÷ 2³⟩ برابر ہے:",
 ["4", "8", "2", "16"], ["⟨4⟩", "⟨8⟩", "⟨2⟩", "⟨16⟩"], "Subtract exponents: 2⁵⁻³ = 2² = 4."),
], SHORT=[
("3.1", "easy", "State the product and quotient laws of exponents with an example.", "قوت نماؤں کے ضربی اور تقسیمی قوانین مثال کے ساتھ بیان کیجیے۔",
 "Product law: aᵐ × aⁿ = aᵐ⁺ⁿ (add the powers), e.g. 2² × 2³ = 2⁵. Quotient law: aᵐ ÷ aⁿ = aᵐ⁻ⁿ (subtract the powers), e.g. 2⁵ ÷ 2² = 2³."),
("3.2", "medium", "Simplify: (2³ × 2⁴) ÷ 2⁵.", "آسان کیجیے: ⟨(2³ × 2⁴) ÷ 2⁵⟩۔",
 "First 2³ × 2⁴ = 2³⁺⁴ = 2⁷. Then 2⁷ ÷ 2⁵ = 2⁷⁻⁵ = 2² = 4. So the answer is 4."),
], LONG=[
("3.1", "medium", "State the laws of exponents (product, quotient, power and zero), and use them to simplify (2⁴ × 3² × 2²) ÷ (2³ × 3).", "قوت نماؤں کے قوانین (ضربی، تقسیمی، قوت اور صفر) بیان کیجیے، اور ان سے ⟨(2⁴ × 3² × 2²) ÷ (2³ × 3)⟩ آسان کیجیے۔",
 "The laws of exponents are: product law aᵐ × aⁿ = aᵐ⁺ⁿ; quotient law aᵐ ÷ aⁿ = aᵐ⁻ⁿ; power law (aᵐ)ⁿ = aᵐⁿ; and zero law a⁰ = 1 (for a ≠ 0). To simplify (2⁴ × 3² × 2²) ÷ (2³ × 3): group the same bases on top: 2⁴ × 2² = 2⁶ and 3². So the top is 2⁶ × 3². The bottom is 2³ × 3¹. Dividing, for base 2: 2⁶⁻³ = 2³; for base 3: 3²⁻¹ = 3¹. So the result is 2³ × 3 = 8 × 3 = 24."),
])

# ───────────── Unit 4: Financial Arithmetic ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Zakat is paid at the rate of:", "زکوٰۃ کس شرح سے ادا کی جاتی ہے؟",
 ["2.5%", "5%", "10%", "25%"], ["⟨2.5%⟩", "⟨5%⟩", "⟨10%⟩", "⟨25%⟩"], "Zakat is paid at 2.5% of eligible wealth."),
("4.1", "easy", "Zakat on 80,000 rupees is:", "⟨80,000 روپے⟩ پر زکوٰۃ ہے:",
 ["2000 rupees", "800 rupees", "4000 rupees", "20000 rupees"], ["⟨2000 روپے⟩", "⟨800 روپے⟩", "⟨4000 روپے⟩", "⟨20000 روپے⟩"], "2.5% of 80000 = 80000 × 2.5/100 = 2000."),
("4.2", "medium", "The extra amount added to the cost price to fix the selling price is called:", "فروخت قیمت مقرر کرنے کے لیے لاگت میں شامل کی گئی اضافی رقم کہلاتی ہے:",
 ["mark-up / profit", "discount", "loss", "zakat"], ["مارک اپ / نفع", "رعایت", "نقصان", "زکوٰۃ"], "The amount added to cost to make the selling price is the mark-up (profit)."),
("4.2", "medium", "If marked price = 1000 and discount = 10%, the sale price is:", "اگر اشاری قیمت ⟨1000⟩ اور رعایت ⟨10%⟩ ہو تو فروخت قیمت ہے:",
 ["900 rupees", "100 rupees", "1100 rupees", "990 rupees"], ["⟨900 روپے⟩", "⟨100 روپے⟩", "⟨1100 روپے⟩", "⟨990 روپے⟩"], "Discount = 100; sale price = 1000 − 100 = 900."),
], SHORT=[
("4.1", "easy", "Find the zakat payable on 120,000 rupees of savings (rate 2.5%).", "⟨120,000 روپے⟩ کی بچت پر واجب زکوٰۃ معلوم کیجیے (شرح ⟨2.5%⟩)۔",
 "Zakat = 2.5% of 120000 = 120000 × 2.5 ÷ 100 = 3000 rupees. So the zakat payable is 3000 rupees."),
("4.2", "medium", "A trader buys goods for 5000 rupees and sells them at a mark-up of 18%. Find the selling price.", "ایک تاجر ⟨5000 روپے⟩ کا مال خرید کر ⟨18%⟩ مارک اپ پر بیچتا ہے۔ فروخت قیمت معلوم کیجیے۔",
 "Mark-up = 18% of 5000 = 5000 × 18 ÷ 100 = 900 rupees. Selling price = cost + mark-up = 5000 + 900 = 5900 rupees."),
], LONG=[
("4.2", "medium", "A shopkeeper buys an article for 2500 rupees and marks it up by 20%. He then gives a 10% discount on the marked price. Find the marked price, the sale price, and whether he made a profit or loss.", "دکاندار ایک چیز ⟨2500 روپے⟩ میں خرید کر اس پر ⟨20%⟩ مارک اپ لگاتا ہے۔ پھر اشاری قیمت پر ⟨10%⟩ رعایت دیتا ہے۔ اشاری قیمت، فروخت قیمت، اور نفع یا نقصان معلوم کیجیے۔",
 "Cost price = 2500 rupees. Mark-up = 20% of 2500 = 500, so the marked price = 2500 + 500 = 3000 rupees. Discount = 10% of the marked price = 10% of 3000 = 300 rupees. Sale price = marked price − discount = 3000 − 300 = 2700 rupees. Since the sale price (2700) is more than the cost price (2500), the shopkeeper makes a profit of 2700 − 2500 = 200 rupees. So the marked price is 3000 rupees, the sale price is 2700 rupees, and there is a profit of 200 rupees."),
])

# ───────────── Unit 5: Polynomials ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "An algebraic expression with one or more terms and whole-number powers is a:", "ایک یا زیادہ اجزا اور مکمل عدد قوتوں والی الجبری عبارت کہلاتی ہے:",
 ["polynomial", "equation", "ratio", "set"], ["کثیر رکنی (پولینومیل)", "مساوات", "نسبت", "سیٹ"], "A polynomial is an expression with terms having whole-number powers of the variable."),
("5.1", "easy", "The degree of the polynomial 3x² + 2x + 1 is:", "کثیر رکنی ⟨3x² + 2x + 1⟩ کا درجہ ہے:",
 ["2", "3", "1", "6"], ["⟨2⟩", "⟨3⟩", "⟨1⟩", "⟨6⟩"], "The degree is the highest power of the variable, which is 2."),
("5.2", "medium", "The sum of (2x + 3) and (3x − 1) is:", "⟨(2x + 3)⟩ اور ⟨(3x − 1)⟩ کا مجموعہ ہے:",
 ["5x + 2", "5x + 4", "6x + 2", "5x − 2"], ["⟨5x + 2⟩", "⟨5x + 4⟩", "⟨6x + 2⟩", "⟨5x − 2⟩"], "Add like terms: 2x+3x=5x and 3−1=2, giving 5x+2."),
("5.2", "medium", "A polynomial with two terms is called a:", "دو اجزا والی کثیر رکنی کہلاتی ہے:",
 ["binomial", "monomial", "trinomial", "constant"], ["دو رکنی (بائنومیل)", "یک رکنی", "سہ رکنی", "مستقل"], "A polynomial with two terms is a binomial."),
], SHORT=[
("5.1", "easy", "What is the degree of a polynomial? Find the degree of 5x³ − 2x² + 7.", "کثیر رکنی کا درجہ کیا ہوتا ہے؟ ⟨5x³ − 2x² + 7⟩ کا درجہ معلوم کیجیے۔",
 "The degree of a polynomial is the highest power of the variable in it. In 5x³ − 2x² + 7, the highest power is 3, so the degree is 3."),
("5.2", "medium", "Add the polynomials (3x² + 2x − 1) and (x² − 3x + 4).", "کثیر رکنیوں ⟨(3x² + 2x − 1)⟩ اور ⟨(x² − 3x + 4)⟩ کو جمع کیجیے۔",
 "Add like terms. x² terms: 3x² + x² = 4x². x terms: 2x − 3x = −x. Constants: −1 + 4 = 3. So the sum is 4x² − x + 3."),
], LONG=[
("5.2", "medium", "Add (2x² + 3x − 5) and (x² − x + 2), then subtract (x² + 2x − 1) from the result.", "⟨(2x² + 3x − 5)⟩ اور ⟨(x² − x + 2)⟩ کو جمع کیجیے، پھر حاصل میں سے ⟨(x² + 2x − 1)⟩ تفریق کیجیے۔",
 "First add the two polynomials. x² terms: 2x² + x² = 3x². x terms: 3x − x = 2x. Constants: −5 + 2 = −3. So the sum is 3x² + 2x − 3. Now subtract (x² + 2x − 1) from this sum: change the signs of the second polynomial and add: (3x² + 2x − 3) − (x² + 2x − 1) = 3x² − x² + 2x − 2x − 3 + 1 = 2x² + 0x − 2 = 2x² − 2. So the final answer is 2x² − 2."),
])

# ───────────── Unit 6: Factorization ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "The factorization of x² − y² is:", "⟨x² − y²⟩ کی تحلیل ہے:",
 ["(x − y)(x + y)", "(x − y)²", "(x + y)²", "x(x − y)"], ["⟨(x − y)(x + y)⟩", "⟨(x − y)²⟩", "⟨(x + y)²⟩", "⟨x(x − y)⟩"], "Difference of two squares: x² − y² = (x − y)(x + y)."),
("6.1", "easy", "The common factor of 4x and 6x² is:", "⟨4x⟩ اور ⟨6x²⟩ کا مشترک عامل ہے:",
 ["2x", "x²", "12x", "2"], ["⟨2x⟩", "⟨x²⟩", "⟨12x⟩", "⟨2⟩"], "HCF of 4 and 6 is 2, and of x and x² is x, so 2x."),
("6.2", "medium", "The expansion of (x + 3)² is:", "⟨(x + 3)²⟩ کی توسیع ہے:",
 ["x² + 6x + 9", "x² + 9", "x² + 3x + 9", "x² + 6x + 6"], ["⟨x² + 6x + 9⟩", "⟨x² + 9⟩", "⟨x² + 3x + 9⟩", "⟨x² + 6x + 6⟩"], "(x+3)² = x² + 2(3)x + 9 = x² + 6x + 9."),
("6.2", "medium", "Factorize: x² + 5x + 6.", "تحلیل کیجیے: ⟨x² + 5x + 6⟩۔",
 ["(x + 2)(x + 3)", "(x + 1)(x + 6)", "(x − 2)(x − 3)", "(x + 5)(x + 6)"], ["⟨(x + 2)(x + 3)⟩", "⟨(x + 1)(x + 6)⟩", "⟨(x − 2)(x − 3)⟩", "⟨(x + 5)(x + 6)⟩"], "Two numbers that multiply to 6 and add to 5 are 2 and 3."),
], SHORT=[
("6.1", "easy", "Factorize: 6x² + 9x.", "تحلیل کیجیے: ⟨6x² + 9x⟩۔",
 "Take out the common factor. The HCF of 6x² and 9x is 3x. So 6x² + 9x = 3x(2x + 3)."),
("6.2", "medium", "Factorize: x² − 16.", "تحلیل کیجیے: ⟨x² − 16⟩۔",
 "This is a difference of two squares, since 16 = 4². Using a² − b² = (a − b)(a + b): x² − 16 = (x − 4)(x + 4)."),
], LONG=[
("6.2", "medium", "Factorize completely: (a) x² − 9  (b) x² + 7x + 12  (c) 2x² + 8x.", "مکمل تحلیل کیجیے: ⟨(a) x² − 9  (b) x² + 7x + 12  (c) 2x² + 8x⟩۔",
 "(a) x² − 9 is a difference of two squares (9 = 3²), so x² − 9 = (x − 3)(x + 3). (b) For x² + 7x + 12, find two numbers that multiply to 12 and add to 7; these are 3 and 4, so x² + 7x + 12 = (x + 3)(x + 4). (c) For 2x² + 8x, take out the common factor 2x: 2x² + 8x = 2x(x + 4). So the three factorizations are (x − 3)(x + 3), (x + 3)(x + 4) and 2x(x + 4)."),
])

# ───────────── Unit 7: Simultaneous Linear Equations ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "Two linear equations in two variables solved together are called:", "دو متغیروں میں دو خطی مساواتیں جو ایک ساتھ حل کی جائیں کہلاتی ہیں:",
 ["simultaneous equations", "quadratic equations", "identities", "ratios"], ["بیک وقت مساواتیں (سِملٹینیئس)", "دو درجی مساواتیں", "شناختیں", "نسبتیں"], "Two linear equations solved together are simultaneous equations."),
("7.1", "easy", "If x + y = 10 and x − y = 4, then x is:", "اگر ⟨x + y = 10⟩ اور ⟨x − y = 4⟩ ہو تو ⟨x⟩ ہے:",
 ["7", "3", "6", "10"], ["⟨7⟩", "⟨3⟩", "⟨6⟩", "⟨10⟩"], "Adding the equations: 2x = 14, so x = 7."),
("7.2", "medium", "If x + y = 10 and x − y = 4, then y is:", "اگر ⟨x + y = 10⟩ اور ⟨x − y = 4⟩ ہو تو ⟨y⟩ ہے:",
 ["3", "7", "5", "4"], ["⟨3⟩", "⟨7⟩", "⟨5⟩", "⟨4⟩"], "With x = 7, from x + y = 10 we get y = 3."),
("7.2", "medium", "The point where the two lines of a pair of simultaneous equations meet gives the:", "بیک وقت مساواتوں کی دو لکیروں کے ملنے کا نقطہ دیتا ہے:",
 ["solution", "slope", "area", "perimeter"], ["حل", "ڈھلان", "رقبہ", "محیط"], "The meeting point of the two lines is the solution."),
], SHORT=[
("7.1", "easy", "Solve: x + y = 12 and x − y = 2.", "حل کیجیے: ⟨x + y = 12⟩ اور ⟨x − y = 2⟩۔",
 "Add the two equations: (x + y) + (x − y) = 12 + 2, so 2x = 14 and x = 7. Put x = 7 in x + y = 12: y = 5. So x = 7 and y = 5."),
("7.2", "medium", "Solve: 2x + y = 11 and x = 3.", "حل کیجیے: ⟨2x + y = 11⟩ اور ⟨x = 3⟩۔",
 "Put x = 3 in 2x + y = 11: 2(3) + y = 11, so 6 + y = 11 and y = 5. So x = 3 and y = 5."),
], LONG=[
("7.1", "medium", "Solve the simultaneous equations 3x + 2y = 16 and x − y = 2 by the elimination (or substitution) method, and check your answer.", "بیک وقت مساواتیں ⟨3x + 2y = 16⟩ اور ⟨x − y = 2⟩ کو حذف (یا تبدیلی) کے طریقے سے حل کیجیے اور جواب کی تصدیق کیجیے۔",
 "From the second equation, x − y = 2, we get x = y + 2. Substitute this into the first equation: 3(y + 2) + 2y = 16, so 3y + 6 + 2y = 16, which gives 5y + 6 = 16, so 5y = 10 and y = 2. Then x = y + 2 = 2 + 2 = 4. Check by putting x = 4, y = 2 into both equations: 3(4) + 2(2) = 12 + 4 = 16 ✓, and 4 − 2 = 2 ✓. So the solution is x = 4 and y = 2."),
])

# ───────────── Unit 8: Fundamentals of Geometry ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "When two straight lines cross, the opposite angles formed are:", "جب دو سیدھی لکیریں ایک دوسرے کو کاٹیں تو آمنے سامنے بننے والے زاویے ہوتے ہیں:",
 ["equal (vertical angles)", "always 90°", "supplementary", "always 60°"], ["برابر (راسی زاویے)", "ہمیشہ ⟨90°⟩", "متتمہ", "ہمیشہ ⟨60°⟩"], "Vertically opposite angles are equal."),
("8.1", "easy", "The angles on a straight line add up to:", "ایک سیدھی لکیر پر زاویوں کا مجموعہ ہوتا ہے:",
 ["180°", "90°", "360°", "270°"], ["⟨180°⟩", "⟨90°⟩", "⟨360°⟩", "⟨270°⟩"], "Angles on a straight line add up to 180°."),
("8.2", "medium", "When a transversal cuts two parallel lines, the corresponding angles are:", "جب ایک قاطع دو متوازی لکیروں کو کاٹے تو متناظر زاویے ہوتے ہیں:",
 ["equal", "supplementary only", "always right angles", "zero"], ["برابر", "صرف متتمہ", "ہمیشہ قائمہ", "صفر"], "Corresponding angles formed by a transversal with parallel lines are equal."),
("8.2", "medium", "If one angle at a point on a straight line is 110°, the other is:", "اگر سیدھی لکیر پر ایک نقطے پر ایک زاویہ ⟨110°⟩ ہو تو دوسرا ہے:",
 ["70°", "110°", "90°", "180°"], ["⟨70°⟩", "⟨110°⟩", "⟨90°⟩", "⟨180°⟩"], "Angles on a straight line sum to 180°: 180 − 110 = 70°."),
], SHORT=[
("8.1", "easy", "What are vertically opposite angles? State their property.", "راسی (آمنے سامنے) زاویے کیا ہیں؟ ان کی خاصیت بیان کیجیے۔",
 "When two straight lines cross each other, they form two pairs of opposite angles called vertically opposite angles. Their property is that vertically opposite angles are always equal to each other."),
("8.2", "medium", "Two angles on a straight line are (2x) and (x + 30). Find x.", "ایک سیدھی لکیر پر دو زاویے ⟨(2x)⟩ اور ⟨(x + 30)⟩ ہیں۔ ⟨x⟩ معلوم کیجیے۔",
 "Angles on a straight line add up to 180°. So 2x + (x + 30) = 180, which gives 3x + 30 = 180, so 3x = 150 and x = 50."),
], LONG=[
("8.2", "medium", "When a transversal cuts two parallel lines, name and describe three pairs of equal or supplementary angles that are formed.", "جب ایک قاطع دو متوازی لکیروں کو کاٹے تو بننے والے برابر یا متتمہ زاویوں کے تین جوڑوں کے نام اور وضاحت لکھیے۔",
 "When a transversal (a line) crosses two parallel lines, several pairs of angles are formed with special relationships. First, corresponding angles (angles in the same position at each crossing) are equal. Second, alternate angles (angles on opposite sides of the transversal, between the two lines) are equal. Third, co-interior (allied) angles (angles on the same side of the transversal, between the two lines) are supplementary, that is they add up to 180°. Also, at each point the vertically opposite angles are equal. These angle relationships let us find unknown angles when two lines are parallel."),
])

# ───────────── Unit 9: Practical Geometry ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "The instrument used to draw and measure angles is the:", "زاویے کھینچنے اور ناپنے کا آلہ ہے:",
 ["protractor", "ruler", "eraser", "pencil only"], ["زاویہ پیما (پروٹریکٹر)", "فٹا", "ربڑ", "صرف پنسل"], "A protractor is used to draw and measure angles."),
("9.1", "easy", "A quadrilateral with all sides equal and all angles right angles is a:", "جس چار ضلعی کے تمام اضلاع برابر اور تمام زاویے قائمہ ہوں وہ ہے:",
 ["square", "rectangle", "trapezium", "kite"], ["مربع", "مستطیل", "ذو منحرف", "پتنگ"], "A square has equal sides and right angles."),
("9.2", "medium", "To bisect a line segment means to divide it into:", "کسی خطی قطعے کو نصف کرنے کا مطلب ہے اسے تقسیم کرنا:",
 ["two equal parts", "three parts", "four parts", "unequal parts"], ["دو برابر حصوں میں", "تین حصوں میں", "چار حصوں میں", "غیر مساوی حصوں میں"], "To bisect means to divide into two equal parts."),
("9.2", "medium", "The sum of all four angles of a quadrilateral is:", "چار ضلعی کے چاروں زاویوں کا مجموعہ ہے:",
 ["360°", "180°", "90°", "720°"], ["⟨360°⟩", "⟨180°⟩", "⟨90°⟩", "⟨720°⟩"], "A quadrilateral's angles add up to 360°."),
], SHORT=[
("9.1", "easy", "Name the instruments in a geometry box used for drawing and measuring.", "جیومیٹری باکس میں کھینچنے اور ناپنے کے آلات کے نام لکھیے۔",
 "A geometry box contains a ruler (to draw and measure straight lines), a pair of compasses (to draw circles and arcs), a protractor (to draw and measure angles), a divider, and set squares (to draw parallel and perpendicular lines)."),
("9.2", "medium", "Describe how to bisect a given angle using a compass.", "پرکار کی مدد سے کسی دیے گئے زاویے کو نصف کرنے کا طریقہ بیان کیجیے۔",
 "Place the compass at the vertex of the angle and draw an arc that cuts both arms. From these two points, draw two arcs of equal radius that cross each other inside the angle. Join the vertex to this crossing point with a straight line; this line bisects the angle into two equal parts."),
], LONG=[
("9.1", "medium", "Describe the steps to construct a right angle (90°) at a point on a line using a compass and ruler.", "پرکار اور فٹے کی مدد سے کسی لکیر پر ایک نقطے پر قائمہ زاویہ ⟨(90°)⟩ بنانے کے مراحل بیان کیجیے۔",
 "To construct a 90° angle at a point P on a line: First, place the compass at P and draw an arc that cuts the line on both sides of P, giving two points, say A and B, at equal distances from P. Next, open the compass to a larger radius; place it at A and draw an arc above the line, then place it at B with the same radius and draw another arc so that the two arcs cross at a point, say C. Finally, join P to C with a straight line using the ruler. The angle between PC and the line is 90°. Using a compass and ruler in this way gives an exact right angle without a protractor."),
])

# ───────────── Unit 10: Perimeter, Area and Volume ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "The area of a circle of radius 7 cm (π = 22/7) is:", "⟨7 cm⟩ نصف قطر والے دائرے کا رقبہ ⟨(π = 22/7)⟩ ہے:",
 ["154 cm²", "44 cm²", "22 cm²", "49 cm²"], ["⟨154 cm²⟩", "⟨44 cm²⟩", "⟨22 cm²⟩", "⟨49 cm²⟩"], "Area = πr² = 22/7 × 49 = 154 cm²."),
("10.1", "easy", "The volume of a cube of edge 5 cm is:", "⟨5 cm⟩ کنارے والے مکعب کا حجم ہے:",
 ["125 cm³", "25 cm³", "75 cm³", "15 cm³"], ["⟨125 cm³⟩", "⟨25 cm³⟩", "⟨75 cm³⟩", "⟨15 cm³⟩"], "Volume of a cube = edge³ = 5³ = 125 cm³."),
("10.2", "medium", "The volume of a cylinder of radius 7 cm and height 10 cm (π = 22/7) is:", "⟨7 cm⟩ نصف قطر اور ⟨10 cm⟩ اونچائی والے استوانے کا حجم ⟨(π = 22/7)⟩ ہے:",
 ["1540 cm³", "220 cm³", "154 cm³", "440 cm³"], ["⟨1540 cm³⟩", "⟨220 cm³⟩", "⟨154 cm³⟩", "⟨440 cm³⟩"], "Volume of a cylinder = πr²h = 22/7 × 49 × 10 = 1540 cm³."),
("10.2", "medium", "The area of a triangle with base 8 cm and height 5 cm is:", "⟨8 cm⟩ قاعدہ اور ⟨5 cm⟩ اونچائی والے مثلث کا رقبہ ہے:",
 ["20 cm²", "40 cm²", "13 cm²", "26 cm²"], ["⟨20 cm²⟩", "⟨40 cm²⟩", "⟨13 cm²⟩", "⟨26 cm²⟩"], "Area of a triangle = ½ × base × height = ½ × 8 × 5 = 20 cm²."),
], SHORT=[
("10.1", "easy", "Find the circumference of a circle of radius 14 cm (π = 22/7).", "⟨14 cm⟩ نصف قطر والے دائرے کا محیط معلوم کیجیے ⟨(π = 22/7)⟩۔",
 "Circumference = 2πr = 2 × 22/7 × 14 = 2 × 22 × 2 = 88 cm. So the circumference is 88 centimetres."),
("10.2", "medium", "Find the volume of a cylinder with radius 7 cm and height 20 cm (π = 22/7).", "⟨7 cm⟩ نصف قطر اور ⟨20 cm⟩ اونچائی والے استوانے کا حجم معلوم کیجیے ⟨(π = 22/7)⟩۔",
 "Volume of a cylinder = π × r² × h = 22/7 × 7 × 7 × 20 = 22 × 7 × 20 = 3080 cm³. So the volume is 3080 cubic centimetres."),
], LONG=[
("10.2", "medium", "A cylindrical water tank has radius 7 m and height 5 m. Using π = 22/7, find its volume in cubic metres and the litres of water it can hold (1 m³ = 1000 litres).", "ایک استوانہ نما پانی کی ٹنکی کا نصف قطر ⟨7 m⟩ اور اونچائی ⟨5 m⟩ ہے۔ ⟨π = 22/7⟩ لے کر اس کا حجم مکعب میٹر میں اور یہ کتنے لیٹر پانی رکھ سکتی ہے معلوم کیجیے ⟨(1 m³ = 1000 لیٹر)⟩۔",
 "The volume of a cylinder is V = π × r² × h. Here r = 7 m and h = 5 m. So V = 22/7 × 7 × 7 × 5 = 22 × 7 × 5 = 770 m³. Since 1 cubic metre holds 1000 litres, the tank can hold 770 × 1000 = 770000 litres. So the volume is 770 m³ and the tank holds 770,000 litres of water."),
])

# ───────────── Unit 11: Pythagoras Theorem ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "Pythagoras theorem applies to a:", "فیثا غورث کا نظریہ کس مثلث پر لاگو ہوتا ہے؟",
 ["right-angled triangle", "equilateral triangle", "circle", "square"], ["قائم الزاویہ مثلث", "مساوی الاضلاع مثلث", "دائرہ", "مربع"], "Pythagoras theorem applies to a right-angled triangle."),
("11.1", "easy", "In a right triangle the longest side (opposite the right angle) is the:", "قائم الزاویہ مثلث میں سب سے لمبا ضلع (قائمہ زاویے کے مقابل) کہلاتا ہے:",
 ["hypotenuse", "base", "altitude", "median"], ["وتر (ہائپوٹینیوز)", "قاعدہ", "عمود", "وسطیہ"], "The side opposite the right angle is the hypotenuse, the longest side."),
("11.2", "medium", "In a right triangle with legs 6 and 8, the hypotenuse is:", "⟨6⟩ اور ⟨8⟩ قائم اضلاع والے قائم الزاویہ مثلث میں وتر ہے:",
 ["10", "14", "48", "12"], ["⟨10⟩", "⟨14⟩", "⟨48⟩", "⟨12⟩"], "By Pythagoras: √(6² + 8²) = √(36+64) = √100 = 10."),
("11.2", "medium", "If the legs are 5 and 12, the hypotenuse is:", "اگر قائم اضلاع ⟨5⟩ اور ⟨12⟩ ہوں تو وتر ہے:",
 ["13", "17", "7", "60"], ["⟨13⟩", "⟨17⟩", "⟨7⟩", "⟨60⟩"], "√(5² + 12²) = √(25+144) = √169 = 13."),
], SHORT=[
("11.1", "easy", "State Pythagoras theorem.", "فیثا غورث کا نظریہ بیان کیجیے۔",
 "Pythagoras theorem states that in a right-angled triangle, the square of the hypotenuse (the side opposite the right angle) is equal to the sum of the squares of the other two sides. In symbols, c² = a² + b²."),
("11.2", "medium", "A right triangle has legs of 9 cm and 12 cm. Find the hypotenuse.", "ایک قائم الزاویہ مثلث کے قائم اضلاع ⟨9 cm⟩ اور ⟨12 cm⟩ ہیں۔ وتر معلوم کیجیے۔",
 "By Pythagoras theorem, hypotenuse² = 9² + 12² = 81 + 144 = 225. So the hypotenuse = √225 = 15 cm."),
], LONG=[
("11.2", "medium", "State Pythagoras theorem and use it to find the hypotenuse of a right triangle whose legs are 8 cm and 15 cm. Then check whether a triangle with sides 7, 24 and 25 is right-angled.", "فیثا غورث کا نظریہ بیان کیجیے اور اس سے اس قائم الزاویہ مثلث کا وتر معلوم کیجیے جس کے قائم اضلاع ⟨8 cm⟩ اور ⟨15 cm⟩ ہیں۔ پھر جانچیے کہ کیا ⟨7، 24، 25⟩ اضلاع والی مثلث قائم الزاویہ ہے۔",
 "Pythagoras theorem states that in a right-angled triangle the square of the hypotenuse equals the sum of the squares of the other two sides (c² = a² + b²). For the triangle with legs 8 cm and 15 cm: hypotenuse² = 8² + 15² = 64 + 225 = 289, so the hypotenuse = √289 = 17 cm. To check the triangle with sides 7, 24 and 25, test whether the square of the longest side equals the sum of the squares of the other two: 25² = 625, and 7² + 24² = 49 + 576 = 625. Since 625 = 625, the theorem holds, so the triangle with sides 7, 24 and 25 is right-angled."),
])

# ───────────── Unit 12: Data Handling ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "The mean of 10, 20, 30 and 40 is:", "⟨10، 20، 30، 40⟩ کا اوسط ہے:",
 ["25", "100", "30", "20"], ["⟨25⟩", "⟨100⟩", "⟨30⟩", "⟨20⟩"], "Mean = (10+20+30+40) ÷ 4 = 100 ÷ 4 = 25."),
("12.1", "easy", "The middle value of an ordered data set is the:", "ترتیب دیے گئے ڈیٹا کی درمیانی قدر کہلاتی ہے:",
 ["median", "mean", "mode", "range"], ["میانہ (میڈین)", "اوسط", "مِنوال", "رینج"], "The median is the middle value of ordered data."),
("12.2", "medium", "The probability of getting a 3 when a fair die is rolled is:", "منصفانہ پانسہ پھینکنے پر ⟨3⟩ آنے کا امکان ہے:",
 ["1/6", "1/3", "1/2", "3/6"], ["⟨1/6⟩", "⟨1/3⟩", "⟨1/2⟩", "⟨3/6⟩"], "One favourable outcome out of 6, so 1/6."),
("12.2", "medium", "A chart that shows parts of a whole as slices of a circle is a:", "جو چارٹ کسی کل کے حصوں کو دائرے کے ٹکڑوں کی صورت دکھائے وہ ہے:",
 ["pie chart", "bar graph", "line graph", "table"], ["پائی چارٹ", "بار گراف", "لائن گراف", "جدول"], "A pie chart shows parts of a whole as slices of a circle."),
], SHORT=[
("12.1", "easy", "Find the mean, median and mode of 4, 7, 7, 9, 13.", "⟨4، 7، 7، 9، 13⟩ کا اوسط، میانہ اور مِنوال معلوم کیجیے۔",
 "Mean = (4 + 7 + 7 + 9 + 13) ÷ 5 = 40 ÷ 5 = 8. The data is already in order, so the median (middle value) is 7. The mode (most frequent value) is 7. So mean = 8, median = 7 and mode = 7."),
("12.2", "medium", "A bag has 3 red and 2 green balls. What is the probability of drawing a red ball?", "ایک تھیلے میں ⟨3⟩ سرخ اور ⟨2⟩ سبز گیندیں ہیں۔ سرخ گیند نکلنے کا امکان کیا ہے؟",
 "Total balls = 3 + 2 = 5. Favourable outcomes (red) = 3. Probability = favourable ÷ total = 3/5. So the probability of drawing a red ball is 3/5."),
], LONG=[
("12.1", "medium", "The runs scored by a player in 6 matches are 20, 35, 40, 35, 50 and 30. Find the mean, median, mode and range.", "ایک کھلاڑی کے ⟨6⟩ میچوں میں رنز ⟨20، 35، 40، 35، 50، 30⟩ ہیں۔ اوسط، میانہ، مِنوال اور رینج معلوم کیجیے۔",
 "Mean: add all runs and divide by 6. Sum = 20 + 35 + 40 + 35 + 50 + 30 = 210, so mean = 210 ÷ 6 = 35. Median: arrange in order — 20, 30, 35, 35, 40, 50. With 6 values, the median is the average of the 3rd and 4th values = (35 + 35) ÷ 2 = 35. Mode: the value that occurs most often is 35 (it appears twice). Range: highest − lowest = 50 − 20 = 30. So the mean is 35, the median is 35, the mode is 35 and the range is 30."),
])
