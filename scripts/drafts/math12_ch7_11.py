# Class 12 Mathematics (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, units 7-11.
# Page = printed page number (PDF page - 2). Written in our own words following the textbook. g = 9.8 m/s².
# ALP 2026-27 (Notification 1258) removals avoided: Ex 7 Q1-5 (reading displacement-time and velocity-time graphs);
# 8.5 real-life applications of nonlinear equations (Ex 8.4 complete) and listed questions of Ex 8.2, 8.3;
# graphs of inverse trigonometric functions (9.1 figures) and listed questions of Ex 9.2; graphical solutions of
# trigonometric equations (Ex 10.2 Q1-5) and Ex 10.1 Q14, 19-24; velocity and acceleration of vector functions (Ex 11.3).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind="numerical"):
    return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans, kind=kind)

MCQ = [
 # ---- Unit 7: Kinematics
 M(7, "7.1", 218, "easy", "Which of the following is a vector quantity?", ["speed", "distance", "displacement", "time"], 2, "Displacement has magnitude and direction."),
 M(7, "7.1", 218, "easy", "Which of the following is a scalar quantity?", ["velocity", "acceleration", "displacement", "speed"], 3, "Speed has magnitude only."),
 M(7, "7.1", 219, "easy", "The rate of change of displacement with respect to time is:", ["speed", "velocity", "acceleration", "distance"], 1, "Definition."),
 M(7, "7.1", 219, "medium", "If the position of a particle is x(t) = t³ − 2t, its velocity at t = 2 s is:", ["10", "4", "12", "6"], 0, "v = 3t² − 2 = 10."),
 M(7, "7.1", 219, "medium", "If v(t) = 4t + 3, the acceleration is:", ["4t", "4", "3", "7"], 1, "a = dv/dt."),
 M(7, "7.1.6", 226, "easy", "A car starts from rest with uniform acceleration 2 m/s². Its velocity after 5 s is:", ["2.5 m/s", "7 m/s", "25 m/s", "10 m/s"], 3, "v = u + at = 10."),
 M(7, "7.1.6", 226, "medium", "For uniform acceleration, v² − u² is equal to:", ["2as", "as", "at", "2at"], 0, "Third equation of motion."),
 M(7, "7.1.6", 227, "medium", "A body moving at 20 m/s is brought to rest in 4 s. Its retardation is:", ["4 m/s²", "5 m/s²", "80 m/s²", "16 m/s²"], 1, "20/4."),
 M(7, "7.1.7", 229, "medium", "A ball thrown vertically upward with speed u reaches a maximum height of:", ["u/g", "u²/g", "u²/2g", "2u/g"], 2, "v = 0 at the top."),
 M(7, "7.1.7", 229, "medium", "A stone dropped from rest falls for 2 s. The distance covered is (g = 9.8 m/s²):", ["9.8 m", "19.6 m", "39.2 m", "4.9 m"], 1, "½·9.8·4."),
 M(7, "7.1.7", 229, "medium", "The time taken by a body thrown upward with speed u to return to the thrower is:", ["u/g", "2u/g", "u²/g", "u/2g"], 1, "Up time = down time = u/g."),

 # ---- Unit 8: Numerical Solutions of Nonlinear Equations
 M(8, "8.1", 233, "easy", "By the Location of Root Theorem, a root of x³ − x − 4 = 0 lies in:", ["(0, 1)", "(1, 2)", "(2, 3)", "(3, 4)"], 1, "f(1) = −4 < 0, f(2) = 2 > 0."),
 M(8, "8.1", 233, "easy", "If f is continuous on [a, b] and f(a)f(b) < 0, then f(x) = 0 has:", ["no root in (a, b)", "at least one root in (a, b)", "exactly two roots", "a root at a"], 1, "Location of Root Theorem."),
 M(8, "8.3", 237, "easy", "In the bisection method, the next approximation for a root in [a, b] is:", ["(a + b)/2", "a + b", "(af(b) − bf(a))/(f(b) − f(a))", "a − f(a)/f′(a)"], 0, "Midpoint of the interval."),
 M(8, "8.3", 239, "medium", "The Regula-Falsi formula is:", ["c = (a + b)/2", "c = (af(b) − bf(a))/(f(b) − f(a))", "c = a − f(a)/f′(a)", "c = (a − b)/2"], 1, "Chord through (a, f(a)) and (b, f(b))."),
 M(8, "8.3", 241, "easy", "The Newton–Raphson iteration is:", ["xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)", "xₙ₊₁ = xₙ + f(xₙ)/f′(xₙ)", "xₙ₊₁ = (xₙ + xₙ₋₁)/2", "xₙ₊₁ = f(xₙ)"], 0, "Tangent line method."),
 M(8, "8.3", 241, "medium", "The Newton–Raphson method fails if at an iterate:", ["f(xₙ) = 0", "f′(xₙ) = 0", "f″(xₙ) = 0", "xₙ = 0"], 1, "Division by zero."),
 M(8, "8.4", 244, "medium", "The trapezoidal rule with step h for ∫ₐᵇ f(x) dx is:", ["h[y₀ + yₙ + 2(y₁ + … + yₙ₋₁)]", "(h/2)[y₀ + yₙ + 2(y₁ + … + yₙ₋₁)]", "(h/3)[y₀ + 4y₁ + yₙ]", "h(y₀ + yₙ)/2 only"], 1, "Sum of trapezium areas."),
 M(8, "8.4", 244, "medium", "To evaluate ∫₀⁴ f(x) dx by the trapezium rule with n = 4, h is:", ["4", "2", "1", "0.5"], 2, "h = (b − a)/n."),

 # ---- Unit 9: Inverse Trigonometric Functions
 M(9, "9.1", 255, "easy", "The principal value of sin⁻¹(−½) is:", ["5π/6", "7π/6", "−π/6", "11π/6"], 2, "Range of sin⁻¹ is [−π/2, π/2]."),
 M(9, "9.1", 255, "easy", "The range (principal values) of sin⁻¹ x is:", ["[0, π]", "[−π/2, π/2]", "(−π/2, π/2)", "[0, 2π]"], 1, "Restricted domain of sine."),
 M(9, "9.1", 256, "easy", "The range (principal values) of cos⁻¹ x is:", ["[0, π]", "[−π/2, π/2]", "(0, π)", "[−π, π]"], 0, "Restricted domain of cosine."),
 M(9, "9.1", 258, "medium", "The principal value of tan⁻¹(−√3) is:", ["π/3", "−π/3", "2π/3", "−π/6"], 1, "tan(−π/3) = −√3."),
 M(9, "9.1", 256, "medium", "The principal value of cos⁻¹(−½) is:", ["π/3", "−π/3", "2π/3", "4π/3"], 2, "cos(2π/3) = −½."),
 M(9, "9.1", 255, "medium", "The domain of sin⁻¹ x is:", ["R", "[−1, 1]", "(−1, 1)", "[0, 1]"], 1, "|sin y| ≤ 1."),
 M(9, "9.2", 269, "medium", "sin⁻¹ x + cos⁻¹ x is equal to:", ["0", "π", "π/2", "π/4"], 2, "Standard identity."),
 M(9, "9.2", 269, "medium", "tan⁻¹ x + tan⁻¹ y (xy < 1) is equal to:", ["tan⁻¹((x + y)/(1 − xy))", "tan⁻¹((x − y)/(1 + xy))", "tan⁻¹(x + y)", "tan⁻¹(xy)"], 0, "Sum formula."),
 M(9, "9.2", 270, "medium", "tan⁻¹(1/2) + tan⁻¹(1/3) is equal to:", ["π/6", "π/4", "π/3", "π/2"], 1, "(5/6)/(5/6) = 1."),

 # ---- Unit 10: Solution of Trigonometric Equations
 M(10, "10.1", 274, "easy", "The solutions of tan x = 1 in [0, 2π] are:", ["π/4 only", "π/4, 3π/4", "3π/4, 7π/4", "π/4, 5π/4"], 3, "Period of tan is π."),
 M(10, "10.1", 274, "easy", "If cos x = −½ and x lies in the third quadrant, then x =", ["4π/3", "2π/3", "5π/3", "7π/6"], 0, "π + π/3."),
 M(10, "10.1", 274, "easy", "The general solution of sin x = 0 is:", ["x = nπ", "x = 2nπ", "x = (2n + 1)π/2", "x = nπ/2"], 0, "Zeros of sine."),
 M(10, "10.1", 275, "medium", "The general solution of cos x = 0 is:", ["x = nπ", "x = (2n + 1)π/2", "x = 2nπ", "x = nπ + π/4"], 1, "Zeros of cosine."),
 M(10, "10.1", 275, "medium", "The solutions of sin x = 1/√2 in [0, 2π] are:", ["π/4, 3π/4", "π/4, 5π/4", "3π/4, 7π/4", "π/4, 7π/4"], 0, "First and second quadrants."),
 M(10, "10.1", 275, "medium", "Since sine has period 2π, if x₀ is a solution of sin x = k, so is:", ["x₀ + π", "x₀ + 2nπ", "x₀ + nπ/2", "−x₀"], 1, "Periodicity."),
 M(10, "10.1", 276, "medium", "The general solution of tan x = √3 is:", ["nπ + π/3", "2nπ + π/3", "nπ + π/6", "nπ − π/3"], 0, "Period π."),
 M(10, "10.1", 276, "medium", "The number of solutions of sin x = ½ in [0, 2π] is:", ["1", "2", "3", "4"], 1, "π/6 and 5π/6."),
 M(10, "10.3", 282, "medium", "A tree casts a shadow equal to its height. The angle of elevation of the sun is:", ["30°", "45°", "60°", "90°"], 1, "tan θ = 1."),

 # ---- Unit 11: Vector Valued Functions
 M(11, "11.1", 287, "easy", "A function whose output is a vector is called a:", ["scalar function", "vector-valued function", "constant function", "linear function"], 1, "Definition."),
 M(11, "11.1", 287, "easy", "Which of the following is a scalar function of t?", ["r(t) = t i + t² j", "f(t) = t² + 3t", "r(t) = cos t i + sin t j", "r(t) = ⟨t, 1, 2t⟩"], 1, "Output is a number."),
 M(11, "11.2", 288, "medium", "The domain of r(t) = √t i + ln(t − 1) j is:", ["[0, ∞)", "(1, ∞)", "(0, ∞)", "[1, ∞)"], 1, "Need t ≥ 0 and t > 1."),
 M(11, "11.2", 288, "medium", "The domain of r(t) = (1/t) i + √(4 − t) j is:", ["(−∞, 4]", "(0, 4]", "(−∞, 0) ∪ (0, 4]", "R"], 2, "t ≠ 0, t ≤ 4."),
 M(11, "11.4", 291, "medium", "If r(t) = t² i + sin t j, then r′(t) is:", ["2t i + cos t j", "t i − cos t j", "2t i − cos t j", "2 i + cos t j"], 0, "Differentiate each component."),
 M(11, "11.4", 291, "medium", "If r(t) = eᵗ i + 3t j, then r′(0) is:", ["i", "i + 3j", "3j", "e i + 3j"], 1, "e⁰ = 1."),
 M(11, "11.1", 287, "medium", "The vector function r(t) = a cos t i + a sin t j traces a:", ["parabola", "circle", "straight line", "helix"], 1, "x² + y² = a²."),
 M(11, "11.4", 291, "medium", "d/dt [r(t) · s(t)] is equal to:", ["r′ · s′", "r′ · s + r · s′", "r′ × s + r × s′", "r · s′"], 1, "Product rule for the dot product."),
]

