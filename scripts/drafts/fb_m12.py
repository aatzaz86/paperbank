"""Federal Board Mathematics 12 (HSSC-II, NCP 2022-23), FBISE Assessment Framework content areas.
Domain A (Numbers and Algebra): 1 Functions and Graphs, 2 Limits and Continuity, 3 Differentiation, 4 Applications of Derivatives,
5 Integration, 6 Kinematics, 7 Differential Equations, 8 Numerical Methods.
Domain B (Geometry): 9 Analytical Geometry, 10 Vector Valued Functions, 11 Inverse Trigonometric Functions, 12 Conic Sections.
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). Questions are original, written to the FBISE SLOs;
the worked answers are checked by scripts/check_fb_m12.py."""

U = {}

U[1] = dict(MCQ=[
("A-03", "easy", "The inverse of f(x) = 2x + 1 is:", ["(x − 1)/2", "(x + 1)/2", "2x − 1", "1/(2x + 1)"], "Swap x and y."),
("A-01", "easy", "The domain of f(x) = √(x − 3) is:", ["x ≥ 3", "x > 3", "x ≤ 3", "All real numbers"], "x − 3 ≥ 0."),
("A-13", "easy", "The function ln x is the inverse of:", ["eˣ", "10ˣ", "x²", "1/x"], "Natural logarithm."),
("A-18", "easy", "The graph of y = |x| is symmetric about the:", ["y-axis", "x-axis", "Origin only", "Line y = x"], "Even function."),
("A-19", "medium", "The graph of y = f(x) + 2 is the graph of y = f(x) shifted:", ["2 units up", "2 units down", "2 units right", "2 units left"], "Vertical translation."),
("A-11", "medium", "Which of these is a transcendental function?", ["sin x", "x² + 1", "√x", "1/(x − 1)"], "Not algebraic."),
], SRQ=[
("A-15", "medium", "Sketch the graphs of y = 2ˣ and y = log₂ x on the same axes and state how they are related.", "y = 2ˣ passes through (0, 1), (1, 2), (2, 4), domain ℝ, range y > 0; y = log₂ x passes through (1, 0), (2, 1), (4, 2), domain x > 0, range ℝ. Each is the reflection of the other in the line y = x (inverse functions)."),
("A-03", "medium", "Find f⁻¹(x) if f(x) = (2x + 3)/(x − 1), x ≠ 1.", "y(x − 1) = 2x + 3 ⇒ x(y − 2) = y + 3 ⇒ x = (y + 3)/(y − 2). So f⁻¹(x) = (x + 3)/(x − 2), x ≠ 2."),
("A-09", "medium", "Find the points of intersection of the graphs of y = x² and y = x + 2.", "x² = x + 2 ⇒ x² − x − 2 = 0 ⇒ (x − 2)(x + 1) = 0 ⇒ x = 2 or −1. Points (2, 4) and (−1, 1)."),
("A-20", "medium", "Sketch y = |x − 2| and describe how it is obtained from y = |x|.", "Shift the V-shaped graph of y = |x| two units to the right; vertex at (2, 0); passes through (0, 2) and (4, 2)."),
], ERQ=[
("A-17", "hard", "The price of a stock is modelled by S(t) = 50 + 20e^(−0.1t), where t is in years. Find (a) the initial price (b) the price after 5 years (c) the long-term price as t → ∞ (d) the time when the price falls to 60.", "(a) S(0) = 70. (b) S(5) = 50 + 20e^(−0.5) ≈ 62.13. (c) e^(−0.1t) → 0, so S → 50. (d) 20e^(−0.1t) = 10 ⇒ e^(−0.1t) = 0.5 ⇒ t = 10 ln 2 ≈ 6.93 years."),
("A-16", "hard", "A town's population is P(t) = 2000e^(0.03t), t in years. (a) What is the initial population? (b) Find the population after 10 years. (c) Find the doubling time. (d) Sketch the graph.", "(a) 2000. (b) 2000e^0.3 ≈ 2700. (c) e^(0.03t) = 2 ⇒ t = ln 2/0.03 ≈ 23.1 years. (d) Increasing exponential curve through (0, 2000), concave up."),
])

