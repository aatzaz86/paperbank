"""Federal Board Mathematics 9 (NBF Model Textbook, NCP 2022-23): units 1-4.
Rows: MCQ / MCQ_S = (sec, page, slo, question, [correct, wrong, wrong, wrong], why)
      SRQ (3 marks) / ERQ (6 marks) = (sec, page, slo, question, answer)
SLO codes are FBISE Assessment Framework codes without "M-09-". Answers are re-checked in scripts/check_fb_m9.py.
"""

U1 = dict(
MCQ=[
    ("1.1", 8, "A-01", "The symbol for zero ('sifr') was described in the book on Hindu numerals by:", ["Al-Khwarizmi", "Pythagoras", "Fibonacci", "Euclid"], "He wrote on the Hindu numerals."),
    ("1.1", 8, "A-01", "Babylonians used a number system with base:", ["60", "10", "2", "20"], "Sexagesimal; still used for time."),
    ("1.2", 9, "A-02", "The set of real numbers is the union of:", ["Rational and irrational numbers", "Natural and whole numbers", "Integers and whole numbers", "Even and odd numbers"], "R = Q ∪ Q′."),
    ("1.2", 9, "A-02", "Which of the following is an irrational number?", ["√2", "0.25", "3/4", "−5"], "Cannot be written as p/q."),
    ("1.2", 10, "A-02", "0.333... (recurring) is a:", ["Rational number", "Irrational number", "Natural number", "Integer"], "It equals 1/3."),
    ("1.2", 10, "A-02", "π is:", ["Irrational", "Rational", "An integer", "A whole number"], "Its decimal neither ends nor repeats."),
    ("1.3", 12, "A-03", "The property a + b = b + a is called the:", ["Commutative property of addition", "Associative property", "Distributive property", "Closure property"], "Order does not matter."),
    ("1.3", 12, "A-03", "The multiplicative inverse of 2/3 is:", ["3/2", "−2/3", "−3/2", "1"], "Product must be 1."),
    ("1.3", 12, "A-03", "The additive identity of real numbers is:", ["0", "1", "−1", "∞"], "a + 0 = a."),
    ("1.3", 13, "A-03", "If a > b and b > c then a > c. This is the:", ["Transitive property", "Trichotomy property", "Additive property", "Reflexive property"], "Inequality property."),
    ("1.4", 15, "A-04", "In ⁿ√a, the number n is called the:", ["Index", "Radicand", "Base", "Exponent of a"], "a is the radicand."),
    ("1.4", 15, "A-04", "The exponential form of ⁵√x³ is:", ["x^(3/5)", "x^(5/3)", "x^15", "x^(−3/5)"], "ⁿ√aᵐ = a^(m/n)."),
    ("1.5", 17, "A-04", "a⁰ (a ≠ 0) is equal to:", ["1", "0", "a", "Undefined"], "Zero exponent law."),
    ("1.5", 17, "A-04", "aᵐ × aⁿ =", ["a^(m+n)", "a^(mn)", "a^(m−n)", "(2a)^(m+n)"], "Product law."),
    ("1.5", 18, "A-04", "(a⁻²)³ =", ["a⁻⁶", "a⁻⁵", "a⁶", "a⁻¹"], "Power law."),
    ("1.5", 18, "A-04", "The value of 27^(2/3) is:", ["9", "18", "3", "81"], "(∛27)² = 3² = 9."),
    ("1.5", 18, "A-04", "The value of 16^(−1/2) is:", ["1/4", "4", "−4", "1/8"], "1/√16."),
    ("1.5", 19, "A-04", "√(x⁴y⁶) simplifies to:", ["x²y³", "x⁴y⁶", "x²y⁶", "xy"], "Halve each exponent."),
    ("1.6", 21, "A-09", "The temperature rises from −8 °C to 5 °C. The rise is:", ["13 °C", "3 °C", "−3 °C", "−13 °C"], "5 − (−8)."),
    ("1.6", 21, "A-09", "A bank balance of Rs. −1500 means:", ["The account is overdrawn by Rs. 1500", "Rs. 1500 is saved", "No money is owed", "A profit of Rs. 1500"], "Negative balance = debt."),
]
,
MCQ_S=[
    ("1.6", 21, "A-09", "A shopkeeper buys a toy for Rs. 450 and sells it for Rs. 405. His result as a rational number is:", ["−45 (a loss of Rs. 45)", "+45 (a gain)", "−855", "0"], "405 − 450."),
    ("1.6", 21, "A-09", "A share's price changed by +2.5, −4 and +1.25 rupees on three days. The total change is:", ["−0.25 rupees", "+7.75 rupees", "−7.75 rupees", "+0.25 rupees"], "2.5 − 4 + 1.25."),
    ("1.6", 22, "A-09", "A diver is 18 m below sea level (−18 m) and rises 7.5 m. His new position is:", ["−10.5 m", "−25.5 m", "10.5 m", "−11.5 m"], "−18 + 7.5."),
    ("1.5", 19, "A-04", "The side of a square field of area 2⁸ m² is:", ["2⁴ m = 16 m", "2² m", "2⁶ m", "2⁷ m"], "√(2⁸) = 2⁴."),
    ("1.6", 22, "A-09", "Ali deposits Rs. 5000, withdraws Rs. 7200 and deposits Rs. 1500. His balance is:", ["Rs. −700", "Rs. 700", "Rs. 13700", "Rs. −13700"], "5000 − 7200 + 1500."),
]
,
SRQ=[
    ("1.2", 9, "A-02", "Show that real numbers are the union of rational and irrational numbers. Give two examples of each.", "Every real number is either p/q (rational: 3/4, −5, 0.25, 0.333...) or cannot be written as p/q (irrational: √2, π); together they make R = Q ∪ Q′ and no real number is both."),
    ("1.2", 10, "A-02", "Express 0.4545... (recurring) as a fraction.", "Let x = 0.4545...; 100x = 45.4545...; 99x = 45; x = 45/99 = 5/11."),
    ("1.5", 18, "A-04", "Simplify (2187 a⁵ b¹⁷ / (a¹² b³))^(1/7).", "2187 = 3⁷, so the expression = (3⁷ a⁻⁷ b¹⁴)^(1/7) = 3 a⁻¹ b² = 3b²/a."),
    ("1.5", 18, "A-04", "Simplify (x³y⁻²)⁴ ÷ (x²y⁻³)².", "x¹²y⁻⁸ ÷ x⁴y⁻⁶ = x⁸y⁻² = x⁸/y²."),
    ("1.4", 15, "A-04", "Write in exponential form: (i) ⁴√x³ (ii) ∛(a²b) (iii) 1/√y", "(i) x^(3/4) (ii) a^(2/3) b^(1/3) (iii) y^(−1/2)."),
    ("1.5", 19, "A-04", "Evaluate (81/16)^(−3/4).", "(16/81)^(3/4) = ((2/3)⁴)^(3/4) = (2/3)³ = 8/27."),
    ("1.3", 12, "A-03", "Name the property used in each: (i) 3(x + 2) = 3x + 6 (ii) (a + b) + c = a + (b + c) (iii) a × 1 = a", "(i) Distributive property (ii) Associative property of addition (iii) Multiplicative identity."),
    ("1.6", 22, "A-09", "The temperature in Murree was −4 °C at 6 am and rose 2.5 °C every hour. What was it at 10 am?", "4 hours × 2.5 = 10 °C rise; −4 + 10 = 6 °C."),
    ("1.5", 18, "A-04", "Simplify 2^(n+2) × 4^(n−1) ÷ 8^(n−1).", "2^(n+2) × 2^(2n−2) ÷ 2^(3n−3) = 2^(n+2+2n−2−3n+3) = 2³ = 8."),
]
,
ERQ=[
    ("1.5", 17, "A-04", "(a) State the laws of exponents. (b) Simplify (x^(a+b))^(a−b) × (x^(b+c))^(b−c) × (x^(c+a))^(c−a). (c) Evaluate (27)^(2/3) × (16)^(−1/4).",
     "(a) aᵐaⁿ = a^(m+n); aᵐ/aⁿ = a^(m−n); (aᵐ)ⁿ = a^(mn); (ab)ⁿ = aⁿbⁿ; a⁰ = 1; a⁻ⁿ = 1/aⁿ. (b) Exponent = a² − b² + b² − c² + c² − a² = 0, so the value is x⁰ = 1. (c) 9 × 1/2 = 9/2."),
    ("1.2", 9, "A-02", "(a) Draw a chart of the subsets of real numbers. (b) Express 0.272727... and 1.2333... as fractions. (c) Represent −2.5 and √2 approximately on a number line.",
     "(a) R → Q (integers → negative, whole → natural; non-integer fractions) and Q′. (b) 27/99 = 3/11; x = 1.2333..., 10x = 12.333..., 100x = 123.333..., 90x = 111, x = 37/30. (c) −2.5 halfway between −3 and −2; √2 ≈ 1.41 between 1 and 2."),
    ("1.6", 21, "A-09", "(a) A trader made a profit of Rs. 1200 on Monday, a loss of Rs. 750 on Tuesday and a loss of Rs. 900 on Wednesday. Find his net result. (b) Temperature at Kalam fell from 3 °C to −9 °C. Find the change. (c) Explain how negative numbers are used in banking.",
     "(a) 1200 − 750 − 900 = −450: a net loss of Rs. 450. (b) −9 − 3 = −12 °C (a fall of 12 °C). (c) Deposits are positive, withdrawals negative; a negative balance shows money owed (overdraft)."),
    ("1.5", 19, "A-04", "(a) Simplify ((a²b⁻³)/(a⁻¹b²))^(−2). (b) Show that (x^a/x^b)^(a+b) × (x^b/x^c)^(b+c) × (x^c/x^a)^(c+a) = 1. (c) Find the value of (0.008)^(−2/3).",
     "(a) (a³b⁻⁵)⁻² = a⁻⁶b¹⁰ = b¹⁰/a⁶. (b) Exponent = (a²−b²) + (b²−c²) + (c²−a²) = 0, so x⁰ = 1. (c) 0.008 = (0.2)³, so (0.2)⁻² = 25."),
]
)

