# -*- coding: utf-8 -*-
"""PCTB Mathematics Grade 8 (Single National Curriculum) — the book is organised into five domains
split into 13 sub-domains (used here as units 1-13). Questions written by PaperBank in our own words at
Grade-8 level; all numericals recomputed with code (scripts/check_math8.py). Formulas, numbers and
English symbols read left-to-right, so they are wrapped in ⟨ ⟩ in the Urdu text.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why)
         SHORT/LONG: (sec, diff, q_en, q_ur, ans_en)"""

U = {}

# ───────── Unit 1: Real Numbers ─────────
U[1] = dict(MCQ=[
("1.1", "easy", "Which of the following is an irrational number?", "درج ذیل میں سے غیر ناطق عدد کون سا ہے؟",
 ["√3", "0.5", "2/3", "7"], ["⟨√3⟩", "⟨0.5⟩", "⟨2/3⟩", "⟨7⟩"], "√3 cannot be written as a simple fraction, so it is irrational."),
("1.1", "easy", "The set of real numbers is denoted by:", "حقیقی اعداد کے سیٹ کو ظاہر کیا جاتا ہے:",
 ["ℝ", "ℕ", "ℤ", "ℚ"], ["⟨ℝ⟩", "⟨ℕ⟩", "⟨ℤ⟩", "⟨ℚ⟩"], "Real numbers are denoted by ℝ."),
("1.2", "easy", "The absolute value |−6| equals:", "مطلق قدر ⟨|−6|⟩ کے برابر ہے:",
 ["6", "−6", "0", "12"], ["⟨6⟩", "⟨−6⟩", "⟨0⟩", "⟨12⟩"], "Absolute value is the distance from zero, so |−6| = 6."),
("1.2", "medium", "0.75 written as a fraction in lowest terms is:", "⟨0.75⟩ کو سادہ کسر میں لکھا جائے تو ہے:",
 ["3/4", "4/3", "7/5", "5/7"], ["⟨3/4⟩", "⟨4/3⟩", "⟨7/5⟩", "⟨5/7⟩"], "0.75 = 75/100 = 3/4."),
], SHORT=[
("1.1", "medium", "Write the recurring decimal 0.6̄ (0.666…) as a fraction in lowest terms.", "متواتر اعشاریہ ⟨0.6̄⟩ (یعنی ⟨0.666…⟩) کو سادہ کسر میں لکھیے۔",
 "Let x = 0.666…, then 10x = 6.666… Subtracting, 9x = 6, so x = 6/9 = 2/3."),
("1.2", "medium", "Arrange in ascending order: −2, 3/2, −0.5, √4.", "صعودی ترتیب میں لکھیے: ⟨−2، 3/2، −0.5، √4⟩۔",
 "√4 = 2 and 3/2 = 1.5. Comparing −2, −0.5, 1.5 and 2 gives the order −2 < −0.5 < 3/2 < √4."),
], LONG=[
("1.1", "medium", "From the numbers 5, √7, 0.25, π and 3/8, list the rational and the irrational numbers, and explain how you decided.", "اعداد ⟨5، √7، 0.25، π، 3/8⟩ میں سے ناطق اور غیر ناطق اعداد الگ کیجیے اور وجہ بیان کیجیے۔",
 "A rational number can be written as a fraction p/q with q ≠ 0, and its decimal either ends or repeats. Rational: 5 (= 5/1), 0.25 (= 1/4) and 3/8. An irrational number cannot be written as a simple fraction and its decimal neither ends nor repeats. Irrational: √7 and π."),
])

# ───────── Unit 2: Estimation and Approximation ─────────
U[2] = dict(MCQ=[
("2.1", "easy", "Rounding 4.678 to two decimal places gives:", "⟨4.678⟩ کو دو اعشاریہ مقامات تک قریب کرنے سے ملتا ہے:",
 ["4.68", "4.67", "4.6", "4.7"], ["⟨4.68⟩", "⟨4.67⟩", "⟨4.6⟩", "⟨4.7⟩"], "The third decimal is 8, so the second decimal rounds up: 4.68."),
("2.1", "medium", "The number of significant figures in 0.00450 is:", "⟨0.00450⟩ میں بامعنی ہندسوں کی تعداد ہے:",
 ["3", "5", "2", "6"], ["⟨3⟩", "⟨5⟩", "⟨2⟩", "⟨6⟩"], "The significant figures are 4, 5 and the final 0, so there are 3."),
("2.2", "medium", "Estimating 48 × 21 by rounding each to the nearest ten gives:", "⟨48 × 21⟩ کو قریب ترین دہائی تک قریب کر کے تخمینہ ہے:",
 ["1000", "900", "1050", "800"], ["⟨1000⟩", "⟨900⟩", "⟨1050⟩", "⟨800⟩"], "48 ≈ 50 and 21 ≈ 20, so 50 × 20 = 1000."),
("2.2", "easy", "3.146 rounded to the nearest whole number is:", "⟨3.146⟩ کو قریب ترین مکمل عدد تک قریب کرنے سے ملتا ہے:",
 ["3", "4", "3.1", "3.15"], ["⟨3⟩", "⟨4⟩", "⟨3.1⟩", "⟨3.15⟩"], "The first decimal is 1 (less than 5), so it rounds down to 3."),
], SHORT=[
("2.1", "easy", "Round 2567 to (a) the nearest hundred and (b) the nearest thousand.", "⟨2567⟩ کو (ا) قریب ترین سینکڑے اور (ب) قریب ترین ہزار تک قریب کیجیے۔",
 "(a) The tens digit is 6, so 2567 rounds up to 2600. (b) The hundreds digit is 5, so 2567 rounds up to 3000."),
("2.2", "medium", "Estimate the cost of 29 books at Rs 198 each by rounding each number.", "⟨29⟩ کتابوں کی قیمت کا تخمینہ لگائیے جب فی کتاب قیمت ⟨198⟩ روپے ہو (ہر عدد کو قریب کر کے)۔",
 "Round 29 to 30 and Rs 198 to Rs 200. The estimated cost is 30 × 200 = Rs 6000 (the exact cost is Rs 5742)."),
], LONG=[
("2.1", "medium", "Write 0.008362 to (a) 2 significant figures and (b) 3 significant figures, and round 45.678 to (c) 1 decimal place and (d) the nearest whole number.", "⟨0.008362⟩ کو (ا) ⟨2⟩ بامعنی ہندسوں اور (ب) ⟨3⟩ بامعنی ہندسوں تک لکھیے، اور ⟨45.678⟩ کو (ج) ⟨1⟩ اعشاریہ مقام اور (د) قریب ترین مکمل عدد تک قریب کیجیے۔",
 "(a) 0.008362 to 2 s.f. is 0.0084 (the next digit 6 rounds the 3 up to 4). (b) to 3 s.f. is 0.00836. (c) 45.678 to 1 decimal place is 45.7 (the next digit 7 rounds up). (d) to the nearest whole number is 46."),
])