U[2] = dict(MCQ=[
("A-23", "easy", "The function f(x) = (x² − 4)/(x − 2) is discontinuous at x =", ["2", "−2", "0", "4"], "Undefined at 2."),
("A-22", "easy", "lim (x→0) (sin x)/x equals:", ["1", "0", "∞", "Does not exist"], "Standard limit."),
("A-22", "medium", "lim (x→∞) (1 + 1/x)ˣ equals:", ["e", "1", "0", "∞"], "Definition of e."),
("A-21", "easy", "lim (x→3) (x² − 9)/(x − 3) equals:", ["6", "0", "3", "9"], "Factorise."),
("A-22", "medium", "lim (x→0) (eˣ − 1)/x equals:", ["1", "0", "e", "∞"], "Standard limit."),
], SRQ=[
("A-22", "medium", "Evaluate lim (x→0) (√(1 + x) − 1)/x.", "Multiply by (√(1 + x) + 1): x/(x(√(1 + x) + 1)) = 1/(√(1 + x) + 1) → 1/2."),
("A-23", "medium", "Test the continuity of f(x) = 2x − 1 for x < 3, f(3) = 5, f(x) = x + 2 for x > 3, at x = 3.", "Left limit 2(3) − 1 = 5; right limit 3 + 2 = 5; f(3) = 5. All equal, so f is continuous at x = 3."),
("A-24", "medium", "Find k so that f(x) = kx + 1 for x ≤ 2 and f(x) = x² − 1 for x > 2 is continuous at x = 2.", "2k + 1 = 2² − 1 = 3 ⇒ k = 1."),
("A-22", "medium", "Evaluate lim (x→0) (sin 5x)/(sin 2x).", "= (sin 5x/5x)·(2x/sin 2x)·(5/2) → 5/2."),
], ERQ=[])

U[3] = dict(MCQ=[
("A-38", "medium", "d/dx [sin(sec x)] =", ["cos(sec x)·sec x tan x", "cos(sec x)", "−cos(sec x)·sec x tan x", "sin(sec x)·tan x"], "Chain rule."),
("A-46", "easy", "If y = sin x, then the fourth derivative y⁽⁴⁾ is:", ["sin x", "cos x", "−sin x", "−cos x"], "Cycle of 4."),
("A-42", "easy", "d/dx [ln(x² + 1)] =", ["2x/(x² + 1)", "1/(x² + 1)", "2x", "ln 2x"], "Chain rule."),
("A-40", "easy", "d/dx [tan⁻¹ x] =", ["1/(1 + x²)", "1/√(1 − x²)", "−1/(1 + x²)", "sec² x"], "Standard result."),
("A-41", "easy", "d/dx [e^(3x)] =", ["3e^(3x)", "e^(3x)", "e^(3x)/3", "3xe^(3x−1)"], "Chain rule."),
("A-29", "medium", "The gradient of the curve y = x³ at x = 2 is:", ["12", "8", "6", "3"], "3x²."),
], SRQ=[
("A-42", "medium", "Find dy/dx if y = ln(x³ + 2x).", "dy/dx = (3x² + 2)/(x³ + 2x)."),
("A-40", "medium", "Differentiate f(x) = sin⁻¹ x + tan⁻¹ x with respect to x.", "f′(x) = 1/√(1 − x²) + 1/(1 + x²)."),
("A-44", "medium", "If x² + y² = 25, find dy/dx and its value at (3, 4).", "2x + 2y y′ = 0 ⇒ dy/dx = −x/y; at (3, 4) it is −3/4."),
("A-36", "medium", "Differentiate y = x²eˣ with respect to x.", "Product rule: dy/dx = 2xeˣ + x²eˣ = eˣ(x² + 2x)."),
("A-33", "medium", "Differentiate y = x² from first principles.", "dy/dx = lim (h→0) ((x + h)² − x²)/h = lim (2x + h) = 2x."),
], ERQ=[
("A-46", "medium", "If y = e^(3x) + e^(2x), prove that d²y/dx² − 5 dy/dx + 6y = 0.", "y′ = 3e^(3x) + 2e^(2x); y″ = 9e^(3x) + 4e^(2x). y″ − 5y′ + 6y = (9 − 15 + 6)e^(3x) + (4 − 10 + 6)e^(2x) = 0."),
("A-46", "hard", "If y = x sin x, prove that x² d²y/dx² − 2x dy/dx + (x² + 2)y = 0.", "y′ = sin x + x cos x; y″ = 2cos x − x sin x. x²y″ = 2x² cos x − x³ sin x; −2xy′ = −2x sin x − 2x² cos x; (x² + 2)y = x³ sin x + 2x sin x. Sum = 0."),
])

