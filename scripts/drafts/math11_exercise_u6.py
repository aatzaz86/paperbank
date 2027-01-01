# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, unit 6 (Sequences and Series: Ex 6.1-6.11). See math11_exercise_helpers.py.
Nothing left out: every question and sub-part of the eleven exercises is here.
Sections: Ex 6.k -> sec 6.k (6.3 arithmetic mean, 6.8 arithmetico-geometric = removed topic, 6.11 real-life problems = removed topic).
ALP 2026-27 removes Ex 6.2 Q20-23, 6.3 Q6, 6.4 Q17-19, 6.5 Q7-10 and Q14, 6.6 Q7-8, 6.7 Q6, 6.9 Q13-18 and all of Ex 6.8 and 6.11 (rem read
from the exclusions / topics files).
Duplicates (D): Ex 6.2 Q8, Ex 6.4 Q12, Ex 6.5 Q5, Ex 6.5 Q9, Ex 6.9 Q1(i), Ex 6.9 Q4.
Not marked duplicate: Ex 6.6 Q4 (the bank has (aⁿ⁺¹ + bⁿ⁺¹)/(aⁿ + bⁿ), the book here (aⁿ + bⁿ)/(aⁿ⁻¹ + bⁿ⁻¹)).
Readings / misprints: Ex 6.1 Q2(vii) read as aₙ = (−2n)² (blurred scan). Ex 6.2 Q14 the exponent reads 10 on the scan, kept as printed.
Ex 6.5 Q14 the book prints (qᵖ + pᵠ)^(1/(p−q)); the true result is (qᵖ/pᵠ)^(1/(p−q)), used in the question and answer.
Ex 6.11 Q8 "inverted" fixed to "invested". Ex 6.11 Q4 the deposit time is not stated: answer takes deposits at the start of each year
and also gives the end-of-year value. Ex 6.11 Q14 is loosely worded: answered as the book's key reads it (decreases 20%, 17%, 14%, 11% of the initial current, an A.P.).
All answers were worked and checked with sympy, then compared with the book's answer key (p. 301-302).
Book-key error: 6.8 Q8: book gives [2 − (n + 1)xⁿ + 2nxⁿ⁺¹]/(1 − x)², correct 2[1 − (n + 1)xⁿ + nxⁿ⁺¹]/(1 − x)².
Book-key error: 6.9 Q5: book gives 67, correct k = 3.
Book-key error: 6.10 Q3(i): book gives n(n² + 4n + 5) (the sum for 3n² + 5n + 2), correct n(10n² + 21n + 29)/6.
Book-key error: 6.11 Q2: book gives Rs. 239077.50, correct ≈ Rs. 239077.21.
Book-key error: 6.11 Q5(i): book gives 900 litres, correct 1900 gallons.
Book-key error: 6.11 Q13: book gives 7.2 seconds, correct 6.2 s (v = u + at)."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_F4 = "Write down the nth term of the sequence"
_S10 = "Sum the following series up to n terms:"