SHORT = [
 # ---- Unit 7
 S(7, "7.1", 218, "easy", "Distinguish between distance and displacement.", "Distance is the length of the path covered (scalar); displacement is the change in position in a definite direction (vector)."),
 S(7, "7.1", 219, "easy", "Define average velocity and instantaneous velocity.", "Average velocity = total displacement/total time. Instantaneous velocity v = dx/dt, the limit of average velocity as the time interval tends to zero."),
 S(7, "7.1", 219, "medium", "The position of a particle is x(t) = t³ − 6t² + 9t. Find when the particle is momentarily at rest.", "v = 3t² − 12t + 9 = 3(t − 1)(t − 3) = 0 ⇒ t = 1 s and t = 3 s."),
 S(7, "7.1", 219, "medium", "The position of a particle is s(t) = 2t³ − 3t² + 4. Find its acceleration at t = 2 s.", "v = 6t² − 6t, a = 12t − 6 = 18 m/s²."),
 S(7, "7.1.6", 226, "medium", "A vehicle moving at 36 km/h is stopped by brakes in 5 s. Find the retardation and the distance covered.", "u = 10 m/s, a = −10/5 = −2 m/s²; s = (u + v)t/2 = 25 m."),
 S(7, "7.1.6", 226, "medium", "A train moving at 54 km/h is accelerated uniformly to 90 km/h in 20 s. Find the acceleration and the distance covered.", "u = 15, v = 25 m/s: a = 0.5 m/s²; s = (15 + 25)(20)/2 = 400 m."),
 S(7, "7.1.6", 227, "medium", "A particle starts from rest and reaches 30 km/h in 5 s with uniform acceleration. Find the distance travelled in the last three seconds.", "v = 25/3 m/s, a = 5/3 m/s². s(5) − s(2) = ½(5/3)(25 − 4) = 17.5 m."),
 S(7, "7.1.6", 227, "medium", "The acceleration of a particle is a(t) = 1/(1 + t), t ≥ 0. If v = 0 at t = 0, find v at t = 5 s.", "v = ln(1 + t) + c, c = 0; v(5) = ln 6 ≈ 1.79 m/s."),
 S(7, "7.1.6", 228, "medium", "A particle moves with acceleration a = 2t − 7. Find v in terms of t if v = 10 m/s at t = 0.", "v = t² − 7t + 10."),
 S(7, "7.1.7", 229, "medium", "A ball is thrown vertically upward with 20 m/s. Find the maximum height and the time to reach it.", "h = u²/2g = 400/19.6 ≈ 20.4 m; t = u/g ≈ 2.04 s."),
 S(7, "7.1.7", 229, "medium", "A stone is dropped from a cliff and hits the ground after 3 s. Find the height of the cliff and the speed on hitting the ground.", "h = ½(9.8)(9) = 44.1 m; v = 9.8 × 3 = 29.4 m/s."),
 S(7, "7.1.7", 230, "medium", "With what speed must a ball be thrown upward to reach a height of 40 m?", "u² = 2gh = 784 ⇒ u = 28 m/s."),

 # ---- Unit 8
 S(8, "8.1", 233, "easy", "State the Location of Root Theorem.", "If f is continuous on [a, b] and f(a) and f(b) have opposite signs, then f(x) = 0 has at least one root in (a, b)."),
 S(8, "8.1", 233, "medium", "Show that x³ − x − 1 = 0 has a root between 1 and 2.", "f(1) = −1 < 0, f(2) = 5 > 0 and f is continuous, so a root lies in (1, 2)."),
 S(8, "8.2", 234, "medium", "Find an interval of length 1 containing the real root of f(x) = x³ − 3x − 10 by locating a sign change.", "f(2) = −4 < 0, f(3) = 8 > 0: the root lies in [2, 3]."),
 S(8, "8.3", 237, "medium", "Perform two iterations of the bisection method for x³ − 3x − 10 = 0 in [2, 3].", "c₁ = 2.5, f(2.5) = −1.875 < 0 ⇒ [2.5, 3]; c₂ = 2.75, f(2.75) ≈ 2.55 > 0 ⇒ root in [2.5, 2.75]."),
 S(8, "8.3", 237, "medium", "Perform two iterations of the bisection method for x³ − x − 1 = 0 in [1, 2].", "c₁ = 1.5, f = 0.875 > 0 ⇒ [1, 1.5]; c₂ = 1.25, f ≈ −0.297 < 0 ⇒ root in [1.25, 1.5]."),
 S(8, "8.3", 239, "medium", "Use one step of the Regula-Falsi method to approximate √3 as the root of x² − 3 = 0 in [1, 2].", "c = (1·1 − 2·(−2))/(1 − (−2)) = 5/3 ≈ 1.667."),
 S(8, "8.3", 241, "medium", "Write the Newton–Raphson formula for finding √N.", "f(x) = x² − N: xₙ₊₁ = xₙ − (xₙ² − N)/(2xₙ) = ½(xₙ + N/xₙ)."),
 S(8, "8.3", 241, "medium", "Find one Newton–Raphson iterate for eˣ − 4x = 0 starting at x₀ = 2.", "x₁ = 2 − (e² − 8)/(e² − 4) ≈ 2 − (−0.611)/3.389 ≈ 2.180."),
 S(8, "8.3", 242, "medium", "Find one Newton–Raphson iterate for x³ + 2x − 5 = 0 with x₀ = 1.5.", "f(1.5) = 1.375, f′(1.5) = 8.75; x₁ = 1.5 − 0.157 ≈ 1.343."),
 S(8, "8.4", 244, "medium", "Use the trapezoidal rule with n = 4 to approximate ∫₀⁴ √x dx.", "h = 1: ½[0 + 2 + 2(1 + 1.4142 + 1.7321)] = ½(10.2926) ≈ 5.146."),
 S(8, "8.4", 245, "medium", "Use the trapezoidal rule with n = 4 to approximate ∫₀² x² dx and compare with the exact value.", "h = 0.5: 0.25[0 + 4 + 2(0.25 + 1 + 2.25)] = 0.25(11) = 2.75; exact 8/3 ≈ 2.667."),
 S(8, "8.4", 245, "medium", "Use the trapezoidal rule with n = 4 to approximate ∫₀¹ dx/(1 + x).", "h = 0.25: 0.125[1 + 0.5 + 2(0.8 + 0.6667 + 0.5714)] ≈ 0.697 (exact ln 2 ≈ 0.693)."),

 # ---- Unit 9
 S(9, "9.1", 255, "easy", "Find the principal value of sin⁻¹(√3/2).", "π/3."),
 S(9, "9.1", 258, "easy", "Find the principal value of tan⁻¹(−√3).", "−π/3."),
 S(9, "9.1", 256, "medium", "Find the principal value of cos⁻¹(−√3/2).", "5π/6."),
 S(9, "9.1", 262, "medium", "Find the principal value of cosec⁻¹(−√2).", "−π/4."),
 S(9, "9.1", 255, "medium", "Find the domain of f(x) = sin⁻¹(5x − 3).", "−1 ≤ 5x − 3 ≤ 1 ⇒ 2/5 ≤ x ≤ 4/5."),
 S(9, "9.1", 256, "medium", "Find the domain of g(x) = cos⁻¹(ln x).", "−1 ≤ ln x ≤ 1 ⇒ 1/e ≤ x ≤ e."),
 S(9, "9.1", 256, "medium", "Find the value of sin(cos⁻¹(3/5)) without using a calculator.", "cos θ = 3/5, θ ∈ [0, π] ⇒ sin θ = 4/5."),
 S(9, "9.1", 258, "medium", "Find the value of tan(sin⁻¹(5/13)).", "sin θ = 5/13, cos θ = 12/13 ⇒ tan θ = 5/12."),
 S(9, "9.2", 269, "medium", "Prove that cos(sin⁻¹ x) = √(1 − x²).", "Let θ = sin⁻¹ x ∈ [−π/2, π/2], so cos θ ≥ 0 and cos θ = √(1 − sin² θ) = √(1 − x²)."),
 S(9, "9.2", 270, "medium", "Show that tan⁻¹(1/2) + tan⁻¹(1/3) = π/4.", "tan⁻¹((1/2 + 1/3)/(1 − 1/6)) = tan⁻¹(1) = π/4."),
 S(9, "9.2", 270, "medium", "Show that 2 tan⁻¹(1/3) = tan⁻¹(3/4).", "2 tan⁻¹ x = tan⁻¹(2x/(1 − x²)) = tan⁻¹((2/3)/(8/9)) = tan⁻¹(3/4)."),
 S(9, "9.2", 269, "medium", "Prove that sin⁻¹ x + cos⁻¹ x = π/2.", "Let sin⁻¹ x = θ; then x = cos(π/2 − θ) with π/2 − θ ∈ [0, π], so cos⁻¹ x = π/2 − θ."),

 # ---- Unit 10
 S(10, "10.1", 274, "easy", "Solve sin x = 1/√2.", "x = π/4 + 2nπ or 3π/4 + 2nπ, n ∈ Z."),
 S(10, "10.1", 274, "easy", "Solve 2 cos x = −1.", "cos x = −½: x = 2π/3 + 2nπ or 4π/3 + 2nπ."),
 S(10, "10.1", 275, "medium", "Solve 3 tan² x = 1.", "tan x = ±1/√3 ⇒ x = nπ ± π/6."),
 S(10, "10.1", 275, "medium", "Solve 2 cos² x − 3 cos x + 1 = 0.", "(2 cos x − 1)(cos x − 1) = 0 ⇒ x = 2nπ ± π/3 or x = 2nπ."),
 S(10, "10.1", 275, "medium", "Solve sin² x − 3 cos² x = 0.", "tan² x = 3 ⇒ x = nπ ± π/3."),
 S(10, "10.1", 276, "medium", "Solve √2 cos x sin x − sin x = 0.", "sin x(√2 cos x − 1) = 0 ⇒ x = nπ or x = 2nπ ± π/4."),
 S(10, "10.1", 276, "medium", "Solve 2 cos x sin x − sin x = 0.", "sin x(2 cos x − 1) = 0 ⇒ x = nπ or x = 2nπ ± π/3."),
 S(10, "10.1", 276, "medium", "Solve cos 2x = cos x.", "2cos² x − cos x − 1 = 0 ⇒ cos x = 1 or −½ ⇒ x = 2nπ or 2nπ ± 2π/3."),
 S(10, "10.1", 277, "medium", "Solve 9 − 3 cosec² x = 5.", "cosec² x = 4/3 ⇒ sin² x = 3/4 ⇒ x = nπ ± π/3."),
 S(10, "10.1", 277, "medium", "Solve sin 2x − √3 cos x = 0.", "cos x(2 sin x − √3) = 0 ⇒ x = (2n + 1)π/2, or x = π/3 + 2nπ, 2π/3 + 2nπ."),
 S(10, "10.3", 282, "medium", "A person 20 m from the foot of a tree sees its top at an angle of elevation of 30°. Find the height of the tree.", "h = 20 tan 30° = 20/√3 ≈ 11.55 m."),
 S(10, "10.3", 283, "medium", "A ladder 10 m long reaches a window 8 m high. Find the angle the ladder makes with the ground.", "sin θ = 8/10 ⇒ θ = sin⁻¹(0.8) ≈ 53.1°."),

 # ---- Unit 11
 S(11, "11.1", 287, "easy", "Give two real-life examples where vector-valued functions are necessary.", "The path of a projectile or a drone (position changes in direction and magnitude with time), and the motion of a planet or satellite in orbit."),
 S(11, "11.1", 287, "easy", "Distinguish between a scalar function and a vector-valued function.", "A scalar function gives a number, e.g. f(t) = t² + 1; a vector-valued function gives a vector, e.g. r(t) = t i + t² j."),
 S(11, "11.1", 287, "easy", "Given x(t) = t² + 1 and y(t) = √t, construct r(t).", "r(t) = (t² + 1) i + √t j."),
 S(11, "11.1", 288, "medium", "Construct a vector function for a particle moving in a circle of radius 3 centred at the origin.", "r(t) = 3 cos t i + 3 sin t j, 0 ≤ t ≤ 2π."),
 S(11, "11.1", 288, "medium", "Write a vector function for a car moving along the parabola y = x².", "r(t) = t i + t² j."),
 S(11, "11.1", 288, "medium", "Create a 3D vector function for a drone flying upward in a spiral (helix).", "r(t) = cos t i + sin t j + t k."),
 S(11, "11.2", 288, "medium", "Find the domain of r(t) = √t i + ln(t − 1) j.", "t ≥ 0 and t > 1 ⇒ domain (1, ∞)."),
 S(11, "11.2", 289, "medium", "Find the domain of r(t) = (1/(t − 2)) i + √(9 − t²) j.", "t ≠ 2 and −3 ≤ t ≤ 3 ⇒ [−3, 2) ∪ (2, 3]."),
 S(11, "11.2", 289, "medium", "Find the domain of r(t) = ln t i + eᵗ j + √(t + 1) k.", "t > 0 and t ≥ −1 ⇒ (0, ∞)."),
 S(11, "11.4", 291, "medium", "Find the first derivative of r(t) = (t² + 1) i + (t³ + t² + 3t) j.", "r′(t) = 2t i + (3t² + 2t + 3) j."),
 S(11, "11.4", 291, "medium", "Find r′(0) if r(t) = t e⁻ᵗ i + cos 3t j + ln(1 + t²) k.", "r′(t) = (1 − t)e⁻ᵗ i − 3 sin 3t j + 2t/(1 + t²) k; r′(0) = i."),
 S(11, "11.4", 291, "medium", "Find r′(t) if r(t) = sin 2t i + e³ᵗ j + t³ k.", "r′(t) = 2 cos 2t i + 3e³ᵗ j + 3t² k."),
 S(11, "11.4", 292, "medium", "Find r″(t) if r(t) = t³ i + cos t j.", "r′ = 3t² i − sin t j; r″ = 6t i − cos t j."),
 S(11, "11.4", 292, "medium", "If r(t) = t i + t² j and s(t) = t² i + t j, find d/dt [r(t) · s(t)].", "r · s = t³ + t³ = 2t³ ⇒ derivative 6t²."),
]