U[4] = dict(MCQ=[
("A-49", "medium", "The absolute maximum of f(x) = −x² + 4x on [1, 3] is:", ["4", "3", "0", "2"], "At x = 2."),
("A-51", "easy", "At a local maximum of f, the second derivative f″(x) is:", ["Negative", "Positive", "Zero always", "Undefined always"], "Concave down."),
("A-48", "medium", "The critical points of f(x) = x³ − 3x are at x =", ["±1", "0", "±3", "±√3"], "3x² − 3 = 0."),
("A-47", "easy", "The slope of the tangent to y = x² at (3, 9) is:", ["6", "9", "3", "18"], "2x."),
("A-47", "medium", "The equation of the tangent to y = x² at (1, 1) is:", ["y = 2x − 1", "y = x", "y = 2x + 1", "y = −2x + 3"], "Slope 2."),
], SRQ=[
("A-54", "medium", "A stone's height is h(t) = −5t² + 10t + 4 metres. Use derivatives to find its maximum height.", "h′(t) = −10t + 10 = 0 ⇒ t = 1 s; h″ = −10 < 0 (maximum); h(1) = −5 + 10 + 4 = 9 m."),
("A-51", "medium", "Use the second derivative test to classify the critical points of f(x) = x³ − 6x² + 9x + 1.", "f′ = 3(x − 1)(x − 3) ⇒ x = 1, 3; f″ = 6x − 12: f″(1) = −6 (local max, f = 5), f″(3) = 6 (local min, f = 1)."),
("A-47", "medium", "Find the equations of the tangent and normal to y = x³ − 2x at x = 2.", "y(2) = 4; slope 3x² − 2 = 10. Tangent: y = 10x − 16. Normal: y − 4 = −(x − 2)/10 ⇒ x + 10y − 42 = 0."),
("A-55", "medium", "A rectangle has perimeter 40 m. Find its dimensions for maximum area.", "A = x(20 − x); A′ = 20 − 2x = 0 ⇒ x = 10; A″ = −2 < 0; 10 m × 10 m, area 100 m²."),
], ERQ=[])

U[5] = dict(MCQ=[
("A-57", "easy", "∫(3x + 1)⁵ dx =", ["(3x + 1)⁶/18 + C", "(3x + 1)⁶/6 + C", "3(3x + 1)⁶ + C", "(3x + 1)⁶/3 + C"], "Divide by 6 × 3."),
("A-63", "medium", "If ∫₂⁴ f(x) dx = 6, then ∫₂⁴ [f(x) + 3] dx =", ["12", "9", "6", "3"], "6 + 3(4 − 2)."),
("A-62", "medium", "∫₋ₐᵃ x³ dx =", ["0", "a⁴/2", "a⁴", "2a³"], "Odd function."),
("A-56", "easy", "∫ (1/x) dx =", ["ln|x| + C", "−1/x² + C", "x⁰ + C", "eˣ + C"], "Standard."),
("A-61", "easy", "∫₀^(π/2) cos x dx =", ["1", "0", "π/2", "−1"], "sin(π/2) − sin 0."),
("A-57", "easy", "∫ e^(2x) dx =", ["e^(2x)/2 + C", "2e^(2x) + C", "e^(2x) + C", "e^(x²) + C"], "Divide by 2."),
], SRQ=[
("A-65", "medium", "Find the area enclosed between y = 4 − x² and y = x².", "Intersect: 4 − x² = x² ⇒ x = ±√2. Area = ∫₋√2^√2 (4 − 2x²) dx = 16√2/3 ≈ 7.54 square units."),
("A-66", "hard", "The region bounded by y = x² and y = x + 2 is revolved about the x-axis. Find the volume generated.", "They meet at x = −1, 2. V = π∫₋₁² [(x + 2)² − x⁴] dx = π(21 − 33/5) = 72π/5 ≈ 45.24 cubic units."),
("A-67", "medium", "Estimate ∫₀^π sin x dx by the trapezium rule with 4 strips, to 4 decimal places.", "h = π/4; ordinates 0, 0.7071, 1, 0.7071, 0. T = (h/2)[0 + 2(2.4142) + 0] ≈ 1.8961 (exact value 2)."),
("A-78", "hard", "Evaluate ∫ dx/(x² + 4)^(3/2) using a trigonometric substitution.", "x = 2tan θ, dx = 2sec²θ dθ: ∫ 2sec²θ/(8sec³θ) dθ = (1/4)∫cos θ dθ = (1/4)sin θ + C = x/(4√(x² + 4)) + C."),
("A-76", "medium", "Evaluate ∫ x eˣ dx by parts.", "u = x, dv = eˣ dx: x eˣ − ∫eˣ dx = (x − 1)eˣ + C."),
("A-61", "easy", "Evaluate ∫₁² (3x² + 2x) dx.", "[x³ + x²]₁² = (8 + 4) − (1 + 1) = 10."),
("A-76", "medium", "Evaluate ∫ x cos x dx.", "By parts: x sin x − ∫sin x dx = x sin x + cos x + C."),
], ERQ=[
("A-79", "hard", "(a) Evaluate ∫ (5x + 1)/(x² − 1) dx using partial fractions. (b) Evaluate ∫ x²eˣ dx.", "(a) (5x + 1)/((x + 1)(x − 1)) = 2/(x + 1) + 3/(x − 1), so the integral is 2ln|x + 1| + 3ln|x − 1| + C. (b) By parts twice: eˣ(x² − 2x + 2) + C."),
("A-65", "medium", "(a) Find the area under y = x² + 1 from x = 0 to x = 2. (b) Find the volume generated when this region is revolved about the x-axis.", "(a) ∫₀² (x² + 1) dx = 8/3 + 2 = 14/3 square units. (b) π∫₀² (x² + 1)² dx = π∫₀² (x⁴ + 2x² + 1) dx = π(32/5 + 16/3 + 2) = 206π/15 ≈ 43.14 cubic units."),
])