# ───────── Unit 3: Square Roots and Cube Roots ─────────
U[3] = dict(MCQ=[
("3.1", "easy", "√144 =", "⟨√144⟩ =",
 ["12", "14", "72", "24"], ["⟨12⟩", "⟨14⟩", "⟨72⟩", "⟨24⟩"], "12 × 12 = 144, so √144 = 12."),
("3.1", "medium", "The square of 1.1 is:", "⟨1.1⟩ کا مربع ہے:",
 ["1.21", "1.1", "2.2", "0.121"], ["⟨1.21⟩", "⟨1.1⟩", "⟨2.2⟩", "⟨0.121⟩"], "1.1 × 1.1 = 1.21."),
("3.2", "easy", "∛27 =", "⟨∛27⟩ =",
 ["3", "9", "27", "6"], ["⟨3⟩", "⟨9⟩", "⟨27⟩", "⟨6⟩"], "3 × 3 × 3 = 27, so ∛27 = 3."),
("3.2", "medium", "∛64 =", "⟨∛64⟩ =",
 ["4", "8", "16", "2"], ["⟨4⟩", "⟨8⟩", "⟨16⟩", "⟨2⟩"], "4 × 4 × 4 = 64, so ∛64 = 4."),
], SHORT=[
("3.1", "medium", "Find √1764 by prime factorisation.", "اساسی اجزائے ضربی کے ذریعے ⟨√1764⟩ معلوم کیجیے۔",
 "1764 = 2² × 3² × 7². Taking one factor from each pair, √1764 = 2 × 3 × 7 = 42."),
("3.2", "medium", "Find ∛3375 by prime factorisation.", "اساسی اجزائے ضربی کے ذریعے ⟨∛3375⟩ معلوم کیجیے۔",
 "3375 = 3³ × 5³. Taking one factor from each triple, ∛3375 = 3 × 5 = 15."),
], LONG=[
("3.1", "hard", "Using prime factorisation, find √5184 and ∛2744.", "اساسی اجزائے ضربی کے ذریعے ⟨√5184⟩ اور ⟨∛2744⟩ معلوم کیجیے۔",
 "5184 = 2⁶ × 3⁴, so √5184 = 2³ × 3² = 8 × 9 = 72 (and 72² = 5184). 2744 = 2³ × 7³, so ∛2744 = 2 × 7 = 14 (and 14³ = 2744)."),
])