ITEMS = [
 # ---- Unit 6: Sequences and Series
 # Exercise 6.1 (p. 89-90)
 S(6, "6.1", 1, "i", 89, "6.1", "Find the next four terms of the sequence 12, 16, 20, …",
   "Each term is 4 more than the one before (d = 4): 24, 28, 32, 36."),
 S(6, "6.1", 1, "ii", 89, "6.1", "Find the next four terms of the sequence 3, 1, −1, …",
   "Each term is 2 less than the one before: −3, −5, −7, −9."),
 S(6, "6.1", 2, "i", 89, "6.1", "Write down the first three terms of the sequence aₙ = 3n + 5.",
   "a₁ = 3(1) + 5 = 8, a₂ = 3(2) + 5 = 11, a₃ = 3(3) + 5 = 14. Terms: 8, 11, 14."),
 S(6, "6.1", 2, "ii", 89, "6.1", "Write down the first three terms of the sequence aₙ₊₁ = 4aₙ − 7 and a₁ = 3.",
   "a₁ = 3, a₂ = 4(3) − 7 = 5, a₃ = 4(5) − 7 = 13. Terms: 3, 5, 13."),
 S(6, "6.1", 2, "iii", 89, "6.1", "Write down the first three terms of the sequence aₙ = (n − 3)(n + 1).",
   "a₁ = (1 − 3)(1 + 1) = −4, a₂ = (−1)(3) = −3, a₃ = (0)(4) = 0. Terms: −4, −3, 0."),
 S(6, "6.1", 2, "iv", 89, "6.1", "Write down the first three terms of the sequence a₁ = −1, aₙ₊₁ = 3/(aₙ + 2).",
   "a₁ = −1, a₂ = 3/(−1 + 2) = 3, a₃ = 3/(3 + 2) = 3/5. Terms: −1, 3, 3/5."),
 S(6, "6.1", 2, "v", 89, "6.1", "Write down the first three terms of the sequence aₙ = 8 − 20/(3 + n).",
   "a₁ = 8 − 20/4 = 3, a₂ = 8 − 20/5 = 4, a₃ = 8 − 20/6 = 14/3. Terms: 3, 4, 14/3."),
 S(6, "6.1", 2, "vi", 89, "6.1", "Write down the first three terms of the sequence a₁ = 1, aₙ₊₁ = (3aₙ + 2)².",
   "a₁ = 1, a₂ = (3 + 2)² = 25, a₃ = (75 + 2)² = 77² = 5929. Terms: 1, 25, 5929."),
 S(6, "6.1", 2, "vii", 89, "6.1", "Write down the first three terms of the sequence aₙ = (−2n)².",
   "a₁ = (−2)² = 4, a₂ = (−4)² = 16, a₃ = (−6)² = 36. Terms: 4, 16, 36."),
 S(6, "6.1", 2, "viii", 89, "6.1", "Write down the first three terms of the sequence aₙ = (−1)ⁿ 7n².",
   "a₁ = −7(1) = −7, a₂ = 7(4) = 28, a₃ = −7(9) = −63. Terms: −7, 28, −63."),
 S(6, "6.1", 3, "", 89, "6.1", "An expression for the nth triangular number is n(n + 1)/2. Write down the 15th triangular number. Make a triangle of dots by taking n = 5.",
   "T₁₅ = 15(16)/2 = 120. For n = 5: T₅ = 5(6)/2 = 15 dots, arranged in rows of 1, 2, 3, 4 and 5 dots forming a triangle."),
 S(6, "6.1", 4, "i", 90, "6.1", f"{_F4} 1, 4, 9, …", "1 = 1², 4 = 2², 9 = 3², so aₙ = n²."),
 S(6, "6.1", 4, "ii", 90, "6.1", f"{_F4} 1, 1 + 2, 1 + 2 + 3, …", "aₙ = 1 + 2 + … + n = n(n + 1)/2."),
 S(6, "6.1", 4, "iii", 90, "6.1", f"{_F4} a₁b₁, a₂b₂, a₃b₃, …", "The kth term is aₖbₖ, so the nth term is aₙbₙ."),
 S(6, "6.1", 4, "iv", 90, "6.1", f"{_F4} x, 2x², 3x³, …", "The kth term is k·xᵏ, so the nth term is nxⁿ."),
 S(6, "6.1", 4, "v", 90, "6.1", f"{_F4} a₁, a₁ + d, a₁ + 2d, …", "The coefficient of d is one less than the term number: aₙ = a₁ + (n − 1)d."),
 S(6, "6.1", 4, "vi", 90, "6.1", f"{_F4} a₁, a₁r, a₁r², …", "The power of r is one less than the term number: aₙ = a₁rⁿ⁻¹."),
 S(6, "6.1", 4, "vii", 90, "6.1", f"{_F4} a₁/(b₁ + c₁), 2a₂/(b₂ + c₂), 3a₃/(b₃ + c₃), …", "The kth term is kaₖ/(bₖ + cₖ), so the nth term is naₙ/(bₙ + cₙ)."),
 S(6, "6.1", 4, "viii", 90, "6.1", f"{_F4} 1/a₁, 1/(a₁ + d), 1/(a₁ + 2d), …", "The denominators are a₁, a₁ + d, a₁ + 2d, … so the nth term is 1/[a₁ + (n − 1)d]."),

 # Exercise 6.2 (p. 93-94)
 S(6, "6.2", 1, "i", 93, "6.2", "Find the common difference and write the next two terms of the arithmetic sequence 9, 16, 23, …",
   "d = 16 − 9 = 7. Next two terms: 23 + 7 = 30, 30 + 7 = 37."),
 S(6, "6.2", 1, "ii", 93, "6.2", "Find the common difference and write the next two terms of the arithmetic sequence 5, 5 + √2, 5 + 2√2, …",
   "d = (5 + √2) − 5 = √2. Next two terms: 5 + 3√2, 5 + 4√2."),
 S(6, "6.2", 2, "i", 93, "6.2", "Write the first three terms of the arithmetic sequence with a₁ = 2, d = 13.",
   "a₁ = 2, a₂ = 2 + 13 = 15, a₃ = 15 + 13 = 28. Terms: 2, 15, 28."),
 S(6, "6.2", 2, "ii", 93, "6.2", "Write the first three terms of the arithmetic sequence with a₁ = 12, d = −13.",
   "a₁ = 12, a₂ = 12 − 13 = −1, a₃ = −1 − 13 = −14. Terms: 12, −1, −14."),
 S(6, "6.2", 3, "", 93, "6.2", "Find aₙ₊₁ and a₂ₙ if aₙ = 4 + 3n.",
   "aₙ₊₁ = 4 + 3(n + 1) = 3n + 7. a₂ₙ = 4 + 3(2n) = 6n + 4."),
 S(6, "6.2", 4, "i", 93, "6.2", "Find the indicated term of the arithmetic sequence: a₁ = 3, d = 7, a₁₄.",
   "a₁₄ = a₁ + 13d = 3 + 13(7) = 94."),
 S(6, "6.2", 4, "ii", 93, "6.2", "Find the indicated term of the arithmetic sequence: 8, 3, −2, …, a₁₂.",
   "a₁ = 8, d = −5. a₁₂ = 8 + 11(−5) = −47."),
 L(6, "6.2", 5, "", 93, "6.2", "The 18th and 30th terms of an arithmetic sequence are 367 and 499 respectively. How many terms of this sequence are less than 1000?",
   "a₁ + 17d = 367, a₁ + 29d = 499 ⇒ 12d = 132, d = 11, a₁ = 367 − 187 = 180. aₙ = 180 + 11(n − 1) = 11n + 169 < 1000 ⇒ 11n < 831 ⇒ n < 75.5. "
   "a₇₅ = 994 < 1000 and a₇₆ = 1005 > 1000, so 75 terms are less than 1000."),
 S(6, "6.2", 6, "", 93, "6.2", "Is 301 a term of the A.P. 5, 11, 17, …?",
   "a₁ = 5, d = 6. 5 + 6(n − 1) = 301 ⇒ 6(n − 1) = 296 ⇒ n − 1 = 49.33…, not a whole number. So 301 is not a term."),
 S(6, "6.2", 7, "", 93, "6.2", "If 2x, x + 8, 3x + 1 are in A.P., then find the value of x.",
   "2(x + 8) = 2x + (3x + 1) ⇒ 2x + 16 = 5x + 1 ⇒ 3x = 15 ⇒ x = 5."),
 D(6, "6.2", 8, "", "6.2", "Which term of the A.P. 3, 8, 13, … is 123?"),
 S(6, "6.2", 9, "", 93, "6.2", "Which term of the A.P., 30, 29.5, 29, … is the first negative term?",
   "a₁ = 30, d = −0.5. aₙ = 30 − 0.5(n − 1) < 0 ⇒ n − 1 > 60 ⇒ n > 61. So n = 62: a₆₂ = 30 − 30.5 = −0.5 is the first negative term."),
 L(6, "6.2", 10, "", 93, "6.2", "The 7th and 21st terms of an A.P., are 37 and 107 respectively. Find the A.P. and its 100th term.",
   "a₁ + 6d = 37, a₁ + 20d = 107 ⇒ 14d = 70, d = 5, a₁ = 7. The A.P. is 7, 12, 17, 22, … and a₁₀₀ = 7 + 99(5) = 502."),
 L(6, "6.2", 11, "", 93, "6.2", "If 1/(a − c), 1/(b − c), 1/(b − a) are in A.P., then show that (a − b)/(a − c) = (a − c)/(b − a).",
   "A.P. ⇒ 2/(b − c) = 1/(a − c) + 1/(b − a) = (b − a + a − c)/[(a − c)(b − a)] = (b − c)/[(a − c)(b − a)] ⇒ (b − c)² = 2(a − c)(b − a). "
   "Expand: b² − 2bc + c² = 2ab − 2a² − 2bc + 2ac ⇒ 2a² − 2ab − 2ac + b² + c² = 0 ⇒ (a − c)² + (a² − 2ab + b²) = 0 ⇒ (a − c)² = −(a − b)² = (a − b)(b − a). "
   "Dividing by (a − c)(b − a): (a − c)/(b − a) = (a − b)/(a − c).", kind="descriptive"),
 S(6, "6.2", 12, "", 93, "6.2", "How many numbers of three digits are divisible by 7?",
   "They form the A.P. 105, 112, …, 994 with d = 7. 994 = 105 + (n − 1)7 ⇒ n − 1 = 127 ⇒ n = 128."),
 S(6, "6.2", 13, "", 93, "6.2", "Find the 8th term from the end of the A.P., 8, 11, 14, …, 185.",
   "From the end the A.P. is 185, 182, 179, … with d = −3. 8th term = 185 + 7(−3) = 164."),
 S(6, "6.2", 14, "", 93, "6.2", "Find the nth term of the progression (3/7)¹⁰, (10/7)¹⁰, (17/7)¹⁰, … . Is the progression an A.P.?",
   "The bases 3/7, 10/7, 17/7, … are in A.P. with difference 1, so the nth base is (7n − 4)/7 and aₙ = ((7n − 4)/7)¹⁰. "
   "The differences of the terms (10/7)¹⁰ − (3/7)¹⁰ and (17/7)¹⁰ − (10/7)¹⁰ are not equal, so the progression is not an A.P."),
 S(6, "6.2", 15, "", 93, "6.2", "If the arithmetic progressions 3, 10, 17, … and 63, 65, 67, … are such that their nth terms are equal, then find the value of n.",
   "3 + 7(n − 1) = 63 + 2(n − 1) ⇒ 5(n − 1) = 60 ⇒ n = 13."),
 L(6, "6.2", 16, "", 93, "6.2", "If the pth term of an A.P. is q and the qth term is p, prove that its nth term is (p + q − n).",
   "a₁ + (p − 1)d = q and a₁ + (q − 1)d = p. Subtracting: (p − q)d = q − p ⇒ d = −1. Then a₁ = q + (p − 1) = p + q − 1. "
   "aₙ = a₁ + (n − 1)d = p + q − 1 − (n − 1) = p + q − n.", kind="descriptive"),
 S(6, "6.2", 17, "", 93, "6.2", "If 1/a, 1/b and 1/c are in A.P., show that b = 2ac/(a + c).",
   "A.P. ⇒ 2/b = 1/a + 1/c = (a + c)/(ac) ⇒ b = 2ac/(a + c)."),
 S(6, "6.2", 18, "", 93, "6.2", "If 1/a, 1/b and 1/c are in A.P., show that the common difference is (a − c)/(2ac).",
   "2/b = (a + c)/(ac) ⇒ 1/b = (a + c)/(2ac). d = 1/b − 1/a = (a + c)/(2ac) − 2c/(2ac) = (a − c)/(2ac)."),
 S(6, "6.2", 19, "", 93, "6.2", "If aₖ and aₘ denote two different terms of an A.P., show that its nth term is aₖ + (n − k)((aₖ − aₘ)/(k − m)).",
   "aₖ = a₁ + (k − 1)d, aₘ = a₁ + (m − 1)d ⇒ aₖ − aₘ = (k − m)d ⇒ d = (aₖ − aₘ)/(k − m). aₙ = a₁ + (n − 1)d = aₖ + (n − k)d = aₖ + (n − k)(aₖ − aₘ)/(k − m)."),
 L(6, "6.2", 20, "", 94, "6.2", "If a₁, a₂, a₃, …, aₙ are positive and in A.P., prove that 1/(√a₁ + √a₂) + 1/(√a₂ + √a₃) + … + 1/(√aₙ₋₁ + √aₙ) = (n − 1)/(√a₁ + √aₙ).",
   "Let d be the common difference. 1/(√aₖ + √aₖ₊₁) = (√aₖ₊₁ − √aₖ)/(aₖ₊₁ − aₖ) = (√aₖ₊₁ − √aₖ)/d. "
   "Adding for k = 1 to n − 1, the sum telescopes: LHS = (√aₙ − √a₁)/d = (aₙ − a₁)/[d(√aₙ + √a₁)] = (n − 1)d/[d(√a₁ + √aₙ)] = (n − 1)/(√a₁ + √aₙ).", kind="descriptive"),
 L(6, "6.2", 21, "", 94, "6.2", "If the roots of the equation (b − c)x² + (c − a)x + (a − b) = 0 are equal. Show that a, b, c are in A.P.",
   "The sum of the coefficients (b − c) + (c − a) + (a − b) = 0, so x = 1 is a root. The roots are equal, so both roots are 1 and their product is 1: "
   "(a − b)/(b − c) = 1 ⇒ a − b = b − c ⇒ 2b = a + c. Hence a, b, c are in A.P.", kind="descriptive"),
 L(6, "6.2", 22, "", 94, "6.2", "If the sides of a right-angled triangle are in A.P., find the ratio of its sides.",
   "Let the sides be a − d, a, a + d (d > 0, a + d the hypotenuse). (a + d)² = a² + (a − d)² ⇒ 4ad = a² ⇒ a = 4d. "
   "Sides: 3d, 4d, 5d, so the ratio is 3 : 4 : 5."),
 L(6, "6.2", 23, "", 94, "6.2", "If the nth term of a progression is a linear expression in n, then prove that this progression is an A.P.",
   "Let aₙ = pn + q (p, q constants). Then aₙ − aₙ₋₁ = (pn + q) − (p(n − 1) + q) = p for every n > 1. The difference of consecutive terms is the constant p, so the progression is an A.P. with common difference p and first term p + q.", kind="descriptive"),

 # Exercise 6.3 (p. 95)
 S(6, "6.3", 1, "i", 95, "6.3", "Find A.M. between 2 + √3i and 2 − √3i.",
   "A = [(2 + √3i) + (2 − √3i)]/2 = 4/2 = 2."),
 S(6, "6.3", 1, "ii", 95, "6.3", "Find A.M. between (a + b)² and (a − b)².",
   "A = [(a + b)² + (a − b)²]/2 = (2a² + 2b²)/2 = a² + b²."),
 S(6, "6.3", 2, "", 95, "6.3", "If 6, 11, 16 are three A.Ms. between a and b, find a and b.",
   "a, 6, 11, 16, b are in A.P. with d = 5. So a = 6 − 5 = 1 and b = 16 + 5 = 21."),
 L(6, "6.3", 3, "", 95, "6.3", "Insert five A.Ms. between √2 and 15/√2.",
   "√2 = 2/√2, A₁, …, A₅, 15/√2 are 7 terms in A.P.: 15/√2 = 2/√2 + 6d ⇒ d = 13/(6√2). "
   "A₁ = 25/(6√2), A₂ = 38/(6√2) = 19/(3√2), A₃ = 51/(6√2) = 17/(2√2), A₄ = 64/(6√2) = 32/(3√2), A₅ = 77/(6√2)."),
 S(6, "6.3", 4, "", 95, "6.3", "The A.M. of two numbers is 7 and their product is 45. Find the numbers.",
   "a + b = 14, ab = 45 ⇒ a and b are roots of x² − 14x + 45 = 0 = (x − 9)(x − 5). The numbers are 9 and 5."),
 S(6, "6.3", 5, "", 95, "6.3", "If n arithmetic means are inserted between a and b, prove that d = (b − a)/(n + 1), where d is the common difference.",
   "a, A₁, …, Aₙ, b are n + 2 terms in A.P., so b is the (n + 2)th term: b = a + (n + 1)d ⇒ d = (b − a)/(n + 1)."),
 S(6, "6.3", 6, "", 95, "6.3", "If A is the A.M. between a and b, prove that (a − A)² + (A − b)² = (1/2)(a − b)².",
   "A = (a + b)/2 ⇒ a − A = (a − b)/2 and A − b = (a − b)/2. LHS = 2·(a − b)²/4 = (1/2)(a − b)²."),
 L(6, "6.3", 7, "", 95, "6.3", "For what value of n, (aⁿ⁺¹ + bⁿ⁺¹)/(aⁿ + bⁿ) is the A.M. between a and b, where a ≠ b.",
   "(aⁿ⁺¹ + bⁿ⁺¹)/(aⁿ + bⁿ) = (a + b)/2 ⇒ 2aⁿ⁺¹ + 2bⁿ⁺¹ = aⁿ⁺¹ + abⁿ + aⁿb + bⁿ⁺¹ ⇒ aⁿ⁺¹ − aⁿb = abⁿ − bⁿ⁺¹ ⇒ aⁿ(a − b) = bⁿ(a − b). "
   "Since a ≠ b: aⁿ = bⁿ ⇒ (a/b)ⁿ = 1 = (a/b)⁰ ⇒ n = 0."),

 # Exercise 6.4 (p. 98-99)
 S(6, "6.4", 1, "i", 98, "6.4", "Sum the series: 3 + 6 + 9 + … + a₂₀.",
   "a₁ = 3, d = 3, n = 20. S₂₀ = (20/2)[2(3) + 19(3)] = 10(63) = 630."),
 L(6, "6.4", 1, "ii", 98, "6.4", "Sum the series: 4/√5 + √5 + 6/√5 + … + aₙ.",
   "√5 = 5/√5, so a₁ = 4/√5, d = 1/√5. Sₙ = (n/2)[8/√5 + (n − 1)/√5] = n(n + 7)/(2√5)."),
 S(6, "6.4", 2, "i", 98, "6.4", "Find Sₙ for the arithmetic series: a₁ = 4, n = 25, aₙ = 100.",
   "Sₙ = (n/2)(a₁ + aₙ) = (25/2)(104) = 1300."),
 S(6, "6.4", 2, "ii", 98, "6.4", "Find Sₙ for the arithmetic series: a₁ = 40, n = 20, d = −3.",
   "S₂₀ = (20/2)[80 + 19(−3)] = 10(23) = 230."),
 S(6, "6.4", 2, "iii", 98, "6.4", "Find Sₙ for the arithmetic series: aₙ = 52, n = 21, d = −4.",
   "a₁ = aₙ − (n − 1)d = 52 + 80 = 132. S₂₁ = (21/2)(132 + 52) = 21(92) = 1932."),
 S(6, "6.4", 3, "", 98, "6.4", "Find a₁ for the arithmetic series: d = 8, n = 19, Sₙ = 1786.",
   "1786 = (19/2)[2a₁ + 18(8)] ⇒ 2a₁ + 144 = 188 ⇒ a₁ = 22."),
 L(6, "6.4", 4, "", 98, "6.4", "How many terms of the series: 96 + 93 + 90 + … amount to 1071.",
   "a₁ = 96, d = −3: (n/2)[192 − 3(n − 1)] = 1071 ⇒ n(195 − 3n) = 2142 ⇒ n² − 65n + 714 = 0 ⇒ (n − 14)(n − 51) = 0. "
   "n = 14 or n = 51 (both give 1071, since terms 15 to 51 add to zero)."),
 L(6, "6.4", 5, "", 98, "6.4", "If the three sides of a right-angled triangle having perimeter 36 cm are in A.P., find them.",
   "Sides a − d, a, a + d: 3a = 36 ⇒ a = 12. (12 + d)² = 12² + (12 − d)² ⇒ 48d = 144 ⇒ d = 3. Sides: 9 cm, 12 cm, 15 cm."),
 L(6, "6.4", 6, "i", 98, "6.4", "Sum the series 3 + 5 − 7 + 9 + 11 − 13 + 15 + 17 − 19 + … to 3n terms.",
   "Group in threes: the kth group is (6k − 3) + (6k − 1) − (6k + 1) = 6k − 5. S = Σ(6k − 5) for k = 1 to n = 3n(n + 1) − 5n = 3n² − 2n = n(3n − 2)."),
 L(6, "6.4", 6, "ii", 98, "6.4", "Sum the series 1 + 4 − 7 + 10 + 13 − 16 + 19 + 22 − 25 + … to 3n terms.",
   "Group in threes: the kth group is (9k − 8) + (9k − 5) − (9k − 2) = 9k − 11. S = Σ(9k − 11) for k = 1 to n = 9n(n + 1)/2 − 11n = n(9n − 13)/2."),
 S(6, "6.4", 7, "", 98, "6.4", "Find the sum of 20 terms of the series whose rth term is 3r + 1.",
   "a₁ = 4, a₂₀ = 61. S₂₀ = (20/2)(4 + 61) = 650."),
 L(6, "6.4", 8, "", 98, "6.4", "The 5th and 9th term of an A.P. are 11 and 17 respectively. Find the sum of 20 terms.",
   "a₁ + 4d = 11, a₁ + 8d = 17 ⇒ 4d = 6, d = 3/2, a₁ = 5. S₂₀ = (20/2)[10 + 19(3/2)] = 10(38.5) = 385."),
 L(6, "6.4", 9, "", 98, "6.4", "Obtain the sum of all integers in the first 1000 positive integers which are neither divisible by 5 nor by 2.",
   "Sum of 1 to 1000 = 500500. Multiples of 2: 2 + 4 + … + 1000 = 250500. Multiples of 5: 5 + … + 1000 = 100500. Multiples of 10: 10 + … + 1000 = 50500. "
   "Divisible by 2 or 5: 250500 + 100500 − 50500 = 300500. Required sum = 500500 − 300500 = 200000."),
 L(6, "6.4", 10, "", 98, "6.4", "The sum of 9 terms of an A.P. is 171 and its eighth term is 31. Find the series.",
   "(9/2)(2a₁ + 8d) = 171 ⇒ a₁ + 4d = 19; a₁ + 7d = 31 ⇒ 3d = 12, d = 4, a₁ = 3. The series is 3 + 7 + 11 + 15 + …"),
 L(6, "6.4", 11, "", 98, "6.4", "The 5th term of an arithmetic progression is 21 and the sum of first six terms is 90. Find the 18th term.",
   "a₁ + 4d = 21; (6/2)(2a₁ + 5d) = 90 ⇒ 2a₁ + 5d = 30. Then 2(21 − 4d) + 5d = 30 ⇒ d = 4, a₁ = 5. a₁₈ = 5 + 17(4) = 73."),
 D(6, "6.4", 12, "", "6.4", "Find three numbers in A.P. whose sum is 24 and product is 440."),
 L(6, "6.4", 13, "", 98, "6.4", "The first four terms of an A.P. are 2, 6, 10 and 14. Find the least number of terms needed so that the sum of the terms is greater than 2000.",
   "a₁ = 2, d = 4: Sₙ = (n/2)[4 + 4(n − 1)] = 2n². 2n² > 2000 ⇒ n² > 1000 ⇒ n > 31.6. Least n = 32 (S₃₁ = 1922, S₃₂ = 2048)."),
 L(6, "6.4", 14, "", 98, "6.4", "Find four numbers in A.P. whose sum is 32 and the sum of whose squares is 276.",
   "Let them be a − 3d, a − d, a + d, a + 3d. 4a = 32 ⇒ a = 8. Sum of squares 4a² + 20d² = 276 ⇒ 256 + 20d² = 276 ⇒ d = ±1. The numbers are 5, 7, 9, 11."),
 L(6, "6.4", 15, "", 98, "6.4", "Find the five numbers in A.P. whose sum is 25 and the sum of whose squares is 135.",
   "Let them be a − 2d, a − d, a, a + d, a + 2d. 5a = 25 ⇒ a = 5. 5a² + 10d² = 135 ⇒ 125 + 10d² = 135 ⇒ d = ±1. The numbers are 3, 4, 5, 6, 7."),
 L(6, "6.4", 16, "", 98, "6.4", "If 1/(a + b), 1/(c + a), 1/(b + c) are in A.P. then show that a², b², c² are in A.P.",
   "2/(c + a) = 1/(a + b) + 1/(b + c) = (a + 2b + c)/[(a + b)(b + c)] ⇒ 2(a + b)(b + c) = (c + a)(a + 2b + c) "
   "⇒ 2ab + 2ac + 2b² + 2bc = a² + 2ab + 2ac + 2bc + c² ⇒ 2b² = a² + c². Hence a², b², c² are in A.P.", kind="descriptive"),
 L(6, "6.4", 17, "", 99, "6.4", "The sum of the first four terms of an A.P. is 56. The sum of the last four terms is 112. If its first term is 11, then find number of terms.",
   "First four: 4a₁ + 6d = 56 ⇒ 44 + 6d = 56 ⇒ d = 2. Last four: aₙ + (aₙ − d) + (aₙ − 2d) + (aₙ − 3d) = 4aₙ − 6d = 112 ⇒ aₙ = 31. "
   "31 = 11 + 2(n − 1) ⇒ n = 11."),
 L(6, "6.4", 18, "", 99, "6.4", "The first, second and last terms of an A.P. are a, b and c respectively. Show that the sum of A.P. is (b + c − 2a)(c + a)/(2(b − a)).",
   "d = b − a. c = a + (n − 1)(b − a) ⇒ n = (c − a)/(b − a) + 1 = (b + c − 2a)/(b − a). S = (n/2)(a + c) = (b + c − 2a)(c + a)/(2(b − a)).", kind="descriptive"),
 S(6, "6.4", 19, "", 99, "6.4", "Show that the sum of n A.Ms. between a and b is n times the single A.M. between them.",
   "a, A₁, …, Aₙ, b are in A.P., so A₁ + … + Aₙ = (n/2)(A₁ + Aₙ) = (n/2)(a + b) (terms equidistant from the ends have equal sums) = n·(a + b)/2 = n × (A.M. of a and b)."),

 # Exercise 6.5 (p. 101-102)
 S(6, "6.5", 1, "", 101, "6.5", "Find the 6th term of the G.P.: −6, −3, −3/2, …",
   "a₁ = −6, r = 1/2. a₆ = −6(1/2)⁵ = −6/32 = −3/16."),
 S(6, "6.5", 2, "", 101, "6.5", "Find the 8th term of the sequence, 3, 3², 3³, …",
   "a₁ = 3, r = 3. a₈ = 3·3⁷ = 3⁸ = 6561."),
 S(6, "6.5", 3, "", 101, "6.5", "The nth terms of the sequences 1, 2, 4, 8, … and 256, 128, 64, … are equal. Find the value of n.",
   "2ⁿ⁻¹ = 256(1/2)ⁿ⁻¹ = 2⁸·2¹⁻ⁿ = 2⁹⁻ⁿ ⇒ n − 1 = 9 − n ⇒ n = 5."),
 S(6, "6.5", 4, "i", 101, "6.5", "Find the first five terms of the sequence described: a₁ = 243, r = 1/3.",
   "243, 81, 27, 9, 3."),
 S(6, "6.5", 4, "ii", 101, "6.5", "Find the first five terms of the sequence described: a₁ = 579, r = −1/2.",
   "579, −579/2, 579/4, −579/8, 579/16."),
 D(6, "6.5", 5, "", "6.5", "Find the 12th term of 1 + i, 2i, −2 + 2i, …"),
 L(6, "6.5", 6, "", 102, "6.5", "If the 4th and 9th terms of a G.P. are 54 and 13122 respectively. Find the G.P. Also find its general term.",
   "a₁r³ = 54, a₁r⁸ = 13122 ⇒ r⁵ = 243 ⇒ r = 3, a₁ = 54/27 = 2. The G.P. is 2, 6, 18, 54, … and aₙ = 2·3ⁿ⁻¹."),
 S(6, "6.5", 7, "i", 102, "6.5", "If a, b, c, d are in G.P., prove that a − b, b − c, c − d are in G.P.",
   "b = ar, c = ar², d = ar³. a − b = a(1 − r), b − c = ar(1 − r), c − d = ar²(1 − r): each term is r times the one before, so they are in G.P."),
 S(6, "6.5", 7, "ii", 102, "6.5", "If a, b, c, d are in G.P., prove that a² − b², b² − c², c² − d² are in G.P.",
   "b = ar, c = ar², d = ar³. a² − b² = a²(1 − r²), b² − c² = a²r²(1 − r²), c² − d² = a²r⁴(1 − r²): common ratio r², so they are in G.P."),
 S(6, "6.5", 7, "iii", 102, "6.5", "If a, b, c, d are in G.P., prove that a² + b², b² + c², c² + d² are in G.P.",
   "b = ar, c = ar², d = ar³. a² + b² = a²(1 + r²), b² + c² = a²r²(1 + r²), c² + d² = a²r⁴(1 + r²): common ratio r², so they are in G.P."),
 L(6, "6.5", 8, "", 102, "6.5", "If (p + q)th term of a G.P. is m and (p − q)th term is n, then find the pth term.",
   "a₁rᵖ⁺ᵠ⁻¹ = m and a₁rᵖ⁻ᵠ⁻¹ = n. Multiplying: a₁²r²ᵖ⁻² = mn ⇒ (a₁rᵖ⁻¹)² = mn. So the pth term aₚ = a₁rᵖ⁻¹ = √(mn)."),
 D(6, "6.5", 9, "", "6.5", "The sum of three numbers in G.P. is 26 and their product is 216. Find the numbers."),
 L(6, "6.5", 10, "", 102, "6.5", "The 3rd term of a G.P. is the square of 1st term. If the 2nd term is 9 then find the 6th term.",
   "a₁r² = a₁² ⇒ a₁ = r². a₁r = 9 ⇒ r³ = 9 ⇒ r = ∛9, a₁ = ∛81 = 3∛3. a₆ = a₁r⁵ = r⁷ = 9²·∛9 = 81∛9."),
 S(6, "6.5", 11, "", 102, "6.5", "If 1/a, 1/b and 1/c are in G.P. Show that the common ratio is ±√(a/c).",
   "G.P. ⇒ (1/b)² = (1/a)(1/c) ⇒ b² = ac ⇒ b = ±√(ac). Common ratio = (1/b)/(1/a) = a/b = a/(±√(ac)) = ±√(a/c)."),
 L(6, "6.5", 12, "", 102, "6.5", "If the numbers 1, 4 and 3 are subtracted from three consecutive terms of an A.P., the resulting numbers are in G.P. Find the original numbers if their sum is 21.",
   "Let the terms be a − d, a, a + d: 3a = 21 ⇒ a = 7. (6 − d), 3, (4 + d) are in G.P. ⇒ 9 = (6 − d)(4 + d) ⇒ d² − 2d − 15 = 0 ⇒ d = 5 or −3. "
   "The numbers are 2, 7, 12 or 10, 7, 4."),
 L(6, "6.5", 13, "", 102, "6.5", "If three consecutive numbers in A.P. are increased by 1, 4, 15 respectively, the resulting numbers are in G.P. Find the original numbers if their sum is 6.",
   "Let them be a − d, a, a + d: 3a = 6 ⇒ a = 2. (3 − d), 6, (17 + d) are in G.P. ⇒ 36 = (3 − d)(17 + d) ⇒ d² + 14d − 15 = 0 ⇒ d = 1 or −15. "
   "The numbers are 1, 2, 3 or 17, 2, −13."),
 L(6, "6.5", 14, "", 102, "6.5", "If pth, qth terms of a G.P. are q and p respectively, show that (p + q)th term is (qᵖ/pᵠ)^(1/(p − q)).",
   "a₁rᵖ⁻¹ = q, a₁rᵠ⁻¹ = p ⇒ rᵖ⁻ᵠ = q/p ⇒ r = (q/p)^(1/(p − q)). (p + q)th term = a₁rᵖ⁺ᵠ⁻¹ = (a₁rᵖ⁻¹)rᵠ = q(q/p)^(q/(p − q)) "
   "= q^((p − q + q)/(p − q))·p^(−q/(p − q)) = (qᵖ/pᵠ)^(1/(p − q)). (The book prints qᵖ + pᵠ; it should be qᵖ/pᵠ.)", kind="descriptive"),
 L(6, "6.5", 15, "", 102, "6.5", "If a, 2a + 2, 3a + 3, … are in G.P., then find the fifth term.",
   "(2a + 2)² = a(3a + 3) ⇒ 4(a + 1)² = 3a(a + 1) ⇒ (a + 1)(a + 4) = 0. a = −1 makes the terms zero, so a = −4: terms −4, −6, −9, … with r = 3/2. "
   "Fifth term = −4(3/2)⁴ = −81/4."),

 # Exercise 6.6 (p. 103-104)
 S(6, "6.6", 1, "i", 103, "6.6", "Find G.M. between −2 and 8.",
   "G = ±√((−2)(8)) = ±√(−16) = ±4i."),
 S(6, "6.6", 1, "ii", 103, "6.6", "Find G.M. between −2i and 8i.",
   "G² = (−2i)(8i) = −16i² = 16 ⇒ G = ±4."),
 S(6, "6.6", 1, "iii", 103, "6.6", "Find G.M. between 6 and 9.",
   "G = ±√(6 × 9) = ±√54 = ±3√6."),
 S(6, "6.6", 2, "", 103, "6.6", "Insert four real geometric means between 3 and 96.",
   "3, G₁, G₂, G₃, G₄, 96 are in G.P.: 96 = 3r⁵ ⇒ r⁵ = 32 ⇒ r = 2 (real). G.Ms.: 6, 12, 24, 48."),
 S(6, "6.6", 3, "", 103, "6.6", "If both x and y are positive distinct real numbers, show that the geometric mean between x and y is less than their arithmetic mean.",
   "A − G = (x + y)/2 − √(xy) = (√x − √y)²/2 > 0, since x ≠ y. Hence G < A."),
 L(6, "6.6", 4, "", 103, "6.6", "For what value of n, (aⁿ + bⁿ)/(aⁿ⁻¹ + bⁿ⁻¹) is the positive geometric mean between a and b?",
   "(aⁿ + bⁿ)/(aⁿ⁻¹ + bⁿ⁻¹) = a^(1/2)b^(1/2) ⇒ aⁿ + bⁿ = a^(n − 1/2)b^(1/2) + a^(1/2)b^(n − 1/2) ⇒ a^(n − 1/2)(a^(1/2) − b^(1/2)) = b^(n − 1/2)(a^(1/2) − b^(1/2)). "
   "For a ≠ b: a^(n − 1/2) = b^(n − 1/2) ⇒ (a/b)^(n − 1/2) = 1 ⇒ n − 1/2 = 0 ⇒ n = 1/2."),
 L(6, "6.6", 5, "", 104, "6.6", "The A.M. of two positive integral numbers exceeds their (positive) G.M. by 2 and their sum is 20, find the numbers.",
   "a + b = 20 ⇒ A = 10, G = 8 ⇒ ab = 64. a, b are roots of x² − 20x + 64 = 0 = (x − 16)(x − 4). The numbers are 16 and 4."),
 S(6, "6.6", 6, "", 104, "6.6", "The A.M. between two numbers is 5 and their (positive) G.M. is 4. Find the numbers.",
   "a + b = 10, ab = 16 ⇒ x² − 10x + 16 = 0 = (x − 8)(x − 2). The numbers are 8 and 2."),
 L(6, "6.6", 7, "", 104, "6.6", "The arithmetic mean between two positive numbers a and b is double their geometric mean. Prove that a : b = 2 + √3 : 2 − √3.",
   "(a + b)/2 = 2√(ab) ⇒ a + b = 4√(ab). Put t = √(a/b): t² − 4t + 1 = 0 ⇒ t = 2 ± √3. Taking a > b, t = 2 + √3, so a/b = (2 + √3)² = (2 + √3)/(2 − √3) "
   "(since (2 + √3)(2 − √3) = 1). Hence a : b = 2 + √3 : 2 − √3.", kind="descriptive"),
 L(6, "6.6", 8, "", 104, "6.6", "If one geometric mean G and two arithmetic means p and q are inserted between two positive numbers, show that G² = (2p − q)(2q − p).",
   "Let the numbers be a, b. G² = ab. a, p, q, b are in A.P.: p = a + d, q = a + 2d ⇒ 2p − q = a and 2q − p = a + 3d = b. Hence (2p − q)(2q − p) = ab = G².", kind="descriptive"),

 # Exercise 6.7 (p. 105)
 S(6, "6.7", 1, "", 105, "6.7", "Find the sum of first 15 terms of the G.P., 1, 1/3, 1/9, …",
   "a₁ = 1, r = 1/3. S₁₅ = [1 − (1/3)¹⁵]/(1 − 1/3) = (3/2)(1 − 1/3¹⁵)."),
 L(6, "6.7", 2, "", 105, "6.7", "The 3rd term of a G.P. is 16 and the 6th term is −128. Find the first term and the sum of the first seven terms.",
   "a₁r² = 16, a₁r⁵ = −128 ⇒ r³ = −8 ⇒ r = −2, a₁ = 4. S₇ = 4[1 − (−2)⁷]/(1 + 2) = 4(129)/3 = 172."),
 L(6, "6.7", 3, "i", 105, "6.7", "Sum to n terms the series: 0.2 + 0.22 + 0.222 + …",
   "S = (2/9)(0.9 + 0.99 + 0.999 + …) = (2/9)[(1 − 1/10) + (1 − 1/10²) + …] = (2/9)[n − (1/10)(1 − 1/10ⁿ)/(1 − 1/10)] = (2/9)[n − (1/9)(1 − 10⁻ⁿ)] "
   "= (2/81)(9n − 1 + 10⁻ⁿ)."),
 L(6, "6.7", 3, "ii", 105, "6.7", "Sum to n terms the series: 3 + 33 + 333 + …",
   "S = (3/9)(9 + 99 + 999 + …) = (1/3)[(10 − 1) + (10² − 1) + …] = (1/3)[10(10ⁿ − 1)/9 − n] = (10ⁿ⁺¹ − 9n − 10)/27."),
 L(6, "6.7", 4, "i", 105, "6.7", "Sum to n terms the series: 1 + (a + b) + (a² + ab + b²) + (a³ + a²b + ab² + b³) + …",
   "The kth term is (aᵏ − bᵏ)/(a − b) (a ≠ b). S = [1/(a − b)][(a + a² + … + aⁿ) − (b + b² + … + bⁿ)] = [1/(a − b)][a(1 − aⁿ)/(1 − a) − b(1 − bⁿ)/(1 − b)]."),
 L(6, "6.7", 4, "ii", 105, "6.7", "Sum to n terms the series: r + (1 + k)r² + (1 + k + k²)r³ + …",
   "The mth term is (1 + k + … + kᵐ⁻¹)rᵐ = (1 − kᵐ)rᵐ/(1 − k). S = [1/(1 − k)][(r + r² + … + rⁿ) − (kr + (kr)² + … + (kr)ⁿ)] "
   "= [1/(1 − k)][r(1 − rⁿ)/(1 − r) − kr(1 − kⁿrⁿ)/(1 − kr)]."),
 L(6, "6.7", 5, "", 105, "6.7", "Sum the series 2 + (1 − i) + (1/i) + … to 8 terms.",
   "r = (1 − i)/2; check: 2r² = (1 − i)²/2 = −i = 1/i. r⁸ = [(1 − i)²]⁴/2⁸ = (−2i)⁴/256 = 1/16. 1 − r = (1 + i)/2. "
   "S₈ = 2(1 − 1/16)/[(1 + i)/2] = (15/4)/(1 + i) = 15(1 − i)/8."),
 S(6, "6.7", 6, "", 105, "6.7", "Show that the ratio of the sum of first n terms of a G.P. to the sum of terms from (n + 1)th to (2n)th term is 1/rⁿ, where r is the common ratio of the G.P.",
   "Sₙ = a(rⁿ − 1)/(r − 1). Terms n + 1 to 2n: arⁿ + … + ar²ⁿ⁻¹ = arⁿ(rⁿ − 1)/(r − 1). Ratio = 1/rⁿ."),

 # Exercise 6.8 (p. 109-110)
 S(6, "6.8", 1, "", 109, "6.8", "Find the 8th term of the arithmetico-geometric sequence, where the arithmetic part is 1, 4, 7, … and the geometric part is 5, 10, 20, …",
   "Arithmetic part: 1 + 7(3) = 22. Geometric part: 5·2⁷ = 640. 8th term = 22 × 640 = 14080."),
 S(6, "6.8", 2, "", 109, "6.8", "Find the nth term of the arithmetico-geometric sequence, where the arithmetic part is 3, 7, 11, … and the geometric part is 2, 6, 18, …",
   "Arithmetic part 3 + 4(n − 1) = 4n − 1; geometric part 2·3ⁿ⁻¹. nth term = 2(4n − 1)3ⁿ⁻¹."),
 L(6, "6.8", 3, "", 109, "6.8", "Consider the arithmetico-geometric sequence defined by arithmetic part: aₙ₊₁ = 2n + 5 and geometric part: bₙ₋₂ = (1/9)(−3)ⁿ. Find the nth term and the sum of first three terms of the arithmetico-geometric sequence.",
   "aₙ = 2(n − 1) + 5 = 2n + 3. bₙ = (1/9)(−3)ⁿ⁺² = (−3)ⁿ. nth term = (2n + 3)(−3)ⁿ. First three terms: −15, 63, −243; their sum = −195."),
 L(6, "6.8", 4, "i", 109, "6.8", "Sum to n terms the series: 1·2 + 3·4 + 5·8 + 7·16 + …",
   "Tₖ = (2k − 1)2ᵏ. S = 2 + 3·2² + … ; 2S = 2² + 3·2³ + …; S − 2S = 2 + 2(2² + … + 2ⁿ) − (2n − 1)2ⁿ⁺¹ = 2 + 2(2ⁿ⁺¹ − 4) − (2n − 1)2ⁿ⁺¹. "
   "So S = (2n − 3)2ⁿ⁺¹ + 6."),
 L(6, "6.8", 4, "ii", 109, "6.8", "Sum to n terms the series: 2·3 + 4·3² + 6·3³ + 8·3⁴ + …",
   "Tₖ = 2k·3ᵏ. S − 3S = 2(3 + 3² + … + 3ⁿ) − 2n·3ⁿ⁺¹ = 3(3ⁿ − 1) − 2n·3ⁿ⁺¹ ⇒ −2S = 3ⁿ⁺¹ − 3 − 2n·3ⁿ⁺¹. S = (3/2)[(2n − 1)3ⁿ + 1]."),
 L(6, "6.8", 4, "iii", 109, "6.8", "Sum to n terms the series: 2 + 5/4 + 8/4² + 11/4³ + …",
   "Tₖ = (3k − 1)/4ᵏ⁻¹. S − S/4 = 2 + 3(1/4 + … + 1/4ⁿ⁻¹) − (3n − 1)/4ⁿ = 2 + (1 − 1/4ⁿ⁻¹) − (3n − 1)/4ⁿ. "
   "So (3/4)S = 3 − 3(n + 1)/4ⁿ ⇒ S = 4 − 4(n + 1)/4ⁿ = 4 − (n + 1)/4ⁿ⁻¹."),
 L(6, "6.8", 4, "iv", 109, "6.8", "Sum to n terms the series: 1 + 3/5 + 5/5² + 7/5³ + …",
   "Tₖ = (2k − 1)/5ᵏ⁻¹. S − S/5 = 1 + 2(1/5 + … + 1/5ⁿ⁻¹) − (2n − 1)/5ⁿ = 1 + (1/2)(1 − 1/5ⁿ⁻¹) − (2n − 1)/5ⁿ. "
   "So S = 15/8 − 5(4n + 3)/(8·5ⁿ)."),
 L(6, "6.8", 4, "v", 109, "6.8", "Sum to n terms the series: 1 + 4/3 + 7/9 + 10/27 + …",
   "Tₖ = (3k − 2)/3ᵏ⁻¹. S − S/3 = 1 + 3(1/3 + … + 1/3ⁿ⁻¹) − (3n − 2)/3ⁿ = 1 + (3/2)(1 − 1/3ⁿ⁻¹) − (3n − 2)/3ⁿ. "
   "So S = 15/4 − 3(6n + 5)/(4·3ⁿ)."),
 L(6, "6.8", 5, "i", 109, "6.8", "Sum the following infinite series: 1 + 3/2 + 5/4 + 7/8 + …",
   "a = 1, d = 2, r = 1/2. S∞ = a/(1 − r) + dr/(1 − r)² = 1/(1/2) + 2(1/2)/(1/4) = 2 + 4 = 6."),
 L(6, "6.8", 5, "ii", 109, "6.8", "Sum the following infinite series: 2 + 5/3 + 8/9 + 11/27 + …",
   "a = 2, d = 3, r = 1/3. S∞ = a/(1 − r) + dr/(1 − r)² = 2/(2/3) + 3(1/3)/(4/9) = 3 + 9/4 = 21/4."),
 L(6, "6.8", 6, "", 109, "6.8", "Show that 2^(1/2)·4^(1/4)·8^(1/8)·16^(1/16) … ∞ = 4.",
   "Product = 2^(1/2)·2^(2/4)·2^(3/8)·2^(4/16)… = 2^S with S = 1/2 + 2/2² + 3/2³ + … . S − S/2 = 1/2 + 1/2² + … = 1 ⇒ S = 2. Product = 2² = 4.", kind="descriptive"),
 L(6, "6.8", 7, "", 109, "6.8", "Show that √4·∜16·⁸√64·¹⁶√256 … ∞ = 16.",
   "Product = 2^(2/2)·2^(4/4)… in general the kth factor is (2²ᵏ)^(1/2ᵏ) = 2^(2k/2ᵏ). Exponent = 2(1/2 + 2/2² + 3/2³ + …) = 2(2) = 4. Product = 2⁴ = 16.", kind="descriptive"),
 L(6, "6.8", 8, "", 110, "6.8", "Sum to n terms the series 2 + 4x + 6x² + 8x³ + … where x ≠ 1",
   "S = 2(1 + 2x + 3x² + … + nxⁿ⁻¹). S − xS = 2(1 + x + … + xⁿ⁻¹) − 2nxⁿ = 2(1 − xⁿ)/(1 − x) − 2nxⁿ. "
   "S = 2[1 − (n + 1)xⁿ + nxⁿ⁺¹]/(1 − x)²."),
 L(6, "6.8", 9, "", 110, "6.8", "Find the sum to n terms of the series: (2n + 1)/(2n − 1) + 3((2n + 1)/(2n − 1))² + 5((2n + 1)/(2n − 1))³ + …",
   "Let y = (2n + 1)/(2n − 1), so 1 − y = −2/(2n − 1). S = y + 3y² + … + (2n − 1)yⁿ; S − yS = y + 2(y² + … + yⁿ) − (2n − 1)yⁿ⁺¹ "
   "= y + 2y²(1 − yⁿ⁻¹)/(1 − y) − (2n − 1)yⁿ⁺¹. Substituting y and simplifying: S = n(2n + 1)."),
 L(6, "6.8", 10, "", 110, "6.8", "Prove that 1 + 2(1 + 1/n) + 3(1 + 1/n)² + … to n terms = n².",
   "Let x = 1 + 1/n, so 1 − x = −1/n. S = 1 + 2x + … + nxⁿ⁻¹; (1 − x)S = (1 − xⁿ)/(1 − x) − nxⁿ = −n(1 − xⁿ) − nxⁿ = −n. "
   "So S = −n/(1 − x) = −n/(−1/n) = n².", kind="descriptive"),
 L(6, "6.8", 11, "", 110, "6.8", "Sum the series to n terms 2 + 5x + 8x² + 11x³ + … and deduce the sum to infinity if |x| < 1.",
   "Tₖ = (3k − 1)xᵏ⁻¹. S − xS = 2 + 3(x + … + xⁿ⁻¹) − (3n − 1)xⁿ ⇒ Sₙ = [2 + 3x(1 − xⁿ⁻¹)/(1 − x) − (3n − 1)xⁿ]/(1 − x) "
   "= 3[1 − (n + 1)xⁿ + nxⁿ⁺¹]/(1 − x)² − (1 − xⁿ)/(1 − x). For |x| < 1, xⁿ → 0 and nxⁿ → 0: S∞ = 3/(1 − x)² − 1/(1 − x) = (2 + x)/(1 − x)²."),

 # Exercise 6.9 (p. 113-114)
 D(6, "6.9", 1, "i", "6.9", "Find the 9th term of the H.P. 1/3, 1/5, 1/7, …"),
 S(6, "6.9", 1, "ii", 113, "6.9", "Find the 9th term of the harmonic sequence −1/5, −1/3, −1, …",
   "Reciprocals −5, −3, −1, … are in A.P. with d = 2. 9th term of A.P. = −5 + 8(2) = 11. So the 9th term of the H.P. is 1/11."),
 L(6, "6.9", 2, "i", 113, "6.9", "Insert five harmonic means between −2/5 and 2/13.",
   "Reciprocals: −5/2, A₁, …, A₅, 13/2 in A.P.: 13/2 = −5/2 + 6d ⇒ d = 3/2. A's: −1, 1/2, 2, 7/2, 5. H.Ms.: −1, 2, 1/2, 2/7, 1/5."),
 L(6, "6.9", 2, "ii", 113, "6.9", "Insert five harmonic means between 1/4 and 1/24.",
   "Reciprocals: 4, A₁, …, A₅, 24 in A.P.: 24 = 4 + 6d ⇒ d = 10/3. A's: 22/3, 32/3, 14, 52/3, 62/3. H.Ms.: 3/22, 3/32, 1/14, 3/52, 3/62."),
 S(6, "6.9", 3, "", 113, "6.9", "The first term of an H.P. is −1/3 and the fifth term is 1/5. Find its 9th term.",
   "Reciprocals: a₁ = −3, a₅ = 5 ⇒ 4d = 8, d = 2. a₉ = −3 + 16 = 13. 9th term of the H.P. = 1/13."),
 D(6, "6.9", 4, "", "6.9", "If 5 is the harmonic mean between 2 and b, find b."),
 S(6, "6.9", 5, "", 113, "6.9", "If the numbers 1/k, 1/(2k + 1) and 1/(4k − 1) are in harmonic sequence, find k.",
   "k, 2k + 1, 4k − 1 are in A.P. ⇒ 2(2k + 1) = k + 4k − 1 ⇒ 4k + 2 = 5k − 1 ⇒ k = 3."),
 L(6, "6.9", 6, "", 113, "6.9", "Find n so that (aⁿ⁺¹ + bⁿ⁺¹)/(aⁿ + bⁿ) may be H.M. between a and b.",
   "(aⁿ⁺¹ + bⁿ⁺¹)/(aⁿ + bⁿ) = 2ab/(a + b) ⇒ aⁿ⁺² + aⁿ⁺¹b + abⁿ⁺¹ + bⁿ⁺² = 2aⁿ⁺¹b + 2abⁿ⁺¹ ⇒ aⁿ⁺¹(a − b) = bⁿ⁺¹(a − b). "
   "For a ≠ b: (a/b)ⁿ⁺¹ = 1 ⇒ n + 1 = 0 ⇒ n = −1."),
 L(6, "6.9", 7, "", 113, "6.9", "If a², b² and c² are in A.P., show that a + b, c + a and b + c are in H.P.",
   "We must show 1/(a + b), 1/(c + a), 1/(b + c) are in A.P., i.e. 2/(c + a) = 1/(a + b) + 1/(b + c) ⇔ 2(a + b)(b + c) = (c + a)(a + 2b + c) "
   "⇔ 2b² = a² + c², which is given (a², b², c² in A.P.). Hence a + b, c + a, b + c are in H.P.", kind="descriptive"),
 S(6, "6.9", 8, "", 113, "6.9", "If the H.M. and A.M. between two numbers are 4 and 9/2 respectively, find the numbers.",
   "a + b = 9; H = 2ab/(a + b) = 4 ⇒ ab = 18. x² − 9x + 18 = 0 = (x − 6)(x − 3). The numbers are 6 and 3."),
 S(6, "6.9", 9, "", 113, "6.9", "If the (positive) G.M. and H.M. between two numbers are 4 and 16/5, find the numbers.",
   "ab = 16; 2ab/(a + b) = 16/5 ⇒ a + b = 10. x² − 10x + 16 = 0 = (x − 8)(x − 2). The numbers are 8 and 2."),
 L(6, "6.9", 10, "", 113, "6.9", "If (b + c − a)/a, (c + a − b)/b, (a + b − c)/c are in A.P., show that a, b, c are in H.P.",
   "Adding 2 to each term keeps an A.P.: (a + b + c)/a, (a + b + c)/b, (a + b + c)/c are in A.P. Dividing by a + b + c (≠ 0): 1/a, 1/b, 1/c are in A.P. Hence a, b, c are in H.P.", kind="descriptive"),
 L(6, "6.9", 11, "", 114, "6.9", "If a, b, c, d are in H.P., show that 3(a − b)(c − d) = (b − c)(a − d).",
   "1/a, 1/b, 1/c, 1/d are in A.P.: write 1/a = p, 1/b = p + t, 1/c = p + 2t, 1/d = p + 3t. Then a − b = ab(1/b − 1/a) = abt, c − d = cdt, b − c = bct, a − d = ad(3t). "
   "LHS = 3abcd t², RHS = bct·3adt = 3abcd t². Hence 3(a − b)(c − d) = (b − c)(a − d).", kind="descriptive"),
 L(6, "6.9", 12, "", 114, "6.9", "If between any two numbers there are inserted two A.Ms. A₁, A₂, two G.Ms. G₁, G₂ and two H.Ms. H₁, H₂; show that (A₁ + A₂)/(G₁G₂) = (H₁ + H₂)/(H₁H₂).",
   "Let the numbers be a, b. A₁ + A₂ = a + b (equidistant from the ends), G₁G₂ = ab. 1/H₁, 1/H₂ are the A.Ms. between 1/a and 1/b, so 1/H₁ + 1/H₂ = 1/a + 1/b. "
   "(H₁ + H₂)/(H₁H₂) = 1/H₁ + 1/H₂ = (a + b)/ab = (A₁ + A₂)/(G₁G₂).", kind="descriptive"),
 L(6, "6.9", 13, "", 114, "6.9", "The H.M. of two numbers is 4. The A.M., A and the G.M., G satisfy the relation 2A + G² = 27. Find the numbers.",
   "G² = AH = 4A. 2A + 4A = 27 ⇒ A = 9/2, G² = 18. a + b = 9, ab = 18 ⇒ (x − 6)(x − 3) = 0. The numbers are 6 and 3."),
 L(6, "6.9", 14, "", 114, "6.9", "First three of the four numbers a, b, c, d are in A.P., and the next three are in H.P., show that ad = bc.",
   "A.P.: a = 2b − c. H.P.: c = 2bd/(b + d) ⇒ c(b + d) = 2bd. Then ad = (2b − c)d = 2bd − cd = c(b + d) − cd = bc.", kind="descriptive"),
 L(6, "6.9", 15, "", 114, "6.9", "If a, b, c are in G.P., show that logₐx, log_b x, log_c x are in H.P.",
   "b² = ac ⇒ 2 logₓb = logₓa + logₓc, so logₓa, logₓb, logₓc are in A.P. Their reciprocals are logₐx, log_b x, log_c x (logₓa = 1/logₐx), so these are in H.P.", kind="descriptive"),
 S(6, "6.9", 16, "i", 114, "6.9", "If a, b, c are in H.P., show that (a − b)/(b − c) = a/c.",
   "b = 2ac/(a + c). a − b = a(a − c)/(a + c), b − c = c(a − c)/(a + c). Dividing: (a − b)/(b − c) = a/c."),
 S(6, "6.9", 16, "ii", 114, "6.9", "If a, b, c are in H.P., show that (a − c)² = (a + c)(a − 2b + c).",
   "b = 2ac/(a + c) ⇒ 2b(a + c) = 4ac. (a + c)(a − 2b + c) = (a + c)² − 2b(a + c) = (a + c)² − 4ac = (a − c)²."),
 S(6, "6.9", 17, "", 114, "6.9", "If 2 + x, 5 + x and 9 + x are in H.P., find the value of x.",
   "2/(5 + x) = 1/(2 + x) + 1/(9 + x) ⇒ 2(2 + x)(9 + x) = (5 + x)(11 + 2x) ⇒ 36 + 22x + 2x² = 55 + 21x + 2x² ⇒ x = 19. (Check: 21, 24, 28 have reciprocals in A.P.)"),
 L(6, "6.9", 18, "", 114, "6.9", "If the roots of the equation a(b − c)x² + b(c − a)x + c(a − b) = 0 are equal, prove that a, b, c are in H.P.",
   "The coefficients add to ab − ac + bc − ab + ac − bc = 0, so x = 1 is a root; the roots are equal, so both are 1 and their product is 1: c(a − b)/[a(b − c)] = 1 "
   "⇒ ca − cb = ab − ac ⇒ 2ac = b(a + c) ⇒ b = 2ac/(a + c). Hence a, b, c are in H.P.", kind="descriptive"),

 # Exercise 6.10 (p. 117)
 L(6, "6.10", 1, "i", 117, "6.10", f"{_S10} 1 × 3 + 2 × 5 + 3 × 7 + …",
   "Tₖ = k(2k + 1) = 2k² + k. Sₙ = 2·n(n + 1)(2n + 1)/6 + n(n + 1)/2 = n(n + 1)(4n + 5)/6."),
 L(6, "6.10", 1, "ii", 117, "6.10", f"{_S10} 1 × 5 + 2 × 8 + 3 × 11 + …",
   "Tₖ = k(3k + 2) = 3k² + 2k. Sₙ = n(n + 1)(2n + 1)/2 + n(n + 1) = n(n + 1)(2n + 3)/2."),
 L(6, "6.10", 1, "iii", 117, "6.10", f"{_S10} 1 × 2 + 2 × 5 + 3 × 8 + …",
   "Tₖ = k(3k − 1) = 3k² − k. Sₙ = n(n + 1)(2n + 1)/2 − n(n + 1)/2 = n²(n + 1)."),
 L(6, "6.10", 1, "iv", 117, "6.10", f"{_S10} 1 × 3 × 5 + 2 × 4 × 6 + 3 × 5 × 7 + …",
   "Tₖ = k(k + 2)(k + 4) = k³ + 6k² + 8k. Sₙ = [n(n + 1)/2]² + n(n + 1)(2n + 1) + 4n(n + 1) = n(n + 1)(n + 4)(n + 5)/4."),
 L(6, "6.10", 1, "v", 117, "6.10", f"{_S10} 1 × 2 × 4 + 2 × 3 × 7 + 3 × 4 × 10 + …",
   "Tₖ = k(k + 1)(3k + 1) = 3k³ + 4k² + k. Sₙ = 3[n(n + 1)/2]² + 4n(n + 1)(2n + 1)/6 + n(n + 1)/2 = n(n + 1)(n + 2)(9n + 7)/12."),
 S(6, "6.10", 1, "vi", 117, "6.10", f"{_S10} 2² + 4² + 6² + …",
   "Tₖ = (2k)² = 4k². Sₙ = 4·n(n + 1)(2n + 1)/6 = 2n(n + 1)(2n + 1)/3."),
 S(6, "6.10", 1, "vii", 117, "6.10", f"{_S10} 3² + 6² + 9² + …",
   "Tₖ = (3k)² = 9k². Sₙ = 9·n(n + 1)(2n + 1)/6 = 3n(n + 1)(2n + 1)/2."),
 L(6, "6.10", 1, "viii", 117, "6.10", f"{_S10} 4 × 1² + 7 × 2² + 10 × 3² + …",
   "Tₖ = (3k + 1)k² = 3k³ + k². Sₙ = 3[n(n + 1)/2]² + n(n + 1)(2n + 1)/6 = n(n + 1)(9n² + 13n + 2)/12."),
 L(6, "6.10", 1, "ix", 117, "6.10", f"{_S10} 3 + (3 + 7) + (3 + 7 + 11) + …",
   "Tₖ = 3 + 7 + … (k terms) = (k/2)[6 + 4(k − 1)] = 2k² + k. Sₙ = n(n + 1)(2n + 1)/3 + n(n + 1)/2 = n(n + 1)(4n + 5)/6."),
 L(6, "6.10", 1, "x", 117, "6.10", f"{_S10} 1² + (1² + 2²) + (1² + 2² + 3²) + …",
   "Tₖ = k(k + 1)(2k + 1)/6 = (2k³ + 3k² + k)/6. Sₙ = (1/6)[2(n(n + 1)/2)² + n(n + 1)(2n + 1)/2 + n(n + 1)/2] = n(n + 1)²(n + 2)/12."),
 L(6, "6.10", 2, "i", 117, "6.10", "Sum the series 1² − 2² + 3² − 4² + … + (2n − 1)² − (2n)².",
   "Pair the terms: (2k − 1)² − (2k)² = 1 − 4k. S = Σ(1 − 4k) for k = 1 to n = n − 2n(n + 1) = −n(2n + 1)."),
 L(6, "6.10", 2, "ii", 117, "6.10", "Sum the series 1²/1 + (1² + 2²)/2 + (1² + 2² + 3²)/3 + … to n terms.",
   "Tₖ = [k(k + 1)(2k + 1)/6]/k = (2k² + 3k + 1)/6. Sₙ = (1/6)[n(n + 1)(2n + 1)/3 + 3n(n + 1)/2 + n] = n(4n² + 15n + 17)/36."),
 L(6, "6.10", 3, "i", 117, "6.10", "Find the sum to n terms of the series whose nth term is 5n² + 2n + 3.",
   "Sₙ = 5Σk² + 2Σk + 3n = 5n(n + 1)(2n + 1)/6 + n(n + 1) + 3n = n(10n² + 21n + 29)/6."),
 L(6, "6.10", 3, "ii", 117, "6.10", "Find the sum to n terms of the series whose nth term is n² + 2n − 3.",
   "Sₙ = n(n + 1)(2n + 1)/6 + n(n + 1) − 3n = n(n − 1)(2n + 11)/6."),
 L(6, "6.10", 4, "i", 117, "6.10", "Given nth term of the series 3n² + 5n + 2, find the sum to 2n terms.",
   "S₂ₙ = 3Σk² + 5Σk + 2(2n) for k = 1 to 2n = 3·2n(2n + 1)(4n + 1)/6 + 5·2n(2n + 1)/2 + 4n = 2n(4n² + 8n + 5)."),
 L(6, "6.10", 4, "ii", 117, "6.10", "Given nth term of the series n² + n − 2, find the sum to 2n terms.",
   "S₂ₙ = 2n(2n + 1)(4n + 1)/6 + 2n(2n + 1)/2 − 4n = 4n(n + 2)(2n − 1)/3."),

 # Exercise 6.11 (p. 121-122)
 L(6, "6.11", 1, "", 121, "6.11", "A sum of Rs.10400 is paid off in 40 instalment such that each instalment is Rs.10 more than the preceding instalment. Calculate the value of the first instalment.",
   "A.P. with d = 10, n = 40, S₄₀ = 10400: (40/2)[2a + 39(10)] = 10400 ⇒ 2a + 390 = 520 ⇒ a = 65. First instalment Rs. 65."),
 S(6, "6.11", 2, "", 121, "6.11", "An investor invests Rs. 150000 at an annual compound interest rate of 6% for 8 years. Find the total amount will he get after 8 years.",
   "G.P. with r = 1.06: A = 150000(1.06)⁸ ≈ Rs. 239077.21."),
 L(6, "6.11", 3, "", 121, "6.11", "The population of a town is 4084101 at present and five years ago it was 3200000. Find its rate of increase if it increased geometrically.",
   "3200000r⁵ = 4084101 ⇒ r⁵ = 1.2762815625 = (1.05)⁵ ⇒ r = 1.05. Rate of increase = 5% per year."),
 L(6, "6.11", 4, "", 121, "6.11", "Determine the total worth of a yearly Rs. 5000 investment after 20 years if the interest rate is 5% compounded annually.",
   "Deposits at the start of each year grow to 5000(1.05)²⁰, 5000(1.05)¹⁹, …, 5000(1.05): a G.P. Total = 5000(1.05)[(1.05)²⁰ − 1]/0.05 ≈ Rs. 173596.26. "
   "(If each deposit is made at the end of the year: 5000[(1.05)²⁰ − 1]/0.05 ≈ Rs. 165329.77.)"),
 S(6, "6.11", 5, "i", 121, "6.11", "A water tank has a leakage. Each week, the tank loses 5 gallons of water due to the leakage. Initially, the tank is full and contains 2000 gallons. How many gallons are in the tank 20 weeks later?",
   "After n weeks the tank holds aₙ = 2000 − 5n (A.P., d = −5). a₂₀ = 2000 − 100 = 1900 gallons."),
 S(6, "6.11", 5, "ii", 121, "6.11", "A water tank has a leakage. Each week, the tank loses 5 gallons of water due to the leakage. Initially, the tank is full and contains 2000 gallons. How many weeks until the tank is half-full?",
   "2000 − 5n = 1000 ⇒ n = 200 weeks."),
 S(6, "6.11", 5, "iii", 121, "6.11", "A water tank has a leakage. Each week, the tank loses 5 gallons of water due to the leakage. Initially, the tank is full and contains 2000 gallons. How many weeks until the tank is empty?",
   "2000 − 5n = 0 ⇒ n = 400 weeks."),
 S(6, "6.11", 6, "i", 121, "6.11", "A drug company has manufactured 7 million doses of a vaccine to date. They promise additional production at a rate of 1.4 million doses/month over the next year. How many doses of the vaccine, in total, will have been produced after a year?",
   "A.P. with d = 1.4 million per month: after 12 months total = 7 + 12(1.4) = 23.8 million doses."),
 S(6, "6.11", 6, "ii", 121, "6.11", "A drug company has manufactured 7 million doses of a vaccine to date. They promise additional production at a rate of 1.4 million doses/month over the next year. The general term aₙ describes the total number of doses of the vaccine produced. Describe the meaning of the variable n in the context of this problem. Find the general term aₙ.",
   "n is the number of months from now (n = 0, 1, …, 12). aₙ = 7 + 1.4n million doses."),
 S(6, "6.11", 6, "iii", 121, "6.11", "A drug company has manufactured 7 million doses of a vaccine to date. They promise additional production at a rate of 1.4 million doses/month over the next year, and aₙ = total doses produced after n months. Find the value of a₁₀ and interpret its meaning in words.",
   "a₁₀ = 7 + 1.4(10) = 21 million: after 10 months a total of 21 million doses will have been produced."),
 S(6, "6.11", 7, "i", 121, "6.11", "At a toll booth, the number of vehicles passing through during the first minute is 100. Due to road congestion, each minute only 80% of the vehicles from the previous minute manage to pass. Represent the number of vehicles passing each minute as a sequence.",
   "G.P. with a₁ = 100, r = 0.8: 100, 80, 64, 51.2, …; aₙ = 100(0.8)ⁿ⁻¹."),
 S(6, "6.11", 7, "ii", 121, "6.11", "At a toll booth, the number of vehicles passing through during the first minute is 100. Due to road congestion, each minute only 80% of the vehicles from the previous minute manage to pass. Find the total number of vehicles that pass through in 15 minutes.",
   "S₁₅ = 100(1 − 0.8¹⁵)/(1 − 0.8) = 500(1 − 0.0352) ≈ 482.4, i.e. about 482 vehicles."),
 S(6, "6.11", 7, "iii", 121, "6.11", "At a toll booth, the number of vehicles passing through during the first minute is 100. Due to road congestion, each minute only 80% of the vehicles from the previous minute manage to pass. What is the maximum number of vehicles that can pass in the long run (as time t → ∞)?",
   "S∞ = 100/(1 − 0.8) = 500 vehicles."),
 L(6, "6.11", 8, "", 121, "6.11", "A sum of Rs. 5000 is invested at 8% simple interest per year. Calculate the interest at the end of each year. Do these interests form an A.P.? If so find the interest at the end of 20 years making use of this fact.",
   "Interest each year = 5000 × 8/100 = Rs. 400. Total interest at the end of years 1, 2, 3, … is 400, 800, 1200, …: an A.P. with a₁ = 400, d = 400. "
   "At the end of 20 years: a₂₀ = 400 + 19(400) = Rs. 8000. (The book prints \"inverted\" for \"invested\".)"),
 L(6, "6.11", 9, "", 122, "6.11", "A machine is purchased for Rs.20,000. Depreciates at 6% per annum for the first four years and after that 8% per annum for the next six years. Depreciation being calculated on diminishing value. Find the value of the machine after a period of 10 years.",
   "After 4 years: 20000(0.94)⁴ ≈ 15614.59. After 6 more years: 15614.59 × (0.92)⁶ ≈ Rs. 9468.22."),
 L(6, "6.11", 10, "", 122, "6.11", "Two cars start together in the same direction from the same place. The first goes with uniform speed of 20km/h. The second goes at a speed of 12km/h in the first hour and increases the speed by 1 km/h each succeeding hour. After how many hours will the second car overtake the first car if both cars go non-stop?",
   "In n hours the first car covers 20n km; the second covers 12 + 13 + … (n terms) = (n/2)[24 + (n − 1)] = n(n + 23)/2 km. "
   "n(n + 23)/2 = 20n ⇒ n + 23 = 40 ⇒ n = 17. The second car overtakes after 17 hours."),
 L(6, "6.11", 11, "", 122, "6.11", "150 workers were engaged to finish a piece of work in a certain number of days. Five workers dropped the second day, five more workers dropped the third day and so on. It takes 10 more days to finish the work now. Find the number of days in which the work was completed.",
   "Planned n days: work = 150n worker-days. Actual workers per day 150, 145, 140, … for n + 10 days: ((n + 10)/2)[300 − 5(n + 9)] = 150n "
   "⇒ (n + 10)(255 − 5n) = 300n ⇒ n² + 19n − 510 = 0 ⇒ (n − 15)(n + 34) = 0 ⇒ n = 15. The work was completed in 15 + 10 = 25 days."),
 S(6, "6.11", 12, "", 122, "6.11", "A radioactive product has a half life of 5 years. If the radioactivity level is 68 microcuries after 20 years. Determine the original level of radioactivity.",
   "20 years = 4 half-lives: 68 = A₀(1/2)⁴ ⇒ A₀ = 68 × 16 = 1088 microcuries."),
 S(6, "6.11", 13, "", 122, "6.11", "An object moving in a line is given an initial velocity of 4.5 m/s and a constant acceleration of 2.5 m/s². How long will it take the object to reach a velocity of 20m/s?",
   "The velocities form an A.P.: 20 = 4.5 + 2.5t ⇒ t = 15.5/2.5 = 6.2 s."),
 L(6, "6.11", 14, "", 122, "6.11", "In an integrated circuit with an initial current of 1080 mA, the temperature in the components decreases from 20% to 17% to 14%. Assuming that each temperature decrease is caused by a decrease in the initial current, what is the value of the current at fourth measurement?",
   "The decreases 20%, 17%, 14%, … form an A.P. with d = −3%, so the 4th decrease is 11%. Each is a decrease in the initial current 1080 mA: "
   "total decrease = (20 + 17 + 14 + 11)% = 62% of 1080 = 669.6 mA. Current at the 4th measurement = 1080 − 669.6 = 410.4 mA (= 1080 × 0.38)."),
 S(6, "6.11", 15, "", 122, "6.11", "Show that the amount of a certain sum of money at compound interest of r% per year for n years form a G.P.",
   "With principal P, the amounts at the end of years 1, 2, 3, … are P(1 + r/100), P(1 + r/100)², P(1 + r/100)³, … ; each is (1 + r/100) times the one before, so they form a G.P. with common ratio 1 + r/100."),
]

globals().update(split(ITEMS))
