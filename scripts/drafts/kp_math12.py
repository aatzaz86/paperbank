# -*- coding: utf-8 -*-
"""KP (KPTBB) Mathematics 12 — English only. Written by PaperBank in our own words from the KPTBB Mathematics 12.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
Chapter 1 (Introduction to Symbolic Package: Maple) has 0% weight in the board ToS, so it has no questions.
All numerical answers were rechecked with Python (numeric differentiation/integration and direct evaluation)."""

SECS = {
 # 2 Functions and Limits
 "2.1": "Functions, domain and range", "2.2": "Composition and inverse of functions",
 "2.3": "Limit of a function and theorems on limits", "2.4": "Important limits", "2.5": "Continuity of a function",
 # 3 Differentiation
 "3.1": "Derivative from first principles", "3.2": "Rules of differentiation",
 "3.3": "Chain rule, implicit and parametric differentiation",
 "3.4": "Derivatives of trigonometric and inverse trigonometric functions",
 "3.5": "Derivatives of exponential and logarithmic functions",
 # 4 Higher Order Derivatives and Applications
 "4.1": "Higher order derivatives", "4.2": "Maclaurin and Taylor series",
 "4.3": "Increasing and decreasing functions", "4.4": "Maxima and minima",
 # 5 Differentiation of Vector Functions
 "5.1": "Vector functions, limits and continuity", "5.2": "Derivatives of vector functions",
 "5.3": "Velocity and acceleration",
 # 6 Integration
 "6.1": "Antiderivatives and standard integrals", "6.2": "Integration by substitution",
 "6.3": "Integration by parts", "6.4": "Integration by partial fractions",
 "6.5": "Definite integrals and area under a curve",
 # 7 Plane Analytic Geometry: Straight Line
 "7.1": "Division of a line segment", "7.2": "Slope and equations of a straight line",
 "7.3": "Angle between lines; parallel and perpendicular lines",
 "7.4": "Distance of a point from a line and concurrency of lines",
 # 8 Conics I (circle)
 "8.1": "Equation of a circle", "8.2": "General equation of a circle; centre and radius",
 "8.3": "Tangent and normal to a circle", "8.4": "Circle through given conditions",
 # 9 Conics II
 "9.1": "Parabola", "9.2": "Ellipse", "9.3": "Hyperbola", "9.4": "Tangent and normal to conics",
 # 10 Differential Equations
 "10.1": "Order and degree of a differential equation", "10.2": "Equations with separable variables",
 "10.3": "Homogeneous differential equations", "10.4": "Applications of differential equations",
 # 11 Partial Differentiation
 "11.1": "Functions of two variables", "11.2": "Partial derivatives",
 "11.3": "Homogeneous functions and Euler's theorem", "11.4": "Higher order partial derivatives",
 # 12 Introduction to Numerical Methods
 "12.1": "Bisection method", "12.2": "Newton–Raphson method", "12.3": "Trapezoidal rule", "12.4": "Simpson's rule",
}

U = {}

# ---------------------------------------------------------------- 2 Functions and Limits
U[2] = dict(MCQ=[
 ("2.1", "easy", "The domain of f(x) = √(x − 3) is:", ["[3, ∞)", "(3, ∞)", "(−∞, 3]", "(−∞, ∞)"],
  "√(x − 3) is real only when x − 3 ≥ 0, i.e. x ≥ 3."),
 ("2.2", "easy", "If f(x) = 2x + 1 and g(x) = x², then (f∘g)(2) equals:", ["9", "25", "5", "8"],
  "(f∘g)(2) = f(g(2)) = f(4) = 2(4) + 1 = 9."),
 ("2.2", "medium", "The inverse of f(x) = (x + 5)/3 is:", ["f⁻¹(x) = 3x − 5", "f⁻¹(x) = 3x + 5", "f⁻¹(x) = (x − 5)/3", "f⁻¹(x) = 3/(x + 5)"],
  "Put y = (x + 5)/3, so x = 3y − 5; interchanging gives f⁻¹(x) = 3x − 5."),
 ("2.4", "easy", "The value of lim(x→0) (sin x)/x, with x in radians, is:", ["1", "0", "∞", "−1"],
  "This is a standard limit: (sin x)/x → 1 as x → 0."),
 ("2.4", "medium", "lim(x→∞) (1 + 1/x)ˣ is equal to:", ["e", "1", "0", "∞"],
  "The number e is defined as the limit of (1 + 1/x)ˣ as x → ∞."),
 ("2.5", "hard", "The function f(x) = (x² − 1)/(x − 1) is discontinuous at:", ["x = 1", "x = −1", "x = 0", "x = 2"],
  "f is not defined at x = 1 (division by zero), so it cannot be continuous there."),
], SHORT=[
 ("2.1", "medium", "Find the domain and range of f(x) = √(9 − x²).",
  "f is real when 9 − x² ≥ 0, i.e. −3 ≤ x ≤ 3, so the domain is [−3, 3]. The value 9 − x² runs from 0 to 9 on this interval, "
  "so √(9 − x²) runs from 0 to 3. Range = [0, 3]."),
 ("2.2", "medium", "If f(x) = 3x − 2 and g(x) = x² + 1, find (f∘g)(x) and (g∘f)(x). Is f∘g = g∘f?",
  "(f∘g)(x) = f(x² + 1) = 3(x² + 1) − 2 = 3x² + 1. (g∘f)(x) = g(3x − 2) = (3x − 2)² + 1 = 9x² − 12x + 5. "
  "The two expressions differ, so f∘g ≠ g∘f (composition is not commutative)."),
 ("2.4", "medium", "Evaluate lim(x→0) (sin 5x)/(sin 3x).",
  "Write (sin 5x)/(sin 3x) = [(sin 5x)/(5x)] · [(3x)/(sin 3x)] · (5x)/(3x). As x → 0 the first two factors tend to 1, "
  "so the limit = 5/3."),
 ("2.4", "hard", "Evaluate lim(x→0) (1 + 3x)^(1/x).",
  "Put 3x = t, so 1/x = 3/t and t → 0. Then (1 + 3x)^(1/x) = [(1 + t)^(1/t)]³. Since (1 + t)^(1/t) → e as t → 0, "
  "the limit is e³."),
], LONG=[
 ("2.2", "medium", "a", "Let f(x) = x² − 1 and g(x) = 2x + 3. (i) Find (f∘g)(x) and (g∘f)(x). (ii) Show that f∘g ≠ g∘f. "
  "(iii) Evaluate (f∘g)(−1) and (g∘f)(−1).",
  "(i) (f∘g)(x) = f(2x + 3) = (2x + 3)² − 1 = 4x² + 12x + 8. (g∘f)(x) = g(x² − 1) = 2(x² − 1) + 3 = 2x² + 1.\n"
  "(ii) 4x² + 12x + 8 and 2x² + 1 are different polynomials (e.g. at x = 0 they give 8 and 1), so f∘g ≠ g∘f.\n"
  "(iii) (f∘g)(−1) = 4 − 12 + 8 = 0; (g∘f)(−1) = 2 + 1 = 3."),
 ("2.4", "medium", "a", "Evaluate: (i) lim(x→0) (√(x + 4) − 2)/x   (ii) lim(x→∞) (3x² − 2x + 1)/(5x² + 4).",
  "(i) Multiply by the conjugate: (√(x + 4) − 2)/x × (√(x + 4) + 2)/(√(x + 4) + 2) = (x + 4 − 4)/[x(√(x + 4) + 2)] "
  "= 1/(√(x + 4) + 2). As x → 0 this tends to 1/(2 + 2) = 1/4.\n"
  "(ii) Divide numerator and denominator by x²: (3 − 2/x + 1/x²)/(5 + 4/x²). As x → ∞, 2/x, 1/x², 4/x² → 0, "
  "so the limit = 3/5."),
 ("2.5", "hard", "a", "(i) Find the value of c for which f(x) = cx + 1 for x < 2 and f(x) = x² − 1 for x ≥ 2 is continuous at x = 2. "
  "(ii) Show that g(x) = (x² − 9)/(x − 3) for x ≠ 3, with g(3) = 5, is discontinuous at x = 3.",
  "(i) f(2) = 2² − 1 = 3. Right-hand limit = lim(x→2⁺)(x² − 1) = 3. Left-hand limit = lim(x→2⁻)(cx + 1) = 2c + 1. "
  "For continuity 2c + 1 = 3, so c = 1.\n"
  "(ii) For x ≠ 3, g(x) = (x − 3)(x + 3)/(x − 3) = x + 3, so lim(x→3) g(x) = 6. But g(3) = 5 ≠ 6, so the limit does not equal "
  "the function value and g is discontinuous at x = 3."),
 ("2.4", "medium", "b", "Evaluate: (i) lim(x→0) (1 − cos x)/(x sin x)   (ii) lim(x→∞) (1 + 2/x)ˣ.",
  "(i) 1 − cos x = 2 sin²(x/2) and sin x = 2 sin(x/2) cos(x/2). So (1 − cos x)/(x sin x) = sin(x/2)/(x cos(x/2)) "
  "= (1/2) · [sin(x/2)/(x/2)] · 1/cos(x/2) → (1/2)(1)(1) = 1/2.\n"
  "(ii) Put 2/x = 1/n, so x = 2n and n → ∞: (1 + 1/n)^(2n) = [(1 + 1/n)ⁿ]² → e². Limit = e²."),
])

