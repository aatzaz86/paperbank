# Class 9 Mathematics (Punjab, PCTB new curriculum; 2025-26 English medium; 2027 exam) - draft questions, chapters 1-6.
# Original questions in the style of the textbook exercises. Page = printed page number.
# ALP 2026-27 removals avoided: 1.1 intro (p1-3), 1.3 applications (temperature, profit and loss); 2.4 laws of logarithm and applications;
# 3.1 intro, 3.3 relations and functions; 4.3 square root of expressions and real-world factorization; 5.3 feasible solution; 6.6 elevation and depression.
# Long part (a) = 4 marks, part (b) = 4 marks. Numerical answers are checked in scripts/check_math9.py.

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind="numerical"):
    return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans, kind=kind)

MCQ = [
 # ---- Chapter 1: Real Numbers
 M(1, "1.1", 3, "easy", "Which of the following is an irrational number?", ["0.25", "√16", "√7", "3/4"], 2, "√7 cannot be written as p/q."),
 M(1, "1.1", 4, "easy", "The decimal 0.333… is equal to:", ["1/3", "3/10", "33/100", "3"], 0, "Recurring decimal 0.333… = 1/3."),
 M(1, "1.1", 4, "medium", "A terminating decimal represents a:", ["rational number", "irrational number", "surd", "imaginary number"], 0, "Terminating decimals are rational."),
 M(1, "1.1", 5, "medium", "π is a/an:", ["natural number", "rational number", "irrational number", "integer"], 2, "Its decimal is non-terminating and non-recurring."),
 M(1, "1.1.5", 6, "easy", "For real numbers a and b, a + b = b + a is the:", ["associative property", "commutative property of addition", "distributive property", "identity property"], 1, "Order does not matter."),
 M(1, "1.1.5", 7, "easy", "The additive inverse of −5 is:", ["5", "−5", "1/5", "0"], 0, "−5 + 5 = 0."),
 M(1, "1.1.5", 7, "easy", "The multiplicative inverse of 2/3 is:", ["−2/3", "3/2", "2/3", "1"], 1, "(2/3)(3/2) = 1."),
 M(1, "1.1.5", 7, "medium", "a(b + c) = ab + ac is the:", ["commutative property", "associative property", "distributive property", "closure property"], 2, "Multiplication distributes over addition."),
 M(1, "1.2", 11, "easy", "The value of 8^(2/3) is:", ["4", "16", "2", "64"], 0, "8^(1/3) = 2, 2² = 4."),
 M(1, "1.2", 11, "medium", "In the surd ∛5, the index is:", ["5", "3", "1/3", "15"], 1, "∛ means index 3."),
 M(1, "1.2", 12, "medium", "√12 in simplest form is:", ["2√3", "3√2", "4√3", "6√2"], 0, "√(4·3) = 2√3."),
 M(1, "1.2.3", 13, "medium", "The rationalizing factor of 1/√5 is:", ["5", "√5", "1/5", "−√5"], 1, "Multiply by √5/√5."),
 M(1, "1.2.3", 13, "medium", "The conjugate of 3 + √2 is:", ["3 − √2", "−3 + √2", "√2 − 3", "3√2"], 0, "Change the sign of the surd term."),

 # ---- Chapter 2: Logarithms
 M(2, "2.1", 21, "easy", "The scientific notation of 45000 is:", ["4.5 × 10³", "4.5 × 10⁴", "45 × 10³", "0.45 × 10⁵"], 1, "Move the decimal 4 places left."),
 M(2, "2.1", 21, "easy", "The scientific notation of 0.00032 is:", ["3.2 × 10⁻⁴", "3.2 × 10⁴", "32 × 10⁻⁵", "3.2 × 10⁻³"], 0, "Move the decimal 4 places right."),
 M(2, "2.1", 22, "medium", "6.1 × 10⁻² in ordinary notation is:", ["0.061", "0.61", "610", "0.0061"], 0, "Move the decimal two places left."),
 M(2, "2.2", 23, "easy", "If aˣ = y, then x is called the ______ of y to the base a.", ["power", "logarithm", "antilogarithm", "characteristic"], 1, "x = logₐ y."),
 M(2, "2.2", 23, "easy", "log₂ 8 is equal to:", ["2", "3", "4", "8"], 1, "2³ = 8."),
 M(2, "2.2", 23, "easy", "logₐ 1 is equal to:", ["0", "1", "a", "undefined"], 0, "a⁰ = 1."),
 M(2, "2.2", 23, "easy", "logₐ a is equal to:", ["0", "1", "a", "10"], 1, "a¹ = a."),
 M(2, "2.3", 25, "easy", "Logarithms to the base 10 are called:", ["natural logarithms", "common logarithms", "antilogarithms", "characteristics"], 1, "Common (Briggs) logarithms."),
 M(2, "2.3", 25, "medium", "The characteristic of log 4570 is:", ["2", "3", "4", "−3"], 1, "4570 = 4.57 × 10³."),
 M(2, "2.3", 26, "medium", "The characteristic of log 0.0352 is:", ["−1", "−2", "−3", "2"], 1, "0.0352 = 3.52 × 10⁻², written as bar 2 (2̄)."),
 M(2, "2.3", 25, "medium", "The decimal part of the logarithm of a number is called the:", ["characteristic", "mantissa", "antilog", "index"], 1, "Mantissa (from log tables)."),
 M(2, "2.3.4", 29, "medium", "Logarithms to the base e are called:", ["common logarithms", "natural logarithms", "Briggs logarithms", "decimal logarithms"], 1, "ln x = logₑ x, e ≈ 2.718."),

 # ---- Chapter 3: Sets
 M(3, "3.1.1", 39, "easy", "A set with no element is called the:", ["singleton set", "empty set", "universal set", "finite set"], 1, "Written ∅ or { }."),
 M(3, "3.1.1", 40, "easy", "A set with only one element is called a:", ["null set", "singleton set", "power set", "subset"], 1, "e.g. {0}."),
 M(3, "3.1.1", 40, "medium", "The number of subsets of a set with 3 elements is:", ["3", "6", "8", "9"], 2, "2³ = 8."),
 M(3, "3.1.1", 40, "medium", "If A ⊆ B and B ⊆ A, then:", ["A = B", "A ∩ B = ∅", "A ⊂ B", "B is empty"], 0, "Equal sets."),
 M(3, "3.2", 42, "easy", "A ∪ B contains elements that are in:", ["both A and B", "A or B or both", "A but not B", "neither A nor B"], 1, "Union."),
 M(3, "3.2", 42, "easy", "If A = {1, 2, 3} and B = {2, 3, 4}, then A ∩ B is:", ["{1, 4}", "{2, 3}", "{1, 2, 3, 4}", "∅"], 1, "Common elements."),
 M(3, "3.2", 43, "medium", "If A = {1, 2, 3} and B = {2, 3, 4}, then A − B is:", ["{1}", "{4}", "{2, 3}", "{1, 4}"], 0, "In A but not in B."),
 M(3, "3.2", 43, "medium", "If U = {1, 2, …, 6} and A = {2, 4, 6}, then A′ is:", ["{1, 3, 5}", "{2, 4, 6}", "{1, 2, 3}", "∅"], 0, "Complement."),
 M(3, "3.2", 44, "medium", "Two sets are disjoint if:", ["A ∪ B = ∅", "A ∩ B = ∅", "A = B", "A ⊆ B"], 1, "No common element."),
 M(3, "3.2", 45, "medium", "According to De Morgan's law, (A ∪ B)′ equals:", ["A′ ∪ B′", "A′ ∩ B′", "A ∩ B", "A − B"], 1, "Complement of union = intersection of complements."),
 M(3, "3.2.3", 49, "hard", "In a class of 40, 25 like tea, 20 like coffee and 10 like both. The number who like neither is:", ["5", "10", "15", "0"], 0, "n(T ∪ C) = 25 + 20 − 10 = 35; 40 − 35 = 5."),

 # ---- Chapter 4: Factorization
 M(4, "4.1", 65, "easy", "The factors of x² − 9 are:", ["(x − 3)²", "(x − 3)(x + 3)", "(x + 9)(x − 1)", "(x − 9)(x + 1)"], 1, "Difference of squares."),
 M(4, "4.1", 66, "easy", "The common factor of 6x²y and 9xy² is:", ["3xy", "3x²y²", "6xy", "9xy"], 0, "HCF of coefficients 3, lowest powers x, y."),
 M(4, "4.1", 67, "medium", "x² + 5x + 6 = ", ["(x + 1)(x + 6)", "(x + 2)(x + 3)", "(x − 2)(x − 3)", "(x + 5)(x + 1)"], 1, "2 + 3 = 5, 2 × 3 = 6."),
 M(4, "4.1", 68, "medium", "a² + 2ab + b² is equal to:", ["(a − b)²", "(a + b)²", "a² − b²", "(a + b)(a − b)"], 1, "Perfect square."),
 M(4, "4.1", 69, "medium", "x³ − 8 = ", ["(x − 2)(x² + 2x + 4)", "(x + 2)(x² − 2x + 4)", "(x − 2)³", "(x − 2)(x² − 2x + 4)"], 0, "a³ − b³ = (a − b)(a² + ab + b²)."),
 M(4, "4.1", 69, "medium", "2x² + 7x + 3 = ", ["(2x + 1)(x + 3)", "(2x + 3)(x + 1)", "(x + 7)(2x − 3)", "(2x − 1)(x − 3)"], 0, "Split 7x as 6x + x."),
 M(4, "4.1", 70, "medium", "a³ + b³ = ", ["(a + b)(a² − ab + b²)", "(a − b)(a² + ab + b²)", "(a + b)³", "(a + b)(a² + b²)"], 0, "Sum of cubes."),
 M(4, "4.2", 74, "medium", "The HCF of x² − 4 and x² + 4x + 4 is:", ["x + 2", "x − 2", "(x + 2)²", "1"], 0, "(x − 2)(x + 2) and (x + 2)²."),
 M(4, "4.2", 75, "medium", "The LCM of 4a²b and 6ab² is:", ["2ab", "12a²b²", "24a³b³", "12ab"], 1, "LCM of 4, 6 is 12; highest powers a², b²."),
 M(4, "4.2", 76, "medium", "For two expressions p and q, HCF × LCM equals:", ["p + q", "p × q", "p − q", "p ÷ q"], 1, "Product of the expressions."),

 # ---- Chapter 5: Linear Equations and Inequalities
 M(5, "5.1", 82, "easy", "The solution of 3x − 5 = 10 is:", ["x = 5", "x = 3", "x = 15", "x = 5/3"], 0, "3x = 15."),
 M(5, "5.1", 83, "medium", "The solution of (x/2) + 3 = 7 is:", ["x = 2", "x = 4", "x = 8", "x = 20"], 2, "x/2 = 4."),
 M(5, "5.1", 83, "medium", "The solution of 2(x − 1) = x + 4 is:", ["x = 2", "x = 5", "x = 6", "x = 3"], 2, "2x − 2 = x + 4."),
 M(5, "5.2", 85, "easy", "The solution of x + 3 > 5 is:", ["x > 2", "x < 2", "x > 8", "x ≥ 2"], 0, "Subtract 3."),
 M(5, "5.2", 86, "medium", "The solution of −2x ≤ 6 is:", ["x ≤ −3", "x ≥ −3", "x ≤ 3", "x ≥ 3"], 1, "Dividing by a negative reverses the sign."),
 M(5, "5.2", 87, "medium", "The graph of x > 2 on a number line uses:", ["a solid dot at 2 with arrow right", "an open circle at 2 with arrow right", "an open circle at 2 with arrow left", "a solid dot at 2 with arrow left"], 1, "2 is not included."),
 M(5, "5.2", 88, "medium", "Which point satisfies x + y < 4?", ["(3, 2)", "(1, 1)", "(4, 0)", "(2, 3)"], 1, "1 + 1 = 2 < 4."),
 M(5, "5.2", 89, "medium", "The boundary line of 2x + y ≥ 6 is drawn as a:", ["dotted line", "solid line", "curve", "point"], 1, "≥ includes the line."),

 # ---- Chapter 6: Trigonometry
 M(6, "6.1", 97, "easy", "1° is equal to:", ["60 seconds", "60 minutes", "100 minutes", "3600 minutes"], 1, "1° = 60′."),
 M(6, "6.1", 99, "medium", "25.5° in degrees and minutes is:", ["25° 50′", "25° 30′", "25° 5′", "25° 15′"], 1, "0.5° = 30′."),
 M(6, "6.1", 100, "easy", "π radians is equal to:", ["90°", "180°", "360°", "57.3°"], 1, "π rad = 180°."),
 M(6, "6.1", 100, "medium", "60° in radians is:", ["π/6", "π/4", "π/3", "π/2"], 2, "60 × π/180."),
 M(6, "6.1", 101, "medium", "The length of the arc of a circle of radius r subtending θ radians at the centre is:", ["rθ", "r/θ", "½r²θ", "2πr"], 0, "l = rθ."),
 M(6, "6.1", 102, "medium", "The area of a sector of radius r and angle θ radians is:", ["rθ", "½r²θ", "πr²", "r²θ"], 1, "Area = ½r²θ."),
 M(6, "6.2", 104, "easy", "In a right triangle, sin θ = ", ["base/hypotenuse", "perpendicular/hypotenuse", "perpendicular/base", "hypotenuse/base"], 1, "Opposite over hypotenuse."),
 M(6, "6.2", 106, "medium", "sin(90° − θ) is equal to:", ["sin θ", "cos θ", "tan θ", "sec θ"], 1, "Complementary angles."),
 M(6, "6.3", 107, "easy", "sin²θ + cos²θ = ", ["0", "1", "2", "tan θ"], 1, "Fundamental identity."),
 M(6, "6.3", 108, "medium", "1 + tan²θ = ", ["sec²θ", "cosec²θ", "cot²θ", "cos²θ"], 0, "Divide sin²θ + cos²θ = 1 by cos²θ."),
 M(6, "6.4", 111, "easy", "sin 30° = ", ["1/2", "√3/2", "1/√2", "1"], 0, "Special angle."),
 M(6, "6.4", 111, "easy", "tan 45° = ", ["0", "1", "√3", "1/√3"], 1, "Opposite = adjacent."),
 M(6, "6.4", 112, "medium", "cos 60° + sin 30° = ", ["1", "√3", "1/2", "0"], 0, "1/2 + 1/2."),
 M(6, "6.5", 113, "medium", "In a right triangle with hypotenuse 10 cm and one angle 30°, the side opposite 30° is:", ["5 cm", "5√3 cm", "10√3 cm", "20 cm"], 0, "10 sin 30° = 5."),
]