U[6] = dict(MCQ=[
("A-72", "medium", "A car starts from rest and covers 100 m in 10 s with uniform acceleration. Its acceleration is:", ["2 m/s²", "1 m/s²", "4 m/s²", "0.5 m/s²"], "s = ½at²."),
("A-70", "easy", "The area under a velocity-time graph gives the:", ["Displacement", "Acceleration", "Speed at an instant", "Force"], "∫v dt."),
("A-70", "easy", "The gradient of a displacement-time graph gives the:", ["Velocity", "Acceleration", "Distance", "Jerk"], "ds/dt."),
("A-71", "medium", "If v = 3t² m/s, the acceleration at t = 2 s is:", ["12 m/s²", "6 m/s²", "3 m/s²", "24 m/s²"], "6t."),
], SRQ=[
("A-71", "medium", "A particle has acceleration a(t) = 6t m/s², with v(0) = 0 and s(0) = 0. Find v(t) and s(t), and their values at t = 2 s.", "v = ∫6t dt = 3t²; s = ∫3t² dt = t³. At t = 2: v = 12 m/s, s = 8 m."),
("A-71", "medium", "A particle moves so that s = t³ − 6t² + 9t metres. When is it at rest?", "v = 3t² − 12t + 9 = 3(t − 1)(t − 3) = 0 ⇒ t = 1 s and t = 3 s."),
("A-73", "easy", "A stone is dropped from a height of 45 m (g = 10 m/s²). Find the time to reach the ground and its speed then.", "45 = ½(10)t² ⇒ t = 3 s; v = gt = 30 m/s."),
], ERQ=[
("A-70", "medium", "A runner accelerates uniformly from rest to 8 m/s in 4 s, keeps this speed for 6 s, then decelerates uniformly to rest in 5 s. (a) Sketch the velocity-time graph. (b) Find the total time and total distance. (c) Find the acceleration and deceleration.", "(a) Trapezium: (0,0) to (4,8), level to (10,8), down to (15,0). (b) Total time 15 s; distance = ½(4)(8) + 6(8) + ½(5)(8) = 16 + 48 + 20 = 84 m. (c) 2 m/s² and 1.6 m/s²."),
("A-71", "hard", "A particle moves with v(t) = t² − 4t + 3 m/s, s(0) = 0. Find (a) when it is at rest (b) its displacement in the first 3 s (c) the total distance in the first 3 s (d) its acceleration at t = 2 s.", "(a) t = 1, 3 s. (b) ∫₀³ v dt = [t³/3 − 2t² + 3t]₀³ = 0 m. (c) ∫₀¹ v = 4/3, ∫₁³ v = −4/3, distance = 8/3 m. (d) a = 2t − 4 = 0 m/s²."),
])

