# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, units 12-13 (Exercises 12.1-12.3, 13.1-13.3).
See math11_exercise_helpers.py. ALP 2026-27 removes Ex 12.3 and Ex 13.3 whole (sections 12.4 and 13.7), so those
items are rem (automatic).
Sections: Ex 12.1 Q2 (theorems of limits) and Q3 (algebraic techniques) -> 12.1; Ex 12.1 Q1 (sequences), Q4
(trigonometric limits) and Q5 (limits in terms of e) -> 12.2; Ex 12.2 -> 12.3; Ex 12.3 -> 12.4. Ex 13.1 Q1-Q4
(derivative by definition) -> 13.3, Q5-Q7 and Q9 (tangent lines) -> 13.1, Q8 -> 13.3 (the bank's copy), Q10-Q12
(velocity / rate of change) -> 13.2; Ex 13.2 -> 13.6; Ex 13.3 -> 13.7.
Misprints fixed: Ex 13.2 Q1(iv) prints (1 + √x)(x − x )/√x with the second exponent lost; read as
(1 + √x)(x − x^(3/2))/√x (the book's key (1 − 3x)/(2√x) fits this reading). Ex 13.3 Q2 asks for the rate of change
of stress "at that point" with no point given; read, as the book's key does, at the centre x = 0 (the point of
maximum stress 100). Ex 12.1 Q2(iv) is read as lim (x → 2) √(x³ + 4) (the small exponent has the same shape as the
³ in Q2(v) and (vi); with x² the answer would be 2√2).
Book-key disagreements (my checked answer used): Ex 12.1 Q2(iv) key 0, but √(x³ + 4) → √12 = 2√3 (not 0 for x² + 4
either). Ex 12.2 Q5(ii) key m = 4, but 3m = 3² gives m = 3. Ex 13.1 Q5 key y = 8x + 13, but the tangent through
(2, 5) with slope 8 is y = 8x − 11. Ex 13.2 Q1(v) key 1 − 2x⁻³ + x^(−3/2) (fits (√x − 1/x)²), but the book prints
(√x − 1/√x)², whose derivative is 1 − 1/x². Ex 13.3 Q8 key 191686.6, exact value 64000π − 9375 ≈ 191686.9.
The key also lists an Ex 13.1 Q13 (not differentiable) that is not in the exercise; ignored.
Duplicates (D): Ex 12.1 Q5(v) (bank: Evaluate lim (n → ∞) (1 + 4/n)ⁿ), Ex 13.1 Q8, Ex 13.2 Q4.
Nothing left out. Every answer was worked and checked with sympy."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_F = "Find the limit of the following sequence if it exists: "
_T = "Evaluate the limit by using theorems of limits: "
_A = "Evaluate the limit by using algebraic techniques: "
_E = "Evaluate the limit: "
_X = "Express the limit in terms of e: "
_LR = "Determine the left hand limit and the right hand limit and then find the limit of the function when x → c: "
_D1 = "Find by definition the derivative w.r.t. x of the function "
_D2 = "Find dy/dx from first principle and find the gradient of the curve at the given point: "
_D4 = "Find from first principle the derivative w.r.t. its independent variable of "
_W = "Differentiate w.r.t. x: "
_CAR = "The position of a car after t hours is given by s(t) = 2t³ − 3t² + t (in kilometres). "
_SIG = "Signal strength S(d) at a distance d from a tower is modeled as S(d) = 1000/d². "
_STK = "A stock price grows according to the function P(t) = 50e^(0.05t). "
_INF = "Inflation is modeled by I(t) = I₀e^(0.03t), where I₀ is the initial price index and t is the number of years. "
_REV = ("A company's revenue function is given by R(x) = 1000x − 10x², where x is the number of units produced. "
        "The cost function is C(x) = 300x + 2000. ")
_INV = ("An investment grows according to the function A(t) = 10000(1 + 0.05t)³, where A(t) is the value of the "
        "investment and t is the time in years. ")
_PAR = ("The position of a particle moving along a line is given by s(t) = 5t³ − 12t² + 8t, where s(t) is the "
        "position in meters and t is the time in seconds. ")
_HWY = ("The position of a car traveling along a straight highway is given by x(t) = 30t² − 4t³, where x(t) is the "
        "distance traveled in kilometres and t is the time in hours. ")

ITEMS = [
 # ---- Unit 12: Limit and Continuity
 # Exercise 12.1 (p. 229-230)
 S(12, "12.1", 1, "i", 229, "12.2", _F + "aₙ = (2n + 3)/(n + 1).",
   "aₙ = (2 + 3/n)/(1 + 1/n) → 2/1 = 2. Limit = 2 (convergent)."),
 S(12, "12.1", 1, "ii", 229, "12.2", _F + "bₙ = (2n + 3)/(n² + 1).",
   "Divide by n²: (2/n + 3/n²)/(1 + 1/n²) → 0/1 = 0. Limit = 0."),
 S(12, "12.1", 1, "iii", 229, "12.2", _F + "cₙ = 5n²/(2n + 3).",
   "cₙ = 5n/(2 + 3/n) → ∞ as n → ∞, so the limit does not exist: the sequence is divergent."),
 S(12, "12.1", 1, "iv", 229, "12.2", _F + "dₙ = (n² − 3n + 1)/(2n² + n + 4).",
   "Divide by n²: (1 − 3/n + 1/n²)/(2 + 1/n + 4/n²) → 1/2. Limit = 1/2."),
 S(12, "12.1", 2, "i", 230, "12.1", _T + "lim (x → 3) (2x + 4).",
   "= 2 lim x + lim 4 = 2(3) + 4 = 10."),
 S(12, "12.1", 2, "ii", 230, "12.1", _T + "lim (x → 1) (3x² − 2x + 4).",
   "= 3(1)² − 2(1) + 4 = 5."),
 S(12, "12.1", 2, "iii", 230, "12.1", _T + "lim (x → 3) √(x² + x + 4).",
   "= √(lim (x² + x + 4)) = √(9 + 3 + 4) = √16 = 4."),
 S(12, "12.1", 2, "iv", 230, "12.1", _T + "lim (x → 2) √(x³ + 4).",
   "= √(2³ + 4) = √12 = 2√3. (The book's key gives 0, which is wrong.)"),
 S(12, "12.1", 2, "v", 230, "12.1", _T + "lim (x → 2) (√(x³ + 1) − √(x² + 5)).",
   "= √(8 + 1) − √(4 + 5) = 3 − 3 = 0."),
 S(12, "12.1", 2, "vi", 230, "12.1", _T + "lim (x → −2) (2x³ + 5x)/(3x − 2).",
   "Denominator limit = −8 ≠ 0, so limit = (2(−8) + 5(−2))/(3(−2) − 2) = (−26)/(−8) = 13/4."),
 S(12, "12.1", 3, "i", 230, "12.1", _A + "lim (x → −1) (x³ − x)/(x + 1).",
   "(x³ − x)/(x + 1) = x(x − 1)(x + 1)/(x + 1) = x(x − 1) → (−1)(−2) = 2."),
 S(12, "12.1", 3, "ii", 230, "12.1", _A + "lim (x → 3) (x² − 5x + 6)/(x² − 2x − 3).",
   "= (x − 2)(x − 3)/((x − 3)(x + 1)) = (x − 2)/(x + 1) → 1/4."),
 S(12, "12.1", 3, "iii", 230, "12.1", _A + "lim (x → 2) (x³ − 8)/(x² − 5x + 6).",
   "= (x − 2)(x² + 2x + 4)/((x − 2)(x − 3)) = (x² + 2x + 4)/(x − 3) → 12/(−1) = −12."),
 S(12, "12.1", 3, "iv", 230, "12.1", _A + "lim (x → 1) (x³ − 3x² + 3x − 1)/(x³ − x).",
   "= (x − 1)³/(x(x − 1)(x + 1)) = (x − 1)²/(x(x + 1)) → 0/2 = 0."),
 S(12, "12.1", 3, "v", 230, "12.1", _A + "lim (x → 2) (x³ − 6x² + 12x − 8)/(x³ − 4x).",
   "= (x − 2)³/(x(x − 2)(x + 2)) = (x − 2)²/(x(x + 2)) → 0/8 = 0."),
 S(12, "12.1", 3, "vi", 230, "12.1", _A + "lim (x → 1) (x⁴ − 1)/(x² − 3x + 2).",
   "= (x − 1)(x + 1)(x² + 1)/((x − 1)(x − 2)) = (x + 1)(x² + 1)/(x − 2) → (2)(2)/(−1) = −4."),
 L(12, "12.1", 3, "vii", 230, "12.1", _A + "lim (x → 2) (x − 2)/(√(x + 2) − √(6 − x)).",
   "Multiply by the conjugate √(x + 2) + √(6 − x): denominator becomes (x + 2) − (6 − x) = 2x − 4 = 2(x − 2).\n"
   "So the expression = (x − 2)(√(x + 2) + √(6 − x))/(2(x − 2)) = (√(x + 2) + √(6 − x))/2 → (2 + 2)/2 = 2."),
 S(12, "12.1", 3, "viii", 230, "12.1", _A + "lim (h → 0) (√(x + h) − √x)/h.",
   "Multiply by √(x + h) + √x: = h/(h(√(x + h) + √x)) = 1/(√(x + h) + √x) → 1/(2√x)."),
 L(12, "12.1", 3, "ix", 230, "12.1", _A + "lim (x → a) (xⁿ − aⁿ)/(xᵐ − aᵐ).",
   "Divide numerator and denominator by (x − a): = [(xⁿ − aⁿ)/(x − a)] / [(xᵐ − aᵐ)/(x − a)].\n"
   "Using lim (x → a) (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹: limit = naⁿ⁻¹/(maᵐ⁻¹) = (n/m)aⁿ⁻ᵐ."),
 S(12, "12.1", 4, "i", 230, "12.2", _E + "lim (x → 0) sin 5x / x.",
   "= 5 lim (x → 0) sin 5x/(5x) = 5(1) = 5."),
 S(12, "12.1", 4, "ii", 230, "12.2", _E + "lim (x → 0) sin x° / x.",
   "x° = πx/180 radians, so sin x°/x = (π/180) · sin(πx/180)/(πx/180) → π/180."),
 S(12, "12.1", 4, "iii", 230, "12.2", _E + "lim (θ → 0) (1 − cos θ)/sin θ.",
   "= 2sin²(θ/2)/(2 sin(θ/2) cos(θ/2)) = tan(θ/2) → 0."),
 L(12, "12.1", 4, "iv", 230, "12.2", _E + "lim (x → π/4) (sin x − cos x)/(x − π/4).",
   "sin x − cos x = √2 (sin x cos π/4 − cos x sin π/4) = √2 sin(x − π/4).\n"
   "Let t = x − π/4 → 0: limit = √2 lim (t → 0) sin t/t = √2."),
 L(12, "12.1", 4, "v", 230, "12.2", _E + "lim (x → 0) (cos ax − cos bx)/x².",
   "cos ax − cos bx = −2 sin((a + b)x/2) sin((a − b)x/2).\n"
   "Limit = −2 · ((a + b)/2)((a − b)/2) · lim [sin((a + b)x/2)/((a + b)x/2)] · [sin((a − b)x/2)/((a − b)x/2)]\n"
   "= −(a² − b²)/2 = (b² − a²)/2."),
 L(12, "12.1", 4, "vi", 230, "12.2", _E + "lim (x → π/4) (tan x − 1)/(x − π/4).",
   "tan x − 1 = (sin x − cos x)/cos x = √2 sin(x − π/4)/cos x.\n"
   "Limit = √2 · lim sin(x − π/4)/(x − π/4) · 1/cos(π/4) = √2 · 1 · √2 = 2."),
 S(12, "12.1", 4, "vii", 230, "12.2", _E + "lim (x → 0) (1 − cos 2x)/x².",
   "1 − cos 2x = 2sin²x, so limit = 2 (lim sin x/x)² = 2."),
 L(12, "12.1", 4, "viii", 230, "12.2", _E + "lim (x → 0) (cos ax − cos bx)/(cos cx − cos dx).",
   "Divide numerator and denominator by x²: lim (cos ax − cos bx)/x² = (b² − a²)/2 and "
   "lim (cos cx − cos dx)/x² = (d² − c²)/2.\nLimit = (b² − a²)/(d² − c²) = (a² − b²)/(c² − d²)."),
 S(12, "12.1", 4, "ix", 230, "12.2", _E + "lim (x → 1) (x³ − 1)/(x² − 1).",
   "= (x − 1)(x² + x + 1)/((x − 1)(x + 1)) = (x² + x + 1)/(x + 1) → 3/2."),
 L(12, "12.1", 4, "x", 230, "12.2", _E + "lim (x → 3) (x² − x log x + 3 log x − 9)/(x − 3).",
   "Numerator = (x² − 9) − log x (x − 3) = (x − 3)(x + 3 − log x).\n"
   "So the expression = x + 3 − log x → 6 − log 3 (natural log; ≈ 4.90)."),
 L(12, "12.1", 4, "xi", 230, "12.2", _E + "lim (x → 0) x(2ˣ − 1)/(1 − cos x).",
   "1 − cos x = 2sin²(x/2). Expression = x(2ˣ − 1)/(2sin²(x/2)) = [(2ˣ − 1)/x] · [(x/2)/sin(x/2)]² · 2.\n"
   "Using lim (2ˣ − 1)/x = log 2: limit = log 2 · 1 · 2 = 2 log 2 (= 2 ln 2)."),
 S(12, "12.1", 5, "i", 230, "12.2", _X + "lim (n → +∞) (1 + 1/n)²ⁿ.",
   "= [lim (1 + 1/n)ⁿ]² = e²."),
 S(12, "12.1", 5, "ii", 230, "12.2", _X + "lim (n → +∞) (1 + 1/n)^(n/2).",
   "= [lim (1 + 1/n)ⁿ]^(1/2) = e^(1/2) = √e."),
 S(12, "12.1", 5, "iii", 230, "12.2", _X + "lim (n → +∞) (1 − 1/n)ⁿ.",
   "= [lim (1 + 1/(−n))^(−n)]⁻¹ = e⁻¹ = 1/e."),
 S(12, "12.1", 5, "iv", 230, "12.2", _X + "lim (n → +∞) (1 + 1/(3n))ⁿ.",
   "= [lim (1 + 1/(3n))³ⁿ]^(1/3) = e^(1/3)."),
 D(12, "12.1", 5, "v", "12.2", "Evaluate lim (n → ∞) (1 + 4/n)ⁿ."),
 S(12, "12.1", 5, "vi", 230, "12.2", _X + "lim (x → 0) (1 + 3x)^(2/x).",
   "= [lim (1 + 3x)^(1/(3x))]⁶ = e⁶."),
 S(12, "12.1", 5, "vii", 230, "12.2", _X + "lim (x → 0) (1 + 2x²)^(1/x²).",
   "= [lim (1 + 2x²)^(1/(2x²))]² = e²."),
 S(12, "12.1", 5, "viii", 230, "12.2", _X + "lim (x → 0) (e^(ax) − e^(bx))/(abx).",
   "= (1/(ab)) [a · lim (e^(ax) − 1)/(ax) − b · lim (e^(bx) − 1)/(bx)] = (a − b)/(ab)."),
 S(12, "12.1", 5, "ix", 230, "12.2", _X + "lim (x → ∞) (x/(1 + x))ˣ.",
   "= 1/lim (1 + 1/x)ˣ = 1/e."),
 S(12, "12.1", 5, "x", 230, "12.2", _X + "lim (x → 0) (e^(1/x) − 1)/(e^(1/x) + 1), x < 0.",
   "As x → 0⁻, 1/x → −∞ and e^(1/x) → 0, so limit = (0 − 1)/(0 + 1) = −1."),
 S(12, "12.1", 5, "xi", 230, "12.2", _X + "lim (x → 0) (e^(1/x) − 1)/(e^(1/x) + 1), x > 0.",
   "Divide by e^(1/x): (1 − e^(−1/x))/(1 + e^(−1/x)); as x → 0⁺, e^(−1/x) → 0, so limit = 1."),
 S(12, "12.1", 5, "xii", 230, "12.2", _X + "lim (x → 2) (eˣ − e²)/(x − 2).",
   "Let h = x − 2: = e² lim (h → 0) (eʰ − 1)/h = e²."),
 # Exercise 12.2 (p. 233-234)
 S(12, "12.2", 1, "i", 233, "12.3", _LR + "f(x) = 2x² + x − 5, c = 1.",
   "LHL = RHL = 2(1)² + 1 − 5 = −2 (a polynomial), so lim (x → 1) f(x) = −2."),
 S(12, "12.2", 1, "ii", 233, "12.3", _LR + "f(x) = (x² − 9)/(x − 3), c = −3.",
   "For x ≠ 3, f(x) = x + 3. LHL = RHL = −3 + 3 = 0, so lim (x → −3) f(x) = 0."),
 S(12, "12.2", 1, "iii", 233, "12.3", _LR + "f(x) = |x − 5|, c = 5.",
   "LHL: x < 5, f(x) = 5 − x → 0. RHL: x > 5, f(x) = x − 5 → 0. Both 0, so lim (x → 5) f(x) = 0."),
 L(12, "12.2", 2, "i", 233, "12.3",
   "Discuss the continuity of f(x) at x = c: f(x) = 2x + 5 if x ≤ 2, 4x + 1 if x > 2; c = 2.",
   "f(2) = 2(2) + 5 = 9.\nLHL = lim (x → 2⁻) (2x + 5) = 9; RHL = lim (x → 2⁺) (4x + 1) = 9.\n"
   "So lim (x → 2) f(x) = 9 = f(2): f is continuous at x = 2."),
 L(12, "12.2", 2, "ii", 233, "12.3",
   "Discuss the continuity of f(x) at x = c: f(x) = 3x − 1 if x < 1, 4 if x = 1, 2x if x > 1; c = 1.",
   "f(1) = 4.\nLHL = lim (x → 1⁻) (3x − 1) = 2; RHL = lim (x → 1⁺) 2x = 2, so lim (x → 1) f(x) = 2.\n"
   "But 2 ≠ f(1) = 4, so f is discontinuous at x = 1."),
 L(12, "12.2", 3, "", 233, "12.3",
   "If f(x) = 3x if x ≤ −2, x² − 1 if −2 < x < 2, 3 if x ≥ 2, discuss continuity at x = 2 and x = −2.",
   "At x = 2: f(2) = 3; LHL = lim (x → 2⁻) (x² − 1) = 3; RHL = 3. Limit = 3 = f(2), so f is continuous at x = 2.\n"
   "At x = −2: f(−2) = 3(−2) = −6; LHL = lim 3x = −6; RHL = lim (x² − 1) = 3.\n"
   "LHL ≠ RHL, so lim (x → −2) f(x) does not exist: f is discontinuous at x = −2."),
 S(12, "12.2", 4, "", 234, "12.3",
   "If f(x) = x + 2 for x ≤ −1 and c + 2 for x > −1, find c so that lim (x → −1) f(x) exists.",
   "LHL = −1 + 2 = 1; RHL = c + 2. The limit exists when c + 2 = 1, i.e. c = −1."),
 L(12, "12.2", 5, "i", 234, "12.3",
   "Find the values of m and n so that the function f is continuous at x = 3: f(x) = mx if x < 3, n if x = 3, "
   "−2x + 9 if x > 3.",
   "LHL = lim (x → 3⁻) mx = 3m; RHL = lim (x → 3⁺) (−2x + 9) = 3; f(3) = n.\n"
   "Continuity needs 3m = 3 = n, so m = 1, n = 3."),
 S(12, "12.2", 5, "ii", 234, "12.3",
   "Find the value of m so that the function f is continuous at x = 3: f(x) = mx if x < 3, x² if x ≥ 3.",
   "LHL = 3m; RHL = f(3) = 3² = 9. So 3m = 9, m = 3. (The book's key gives m = 4, which is wrong.)"),
 L(12, "12.2", 6, "", 234, "12.3",
   "f(x) = (√(2x + 5) − √(x + 7))/(x − 2) for x ≠ 2 and f(x) = k for x = 2. Find the value of k so that f is "
   "continuous at x = 2.",
   "Multiply by √(2x + 5) + √(x + 7): numerator (2x + 5) − (x + 7) = x − 2.\n"
   "So f(x) = 1/(√(2x + 5) + √(x + 7)) → 1/(3 + 3) = 1/6 as x → 2.\nContinuity needs k = f(2) = 1/6."),
 L(12, "12.2", 7, "", 234, "12.3",
   "Given the function f(x) = 2x + 3 for x ≤ 1 and −x + 4 for x > 1, discuss the limit and continuity at x = 1.",
   "f(1) = 2(1) + 3 = 5.\nLHL = lim (x → 1⁻) (2x + 3) = 5; RHL = lim (x → 1⁺) (−x + 4) = 3.\n"
   "LHL ≠ RHL, so lim (x → 1) f(x) does not exist and f is discontinuous at x = 1."),
 # Exercise 12.3 (p. 235-236) - removed by ALP 2026-27
 S(12, "12.3", 1, "", 235, "12.4",
   "A substance decays exponentially following the formula A(t) = A₀e^(−0.1t), where A₀ is the initial amount. "
   "Find the limit of A(t) as t → ∞.",
   "As t → ∞, e^(−0.1t) → 0, so lim A(t) = A₀ × 0 = 0: the substance decays away completely."),
 S(12, "12.3", 2, "", 235, "12.4",
   "A town's population is modeled by P(t) = 100,000/(1 + 9e^(−0.5t)). What is the long-term population as t → ∞?",
   "As t → ∞, e^(−0.5t) → 0, so P(t) → 100,000/(1 + 0) = 100,000."),
 S(12, "12.3", 3, "", 236, "12.4",
   "A company's weekly sales (in thousands) follow the function S(t) = 500t/(t + 10). What is the limit of S(t) "
   "as t → ∞ and what does it represent?",
   "S(t) = 500/(1 + 10/t) → 500 as t → ∞. Weekly sales level off at 500 thousand: the long-run maximum (saturation) "
   "level of sales."),
 S(12, "12.3", 4, "i", 236, "12.4", _SIG + "What is the signal strength at d = 10?",
   "S(10) = 1000/10² = 10."),
 S(12, "12.3", 4, "ii", 236, "12.4", _SIG + "What happens to signal strength as d → ∞?",
   "As d → ∞, d² → ∞, so S(d) = 1000/d² → 0: the signal fades to zero far from the tower."),
 S(12, "12.3", 5, "i", 236, "12.4", _STK + "Find the limit of P(t) as t → ∞.",
   "e^(0.05t) → ∞ as t → ∞, so P(t) → ∞: the price grows without bound."),
 S(12, "12.3", 5, "ii", 236, "12.4", _STK + "Calculate the price after 10 years.",
   "P(10) = 50e^(0.5) = 50 × 1.6487 ≈ 82.44."),
 S(12, "12.3", 6, "", 236, "12.4",
   "The factory's cost function is given as C(x) = 10x + 500 if x ≤ 100, 12x + 300 if x > 100. Is the cost "
   "function continuous at x = 100?",
   "C(100) = 10(100) + 500 = 1500; LHL = 1500; RHL = lim (x → 100⁺) (12x + 300) = 1500. All equal, so yes, C is "
   "continuous at x = 100."),
 S(12, "12.3", 7, "i", 236, "12.4", _INF + "Find the inflation rate after 5 years if I₀ = 100.",
   "I(5) = 100e^(0.15) ≈ 116.18, so prices have risen by about 16.18% after 5 years."),
 S(12, "12.3", 7, "ii", 236, "12.4", _INF + "What is the expected price index after 10 years? (I₀ = 100)",
   "I(10) = 100e^(0.3) ≈ 134.99."),
 S(12, "12.3", 8, "", 236, "12.4",
   "The cost to produce x units is C(x) = 5x + 20 if x ≤ 10, 6x + 10 if x > 10. Is the cost function continuous "
   "at x = 10?",
   "C(10) = 5(10) + 20 = 70; LHL = 70; RHL = lim (x → 10⁺) (6x + 10) = 70. All equal, so yes, C is continuous at "
   "x = 10."),

 # ---- Unit 13: Differentiation
 # Exercise 13.1 (p. 248)
 L(13, "13.1", 1, "i", 248, "13.3", _D1 + "f(x) = 2x² + 1.",
   "f(x + h) − f(x) = 2(x + h)² + 1 − 2x² − 1 = 4xh + 2h².\n"
   "f′(x) = lim (h → 0) (4xh + 2h²)/h = lim (4x + 2h) = 4x."),
 L(13, "13.1", 1, "ii", 248, "13.3", _D1 + "f(x) = 2 − √x.",
   "f(x + h) − f(x) = −(√(x + h) − √x) = −h/(√(x + h) + √x).\n"
   "f′(x) = lim (h → 0) −1/(√(x + h) + √x) = −1/(2√x)."),
 L(13, "13.1", 1, "iii", 248, "13.3", _D1 + "f(x) = 1/√x.",
   "f(x + h) − f(x) = (√x − √(x + h))/(√x√(x + h)) = −h/(√x√(x + h)(√x + √(x + h))).\n"
   "f′(x) = lim (h → 0) −1/(√x√(x + h)(√x + √(x + h))) = −1/(x · 2√x) = −(1/2)x^(−3/2)."),
 L(13, "13.1", 1, "iv", 248, "13.3", _D1 + "f(x) = x(x − 3).",
   "f(x) = x² − 3x. f(x + h) − f(x) = 2xh + h² − 3h.\nf′(x) = lim (h → 0) (2x + h − 3) = 2x − 3."),
 L(13, "13.1", 2, "i", 248, "13.3", _D2 + "y = √(x + 2) at x = 6.",
   "dy/dx = lim (h → 0) (√(x + h + 2) − √(x + 2))/h = lim 1/(√(x + h + 2) + √(x + 2)) = 1/(2√(x + 2)).\n"
   "At x = 6: gradient = 1/(2√8) = 1/(4√2)."),
 L(13, "13.1", 2, "ii", 248, "13.3", _D2 + "y = 1/√(x + a) at x = a.",
   "δy = (√(x + a) − √(x + h + a))/(√(x + a)√(x + h + a)) = −h/(√(x + a)√(x + h + a)(√(x + a) + √(x + h + a))).\n"
   "dy/dx = −1/((x + a) · 2√(x + a)) = −1/(2(x + a)^(3/2)).\n"
   "At x = a: gradient = −1/(2(2a)^(3/2)) = −1/(4√2 a^(3/2))."),
 L(13, "13.1", 3, "i", 248, "13.3", "Find the derivative of x^(2/3) at x = 8 from the first principle.",
   "f′(8) = lim (h → 0) ((8 + h)^(2/3) − 8^(2/3))/h. Let u = (8 + h)^(1/3), so "
   "h = u³ − 8 and u → 2:\nf′(8) = lim (u → 2) (u² − 4)/(u³ − 8) = lim (u + 2)/(u² + 2u + 4) = 4/12 = 1/3.\n"
   "(In general f′(x) = (2/3)x^(−1/3); at x = 8 this is (2/3)(1/2) = 1/3.)"),
 L(13, "13.1", 3, "ii", 248, "13.3", "Find the derivative of x² + 2x + 3 by definition.",
   "f(x + h) − f(x) = (x + h)² + 2(x + h) + 3 − x² − 2x − 3 = 2xh + h² + 2h.\n"
   "f′(x) = lim (h → 0) (2x + h + 2) = 2x + 2."),
 L(13, "13.1", 4, "i", 248, "13.3", _D4 + "(3x − 2)⁻².",
   "f(x + h) − f(x) = 1/(3x + 3h − 2)² − 1/(3x − 2)² = [(3x − 2)² − (3x + 3h − 2)²]/((3x + 3h − 2)²(3x − 2)²)\n"
   "= −3h(6x + 3h − 4)/((3x + 3h − 2)²(3x − 2)²).\n"
   "f′(x) = lim (h → 0) −3(6x + 3h − 4)/((3x + 3h − 2)²(3x − 2)²) = −3 · 2(3x − 2)/(3x − 2)⁴ = −6/(3x − 2)³."),
 L(13, "13.1", 4, "ii", 248, "13.3", _D4 + "(2t + 3)⁵.",
   "f(t + h) − f(t) = (2t + 3 + 2h)⁵ − (2t + 3)⁵. Expand by the binomial theorem:\n"
   "= 5(2t + 3)⁴(2h) + (terms with h², h³, ...).\n"
   "f′(t) = lim (h → 0) [10(2t + 3)⁴ + terms with h] = 10(2t + 3)⁴."),
 L(13, "13.1", 4, "iii", 248, "13.3", _D4 + "(aw + b)⁷.",
   "f(w + h) − f(w) = (aw + b + ah)⁷ − (aw + b)⁷ = 7(aw + b)⁶(ah) + (terms with h², h³, ...).\n"
   "f′(w) = lim (h → 0) [7a(aw + b)⁶ + terms with h] = 7a(aw + b)⁶."),
 S(13, "13.1", 5, "", 248, "13.1", "Find the gradient and equation of the tangent line to y = 3x² − 4x + 1 at x = 2.",
   "dy/dx = 6x − 4 = 8 at x = 2; y(2) = 12 − 8 + 1 = 5. Tangent: y − 5 = 8(x − 2), i.e. y = 8x − 11. "
   "(The book's key gives y = 8x + 13, which does not pass through (2, 5).)"),
 S(13, "13.1", 6, "", 248, "13.1", "For the function f(x) = 2x³ + x, calculate the equation of the tangent line at x = −1.",
   "f′(x) = 6x² + 1 = 7 at x = −1; f(−1) = −3. Tangent: y + 3 = 7(x + 1), i.e. y = 7x + 4."),
 S(13, "13.1", 7, "", 248, "13.1",
   "Find the coordinates of the point of tangency and the equation of the tangent line for f(x) = x³ − 2x + 1 at x = 1.",
   "f(1) = 0, so the point is (1, 0). f′(x) = 3x² − 2 = 1 at x = 1. Tangent: y = x − 1."),
 D(13, "13.1", 8, "", "13.3", "Find the gradient of the curve f(x) = 3x² + 2x at x = 1."),
 S(13, "13.1", 9, "", 248, "13.1", "Find the gradient and an equation of the tangent line to the graph of f(x) = √x at x = 9.",
   "f′(x) = 1/(2√x) = 1/6 at x = 9; f(9) = 3. Tangent: y − 3 = (x − 9)/6, i.e. 6y = x + 9 (x − 6y + 9 = 0)."),
 S(13, "13.1", 10, "i", 248, "13.2", _CAR + "Find the average velocity over the interval [1, 4].",
   "s(4) = 128 − 48 + 4 = 84 km, s(1) = 2 − 3 + 1 = 0. Average velocity = (84 − 0)/(4 − 1) = 28 km/h."),
 S(13, "13.1", 10, "ii", 248, "13.2", _CAR + "Find the instantaneous velocity at t = 2.",
   "v = s′(t) = 6t² − 6t + 1; v(2) = 24 − 12 + 1 = 13 km/h."),
 S(13, "13.1", 11, "", 248, "13.2",
   "A stone is thrown upwards and its height after t seconds is given by s(t) = −16t² + 32t + 10 (in feet). "
   "Find the instantaneous velocity at t = 1.",
   "v = s′(t) = −32t + 32; v(1) = 0 ft/s (the stone is at its highest point)."),
 S(13, "13.1", 12, "", 248, "13.2",
   "The outdoor temperature (in °C) over time is modeled by T(t) = −t² + 12t + 10, where t is the time in hours. "
   "Find the instantaneous rate of change at t = 2.",
   "T′(t) = −2t + 12; T′(2) = 8 °C per hour."),
 # Exercise 13.2 (p. 254-255)
 S(13, "13.2", 1, "i", 254, "13.6", _W + "x⁴ + 2x³ + x².", "d/dx = 4x³ + 6x² + 2x."),
 S(13, "13.2", 1, "ii", 254, "13.6", _W + "x⁻³ + 2x^(−3/2) + 3.",
   "d/dx = −3x⁻⁴ + 2(−3/2)x^(−5/2) + 0 = −3x⁻⁴ − 3x^(−5/2) = −3(1/x⁴ + 1/x^(5/2))."),
 S(13, "13.2", 1, "iii", 254, "13.6", _W + "(2x − 3)/(2x + 1).",
   "Quotient rule: [2(2x + 1) − 2(2x − 3)]/(2x + 1)² = 8/(2x + 1)²."),
 S(13, "13.2", 1, "iv", 254, "13.6", _W + "(1 + √x)(x − x^(3/2))/√x.",
   "y = (1 + √x)(√x − x) = √x − x + x − x^(3/2) = √x − x^(3/2).\n"
   "dy/dx = 1/(2√x) − (3/2)√x = (1 − 3x)/(2√x). (The book prints the second exponent blank; x^(3/2) fits its key.)"),
 S(13, "13.2", 1, "v", 254, "13.6", _W + "(√x − 1/√x)².",
   "y = x − 2 + 1/x, so dy/dx = 1 − 1/x². (The book's key 1 − 2x⁻³ + x^(−3/2) belongs to (√x − 1/x)².)"),
 S(13, "13.2", 1, "vi", 254, "13.6", _W + "(x − 5)(3 − x).",
   "y = −x² + 8x − 15, so dy/dx = 8 − 2x."),
 S(13, "13.2", 1, "vii", 255, "13.6", _W + "(x² + 1)²/(x² − 1).",
   "dy/dx = [4x(x² + 1)(x² − 1) − 2x(x² + 1)²]/(x² − 1)² = 2x(x² + 1)(2x² − 2 − x² − 1)/(x² − 1)²\n"
   "= 2x(x² + 1)(x² − 3)/(x² − 1)²."),
 S(13, "13.2", 1, "viii", 255, "13.6", _W + "(x² + 1)/(x² − 3).",
   "dy/dx = [2x(x² − 3) − 2x(x² + 1)]/(x² − 3)² = −8x/(x² − 3)²."),
 S(13, "13.2", 1, "ix", 255, "13.6", _W + "(2x − 1)/√(x² + 1).",
   "dy/dx = [2√(x² + 1) − (2x − 1) · x/√(x² + 1)]/(x² + 1) = [2(x² + 1) − 2x² + x]/(x² + 1)^(3/2)\n"
   "= (x + 2)/(x² + 1)^(3/2)."),
 L(13, "13.2", 1, "x", 255, "13.6", _W + "√((a − x)/(a + x)).",
   "y = ((a − x)/(a + x))^(1/2). Chain rule: dy/dx = (1/2)((a + x)/(a − x))^(1/2) · d/dx[(a − x)/(a + x)].\n"
   "d/dx[(a − x)/(a + x)] = [−(a + x) − (a − x)]/(a + x)² = −2a/(a + x)².\n"
   "dy/dx = (1/2) · √(a + x)/√(a − x) · (−2a)/(a + x)² = −a/(√(a − x) (a + x)^(3/2))."),
 L(13, "13.2", 1, "xi", 255, "13.6", _W + "√(x² + 1)/√(x² − 1).",
   "y = ((x² + 1)/(x² − 1))^(1/2). d/dx[(x² + 1)/(x² − 1)] = [2x(x² − 1) − 2x(x² + 1)]/(x² − 1)² = −4x/(x² − 1)².\n"
   "dy/dx = (1/2) · √(x² − 1)/√(x² + 1) · (−4x)/(x² − 1)² = −2x/(√(x² + 1) (x² − 1)^(3/2))."),
 L(13, "13.2", 2, "", 255, "13.6", "Find dy/dx if y = (√x + 1)(x^(3/2) − 1)/(x^(1/2) − 1), (x ≠ 1).",
   "Let u = √x: y = (u + 1)(u³ − 1)/(u − 1) = (u + 1)(u² + u + 1) = u³ + 2u² + 2u + 1,\n"
   "i.e. y = x^(3/2) + 2x + 2√x + 1.\n"
   "dy/dx = (3/2)√x + 2 + 1/√x = (3x² − 2x^(3/2) − 3x + 2)/(2√x(√x − 1)²) (the same, as the book's key writes it)."),
 L(13, "13.2", 3, "", 255, "13.6", "Differentiate (√x + 1)(x^(3/2) − 1)/(x^(3/2) − x^(1/2)) with respect to x.",
   "Let u = √x: y = (u + 1)(u − 1)(u² + u + 1)/(u(u − 1)(u + 1)) = (u² + u + 1)/u = √x + 1 + 1/√x.\n"
   "dy/dx = 1/(2√x) − 1/(2x^(3/2)) = (x − 1)/(2x^(3/2))\n"
   "(= (x³ − 3x² + 3x − 1)/(2√x(x^(3/2) − x^(1/2))²), the book's form)."),
 D(13, "13.2", 4, "", "13.6", "If y = √x − 1/√x, show that 2x dy/dx + y = 2√x."),
 S(13, "13.2", 5, "", 255, "13.6", "If y = x⁴ + 2x² + 2, prove that dy/dx = 4x√(y − 1).",
   "dy/dx = 4x³ + 4x = 4x(x² + 1). y − 1 = x⁴ + 2x² + 1 = (x² + 1)², so √(y − 1) = x² + 1.\n"
   "Hence dy/dx = 4x√(y − 1)."),
 # Exercise 13.3 (p. 256-257) - removed by ALP 2026-27
 S(13, "13.3", 1, "", 256, "13.7",
   "A car's position at time t is given by s(t) = 5t³ − 3t² + t. Find the velocity by differentiating the position "
   "function with respect to time.",
   "v(t) = s′(t) = 15t² − 6t + 1."),
 S(13, "13.3", 2, "", 256, "13.7",
   "Structural stress on a bridge is modeled by the function S(x) = 100 − 5x², where x is the distance from the "
   "center of the bridge. Calculate the rate of change of stress at the center of the bridge (the point of maximum "
   "stress).",
   "S′(x) = −10x. The stress is greatest at x = 0 (S = 100), and there S′(0) = 0. "
   "(The book says only \"at that point\"; its key reads it as the centre: maximum stress 100, rate of change 0.)"),
 S(13, "13.3", 3, "i", 257, "13.7", _REV + "Find the profit function P(x).",
   "P(x) = R(x) − C(x) = 1000x − 10x² − 300x − 2000 = −10x² + 700x − 2000."),
 S(13, "13.3", 3, "ii", 257, "13.7", _REV + "Determine the marginal profit when x = 15.",
   "P(x) = −10x² + 700x − 2000, P′(x) = −20x + 700; P′(15) = −300 + 700 = Rs. 400 per unit."),
 S(13, "13.3", 4, "i", 257, "13.7", _INV + "Find the rate of change of the investment after 8 years.",
   "A′(t) = 10000 · 3(1 + 0.05t)² · 0.05 = 1500(1 + 0.05t)²; A′(8) = 1500(1.4)² = 2940 per year."),
 S(13, "13.3", 4, "ii", 257, "13.7", _INV + "What is the investment value after 8 years?",
   "A(8) = 10000(1.4)³ = 10000 × 2.744 = 27440."),
 S(13, "13.3", 5, "i", 257, "13.7", _PAR + "Determine the velocity of the particle at t = 4 seconds.",
   "v = s′(t) = 15t² − 24t + 8; v(4) = 240 − 96 + 8 = 152 m/s."),
 S(13, "13.3", 5, "ii", 257, "13.7", _PAR + "Find the acceleration at t = 4 seconds.",
   "v = 15t² − 24t + 8, a = v′(t) = 30t − 24; a(4) = 96 m/s²."),
 S(13, "13.3", 5, "iii", 257, "13.7", _PAR + "When is the particle at rest?",
   "At rest when v = 15t² − 24t + 8 = 0: t = (24 ± √96)/30 = (12 ± 2√6)/15, i.e. t ≈ 0.47 s and t ≈ 1.13 s."),
 S(13, "13.3", 6, "i", 257, "13.7", _HWY + "Find the car's velocity at t = 3 hours.",
   "v = x′(t) = 60t − 12t²; v(3) = 180 − 108 = 72 km/h."),
 S(13, "13.3", 6, "ii", 257, "13.7", _HWY + "Determine the car's acceleration at t = 3 hours.",
   "v = 60t − 12t², a = v′(t) = 60 − 24t; a(3) = −12 km/h² (the car is slowing down)."),
 S(13, "13.3", 7, "", 257, "13.7",
   "The stress on a beam under a varying load is given by S(x) = 400x − x³, where S(x) is the stress in pascals (Pa) "
   "and x is the distance from the fixed end in metres. Calculate the rate of change of stress at 6 meters.",
   "S′(x) = 400 − 3x²; S′(6) = 400 − 108 = 292 Pa/m."),
 S(13, "13.3", 8, "", 257, "13.7",
   "The cost C(r) to construct a cylindrical tank depends on the radius of the base, and is given by "
   "C(r) = 8000πr² + 150000/r, where the first term represents the cost of the base and the second term represents "
   "the cost of the walls. Determine the rate of change of the cost at r = 4 metres.",
   "C′(r) = 16000πr − 150000/r²; C′(4) = 64000π − 9375 ≈ 201061.9 − 9375 ≈ 191686.9 per metre."),
]

globals().update(split(ITEMS))