# ---------------------------------------------------------------- 3 Differentiation
U[3] = dict(MCQ=[
 ("3.2", "easy", "d/dx (x⁵) is equal to:", ["5x⁴", "x⁴", "5x⁵", "4x⁵"],
  "By the power rule d/dx(xⁿ) = nxⁿ⁻¹, so d/dx(x⁵) = 5x⁴."),
 ("3.4", "easy", "d/dx (tan x) is equal to:", ["sec²x", "cosec²x", "−sec²x", "sec x tan x"],
  "tan x = sin x/cos x; the quotient rule gives 1/cos²x = sec²x."),
 ("3.5", "medium", "d/dx [ln(x² + 1)] is equal to:", ["2x/(x² + 1)", "1/(x² + 1)", "x/(x² + 1)", "2x ln(x² + 1)"],
  "By the chain rule, d/dx ln u = u′/u = 2x/(x² + 1)."),
 ("3.4", "medium", "d/dx (sin⁻¹x) is equal to:", ["1/√(1 − x²)", "−1/√(1 − x²)", "1/(1 + x²)", "1/(x√(x² − 1))"],
  "If y = sin⁻¹x then sin y = x, cos y · y′ = 1, so y′ = 1/cos y = 1/√(1 − x²)."),
 ("3.5", "easy", "d/dx (e³ˣ) is equal to:", ["3e³ˣ", "e³ˣ", "e³ˣ/3", "3x e³ˣ⁻¹"],
  "By the chain rule, d/dx(eᵘ) = eᵘ · u′ = 3e³ˣ."),
 ("3.3", "hard", "If x² + y² = 25, then dy/dx is equal to:", ["−x/y", "x/y", "−y/x", "y/x"],
  "Differentiating implicitly: 2x + 2y(dy/dx) = 0, so dy/dx = −x/y."),
], SHORT=[
 ("3.1", "medium", "Find the derivative of f(x) = 1/x from first principles.",
  "f(x + h) − f(x) = 1/(x + h) − 1/x = −h/[x(x + h)]. So [f(x + h) − f(x)]/h = −1/[x(x + h)]. "
  "Taking the limit as h → 0 gives f′(x) = −1/x²."),
 ("3.2", "medium", "Differentiate y = (x² + 1)/(x − 1) with respect to x.",
  "By the quotient rule, dy/dx = [(x − 1)(2x) − (x² + 1)(1)]/(x − 1)² = (2x² − 2x − x² − 1)/(x − 1)² "
  "= (x² − 2x − 1)/(x − 1)²."),
 ("3.3", "easy", "Find dy/dx if x = at² and y = 2at, where a is a constant.",
  "dx/dt = 2at and dy/dt = 2a. So dy/dx = (dy/dt)/(dx/dt) = 2a/(2at) = 1/t."),
 ("3.5", "hard", "Differentiate y = xˣ (x > 0) with respect to x.",
  "Take logarithms: ln y = x ln x. Differentiate: (1/y)(dy/dx) = ln x + x · (1/x) = 1 + ln x. "
  "So dy/dx = y(1 + ln x) = xˣ(1 + ln x)."),
], LONG=[
 ("3.1", "medium", "b", "Find the derivative of f(x) = √x (x > 0) from first principles.",
  "f′(x) = lim(h→0) [√(x + h) − √x]/h. Multiply numerator and denominator by √(x + h) + √x:\n"
  "= lim(h→0) (x + h − x)/[h(√(x + h) + √x)] = lim(h→0) 1/(√(x + h) + √x) = 1/(2√x).\n"
  "So d/dx(√x) = 1/(2√x)."),
 ("3.1", "hard", "b", "Using first principles, show that d/dx (cos x) = −sin x.",
  "Let f(x) = cos x. f(x + h) − f(x) = cos(x + h) − cos x = −2 sin(x + h/2) sin(h/2).\n"
  "So [f(x + h) − f(x)]/h = −sin(x + h/2) · [sin(h/2)/(h/2)].\n"
  "As h → 0, sin(x + h/2) → sin x and sin(h/2)/(h/2) → 1. Hence f′(x) = −sin x."),
 ("3.3", "medium", "b", "If x³ + y³ = 3axy, where a is a constant, find dy/dx.",
  "Differentiate both sides with respect to x: 3x² + 3y²(dy/dx) = 3a[y + x(dy/dx)].\n"
  "Divide by 3: x² + y²(dy/dx) = ay + ax(dy/dx).\n"
  "Collect the dy/dx terms: (y² − ax)(dy/dx) = ay − x².\n"
  "So dy/dx = (ay − x²)/(y² − ax)."),
 ("3.4", "hard", "a", "Differentiate with respect to x: (i) y = tan⁻¹[2x/(1 − x²)], |x| < 1   (ii) y = ln(sec x + tan x).",
  "(i) Put x = tan θ: 2x/(1 − x²) = 2 tan θ/(1 − tan²θ) = tan 2θ, so y = 2θ = 2 tan⁻¹x. Hence dy/dx = 2/(1 + x²).\n"
  "(ii) dy/dx = [1/(sec x + tan x)] · (sec x tan x + sec²x) = sec x(tan x + sec x)/(sec x + tan x) = sec x."),
])