# ───────── Unit 4: Sets ─────────
U[4] = dict(MCQ=[
("4.1", "easy", "If A = {1,2,3} and B = {3,4}, then A ∪ B is:", "اگر ⟨A = {1,2,3}⟩ اور ⟨B = {3,4}⟩ ہو تو ⟨A ∪ B⟩ ہے:",
 ["{1,2,3,4}", "{3}", "{1,2}", "{4}"], ["⟨{1,2,3,4}⟩", "⟨{3}⟩", "⟨{1,2}⟩", "⟨{4}⟩"], "The union collects every element in A or B: {1,2,3,4}."),
("4.1", "easy", "For A = {1,2,3} and B = {3,4}, A ∩ B is:", "⟨A = {1,2,3}⟩ اور ⟨B = {3,4}⟩ کے لیے ⟨A ∩ B⟩ ہے:",
 ["{3}", "{1,2,3,4}", "{ }", "{1,2}"], ["⟨{3}⟩", "⟨{1,2,3,4}⟩", "⟨{ }⟩", "⟨{1,2}⟩"], "The intersection keeps the common element: {3}."),
("4.2", "medium", "The complement A′ means:", "⟨A′⟩ (متمم) سے مراد ہے:",
 ["the elements of U not in A", "the elements in both A and B", "the elements in A", "the empty set"],
 ["⟨U⟩ کے وہ ارکان جو ⟨A⟩ میں نہ ہوں", "⟨A⟩ اور ⟨B⟩ دونوں کے مشترک ارکان", "⟨A⟩ کے ارکان", "خالی سیٹ"], "The complement of A is the universal set minus A."),
("4.2", "medium", "The law (A ∪ B)′ = A′ ∩ B′ is called:", "قانون ⟨(A ∪ B)′ = A′ ∩ B′⟩ کہلاتا ہے:",
 ["De Morgan's law", "commutative law", "associative law", "distributive law"],
 ["ڈی مورگن کا قانون", "تبادلے کا قانون", "ترتیب کا قانون", "تقسیمی قانون"], "This is one of De Morgan's laws."),
], SHORT=[
("4.1", "easy", "If U = {1,2,3,4,5,6,7,8}, A = {2,4,6,8} and B = {1,2,3,4}, find A ∪ B and A ∩ B.", "اگر ⟨U = {1..8}⟩، ⟨A = {2,4,6,8}⟩ اور ⟨B = {1,2,3,4}⟩ ہو تو ⟨A ∪ B⟩ اور ⟨A ∩ B⟩ معلوم کیجیے۔",
 "A ∪ B is every element in A or B: {1,2,3,4,6,8}. A ∩ B is the common elements: {2,4}."),
("4.2", "medium", "In a class of 30 students, 18 play cricket, 15 play hockey and 8 play both. How many play at least one game?", "⟨30⟩ طلبہ کی جماعت میں ⟨18⟩ کرکٹ، ⟨15⟩ ہاکی اور ⟨8⟩ دونوں کھیلتے ہیں۔ کم از کم ایک کھیل کھیلنے والے کتنے ہیں؟",
 "Using n(C ∪ H) = n(C) + n(H) − n(C ∩ H) = 18 + 15 − 8 = 25 students play at least one game."),
], LONG=[
("4.1", "hard", "If U = {1,2,…,10}, A = {1,3,5,7,9} and B = {2,3,5,7}, find A ∪ B, A ∩ B, A − B and A′, and verify (A ∪ B)′ = A′ ∩ B′.", "اگر ⟨U = {1..10}⟩، ⟨A = {1,3,5,7,9}⟩ اور ⟨B = {2,3,5,7}⟩ ہو تو ⟨A ∪ B، A ∩ B، A − B، A′⟩ معلوم کیجیے اور ⟨(A ∪ B)′ = A′ ∩ B′⟩ کی تصدیق کیجیے۔",
 "A ∪ B = {1,2,3,5,7,9}; A ∩ B = {3,5,7}; A − B = {1,9}; A′ = {2,4,6,8,10}. Now (A ∪ B)′ = U − {1,2,3,5,7,9} = {4,6,8,10}. Also B′ = {1,4,6,8,9,10}, so A′ ∩ B′ = {4,6,8,10}. Both sides are equal, verifying De Morgan's law."),
])

# ───────── Unit 5: Ratio, Rate and Proportion ─────────
U[5] = dict(MCQ=[
("5.1", "easy", "If 4 pens cost Rs 60, the cost of 1 pen is:", "اگر ⟨4⟩ قلموں کی قیمت ⟨60⟩ روپے ہو تو ⟨1⟩ قلم کی قیمت ہے:",
 ["Rs 15", "Rs 20", "Rs 12", "Rs 240"], ["⟨15⟩ روپے", "⟨20⟩ روپے", "⟨12⟩ روپے", "⟨240⟩ روپے"], "60 ÷ 4 = Rs 15 per pen."),
("5.1", "easy", "The ratio 15 : 25 in simplest form is:", "نسبت ⟨15 : 25⟩ سادہ ترین صورت میں ہے:",
 ["3 : 5", "5 : 3", "15 : 25", "1 : 2"], ["⟨3 : 5⟩", "⟨5 : 3⟩", "⟨15 : 25⟩", "⟨1 : 2⟩"], "Dividing both by 5 gives 3 : 5."),
("5.2", "medium", "If y is inversely proportional to x and y = 6 when x = 4, then y when x = 8 is:", "اگر ⟨y⟩، ⟨x⟩ کے معکوس متناسب ہو اور ⟨x = 4⟩ پر ⟨y = 6⟩ ہو تو ⟨x = 8⟩ پر ⟨y⟩ ہے:",
 ["3", "12", "2", "48"], ["⟨3⟩", "⟨12⟩", "⟨2⟩", "⟨48⟩"], "In inverse proportion xy is constant: 4 × 6 = 24, so at x = 8, y = 24 ÷ 8 = 3."),
("5.2", "medium", "In direct proportion, if 2 kg cost Rs 50, then 5 kg cost:", "راست تناسب میں اگر ⟨2⟩ کلو کی قیمت ⟨50⟩ روپے ہو تو ⟨5⟩ کلو کی قیمت ہے:",
 ["Rs 125", "Rs 100", "Rs 250", "Rs 20"], ["⟨125⟩ روپے", "⟨100⟩ روپے", "⟨250⟩ روپے", "⟨20⟩ روپے"], "Rate = 50 ÷ 2 = Rs 25 per kg, so 5 kg cost 25 × 5 = Rs 125."),
], SHORT=[
("5.1", "medium", "If 15 men build a wall in 8 days, how many days will 10 men take to build the same wall?", "اگر ⟨15⟩ مزدور ایک دیوار ⟨8⟩ دن میں بناتے ہیں تو وہی دیوار ⟨10⟩ مزدور کتنے دن میں بنائیں گے؟",
 "This is inverse proportion. Total work = 15 × 8 = 120 man-days. So 10 men take 120 ÷ 10 = 12 days."),
("5.2", "easy", "A car travels 240 km in 4 hours. Find its speed and the distance it covers in 7 hours at the same speed.", "ایک گاڑی ⟨4⟩ گھنٹوں میں ⟨240⟩ کلومیٹر چلتی ہے۔ اس کی رفتار اور اسی رفتار سے ⟨7⟩ گھنٹوں میں طے شدہ فاصلہ معلوم کیجیے۔",
 "Speed = distance ÷ time = 240 ÷ 4 = 60 km/h. Distance in 7 hours = 60 × 7 = 420 km."),
], LONG=[
("5.1", "medium", "A motorbike needs 20 litres of petrol to travel 160 km. (a) How much petrol is needed for 360 km? (b) How far can it travel on 25 litres?", "ایک موٹر سائیکل کو ⟨160⟩ کلومیٹر چلنے کے لیے ⟨20⟩ لیٹر پٹرول درکار ہے۔ (ا) ⟨360⟩ کلومیٹر کے لیے کتنا پٹرول چاہیے؟ (ب) ⟨25⟩ لیٹر میں کتنا فاصلہ طے ہوگا؟",
 "The rate is 160 ÷ 20 = 8 km per litre (direct proportion). (a) For 360 km, petrol = 360 ÷ 8 = 45 litres. (b) On 25 litres, distance = 25 × 8 = 200 km."),
])

