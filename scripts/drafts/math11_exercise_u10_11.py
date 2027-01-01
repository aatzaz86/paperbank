# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, units 10-11 (Exercises 10.1-10.4, 11.1-11.3).
See math11_exercise_helpers.py. ALP 2026-27 removes Ex 10.3 Q2(viii), (ix), (x), (xii) and Q5, Ex 10.4 Q6-Q10 and all of
Ex 11.2 (graphs); those items are rem (automatic, from the exclusions / topics files).
Misprint fixed: Ex 10.4 Q4(i) prints cos 15° + cos 105° + cos 195° + cos 160° + cos 285° = 0, which is false as printed
(the sum is −cos 20° ≈ −0.94); the four angles 15°, 105°, 195°, 285° are 90° apart and their cosines add to 0, so the
stray "cos 160°" is dropped. Ex 10.1 Q6(ii) keeps the book's "csc" (= cosec).
Readings stated in the answers: Ex 10.3 Q1 (the condition 0 < α < π/2 taken for both parts), Ex 10.3 Q2(v) and Q3
(true where the signs allow: the square roots are positive), Ex 11.3 Q5 and Q7 (rider at the lowest point at t = 0).
Ex 10.2 Q9's closing question (quadrants of α + β and α − β) is put with parts (iii) and (vi).
Sections: Ex 10.1 -> 10.2 (allied angles); Ex 10.2 -> 10.3; Ex 10.3 by content: double angle -> 10.4, half angle
-> 10.5, triple angle (Q2(viii)-(x), (xii), Q5) -> 10.6; Ex 10.4 -> 10.7, except Q6 (sin 3θ) -> 10.6.
Ex 11.1 Q1 -> 11.2, Q2 -> 11.3; Ex 11.2 -> 11.4 (graphs); Ex 11.3 -> 11.5.
Duplicates (D): Ex 10.1 Q3(iv), Q4(iii) (bank says "Simplify", same expression, value −1); Ex 10.2 Q1(ii), Q2(ii);
Ex 10.3 Q2(ii) (bank writes θ for α); Ex 10.4 Q1(i), Q4(v), Q5(i). Not marked: Ex 10.2 Q4 (the book adds
"= cos²β − sin²α"), Ex 10.2 Q11 (bank uses 11° / 56°), Ex 10.3 Q1(i) (book also asks tan 2α).
Book answer key (p. 304-307) checked; it agrees except: Ex 11.3 Q3 key 36.78 m, worked 36.66 m (100 cot 17° − 100 cot 19°);
Q4 key 30.92 m, worked 30.85 m; Q6(d) key 0.05 s, worked 0.058 s; Q7 key 37.87 s and 82.13 s, worked 37.86 s and
82.14 s (rounding). Every answer was worked and checked with sympy."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_N = "Without using the tables, find the value of "
_E = "Express as a trigonometric function of an angle of positive degree measure of less than 45°: "
_T = "If α, β, γ are the angles of a triangle ABC, then prove that "
_Q9 = "If sin α = −8/17 and cos β = −4/5, where 3π/2 < α < 2π and π < β < 3π/2, find "
_Q9A = ("sin α < 0 in quadrant IV ⇒ cos α = 15/17; cos β < 0 in quadrant III ⇒ sin β = −3/5. ")
_P = "Express the following in the form r sin(θ + φ) or r sin(θ − φ), where the terminal sides of the angles of measures θ and φ are in the first quadrant: "
_F = "Find the values of sin 2α, cos 2α and tan 2α, when "
_PI = "Prove the identity: "
_S5 = "Find the values of sin θ and cos θ without using table or calculator, when θ is "
_PS = "Express the following product as a sum or difference: "
_SP = "Express the following sum or difference as a product: "
_EO = "Determine whether the following function is even, odd or neither odd nor even: "
_PER = "Find the period of the following function: "
_G = "Draw the graph of the following function for the interval mentioned against it: "
_MM = "Find the maximum and minimum values of the following function: "
_TT = "The temperature T in degrees Celsius of a certain city varies throughout the day according to the equation T(t) = (13/2) sin(πt/6 − π/9) + 15, where t is the time in hours, with t = 0 corresponding to midnight. "
_FW = "A giant Ferris wheel has a diameter of 60 feet. The lowest point of the wheel is located 6 feet above the ground. The wheel completes one full revolution every 80 seconds. "
_SW = "A child is playing on a swing in a playground. The height h(t) of the swing seat above the ground (in metres) at time t (in seconds) is modeled by the function h(t) = 1.5 + 1.2 sin(3πt). "
_LT = "Suppose the temperature T in degrees Fahrenheit of Lahore city in a month of December throughout the day can be modeled by the equation T = 64 + 8 sin(π/12 (t − 8)), where t is the time in hours. The temperature oscillates 8 degrees above and below an average temperature of 64 degrees. "
_PO = "Suppose the population of a coastal city follows a sinusoidal pattern due to seasonal migration. The population of the city over the course of a year can be modeled by the equation P(t) = 70000 + 10000 cos(πt/6 − π/2), where P(t) is the population at time t (t is the time in months, with t = 0 corresponding to January 1st). "