SHORT = [
 # ---- Chapter 1
 S(1, "1.1", 3, "easy", "Differentiate between rational and irrational numbers with examples.", "A rational number can be written as p/q (q ≠ 0), e.g. 3/4, −2, 0.5. An irrational number cannot be written as p/q; its decimal is non-terminating, non-recurring, e.g. √2, π."),
 S(1, "1.1", 4, "medium", "Express the recurring decimal 0.454545… as a fraction p/q.", "Let x = 0.4545…; 100x = 45.4545…; 99x = 45; x = 45/99 = 5/11."),
 S(1, "1.1", 4, "medium", "Write 7/8 and 2/3 as decimals and state whether they terminate.", "7/8 = 0.875 (terminating); 2/3 = 0.666… (non-terminating, recurring)."),
 S(1, "1.1", 5, "medium", "Is √3 + 2 rational or irrational? Give a reason.", "Irrational: the sum of a rational number (2) and an irrational number (√3) is always irrational."),
 S(1, "1.1.5", 6, "easy", "Name the property used: (a) 5 + 0 = 5  (b) 3 × (4 × 2) = (3 × 4) × 2.", "(a) Additive identity. (b) Associative property of multiplication."),
 S(1, "1.1.5", 7, "medium", "Verify the distributive property for a = 2, b = 3, c = 4.", "a(b + c) = 2(7) = 14; ab + ac = 6 + 8 = 14. Both sides are equal."),
 S(1, "1.2", 11, "easy", "Simplify (27)^(2/3).", "27^(1/3) = 3, so 27^(2/3) = 3² = 9."),
 S(1, "1.2", 12, "medium", "Simplify √50 + √18 − √8.", "5√2 + 3√2 − 2√2 = 6√2."),
 S(1, "1.2", 12, "medium", "Simplify (2√3)(5√6).", "10√18 = 10 × 3√2 = 30√2."),
 S(1, "1.2.3", 13, "medium", "Rationalize the denominator of 6/√3.", "6√3/3 = 2√3."),
 S(1, "1.2.3", 13, "medium", "Rationalize the denominator of 1/(2 + √3).", "(2 − √3)/((2 + √3)(2 − √3)) = (2 − √3)/(4 − 3) = 2 − √3."),

 # ---- Chapter 2
 S(2, "2.1", 21, "easy", "Write 0.000072 and 5600000 in scientific notation.", "7.2 × 10⁻⁵ and 5.6 × 10⁶."),
 S(2, "2.1", 22, "easy", "Write 3.05 × 10⁴ and 8.4 × 10⁻³ in ordinary notation.", "30500 and 0.0084."),
 S(2, "2.2", 23, "easy", "Write 2⁵ = 32 in logarithmic form.", "log₂ 32 = 5."),
 S(2, "2.2", 23, "easy", "Write log₃ 81 = 4 in exponential form.", "3⁴ = 81."),
 S(2, "2.2", 24, "medium", "Find the value of x if log₄ x = 3.", "x = 4³ = 64."),
 S(2, "2.2", 24, "medium", "Find the value of x if logₓ 125 = 3.", "x³ = 125, so x = 5."),
 S(2, "2.2", 24, "medium", "Evaluate log₅ (1/25).", "1/25 = 5⁻², so log₅(1/25) = −2."),
 S(2, "2.3", 25, "medium", "Write the characteristic of log 573.2 and log 0.0081.", "573.2 = 5.732 × 10², characteristic 2. 0.0081 = 8.1 × 10⁻³, characteristic 3̄ (−3)."),
 S(2, "2.3", 25, "easy", "Define characteristic and mantissa.", "The integral part of a common logarithm is the characteristic; the decimal (fractional, positive) part is the mantissa, found from log tables."),
 S(2, "2.3", 27, "medium", "What is an antilogarithm? Find antilog 2.", "If log x = y, then x = antilog y. antilog 2 = 10² = 100."),
 S(2, "2.3.4", 29, "medium", "Differentiate between common and natural logarithms.", "Common logarithms have base 10 (log x). Natural logarithms have base e ≈ 2.718 (ln x)."),

 # ---- Chapter 3
 S(3, "3.1.1", 39, "easy", "Define a set and give an example.", "A well-defined collection of distinct objects, e.g. A = {a, e, i, o, u}, the set of English vowels."),
 S(3, "3.1.1", 40, "easy", "Differentiate between finite and infinite sets.", "A finite set has a countable number of elements, e.g. {1, 2, 3}. An infinite set has unlimited elements, e.g. N = {1, 2, 3, …}."),
 S(3, "3.1.1", 40, "medium", "Write all subsets of A = {a, b}.", "∅, {a}, {b}, {a, b} (2² = 4 subsets)."),
 S(3, "3.1.1", 41, "medium", "Differentiate between equal and equivalent sets.", "Equal sets have exactly the same elements, e.g. {1, 2} = {2, 1}. Equivalent sets have the same number of elements, e.g. {1, 2} and {a, b}."),
 S(3, "3.2", 42, "easy", "If A = {1, 3, 5, 7} and B = {3, 4, 5}, find A ∪ B and A ∩ B.", "A ∪ B = {1, 3, 4, 5, 7}; A ∩ B = {3, 5}."),
 S(3, "3.2", 43, "medium", "If A = {1, 3, 5, 7} and B = {3, 4, 5}, find A − B and B − A.", "A − B = {1, 7}; B − A = {4}."),
 S(3, "3.2", 43, "medium", "If U = {1, 2, …, 10} and A = {2, 3, 5, 7}, find A′.", "A′ = {1, 4, 6, 8, 9, 10}."),
 S(3, "3.2", 45, "medium", "Verify A ∪ B = B ∪ A for A = {1, 2} and B = {2, 3}.", "A ∪ B = {1, 2, 3}; B ∪ A = {1, 2, 3}. Both are equal, so union is commutative."),
 S(3, "3.2", 45, "medium", "State De Morgan's laws.", "(A ∪ B)′ = A′ ∩ B′ and (A ∩ B)′ = A′ ∪ B′."),
 S(3, "3.2.3", 49, "medium", "In a group of 50 students, 30 play cricket, 25 play hockey and 10 play both. How many play neither?", "n(C ∪ H) = 30 + 25 − 10 = 45; neither = 50 − 45 = 5."),

 # ---- Chapter 4
 S(4, "4.1", 65, "easy", "Factorize 5x² − 20.", "5(x² − 4) = 5(x − 2)(x + 2)."),
 S(4, "4.1", 66, "easy", "Factorize ax + ay + bx + by.", "a(x + y) + b(x + y) = (x + y)(a + b)."),
 S(4, "4.1", 67, "medium", "Factorize x² − 7x + 12.", "(x − 3)(x − 4)."),
 S(4, "4.1", 67, "medium", "Factorize x² + 2x − 15.", "(x + 5)(x − 3)."),
 S(4, "4.1", 68, "medium", "Factorize 4x² + 12x + 9.", "(2x + 3)²."),
 S(4, "4.1", 69, "medium", "Factorize 3x² − 10x + 8.", "3x² − 6x − 4x + 8 = 3x(x − 2) − 4(x − 2) = (x − 2)(3x − 4)."),
 S(4, "4.1", 70, "medium", "Factorize 27x³ + 1.", "(3x + 1)(9x² − 3x + 1)."),
 S(4, "4.1", 70, "medium", "Factorize 8a³ − 27b³.", "(2a − 3b)(4a² + 6ab + 9b²)."),
 S(4, "4.2", 74, "medium", "Find the HCF of x² − 5x + 6 and x² − 9.", "(x − 2)(x − 3) and (x − 3)(x + 3); HCF = x − 3."),
 S(4, "4.2", 75, "medium", "Find the LCM of x² − 1 and x² + 2x + 1.", "(x − 1)(x + 1) and (x + 1)²; LCM = (x − 1)(x + 1)²."),
 S(4, "4.2", 76, "medium", "The HCF of two expressions is x + 1 and their product is (x + 1)²(x − 2). Find their LCM.", "LCM = product ÷ HCF = (x + 1)²(x − 2)/(x + 1) = (x + 1)(x − 2)."),

 # ---- Chapter 5
 S(5, "5.1", 82, "easy", "Solve 4x + 7 = 2x + 15.", "2x = 8, x = 4."),
 S(5, "5.1", 83, "medium", "Solve (x − 1)/3 + (x + 2)/2 = 4.", "Multiply by 6: 2(x − 1) + 3(x + 2) = 24 → 5x + 4 = 24 → x = 4."),
 S(5, "5.1", 83, "medium", "The sum of three consecutive integers is 51. Find them.", "x + (x + 1) + (x + 2) = 51 → 3x = 48 → x = 16. Integers: 16, 17, 18."),
 S(5, "5.1", 84, "medium", "Solve 3(2x − 1) − 2(x + 3) = 7.", "6x − 3 − 2x − 6 = 7 → 4x = 16 → x = 4."),
 S(5, "5.2", 85, "easy", "Define a linear inequality and give an example.", "A statement in which a linear expression is compared using <, >, ≤ or ≥, e.g. 2x + 3 < 7."),
 S(5, "5.2", 86, "medium", "Solve 5x − 3 ≥ 2x + 9 and show it on a number line.", "3x ≥ 12 → x ≥ 4. Solid dot at 4 with arrow to the right."),
 S(5, "5.2", 86, "medium", "Solve −3 < 2x + 1 ≤ 7.", "−4 < 2x ≤ 6 → −2 < x ≤ 3."),
 S(5, "5.2", 88, "medium", "Check whether (2, 1) lies in the solution region of 3x − y > 4.", "3(2) − 1 = 5 > 4, so (2, 1) is in the solution region."),
 S(5, "5.2", 89, "medium", "How do you decide which side of the line to shade for x + 2y ≤ 6?", "Draw the solid line x + 2y = 6, test the origin: 0 + 0 = 0 ≤ 6 is true, so shade the side containing (0, 0)."),

 # ---- Chapter 6
 S(6, "6.1", 98, "easy", "Convert 45° 30′ into decimal degrees.", "30′ = 30/60 = 0.5°, so 45.5°."),
 S(6, "6.1", 99, "medium", "Convert 32.25° into degrees, minutes and seconds.", "0.25° × 60 = 15′, so 32° 15′ 0″."),
 S(6, "6.1", 100, "easy", "Convert 150° into radians.", "150 × π/180 = 5π/6 radians."),
 S(6, "6.1", 100, "easy", "Convert 3π/4 radians into degrees.", "(3π/4) × 180/π = 135°."),
 S(6, "6.1", 101, "medium", "Find the arc length of a circle of radius 6 cm subtending 2 radians at the centre.", "l = rθ = 6 × 2 = 12 cm."),
 S(6, "6.1", 102, "medium", "Find the area of a sector of radius 4 cm with central angle π/4.", "A = ½r²θ = ½ × 16 × π/4 = 2π ≈ 6.28 cm²."),
 S(6, "6.2", 104, "easy", "Define the trigonometric ratios sin, cos and tan for an acute angle of a right triangle.", "sin θ = perpendicular/hypotenuse, cos θ = base/hypotenuse, tan θ = perpendicular/base."),
 S(6, "6.2", 105, "medium", "If sin θ = 3/5 and θ is acute, find cos θ and tan θ.", "Base = √(25 − 9) = 4, so cos θ = 4/5, tan θ = 3/4."),
 S(6, "6.3", 108, "medium", "Prove that (1 − sin²θ) sec²θ = 1.", "1 − sin²θ = cos²θ, and cos²θ × sec²θ = cos²θ × 1/cos²θ = 1."),
 S(6, "6.3", 108, "medium", "Prove that tan θ + cot θ = sec θ cosec θ.", "sinθ/cosθ + cosθ/sinθ = (sin²θ + cos²θ)/(sinθ cosθ) = 1/(sinθ cosθ) = sec θ cosec θ."),
 S(6, "6.4", 111, "medium", "Find the value of 2 sin 30° cos 60° + tan 45°.", "2 × ½ × ½ + 1 = ½ + 1 = 3/2."),
 S(6, "6.4", 112, "medium", "Find the value of sin² 60° + cos² 45°.", "(√3/2)² + (1/√2)² = 3/4 + 1/2 = 5/4."),
 S(6, "6.5", 114, "medium", "In right triangle ABC, ∠C = 90°, ∠A = 30° and c = 12 cm. Find a.", "a = c sin 30° = 12 × ½ = 6 cm."),
]

