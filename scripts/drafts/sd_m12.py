# -*- coding: utf-8 -*-
"""Sindh boards Mathematics XII (HSSC-II) — standard HSSC-II Mathematics (calculus and analytic geometry), chapters
13-19, complementing the Sindh XI book. Chapter numbering to be verified against the ZUEB Grade XII Mathematics
syllabus 2025. Numerical answers were recomputed with code. Every item carries English and Urdu (⟨ ⟩ reads LTR).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (10 marks each): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 13: Functions and Limits ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "If f(x) = 2x + 3, then f(2) is equal to:", "اگر ⟨f(x) = 2x + 3⟩ ہو تو ⟨f(2)⟩ برابر ہے:",
 ["7", "5", "4", "9"], ["⟨7⟩", "⟨5⟩", "⟨4⟩", "⟨9⟩"], "f(2) = 2(2) + 3 = 7."),
("13.3", "easy", "The value of lim (x→2) (x² − 4)/(x − 2) is:", "⟨lim (x→2) (x² − 4)/(x − 2)⟩ کی قدر ہے:",
 ["4", "0", "2", "undefined"], ["⟨4⟩", "⟨0⟩", "⟨2⟩", "غیر معین"], "(x²−4)/(x−2) = x+2 → 2+2 = 4."),
("13.3", "medium", "The value of lim (x→0) (sin x)/x is:", "⟨lim (x→0) (sin x)/x⟩ کی قدر ہے:",
 ["1", "0", "∞", "x"], ["⟨1⟩", "⟨0⟩", "⟨∞⟩", "⟨x⟩"], "A standard limit: lim(x→0) sinx/x = 1."),
("13.1", "medium", "A function in which each element of the domain has a distinct image is called:", "ایسا تفاعل جس میں ڈومین کے ہر رکن کی الگ شبیہ ہو کہلاتا ہے:",
 ["one-to-one (injective)", "onto", "constant", "even"], ["ایک تا ایک (انجیکٹو)", "آنٹو", "مستقل", "جفت"],
 "One-to-one: distinct inputs give distinct outputs."),
], SHORT=[
("13.1", "easy", "If f(x) = x² − 3x + 2, find f(0) and f(3).", "اگر ⟨f(x) = x² − 3x + 2⟩ ہو تو ⟨f(0)⟩ اور ⟨f(3)⟩ معلوم کیجیے۔",
 "f(0) = 0 − 0 + 2 = 2. f(3) = 9 − 9 + 2 = 2. So f(0) = 2 and f(3) = 2."),
("13.3", "medium", "Evaluate lim (x→3) (x² − 9)/(x − 3).", "⟨lim (x→3) (x² − 9)/(x − 3)⟩ معلوم کیجیے۔",
 "Factorise: (x² − 9)/(x − 3) = (x − 3)(x + 3)/(x − 3) = x + 3 (for x ≠ 3). As x → 3, the limit = 3 + 3 = 6."),
("13.4", "medium", "When is a function said to be continuous at a point x = a?", "کسی تفاعل کو نقطہ ⟨x = a⟩ پر متصل کب کہا جاتا ہے؟",
 "A function f is continuous at x = a if three conditions hold: f(a) is defined; the limit of f(x) as x → a exists; and this limit equals f(a), i.e. lim(x→a) f(x) = f(a). If any condition fails, the function is discontinuous there."),
], LONGA=[
("13.3", "medium", "Explain the idea of the limit of a function and evaluate lim (x→2) (x³ − 8)/(x − 2).", "تفاعل کی حد (limit) کا تصور بیان کیجیے اور ⟨lim (x→2) (x³ − 8)/(x − 2)⟩ معلوم کیجیے۔",
 "The limit of a function f(x) as x approaches a value a is the single value that f(x) gets closer and closer to as x gets closer to a (from both sides), whether or not f(a) itself is defined. It is written lim(x→a) f(x). To evaluate lim(x→2) (x³ − 8)/(x − 2): direct substitution gives 0/0, which is indeterminate, so we simplify. Since x³ − 8 = (x − 2)(x² + 2x + 4), the expression becomes (x − 2)(x² + 2x + 4)/(x − 2) = x² + 2x + 4 for x ≠ 2. Now substituting x = 2: (2)² + 2(2) + 4 = 4 + 4 + 4 = 12. Therefore the limit is 12. This shows how factorising removes the common factor that caused the 0/0 form."),
], LONGB=[
("13.1", "medium", "Define a function and explain its types (into, onto and one-to-one) with examples.", "تفاعل کی تعریف کیجیے اور اس کی اقسام (اِنٹو، آنٹو اور ایک تا ایک) مثالوں سے بیان کیجیے۔",
 "A function f from a set A (domain) to a set B (codomain) is a rule that assigns to each element of A exactly one element of B, written f: A → B. The element assigned to x is called its image, f(x). Types of functions: (1) An into function is one in which at least one element of B is not an image of any element of A (the range is a proper subset of B). (2) An onto (surjective) function is one in which every element of B is the image of at least one element of A (range = codomain). (3) A one-to-one (injective) function is one in which different elements of A always have different images in B. A function that is both one-to-one and onto is called bijective and has an inverse. For example, f(x) = 2x from real numbers to real numbers is one-to-one and onto (bijective), while f(x) = x² from reals to reals is neither one-to-one (since f(2) = f(−2)) nor onto (negative numbers are not images). Functions are the basic objects of calculus."),
])

# ───────────── Chapter 14: Differentiation ─────────────
U[14] = dict(MCQ=[
("14.2", "easy", "The derivative of x³ with respect to x is:", "⟨x³⟩ کا ⟨x⟩ کے حوالے سے تفرق ہے:",
 ["3x²", "x²", "3x", "x⁴/4"], ["⟨3x²⟩", "⟨x²⟩", "⟨3x⟩", "⟨x⁴/4⟩"], "d/dx(xⁿ) = n xⁿ⁻¹, so d/dx(x³) = 3x²."),
("14.3", "easy", "The derivative of sin x is:", "⟨sin x⟩ کا تفرق ہے:",
 ["cos x", "−cos x", "−sin x", "tan x"], ["⟨cos x⟩", "⟨−cos x⟩", "⟨−sin x⟩", "⟨tan x⟩"], "d/dx(sin x) = cos x."),
("14.2", "medium", "The derivative of a constant is:", "کسی مستقل کا تفرق ہے:",
 ["0", "1", "the constant itself", "x"], ["⟨0⟩", "⟨1⟩", "خود مستقل", "⟨x⟩"], "The derivative of a constant is zero."),
("14.4", "medium", "At a maximum or minimum point of a function, the first derivative is:", "کسی تفاعل کے زیادہ سے زیادہ یا کم سے کم نقطے پر پہلا تفرق ہوتا ہے:",
 ["zero", "one", "negative always", "undefined"], ["صفر", "ایک", "ہمیشہ منفی", "غیر معین"], "At a turning point dy/dx = 0."),
], SHORT=[
("14.2", "easy", "Differentiate y = x⁴ + 3x² − 5 with respect to x.", "⟨y = x⁴ + 3x² − 5⟩ کا ⟨x⟩ کے حوالے سے تفرق کیجیے۔",
 "dy/dx = 4x³ + 3(2x) − 0 = 4x³ + 6x. (The derivative of the constant −5 is zero.)"),
("14.3", "medium", "Find dy/dx if y = sin x · cos x.", "اگر ⟨y = sin x · cos x⟩ ہو تو ⟨dy/dx⟩ معلوم کیجیے۔",
 "Using the product rule, dy/dx = cos x · cos x + sin x · (−sin x) = cos²x − sin²x = cos 2x. So dy/dx = cos 2x."),
("14.4", "medium", "Find the derivative of y = (2x + 1)⁵ using the chain rule.", "چین رول سے ⟨y = (2x + 1)⁵⟩ کا تفرق معلوم کیجیے۔",
 "Let u = 2x + 1, so y = u⁵. Then dy/du = 5u⁴ and du/dx = 2. By the chain rule, dy/dx = 5u⁴ · 2 = 10(2x + 1)⁴."),
], LONGA=[
("14.4", "medium", "Find the maximum and minimum values of the function f(x) = x³ − 3x + 2.", "تفاعل ⟨f(x) = x³ − 3x + 2⟩ کی زیادہ سے زیادہ اور کم سے کم اقدار معلوم کیجیے۔",
 "To find turning points, first find f'(x) and set it to zero. f'(x) = 3x² − 3 = 3(x² − 1) = 3(x − 1)(x + 1). Setting f'(x) = 0 gives x = 1 and x = −1. To classify them, use the second derivative f''(x) = 6x. At x = 1: f''(1) = 6 > 0, so x = 1 gives a minimum; the minimum value is f(1) = 1 − 3 + 2 = 0. At x = −1: f''(−1) = −6 < 0, so x = −1 gives a maximum; the maximum value is f(−1) = −1 + 3 + 2 = 4. Therefore the function has a local maximum value 4 at x = −1 and a local minimum value 0 at x = 1."),
], LONGB=[
("14.2", "medium", "State the rules of differentiation (power, product and quotient rules) and illustrate each with an example.", "تفرق کے قواعد (پاور، ضربی اور تقسیمی) بیان کیجیے اور ہر ایک کی مثال دیجیے۔",
 "The main rules of differentiation are: (1) Power rule: d/dx(xⁿ) = n xⁿ⁻¹; for example d/dx(x⁵) = 5x⁴. (2) Product rule: if y = u·v, then dy/dx = u(dv/dx) + v(du/dx); for example if y = x²·sin x, then dy/dx = x²·cos x + sin x·2x = x² cos x + 2x sin x. (3) Quotient rule: if y = u/v, then dy/dx = [v(du/dx) − u(dv/dx)]/v²; for example if y = x/(x + 1), then dy/dx = [(x + 1)(1) − x(1)]/(x + 1)² = 1/(x + 1)². In addition, the derivative of a constant is zero, the derivative of a constant times a function is the constant times the derivative, and the derivative of a sum is the sum of the derivatives. The chain rule, dy/dx = (dy/du)(du/dx), is used for composite functions. These rules let us differentiate almost any algebraic or trigonometric function."),
])

# ───────────── Chapter 15: Integration ─────────────
U[15] = dict(MCQ=[
("15.1", "easy", "The integral ∫ x² dx is equal to:", "⟨∫ x² dx⟩ برابر ہے:",
 ["x³/3 + c", "2x + c", "x³ + c", "3x² + c"], ["⟨x³/3 + c⟩", "⟨2x + c⟩", "⟨x³ + c⟩", "⟨3x² + c⟩"], "∫xⁿ dx = xⁿ⁺¹/(n+1) + c."),
("15.1", "easy", "The integral ∫ cos x dx is:", "⟨∫ cos x dx⟩ ہے:",
 ["sin x + c", "−sin x + c", "cos x + c", "tan x + c"], ["⟨sin x + c⟩", "⟨−sin x + c⟩", "⟨cos x + c⟩", "⟨tan x + c⟩"], "∫cos x dx = sin x + c."),
("15.3", "medium", "The value of the definite integral ∫₀¹ 2x dx is:", "معین تکامل ⟨∫₀¹ 2x dx⟩ کی قدر ہے:",
 ["1", "2", "0", "1/2"], ["⟨1⟩", "⟨2⟩", "⟨0⟩", "⟨1/2⟩"], "∫2x dx = x²; [x²]₀¹ = 1 − 0 = 1."),
("15.1", "medium", "Integration is the reverse process of:", "تکامل کس عمل کا الٹ ہے؟",
 ["differentiation", "addition", "multiplication", "factorization"], ["تفرق", "جمع", "ضرب", "عامل بندی"], "Integration is anti-differentiation."),
], SHORT=[
("15.1", "easy", "Evaluate ∫ (3x² + 2x + 1) dx.", "⟨∫ (3x² + 2x + 1) dx⟩ معلوم کیجیے۔",
 "∫(3x² + 2x + 1) dx = 3·x³/3 + 2·x²/2 + x + c = x³ + x² + x + c."),
("15.3", "medium", "Evaluate the definite integral ∫₁² x² dx.", "معین تکامل ⟨∫₁² x² dx⟩ معلوم کیجیے۔",
 "∫x² dx = x³/3. So ∫₁² x² dx = [x³/3]₁² = 8/3 − 1/3 = 7/3."),
("15.2", "medium", "Evaluate ∫ 1/x dx and ∫ eˣ dx.", "⟨∫ 1/x dx⟩ اور ⟨∫ eˣ dx⟩ معلوم کیجیے۔",
 "∫ (1/x) dx = ln|x| + c, and ∫ eˣ dx = eˣ + c."),
], LONGA=[
("15.4", "medium", "Find the area bounded by the curve y = x², the x-axis, and the lines x = 0 and x = 3.", "منحنی ⟨y = x²⟩، ⟨x⟩ محور اور خطوط ⟨x = 0⟩ اور ⟨x = 3⟩ سے گھرا ہوا رقبہ معلوم کیجیے۔",
 "The area under a curve y = f(x) between x = a and x = b is given by the definite integral ∫ₐᵇ y dx. Here the area = ∫₀³ x² dx. Integrating, ∫ x² dx = x³/3. So the area = [x³/3]₀³ = (3³/3) − (0/3) = 27/3 − 0 = 9 square units. Thus the required area bounded by the curve, the x-axis and the given lines is 9 square units. (The definite integral measures the area between the curve and the x-axis over the interval.)"),
], LONGB=[
("15.2", "medium", "Explain integration by substitution and evaluate ∫ 2x(x² + 1)³ dx.", "تبدیلی (substitution) کے ذریعے تکامل بیان کیجیے اور ⟨∫ 2x(x² + 1)³ dx⟩ معلوم کیجیے۔",
 "Integration by substitution is used when the integrand contains a function and (a multiple of) its derivative; we replace that function by a new variable to make the integral simple. To evaluate ∫ 2x(x² + 1)³ dx, we notice that the derivative of (x² + 1) is 2x, which is present. Let u = x² + 1, so du/dx = 2x, i.e. du = 2x dx. The integral becomes ∫ u³ du = u⁴/4 + c. Substituting back u = x² + 1 gives (x² + 1)⁴/4 + c. Therefore ∫ 2x(x² + 1)³ dx = (x² + 1)⁴/4 + c. We can check by differentiating: d/dx[(x²+1)⁴/4] = 4(x²+1)³·2x/4 = 2x(x²+1)³, which is the original integrand. Substitution thus turns a difficult integral into a simple power integral."),
])

# ───────────── Chapter 16: Introduction to Analytic Geometry ─────────────
U[16] = dict(MCQ=[
("16.2", "easy", "The slope of the line passing through the points (1, 2) and (3, 6) is:", "نقاط ⟨(1, 2)⟩ اور ⟨(3, 6)⟩ سے گزرنے والے خط کا میلان (slope) ہے:",
 ["2", "1", "4", "1/2"], ["⟨2⟩", "⟨1⟩", "⟨4⟩", "⟨1/2⟩"], "slope = (6−2)/(3−1) = 4/2 = 2."),
("16.2", "easy", "The slope-intercept form of a straight line is:", "سیدھے خط کی میلان-قطع (slope-intercept) صورت ہے:",
 ["y = mx + c", "x = my + c", "xy = c", "y = c"], ["⟨y = mx + c⟩", "⟨x = my + c⟩", "⟨xy = c⟩", "⟨y = c⟩"], "y = mx + c, m = slope, c = y-intercept."),
("16.3", "medium", "Two lines are perpendicular if the product of their slopes is:", "دو خط عمودی ہوتے ہیں اگر ان کے میلانوں کا حاصل ضرب ہو:",
 ["−1", "1", "0", "2"], ["⟨−1⟩", "⟨1⟩", "⟨0⟩", "⟨2⟩"], "Perpendicular: m₁·m₂ = −1; parallel: m₁ = m₂."),
("16.1", "medium", "The distance between the points (0, 0) and (3, 4) is:", "نقاط ⟨(0, 0)⟩ اور ⟨(3, 4)⟩ کے درمیان فاصلہ ہے:",
 ["5", "7", "4", "25"], ["⟨5⟩", "⟨7⟩", "⟨4⟩", "⟨25⟩"], "√(3² + 4²) = √25 = 5."),
], SHORT=[
("16.2", "easy", "Find the slope of the line through (2, 3) and (5, 9).", "⟨(2, 3)⟩ اور ⟨(5, 9)⟩ سے گزرنے والے خط کا میلان معلوم کیجیے۔",
 "Slope m = (y₂ − y₁)/(x₂ − x₁) = (9 − 3)/(5 − 2) = 6/3 = 2. So the slope is 2."),
("16.1", "medium", "Find the distance between the points (1, 2) and (4, 6).", "نقاط ⟨(1, 2)⟩ اور ⟨(4, 6)⟩ کے درمیان فاصلہ معلوم کیجیے۔",
 "Distance = √[(x₂ − x₁)² + (y₂ − y₁)²] = √[(4 − 1)² + (6 − 2)²] = √[9 + 16] = √25 = 5 units."),
("16.2", "medium", "Find the equation of the line with slope 3 passing through the point (0, 2).", "میلان ⟨3⟩ اور نقطہ ⟨(0, 2)⟩ سے گزرنے والے خط کی مساوات معلوم کیجیے۔",
 "Using y = mx + c with m = 3 and the point (0, 2) giving c = 2, the equation is y = 3x + 2."),
], LONGA=[
("16.2", "medium", "Find the equation of the straight line passing through the points (1, 2) and (3, 8).", "نقاط ⟨(1, 2)⟩ اور ⟨(3, 8)⟩ سے گزرنے والے سیدھے خط کی مساوات معلوم کیجیے۔",
 "First find the slope: m = (y₂ − y₁)/(x₂ − x₁) = (8 − 2)/(3 − 1) = 6/2 = 3. Now use the point-slope form of a line, y − y₁ = m(x − x₁), taking the point (1, 2): y − 2 = 3(x − 1). Expanding: y − 2 = 3x − 3, so y = 3x − 1, or in general form 3x − y − 1 = 0. We can check with the second point (3, 8): 3(3) − 8 − 1 = 9 − 9 = 0, which is satisfied. Therefore the required equation of the line is 3x − y − 1 = 0 (that is, y = 3x − 1)."),
], LONGB=[
("16.3", "medium", "Define the slope of a line, and state the conditions for two lines to be parallel and perpendicular, with an example.", "خط کے میلان کی تعریف کیجیے اور دو خطوط کے متوازی اور عمودی ہونے کی شرائط مثال سے بیان کیجیے۔",
 "The slope (gradient) of a line measures its steepness and is the ratio of the change in y to the change in x between any two points on it: m = (y₂ − y₁)/(x₂ − x₁); it equals the tangent of the angle the line makes with the positive x-axis. Two lines with slopes m₁ and m₂ are parallel if and only if their slopes are equal, m₁ = m₂ (they make the same angle and never meet). They are perpendicular if and only if the product of their slopes is −1, m₁·m₂ = −1 (equivalently, one slope is the negative reciprocal of the other). For example, the lines y = 2x + 1 and y = 2x − 3 are parallel because both have slope 2; the lines y = 2x + 1 and y = −½x + 4 are perpendicular because 2 × (−½) = −1. These conditions are used to find equations of lines and to solve geometric problems."),
])

# ───────────── Chapter 17: Linear Inequalities and Linear Programming ─────────────
U[17] = dict(MCQ=[
("17.1", "easy", "The statement 2x + 3 > 7 is an example of a linear:", "جملہ ⟨2x + 3 > 7⟩ ایک خطی ____ کی مثال ہے۔",
 ["inequality", "equation", "function", "identity"], ["نامساوات (اِن ایکوئلٹی)", "مساوات", "تفاعل", "شناخت"],
 "An inequality uses >, <, ≥ or ≤."),
("17.3", "easy", "In linear programming, the quantity to be maximized or minimized is called the:", "خطی پروگرامنگ میں جس مقدار کو زیادہ یا کم کرنا ہو وہ کہلاتی ہے:",
 ["objective function", "constraint", "variable", "feasible region"], ["مقصدی تفاعل (آبجیکٹو فنکشن)", "پابندی", "متغیر", "ممکنہ علاقہ"],
 "The objective function is optimized subject to constraints."),
("17.2", "medium", "The region that satisfies all the constraints in a linear programming problem is called the:", "خطی پروگرامنگ مسئلے میں تمام پابندیوں کو پورا کرنے والا علاقہ کہلاتا ہے:",
 ["feasible region", "objective region", "corner point", "boundary line"], ["ممکنہ علاقہ (فیزیبل ریجن)", "مقصدی علاقہ", "کونے کا نقطہ", "سرحدی خط"],
 "The feasible region satisfies all constraints."),
("17.4", "medium", "The optimal (maximum or minimum) value of the objective function occurs at a:", "مقصدی تفاعل کی بہترین (زیادہ یا کم) قدر ہوتی ہے:",
 ["corner point of the feasible region", "centre of the region", "point outside the region", "origin always"], ["ممکنہ علاقے کے کونے کے نقطے پر", "علاقے کے مرکز پر", "علاقے سے باہر نقطے پر", "ہمیشہ مبدأ پر"],
 "The optimum lies at a vertex (corner) of the feasible region."),
], SHORT=[
("17.1", "easy", "Solve the inequality 3x − 5 < 7.", "نامساوات ⟨3x − 5 < 7⟩ حل کیجیے۔",
 "3x − 5 < 7 ⟹ 3x < 12 ⟹ x < 4. So the solution is all real numbers less than 4 (x < 4)."),
("17.3", "medium", "What is a linear programming problem?", "خطی پروگرامنگ مسئلہ کیا ہے؟",
 "A linear programming problem is one in which we find the maximum or minimum value of a linear objective function (such as profit or cost) subject to a set of linear inequalities called constraints. The variables must also usually be non-negative. The solution is found at a corner point of the feasible region."),
("17.2", "medium", "What is meant by the feasible region and corner points?", "ممکنہ علاقہ اور کونے کے نقاط سے کیا مراد ہے؟",
 "The feasible region is the set of all points (x, y) that satisfy every constraint of a linear programming problem at the same time; it is the common shaded region of the graphs of the inequalities. The corner points (vertices) are the points where the boundary lines of this region meet; the optimal value of the objective function occurs at one of these corner points."),
], LONGA=[
("17.3", "medium", "Maximize P = 3x + 2y subject to x + y ≤ 4, x ≥ 0, y ≥ 0 (describe the method and give the answer).", "⟨P = 3x + 2y⟩ کو ⟨x + y ≤ 4، x ≥ 0، y ≥ 0⟩ کی پابندیوں کے تحت زیادہ سے زیادہ کیجیے (طریقہ اور جواب بیان کیجیے)۔",
 "To solve a linear programming problem graphically: (1) draw the constraints as lines and shade the feasible region. The constraints x ≥ 0, y ≥ 0 keep us in the first quadrant, and x + y ≤ 4 is the region on or below the line x + y = 4. The feasible region is the triangle with corner points (0, 0), (4, 0) and (0, 4). (2) Find the value of the objective function P = 3x + 2y at each corner point: at (0, 0), P = 0; at (4, 0), P = 3(4) + 2(0) = 12; at (0, 4), P = 3(0) + 2(4) = 8. (3) The largest value is at (4, 0), where P = 12. Therefore the maximum value of P is 12, occurring at x = 4, y = 0. This illustrates the corner-point method: the optimum of a linear objective function over a feasible region always occurs at a vertex."),
], LONGB=[
("17.1", "medium", "Explain how to solve a linear inequality in two variables graphically, with an example.", "دو متغیروں والی خطی نامساوات کو خاکہ (گراف) کے ذریعے حل کرنے کا طریقہ مثال سے بیان کیجیے۔",
 "A linear inequality in two variables, such as 2x + y ≤ 6, is solved graphically by finding the region of the plane whose points satisfy it. The steps are: (1) Replace the inequality sign by '=' and draw the boundary line, here 2x + y = 6, by plotting its intercepts (3, 0) and (0, 6). Draw it solid for ≤ or ≥ (points on the line are included) and dashed for < or > (not included). (2) The line divides the plane into two half-planes. Choose a test point not on the line, usually the origin (0, 0): substitute it into the inequality — 2(0) + 0 = 0 ≤ 6 is true. (3) If the test point satisfies the inequality, shade the half-plane containing it; otherwise shade the other side. Here the origin satisfies it, so we shade the side containing the origin. The shaded half-plane (together with the boundary) is the solution. When several inequalities are drawn together, the region common to all the shadings is the feasible region used in linear programming."),
])

# ───────────── Chapter 18: Conic Sections ─────────────
U[18] = dict(MCQ=[
("18.1", "easy", "The equation x² + y² = 25 represents a circle of radius:", "مساوات ⟨x² + y² = 25⟩ کس نصف قطر والے دائرے کو ظاہر کرتی ہے؟",
 ["5", "25", "10", "√5"], ["⟨5⟩", "⟨25⟩", "⟨10⟩", "⟨√5⟩"], "x²+y² = r², so r² = 25, r = 5."),
("18.2", "easy", "The standard equation of a parabola with vertex at the origin opening to the right is:", "مبدأ پر رأس والے دائیں کھلنے والے پیرابولا کی معیاری مساوات ہے:",
 ["y² = 4ax", "x² = 4ay", "x² + y² = a²", "x²/a² + y²/b² = 1"], ["⟨y² = 4ax⟩", "⟨x² = 4ay⟩", "⟨x² + y² = a²⟩", "⟨x²/a² + y²/b² = 1⟩"], "y² = 4ax opens along the x-axis."),
("18.3", "medium", "The curve x²/9 + y²/4 = 1 is a/an:", "منحنی ⟨x²/9 + y²/4 = 1⟩ ہے:",
 ["ellipse", "circle", "parabola", "hyperbola"], ["بیضوی (ایلپس)", "دائرہ", "پیرابولا", "ہائپربولا"], "x²/a² + y²/b² = 1 is an ellipse."),
("18.1", "medium", "The centre of the circle x² + y² = 36 is at:", "دائرہ ⟨x² + y² = 36⟩ کا مرکز ہے:",
 ["the origin (0, 0)", "(6, 6)", "(36, 0)", "(0, 6)"], ["مبدأ ⟨(0, 0)⟩", "⟨(6, 6)⟩", "⟨(36, 0)⟩", "⟨(0, 6)⟩"], "x²+y²=r² is centred at the origin."),
], SHORT=[
("18.1", "easy", "Write the equation of a circle with centre (0, 0) and radius 7.", "مرکز ⟨(0, 0)⟩ اور نصف قطر ⟨7⟩ والے دائرے کی مساوات لکھیے۔",
 "The equation of a circle with centre at the origin and radius r is x² + y² = r². With r = 7, the equation is x² + y² = 49."),
("18.3", "medium", "For the ellipse x²/25 + y²/16 = 1, write the lengths of the semi-major and semi-minor axes.", "بیضوی ⟨x²/25 + y²/16 = 1⟩ کے لیے نیم اکبر اور نیم اصغر محور کی لمبائیاں لکھیے۔",
 "Comparing with x²/a² + y²/b² = 1, a² = 25 and b² = 16, so a = 5 and b = 4. Since a > b, the semi-major axis is 5 and the semi-minor axis is 4 (the major axis lies along the x-axis)."),
("18.2", "medium", "Name the four types of conic sections.", "مخروطی مقاطع (conic sections) کی چار اقسام کے نام لکھیے۔",
 "The four conic sections are the circle, the ellipse, the parabola and the hyperbola. They are obtained by cutting a double cone with a plane at different angles."),
], LONGA=[
("18.1", "medium", "Find the equation of the circle with centre (2, −3) and radius 4, and expand it to general form.", "مرکز ⟨(2, −3)⟩ اور نصف قطر ⟨4⟩ والے دائرے کی مساوات معلوم کیجیے اور اسے عام صورت میں پھیلائیے۔",
 "The equation of a circle with centre (h, k) and radius r is (x − h)² + (y − k)² = r². Here h = 2, k = −3 and r = 4, so the equation is (x − 2)² + (y + 3)² = 16. Expanding: (x² − 4x + 4) + (y² + 6y + 9) = 16, which gives x² + y² − 4x + 6y + 13 = 16, so x² + y² − 4x + 6y − 3 = 0. This is the general form of the circle. (In the general form x² + y² + 2gx + 2fy + c = 0, the centre is (−g, −f) and the radius is √(g² + f² − c); here g = −2, f = 3, c = −3, giving centre (2, −3) and radius √(4 + 9 + 3) = √16 = 4, which checks.)"),
], LONGB=[
("18.3", "medium", "Define the ellipse and the hyperbola and write their standard equations, noting the main difference.", "بیضوی (ellipse) اور ہائپربولا کی تعریف کیجیے، ان کی معیاری مساوات لکھیے اور بنیادی فرق بیان کیجیے۔",
 "A conic section is the curve formed when a plane cuts a cone. An ellipse is the set of all points in a plane the sum of whose distances from two fixed points (the foci) is constant; it is a closed, oval curve. Its standard equation, with centre at the origin, is x²/a² + y²/b² = 1, where a and b are the semi-axes; if a > b the major axis is along the x-axis. A hyperbola is the set of all points the difference of whose distances from two fixed foci is constant; it is an open curve with two separate branches. Its standard equation, with centre at the origin, is x²/a² − y²/b² = 1. The main difference is the sign between the terms: the ellipse has a plus sign (giving a single closed curve), while the hyperbola has a minus sign (giving two open branches that approach straight-line asymptotes). Both, together with the circle (a special ellipse) and the parabola, make up the conic sections, which appear in the paths of planets, projectiles and many designs."),
])

# ───────────── Chapter 19: Differential Equations ─────────────
U[19] = dict(MCQ=[
("19.1", "easy", "An equation that contains derivatives of a function is called a:", "جس مساوات میں کسی تفاعل کے تفرق موجود ہوں وہ کہلاتی ہے:",
 ["differential equation", "linear equation", "quadratic equation", "identity"], ["تفرقی مساوات (ڈفرینشل ایکویشن)", "خطی مساوات", "دو درجی مساوات", "شناخت"],
 "A differential equation involves derivatives."),
("19.1", "easy", "The order of the differential equation dy/dx + y = 0 is:", "تفرقی مساوات ⟨dy/dx + y = 0⟩ کا درجہ (order) ہے:",
 ["1", "2", "0", "3"], ["⟨1⟩", "⟨2⟩", "⟨0⟩", "⟨3⟩"], "Order = order of the highest derivative = 1."),
("19.3", "medium", "The general solution of dy/dx = k y is:", "⟨dy/dx = k y⟩ کا عمومی حل ہے:",
 ["y = Ce^(kx)", "y = kx + C", "y = Cx", "y = kx²"], ["⟨y = Ce^(kx)⟩", "⟨y = kx + C⟩", "⟨y = Cx⟩", "⟨y = kx²⟩"], "dy/y = k dx integrates to y = Ce^{kx}."),
("19.1", "medium", "The degree of the differential equation (dy/dx)² + y = x is:", "تفرقی مساوات ⟨(dy/dx)² + y = x⟩ کی ڈگری (degree) ہے:",
 ["2", "1", "0", "3"], ["⟨2⟩", "⟨1⟩", "⟨0⟩", "⟨3⟩"], "Degree = power of the highest-order derivative = 2."),
], SHORT=[
("19.1", "easy", "Define the order and degree of a differential equation.", "تفرقی مساوات کے درجہ (order) اور ڈگری (degree) کی تعریف کیجیے۔",
 "The order of a differential equation is the order of the highest derivative present in it. The degree is the power (exponent) of that highest-order derivative, when the equation is written as a polynomial in the derivatives, free from radicals and fractions. For example, (dy/dx)² + y = x has order 1 and degree 2."),
("19.3", "medium", "Solve the differential equation dy/dx = 3x².", "تفرقی مساوات ⟨dy/dx = 3x²⟩ حل کیجیے۔",
 "Separating variables, dy = 3x² dx. Integrating both sides: ∫dy = ∫3x² dx, so y = x³ + C, where C is the constant of integration. This is the general solution."),
("19.3", "medium", "Solve dy/dx = y by separation of variables.", "متغیرات کی علیحدگی سے ⟨dy/dx = y⟩ حل کیجیے۔",
 "Separate the variables: dy/y = dx. Integrate both sides: ∫(1/y) dy = ∫dx, giving ln|y| = x + C₁. Taking exponentials, y = e^{x+C₁} = C e^x, where C = e^{C₁} is a constant. So the solution is y = C eˣ."),
], LONGA=[
("19.3", "medium", "Explain the method of solving a differential equation by separation of variables, and solve dy/dx = xy.", "متغیرات کی علیحدگی سے تفرقی مساوات حل کرنے کا طریقہ بیان کیجیے اور ⟨dy/dx = xy⟩ حل کیجیے۔",
 "A first-order differential equation can often be solved by separation of variables: we rearrange it so that all the y terms (with dy) are on one side and all the x terms (with dx) are on the other, then integrate both sides. To solve dy/dx = xy: separate the variables by dividing by y and multiplying by dx, giving (1/y) dy = x dx. Now integrate both sides: ∫(1/y) dy = ∫x dx, which gives ln|y| = x²/2 + C₁. Taking exponentials of both sides, y = e^{x²/2 + C₁} = C e^{x²/2}, where C = e^{C₁} is an arbitrary constant. So the general solution is y = C e^{x²/2}. The arbitrary constant C can be found if an initial condition (a known value of y for some x) is given. This method works whenever the equation can be written as f(y) dy = g(x) dx."),
], LONGB=[
("19.2", "medium", "What is a differential equation? Explain its order, degree and general and particular solutions with examples.", "تفرقی مساوات کیا ہے؟ اس کے درجہ، ڈگری اور عمومی و خصوصی حل مثالوں سے بیان کیجیے۔",
 "A differential equation is an equation that relates a function to its derivatives; it describes how a quantity changes. For example, dy/dx = 2x and d²y/dx² + y = 0 are differential equations. The order of a differential equation is the order of the highest derivative in it (dy/dx + y = 0 has order 1; d²y/dx² + y = 0 has order 2). The degree is the power of the highest-order derivative when the equation is a polynomial in derivatives ((dy/dx)² + y = x has degree 2). The general solution of a differential equation contains arbitrary constants (as many as the order); for example, the general solution of dy/dx = 2x is y = x² + C. A particular solution is obtained by giving the constants definite values using initial or boundary conditions; for example, if y = 3 when x = 1, then 3 = 1 + C gives C = 2, so the particular solution is y = x² + 2. Differential equations are widely used to model growth, decay, motion and many natural processes."),
])