LONG_B = [
 # unit 7 (Q8 b)
 L(7, "7.1.7", 230, "medium", "A particle is projected vertically upward with 100 m/s and at the same instant another is dropped from a height of 200 m directly above it. Find the height of the point where they meet.", "Relative speed 100 m/s, separation 200 m ⇒ meet after 2 s. Height = 100(2) − ½(9.8)(4) = 200 − 19.6 = 180.4 m."),
 L(7, "7.1.7", 230, "medium", "A ball is thrown vertically upward with 20 m/s. Find the maximum height, the total time of flight and the velocity after 3 s.", "h = 400/19.6 ≈ 20.4 m; T = 2u/g ≈ 4.08 s; v(3) = 20 − 29.4 = −9.4 m/s (9.4 m/s downward)."),
 L(7, "7.1.6", 227, "medium", "A particle starting from rest moves with uniform acceleration. It covers 25 m in the 5th second. Find the acceleration and the distance covered in 10 s.", "Distance in nth second = a(2n − 1)/2 ⇒ 25 = 9a/2 ⇒ a = 50/9 m/s². s(10) = ½(50/9)(100) ≈ 277.8 m."),
 L(7, "7.1.6", 227, "medium", "A cyclist moving at 10 m/s accelerates uniformly at 2 m/s² for 8 s, then moves with constant velocity for 10 s. Find the total distance covered.", "v after 8 s = 26 m/s; s₁ = 10(8) + ½(2)(64) = 144 m; s₂ = 26(10) = 260 m; total 404 m."),
 L(7, "7.1", 219, "medium", "The position of a particle is x(t) = t³ − 6t² + 9t + 2 (metres, seconds). Find the velocity and acceleration functions, the times when it is at rest and the total distance covered in the first 4 s.", "v = 3t² − 12t + 9, a = 6t − 12. At rest at t = 1, 3. x(0) = 2, x(1) = 6, x(3) = 2, x(4) = 6. Distance = 4 + 4 + 4 = 12 m."),
 L(7, "7.1.6", 228, "medium", "The motion of a robotic arm along a straight track has acceleration a(t) = 6t − 4 m/s². At t = 0, v = 2 m/s and x = 1 m. Find v(t) and x(t), and the position at t = 2 s.", "v = 3t² − 4t + 2; x = t³ − 2t² + 2t + 1; x(2) = 8 − 8 + 4 + 1 = 5 m."),
 # unit 8 (Q9 b)
 L(8, "8.3", 241, "medium", "Find the real root of eˣ = 4x near x = 2, accurate to 3 decimal places, using the Newton–Raphson method.", "f = eˣ − 4x, f′ = eˣ − 4. x₁ ≈ 2.1803, x₂ ≈ 2.1540, x₃ ≈ 2.1533, x₄ ≈ 2.1533. Root ≈ 2.153."),
 L(8, "8.3", 237, "medium", "Find the real root of x³ − 3x − 10 = 0 in [2, 3] by the Newton–Raphson method correct to three decimal places (x₀ = 2.5).", "x₁ = 2.5 − (−1.875)/15.75 ≈ 2.6190, x₂ ≈ 2.6129, x₃ ≈ 2.6129. Root ≈ 2.613."),
 L(8, "8.3", 238, "medium", "Use the bisection method to find the root of x³ − x − 1 = 0 in [1, 2] after five iterations.", "Midpoints: 1.5 (+), 1.25 (−), 1.375 (+), 1.3125 (−), 1.34375 (+). Root lies in [1.3125, 1.34375]; approximation ≈ 1.328 (true root 1.3247)."),
 L(8, "8.3", 240, "medium", "Use the Regula-Falsi method to find the root of x³ − 2x − 5 = 0 in [2, 3] (three iterations).", "f(2) = −1, f(3) = 16. c₁ = (2·16 − 3·(−1))/17 = 35/17 ≈ 2.0588 (f < 0); c₂ ≈ 2.0813; c₃ ≈ 2.0896. The root (≈ 2.0946) is being approached from the left."),
 L(8, "8.4", 245, "medium", "Use the trapezoidal rule with n = 4 to approximate ∫₀¹ eˣ dx and find the error compared with the exact value.", "h = 0.25: 0.125[1 + 2.7183 + 2(1.2840 + 1.6487 + 2.1170)] ≈ 1.7272. Exact e − 1 ≈ 1.7183; error ≈ 0.0089."),
 L(8, "8.3", 242, "hard", "Find the real root of x³ − x − 4 = 0 by the Newton–Raphson method correct to four decimal places, starting from x₀ = 2.", "f′ = 3x² − 1. x₁ = 2 − 2/11 ≈ 1.8182, x₂ ≈ 1.7966, x₃ ≈ 1.7963, x₄ ≈ 1.7963. Root ≈ 1.7963."),
 # unit 9, 10 (Q5 b)
 L(9, "9.2", 270, "medium", "Prove that sin⁻¹(12/13) − sin⁻¹(3/5) = sin⁻¹(33/65).", "Let A = sin⁻¹(12/13), B = sin⁻¹(3/5): cos A = 5/13, cos B = 4/5. sin(A − B) = (12/13)(4/5) − (5/13)(3/5) = 33/65, and A − B lies in [−π/2, π/2]."),
 L(9, "9.2", 271, "medium", "Prove that tan⁻¹(1/4) + tan⁻¹(2/9) = ½ cos⁻¹(3/5).", "LHS = tan⁻¹((1/4 + 2/9)/(1 − 1/18)) = tan⁻¹((17/36)/(34/36)) = tan⁻¹(1/2). If θ = tan⁻¹(1/2), cos 2θ = (1 − 1/4)/(1 + 1/4) = 3/5, so θ = ½ cos⁻¹(3/5)."),
 L(9, "9.2", 271, "medium", "Prove that sin⁻¹(4/5) + sin⁻¹(5/13) = sin⁻¹(63/65).", "cos values 3/5 and 12/13: sin(A + B) = (4/5)(12/13) + (3/5)(5/13) = 63/65; A + B < π/2 since both are acute and cos(A + B) = 36/65 − 20/65 > 0."),
 L(9, "9.2", 271, "medium", "Prove that tan⁻¹(1/2) + tan⁻¹(1/5) + tan⁻¹(1/8) = π/4.", "tan⁻¹(1/2) + tan⁻¹(1/5) = tan⁻¹((7/10)/(9/10)) = tan⁻¹(7/9). Then tan⁻¹(7/9) + tan⁻¹(1/8) = tan⁻¹((65/72)/(65/72)) = tan⁻¹ 1 = π/4."),
 L(10, "10.1", 276, "medium", "Solve 3 cot² x + 3 cosec² x = 5 and write all the solutions in [0, 2π].", "3cot² x + 3(1 + cot² x) = 5 ⇒ cot² x = 1/3 ⇒ x = nπ ± π/3. In [0, 2π]: π/3, 2π/3, 4π/3, 5π/3."),
 L(10, "10.1", 277, "medium", "Solve 2 sin² x + 3 sin x − 2 = 0 and list the solutions in [0, 2π].", "(2 sin x − 1)(sin x + 2) = 0; sin x = −2 impossible, sin x = ½ ⇒ x = π/6 + 2nπ, 5π/6 + 2nπ. In [0, 2π]: π/6, 5π/6."),
 L(10, "10.1", 277, "hard", "Find the general solution of sin 3x = cos 2x.", "Write sin 3x = cos(π/2 − 3x). Then cos 2x = cos(π/2 − 3x) ⇒ 2x = 2nπ ± (π/2 − 3x). With +: 5x = 2nπ + π/2 ⇒ x = (4n + 1)π/10. With −: −x = 2nπ − π/2 ⇒ x = π/2 − 2nπ, i.e. x = π/2 + 2mπ."),
 L(10, "10.3", 283, "medium", "From the top of a 50 m tower, the angles of depression of two cars on the same side of the tower are 30° and 60°. Find the distance between the cars.", "Distances from the foot: 50 cot 60° = 50/√3 ≈ 28.87 m and 50 cot 30° = 50√3 ≈ 86.60 m; separation ≈ 57.74 m (= 100/√3)."),
]