U2 = dict(
MCQ=[
    ("2.1", 27, "A-05", "The scientific notation of 150 million kilometres is:", ["1.5 × 10⁸ km", "1.5 × 10⁶ km", "15 × 10⁷ km", "1.5 × 10⁹ km"], "150,000,000 = 1.5 × 10⁸."),
    ("2.1", 27, "A-05", "0.000357 in scientific notation is:", ["3.57 × 10⁻⁴", "3.57 × 10⁻³", "357 × 10⁻⁶", "0.357 × 10⁻³"], "Move the decimal 4 places."),
    ("2.1", 27, "A-05", "6.02 × 10⁵ in ordinary form is:", ["602000", "60200", "6020000", "0.0000602"], "Move the decimal 5 places right."),
    ("2.2", 29, "A-06", "If aˣ = N then x is called the:", ["Logarithm of N to the base a", "Antilogarithm of N", "Base", "Characteristic"], "x = logₐN."),
    ("2.2", 29, "A-06", "log₂ 8 =", ["3", "4", "2", "8"], "2³ = 8."),
    ("2.2", 29, "A-06", "logₐ 1 =", ["0", "1", "a", "Undefined"], "a⁰ = 1."),
    ("2.2", 29, "A-06", "logₐ a =", ["1", "0", "a", "10"], "a¹ = a."),
    ("2.3", 31, "A-07", "Logarithms to the base 10 are called:", ["Common logarithms", "Natural logarithms", "Binary logarithms", "Antilogarithms"], "Also called Briggs' logarithms."),
    ("2.3", 32, "A-07", "Logarithms to the base e are called:", ["Natural logarithms", "Common logarithms", "Decimal logarithms", "Scientific logarithms"], "ln x, e ≈ 2.718."),
    ("2.3", 32, "A-07", "The integral part of the common logarithm of a number is its:", ["Characteristic", "Mantissa", "Antilog", "Base"], "The decimal part is the mantissa."),
    ("2.3", 32, "A-07", "The characteristic of log 4567 is:", ["3", "4", "2", "1"], "4 digits → 4 − 1."),
    ("2.3", 32, "A-07", "The characteristic of log 0.0045 is:", ["3̄ (−3)", "2̄ (−2)", "−4", "3"], "Two zeros after the decimal → −3."),
    ("2.4", 36, "A-08", "log(mn) =", ["log m + log n", "log m × log n", "log m − log n", "n log m"], "Product law."),
    ("2.4", 36, "A-08", "log(m/n) =", ["log m − log n", "log m ÷ log n", "log m + log n", "log n − log m"], "Quotient law."),
    ("2.4", 37, "A-08", "log mⁿ =", ["n log m", "log (nm)", "(log m)ⁿ", "log m + n"], "Power law."),
    ("2.4", 37, "A-08", "log₁₀ 1000 =", ["3", "4", "100", "2"], "10³ = 1000."),
    ("2.4", 37, "A-08", "log 2 + log 5 =", ["1", "log 7", "log 2.5", "0"], "log 10 = 1."),
]
,
MCQ_S=[
    ("2.5", 40, "A-08", "Sound level L = 10 log(I/I₀) decibels. A machine produces intensity 1000 I₀. Its sound level is:", ["30 dB", "3 dB", "1000 dB", "300 dB"], "10 × log 1000 = 30."),
    ("2.5", 40, "A-08", "The magnitude of one earthquake is 2 more than another on the Richter scale. Its intensity is:", ["100 times greater", "2 times greater", "20 times greater", "1000 times greater"], "10² = 100."),
    ("2.1", 27, "A-05", "The mass of an electron is 0.000000000000000000000000000000911 kg. In scientific notation it is:", ["9.11 × 10⁻³¹ kg", "9.11 × 10⁻³⁰ kg", "911 × 10⁻³⁰ kg", "9.11 × 10³¹ kg"], "Decimal moves 31 places."),
]
,
SRQ=[
    ("2.2", 29, "A-06", "Define logarithm. Convert 3⁴ = 81 into logarithmic form and log₅ 125 = 3 into exponential form.", "If aˣ = N (a > 0, a ≠ 1) then x = logₐN. 3⁴ = 81 → log₃ 81 = 4; log₅ 125 = 3 → 5³ = 125."),
    ("2.3", 32, "A-07", "Differentiate between common and natural logarithms.", "Common logarithms have base 10 (log x), used with tables for calculations; natural logarithms have base e ≈ 2.718 (ln x), used in growth/decay and science."),
    ("2.4", 36, "A-08", "Prove that logₐ(mn) = logₐm + logₐn.", "Let logₐm = x, logₐn = y; then m = aˣ, n = aʸ, mn = a^(x+y), so logₐ(mn) = x + y = logₐm + logₐn."),
    ("2.4", 37, "A-08", "Expand using laws of logarithms: log(x³y²/z).", "3 log x + 2 log y − log z."),
    ("2.4", 37, "A-08", "Write as a single logarithm: 2 log 3 + log 4 − log 6.", "log 9 + log 4 − log 6 = log (36/6) = log 6."),
    ("2.5", 40, "A-08", "L = 10 log(I/I₀). A machine produces intensity 1000 I₀. Find L.", "L = 10 log(1000) = 10 × 3 = 30 decibels."),
    ("2.2", 29, "A-06", "Find x: (i) log₃ x = 4 (ii) logₓ 64 = 3 (iii) log₂ 32 = x", "(i) x = 3⁴ = 81 (ii) x³ = 64, x = 4 (iii) 2ˣ = 32, x = 5."),
    ("2.1", 27, "A-05", "Write in scientific notation: (i) 0.00072 (ii) 5,430,000 (iii) 93 million.", "(i) 7.2 × 10⁻⁴ (ii) 5.43 × 10⁶ (iii) 9.3 × 10⁷."),
    ("2.5", 41, "A-08", "A population grows as P = P₀(1.02)ᵗ. Use logarithms to write t when P = 2P₀.", "2 = 1.02ᵗ → t = log 2 / log 1.02 ≈ 0.3010 / 0.0086 ≈ 35 years."),
]
,
ERQ=[
    ("2.4", 36, "A-08", "(a) State and prove the quotient law of logarithms. (b) Simplify log 25 + log 4 − log 10. (c) If log 2 = 0.3010 and log 3 = 0.4771, find log 12 and log 1.5.",
     "(a) logₐ(m/n) = logₐm − logₐn; let m = aˣ, n = aʸ, m/n = a^(x−y). (b) log(100/10) = log 10 = 1. (c) log 12 = 2 log 2 + log 3 = 1.0791; log 1.5 = log 3 − log 2 = 0.1761."),
    ("2.3", 32, "A-07", "(a) What are characteristic and mantissa? (b) Write the characteristics of log 567.8, log 0.0912 and log 8. (c) Differentiate between common and natural logarithms.",
     "(a) Integral and decimal parts of a common logarithm. (b) 2, 2̄ (−2), 0. (c) Common: base 10; natural: base e ≈ 2.718."),
    ("2.5", 40, "A-08", "(a) Sound level L = 10 log(I/I₀). Find L for I = 10⁶ I₀. (b) How many times more intense is a 90 dB sound than a 60 dB sound? (c) Express 0.0000025 and 4.8 × 10⁵ in ordinary/scientific form.",
     "(a) 10 × 6 = 60 dB. (b) 30 dB difference → 10³ = 1000 times. (c) 2.5 × 10⁻⁶; 480000."),
]
)

