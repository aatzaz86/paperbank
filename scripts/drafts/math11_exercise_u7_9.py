# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, units 7-9 (Exercises 7.1-7.4, 8.1-8.4, 9.1-9.2).
See math11_exercise_helpers.py. Unit 8 is removed from the 2027 syllabus (ALP 2026-27), so every unit 8 item is rem
(automatic); ALP also removes Ex 7.2 Q6, Q9, Q11, Ex 7.3 Q9-Q11 and Ex 7.4 Q4-Q6, Q17, Q18.
Left out: Ex 8.4 Q5(iv) "(31)⁴ + (29)⁶ is divisible by 30": false as printed (31⁴ + 29⁶ ≡ 1 + 1 = 2 mod 30) and the
intended exponent cannot be told for sure.
Misprints fixed (noted in the answers): Ex 7.4 Q3(ii) prints ⁿ⁻¹Cᵣ₋₁ : ⁿCᵣ : ⁿCᵣ = 1 : 3 : 7 (impossible); read as
ⁿ⁻¹Cᵣ₋₁ : ⁿCᵣ : ⁿ⁺¹Cᵣ₊₁ = 1 : 3 : 7 (gives n = 6, r = 2; ⁵C₁ : ⁶C₂ : ⁷C₃ = 5 : 15 : 35). Ex 7.4 Q5 "product or r
consecutive intergers" -> "product of r consecutive integers". Ex 8.1 Q1(iii) prints the right side n/4 (n + 1)²,
false for n = 1 (LHS 2, RHS 1); the true sum is n/2 (n + 1)², used. Ex 8.1 Q3 prints Σₖ₌₁ⁿ rᵏ = (rⁿ⁺¹ − 1)/(r − 1),
true only from k = 0; written Σₖ₌₀ⁿ with r ≠ 1. Ex 8.1 Q9 prints A(n) = P(1 + r) (exponent dropped); written P(1 + r)ⁿ.
Ex 8.1 Q12 "correctness of year formula" -> "your formula". Ex 8.4 Q1(iii) read as the fifth root ⁵√252 (the small
index looks like 5; 252 = 243 + 9 = 3⁵(1 + 1/27) suits the binomial method). Ex 7.4 Q2(i) read as ³ⁿC₂ : ⁿC₂ = 15 : 1.
Readings with a choice (stated in the answer): Ex 7.2 Q9 (5-digit numbers > 35000 = 408; with the 720 six-digit
numbers, 1128), Ex 7.3 Q8 (committees treated as distinct), Q10 (officers only), Q11 (the two tables distinct),
Ex 7.4 Q20(i) (order within each teacher's three songs), Ex 8.1 Q10 (total savings rise by Rs. 500 a month),
Ex 8.4 Q12 (four years of growth after year 1).
Sections: Ex 7.3 circular-permutation questions (Q5, Q6, Q9-Q14) -> 7.2, as the site's bank files round-table
questions under 7.2; the rest of Ex 7.3 -> 7.3. Ex 8.1 -> 8.1; Ex 8.2-8.4 -> 8.2. Ex 9.1 -> 9.1, Ex 9.2 -> 9.2.
Duplicates (D): Ex 7.2 Q8, Ex 7.4 Q4(i), Ex 7.4 Q11, Ex 9.1 Q4(i) (same polynomial x³ − 7x + 6 to factorize; the
bank says "using the factor theorem"). Not marked: Ex 9.1 Q7 (bank has the cubic 4x³ + 2x² + kx + 13, the book the
quartic 4x⁴ + 2x³ + kx² + 13); Ex 7.2 Q5 (bank uses 3 flags at a time).
Every answer was worked and checked with sympy / brute force, then compared with the book's answer key (p. 303-304; the key has no Ex 8.1 block).
Ex 7.3 Q11: the key gives 8! × 4! = 967680 (tables not swapped); the draft keeps 2 × 8! × 4! and gives the key's value too.
Book-key error: 7.3 Q13: book gives 60, correct (8 − 1)!/2 = 2520.
Book-key error: 7.3 Q14: book gives 60, correct (10 − 1)!/2 = 181440.
Book-key error: 8.2 Q6(i): book gives 15309/8, correct −15309/8.
Book-key error: 8.2 Q7: book gives the coefficient as 15309/8 (no minus), correct −(15309/8)x⁵."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_P = "2 + (2 + 5) + (2 + 5 + 8) + ⋯ + n/2 (3n + 1) = n/2 (n + 1)²"

ITEMS = [
 # ---- Unit 7: Permutations and Combinations
 # Exercise 7.1 (p. 126)
 S(7, "7.1", 1, "i", 126, "7.1", "Evaluate 10!/(0! 8!).", "0! = 1, so 10!/8! = 10 × 9 = 90."),
 S(7, "7.1", 1, "ii", 126, "7.1", "Evaluate 12!/(3!(12 − 3)!).", "12!/(3! 9!) = (12 × 11 × 10)/6 = 220."),
 S(7, "7.1", 1, "iii", 126, "7.1", "Evaluate 1440/(3! 4!) + 2400/(5! 2!).", "3! 4! = 6 × 24 = 144 and 5! 2! = 120 × 2 = 240, so 1440/144 + 2400/240 = 10 + 10 = 20."),
 S(7, "7.1", 1, "iv", 126, "7.1", "Evaluate (n + 2)!/(n + 1)!.", "(n + 2)! = (n + 2)(n + 1)!, so (n + 2)!/(n + 1)! = n + 2."),
 S(7, "7.1", 2, "i", 126, "7.1", "Write n³ − n in the factorial form.", "n³ − n = (n + 1)n(n − 1) = (n + 1)!/(n − 2)!."),
 S(7, "7.1", 2, "ii", 126, "7.1", "Write n(n − 1)(n − 2) ⋯ (n − r + 1) in the factorial form.", "Multiply and divide by (n − r)!: n(n − 1) ⋯ (n − r + 1) = n!/(n − r)!."),
 S(7, "7.1", 3, "", 126, "7.1", "Find n, if (n + 4)! = 3024 · n!.", "(n + 4)!/n! = (n + 4)(n + 3)(n + 2)(n + 1) = 3024 = 9 × 8 × 7 × 6, so n + 4 = 9, n = 5."),
 S(7, "7.1", 4, "", 126, "7.1", "If 1/7! + 1/8! = x/9!, find x.", "Multiply by 9!: 9!/7! + 9!/8! = x ⇒ 72 + 9 = x ⇒ x = 81."),
 L(7, "7.1", 5, "", 126, "7.1", "Prove that: (2n + 1)!/n! = [1 · 3 · 5 ⋯ (2n − 1)(2n + 1)]2ⁿ.",
   "(2n + 1)! = [1 · 3 · 5 ⋯ (2n + 1)] × [2 · 4 · 6 ⋯ 2n] (odd factors × even factors). "
   "2 · 4 · 6 ⋯ 2n = 2ⁿ(1 · 2 · 3 ⋯ n) = 2ⁿ n!. So (2n + 1)! = [1 · 3 · 5 ⋯ (2n − 1)(2n + 1)] 2ⁿ n!, and dividing by n!: "
   "(2n + 1)!/n! = [1 · 3 · 5 ⋯ (2n − 1)(2n + 1)]2ⁿ.", kind="descriptive"),
 S(7, "7.1", 6, "", 126, "7.1", "Express as a single fraction: (n + 2)!/(r + 2)! + (n + 1)!/(r + 1)!.",
   "(n + 2)!/(r + 2)! + (r + 2)(n + 1)!/(r + 2)! = (n + 1)![(n + 2) + (r + 2)]/(r + 2)! = (n + 1)!(n + r + 4)/(r + 2)!.", diff="medium"),
 S(7, "7.1", 7, "", 126, "7.1", "There are four distinct colored balls and four boxes of same colors as those of the balls. Determine the number of possible ways the balls, one each in a box, can be placed such that a ball does not go to a box of its own colour?",
   "Derangements of 4: 4![1 − 1/1! + 1/2! − 1/3! + 1/4!] = 24 − 24 + 12 − 4 + 1 = 9 ways (e.g. listing: 3 choices for ball 1's box, then 3 ways each = 9).", diff="medium"),
 # Exercise 7.2 (p. 129)
 S(7, "7.2", 1, "i", 129, "7.2", "Evaluate ¹⁰P₅.", "¹⁰P₅ = 10!/5! = 10 × 9 × 8 × 7 × 6 = 30240."),
 S(7, "7.2", 1, "ii", 129, "7.2", "Evaluate ⁵P₂.", "⁵P₂ = 5 × 4 = 20."),
 S(7, "7.2", 1, "iii", 129, "7.2", "Evaluate ⁷P₇.", "⁷P₇ = 7!/0! = 5040."),
 S(7, "7.2", 1, "iv", 129, "7.2", "Evaluate ¹⁰P₃.", "¹⁰P₃ = 10 × 9 × 8 = 720."),
 S(7, "7.2", 2, "i", 129, "7.2", "Find the value of n when ⁿP₃ = 504.", "n(n − 1)(n − 2) = 504 = 9 × 8 × 7, so n = 9."),
 S(7, "7.2", 2, "ii", 129, "7.2", "Find the value of n when ¹⁵Pₙ = 15 · 14 · 13 · 12 · 11.", "¹⁵Pₙ is the product of n factors starting at 15; here there are 5 factors, so n = 5."),
 S(7, "7.2", 2, "iii", 129, "7.2", "Find the value of n when ⁿP₅ : ⁿ⁻²P₂ = 540 : 1.",
   "ⁿP₅/ⁿ⁻²P₂ = n(n − 1)(n − 2)(n − 3)(n − 4)/[(n − 2)(n − 3)] = n(n − 1)(n − 4) = 540 = 10 × 9 × 6, so n = 10.", diff="medium"),
 L(7, "7.2", 3, "i", 129, "7.2", "Prove from the first principle that: ⁿPᵣ = n · ⁿ⁻¹Pᵣ₋₁.",
   "ⁿPᵣ counts arrangements of r things out of n in r places. The first place can be filled in n ways; after that, the remaining r − 1 places "
   "are filled from the remaining n − 1 things in ⁿ⁻¹Pᵣ₋₁ ways. By the fundamental principle of counting ⁿPᵣ = n · ⁿ⁻¹Pᵣ₋₁. "
   "(Check: n · (n − 1)!/((n − 1) − (r − 1))! = n!/(n − r)! = ⁿPᵣ.)", kind="descriptive"),
 L(7, "7.2", 3, "ii", 129, "7.2", "Prove from the first principle that: ⁿPᵣ = ⁿ⁻¹Pᵣ + r · ⁿ⁻¹Pᵣ₋₁.",
   "Fix one particular object A among the n. Arrangements of r objects that do not contain A: ⁿ⁻¹Pᵣ. Arrangements that contain A: A can take any "
   "one of the r places, and the other r − 1 places are filled from the other n − 1 objects in ⁿ⁻¹Pᵣ₋₁ ways, giving r · ⁿ⁻¹Pᵣ₋₁. "
   "Every arrangement is of exactly one kind, so ⁿPᵣ = ⁿ⁻¹Pᵣ + r · ⁿ⁻¹Pᵣ₋₁. "
   "(Check: (n − 1)!/(n − 1 − r)! + r(n − 1)!/(n − r)! = (n − 1)![(n − r) + r]/(n − r)! = n!/(n − r)!.)", kind="descriptive"),
 S(7, "7.2", 4, "i", 129, "7.2", "How many words can be formed from the letters of the word PYTHON using all letters when no letter is to be repeated?", "6 different letters: ⁶P₆ = 6! = 720 words."),
 S(7, "7.2", 4, "ii", 129, "7.2", "How many words can be formed from the letters of the word NETWORK using all letters when no letter is to be repeated?", "7 different letters: ⁷P₇ = 7! = 5040 words."),
 S(7, "7.2", 4, "iii", 129, "7.2", "How many words can be formed from the letters of the word COMPUTER using all letters when no letter is to be repeated?", "8 different letters: ⁸P₈ = 8! = 40320 words."),
 S(7, "7.2", 5, "", 129, "7.2", "How many signals can be given by 6 flags of different colours, using 2 flags at a time?", "⁶P₂ = 6 × 5 = 30 signals."),
 S(7, "7.2", 6, "", 129, "7.2", "How many signals can be given by 5 flags of different colours, when any number of flags are used at a time.",
   "⁵P₁ + ⁵P₂ + ⁵P₃ + ⁵P₄ + ⁵P₅ = 5 + 20 + 60 + 120 + 120 = 325 signals.", diff="medium"),
 S(7, "7.2", 7, "", 129, "7.2", "How many 4 digit numbers can be formed, with distinct digits, with each digit odd?", "Odd digits 1, 3, 5, 7, 9: ⁵P₄ = 5 × 4 × 3 × 2 = 120 numbers."),
 D(7, "7.2", 8, "", "7.2", "How many numbers between 100 and 1000 can be formed using the digits 0, 1, 2, 3, 4, 5 without repetition? How many of them are divisible by 5?"),
 L(7, "7.2", 9, "", 129, "7.2", "Find the numbers greater than 35000 that can be formed from the digits 1, 2, 3, 4, 5, 6, without repeating any digit.",
   "Five-digit numbers: first digit 4, 5 or 6: 3 × ⁵P₄ = 3 × 120 = 360; first digit 3 and second digit 5 or 6: 2 × ⁴P₃ = 2 × 24 = 48 "
   "(35000 itself cannot be formed). So 360 + 48 = 408 five-digit numbers. Every six-digit number (6! = 720) is also greater than 35000, "
   "so counting those too gives 408 + 720 = 1128 numbers."),
 S(7, "7.2", 10, "i", 129, "7.2", "Find the number of 5-digit numbers that can be formed from the digits 1, 2, 4, 6, 8 (when no digit is repeated), but the digits 2 and 8 are next to each other.",
   "Treat 28 as one block: 4 units arranged in 4! = 24 ways, the block in 2! ways: 24 × 2 = 48."),
 S(7, "7.2", 10, "ii", 129, "7.2", "Find the number of 5-digit numbers that can be formed from the digits 1, 2, 4, 6, 8 (when no digit is repeated), but the digits 2 and 8 are not next to each other.",
   "All numbers 5! = 120; with 2 and 8 together 48; so 120 − 48 = 72."),
 L(7, "7.2", 11, "", 129, "7.2", "How many 6-digit numbers can be formed, without repeating any digit from the digits 0, 1, 2, 3, 4, 5? In how many of them will 0 be at the tens place?",
   "All arrangements 6! = 720; those starting with 0: 5! = 120; so 720 − 120 = 600 six-digit numbers. "
   "0 at the tens place: the other 5 digits fill the remaining 5 places in 5! = 120 ways (0 is then never first), so 120 numbers."),
 S(7, "7.2", 12, "", 129, "7.2", "How many 5-digit multiples of 5 can be formed from the digits 2, 3, 5, 7, 9, when no digit is repeated.", "The units digit must be 5; the other 4 digits fill 4 places in 4! = 24 ways: 24 numbers."),
 S(7, "7.2", 13, "", 129, "7.2", "In how many ways can 8 different books including 2 on English be arranged on a shelf in such a way that the English books are never together?",
   "All 8! = 40320; English books together: 7! × 2! = 10080; so 40320 − 10080 = 30240 ways.", diff="medium"),
 S(7, "7.2", 14, "", 129, "7.2", "Find the number of arrangements of 3 different books on English and 5 different books on Urdu for placing them on a shelf such that the books on the same subject are together.",
   "The two subject blocks: 2! ways; English books inside: 3!; Urdu inside: 5!. Total 2 × 6 × 120 = 1440.", diff="medium"),
 S(7, "7.2", 15, "", 129, "7.2", "In how many ways can 5 boys and 4 girls be seated on a bench so that the girls and the boys occupy alternate seats?",
   "9 seats: B G B G B G B G B is the only pattern. Boys 5! = 120, girls 4! = 24: 120 × 24 = 2880 ways."),
 # Exercise 7.3 (pp. 132-133)
 S(7, "7.3", 1, "i", 132, "7.3", "How many arrangements of the letters of the word PAKISTAN, taken all together can be made?", "8 letters with A twice: 8!/2! = 20160."),
 S(7, "7.3", 1, "ii", 132, "7.3", "How many arrangements of the letters of the word CURRICULUM, taken all together can be made?", "10 letters: C 2, U 3, R 2, I, L, M: 10!/(2! 3! 2!) = 151200."),
 S(7, "7.3", 1, "iii", 132, "7.3", "How many arrangements of the letters of the word PROBABILITY, taken all together can be made?", "11 letters with B twice and I twice: 11!/(2! 2!) = 9979200."),
 S(7, "7.3", 2, "", 132, "7.3", "How many permutations of the letters of the word \"BANANA\" can be made, if B must be the first letter in each arrangement?", "Fix B first; arrange A, N, A, N, A: 5!/(3! 2!) = 10."),
 S(7, "7.3", 3, "", 132, "7.3", "How many arrangements of the letters of the word TRIGONOMETRY can be made, if each arrangement begins with T and ends with Y?",
   "12 letters (T 2, R 2, O 2). Fix T first and Y last; the other 10 letters R, I, G, O, N, O, M, E, T, R have R twice and O twice: 10!/(2! 2!) = 907200.", diff="medium"),
 S(7, "7.3", 4, "", 132, "7.3", "Abdullah has a collection of 9 marbles consisting of 4 identical red marbles, 3 identical blue marbles and 2 identical green marbles. If he wants to arrange all of them is a straight row, how many distinct arrangements are possible?",
   "9!/(4! 3! 2!) = 362880/288 = 1260."),
 S(7, "7.3", 5, "a", 132, "7.2", "In how many different ways can 8 persons sit around a round table?", "(8 − 1)! = 7! = 5040."),
 S(7, "7.3", 5, "b", 132, "7.2", "In how many different ways can 7 persons sit around a round table?", "(7 − 1)! = 6! = 720."),
 S(7, "7.3", 5, "c", 132, "7.2", "In how many different ways can 6 persons sit around a round table?", "(6 − 1)! = 5! = 120."),
 S(7, "7.3", 6, "", 132, "7.2", "In how many ways can 5 couples sit around a round table if no two women are sitting together?",
   "Seat the 5 men round the table: 4! = 24; the 5 women go into the 5 gaps between men: 5! = 120. Total 24 × 120 = 2880.", diff="medium"),
 S(7, "7.3", 7, "", 132, "7.3", "How many 6-digit numbers can be formed from the digits 7, 7, 8, 8, 9, 9?", "6!/(2! 2! 2!) = 720/8 = 90."),
 S(7, "7.3", 8, "", 132, "7.3", "15 members of a club form 4 committees of 3, 5, 4 and 3 members so that no member is a member of more than one committee. Find the number of committees.",
   "15!/(3! 5! 4! 3!) = 12612600 (committees taken as distinct; if the two 3-member committees are not told apart, divide by 2!: 6306300).", diff="medium"),
 S(7, "7.3", 9, "", 132, "7.2", "The D.C.Os of 11 districts meet to discuss the law-and-order situation in their districts. In how many ways can they be seated at a round table, when two particular D.C.Os insist on sitting together?",
   "Take the two as one unit: 10 units round the table (10 − 1)! = 9!; the two can swap: 2!. Total 2 × 9! = 725760.", diff="medium"),
 S(7, "7.3", 10, "", 132, "7.2", "The Governor of the Punjab calls a meeting of 14 officers. In how many ways can they be seated at a round table?",
   "14 officers round a table: (14 − 1)! = 13! = 6227020800 ways. (If the Governor also sits, 15 persons: 14!.)"),
 S(7, "7.3", 11, "", 132, "7.2", "Fatima invites 14 people for a dinner. There are 9 males and 5 females who are seated at two different tables. Guests of one sex sit at one round table and the guests of the other sex sit at the second table. Find the number of ways in which all guests can be seated.",
   "Males round one table: 8!; females round the other: 4!; the two different tables can be given to the two groups in 2 ways. Total 2 × 8! × 4! = 1935360. (If each table is already set for one sex, as the book's key takes it: 8! × 4! = 967680.)", diff="medium"),
 S(7, "7.3", 12, "", 133, "7.2", "Find the number of ways in which 5 men and 5 women can be seated at a round table in such a way that no two persons of the same sex sit together.",
   "Men round the table: 4! = 24; women in the 5 gaps: 5! = 120. Total 2880.", diff="medium"),
 S(7, "7.3", 13, "", 133, "7.2", "In how many ways can 8 keys be arranged in a circular key ring?", "A ring can be turned over, so clockwise and anticlockwise are the same: (8 − 1)!/2 = 5040/2 = 2520."),
 S(7, "7.3", 14, "", 133, "7.2", "How many necklaces can be made from 10 beads of different colours?", "(10 − 1)!/2 = 362880/2 = 181440."),
 # Exercise 7.4 (pp. 138-139)
 S(7, "7.4", 1, "i", 138, "7.4", "Evaluate ⁵⁰C₅₀.", "ⁿCₙ = 1, so ⁵⁰C₅₀ = 1."),
 S(7, "7.4", 1, "ii", 138, "7.4", "Evaluate ¹⁰⁰⁰C₀.", "ⁿC₀ = n!/(0! n!) = 1."),
 S(7, "7.4", 1, "iii", 138, "7.4", "Evaluate ¹⁰C₇.", "¹⁰C₇ = ¹⁰C₃ = (10 × 9 × 8)/6 = 120."),
 S(7, "7.4", 1, "iv", 138, "7.4", "Evaluate ²⁰C₁₇.", "²⁰C₁₇ = ²⁰C₃ = (20 × 19 × 18)/6 = 1140."),
 S(7, "7.4", 2, "i", 138, "7.4", "If ³ⁿC₂ : ⁿC₂ = 15 : 1, find n.",
   "[3n(3n − 1)/2]/[n(n − 1)/2] = 3(3n − 1)/(n − 1) = 15 ⇒ 9n − 3 = 15n − 15 ⇒ n = 2. (Check: ⁶C₂ : ²C₂ = 15 : 1.)", diff="medium"),
 S(7, "7.4", 2, "ii", 138, "7.4", "If ⁿPᵣ = 120 and ⁿCᵣ = 20, find r.", "ⁿPᵣ = r! · ⁿCᵣ ⇒ r! = 120/20 = 6 ⇒ r = 3."),
 S(7, "7.4", 3, "i", 138, "7.4", "Find the values of n and r, when ⁿCᵣ = 56, ⁿPᵣ = 336.",
   "r! = 336/56 = 6 ⇒ r = 3; ⁿP₃ = n(n − 1)(n − 2) = 336 = 8 × 7 × 6 ⇒ n = 8."),
 L(7, "7.4", 3, "ii", 138, "7.4", "Find the values of n and r, when ⁿ⁻¹Cᵣ₋₁ : ⁿCᵣ : ⁿ⁺¹Cᵣ₊₁ = 1 : 3 : 7.",
   "(The book prints the last term as ⁿCᵣ, which cannot be; read as ⁿ⁺¹Cᵣ₊₁.) ⁿCᵣ = (n/r)·ⁿ⁻¹Cᵣ₋₁, so n/r = 3 ⇒ n = 3r. "
   "ⁿ⁺¹Cᵣ₊₁ = ((n + 1)/(r + 1))·ⁿCᵣ, so (n + 1)/(r + 1) = 7/3 ⇒ 3n + 3 = 7r + 7 ⇒ 9r + 3 = 7r + 7 ⇒ r = 2, n = 6. "
   "Check: ⁵C₁ : ⁶C₂ : ⁷C₃ = 5 : 15 : 35 = 1 : 3 : 7."),
 D(7, "7.4", 4, "i", "7.4", "Prove that ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ."),
 S(7, "7.4", 4, "ii", 138, "7.4", "Prove that r · ⁿCᵣ = (n − r + 1) ⁿCᵣ₋₁.",
   "r · ⁿCᵣ = r · n!/(r!(n − r)!) = n!/((r − 1)!(n − r)!). (n − r + 1) ⁿCᵣ₋₁ = (n − r + 1) · n!/((r − 1)!(n − r + 1)!) = n!/((r − 1)!(n − r)!). "
   "Both sides are equal.", diff="medium"),
 L(7, "7.4", 5, "", 138, "7.4", "Prove that product of r consecutive integers is divisible by r!.",
   "(The book prints \"product or r consecutive intergers\".) Let the r consecutive positive integers be (n + 1)(n + 2) ⋯ (n + r). "
   "This product = (n + r)!/n! = r! · (n + r)!/(r! n!) = r! · ⁿ⁺ʳCᵣ. Since ⁿ⁺ʳCᵣ is the number of ways of choosing r objects out of n + r, "
   "it is a whole number, so the product is divisible by r!. (If the integers include 0 the product is 0; if all are negative, the product is "
   "± a product of r consecutive positive integers, so the result still holds.)", kind="descriptive"),
 S(7, "7.4", 6, "", 138, "7.4", "In how many ways can five subjects be selected out of eight subjects to select a course programme?", "⁸C₅ = ⁸C₃ = 56 ways."),
 S(7, "7.4", 7, "", 138, "7.4", "Find the number of possible arrangements of vowel letters from the English alphabet?", "5 vowels a, e, i, o, u: ⁵P₅ = 5! = 120 arrangements."),
 S(7, "7.4", 8, "", 138, "7.4", "In how many ways 3 dishes of Desi foods and 2 dishes of Chinese foods be selected from 6 dishes of desi foods and 8 dishes of Chinese foods?", "⁶C₃ × ⁸C₂ = 20 × 28 = 560 ways."),
 S(7, "7.4", 9, "", 138, "7.4", "From a standard deck of 52 playing cards, there are 26 black cards and 26 red cards. How many different ways can eight cards be selected if 3 are black and the remaining 5 are red?",
   "²⁶C₃ × ²⁶C₅ = 2600 × 65780 = 171028000 ways."),
 S(7, "7.4", 10, "i", 138, "7.4", "A bag contains 8 red balls and 7 green balls. Find the total number of possible ways in which five balls are selected with 3 red and 2 green.", "⁸C₃ × ⁷C₂ = 56 × 21 = 1176."),
 S(7, "7.4", 10, "ii", 138, "7.4", "A bag contains 8 red balls and 7 green balls. Find the total number of possible ways in which five balls are selected with 1 red and 4 green.", "⁸C₁ × ⁷C₄ = 8 × 35 = 280."),
 S(7, "7.4", 10, "iii", 138, "7.4", "A bag contains 8 red balls and 7 green balls. Find the total number of possible ways in which five balls are selected with 4 red and 1 green.", "⁸C₄ × ⁷C₁ = 70 × 7 = 490."),
 S(7, "7.4", 10, "iv", 138, "7.4", "A bag contains 8 red balls and 7 green balls. Find the total number of possible ways in which five balls are selected so that all are red balls.", "All five red: ⁸C₅ = 56."),
 D(7, "7.4", 11, "", "7.4", "How many diagonals and triangles can be formed by joining the vertices of a polygon having 15 sides?"),
 S(7, "7.4", 12, "", 138, "7.4", "Find the number of sides of a polygon if the number of its diagonals is 104.",
   "ⁿC₂ − n = n(n − 3)/2 = 104 ⇒ n² − 3n − 208 = 0 ⇒ (n − 16)(n + 13) = 0 ⇒ n = 16 sides."),
 S(7, "7.4", 13, "", 138, "7.4", "How many triangles can be formed by joining 15 points, 6 of which lie on the same straight line?", "¹⁵C₃ − ⁶C₃ = 455 − 20 = 435 triangles."),
 S(7, "7.4", 14, "", 138, "7.4", "The members of a club are 10 boys and 8 girls. In how many ways can a committee of 6 boys and 3 girls be formed?", "¹⁰C₆ × ⁸C₃ = 210 × 56 = 11760."),
 S(7, "7.4", 15, "", 138, "7.4", "How many committees of 7 members can be chosen from a group of 10 persons when each committee must include 2 particular persons?", "The 2 are in; choose 5 more from the other 8: ⁸C₅ = 56."),
 S(7, "7.4", 16, "", 138, "7.4", "In how many ways can a cricket team of 11 players be selected out of 17 players? How many of them will include a particular player?",
   "¹⁷C₁₁ = ¹⁷C₆ = 12376 teams. Including a particular player: choose 10 more from 16: ¹⁶C₁₀ = 8008.", diff="medium"),
 S(7, "7.4", 17, "i", 139, "7.4", "There are 6 men and 8 women members of a club. How many committees of seven can be formed with 3 women?", "3 women and 4 men: ⁸C₃ × ⁶C₄ = 56 × 15 = 840."),
 L(7, "7.4", 17, "ii", 139, "7.4", "There are 6 men and 8 women members of a club. How many committees of seven can be formed with at most 3 women?",
   "0 women needs 7 men (only 6): 0. 1 woman: ⁸C₁ × ⁶C₆ = 8. 2 women: ⁸C₂ × ⁶C₅ = 28 × 6 = 168. 3 women: ⁸C₃ × ⁶C₄ = 840. Total 8 + 168 + 840 = 1016."),
 L(7, "7.4", 17, "iii", 139, "7.4", "There are 6 men and 8 women members of a club. How many committees of seven can be formed with at least 5 women?",
   "5 women: ⁸C₅ × ⁶C₂ = 56 × 15 = 840. 6 women: ⁸C₆ × ⁶C₁ = 28 × 6 = 168. 7 women: ⁸C₇ = 8. Total 840 + 168 + 8 = 1016."),
 L(7, "7.4", 18, "", 139, "7.4", "There are three sections in a question paper; each section has 3 questions. A student has to solve all 5 questions, choosing at least one question from each section. In how many ways can the student make his choice?",
   "Possible splits: (3, 1, 1) in 3 arrangements: 3 × ³C₃ × ³C₁ × ³C₁ = 3 × 9 = 27; (2, 2, 1) in 3 arrangements: 3 × ³C₂ × ³C₂ × ³C₁ = 3 × 27 = 81. "
   "Total 27 + 81 = 108. (Check: ⁹C₅ − 3 × ⁶C₅ = 126 − 18 = 108.)"),
 S(7, "7.4", 19, "a", 139, "7.4", "Consider a cryptographic system that generates an 8-character password. Each character in the password can be either a lowercase letter (a − f) or a digit (0 − 5). How many passwords can be generated if each password must contain exactly 5 lowercase letters and 3 digits with repetition allowed?",
   "Places for the 3 digits: ⁸C₃ = 56; letters 6⁵, digits 6³. Total 56 × 6⁸ = 56 × 1679616 = 94058496.", diff="medium"),
 S(7, "7.4", 19, "b", 139, "7.4", "Consider a cryptographic system that generates an 8-character password. Each character in the password can be either a lowercase letter (a − f) or a digit (0 − 5). How many passwords can be generated if each password must contain exactly 5 lowercase letters and 3 digits without repetition?",
   "Places for the digits: ⁸C₃ = 56; letters in order ⁶P₅ = 720; digits ⁶P₃ = 120. Total 56 × 720 × 120 = 4838400.", diff="medium"),
 S(7, "7.4", 20, "i", 139, "7.4", "On Defense Day, Teacher I compiles a list of 10 distinct national songs, while Teacher II prepares a separate list of 10 different national songs (with no overlap between the two lists). The principal needs to select 3 songs from Teacher I's list, and 3 songs from Teacher II's list. Determine the number of possible selection methods when the order/sequence of the selected songs is important.",
   "¹⁰P₃ × ¹⁰P₃ = 720 × 720 = 518400 (order kept within each teacher's three songs).", diff="medium"),
 S(7, "7.4", 20, "ii", 139, "7.4", "On Defense Day, Teacher I compiles a list of 10 distinct national songs, while Teacher II prepares a separate list of 10 different national songs (with no overlap between the two lists). The principal needs to select 3 songs from Teacher I's list, and 3 songs from Teacher II's list. Determine the number of possible selection methods when the order/sequence of the selected songs is not important.",
   "¹⁰C₃ × ¹⁰C₃ = 120 × 120 = 14400."),

 # ---- Unit 8: Mathematical Induction and Binomial Theorem (not in ALP 2027)
 # Exercise 8.1 (pp. 149-150)
 L(8, "8.1", 1, "i", 149, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: log xⁿ = n log x, where x is positive.",
   "n = 1: log x¹ = 1 · log x, true. Assume log xᵏ = k log x. Then log xᵏ⁺¹ = log(xᵏ · x) = log xᵏ + log x = k log x + log x = (k + 1) log x. "
   "True for k + 1, so true for every positive integer n.", kind="descriptive"),
 L(8, "8.1", 1, "ii", 149, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: 2 + 5 + 8 + ⋯ + (3n − 1) = n/2 (3n + 1).",
   "n = 1: LHS 2, RHS (1/2)(4) = 2. Assume 2 + 5 + ⋯ + (3k − 1) = k(3k + 1)/2. Add the next term 3(k + 1) − 1 = 3k + 2: "
   "k(3k + 1)/2 + 3k + 2 = (3k² + 7k + 4)/2 = (k + 1)(3k + 4)/2 = (k + 1)/2 [3(k + 1) + 1]. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "iii", 149, "8.1", f"Use mathematical induction to prove the following formula for every positive integer n: {_P}.",
   "(The book prints the right side as n/4 (n + 1)², which fails at n = 1; the true sum is n/2 (n + 1)².) The kth term is 2 + 5 + ⋯ + (3k − 1) = k(3k + 1)/2. "
   "n = 1: LHS 2, RHS (1/2)(4) = 2. Assume the sum to k terms is k(k + 1)²/2. Add (k + 1)(3k + 4)/2: "
   "[k(k + 1)² + (k + 1)(3k + 4)]/2 = (k + 1)(k² + 4k + 4)/2 = (k + 1)(k + 2)²/2. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "iv", 149, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: 2 + 6 + 18 + ⋯ + 2 × 3ⁿ⁻¹ = 3ⁿ − 1.",
   "n = 1: 2 = 3 − 1. Assume 2 + 6 + ⋯ + 2 × 3ᵏ⁻¹ = 3ᵏ − 1. Add 2 × 3ᵏ: 3ᵏ − 1 + 2 × 3ᵏ = 3 × 3ᵏ − 1 = 3ᵏ⁺¹ − 1. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "v", 149, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: 1 × 3 + 2 × 5 + 3 × 7 + ⋯ + n × (2n + 1) = n(n + 1)(4n + 5)/6.",
   "n = 1: LHS 3, RHS 1 × 2 × 9/6 = 3. Assume the sum to k terms is k(k + 1)(4k + 5)/6. Add (k + 1)(2k + 3): "
   "(k + 1)[k(4k + 5) + 6(2k + 3)]/6 = (k + 1)(4k² + 17k + 18)/6 = (k + 1)(k + 2)(4k + 9)/6 = (k + 1)(k + 2)(4(k + 1) + 5)/6. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "vi", 149, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: 1/(1 × 2) + 1/(2 × 3) + 1/(3 × 4) + ⋯ + 1/(n(n + 1)) = 1 − 1/(n + 1).",
   "n = 1: 1/2 = 1 − 1/2. Assume the sum to k terms is 1 − 1/(k + 1). Add 1/((k + 1)(k + 2)): 1 − 1/(k + 1) + 1/((k + 1)(k + 2)) = 1 − (k + 2 − 1)/((k + 1)(k + 2)) "
   "= 1 − 1/(k + 2). True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "vii", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: r + r² + r³ + ⋯ + rⁿ = r(1 − rⁿ)/(1 − r), (r ≠ 1).",
   "n = 1: r(1 − r)/(1 − r) = r. Assume r + ⋯ + rᵏ = r(1 − rᵏ)/(1 − r). Add rᵏ⁺¹: [r − rᵏ⁺¹ + rᵏ⁺¹ − rᵏ⁺²]/(1 − r) = r(1 − rᵏ⁺¹)/(1 − r). True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "viii", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: a + (a + d) + (a + 2d) + ⋯ + [a + (n − 1)d] = n/2 [2a + (n − 1)d].",
   "n = 1: (1/2)(2a) = a. Assume the sum to k terms is k/2 [2a + (k − 1)d]. Add a + kd: [2ak + k(k − 1)d + 2a + 2kd]/2 = [2a(k + 1) + kd(k + 1)]/2 "
   "= (k + 1)/2 [2a + kd]. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "ix", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: aₙ = a₁ + (n − 1)d when a₁, a₁ + d, a₁ + 2d, … form an A.P.",
   "n = 1: a₁ = a₁ + 0. Assume aₖ = a₁ + (k − 1)d. In an A.P. each term is the previous one plus d, so aₖ₊₁ = aₖ + d = a₁ + kd = a₁ + ((k + 1) − 1)d. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "x", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: aₙ = a₁rⁿ⁻¹ when a₁, a₁r, a₁r², … form a G.P.",
   "n = 1: a₁ = a₁r⁰. Assume aₖ = a₁rᵏ⁻¹. In a G.P. each term is the previous one times r, so aₖ₊₁ = aₖ r = a₁rᵏ. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "xi", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: ³C₃ + ⁴C₃ + ⁵C₃ + ⋯ + ⁿ⁺²C₃ = ⁿ⁺³C₄.",
   "n = 1: ³C₃ = 1 = ⁴C₄. Assume ³C₃ + ⋯ + ᵏ⁺²C₃ = ᵏ⁺³C₄. Add ᵏ⁺³C₃: ᵏ⁺³C₄ + ᵏ⁺³C₃ = ᵏ⁺⁴C₄ (Pascal's rule ᵐCᵣ + ᵐCᵣ₋₁ = ᵐ⁺¹Cᵣ). True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 1, "xii", 150, "8.1", "Use mathematical induction to prove the following formula for every positive integer n: The sum of first n odd natural numbers is n².",
   "To prove 1 + 3 + 5 + ⋯ + (2n − 1) = n². n = 1: 1 = 1². Assume 1 + 3 + ⋯ + (2k − 1) = k². Add 2k + 1: k² + 2k + 1 = (k + 1)². True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 2, "i", 150, "8.1", "Prove by mathematical induction that for all positive integral values of n, n² + n is divisible by 2.",
   "n = 1: 2, divisible by 2. Assume k² + k = 2m. Then (k + 1)² + (k + 1) = k² + k + 2k + 2 = 2m + 2(k + 1) = 2(m + k + 1), divisible by 2. Hence true for all n.", kind="descriptive"),
 L(8, "8.1", 2, "ii", 150, "8.1", "Prove by mathematical induction that for all positive integral values of n, 5ⁿ − 2ⁿ is divisible by 3.",
   "n = 1: 5 − 2 = 3. Assume 5ᵏ − 2ᵏ = 3m. Then 5ᵏ⁺¹ − 2ᵏ⁺¹ = 5 · 5ᵏ − 2 · 2ᵏ = 5(5ᵏ − 2ᵏ) + 3 · 2ᵏ = 15m + 3 · 2ᵏ = 3(5m + 2ᵏ), divisible by 3. Hence true for all n.", kind="descriptive"),
 L(8, "8.1", 2, "iii", 150, "8.1", "Prove by mathematical induction that for all positive integral values of n, 8 × 10ⁿ − 2 is divisible by 6.",
   "n = 1: 80 − 2 = 78 = 6 × 13. Assume 8 × 10ᵏ − 2 = 6m. Then 8 × 10ᵏ⁺¹ − 2 = 10(8 × 10ᵏ − 2) + 18 = 60m + 18 = 6(10m + 3), divisible by 6. Hence true for all n.", kind="descriptive"),
 L(8, "8.1", 3, "", 150, "8.1", "Prove that Σₖ₌₀ⁿ rᵏ = (rⁿ⁺¹ − 1)/(r − 1) (r ≠ 1), whenever n is a positive integer.",
   "(The book prints the lower limit k = 1; the formula holds from k = 0.) n = 1: 1 + r = (r² − 1)/(r − 1). Assume 1 + r + ⋯ + rᵐ = (rᵐ⁺¹ − 1)/(r − 1). "
   "Add rᵐ⁺¹: (rᵐ⁺¹ − 1 + rᵐ⁺² − rᵐ⁺¹)/(r − 1) = (rᵐ⁺² − 1)/(r − 1). True for m + 1, hence for all positive integers n.", kind="descriptive"),
 L(8, "8.1", 4, "", 150, "8.1", "Prove by mathematical induction that x − y is a factor of xⁿ − yⁿ for all positive integral values of n, (x ≠ y).",
   "n = 1: x − y is a factor of x − y. Assume xᵏ − yᵏ = (x − y)Q. Then xᵏ⁺¹ − yᵏ⁺¹ = x · xᵏ − y · yᵏ = x(xᵏ − yᵏ) + yᵏ(x − y) = (x − y)(xQ + yᵏ). "
   "So x − y is a factor for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 5, "", 150, "8.1", "Prove by mathematical induction that n! > 2ⁿ − 1 for integral values of n ≥ 4.",
   "n = 4: 24 > 15. Assume k! > 2ᵏ − 1 for some k ≥ 4. Then (k + 1)! = (k + 1)k! > (k + 1)(2ᵏ − 1) ≥ 2(2ᵏ − 1) = 2ᵏ⁺¹ − 2, and (k + 1)(2ᵏ − 1) − (2ᵏ⁺¹ − 1) = (k − 1)2ᵏ − k > 0 "
   "for k ≥ 4, so (k + 1)! > 2ᵏ⁺¹ − 1. True for k + 1, hence for all n ≥ 4.", kind="descriptive"),
 L(8, "8.1", 6, "", 150, "8.1", "Prove by mathematical induction that 4ⁿ > 3ⁿ + 2ⁿ⁻¹ for integral values of n ≥ 2.",
   "n = 2: 16 > 9 + 2 = 11. Assume 4ᵏ > 3ᵏ + 2ᵏ⁻¹ (k ≥ 2). Then 4ᵏ⁺¹ = 4 · 4ᵏ > 4 · 3ᵏ + 4 · 2ᵏ⁻¹ = 3ᵏ⁺¹ + 2ᵏ + (3ᵏ + 2ᵏ) > 3ᵏ⁺¹ + 2ᵏ. "
   "True for k + 1, hence for all n ≥ 2.", kind="descriptive"),
 L(8, "8.1", 7, "", 150, "8.1", "Prove by mathematical induction that 1 + nx ≤ (1 + x)ⁿ for n ≥ 2 and x > −1.",
   "n = 2: (1 + x)² = 1 + 2x + x² ≥ 1 + 2x. Assume (1 + x)ᵏ ≥ 1 + kx. Since 1 + x > 0, multiply: (1 + x)ᵏ⁺¹ ≥ (1 + kx)(1 + x) = 1 + (k + 1)x + kx² ≥ 1 + (k + 1)x. "
   "True for k + 1, hence for all n ≥ 2.", kind="descriptive"),
 L(8, "8.1", 8, "", 150, "8.1", "Aliza invests Rs. 1,000,000 in a business that promises a 6% return compounded annually. Prove by mathematical induction that the amount of money after n years is 1,000,000(1.06)ⁿ.",
   "Let Aₙ be the amount after n years; each year it is multiplied by 1.06. n = 1: A₁ = 1,000,000 + 6% = 1,000,000(1.06). Assume Aₖ = 1,000,000(1.06)ᵏ. "
   "Then Aₖ₊₁ = 1.06 Aₖ = 1,000,000(1.06)ᵏ⁺¹. True for k + 1, hence for all n.", kind="descriptive"),
 L(8, "8.1", 9, "", 150, "8.1", "A bank offers an investment with an annual interest rate r. If P rupees are invested, the amount after n years is given by: A(n) = P(1 + r)ⁿ. Prove by induction that this formula holds for all n ≥ 0.",
   "(The book prints P(1 + r), dropping the exponent.) Each year the amount is multiplied by (1 + r): A(n + 1) = A(n)(1 + r). n = 0: A(0) = P = P(1 + r)⁰. "
   "Assume A(k) = P(1 + r)ᵏ. Then A(k + 1) = P(1 + r)ᵏ(1 + r) = P(1 + r)ᵏ⁺¹. True for k + 1, hence for all n ≥ 0.", kind="descriptive"),
 L(8, "8.1", 10, "", 150, "8.1", "Sikander saves Rs. 500 in the first month and increases his savings by Rs. 500 every subsequent month. Using mathematical induction, determine whether his total savings will reach at least Rs. 12,000 after 24 months.",
   "Taking the total savings to rise by Rs. 500 each month: claim S(n) = 500n. n = 1: S(1) = 500. Assume S(k) = 500k; then S(k + 1) = S(k) + 500 = 500(k + 1). "
   "So S(n) = 500n for all n, and S(24) = 500 × 24 = Rs. 12,000: yes, the total reaches Rs. 12,000 after 24 months (exactly). "
   "(If instead he saves Rs. 500k in month k, the total 250n(n + 1) gives Rs. 150,000, also at least Rs. 12,000.)", kind="descriptive"),
 L(8, "8.1", 11, "", 150, "8.1", "Prove by mathematical induction that if Ali takes a loan of Rs. 2,000,000 and pay Rs. 50,000 at the end of each year, the remaining balance after n years is Rₙ = 2,000,000 − 50,000n.",
   "n = 1: R₁ = 2,000,000 − 50,000 = 1,950,000. Assume Rₖ = 2,000,000 − 50,000k. After one more payment Rₖ₊₁ = Rₖ − 50,000 = 2,000,000 − 50,000(k + 1). "
   "True for k + 1, hence for all n (while the balance is positive, n ≤ 40).", kind="descriptive"),
 L(8, "8.1", 12, "", 150, "8.1", "If Salman start savings with Rs. 5,000 and saves an additional Rs. 1,000 at the end of every month, derive a formula S(n) for his total savings after n months. Prove the correctness of your formula using mathematical induction.",
   "(The book prints \"year formula\".) S(0) = 5000 and S(n) = S(n − 1) + 1000, so S(n) = 5000 + 1000n. Proof: n = 1: S(1) = 5000 + 1000 = 6000. "
   "Assume S(k) = 5000 + 1000k; then S(k + 1) = S(k) + 1000 = 5000 + 1000(k + 1). True for k + 1, hence for all n.", kind="descriptive"),
 # Exercise 8.2 (pp. 157-158)
 L(8, "8.2", 1, "i", 157, "8.2", "Using binomial theorem, expand (x/2 − 2/x²)⁶.",
   "Tᵣ₊₁ = ⁶Cᵣ (x/2)⁶⁻ʳ(−2/x²)ʳ. (x/2 − 2/x²)⁶ = x⁶/64 − 6(x⁵/32)(2/x²) + 15(x⁴/16)(4/x⁴) − 20(x³/8)(8/x⁶) + 15(x²/4)(16/x⁸) − 6(x/2)(32/x¹⁰) + 64/x¹² "
   "= x⁶/64 − 3x³/8 + 15/4 − 20/x³ + 60/x⁶ − 96/x⁹ + 64/x¹²."),
 L(8, "8.2", 1, "ii", 157, "8.2", "Using binomial theorem, expand (2a − x/a)⁷.",
   "Tᵣ₊₁ = ⁷Cᵣ (2a)⁷⁻ʳ(−x/a)ʳ. (2a − x/a)⁷ = 128a⁷ − 448a⁵x + 672a³x² − 560ax³ + 280x⁴/a − 84x⁵/a³ + 14x⁶/a⁵ − x⁷/a⁷."),
 L(8, "8.2", 1, "iii", 157, "8.2", "Using binomial theorem, expand (√(a/x) − √(x/a))⁶.",
   "Let u = √(a/x), v = √(x/a), uv = 1. (u − v)⁶ = u⁶ − 6u⁵v + 15u⁴v² − 20u³v³ + 15u²v⁴ − 6uv⁵ + v⁶ "
   "= a³/x³ − 6a²/x² + 15a/x − 20 + 15x/a − 6x²/a² + x³/a³."),
 S(8, "8.2", 2, "i", 157, "8.2", "Calculate (0.97)³ by means of binomial theorem.", "(1 − 0.03)³ = 1 − 3(0.03) + 3(0.03)² − (0.03)³ = 1 − 0.09 + 0.0027 − 0.000027 = 0.912673."),
 S(8, "8.2", 2, "ii", 157, "8.2", "Calculate (2.02)⁴ by means of binomial theorem.", "(2 + 0.02)⁴ = 16 + 4(8)(0.02) + 6(4)(0.0004) + 4(2)(0.000008) + 0.00000016 = 16 + 0.64 + 0.0096 + 0.000064 + 0.00000016 = 16.64966416."),
 S(8, "8.2", 2, "iii", 157, "8.2", "Calculate (9.98)⁴ by means of binomial theorem.", "(10 − 0.02)⁴ = 10000 − 4(1000)(0.02) + 6(100)(0.0004) − 4(10)(0.000008) + 0.00000016 = 10000 − 80 + 0.24 − 0.00032 + 0.00000016 = 9920.23968016."),
 S(8, "8.2", 2, "iv", 157, "8.2", "Calculate (2.1)⁵ by means of binomial theorem.", "(2 + 0.1)⁵ = 32 + 5(16)(0.1) + 10(8)(0.01) + 10(4)(0.001) + 5(2)(0.0001) + 0.00001 = 32 + 8 + 0.8 + 0.04 + 0.001 + 0.00001 = 40.84101."),
 L(8, "8.2", 3, "i", 157, "8.2", "Expand and simplify (a + √2 x)⁴ + (a − √2 x)⁴.",
   "The odd-power terms cancel: 2[a⁴ + ⁴C₂ a²(√2 x)² + (√2 x)⁴] = 2[a⁴ + 6a²(2x²) + 4x⁴] = 2a⁴ + 24a²x² + 8x⁴."),
 L(8, "8.2", 3, "ii", 157, "8.2", "Expand and simplify (2 + √3)⁵ + (2 − √3)⁵.",
   "Odd powers of √3 cancel: 2[2⁵ + ⁵C₂ 2³(√3)² + ⁵C₄ 2(√3)⁴] = 2[32 + 10 × 8 × 3 + 5 × 2 × 9] = 2[32 + 240 + 90] = 724."),
 L(8, "8.2", 4, "i", 157, "8.2", "Expand (2 + x − x²)⁴ in ascending power of x.",
   "Write [2 + (x − x²)]⁴ = 16 + 32(x − x²) + 24(x − x²)² + 8(x − x²)³ + (x − x²)⁴ and collect: "
   "16 + 32x − 8x² − 40x³ + x⁴ + 20x⁵ − 2x⁶ − 4x⁷ + x⁸."),
 L(8, "8.2", 4, "ii", 157, "8.2", "Expand (1 − x + x²)⁴ in ascending power of x.",
   "Write [1 − (x − x²)]⁴ = 1 − 4(x − x²) + 6(x − x²)² − 4(x − x²)³ + (x − x²)⁴ and collect: "
   "1 − 4x + 10x² − 16x³ + 19x⁴ − 16x⁵ + 10x⁶ − 4x⁷ + x⁸."),
 S(8, "8.2", 5, "i", 158, "8.2", "Find the term involving x⁴ in the expansion of (3 − 2x)⁷.", "Tᵣ₊₁ = ⁷Cᵣ 3⁷⁻ʳ(−2x)ʳ; r = 4: T₅ = 35 × 27 × 16x⁴ = 15120x⁴.", diff="medium"),
 S(8, "8.2", 5, "ii", 158, "8.2", "Find the term involving x⁻² in the expansion of (x − 2/x²)¹³.",
   "Tᵣ₊₁ = ¹³Cᵣ x¹³⁻ʳ(−2)ʳx⁻²ʳ = ¹³Cᵣ(−2)ʳx¹³⁻³ʳ; 13 − 3r = −2 ⇒ r = 5: T₆ = 1287 × (−32)x⁻² = −41184x⁻².", diff="medium"),
 S(8, "8.2", 5, "iii", 158, "8.2", "Find the term involving a⁴ in the expansion of (2/x − a)⁹.", "Tᵣ₊₁ = ⁹Cᵣ(2/x)⁹⁻ʳ(−a)ʳ; r = 4: T₅ = 126 × 32/x⁵ × a⁴ = 4032a⁴/x⁵.", diff="medium"),
 S(8, "8.2", 5, "iv", 158, "8.2", "Find the term involving y³ in the expansion of (x − √y)¹¹.", "Tᵣ₊₁ = ¹¹Cᵣ x¹¹⁻ʳ(−√y)ʳ; r = 6: T₇ = 462x⁵y³.", diff="medium"),
 S(8, "8.2", 6, "i", 158, "8.2", "Find the coefficient of x⁵ in the expansion of (x² − 3/(2x))¹⁰.",
   "Tᵣ₊₁ = ¹⁰Cᵣ(x²)¹⁰⁻ʳ(−3/(2x))ʳ has x²⁰⁻³ʳ; 20 − 3r = 5 ⇒ r = 5. Coefficient ¹⁰C₅(−3/2)⁵ = 252 × (−243/32) = −15309/8.", diff="medium"),
 S(8, "8.2", 6, "ii", 158, "8.2", "Find the coefficient of xⁿ in the expansion of (x² − 1/x)²ⁿ.",
   "Tᵣ₊₁ = ²ⁿCᵣ(x²)²ⁿ⁻ʳ(−1/x)ʳ has x⁴ⁿ⁻³ʳ; 4n − 3r = n ⇒ r = n. Coefficient (−1)ⁿ ²ⁿCₙ = (−1)ⁿ(2n)!/(n!)².", diff="medium"),
 S(8, "8.2", 7, "", 158, "8.2", "Find 6th term in the expansion of (x² − 3/(2x))¹⁰.", "T₆ = ¹⁰C₅(x²)⁵(−3/(2x))⁵ = 252 × (−243/32)x¹⁰/x⁵ = −(15309/8)x⁵.", diff="medium"),
 S(8, "8.2", 8, "i", 158, "8.2", "Find the term independent of x in the expansion of (x − 2/x)¹⁰.", "Tᵣ₊₁ = ¹⁰Cᵣ(−2)ʳx¹⁰⁻²ʳ; r = 5: T₆ = 252 × (−32) = −8064.", diff="medium"),
 S(8, "8.2", 8, "ii", 158, "8.2", "Find the term independent of x in the expansion of (√x + 1/(2x²))¹⁰.",
   "Tᵣ₊₁ = ¹⁰Cᵣ x^((10 − r)/2)(1/2)ʳx⁻²ʳ; (10 − r)/2 − 2r = 0 ⇒ r = 2: T₃ = 45 × 1/4 = 45/4.", diff="medium"),
 L(8, "8.2", 8, "iii", 158, "8.2", "Find the term independent of x in the expansion of (1 + x²)³(1 + 1/x²)⁴.",
   "(1 + x²)³ = Σ ³Cᵢ x²ⁱ, (1 + 1/x²)⁴ = Σ ⁴Cⱼ x⁻²ʲ; the constant comes from i = j: ³C₀⁴C₀ + ³C₁⁴C₁ + ³C₂⁴C₂ + ³C₃⁴C₃ = 1 + 12 + 18 + 4 = 35. "
   "(Or: the product is (1 + x²)⁷/x⁸, whose constant is ⁷C₄ = 35.)"),
 S(8, "8.2", 9, "i", 158, "8.2", "Determine the middle term in the expansion of (1/x − x²/2)¹².",
   "n = 12, middle term T₇ (r = 6): ¹²C₆(1/x)⁶(−x²/2)⁶ = 924 x¹²/(64x⁶) = (231/16)x⁶.", diff="medium"),
 L(8, "8.2", 9, "ii", 158, "8.2", "Determine the middle terms in the expansion of ((3/2)x − 1/(3x))¹¹.",
   "n = 11 (odd): two middle terms T₆ and T₇. T₆ = ¹¹C₅(3x/2)⁶(−1/(3x))⁵ = 462 × (729/64)(−1/243)x = −(693/32)x. "
   "T₇ = ¹¹C₆(3x/2)⁵(−1/(3x))⁶ = 462 × (243/32)(1/729)x⁻¹ = 77/(16x)."),
 L(8, "8.2", 9, "iii", 158, "8.2", "Determine the middle terms in the expansion of (2x − 1/(2x))²ᵐ⁺¹.",
   "2m + 1 is odd: middle terms Tₘ₊₁ and Tₘ₊₂. Tₘ₊₁ = ²ᵐ⁺¹Cₘ(2x)ᵐ⁺¹(−1/(2x))ᵐ = (−1)ᵐ ²ᵐ⁺¹Cₘ · 2x. "
   "Tₘ₊₂ = ²ᵐ⁺¹Cₘ₊₁(2x)ᵐ(−1/(2x))ᵐ⁺¹ = (−1)ᵐ⁺¹ ²ᵐ⁺¹Cₘ₊₁/(2x) (with ²ᵐ⁺¹Cₘ = ²ᵐ⁺¹Cₘ₊₁ = (2m + 1)!/(m!(m + 1)!))."),
 L(8, "8.2", 10, "", 158, "8.2", "Show that: ⁿC₁ + ⁿC₂ + ⁿC₃ + ⋯ + ⁿCₙ = 2ⁿ − 1.",
   "(1 + x)ⁿ = ⁿC₀ + ⁿC₁x + ⋯ + ⁿCₙxⁿ. Put x = 1: 2ⁿ = ⁿC₀ + ⁿC₁ + ⋯ + ⁿCₙ = 1 + (ⁿC₁ + ⋯ + ⁿCₙ). Hence ⁿC₁ + ⋯ + ⁿCₙ = 2ⁿ − 1.", kind="descriptive"),
 # Exercise 8.3 (pp. 161-162)
 S(8, "8.3", 1, "i", 161, "8.2", "Expand (1 + x)^(−1/3) upto 4 terms, taking the values of x such that the expansion is valid.",
   "1 + (−1/3)x + (−1/3)(−4/3)x²/2! + (−1/3)(−4/3)(−7/3)x³/3! + ⋯ = 1 − x/3 + 2x²/9 − 14x³/81 + ⋯, valid for |x| < 1.", diff="medium"),
 S(8, "8.3", 1, "ii", 161, "8.2", "Expand (4 − 3x)^(1/2) upto 4 terms, taking the values of x such that the expansion is valid.",
   "2(1 − 3x/4)^(1/2) = 2[1 − 3x/8 − 9x²/128 − 27x³/1024 − ⋯] = 2 − 3x/4 − 9x²/64 − 27x³/512 − ⋯, valid for |3x/4| < 1, i.e. |x| < 4/3.", diff="medium"),
 L(8, "8.3", 1, "iii", 161, "8.2", "Expand (1 − x)⁻¹/(1 + x)² upto 4 terms, taking the values of x such that the expansion is valid.",
   "(1 − x)⁻¹ = 1 + x + x² + x³ + ⋯, (1 + x)⁻² = 1 − 2x + 3x² − 4x³ + ⋯ (|x| < 1). Product: 1 + (1 − 2)x + (1 − 2 + 3)x² + (1 − 2 + 3 − 4)x³ + ⋯ "
   "= 1 − x + 2x² − 2x³ + ⋯, valid for |x| < 1."),
 L(8, "8.3", 1, "iv", 161, "8.2", "Expand √(1 + 2x)/(1 − x) upto 4 terms, taking the values of x such that the expansion is valid.",
   "(1 + 2x)^(1/2) = 1 + x − x²/2 + x³/2 − ⋯ (|x| < 1/2); (1 − x)⁻¹ = 1 + x + x² + x³ + ⋯. Product: 1 + 2x + (1 + 1 − 1/2)x² + (1 + 1 − 1/2 + 1/2)x³ + ⋯ "
   "= 1 + 2x + 3x²/2 + 2x³ + ⋯, valid for |x| < 1/2."),
 L(8, "8.3", 2, "i", 161, "8.2", "Find the coefficient of xⁿ in the expansion of (1 + x²)/(1 + x)².",
   "(1 + x)⁻² = Σ (−1)ᵏ(k + 1)xᵏ. (1 + x²)(1 + x)⁻²: coefficient of xⁿ = (−1)ⁿ(n + 1) + (−1)ⁿ⁻²(n − 1) = (−1)ⁿ(2n) (n ≥ 1; the constant term is 1)."),
 L(8, "8.3", 2, "ii", 161, "8.2", "Find the coefficient of xⁿ in the expansion of (1 + x)²/(1 − x)².",
   "(1 − x)⁻² = Σ (k + 1)xᵏ. (1 + 2x + x²)(1 − x)⁻²: coefficient of xⁿ = (n + 1) + 2n + (n − 1) = 4n (n ≥ 1; the constant term is 1)."),
 S(8, "8.3", 3, "i", 161, "8.2", "If x is so small that its square and higher powers can be neglected, then show that (1 − x)/√(1 + x) ≈ 1 − (3/2)x.",
   "(1 − x)(1 + x)^(−1/2) ≈ (1 − x)(1 − x/2) ≈ 1 − x − x/2 = 1 − 3x/2.", diff="medium"),
 S(8, "8.3", 3, "ii", 161, "8.2", "If x is so small that its square and higher powers can be neglected, then show that √(1 + 2x)/√(1 − x) ≈ 1 + (3/2)x.",
   "(1 + 2x)^(1/2)(1 − x)^(−1/2) ≈ (1 + x)(1 + x/2) ≈ 1 + 3x/2.", diff="medium"),
 L(8, "8.3", 3, "iii", 161, "8.2", "If x is so small that its square and higher powers can be neglected, then show that ((9 + 7x)^(1/2) − (16 + 3x)^(1/4))/(4 + 5x) ≈ 1/4 − (17/384)x.",
   "(9 + 7x)^(1/2) = 3(1 + 7x/9)^(1/2) ≈ 3 + 7x/6; (16 + 3x)^(1/4) = 2(1 + 3x/16)^(1/4) ≈ 2 + 3x/32. Numerator ≈ 1 + (7/6 − 3/32)x = 1 + 103x/96. "
   "(4 + 5x)⁻¹ = (1/4)(1 + 5x/4)⁻¹ ≈ (1/4)(1 − 5x/4). Product ≈ (1/4)[1 + (103/96 − 120/96)x] = 1/4 − 17x/384."),
 S(8, "8.3", 3, "iv", 161, "8.2", "If x is so small that its square and higher powers can be neglected, then show that √(4 + x)/(1 − x)³ ≈ 2 + (25/4)x.",
   "√(4 + x) = 2(1 + x/4)^(1/2) ≈ 2(1 + x/8); (1 − x)⁻³ ≈ 1 + 3x. Product ≈ 2(1 + x/8 + 3x) = 2 + 25x/4.", diff="medium"),
 S(8, "8.3", 4, "i", 161, "8.2", "If x is so small that its cube and higher power can be neglected, show that √(1 − x − 2x²) ≈ 1 − (1/2)x − (9/8)x².",
   "Let u = −x − 2x². (1 + u)^(1/2) ≈ 1 + u/2 − u²/8 = 1 − x/2 − x² − x²/8 = 1 − x/2 − 9x²/8 (u² ≈ x²).", diff="medium"),
 S(8, "8.3", 4, "ii", 161, "8.2", "If x is so small that its cube and higher power can be neglected, show that √((1 + x)/(1 − x)) ≈ 1 + x + (1/2)x².",
   "(1 + x)^(1/2) ≈ 1 + x/2 − x²/8, (1 − x)^(−1/2) ≈ 1 + x/2 + 3x²/8. Product ≈ 1 + x + (−1/8 + 1/4 + 3/8)x² = 1 + x + x²/2.", diff="medium"),
 L(8, "8.3", 5, "", 161, "8.2", "If x is very nearly equal 1, then prove that pxᵖ − qx^q ≈ (p − q)x^(p + q).",
   "Put x = 1 + h, h so small that h² is neglected. LHS = p(1 + h)ᵖ − q(1 + h)^q ≈ p(1 + ph) − q(1 + qh) = (p − q) + (p² − q²)h = (p − q)[1 + (p + q)h]. "
   "RHS = (p − q)(1 + h)^(p + q) ≈ (p − q)[1 + (p + q)h]. Hence pxᵖ − qx^q ≈ (p − q)x^(p + q).", kind="descriptive"),
 S(8, "8.3", 6, "", 161, "8.2", "Identify the following series as binomial expansion and find the sum: 1 − (1/2)(1/4) + (1 · 3/(2! 4))(1/4)² − (1 · 3 · 5/(3! 8))(1/4)³ + ⋯",
   "Compare with (1 + x)ⁿ = 1 + nx + n(n − 1)x²/2! + ⋯: nx = −(1/2)(1/4) and n(n − 1)/2! x² = (3/8)x² give n = −1/2, x = 1/4 (third term (−1/2)(−3/2)(−5/2)/3! = −15/48 checks). "
   "Sum = (1 + 1/4)^(−1/2) = (5/4)^(−1/2) = 2/√5.", diff="medium"),
 S(8, "8.3", 7, "", 161, "8.2", "Use binomial theorem to show that 1 + 1/4 + (1 · 3)/(4 · 8) + (1 · 3 · 5)/(4 · 8 · 12) + ⋯ = √2.",
   "(1 − x)^(−1/2) = 1 + x/2 + (1 · 3)x²/(2 · 4) + (1 · 3 · 5)x³/(2 · 4 · 6) + ⋯. With x = 1/2: 1 + 1/4 + (1 · 3)/(4 · 8) + (1 · 3 · 5)/(4 · 8 · 12) + ⋯ = (1 − 1/2)^(−1/2) = √2.", diff="medium"),
 L(8, "8.3", 8, "", 162, "8.2", "If y = 1/3 + (1 · 3/2!)(1/3)² + (1 · 3 · 5/3!)(1/3)³ + ⋯ prove that y² + 2y − 2 = 0.",
   "1 + y = 1 + (1/2)(2/3) + (1/2)(3/2)/2! (2/3)² + (1/2)(3/2)(5/2)/3! (2/3)³ + ⋯ (the terms match: (1/2)(2/3) = 1/3, (3/8)(4/9) = 1/6 = (3/2)(1/9), …), "
   "which is (1 − x)^(−1/2) with x = 2/3. So 1 + y = (1/3)^(−1/2) = √3 ⇒ (1 + y)² = 3 ⇒ y² + 2y − 2 = 0.", kind="descriptive"),
 L(8, "8.3", 9, "", 162, "8.2", "If 2y = 1/2² + (1 · 3/2!)(1/2⁴) + (1 · 3 · 5/3!)(1/2⁶) + ⋯, prove that 4y² + 4y − 1 = 0.",
   "1 + 2y = 1 + (1/2)(1/2) + (1/2)(3/2)/2! (1/2)² + (1/2)(3/2)(5/2)/3! (1/2)³ + ⋯ (terms 1/4, 3/32, 5/128 match the series), which is (1 − x)^(−1/2) with x = 1/2. "
   "So 1 + 2y = √2 ⇒ 1 + 4y + 4y² = 2 ⇒ 4y² + 4y − 1 = 0.", kind="descriptive"),
 L(8, "8.3", 10, "", 162, "8.2", "Show that the coefficient of xʳ in x/((1 − px)(1 − qx)) is (pʳ − qʳ)/(p − q).",
   "Partial fractions: x/((1 − px)(1 − qx)) = [1/(1 − px) − 1/(1 − qx)]/(p − q) (check: [(1 − qx) − (1 − px)]/(p − q) = x). "
   "= [Σ pʳxʳ − Σ qʳxʳ]/(p − q), so the coefficient of xʳ is (pʳ − qʳ)/(p − q) (|px|, |qx| < 1, p ≠ q).", kind="descriptive"),
 # Exercise 8.4 (pp. 167-168)
 S(8, "8.4", 1, "i", 167, "8.2", "Using binomial theorem find the value of √99 to three places of decimals.",
   "√99 = 10(1 − 0.01)^(1/2) = 10[1 − 0.005 − 0.0000125 − ⋯] ≈ 9.950.", diff="medium"),
 S(8, "8.4", 1, "ii", 167, "8.2", "Using binomial theorem find the value of (1.03)^(1/3) to three places of decimals.",
   "(1 + 0.03)^(1/3) = 1 + 0.01 − (1/9)(0.0009) + ⋯ = 1 + 0.01 − 0.0001 + ⋯ ≈ 1.010.", diff="medium"),
 S(8, "8.4", 1, "iii", 167, "8.2", "Using binomial theorem find the value of 1/⁵√252 to three places of decimals.",
   "252 = 243 + 9 = 3⁵(1 + 1/27). 252^(−1/5) = (1/3)(1 + 1/27)^(−1/5) = (1/3)[1 − 1/135 + (3/25)(1/729) − ⋯] ≈ (1/3)(0.99276) ≈ 0.331.", diff="medium"),
 S(8, "8.4", 1, "iv", 167, "8.2", "Using binomial theorem find the value of √7/√8 to three places of decimals.",
   "√(7/8) = (1 − 1/8)^(1/2) = 1 − 1/16 − 1/512 − 1/8192 − 5/524288 − ⋯ ≈ 1 − 0.0625 − 0.00195 − 0.00012 − 0.00001 ≈ 0.935.", diff="medium"),
 S(8, "8.4", 2, "", 167, "8.2", "Find the remainder when 8¹⁰⁰ is divided by 7.", "8¹⁰⁰ = (7 + 1)¹⁰⁰ = 7(…) + 1 (every term but the last has a factor 7). Remainder 1."),
 S(8, "8.4", 3, "", 167, "8.2", "Find the remainder when 2¹⁰⁰ is divided by 3.", "2¹⁰⁰ = (3 − 1)¹⁰⁰ = 3(…) + (−1)¹⁰⁰ = 3(…) + 1. Remainder 1."),
 L(8, "8.4", 4, "i", 167, "8.2", "Using the binomial theorem, find which number is larger: 19¹⁰ + 20¹⁰ or 21¹⁰.",
   "21¹⁰ − 19¹⁰ = (20 + 1)¹⁰ − (20 − 1)¹⁰ = 2[¹⁰C₁20⁹ + ¹⁰C₃20⁷ + ¹⁰C₅20⁵ + ¹⁰C₇20³ + ¹⁰C₉20] = 20¹⁰ + 2[¹⁰C₃20⁷ + ⋯] > 20¹⁰ "
   "(since 2 × 10 × 20⁹ = 20¹⁰). So 21¹⁰ > 19¹⁰ + 20¹⁰: 21¹⁰ is larger."),
 L(8, "8.4", 4, "ii", 167, "8.2", "Using the binomial theorem, find which number is larger: 29¹⁵ + 30¹⁵ or 31¹⁵.",
   "31¹⁵ − 29¹⁵ = (30 + 1)¹⁵ − (30 − 1)¹⁵ = 2[¹⁵C₁30¹⁴ + ¹⁵C₃30¹² + ⋯ + ¹⁵C₁₅] = 30¹⁵ + 2[¹⁵C₃30¹² + ⋯] > 30¹⁵ "
   "(since 2 × 15 × 30¹⁴ = 30¹⁵). So 31¹⁵ > 29¹⁵ + 30¹⁵: 31¹⁵ is larger."),
 S(8, "8.4", 5, "i", 168, "8.2", "Using the binomial theorem, show that 5⁷ + 7⁵ is divisible by 36.",
   "5⁷ = (6 − 1)⁷ = 36A + ⁷C₁ 6(−1)⁶ + (−1)⁷ = 36A + 42 − 1; 7⁵ = (6 + 1)⁵ = 36B + ⁵C₁ 6 + 1 = 36B + 31. Sum = 36(A + B) + 72 = 36(A + B + 2).", diff="medium"),
 S(8, "8.4", 5, "ii", 168, "8.2", "Using the binomial theorem, show that (17)¹⁵ + (13)⁷ is divisible by 6.",
   "17¹⁵ = (18 − 1)¹⁵ = 6A − 1 and 13⁷ = (12 + 1)⁷ = 6B + 1 (all other terms have factor 18 or 12). Sum = 6(A + B).", diff="medium"),
 S(8, "8.4", 5, "iii", 168, "8.2", "Using the binomial theorem, show that (21)⁹ + (19)¹¹ is divisible by 20.",
   "21⁹ = (20 + 1)⁹ = 20A + 1 and 19¹¹ = (20 − 1)¹¹ = 20B − 1. Sum = 20(A + B).", diff="medium"),
 S(8, "8.4", 5, "v", 168, "8.2", "Using the binomial theorem, show that (101)⁵ + (99)⁷ is divisible by 100.",
   "101⁵ = (100 + 1)⁵ = 100A + 1 and 99⁷ = (100 − 1)⁷ = 100B − 1. Sum = 100(A + B).", diff="medium"),
 S(8, "8.4", 6, "", 168, "8.2", "Using the binomial theorem, find the remainder when 3¹⁰¹ is divided by 8.", "3¹⁰¹ = 3 · 9⁵⁰ = 3(8 + 1)⁵⁰ = 3(8A + 1) = 24A + 3. Remainder 3.", diff="medium"),
 S(8, "8.4", 7, "", 168, "8.2", "Using the binomial theorem, find the last digit of the number (32)³².",
   "32³² = (30 + 2)³² = 10A + 2³², and 2³² = 16⁸ = (10 + 6)⁸ = 10B + 6⁸; every power of 6 ends in 6. Last digit 6.", diff="medium"),
 S(8, "8.4", 8, "", 168, "8.2", "Using the binomial theorem, show that 7ⁿ − 6n leaves remainder 1 when divided by 6 for all positive integers n.",
   "7ⁿ = (1 + 6)ⁿ = 1 + 6n + ⁿC₂6² + ⋯ + 6ⁿ. So 7ⁿ − 6n = 1 + 36(ⁿC₂ + ⁿC₃6 + ⋯) = 6M + 1: remainder 1.", diff="medium"),
 S(8, "8.4", 9, "", 168, "8.2", "By using Binomial Theorem show that for each n ∈ N, 5ⁿ − 1 is divisible by 4.", "5ⁿ − 1 = (1 + 4)ⁿ − 1 = ⁿC₁4 + ⁿC₂4² + ⋯ + 4ⁿ = 4(ⁿC₁ + ⁿC₂4 + ⋯ + 4ⁿ⁻¹), divisible by 4."),
 S(8, "8.4", 10, "", 168, "8.2", "By using Binomial Theorem show that for each n ∈ N, 5ⁿ − 2ⁿ is divisible by 3.",
   "5ⁿ = (2 + 3)ⁿ = 2ⁿ + ⁿC₁2ⁿ⁻¹3 + ⋯ + 3ⁿ, so 5ⁿ − 2ⁿ = 3(ⁿC₁2ⁿ⁻¹ + ⁿC₂2ⁿ⁻²3 + ⋯ + 3ⁿ⁻¹), divisible by 3."),
 L(8, "8.4", 11, "", 168, "8.2", "Show that a² + (a + 2)² + (a + 4)² + 1 is divisible by 12, whenever \"a\" is an odd integer.",
   "a² + (a + 2)² + (a + 4)² + 1 = 3a² + 12a + 21 = 3(a² + 4a + 7). Let a = 2k + 1: a² + 4a + 7 = 4k² + 4k + 1 + 8k + 4 + 7 = 4k² + 12k + 12 = 4(k² + 3k + 3). "
   "So the expression = 12(k² + 3k + 3), divisible by 12.", kind="descriptive"),
 S(8, "8.4", 12, "", 168, "8.2", "A company expects its annual revenue to grow at a fixed rate of 6% per year. The revenue in year 1 is R = Rs. 10,000,000. Estimate the company's revenue after 4 years using the binomial theorem for small growth rates.",
   "After 4 years of growth: 10,000,000(1 + 0.06)⁴; (1.06)⁴ = 1 + 4(0.06) + 6(0.0036) + 4(0.000216) + 0.00001296 = 1.26247696. "
   "Revenue ≈ Rs. 12,624,770 (the first three terms give 1.2616, about Rs. 12,616,000).", diff="medium"),
 S(8, "8.4", 13, "", 168, "8.2", "A bank offers a compound interest rate of 10% per year. Zafar invests Rs. 2,000,000 for 4 years. How much will his investment be worth at the end of 4 years?",
   "A = 2,000,000(1 + 0.1)⁴; (1.1)⁴ = 1 + 0.4 + 0.06 + 0.004 + 0.0001 = 1.4641. A = Rs. 2,928,200.", diff="medium"),
 S(8, "8.4", 14, "", 168, "8.2", "Zaid is organizing a sports competition with 8 teams. Every team plays against every other team exactly once. How many matches will be played in total? Use Pascal's triangle to solve this.",
   "Matches = ⁸C₂. Row 8 of Pascal's triangle is 1, 8, 28, 56, 70, 56, 28, 8, 1; the entry ⁸C₂ = 28 matches."),

 # ---- Unit 9: Division of Polynomials
 # Exercise 9.1 (pp. 173-174)
 S(9, "9.1", 1, "i", 173, "9.1", "Find remainder and quotient by simplifying (3x² − x + 2) ÷ (x − 1).", "Synthetic division by 1: 3 | 2 | 4. Quotient 3x + 2, remainder 4."),
 S(9, "9.1", 1, "ii", 173, "9.1", "Find remainder and quotient by simplifying (x³ + 12x² − 3x + 4) ÷ (x − 2).", "Synthetic division by 2: 1 | 14 | 25 | 54. Quotient x² + 14x + 25, remainder 54."),
 L(9, "9.1", 1, "iii", 173, "9.1", "Find remainder and quotient by simplifying (x⁴ − 5x³ − 8x² + 13x + 12) ÷ (x − 6).",
   "Synthetic division by 6 with coefficients 1, −5, −8, 13, 12: bring 1; 6 → 1; 6 → −2; −12 → 1; 6 → 18. Quotient x³ + x² − 2x + 1, remainder 18."),
 L(9, "9.1", 1, "iv", 173, "9.1", "Find remainder and quotient by simplifying (5x⁴ − 3x³ + 2x² − 1) ÷ (x² + 4).",
   "Long division: 5x⁴ ÷ x² = 5x²; subtract 5x⁴ + 20x²: −3x³ − 18x² − 1. −3x³ ÷ x² = −3x; subtract −3x³ − 12x: −18x² + 12x − 1. −18; subtract −18x² − 72: 12x + 71. "
   "Quotient 5x² − 3x − 18, remainder 12x + 71."),
 L(9, "9.1", 1, "v", 173, "9.1", "Find remainder and quotient by simplifying (3x⁴ − 5x³ + 4x − 6) ÷ (x² − 3x + 5).",
   "3x⁴ ÷ x² = 3x²; subtract 3x⁴ − 9x³ + 15x²: 4x³ − 15x² + 4x − 6. 4x; subtract 4x³ − 12x² + 20x: −3x² − 16x − 6. −3; subtract −3x² + 9x − 15: −25x + 9. "
   "Quotient 3x² + 4x − 3, remainder −25x + 9."),
 S(9, "9.1", 2, "i", 173, "9.1", "Use the remainder theorem to find the remainder when x² + 5x + 6 is divided by x − 2.", "R = f(2) = 4 + 10 + 6 = 20."),
 S(9, "9.1", 2, "ii", 173, "9.1", "Use the remainder theorem to find the remainder when x³ + 5x² + 6 is divided by x + 1.", "R = f(−1) = −1 + 5 + 6 = 10."),
 S(9, "9.1", 2, "iii", 173, "9.1", "Use the remainder theorem to find the remainder when x⁴ + x³ + x² + x + 1 is divided by x − 1.", "R = f(1) = 1 + 1 + 1 + 1 + 1 = 5."),
 S(9, "9.1", 2, "iv", 173, "9.1", "Use the remainder theorem to find the remainder when x⁴ + x² + 1 is divided by x + 3.", "R = f(−3) = 81 + 9 + 1 = 91."),
 S(9, "9.1", 2, "v", 173, "9.1", "Use the remainder theorem to find the remainder when x⁴ + x³ + 2 is divided by x + 2.", "R = f(−2) = 16 − 8 + 2 = 10."),
 S(9, "9.1", 3, "i", 173, "9.1", "Use the factor theorem to determine if x + 1 is a factor of x² − 1.", "f(−1) = 1 − 1 = 0, so x + 1 is a factor."),
 S(9, "9.1", 3, "ii", 173, "9.1", "Use the factor theorem to determine if x − 2 is a factor of x² − 5x + 6.", "f(2) = 4 − 10 + 6 = 0, so x − 2 is a factor."),
 S(9, "9.1", 3, "iii", 173, "9.1", "Use the factor theorem to determine if x + 1 is a factor of x³ + x² + x − 3.", "f(−1) = −1 + 1 − 1 − 3 = −4 ≠ 0, so x + 1 is not a factor."),
 S(9, "9.1", 3, "iv", 173, "9.1", "Use the factor theorem to determine if x − 2 is a factor of x³ + x² − 7x + 2.", "f(2) = 8 + 4 − 14 + 2 = 0, so x − 2 is a factor."),
 S(9, "9.1", 3, "v", 173, "9.1", "Use the factor theorem to determine if x − 3 is a factor of x⁴ − 3x³ + x² − x + 1.", "f(3) = 81 − 81 + 9 − 3 + 1 = 7 ≠ 0, so x − 3 is not a factor."),
 D(9, "9.1", 4, "i", "9.1", "Factorize x³ − 7x + 6 using the factor theorem."),
 L(9, "9.1", 4, "ii", 173, "9.1", "Use synthetic division to show that x = −4 is the zero of the polynomial x³ − 28x − 48 and use the result to factorize the polynomial completely.",
   "Synthetic division by −4 with 1, 0, −28, −48: 1 | −4 | −12 | 0. Remainder 0, so −4 is a zero; quotient x² − 4x − 12 = (x − 6)(x + 2). "
   "x³ − 28x − 48 = (x + 4)(x − 6)(x + 2)."),
 L(9, "9.1", 4, "iii", 173, "9.1", "Use synthetic division to show that x = 2 and x = −3 are the zeros of the polynomial 2x⁴ + 7x³ − 4x² − 27x − 18 and use the result to factorize the polynomial completely.",
   "By 2 with 2, 7, −4, −27, −18: 2 | 11 | 18 | 9 | 0 → quotient 2x³ + 11x² + 18x + 9. By −3: 2 | 5 | 3 | 0 → quotient 2x² + 5x + 3 = (2x + 3)(x + 1). "
   "2x⁴ + 7x³ − 4x² − 27x − 18 = (x − 2)(x + 3)(x + 1)(2x + 3)."),
 L(9, "9.1", 5, "", 173, "9.1", "Use synthetic division to find the quotient and the remainder when the polynomial x⁴ − 10x² − 2x + 4 is divided by x + 3.",
   "Divide by −3 with coefficients 1, 0, −10, −2, 4: bring 1; −3 → −3; 9 → −1; 3 → 1; −3 → 1. Quotient x³ − 3x² − x + 1, remainder 1."),
 L(9, "9.1", 6, "", 173, "9.1", "If x + 1 and x − 2 are factors of x³ − px² + qx + 2. Using synthetic division, find the values of p and q.",
   "Synthetic division by −1: remainder −1 − p − q + 2 = 0 ⇒ p + q = 1. By 2: remainder 8 − 4p + 2q + 2 = 0 ⇒ 2p − q = 5. Adding: 3p = 6 ⇒ p = 2, q = −1. "
   "(x³ − 2x² − x + 2 = (x + 1)(x − 2)(x − 1).)"),
 S(9, "9.1", 7, "", 173, "9.1", "When the polynomial 4x⁴ + 2x³ + kx² + 13 is divided by x + 1, the remainder is 16. Find the value of k.", "f(−1) = 4 − 2 + k + 13 = 16 ⇒ k = 1."),
 S(9, "9.1", 8, "", 173, "9.1", "When the polynomial x³ + x² + x + k is divided by x + 1, the remainder is 7. Find the value of k.", "f(−1) = −1 + 1 − 1 + k = 7 ⇒ k = 8."),
 L(9, "9.1", 9, "", 174, "9.1", "Use factor theorem to find the values of p and q if x + 1 and x − 2 are the factors of the polynomial x³ + px² + qx + 3.",
   "f(−1) = −1 + p − q + 3 = 0 ⇒ p − q = −2. f(2) = 8 + 4p + 2q + 3 = 0 ⇒ 4p + 2q = −11. Then 6p = −15 ⇒ p = −5/2, q = −1/2. "
   "(x³ − (5/2)x² − (1/2)x + 3 = (x + 1)(x − 2)(x − 3/2).)"),
 L(9, "9.1", 10, "", 174, "9.1", "Use factor theorem to find the values of a and b if −2 and 2 are the roots of the polynomial 2x³ + 4x² + ax + b.",
   "f(2) = 16 + 16 + 2a + b = 0 ⇒ 2a + b = −32. f(−2) = −16 + 16 − 2a + b = 0 ⇒ b = 2a. So 4a = −32 ⇒ a = −8, b = −16. "
   "(2x³ + 4x² − 8x − 16 = 2(x − 2)(x + 2)(x + 2).)"),
 # Exercise 9.2 (p. 176)
 S(9, "9.2", 1, "", 176, "9.2", "Consider a data set at monthly sales figures. A polynomial regression model P(x) = x³ + 2x² + x − 3 is fitted to this data. If the observed sales in the 5th month are 240 units, find the percentage error.",
   "Predicted P(5) = 125 + 50 + 5 − 3 = 177 (remainder on dividing by x − 5). Error = 240 − 177 = 63. Percentage error = |63/240| × 100 = 26.25%.", diff="medium"),
 S(9, "9.2", 2, "", 176, "9.2", "A retailer company has developed a polynomial regression model to predict weekly product demand: D(w) = w³ − 2w² + 5w − 4, where D(w) represents predicted demand (in units) and w is the week number. Use the remainder theorem to predict demand for 3rd week. If the observe demand is 22 units, calculate the prediction error.",
   "Remainder on dividing by w − 3: D(3) = 27 − 18 + 15 − 4 = 20 units. Error = observed − predicted = 22 − 20 = 2 units (10% of the predicted, about 9.1% of the observed).", diff="medium"),
 S(9, "9.2", 3, "", 176, "9.2", "A digital signal processing system has a transfer function with a numerator B(z) = z² − z − 2. Use the factor theorem to find the zeros of the system.",
   "B(2) = 4 − 2 − 2 = 0 and B(−1) = 1 + 1 − 2 = 0, so B(z) = (z − 2)(z + 1). Zeros: z = 2, z = −1."),
 S(9, "9.2", 4, "", 176, "9.2", "A signal process system has a transfer function H(z) = (z² + 3z + 2)/(z² − 0.2z + 0.9). Find the zero(s) of the transfer function by using factor theorem.",
   "Numerator N(−1) = 1 − 3 + 2 = 0, N(−2) = 4 − 6 + 2 = 0, so N(z) = (z + 1)(z + 2); the denominator is not 0 there. Zeros: z = −1, z = −2."),
 S(9, "9.2", 5, "", 176, "9.2", "A signal process system has a transfer function H(z) = (z² − 0.5z − 0.5)/(z³ + 1). Find the zero(s) of the transfer function by using factor theorem.",
   "N(1) = 1 − 0.5 − 0.5 = 0, N(−0.5) = 0.25 + 0.25 − 0.5 = 0, so N(z) = (z − 1)(z + 0.5); the denominator z³ + 1 is 2 and 0.875 there (not 0). Zeros: z = 1, z = −0.5."),
 L(9, "9.2", 6, "", 176, "9.2", "A signal processing system has a transfer function with a denominator A(z) = z² − 0.3z − 0.4. Use factor theorem to find the poles of the system and determine if the system is stable.",
   "A(0.8) = 0.64 − 0.24 − 0.4 = 0 and A(−0.5) = 0.25 + 0.15 − 0.4 = 0, so A(z) = (z − 0.8)(z + 0.5). Poles z = 0.8 and z = −0.5. "
   "|0.8| < 1 and |−0.5| < 1: both poles lie inside the unit circle, so the system is stable."),
 L(9, "9.2", 7, "", 176, "9.2", "The denominator of signal processing system's transfer function equal to A(z) = z² + 1.2z + 0.35. Use factor theorem to determine the location of the corresponding poles and assess the stability of the system.",
   "A(−0.5) = 0.25 − 0.6 + 0.35 = 0 and A(−0.7) = 0.49 − 0.84 + 0.35 = 0, so A(z) = (z + 0.5)(z + 0.7). Poles z = −0.5 and z = −0.7 (on the real axis, left of 0). "
   "Both have |z| < 1, inside the unit circle, so the system is stable."),
]

globals().update(split(ITEMS))