# ───────── Unit 6: Percentage and Financial Arithmetic ─────────
U[6] = dict(MCQ=[
("6.1", "easy", "25% of Rs 800 is:", "⟨800⟩ روپے کا ⟨25٪⟩ ہے:",
 ["Rs 200", "Rs 250", "Rs 100", "Rs 400"], ["⟨200⟩ روپے", "⟨250⟩ روپے", "⟨100⟩ روپے", "⟨400⟩ روپے"], "25% of 800 = (25/100) × 800 = 200."),
("6.1", "easy", "Zakat is paid at the rate of:", "زکوٰۃ کی شرح ہے:",
 ["2.5%", "5%", "10%", "1%"], ["⟨2.5٪⟩", "⟨5٪⟩", "⟨10٪⟩", "⟨1٪⟩"], "Zakat is paid at 2.5% of savings."),
("6.2", "medium", "An article bought for Rs 500 and sold for Rs 600 gives a profit of:", "⟨500⟩ روپے میں خریدی اور ⟨600⟩ روپے میں فروخت کی گئی شے پر نفع ہے:",
 ["20%", "10%", "100%", "16.7%"], ["⟨20٪⟩", "⟨10٪⟩", "⟨100٪⟩", "⟨16.7٪⟩"], "Profit = 100; profit% = (100/500) × 100 = 20%."),
("6.2", "easy", "A discount of 10% on Rs 2000 is:", "⟨2000⟩ روپے پر ⟨10٪⟩ رعایت ہے:",
 ["Rs 200", "Rs 180", "Rs 2000", "Rs 20"], ["⟨200⟩ روپے", "⟨180⟩ روپے", "⟨2000⟩ روپے", "⟨20⟩ روپے"], "10% of 2000 = 200."),
], SHORT=[
("6.1", "easy", "Find the Zakat payable on savings of Rs 240,000 at 2.5%.", "⟨240,000⟩ روپے کی بچت پر ⟨2.5٪⟩ کے حساب سے واجب الادا زکوٰۃ معلوم کیجیے۔",
 "Zakat = 2.5% of 240000 = (2.5/100) × 240000 = Rs 6000."),
("6.2", "medium", "A shirt marked at Rs 1200 is sold at a 15% discount. Find its selling price.", "⟨1200⟩ روپے مقررہ قیمت والی قمیص ⟨15٪⟩ رعایت پر فروخت کی جاتی ہے۔ اس کی قیمتِ فروخت معلوم کیجیے۔",
 "Discount = 15% of 1200 = 180. Selling price = 1200 − 180 = Rs 1020."),
], LONG=[
("6.2", "hard", "A trader buys an article for Rs 4000, marks it 25% above cost and then allows a 10% discount. Find the marked price, the selling price and the profit percent.", "ایک تاجر ایک شے ⟨4000⟩ روپے میں خریدتا ہے، لاگت سے ⟨25٪⟩ زیادہ قیمت مقرر کرتا ہے اور پھر ⟨10٪⟩ رعایت دیتا ہے۔ مقررہ قیمت، قیمتِ فروخت اور نفع فیصد معلوم کیجیے۔",
 "Marked price = 4000 + 25% of 4000 = 4000 × 1.25 = Rs 5000. Discount = 10% of 5000 = 500, so selling price = 5000 − 500 = Rs 4500. Profit = 4500 − 4000 = Rs 500, and profit% = (500/4000) × 100 = 12.5%."),
])

