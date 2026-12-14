# -*- coding: utf-8 -*-
"""PCTB Mathematics Grade 7 (SNC) — 13 units. Grade-7 level, own words. Numericals recomputed with code.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)
LONG (6 marks): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 1: Sets ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The set of elements common to two sets is their:", "دو سیٹوں کے مشترک ارکان کا سیٹ کہلاتا ہے:",
 ["intersection", "union", "difference", "complement"], ["اشتراک (انٹرسیکشن)", "اتحاد (یونین)", "فرق", "متمم"], "The intersection contains the elements common to both sets."),
("1.1", "easy", "If A = {1, 2, 3} and B = {3, 4}, then A ∪ B is:", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ ہوں تو ⟨A ∪ B⟩ ہے:",
 ["{1, 2, 3, 4}", "{3}", "{1, 2}", "{ }"], ["⟨{1, 2, 3, 4}⟩", "⟨{3}⟩", "⟨{1, 2}⟩", "⟨{ }⟩"], "The union collects all elements of both sets without repeating: {1,2,3,4}."),
("1.2", "medium", "If A = {1, 2, 3} and B = {3, 4}, then A ∩ B is:", "اگر ⟨A = {1, 2, 3}⟩ اور ⟨B = {3, 4}⟩ ہوں تو ⟨A ∩ B⟩ ہے:",
 ["{3}", "{1, 2, 3, 4}", "{4}", "{ }"], ["⟨{3}⟩", "⟨{1, 2, 3, 4}⟩", "⟨{4}⟩", "⟨{ }⟩"], "Only 3 is common to both sets, so A ∩ B = {3}."),
("1.2", "medium", "The number of subsets of a set with 3 elements is:", "⟨3⟩ ارکان والے سیٹ کے ذیلی سیٹوں کی تعداد ہے:",
 ["8", "6", "3", "9"], ["⟨8⟩", "⟨6⟩", "⟨3⟩", "⟨9⟩"], "A set with n elements has 2ⁿ subsets; 2³ = 8."),
], SHORT=[
("1.1", "easy", "Define union and intersection of two sets with an example.", "دو سیٹوں کے اتحاد اور اشتراک کی تعریف مثال کے ساتھ کیجیے۔",
 "The union (A ∪ B) is the set of all elements that are in A or in B or in both. The intersection (A ∩ B) is the set of elements that are in both A and B. For A = {1, 2} and B = {2, 3}: A ∪ B = {1, 2, 3} and A ∩ B = {2}."),
("1.2", "medium", "If A = {2, 4, 6} and B = {4, 6, 8}, find A ∪ B and A ∩ B.", "اگر ⟨A = {2, 4, 6}⟩ اور ⟨B = {4, 6, 8}⟩ ہوں تو ⟨A ∪ B⟩ اور ⟨A ∩ B⟩ معلوم کیجیے۔",
 "A ∪ B = {2, 4, 6, 8} (all elements of both sets). A ∩ B = {4, 6} (elements common to both)."),
], LONG=[
("1.1", "medium", "If A = {1, 2, 3, 4}, B = {2, 4, 6} and C = {1, 3, 5}, find A ∪ B, A ∩ B and A ∩ C, and state which two sets are disjoint.", "اگر ⟨A = {1, 2, 3, 4}، B = {2, 4, 6}، C = {1, 3, 5}⟩ ہوں تو ⟨A ∪ B، A ∩ B⟩ اور ⟨A ∩ C⟩ معلوم کیجیے اور بتائیے کہ کون سے دو سیٹ غیر متداخل ہیں۔",
 "A ∪ B = {1, 2, 3, 4, 6} (all elements of A and B together, written once). A ∩ B = {2, 4} (common to A and B). A ∩ C = {1, 3} (common to A and C). Two sets are disjoint when they have no common element. Here B = {2, 4, 6} and C = {1, 3, 5} have no element in common, so B ∩ C = { }; therefore B and C are disjoint sets."),
])

# ───────────── Unit 2: Rational Numbers ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "A number that can be written as p/q, where q ≠ 0, is called a:", "وہ عدد جسے ⟨p/q⟩ (جہاں ⟨q ≠ 0⟩) کی صورت میں لکھا جا سکے کہلاتا ہے:",
 ["rational number", "prime number", "even number", "whole number"], ["ناطق عدد (ریشنل)", "مفرد عدد", "جفت عدد", "مکمل عدد"], "A rational number can be written as a fraction p/q with q ≠ 0."),
("2.1", "easy", "The additive inverse of 3/5 is:", "⟨3/5⟩ کا جمعی معکوس ہے:",
 ["−3/5", "5/3", "3/5", "0"], ["⟨−3/5⟩", "⟨5/3⟩", "⟨3/5⟩", "⟨0⟩"], "The additive inverse is the number that adds to give 0, which is −3/5."),
("2.2", "medium", "The value of 1/2 + 1/3 is:", "⟨1/2 + 1/3⟩ کی قدر ہے:",
 ["5/6", "2/5", "1/5", "2/6"], ["⟨5/6⟩", "⟨2/5⟩", "⟨1/5⟩", "⟨2/6⟩"], "Using LCD 6: 3/6 + 2/6 = 5/6."),
("2.2", "medium", "The multiplicative inverse (reciprocal) of 4/7 is:", "⟨4/7⟩ کا ضربی معکوس (معکوس) ہے:",
 ["7/4", "−4/7", "4/7", "1"], ["⟨7/4⟩", "⟨−4/7⟩", "⟨4/7⟩", "⟨1⟩"], "The reciprocal of a/b is b/a, so the reciprocal of 4/7 is 7/4."),
], SHORT=[
("2.1", "easy", "What is a rational number? Give two examples.", "ناطق عدد کیا ہے؟ دو مثالیں دیجیے۔",
 "A rational number is a number that can be written in the form p/q, where p and q are integers and q ≠ 0. Two examples are 3/4 and −5/2 (whole numbers like 6 = 6/1 are also rational)."),
("2.2", "medium", "Evaluate: 2/3 − 1/4.", "قدر معلوم کیجیے: ⟨2/3 − 1/4⟩۔",
 "Take the LCD of 3 and 4, which is 12. Then 2/3 = 8/12 and 1/4 = 3/12. So 2/3 − 1/4 = 8/12 − 3/12 = 5/12."),
], LONG=[
("2.2", "medium", "Simplify 3/4 + 2/3 − 1/2, showing each step.", "⟨3/4 + 2/3 − 1/2⟩ کو ہر قدم دکھاتے ہوئے آسان کیجیے۔",
 "First find the least common denominator (LCD) of 4, 3 and 2, which is 12. Convert each fraction: 3/4 = 9/12, 2/3 = 8/12 and 1/2 = 6/12. Now add and subtract the numerators over 12: 9/12 + 8/12 − 6/12 = (9 + 8 − 6)/12 = 11/12. The answer 11/12 is already in its lowest terms, so 3/4 + 2/3 − 1/2 = 11/12."),
])

# ───────────── Unit 3: Decimals ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The decimal form of 3/4 is:", "⟨3/4⟩ کی اعشاری صورت ہے:",
 ["0.75", "0.34", "0.43", "1.33"], ["⟨0.75⟩", "⟨0.34⟩", "⟨0.43⟩", "⟨1.33⟩"], "3 ÷ 4 = 0.75."),
("3.1", "easy", "The value of 0.2 × 0.3 is:", "⟨0.2 × 0.3⟩ کی قدر ہے:",
 ["0.06", "0.6", "0.5", "6"], ["⟨0.06⟩", "⟨0.6⟩", "⟨0.5⟩", "⟨6⟩"], "0.2 × 0.3 = 0.06 (two decimal places)."),
("3.2", "medium", "0.5 written as a fraction in lowest terms is:", "⟨0.5⟩ کو سادہ ترین کسر میں لکھا جائے تو ہے:",
 ["1/2", "5/100", "1/5", "5/10"], ["⟨1/2⟩", "⟨5/100⟩", "⟨1/5⟩", "⟨5/10⟩"], "0.5 = 5/10 = 1/2 in lowest terms."),
("3.2", "medium", "The value of 2.5 ÷ 0.5 is:", "⟨2.5 ÷ 0.5⟩ کی قدر ہے:",
 ["5", "0.5", "2", "1.25"], ["⟨5⟩", "⟨0.5⟩", "⟨2⟩", "⟨1.25⟩"], "2.5 ÷ 0.5 = 25 ÷ 5 = 5."),
], SHORT=[
("3.1", "easy", "Convert 0.25 into a fraction in its lowest terms.", "⟨0.25⟩ کو سادہ ترین کسر میں تبدیل کیجیے۔",
 "0.25 = 25/100. Dividing the top and bottom by 25 gives 1/4. So 0.25 = 1/4."),
("3.2", "medium", "Evaluate: 1.2 × 0.4.", "قدر معلوم کیجیے: ⟨1.2 × 0.4⟩۔",
 "Multiply as whole numbers: 12 × 4 = 48. There is one decimal place in 1.2 and one in 0.4, so the answer has two decimal places: 0.48. Thus 1.2 × 0.4 = 0.48."),
], LONG=[
("3.2", "medium", "Evaluate 6.4 + 2.75 − 3.15, and then find 6.4 ÷ 0.8, showing your working.", "⟨6.4 + 2.75 − 3.15⟩ کی قدر معلوم کیجیے، پھر ⟨6.4 ÷ 0.8⟩ معلوم کیجیے، اپنا کام دکھاتے ہوئے۔",
 "For the addition and subtraction, line up the decimal points. 6.40 + 2.75 = 9.15. Then 9.15 − 3.15 = 6.00 = 6. For the division 6.4 ÷ 0.8, multiply both numbers by 10 to remove the decimal in the divisor: 64 ÷ 8 = 8. So 6.4 + 2.75 − 3.15 = 6 and 6.4 ÷ 0.8 = 8."),
])

# ───────────── Unit 4: Squares and Square Roots ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "The square of 9 is:", "⟨9⟩ کا مربع ہے:",
 ["81", "18", "90", "72"], ["⟨81⟩", "⟨18⟩", "⟨90⟩", "⟨72⟩"], "9² = 9 × 9 = 81."),
("4.1", "easy", "The square root of 144 is:", "⟨144⟩ کا جذر ہے:",
 ["12", "14", "72", "24"], ["⟨12⟩", "⟨14⟩", "⟨72⟩", "⟨24⟩"], "12 × 12 = 144, so √144 = 12."),
("4.2", "medium", "Which of the following is a perfect square?", "درج ذیل میں سے کامل مربع کون سا ہے؟",
 ["49", "50", "20", "30"], ["⟨49⟩", "⟨50⟩", "⟨20⟩", "⟨30⟩"], "49 = 7², so it is a perfect square."),
("4.2", "medium", "The value of √(25) + √(9) is:", "⟨√25 + √9⟩ کی قدر ہے:",
 ["8", "34", "16", "4"], ["⟨8⟩", "⟨34⟩", "⟨16⟩", "⟨4⟩"], "√25 = 5 and √9 = 3, so 5 + 3 = 8."),
], SHORT=[
("4.1", "easy", "Find the square of 15 and the square root of 64.", "⟨15⟩ کا مربع اور ⟨64⟩ کا جذر معلوم کیجیے۔",
 "The square of 15 is 15 × 15 = 225. The square root of 64 is 8, because 8 × 8 = 64."),
("4.2", "medium", "Find the square root of 196 by prime factorization.", "⟨196⟩ کا جذر مفرد عاملوں سے معلوم کیجیے۔",
 "196 = 2 × 2 × 7 × 7. Make pairs: (2 × 2) and (7 × 7). Take one factor from each pair: 2 × 7 = 14. So √196 = 14 (check: 14 × 14 = 196)."),
], LONG=[
("4.1", "medium", "Find the square root of 324 by prime factorization, and verify your answer.", "⟨324⟩ کا جذر مفرد عاملوں سے معلوم کیجیے اور اپنے جواب کی تصدیق کیجیے۔",
 "Break 324 into prime factors: 324 = 2 × 2 × 81 = 2 × 2 × 3 × 3 × 3 × 3. Group the factors in pairs: (2 × 2) × (3 × 3) × (3 × 3). Take one number from each pair: 2 × 3 × 3 = 18. So the square root of 324 is 18. Verification: 18 × 18 = 324, which is the original number, so the answer is correct."),
])

# ───────────── Unit 5: Ratio and Proportion ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "If 3 : 4 = 9 : x, then x is:", "اگر ⟨3 : 4 = 9 : x⟩ ہو تو ⟨x⟩ ہے:",
 ["12", "10", "16", "6"], ["⟨12⟩", "⟨10⟩", "⟨16⟩", "⟨6⟩"], "Cross-multiply: 3x = 36, so x = 12."),
("5.1", "easy", "The ratio 15 : 25 in its simplest form is:", "نسبت ⟨15 : 25⟩ کی سادہ ترین صورت ہے:",
 ["3 : 5", "5 : 3", "15 : 25", "1 : 2"], ["⟨3 : 5⟩", "⟨5 : 3⟩", "⟨15 : 25⟩", "⟨1 : 2⟩"], "Divide both by 5: 15:25 = 3:5."),
("5.2", "medium", "In direct proportion, when one quantity increases the other:", "راست تناسب میں جب ایک مقدار بڑھتی ہے تو دوسری:",
 ["increases", "decreases", "stays the same", "becomes zero"], ["بڑھتی ہے", "گھٹتی ہے", "وہی رہتی ہے", "صفر ہو جاتی ہے"], "In direct proportion both quantities increase or decrease together."),
("5.2", "medium", "If 4 workers build a wall in 6 days, in inverse proportion 8 workers take:", "اگر ⟨4⟩ مزدور ایک دیوار ⟨6⟩ دن میں بناتے ہیں تو معکوس تناسب میں ⟨8⟩ مزدور لیں گے:",
 ["3 days", "12 days", "6 days", "2 days"], ["⟨3 دن⟩", "⟨12 دن⟩", "⟨6 دن⟩", "⟨2 دن⟩"], "More workers, less time: 4×6 = 8×t, so t = 24÷8 = 3 days."),
], SHORT=[
("5.1", "easy", "If 5 pens cost 75 rupees, find the cost of 7 pens.", "اگر ⟨5⟩ قلموں کی قیمت ⟨75 روپے⟩ ہو تو ⟨7⟩ قلموں کی قیمت معلوم کیجیے۔",
 "Cost of 1 pen = 75 ÷ 5 = 15 rupees. Cost of 7 pens = 7 × 15 = 105 rupees."),
("5.2", "medium", "Divide 350 rupees between two people in the ratio 3 : 4.", "⟨350 روپے⟩ کو دو افراد میں ⟨3 : 4⟩ کی نسبت سے تقسیم کیجیے۔",
 "Total parts = 3 + 4 = 7. One part = 350 ÷ 7 = 50 rupees. First share = 3 × 50 = 150 rupees; second share = 4 × 50 = 200 rupees (check: 150 + 200 = 350)."),
], LONG=[
("5.2", "medium", "A car travels 150 km on 10 litres of petrol. Using direct proportion, how far will it travel on 16 litres, and how much petrol is needed for 240 km?", "ایک گاڑی ⟨10⟩ لیٹر پٹرول پر ⟨150 km⟩ سفر کرتی ہے۔ راست تناسب سے ⟨16⟩ لیٹر پر یہ کتنا سفر کرے گی، اور ⟨240 km⟩ کے لیے کتنا پٹرول درکار ہوگا؟",
 "First find the distance per litre: 150 km ÷ 10 litres = 15 km per litre. This is a direct proportion (more petrol, more distance). Distance on 16 litres = 16 × 15 = 240 km. Petrol needed for 240 km = 240 ÷ 15 = 16 litres. So the car travels 240 km on 16 litres, and needs 16 litres for 240 km."),
])

# ───────────── Unit 6: Financial Arithmetic ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "If cost price = 400 and selling price = 500, the profit is:", "اگر لاگت ⟨400⟩ اور فروخت ⟨500⟩ ہو تو نفع ہے:",
 ["100", "900", "400", "500"], ["⟨100⟩", "⟨900⟩", "⟨400⟩", "⟨500⟩"], "Profit = SP − CP = 500 − 400 = 100."),
("6.1", "easy", "A discount of 20% on 500 rupees is:", "⟨500 روپے⟩ پر ⟨20%⟩ رعایت ہے:",
 ["100 rupees", "20 rupees", "80 rupees", "400 rupees"], ["⟨100 روپے⟩", "⟨20 روپے⟩", "⟨80 روپے⟩", "⟨400 روپے⟩"], "20% of 500 = 500 × 20/100 = 100 rupees."),
("6.2", "medium", "If CP = 400 and profit = 100, the profit percentage is:", "اگر لاگت ⟨400⟩ اور نفع ⟨100⟩ ہو تو فیصد نفع ہے:",
 ["25%", "20%", "40%", "10%"], ["⟨25%⟩", "⟨20%⟩", "⟨40%⟩", "⟨10%⟩"], "Profit % = (100 ÷ 400) × 100 = 25%."),
("6.2", "medium", "Tax of 5% on a bill of 2000 rupees is:", "⟨2000 روپے⟩ کے بل پر ⟨5%⟩ ٹیکس ہے:",
 ["100 rupees", "50 rupees", "200 rupees", "20 rupees"], ["⟨100 روپے⟩", "⟨50 روپے⟩", "⟨200 روپے⟩", "⟨20 روپے⟩"], "5% of 2000 = 2000 × 5/100 = 100 rupees."),
], SHORT=[
("6.1", "easy", "A shopkeeper buys a toy for 250 rupees and sells it for 325 rupees. Find the profit and profit percentage.", "دکاندار ایک کھلونا ⟨250 روپے⟩ میں خرید کر ⟨325 روپے⟩ میں بیچتا ہے۔ نفع اور فیصد نفع معلوم کیجیے۔",
 "Profit = SP − CP = 325 − 250 = 75 rupees. Profit % = (75 ÷ 250) × 100 = 30%. So the profit is 75 rupees and the profit percentage is 30%."),
("6.2", "medium", "A shirt marked at 1200 rupees is sold at a 15% discount. Find the discount and the sale price.", "⟨1200 روپے⟩ قیمت والی قمیض ⟨15%⟩ رعایت پر بیچی جاتی ہے۔ رعایت اور فروخت قیمت معلوم کیجیے۔",
 "Discount = 15% of 1200 = 1200 × 15/100 = 180 rupees. Sale price = marked price − discount = 1200 − 180 = 1020 rupees."),
], LONG=[
("6.2", "medium", "A mobile phone is bought for 20000 rupees. It is sold at a profit of 12%. Find the profit and the selling price. Then a buyer pays 5% sales tax on the selling price — find the total amount paid.", "ایک موبائل فون ⟨20000 روپے⟩ میں خریدا جاتا ہے۔ اسے ⟨12%⟩ نفع پر بیچا جاتا ہے۔ نفع اور فروخت قیمت معلوم کیجیے۔ پھر خریدار فروخت قیمت پر ⟨5%⟩ سیلز ٹیکس ادا کرتا ہے — کل ادا شدہ رقم معلوم کیجیے۔",
 "Cost price = 20000 rupees. Profit = 12% of 20000 = 20000 × 12/100 = 2400 rupees. Selling price = CP + profit = 20000 + 2400 = 22400 rupees. Sales tax = 5% of 22400 = 22400 × 5/100 = 1120 rupees. Total amount paid by the buyer = selling price + tax = 22400 + 1120 = 23520 rupees. So the profit is 2400 rupees, the selling price is 22400 rupees, and the buyer pays 23520 rupees in all."),
])

# ───────────── Unit 7: Algebraic Expressions ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "In the term 7xy, the coefficient is:", "جملہ ⟨7xy⟩ میں عددی سر ہے:",
 ["7", "x", "y", "xy"], ["⟨7⟩", "⟨x⟩", "⟨y⟩", "⟨xy⟩"], "The number multiplying the variables is the coefficient, which is 7."),
("7.1", "easy", "Like terms among 3x, 5y, 2x, 4 are:", "⟨3x، 5y، 2x، 4⟩ میں ہم جنس اجزا ہیں:",
 ["3x and 2x", "3x and 5y", "5y and 4", "2x and 4"], ["⟨3x⟩ اور ⟨2x⟩", "⟨3x⟩ اور ⟨5y⟩", "⟨5y⟩ اور ⟨4⟩", "⟨2x⟩ اور ⟨4⟩"], "Like terms have the same variable part; 3x and 2x are like terms."),
("7.2", "medium", "The sum of 4a + 3b and 2a − b is:", "⟨4a + 3b⟩ اور ⟨2a − b⟩ کا مجموعہ ہے:",
 ["6a + 2b", "6a + 4b", "2a + 2b", "6ab"], ["⟨6a + 2b⟩", "⟨6a + 4b⟩", "⟨2a + 2b⟩", "⟨6ab⟩"], "Add like terms: (4a+2a)=6a and (3b−b)=2b, giving 6a+2b."),
("7.2", "medium", "The value of 3x + 2 when x = 5 is:", "⟨x = 5⟩ ہونے پر ⟨3x + 2⟩ کی قدر ہے:",
 ["17", "15", "10", "25"], ["⟨17⟩", "⟨15⟩", "⟨10⟩", "⟨25⟩"], "3(5) + 2 = 15 + 2 = 17."),
], SHORT=[
("7.1", "easy", "Simplify: 5x + 3y − 2x + 4y.", "آسان کیجیے: ⟨5x + 3y − 2x + 4y⟩۔",
 "Collect like terms. x-terms: 5x − 2x = 3x. y-terms: 3y + 4y = 7y. So the answer is 3x + 7y."),
("7.2", "medium", "If x = 2 and y = 3, find the value of 2x² + 3y.", "اگر ⟨x = 2⟩ اور ⟨y = 3⟩ ہوں تو ⟨2x² + 3y⟩ کی قدر معلوم کیجیے۔",
 "First x² = 2² = 4, so 2x² = 2 × 4 = 8. Then 3y = 3 × 3 = 9. Adding: 8 + 9 = 17. So the value is 17."),
], LONG=[
("7.2", "medium", "Simplify the expression 3(2x + 1) + 2(x − 4) and then find its value when x = 5.", "عبارت ⟨3(2x + 1) + 2(x − 4)⟩ کو آسان کیجیے اور پھر ⟨x = 5⟩ ہونے پر اس کی قدر معلوم کیجیے۔",
 "First remove the brackets using the distributive property: 3(2x + 1) = 6x + 3, and 2(x − 4) = 2x − 8. Now add them: 6x + 3 + 2x − 8 = (6x + 2x) + (3 − 8) = 8x − 5. This is the simplified expression. Now put x = 5: 8(5) − 5 = 40 − 5 = 35. So the simplified form is 8x − 5 and its value at x = 5 is 35."),
])

# ───────────── Unit 8: Linear Equations ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "The solution of x + 7 = 12 is:", "⟨x + 7 = 12⟩ کا حل ہے:",
 ["x = 5", "x = 19", "x = 7", "x = 12"], ["⟨x = 5⟩", "⟨x = 19⟩", "⟨x = 7⟩", "⟨x = 12⟩"], "x = 12 − 7 = 5."),
("8.1", "easy", "The solution of 4x = 20 is:", "⟨4x = 20⟩ کا حل ہے:",
 ["x = 5", "x = 16", "x = 80", "x = 24"], ["⟨x = 5⟩", "⟨x = 16⟩", "⟨x = 80⟩", "⟨x = 24⟩"], "x = 20 ÷ 4 = 5."),
("8.2", "medium", "The solution of 2x + 5 = 17 is:", "⟨2x + 5 = 17⟩ کا حل ہے:",
 ["x = 6", "x = 11", "x = 12", "x = 8"], ["⟨x = 6⟩", "⟨x = 11⟩", "⟨x = 12⟩", "⟨x = 8⟩"], "2x = 12, so x = 6."),
("8.2", "medium", "The solution of x/3 = 4 is:", "⟨x/3 = 4⟩ کا حل ہے:",
 ["x = 12", "x = 7", "x = 1", "x = 4/3"], ["⟨x = 12⟩", "⟨x = 7⟩", "⟨x = 1⟩", "⟨x = 4/3⟩"], "Multiply both sides by 3: x = 12."),
], SHORT=[
("8.1", "easy", "Solve: 3x − 4 = 11.", "حل کیجیے: ⟨3x − 4 = 11⟩۔",
 "Add 4 to both sides: 3x = 15. Divide by 3: x = 5. Check: 3(5) − 4 = 15 − 4 = 11, correct."),
("8.2", "medium", "The sum of a number and 8 is 20. Find the number by forming an equation.", "ایک عدد اور ⟨8⟩ کا مجموعہ ⟨20⟩ ہے۔ مساوات بنا کر عدد معلوم کیجیے۔",
 "Let the number be x. The equation is x + 8 = 20. Subtract 8 from both sides: x = 12. So the number is 12."),
], LONG=[
("8.2", "medium", "Solve the equation 5x − 3 = 2x + 9, showing each step, and check your answer.", "مساوات ⟨5x − 3 = 2x + 9⟩ ہر قدم دکھاتے ہوئے حل کیجیے اور جواب کی تصدیق کیجیے۔",
 "Start with 5x − 3 = 2x + 9. Subtract 2x from both sides to bring the x-terms together: 5x − 2x − 3 = 9, which gives 3x − 3 = 9. Add 3 to both sides: 3x = 12. Divide both sides by 3: x = 4. Check by putting x = 4 into both sides: left side = 5(4) − 3 = 20 − 3 = 17; right side = 2(4) + 9 = 8 + 9 = 17. Both sides are equal (17 = 17), so the solution x = 4 is correct."),
])

# ───────────── Unit 9: Distance, Time and Speed ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "Speed is calculated as:", "رفتار کا حساب کیسے لگایا جاتا ہے؟",
 ["distance ÷ time", "time ÷ distance", "distance × time", "distance + time"], ["فاصلہ ÷ وقت", "وقت ÷ فاصلہ", "فاصلہ × وقت", "فاصلہ + وقت"], "Speed = distance ÷ time."),
("9.1", "easy", "A car covers 120 km in 2 hours. Its speed is:", "ایک گاڑی ⟨2⟩ گھنٹوں میں ⟨120 km⟩ طے کرتی ہے۔ اس کی رفتار ہے:",
 ["60 km/h", "240 km/h", "122 km/h", "118 km/h"], ["⟨60 km/h⟩", "⟨240 km/h⟩", "⟨122 km/h⟩", "⟨118 km/h⟩"], "Speed = 120 ÷ 2 = 60 km/h."),
("9.2", "medium", "At 50 km/h, the distance covered in 3 hours is:", "⟨50 km/h⟩ پر ⟨3⟩ گھنٹوں میں طے شدہ فاصلہ ہے:",
 ["150 km", "53 km", "47 km", "16.6 km"], ["⟨150 km⟩", "⟨53 km⟩", "⟨47 km⟩", "⟨16.6 km⟩"], "Distance = speed × time = 50 × 3 = 150 km."),
("9.2", "medium", "To cover 180 km at 60 km/h, the time taken is:", "⟨60 km/h⟩ پر ⟨180 km⟩ طے کرنے میں لگنے والا وقت ہے:",
 ["3 hours", "2 hours", "120 hours", "240 hours"], ["⟨3 گھنٹے⟩", "⟨2 گھنٹے⟩", "⟨120 گھنٹے⟩", "⟨240 گھنٹے⟩"], "Time = distance ÷ speed = 180 ÷ 60 = 3 hours."),
], SHORT=[
("9.1", "easy", "A train travels 240 km in 4 hours. Find its speed.", "ایک ٹرین ⟨4⟩ گھنٹوں میں ⟨240 km⟩ سفر کرتی ہے۔ اس کی رفتار معلوم کیجیے۔",
 "Speed = distance ÷ time = 240 km ÷ 4 h = 60 km/h. So the train's speed is 60 kilometres per hour."),
("9.2", "medium", "A cyclist rides at 15 km/h. How far does he go in 2.5 hours?", "ایک سائیکل سوار ⟨15 km/h⟩ کی رفتار سے چلتا ہے۔ وہ ⟨2.5⟩ گھنٹوں میں کتنا فاصلہ طے کرے گا؟",
 "Distance = speed × time = 15 km/h × 2.5 h = 37.5 km. So the cyclist travels 37.5 kilometres."),
], LONG=[
("9.2", "medium", "A bus travels 90 km in 1.5 hours and then 120 km in the next 2 hours. Find the speed in each part and the average speed for the whole journey.", "ایک بس ⟨1.5⟩ گھنٹوں میں ⟨90 km⟩ اور پھر اگلے ⟨2⟩ گھنٹوں میں ⟨120 km⟩ سفر کرتی ہے۔ ہر حصے کی رفتار اور پورے سفر کی اوسط رفتار معلوم کیجیے۔",
 "Speed in the first part = distance ÷ time = 90 ÷ 1.5 = 60 km/h. Speed in the second part = 120 ÷ 2 = 60 km/h. For the average speed of the whole journey, add the total distance and the total time: total distance = 90 + 120 = 210 km; total time = 1.5 + 2 = 3.5 hours. Average speed = total distance ÷ total time = 210 ÷ 3.5 = 60 km/h. So both parts and the whole journey have a speed of 60 km/h."),
])

# ───────────── Unit 10: Angles and Polygons ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "Two angles whose sum is 90° are called:", "دو زاویے جن کا مجموعہ ⟨90°⟩ ہو کہلاتے ہیں:",
 ["complementary", "supplementary", "vertical", "reflex"], ["متممہ (کمپلیمنٹری)", "متتمہ (سپلیمنٹری)", "راسی", "منعکسہ"], "Two angles that add up to 90° are complementary angles."),
("10.1", "easy", "Two angles whose sum is 180° are called:", "دو زاویے جن کا مجموعہ ⟨180°⟩ ہو کہلاتے ہیں:",
 ["supplementary", "complementary", "acute", "right"], ["متتمہ (سپلیمنٹری)", "متممہ", "حادہ", "قائمہ"], "Two angles that add up to 180° are supplementary angles."),
("10.2", "medium", "The sum of the interior angles of a quadrilateral is:", "چار ضلعی کے اندرونی زاویوں کا مجموعہ ہے:",
 ["360°", "180°", "90°", "540°"], ["⟨360°⟩", "⟨180°⟩", "⟨90°⟩", "⟨540°⟩"], "A quadrilateral's interior angles add up to 360°."),
("10.2", "medium", "A polygon with five sides is called a:", "پانچ اضلاع والی کثیر الاضلاع شکل کہلاتی ہے:",
 ["pentagon", "hexagon", "triangle", "quadrilateral"], ["مخمس (پینٹاگون)", "مسدس", "مثلث", "چار ضلعی"], "A five-sided polygon is a pentagon."),
], SHORT=[
("10.1", "easy", "Find the complement and the supplement of a 40° angle.", "⟨40°⟩ زاویے کا متممہ اور متتمہ معلوم کیجیے۔",
 "The complement adds up to 90°: 90° − 40° = 50°. The supplement adds up to 180°: 180° − 40° = 140°. So the complement is 50° and the supplement is 140°."),
("10.2", "medium", "Three angles of a quadrilateral are 90°, 85° and 95°. Find the fourth angle.", "چار ضلعی کے تین زاویے ⟨90°، 85°، 95°⟩ ہیں۔ چوتھا زاویہ معلوم کیجیے۔",
 "The interior angles of a quadrilateral add up to 360°. Sum of the three given angles = 90° + 85° + 95° = 270°. Fourth angle = 360° − 270° = 90°."),
], LONG=[
("10.2", "medium", "State the formula for the sum of interior angles of a polygon with n sides, and use it to find the sum for a pentagon and a hexagon.", "⟨n⟩ اضلاع والی کثیر الاضلاع شکل کے اندرونی زاویوں کے مجموعے کا کلیہ بیان کیجیے، اور اس سے مخمس اور مسدس کے لیے مجموعہ معلوم کیجیے۔",
 "The sum of the interior angles of a polygon with n sides is given by the formula (n − 2) × 180°. For a pentagon, n = 5, so the sum = (5 − 2) × 180° = 3 × 180° = 540°. For a hexagon, n = 6, so the sum = (6 − 2) × 180° = 4 × 180° = 720°. So a pentagon's interior angles add up to 540° and a hexagon's to 720°."),
])

# ───────────── Unit 11: Perimeter and Area ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "The area of a triangle with base 10 cm and height 6 cm is:", "⟨10 cm⟩ قاعدہ اور ⟨6 cm⟩ اونچائی والے مثلث کا رقبہ ہے:",
 ["30 cm²", "60 cm²", "16 cm²", "32 cm²"], ["⟨30 cm²⟩", "⟨60 cm²⟩", "⟨16 cm²⟩", "⟨32 cm²⟩"], "Area of a triangle = ½ × base × height = ½ × 10 × 6 = 30 cm²."),
("11.1", "easy", "The area of a square of side 8 cm is:", "⟨8 cm⟩ ضلع والے مربع کا رقبہ ہے:",
 ["64 cm²", "32 cm²", "16 cm²", "24 cm²"], ["⟨64 cm²⟩", "⟨32 cm²⟩", "⟨16 cm²⟩", "⟨24 cm²⟩"], "Area of a square = side² = 8² = 64 cm²."),
("11.2", "medium", "The area of a parallelogram with base 12 cm and height 5 cm is:", "⟨12 cm⟩ قاعدہ اور ⟨5 cm⟩ اونچائی والے متوازی الاضلاع کا رقبہ ہے:",
 ["60 cm²", "17 cm²", "34 cm²", "120 cm²"], ["⟨60 cm²⟩", "⟨17 cm²⟩", "⟨34 cm²⟩", "⟨120 cm²⟩"], "Area of a parallelogram = base × height = 12 × 5 = 60 cm²."),
("11.2", "medium", "The circumference of a circle of radius 7 cm (π = 22/7) is:", "⟨7 cm⟩ نصف قطر والے دائرے کا محیط ⟨(π = 22/7)⟩ ہے:",
 ["44 cm", "22 cm", "154 cm", "14 cm"], ["⟨44 cm⟩", "⟨22 cm⟩", "⟨154 cm⟩", "⟨14 cm⟩"], "Circumference = 2πr = 2 × 22/7 × 7 = 44 cm."),
], SHORT=[
("11.1", "easy", "Find the area of a rectangle 12 cm long and 7 cm wide.", "⟨12 cm⟩ لمبے اور ⟨7 cm⟩ چوڑے مستطیل کا رقبہ معلوم کیجیے۔",
 "Area of a rectangle = length × width = 12 × 7 = 84 cm². So the area is 84 square centimetres."),
("11.2", "medium", "Find the area of a circle of radius 7 cm (use π = 22/7).", "⟨7 cm⟩ نصف قطر والے دائرے کا رقبہ معلوم کیجیے ⟨(π = 22/7)⟩۔",
 "Area of a circle = π × r² = (22/7) × 7 × 7 = 22 × 7 = 154 cm². So the area is 154 square centimetres."),
], LONG=[
("11.2", "medium", "A rectangular park is 40 m long and 25 m wide. Find its area and perimeter. A path of area 200 m² is built inside it; find the remaining grassy area.", "ایک مستطیل پارک ⟨40 m⟩ لمبا اور ⟨25 m⟩ چوڑا ہے۔ اس کا رقبہ اور محیط معلوم کیجیے۔ اس کے اندر ⟨200 m²⟩ رقبے کا راستہ بنایا جاتا ہے؛ باقی گھاس والا رقبہ معلوم کیجیے۔",
 "Area of the park = length × width = 40 × 25 = 1000 m². Perimeter = 2 × (length + width) = 2 × (40 + 25) = 2 × 65 = 130 m. The path takes up 200 m², so the remaining grassy area = total area − path area = 1000 − 200 = 800 m². So the park's area is 1000 m², its perimeter is 130 m, and the grassy area left is 800 m²."),
])

# ───────────── Unit 12: Surface Area and Volume ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "The volume of a cube of edge 4 cm is:", "⟨4 cm⟩ کنارے والے مکعب کا حجم ہے:",
 ["64 cm³", "16 cm³", "12 cm³", "48 cm³"], ["⟨64 cm³⟩", "⟨16 cm³⟩", "⟨12 cm³⟩", "⟨48 cm³⟩"], "Volume of a cube = edge³ = 4³ = 64 cm³."),
("12.1", "easy", "The volume of a cuboid is found by:", "مکعب نما کا حجم کس طرح معلوم کیا جاتا ہے؟",
 ["length × width × height", "length + width + height", "2(l + w)", "length × width"], ["لمبائی × چوڑائی × اونچائی", "لمبائی + چوڑائی + اونچائی", "⟨2(l + w)⟩", "لمبائی × چوڑائی"], "Volume of a cuboid = length × width × height."),
("12.2", "medium", "The volume of a cuboid 5 cm × 4 cm × 2 cm is:", "⟨5 cm × 4 cm × 2 cm⟩ مکعب نما کا حجم ہے:",
 ["40 cm³", "11 cm³", "22 cm³", "20 cm³"], ["⟨40 cm³⟩", "⟨11 cm³⟩", "⟨22 cm³⟩", "⟨20 cm³⟩"], "Volume = 5 × 4 × 2 = 40 cm³."),
("12.2", "medium", "The surface area of a cube of edge 3 cm is:", "⟨3 cm⟩ کنارے والے مکعب کی سطحی رقبہ ہے:",
 ["54 cm²", "27 cm²", "9 cm²", "18 cm²"], ["⟨54 cm²⟩", "⟨27 cm²⟩", "⟨9 cm²⟩", "⟨18 cm²⟩"], "Surface area of a cube = 6 × edge² = 6 × 9 = 54 cm²."),
], SHORT=[
("12.1", "easy", "Find the volume of a cuboid with length 6 cm, width 3 cm and height 4 cm.", "⟨6 cm⟩ لمبائی، ⟨3 cm⟩ چوڑائی اور ⟨4 cm⟩ اونچائی والے مکعب نما کا حجم معلوم کیجیے۔",
 "Volume of a cuboid = length × width × height = 6 × 3 × 4 = 72 cm³. So the volume is 72 cubic centimetres."),
("12.2", "medium", "Find the total surface area of a cube of edge 5 cm.", "⟨5 cm⟩ کنارے والے مکعب کی کل سطحی رقبہ معلوم کیجیے۔",
 "A cube has 6 equal square faces. Surface area = 6 × edge² = 6 × (5 × 5) = 6 × 25 = 150 cm². So the total surface area is 150 square centimetres."),
], LONG=[
("12.2", "medium", "A water tank is a cuboid 2 m long, 1.5 m wide and 1 m high. Find its volume in cubic metres and the number of litres of water it can hold (1 m³ = 1000 litres).", "ایک پانی کی ٹنکی مکعب نما ہے جو ⟨2 m⟩ لمبی، ⟨1.5 m⟩ چوڑی اور ⟨1 m⟩ اونچی ہے۔ اس کا حجم مکعب میٹر میں اور یہ کتنے لیٹر پانی رکھ سکتی ہے معلوم کیجیے ⟨(1 m³ = 1000 لیٹر)⟩۔",
 "Volume of the tank = length × width × height = 2 × 1.5 × 1 = 3 m³. Since 1 cubic metre holds 1000 litres, the tank can hold 3 × 1000 = 3000 litres of water. So the volume is 3 m³ and the tank holds 3000 litres."),
])

# ───────────── Unit 13: Data Handling ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "The most frequently occurring value in a set of data is the:", "کسی ڈیٹا میں سب سے زیادہ بار آنے والی قدر کہلاتی ہے:",
 ["mode", "mean", "median", "range"], ["مِنوال (موڈ)", "اوسط (مین)", "میانہ (میڈین)", "رینج"], "The mode is the value that occurs most often."),
("13.1", "easy", "The mean of 5, 10 and 15 is:", "⟨5، 10، 15⟩ کا اوسط ہے:",
 ["10", "30", "15", "5"], ["⟨10⟩", "⟨30⟩", "⟨15⟩", "⟨5⟩"], "Mean = (5+10+15) ÷ 3 = 30 ÷ 3 = 10."),
("13.2", "medium", "The median of 3, 7, 9, 11, 15 is:", "⟨3، 7، 9، 11، 15⟩ کا میانہ ہے:",
 ["9", "7", "11", "15"], ["⟨9⟩", "⟨7⟩", "⟨11⟩", "⟨15⟩"], "For an odd, ordered list the median is the middle value, which is 9."),
("13.2", "medium", "The probability of getting a head when a fair coin is tossed is:", "ایک منصفانہ سکہ اچھالنے پر چِت آنے کا امکان ہے:",
 ["1/2", "1", "0", "1/4"], ["⟨1/2⟩", "⟨1⟩", "⟨0⟩", "⟨1/4⟩"], "A coin has 2 equally likely outcomes, so P(head) = 1/2."),
], SHORT=[
("13.1", "easy", "Find the mean and mode of 4, 6, 6, 8, 6, 10.", "⟨4، 6، 6، 8، 6، 10⟩ کا اوسط اور مِنوال معلوم کیجیے۔",
 "Mean = (4 + 6 + 6 + 8 + 6 + 10) ÷ 6 = 40 ÷ 6 ≈ 6.67. The mode is the value that appears most often, which is 6 (it appears three times). So the mean is about 6.67 and the mode is 6."),
("13.2", "medium", "A die is rolled once. What is the probability of getting an even number?", "ایک پانسہ ایک بار پھینکا جاتا ہے۔ جفت عدد آنے کا امکان کیا ہے؟",
 "A die has 6 faces: 1, 2, 3, 4, 5, 6. The even numbers are 2, 4 and 6 — that is 3 favourable outcomes. Probability = favourable ÷ total = 3 ÷ 6 = 1/2."),
], LONG=[
("13.1", "medium", "The marks of 7 students are 12, 15, 15, 18, 20, 15 and 10. Find the mean, the mode and the range of the marks.", "⟨7⟩ طلبہ کے نمبر ⟨12، 15، 15، 18، 20، 15، 10⟩ ہیں۔ نمبروں کا اوسط، مِنوال اور رینج معلوم کیجیے۔",
 "To find the mean, add all the marks and divide by how many there are. Sum = 12 + 15 + 15 + 18 + 20 + 15 + 10 = 105. There are 7 students, so mean = 105 ÷ 7 = 15. The mode is the mark that appears most often; 15 appears three times, so the mode = 15. The range is the difference between the highest and lowest marks = 20 − 10 = 10. So the mean is 15, the mode is 15 and the range is 10."),
])