LONG_A = [
 L(1, "1.1", 4, "medium", "(a) Express the recurring decimals 0.2323… and 1.666… as fractions. (b) Represent √2 on the number line (state the steps).", "0.2323… : 100x − x = 23 → x = 23/99. 1.666…: 10x − x = 15 → x = 15/9 = 5/3. √2: draw a unit square on the number line from 0 to 1; its diagonal has length √2 (Pythagoras); with compass centred at 0 and radius equal to the diagonal, cut the number line; the point is √2."),
 L(1, "1.2", 12, "medium", "Simplify: (a) (√5 + √3)(√5 − √3)  (b) 2√45 − 3√20 + √80.", "(a) 5 − 3 = 2. (b) 2(3√5) − 3(2√5) + 4√5 = 6√5 − 6√5 + 4√5 = 4√5."),
 L(1, "1.2.3", 13, "medium", "Rationalize the denominator and simplify: (√5 − √2)/(√5 + √2).", "Multiply by (√5 − √2)/(√5 − √2): (5 − 2√10 + 2)/(5 − 2) = (7 − 2√10)/3."),
 L(1, "1.2", 11, "medium", "Simplify using laws of indices: (a) (x³y²)² ÷ (x²y)³  (b) (16)^(3/4) × (8)^(−2/3).", "(a) x⁶y⁴ ÷ x⁶y³ = y. (b) 16^(3/4) = 8; 8^(−2/3) = 1/4; product = 2."),
 L(3, "3.2", 42, "medium", "If U = {1, 2, …, 10}, A = {1, 2, 3, 4, 5} and B = {4, 5, 6, 7}, verify De Morgan's laws.", "A ∪ B = {1,…,7}, (A ∪ B)′ = {8, 9, 10}; A′ = {6,…,10}, B′ = {1, 2, 3, 8, 9, 10}; A′ ∩ B′ = {8, 9, 10} ✓. A ∩ B = {4, 5}, (A ∩ B)′ = {1, 2, 3, 6, 7, 8, 9, 10} = A′ ∪ B′ ✓."),
 L(3, "3.2", 47, "medium", "If A = {1, 2, 3, 4}, B = {3, 4, 5} and C = {4, 5, 6}, verify A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C).", "B ∩ C = {4, 5}, A ∪ (B ∩ C) = {1, 2, 3, 4, 5}. A ∪ B = {1, 2, 3, 4, 5}, A ∪ C = {1, 2, 3, 4, 5, 6}; intersection = {1, 2, 3, 4, 5}. Both sides equal."),
 L(3, "3.2.3", 49, "medium", "In a survey of 100 people, 60 read newspaper A, 45 read B and 25 read both. Draw a Venn diagram and find how many read (i) only A (ii) only B (iii) neither.", "Only A = 60 − 25 = 35; only B = 45 − 25 = 20; at least one = 35 + 20 + 25 = 80; neither = 100 − 80 = 20."),
 L(5, "5.1", 83, "medium", "Solve: (a) (2x + 1)/3 − (x − 2)/4 = 2  (b) The length of a rectangle is 3 cm more than its width and its perimeter is 26 cm. Find its dimensions.", "(a) ×12: 4(2x + 1) − 3(x − 2) = 24 → 5x + 10 = 24 → x = 14/5. (b) 2(w + w + 3) = 26 → 4w + 6 = 26 → w = 5 cm, l = 8 cm."),
 L(5, "5.2", 89, "medium", "Draw the graph of the system x + y ≤ 4, x ≥ 0, y ≥ 0 and shade the solution region. Name its corner points.", "Draw the solid line x + y = 4 through (4, 0) and (0, 4); the origin satisfies 0 ≤ 4, so shade towards the origin, in the first quadrant. The region is the triangle with corners (0, 0), (4, 0) and (0, 4).", kind="descriptive"),
 L(5, "5.2", 86, "medium", "Solve and graph on a number line: (a) 3(x − 2) < 2x + 1  (b) 1 ≤ (2x − 1)/3 < 3.", "(a) 3x − 6 < 2x + 1 → x < 7 (open circle at 7, arrow left). (b) 3 ≤ 2x − 1 < 9 → 4 ≤ 2x < 10 → 2 ≤ x < 5 (solid dot at 2, open circle at 5)."),
]