# ---------------------------------------------------------------- 4 Higher Order Derivatives and Applications
U[4] = dict(MCQ=[
 ("4.1", "easy", "If y = x⁴, then d²y/dx² is equal to:", ["12x²", "4x³", "24x", "12x"],
  "dy/dx = 4x³ and d²y/dx² = 12x²."),
 ("4.1", "medium", "If y = sin x, then d⁴y/dx⁴ is equal to:", ["sin x", "−sin x", "cos x", "−cos x"],
  "The derivatives of sin x repeat every four steps: cos x, −sin x, −cos x, sin x."),
 ("4.2", "easy", "The Maclaurin series of eˣ is:", ["1 + x + x²/2! + x³/3! + …", "1 − x + x²/2! − x³/3! + …",
  "x − x³/3! + x⁵/5! − …", "1 − x²/2! + x⁴/4! − …"],
  "All derivatives of eˣ equal 1 at x = 0, so every coefficient is 1/n!."),
 ("4.3", "medium", "The function f(x) = x² − 4x is decreasing for:", ["x < 2", "x > 2", "x < 0", "x > 4"],
  "f′(x) = 2x − 4 is negative when x < 2."),
 ("4.4", "easy", "If f′(c) = 0, then f has a relative minimum at x = c when:", ["f″(c) > 0", "f″(c) < 0", "f″(c) = 0", "f(c) = 0"],
  "By the second derivative test, a positive f″(c) at a stationary point gives a minimum."),
 ("4.4", "hard", "The maximum value of f(x) = 5 + 6x − x² is:", ["14", "3", "5", "9"],
  "f′(x) = 6 − 2x = 0 at x = 3 and f″ = −2 < 0; f(3) = 5 + 18 − 9 = 14."),
], SHORT=[
 ("4.1", "easy", "If y = a cos x + b sin x, where a and b are constants, show that d²y/dx² + y = 0.",
  "dy/dx = −a sin x + b cos x and d²y/dx² = −a cos x − b sin x = −(a cos x + b sin x) = −y. Hence d²y/dx² + y = 0."),
 ("4.2", "medium", "Expand sin x by Maclaurin's series up to the term in x⁵.",
  "f(x) = sin x gives f(0) = 0, f′(0) = cos 0 = 1, f″(0) = 0, f‴(0) = −1, f⁽⁴⁾(0) = 0, f⁽⁵⁾(0) = 1. "
  "So sin x = x − x³/3! + x⁵/5! − … = x − x³/6 + x⁵/120 − …"),
 ("4.3", "medium", "Find the intervals in which f(x) = x³ − 3x² is increasing or decreasing.",
  "f′(x) = 3x² − 6x = 3x(x − 2). f′(x) > 0 for x < 0 and for x > 2, so f is increasing on (−∞, 0) and (2, ∞). "
  "f′(x) < 0 for 0 < x < 2, so f is decreasing on (0, 2)."),
 ("4.4", "hard", "Find two positive numbers whose sum is 20 and whose product is as large as possible.",
  "Let the numbers be x and 20 − x, so P = x(20 − x) = 20x − x². P′ = 20 − 2x = 0 gives x = 10, and P″ = −2 < 0, "
  "so this is a maximum. The numbers are 10 and 10, and the greatest product is 100."),
], LONG=[
 ("4.4", "medium", "a", "Find the relative extreme values of f(x) = 2x³ − 9x² + 12x + 1 using the second derivative test.",
  "f′(x) = 6x² − 18x + 12 = 6(x − 1)(x − 2). Stationary points: x = 1 and x = 2.\n"
  "f″(x) = 12x − 18.\n"
  "At x = 1: f″(1) = −6 < 0, so f has a relative maximum; f(1) = 2 − 9 + 12 + 1 = 6.\n"
  "At x = 2: f″(2) = 6 > 0, so f has a relative minimum; f(2) = 16 − 36 + 24 + 1 = 5.\n"
  "Relative maximum value 6 (at x = 1); relative minimum value 5 (at x = 2)."),
 ("4.1", "medium", "b", "If y = tan⁻¹x, show that (1 + x²) y₂ + 2x y₁ = 0, where y₁ = dy/dx and y₂ = d²y/dx².",
  "y₁ = 1/(1 + x²), so (1 + x²) y₁ = 1.\n"
  "Differentiate both sides with respect to x using the product rule: (1 + x²) y₂ + 2x y₁ = 0.\n"
  "Hence the result is proved."),
])

# ---------------------------------------------------------------- 5 Differentiation of Vector Functions
U[5] = dict(MCQ=[
 ("5.1", "easy", "A vector function r(t) = f(t) i + g(t) j + h(t) k assigns to each value of t:", ["a vector", "a scalar", "a matrix", "a complex number"],
  "Its value for each t is the vector with components f(t), g(t), h(t)."),
 ("5.2", "easy", "If r(t) = t² i + 3t j, then dr/dt is equal to:", ["2t i + 3 j", "2t i + 3t j", "t² i + 3 j", "2 i + 3 j"],
  "Differentiate each component: d(t²)/dt = 2t and d(3t)/dt = 3."),
 ("5.2", "medium", "For differentiable vector functions u and v, d/dt (u · v) is equal to:",
  ["u′ · v + u · v′", "u′ · v′", "u′ × v + u × v′", "u′ · v − u · v′"],
  "The product rule holds for the dot product: d(u · v)/dt = u′ · v + u · v′."),
 ("5.2", "medium", "If the vector function r(t) has constant magnitude, then r · dr/dt is equal to:", ["0", "1", "|r|²", "|r|"],
  "r · r = constant; differentiating gives 2 r · r′ = 0."),
 ("5.3", "easy", "A particle has position r(t) = cos t i + sin t j. Its speed is:", ["1", "0", "t", "2"],
  "v = −sin t i + cos t j, so |v| = √(sin²t + cos²t) = 1."),
 ("5.1", "easy", "lim(t→0) [(sin t/t) i + (t + 2) j] is equal to:", ["i + 2j", "2j", "i", "0"],
  "Take the limit of each component: sin t/t → 1 and t + 2 → 2."),
], SHORT=[
 ("5.2", "easy", "If r(t) = (t³ − 2t) i + e²ᵗ j + sin 3t k, find dr/dt and d²r/dt².",
  "dr/dt = (3t² − 2) i + 2e²ᵗ j + 3 cos 3t k. d²r/dt² = 6t i + 4e²ᵗ j − 9 sin 3t k."),
 ("5.3", "medium", "A particle moves so that r(t) = 3t i + (t² − 1) j + 2t³ k. Find its velocity, speed and acceleration at t = 1.",
  "v = dr/dt = 3 i + 2t j + 6t² k, so v(1) = 3i + 2j + 6k and speed = √(9 + 4 + 36) = √49 = 7. "
  "a = dv/dt = 2 j + 12t k, so a(1) = 2j + 12k."),
 ("5.2", "medium", "If u(t) = t i + t² j + k and v(t) = t² i − j + t k, find d/dt (u · v).",
  "u · v = t(t²) + t²(−1) + 1(t) = t³ − t² + t. So d/dt(u · v) = 3t² − 2t + 1. "
  "(The same result follows from u′ · v + u · v′ = (t² − 2t) + (2t² + 1).)"),
 ("5.1", "hard", "Show that if a differentiable vector function r(t) has constant magnitude, then r is perpendicular to dr/dt.",
  "Let |r| = c (constant). Then r · r = c². Differentiating with respect to t gives r′ · r + r · r′ = 0, i.e. 2 r · r′ = 0. "
  "So r · dr/dt = 0, which means r ⟂ dr/dt (whenever both are non-zero)."),
], LONG=[
 ("5.3", "medium", "a", "A particle moves along the helix r(t) = 2 cos t i + 2 sin t j + 3t k. Find its velocity, acceleration and speed, "
  "and show that the velocity is always perpendicular to the acceleration.",
  "Velocity v = dr/dt = −2 sin t i + 2 cos t j + 3 k.\n"
  "Acceleration a = dv/dt = −2 cos t i − 2 sin t j + 0 k.\n"
  "Speed |v| = √(4 sin²t + 4 cos²t + 9) = √13 (constant).\n"
  "v · a = (−2 sin t)(−2 cos t) + (2 cos t)(−2 sin t) + 3(0) = 4 sin t cos t − 4 sin t cos t = 0, so v ⟂ a for all t."),
 ("5.2", "hard", "b", "If u(t) = t² i + t j − k and v(t) = i + 2t j + t² k, find u × v and hence d/dt (u × v) at t = 1.",
  "u × v = |i j k; t² t −1; 1 2t t²| = (t³ + 2t) i − (t⁴ + 1) j + (2t³ − t) k.\n"
  "d/dt(u × v) = (3t² + 2) i − 4t³ j + (6t² − 1) k.\n"
  "At t = 1: d/dt(u × v) = 5 i − 4 j + 5 k.\n"
  "(Check: u′ × v + u × v′ at t = 1 = (2i + j) × (i + 2j + k) + (i + j − k) × (2j + 2k) = (i − 2j + 3k) + (4i − 2j + 2k) = 5i − 4j + 5k.)"),
])