U[7] = dict(MCQ=[
("A-81", "easy", "The order of the differential equation d²y/dx² + 3 dy/dx = x is:", ["2", "1", "3", "0"], "Highest derivative."),
("A-83", "medium", "Which situation is best modelled by a first-order differential equation?", ["Cooling of a hot drink", "Area of a triangle", "Length of a straight line", "Number of sides of a polygon"], "Newton's law of cooling."),
("A-82", "easy", "The general solution of dy/dx = 2x is:", ["y = x² + C", "y = 2 + C", "y = x²", "y = 2x² + C"], "Integrate."),
("A-82", "medium", "The general solution of dy/dx = y is:", ["y = Ceˣ", "y = x + C", "y = Cx", "y = ln x + C"], "Separate variables."),
], SRQ=[
("A-82", "medium", "Solve the differential equation dy/dx = (y² + 1)/x.", "dy/(1 + y²) = dx/x ⇒ tan⁻¹ y = ln|x| + C ⇒ y = tan(ln|x| + C)."),
("A-82", "medium", "Solve dy/dx = xy given that y(0) = 2.", "dy/y = x dx ⇒ ln y = x²/2 + C; y(0) = 2 ⇒ y = 2e^(x²/2)."),
("A-82", "easy", "Solve (1 + x²) dy/dx = 1.", "dy = dx/(1 + x²) ⇒ y = tan⁻¹ x + C."),
], ERQ=[
("A-82", "hard", "Solve the homogeneous differential equation (x² + y²) dx − 2xy dy = 0. Find the particular solution passing through (1, 2).", "Put y = vx: v + x dv/dx = (1 + v²)/(2v) ⇒ x dv/dx = (1 − v²)/(2v) ⇒ ∫2v/(1 − v²) dv = ∫dx/x ⇒ x(1 − v²) = C ⇒ x² − y² = Cx. Through (1, 2): C = −3, so x² − y² + 3x = 0."),
("A-83", "hard", "By Newton's law of cooling, a cup of tea cools from 90 °C to 70 °C in 5 minutes in a room at 20 °C. Find (a) its temperature after 10 minutes (b) when it reaches 40 °C.", "T − 20 = 70e^(−kt); 50 = 70e^(−5k) ⇒ e^(−5k) = 5/7. (a) T(10) = 20 + 70(5/7)² ≈ 55.7 °C. (b) 20 = 70(5/7)^(t/5) ⇒ t = 5 ln(2/7)/ln(5/7) ≈ 18.6 min."),
])

U[8] = dict(MCQ=[
("A-86", "easy", "The Newton-Raphson iteration formula is:", ["xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)", "xₙ₊₁ = xₙ + f(xₙ)/f′(xₙ)", "xₙ₊₁ = f(xₙ)/f′(xₙ)", "xₙ₊₁ = (xₙ + f(xₙ))/2"], "Tangent line."),
("A-85", "easy", "The bisection method needs f(a) and f(b) to have:", ["Opposite signs", "The same sign", "Equal values", "Zero values"], "Root in between."),
("A-86", "medium", "One Newton-Raphson iteration for x² − 2 = 0 from x₀ = 1 gives:", ["1.5", "1.4", "2", "1.25"], "1 − (−1)/2."),
("A-84", "medium", "The equation x³ − x − 2 = 0 has a root between:", ["1 and 2", "0 and 1", "2 and 3", "−1 and 0"], "f(1) = −2, f(2) = 4."),
], SRQ=[
("A-85", "medium", "Use three iterations of the bisection method to locate the root of f(x) = x³ − x − 2 = 0 in [1, 2].", "m₁ = 1.5, f = −0.125 → [1.5, 2]; m₂ = 1.75, f ≈ 1.609 → [1.5, 1.75]; m₃ = 1.625, f ≈ 0.666 → [1.5, 1.625]. Root ≈ 1.56 (true root 1.521)."),
("A-86", "medium", "Use the Newton-Raphson method twice to solve x³ − 2x − 5 = 0, starting at x₀ = 2.", "f′ = 3x² − 2. x₁ = 2 − (−1)/10 = 2.1; x₂ = 2.1 − 0.061/11.23 ≈ 2.0946."),
("A-86", "medium", "Use Newton-Raphson on x² − 10 = 0 with x₀ = 3 to find √10 to 4 decimal places (two iterations).", "x₁ = 3 − (−1)/6 = 3.1667; x₂ = 3.1667 − 0.0278/6.3333 ≈ 3.1623."),
], ERQ=[])

