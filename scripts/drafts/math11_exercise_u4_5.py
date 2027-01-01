# -*- coding: utf-8 -*-
"""Class 11 Mathematics (Punjab) - the book's exercises, units 4-5 (Ex 4.1, 4.2, 4.3, 5.1, 5.2). See math11_exercise_helpers.py.
Nothing left out: every question and sub-part of the five exercises is here.
Duplicates (D): Ex 4.1 Q4(i), Ex 4.2 Q3(ix), Ex 4.2 Q7, Ex 5.1 Q3 (the bank writes the denominator as x² − 1 = (x + 1)(x − 1)).
Not marked duplicate: Ex 4.2 Q3(iv) (Vandermonde in x, y, z; the bank has the same identity in a, b, c).
Sections: Ex 4.1 -> 4.2; Ex 4.2 Q1-Q8 -> 4.4, Q9 -> 4.5, Q10 (transpose of a product) -> 4.2; Ex 4.3 Q1 (inverse by row operations)
-> 4.6, Q2 (rank) -> 4.7, Q3-Q4 (Cramer / inversion) -> 4.8, Q5 (echelon / reduced echelon) -> 4.8R, Q6 (homogeneous) -> 4.9,
Q7-Q11 (transformations, coding) -> 4.10. ALP 2026-27 removes Ex 4.3 Q1, Q2, Q5-Q11; unit 5 has no removals.
Ex 4.3 Q10: the book gives no number for a space, so the message is coded without spaces, with 27 (blank, as in Q11)
padding the last column (noted in the answer). Several answers have fractions (Ex 4.3 Q3(ii), Q5); each was checked by substitution.
All answers were worked and checked with sympy, then compared with the book's answer key (p. 291+); they agree
(the key lists the Ex 4.2 Q8 answer under "9", and pads the Ex 4.3 Q10 message with 0)."""
exec(open("scripts/drafts/math11_exercise_helpers.py", encoding="utf-8").read())

_A41 = "A = [0 −1 2; 3 2 1; −1 0 4], B = [2 1 −1; 1 2 4; −1 2 1] and C = [1 0 −2; −1 5 0; 3 4 −1]"
_A413 = "A = [i 2i; 1 −i], B = [−i 1; 2i 1] and C = [2i 1; −i i]"
_A424 = "A = [1 2 −3; 0 −5 0; −2 −2 7] and B = [−5 −2 5; −3 −1 4; −2 −1 2]"