# ───────── Unit 7: Number Sequence and Patterns ─────────
U[7] = dict(MCQ=[
("7.1", "easy", "In the arithmetic sequence 3, 7, 11, 15, …, the common difference is:", "حسابی تسلسل ⟨3، 7، 11، 15، …⟩ میں مشترک فرق ہے:",
 ["4", "3", "7", "2"], ["⟨4⟩", "⟨3⟩", "⟨7⟩", "⟨2⟩"], "Each term increases by 4, so the common difference is 4."),
("7.1", "easy", "The next term of 2, 4, 8, 16, … is:", "⟨2، 4، 8، 16، …⟩ کا اگلا رکن ہے:",
 ["32", "24", "20", "18"], ["⟨32⟩", "⟨24⟩", "⟨20⟩", "⟨18⟩"], "Each term is doubled (common ratio 2), so after 16 comes 32."),
("7.2", "medium", "The 5th term of an arithmetic sequence with a₁ = 2 and d = 3 is:", "⟨a₁ = 2⟩ اور ⟨d = 3⟩ والے حسابی تسلسل کا ⟨5⟩واں رکن ہے:",
 ["14", "17", "11", "15"], ["⟨14⟩", "⟨17⟩", "⟨11⟩", "⟨15⟩"], "aₙ = a₁ + (n−1)d, so a₅ = 2 + 4 × 3 = 14."),
("7.2", "medium", "The common ratio of 5, 15, 45, … is:", "⟨5، 15، 45، …⟩ کی مشترک نسبت ہے:",
 ["3", "5", "10", "2"], ["⟨3⟩", "⟨5⟩", "⟨10⟩", "⟨2⟩"], "15 ÷ 5 = 3 and 45 ÷ 15 = 3, so the common ratio is 3."),
], SHORT=[
("7.1", "medium", "Find the 10th term of the arithmetic sequence 5, 8, 11, …", "حسابی تسلسل ⟨5، 8، 11، …⟩ کا ⟨10⟩واں رکن معلوم کیجیے۔",
 "Here a₁ = 5 and d = 3. Using aₙ = a₁ + (n−1)d, a₁₀ = 5 + 9 × 3 = 5 + 27 = 32."),
("7.2", "medium", "Find the 4th term of the geometric sequence 2, 6, 18, …", "ہندسی تسلسل ⟨2، 6، 18، …⟩ کا ⟨4⟩واں رکن معلوم کیجیے۔",
 "The common ratio r = 6 ÷ 2 = 3. Using aₙ = a₁ rⁿ⁻¹, a₄ = 2 × 3³ = 2 × 27 = 54."),
], LONG=[
("7.1", "hard", "For the arithmetic sequence 7, 10, 13, 16, … find (a) the common difference, (b) the 15th term, and (c) which term equals 52.", "حسابی تسلسل ⟨7، 10، 13، 16، …⟩ کے لیے معلوم کیجیے: (ا) مشترک فرق، (ب) ⟨15⟩واں رکن، (ج) کون سا رکن ⟨52⟩ کے برابر ہے۔",
 "(a) The common difference d = 10 − 7 = 3. (b) a₁₅ = a₁ + 14d = 7 + 14 × 3 = 7 + 42 = 49. (c) Set aₙ = 52: 7 + (n−1)3 = 52 → (n−1)3 = 45 → n − 1 = 15 → n = 16, so the 16th term equals 52."),
])

# ───────── Unit 8: Expansion and Factorization ─────────
U[8] = dict(MCQ=[
("8.1", "easy", "(a + b)² =", "⟨(a + b)²⟩ =",
 ["a² + 2ab + b²", "a² + b²", "a² − 2ab + b²", "a² + ab + b²"],
 ["⟨a² + 2ab + b²⟩", "⟨a² + b²⟩", "⟨a² − 2ab + b²⟩", "⟨a² + ab + b²⟩"], "(a + b)² = a² + 2ab + b²."),
("8.1", "medium", "(x + 5)(x − 5) =", "⟨(x + 5)(x − 5)⟩ =",
 ["x² − 25", "x² + 25", "x² − 10x + 25", "x² − 5"],
 ["⟨x² − 25⟩", "⟨x² + 25⟩", "⟨x² − 10x + 25⟩", "⟨x² − 5⟩"], "This is a difference of squares: x² − 5² = x² − 25."),
("8.2", "medium", "Factorise x² − 9:", "⟨x² − 9⟩ کے اجزائے ضربی بنائیے:",
 ["(x − 3)(x + 3)", "(x − 9)(x + 1)", "(x − 3)²", "(x + 9)(x − 1)"],
 ["⟨(x − 3)(x + 3)⟩", "⟨(x − 9)(x + 1)⟩", "⟨(x − 3)²⟩", "⟨(x + 9)(x − 1)⟩"], "x² − 9 = x² − 3² = (x − 3)(x + 3)."),
("8.2", "medium", "Factorise x² + 7x + 12:", "⟨x² + 7x + 12⟩ کے اجزائے ضربی بنائیے:",
 ["(x + 3)(x + 4)", "(x + 2)(x + 6)", "(x + 1)(x + 12)", "(x − 3)(x − 4)"],
 ["⟨(x + 3)(x + 4)⟩", "⟨(x + 2)(x + 6)⟩", "⟨(x + 1)(x + 12)⟩", "⟨(x − 3)(x − 4)⟩"], "3 + 4 = 7 and 3 × 4 = 12, so it factors as (x + 3)(x + 4)."),
], SHORT=[
("8.1", "easy", "Expand (2x + 3)².", "⟨(2x + 3)²⟩ کو پھیلائیے۔",
 "Using (a + b)² = a² + 2ab + b²: (2x)² + 2(2x)(3) + 3² = 4x² + 12x + 9."),
("8.2", "medium", "Factorise 4x² − 25.", "⟨4x² − 25⟩ کے اجزائے ضربی بنائیے۔",
 "This is a difference of squares: (2x)² − 5² = (2x − 5)(2x + 5)."),
], LONG=[
("8.2", "hard", "Factorise completely: (a) x² − 10x + 21, (b) 9x² − 16, (c) x² + 5x.", "مکمل طور پر اجزائے ضربی بنائیے: (ا) ⟨x² − 10x + 21⟩، (ب) ⟨9x² − 16⟩، (ج) ⟨x² + 5x⟩۔",
 "(a) We need two numbers with product 21 and sum −10: −3 and −7, so x² − 10x + 21 = (x − 3)(x − 7). (b) Difference of squares: (3x)² − 4² = (3x − 4)(3x + 4). (c) Take the common factor x: x² + 5x = x(x + 5)."),
])