U[9] = dict(MCQ=[
("B-02", "easy", "The slope of a line perpendicular to a vertical line is:", ["0", "1", "−1", "Undefined"], "Horizontal line."),
("B-01", "medium", "Three lines aᵢx + bᵢy + cᵢ = 0 are concurrent if:", ["The determinant of their coefficients is zero", "Their slopes are equal", "Their y-intercepts are equal", "They are all parallel"], "Consistent system."),
("B-04", "easy", "The area of the triangle with vertices (0, 0), (4, 0) and (0, 3) is:", ["6", "12", "7", "3.5"], "½ × 4 × 3."),
("B-05", "medium", "The pair of lines x² − y² = 0 is:", ["y = x and y = −x", "y = x only", "x = 0 and y = 0", "Parallel lines"], "Factorise."),
("B-03", "medium", "The distance of the point (2, 3) from the line 3x + 4y − 12 = 0 is:", ["1.2", "6", "2.4", "0"], "|6 + 12 − 12|/5."),
], SRQ=[
("B-07", "medium", "A drone flies along the line 3x + 4y − 12 = 0. A tower stands at (2, 3). (a) Find the shortest distance from the path to the tower. (b) Interpret the result.", "(a) d = |3(2) + 4(3) − 12|/√(9 + 16) = 6/5 = 1.2 units. (b) The closest the drone comes to the tower is 1.2 units, at the foot of the perpendicular."),
("B-06", "medium", "Find the acute angle between the lines represented by x² − 4xy + 3y² = 0.", "(x − y)(x − 3y) = 0: slopes 1 and 1/3; tan θ = |(1 − 1/3)/(1 + 1/3)| = 1/2 ⇒ θ ≈ 26.57°."),
("B-01", "medium", "Show that the lines 2x + y − 3 = 0, x − y = 0 and 3x − y − 2 = 0 are concurrent and find the common point.", "From x = y: 3x = 3 ⇒ (1, 1); third line: 3 − 1 − 2 = 0. Concurrent at (1, 1)."),
("B-04", "easy", "Find the area of the triangle with vertices A(1, 2), B(4, 6), C(6, 1).", "½|1(6 − 1) + 4(1 − 2) + 6(2 − 6)| = ½|5 − 4 − 24| = 11.5 square units."),
], ERQ=[
("B-02", "medium", "The vertices of a triangle are A(2, 3), B(8, 7) and C(4, 11). Find (a) the equation of the altitude from A (b) the equation of the right bisector of BC (c) the length of the altitude from A and the area of the triangle.", "(a) Slope BC = −1, so altitude slope 1: y = x + 1. (b) Midpoint of BC (6, 9), slope 1: y = x + 3. (c) BC: x + y − 15 = 0; distance from A = |2 + 3 − 15|/√2 = 5√2 ≈ 7.07; BC = 4√2; area = ½ × 4√2 × 5√2 = 20 square units."),
("B-06", "medium", "(a) Find the separate equations of the lines represented by 6x² − xy − y² = 0 and the angle between them. (b) Show that x + 2y − 5 = 0, 2x − y = 0 and 3x + y − 5 = 0 are concurrent.", "(a) (3x + y)(2x − y) = 0: y = −3x and y = 2x; tan θ = |(2 + 3)/(1 − 6)| = 1 ⇒ θ = 45°. (b) y = 2x ⇒ x + 4x = 5 ⇒ (1, 2); 3 + 2 − 5 = 0, so concurrent at (1, 2)."),
])