U3 = dict(
MCQ=[
    ("3.1", 46, "A-10", "Mathematics can be described as the study of:", ["Patterns, structures and relationships", "Only numbers", "Only shapes", "Only calculations"], "Unit 3 opening idea."),
    ("3.2", 47, "A-11", "If A ⊆ B and B ⊆ A, then:", ["A = B", "A ∩ B = ∅", "A ∪ B = ∅", "A is empty"], "Each contains the other."),
    ("3.2", 48, "A-11", "Two sets with no common element are called:", ["Disjoint sets", "Overlapping sets", "Equal sets", "Equivalent sets"], "A ∩ B = ∅."),
    ("3.2", 48, "A-11", "If A = {1, 2, 3} and B = {3, 4}, then A ∩ B =", ["{3}", "{1, 2, 3, 4}", "{1, 2}", "∅"], "Common element."),
    ("3.2", 48, "A-11", "If A = {1, 2, 3} and B = {3, 4}, then A − B =", ["{1, 2}", "{4}", "{3}", "{1, 2, 4}"], "In A but not in B."),
    ("3.2", 49, "A-11", "The complement of A in universal set U is:", ["U − A", "A − U", "A ∩ U", "A ∪ U"], "A′ = U − A."),
    ("3.3", 52, "A-13", "A ∪ (B ∪ C) = (A ∪ B) ∪ C is the:", ["Associative law of union", "Commutative law", "Distributive law", "De Morgan's law"], "Grouping does not matter."),
    ("3.3", 53, "A-13", "A ∩ (B ∪ C) =", ["(A ∩ B) ∪ (A ∩ C)", "(A ∪ B) ∩ (A ∪ C)", "A ∪ B ∪ C", "(A ∩ B) ∩ C"], "Distributive law."),
    ("3.3", 54, "A-13", "(A ∪ B)′ =", ["A′ ∩ B′", "A′ ∪ B′", "A ∩ B", "A ∪ B′"], "De Morgan's law."),
    ("3.5", 60, "A-15", "If A = {1, 2} and B = {a, b, c}, the number of elements in A × B is:", ["6", "5", "2", "8"], "2 × 3."),
    ("3.5", 60, "A-15", "(1, 2) = (2, 1) is:", ["False, ordered pairs depend on order", "True", "True only for sets", "Undefined"], "Order matters."),
    ("3.5", 61, "A-15", "A relation from A to B is any:", ["Subset of A × B", "Element of A", "Subset of A only", "Union of A and B"], "Binary relation."),
    ("3.5", 62, "A-15", "The set of first elements of the ordered pairs of a relation is its:", ["Domain", "Range", "Codomain", "Image"], "Second elements form the range."),
    ("3.5", 62, "A-15", "For R = {(1, 2), (2, 4), (3, 6)}, the range is:", ["{2, 4, 6}", "{1, 2, 3}", "{1, 2, 3, 4, 6}", "{(1, 2)}"], "Second elements."),
    ("3.6", 64, "A-16", "A relation can be represented by:", ["Ordered pairs, a table or a graph", "Only a table", "Only a graph", "Only a Venn diagram"], "Three forms."),
]
,
MCQ_S=[
    ("3.4", 56, "A-14", "In a class of 40, 25 play cricket, 20 play hockey and 10 play both. How many play neither?", ["5", "15", "10", "0"], "40 − (25 + 20 − 10)."),
    ("3.4", 56, "A-14", "In a class of 40, 25 play cricket, 20 play hockey and 10 play both. How many play only cricket?", ["15", "25", "10", "35"], "25 − 10."),
    ("3.4", 57, "A-14", "Of 100 shoppers, 60 bought fruit, 50 bought vegetables and 30 bought both. How many bought at least one?", ["80", "110", "70", "30"], "60 + 50 − 30."),
    ("3.4", 57, "A-14", "In a survey, 20 like tea (T), 15 like coffee (C), 10 like juice (J); 5 like T and C, 4 like C and J, 3 like T and J, 2 like all three. How many like at least one drink?", ["35", "45", "30", "40"], "20+15+10−5−4−3+2."),
    ("3.4", 57, "A-14", "In the drinks survey above (T 20, C 15, J 10, T∩C 5, C∩J 4, T∩J 3, all 2), how many like only tea?", ["14", "12", "15", "20"], "20 − 5 − 3 + 2."),
    ("3.4", 58, "A-14", "A music playlist has 30 songs: 18 Urdu, 15 by female singers and 8 Urdu songs by female singers. How many songs are neither Urdu nor by female singers?", ["5", "7", "13", "3"], "30 − (18 + 15 − 8)."),
    ("3.4", 58, "A-14", "A mall classifies 50 products: 30 are imported, 25 are on sale, 12 are both. How many are imported but not on sale?", ["18", "13", "30", "43"], "30 − 12."),
    ("3.5", 61, "A-15", "R = {(2, 4), (3, 9), (4, 16), (5, 25)}. The rule linking each pair (x, y) is:", ["y = x²", "y = 2x", "y = x + 2", "y = x³"], "4 = 2², 9 = 3²..."),
]
,
SRQ=[
    ("3.3", 52, "A-13", "If A = {1, 2, 3, 4}, B = {3, 4, 5} and C = {4, 5, 6}, verify A ∩ (B ∩ C) = (A ∩ B) ∩ C.", "B ∩ C = {4, 5}, A ∩ (B ∩ C) = {4}. A ∩ B = {3, 4}, (A ∩ B) ∩ C = {4}. Both are {4}."),
    ("3.3", 54, "A-13", "If U = {1, ..., 8}, A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, verify De Morgan's law (A ∪ B)′ = A′ ∩ B′.", "A ∪ B = {1,...,6}, (A ∪ B)′ = {7, 8}. A′ = {5, 6, 7, 8}, B′ = {1, 2, 7, 8}, A′ ∩ B′ = {7, 8}. Verified."),
    ("3.5", 62, "A-15", "R = {(2, 4), (3, 9), (4, 16), (5, 25)}. (a) Find its domain and range. (b) Identify the rule.", "(a) Domain {2, 3, 4, 5}; range {4, 9, 16, 25}. (b) y = x²."),
    ("3.5", 60, "A-15", "If A = {a, b} and B = {1, 2, 3}, find A × B and B × A. Are they equal?", "A × B = {(a,1),(a,2),(a,3),(b,1),(b,2),(b,3)}; B × A = {(1,a),(2,a),(3,a),(1,b),(2,b),(3,b)}. Not equal, since ordered pairs differ."),
    ("3.4", 56, "A-14", "In a school of 120 students, 70 take Computer, 60 take Biology and 25 take both. How many take neither?", "n(C ∪ B) = 70 + 60 − 25 = 105; neither = 120 − 105 = 15."),
    ("3.2", 48, "A-11", "Differentiate between overlapping, disjoint sets and subsets with Venn diagrams.", "Overlapping: some common elements (circles intersect). Disjoint: no common element (separate circles). Subset: every element of A is in B (A's circle inside B's)."),
    ("3.6", 64, "A-16", "Represent the relation R = {(x, y) : y = x + 1, x ∈ {0, 1, 2, 3}} as ordered pairs and a table.", "R = {(0,1), (1,2), (2,3), (3,4)}; table x: 0 1 2 3 / y: 1 2 3 4; graph: points on a straight line."),
    ("3.1", 46, "A-10", "Why is mathematics called the study of patterns, structures and relationships? Give an example.", "Mathematics finds regularities (patterns) such as 2, 4, 6, 8, describes their structure (even numbers = 2n) and the relationships between quantities (y = 2x), which can be used to predict."),
]
,
ERQ=[
    ("3.3", 52, "A-13", "If A = {1, 2, 3}, B = {2, 3, 4} and C = {3, 4, 5}, verify analytically: (a) A ∪ (B ∪ C) = (A ∪ B) ∪ C (b) A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) (c) A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).",
     "(a) B ∪ C = {2,3,4,5}, LHS = {1,2,3,4,5}; A ∪ B = {1,2,3,4}, RHS = {1,2,3,4,5}. (b) LHS = A ∩ {2,3,4,5} = {2,3}; A ∩ B = {2,3}, A ∩ C = {3}, RHS = {2,3}. (c) B ∩ C = {3,4}, LHS = {1,2,3,4}; A ∪ B = {1,2,3,4}, A ∪ C = {1,2,3,4,5}, RHS = {1,2,3,4}."),
    ("3.4", 57, "A-14", "In a survey of 100 people, 50 read newspaper A, 40 read B, 30 read C, 15 read A and B, 12 read B and C, 10 read A and C and 5 read all three. (a) Draw a Venn diagram. (b) How many read at least one? (c) How many read only A?",
     "(a) Centre 5; A∩B only 10, B∩C only 7, A∩C only 5; only A 30, only B 18, only C 13. (b) 50 + 40 + 30 − 15 − 12 − 10 + 5 = 88. (c) 50 − 15 − 10 + 5 = 30."),
    ("3.5", 60, "A-15", "Let A = {1, 2, 3} and B = {2, 4, 6}. (a) Find A × B. (b) Write the relation R = {(a, b) ∈ A × B : b = 2a}. (c) Find the domain and range of R and draw its graph.",
     "(a) 9 ordered pairs (1,2),(1,4),(1,6),(2,2),(2,4),(2,6),(3,2),(3,4),(3,6). (b) R = {(1,2),(2,4),(3,6)}. (c) Domain {1,2,3}, range {2,4,6}; points on the line y = 2x."),
    ("3.3", 54, "A-13", "U = {1, 2, ..., 10}, A = {2, 4, 6, 8}, B = {1, 2, 3, 4}. (a) Find A ∪ B, A ∩ B, A − B. (b) Verify (A ∩ B)′ = A′ ∪ B′. (c) Show the sets in a Venn diagram.",
     "(a) {1,2,3,4,6,8}; {2,4}; {6,8}. (b) (A ∩ B)′ = {1,3,5,6,7,8,9,10}; A′ = {1,3,5,7,9,10}, B′ = {5,...,10}, A′ ∪ B′ = {1,3,5,6,7,8,9,10}. (c) Two overlapping circles with 2, 4 in the overlap."),
]
)