# ---------------------------------------------------------------- 6 Integration
U[6] = dict(MCQ=[
 ("6.1", "easy", "∫ x⁴ dx is equal to:", ["x⁵/5 + c", "4x³ + c", "x⁵ + c", "5x⁵ + c"],
  "∫ xⁿ dx = xⁿ⁺¹/(n + 1) + c for n ≠ −1."),
 ("6.1", "easy", "∫ (1/x) dx is equal to:", ["ln|x| + c", "−1/x² + c", "1/x² + c", "eˣ + c"],
  "d/dx (ln|x|) = 1/x, so ln|x| is an antiderivative of 1/x."),
 ("6.2", "easy", "∫ e⁵ˣ dx is equal to:", ["e⁵ˣ/5 + c", "5e⁵ˣ + c", "e⁵ˣ + c", "e⁶ˣ/6 + c"],
  "Since d/dx(e⁵ˣ) = 5e⁵ˣ, dividing by 5 gives the antiderivative."),
 ("6.2", "medium", "∫ f′(x)/f(x) dx is equal to:", ["ln|f(x)| + c", "f(x) + c", "1/f(x) + c", "[f(x)]²/2 + c"],
  "Substituting u = f(x), du = f′(x) dx gives ∫ du/u = ln|u| + c."),
 ("6.1", "easy", "∫ dx/(1 + x²) is equal to:", ["tan⁻¹x + c", "sin⁻¹x + c", "ln(1 + x²) + c", "sec⁻¹x + c"],
  "d/dx (tan⁻¹x) = 1/(1 + x²)."),
 ("6.3", "medium", "∫ x eˣ dx is equal to:", ["(x − 1)eˣ + c", "(x + 1)eˣ + c", "x eˣ + c", "x² eˣ/2 + c"],
  "By parts: ∫ x eˣ dx = x eˣ − ∫ eˣ dx = (x − 1)eˣ + c."),
 ("6.5", "easy", "∫₀^(π/2) cos x dx is equal to:", ["1", "0", "−1", "π/2"],
  "[sin x] from 0 to π/2 = sin(π/2) − sin 0 = 1."),
 ("6.5", "hard", "∫₁² 3x² dx is equal to:", ["7", "8", "9", "3"],
  "[x³] from 1 to 2 = 8 − 1 = 7."),
], SHORT=[
 ("6.2", "easy", "Evaluate ∫ 2x/(x² + 3) dx.",
  "Put u = x² + 3, so du = 2x dx. The integral becomes ∫ du/u = ln|u| + c = ln(x² + 3) + c."),
 ("6.3", "medium", "Evaluate ∫ x cos x dx.",
  "By parts with u = x and dv = cos x dx: du = dx, v = sin x. "
  "∫ x cos x dx = x sin x − ∫ sin x dx = x sin x + cos x + c."),
 ("6.4", "medium", "Evaluate ∫ dx/(x² − 1) using partial fractions.",
  "1/(x² − 1) = 1/[(x − 1)(x + 1)] = (1/2)[1/(x − 1) − 1/(x + 1)]. "
  "So the integral = (1/2)[ln|x − 1| − ln|x + 1|] + c = (1/2) ln|(x − 1)/(x + 1)| + c."),
 ("6.5", "easy", "Evaluate ∫₀¹ (x² + 2x) dx.",
  "∫₀¹ (x² + 2x) dx = [x³/3 + x²] from 0 to 1 = 1/3 + 1 = 4/3."),
 ("6.5", "hard", "Find the area of the region bounded by the curve y = x², the x-axis and the lines x = 0 and x = 3.",
  "The curve is above the x-axis on [0, 3], so Area = ∫₀³ x² dx = [x³/3] from 0 to 3 = 27/3 = 9 square units."),
], LONG=[
 ("6.5", "medium", "a", "Find the area of the region bounded by the curve y = 4 − x² and the x-axis.",
  "The curve meets the x-axis where 4 − x² = 0, i.e. x = −2 and x = 2; between these y ≥ 0.\n"
  "Area = ∫₋₂² (4 − x²) dx = [4x − x³/3] from −2 to 2 = (8 − 8/3) − (−8 + 8/3) = 16 − 16/3 = 32/3 square units (≈ 10.67)."),
 ("6.5", "medium", "a", "Evaluate the definite integrals: (i) ∫₀^(π/4) sec²x dx   (ii) ∫₁ᵉ ln x dx.",
  "(i) ∫₀^(π/4) sec²x dx = [tan x] from 0 to π/4 = tan(π/4) − tan 0 = 1.\n"
  "(ii) By parts with u = ln x, dv = dx: ∫ ln x dx = x ln x − ∫ x · (1/x) dx = x ln x − x.\n"
  "So ∫₁ᵉ ln x dx = [x ln x − x] from 1 to e = (e − e) − (0 − 1) = 1."),
 ("6.5", "hard", "a", "Find the area of the region enclosed between the parabola y = x² and the line y = 2x.",
  "Points of intersection: x² = 2x gives x = 0 and x = 2. On [0, 2] the line lies above the parabola (e.g. at x = 1, 2 > 1).\n"
  "Area = ∫₀² (2x − x²) dx = [x² − x³/3] from 0 to 2 = 4 − 8/3 = 4/3 square units."),
 ("6.4", "medium", "b", "Evaluate ∫ (5x + 1)/[(x − 1)(x + 2)] dx.",
  "Let (5x + 1)/[(x − 1)(x + 2)] = A/(x − 1) + B/(x + 2), so 5x + 1 = A(x + 2) + B(x − 1).\n"
  "Put x = 1: 6 = 3A, A = 2. Put x = −2: −9 = −3B, B = 3.\n"
  "∫ (5x + 1)/[(x − 1)(x + 2)] dx = ∫ [2/(x − 1) + 3/(x + 2)] dx = 2 ln|x − 1| + 3 ln|x + 2| + c."),
])