LONG_B = [
 L(2, "2.2", 24, "medium", "Find x: (a) log₂ x = 5  (b) logₓ 81 = 4  (c) log₁₀ x = −2  (d) log₃ 27 = x.", "(a) x = 2⁵ = 32. (b) x⁴ = 81, x = 3. (c) x = 10⁻² = 0.01. (d) 3ˣ = 27, x = 3."),
 L(2, "2.1", 21, "medium", "Write in scientific notation: (a) 0.000506 (b) 93000000. Write in ordinary notation: (c) 2.4 × 10⁵ (d) 7.03 × 10⁻⁴.", "(a) 5.06 × 10⁻⁴ (b) 9.3 × 10⁷ (c) 240000 (d) 0.000703."),
 L(2, "2.3", 26, "medium", "Using a calculator or tables, find (a) log 2.45 (b) log 245 (c) antilog 1.3802.", "(a) log 2.45 ≈ 0.3892. (b) log 245 = 2 + 0.3892 = 2.3892. (c) antilog 1.3802 ≈ 24.0."),
 L(4, "4.1", 69, "medium", "Factorize: (a) 6x² − x − 2  (b) x³ + 64.", "(a) 6x² − 4x + 3x − 2 = 2x(3x − 2) + 1(3x − 2) = (3x − 2)(2x + 1). (b) (x + 4)(x² − 4x + 16)."),
 L(4, "4.2", 74, "medium", "Find the HCF and LCM of x² + 3x + 2 and x² + 4x + 3, and verify that HCF × LCM equals the product.", "x² + 3x + 2 = (x + 1)(x + 2); x² + 4x + 3 = (x + 1)(x + 3). HCF = x + 1; LCM = (x + 1)(x + 2)(x + 3). HCF × LCM = (x + 1)²(x + 2)(x + 3) = product ✓."),
 L(4, "4.1", 68, "medium", "Factorize: (a) x⁴ − 16  (b) 9x² − 12xy + 4y².", "(a) (x² − 4)(x² + 4) = (x − 2)(x + 2)(x² + 4). (b) (3x − 2y)²."),
 L(6, "6.2", 105, "medium", "If tan θ = 5/12 and θ is acute, find the other five trigonometric ratios.", "Hypotenuse = √(25 + 144) = 13. sin θ = 5/13, cos θ = 12/13, cot θ = 12/5, sec θ = 13/12, cosec θ = 13/5."),
 L(6, "6.1", 101, "medium", "A pendulum of length 50 cm swings through an angle of 36°. Find the length of the arc described by its tip (π ≈ 3.1416).", "θ = 36 × π/180 = π/5 ≈ 0.6283 rad; l = rθ = 50 × 0.6283 ≈ 31.42 cm."),
 L(6, "6.5", 114, "medium", "Solve the right triangle ABC with ∠C = 90°, a = 7 cm and b = 24 cm.", "c = √(49 + 576) = 25 cm. tan A = 7/24 → A ≈ 16.26° (16° 16′); B = 90° − A ≈ 73.74° (73° 44′)."),
 L(6, "6.3", 108, "medium", "Prove that (sin θ + cos θ)² + (sin θ − cos θ)² = 2.", "Expand: sin²θ + 2sinθcosθ + cos²θ + sin²θ − 2sinθcosθ + cos²θ = 2(sin²θ + cos²θ) = 2.", kind="descriptive"),
]