U4 = dict(
MCQ=[
    ("4.1", 70, "A-18", "Factorize: x² − 9", ["(x − 3)(x + 3)", "(x − 3)²", "(x + 9)(x − 1)", "(x − 9)(x + 1)"], "Difference of squares."),
    ("4.1", 71, "A-18", "Factorize: x² + 5x + 6", ["(x + 2)(x + 3)", "(x + 1)(x + 6)", "(x − 2)(x − 3)", "(x + 5)(x + 1)"], "2 + 3 = 5, 2 × 3 = 6."),
    ("4.1", 72, "A-18", "Factorize: 2x² + 7x + 3", ["(2x + 1)(x + 3)", "(2x + 3)(x + 1)", "(x + 7)(2x + 3)", "(2x − 1)(x − 3)"], "Split 7x = 6x + x."),
    ("4.1", 73, "A-18", "a⁴ + a²b² + b⁴ =", ["(a² + ab + b²)(a² − ab + b²)", "(a² + b²)²", "(a² − b²)²", "(a + b)⁴"], "Add and subtract a²b²."),
    ("4.1", 74, "A-18", "a³ + b³ =", ["(a + b)(a² − ab + b²)", "(a + b)(a² + ab + b²)", "(a + b)³", "(a − b)(a² + ab + b²)"], "Sum of cubes."),
    ("4.1", 74, "A-18", "a³ − 3a²b + 3ab² − b³ =", ["(a − b)³", "(a + b)³", "a³ − b³", "(a − b)(a² + b²)"], "Cube of a difference."),
    ("4.1", 74, "A-18", "Factorize: 8x³ − 27", ["(2x − 3)(4x² + 6x + 9)", "(2x − 3)³", "(2x + 3)(4x² − 6x + 9)", "(8x − 27)(x + 1)"], "a³ − b³ with a = 2x, b = 3."),
    ("4.2", 78, "A-18", "If (x − 2) is a factor of x² + kx − 6, then k =", ["1", "−1", "3", "−5"], "4 + 2k − 6 = 0."),
    ("4.2", 77, "A-18", "The remainder when x³ − 2x + 5 is divided by (x − 1) is:", ["4", "2", "6", "0"], "1 − 2 + 5."),
    ("4.3", 82, "A-19", "The HCF of 12x²y and 18xy² is:", ["6xy", "36x²y²", "6x²y²", "3xy"], "Common factors."),
    ("4.3", 82, "A-19", "The LCM of 12x²y and 18xy² is:", ["36x²y²", "6xy", "216x³y³", "36xy"], "Highest powers."),
    ("4.3", 84, "A-19", "For two polynomials p and q, HCF × LCM =", ["p × q", "p + q", "p − q", "p ÷ q"], "Basic relation."),
    ("4.3", 83, "A-19", "The HCF of x² − 4 and x² + 4x + 4 is:", ["x + 2", "x − 2", "(x + 2)²", "x² − 4"], "(x−2)(x+2) and (x+2)²."),
    ("4.4", 89, "A-20", "The square root of x² + 6x + 9 is:", ["±(x + 3)", "x + 9", "x − 3", "±(x + 9)"], "(x + 3)²."),
    ("4.4", 89, "A-20", "The square root of 4x² − 12xy + 9y² is:", ["±(2x − 3y)", "±(2x + 3y)", "4x − 9y", "2x − 9y"], "(2x − 3y)²."),
    ("4.4", 90, "A-20", "The square root of 9a⁴b² is:", ["±3a²b", "±9a²b", "±3a⁴b²", "±3ab"], "Halve exponents, √9 = 3."),
]
,
MCQ_S=[
    ("4.5", 93, "A-21", "A rectangle has area x² + 7x + 12 m² and length (x + 4) m. Its width is:", ["(x + 3) m", "(x + 4) m", "(x + 12) m", "(x − 3) m"], "x² + 7x + 12 = (x + 3)(x + 4)."),
    ("4.5", 93, "A-21", "A square plot has area 4x² + 20x + 25 m². Its side is:", ["(2x + 5) m", "(4x + 5) m", "(2x + 25) m", "(x + 5) m"], "(2x + 5)²."),
    ("4.5", 94, "A-21", "A box has volume x³ + 6x² + 11x + 6 cm³ and height (x + 1) cm. The product of its length and width is:", ["x² + 5x + 6 cm²", "x² + 6x + 11 cm²", "x² + 7x + 6 cm²", "x² + 5x cm²"], "Divide by (x + 1)."),
]
,
SRQ=[
    ("4.1", 73, "A-18", "Factorize x⁴ + 4y⁴.", "x⁴ + 4x²y² + 4y⁴ − 4x²y² = (x² + 2y²)² − (2xy)² = (x² + 2xy + 2y²)(x² − 2xy + 2y²)."),
    ("4.1", 72, "A-18", "Factorize 6x² − 7x − 3.", "6x² − 9x + 2x − 3 = 3x(2x − 3) + 1(2x − 3) = (2x − 3)(3x + 1)."),
    ("4.1", 75, "A-18", "Factorize (x + 1)(x + 2)(x + 3)(x + 4) − 24.", "[(x+1)(x+4)][(x+2)(x+3)] − 24 = (x² + 5x + 4)(x² + 5x + 6) − 24. Let y = x² + 5x: (y+4)(y+6) − 24 = y² + 10y = y(y + 10) = x(x + 5)(x² + 5x + 10)."),
    ("4.1", 74, "A-18", "Factorize 27x³ + 64y³.", "(3x)³ + (4y)³ = (3x + 4y)(9x² − 12xy + 16y²)."),
    ("4.2", 79, "A-18", "Using the factor theorem, factorize x³ − 6x² + 11x − 6.", "x = 1 gives 0, so (x − 1) is a factor; dividing gives x² − 5x + 6 = (x − 2)(x − 3). Answer (x − 1)(x − 2)(x − 3)."),
    ("4.5", 94, "A-21", "A box has volume x³ + 6x² + 11x + 6 cm³ and height (x + 1) cm. Find the product of its length and width.", "(x³ + 6x² + 11x + 6) ÷ (x + 1) = x² + 5x + 6 cm² (= (x + 2)(x + 3))."),
    ("4.3", 83, "A-19", "Find the HCF and LCM of x² − 5x + 6 and x² − 9.", "x² − 5x + 6 = (x − 2)(x − 3); x² − 9 = (x − 3)(x + 3). HCF = x − 3; LCM = (x − 2)(x − 3)(x + 3)."),
    ("4.4", 90, "A-20", "Find the square root of x⁴ + 4x³ + 6x² + 4x + 1.", "(x² + 2x + 1)² = x⁴ + 4x³ + 6x² + 4x + 1, so the root is ±(x² + 2x + 1) = ±(x + 1)²."),
    ("4.3", 85, "A-19", "Simplify 1/(x − 2) − 1/(x + 2) using the LCM.", "[(x + 2) − (x − 2)] / (x² − 4) = 4/(x² − 4)."),
    ("4.4", 90, "A-20", "Find the square root of 9x² + 30xy + 25y² by factorization.", "9x² + 30xy + 25y² = (3x + 5y)², so the square root is ±(3x + 5y)."),
]
,
ERQ=[
    ("4.3", 84, "A-19", "A = 12x³y²(x² − 9) and B = 18x²y³(2x² + 5x − 3). (a) Factorize both completely. (b) Find their HCF and LCM. (c) Verify A × B = HCF × LCM.",
     "(a) A = 2²·3·x³y²(x − 3)(x + 3); B = 2·3²·x²y³(2x − 1)(x + 3). (b) HCF = 6x²y²(x + 3); LCM = 36x³y³(x − 3)(x + 3)(2x − 1). (c) HCF × LCM = 216x⁵y⁵(x − 3)(x + 3)²(2x − 1) = A × B."),
    ("4.1", 71, "A-18", "Factorize: (a) x² + 11x + 24 (b) 3x² − 10x + 8 (c) x³ + 3x²y + 3xy² + y³ − 8z³.",
     "(a) (x + 3)(x + 8). (b) (3x − 4)(x − 2). (c) (x + y)³ − (2z)³ = (x + y − 2z)[(x + y)² + 2z(x + y) + 4z²]."),
    ("4.4", 89, "A-20", "(a) Find the square root of x² + 1/x² + 2 by factorization. (b) Find by division the square root of 4x⁴ − 12x³ + 25x² − 24x + 16. (c) For what value of k is x² + 8x + k a perfect square?",
     "(a) (x + 1/x)², root ±(x + 1/x). (b) ±(2x² − 3x + 4). (c) k = (8/2)² = 16."),
    ("4.2", 78, "A-18", "(a) State the remainder theorem. (b) Find the remainder when 2x³ + 3x² − 4x + 1 is divided by (x + 2). (c) Show that (x − 3) is a factor of x³ − 4x² + x + 6 and factorize it.",
     "(a) When p(x) is divided by (x − a) the remainder is p(a). (b) p(−2) = −16 + 12 + 8 + 1 = 5. (c) p(3) = 27 − 36 + 3 + 6 = 0; x³ − 4x² + x + 6 = (x − 3)(x² − x − 2) = (x − 3)(x − 2)(x + 1)."),
]
)