# ---------------------------------------------------------------- 7 Plane Analytic Geometry: Straight Line
U[7] = dict(MCQ=[
 ("7.2", "easy", "The slope of the line through the points (1, 2) and (3, 8) is:", ["3", "1/3", "−3", "5"],
  "m = (8 − 2)/(3 − 1) = 6/2 = 3."),
 ("7.2", "easy", "The slope of the line 2x − 3y + 6 = 0 is:", ["2/3", "−2/3", "3/2", "−3/2"],
  "For ax + by + c = 0, m = −a/b = −2/(−3) = 2/3."),
 ("7.3", "medium", "Two non-vertical lines with slopes m₁ and m₂ are perpendicular if:", ["m₁m₂ = −1", "m₁ = m₂", "m₁m₂ = 1", "m₁ + m₂ = 0"],
  "Perpendicular lines have slopes whose product is −1."),
 ("7.1", "easy", "The midpoint of the segment joining (−2, 4) and (6, −2) is:", ["(2, 1)", "(4, 2)", "(2, 3)", "(−4, 3)"],
  "Midpoint = ((−2 + 6)/2, (4 − 2)/2) = (2, 1)."),
 ("7.4", "medium", "The distance of the origin from the line 3x + 4y − 10 = 0 is:", ["2", "10", "5", "10/7"],
  "d = |3(0) + 4(0) − 10|/√(3² + 4²) = 10/5 = 2."),
 ("7.2", "easy", "The x-intercept of the line 4x + 5y = 20 is:", ["5", "4", "20", "−5"],
  "Put y = 0: 4x = 20, so x = 5."),
], SHORT=[
 ("7.1", "medium", "Find the point that divides the join of A(1, −2) and B(7, 4) internally in the ratio 2 : 1.",
  "x = (2 · 7 + 1 · 1)/(2 + 1) = 15/3 = 5 and y = (2 · 4 + 1 · (−2))/3 = 6/3 = 2. The point is (5, 2)."),
 ("7.2", "easy", "Find the equation of the line through (2, −3) with slope 4.",
  "Point-slope form: y + 3 = 4(x − 2), i.e. y + 3 = 4x − 8, so 4x − y − 11 = 0."),
 ("7.3", "medium", "Find the acute angle between the lines y = 2x + 1 and y = −3x + 4.",
  "m₁ = 2, m₂ = −3. tan θ = |(m₂ − m₁)/(1 + m₁m₂)| = |(−3 − 2)/(1 − 6)| = |−5/−5| = 1, so θ = 45°."),
 ("7.4", "easy", "Find the distance between the parallel lines 3x − 4y + 7 = 0 and 3x − 4y − 8 = 0.",
  "For parallel lines ax + by + c₁ = 0 and ax + by + c₂ = 0, d = |c₁ − c₂|/√(a² + b²) = |7 − (−8)|/√(9 + 16) = 15/5 = 3 units."),
 ("7.3", "hard", "Find the equation of the line through (3, 4) that is perpendicular to 2x + y − 5 = 0.",
  "The given line has slope −2, so the required slope is 1/2. y − 4 = (1/2)(x − 3) gives 2y − 8 = x − 3, i.e. x − 2y + 5 = 0. "
  "(Check: 3 − 8 + 5 = 0.)"),
], LONG=[
 ("7.4", "medium", "b", "Find the distance of the point P(4, −1) from the line 5x − 12y + 6 = 0, and state whether P and the origin lie "
  "on the same side of the line.",
  "d = |5(4) − 12(−1) + 6|/√(5² + 12²) = |20 + 12 + 6|/13 = 38/13 ≈ 2.92 units.\n"
  "Put P into 5x − 12y + 6: 38 > 0. Put the origin: 6 > 0. Both values have the same sign, so P and the origin lie on the same side "
  "of the line."),
 ("7.4", "medium", "b", "Show that the lines x + y − 3 = 0, 2x − y = 0 and 3x + y − 5 = 0 are concurrent, and find their point of concurrency.",
  "Determinant of coefficients: |1 1 −3; 2 −1 0; 3 1 −5| = 1(5 − 0) − 1(−10 − 0) + (−3)(2 + 3) = 5 + 10 − 15 = 0, so the lines are concurrent.\n"
  "Solve the first two: from 2x − y = 0, y = 2x; then x + 2x − 3 = 0 gives x = 1, y = 2.\n"
  "Check in the third: 3(1) + 2 − 5 = 0. Point of concurrency (1, 2)."),
 ("7.3", "hard", "b", "Find the equation of the line that passes through the point of intersection of 2x + 3y = 13 and x − y = −1 "
  "and is parallel to 4x − 2y + 7 = 0.",
  "From x − y = −1, x = y − 1. Substitute: 2(y − 1) + 3y = 13, so 5y = 15, y = 3 and x = 2. Intersection point (2, 3).\n"
  "Slope of 4x − 2y + 7 = 0 is −4/(−2) = 2, so the required line has slope 2.\n"
  "y − 3 = 2(x − 2) gives 2x − y − 1 = 0."),
 ("7.3", "medium", "a", "The vertices of a triangle are A(1, 2), B(5, 4) and C(3, 8). (i) Show that the triangle is right-angled at B. "
  "(ii) Find its area. (iii) Find the equation of the altitude from B to AC.",
  "(i) Slope AB = (4 − 2)/(5 − 1) = 1/2; slope BC = (8 − 4)/(3 − 5) = −2. Product = −1, so AB ⟂ BC and the right angle is at B.\n"
  "(ii) AB = √(16 + 4) = √20, BC = √(4 + 16) = √20. Area = (1/2)(AB)(BC) = (1/2)(20) = 10 square units.\n"
  "(iii) Slope AC = (8 − 2)/(3 − 1) = 3, so the altitude has slope −1/3. Through B(5, 4): y − 4 = −(1/3)(x − 5), i.e. x + 3y − 17 = 0."),
])

# ---------------------------------------------------------------- 8 Conics I (circle)
U[8] = dict(MCQ=[
 ("8.1", "easy", "The centre and radius of the circle x² + y² = 16 are:", ["(0, 0) and 4", "(0, 0) and 16", "(4, 4) and 4", "(1, 1) and 4"],
  "x² + y² = r² has centre at the origin; here r² = 16, r = 4."),
 ("8.2", "medium", "The centre of the circle x² + y² − 6x + 4y − 3 = 0 is:", ["(3, −2)", "(−3, 2)", "(6, −4)", "(−6, 4)"],
  "For x² + y² + 2gx + 2fy + c = 0 the centre is (−g, −f); here g = −3, f = 2."),
 ("8.2", "medium", "The radius of the circle x² + y² + 2x − 8y + 8 = 0 is:", ["3", "9", "√8", "5"],
  "g = 1, f = −4, c = 8; r = √(g² + f² − c) = √(1 + 16 − 8) = 3."),
 ("8.3", "easy", "The tangent to a circle at any point is ______ to the radius through that point.", ["perpendicular", "parallel", "equal", "inclined at 45°"],
  "A tangent to a circle is perpendicular to the radius at the point of contact."),
 ("8.1", "easy", "The equation of the circle with centre (2, −1) and radius 3 is:",
  ["(x − 2)² + (y + 1)² = 9", "(x + 2)² + (y − 1)² = 9", "(x − 2)² + (y + 1)² = 3", "(x − 2)² + (y − 1)² = 9"],
  "(x − h)² + (y − k)² = r² with h = 2, k = −1, r = 3."),
 ("8.3", "hard", "With respect to the circle x² + y² = 4, the point (1, 2) lies:", ["outside the circle", "inside the circle", "on the circle", "at the centre"],
  "1² + 2² − 4 = 1 > 0, so the point is outside."),
], SHORT=[
 ("8.1", "medium", "Find the equation of the circle whose diameter has end points (1, 2) and (5, 6).",
  "Using (x − x₁)(x − x₂) + (y − y₁)(y − y₂) = 0: (x − 1)(x − 5) + (y − 2)(y − 6) = 0, i.e. x² + y² − 6x − 8y + 17 = 0. "
  "(Centre (3, 4), radius √8 = 2√2.)"),
 ("8.2", "easy", "Find the centre and radius of the circle 2x² + 2y² − 8x + 12y − 6 = 0.",
  "Divide by 2: x² + y² − 4x + 6y − 3 = 0. So g = −2, f = 3, c = −3. Centre (−g, −f) = (2, −3) and "
  "radius = √(4 + 9 + 3) = 4."),
 ("8.3", "easy", "Find the equation of the tangent to the circle x² + y² = 25 at the point (3, 4).",
  "The tangent to x² + y² = a² at (x₁, y₁) is xx₁ + yy₁ = a². So 3x + 4y = 25, i.e. 3x + 4y − 25 = 0."),
 ("8.3", "hard", "Find the length of the tangent drawn from the point (5, 3) to the circle x² + y² − 4x + 2y − 4 = 0.",
  "Length = √(x₁² + y₁² + 2gx₁ + 2fy₁ + c) = √(25 + 9 − 20 + 6 − 4) = √16 = 4 units."),
], LONG=[
 ("8.4", "medium", "b", "Find the equation of the circle passing through the points (5, 3), (−1, 3) and (6, −4). Also find its centre and radius.",
  "Let x² + y² + 2gx + 2fy + c = 0.\n"
  "(5, 3): 34 + 10g + 6f + c = 0 … (1)\n(−1, 3): 10 − 2g + 6f + c = 0 … (2)\n(6, −4): 52 + 12g − 8f + c = 0 … (3)\n"
  "(1) − (2): 24 + 12g = 0, so g = −2.\n(3) − (1): 18 + 2g − 14f = 0 → 14 − 14f = 0, so f = 1.\n"
  "From (1): 34 − 20 + 6 + c = 0, so c = −20.\n"
  "Circle: x² + y² − 4x + 2y − 20 = 0; centre (2, −1), radius √(4 + 1 + 20) = 5."),
 ("8.3", "medium", "b", "Find the equations of the tangent and the normal to the circle x² + y² + 4x − 6y − 12 = 0 at the point (2, 6).",
  "Check: 4 + 36 + 8 − 36 − 12 = 0, so (2, 6) is on the circle. Centre (−2, 3).\n"
  "Slope of radius = (6 − 3)/(2 + 2) = 3/4, so the tangent slope is −4/3.\n"
  "Tangent: y − 6 = −(4/3)(x − 2) → 4x + 3y − 26 = 0.\n"
  "Normal (along the radius, slope 3/4): y − 6 = (3/4)(x − 2) → 3x − 4y + 18 = 0 (it passes through the centre: −6 − 12 + 18 = 0)."),
 ("8.4", "hard", "b", "Find the equation of the circle with centre (1, 2) which touches the line 3x + 4y + 9 = 0.",
  "The radius equals the distance of the centre from the line: r = |3(1) + 4(2) + 9|/√(9 + 16) = 20/5 = 4.\n"
  "Circle: (x − 1)² + (y − 2)² = 16, i.e. x² + y² − 2x − 4y − 11 = 0."),
 ("8.3", "hard", "a", "Find the condition that the line y = mx + c touches the circle x² + y² = a². Hence find the equations of the tangents "
  "to x² + y² = 9 which have slope 2.",
  "The line touches the circle when the distance of the centre (0, 0) from mx − y + c = 0 equals a: |c|/√(1 + m²) = a, i.e. "
  "c² = a²(1 + m²).\n"
  "For x² + y² = 9 (a = 3) and m = 2: c² = 9(1 + 4) = 45, so c = ±3√5.\n"
  "Tangents: y = 2x + 3√5 and y = 2x − 3√5."),
])