# ───────── Unit 9: Linear Equations and Inequalities ─────────
U[9] = dict(MCQ=[
("9.1", "easy", "The solution of 2x + 3 = 11 is:", "⟨2x + 3 = 11⟩ کا حل ہے:",
 ["x = 4", "x = 7", "x = 5", "x = 8"], ["⟨x = 4⟩", "⟨x = 7⟩", "⟨x = 5⟩", "⟨x = 8⟩"], "2x = 11 − 3 = 8, so x = 4."),
("9.1", "easy", "If 3x = 15, then x =", "اگر ⟨3x = 15⟩ ہو تو ⟨x⟩ =",
 ["5", "45", "12", "18"], ["⟨5⟩", "⟨45⟩", "⟨12⟩", "⟨18⟩"], "x = 15 ÷ 3 = 5."),
("9.2", "medium", "The solution of x − 4 > 2 is:", "⟨x − 4 > 2⟩ کا حل ہے:",
 ["x > 6", "x < 6", "x > 2", "x < 2"], ["⟨x > 6⟩", "⟨x < 6⟩", "⟨x > 2⟩", "⟨x < 2⟩"], "Adding 4 to both sides gives x > 6."),
("9.2", "medium", "Which value satisfies 2x ≤ 10?", "کون سی قدر ⟨2x ≤ 10⟩ کو پورا کرتی ہے؟",
 ["x = 5", "x = 6", "x = 7", "x = 8"], ["⟨x = 5⟩", "⟨x = 6⟩", "⟨x = 7⟩", "⟨x = 8⟩"], "At x = 5, 2x = 10 ≤ 10; the larger values give 2x > 10."),
], SHORT=[
("9.1", "medium", "Solve: 5x − 7 = 2x + 8.", "حل کیجیے: ⟨5x − 7 = 2x + 8⟩۔",
 "Bring like terms together: 5x − 2x = 8 + 7 → 3x = 15 → x = 5."),
("9.2", "medium", "Solve the inequality 3x + 2 < 14 and state the greatest integer solution.", "عدم مساوات ⟨3x + 2 < 14⟩ حل کیجیے اور سب سے بڑا صحیح عددی حل بتائیے۔",
 "3x < 14 − 2 = 12, so x < 4. The greatest integer less than 4 is 3."),
], LONG=[
("9.1", "medium", "Solve the simultaneous equations x + y = 10 and x − y = 4.", "یک وقتی مساوات ⟨x + y = 10⟩ اور ⟨x − y = 4⟩ حل کیجیے۔",
 "Adding the two equations: 2x = 14, so x = 7. Substituting in x + y = 10 gives y = 3. Check: 7 + 3 = 10 and 7 − 3 = 4, so x = 7 and y = 3."),
])

# ───────── Unit 10: Mensuration ─────────
U[10] = dict(MCQ=[
("10.1", "easy", "The area of a rectangle 8 cm by 5 cm is:", "⟨8⟩ سینٹی میٹر × ⟨5⟩ سینٹی میٹر مستطیل کا رقبہ ہے:",
 ["40 cm²", "13 cm²", "26 cm²", "80 cm²"], ["⟨40 cm²⟩", "⟨13 cm²⟩", "⟨26 cm²⟩", "⟨80 cm²⟩"], "Area = length × width = 8 × 5 = 40 cm²."),
("10.1", "easy", "The volume of a cube of side 3 cm is:", "⟨3⟩ سینٹی میٹر ضلع والے مکعب کا حجم ہے:",
 ["27 cm³", "9 cm³", "18 cm³", "54 cm²"], ["⟨27 cm³⟩", "⟨9 cm³⟩", "⟨18 cm³⟩", "⟨54 cm²⟩"], "Volume = side³ = 3³ = 27 cm³."),
("10.2", "medium", "The volume of a cylinder of radius r and height h is:", "⟨r⟩ رداس اور ⟨h⟩ اونچائی والے اسطوانہ کا حجم ہے:",
 ["πr²h", "2πrh", "πr²", "(4/3)πr³"], ["⟨πr²h⟩", "⟨2πrh⟩", "⟨πr²⟩", "⟨(4/3)πr³⟩"], "The volume of a cylinder is πr²h."),
("10.2", "medium", "By the Pythagoras theorem, in a right triangle with legs 3 and 4 the hypotenuse is:", "فیثا غورث کے کلیے کے مطابق ⟨3⟩ اور ⟨4⟩ اضلاع والے قائمہ مثلث کا وتر ہے:",
 ["5", "7", "6", "25"], ["⟨5⟩", "⟨7⟩", "⟨6⟩", "⟨25⟩"], "Hypotenuse = √(3² + 4²) = √25 = 5."),
], SHORT=[
("10.1", "easy", "Find the volume of a cuboid of length 10 cm, width 4 cm and height 3 cm.", "⟨10⟩ سینٹی میٹر لمبائی، ⟨4⟩ سینٹی میٹر چوڑائی اور ⟨3⟩ سینٹی میٹر اونچائی والے مکعب نما کا حجم معلوم کیجیے۔",
 "Volume = length × width × height = 10 × 4 × 3 = 120 cm³."),
("10.2", "medium", "Find the volume of a sphere of radius 3 cm. (Use π = 3.14.)", "⟨3⟩ سینٹی میٹر رداس والے کرہ کا حجم معلوم کیجیے۔ (⟨π = 3.14⟩ لیجیے۔)",
 "Volume = (4/3)πr³ = (4/3)(3.14)(3³) = (4/3)(3.14)(27) = 36 × 3.14 = 113.04 cm³."),
], LONG=[
("10.2", "hard", "A cylinder has radius 7 cm and height 10 cm. Find (a) its volume and (b) its curved surface area. (Use π = 22/7.)", "ایک اسطوانہ کا رداس ⟨7⟩ سینٹی میٹر اور اونچائی ⟨10⟩ سینٹی میٹر ہے۔ معلوم کیجیے: (ا) اس کا حجم، (ب) اس کا خمیدہ سطحی رقبہ۔ (⟨π = 22/7⟩ لیجیے۔)",
 "(a) Volume = πr²h = (22/7)(7²)(10) = (22/7)(49)(10) = 22 × 7 × 10 = 1540 cm³. (b) Curved surface area = 2πrh = 2(22/7)(7)(10) = 2 × 22 × 10 = 440 cm²."),
])