ITEMS = [
 # ---- Unit 4: Matrices and Determinants
 # Exercise 4.1 (p. 53)
 S(4, "4.1", 1, "i", 53, "4.2", "If A = [aᵢⱼ]₃ₓ₄, then show that I₃A = A.",
   "I₃ is 3 × 3 and A is 3 × 4, so I₃A is 3 × 4. Its (i, j) entry is Σₖ δᵢₖaₖⱼ = aᵢⱼ (δᵢₖ = 1 only when k = i). Hence I₃A = A."),
 S(4, "4.1", 1, "ii", 53, "4.2", "If A = [aᵢⱼ]₃ₓ₄, then show that AI₄ = A.",
   "A is 3 × 4 and I₄ is 4 × 4, so AI₄ is 3 × 4. Its (i, j) entry is Σₖ aᵢₖδₖⱼ = aᵢⱼ (δₖⱼ = 1 only when k = j). Hence AI₄ = A."),
 S(4, "4.1", 2, "i", 53, "4.2", f"If {_A41}, then find A − B.",
   "A − B = [0−2 −1−1 2+1; 3−1 2−2 1−4; −1+1 0−2 4−1] = [−2 −2 3; 2 0 −3; 0 −2 3]."),
 S(4, "4.1", 2, "ii", 53, "4.2", f"If {_A41}, then find B − C.",
   "B − C = [2−1 1−0 −1+2; 1+1 2−5 4−0; −1−3 2−4 1+1] = [1 1 1; 2 −3 4; −4 −2 2]."),
 S(4, "4.1", 2, "iii", 53, "4.2", f"If {_A41}, then find (A − B) − C.",
   "A − B = [−2 −2 3; 2 0 −3; 0 −2 3]; (A − B) − C = [−3 −2 5; 3 −5 −3; −3 −6 4]."),
 S(4, "4.1", 2, "iv", 53, "4.2", f"If {_A41}, then find A − (B − C).",
   "B − C = [1 1 1; 2 −3 4; −4 −2 2]; A − (B − C) = [−1 −2 1; 1 5 −3; 3 2 2]."),
 L(4, "4.1", 3, "i", 53, "4.2", f"If {_A413}, then show that (AB)C = A(BC).",
   "AB = [i(−i) + 2i(2i)  i + 2i; −i − i(2i)  1 − i] = [−3 3i; 2 − i 1 − i]. (AB)C = [−3(2i) + 3i(−i)  −3 + 3i(i); (2 − i)(2i) + (1 − i)(−i)  (2 − i) + (1 − i)i] = [3 − 6i −6; 1 + 3i 3]. "
   "BC = [−i(2i) + (−i)  −i + i; 2i(2i) − i  2i + i] = [2 − i 0; −4 − i 3i]. A(BC) = [i(2 − i) + 2i(−4 − i)  0 + 2i(3i); (2 − i) − i(−4 − i)  −i(3i)] = [3 − 6i −6; 1 + 3i 3]. Hence (AB)C = A(BC)."),
 L(4, "4.1", 3, "ii", 53, "4.2", f"If {_A413}, then show that A(B + C) = AB + AC.",
   "B + C = [i 2; i 1 + i]. A(B + C) = [i(i) + 2i(i)  2i + 2i(1 + i); i − i(i)  2 − i(1 + i)] = [−3 −2 + 4i; 1 + i 3 − i]. "
   "AB = [−3 3i; 2 − i 1 − i], AC = [i(2i) + 2i(−i)  i + 2i(i); 2i + (−i)(−i)  1 + (−i)(i)] = [0 −2 + i; −1 + 2i 2]. AB + AC = [−3 −2 + 4i; 1 + i 3 − i]. Hence A(B + C) = AB + AC."),
 D(4, "4.1", 4, "i", "4.2", "If A and B are square matrices of the same order, explain why in general (A + B)² ≠ A² + 2AB + B²."),
 S(4, "4.1", 4, "ii", 53, "4.2", "If A and B are square matrices of the same order, then explain why in general (A − B)² ≠ A² − 2AB + B².",
   "(A − B)² = (A − B)(A − B) = A² − AB − BA + B². This equals A² − 2AB + B² only if BA = AB; matrix multiplication is not commutative in general, so (A − B)² ≠ A² − 2AB + B²."),
 S(4, "4.1", 4, "iii", 53, "4.2", "If A and B are square matrices of the same order, then explain why in general (A + B)(A − B) ≠ A² − B².",
   "(A + B)(A − B) = A² − AB + BA − B². This equals A² − B² only if BA = AB, which is not true in general (AB ≠ BA), so (A + B)(A − B) ≠ A² − B²."),
 L(4, "4.1", 5, "", 53, "4.2", "If A = [−1 2 3; 1 0 2; −3 5 3], then find A + Aᵗ, A − Aᵗ, AAᵗ, AᵗA and (Aᵗ)ᵗ.",
   "Aᵗ = [−1 1 −3; 2 0 5; 3 2 3]. A + Aᵗ = [−2 3 0; 3 0 7; 0 7 6] (symmetric). A − Aᵗ = [0 1 6; −1 0 −3; −6 3 0] (skew-symmetric). "
   "AAᵗ = [14 5 22; 5 5 3; 22 3 43]. AᵗA = [11 −17 −10; −17 29 21; −10 21 22]. (Aᵗ)ᵗ = A = [−1 2 3; 1 0 2; −3 5 3]."),
 L(4, "4.1", 6, "", 53, "4.2", "Solve the matrix equation A² − 5A + 4I − X = 0 if A = [2 0 1; 2 1 3; 1 −1 0].",
   "X = A² − 5A + 4I. A² = [5 −1 2; 9 −2 5; 0 −1 −2]; 5A = [10 0 5; 10 5 15; 5 −5 0]; 4I = [4 0 0; 0 4 0; 0 0 4]. "
   "X = [5 − 10 + 4  −1 − 0  2 − 5; 9 − 10  −2 − 5 + 4  5 − 15; 0 − 5  −1 + 5  −2 + 4] = [−1 −1 −3; −1 −3 −10; −5 4 2]."),
 S(4, "4.1", 7, "", 53, "4.2", "If A and B are two matrices such that AB = B and BA = A, show that A² + B² = A + B.",
   "A² = AA = A(BA) = (AB)A = BA = A. B² = BB = B(AB) = (BA)B = AB = B. Adding: A² + B² = A + B."),

 # Exercise 4.2 (p. 58-60)
 S(4, "4.2", 1, "i", 58, "4.4", "Evaluate the determinant |1 −2 −4; 3 −1 −3; −2 3 2|.",
   "Expanding by R₁: 1(−2 + 9) + 2(6 − 6) − 4(9 − 2) = 7 + 0 − 28 = −21."),
 L(4, "4.2", 1, "ii", 58, "4.4", "Evaluate the determinant |a+b a−b a; a a+b a−b; a−b a a+b|.",
   "C₁ + C₂ + C₃ → C₁: every entry of C₁ becomes 3a, so Δ = 3a|1 a−b a; 1 a+b a−b; 1 a a+b|. R₂ − R₁, R₃ − R₁: Δ = 3a|1 a−b a; 0 2b −b; 0 b b| = 3a(2b² + b²) = 9ab²."),
 S(4, "4.2", 1, "iii", 58, "4.4", "Evaluate the determinant |2x x x; y 2y y; z z 2z|.",
   "Take x, y, z out of R₁, R₂, R₃: Δ = xyz|2 1 1; 1 2 1; 1 1 2| = xyz[2(4 − 1) − 1(2 − 1) + 1(1 − 2)] = 4xyz."),
 S(4, "4.2", 2, "i", 58, "4.4", "Without expansion show that |7 8 9; 5 6 7; 2 3 4| = 0.",
   "R₁ − R₂ → R₁ gives (2, 2, 2) and R₂ − R₃ → R₂ gives (3, 3, 3). These rows are proportional (R₁ = (2/3)R₂), so the determinant is 0."),
 S(4, "4.2", 2, "ii", 58, "4.4", "Without expansion show that |5 6 −1; 2 2 0; 2 −8 10| = 0.",
   "C₃ = C₁ − C₂ (5 − 6 = −1, 2 − 2 = 0, 2 + 8 = 10). So C₃ − C₁ + C₂ → C₃ gives a column of zeros; hence the determinant is 0."),
 S(4, "4.2", 2, "iii", 58, "4.4", "Without expansion show that |−a 0 b; 0 a −c; c −b 0| = 0.",
   "bC₁ + cC₂ + aC₃ = (−ab + ab, ac − ac, bc − bc) = (0, 0, 0). So multiplying C₁ by b and then C₁ + (c/b)C₂ + (a/b)C₃ → C₁ gives bΔ = 0 with a zero column; hence Δ = 0."),
 S(4, "4.2", 2, "iv", 58, "4.4", "Without expansion show that |l m+n 1; m n+l 1; n l+m 1| = 0.",
   "C₂ + C₁ → C₂: every entry of C₂ becomes l + m + n. Take it out: (l + m + n)|l 1 1; m 1 1; n 1 1|, which has two identical columns, so it is 0."),
 S(4, "4.2", 2, "v", 58, "4.4", "Without expansion show that |2 1 3x; 2 3 9x; 3 5 15x| = 0.",
   "Take 3x out of C₃: 3x|2 1 1; 2 3 3; 3 5 5|. Now C₂ = C₃, so the determinant is 0."),
 L(4, "4.2", 2, "vi", 58, "4.4", "Without expansion show that |bc a a²; ca b b²; ab c c²| = |1 a² a³; 1 b² b³; 1 c² c³|.",
   "Multiply R₁, R₂, R₃ by a, b, c and divide by abc: LHS = (1/abc)|abc a² a³; abc b² b³; abc c² c³|. Take abc out of C₁: LHS = |1 a² a³; 1 b² b³; 1 c² c³| = RHS.", kind="descriptive"),
 S(4, "4.2", 3, "i", 58, "4.4", "Using properties of determinants, show that |3 5 0; 5 25 10; 7 25 1| = 25|3 1 0; 1 1 2; 7 5 1|.",
   "Take 5 out of C₂: 5|3 1 0; 5 5 10; 7 5 1|. Take 5 out of R₂: 25|3 1 0; 1 1 2; 7 5 1|. (Both sides equal −350.)"),
 L(4, "4.2", 3, "ii", 58, "4.4", "Using properties of determinants, show that |a+x a a; a a+x a; a a a+x| = x²(3a + x).",
   "C₁ + C₂ + C₃ → C₁: each entry becomes 3a + x; take it out: (3a + x)|1 a a; 1 a+x a; 1 a a+x|. R₂ − R₁, R₃ − R₁: (3a + x)|1 a a; 0 x 0; 0 0 x| = (3a + x)x² = x²(3a + x).", kind="descriptive"),
 L(4, "4.2", 3, "iii", 59, "4.4", "Using properties of determinants, show that |1 x yz; 1 y zx; 1 z xy| = |1 x x²; 1 y y²; 1 z z²|.",
   "Multiply R₁, R₂, R₃ by x, y, z and divide by xyz: LHS = (1/xyz)|x x² xyz; y y² xyz; z z² xyz|. Take xyz out of C₃: |x x² 1; y y² 1; z z² 1|. "
   "Interchange C₃ with C₂ and then with C₁ (two interchanges, sign unchanged): |1 x x²; 1 y y²; 1 z z²| = RHS.", kind="descriptive"),
 L(4, "4.2", 3, "iv", 59, "4.4", "Using properties of determinants, show that |1 x x²; 1 y y²; 1 z z²| = (x − y)(y − z)(z − x).",
   "R₂ − R₁, R₃ − R₁: |1 x x²; 0 y−x y²−x²; 0 z−x z²−x²|. Take (y − x) and (z − x) out: (y − x)(z − x)|1 y+x; 1 z+x| = (y − x)(z − x)(z − y) = (x − y)(y − z)(z − x).", kind="descriptive"),
 L(4, "4.2", 3, "v", 59, "4.4", "Using properties of determinants, show that |1 1 1; a+1 b+1 c+1; (a+1)² (b+1)² (c+1)²| = (a − b)(b − c)(c − a).",
   "R₃ − 2R₂ + R₁ → R₃: (a+1)² − 2(a+1) + 1 = a², etc. Then R₂ − R₁ → R₂ gives (a, b, c). So Δ = |1 1 1; a b c; a² b² c²|. C₂ − C₁, C₃ − C₁: |1 0 0; a b−a c−a; a² b²−a² c²−a²| = (b − a)(c − a)|1 1; b+a c+a| = (b − a)(c − a)(c − b) = (a − b)(b − c)(c − a).", kind="descriptive"),
 L(4, "4.2", 3, "vi", 59, "4.4", "Using properties of determinants, show that |a²+b² c² c²; a² b²+c² a²; b² b² c²+a²| = 4a²b²c².",
   "R₁ − R₂ − R₃ → R₁: (0, −2b², −2a²). Δ = |0 −2b² −2a²; a² b²+c² a²; b² b² c²+a²|. Expanding by R₁: 2b²[a²(c² + a²) − a²b²] − 2a²[a²b² − b²(b² + c²)] = 2a²b²(c² + a² − b²) − 2a²b²(a² − b² − c²) = 2a²b²(2c²) = 4a²b²c².", diff="hard", kind="descriptive"),
 L(4, "4.2", 3, "vii", 59, "4.4", "Using properties of determinants, show that |a b c; b+c c+a a+b; a+b b+c c+a| = a³ + b³ + c³ − 3abc.",
   "R₂ + R₁ → R₂: each entry a + b + c; take it out: (a + b + c)|a b c; 1 1 1; a+b b+c c+a|. R₃ − R₁ → R₃: (a + b + c)|a b c; 1 1 1; b c a|. "
   "Expand: a(a − c) − b(a − b) + c(c − b) = a² + b² + c² − ab − bc − ca. So Δ = (a + b + c)(a² + b² + c² − ab − bc − ca) = a³ + b³ + c³ − 3abc.", kind="descriptive"),
 L(4, "4.2", 3, "viii", 59, "4.4", "Using properties of determinants, show that |a+t a a; b b+t b; c c c+t| = t²(a + b + c + t).",
   "R₁ + R₂ + R₃ → R₁: each entry a + b + c + t; take it out: (a + b + c + t)|1 1 1; b b+t b; c c c+t|. C₂ − C₁, C₃ − C₁: (a + b + c + t)|1 0 0; b t 0; c 0 t| = t²(a + b + c + t).", kind="descriptive"),
 D(4, "4.2", 3, "ix", "4.4", "Show that |a−b−c  2a  2a; 2b  b−c−a  2b; 2c  2c  c−a−b| = (a + b + c)³."),
 L(4, "4.2", 3, "x", 59, "4.4", "Using properties of determinants, show that |y+z z+x x+y; x y z; x² y² z²| = (x + y + z)(x − y)(y − z)(z − x).",
   "R₁ + R₂ → R₁: each entry x + y + z; take it out: (x + y + z)|1 1 1; x y z; x² y² z²|. C₂ − C₁, C₃ − C₁: (x + y + z)(y − x)(z − x)|1 1; y+x z+x| = (x + y + z)(y − x)(z − x)(z − y) = (x + y + z)(x − y)(y − z)(z − x).", kind="descriptive"),
 L(4, "4.2", 3, "xi", 59, "4.4", "Using properties of determinants, show that |1 1 1; a²+1 b²+1 c²+1; a³+a b³+b c³+c| = (a − b)(b − c)(c − a)(ab + bc + ca − 1).",
   "R₂ − R₁ → R₂: (a², b², c²). Split R₃ = (a³, b³, c³) + (a, b, c): Δ = |1 1 1; a² b² c²; a³ b³ c³| + |1 1 1; a² b² c²; a b c|. "
   "First: C₂ − C₁, C₃ − C₁ and take (b − a)(c − a) out: (b − a)(c − a)|b+a c+a; b²+ab+a² c²+ca+a²| = (a − b)(b − c)(c − a)(ab + bc + ca). "
   "Second: R₂ ↔ R₃ gives −|1 1 1; a b c; a² b² c²| = −(a − b)(b − c)(c − a). Sum: (a − b)(b − c)(c − a)(ab + bc + ca − 1).", diff="hard", kind="descriptive"),
 L(4, "4.2", 3, "xii", 59, "4.4", "Using properties of determinants, show that |1+a 1 1; 1 1+b 1; 1 1 1+c| = abc + ab + bc + ca.",
   "Take a, b, c out of R₁, R₂, R₃: abc|1/a+1 1/a 1/a; 1/b 1/b+1 1/b; 1/c 1/c 1/c+1|. R₁ + R₂ + R₃ → R₁: each entry 1 + 1/a + 1/b + 1/c; take it out: abc(1 + 1/a + 1/b + 1/c)|1 1 1; 1/b 1/b+1 1/b; 1/c 1/c 1/c+1|. "
   "C₂ − C₁, C₃ − C₁: |1 0 0; 1/b 1 0; 1/c 0 1| = 1. So Δ = abc + bc + ca + ab.", kind="descriptive"),
 S(4, "4.2", 3, "xiii", 59, "4.4", "Using properties of determinants, show that |1 a a²−bc; 1 b b²−ca; 1 c c²−ab| = 0.",
   "Split C₃: Δ = |1 a a²; 1 b b²; 1 c c²| − |1 a bc; 1 b ca; 1 c ab|. By part (iii), |1 a bc; 1 b ca; 1 c ab| = |1 a a²; 1 b b²; 1 c c²|, so Δ = 0."),
 S(4, "4.2", 3, "xiv", 60, "4.4", "Using properties of determinants, show that |2x+3 x+2 x+a; 2x+5 x+3 x+b; 2x+7 x+4 x+c| = 0, where 2b = a + c.",
   "R₁ + R₃ − 2R₂ → R₁: (2x+3 + 2x+7 − 4x−10, x+2 + x+4 − 2x−6, a + c − 2b) = (0, 0, 0) since 2b = a + c. A zero row makes the determinant 0."),
 L(4, "4.2", 3, "xv", 60, "4.4", "Using properties of determinants, show that |a b c; c a b; b c a| = (a + b + c)(a + bω + cω²)(a + bω² + cω), where ω is an imaginary cube root of unity.",
   "C₁ + C₂ + C₃ → C₁ gives (a + b + c) in every row, so (a + b + c) is a factor. C₁ + ωC₂ + ω²C₃ → C₁ gives (a + bω + cω², c + aω + bω², b + cω + aω²) = (a + bω + cω²)(1, ω, ω²) using ω³ = 1, so (a + bω + cω²) is a factor; "
   "in the same way C₁ + ω²C₂ + ωC₃ shows (a + bω² + cω) is a factor. Both sides are of degree 3 and the coefficient of a³ is 1 on each side, so Δ = (a + b + c)(a + bω + cω²)(a + bω² + cω).", diff="hard", kind="descriptive"),
 S(4, "4.2", 4, "i", 60, "4.4", f"If {_A424}, then find A₁₃, A₂₃, A₃₃ and |A|.",
   "A₁₃ = +|0 −5; −2 −2| = 0 − 10 = −10; A₂₃ = −|1 2; −2 −2| = −(−2 + 4) = −2; A₃₃ = +|1 2; 0 −5| = −5. |A| = a₁₃A₁₃ + a₂₃A₂₃ + a₃₃A₃₃ = (−3)(−10) + 0(−2) + 7(−5) = −5."),
 S(4, "4.2", 4, "ii", 60, "4.4", f"If {_A424}, then find B₃₁, B₃₂, B₃₃ and |B|.",
   "B₃₁ = +|−2 5; −1 4| = −8 + 5 = −3; B₃₂ = −|−5 5; −3 4| = −(−20 + 15) = 5; B₃₃ = +|−5 −2; −3 −1| = 5 − 6 = −1. |B| = b₃₁B₃₁ + b₃₂B₃₂ + b₃₃B₃₃ = (−2)(−3) + (−1)(5) + 2(−1) = −1."),
 S(4, "4.2", 5, "i", 60, "4.4", "Find the values of x if |2 1 x; −1 −4 −3; x 1 0| = 5.",
   "Expand by R₁: 2(0 + 3) − 1(0 + 3x) + x(−1 + 4x) = 4x² − 4x + 6. So 4x² − 4x + 6 = 5 ⇒ 4x² − 4x + 1 = 0 ⇒ (2x − 1)² = 0 ⇒ x = 1/2."),
 S(4, "4.2", 5, "ii", 60, "4.4", "Find the values of x if |1 x−1 3; −1 x+1 2; 2 −3 x| = 9.",
   "Expand by R₁: 1(x² + x + 6) − (x − 1)(−x − 4) + 3(3 − 2x − 2) = 2x² − 2x + 5. So 2x² − 2x + 5 = 9 ⇒ x² − x − 2 = 0 ⇒ (x − 2)(x + 1) = 0 ⇒ x = 2 or x = −1."),
 S(4, "4.2", 5, "iii", 60, "4.4", "Find the values of x if |1 1 1; 2 x 2; 3 6 x| = 0.",
   "C₂ − C₁, C₃ − C₁: |1 0 0; 2 x−2 0; 3 3 x−3| = (x − 2)(x − 3) = 0 ⇒ x = 2 or x = 3."),
 L(4, "4.2", 6, "i", 60, "4.4", "Find |AAᵗ| and |AᵗA| if A = [−3 2 −1; 2 1 3].",
   "Aᵗ = [−3 2; 2 1; −1 3]. AAᵗ = [14 −7; −7 14], |AAᵗ| = 196 − 49 = 147. AᵗA = [13 −4 9; −4 5 1; 9 1 10], |AᵗA| = 13(50 − 1) + 4(−40 − 9) + 9(−4 − 45) = 637 − 196 − 441 = 0."),
 L(4, "4.2", 6, "ii", 60, "4.4", "Find |AAᵗ| and |AᵗA| if A = [3 1; 2 2; 1 3].",
   "Aᵗ = [3 2 1; 1 2 3]. AAᵗ = [10 8 6; 8 8 8; 6 8 10], |AAᵗ| = 10(80 − 64) − 8(80 − 48) + 6(64 − 48) = 160 − 256 + 96 = 0. AᵗA = [14 10; 10 14], |AᵗA| = 196 − 100 = 96."),
 D(4, "4.2", 7, "", "4.4", "If A is a square matrix of order 3, show that |kA| = k³|A|."),
 L(4, "4.2", 8, "", 60, "4.4", "Find the values of λ if A and B are singular. A = [4 2 3; 7 λ 6; 2 3 1], B = [−2 4 5; 1 −2 1; 2 λ 0].",
   "|A| = 4(λ − 18) − 2(7 − 12) + 3(21 − 2λ) = 4λ − 72 + 10 + 63 − 6λ = 1 − 2λ. A singular ⇒ 1 − 2λ = 0 ⇒ λ = 1/2. "
   "|B| = −2(0 − λ) − 4(0 − 2) + 5(λ + 4) = 2λ + 8 + 5λ + 20 = 7λ + 28. B singular ⇒ 7λ + 28 = 0 ⇒ λ = −4."),
 L(4, "4.2", 9, "", 60, "4.5", "Find the inverse of A = [1 2 1; −5 0 4; 5 4 0] and show that A⁻¹A = I₃.",
   "|A| = 1(0 − 16) − 2(0 − 20) + 1(−20 − 0) = −16 + 40 − 20 = 4 ≠ 0. Cofactors: A₁₁ = −16, A₁₂ = 20, A₁₃ = −20; A₂₁ = 4, A₂₂ = −5, A₂₃ = 6; A₃₁ = 8, A₃₂ = −9, A₃₃ = 10. "
   "adj A = [−16 4 8; 20 −5 −9; −20 6 10], A⁻¹ = (1/4)[−16 4 8; 20 −5 −9; −20 6 10] = [−4 1 2; 5 −5/4 −9/4; −5 3/2 5/2]. "
   "A⁻¹A = (1/4)[−16 − 20 + 40  −32 + 0 + 32  −16 + 16 + 0; 20 + 25 − 45  40 + 0 − 36  20 − 20 + 0; −20 − 30 + 50  −40 + 0 + 40  −20 + 24 + 0] = (1/4)[4 0 0; 0 4 0; 0 0 4] = I₃."),
 L(4, "4.2", 10, "i", 60, "4.2", "Verify that (AB)ᵗ = BᵗAᵗ if A = [1 −1 2; 0 −3 1] and B = [1 1; −3 −2; 0 1].",
   "AB = [1 + 3 + 0  1 + 2 + 2; 0 + 9 + 0  0 + 6 + 1] = [4 5; 9 7], so (AB)ᵗ = [4 9; 5 7]. Bᵗ = [1 −3 0; 1 −2 1], Aᵗ = [1 0; −1 −3; 2 1]. "
   "BᵗAᵗ = [1 + 3 + 0  0 + 9 + 0; 1 + 2 + 2  0 + 6 + 1] = [4 9; 5 7]. Hence (AB)ᵗ = BᵗAᵗ."),
 L(4, "4.2", 10, "ii", 60, "4.2", "Verify that (AB)ᵗ = BᵗAᵗ if A = [1 2; 1 4; 2 1] and B = [1 −3; −2 1].",
   "AB = [1 − 4  −3 + 2; 1 − 8  −3 + 4; 2 − 2  −6 + 1] = [−3 −1; −7 1; 0 −5], so (AB)ᵗ = [−3 −7 0; −1 1 −5]. Bᵗ = [1 −2; −3 1], Aᵗ = [1 1 2; 2 4 1]. "
   "BᵗAᵗ = [1 − 4  1 − 8  2 − 2; −3 + 2  −3 + 4  −6 + 1] = [−3 −7 0; −1 1 −5]. Hence (AB)ᵗ = BᵗAᵗ."),

 # Exercise 4.3 (p. 76-77)
 L(4, "4.3", 1, "i", 76, "4.6", "Find the inverse of the matrix [2 6 −3; 0 −2 0; −2 5 6] by using row operations.",
   "[A | I] = [2 6 −3 | 1 0 0; 0 −2 0 | 0 1 0; −2 5 6 | 0 0 1]. R₃ + R₁: [0 11 3 | 1 0 1]. R₂ × (−1/2): [0 1 0 | 0 −1/2 0]. R₃ − 11R₂: [0 0 3 | 1 11/2 1], R₃ ÷ 3: [0 0 1 | 1/3 11/6 1/3]. "
   "R₁ + 3R₃ − 6R₂: [2 0 0 | 2 17/2 1], R₁ ÷ 2: [1 0 0 | 1 17/4 1/2]. A⁻¹ = [1 17/4 1/2; 0 −1/2 0; 1/3 11/6 1/3] = (1/12)[12 51 6; 0 −6 0; 4 22 4]."),
 L(4, "4.3", 1, "ii", 76, "4.6", "Find the inverse of the matrix [1 2 −1; 0 −2 8; 1 0 2] by using row operations.",
   "[A | I]: R₃ − R₁: [0 −2 3 | −1 0 1]. R₃ − R₂: [0 0 −5 | −1 −1 1], R₃ ÷ (−5): [0 0 1 | 1/5 1/5 −1/5]. R₂ − 8R₃: [0 −2 0 | −8/5 −3/5 8/5], R₂ ÷ (−2): [0 1 0 | 4/5 3/10 −4/5]. "
   "R₁ + R₃ − 2R₂: [1 0 0 | −2/5 −2/5 7/5]. A⁻¹ = [−2/5 −2/5 7/5; 4/5 3/10 −4/5; 1/5 1/5 −1/5] = (1/10)[−4 −4 14; 8 3 −8; 2 2 −2]."),
 L(4, "4.3", 1, "iii", 76, "4.6", "Find the inverse of the matrix [1 6 2; 2 13 0; 0 −1 1] by using row operations.",
   "[A | I]: R₂ − 2R₁: [0 1 −4 | −2 1 0]. R₃ + R₂: [0 0 −3 | −2 1 1], R₃ ÷ (−3): [0 0 1 | 2/3 −1/3 −1/3]. R₂ + 4R₃: [0 1 0 | 2/3 −1/3 −4/3]. "
   "R₁ − 6R₂ − 2R₃: [1 0 0 | −13/3 8/3 26/3]. A⁻¹ = [−13/3 8/3 26/3; 2/3 −1/3 −4/3; 2/3 −1/3 −1/3] = (1/3)[−13 8 26; 2 −1 −4; 2 −1 −1]."),
 L(4, "4.3", 2, "i", 76, "4.7", "Find the rank of the matrix [1 −1 3 1; −2 −6 1 −1; 3 1 4 −2].",
   "R₂ + 2R₁, R₃ − 3R₁: [1 −1 3 1; 0 −8 7 1; 0 4 −5 −5]. 2R₃ + R₂: [1 −1 3 1; 0 −8 7 1; 0 0 −3 −9]. Echelon form has 3 non-zero rows, so rank = 3."),
 L(4, "4.3", 2, "ii", 76, "4.7", "Find the rank of the matrix [1 −2 3; 2 −4 6; −1 0 2; 0 1 −1].",
   "R₂ − 2R₁, R₃ + R₁: [1 −2 3; 0 0 0; 0 −2 5; 0 1 −1]. Reorder rows: [1 −2 3; 0 1 −1; 0 −2 5; 0 0 0]. R₃ + 2R₂: [1 −2 3; 0 1 −1; 0 0 3; 0 0 0]. Three non-zero rows, so rank = 3."),
 L(4, "4.3", 2, "iii", 76, "4.7", "Find the rank of the matrix [3 −1 3 0 1; 1 2 −1 −3 −2; 2 3 4 2 1; 2 5 −2 −3 3].",
   "R₁ ↔ R₂: [1 2 −1 −3 −2; 3 −1 3 0 1; 2 3 4 2 1; 2 5 −2 −3 3]. R₂ − 3R₁, R₃ − 2R₁, R₄ − 2R₁: [1 2 −1 −3 −2; 0 −7 6 9 7; 0 −1 6 8 5; 0 1 0 3 7]. "
   "Take R₄ as the second row: [1 2 −1 −3 −2; 0 1 0 3 7; 0 −1 6 8 5; 0 −7 6 9 7]. R₃ + R₂, R₄ + 7R₂: [0 0 6 11 12], [0 0 6 30 56]. R₄ − R₃: [0 0 0 19 44]. "
   "Echelon form has 4 non-zero rows, so rank = 4.", diff="hard"),
 L(4, "4.3", 3, "i", 76, "4.8", "Solve the following system of linear equations by Cramer's rule: 2x + y − z = 1, x − y + 2z = 3, 3x + 2y + z = 4.",
   "|A| = |2 1 −1; 1 −1 2; 3 2 1| = 2(−5) − 1(−5) − 1(5) = −10. Aₓ = |1 1 −1; 3 −1 2; 4 2 1| = −10, A_y = |2 1 −1; 1 3 2; 3 4 1| = 0, A_z = |2 1 1; 1 −1 3; 3 2 4| = −10. "
   "x = −10/−10 = 1, y = 0/−10 = 0, z = −10/−10 = 1."),
 L(4, "4.3", 3, "ii", 76, "4.8", "Solve the following system of linear equations by Cramer's rule: x₁ + 2x₂ − 3x₃ = 0, 4x₁ − x₂ + x₃ = 5, −2x₁ + 3x₂ + 2x₃ = 3.",
   "|A| = |1 2 −3; 4 −1 1; −2 3 2| = 1(−5) − 2(10) − 3(10) = −55. A₁ = |0 2 −3; 5 −1 1; 3 3 2| = −68, A₂ = |1 0 −3; 4 5 1; −2 3 2| = −59, A₃ = |1 2 0; 4 −1 5; −2 3 3| = −62. "
   "x₁ = 68/55, x₂ = 59/55, x₃ = 62/55 (check: 68 + 118 − 186 = 0)."),
 L(4, "4.3", 3, "iii", 76, "4.8", "Solve the following system of linear equations by Cramer's rule: 2x₁ − x₂ + x₃ = 1, x₁ + 2x₂ + 2x₃ = 2, x₁ − 2x₂ − x₃ = 1.",
   "|A| = |2 −1 1; 1 2 2; 1 −2 −1| = 2(2) + 1(−3) + 1(−4) = −3. A₁ = |1 −1 1; 2 2 2; 1 −2 −1| = −8, A₂ = |2 1 1; 1 2 2; 1 1 −1| = −6, A₃ = |2 −1 1; 1 2 2; 1 −2 1| = 7. "
   "x₁ = 8/3, x₂ = 2, x₃ = −7/3."),
 L(4, "4.3", 4, "i", 76, "4.8", "Solve the following system of linear equations by matrix inversion method: x − 2y + z = −1, 3x + y − 2z = 4, y − z = 1.",
   "A = [1 −2 1; 3 1 −2; 0 1 −1], |A| = 1(1) + 2(−3) + 1(3) = −2. adj A = [1 −1 3; 3 −1 5; 3 −1 7], A⁻¹ = (−1/2)adj A. "
   "X = A⁻¹B = (−1/2)[1 −1 3; 3 −1 5; 3 −1 7][−1; 4; 1] = (−1/2)[−2; −2; 0] = [1; 1; 0]. So x = 1, y = 1, z = 0."),
 L(4, "4.3", 4, "ii", 76, "4.8", "Solve the following system of linear equations by matrix inversion method: 2x₁ + x₂ + 3x₃ = 3, x₁ + 3x₂ − 2x₃ = 0, −3x₁ − x₂ + 2x₃ = 4.",
   "A = [2 1 3; 1 3 −2; −3 −1 2], |A| = 2(4) − 1(−4) + 3(8) = 36. adj A = [4 −5 −11; 4 13 7; 8 −1 5], A⁻¹ = (1/36)adj A. "
   "X = (1/36)[4 −5 −11; 4 13 7; 8 −1 5][3; 0; 4] = (1/36)[−32; 40; 44]. So x₁ = −8/9, x₂ = 10/9, x₃ = 11/9."),
 L(4, "4.3", 4, "iii", 76, "4.8", "Solve the following system of linear equations by matrix inversion method: x + y = 2, 2x − z = 1, 2y − 3z = −1.",
   "A = [1 1 0; 2 0 −1; 0 2 −3], |A| = 1(2) − 1(−6) + 0 = 8. adj A = [2 3 −1; 6 −3 1; 4 −2 −2], A⁻¹ = (1/8)adj A. "
   "X = (1/8)[2 3 −1; 6 −3 1; 4 −2 −2][2; 1; −1] = (1/8)[8; 8; 8] = [1; 1; 1]. So x = 1, y = 1, z = 1."),
 L(4, "4.3", 5, "i", 76, "4.8R", "Solve the following system by reducing its augmented matrix to the echelon form and the reduced echelon form: x₁ + 2x₂ − 2x₃ = −1, 2x₁ + 3x₂ + x₃ = 1, 5x₁ + 4x₂ − 3x₃ = 1.",
   "[1 2 −2 | −1; 2 3 1 | 1; 5 4 −3 | 1]. R₂ − 2R₁, R₃ − 5R₁: [1 2 −2 | −1; 0 −1 5 | 3; 0 −6 7 | 6]. −R₂, then R₃ + 6R₂(new): [1 2 −2 | −1; 0 1 −5 | −3; 0 0 −23 | −12] → R₃ ÷ (−23): [0 0 1 | 12/23] (echelon form). "
   "Reduced: R₂ + 5R₃: [0 1 0 | −9/23]; R₁ − 2R₂ + 2R₃: [1 0 0 | 19/23]. x₁ = 19/23, x₂ = −9/23, x₃ = 12/23."),
 L(4, "4.3", 5, "ii", 76, "4.8R", "Solve the following system by reducing its augmented matrix to the echelon form and the reduced echelon form: x + 2y + z = 2, 2x + y + 2z = 3, 2x + 3y − z = 7.",
   "[1 2 1 | 2; 2 1 2 | 3; 2 3 −1 | 7]. R₂ − 2R₁, R₃ − 2R₁: [1 2 1 | 2; 0 −3 0 | −1; 0 −1 −3 | 3]. R₂ ÷ (−3): [0 1 0 | 1/3]; R₃ + R₂: [0 0 −3 | 10/3] → [0 0 1 | −10/9] (echelon form). "
   "Reduced: R₁ − 2R₂ − R₃: [1 0 0 | 22/9]. x = 22/9, y = 1/3, z = −10/9."),
 L(4, "4.3", 5, "iii", 76, "4.8R", "Solve the following system by reducing its augmented matrix to the echelon form and the reduced echelon form: x₁ + 4x₂ + x₃ = 2, 2x₁ + x₂ − 2x₃ = 9, 3x₁ + x₂ − x₃ = 12.",
   "[1 4 1 | 2; 2 1 −2 | 9; 3 1 −1 | 12]. R₂ − 2R₁, R₃ − 3R₁: [1 4 1 | 2; 0 −7 −4 | 5; 0 −11 −4 | 6]. R₂ ÷ (−7): [0 1 4/7 | −5/7]; R₃ + 11R₂: [0 0 16/7 | −13/7] → [0 0 1 | −13/16] (echelon form). "
   "Reduced: R₂ − (4/7)R₃: [0 1 0 | −1/4]; R₁ − 4R₂ − R₃: [1 0 0 | 61/16]. x₁ = 61/16, x₂ = −1/4, x₃ = −13/16."),
 L(4, "4.3", 6, "i", 77, "4.9", "Solve the following system of homogeneous linear equations by using Gaussian elimination method: x + 4y − 2z = 0, 2x + y + 5z = 0, 5x + 2y + 8z = 0.",
   "[1 4 −2; 2 1 5; 5 2 8]. R₂ − 2R₁, R₃ − 5R₁: [1 4 −2; 0 −7 9; 0 −18 18] → R₃ ÷ (−18): [0 1 −1]; swap and R₃ + 7R₂: [1 4 −2; 0 1 −1; 0 0 2]. "
   "Rank 3 (|A| = 36 ≠ 0), so only the trivial solution x = y = z = 0."),
 L(4, "4.3", 6, "ii", 77, "4.9", "Solve the following system of homogeneous linear equations by using Gaussian elimination method: x₁ + 4x₂ + 2x₃ = 0, 2x₁ + x₂ − 3x₃ = 0, 3x₁ + 2x₂ − 4x₃ = 0.",
   "[1 4 2; 2 1 −3; 3 2 −4]. R₂ − 2R₁, R₃ − 3R₁: [1 4 2; 0 −7 −7; 0 −10 −10] → [1 4 2; 0 1 1; 0 0 0]. So x₂ + x₃ = 0 and x₁ + 4x₂ + 2x₃ = 0. "
   "Put x₃ = t: x₂ = −t, x₁ = 2t. Solution (x₁, x₂, x₃) = (2t, −t, t), t ∈ ℝ (infinitely many)."),
 L(4, "4.3", 6, "iii", 77, "4.9", "Solve the following system of homogeneous linear equations by using Gaussian elimination method: x₁ + 2x₂ − x₃ = 0, x₁ − x₂ + 5x₃ = 0, 2x₁ + x₂ + 4x₃ = 0.",
   "[1 2 −1; 1 −1 5; 2 1 4]. R₂ − R₁, R₃ − 2R₁: [1 2 −1; 0 −3 6; 0 −3 6] → [1 2 −1; 0 1 −2; 0 0 0]. So x₂ = 2x₃, x₁ = −2x₂ + x₃ = −3x₃. "
   "Put x₃ = t: (x₁, x₂, x₃) = (−3t, 2t, t), t ∈ ℝ (infinitely many)."),
 S(4, "4.3", 7, "", 77, "4.10", "A triangle has vertices at A(4,1), B(−2,5) and C(0,−3). Find the vertices of the reflected triangle over the y-axis using a transformation matrix.",
   "Reflection in the y-axis: [−1 0; 0 1]. [−1 0; 0 1][4 −2 0; 1 5 −3] = [−4 2 0; 1 5 −3]. A′(−4, 1), B′(2, 5), C′(0, −3)."),
 S(4, "4.3", 8, "", 77, "4.10", "The point A is mapped to (30, 20, −5) by the scaling matrix P = [−5 0 0; 0 −5 0; 0 0 −5]. Find the coordinates of A. [Hint: If A is mapped to A′ by scaling matrix P, then PA = A′]",
   "PA = A′ ⇒ A = P⁻¹A′ = [−1/5 0 0; 0 −1/5 0; 0 0 −1/5][30; 20; −5] = [−6; −4; 1]. A(−6, −4, 1)."),
 L(4, "4.3", 9, "", 77, "4.10", "Find the equation of the image of the curve with equation y = x² under the transformation with associated matrix [1 2; 3 4].",
   "Image point (X, Y): [X; Y] = [1 2; 3 4][x; y] ⇒ X = x + 2y, Y = 3x + 4y. Solving (inverse matrix (1/−2)[4 −2; −3 1]): x = −2X + Y, y = (3X − Y)/2. "
   "Put in y = x²: (3X − Y)/2 = (Y − 2X)² ⇒ 3X − Y = 2(4X² − 4XY + Y²). Image: 8x² − 8xy + 2y² − 3x + y = 0."),
 L(4, "4.3", 10, "", 77, "4.10", "Use the matrix A = [1 0 1; 2 −1 1; 0 1 2] to encode the message: KEEP IT UP, where letters A to Z are corresponding to the numbers 1 to 26.",
   "KEEPITUP → 11 5 5 16 9 20 21 16; the book gives no number for a space, so the last column is padded with 27 (blank, as in Q11). Columns: [11; 5; 5], [16; 9; 20], [21; 16; 27]. "
   "A[11; 5; 5] = [16; 22; 15], A[16; 9; 20] = [36; 43; 49], A[21; 16; 27] = [48; 53; 70]. Coded message: [16; 22; 15] [36; 43; 49] [48; 53; 70]. (If the last column is padded with 0 instead, as the book's key does, A[21; 16; 0] = [21; 26; 16].)"),
 L(4, "4.3", 11, "", 77, "4.10", "Decode the message [11; 20; 43] [25; 10; 41] [22; 14; 41] that was encoded using matrix A = [1 1 −1; 1 0 1; 2 1 1], where the numbers 1 to 26 are corresponding to the letters A to Z, and 27 is representing space or \"–\".",
   "|A| = 1(−1) − 1(−1) − 1(1) = −1, adj A = [−1 −2 1; 1 3 −2; 1 1 −1], A⁻¹ = [1 2 −1; −1 −3 2; −1 −1 1]. "
   "A⁻¹[11; 20; 43] = [8; 15; 12], A⁻¹[25; 10; 41] = [4; 27; 6], A⁻¹[22; 14; 41] = [9; 18; 5]. 8 15 12 4 27 6 9 18 5 = H O L D (space) F I R E. Message: HOLD FIRE."),

 # ---- Unit 5: Partial Fractions
 # Exercise 5.1 (p. 85)
 S(5, "5.1", 1, "", 85, "5.1", "Resolve 2/(x² − 1) into partial fractions.",
   "2/((x − 1)(x + 1)) = A/(x − 1) + B/(x + 1); 2 = A(x + 1) + B(x − 1). x = 1: A = 1; x = −1: B = −1. So 1/(x − 1) − 1/(x + 1)."),
 S(5, "5.1", 2, "", 85, "5.1", "Resolve (a − b)/((x − a)(x − b)), (a ≠ b) into partial fractions.",
   "a − b = A(x − b) + B(x − a). x = a: A(a − b) = a − b ⇒ A = 1; x = b: B(b − a) = a − b ⇒ B = −1. So 1/(x − a) − 1/(x − b)."),
 D(5, "5.1", 3, "", "5.1", "Resolve (x² + 1)/(x² − 1) into partial fractions."),
 L(5, "5.1", 4, "", 85, "5.1", "Resolve (2x + 3)/((x + 1)(x + 2)(x + 3)) into partial fractions.",
   "2x + 3 = A(x + 2)(x + 3) + B(x + 1)(x + 3) + C(x + 1)(x + 2). x = −1: 1 = 2A ⇒ A = 1/2; x = −2: −1 = −B ⇒ B = 1; x = −3: −3 = 2C ⇒ C = −3/2. "
   "So 1/(2(x + 1)) + 1/(x + 2) − 3/(2(x + 3))."),
 L(5, "5.1", 5, "", 85, "5.1", "Resolve (x² + 4x + 5)/((x + 1)(x² + 5x + 6)) into partial fractions.",
   "x² + 5x + 6 = (x + 2)(x + 3). x² + 4x + 5 = A(x + 2)(x + 3) + B(x + 1)(x + 3) + C(x + 1)(x + 2). x = −1: 2 = 2A ⇒ A = 1; x = −2: 1 = −B ⇒ B = −1; x = −3: 2 = 2C ⇒ C = 1. "
   "So 1/(x + 1) − 1/(x + 2) + 1/(x + 3)."),
 L(5, "5.1", 6, "", 85, "5.1", "Resolve (4x³ + 5x² − 3x − 2)/(x² − 1) into partial fractions.",
   "Improper: divide: 4x³ + 5x² − 3x − 2 = (4x + 5)(x² − 1) + (x + 3). (x + 3)/((x − 1)(x + 1)) = A/(x − 1) + B/(x + 1): x = 1: 4 = 2A ⇒ A = 2; x = −1: 2 = −2B ⇒ B = −1. "
   "So 4x + 5 + 2/(x − 1) − 1/(x + 1)."),
 L(5, "5.1", 7, "", 85, "5.1", "Resolve (3x² − 12x + 11)/((x − 1)(x − 2)(x − 3)) into partial fractions.",
   "3x² − 12x + 11 = A(x − 2)(x − 3) + B(x − 1)(x − 3) + C(x − 1)(x − 2). x = 1: 2 = 2A ⇒ A = 1; x = 2: −1 = −B ⇒ B = 1; x = 3: 2 = 2C ⇒ C = 1. "
   "So 1/(x − 1) + 1/(x − 2) + 1/(x − 3)."),
 L(5, "5.1", 8, "", 85, "5.1", "Resolve (x − 1)(x − 2)(x − 3)/((x − 4)(x − 5)(x − 6)) into partial fractions.",
   "Improper (equal degrees, both monic): = 1 + A/(x − 4) + B/(x − 5) + C/(x − 6). (x − 1)(x − 2)(x − 3) = (x − 4)(x − 5)(x − 6) + A(x − 5)(x − 6) + B(x − 4)(x − 6) + C(x − 4)(x − 5). "
   "x = 4: 6 = 2A ⇒ A = 3; x = 5: 24 = −B ⇒ B = −24; x = 6: 60 = 2C ⇒ C = 30. So 1 + 3/(x − 4) − 24/(x − 5) + 30/(x − 6)."),
 L(5, "5.1", 9, "", 85, "5.1", "Resolve x²/((x² + a)(x² + b)(x² + c)) into partial fractions.",
   "Put x² = y (a, b, c distinct): y/((y + a)(y + b)(y + c)) = A/(y + a) + B/(y + b) + C/(y + c). y = −a: A = −a/((b − a)(c − a)); y = −b: B = −b/((a − b)(c − b)); y = −c: C = −c/((a − c)(b − c)). "
   "So x²/((x² + a)(x² + b)(x² + c)) = −a/((a − b)(a − c)(x² + a)) − b/((b − a)(b − c)(x² + b)) − c/((c − a)(c − b)(x² + c)).", diff="hard"),
 S(5, "5.1", 10, "", 85, "5.1", "Resolve (x + 1)/(x − 1)² into partial fractions.",
   "x + 1 = (x − 1) + 2, so (x + 1)/(x − 1)² = 1/(x − 1) + 2/(x − 1)²."),
 L(5, "5.1", 11, "", 85, "5.1", "Resolve (x² + x)/(x² − 1)² into partial fractions.",
   "(x² + x)/(x² − 1)² = x(x + 1)/((x − 1)²(x + 1)²) = x/((x − 1)²(x + 1)). x = A(x − 1)(x + 1) + B(x + 1) + C(x − 1)². x = 1: B = 1/2; x = −1: −1 = 4C ⇒ C = −1/4; x²: 0 = A + C ⇒ A = 1/4. "
   "So 1/(4(x − 1)) + 1/(2(x − 1)²) − 1/(4(x + 1))."),
 S(5, "5.1", 12, "", 85, "5.1", "Resolve (3x² + 4x − 5)/(x − 1)³ into partial fractions.",
   "Put x − 1 = t: 3(t + 1)² + 4(t + 1) − 5 = 3t² + 10t + 2. So (3t² + 10t + 2)/t³ = 3/t + 10/t² + 2/t³ = 3/(x − 1) + 10/(x − 1)² + 2/(x − 1)³."),
 L(5, "5.1", 13, "", 85, "5.1", "Resolve 1/(x(x + 1)³) into partial fractions.",
   "1 = A(x + 1)³ + Bx(x + 1)² + Cx(x + 1) + Dx. x = 0: A = 1; x = −1: 1 = −D ⇒ D = −1; x³: 0 = A + B ⇒ B = −1; x²: 0 = 3A + 2B + C ⇒ C = −1. "
   "So 1/x − 1/(x + 1) − 1/(x + 1)² − 1/(x + 1)³."),
 L(5, "5.1", 14, "", 85, "5.1", "Resolve (4x² − 3x + 1)/((x + 1)(x − 1)²) into partial fractions.",
   "4x² − 3x + 1 = A(x − 1)² + B(x + 1)(x − 1) + C(x + 1). x = −1: 8 = 4A ⇒ A = 2; x = 1: 2 = 2C ⇒ C = 1; x²: 4 = A + B ⇒ B = 2. "
   "So 2/(x + 1) + 2/(x − 1) + 1/(x − 1)²."),
 L(5, "5.1", 15, "", 85, "5.1", "Resolve (12x² − 48)/((x − 2)²(x + 2)²) into partial fractions.",
   "12x² − 48 = 12(x − 2)(x + 2), so the fraction = 12/((x − 2)(x + 2)). 12 = A(x + 2) + B(x − 2): x = 2: A = 3; x = −2: B = −3. So 3/(x − 2) − 3/(x + 2)."),

 # Exercise 5.2 (p. 87)
 L(5, "5.2", 1, "", 87, "5.1", "Resolve (2x² + 3x + 3)/((x + 1)(x² + 1)) into partial fractions.",
   "2x² + 3x + 3 = A(x² + 1) + (Bx + C)(x + 1). x = −1: 2 = 2A ⇒ A = 1; x²: 2 = A + B ⇒ B = 1; constant: 3 = A + C ⇒ C = 2. So 1/(x + 1) + (x + 2)/(x² + 1)."),
 L(5, "5.2", 2, "", 87, "5.1", "Resolve (2x + 1)/((x − 2)(x² + 3x + 5)) into partial fractions.",
   "2x + 1 = A(x² + 3x + 5) + (Bx + C)(x − 2). x = 2: 5 = 15A ⇒ A = 1/3; x²: 0 = A + B ⇒ B = −1/3; constant: 1 = 5A − 2C ⇒ C = 1/3. "
   "So 1/(3(x − 2)) − (x − 1)/(3(x² + 3x + 5))."),
 L(5, "5.2", 3, "", 87, "5.1", "Resolve (2x + 32)/((x − 2)(x² + 2)²) into partial fractions.",
   "2x + 32 = A(x² + 2)² + (Bx + C)(x − 2)(x² + 2) + (Dx + E)(x − 2). x = 2: 36 = 36A ⇒ A = 1. x⁴: 0 = A + B ⇒ B = −1; x³: 0 = C − 2B ⇒ C = −2; x²: 0 = 4A + 2B − 2C + D ⇒ D = −6; constant: 32 = 4A − 4C − 2E ⇒ E = −10. "
   "So 1/(x − 2) − (x + 2)/(x² + 2) − (6x + 10)/(x² + 2)².", diff="hard"),
 L(5, "5.2", 4, "", 87, "5.1", "Resolve (3x² + 3)/(x³ + 1) into partial fractions.",
   "x³ + 1 = (x + 1)(x² − x + 1). 3x² + 3 = A(x² − x + 1) + (Bx + C)(x + 1). x = −1: 6 = 3A ⇒ A = 2; x²: 3 = A + B ⇒ B = 1; constant: 3 = A + C ⇒ C = 1. So 2/(x + 1) + (x + 1)/(x² − x + 1)."),
 L(5, "5.2", 5, "", 87, "5.1", "Resolve x⁴/(x⁴ + 2x² + 1) into partial fractions.",
   "x⁴ + 2x² + 1 = (x² + 1)². Improper: x⁴ = (x² + 1)² − 2x² − 1 = (x² + 1)² − 2(x² + 1) + 1. So x⁴/(x² + 1)² = 1 − 2/(x² + 1) + 1/(x² + 1)²."),
 L(5, "5.2", 6, "", 87, "5.1", "Resolve (6x⁴ + 40x²)/((4 − x²)(x² + 4)²) into partial fractions.",
   "4 − x² = (2 − x)(2 + x). Let (6x⁴ + 40x²)/((2 − x)(2 + x)(x² + 4)²) = A/(2 − x) + B/(2 + x) + (Cx + D)/(x² + 4) + (Ex + F)/(x² + 4)². x = 2: 256 = A(4)(64) ⇒ A = 1; x = −2: 256 = B(4)(64) ⇒ B = 1. "
   "The fraction is even in x, so C = E = 0; comparing coefficients gives D = −2, F = −8. So 1/(2 − x) + 1/(2 + x) − 2/(x² + 4) − 8/(x² + 4)², i.e. 1/(x + 2) − 1/(x − 2) − 2/(x² + 4) − 8/(x² + 4)².", diff="hard"),
]

globals().update(split(ITEMS))