# Extra long parts so that every chapter has both (a) and (b) parts (needed for chapter-wise tests).
LONG_A += [
 L(2, "2.2", 24, "medium", "Find the value of x: (a) log₅ x = 3  (b) logₓ 64 = 6  (c) log₂ (1/16) = x  (d) log₁₀ 0.001 = x.", "(a) x = 5³ = 125. (b) x⁶ = 64, x = 2. (c) 2ˣ = 2⁻⁴, x = −4. (d) 10ˣ = 10⁻³, x = −3."),
 L(2, "2.3", 27, "medium", "(a) Write the characteristic of log 0.00456 and log 45 600. (b) Using a calculator, find log 3.142 and antilog 0.5.", "(a) 0.00456 = 4.56 × 10⁻³ → characteristic 3̄; 45 600 = 4.56 × 10⁴ → characteristic 4. (b) log 3.142 ≈ 0.4972; antilog 0.5 = 10^0.5 ≈ 3.162."),
 L(4, "4.1", 67, "medium", "Factorize: (a) x² − 13x + 40  (b) 2x² + 5x − 12.", "(a) (x − 5)(x − 8). (b) 2x² + 8x − 3x − 12 = 2x(x + 4) − 3(x + 4) = (x + 4)(2x − 3)."),
 L(4, "4.2", 75, "medium", "Find the HCF and LCM of 12x²y³, 18x³y and 30xy².", "HCF = 6xy (HCF of 12, 18, 30 is 6; lowest powers x, y). LCM = 180x³y³ (LCM of 12, 18, 30 is 180; highest powers x³, y³)."),
 L(6, "6.1", 100, "medium", "(a) Convert 225° into radians and 7π/12 radians into degrees. (b) Find the radius of a circle in which an arc of length 15 cm subtends an angle of 1.5 radians.", "(a) 225 × π/180 = 5π/4 rad; 7π/12 × 180/π = 105°. (b) r = l/θ = 15/1.5 = 10 cm."),
 L(6, "6.4", 111, "medium", "Without using a calculator, find the value of (a) sin 60° cos 30° + cos 60° sin 30°  (b) (tan 60° − tan 30°)/(1 + tan 60° tan 30°).", "(a) (√3/2)(√3/2) + (1/2)(1/2) = 3/4 + 1/4 = 1. (b) (√3 − 1/√3)/(1 + 1) = (2/√3)/2 = 1/√3."),
]
LONG_B += [
 L(1, "1.2", 12, "medium", "Simplify: (a) (√3 + √2)²  (b) 3√12 − 2√27 + √48.", "(a) 3 + 2√6 + 2 = 5 + 2√6. (b) 6√3 − 6√3 + 4√3 = 4√3."),
 L(1, "1.2.3", 13, "medium", "If x = 3 + 2√2, find (a) 1/x  (b) x + 1/x  (c) x² + 1/x².", "(a) 1/x = (3 − 2√2)/(9 − 8) = 3 − 2√2. (b) x + 1/x = 6. (c) x² + 1/x² = (x + 1/x)² − 2 = 34."),
 L(3, "3.2", 43, "medium", "If U = {1, 2, …, 8}, A = {1, 2, 3, 4} and B = {3, 4, 5, 6}, find (a) A′ (b) B′ (c) A − B (d) (A ∩ B)′.", "(a) {5, 6, 7, 8} (b) {1, 2, 7, 8} (c) {1, 2} (d) A ∩ B = {3, 4}, so (A ∩ B)′ = {1, 2, 5, 6, 7, 8}."),
 L(3, "3.2.3", 49, "medium", "In a school of 80 students, 50 study Urdu, 40 study Arabic and 20 study both. Find how many study (a) only Urdu (b) only Arabic (c) neither.", "(a) 50 − 20 = 30. (b) 40 − 20 = 20. (c) 80 − (30 + 20 + 20) = 10."),
 L(5, "5.1", 84, "medium", "(a) Solve (x + 4)/5 − (x − 3)/2 = 1. (b) A father is 3 times as old as his son. After 12 years he will be twice as old. Find their present ages.", "(a) ×10: 2(x + 4) − 5(x − 3) = 10 → −3x + 23 = 10 → x = 13/3. (b) 3x + 12 = 2(x + 12) → x = 12; son 12 years, father 36 years."),
 L(5, "5.2", 86, "medium", "Solve and show on a number line: (a) 2(3 − x) > x − 6  (b) −1 ≤ 3x + 2 ≤ 8.", "(a) 6 − 2x > x − 6 → 12 > 3x → x < 4 (open circle at 4, arrow left). (b) −3 ≤ 3x ≤ 6 → −1 ≤ x ≤ 2 (solid dots at −1 and 2)."),
]