# ---------------------------------------------------------------- 9 Conics II
U[9] = dict(MCQ=[
 ("9.1", "easy", "The focus of the parabola y² = 8x is:", ["(2, 0)", "(0, 2)", "(8, 0)", "(−2, 0)"],
  "y² = 4ax with 4a = 8 gives a = 2, focus (a, 0) = (2, 0)."),
 ("9.1", "medium", "The directrix of the parabola x² = −12y is:", ["y = 3", "y = −3", "x = 3", "x = −3"],
  "x² = −4ay with a = 3 has directrix y = a = 3."),
 ("9.2", "easy", "The eccentricity e of an ellipse satisfies:", ["0 < e < 1", "e = 1", "e > 1", "e = 0 only"],
  "For an ellipse c < a, so e = c/a lies between 0 and 1."),
 ("9.2", "easy", "The length of the major axis of the ellipse x²/25 + y²/9 = 1 is:", ["10", "5", "6", "25"],
  "a² = 25, a = 5; major axis = 2a = 10."),
 ("9.3", "medium", "The asymptotes of the hyperbola x²/16 − y²/9 = 1 are:", ["y = ±(3/4)x", "y = ±(4/3)x", "y = ±(9/16)x", "y = ±(16/9)x"],
  "For x²/a² − y²/b² = 1 the asymptotes are y = ±(b/a)x with a = 4, b = 3."),
 ("9.3", "hard", "The eccentricity of the hyperbola x²/9 − y²/16 = 1 is:", ["5/3", "3/5", "4/3", "5/4"],
  "c² = a² + b² = 25, c = 5; e = c/a = 5/3."),
], SHORT=[
 ("9.1", "medium", "Find the focus, the equation of the directrix and the length of the latus rectum of the parabola y² = −16x.",
  "Compare with y² = −4ax: 4a = 16, a = 4. Focus (−4, 0); directrix x = 4; axis y = 0; latus rectum length 4a = 16."),
 ("9.1", "easy", "Find the equation of the parabola with vertex at the origin and focus at (0, 3).",
  "The focus is on the positive y-axis, so the parabola is x² = 4ay with a = 3: x² = 12y."),
 ("9.2", "easy", "Find the foci and eccentricity of the ellipse x²/25 + y²/16 = 1.",
  "a² = 25, b² = 16, so c² = a² − b² = 9 and c = 3. Foci (±3, 0); eccentricity e = c/a = 3/5."),
 ("9.3", "medium", "Find the foci and eccentricity of the hyperbola 9x² − 16y² = 144.",
  "Divide by 144: x²/16 − y²/9 = 1. a² = 16, b² = 9, c² = a² + b² = 25, c = 5. Centre (0, 0); foci (±5, 0); e = 5/4."),
 ("9.2", "hard", "Find the equation of the ellipse with foci (0, ±3) and vertices (0, ±5).",
  "The major axis lies on the y-axis with a = 5 and c = 3, so b² = a² − c² = 25 − 9 = 16. "
  "Equation: x²/16 + y²/25 = 1."),
], LONG=[
 ("9.4", "medium", "a", "Find the equations of the tangent and the normal to the parabola y² = 12x at the point (3, 6).",
  "Check: 6² = 36 = 12(3), so the point is on the curve.\n"
  "Differentiate: 2y(dy/dx) = 12, so dy/dx = 6/y = 6/6 = 1 at (3, 6).\n"
  "Tangent: y − 6 = 1(x − 3) → x − y + 3 = 0.\n"
  "Normal (slope −1): y − 6 = −(x − 3) → x + y − 9 = 0."),
 ("9.4", "medium", "a", "Find the equations of the tangent and the normal to the ellipse x² + 4y² = 8 at the point (2, 1).",
  "Check: 4 + 4 = 8, so (2, 1) lies on the ellipse (x²/8 + y²/2 = 1).\n"
  "Differentiate: 2x + 8y(dy/dx) = 0, so dy/dx = −x/(4y) = −2/4 = −1/2 at (2, 1).\n"
  "Tangent: y − 1 = −(1/2)(x − 2) → x + 2y − 4 = 0.\n"
  "Normal (slope 2): y − 1 = 2(x − 2) → 2x − y − 3 = 0."),
 ("9.4", "hard", "a", "Find the equations of the tangent and the normal to the hyperbola x²/4 − y²/3 = 1 at the point (4, 3).",
  "Check: 16/4 − 9/3 = 4 − 3 = 1, so (4, 3) is on the hyperbola.\n"
  "Differentiate: x/2 − (2y/3)(dy/dx) = 0, so dy/dx = 3x/(4y) = 12/12 = 1 at (4, 3).\n"
  "Tangent: y − 3 = x − 4 → x − y − 1 = 0 (the same as xx₁/a² − yy₁/b² = 1 → x − y = 1).\n"
  "Normal (slope −1): y − 3 = −(x − 4) → x + y − 7 = 0."),
 ("9.2", "hard", "b", "Find the equation of the ellipse with centre at the origin and foci (±2, 0) that passes through the point (2, 3).",
  "Let x²/a² + y²/b² = 1 with c = 2, so b² = a² − 4.\n"
  "The point (2, 3) gives 4/a² + 9/(a² − 4) = 1 → 4(a² − 4) + 9a² = a²(a² − 4) → a⁴ − 17a² + 16 = 0 → (a² − 16)(a² − 1) = 0.\n"
  "Since a > c = 2, a² = 16 and b² = 12.\n"
  "Ellipse: x²/16 + y²/12 = 1 (check: 4/16 + 9/12 = 1/4 + 3/4 = 1)."),
])