# ───────── Unit 11: Congruency, Similarity and Transformation ─────────
U[11] = dict(MCQ=[
("11.1", "easy", "Two figures that have the same shape and the same size are called:", "جو دو شکلیں ہم شکل اور ہم جسامت ہوں انھیں کہتے ہیں:",
 ["congruent", "similar", "parallel", "equal in area only"], ["مطابق", "مشابہ", "متوازی", "صرف ہم رقبہ"], "Figures with the same shape and size are congruent."),
("11.1", "easy", "Two figures with the same shape but different size are called:", "جو دو شکلیں ہم شکل مگر مختلف جسامت کی ہوں انھیں کہتے ہیں:",
 ["similar", "congruent", "equal", "disjoint"], ["مشابہ", "مطابق", "مساوی", "غیر متداخل"], "Same shape but different size means the figures are similar."),
("11.2", "medium", "A transformation that produces a mirror image is called:", "وہ تبدیلی جو آئینے جیسی عکسی تصویر بناتی ہے کہلاتی ہے:",
 ["reflection", "translation", "rotation", "enlargement"], ["انعکاس", "انتقال", "گردش", "توسیع"], "A reflection flips a figure to its mirror image."),
("11.2", "easy", "Sliding a figure without turning it is called:", "کسی شکل کو بغیر گھمائے کھسکانا کہلاتا ہے:",
 ["translation", "rotation", "reflection", "similarity"], ["انتقال", "گردش", "انعکاس", "مشابہت"], "A translation slides a figure in a straight direction without turning."),
], SHORT=[
("11.1", "medium", "State any two conditions (rules) for two triangles to be congruent.", "دو مثلثوں کے مطابق ہونے کی کوئی دو شرائط (قوانین) بیان کیجیے۔",
 "Two triangles are congruent if, for example, their three sides are equal (SSS) or two sides and the included angle are equal (SAS). Other rules are ASA and RHS."),
("11.2", "easy", "Name the three basic rigid transformations and say what each one does.", "تین بنیادی ساکن تبدیلیوں کے نام لکھیے اور ہر ایک کا کام بتائیے۔",
 "Translation slides a figure, reflection flips it to a mirror image across a line, and rotation turns it about a fixed point. Each keeps the shape and size unchanged."),
], LONG=[
("11.1", "medium", "Triangles ABC and DEF are similar with AB = 4 cm and DE = 6 cm. If BC = 5 cm, find EF and explain why the triangles are similar.", "مثلث ⟨ABC⟩ اور ⟨DEF⟩ مشابہ ہیں جہاں ⟨AB = 4⟩ سینٹی میٹر اور ⟨DE = 6⟩ سینٹی میٹر ہے۔ اگر ⟨BC = 5⟩ سینٹی میٹر ہو تو ⟨EF⟩ معلوم کیجیے اور وجہ بیان کیجیے کہ مثلثیں مشابہ کیوں ہیں۔",
 "In similar triangles corresponding sides are in the same ratio: AB/DE = BC/EF, so 4/6 = 5/EF, giving EF = (5 × 6) ÷ 4 = 7.5 cm. The triangles are similar because their corresponding angles are equal and their corresponding sides are proportional."),
])