LONG_A = [
 # crossovers so chapter tests of these units can pair (a) with (b)
 L(7, "7.1.6", 227, "medium", "A train starts from rest and accelerates uniformly at 0.5 m/s² for 40 s, then moves uniformly for 2 minutes and finally comes to rest with uniform retardation in 20 s. Find the total distance.", "v = 20 m/s. s₁ = ½(0.5)(1600) = 400 m; s₂ = 20(120) = 2400 m; s₃ = (20/2)(20) = 200 m. Total 3000 m."),
 L(8, "8.1", 233, "medium", "Show that 3x + sin x − eˣ = 0 has a root in [0, 1] and find it correct to two decimal places by the bisection method.", "f(0) = −1, f(1) ≈ 1.123. Midpoints 0.5 (+0.33), 0.25 (−0.28), 0.375 (+0.03), 0.3125 (−0.12), 0.34375 (−0.04), 0.359 (−0.005), 0.367 (+0.01) ⇒ root ≈ 0.36."),
 L(9, "9.1", 256, "medium", "Find the domains of (i) sin⁻¹(5x − 3) (ii) cos⁻¹(ln x) (iii) sec⁻¹(x + 2), and the principal value of sec⁻¹(2).", "(i) [2/5, 4/5] (ii) [1/e, e] (iii) |x + 2| ≥ 1 ⇒ x ≤ −3 or x ≥ −1. sec⁻¹ 2 = π/3."),
 L(10, "10.1", 277, "medium", "Solve sin x + sin 3x = 0 and list the solutions in [0, 2π].", "2 sin 2x cos x = 0 ⇒ sin 2x = 0 or cos x = 0 ⇒ x = nπ/2. In [0, 2π]: 0, π/2, π, 3π/2, 2π."),
 L(11, "11.4", 291, "medium", "For r(t) = (t² + 1) i + eᵗ j + sin 2t k, find r′(t), r″(t) and r′(0).", "r′ = 2t i + eᵗ j + 2 cos 2t k; r″ = 2 i + eᵗ j − 4 sin 2t k; r′(0) = j + 2k."),
 L(11, "11.2", 289, "medium", "Find the domain and the vector derivative of r(t) = √(t − 1) i + ln(4 − t) j + t² k.", "Domain: t ≥ 1 and t < 4 ⇒ [1, 4). r′(t) = 1/(2√(t − 1)) i − 1/(4 − t) j + 2t k (for 1 < t < 4)."),
 L(7, "7.1.7", 230, "hard", "A rock is dropped from a cliff; one second later another rock is dropped from the same point. Find the separation between them 3 s after the first rock was dropped.", "Distances 4.9(3)² = 44.1 m and 4.9(2)² = 19.6 m; separation 24.5 m."),
 L(8, "8.4", 246, "medium", "Use the trapezoidal rule with n = 4 to approximate ∫₀¹ dx/(1 + x²) and hence estimate π.", "h = 0.25: 0.125[1 + 0.5 + 2(0.9412 + 0.8 + 0.64)] ≈ 0.7828. Since the integral is π/4, π ≈ 3.131."),
 L(9, "9.2", 272, "medium", "Without using a calculator, find cos(sin⁻¹(3/5) + cos⁻¹(12/13)).", "A = sin⁻¹(3/5): cos A = 4/5. B = cos⁻¹(12/13): sin B = 5/13. cos(A + B) = (4/5)(12/13) − (3/5)(5/13) = 33/65."),
 L(10, "10.1", 277, "medium", "Solve sin x + cos x = 1.", "√2 sin(x + π/4) = 1 ⇒ x + π/4 = π/4 + 2nπ or 3π/4 + 2nπ ⇒ x = 2nπ or π/2 + 2nπ."),
]
LONG_B += [
 L(11, "11.4", 292, "medium", "Find r′(t) and r″(t) for r(t) = eᵗ cos t i + eᵗ sin t j + 2t k, and evaluate r′(0).", "r′ = eᵗ(cos t − sin t) i + eᵗ(sin t + cos t) j + 2k; r″ = −2eᵗ sin t i + 2eᵗ cos t j; r′(0) = i + j + 2k."),
 L(11, "11.4", 292, "medium", "If r(t) = t i + t² j + t³ k and s(t) = i + t j, find d/dt [r · s] and d/dt [r × s].", "r · s = t + t³ ⇒ derivative 1 + 3t². r × s = (−t⁴) i + t³ j + (t² − t²) k = −t⁴ i + t³ j; derivative −4t³ i + 3t² j."),
]