# ---------------------------------------------------------------- 10 Differential Equations
U[10] = dict(MCQ=[
 ("10.1", "easy", "The order of the differential equation d²y/dx² + 3(dy/dx)³ + y = 0 is:", ["2", "3", "1", "0"],
  "The highest derivative present is d²y/dx², so the order is 2."),
 ("10.1", "medium", "The degree of the differential equation (d²y/dx²)³ + (dy/dx)⁴ − y = 0 is:", ["3", "4", "2", "1"],
  "The degree is the power of the highest-order derivative d²y/dx², which is 3."),
 ("10.2", "easy", "The general solution of dy/dx = 2x is:", ["y = x² + c", "y = 2x² + c", "y = 2 + c", "y = x²/2 + c"],
  "Integrating gives y = ∫ 2x dx = x² + c."),
 ("10.2", "easy", "The general solution of dy/dx = y is:", ["y = ceˣ", "y = x + c", "y = ce⁻ˣ", "y = cx"],
  "dy/y = dx gives ln|y| = x + k, so y = ceˣ."),
 ("10.3", "medium", "A differential equation dy/dx = f(x, y) is homogeneous if f(x, y) can be written as a function of:", ["y/x", "x + y", "xy", "x − y"],
  "A homogeneous equation is one with dy/dx = F(y/x); the substitution y = vx then separates it."),
 ("10.1", "hard", "The general solution of a second-order differential equation contains:", ["two arbitrary constants", "one arbitrary constant", "three arbitrary constants", "no arbitrary constant"],
  "The number of arbitrary constants in the general solution equals the order."),
], SHORT=[
 ("10.2", "easy", "Solve the differential equation dy/dx = x/y.",
  "Separate variables: y dy = x dx. Integrate: y²/2 = x²/2 + k. So y² − x² = c, where c = 2k."),
 ("10.2", "medium", "Solve dy/dx = (1 + y²)/(1 + x²).",
  "Separate: dy/(1 + y²) = dx/(1 + x²). Integrate: tan⁻¹y = tan⁻¹x + c, which is the general solution."),
 ("10.4", "hard", "A population grows at a rate proportional to its size and doubles in 10 years. How long will it take to triple?",
  "dP/dt = kP gives P = P₀eᵏᵗ. Doubling: e¹⁰ᵏ = 2, so k = (ln 2)/10. Tripling: eᵏᵗ = 3, so t = ln 3/k = 10 ln 3/ln 2 ≈ 15.85 years."),
 ("10.3", "hard", "Solve the homogeneous differential equation dy/dx = (x + y)/x.",
  "Put y = vx, dy/dx = v + x(dv/dx). Then v + x(dv/dx) = 1 + v, so x(dv/dx) = 1 and dv = dx/x. "
  "Integrating: v = ln|x| + c, so y = x ln|x| + cx."),
], LONG=[
 ("10.3", "hard", "a", "Solve the differential equation (x² + y²) dx − 2xy dy = 0.",
  "dy/dx = (x² + y²)/(2xy), which is homogeneous. Put y = vx, dy/dx = v + x(dv/dx):\n"
  "v + x(dv/dx) = (1 + v²)/(2v) → x(dv/dx) = (1 − v²)/(2v).\n"
  "Separate: 2v dv/(1 − v²) = dx/x. Integrate: −ln|1 − v²| = ln|x| + k → x(1 − v²) = c.\n"
  "Put v = y/x: x(1 − y²/x²) = c → x² − y² = cx, the general solution."),
 ("10.4", "medium", "b", "A body cools from 80 °C to 60 °C in 10 minutes in a room kept at 20 °C. Assuming Newton's law of cooling, "
  "dT/dt = −k(T − 20), find its temperature after 20 minutes.",
  "Separate and integrate: T − 20 = A e⁻ᵏᵗ. At t = 0, T = 80, so A = 60.\n"
  "At t = 10: 60 − 20 = 60e⁻¹⁰ᵏ, so e⁻¹⁰ᵏ = 2/3.\n"
  "At t = 20: T − 20 = 60(e⁻¹⁰ᵏ)² = 60 × 4/9 = 26.67.\n"
  "So T ≈ 46.7 °C after 20 minutes."),
])

# ---------------------------------------------------------------- 11 Partial Differentiation
U[11] = dict(MCQ=[
 ("11.2", "easy", "If f(x, y) = x²y + y³, then ∂f/∂x is equal to:", ["2xy", "x² + 3y²", "2xy + 3y²", "2x"],
  "Treat y as a constant: ∂/∂x(x²y) = 2xy and ∂/∂x(y³) = 0."),
 ("11.2", "medium", "If f(x, y) = eˣʸ, then ∂f/∂y is equal to:", ["x eˣʸ", "y eˣʸ", "eˣʸ", "xy eˣʸ"],
  "Treat x as a constant: by the chain rule ∂/∂y (eˣʸ) = x eˣʸ."),
 ("11.3", "easy", "The function f(x, y) = x³ + 3x²y + y³ is homogeneous of degree:", ["3", "2", "1", "6"],
  "Every term has total degree 3, so f(tx, ty) = t³ f(x, y)."),
 ("11.3", "easy", "If f(x, y) is a homogeneous function of degree n, Euler's theorem states that x ∂f/∂x + y ∂f/∂y equals:",
  ["nf", "f", "(n − 1)f", "0"],
  "Euler's theorem for homogeneous functions: x fₓ + y fᵧ = nf."),
 ("11.3", "hard", "If f(x, y) = ln(x² + y²), then x ∂f/∂x + y ∂f/∂y is equal to:", ["2", "0", "1", "2f"],
  "fₓ = 2x/(x² + y²), fᵧ = 2y/(x² + y²), so x fₓ + y fᵧ = 2(x² + y²)/(x² + y²) = 2."),
 ("11.1", "easy", "The domain of f(x, y) = √(1 − x² − y²) is the set of points with:", ["x² + y² ≤ 1", "x² + y² ≥ 1", "x² + y² = 1", "x + y ≤ 1"],
  "The square root is real only when 1 − x² − y² ≥ 0."),
], SHORT=[
 ("11.2", "easy", "Find ∂f/∂x and ∂f/∂y if f(x, y) = x³ − 4x²y + 2y².",
  "∂f/∂x = 3x² − 8xy (y constant). ∂f/∂y = −4x² + 4y (x constant)."),
 ("11.4", "easy", "For f(x, y) = x²y³, find fₓᵧ and fᵧₓ and show that they are equal.",
  "fₓ = 2xy³, so fₓᵧ = ∂/∂y(2xy³) = 6xy². fᵧ = 3x²y², so fᵧₓ = ∂/∂x(3x²y²) = 6xy². Hence fₓᵧ = fᵧₓ = 6xy²."),
 ("11.3", "medium", "Verify Euler's theorem for f(x, y) = x² + xy + y².",
  "f is homogeneous of degree 2. fₓ = 2x + y, fᵧ = x + 2y. x fₓ + y fᵧ = 2x² + xy + xy + 2y² = 2(x² + xy + y²) = 2f, "
  "which verifies the theorem."),
 ("11.4", "hard", "Show that u = eˣ cos y satisfies Laplace's equation ∂²u/∂x² + ∂²u/∂y² = 0.",
  "uₓ = eˣ cos y, uₓₓ = eˣ cos y. uᵧ = −eˣ sin y, uᵧᵧ = −eˣ cos y. So uₓₓ + uᵧᵧ = eˣ cos y − eˣ cos y = 0."),
], LONG=[
 ("11.3", "medium", "a", "State Euler's theorem on homogeneous functions and verify it for f(x, y) = x³ + y³ − 3x²y.",
  "Euler's theorem: if f(x, y) is homogeneous of degree n, then x ∂f/∂x + y ∂f/∂y = nf.\n"
  "Here every term has degree 3, so n = 3.\n"
  "∂f/∂x = 3x² − 6xy; ∂f/∂y = 3y² − 3x².\n"
  "x fₓ + y fᵧ = 3x³ − 6x²y + 3y³ − 3x²y = 3x³ + 3y³ − 9x²y = 3(x³ + y³ − 3x²y) = 3f. Verified."),
 ("11.3", "hard", "a", "If u = sin⁻¹[(x² + y²)/(x + y)], show that x ∂u/∂x + y ∂u/∂y = tan u.",
  "Let z = sin u = (x² + y²)/(x + y). z(tx, ty) = t z(x, y), so z is homogeneous of degree 1.\n"
  "By Euler's theorem: x ∂z/∂x + y ∂z/∂y = z.\n"
  "But ∂z/∂x = cos u ∂u/∂x and ∂z/∂y = cos u ∂u/∂y, so cos u (x ∂u/∂x + y ∂u/∂y) = sin u.\n"
  "Hence x ∂u/∂x + y ∂u/∂y = sin u/cos u = tan u."),
 ("11.4", "medium", "a", "For f(x, y) = x² sin y + y eˣ, find fₓ, fᵧ, fₓₓ, fᵧᵧ and fₓᵧ, and verify that fₓᵧ = fᵧₓ.",
  "fₓ = 2x sin y + y eˣ; fᵧ = x² cos y + eˣ.\n"
  "fₓₓ = 2 sin y + y eˣ; fᵧᵧ = −x² sin y.\n"
  "fₓᵧ = ∂/∂y(2x sin y + y eˣ) = 2x cos y + eˣ; fᵧₓ = ∂/∂x(x² cos y + eˣ) = 2x cos y + eˣ.\n"
  "So fₓᵧ = fᵧₓ."),
 ("11.4", "hard", "b", "Show that u = ln(x² + y²) satisfies ∂²u/∂x² + ∂²u/∂y² = 0 for (x, y) ≠ (0, 0).",
  "uₓ = 2x/(x² + y²). uₓₓ = [2(x² + y²) − 2x(2x)]/(x² + y²)² = (2y² − 2x²)/(x² + y²)².\n"
  "By symmetry uᵧ = 2y/(x² + y²) and uᵧᵧ = (2x² − 2y²)/(x² + y²)².\n"
  "uₓₓ + uᵧᵧ = (2y² − 2x² + 2x² − 2y²)/(x² + y²)² = 0."),
])