# ───────── Unit 12: Information Handling ─────────
U[12] = dict(MCQ=[
("12.1", "easy", "The mean of 4, 6, 8 and 10 is:", "⟨4، 6، 8، 10⟩ کا اوسط ہے:",
 ["7", "6", "8", "28"], ["⟨7⟩", "⟨6⟩", "⟨8⟩", "⟨28⟩"], "Mean = (4 + 6 + 8 + 10) ÷ 4 = 28 ÷ 4 = 7."),
("12.1", "easy", "The median of 3, 5, 7, 9, 11 is:", "⟨3، 5، 7، 9، 11⟩ کا وسطانیہ ہے:",
 ["7", "5", "9", "6"], ["⟨7⟩", "⟨5⟩", "⟨9⟩", "⟨6⟩"], "With five ordered values the middle one is 7."),
("12.2", "easy", "The value that occurs most often in a data set is the:", "اعداد و شمار میں سب سے زیادہ بار آنے والی قدر کہلاتی ہے:",
 ["mode", "mean", "median", "range"], ["مود (کثیر التکرار)", "اوسط", "وسطانیہ", "مدی"], "The most frequent value is the mode."),
("12.2", "medium", "A pie chart represents data using:", "دائرہ نما گراف اعداد و شمار کو ظاہر کرتا ہے:",
 ["sectors of a circle", "bars", "lines", "points"], ["دائرے کے قطاعات", "ستون", "لکیریں", "نقطے"], "A pie chart uses sectors of a circle to compare values."),
], SHORT=[
("12.1", "medium", "Find the mean, median and mode of 2, 4, 4, 6, 9.", "⟨2، 4، 4، 6، 9⟩ کا اوسط، وسطانیہ اور مود معلوم کیجیے۔",
 "Mean = (2 + 4 + 4 + 6 + 9) ÷ 5 = 25 ÷ 5 = 5. The ordered middle value is the median = 4. The value occurring most often is the mode = 4."),
("12.2", "easy", "The marks of six students are 10, 15, 15, 20, 25 and 35. Find the range and the mean.", "چھ طلبہ کے نمبر ⟨10، 15، 15، 20، 25، 35⟩ ہیں۔ مدی اور اوسط معلوم کیجیے۔",
 "Range = highest − lowest = 35 − 10 = 25. Mean = (10 + 15 + 15 + 20 + 25 + 35) ÷ 6 = 120 ÷ 6 = 20."),
], LONG=[
("12.1", "medium", "For the data 5, 8, 8, 10, 14 find (a) the mean, (b) the median, (c) the mode and (d) the range.", "اعداد ⟨5، 8، 8، 10، 14⟩ کے لیے معلوم کیجیے: (ا) اوسط، (ب) وسطانیہ، (ج) مود، (د) مدی۔",
 "(a) Mean = (5 + 8 + 8 + 10 + 14) ÷ 5 = 45 ÷ 5 = 9. (b) The middle of the five ordered values is the median = 8. (c) The most frequent value is the mode = 8. (d) Range = 14 − 5 = 9."),
])

# ───────── Unit 13: Probability ─────────
U[13] = dict(MCQ=[
("13.1", "easy", "The probability of a certain event is:", "ایک یقینی واقعہ کا احتمال ہے:",
 ["1", "0", "1/2", "2"], ["⟨1⟩", "⟨0⟩", "⟨1/2⟩", "⟨2⟩"], "A certain event is sure to happen, so its probability is 1."),
("13.1", "easy", "The probability of getting a head when a fair coin is tossed is:", "ایک منصفانہ سکہ اچھالنے پر چت آنے کا احتمال ہے:",
 ["1/2", "1", "1/4", "0"], ["⟨1/2⟩", "⟨1⟩", "⟨1/4⟩", "⟨0⟩"], "There are two equally likely outcomes, so P(head) = 1/2."),
("13.2", "easy", "A fair die is rolled. The probability of getting a 3 is:", "ایک منصفانہ پانسہ پھینکا جاتا ہے۔ ⟨3⟩ آنے کا احتمال ہے:",
 ["1/6", "1/3", "1/2", "3"], ["⟨1/6⟩", "⟨1/3⟩", "⟨1/2⟩", "⟨3⟩"], "One favourable outcome out of six, so P(3) = 1/6."),
("13.2", "medium", "A fair die is rolled. The probability of getting an even number is:", "ایک منصفانہ پانسہ پھینکا جاتا ہے۔ جفت عدد آنے کا احتمال ہے:",
 ["1/2", "1/6", "1/4", "2"], ["⟨1/2⟩", "⟨1/6⟩", "⟨1/4⟩", "⟨2⟩"], "Even numbers are 2, 4, 6, so P = 3/6 = 1/2."),
], SHORT=[
("13.1", "medium", "A fair die is rolled once. Find the probability of getting (a) a number greater than 4 and (b) an odd number.", "ایک منصفانہ پانسہ ایک بار پھینکا جاتا ہے۔ احتمال معلوم کیجیے: (ا) ⟨4⟩ سے بڑا عدد، (ب) طاق عدد۔",
 "(a) Numbers greater than 4 are 5 and 6, so P = 2/6 = 1/3. (b) Odd numbers are 1, 3 and 5, so P = 3/6 = 1/2."),
("13.2", "easy", "A bag contains 3 red and 5 green balls. One ball is drawn at random. Find the probability that it is red.", "ایک تھیلے میں ⟨3⟩ سرخ اور ⟨5⟩ سبز گیندیں ہیں۔ ایک گیند بے ترتیب نکالی جاتی ہے۔ سرخ گیند نکلنے کا احتمال معلوم کیجیے۔",
 "Total balls = 3 + 5 = 8 and favourable (red) = 3, so P(red) = 3/8."),
], LONG=[
("13.1", "medium", "A box contains 4 red, 3 blue and 5 yellow balls. One ball is drawn at random. Find the probability that it is (a) red, (b) blue and (c) not yellow.", "ایک ڈبے میں ⟨4⟩ سرخ، ⟨3⟩ نیلی اور ⟨5⟩ زرد گیندیں ہیں۔ ایک گیند بے ترتیب نکالی جاتی ہے۔ احتمال معلوم کیجیے: (ا) سرخ، (ب) نیلی، (ج) زرد نہیں۔",
 "Total balls = 4 + 3 + 5 = 12. (a) P(red) = 4/12 = 1/3. (b) P(blue) = 3/12 = 1/4. (c) Not yellow means the 4 red and 3 blue, i.e. 7 balls, so P(not yellow) = 7/12."),
])