U[10] = dict(MCQ=[
("B-10", "medium", "The domain of r(t) = ln(t − 2) i + √(4 − t) j is:", ["2 < t ≤ 4", "t > 2", "t ≤ 4", "All real t"], "Both parts defined."),
("B-13", "easy", "If r(t) = t² i + 3t j, the velocity at t = 1 is:", ["2i + 3j", "i + 3j", "2i", "3j"], "r′(t) = 2t i + 3j."),
("B-08", "easy", "If r(t) = cos t i + sin t j, then |r(t)| =", ["1", "t", "0", "cos t + sin t"], "cos² + sin² = 1."),
("B-12", "easy", "The derivative of r(t) = eᵗ i + t³ k is:", ["eᵗ i + 3t² k", "eᵗ i + t² k", "teᵗ⁻¹ i + 3t² k", "eᵗ + 3t²"], "Differentiate each component."),
("B-11", "medium", "lim (t→0) [(sin t)/t i + (t + 1) j] =", ["i + j", "j", "i", "0"], "Component-wise limits."),
], SRQ=[
("B-13", "medium", "A particle has position r(t) = e^(2t) i + eᵗ j + eᵗ k. Find its velocity, acceleration and speed at t = ln 2.", "v = 2e^(2t) i + eᵗ j + eᵗ k = 8i + 2j + 2k; a = 4e^(2t) i + eᵗ j + eᵗ k = 16i + 2j + 2k; speed = √72 = 6√2."),
("B-14", "medium", "A drone moves along r(t) = 5t i + 3 sin t j + 2 cos t k, 0 ≤ t ≤ 2π. (a) Find its maximum y-coordinate. (b) When is z = 0?", "(a) y = 3 sin t has maximum 3 at t = π/2. (b) 2 cos t = 0 ⇒ t = π/2, 3π/2."),
("B-13", "medium", "Find the unit tangent vector to r(t) = 3cos t i + 3sin t j + 4t k.", "r′ = −3sin t i + 3cos t j + 4k, |r′| = 5; T = (−3/5)sin t i + (3/5)cos t j + (4/5)k."),
("B-12", "medium", "If r(t) = t i + t² j and s(t) = i + t j, find d/dt [r(t)·s(t)].", "r·s = t + t³ ⇒ derivative 1 + 3t²."),
], ERQ=[])

U[11] = dict(MCQ=[
("B-15", "medium", "The principal value of cot⁻¹(√3) is:", ["π/6", "π/3", "5π/6", "−π/6"], "cot(π/6) = √3."),
("B-20", "medium", "The general solution of sin x = √3/2 is:", ["x = nπ + (−1)ⁿπ/3", "x = 2nπ ± π/6", "x = nπ + π/6", "x = 2nπ ± π/3"], "Principal value π/3."),
("B-16", "easy", "The domain of sin⁻¹ x is:", ["[−1, 1]", "[0, π]", "All real x", "(−1, 1)"], "Range of sine."),
("B-16", "easy", "The range of tan⁻¹ x is:", ["(−π/2, π/2)", "[0, π]", "[−π/2, π/2]", "(0, π)"], "Principal branch."),
("B-17", "easy", "sin⁻¹ x + cos⁻¹ x =", ["π/2", "π", "0", "π/4"], "Complementary."),
], SRQ=[
("B-20", "medium", "Solve 2cos²x − 3cos x + 1 = 0 for 0 ≤ x < 2π.", "(2cos x − 1)(cos x − 1) = 0 ⇒ cos x = 1/2 or 1 ⇒ x = 0, π/3, 5π/3."),
("B-16", "medium", "Sketch the graph of y = cos⁻¹ x and state its domain and range.", "Domain [−1, 1], range [0, π]; decreasing curve through (−1, π), (0, π/2), (1, 0)."),
("B-17", "medium", "Without a calculator, prove that tan⁻¹(1/2) + tan⁻¹(1/3) = π/4.", "tan(A + B) = (1/2 + 1/3)/(1 − 1/6) = (5/6)/(5/6) = 1 ⇒ A + B = π/4."),
("B-17", "medium", "Prove that sin⁻¹(3/5) + sin⁻¹(5/13) = sin⁻¹(56/65).", "sin(A + B) = (3/5)(12/13) + (4/5)(5/13) = 36/65 + 20/65 = 56/65."),
("B-20", "medium", "Solve sin 2x = cos x for 0 ≤ x < 2π.", "cos x(2sin x − 1) = 0 ⇒ cos x = 0: π/2, 3π/2; sin x = 1/2: π/6, 5π/6."),
], ERQ=[
("B-21", "medium", "A bridge ramp rises to a peak height of 20 m over a horizontal base of 50 m. (a) Find the angle of elevation using an inverse trigonometric function. (b) Find the new angle if the height becomes 30 m on the same base. (c) Find the length of the original ramp. (d) What height would give an angle of 30°?", "(a) tan⁻¹(20/50) ≈ 21.8°. (b) tan⁻¹(30/50) ≈ 31.0°. (c) √(50² + 20²) ≈ 53.85 m. (d) 50 tan 30° ≈ 28.87 m."),
("B-17", "hard", "(a) Prove that 2tan⁻¹(1/3) + tan⁻¹(1/7) = π/4. (b) Find the general solution of sin x + cos x = 1.", "(a) 2tan⁻¹(1/3) = tan⁻¹((2/3)/(1 − 1/9)) = tan⁻¹(3/4); (3/4 + 1/7)/(1 − 3/28) = 1 ⇒ π/4. (b) √2 sin(x + π/4) = 1 ⇒ x + π/4 = nπ + (−1)ⁿπ/4 ⇒ x = 2nπ or x = 2nπ + π/2."),
])