ITEMS = [
 # ---- Unit 10: Trigonometric Identities
 # Exercise 10.1 (p. 185)
 S(10, "10.1", 1, "i", 185, "10.2", _N + "cos(−1230°).", "cos(−1230°) = cos 1230° = cos(3 × 360° + 150°) = cos 150° = −cos 30° = −√3/2."),
 S(10, "10.1", 1, "ii", 185, "10.2", _N + "tan(−1035°).", "tan(−1035°) = tan(−1035° + 3 × 360°) = tan 45° = 1."),
 S(10, "10.1", 1, "iii", 185, "10.2", _N + "sec(1140°).", "sec 1140° = sec(3 × 360° + 60°) = sec 60° = 2."),
 S(10, "10.1", 1, "iv", 185, "10.2", _N + "cosec(−690°).", "cosec(−690°) = cosec(−690° + 2 × 360°) = cosec 30° = 2."),
 S(10, "10.1", 1, "v", 185, "10.2", _N + "cot(1320°).", "cot 1320° = cot(3 × 360° + 240°) = cot 240° = cot(180° + 60°) = cot 60° = 1/√3."),
 S(10, "10.1", 1, "vi", 185, "10.2", _N + "cos(−240°).", "cos(−240°) = cos 240° = cos(180° + 60°) = −cos 60° = −1/2."),
 S(10, "10.1", 2, "i", 185, "10.2", _E + "cos 168°.", "cos 168° = cos(180° − 12°) = −cos 12°."),
 S(10, "10.1", 2, "ii", 185, "10.2", _E + "sin 192°.", "sin 192° = sin(180° + 12°) = −sin 12°."),
 S(10, "10.1", 2, "iii", 185, "10.2", _E + "cos 333°.", "cos 333° = cos(360° − 27°) = cos 27°."),
 S(10, "10.1", 2, "iv", 185, "10.2", _E + "tan 213°.", "tan 213° = tan(180° + 33°) = tan 33°."),
 S(10, "10.1", 2, "v", 185, "10.2", _E + "cos(−435°).", "cos(−435°) = cos 435° = cos(360° + 75°) = cos 75° = cos(90° − 15°) = sin 15°."),
 S(10, "10.1", 2, "vi", 185, "10.2", _E + "sin 219°.", "sin 219° = sin(180° + 39°) = −sin 39°."),
 S(10, "10.1", 2, "vii", 185, "10.2", _E + "tan(−597°).", "tan(−597°) = −tan 597° = −tan(3 × 180° + 57°) = −tan 57° = −tan(90° − 33°) = −cot 33°."),
 S(10, "10.1", 2, "viii", 185, "10.2", _E + "cos(−111°).", "cos(−111°) = cos 111° = cos(90° + 21°) = −sin 21°."),
 S(10, "10.1", 2, "ix", 185, "10.2", _E + "sin(−390°).", "sin(−390°) = −sin 390° = −sin(360° + 30°) = −sin 30°."),
 S(10, "10.1", 3, "i", 185, "10.2", "Prove that sin(180° + α) sin(90° − α) = −sin α cos α.", "sin(180° + α) = −sin α and sin(90° − α) = cos α, so the product = −sin α cos α."),
 S(10, "10.1", 3, "ii", 185, "10.2", "Prove that sin 810° sin 630° + cos 135° sin 225° = −1/2.", "sin 810° = sin 90° = 1, sin 630° = sin 270° = −1, cos 135° = −1/√2, sin 225° = −1/√2. LHS = (1)(−1) + (1/2) = −1/2."),
 S(10, "10.1", 3, "iii", 185, "10.2", "Prove that tan 150° cot 330° − 2 sec 135° cosec 225° = −3.", "tan 150° = −1/√3, cot 330° = −√3, sec 135° = −√2, cosec 225° = −√2. LHS = (−1/√3)(−√3) − 2(−√2)(−√2) = 1 − 4 = −3."),
 D(10, "10.1", 3, "iv", "10.2", "Prove that sin 210° + cos 240° + tan 225° + cot 225° = 1."),
 L(10, "10.1", 4, "i", 185, "10.2", "Prove that tan(180° + α) cot(90° − α) / (sin(360° − α) cos(270° + α)) = −sec²α.",
   "tan(180° + α) = tan α, cot(90° − α) = tan α, sin(360° − α) = −sin α, cos(270° + α) = sin α. "
   "LHS = tan²α/(−sin²α) = −(sin²α/cos²α)(1/sin²α) = −1/cos²α = −sec²α.", kind="descriptive"),
 L(10, "10.1", 4, "ii", 185, "10.2", "Prove that sin²(π + θ) tan(3π/2 + θ) / (cot²(3π/2 − θ) cos²(π − θ) cosec(2π − θ)) = cos θ.",
   "sin²(π + θ) = sin²θ; tan(3π/2 + θ) = −cot θ; cot²(3π/2 − θ) = tan²θ; cos²(π − θ) = cos²θ; cosec(2π − θ) = −cosec θ. "
   "LHS = sin²θ(−cot θ)/(tan²θ cos²θ (−cosec θ)) = sin²θ cot θ/(sin²θ cosec θ) = cot θ sin θ = cos θ.", kind="descriptive"),
 D(10, "10.1", 4, "iii", "10.2", "Simplify cos(90° + θ) sec(−θ) tan(180° − θ) / (sec(360° − θ) sin(180° + θ) cot(90° − θ))."),
 L(10, "10.1", 5, "", 185, "10.2", "Show that sec(3π/2 − θ) sec(5π/2 − θ) − tan(3π/2 − θ) tan(5π/2 + θ) = −1.",
   "cos(3π/2 − θ) = −sin θ ⇒ sec(3π/2 − θ) = −cosec θ; sec(5π/2 − θ) = sec(π/2 − θ) = cosec θ; tan(3π/2 − θ) = cot θ; "
   "tan(5π/2 + θ) = tan(π/2 + θ) = −cot θ. LHS = −cosec²θ + cot²θ = −(1 + cot²θ) + cot²θ = −1.", kind="descriptive"),
 S(10, "10.1", 6, "i", 185, "10.2", _T + "sin(α + β) = sin γ.", "α + β + γ = 180° ⇒ α + β = 180° − γ, so sin(α + β) = sin(180° − γ) = sin γ."),
 S(10, "10.1", 6, "ii", 185, "10.2", _T + "sec((α + β)/2) = csc(γ/2).", "(α + β)/2 = 90° − γ/2, so sec((α + β)/2) = sec(90° − γ/2) = csc(γ/2)."),
 S(10, "10.1", 6, "iii", 185, "10.2", _T + "cosec α = 1/sin(β + γ).", "β + γ = 180° − α ⇒ sin(β + γ) = sin α, so 1/sin(β + γ) = 1/sin α = cosec α."),
 S(10, "10.1", 6, "iv", 185, "10.2", _T + "tan(α + β) + tan γ = 0.", "tan(α + β) = tan(180° − γ) = −tan γ, so tan(α + β) + tan γ = 0."),

 # Exercise 10.2 (pp. 189-191)
 S(10, "10.2", 1, "i", 189, "10.3", "Without using table find the value of sin 15°.", "sin(45° − 30°) = sin 45° cos 30° − cos 45° sin 30° = (1/√2)(√3/2) − (1/√2)(1/2) = (√3 − 1)/(2√2)."),
 D(10, "10.2", 1, "ii", "10.3", "Find the value of cos 15° without using tables."),
 S(10, "10.2", 1, "iii", 189, "10.3", "Without using table find the value of tan 15°.", "tan(45° − 30°) = (1 − 1/√3)/(1 + 1/√3) = (√3 − 1)/(√3 + 1) = (√3 − 1)²/2 = 2 − √3."),
 S(10, "10.2", 1, "iv", 189, "10.3", "Without using table find the value of sin 105°.", "sin(60° + 45°) = (√3/2)(1/√2) + (1/2)(1/√2) = (√3 + 1)/(2√2)."),
 S(10, "10.2", 1, "v", 189, "10.3", "Without using table find the value of cos 105°.", "cos(60° + 45°) = (1/2)(1/√2) − (√3/2)(1/√2) = (1 − √3)/(2√2)."),
 S(10, "10.2", 1, "vi", 189, "10.3", "Without using table find the value of tan 105°.", "tan(60° + 45°) = (√3 + 1)/(1 − √3) = (√3 + 1)²/(1 − 3) = −(4 + 2√3)/2 = −2 − √3."),
 S(10, "10.2", 2, "i", 189, "10.3", "Prove that sin(45° + α) = (1/√2)(sin α + cos α).", "sin(45° + α) = sin 45° cos α + cos 45° sin α = (1/√2)(cos α + sin α)."),
 D(10, "10.2", 2, "ii", "10.3", "Prove that cos(α + 45°) = (1/√2)(cos α − sin α)."),
 S(10, "10.2", 3, "i", 189, "10.3", "Prove that tan(45° + A) tan(45° − A) = 1.", "tan(45° + A) tan(45° − A) = [(1 + tan A)/(1 − tan A)] × [(1 − tan A)/(1 + tan A)] = 1."),
 S(10, "10.2", 3, "ii", 189, "10.3", "Prove that tan(π/4 − θ) + tan(3π/4 + θ) = 0.", "3π/4 + θ = π − (π/4 − θ), so tan(3π/4 + θ) = −tan(π/4 − θ); the sum is 0."),
 S(10, "10.2", 3, "iii", 189, "10.3", "Prove that sin(θ + π/6) + cos(θ + π/3) = cos θ.", "LHS = (√3/2) sin θ + (1/2) cos θ + (1/2) cos θ − (√3/2) sin θ = cos θ."),
 S(10, "10.2", 3, "iv", 189, "10.3", "Prove that (sin θ − cos θ tan(θ/2))/(cos θ + sin θ tan(θ/2)) = tan(θ/2).",
   "Multiply numerator and denominator by cos(θ/2): [sin θ cos(θ/2) − cos θ sin(θ/2)]/[cos θ cos(θ/2) + sin θ sin(θ/2)] = sin(θ − θ/2)/cos(θ − θ/2) = tan(θ/2)."),
 S(10, "10.2", 3, "v", 189, "10.3", "Prove that (1 − tan θ tan φ)/(1 + tan θ tan φ) = cos(θ + φ)/cos(θ − φ).",
   "Multiply numerator and denominator by cos θ cos φ: (cos θ cos φ − sin θ sin φ)/(cos θ cos φ + sin θ sin φ) = cos(θ + φ)/cos(θ − φ)."),
 S(10, "10.2", 4, "", 190, "10.3", "Show that cos(α + β) cos(α − β) = cos²α − sin²β = cos²β − sin²α.",
   "cos(α + β) cos(α − β) = cos²α cos²β − sin²α sin²β = cos²α(1 − sin²β) − (1 − cos²α) sin²β = cos²α − sin²β. "
   "Also = (1 − sin²α) cos²β − sin²α(1 − cos²β) = cos²β − sin²α."),
 S(10, "10.2", 5, "", 190, "10.3", "Show that (sin(α + β) + sin(α − β))/(cos(α + β) + cos(α − β)) = tan α.", "Numerator = 2 sin α cos β, denominator = 2 cos α cos β, so the ratio = tan α."),
 S(10, "10.2", 6, "i", 190, "10.3", "Show that sin²(α + β/2) − sin²(α − β/2) = sin 2α · sin β.",
   "sin²A − sin²B = sin(A + B) sin(A − B) with A = α + β/2, B = α − β/2: = sin 2α sin β."),
 L(10, "10.2", 6, "ii", 190, "10.3", "Show that sin²α + sin²β + cos²(α + β) + 2 sin α · sin β · cos(α + β) = 1.",
   "cos²(α + β) + 2 sin α sin β cos(α + β) = cos(α + β)[cos(α + β) + 2 sin α sin β] = cos(α + β) cos(α − β) = cos²α − sin²β. "
   "So LHS = sin²α + sin²β + cos²α − sin²β = sin²α + cos²α = 1.", kind="descriptive"),
 S(10, "10.2", 7, "i", 190, "10.3", "Show that cos(α − β) = (1 + tan α tan β)/(sec α sec β).", "RHS = (1 + tan α tan β) cos α cos β = cos α cos β + sin α sin β = cos(α − β)."),
 S(10, "10.2", 7, "ii", 190, "10.3", "Show that sin(α + β) = (1 + cot α tan β)/(cosec α sec β).", "RHS = (1 + cos α sin β/(sin α cos β)) sin α cos β = sin α cos β + cos α sin β = sin(α + β)."),
 S(10, "10.2", 7, "iii", 190, "10.3", "Show that cot(α − β) = (cot α cot β + 1)/(cot β − cot α).",
   "cot(α − β) = (cos α cos β + sin α sin β)/(sin α cos β − cos α sin β); divide top and bottom by sin α sin β: (cot α cot β + 1)/(cot β − cot α)."),
 S(10, "10.2", 7, "iv", 190, "10.3", "Show that (tan α + tan β)/(tan α − tan β) = sin(α + β)/sin(α − β).",
   "Multiply top and bottom by cos α cos β: (sin α cos β + cos α sin β)/(sin α cos β − cos α sin β) = sin(α + β)/sin(α − β)."),
 S(10, "10.2", 7, "v", 190, "10.3", "Show that cot(α + β) = (cot α cot β − 1)/(cot α + cot β).",
   "cot(α + β) = (cos α cos β − sin α sin β)/(sin α cos β + cos α sin β); divide by sin α sin β: (cot α cot β − 1)/(cot β + cot α)."),
 S(10, "10.2", 8, "", 190, "10.3", "If sin α = 24/25 and cos β = 20/29, where 0 < α < π/2 and 0 < β < π/2, show that sin(α − β) = 333/725.",
   "cos α = 7/25, sin β = 21/29. sin(α − β) = (24/25)(20/29) − (7/25)(21/29) = (480 − 147)/725 = 333/725."),
 S(10, "10.2", 9, "i", 190, "10.3", _Q9 + "sin(α + β).", _Q9A + "sin(α + β) = (−8/17)(−4/5) + (15/17)(−3/5) = (32 − 45)/85 = −13/85."),
 S(10, "10.2", 9, "ii", 190, "10.3", _Q9 + "cos(α + β).", _Q9A + "cos(α + β) = (15/17)(−4/5) − (−8/17)(−3/5) = (−60 − 24)/85 = −84/85."),
 S(10, "10.2", 9, "iii", 190, "10.3", _Q9 + "tan(α + β). In which quadrant does the terminal side of the angle of measure (α + β) lie?",
   _Q9A + "sin(α + β) = −13/85, cos(α + β) = −84/85, so tan(α + β) = 13/84; both sin and cos negative ⇒ α + β is in quadrant III."),
 S(10, "10.2", 9, "iv", 190, "10.3", _Q9 + "sin(α − β).", _Q9A + "sin(α − β) = (−8/17)(−4/5) − (15/17)(−3/5) = (32 + 45)/85 = 77/85."),
 S(10, "10.2", 9, "v", 190, "10.3", _Q9 + "cos(α − β).", _Q9A + "cos(α − β) = (15/17)(−4/5) + (−8/17)(−3/5) = (−60 + 24)/85 = −36/85."),
 S(10, "10.2", 9, "vi", 190, "10.3", _Q9 + "tan(α − β). In which quadrant does the terminal side of the angle of measure (α − β) lie?",
   _Q9A + "sin(α − β) = 77/85, cos(α − β) = −36/85, so tan(α − β) = −77/36; sin positive, cos negative ⇒ α − β is in quadrant II."),
 L(10, "10.2", 10, "i", 190, "10.3", "Find sin(α + β) and cos(α + β), given that tan α = 3/4, cos β = 5/13 and neither the terminal side of the angle of measure α nor that of β is in the quadrant I.",
   "tan α > 0, not in I ⇒ α in III: sin α = −3/5, cos α = −4/5. cos β > 0, not in I ⇒ β in IV: sin β = −12/13. "
   "sin(α + β) = (−3/5)(5/13) + (−4/5)(−12/13) = (−15 + 48)/65 = 33/65; cos(α + β) = (−4/5)(5/13) − (−3/5)(−12/13) = (−20 − 36)/65 = −56/65."),
 L(10, "10.2", 10, "ii", 190, "10.3", "Find sin(α + β) and cos(α + β), given that tan α = −15/8 and sin β = −7/25 and neither the terminal side of the angle of measure α nor that of β is in the quadrant IV.",
   "tan α < 0, not in IV ⇒ α in II: sin α = 15/17, cos α = −8/17. sin β < 0, not in IV ⇒ β in III: cos β = −24/25. "
   "sin(α + β) = (15/17)(−24/25) + (−8/17)(−7/25) = (−360 + 56)/425 = −304/425; cos(α + β) = (−8/17)(−24/25) − (15/17)(−7/25) = (192 + 105)/425 = 297/425."),
 S(10, "10.2", 11, "", 190, "10.3", "Prove that (cos 19° + sin 19°)/(cos 19° − sin 19°) = tan 64°.",
   "Divide by cos 19°: (1 + tan 19°)/(1 − tan 19°) = (tan 45° + tan 19°)/(1 − tan 45° tan 19°) = tan(45° + 19°) = tan 64°."),
 S(10, "10.2", 12, "", 190, "10.3", "Prove that cos(60° + θ) cos(60° − θ) + sin(60° + θ) sin(60° − θ) = cos 2θ.",
   "cos A cos B + sin A sin B = cos(A − B) with A = 60° + θ, B = 60° − θ: = cos 2θ."),
 L(10, "10.2", 13, "", 191, "10.3", "If α, β, γ are the angles of a triangle ABC, show that cot(α/2) + cot(β/2) + cot(γ/2) = cot(α/2) cot(β/2) cot(γ/2).",
   "α/2 + β/2 = 90° − γ/2, so tan(α/2 + β/2) = cot(γ/2). In cot form: cot(α/2 + β/2) = (cot(α/2) cot(β/2) − 1)/(cot(α/2) + cot(β/2)) = tan(γ/2) = 1/cot(γ/2). "
   "Cross-multiply: cot(α/2) cot(β/2) cot(γ/2) − cot(γ/2) = cot(α/2) + cot(β/2) ⇒ cot(α/2) + cot(β/2) + cot(γ/2) = cot(α/2) cot(β/2) cot(γ/2).", kind="descriptive"),
 L(10, "10.2", 14, "", 191, "10.3", "If α + β + γ = 180°, show that cot α cot β + cot β cot γ + cot γ cot α = 1.",
   "α + β = 180° − γ ⇒ cot(α + β) = −cot γ. cot(α + β) = (cot α cot β − 1)/(cot α + cot β) = −cot γ ⇒ cot α cot β − 1 = −cot γ cot α − cot β cot γ "
   "⇒ cot α cot β + cot β cot γ + cot γ cot α = 1.", kind="descriptive"),
 S(10, "10.2", 15, "i", 191, "10.3", _P + "24 sin θ + 7 cos θ.", "r cos φ = 24, r sin φ = 7 ⇒ r = √(576 + 49) = 25, tan φ = 7/24. So 24 sin θ + 7 cos θ = 25 sin(θ + φ), φ = tan⁻¹(7/24)."),
 S(10, "10.2", 15, "ii", 191, "10.3", _P + "12 sin θ − 5 cos θ.", "r cos φ = 12, r sin φ = 5 ⇒ r = 13, tan φ = 5/12. So 12 sin θ − 5 cos θ = 13 sin(θ − φ)."),
 S(10, "10.2", 15, "iii", 191, "10.3", _P + "sin θ − cos θ.", "r cos φ = 1, r sin φ = 1 ⇒ r = √2, tan φ = 1 (φ = 45°). So sin θ − cos θ = √2 sin(θ − 45°)."),
 S(10, "10.2", 15, "iv", 191, "10.3", _P + "8 sin θ − 6 cos θ.", "r cos φ = 8, r sin φ = 6 ⇒ r = 10, tan φ = 3/4. So 8 sin θ − 6 cos θ = 10 sin(θ − φ)."),
 S(10, "10.2", 15, "v", 191, "10.3", _P + "(1/2) sin θ + (√3/2) cos θ.", "r cos φ = 1/2, r sin φ = √3/2 ⇒ r = 1, tan φ = √3 (φ = 60°). So the expression = sin(θ + 60°)."),
 S(10, "10.2", 15, "vi", 191, "10.3", _P + "13 sin θ − 84 cos θ.", "r cos φ = 13, r sin φ = 84 ⇒ r = √(169 + 7056) = 85, tan φ = 84/13. So 13 sin θ − 84 cos θ = 85 sin(θ − φ)."),

 # Exercise 10.3 (pp. 194-195)
 S(10, "10.3", 1, "i", 194, "10.4", _F + "sin α = 3/5, where 0 < α < π/2.",
   "cos α = 4/5, tan α = 3/4. sin 2α = 2(3/5)(4/5) = 24/25; cos 2α = 1 − 2(9/25) = 7/25; tan 2α = 24/7."),
 S(10, "10.3", 1, "ii", 194, "10.4", _F + "cos α = 4/5, where 0 < α < π/2.",
   "sin α = 3/5. sin 2α = 2(3/5)(4/5) = 24/25; cos 2α = 2(16/25) − 1 = 7/25; tan 2α = 24/7."),
 S(10, "10.3", 2, "i", 194, "10.4", _PI + "cot α − tan α = 2 cot 2α.", "cot α − tan α = (cos²α − sin²α)/(sin α cos α) = cos 2α/((1/2) sin 2α) = 2 cot 2α."),
 D(10, "10.3", 2, "ii", "10.4", "Prove that (sin 2θ)/(1 + cos 2θ) = tan θ."),
 S(10, "10.3", 2, "iii", 194, "10.5", _PI + "(1 − cos α)/sin α = tan(α/2).", "1 − cos α = 2 sin²(α/2), sin α = 2 sin(α/2) cos(α/2); ratio = sin(α/2)/cos(α/2) = tan(α/2)."),
 S(10, "10.3", 2, "iv", 194, "10.4", _PI + "(cos α − sin α)/(cos α + sin α) = sec 2α − tan 2α.",
   "Multiply by (cos α − sin α): (cos α − sin α)²/(cos²α − sin²α) = (1 − sin 2α)/cos 2α = sec 2α − tan 2α."),
 L(10, "10.3", 2, "v", 194, "10.5", _PI + "√((1 + sin α)/(1 − sin α)) = (sin(α/2) + cos(α/2))/(sin(α/2) − cos(α/2)).",
   "1 + sin α = sin²(α/2) + cos²(α/2) + 2 sin(α/2) cos(α/2) = (sin(α/2) + cos(α/2))², and 1 − sin α = (sin(α/2) − cos(α/2))². "
   "So √((1 + sin α)/(1 − sin α)) = (sin(α/2) + cos(α/2))/(sin(α/2) − cos(α/2)), taking the positive root (true where the right side is positive, e.g. π/2 < α < 3π/2).", kind="descriptive"),
 S(10, "10.3", 2, "vi", 194, "10.5", _PI + "(cosec θ + 2 cosec 2θ)/sec θ = cot(θ/2).",
   "LHS = cos θ [1/sin θ + 1/(sin θ cos θ)] = (cos θ + 1)/sin θ = 2 cos²(θ/2)/(2 sin(θ/2) cos(θ/2)) = cot(θ/2)."),
 S(10, "10.3", 2, "vii", 194, "10.4", _PI + "1 + tan α tan 2α = sec 2α.", "LHS = (cos α cos 2α + sin α sin 2α)/(cos α cos 2α) = cos(2α − α)/(cos α cos 2α) = 1/cos 2α = sec 2α."),
 S(10, "10.3", 2, "viii", 194, "10.6", _PI + "2 sin θ sin 2θ/(cos θ + cos 3θ) = tan 2θ tan θ.",
   "cos θ + cos 3θ = 2 cos 2θ cos θ, so LHS = 2 sin θ sin 2θ/(2 cos 2θ cos θ) = tan 2θ tan θ."),
 S(10, "10.3", 2, "ix", 195, "10.6", _PI + "sin 3θ/sin θ − cos 3θ/cos θ = 2.",
   "LHS = (sin 3θ cos θ − cos 3θ sin θ)/(sin θ cos θ) = sin 2θ/((1/2) sin 2θ) = 2."),
 S(10, "10.3", 2, "x", 195, "10.6", _PI + "cos 3θ/cos θ + sin 3θ/sin θ = 4 cos 2θ.",
   "LHS = (sin 3θ cos θ + cos 3θ sin θ)/(sin θ cos θ) = sin 4θ/((1/2) sin 2θ) = 2(2 sin 2θ cos 2θ)/sin 2θ = 4 cos 2θ."),
 S(10, "10.3", 2, "xi", 195, "10.5", _PI + "(tan(θ/2) + cot(θ/2))/(cot(θ/2) − tan(θ/2)) = sec θ.",
   "With s = sin(θ/2), c = cos(θ/2): numerator = (s² + c²)/(sc) = 1/(sc), denominator = (c² − s²)/(sc) = cos θ/(sc). Ratio = 1/cos θ = sec θ."),
 S(10, "10.3", 2, "xii", 195, "10.6", _PI + "sin 3θ/cos θ + cos 3θ/sin θ = 2 cot 2θ.",
   "LHS = (sin 3θ sin θ + cos 3θ cos θ)/(sin θ cos θ) = cos(3θ − θ)/((1/2) sin 2θ) = 2 cos 2θ/sin 2θ = 2 cot 2θ."),
 L(10, "10.3", 2, "xiii", 195, "10.4", _PI + "(3 + cos 4θ)/(1 − cos 4θ) = (1/2)(tan²θ + cot²θ).",
   "1 − cos 4θ = 2 sin²2θ = 8 sin²θ cos²θ; 3 + cos 4θ = 4 − 2 sin²2θ = 4 − 8 sin²θ cos²θ. LHS = (1 − 2 sin²θ cos²θ)/(2 sin²θ cos²θ). "
   "RHS = (sin⁴θ + cos⁴θ)/(2 sin²θ cos²θ) and sin⁴θ + cos⁴θ = (sin²θ + cos²θ)² − 2 sin²θ cos²θ = 1 − 2 sin²θ cos²θ. So LHS = RHS.", kind="descriptive"),
 S(10, "10.3", 2, "xiv", 195, "10.4", _PI + "(1 + sin 2θ)/(1 − sin 2θ) = tan²(π/4 + θ).",
   "1 ± sin 2θ = (cos θ ± sin θ)², so LHS = [(cos θ + sin θ)/(cos θ − sin θ)]² = [(1 + tan θ)/(1 − tan θ)]² = tan²(π/4 + θ)."),
 S(10, "10.3", 2, "xv", 195, "10.5", _PI + "cos²(π/8) + cos²(3π/8) + cos²(5π/8) + cos²(7π/8) = 2.",
   "cos(7π/8) = −cos(π/8), cos(5π/8) = −cos(3π/8), cos(3π/8) = sin(π/8). LHS = 2[cos²(π/8) + sin²(π/8)] = 2."),
 L(10, "10.3", 3, "", 195, "10.5", "Show that 2 cos θ = √(2 + √(2 + 2 cos 4θ)).",
   "2 + 2 cos 4θ = 2(1 + cos 4θ) = 4 cos²2θ, so √(2 + 2 cos 4θ) = 2 cos 2θ (cos 2θ ≥ 0). Then 2 + 2 cos 2θ = 4 cos²θ, and √(4 cos²θ) = 2 cos θ (cos θ ≥ 0). "
   "Hence √(2 + √(2 + 2 cos 4θ)) = 2 cos θ (for angles where cos θ and cos 2θ are not negative).", kind="descriptive"),
 L(10, "10.3", 4, "", 195, "10.4", "Reduce sin⁴θ to an expression involving only function of multiples of θ, raised to the first power.",
   "sin²θ = (1 − cos 2θ)/2, so sin⁴θ = (1 − 2 cos 2θ + cos²2θ)/4 and cos²2θ = (1 + cos 4θ)/2. "
   "sin⁴θ = (1/4)[1 − 2 cos 2θ + (1 + cos 4θ)/2] = (1/8)(3 − 4 cos 2θ + cos 4θ)."),
 L(10, "10.3", 5, "i", 195, "10.6", _S5 + "18°.",
   "θ = 18° ⇒ 5θ = 90° ⇒ 2θ = 90° − 3θ ⇒ sin 2θ = cos 3θ ⇒ 2 sin θ cos θ = 4 cos³θ − 3 cos θ. Divide by cos θ: 2 sin θ = 4(1 − sin²θ) − 3 ⇒ 4 sin²θ + 2 sin θ − 1 = 0 "
   "⇒ sin θ = (−2 + √20)/8 = (√5 − 1)/4 (positive root). cos 18° = √(1 − (6 − 2√5)/16) = √(10 + 2√5)/4."),
 S(10, "10.3", 5, "ii", 195, "10.6", _S5 + "36°.",
   "θ = 36° ⇒ 3θ = 180° − 2θ ⇒ sin 3θ = sin 2θ ⇒ 3 − 4 sin²θ = 2 cos θ ⇒ 4 cos²θ − 2 cos θ − 1 = 0 ⇒ cos 36° = (1 + √5)/4; sin 36° = √(1 − (6 + 2√5)/16) = √(10 − 2√5)/4."),
 S(10, "10.3", 5, "iii", 195, "10.6", _S5 + "54°.", "54° = 90° − 36°: sin 54° = cos 36° = (√5 + 1)/4, cos 54° = sin 36° = √(10 − 2√5)/4."),
 L(10, "10.3", 5, "iv", 195, "10.6", _S5 + "72°. Hence prove that cos 36° cos 72° cos 108° cos 144° = 1/16.",
   "72° = 90° − 18°: sin 72° = cos 18° = √(10 + 2√5)/4, cos 72° = sin 18° = (√5 − 1)/4. "
   "cos 108° = −cos 72°, cos 144° = −cos 36°, so the product = cos²36° cos²72° = [(√5 + 1)(√5 − 1)/16]² = (4/16)² = 1/16."),

 # Exercise 10.4 (pp. 198-199)
 D(10, "10.4", 1, "i", "10.7", "Express 2 sin 3θ cos θ as a sum."),
 S(10, "10.4", 1, "ii", 198, "10.7", _PS + "2 cos 5θ sin 3θ.", "2 cos A sin B = sin(A + B) − sin(A − B): 2 cos 5θ sin 3θ = sin 8θ − sin 2θ."),
 S(10, "10.4", 1, "iii", 198, "10.7", _PS + "sin 5θ cos 2θ.", "sin 5θ cos 2θ = (1/2)[sin 7θ + sin 3θ]."),
 S(10, "10.4", 1, "iv", 198, "10.7", _PS + "2 sin 7θ sin 2θ.", "2 sin A sin B = cos(A − B) − cos(A + B): 2 sin 7θ sin 2θ = cos 5θ − cos 9θ."),
 S(10, "10.4", 1, "v", 198, "10.7", _PS + "cos(x + y) sin(x − y).", "cos A sin B = (1/2)[sin(A + B) − sin(A − B)] with A = x + y, B = x − y: = (1/2)(sin 2x − sin 2y)."),
 S(10, "10.4", 1, "vi", 198, "10.7", _PS + "cos(2x + 30°) cos(2x − 30°).", "cos A cos B = (1/2)[cos(A + B) + cos(A − B)] = (1/2)(cos 4x + cos 60°) = (1/2) cos 4x + 1/4."),
 S(10, "10.4", 1, "vii", 198, "10.7", _PS + "sin 12° sin 46°.", "sin A sin B = (1/2)[cos(A − B) − cos(A + B)]: sin 12° sin 46° = (1/2)(cos 34° − cos 58°)."),
 S(10, "10.4", 1, "viii", 198, "10.7", _PS + "sin(x + 45°) sin(x − 45°).", "(1/2)[cos 90° − cos 2x] = −(1/2) cos 2x."),
 S(10, "10.4", 2, "i", 198, "10.7", _SP + "sin 5θ + sin 3θ.", "sin P + sin Q = 2 sin((P + Q)/2) cos((P − Q)/2) = 2 sin 4θ cos θ."),
 S(10, "10.4", 2, "ii", 198, "10.7", _SP + "sin 8θ − sin 4θ.", "sin P − sin Q = 2 cos((P + Q)/2) sin((P − Q)/2) = 2 cos 6θ sin 2θ."),
 S(10, "10.4", 2, "iii", 198, "10.7", _SP + "cos 6θ + cos 3θ.", "cos P + cos Q = 2 cos((P + Q)/2) cos((P − Q)/2) = 2 cos(9θ/2) cos(3θ/2)."),
 S(10, "10.4", 2, "iv", 198, "10.7", _SP + "cos 7θ − cos θ.", "cos P − cos Q = −2 sin((P + Q)/2) sin((P − Q)/2) = −2 sin 4θ sin 3θ."),
 S(10, "10.4", 2, "v", 198, "10.7", _SP + "cos 12° + cos 48°.", "= 2 cos 30° cos 18° (= √3 cos 18°)."),
 S(10, "10.4", 2, "vi", 198, "10.7", _SP + "sin(x + 30°) + sin(x − 30°).", "= 2 sin x cos 30° (= √3 sin x)."),
 S(10, "10.4", 3, "i", 198, "10.7", _PI + "(sin 3x − sin x)/(cos x − cos 3x) = cot 2x.", "sin 3x − sin x = 2 cos 2x sin x; cos x − cos 3x = 2 sin 2x sin x. Ratio = cos 2x/sin 2x = cot 2x."),
 S(10, "10.4", 3, "ii", 198, "10.7", _PI + "(sin 8x + sin 2x)/(cos 8x + cos 2x) = tan 5x.", "= (2 sin 5x cos 3x)/(2 cos 5x cos 3x) = tan 5x."),
 S(10, "10.4", 3, "iii", 198, "10.7", _PI + "(sin A − sin B)/(sin A + sin B) = tan((A − B)/2) cot((A + B)/2).",
   "= [2 cos((A + B)/2) sin((A − B)/2)]/[2 sin((A + B)/2) cos((A − B)/2)] = tan((A − B)/2) cot((A + B)/2)."),
 S(10, "10.4", 3, "iv", 198, "10.7", _PI + "(sin 80° + sin 40°)/(cos 80° + cos 40°) = √3.", "= (2 sin 60° cos 20°)/(2 cos 60° cos 20°) = tan 60° = √3."),
 S(10, "10.4", 4, "i", 198, "10.7", "Prove that cos 15° + cos 105° + cos 195° + cos 285° = 0. (The book prints an extra term \"+ cos 160°\", a misprint: with it the sum is not 0.)",
   "cos 15° + cos 105° = 2 cos 60° cos 45° = cos 45°; cos 195° + cos 285° = 2 cos 240° cos 45° = −cos 45°. Sum = 0."),
 L(10, "10.4", 4, "ii", 198, "10.7", "Prove that (sin 2θ + sin 4θ + sin 6θ + sin 8θ)/(cos 2θ + cos 4θ + cos 6θ + cos 8θ) = tan 5θ.",
   "sin 8θ + sin 2θ = 2 sin 5θ cos 3θ, sin 6θ + sin 4θ = 2 sin 5θ cos θ; cos 8θ + cos 2θ = 2 cos 5θ cos 3θ, cos 6θ + cos 4θ = 2 cos 5θ cos θ. "
   "Ratio = 2 sin 5θ (cos 3θ + cos θ)/(2 cos 5θ (cos 3θ + cos θ)) = tan 5θ.", kind="descriptive"),
 S(10, "10.4", 4, "iii", 199, "10.7", "Prove that cos²(π/4 − α/2) − cos²(π/4 + α/2) = sin α.",
   "cos²A − cos²B = sin(A + B) sin(B − A) with A = π/4 − α/2, B = π/4 + α/2: = sin(π/2) sin α = sin α."),
 S(10, "10.4", 4, "iv", 199, "10.7", "Prove that sin(π/4 − θ) sin(π/4 + θ) = (1/2) cos 2θ.", "2 sin A sin B = cos(A − B) − cos(A + B): LHS = (1/2)[cos(−2θ) − cos(π/2)] = (1/2) cos 2θ."),
 D(10, "10.4", 4, "v", "10.7", "Prove that (sin θ + sin 3θ + sin 5θ + sin 7θ)/(cos θ + cos 3θ + cos 5θ + cos 7θ) = tan 4θ."),
 D(10, "10.4", 5, "i", "10.7", "Prove that cos 20° cos 40° cos 60° cos 80° = 1/16."),
 L(10, "10.4", 5, "ii", 199, "10.7", "Prove that sin(π/9) sin(2π/9) sin(π/3) sin(4π/9) = 3/16.",
   "In degrees: sin 20° sin 40° sin 60° sin 80°. sin 20° sin 40° = (1/2)(cos 20° − cos 60°), so sin 20° sin 40° sin 80° = (1/2)(cos 20° sin 80° − (1/2) sin 80°) "
   "= (1/2)[(1/2)(sin 100° + sin 60°) − (1/2) sin 80°] = (1/4) sin 60° = √3/8 (as sin 100° = sin 80°). Times sin 60° = √3/2: 3/16."),
 L(10, "10.4", 5, "iii", 199, "10.7", "Prove that sin 10° sin 30° sin 50° sin 70° = 1/16.",
   "sin 30° = 1/2. sin 10° sin 50° = (1/2)(cos 40° − cos 60°), so sin 10° sin 50° sin 70° = (1/2)(cos 40° sin 70° − (1/2) sin 70°) "
   "= (1/2)[(1/2)(sin 110° + sin 30°) − (1/2) sin 70°] = (1/4) sin 30° = 1/8 (sin 110° = sin 70°). Product = (1/2)(1/8) = 1/16."),
 L(10, "10.4", 6, "", 199, "10.6", "Prove that sin 3θ/(1 + 2 cos 2θ) = sin θ; deduce the value of sin 15°.",
   "sin 3θ = 3 sin θ − 4 sin³θ = sin θ(3 − 4 sin²θ) = sin θ[1 + 2(1 − 2 sin²θ)] = sin θ(1 + 2 cos 2θ), so the ratio = sin θ. "
   "θ = 15°: sin 15° = sin 45°/(1 + 2 cos 30°) = (1/√2)/(1 + √3) = (√3 − 1)/(2√2)."),
 S(10, "10.4", 7, "", 199, "10.7", "Prove that tan 75° − tan 15° = 2√3.",
   "tan 75° − tan 15° = sin(75° − 15°)/(cos 75° cos 15°) = sin 60°/[(1/2)(cos 90° + cos 60°)] = (√3/2)/(1/4) = 2√3."),
 S(10, "10.4", 8, "", 199, "10.7", "Prove that cos 15° − sin 15° = 1/√2.", "cos 15° − sin 15° = cos 15° − cos 75° = −2 sin 45° sin(−30°) = 2(1/√2)(1/2) = 1/√2."),
 L(10, "10.4", 9, "", 199, "10.7", "Prove that (sin²α − sin²β)/(sin α cos α − sin β cos β) = tan(α + β).",
   "sin²α − sin²β = sin(α + β) sin(α − β). sin α cos α − sin β cos β = (1/2)(sin 2α − sin 2β) = cos(α + β) sin(α − β). "
   "Ratio = sin(α + β)/cos(α + β) = tan(α + β).", kind="descriptive"),
 L(10, "10.4", 10, "", 199, "10.7", "Prove that sin α + sin β + sin γ − sin(α + β + γ) = 4 sin((α + β)/2) sin((β + γ)/2) sin((γ + α)/2).",
   "sin α + sin β = 2 sin((α + β)/2) cos((α − β)/2); sin γ − sin(α + β + γ) = −2 cos((α + β + 2γ)/2) sin((α + β)/2). "
   "Sum = 2 sin((α + β)/2)[cos((α − β)/2) − cos((α + β + 2γ)/2)] = 2 sin((α + β)/2) · 2 sin((α + γ)/2) sin((β + γ)/2) "
   "(cos P − cos Q = −2 sin((P + Q)/2) sin((P − Q)/2) with (P + Q)/2 = (α + γ)/2, (P − Q)/2 = −(β + γ)/2) = 4 sin((α + β)/2) sin((β + γ)/2) sin((γ + α)/2).", kind="descriptive"),

 # ---- Unit 11: Trigonometric Functions and their Graphs
 # Exercise 11.1 (p. 205)
 S(11, "11.1", 1, "i", 205, "11.2", _EO + "sin²x.", "f(−x) = sin²(−x) = (−sin x)² = sin²x = f(x): even."),
 S(11, "11.1", 1, "ii", 205, "11.2", _EO + "sin x + cos x.", "f(−x) = −sin x + cos x, which is neither f(x) nor −f(x): neither even nor odd."),
 S(11, "11.1", 1, "iii", 205, "11.2", _EO + "sin⁴x + cos⁴x.", "f(−x) = (−sin x)⁴ + cos⁴x = f(x): even."),
 S(11, "11.1", 1, "iv", 205, "11.2", _EO + "tan x + sec x.", "f(−x) = −tan x + sec x ≠ ±f(x): neither even nor odd."),
 S(11, "11.1", 1, "v", 205, "11.2", _EO + "1/cosec³x.", "f(x) = sin³x; f(−x) = (−sin x)³ = −f(x): odd."),
 S(11, "11.1", 1, "vi", 205, "11.2", _EO + "(sin x + sin 3x)/(cos x + cos 3x).", "f(−x) = (−sin x − sin 3x)/(cos x + cos 3x) = −f(x): odd."),
 S(11, "11.1", 1, "vii", 205, "11.2", _EO + "1/(sec x + sec³x).", "sec(−x) = sec x, so f(−x) = f(x): even."),
 S(11, "11.1", 1, "viii", 205, "11.2", _EO + "1/(sec x + cot²x).", "sec(−x) = sec x and cot²(−x) = (−cot x)² = cot²x, so f(−x) = f(x): even."),
 S(11, "11.1", 2, "i", 205, "11.3", _PER + "sin 5x.", "Period of sin kx is 2π/k: 2π/5."),
 S(11, "11.1", 2, "ii", 205, "11.3", _PER + "cos 7x.", "2π/7."),
 S(11, "11.1", 2, "iii", 205, "11.3", _PER + "tan 3x.", "Period of tan kx is π/k: π/3."),
 S(11, "11.1", 2, "iv", 205, "11.3", _PER + "cot(x/2).", "π/(1/2) = 2π."),
 S(11, "11.1", 2, "v", 205, "11.3", _PER + "19 sin(πx/20).", "2π/(π/20) = 40."),
 S(11, "11.1", 2, "vi", 205, "11.3", _PER + "cosec(2x/5).", "2π/(2/5) = 5π."),
 S(11, "11.1", 2, "vii", 205, "11.3", _PER + "(1/2) sin(3x/2 − π/2).", "The constants do not change the period: 2π/(3/2) = 4π/3."),
 S(11, "11.1", 2, "viii", 205, "11.3", _PER + "−5 − 3 sec(7πx + π/4).", "2π/(7π) = 2/7."),
 S(11, "11.1", 2, "ix", 205, "11.3", _PER + "12 + 10 tan(πx/30).", "π/(π/30) = 30."),
 S(11, "11.1", 2, "x", 205, "11.3", _PER + "6 − 4 cot(7x/4 + π/4).", "π/(7/4) = 4π/7."),
 S(11, "11.1", 2, "xi", 205, "11.3", _PER + "9 + 30 sec(x/15 + 2π/15).", "2π/(1/15) = 30π."),

 # Exercise 11.2 (p. 211)
 L(11, "11.2", 1, "i", 211, "11.4", _G + "y = −sin 2x, x ∈ [−2π, 2π].",
   "Period π, amplitude 1, range [−1, 1]; 4 complete waves in [−2π, 2π]. Zeros at x = kπ/2 (0, ±π/2, ±π, ±3π/2, ±2π). "
   "Maximum 1 at x = −π/4, 3π/4, −5π/4, 7π/4; minimum −1 at x = π/4, −3π/4, 5π/4, −7π/4. The curve of sin 2x reflected in the x-axis (falls from the origin).", kind="descriptive"),
 L(11, "11.2", 1, "ii", 211, "11.4", _G + "y = 2 cos 2x, x ∈ [−2π, 2π].",
   "Period π, amplitude 2, range [−2, 2]; 4 complete waves. Maximum 2 at x = 0, ±π, ±2π; minimum −2 at x = ±π/2, ±3π/2; "
   "zeros at x = ±π/4, ±3π/4, ±5π/4, ±7π/4. Symmetric about the y-axis (even).", kind="descriptive"),
 L(11, "11.2", 1, "iii", 211, "11.4", _G + "y = tan 2x, x ∈ [−π, π].",
   "Period π/2; zeros at x = 0, ±π/2, ±π; vertical asymptotes at x = ±π/4, ±3π/4; points (π/8, 1), (−π/8, −1). "
   "Increasing branches, each rising from −∞ to +∞ between consecutive asymptotes; 4 branches (two halves at the ends) in [−π, π].", kind="descriptive"),
 L(11, "11.2", 1, "iv", 211, "11.4", _G + "y = tan(x/2), x ∈ [−2π, 2π].",
   "Period 2π; zeros at x = 0, ±2π; vertical asymptotes at x = ±π; points (π/2, 1), (−π/2, −1), (3π/2, −1), (−3π/2, 1). "
   "One full increasing branch on (−π, π) through the origin, and half branches on [−2π, −π) and (π, 2π].", kind="descriptive"),
 L(11, "11.2", 1, "v", 211, "11.4", _G + "y = sin(πx/2), x ∈ [0, 2π].",
   "Period 2π/(π/2) = 4, amplitude 1. Zeros at x = 0, 2, 4, 6; maximum 1 at x = 1 and 5; minimum −1 at x = 3; "
   "at x = 2π ≈ 6.28, y = sin(π²) ≈ −0.43. About one and a half waves on [0, 2π].", kind="descriptive"),
 L(11, "11.2", 1, "vi", 211, "11.4", _G + "y = cos(πx/2), x ∈ [−π, π].",
   "Period 4, amplitude 1, even (symmetric about the y-axis). Maximum 1 at x = 0; zeros at x = ±1, ±3; minimum −1 at x = ±2; "
   "at x = ±π, y = cos(π²/2) ≈ 0.22.", kind="descriptive"),
 L(11, "11.2", 2, "i", 211, "11.4", "On the same axes and to the same scale, draw the graphs of y = sin x and y = sin 2x for their complete period.",
   "Take 0 ≤ x ≤ 2π. y = sin x: one wave, period 2π, max 1 at π/2, min −1 at 3π/2, zeros 0, π, 2π. "
   "y = sin 2x: period π, two waves, max 1 at π/4, 5π/4, min −1 at 3π/4, 7π/4, zeros at multiples of π/2. "
   "They meet where sin 2x = sin x ⇒ sin x(2 cos x − 1) = 0: x = 0, π/3, π, 5π/3, 2π.", kind="descriptive"),
 L(11, "11.2", 2, "ii", 211, "11.4", "On the same axes and to the same scale, draw the graphs of y = cos x and y = cos 2x for their complete period.",
   "Take 0 ≤ x ≤ 2π. y = cos x: max 1 at 0 and 2π, min −1 at π, zeros π/2, 3π/2. y = cos 2x: period π, max 1 at 0, π, 2π, min −1 at π/2, 3π/2, "
   "zeros π/4, 3π/4, 5π/4, 7π/4. They meet where 2cos²x − cos x − 1 = 0 ⇒ cos x = 1 or −1/2: x = 0, 2π/3, 4π/3, 2π.", kind="descriptive"),
 L(11, "11.2", 3, "i", 211, "11.4", "Solve graphically: sin x = cos x, x ∈ [0, π].",
   "Draw y = sin x and y = cos x on [0, π]: sin x rises from 0 to 1 at π/2 and falls to 0; cos x falls from 1 to −1. "
   "They cross once, at x = π/4 (y = 1/√2 ≈ 0.71). Solution x = π/4.", kind="descriptive"),
 L(11, "11.2", 3, "ii", 211, "11.4", "Solve graphically: sin x = x, x ∈ [0, π].",
   "Draw y = sin x and the line y = x on [0, π]. The line is tangent to y = sin x at the origin and lies above it for x > 0 (sin x < x), "
   "so the only point of intersection is (0, 0). Solution x = 0.", kind="descriptive"),

 # Exercise 11.3 (pp. 216-217)
 S(11, "11.3", 1, "i", 216, "11.5", _MM + "3 − sin 3x.", "−1 ≤ sin 3x ≤ 1 ⇒ maximum 3 + 1 = 4, minimum 3 − 1 = 2."),
 S(11, "11.3", 1, "ii", 216, "11.5", _MM + "3 + sin 2x.", "Maximum 4, minimum 2."),
 S(11, "11.3", 1, "iii", 216, "11.5", _MM + "1/2 + sin(5x + π).", "Maximum 1/2 + 1 = 3/2, minimum 1/2 − 1 = −1/2."),
 S(11, "11.3", 1, "iv", 216, "11.5", _MM + "3/2 + cos(x − π/4).", "Maximum 5/2, minimum 1/2."),
 S(11, "11.3", 1, "v", 216, "11.5", _MM + "1 − 3 cos 2x.", "−3 ≤ −3 cos 2x ≤ 3 ⇒ maximum 4, minimum −2."),
 S(11, "11.3", 1, "vi", 216, "11.5", _MM + "1 + 2 sin(x + π/6).", "Maximum 3, minimum −1."),
 S(11, "11.3", 1, "vii", 216, "11.5", _MM + "1/(10 − 2 sin 3x).", "8 ≤ 10 − 2 sin 3x ≤ 12 ⇒ maximum 1/8, minimum 1/12."),
 S(11, "11.3", 1, "viii", 216, "11.5", _MM + "1/(7 + 3 cos(−2x)).", "4 ≤ 7 + 3 cos 2x ≤ 10 ⇒ maximum 1/4, minimum 1/10."),
 S(11, "11.3", 1, "ix", 216, "11.5", _MM + "1/(5 − 3 cos(3x − 1)).", "2 ≤ 5 − 3 cos(3x − 1) ≤ 8 ⇒ maximum 1/2, minimum 1/8."),
 S(11, "11.3", 2, "a", 216, "11.5", _TT + "Find the maximum and minimum temperature during the day.", "Sine lies in [−1, 1]: maximum 15 + 6.5 = 21.5 °C, minimum 15 − 6.5 = 8.5 °C."),
 S(11, "11.3", 2, "b", 216, "11.5", _TT + "Find the temperature at t = 9 hours (9:00 a.m.).",
   "T(9) = 6.5 sin(3π/2 − π/9) + 15 = 15 − 6.5 cos 20° = 15 − 6.5(0.9397) ≈ 8.89 °C."),
 L(11, "11.3", 3, "", 216, "11.5", "A man on the top of a 100 m high light-house is in line with two ships on the same side of it, whose angles of depression from the man are 17° and 19° respectively. Find the distance between the ships.",
   "Angles of depression = angles of elevation from the ships. Distances from the foot: 100 cot 17° = 327.09 m and 100 cot 19° = 290.42 m. "
   "Distance between the ships = 100(cot 17° − cot 19°) ≈ 36.66 m. (Book's key: 36.78 m.)"),
 L(11, "11.3", 4, "", 216, "11.5", "P and Q are two points in line with a tree. If the distance between P and Q be 30 m and the angles of elevation of the top of the tree at P and Q are 12° and 15° respectively, find the height of the tree.",
   "P is the farther point. h cot 12° − h cot 15° = 30 ⇒ h = 30/(cot 12° − cot 15°) = 30/(4.7046 − 3.7321) = 30/0.9725 ≈ 30.85 m. (Book's key: 30.92 m.)"),
 L(11, "11.3", 5, "a", 217, "11.5", _FW + "Model an equation that represent the height h(t) of a rider on the Ferris wheel at any given time t.",
   "Radius 30 ft, centre 6 + 30 = 36 ft above the ground, period 80 s ⇒ angular factor 2π/80 = π/40. Taking the rider at the lowest point at t = 0: "
   "h(t) = 36 − 30 cos(πt/40) (h(0) = 6 ft, h(40) = 66 ft)."),
 S(11, "11.3", 5, "b", 217, "11.5", _FW + "Find the maximum height of the rider.", "h(t) = 36 − 30 cos(πt/40); maximum when cos = −1: 36 + 30 = 66 feet."),
 S(11, "11.3", 5, "c", 217, "11.5", _FW + "Find the height of the rider from the ground after 35 seconds.",
   "h(35) = 36 − 30 cos(35π/40) = 36 − 30 cos 157.5° = 36 + 30(0.9239) ≈ 63.72 feet (rider starting at the lowest point)."),
 S(11, "11.3", 6, "a", 217, "11.5", _SW + "What is the maximum height reached by the swing seat?", "sin(3πt) = 1: 1.5 + 1.2 = 2.7 m."),
 S(11, "11.3", 6, "b", 217, "11.5", _SW + "What is the minimum height reached by the swing seat?", "sin(3πt) = −1: 1.5 − 1.2 = 0.3 m."),
 S(11, "11.3", 6, "c", 217, "11.5", _SW + "How long does it take for the swing to complete one full back-and-forth motion (period)?", "Period = 2π/(3π) = 2/3 second."),
 S(11, "11.3", 6, "d", 217, "11.5", _SW + "At what time(s) does the swing seat first reach a height of 2.12 metres?",
   "1.5 + 1.2 sin(3πt) = 2.12 ⇒ sin(3πt) = 0.62/1.2 ≈ 0.5167 ⇒ 3πt ≈ 0.5431 rad ⇒ t ≈ 0.058 s (first time; again at t ≈ 0.276 s). (Book's key: 0.05 s.)"),
 L(11, "11.3", 7, "", 217, "11.5", "A carnival ride consists of a vertical wheel with a diameter of 40 feet. The centre of the wheel is 28 feet above the ground. The wheel rotates at a constant speed and takes 120 seconds to make one complete revolution. Model an equation that describes the height h(t) of a rider on the wheel as a function of time t. How high is the rider from the ground after 90 seconds? At what times will the rider be 36 feet above the ground?",
   "Radius 20 ft, centre 28 ft, period 120 s ⇒ factor 2π/120 = π/60. Rider at the lowest point (8 ft) at t = 0: h(t) = 28 − 20 cos(πt/60). "
   "h(90) = 28 − 20 cos(3π/2) = 28 feet. h = 36 ⇒ cos(πt/60) = −0.4 ⇒ πt/60 = 1.9823 or 2π − 1.9823 = 4.3009 ⇒ t ≈ 37.86 s and 82.14 s "
   "(in the first revolution; then every 120 s). (Book's key: 37.87 s and 82.13 s.)"),
 S(11, "11.3", 8, "a", 217, "11.5", _LT + "Find the temperature at t = 9 hours.", "T(9) = 64 + 8 sin(π/12) = 64 + 8(0.2588) ≈ 66.07 °F."),
 S(11, "11.3", 8, "b", 217, "11.5", _LT + "At what time the temperature will be maximum?", "Maximum when π/12 (t − 8) = π/2 ⇒ t − 8 = 6 ⇒ t = 14 hours, i.e. 2 p.m."),
 S(11, "11.3", 8, "c", 217, "11.5", _LT + "Calculate the maximum temperature.", "sin = 1: T = 64 + 8 = 72 °F."),
 S(11, "11.3", 9, "a", 217, "11.5", _PO + "Find the population of the city at t = 7 months.", "P(7) = 70000 + 10000 cos(7π/6 − π/2) = 70000 + 10000 cos(2π/3) = 70000 − 5000 = 65000."),
 S(11, "11.3", 9, "b", 217, "11.5", _PO + "Find the maximum population.", "cos = 1: 70000 + 10000 = 80000 (at t = 3, i.e. April 1st)."),
]

globals().update(split(ITEMS))