# ---------------------------------------------------------------- 12 Introduction to Numerical Methods
U[12] = dict(MCQ=[
 ("12.1", "easy", "To start the bisection method on [a, b] for f(x) = 0, the values f(a) and f(b) must:",
  ["have opposite signs", "have the same sign", "both be zero", "be equal"],
  "Opposite signs guarantee (for continuous f) a root between a and b."),
 ("12.2", "easy", "The Newton–Raphson iteration formula for f(x) = 0 is:",
  ["xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)", "xₙ₊₁ = xₙ + f(xₙ)/f′(xₙ)", "xₙ₊₁ = xₙ − f′(xₙ)/f(xₙ)", "xₙ₊₁ = (xₙ + f(xₙ))/2"],
  "The next estimate is where the tangent at xₙ crosses the x-axis."),
 ("12.3", "medium", "With step h and ordinates y₀, y₁, …, yₙ, the trapezoidal rule gives the integral as:",
  ["(h/2)[y₀ + 2(y₁ + … + yₙ₋₁) + yₙ]", "(h/3)[y₀ + 4(y₁ + … + yₙ₋₁) + yₙ]", "h[y₀ + y₁ + … + yₙ]", "(h/2)[y₀ + yₙ]"],
  "Each strip is a trapezium of area (h/2)(yᵢ + yᵢ₊₁); interior ordinates are counted twice."),
 ("12.4", "easy", "Simpson's rule can be applied only when the number of sub-intervals is:", ["even", "odd", "prime", "a multiple of 5"],
  "Simpson's rule fits a parabola over each pair of strips, so n must be even."),
 ("12.1", "medium", "The equation x³ − x − 1 = 0 has a real root between:", ["1 and 2", "0 and 1", "2 and 3", "−1 and 0"],
  "f(1) = −1 < 0 and f(2) = 5 > 0, so the sign changes between 1 and 2."),
 ("12.2", "hard", "Newton–Raphson applied to x² − N = 0 gives the iteration:",
  ["xₙ₊₁ = (1/2)(xₙ + N/xₙ)", "xₙ₊₁ = (1/2)(xₙ − N/xₙ)", "xₙ₊₁ = xₙ + N/xₙ", "xₙ₊₁ = 2xₙ − N"],
  "xₙ − (xₙ² − N)/(2xₙ) = (xₙ² + N)/(2xₙ) = (1/2)(xₙ + N/xₙ)."),
], SHORT=[
 ("12.1", "medium", "Apply two steps of the bisection method to x² − 3 = 0 on the interval [1, 2].",
  "f(1) = −2, f(2) = 1. Step 1: c₁ = 1.5, f(1.5) = −0.75 < 0, so the root lies in [1.5, 2]. "
  "Step 2: c₂ = 1.75, f(1.75) = 0.0625 > 0, so the root lies in [1.5, 1.75]. The approximation is about 1.75 "
  "(the next midpoint is 1.625; the true root is √3 ≈ 1.732)."),
 ("12.2", "medium", "Use the Newton–Raphson method with x₀ = 2 to find two approximations to √5 from x² − 5 = 0.",
  "f(x) = x² − 5, f′(x) = 2x, so xₙ₊₁ = xₙ − (xₙ² − 5)/(2xₙ). x₁ = 2 − (−1)/4 = 2.25. "
  "x₂ = 2.25 − (0.0625)/4.5 ≈ 2.2361 (√5 = 2.23607…)."),
 ("12.3", "medium", "Use the trapezoidal rule with 4 sub-intervals to approximate ∫₀¹ x² dx, and compare with the exact value.",
  "h = 0.25; ordinates: 0, 0.0625, 0.25, 0.5625, 1. T = (0.25/2)[0 + 2(0.0625 + 0.25 + 0.5625) + 1] = 0.125 × 2.75 = 0.34375. "
  "Exact value = 1/3 ≈ 0.33333, so the error is about 0.0104."),
 ("12.4", "hard", "Use Simpson's rule with 4 sub-intervals to approximate ∫₁² dx/x, and compare with ln 2.",
  "h = 0.25; ordinates: 1, 0.8, 0.666667, 0.571429, 0.5. S = (0.25/3)[1 + 4(0.8 + 0.571429) + 2(0.666667) + 0.5] "
  "= (0.083333)(8.319048) ≈ 0.693254. ln 2 = 0.693147, so the error is only about 0.0001."),
], LONG=[
 ("12.2", "medium", "b", "Use the Newton–Raphson method with x₀ = 2 to find the real root of x³ − 2x − 5 = 0 correct to four decimal places.",
  "f(x) = x³ − 2x − 5, f′(x) = 3x² − 2.\n"
  "x₁ = 2 − f(2)/f′(2) = 2 − (−1)/10 = 2.1\n"
  "x₂ = 2.1 − f(2.1)/f′(2.1) = 2.1 − 0.061/11.23 ≈ 2.094568\n"
  "x₃ = 2.094568 − 0.000186/11.1616 ≈ 2.094551\n"
  "x₄ ≈ 2.094551 (no change in the first four decimals).\n"
  "Root ≈ 2.0946."),
 ("12.3", "hard", "b", "Approximate ∫₀¹ dx/(1 + x²) with 4 sub-intervals using (i) the trapezoidal rule and (ii) Simpson's rule. "
  "Compare both with the exact value π/4.",
  "h = 0.25. Ordinates y = 1/(1 + x²): y₀ = 1, y₁ = 0.941176, y₂ = 0.8, y₃ = 0.64, y₄ = 0.5.\n"
  "(i) T = (0.25/2)[1 + 2(0.941176 + 0.8 + 0.64) + 0.5] = 0.125 × 6.262353 ≈ 0.782794.\n"
  "(ii) S = (0.25/3)[1 + 4(0.941176 + 0.64) + 2(0.8) + 0.5] = 0.083333 × 9.424706 ≈ 0.785392.\n"
  "Exact π/4 ≈ 0.785398. Trapezoidal error ≈ 0.0026; Simpson error ≈ 0.000006, so Simpson's rule is far more accurate."),
 ("12.1", "medium", "b", "Use the bisection method to carry out four iterations for the root of x³ − x − 1 = 0 in the interval [1, 2].",
  "f(1) = −1 < 0, f(2) = 5 > 0.\n"
  "1: c = 1.5, f(1.5) = 0.875 > 0 → root in [1, 1.5].\n"
  "2: c = 1.25, f(1.25) = −0.296875 < 0 → root in [1.25, 1.5].\n"
  "3: c = 1.375, f(1.375) = 0.224609 > 0 → root in [1.25, 1.375].\n"
  "4: c = 1.3125, f(1.3125) = −0.051514 < 0 → root in [1.3125, 1.375].\n"
  "Approximate root ≈ 1.34375 (midpoint of the last interval); the true root is about 1.3247."),
 ("12.4", "medium", "a", "Use Simpson's rule with six sub-intervals to evaluate ∫₀^π sin x dx approximately, and find the error.",
  "h = π/6. Ordinates: y₀ = 0, y₁ = 0.5, y₂ = 0.866025, y₃ = 1, y₄ = 0.866025, y₅ = 0.5, y₆ = 0.\n"
  "S = (h/3)[y₀ + 4(y₁ + y₃ + y₅) + 2(y₂ + y₄) + y₆] = (π/18)[0 + 4(2) + 2(1.732051) + 0] = (π/18)(11.464102) ≈ 2.000863.\n"
  "Exact value = [−cos x] from 0 to π = 2, so the error ≈ 0.00086."),
])