U[12] = dict(MCQ=[
("B-23", "medium", "The circle x² + y² + mx + ny − 20 = 0 has centre (4, 8). Then m + n =", ["−24", "24", "12", "−12"], "Centre (−m/2, −n/2)."),
("B-35", "hard", "If x − y + λ = 0 touches the ellipse x²/9 + y²/4 = 1, then λ =", ["±√13", "±2", "±√5", "±3"], "c² = a²m² + b²."),
("B-28", "easy", "The eccentricity of a parabola is:", ["1", "0", "Less than 1", "Greater than 1"], "Definition."),
("B-28", "easy", "The focus of the parabola y² = 8x is:", ["(2, 0)", "(0, 2)", "(8, 0)", "(4, 0)"], "4a = 8."),
("B-38", "easy", "For a hyperbola, the eccentricity e satisfies:", ["e > 1", "e = 1", "e < 1", "e = 0"], "Definition."),
("B-32", "medium", "The line y = mx + c touches y² = 4ax if:", ["c = a/m", "c = am", "c = m/a", "c = a²m"], "Condition of tangency."),
], SRQ=[
("B-32", "medium", "Find the equations of the tangent and normal to the parabola x² = 8y at (4, 2).", "2x = 8 dy/dx ⇒ slope = x/4 = 1. Tangent: x − y − 2 = 0. Normal: x + y − 6 = 0."),
("B-24", "hard", "Find the equation of the circle through (2, 6) and (6, 4) whose centre lies on 3x − 2y + 1 = 0.", "Equal distances give 2h − k = 3; with 3h − 2k = −1: h = 7, k = 11; r² = 50. (x − 7)² + (y − 11)² = 50."),
("B-39", "medium", "Find the equation of the hyperbola with foci (±5, 0) and vertices (±3, 0).", "a = 3, c = 5, b² = 25 − 9 = 16: x²/9 − y²/16 = 1."),
("B-34", "medium", "Find the equation of the ellipse with foci (±4, 0) and major axis of length 10. Find its eccentricity.", "a = 5, c = 4, b² = 9: x²/25 + y²/9 = 1; e = 4/5."),
("B-23", "easy", "Find the centre and radius of x² + y² − 6x + 4y − 12 = 0.", "Centre (3, −2); r = √(9 + 4 + 12) = 5."),
("B-29", "medium", "Find the equation of the parabola with focus (0, 3) and directrix y = −3.", "Vertex at origin, a = 3, opens upward: x² = 12y."),
], ERQ=[
("B-43", "medium", "A satellite moves in an elliptical orbit with semi-major axis 10 000 km and semi-minor axis 8 000 km, with the Earth's centre at one focus. Find (a) the eccentricity (b) the closest distance from the Earth's centre (c) the farthest distance (d) an equation of the orbit.", "c = √(10000² − 8000²) = 6000 km. (a) e = 0.6. (b) a − c = 4000 km. (c) a + c = 16 000 km. (d) x²/10000² + y²/8000² = 1."),
("B-37", "hard", "(a) Find the equations of the tangent and normal to the ellipse x²/25 + y²/16 = 1 at (3, 16/5). (b) A parabolic dish is 2 m wide and 0.5 m deep. How far from the vertex should the receiver (focus) be placed?", "(a) Tangent: 3x/25 + y/5 = 1 ⇒ 3x + 5y = 25; normal slope 5/3: 25x − 15y − 27 = 0. (b) x² = 4ay through (1, 0.5): 1 = 2a ⇒ a = 0.5 m from the vertex."),
])
