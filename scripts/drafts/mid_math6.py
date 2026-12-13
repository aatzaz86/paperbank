# -*- coding: utf-8 -*-
"""PCTB Mathematics Grade 6 — 13 units. Grade-6 level, in our own words. Every item carries English and Urdu
(⟨ ⟩ reads LTR; all maths expressions read left-to-right). Numerical answers were recomputed with code.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)
LONG (whole question, 6 marks): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 1: Sets ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "A well-defined collection of distinct objects is called a:", "الگ الگ اشیا کا واضح مجموعہ کہلاتا ہے:",
 ["set", "number", "line", "graph"], ["سیٹ", "عدد", "خط", "گراف"], "A set is a well-defined collection of distinct objects."),
("1.1", "easy", "The symbol ∈ means:", "علامت ⟨∈⟩ کا مطلب ہے:",
 ["belongs to", "is equal to", "is a subset of", "union"], ["رکن ہے (belongs to)", "برابر ہے", "ذیلی سیٹ ہے", "اتحاد"], "∈ means 'is a member/element of'."),
("1.2", "easy", "A set having no element is called a/an:", "جس سیٹ میں کوئی رکن نہ ہو کہلاتا ہے:",
 ["empty set", "finite set", "equal set", "universal set"], ["خالی سیٹ (ایمپٹی)", "محدود سیٹ", "مساوی سیٹ", "کلی سیٹ"], "The empty (null) set has no elements, written { } or ∅."),
("1.2", "medium", "The number of elements in the set A = {2, 4, 6, 8} is:", "سیٹ ⟨A = {2, 4, 6, 8}⟩ کے ارکان کی تعداد ہے:",
 ["4", "2", "8", "0"], ["⟨4⟩", "⟨2⟩", "⟨8⟩", "⟨0⟩"], "A has four elements: 2, 4, 6, 8."),
], SHORT=[
("1.1", "easy", "Define a set and write the set of the first five natural numbers.", "سیٹ کی تعریف کیجیے اور پہلے پانچ قدرتی اعداد کا سیٹ لکھیے۔",
 "A set is a well-defined collection of distinct objects, called its elements. The set of the first five natural numbers is N = {1, 2, 3, 4, 5}."),
("1.2", "medium", "What is an empty set and a singleton set? Give one example of each.", "خالی سیٹ اور یکرکنی سیٹ کیا ہیں؟ ہر ایک کی ایک مثال دیجیے۔",
 "An empty set has no element at all, written { } or ∅ (for example, the set of months with 32 days). A singleton set has exactly one element, for example {5} or {the Sun}."),
], LONG=[
("1.2", "medium", "Write the set A = {1, 2, 3, 4, 5, 6} in descriptive and set-builder form, and list all its subsets having exactly one element.", "سیٹ ⟨A = {1, 2, 3, 4, 5, 6}⟩ کو تشریحی اور سیٹ بلڈر صورت میں لکھیے، اور اس کے وہ تمام ذیلی سیٹ لکھیے جن میں ٹھیک ایک رکن ہو۔",
 "Tabular (roster) form: A = {1, 2, 3, 4, 5, 6}. Descriptive form: A is the set of the first six natural numbers. Set-builder form: A = {x | x is a natural number and x ≤ 6}. The subsets of A that have exactly one element are: {1}, {2}, {3}, {4}, {5} and {6} — six such subsets in all. (A subset is a set all of whose elements are also in A.)"),
])

# ───────────── Unit 2: Whole Numbers ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The smallest whole number is:", "سب سے چھوٹا مکمل عدد ہے:",
 ["0", "1", "10", "−1"], ["⟨0⟩", "⟨1⟩", "⟨10⟩", "⟨−1⟩"], "Whole numbers start at 0: {0, 1, 2, ...}."),
("2.2", "easy", "The sum of a whole number and 0 is:", "کسی مکمل عدد اور ⟨0⟩ کا مجموعہ ہوتا ہے:",
 ["the number itself", "0", "1", "double the number"], ["وہی عدد", "⟨0⟩", "⟨1⟩", "عدد کا دگنا"], "0 is the identity for addition: n + 0 = n."),
("2.2", "medium", "Which property is shown by 4 + 5 = 5 + 4?", "⟨4 + 5 = 5 + 4⟩ کون سی خاصیت ظاہر کرتا ہے؟",
 ["commutative property", "associative property", "distributive property", "identity property"], ["تبادلی خاصیت (کمیوٹیٹو)", "ترتیبی خاصیت (ایسوسی ایٹو)", "تقسیمی خاصیت", "شناختی خاصیت"], "Order does not change the sum (commutative)."),
("2.2", "medium", "The product 7 × 1 is equal to:", "حاصل ضرب ⟨7 × 1⟩ برابر ہے:",
 ["7", "1", "0", "8"], ["⟨7⟩", "⟨1⟩", "⟨0⟩", "⟨8⟩"], "1 is the identity for multiplication: n × 1 = n."),
], SHORT=[
("2.2", "easy", "State the commutative and associative properties of addition with an example.", "جمع کی تبادلی اور ترتیبی خاصیتیں مثال کے ساتھ بیان کیجیے۔",
 "Commutative property: changing the order does not change the sum, e.g. 3 + 5 = 5 + 3 = 8. Associative property: changing the grouping does not change the sum, e.g. (2 + 3) + 4 = 2 + (3 + 4) = 9."),
("2.1", "medium", "Represent the whole numbers less than 5 on a number line (describe).", "⟨5⟩ سے چھوٹے مکمل اعداد کو عددی خط پر ظاہر کیجیے (بیان کیجیے)۔",
 "Draw a straight line and mark equally spaced points starting from 0. The whole numbers less than 5 are 0, 1, 2, 3 and 4, shown as dots at those points on the number line, moving to the right from 0."),
], LONG=[
("2.2", "medium", "Use the distributive property to simplify 25 × 12, and verify your answer.", "تقسیمی خاصیت استعمال کرتے ہوئے ⟨25 × 12⟩ کو آسان کیجیے اور جواب کی تصدیق کیجیے۔",
 "The distributive property says a × (b + c) = a × b + a × c. Write 12 = 10 + 2, so 25 × 12 = 25 × (10 + 2) = (25 × 10) + (25 × 2) = 250 + 50 = 300. Verification by direct multiplication: 25 × 12 = 300. Both give the same answer, 300, which shows the distributive property makes multiplication easier."),
])

# ───────────── Unit 3: Factors and Multiples ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "A number that divides another number exactly is called its:", "جو عدد دوسرے عدد کو پورا پورا تقسیم کرے وہ کہلاتا ہے:",
 ["factor", "multiple", "product", "quotient"], ["عامل (فیکٹر)", "مضاعف (ملٹی پل)", "حاصل ضرب", "خارج قسمت"], "A factor divides a number exactly, leaving no remainder."),
("3.1", "easy", "The HCF of 12 and 18 is:", "⟨12⟩ اور ⟨18⟩ کا ⟨HCF⟩ ہے:",
 ["6", "3", "2", "36"], ["⟨6⟩", "⟨3⟩", "⟨2⟩", "⟨36⟩"], "Common factors of 12 and 18: 1,2,3,6; highest is 6."),
("3.2", "medium", "The LCM of 4 and 6 is:", "⟨4⟩ اور ⟨6⟩ کا ⟨LCM⟩ ہے:",
 ["12", "24", "2", "10"], ["⟨12⟩", "⟨24⟩", "⟨2⟩", "⟨10⟩"], "Multiples: 4,8,12...; 6,12...; least common is 12."),
("3.1", "medium", "A number having exactly two factors (1 and itself) is called a:", "جس عدد کے ٹھیک دو عامل ہوں (⟨1⟩ اور وہ خود) کہلاتا ہے:",
 ["prime number", "composite number", "even number", "whole number"], ["مفرد عدد (پرائم)", "مرکب عدد", "جفت عدد", "مکمل عدد"], "A prime has exactly two factors: 1 and itself."),
], SHORT=[
("3.1", "easy", "Define factor and multiple with an example.", "عامل اور مضاعف کی تعریف مثال کے ساتھ کیجیے۔",
 "A factor of a number divides it exactly (e.g. 3 is a factor of 12). A multiple of a number is obtained by multiplying it by whole numbers (e.g. 6, 9, 12 are multiples of 3). So 3 is a factor of 12, and 12 is a multiple of 3."),
("3.2", "medium", "Find the HCF and LCM of 8 and 12.", "⟨8⟩ اور ⟨12⟩ کا ⟨HCF⟩ اور ⟨LCM⟩ معلوم کیجیے۔",
 "8 = 2×2×2 and 12 = 2×2×3. HCF = product of common factors = 2×2 = 4. LCM = 2×2×2×3 = 24. So HCF = 4 and LCM = 24. (Check: HCF × LCM = 4 × 24 = 96 = 8 × 12.)"),
], LONG=[
("3.2", "medium", "Find the HCF and the LCM of 18 and 24 by prime factorization, and verify that HCF × LCM = product of the numbers.", "اعداد ⟨18⟩ اور ⟨24⟩ کا ⟨HCF⟩ اور ⟨LCM⟩ مفرد عاملوں سے معلوم کیجیے اور تصدیق کیجیے کہ ⟨HCF × LCM⟩ = اعداد کا حاصل ضرب۔",
 "Prime factorize: 18 = 2 × 3 × 3 and 24 = 2 × 2 × 2 × 3. The HCF is the product of the common prime factors = 2 × 3 = 6. The LCM is the product of the highest powers of all prime factors = 2 × 2 × 2 × 3 × 3 = 72. Verification: HCF × LCM = 6 × 72 = 432, and the product of the numbers = 18 × 24 = 432. Since both are equal, the answer is confirmed: HCF = 6 and LCM = 72."),
])

# ───────────── Unit 4: Integers ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Which of the following is an integer?", "درج ذیل میں سے صحیح عدد (انٹیجر) کون سا ہے؟",
 ["−3", "1/2", "0.5", "3/4"], ["⟨−3⟩", "⟨1/2⟩", "⟨0.5⟩", "⟨3/4⟩"], "Integers are ..., −2, −1, 0, 1, 2, ...; −3 is one."),
("4.1", "easy", "The absolute value of −7 is:", "⟨−7⟩ کی مطلق قدر ہے:",
 ["7", "−7", "0", "14"], ["⟨7⟩", "⟨−7⟩", "⟨0⟩", "⟨14⟩"], "Absolute value is the distance from 0, always non-negative."),
("4.2", "medium", "The value of (−5) + (+3) is:", "⟨(−5) + (+3)⟩ کی قدر ہے:",
 ["−2", "2", "−8", "8"], ["⟨−2⟩", "⟨2⟩", "⟨−8⟩", "⟨8⟩"], "−5 + 3 = −2."),
("4.2", "medium", "The value of (−4) × (−3) is:", "⟨(−4) × (−3)⟩ کی قدر ہے:",
 ["12", "−12", "7", "−7"], ["⟨12⟩", "⟨−12⟩", "⟨7⟩", "⟨−7⟩"], "A negative times a negative is positive: 12."),
], SHORT=[
("4.1", "easy", "What are integers? Give two examples each of positive and negative integers.", "صحیح اعداد (انٹیجرز) کیا ہیں؟ مثبت اور منفی صحیح اعداد کی دو دو مثالیں دیجیے۔",
 "Integers are the whole numbers together with their negatives: ..., −3, −2, −1, 0, 1, 2, 3, ... Positive integers: 2, 5. Negative integers: −2, −7."),
("4.2", "medium", "Evaluate: (a) (−8) + 5  (b) (−6) − (−4)  (c) (−3) × 4.", "قدر معلوم کیجیے: ⟨(a) (−8) + 5  (b) (−6) − (−4)  (c) (−3) × 4⟩۔",
 "(a) (−8) + 5 = −3. (b) (−6) − (−4) = −6 + 4 = −2. (c) (−3) × 4 = −12."),
], LONG=[
("4.2", "medium", "State the rules for multiplying integers and use them to evaluate (−6) × (+4), (−5) × (−3) and (+7) × (−2).", "صحیح اعداد کو ضرب دینے کے قواعد بیان کیجیے اور ان سے ⟨(−6) × (+4)، (−5) × (−3)⟩ اور ⟨(+7) × (−2)⟩ کی قدر معلوم کیجیے۔",
 "Rules for multiplying integers: (1) the product of two numbers with the same sign is positive (+ × + = + and − × − = +); (2) the product of two numbers with different signs is negative (+ × − = − and − × + = −). Applying them: (−6) × (+4): different signs, so the answer is negative = −24. (−5) × (−3): same signs, so positive = 15. (+7) × (−2): different signs, so negative = −14. Thus the answers are −24, 15 and −14."),
])

# ───────────── Unit 5: Simplifications ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "In BODMAS, the letter 'B' stands for:", "⟨BODMAS⟩ میں 'B' کا مطلب ہے:",
 ["Brackets", "Base", "Both", "Binary"], ["بریکٹس (قوسین)", "بیس", "دونوں", "بائنری"], "BODMAS: Brackets, Of, Division, Multiplication, Addition, Subtraction."),
("5.1", "easy", "According to the order of operations, we solve ____ first.", "آپریشنز کی ترتیب کے مطابق پہلے کس کو حل کرتے ہیں؟",
 ["brackets", "addition", "subtraction", "multiplication"], ["قوسین (بریکٹس)", "جمع", "تفریق", "ضرب"], "Brackets are solved first in BODMAS."),
("5.1", "medium", "The value of 2 + 3 × 4 is:", "⟨2 + 3 × 4⟩ کی قدر ہے:",
 ["14", "20", "24", "9"], ["⟨14⟩", "⟨20⟩", "⟨24⟩", "⟨9⟩"], "Multiply first: 3×4=12, then 2+12=14."),
("5.2", "medium", "The value of (6 + 4) ÷ 2 is:", "⟨(6 + 4) ÷ 2⟩ کی قدر ہے:",
 ["5", "8", "10", "12"], ["⟨5⟩", "⟨8⟩", "⟨10⟩", "⟨12⟩"], "Brackets first: 6+4=10, then 10÷2=5."),
], SHORT=[
("5.1", "easy", "What does BODMAS stand for?", "⟨BODMAS⟩ کا مخفف کس کے لیے ہے؟",
 "BODMAS gives the order in which operations are done: Brackets, Of (powers), Division, Multiplication, Addition, Subtraction. Operations higher in this order are done first."),
("5.1", "medium", "Simplify: 12 + 6 ÷ 3 − 2 × 2.", "آسان کیجیے: ⟨12 + 6 ÷ 3 − 2 × 2⟩۔",
 "Using BODMAS, do division and multiplication first: 6 ÷ 3 = 2 and 2 × 2 = 4. Then 12 + 2 − 4 = 14 − 4 = 10. So the answer is 10."),
], LONG=[
("5.1", "medium", "Simplify, showing each step: 36 ÷ (4 + 2) × 3 + 5.", "ہر قدم دکھاتے ہوئے آسان کیجیے: ⟨36 ÷ (4 + 2) × 3 + 5⟩۔",
 "Follow the order of operations (BODMAS). Step 1 — Brackets: (4 + 2) = 6, so the expression becomes 36 ÷ 6 × 3 + 5. Step 2 — Division (left to right): 36 ÷ 6 = 6, giving 6 × 3 + 5. Step 3 — Multiplication: 6 × 3 = 18, giving 18 + 5. Step 4 — Addition: 18 + 5 = 23. Therefore the simplified value is 23. Doing the operations in the correct order (brackets, then division/multiplication, then addition) is essential to get the right answer."),
])

# ───────────── Unit 6: Ratio and Proportion ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "The ratio of 4 to 8 in its simplest form is:", "⟨4⟩ اور ⟨8⟩ کی نسبت کی سادہ ترین صورت ہے:",
 ["1 : 2", "2 : 1", "4 : 8", "1 : 4"], ["⟨1 : 2⟩", "⟨2 : 1⟩", "⟨4 : 8⟩", "⟨1 : 4⟩"], "4:8 = 1:2 after dividing both by 4."),
("6.2", "easy", "An equality of two ratios is called a:", "دو نسبتوں کی مساوات کہلاتی ہے:",
 ["proportion", "fraction", "percentage", "factor"], ["تناسب (پروپورشن)", "کسر", "فیصد", "عامل"], "A proportion states two ratios are equal, e.g. 1:2 = 3:6."),
("6.2", "medium", "If 2 : 3 = x : 12, then x equals:", "اگر ⟨2 : 3 = x : 12⟩ ہو تو ⟨x⟩ برابر ہے:",
 ["8", "6", "18", "4"], ["⟨8⟩", "⟨6⟩", "⟨18⟩", "⟨4⟩"], "Cross-multiply: 3x = 24, so x = 8."),
("6.1", "medium", "The ratio 500 g to 1 kg is:", "⟨500 g⟩ اور ⟨1 kg⟩ کی نسبت ہے:",
 ["1 : 2", "2 : 1", "1 : 500", "500 : 1"], ["⟨1 : 2⟩", "⟨2 : 1⟩", "⟨1 : 500⟩", "⟨500 : 1⟩"], "1 kg = 1000 g, so 500:1000 = 1:2."),
], SHORT=[
("6.1", "easy", "What is a ratio? Write the ratio of 6 to 9 in simplest form.", "نسبت کیا ہے؟ ⟨6⟩ اور ⟨9⟩ کی نسبت سادہ ترین صورت میں لکھیے۔",
 "A ratio is a comparison of two quantities of the same kind by division, written a : b. The ratio 6 : 9, dividing both by 3, is 2 : 3 in simplest form."),
("6.2", "medium", "If 5 pencils cost 40 rupees, find the cost of 8 pencils (direct proportion).", "اگر ⟨5⟩ پنسلوں کی قیمت ⟨40 روپے⟩ ہو تو ⟨8⟩ پنسلوں کی قیمت معلوم کیجیے (راست تناسب)۔",
 "Cost of 1 pencil = 40 ÷ 5 = 8 rupees. Cost of 8 pencils = 8 × 8 = 64 rupees. So 8 pencils cost 64 rupees."),
], LONG=[
("6.2", "medium", "A sum of 1200 rupees is divided between two boys in the ratio 2 : 3. Find each boy's share.", "⟨1200 روپے⟩ کی رقم دو لڑکوں میں ⟨2 : 3⟩ کی نسبت سے تقسیم کی جاتی ہے۔ ہر لڑکے کا حصہ معلوم کیجیے۔",
 "The ratio is 2 : 3, so the total number of equal parts = 2 + 3 = 5. The value of one part = 1200 ÷ 5 = 240 rupees. The first boy's share = 2 parts = 2 × 240 = 480 rupees. The second boy's share = 3 parts = 3 × 240 = 720 rupees. Check: 480 + 720 = 1200 rupees, which is the whole sum. So the shares are 480 rupees and 720 rupees."),
])

# ───────────── Unit 7: Financial Arithmetic ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "25% as a fraction in simplest form is:", "⟨25%⟩ سادہ ترین کسر کی صورت میں ہے:",
 ["1/4", "1/2", "1/5", "25/10"], ["⟨1/4⟩", "⟨1/2⟩", "⟨1/5⟩", "⟨25/10⟩"], "25% = 25/100 = 1/4."),
("7.1", "easy", "10% of 200 is:", "⟨200⟩ کا ⟨10%⟩ ہے:",
 ["20", "10", "2", "200"], ["⟨20⟩", "⟨10⟩", "⟨2⟩", "⟨200⟩"], "10% of 200 = 200 × 10/100 = 20."),
("7.2", "medium", "If the cost price is 80 rupees and the selling price is 100 rupees, the profit is:", "اگر لاگت ⟨80 روپے⟩ اور فروخت ⟨100 روپے⟩ ہو تو نفع ہے:",
 ["20 rupees", "180 rupees", "80 rupees", "100 rupees"], ["⟨20 روپے⟩", "⟨180 روپے⟩", "⟨80 روپے⟩", "⟨100 روپے⟩"], "Profit = SP − CP = 100 − 80 = 20."),
("7.2", "medium", "A discount of 10% on a 500-rupee item reduces its price by:", "⟨500 روپے⟩ کی چیز پر ⟨10%⟩ رعایت قیمت کم کرتی ہے:",
 ["50 rupees", "10 rupees", "100 rupees", "450 rupees"], ["⟨50 روپے⟩", "⟨10 روپے⟩", "⟨100 روپے⟩", "⟨450 روپے⟩"], "10% of 500 = 50 rupees discount."),
], SHORT=[
("7.1", "easy", "Convert 3/5 into a percentage.", "⟨3/5⟩ کو فیصد میں تبدیل کیجیے۔",
 "To convert a fraction to a percentage, multiply by 100: (3/5) × 100 = 60. So 3/5 = 60%."),
("7.2", "medium", "A shopkeeper buys an item for 250 rupees and sells it for 300 rupees. Find the profit and the profit percentage.", "دکاندار ایک چیز ⟨250 روپے⟩ میں خرید کر ⟨300 روپے⟩ میں بیچتا ہے۔ نفع اور فیصد نفع معلوم کیجیے۔",
 "Profit = selling price − cost price = 300 − 250 = 50 rupees. Profit % = (profit ÷ cost price) × 100 = (50 ÷ 250) × 100 = 20%. So the profit is 50 rupees and the profit percentage is 20%."),
], LONG=[
("7.2", "medium", "A bicycle is bought for 8000 rupees and sold for 9000 rupees. Find the profit and the profit percentage. Also find the selling price if it were sold at a 5% loss instead.", "ایک سائیکل ⟨8000 روپے⟩ میں خرید کر ⟨9000 روپے⟩ میں بیچی جاتی ہے۔ نفع اور فیصد نفع معلوم کیجیے۔ نیز اگر اسے ⟨5%⟩ نقصان پر بیچا جاتا تو فروخت قیمت کیا ہوتی؟",
 "Cost price (CP) = 8000 rupees, selling price (SP) = 9000 rupees. Profit = SP − CP = 9000 − 8000 = 1000 rupees. Profit % = (profit ÷ CP) × 100 = (1000 ÷ 8000) × 100 = 12.5%. For a 5% loss: loss = 5% of 8000 = (5 ÷ 100) × 8000 = 400 rupees, so the selling price would be CP − loss = 8000 − 400 = 7600 rupees. Thus the profit is 1000 rupees (12.5%), and at a 5% loss the selling price would be 7600 rupees."),
])

# ───────────── Unit 8: Introduction to Algebra ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "A symbol (like x) that stands for an unknown number is called a:", "ایک علامت (جیسے ⟨x⟩) جو کسی نامعلوم عدد کی نمائندگی کرے کہلاتی ہے:",
 ["variable", "constant", "coefficient", "equation"], ["متغیر (ویری ایبل)", "مستقل (کانسٹنٹ)", "عددی سر (کوفیشنٹ)", "مساوات"], "A variable represents an unknown number."),
("8.1", "easy", "In the term 5x, the number 5 is called the:", "جملہ ⟨5x⟩ میں عدد ⟨5⟩ کہلاتا ہے:",
 ["coefficient", "variable", "constant", "exponent"], ["عددی سر (کوفیشنٹ)", "متغیر", "مستقل", "قوت نما"], "5 is the coefficient of x."),
("8.2", "medium", "The sum of 3x and 2x is:", "⟨3x⟩ اور ⟨2x⟩ کا مجموعہ ہے:",
 ["5x", "6x", "5x²", "x"], ["⟨5x⟩", "⟨6x⟩", "⟨5x²⟩", "⟨x⟩"], "Like terms add: 3x + 2x = 5x."),
("8.2", "medium", "The value of the expression 2x + 3 when x = 4 is:", "⟨x = 4⟩ ہونے پر ⟨2x + 3⟩ کی قدر ہے:",
 ["11", "9", "14", "7"], ["⟨11⟩", "⟨9⟩", "⟨14⟩", "⟨7⟩"], "2(4) + 3 = 8 + 3 = 11."),
], SHORT=[
("8.1", "easy", "Define variable, constant and coefficient with an example.", "متغیر، مستقل اور عددی سر کی تعریف مثال کے ساتھ کیجیے۔",
 "A variable is a symbol that stands for an unknown number (e.g. x). A constant is a fixed number whose value does not change (e.g. 7). A coefficient is the number multiplying a variable (e.g. in 5x, the coefficient is 5)."),
("8.2", "medium", "Simplify: 4x + 3y − 2x + 5y.", "آسان کیجیے: ⟨4x + 3y − 2x + 5y⟩۔",
 "Collect like terms. The x-terms: 4x − 2x = 2x. The y-terms: 3y + 5y = 8y. So the simplified expression is 2x + 8y."),
], LONG=[
("8.2", "medium", "If x = 3 and y = 2, find the value of 3x² + 2y + 5, showing each step.", "اگر ⟨x = 3⟩ اور ⟨y = 2⟩ ہوں تو ⟨3x² + 2y + 5⟩ کی قدر ہر قدم دکھاتے ہوئے معلوم کیجیے۔",
 "Substitute the given values into the expression 3x² + 2y + 5. First find x²: x² = 3² = 9. Then 3x² = 3 × 9 = 27. Next 2y = 2 × 2 = 4. Now add all the parts: 3x² + 2y + 5 = 27 + 4 + 5 = 36. Therefore the value of the expression is 36. (Remember to work out the power x² before multiplying, following the order of operations.)"),
])

# ───────────── Unit 9: Linear Equations ─────────────
U[9] = dict(MCQ=[
("9.2", "easy", "The solution of the equation x + 5 = 9 is:", "مساوات ⟨x + 5 = 9⟩ کا حل ہے:",
 ["x = 4", "x = 14", "x = 5", "x = 9"], ["⟨x = 4⟩", "⟨x = 14⟩", "⟨x = 5⟩", "⟨x = 9⟩"], "x = 9 − 5 = 4."),
("9.2", "easy", "The solution of 3x = 12 is:", "⟨3x = 12⟩ کا حل ہے:",
 ["x = 4", "x = 9", "x = 36", "x = 15"], ["⟨x = 4⟩", "⟨x = 9⟩", "⟨x = 36⟩", "⟨x = 15⟩"], "x = 12 ÷ 3 = 4."),
("9.1", "medium", "An equation in which the highest power of the variable is 1 is called a:", "جس مساوات میں متغیر کی سب سے بڑی قوت ⟨1⟩ ہو وہ کہلاتی ہے:",
 ["linear equation", "quadratic equation", "cubic equation", "identity"], ["خطی مساوات (لینئر)", "دو درجی مساوات", "سہ درجی مساوات", "شناخت"], "Linear: highest power of the variable is 1."),
("9.2", "medium", "The solution of 2x − 3 = 7 is:", "⟨2x − 3 = 7⟩ کا حل ہے:",
 ["x = 5", "x = 2", "x = 10", "x = 4"], ["⟨x = 5⟩", "⟨x = 2⟩", "⟨x = 10⟩", "⟨x = 4⟩"], "2x = 10, so x = 5."),
], SHORT=[
("9.2", "easy", "Solve the equation x − 7 = 3.", "مساوات ⟨x − 7 = 3⟩ حل کیجیے۔",
 "Add 7 to both sides: x − 7 + 7 = 3 + 7, so x = 10. Check: 10 − 7 = 3, which is correct."),
("9.2", "medium", "Solve: 4x + 5 = 21.", "حل کیجیے: ⟨4x + 5 = 21⟩۔",
 "Subtract 5 from both sides: 4x = 21 − 5 = 16. Divide both sides by 4: x = 16 ÷ 4 = 4. Check: 4(4) + 5 = 16 + 5 = 21, which is correct."),
], LONG=[
("9.2", "medium", "Solve the equation 5x − 4 = 3x + 10, showing each step and checking your answer.", "مساوات ⟨5x − 4 = 3x + 10⟩ حل کیجیے، ہر قدم دکھاتے ہوئے اور جواب کی تصدیق کرتے ہوئے۔",
 "Start with 5x − 4 = 3x + 10. Subtract 3x from both sides to bring the variable terms together: 5x − 3x − 4 = 10, which gives 2x − 4 = 10. Add 4 to both sides: 2x = 14. Divide both sides by 2: x = 7. Check by putting x = 7 into both sides: left side = 5(7) − 4 = 35 − 4 = 31; right side = 3(7) + 10 = 21 + 10 = 31. Both sides are equal (31 = 31), so the solution x = 7 is correct."),
])

# ───────────── Unit 10: Geometry ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "An angle less than 90° is called a/an:", "⟨90°⟩ سے چھوٹا زاویہ کہلاتا ہے:",
 ["acute angle", "right angle", "obtuse angle", "straight angle"], ["حادہ زاویہ (ایکیوٹ)", "قائمہ زاویہ", "منفرجہ زاویہ", "مستقیم زاویہ"], "An acute angle is less than 90°."),
("10.1", "easy", "A right angle measures:", "قائمہ زاویہ کی پیمائش ہے:",
 ["90°", "45°", "180°", "60°"], ["⟨90°⟩", "⟨45°⟩", "⟨180°⟩", "⟨60°⟩"], "A right angle is exactly 90°."),
("10.2", "medium", "The sum of the three angles of a triangle is:", "مثلث کے تین زاویوں کا مجموعہ ہے:",
 ["180°", "90°", "360°", "270°"], ["⟨180°⟩", "⟨90°⟩", "⟨360°⟩", "⟨270°⟩"], "The angles of a triangle add up to 180°."),
("10.2", "medium", "A quadrilateral with all sides equal and all angles right angles is a:", "جس چار ضلعی کے تمام اضلاع برابر اور تمام زاویے قائمہ ہوں وہ ہے:",
 ["square", "rectangle", "triangle", "circle"], ["مربع (اسکوائر)", "مستطیل", "مثلث", "دائرہ"], "A square has equal sides and right angles."),
], SHORT=[
("10.1", "easy", "Name the types of angles according to their measure.", "زاویوں کی اقسام ان کی پیمائش کے مطابق لکھیے۔",
 "By measure, angles are: acute (less than 90°), right (exactly 90°), obtuse (between 90° and 180°), straight (exactly 180°), and reflex (between 180° and 360°)."),
("10.2", "medium", "Two angles of a triangle are 60° and 70°. Find the third angle.", "مثلث کے دو زاویے ⟨60°⟩ اور ⟨70°⟩ ہیں۔ تیسرا زاویہ معلوم کیجیے۔",
 "The three angles of a triangle add up to 180°. So the third angle = 180° − (60° + 70°) = 180° − 130° = 50°."),
], LONG=[
("10.2", "medium", "Define a triangle and classify triangles according to their sides and angles, with one example of each.", "مثلث کی تعریف کیجیے اور مثلثوں کی اضلاع اور زاویوں کے اعتبار سے درجہ بندی ہر ایک کی مثال سے کیجیے۔",
 "A triangle is a closed figure bounded by three straight sides and having three angles, whose sum is always 180°. By their sides, triangles are: equilateral (all three sides equal), isosceles (two sides equal), and scalene (all sides different). By their angles, triangles are: acute-angled (all angles less than 90°), right-angled (one angle exactly 90°), and obtuse-angled (one angle more than 90°). For example, a triangle with all sides 5 cm is equilateral, and a triangle with one 90° angle is right-angled. These classifications help in studying the properties of triangles."),
])

# ───────────── Unit 11: Perimeter and Area ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "The perimeter of a square of side 5 cm is:", "⟨5 cm⟩ ضلع والے مربع کا محیط ہے:",
 ["20 cm", "25 cm", "10 cm", "15 cm"], ["⟨20 cm⟩", "⟨25 cm⟩", "⟨10 cm⟩", "⟨15 cm⟩"], "Perimeter of a square = 4 × side = 4 × 5 = 20 cm."),
("11.2", "easy", "The area of a rectangle of length 6 cm and width 4 cm is:", "⟨6 cm⟩ لمبائی اور ⟨4 cm⟩ چوڑائی والے مستطیل کا رقبہ ہے:",
 ["24 cm²", "10 cm²", "20 cm²", "48 cm²"], ["⟨24 cm²⟩", "⟨10 cm²⟩", "⟨20 cm²⟩", "⟨48 cm²⟩"], "Area = length × width = 6 × 4 = 24 cm²."),
("11.2", "medium", "The area of a square of side 7 cm is:", "⟨7 cm⟩ ضلع والے مربع کا رقبہ ہے:",
 ["49 cm²", "28 cm²", "14 cm²", "21 cm²"], ["⟨49 cm²⟩", "⟨28 cm²⟩", "⟨14 cm²⟩", "⟨21 cm²⟩"], "Area of a square = side² = 7² = 49 cm²."),
("11.1", "medium", "The perimeter of a rectangle of length 8 cm and width 3 cm is:", "⟨8 cm⟩ لمبائی اور ⟨3 cm⟩ چوڑائی والے مستطیل کا محیط ہے:",
 ["22 cm", "24 cm", "11 cm", "16 cm"], ["⟨22 cm⟩", "⟨24 cm⟩", "⟨11 cm⟩", "⟨16 cm⟩"], "Perimeter = 2(l + w) = 2(8 + 3) = 22 cm."),
], SHORT=[
("11.1", "easy", "Write the formulas for the perimeter and area of a rectangle.", "مستطیل کے محیط اور رقبہ کے کلیے لکھیے۔",
 "For a rectangle of length l and width w: Perimeter = 2 × (l + w), and Area = l × w. Perimeter is measured in units (cm, m) and area in square units (cm², m²)."),
("11.2", "medium", "Find the area and perimeter of a square whose side is 9 cm.", "اس مربع کا رقبہ اور محیط معلوم کیجیے جس کا ضلع ⟨9 cm⟩ ہے۔",
 "Perimeter of a square = 4 × side = 4 × 9 = 36 cm. Area of a square = side × side = 9 × 9 = 81 cm². So the perimeter is 36 cm and the area is 81 cm²."),
], LONG=[
("11.2", "medium", "A rectangular field is 50 m long and 30 m wide. Find its perimeter and area, and the cost of fencing it at 20 rupees per metre.", "ایک مستطیل کھیت ⟨50 m⟩ لمبا اور ⟨30 m⟩ چوڑا ہے۔ اس کا محیط، رقبہ اور ⟨20 روپے فی میٹر⟩ کے حساب سے گرد باڑ لگانے کی لاگت معلوم کیجیے۔",
 "Length l = 50 m, width w = 30 m. Perimeter = 2 × (l + w) = 2 × (50 + 30) = 2 × 80 = 160 m. Area = l × w = 50 × 30 = 1500 m². Fencing goes around the field, so its length equals the perimeter, 160 m. Cost of fencing = 160 × 20 = 3200 rupees. So the perimeter is 160 m, the area is 1500 m², and the fencing costs 3200 rupees."),
])

# ───────────── Unit 12: Three Dimensional Solids ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "A solid with six square faces is a:", "چھ مربع سطحوں والا ٹھوس ہے:",
 ["cube", "sphere", "cylinder", "cone"], ["مکعب (کیوب)", "کرہ", "استوانہ", "مخروط"], "A cube has 6 equal square faces."),
("12.1", "easy", "The number of edges of a cube is:", "مکعب کے کناروں (edges) کی تعداد ہے:",
 ["12", "6", "8", "4"], ["⟨12⟩", "⟨6⟩", "⟨8⟩", "⟨4⟩"], "A cube has 12 edges, 6 faces and 8 vertices."),
("12.1", "medium", "A solid with no vertex, no edge and one curved surface is a:", "جس ٹھوس کا کوئی راس، کنارہ نہ ہو اور ایک خمدار سطح ہو وہ ہے:",
 ["sphere", "cube", "cuboid", "pyramid"], ["کرہ (اسفیئر)", "مکعب", "مکعب نما", "ہرم"], "A sphere (ball) has one curved surface, no edge or vertex."),
("12.2", "medium", "The volume of a cube of side 3 cm is:", "⟨3 cm⟩ ضلع والے مکعب کا حجم ہے:",
 ["27 cm³", "9 cm³", "18 cm³", "12 cm³"], ["⟨27 cm³⟩", "⟨9 cm³⟩", "⟨18 cm³⟩", "⟨12 cm³⟩"], "Volume of a cube = side³ = 3³ = 27 cm³."),
], SHORT=[
("12.1", "easy", "How many faces, edges and vertices does a cube have?", "مکعب کے کتنے چہرے (faces)، کنارے (edges) اور راس (vertices) ہوتے ہیں؟",
 "A cube has 6 faces (all squares), 12 edges and 8 vertices (corners). All its edges are equal in length."),
("12.2", "medium", "Find the volume of a cuboid whose length, width and height are 5 cm, 4 cm and 3 cm.", "اس مکعب نما کا حجم معلوم کیجیے جس کی لمبائی، چوڑائی اور اونچائی ⟨5 cm، 4 cm، 3 cm⟩ ہیں۔",
 "Volume of a cuboid = length × width × height = 5 × 4 × 3 = 60 cm³. So the volume is 60 cubic centimetres."),
], LONG=[
("12.1", "medium", "Describe the properties (faces, edges and vertices) of a cube, a cuboid, a cylinder and a sphere.", "مکعب، مکعب نما، استوانہ اور کرہ کی خصوصیات (چہرے، کنارے اور راس) بیان کیجیے۔",
 "Three-dimensional solids are shapes that have length, width and height. (1) A cube has 6 equal square faces, 12 edges and 8 vertices (e.g. a dice). (2) A cuboid has 6 rectangular faces, 12 edges and 8 vertices (e.g. a brick or a box); opposite faces are equal. (3) A cylinder has 2 flat circular faces and 1 curved surface, with 2 curved edges and no vertex (e.g. a tin can). (4) A sphere has 1 curved surface, no edge and no vertex (e.g. a ball). Knowing the number of faces, edges and vertices helps us recognise and name solids and work out their surface area and volume."),
])

# ───────────── Unit 13: Information Handling ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "A chart that shows data using bars of different heights is a:", "مختلف اونچائی کی سلاخوں سے ڈیٹا دکھانے والا چارٹ ہے:",
 ["bar graph", "pie chart", "line graph", "picture"], ["بار گراف", "پائی چارٹ", "لائن گراف", "تصویر"], "A bar graph shows data as bars of different heights."),
("13.2", "easy", "The average (mean) of 4, 6 and 8 is:", "⟨4، 6، 8⟩ کا اوسط (مین) ہے:",
 ["6", "18", "9", "4"], ["⟨6⟩", "⟨18⟩", "⟨9⟩", "⟨4⟩"], "Mean = (4+6+8) ÷ 3 = 18 ÷ 3 = 6."),
("13.2", "medium", "To find the mean of a set of numbers, we divide their sum by the:", "اعداد کے مجموعے کا اوسط معلوم کرنے کے لیے ان کے مجموعے کو کس پر تقسیم کرتے ہیں؟",
 ["number of values", "largest value", "smallest value", "range"], ["اعداد کی تعداد پر", "سب سے بڑی قدر پر", "سب سے چھوٹی قدر پر", "رینج پر"], "Mean = sum of values ÷ number of values."),
("13.1", "medium", "Data collected before it is organised is called:", "جمع کردہ ڈیٹا جو ابھی ترتیب نہ دیا گیا ہو کہلاتا ہے:",
 ["raw data", "mean", "graph", "average"], ["خام ڈیٹا (رَا ڈیٹا)", "اوسط", "گراف", "میانہ"], "Unorganised collected data is called raw data."),
], SHORT=[
("13.2", "easy", "What is the mean (average)? Find the mean of 10, 20 and 30.", "اوسط (مین) کیا ہے؟ ⟨10، 20، 30⟩ کا اوسط معلوم کیجیے۔",
 "The mean (average) is the sum of all the values divided by the number of values. Mean of 10, 20, 30 = (10 + 20 + 30) ÷ 3 = 60 ÷ 3 = 20."),
("13.1", "medium", "What is a bar graph? Write one advantage of using it.", "بار گراف کیا ہے؟ اس کے استعمال کا ایک فائدہ لکھیے۔",
 "A bar graph is a chart that shows data using rectangular bars whose heights (or lengths) stand for the values. Its advantage is that it lets us compare different quantities quickly and clearly at a glance."),
], LONG=[
("13.2", "medium", "The marks of a student in five subjects are 80, 75, 90, 65 and 70. Find the total marks and the average (mean) marks.", "ایک طالب علم کے پانچ مضامین میں نمبر ⟨80، 75، 90، 65، 70⟩ ہیں۔ کل نمبر اور اوسط (مین) نمبر معلوم کیجیے۔",
 "First add all the marks to get the total: 80 + 75 + 90 + 65 + 70 = 380. There are 5 subjects, so the number of values is 5. The average (mean) = total ÷ number of values = 380 ÷ 5 = 76. Therefore the total marks are 380 and the average marks are 76. The mean tells us the typical marks per subject."),
])
