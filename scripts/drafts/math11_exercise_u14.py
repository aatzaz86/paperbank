# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, unit 14 (Exercises 14.1-14.4). See math11_exercise_helpers.py.
ALP 2026-27 removes Ex 14.1 Q9, Q10, Ex 14.2 Q7, Q8, Q12 and section 14.4 with all of Ex 14.4 (rem is automatic).
Sections: Ex 14.1 -> 14.1, Ex 14.2 -> 14.2, Ex 14.3 -> 14.3, Ex 14.4 -> 14.4.
Left out: Ex 14.2 Q9(ii) "Show that the set of points P(4, −1, 2), Q(1, 3, −1) and R(−2, 4, 6) form a right triangle":
false as printed (PQ² = 34, QR² = 59, PR² = 77; no two sides are perpendicular) and the intended point cannot be told.
Misprints fixed: Ex 14.3 Q10 prints sin(α − β) = sin α cos β + cos α sin β; written with − (the true identity).
Ex 14.3 Q15 "Give a force" -> "Given a force".
Ex 14.1 Q10: the first point is read as (120, 240, −50) (partly hidden by the watermark; the key's 10√179 confirms it).
Book-key disagreements (p. 308-309): Ex 14.1 Q7 key gives x = −3, y = −5 (that is w = u + v); with the sides taken head
to tail, u + v + w = 0 gives x = 1, y = 1 - both readings are given in the answer. Ex 14.2 Q4 (i) and (ii): the key swaps
the labels ("projection of a along b: −4/7 a" is really the projection of b along a); the answer gives the correct ones.
All other key answers agree. Every answer was worked again and checked with sympy.
Duplicates (D): Ex 14.2 Q3, Ex 14.2 Q13, Ex 14.3 Q11."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_U1 = "Let u = 3î + 2ĵ − 5k̂, v = î − 5ĵ − k̂ and w = −4î − ĵ + 7k̂. Find "
_C11 = "In any triangle ABC, prove (using vectors) that "
_C11A = ("Take a = BC, b = CA, c = AB, so a + b + c = 0, |a| = a, |b| = b, |c| = c. The angle between BC and CA is π − C, so "
         "a·b = −ab cos C; similarly b·c = −bc cos A and c·a = −ca cos B. ")
_V4 = "Find the volume of parallelepiped for which the given vectors are three edges: "
_T7 = "Find volume of tetrahedron with the vertices "
_F15 = ("An electric shop sells three types of appliances: Fans, Heaters, and Ovens. The monthly sales quantities are 500 units of "
        "Fans, 300 units of Heaters and 200 units of Ovens. The profit per unit for each appliance is Rs 500 for Fans, Rs 400 for "
        "Heaters, and Rs 2,000 for Ovens. ")

ITEMS = [
 # ---- Unit 14: Vectors in Space
 # Exercise 14.1 (p. 265-266)
 S(14, "14.1", 1, "i", 265, "14.1", _U1 + "u + 2v + w.", "u + 2v + w = (3 + 2 − 4)î + (2 − 10 − 1)ĵ + (−5 − 2 + 7)k̂ = î − 9ĵ."),
 S(14, "14.1", 1, "ii", 265, "14.1", _U1 + "v − 3w.", "v − 3w = (1 + 12)î + (−5 + 3)ĵ + (−1 − 21)k̂ = 13î − 2ĵ − 22k̂."),
 S(14, "14.1", 1, "iii", 265, "14.1", _U1 + "|3v + w|.", "3v + w = (3 − 4)î + (−15 − 1)ĵ + (−3 + 7)k̂ = −î − 16ĵ + 4k̂; |3v + w| = √(1 + 256 + 16) = √273."),
 S(14, "14.1", 2, "i", 265, "14.1", "Find the magnitude of the vector v and write the direction cosines of v: v = 3î − 2ĵ + 6k̂.",
   "|v| = √(9 + 4 + 36) = 7; direction cosines 3/7, −2/7, 6/7."),
 S(14, "14.1", 2, "ii", 265, "14.1", "Find the magnitude of the vector v and write the direction cosines of v: v = −4î + 4ĵ + 2k̂.",
   "|v| = √(16 + 16 + 4) = 6; direction cosines −4/6, 4/6, 2/6 = −2/3, 2/3, 1/3."),
 S(14, "14.1", 2, "iii", 265, "14.1", "Find the magnitude of the vector v and write the direction cosines of v: v = −6î + 8ĵ.",
   "|v| = √(36 + 64) = 10; direction cosines −3/5, 4/5, 0."),
 S(14, "14.1", 3, "", 265, "14.1", "Find t, so that |2î + (t − 1)ĵ + tk̂| = √13.",
   "4 + (t − 1)² + t² = 13 ⇒ 2t² − 2t − 8 = 0 ⇒ t² − t − 4 = 0 ⇒ t = (1 ± √17)/2.", diff="medium"),
 S(14, "14.1", 4, "", 265, "14.1", "Find a unit vector in the direction of v = −î + 4ĵ − 8k̂.",
   "|v| = √(1 + 16 + 64) = 9; unit vector = v/|v| = −(1/9)î + (4/9)ĵ − (8/9)k̂."),
 L(14, "14.1", 5, "", 265, "14.1", "If u = 2î + ĵ − 3k̂, v = −î + 4ĵ + 2k̂ and w = 3î − 2ĵ + k̂, find a unit vector parallel to 4u − 3v + 2w.",
   "4u = 8î + 4ĵ − 12k̂, −3v = 3î − 12ĵ − 6k̂, 2w = 6î − 4ĵ + 2k̂. 4u − 3v + 2w = 17î − 12ĵ − 16k̂. "
   "|4u − 3v + 2w| = √(289 + 144 + 256) = √689. Unit vector = (17î − 12ĵ − 16k̂)/√689 (or its negative for the opposite sense)."),
 S(14, "14.1", 6, "i", 265, "14.1", "Find a vector whose magnitude is 5 and is parallel to 3î + 4ĵ − k̂.",
   "|3î + 4ĵ − k̂| = √26, so the vector is 5(3î + 4ĵ − k̂)/√26 = (15/√26)î + (20/√26)ĵ − (5/√26)k̂ (or its negative)."),
 S(14, "14.1", 6, "ii", 265, "14.1", "Find a vector whose magnitude is 7 and is parallel to −î + ĵ + k̂.",
   "|−î + ĵ + k̂| = √3, so the vector is 7(−î + ĵ + k̂)/√3 = −(7/√3)î + (7/√3)ĵ + (7/√3)k̂ (or its negative)."),
 L(14, "14.1", 7, "", 266, "14.1", "If u = xî + 2ĵ + 3k̂, v = î + yĵ − 3k̂ and w = −2î − 3ĵ represent the sides of a triangle. Find the values of x and y.",
   "Vectors along the sides of a triangle taken in order add to zero: u + v + w = 0 ⇒ (x + 1 − 2)î + (2 + y − 3)ĵ + (3 − 3)k̂ = 0 "
   "⇒ x = 1, y = 1 (the k̂ part 0 = 0 is consistent). If instead w is taken as the third side u + v = w (the book's key): "
   "x + 1 = −2, 2 + y = −3, 3 − 3 = 0 ⇒ x = −3, y = −5.", diff="medium"),
 S(14, "14.1", 8, "", 266, "14.1", "The position vectors of the points A, B, C and D are u = î + 2ĵ + k̂, v = 7î + 8ĵ + 4k̂, w = −î + k̂ and z = î + 2ĵ + 2k̂ respectively. Show that AB is parallel to CD.",
   "AB = v − u = 6î + 6ĵ + 3k̂; CD = z − w = 2î + 2ĵ + k̂. AB = 3 CD (scalar 3 > 0), so AB is parallel to CD.", diff="medium"),
 S(14, "14.1", 9, "a", 266, "14.1", "Find two vectors of length 2 parallel to the vector v = 2î − 4ĵ + 4k̂.",
   "|v| = √(4 + 16 + 16) = 6; ±2v/6 = ±(1/3)v: (2/3)î − (4/3)ĵ + (4/3)k̂ and −(2/3)î + (4/3)ĵ − (4/3)k̂."),
 S(14, "14.1", 9, "b", 266, "14.1", "Find the constant a so that the vectors v = î − 3ĵ + 4k̂ and w = aî + 9ĵ − 12k̂ are parallel.",
   "w = cv: 9 = −3c and −12 = 4c ⇒ c = −3; so a = −3 × 1 = −3."),
 S(14, "14.1", 9, "c", 266, "14.1", "Find a vector of length 5 in the direction opposite that of v = î − 2ĵ + 3k̂.",
   "|v| = √14; −5v/√14 = −(5/√14)î + (10/√14)ĵ − (15/√14)k̂."),
 S(14, "14.1", 9, "d", 266, "14.1", "Find a and b so that the vectors 3î − ĵ + 4k̂ and aî + bĵ − 2k̂ are parallel.",
   "aî + bĵ − 2k̂ = c(3î − ĵ + 4k̂): 4c = −2 ⇒ c = −1/2; a = 3c = −3/2, b = −c = 1/2."),
 S(14, "14.1", 10, "", 266, "14.1", "A spacecraft moves from point (120, 240, −50) to point (130, 210, 80) in kilometres. What is the magnitude of the displacement vector in kilometres?",
   "d = (130 − 120)î + (210 − 240)ĵ + (80 + 50)k̂ = 10î − 30ĵ + 130k̂; |d| = √(100 + 900 + 16900) = √17900 = 10√179 ≈ 133.8 km."),
 S(14, "14.1", 11, "i", 266, "14.1", "Find the direction cosines for the given vector: u = −6î + 3ĵ + 2k̂.",
   "|u| = √(36 + 9 + 4) = 7; direction cosines −6/7, 3/7, 2/7."),
 S(14, "14.1", 11, "ii", 266, "14.1", "Find the direction cosines for the given vector: v = 4î + 2ĵ − 5k̂.",
   "|v| = √(16 + 4 + 25) = √45 = 3√5; direction cosines 4/(3√5), 2/(3√5), −5/(3√5) = −√5/3."),
 S(14, "14.1", 11, "iii", 266, "14.1", "Find the direction cosines for the given vector: PQ, where P(9, 3, 13) and Q(11, 6, 19).",
   "PQ = 2î + 3ĵ + 6k̂, |PQ| = √(4 + 9 + 36) = 7; direction cosines 2/7, 3/7, 6/7."),
 S(14, "14.1", 12, "i", 266, "14.1", "Can 45°, 45°, 60° be the direction angles of a single vector?",
   "Need cos²α + cos²β + cos²γ = 1. Here 1/2 + 1/2 + 1/4 = 5/4 ≠ 1, so no."),
 S(14, "14.1", 12, "ii", 266, "14.1", "Can 30°, 45°, 60° be the direction angles of a single vector?",
   "cos²30° + cos²45° + cos²60° = 3/4 + 1/2 + 1/4 = 3/2 ≠ 1, so no."),
 S(14, "14.1", 12, "iii", 266, "14.1", "Can 45°, 60°, 60° be the direction angles of a single vector?",
   "cos²45° + cos²60° + cos²60° = 1/2 + 1/4 + 1/4 = 1, so yes: this is the only one of the three triples that can be."),
 # Exercise 14.2 (p. 273-274)
 S(14, "14.2", 1, "i", 273, "14.2", "Find the cosine of the angle θ between u and v: u = 2î + 3ĵ + k̂, v = −î + 2ĵ + 2k̂.",
   "u·v = −2 + 6 + 2 = 6; |u| = √14, |v| = 3; cos θ = 6/(3√14) = 2/√14."),
 S(14, "14.2", 1, "ii", 273, "14.2", "Find the cosine of the angle θ between u and v: u = [−3, 2, 5], v = [1, 6, −2].",
   "u·v = −3 + 12 − 10 = −1; |u| = √38, |v| = √41; cos θ = −1/√1558."),
 S(14, "14.2", 2, "", 273, "14.2", "If a + b + c = 0 and |a| = 3, |b| = 5 and |c| = 7. Find the angle between a and b.",
   "a + b = −c ⇒ |a + b|² = |c|² ⇒ 9 + 2a·b + 25 = 49 ⇒ a·b = 15/2. cos θ = (15/2)/(3 × 5) = 1/2 ⇒ θ = 60°.", diff="medium"),
 D(14, "14.2", 3, "", "14.2", "If |a| = 3, |b| = 4 and |a + b| = 5, find the angle between a and b."),
 S(14, "14.2", 4, "i", 273, "14.2", "Calculate the projection of a along b and projection of b along a when: a = 2î + 3ĵ − k̂, b = î − 2ĵ + 4k̂.",
   "a·b = 2 − 6 − 4 = −8, |a| = √14, |b| = √21. Projection of a along b = a·b/|b| = −8/√21 (vector (−8/21)b). "
   "Projection of b along a = a·b/|a| = −8/√14 = −4√14/7 (vector (−8/14)a = −(4/7)a).", diff="medium"),
 S(14, "14.2", 4, "ii", 273, "14.2", "Calculate the projection of a along b and projection of b along a when: a = 4î − 2ĵ + 3k̂, b = î + ĵ + k̂.",
   "a·b = 4 − 2 + 3 = 5, |a| = √29, |b| = √3. Projection of a along b = 5/√3 (vector (5/3)b). "
   "Projection of b along a = 5/√29 (vector (5/29)a).", diff="medium"),
 S(14, "14.2", 5, "i", 273, "14.2", "Find a real number α so that the vectors u and v are perpendicular: u = αî + 3ĵ + k̂, v = î − 2ĵ + αk̂.",
   "u·v = α − 6 + α = 0 ⇒ α = 3."),
 S(14, "14.2", 5, "ii", 273, "14.2", "Find a real number α so that the vectors u and v are perpendicular: u = αî + 2αĵ − k̂, v = î + αĵ + 3k̂.",
   "u·v = α + 2α² − 3 = 0 ⇒ (2α + 3)(α − 1) = 0 ⇒ α = 1 or α = −3/2."),
 S(14, "14.2", 6, "", 273, "14.2", "Find the number z so that the triangle with vertices A(3, 0, −2), B(0, 3, 1) and C(1, 1, z) is a right triangle with right angle at C.",
   "CA = 2î − ĵ − (2 + z)k̂, CB = −î + 2ĵ + (1 − z)k̂. CA·CB = 0 ⇒ −2 − 2 − (2 + z)(1 − z) = 0 ⇒ z² + z − 6 = 0 ⇒ z = 2 or z = −3.", diff="medium"),
 L(14, "14.2", 7, "", 274, "14.2", "If â and b̂ are unit vectors and 2θ is the angle between them, show that sin θ = ½|â − b̂|.",
   "|â − b̂|² = â·â − 2â·b̂ + b̂·b̂ = 1 − 2cos 2θ + 1 = 2(1 − cos 2θ) = 2(2 sin²θ) = 4 sin²θ. "
   "Since 0 ≤ 2θ ≤ π, sin θ ≥ 0, so |â − b̂| = 2 sin θ, i.e. sin θ = ½|â − b̂|.", kind="descriptive"),
 S(14, "14.2", 8, "", 274, "14.2", "If |a + b| = |a − b|, then show that a and b are perpendicular.",
   "Square: |a|² + 2a·b + |b|² = |a|² − 2a·b + |b|² ⇒ 4a·b = 0 ⇒ a·b = 0, so (for non-zero a, b) a ⊥ b.", diff="medium"),
 L(14, "14.2", 9, "i", 274, "14.2", "Show that the vectors 3î − 2ĵ + k̂, î − 3ĵ + 5k̂ and 2î + ĵ − 4k̂ form a right triangle.",
   "Let a = 3î − 2ĵ + k̂, b = î − 3ĵ + 5k̂, c = 2î + ĵ − 4k̂. b + c = 3î − 2ĵ + k̂ = a, so the three vectors form a triangle. "
   "a·c = 6 − 2 − 4 = 0, so a ⊥ c: the triangle is right-angled. (Check: |a|² + |c|² = 14 + 21 = 35 = |b|².)", kind="descriptive"),
 L(14, "14.2", 10, "", 274, "14.2", "Prove that the cos(α + β) = cos α cos β − sin α sin β.",
   "In the xy-plane take unit vectors OA = cos α î + sin α ĵ (making angle α with the x-axis) and OB = cos β î − sin β ĵ "
   "(making angle β below the x-axis). The angle AOB = α + β. OA·OB = |OA||OB| cos(α + β) = cos(α + β). "
   "In components OA·OB = cos α cos β − sin α sin β. Hence cos(α + β) = cos α cos β − sin α sin β.", kind="descriptive"),
 L(14, "14.2", 11, "i", 274, "14.2", _C11 + "b = c cos A + a cos C.",
   _C11A + "b = −(a + c); dot with b: b² = −a·b − c·b = ab cos C + bc cos A. Divide by b: b = c cos A + a cos C.", kind="descriptive"),
 L(14, "14.2", 11, "ii", 274, "14.2", _C11 + "c = a cos B + b cos A.",
   _C11A + "c = −(a + b); dot with c: c² = −a·c − b·c = ca cos B + bc cos A. Divide by c: c = a cos B + b cos A.", kind="descriptive"),
 L(14, "14.2", 11, "iii", 274, "14.2", _C11 + "b² = c² + a² − 2ca cos B.",
   _C11A + "b = −(a + c) ⇒ b·b = (a + c)·(a + c) ⇒ b² = a² + c² + 2c·a = c² + a² − 2ca cos B.", kind="descriptive"),
 L(14, "14.2", 11, "iv", 274, "14.2", _C11 + "c² = a² + b² − 2ab cos C.",
   _C11A + "c = −(a + b) ⇒ c·c = (a + b)·(a + b) ⇒ c² = a² + b² + 2a·b = a² + b² − 2ab cos C.", kind="descriptive"),
 L(14, "14.2", 12, "", 274, "14.2", "Show that for any vectors a and b, ||a| − |b|| ≤ |a + b| ≤ |a| + |b|.",
   "|a + b|² = |a|² + 2a·b + |b|², and a·b = |a||b| cos θ with −|a||b| ≤ a·b ≤ |a||b|. "
   "Upper: |a + b|² ≤ |a|² + 2|a||b| + |b|² = (|a| + |b|)² ⇒ |a + b| ≤ |a| + |b|. "
   "Lower: |a + b|² ≥ |a|² − 2|a||b| + |b|² = (|a| − |b|)² ⇒ |a + b| ≥ ||a| − |b||. Together ||a| − |b|| ≤ |a + b| ≤ |a| + |b|.", kind="descriptive"),
 D(14, "14.2", 13, "", "14.2", "Find the work done when a constant force F = 2î + 5ĵ + 3k̂ moves an object from P₁(2, −3, 1) to P₂(7, 5, 3)."),
 S(14, "14.2", 14, "", 274, "14.2", "A particle, acted by constant forces F₁ = 3î + 4ĵ − 3k̂ and F₂ = î + 4ĵ − k̂, is displaced from A(2, 1, 3) to B(5, 4, 4). Find the work done.",
   "F = F₁ + F₂ = 4î + 8ĵ − 4k̂; d = AB = 3î + 3ĵ + k̂; W = F·d = 12 + 24 − 4 = 32 units."),
 S(14, "14.2", 15, "", 274, "14.2", "A particle is displaced from the point A(5, −5, −7) to the point B(6, 2, −2) under the action of constant forces defined by 10î − ĵ + 11k̂, 4î + 5ĵ + 9k̂ and −2î + ĵ − 9k̂. Show that the total work done by the force is 102 units.",
   "F = (10 + 4 − 2)î + (−1 + 5 + 1)ĵ + (11 + 9 − 9)k̂ = 12î + 5ĵ + 11k̂; d = AB = î + 7ĵ + 5k̂; W = 12 + 35 + 55 = 102 units.", diff="medium"),
 S(14, "14.2", 16, "", 274, "14.2", "A force of magnitude 6 units acting parallel to 4î + 3ĵ − k̂ displace the point of application from A(2, −1, 3) to B(7, 3, 2). Find the work done.",
   "F = 6(4î + 3ĵ − k̂)/√26; d = AB = 5î + 4ĵ − k̂; W = 6(20 + 12 + 1)/√26 = 198/√26 = 99√26/13 ≈ 38.8 units.", diff="medium"),
 # Exercise 14.3 (p. 281-282)
 S(14, "14.3", 1, "i", 281, "14.3", "Compute the cross product a × b and b × a. Check your answer by showing that each a and b are perpendicular to a × b and b × a: a = 2î + ĵ − k̂, b = î − ĵ + k̂.",
   "a × b = |î ĵ k̂; 2 1 −1; 1 −1 1| = (1 − 1)î − (2 + 1)ĵ + (−2 − 1)k̂ = −3ĵ − 3k̂; b × a = 3ĵ + 3k̂. "
   "a·(a × b) = 0 − 3 + 3 = 0, b·(a × b) = 0 + 3 − 3 = 0 (so also ⊥ b × a).", diff="medium"),
 S(14, "14.3", 1, "ii", 281, "14.3", "Compute the cross product a × b and b × a. Check your answer by showing that each a and b are perpendicular to a × b and b × a: a = î + 3ĵ + 2k̂, b = 2î − ĵ + k̂.",
   "a × b = |î ĵ k̂; 1 3 2; 2 −1 1| = (3 + 2)î − (1 − 4)ĵ + (−1 − 6)k̂ = 5î + 3ĵ − 7k̂; b × a = −5î − 3ĵ + 7k̂. "
   "a·(a × b) = 5 + 9 − 14 = 0, b·(a × b) = 10 − 3 − 7 = 0.", diff="medium"),
 S(14, "14.3", 1, "iii", 281, "14.3", "Compute the cross product a × b and b × a. Check your answer by showing that each a and b are perpendicular to a × b and b × a: a = 2î − 2ĵ + k̂, b = −î + ĵ + 3k̂.",
   "a × b = |î ĵ k̂; 2 −2 1; −1 1 3| = (−6 − 1)î − (6 + 1)ĵ + (2 − 2)k̂ = −7î − 7ĵ; b × a = 7î + 7ĵ. "
   "a·(a × b) = −14 + 14 = 0, b·(a × b) = 7 − 7 = 0.", diff="medium"),
 S(14, "14.3", 1, "iv", 281, "14.3", "Compute the cross product a × b and b × a. Check your answer by showing that each a and b are perpendicular to a × b and b × a: a = −4î + ĵ − 2k̂, b = 2î + ĵ + k̂.",
   "a × b = |î ĵ k̂; −4 1 −2; 2 1 1| = (1 + 2)î − (−4 + 4)ĵ + (−4 − 2)k̂ = 3î − 6k̂; b × a = −3î + 6k̂. "
   "a·(a × b) = −12 + 12 = 0, b·(a × b) = 6 − 6 = 0.", diff="medium"),
 L(14, "14.3", 2, "i", 281, "14.3", "Find a unit vector perpendicular to the plane containing a and b. Also find sine of the angle between them: a = î + 6ĵ − 3k̂, b = 2î + ĵ + 3k̂.",
   "a × b = |î ĵ k̂; 1 6 −3; 2 1 3| = (18 + 3)î − (3 + 6)ĵ + (1 − 12)k̂ = 21î − 9ĵ − 11k̂; |a × b| = √643. "
   "Unit vector n̂ = ±(21î − 9ĵ − 11k̂)/√643. |a| = √46, |b| = √14, so sin θ = √643/√644."),
 L(14, "14.3", 2, "ii", 281, "14.3", "Find a unit vector perpendicular to the plane containing a and b. Also find sine of the angle between them: a = −î − ĵ − k̂, b = 2î − 3ĵ + 4k̂.",
   "a × b = |î ĵ k̂; −1 −1 −1; 2 −3 4| = (−4 − 3)î − (−4 + 2)ĵ + (3 + 2)k̂ = −7î + 2ĵ + 5k̂; |a × b| = √78. "
   "n̂ = ±(−7î + 2ĵ + 5k̂)/√78. |a| = √3, |b| = √29, so sin θ = √78/√87."),
 L(14, "14.3", 2, "iii", 281, "14.3", "Find a unit vector perpendicular to the plane containing a and b. Also find sine of the angle between them: a = î + ĵ + k̂, b = î − ĵ − k̂.",
   "a × b = |î ĵ k̂; 1 1 1; 1 −1 −1| = (−1 + 1)î − (−1 − 1)ĵ + (−1 − 1)k̂ = 2ĵ − 2k̂; |a × b| = 2√2. "
   "n̂ = ±(ĵ − k̂)/√2. |a| = |b| = √3, so sin θ = 2√2/3."),
 L(14, "14.3", 2, "iv", 281, "14.3", "Find a unit vector perpendicular to the plane containing a and b. Also find sine of the angle between them: a = 5î + ĵ − 3k̂, b = −2î + 4ĵ + k̂.",
   "a × b = |î ĵ k̂; 5 1 −3; −2 4 1| = (1 + 12)î − (5 − 6)ĵ + (20 + 2)k̂ = 13î + ĵ + 22k̂; |a × b| = √654. "
   "n̂ = ±(13î + ĵ + 22k̂)/√654. |a| = √35, |b| = √21, so sin θ = √654/√735."),
 L(14, "14.3", 3, "i", 282, "14.3", "Find the area of the triangle, formed by the points P(2, 3, 5); Q(1, 2, 0); R(4, 1, 2).",
   "PQ = −î − ĵ − 5k̂, PR = 2î − 2ĵ − 3k̂. PQ × PR = |î ĵ k̂; −1 −1 −5; 2 −2 −3| = (3 − 10)î − (3 + 10)ĵ + (2 + 2)k̂ = −7î − 13ĵ + 4k̂. "
   "|PQ × PR| = √(49 + 169 + 16) = √234 = 3√26. Area = ½ × 3√26 = 3√26/2 square units."),
 L(14, "14.3", 3, "ii", 282, "14.3", "Find the area of the triangle, formed by the points P(0, 0, 1); Q(2, −1, 2); R(−1, 3, 2).",
   "PQ = 2î − ĵ + k̂, PR = −î + 3ĵ + k̂. PQ × PR = |î ĵ k̂; 2 −1 1; −1 3 1| = (−1 − 3)î − (2 + 1)ĵ + (6 − 1)k̂ = −4î − 3ĵ + 5k̂. "
   "|PQ × PR| = √50 = 5√2. Area = 5√2/2 square units."),
 L(14, "14.3", 4, "i", 282, "14.3", "Find the area of a parallelogram, whose vertices are: A(1, 1, 1); B(4, 2, 3); C(5, 6, 7); D(2, 5, 5).",
   "AB = 3î + ĵ + 2k̂ = DC and AD = î + 4ĵ + 4k̂ = BC (so ABCD is a parallelogram). "
   "AB × AD = |î ĵ k̂; 3 1 2; 1 4 4| = (4 − 8)î − (12 − 2)ĵ + (12 − 1)k̂ = −4î − 10ĵ + 11k̂. Area = |AB × AD| = √(16 + 100 + 121) = √237 square units."),
 L(14, "14.3", 4, "ii", 282, "14.3", "Find the area of a parallelogram, whose vertices are: A(4, 5, 6); B(1, 3, 2); C(−2, 0, 1); D(1, 2, 5).",
   "AB = −3î − 2ĵ − 4k̂ = DC and AD = −3î − 3ĵ − k̂ = BC. "
   "AB × AD = |î ĵ k̂; −3 −2 −4; −3 −3 −1| = (2 − 12)î − (3 − 12)ĵ + (9 − 6)k̂ = −10î + 9ĵ + 3k̂. Area = √(100 + 81 + 9) = √190 square units."),
 S(14, "14.3", 5, "", 282, "14.3", "If the cross product of the vectors u = 7î − 4ĵ + 5k̂ and v = aî − bĵ + 3k̂ is zero, then find the values of a and b.",
   "u × v = 0 ⇒ u ∥ v ⇒ a/7 = −b/(−4) = 3/5 ⇒ a = 21/5, b = 12/5.", diff="medium"),
 S(14, "14.3", 6, "i", 282, "14.3", "Which vectors, if any, are perpendicular or parallel: u = 5î − ĵ + k̂; v = ĵ − 5k̂; w = −15î + 3ĵ − 3k̂.",
   "w = −3u, so u ∥ w (u × w = 0). u·v = −1 − 5 = −6, v·w = 3 + 15 = 18, u·w = −81: no two are perpendicular; v is parallel to neither.", diff="medium"),
 S(14, "14.3", 6, "ii", 282, "14.3", "Which vectors, if any, are perpendicular or parallel: u = î + 2ĵ − k̂; v = −î + ĵ + k̂; w = −(π/2)î − πĵ + (π/2)k̂.",
   "w = −(π/2)u, so u ∥ w. u·v = −1 + 2 − 1 = 0 ⇒ u ⊥ v; v·w = π/2 − π + π/2 = 0 ⇒ v ⊥ w.", diff="medium"),
 S(14, "14.3", 7, "i", 282, "14.3", "Use the definition of cross product, for any vectors u, v, w and scalar k, prove that u × (−u) = 0.",
   "With u = u₁î + u₂ĵ + u₃k̂: u × (−u) = |î ĵ k̂; u₁ u₂ u₃; −u₁ −u₂ −u₃| = (−u₂u₃ + u₃u₂)î − (−u₁u₃ + u₃u₁)ĵ + (−u₁u₂ + u₂u₁)k̂ = 0 "
   "(the last two rows are proportional).", diff="medium", ),
 S(14, "14.3", 7, "ii", 282, "14.3", "Use the definition of cross product, for any vectors u, v, w and scalar k, prove that u × v = −v × u.",
   "u × v = (u₂v₃ − u₃v₂)î − (u₁v₃ − u₃v₁)ĵ + (u₁v₂ − u₂v₁)k̂. v × u = (v₂u₃ − v₃u₂)î − (v₁u₃ − v₃u₁)ĵ + (v₁u₂ − v₂u₁)k̂, "
   "each component the negative of the one above, so u × v = −v × u (interchanging two rows changes the sign of the determinant).", diff="medium"),
 L(14, "14.3", 7, "iii", 282, "14.3", "Use the definition of cross product, for any vectors u, v, w and scalar k, prove that u × (kv) = (ku) × v = k(u × v).",
   "u × (kv) = |î ĵ k̂; u₁ u₂ u₃; kv₁ kv₂ kv₃| = (ku₂v₃ − ku₃v₂)î − (ku₁v₃ − ku₃v₁)ĵ + (ku₁v₂ − ku₂v₁)k̂ = k(u × v). "
   "Likewise (ku) × v = |î ĵ k̂; ku₁ ku₂ ku₃; v₁ v₂ v₃| = k(u × v). Hence u × (kv) = (ku) × v = k(u × v).", kind="descriptive"),
 L(14, "14.3", 7, "iv", 282, "14.3", "Use the definition of cross product, for any vectors u, v, w and scalar k, prove that u × (v + w) = (u × v) + (u × w).",
   "u × (v + w) = |î ĵ k̂; u₁ u₂ u₃; v₁ + w₁ v₂ + w₂ v₃ + w₃|. The î component is u₂(v₃ + w₃) − u₃(v₂ + w₂) = (u₂v₃ − u₃v₂) + (u₂w₃ − u₃w₂), "
   "and the ĵ, k̂ components split the same way, so the determinant is |î ĵ k̂; u₁ u₂ u₃; v₁ v₂ v₃| + |î ĵ k̂; u₁ u₂ u₃; w₁ w₂ w₃| = (u × v) + (u × w).", kind="descriptive"),
 L(14, "14.3", 8, "", 282, "14.3", "Prove that: a × (b + c) + b × (c + a) + c × (a + b) = 0.",
   "By the distributive law the left side = a × b + a × c + b × c + b × a + c × a + c × b = (a × b + b × a) + (a × c + c × a) + (b × c + c × b). "
   "Since b × a = −a × b etc., each bracket is 0, so the sum is 0.", kind="descriptive"),
 L(14, "14.3", 9, "", 282, "14.3", "If a + b + c = 0, then prove that a × b = b × c = c × a.",
   "Cross a + b + c = 0 with a on the left: a × a + a × b + a × c = 0 ⇒ a × b = −a × c = c × a. "
   "Cross with b: b × a + b × b + b × c = 0 ⇒ b × c = −b × a = a × b. Hence a × b = b × c = c × a.", kind="descriptive"),
 L(14, "14.3", 10, "", 282, "14.3", "Prove that: sin(α − β) = sin α cos β − cos α sin β.",
   "(The book prints + on the right; the identity is with −.) In the xy-plane take unit vectors OA = cos α î + sin α ĵ and OB = cos β î + sin β ĵ "
   "(angles α > β with the x-axis), so the angle from OB to OA is α − β, anticlockwise. OB × OA = |OB||OA| sin(α − β) k̂ = sin(α − β) k̂. "
   "In components OB × OA = |î ĵ k̂; cos β sin β 0; cos α sin α 0| = (sin α cos β − cos α sin β)k̂. Comparing, sin(α − β) = sin α cos β − cos α sin β.", kind="descriptive"),
 D(14, "14.3", 11, "", "14.3", "Show that |a × b|² = |a|²|b|² − (a·b)²."),
 S(14, "14.3", 12, "", 282, "14.3", "Use the definition of cross product, prove that for any vectors u and v (u + v) × (u − v) = −2(u × v).",
   "(u + v) × (u − v) = u × u − u × v + v × u − v × v = 0 − u × v − u × v − 0 = −2(u × v) (using u × u = 0, v × u = −u × v).", diff="medium"),
 L(14, "14.3", 13, "", 282, "14.3", "Find the moment about the point M(1, −3, 3) of the force represented by AB, where the coordinates of points A(4, 3, −1) and B(−1, 3, 7) are given.",
   "F = AB = −5î + 0ĵ + 8k̂; r = MA = 3î + 6ĵ − 4k̂. Moment = r × F = |î ĵ k̂; 3 6 −4; −5 0 8| = (48 − 0)î − (24 − 20)ĵ + (0 + 30)k̂ = 48î − 4ĵ + 30k̂. "
   "Magnitude = √(2304 + 16 + 900) = √3220 = 2√805."),
 S(14, "14.3", 14, "", 282, "14.3", "A force F = 6î + 4ĵ − 4k̂ is applied at the point A(1, −1, 2). Find the moment of the force about the point B(3, −2, 3).",
   "r = BA = −2î + ĵ − k̂. r × F = |î ĵ k̂; −2 1 −1; 6 4 −4| = (−4 + 4)î − (8 + 6)ĵ + (−8 − 6)k̂ = −14ĵ − 14k̂ (magnitude 14√2).", diff="medium"),
 S(14, "14.3", 15, "", 282, "14.3", "Given a force F = 2î + ĵ − 3k̂ acting at a point A(1, −2, 1). Find the moment of F about the point B(2, 0, −2).",
   "r = BA = −î − 2ĵ + 3k̂. r × F = |î ĵ k̂; −1 −2 3; 2 1 −3| = (6 − 3)î − (3 − 6)ĵ + (−1 + 4)k̂ = 3î + 3ĵ + 3k̂ (magnitude 3√3).", diff="medium"),
 S(14, "14.3", 16, "", 282, "14.3", "A force F = −2î + ĵ − 3k̂ is applied at P(−1, −3, 2). Find its moment about the point Q(4, 2, 2).",
   "r = QP = −5î − 5ĵ + 0k̂. r × F = |î ĵ k̂; −5 −5 0; −2 1 −3| = (15 − 0)î − (15 − 0)ĵ + (−5 − 10)k̂ = 15î − 15ĵ − 15k̂ (magnitude 15√3).", diff="medium"),
 # Exercise 14.4 (p. 289-290) - removed (14.4)
 S(14, "14.4", 1, "i", 289, "14.4", _V4 + "u = 3î + 2k̂; v = î + 2ĵ + k̂; w = −ĵ + 4k̂.",
   "V = |u·(v × w)| = |3 0 2; 1 2 1; 0 −1 4| = 3(8 + 1) − 0 + 2(−1 − 0) = 25 cubic units."),
 S(14, "14.4", 1, "ii", 289, "14.4", _V4 + "u = î − 4ĵ − k̂; v = î − ĵ − 2k̂; w = 2î − 3ĵ + k̂.",
   "|1 −4 −1; 1 −1 −2; 2 −3 1| = 1(−1 − 6) + 4(1 + 4) − 1(−3 + 2) = −7 + 20 + 1 = 14, so V = 14 cubic units."),
 S(14, "14.4", 1, "iii", 289, "14.4", _V4 + "u = î − 2ĵ + 3k̂; v = 2î − ĵ − k̂; w = ĵ + k̂.",
   "|1 −2 3; 2 −1 −1; 0 1 1| = 1(−1 + 1) + 2(2 − 0) + 3(2 − 0) = 10, so V = 10 cubic units."),
 L(14, "14.4", 2, "", 289, "14.4", "Verify that a·b × c = b·c × a = c·a × b if a = 3î − ĵ + 5k̂; b = 4î + 3ĵ − 2k̂ and c = 2î + 5ĵ + k̂.",
   "b × c = |î ĵ k̂; 4 3 −2; 2 5 1| = 13î − 8ĵ + 14k̂, a·(b × c) = 39 + 8 + 70 = 117. "
   "c × a = |î ĵ k̂; 2 5 1; 3 −1 5| = 26î − 7ĵ − 17k̂, b·(c × a) = 104 − 21 + 34 = 117. "
   "a × b = |î ĵ k̂; 3 −1 5; 4 3 −2| = −13î + 26ĵ + 13k̂, c·(a × b) = −26 + 130 + 13 = 117. All equal 117, verified."),
 S(14, "14.4", 3, "", 289, "14.4", "Prove that the vectors î − 2ĵ + 3k̂, −2î + 3ĵ − 4k̂ and î − 3ĵ + 5k̂ are coplanar.",
   "|1 −2 3; −2 3 −4; 1 −3 5| = 1(15 − 12) + 2(−10 + 4) + 3(6 − 3) = 3 − 12 + 9 = 0; the scalar triple product is 0, so they are coplanar.", diff="medium"),
 S(14, "14.4", 4, "i", 289, "14.4", "Find the constant α such that the vectors are coplanar: î − ĵ + k̂, î − 2ĵ − 3k̂ and 3î − αĵ + 5k̂.",
   "|1 −1 1; 1 −2 −3; 3 −α 5| = 1(−10 − 3α) + 1(5 + 9) + 1(−α + 6) = 10 − 4α = 0 ⇒ α = 5/2.", diff="medium"),
 S(14, "14.4", 4, "ii", 289, "14.4", "Find the constant α such that the vectors are coplanar: î − 2αĵ − k̂, î − 2ĵ + 2k̂ and αî − 2ĵ + k̂.",
   "|1 −2α −1; 1 −2 2; α −2 1| = 1(−2 + 4) + 2α(1 − 2α) − 1(−2 + 2α) = 4 − 4α² = 0 ⇒ α = ±1.", diff="medium"),
 L(14, "14.4", 5, "", 289, "14.4", "Prove that the points whose position vectors are A(−6î + 3ĵ + 2k̂), B(3î − 2ĵ + 4k̂), C(5î + 7ĵ + 3k̂), D(−13î + 17ĵ − k̂) are coplanar.",
   "AB = 9î − 5ĵ + 2k̂, AC = 11î + 4ĵ + k̂, AD = −7î + 14ĵ − 3k̂. [AB AC AD] = |9 −5 2; 11 4 1; −7 14 −3| "
   "= 9(−12 − 14) + 5(−33 + 7) + 2(154 + 28) = −234 − 130 + 364 = 0, so A, B, C, D are coplanar.", kind="descriptive"),
 S(14, "14.4", 6, "a)(i", 289, "14.4", "Find the value of 2î × 2ĵ · k̂.", "2î × 2ĵ · k̂ = 4(î × ĵ)·k̂ = 4k̂·k̂ = 4."),
 S(14, "14.4", 6, "a)(ii", 289, "14.4", "Find the value of 3ĵ · k̂ × î.", "3ĵ·(k̂ × î) = 3ĵ·ĵ = 3."),
 S(14, "14.4", 6, "a)(iii", 289, "14.4", "Find the value of [k̂ î ĵ].", "[k̂ î ĵ] = k̂·(î × ĵ) = k̂·k̂ = 1."),
 S(14, "14.4", 6, "a)(iv", 289, "14.4", "Find the value of [î î k̂].", "[î î k̂] = î·(î × k̂) = î·(−ĵ) = 0 (two equal vectors)."),
 L(14, "14.4", 6, "b", 289, "14.4", "Prove that u·(v × w) + v·(w × u) + w·(u × v) = 3u·(v × w).",
   "The scalar triple product is unchanged by a cyclic change of the vectors: v·(w × u) = |v₁ v₂ v₃; w₁ w₂ w₃; u₁ u₂ u₃|, which is "
   "|u₁ u₂ u₃; v₁ v₂ v₃; w₁ w₂ w₃| after two row interchanges (sign changes twice), so v·(w × u) = u·(v × w); likewise w·(u × v) = u·(v × w). "
   "Hence the sum = 3u·(v × w).", kind="descriptive"),
 L(14, "14.4", 7, "i", 289, "14.4", _T7 + "(0, 1, 2), (3, 2, 1), (1, 2, 1) and (5, 5, 6).",
   "With A(0, 1, 2): AB = 3î + ĵ − k̂, AC = î + ĵ − k̂, AD = 5î + 4ĵ + 4k̂. [AB AC AD] = |3 1 −1; 1 1 −1; 5 4 4| = 3(4 + 4) − 1(4 + 5) − 1(4 − 5) = 16. "
   "Volume = 16/6 = 8/3 cubic units."),
 L(14, "14.4", 7, "ii", 289, "14.4", _T7 + "(2, 1, 8), (3, 2, 9), (2, 1, 4) and (3, 3, 10).",
   "With A(2, 1, 8): AB = î + ĵ + k̂, AC = −4k̂, AD = î + 2ĵ + 2k̂. [AB AC AD] = |1 1 1; 0 0 −4; 1 2 2| = 1(0 + 8) − 1(0 + 4) + 1(0 − 0) = 4. "
   "Volume = 4/6 = 2/3 cubic units."),
 L(14, "14.4", 8, "", 289, "14.4", "Prove that the points whose position vectors are A(3î + 2ĵ − k̂), B(î − 2ĵ + k̂), C(6î + 4ĵ − 2k̂), D(9î + 6ĵ − 3k̂) are coplanar.",
   "AB = −2î − 4ĵ + 2k̂, AC = 3î + 2ĵ − k̂, AD = 6î + 4ĵ − 2k̂ = 2AC. [AB AC AD] = |−2 −4 2; 3 2 −1; 6 4 −2| = 0 (rows 2 and 3 proportional; "
   "expanding: −2(−4 + 4) + 4(−6 + 6) + 2(12 − 12) = 0). So A, B, C, D are coplanar.", kind="descriptive"),
 L(14, "14.4", 9, "", 290 - 1, "14.4", "Prove that for any three non-zero vector u, v and w (u + v)·[(v + w) × (w + u)] = 2[u v w].",
   "(v + w) × (w + u) = v × w + v × u + w × w + w × u = v × w + v × u + w × u. "
   "Dot with u + v: u·(v × w) + u·(v × u) + u·(w × u) + v·(v × w) + v·(v × u) + v·(w × u). A triple product with a repeated vector is 0, "
   "so this is u·(v × w) + v·(w × u) = [u v w] + [v w u] = 2[u v w].", kind="descriptive"),
 L(14, "14.4", 10, "", 289, "14.4", "Consider a parallelepiped determined by the vector u = 2î + 4ĵ − 3k̂, v = 5î − 3ĵ + 6k̂ and w = 4î − 7ĵ − 2k̂. If the base of the parallelepiped is define by the vectors u and v then find the height of the parallelepiped.",
   "u × v = |î ĵ k̂; 2 4 −3; 5 −3 6| = (24 − 9)î − (12 + 15)ĵ + (−6 − 20)k̂ = 15î − 27ĵ − 26k̂; base area = |u × v| = √(225 + 729 + 676) = √1630. "
   "Volume = |w·(u × v)| = |60 + 189 + 52| = 301. Height = 301/√1630 ≈ 7.46 units."),
 S(14, "14.4", 11, "", 289, "14.4", "A mechanic applies a force of 50 pounds along the positive x-axis on a wrench connected to a bolt. The pivot point of the wrench is at the origin (0, 0, 0), and the force is applied at the point (0 ft, 2 ft, 3 ft). Determine the torque produced by this force about the pivot point.",
   "r = 2ĵ + 3k̂, F = 50î. τ = r × F = |î ĵ k̂; 0 2 3; 50 0 0| = 0î − (0 − 150)ĵ + (0 − 100)k̂ = 150ĵ − 100k̂ pound-feet (magnitude 50√13 ≈ 180.3).", diff="medium"),
 S(14, "14.4", 12, "", 290, "14.4", "A drone flies from point (1, 2, 5) to point (4, 6, 9), with each unit representing a meter. What is the magnitude of the displacement the drone experienced during this flight?",
   "d = 3î + 4ĵ + 4k̂; |d| = √(9 + 16 + 16) = √41 ≈ 6.40 m."),
 S(14, "14.4", 13, "", 290, "14.4", "The vector u = 50î + 75ĵ + 65k̂ shows how many belts, pants, and shirts were sold at a store. The vector w = 1500î + 3500ĵ + 3000k̂ shows the price (in rupees) of each item. Find u·w and explain what the result tells us in real life.",
   "u·w = 50 × 1500 + 75 × 3500 + 65 × 3000 = 75000 + 262500 + 195000 = Rs 532500: the total revenue (money taken) from the sales of all the items."),
 S(14, "14.4", 14, "", 290, "14.4", "A force F = (20, −10, 30) N is applied at a point P(2, −1, 4) in 3D space. The pivot point is at M(1, 2, −3). Calculate the torque produced by this force about the pivot point M.",
   "r = MP = î − 3ĵ + 7k̂. τ = r × F = |î ĵ k̂; 1 −3 7; 20 −10 30| = (−90 + 70)î − (30 − 140)ĵ + (−10 + 60)k̂ = −20î + 110ĵ + 50k̂ N m.", diff="medium"),
 S(14, "14.4", 15, "a", 290, "14.4", _F15 + "Represent the monthly sales quantities and the profit per unit as vectors.",
   "Quantities q = [500, 300, 200] = 500î + 300ĵ + 200k̂; profit per unit p = [500, 400, 2000] = 500î + 400ĵ + 2000k̂."),
 S(14, "14.4", 15, "b", 290, "14.4", _F15 + "Calculate the total monthly profit using vector operations.",
   "Total profit = q·p = 500 × 500 + 300 × 400 + 200 × 2000 = 250000 + 120000 + 400000 = Rs 770000."),
]

globals().update(split(ITEMS))
