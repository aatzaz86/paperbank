# -*- coding: utf-8 -*-
"""Verify the Balochistan Mathematics 11 draft (scripts/drafts/bq_math11.py).
1. Structure: section codes exist in build_bq_math11.SECS, diff values, 4 distinct MCQ options, no duplicate
   question text, per-unit minimum counts.
2. Numerics: each value is recomputed in plain Python (fractions / cmath / math), and cite() ties the computed
   value to the text actually printed in the bank (question fragment -> answer or correct-option fragment).
   Identities are checked at several sample angles; trig-equation answers are checked by scanning for roots."""
import cmath, math, os, sys
from fractions import Fraction as F
from math import comb, factorial, perm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "drafts"))
import bq_math11 as d
from build_bq_math11 import SECS

c = 0
def chk(label, got, exp, tol=None):
    global c
    ok = abs(got - exp) < tol if tol is not None else got == exp
    assert ok, f"FAIL {label}: {got!r} != {exp!r}"
    c += 1

def cite(u, qfrag, *afrags):
    """The one item of unit u whose question contains qfrag must show each afrag in its answer
    (for an MCQ: in the correct option, which is listed first)."""
    hits = [(k, it) for k in ("MCQ", "SHORT", "LONG") for it in d.U[u][k] if qfrag in it[2]]
    assert len(hits) == 1, f"cite: {len(hits)} items in unit {u} match {qfrag!r}"
    k, it = hits[0]
    text = it[3][0] if k == "MCQ" else it[3]
    for a in afrags:
        assert a in text, f"cite unit {u} {qfrag!r}: {a!r} not in {text!r}"

# ------------------------------------------------------------------ structure
seen = set()
MIN_LONG = {5: 3, 10: 3, 11: 3}
for u, dom in d.U.items():
    for k in ("MCQ", "SHORT", "LONG"):
        for it in dom[k]:
            sec, diff, q = it[0], it[1], it[2]
            assert sec in SECS and sec.split(".")[0] == str(u), (u, sec, q)
            assert diff in ("easy", "medium", "hard"), (u, diff, q)
            assert q not in seen, f"duplicate question: {q}"
            seen.add(q)
            if k == "MCQ":
                assert len(it) == 5 and len(it[3]) == 4 and len(set(it[3])) == 4, f"MCQ options not 4 distinct: {q}"
            else:
                assert len(it) == 4 and isinstance(it[3], str) and it[3].strip(), q
    assert len(dom["MCQ"]) >= 12 and len(dom["SHORT"]) >= 11 and len(dom["LONG"]) >= MIN_LONG.get(u, 6), \
        (u, len(dom["MCQ"]), len(dom["SHORT"]), len(dom["LONG"]))

# ------------------------------------------------------------------ helpers
def det2(m): return m[0][0] * m[1][1] - m[0][1] * m[1][0]
def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
def matmul(a, b): return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def col(m, j, v): return [[v[i] if jj == j else m[i][jj] for jj in range(3)] for i in range(3)]
def cramer(A, B):
    D = det3(A); Ds = [det3(col(A, j, B)) for j in range(3)]
    return D, Ds, [F(x, D) for x in Ds]
def peval(coeffs, x):
    r = 0
    for a in coeffs: r = r * x + a
    return r
def synth(coeffs, a):
    out = [coeffs[0]]
    for cf in coeffs[1:]: out.append(cf + out[-1] * a)
    return out[:-1], out[-1]
def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i + j] += x * y
    return r
def pdiv(n, dv):
    n = list(n); q = []
    while len(n) >= len(dv):
        f = F(n[0], dv[0]); q.append(f)
        for i in range(len(dv)): n[i] -= f * dv[i]
        n.pop(0)
    return q, n
def cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def S1(n): return sum(range(1, n + 1))
def S2(n): return sum(k * k for k in range(1, n + 1))
def S3(n): return sum(k ** 3 for k in range(1, n + 1))
w = complex(-0.5, math.sqrt(3) / 2)          # omega
pi = math.pi

# ------------------------------------------------------------------ U1 complex numbers
chk("i^101", 1j ** 101, 1j, 1e-9); cite(1, "i¹⁰¹", "i")
chk("1/i", 1 / 1j, -1j); cite(1, "i⁻¹", "-i")
chk("1/(1+i)", 1 / complex(1, 1), complex(0.5, -0.5), 1e-12); cite(1, "multiplicative inverse of 1 + i", "(1 - i)/2")
chk("w^100", w ** 100, w, 1e-9); chk("(1+w^2)^4", (1 + w * w) ** 4, w, 1e-9)
chk("Re (2+i)^2", ((2 + 1j) ** 2).real, 3.0); chk("arg(sqrt3+i)", cmath.phase(complex(math.sqrt(3), 1)), pi / 6, 1e-12)
chk("(2+3i)/(1-i)", complex(2, 3) / complex(1, -1), complex(-0.5, 2.5), 1e-12); cite(1, "(2 + 3i)/(1 - i)", "-1/2 + (5/2)i")
chk("1/(4-3i)", 1 / complex(4, -3), complex(4 / 25, 3 / 25), 1e-12); cite(1, "inverse of 4 - 3i", "4/25 + (3/25)i")
chk("|5-12i|", abs(complex(5, -12)), 13.0); cite(1, "z = 5 - 12i", "= 13")
chk("(2+3i)(1-i)", complex(2, 3) * complex(1, -1), complex(5, 1)); cite(1, "2 + 3i and 1 - i", "5 + i")
chk("i^27+i^38", 1j ** 27 + 1j ** 38, complex(-1, -1), 1e-9); cite(1, "i²⁷ + i³⁸", "-1 - i")
chk("x+2y, 2x-y at (3,1)", (3 + 2 * 1, 2 * 3 - 1), (5, 5)); cite(1, "(x + 2y) + (2x - y)i", "x = 3 and y = 1")
chk("(1+w-w^2)(1-w+w^2)", (1 + w - w * w) * (1 - w + w * w), 4, 1e-9); cite(1, "(1 + ω - ω²)(1 - ω + ω²)", "4ω³ = 4")
for z in (complex(-1, 2), complex(-1, -2)): chk("z^2+2z+5", z * z + 2 * z + 5, 0)
chk("|(3+4i)(1-i)|", abs(complex(3, 4) * complex(1, -1)), 5 * math.sqrt(2), 1e-12)
chk("polar -1+i", (abs(complex(-1, 1)), cmath.phase(complex(-1, 1))), (math.sqrt(2), 3 * pi / 4))
chk("conj (3-2i)^2", ((3 - 2j) ** 2).conjugate(), complex(5, 12)); cite(1, "conjugate of (3 - 2i)²", "5 + 12i")
for z in (1, w, w * w): chk("cube root of unity", abs(z ** 3 - 1), 0.0, 1e-12)
for a, b in ((1, w), (w, w * w), (w * w, 1)): chk("equilateral side √3", abs(a - b), math.sqrt(3), 1e-12)
for z in (-2, complex(1, math.sqrt(3)), complex(1, -math.sqrt(3))): chk("cube root of -8", abs(z ** 3 + 8), 0.0, 1e-9)
chk("side 2√3", abs(complex(1, math.sqrt(3)) - complex(1, -math.sqrt(3))), 2 * math.sqrt(3), 1e-12)
for z in (2, -2, 2j, -2j): chk("z^4 = 16", z ** 4, 16)
for z in (2, complex(1, 1)): chk("z^2-(3+i)z+2+2i", z * z - complex(3, 1) * z + complex(2, 2), 0)
chk("(1-i)^2 = -2i", (1 - 1j) ** 2, -2j); chk("(3+i)^2 - 4(2+2i)", complex(3, 1) ** 2 - 4 * complex(2, 2), -2j)
chk("(3+2i)^2", (3 + 2j) ** 2, complex(5, 12)); cite(1, "square roots of 5 + 12i", "±(3 + 2i)")
for z in (3, 3 * w, 3 * w * w): chk("cube root of 27", abs(z ** 3 - 27), 0.0, 1e-9)
chk("(-1+√3i)^5+(-1-√3i)^5", (complex(-1, math.sqrt(3)) ** 5 + complex(-1, -math.sqrt(3)) ** 5).real, -32.0, 1e-9)
for z in (w, w * w, -w, -w * w): chk("x^4+x^2+1", abs(z ** 4 + z ** 2 + 1), 0.0, 1e-12)

# ------------------------------------------------------------------ U2 matrices
chk("|2A| 3x3", 2 ** 3 * 4, 32); cite(2, "|A| = 4, then |2A|", "32")
chk("[[2,k],[3,6]] k=4", det2([[2, 4], [3, 6]]), 0); cite(2, "[[2, k], [3, 6]]", "4")
chk("inv [[2,1],[5,3]]", matmul([[2, 1], [5, 3]], [[3, -1], [-5, 2]]), [[1, 0], [0, 1]])
chk("triangular det", det3([[1, 2, 3], [0, 4, 5], [0, 0, 6]]), 24)
chk("det [[2,3],[1,4]]", det2([[2, 3], [1, 4]]), 5); chk("det [[3,1],[2,5]]", det2([[3, 1], [2, 5]]), 13)
Ainv = [[F(-2), F(1)], [F(3, 2), F(-1, 2)]]
chk("A^-1 [[1,2],[3,4]]", matmul([[1, 2], [3, 4]], Ainv), [[1, 0], [0, 1]]); cite(2, "A = [[1, 2], [3, 4]], find A⁻¹", "[[-2, 1], [3/2, -1/2]]")
chk("2A-3B", [[2 * a - 3 * b for a, b in zip(ra, rb)] for ra, rb in zip([[2, -1], [3, 0]], [[1, 4], [-2, 5]])], [[1, -14], [12, -15]])
chk("AB", matmul([[1, 2], [3, -1]], [[2, 0], [1, 4]]), [[4, 8], [5, -4]]); cite(2, "A = [[1, 2], [3, -1]]", "[[4, 8], [5, -4]]")
chk("det3 short", det3([[1, 2, 3], [2, 0, 1], [3, 1, 2]]), 3); cite(2, "[[1, 2, 3], [2, 0, 1], [3, 1, 2]]", "= 3")
for x in (3, -2): chk("det [[x,3],[2,x-1]] = 0", det2([[x, 3], [2, x - 1]]), 0)
chk("singular k=3", det3([[1, 2, 1], [3, 3, 2], [2, 1, 1]]), 0)
chk("X = B - A", [[5 - 2, 2 + 1], [-1 - 0, 4 - 3]], [[3, 3], [-1, 1]])
chk("cofactor A23", -det2([[1, 2], [7, 8]]), 6)
A = [[0, 2, -3], [-2, 0, 4], [3, -4, 0]]
chk("skew-symmetric", [[A[j][i] for j in range(3)] for i in range(3)], [[-x for x in row] for row in A])
for A_, B_, D_, Ds_, sol in (
        ([[1, 1, 1], [2, -1, 1], [1, 2, -1]], [6, 3, 2], 7, [7, 14, 21], [1, 2, 3]),
        ([[2, 1, -1], [1, -1, 2], [3, 2, 1]], [3, 5, 10], -10, [-20, -10, -20], [2, 1, 2]),
        ([[1, 1, 1], [1, -2, 1], [2, 1, -3]], [4, 7, -1], 15, [45, -15, 30], [3, -1, 2]),
        ([[2, 3, -1], [1, -1, 2], [3, 1, 1]], [1, 3, 2], 5, [-5, 10, 15], [-1, 2, 3])):
    D, Ds, xs = cramer(A_, B_)
    chk("Cramer |A|", D, D_); chk("Cramer |Ax|,|Ay|,|Az|", Ds, Ds_); chk("Cramer solution", xs, sol)
A = [[1, 2, 3], [0, 1, 4], [5, 6, 0]]
chk("det for inverse", det3(A), 1)
chk("A·adjA = I", matmul(A, [[-24, 18, 5], [20, -15, -4], [-5, 4, 1]]), [[1, 0, 0], [0, 1, 0], [0, 0, 1]])
for a_, b_, c_ in ((2, 5, -3), (1, 4, 7)):
    chk("Vandermonde", det3([[1, a_, a_ ** 2], [1, b_, b_ ** 2], [1, c_, c_ ** 2]]), (a_ - b_) * (b_ - c_) * (c_ - a_))
for a_, b_, c_ in ((2, 5, -3), (1, 4, 7)): chk("det with b+c column", det3([[1, a_, b_ + c_], [1, b_, c_ + a_], [1, c_, a_ + b_]]), 0)
A = [[2, 1], [1, 3]]; A2 = matmul(A, A)
chk("A^2-5A+5I = O", [[A2[i][j] - 5 * A[i][j] + 5 * (i == j) for j in range(2)] for i in range(2)], [[0, 0], [0, 0]])
chk("A^-1 = (5I-A)/5", matmul(A, [[F(3, 5), F(-1, 5)], [F(-1, 5), F(2, 5)]]), [[1, 0], [0, 1]])

# ------------------------------------------------------------------ U3 sequences and series
chk("S_inf 1/2", F(1) / (1 - F(1, 2)), 2); chk("HM 2,3", F(2 * 2 * 3, 5), F(12, 5))
chk("AP 5th 2,5,8", 2 + 4 * 3, 14); chk("AP 10th 3,7,11", 3 + 9 * 4, 39); chk("sum 1..20", S1(20), 210)
chk("GP 6th", 2 * 3 ** 5, 486)
chk("which term is 101", (101 - 5) // 3 + 1, 33); cite(3, "is 101?", "n = 33")
chk("GMs 2..54", [2 * 3 ** k for k in range(4)], [2, 6, 18, 54])
chk("AMs 3..19", [3 + 4 * k for k in range(5)], [3, 7, 11, 15, 19])
chk("S_inf 9,3,1", F(9) / (1 - F(1, 3)), F(27, 2)); cite(3, "9 + 3 + 1", "27/2")
chk("0.4545...", F(45, 100) / (1 - F(1, 100)), F(5, 11)); cite(3, "0.454545", "5/11")
chk("HM 4,12", F(2 * 4 * 12, 16), 6)
chk("a+2d=11, a+7d=26", (5 + 2 * 3, 5 + 7 * 3), (11, 26))
chk("GP 12 terms", sum(2 ** k for k in range(12)), 4095)
chk("2+5+...+62", sum(range(2, 63, 3)), 672); cite(3, "2 + 5 + 8 + ... + 62", "672")
chk("A·H = G² (4,16)", F(10) * F(2 * 4 * 16, 20), 8 ** 2)
chk("AP S15", sum(4 + 5 * k for k in range(15)), 585)
chk("AP sum 265", sum(4 + 5 * k for k in range(10)), 265); cite(3, "make the sum 265", "n = 10")
for n in range(1, 8):
    for a0, d0 in ((3, 2), (-1, 5)):
        Sn = lambda m: sum(a0 + d0 * k for k in range(m))
        chk("S3 = 3(S2 - S1)", Sn(3 * n), 3 * (Sn(2 * n) - Sn(n)))
chk("Sn = 3n²+2n -> Tn = 6n-1", [3 * n * n + 2 * n - (3 * (n - 1) ** 2 + 2 * (n - 1)) for n in range(1, 11)], [6 * n - 1 for n in range(1, 11)])
chk("infinite GP 3, r = 2/3", (F(3) / (1 - F(2, 3)), F(9) / (1 - F(4, 9))), (9, F(81, 5)))
chk("AP 5,8,11", (5 + 8 + 11, 5 * 8 * 11), (24, 440))
for (a1, b1, c1) in ((1, 5, 7), (7, 13, 17)):          # a², b², c² in AP
    assert b1 * b1 - a1 * a1 == c1 * c1 - b1 * b1
    chk("reciprocals in AP", F(2, c1 + a1), F(1, b1 + c1) + F(1, a1 + b1))
A_, D_ = 4, 3; tp = lambda p: A_ + (p - 1) * D_
chk("a(q-r)+b(r-p)+c(p-q)", tp(2) * (5 - 9) + tp(5) * (9 - 2) + tp(9) * (2 - 5), 0)
chk("n = 0 gives the AM", F(3 + 7, 3 ** 0 + 7 ** 0), F(3 + 7, 2))

# ------------------------------------------------------------------ U4 miscellaneous series
chk("Σk 1..10", S1(10), 55); chk("Σk² 1..6", S2(6), 91); chk("Σk³ 1..5", S3(5), 225)
chk("Σk² 1..5", S2(5), 55); chk("Σk³ 1..4", S3(4), 100)
for n in range(1, 9):
    chk("Σ(2k+3)", sum(2 * k + 3 for k in range(1, n + 1)), n * n + 4 * n)
    chk("Σk(k+1)", sum(k * (k + 1) for k in range(1, n + 1)), F(n * (n + 1) * (n + 2), 3))
    chk("Σ(2k-1)²", sum((2 * k - 1) ** 2 for k in range(1, n + 1)), F(n * (2 * n - 1) * (2 * n + 1), 3))
    chk("Σ1/(k(k+1))", sum(F(1, k * (k + 1)) for k in range(1, n + 1)), F(n, n + 1))
    chk("3+6+11+18+...", sum(k * k + 2 for k in range(1, n + 1)), F(n * (n + 1) * (2 * n + 1), 6) + 2 * n)
    chk("Σ of sums of squares", sum(S2(k) for k in range(1, n + 1)), F(n * (n + 1) ** 2 * (n + 2), 12))
    chk("Σ of triangular numbers", sum(S1(k) for k in range(1, n + 1)), F(n * (n + 1) * (n + 2), 6))
    chk("1·3+3·5+...", sum((2 * k - 1) * (2 * k + 1) for k in range(1, n + 1)), F(n * (4 * n * n + 6 * n - 1), 3))
    chk("1·2·3+2·3·4+...", sum(k * (k + 1) * (k + 2) for k in range(1, n + 1)), F(n * (n + 1) * (n + 2) * (n + 3), 4))
    chk("1/(1·3)+1/(3·5)+...", sum(F(1, (2 * k - 1) * (2 * k + 1)) for k in range(1, n + 1)), F(n, 2 * n + 1))
    chk("3+7+13+21+...", sum(k * k + k + 1 for k in range(1, n + 1)), F(n * (n * n + 3 * n + 5), 3))
chk("Σk(k+1) n=10", sum(k * (k + 1) for k in range(1, 11)), 440); cite(4, "k(k + 1) for k = 1 to 10", "440")
chk("2²+4²+...+20²", sum(k * k for k in range(2, 21, 2)), 1540); cite(4, "2² + 4² + 6²", "1540")
chk("11³+...+20³", sum(k ** 3 for k in range(11, 21)), 41075); cite(4, "11³ + 12³", "41075")
chk("1+2/3+3/9+...", sum((k + 1) * (1 / 3) ** k for k in range(200)), 9 / 4, 1e-12)
chk("1+3/2+5/4+...", sum((2 * k + 1) * 0.5 ** k for k in range(200)), 6.0, 1e-12)
chk("Σ(3k²-2k) 1..8", sum(3 * k * k - 2 * k for k in range(1, 9)), 540); cite(4, "3k² - 2k", "540")

# ------------------------------------------------------------------ U5 permutation, combination, probability
chk("5!", factorial(5), 120); chk("nP0", perm(7, 0), 1); chk("C(20,8) = C(20,12)", comb(20, 8), comb(20, 12))
chk("5P2", perm(5, 2), 20); chk("round table 5", factorial(4), 24); chk("hexagon diagonals", comb(6, 2) - 6, 9)
chk("P(prime on die)", F(len([p for p in range(1, 7) if p in (2, 3, 5)]), 6), F(1, 2))
chk("P(sum 7)", F(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 7), 36), F(1, 6))
chk("LEVEL", factorial(5) // (factorial(2) ** 2), 30)
chk("6!/4!", factorial(6) // factorial(4), 30); chk("ASSASSIN", factorial(8) // (factorial(2) * factorial(4)), 840)
chk("C(12,10)", comb(12, 10), 66); chk("nP2 = 56", perm(8, 2), 56); chk("5C2", comb(5, 2), 10)
chk("2 red of 5R 3W", F(comb(5, 2), comb(8, 2)), F(5, 14)); cite(5, "5 red and 3 white", "5/14")
chk("5P3", perm(5, 3), 60); chk("committee 3M 2W", comb(6, 3) * comb(4, 2), 120)
cards = [(rk, st) for rk in range(13) for st in range(4)]
chk("king or heart", F(sum(1 for rk, st in cards if rk == 12 or st == 0), 52), F(4, 13))
chk("P(sum 8)", F(sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 8), 36), F(5, 36))
chk("girls together", factorial(5) * factorial(3), 720)
chk("Pascal rule", all(comb(n, k) + comb(n, k - 1) == comb(n + 1, k) for n in range(1, 12) for k in range(1, n + 1)), True)
chk("independent events", (F(1, 3) * F(1, 4), F(1, 3) + F(1, 4) - F(1, 12)), (F(1, 12), F(1, 2)))
chk("die even or >4", F(len({2, 4, 6} | {5, 6}), 6), F(2, 3))
chk("different colours", F(4 * 5 * 3, comb(12, 3)), F(3, 11)); chk("same colour", F(comb(4, 3) + comb(5, 3) + 1, comb(12, 3)), F(3, 44))
chk("PAKISTAN", (factorial(8) // 2, factorial(7) // 2, factorial(6) * 3), (20160, 2520, 2160))
chk("committee >= 2 women", sum(comb(5, k) * comb(7, 5 - k) for k in range(2, 6)), 596)
chk("committee complement", comb(12, 5) - comb(7, 5) - 5 * comb(7, 4), 596)

# ------------------------------------------------------------------ U6 induction and binomial
def coeff(n, a, b, pa, pb, target):
    """coefficient of x^target in (a·x^pa + b·x^pb)^n"""
    return sum(comb(n, k) * a ** (n - k) * b ** k for k in range(n + 1) if pa * (n - k) + pb * k == target)
chk("sum of coefficients", sum(comb(9, k) for k in range(10)), 2 ** 9)
chk("odd-numbered coefficients", sum(comb(9, k) for k in range(0, 10, 2)), 2 ** 8)
chk("x² in (1+x)^5", comb(5, 2), 10); chk("T4 of (1+x)^6", comb(6, 3), 20)
chk("n³-n divisible by 6", all((n ** 3 - n) % 6 == 0 for n in range(1, 200)), True)
chk("(x-2)^4", [comb(4, k) * (-2) ** k for k in range(5)], [1, -8, 24, -32, 16])
chk("T5 of (2x+3)^7", comb(7, 4) * 2 ** 3 * 3 ** 4, 22680)
chk("T6 of (x/2-2/x)^9", comb(9, 5) * F(1, 2) ** 4 * (-2) ** 5, -252)
chk("middle term (x+1/x)^8", coeff(8, F(1), F(1), 1, -1, 0), 70)
chk("x^5 in (1+2x)^8", comb(8, 5) * 2 ** 5, 1792); cite(6, "x⁵ in the expansion of (1 + 2x)⁸", "1792")
chk("(1.02)^5", round(1.02 ** 5, 3), 1.104)
gb = lambda nn, k: math.prod(nn - i for i in range(k)) / factorial(k)      # generalised binomial coefficient
chk("(1+x)^-2 series", [gb(F(-2), k) for k in range(4)], [1, -2, 3, -4])
chk("(1-2x)^1/2 series", [gb(F(1, 2), k) * (-2) ** k for k in range(3)], [1, -1, F(-1, 2)])
chk("1+3+...+(2n-1) = n²", all(sum(range(1, 2 * n, 2)) == n * n for n in range(1, 50)), True)
chk("1+2+...+2^(n-1)", all(sum(2 ** k for k in range(n)) == 2 ** n - 1 for n in range(1, 40)), True)
chk("Σk² formula", all(S2(n) * 6 == n * (n + 1) * (2 * n + 1) for n in range(1, 60)), True)
chk("5^n-1 div 4", all((5 ** n - 1) % 4 == 0 for n in range(1, 60)), True)
chk("n³+2n div 3", all((n ** 3 + 2 * n) % 3 == 0 for n in range(1, 200)), True)
chk("11^n-4^n div 7", all((11 ** n - 4 ** n) % 7 == 0 for n in range(1, 60)), True)
chk("3^(2n+2)-8n-9 div 64", all((3 ** (2 * n + 2) - 8 * n - 9) % 64 == 0 for n in range(1, 60)), True)
chk("constant (x²-1/x)^9", coeff(9, F(1), F(-1), 2, -1, 0), 84); cite(6, "(x² - 1/x)⁹", "84")
chk("constant (2x+1/(3x²))^9", coeff(9, F(2), F(1, 3), 1, -2, 0), F(1792, 9)); cite(6, "(2x + 1/(3x²))⁹", "1792/9")
chk("constant (√x-2/x²)^10", coeff(10, F(1), F(-2), F(1, 2), -2, 0), 180); cite(6, "(√x - 2/x²)¹⁰", "180")
chk("constant (3x/2-1/(3x))^6", coeff(6, F(3, 2), F(-1, 3), 1, -1, 0), F(-5, 2)); cite(6, "(3x/2 - 1/(3x))⁶", "-5/2")

# ------------------------------------------------------------------ U7 division of polynomials
chk("x²+3x+2 at 1", peval([1, 3, 2], 1), 6)
chk("x³-2x²+4 at -2", peval([1, -2, 0, 4], -2), -12); cite(7, "x³ - 2x² + 4 is divided by x + 2", "-12")
chk("x³-2x²-x+2 at -1 (k=-2)", peval([1, -2, -1, 2], -1), 0)
chk("x³-6x²+11x-6 at 3", peval([1, -6, 11, -6], 3), 0); chk("x^100+1 at -1", (-1) ** 100 + 1, 2)
chk("x³+2x-3 at 2", peval([1, 0, 2, -3], 2), 9)
chk("synth 2x³-3x²+4x-5 ÷ (x-2)", synth([2, -3, 4, -5], 2), ([2, 1, 6], 7))
chk("synth x⁴-3x²+2x-1 ÷ (x+1)", synth([1, 0, -3, 2, -1], -1), ([1, -1, -2, 4], -5))
chk("k = 4", peval([1, -4, 2, 3], 3), 0)
chk("4x³-5x+1 at 1/2", peval([4, 0, -5, 1], F(1, 2)), -1)
chk("x³+3x²-4 = (x+2)²(x-1)", pmul(pmul([1, 2], [1, 2]), [1, -1]), [1, 3, 0, -4])
chk("x³+4x²-3x+2 at -3", peval([1, 4, -3, 2], -3), 20); chk("a = 2", peval([1, 0, 2, 3], 1), 6)
chk("p(2) by synthetic division", synth([3, -2, 0, 1, -7], 2)[1], 27); chk("x³-8 ÷ (x-2)", synth([1, 0, 0, -8], 2), ([1, 2, 4], 0))
chk("L1 a=-3, b=4", pmul([1, -3, 2], [1, 0, 2]), [1, -3, 4, -6, 4])
chk("L2 a=-2, b=-5", pmul(pmul([1, -1], [1, 2]), [1, -3]), [1, -2, -5, 6])
chk("L3 a=-1, b=-6", pmul([1, 0, -4], [2, -1, 2]), [2, -1, -6, 4, -8])
chk("L4 a=3, b=-4", (pmul(pmul([1, 3], [1, -2]), [1, 2]), peval([1, 3, -4, -12], 1)), ([1, 3, -4, -12], -12))
chk("L5 a=-4, b=-2", pmul([1, 2, -3], [1, 0, -1]), [1, 2, -4, -2, 3])
chk("L5 complete factors", pmul(pmul(pmul([1, -1], [1, -1]), [1, 1]), [1, 3]), [1, 2, -4, -2, 3])
chk("L6 a=3, b=4", (pmul([2, -1], [1, 2, 3]), peval([2, 3, 4, -3], -2)), ([2, 3, 4, -3], -15))
q_, r_ = pdiv([1, -2, 0, 3, -5], [1, 1, -2])
chk("L7 quotient", q_, [1, -3, 5]); chk("L7 remainder", r_, [-8, 5])

# ------------------------------------------------------------------ U8 vectors
chk("|2i-j+2k|", math.sqrt(dot((2, -1, 2), (2, -1, 2))), 3.0)
chk("m = 5/2 perpendicular", dot((2, F(5, 2), 1), (1, -2, 3)), 0)
chk("|2i+3j+6k|", math.sqrt(4 + 9 + 36), 7.0); chk("(2,3)·(4,-1)", dot((2, 3), (4, -1)), 5)
chk("[i j k]", det3([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), 1)
chk("angle i+j, j+k", round(math.degrees(math.acos(dot((1, 1, 0), (0, 1, 1)) / 2))), 60)
chk("angle cos -4/9", round(math.degrees(math.acos(dot((1, -2, 2), (2, 2, -1)) / 9)), 1), 116.4)
cite(8, "a = i - 2j + 2k and b = 2i + 2j - k", "116.4°")
chk("a×b", cross((1, 2, -1), (2, -1, 3)), (5, -5, -5)); cite(8, "a = i + 2j - k and b = 2i - j + 3k", "5i - 5j - 5k")
ab = cross((1, 1, 0), (1, -1, 1)); chk("parallelogram area √6", (ab, dot(ab, ab)), ((1, -1, -2), 6))
chk("vector of magnitude 10", tuple(10 * x / 5 for x in (3, 4)), (6.0, 8.0))
chk("projection 10/3", F(dot((2, 3, 1), (1, 2, 2)), 3), F(10, 3))
chk("collinear A,B,C", cross(sub((2, 3, 4), (1, 2, 3)), sub((4, 5, 6), (1, 2, 3))), (0, 0, 0))
chk("volume 30", det3([[1, 2, 3], [2, -1, 1], [3, 1, -2]]), 30); cite(8, "a = i + 2j + 3k, b = 2i - j + k", "30 cubic units")
chk("volume 7", det3([[2, -3, 4], [1, 2, -1], [3, -1, 2]]), -7)
chk("coplanar λ = 18", det3([[1, -2, 3], [2, 1, -1], [18, -1, 5]]), 0)
chk("c = 4a + 7b", tuple(4 * x + 7 * y for x, y in zip((1, -2, 3), (2, 1, -1))), (18, -1, 5))
P = [(1, 1, 1), (2, 3, 1), (1, 2, 4), (3, 1, 2)]
chk("volume 13", det3([sub(P[1], P[0]), sub(P[2], P[0]), sub(P[3], P[0])]), 13)
chk("[abc] = [bca] = -10", (det3([[2, 1, -1], [1, -1, 2], [3, 2, 1]]), det3([[1, -1, 2], [3, 2, 1], [2, 1, -1]])), (-10, -10))
A_, B_, C_ = (1, -1, 2), (2, 1, -1), (3, -1, 2); n_ = cross(sub(B_, A_), sub(C_, A_))
chk("triangle area √13", (n_, F(dot(n_, n_), 4)), ((0, -6, -4), 13))
Q = [(4, 5, 1), (0, -1, -1), (3, 9, 4), (-4, 4, 4)]
chk("four points coplanar", det3([sub(Q[1], Q[0]), sub(Q[2], Q[0]), sub(Q[3], Q[0])]), 0)

# ------------------------------------------------------------------ U9 trigonometry
R = math.radians
s, co, t = (lambda x: math.sin(R(x))), (lambda x: math.cos(R(x))), (lambda x: math.tan(R(x)))
chk("sin 75°", s(75), (math.sqrt(6) + math.sqrt(2)) / 4, 1e-12); chk("tan 15°", t(15), 2 - math.sqrt(3), 1e-12)
chk("cos 75°", co(75), (math.sqrt(6) - math.sqrt(2)) / 4, 1e-12); chk("225° in radians", R(225), 5 * pi / 4, 1e-12)
chk("1 rad ≈ 57.3°", round(math.degrees(1), 1), 57.3)
al, be = math.asin(3 / 5), math.acos(5 / 13)
chk("sin(α+β) = 63/65", math.sin(al + be), 63 / 65, 1e-12); cite(9, "cos β = 5/13", "63/65")
th = math.atan(3 / 4)
chk("sin 2θ = 24/25", math.sin(2 * th), 24 / 25, 1e-12); chk("cos 2θ = 7/25", math.cos(2 * th), 7 / 25, 1e-12)
chk("sin 22.5°", s(22.5), math.sqrt(2 - math.sqrt(2)) / 2, 1e-12)
th = pi - math.asin(4 / 5)
chk("Q2: cos θ = -3/5", math.cos(th), -0.6, 1e-12); chk("Q2: tan θ = -4/3", math.tan(th), -4 / 3, 1e-12)
chk("cos20 cos40 cos80", co(20) * co(40) * co(80), 1 / 8, 1e-12)
for x in (0.3, 0.7, 1.1, 2.0):
    chk("sin(45+θ)-sin(45-θ)", math.sin(pi / 4 + x) - math.sin(pi / 4 - x), math.sqrt(2) * math.sin(x), 1e-12)
    chk("(sin+cos)(tan+cot)", (math.sin(x) + math.cos(x)) * (math.tan(x) + 1 / math.tan(x)), 1 / math.cos(x) + 1 / math.sin(x), 1e-9)
    chk("sin3θ/sinθ - cos3θ/cosθ", math.sin(3 * x) / math.sin(x) - math.cos(3 * x) / math.cos(x), 2, 1e-9)
    chk("sin 3θ", math.sin(3 * x), 3 * math.sin(x) - 4 * math.sin(x) ** 3, 1e-12)
    chk("(1+sin2θ-cos2θ)/(1+sin2θ+cos2θ)", (1 + math.sin(2 * x) - math.cos(2 * x)) / (1 + math.sin(2 * x) + math.cos(2 * x)), math.tan(x), 1e-9)
    chk("Σsin/Σcos = tan3θ", sum(math.sin(k * x) for k in (1, 3, 5)) / sum(math.cos(k * x) for k in (1, 3, 5)), math.tan(3 * x), 1e-7)
    chk("sec²+cosec²", 1 / math.cos(x) ** 2 + 1 / math.sin(x) ** 2, 1 / (math.cos(x) ** 2 * math.sin(x) ** 2), 1e-9)
    chk("2 sin3θ cosθ", 2 * math.sin(3 * x) * math.cos(x), math.sin(4 * x) + math.sin(2 * x), 1e-12)
    chk("sin2θ/(1+cos2θ)", math.sin(2 * x) / (1 + math.cos(2 * x)), math.tan(x), 1e-9)
    chk("(1-sin²)(1+tan²)", (1 - math.sin(x) ** 2) * (1 + math.tan(x) ** 2), 1, 1e-9)
for a1, b1 in ((50, 60), (20, 100)):
    g1 = 180 - a1 - b1
    chk("tanα+tanβ+tanγ", t(a1) + t(b1) + t(g1), t(a1) * t(b1) * t(g1), 1e-9)

# ------------------------------------------------------------------ U10 graphs: periods and ranges (checked numerically)
def period_ok(f, p, xs=(0.1, 0.37, 1.3, 2.9)):
    return all(abs(f(x + p) - f(x)) < 1e-9 for x in xs) and not all(abs(f(x + p / 2) - f(x)) < 1e-9 for x in xs)
chk("period sin3x", period_ok(lambda x: math.sin(3 * x), 2 * pi / 3), True)
chk("period cos(x/2)", period_ok(lambda x: math.cos(x / 2), 4 * pi), True)
chk("period tan4x", period_ok(lambda x: math.tan(4 * x), pi / 4), True)
chk("period sin²x", period_ok(lambda x: math.sin(x) ** 2, pi), True)
chk("period 3cos(2x/5)", period_ok(lambda x: math.cos(2 * x / 5), 5 * pi), True)
chk("period sin(4x+1)", period_ok(lambda x: math.sin(4 * x + 1), pi / 2), True)
chk("period tan(x/3)", period_ok(lambda x: math.tan(x / 3), 3 * pi), True)
chk("period 2sin3x+3cos2x", period_ok(lambda x: 2 * math.sin(3 * x) + 3 * math.cos(2 * x), 2 * pi), True)
chk("period sin5x", period_ok(lambda x: math.sin(5 * x), 2 * pi / 5), True)
chk("period cos(x/3)", period_ok(lambda x: math.cos(x / 3), 6 * pi), True)
chk("period 3 sin πx", period_ok(lambda x: math.sin(pi * x), 2), True)
chk("period cot(x/2)", period_ok(lambda x: 1 / math.tan(x / 2), 2 * pi), True)
grid = [k * 2 * pi / 10000 for k in range(10001)]
chk("max 3sin+4cos", round(max(3 * math.sin(x) + 4 * math.cos(x) for x in grid), 4), 5.0)
chk("range 2+3cos", (round(min(2 + 3 * math.cos(x) for x in grid), 6), round(max(2 + 3 * math.cos(x) for x in grid), 6)), (-1.0, 5.0))
chk("range 5-2sin", (round(min(5 - 2 * math.sin(x) for x in grid), 6), round(max(5 - 2 * math.sin(x) for x in grid), 6)), (3.0, 7.0))
chk("sin2x table", [round(math.sin(2 * k * pi / 8), 2) for k in range(9)], [0, 0.71, 1, 0.71, 0, -0.71, -1, -0.71, 0])
chk("cos x table", [round(co(x), 2) for x in (0, 60, 90, 120, 180, 240, 270, 300, 360)], [1, 0.5, 0, -0.5, -1, -0.5, 0, 0.5, 1])
chk("tan table", [round(t(x), 2) for x in (-60, -45, -30, 0, 30, 45, 60)], [-1.73, -1.0, -0.58, 0, 0.58, 1.0, 1.73])

# ------------------------------------------------------------------ U11 inverse trig
chk("asin(-1/2)", math.asin(-0.5), -pi / 6, 1e-12); chk("acos(-1/2)", math.acos(-0.5), 2 * pi / 3, 1e-12)
chk("asin(sin 2π/3)", math.asin(math.sin(2 * pi / 3)), pi / 3, 1e-12); chk("atan(-√3)", math.atan(-math.sqrt(3)), -pi / 3, 1e-12)
chk("cos(atan 3/4)", math.cos(math.atan(3 / 4)), 4 / 5, 1e-12)
for a1, b1 in ((F(1, 2), F(1, 3)), (F(1, 4), F(3, 5))): chk("tan addition gives 1", (a1 + b1) / (1 - a1 * b1), 1)
chk("2 tan⁻¹(1/3)", F(2, 3) / (1 - F(1, 9)), F(3, 4)); chk("tan⁻¹2 - tan⁻¹1", F(2 - 1, 1 + 2), F(1, 3))
chk("sin(acos 5/13)", math.sin(math.acos(5 / 13)), 12 / 13, 1e-12)
chk("cos(π/6 + π/3)", math.cos(math.asin(0.5) + math.acos(0.5)), 0.0, 1e-12)
chk("asin 3/5 + asin 4/5", math.asin(3 / 5) + math.asin(4 / 5), pi / 2, 1e-12)
chk("acos(cos 4π/3)", math.acos(math.cos(4 * pi / 3)), 2 * pi / 3, 1e-9)
chk("sin(2 atan x)", math.sin(2 * math.atan(0.7)), 2 * 0.7 / (1 + 0.49), 1e-12)
chk("atan 1/2 + 1/5 + 1/8", math.atan(1 / 2) + math.atan(1 / 5) + math.atan(1 / 8), pi / 4, 1e-12)
chk("7/9 step", (F(1, 2) + F(1, 5)) / (1 - F(1, 10)), F(7, 9))
chk("asin 4/5 + 5/13 + 16/65", math.asin(4 / 5) + math.asin(5 / 13) + math.asin(16 / 65), pi / 2, 1e-12)
chk("2 atan 1/3 + atan 1/7", 2 * math.atan(1 / 3) + math.atan(1 / 7), pi / 4, 1e-12)
chk("acos 4/5 + acos 12/13", math.acos(4 / 5) + math.acos(12 / 13), math.acos(33 / 65), 1e-12)

# ------------------------------------------------------------------ U12 trig equations: a fine scan finds exactly the listed roots
def roots_in(f, lo, hi, n=200000):
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]; out = []
    for x0, x1 in zip(xs, xs[1:]):
        y0, y1 = f(x0), f(x1)
        if y0 == 0 or (y0 * y1 < 0 and abs(y0 - y1) < 1): out.append(round((x0 + x1) / 2, 3))
    return sorted(set(out))
def near(found, listed): return len(found) == len(listed) and all(abs(a - b) < 2e-3 for a, b in zip(found, sorted(listed)))
chk("sin x = 1/2", near(roots_in(lambda x: math.sin(x) - 0.5, 0, 2 * pi), [pi / 6, 5 * pi / 6]), True)
chk("2cos x - 1 = 0", near(roots_in(lambda x: 2 * math.cos(x) - 1, 0, 2 * pi), [pi / 3, 5 * pi / 3]), True)
chk("tan x = √3", near(roots_in(lambda x: math.tan(x) - math.sqrt(3), 0, 2 * pi), [pi / 3, 4 * pi / 3]), True)
chk("tan²x = 1/3 on [0,π]", near(roots_in(lambda x: math.tan(x) ** 2 - 1 / 3, 0.001, pi - 0.001), [pi / 6, 5 * pi / 6]), True)
chk("2sin x + √3 = 0", near(roots_in(lambda x: 2 * math.sin(x) + math.sqrt(3), 0, 2 * pi), [4 * pi / 3, 5 * pi / 3]), True)
chk("sec x = 2", near(roots_in(lambda x: 1 / math.cos(x) - 2, 0, 2 * pi), [pi / 3, 5 * pi / 3]), True)
chk("sin 2x = cos x", near(roots_in(lambda x: math.sin(2 * x) - math.cos(x), 0, 2 * pi - 1e-6), [pi / 6, pi / 2, 5 * pi / 6, 3 * pi / 2]), True)
chk("cot x = -1 on [0,π)", near(roots_in(lambda x: math.cos(x) + math.sin(x), 0, pi), [3 * pi / 4]), True)
chk("4cos²x - 3 = 0", near(roots_in(lambda x: 4 * math.cos(x) ** 2 - 3, 0, 2 * pi), [pi / 6, 5 * pi / 6, 7 * pi / 6, 11 * pi / 6]), True)
chk("√3 tan x = 1 on [0,π)", near(roots_in(lambda x: math.sqrt(3) * math.tan(x) - 1, 0, pi), [pi / 6]), True)
chk("cos 2x = 1/2 on [0,π]", near(roots_in(lambda x: math.cos(2 * x) - 0.5, 0, pi), [pi / 6, 5 * pi / 6]), True)
chk("2sin²x = 1", near(roots_in(lambda x: 2 * math.sin(x) ** 2 - 1, 0, 2 * pi), [pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4]), True)
f = lambda x: 2 * math.cos(x) ** 2 + 3 * math.cos(x) + 1
chk("2cos²x+3cos x+1 = 0", near(roots_in(f, 0, 2 * pi), [2 * pi / 3, pi, 4 * pi / 3]), True)
chk("2cos²x+3cos x+1 at π", abs(f(pi)), 0.0, 1e-12)
chk("sin²x - cos x = 1/4", near(roots_in(lambda x: math.sin(x) ** 2 - math.cos(x) - 0.25, 0, 2 * pi), [pi / 3, 5 * pi / 3]), True)
chk("sin 2x + sin x = 0", near(roots_in(lambda x: math.sin(2 * x) + math.sin(x), 0.01, 2 * pi - 0.01), [2 * pi / 3, pi, 4 * pi / 3]), True)
chk("tan quadratic", near(roots_in(lambda x: math.tan(x) ** 2 - (1 + math.sqrt(3)) * math.tan(x) + math.sqrt(3), 0, pi - 0.01), [pi / 4, pi / 3]), True)
chk("sin 3x - sin x = 0", near(roots_in(lambda x: math.sin(3 * x) - math.sin(x), 0.01, 2 * pi - 0.01), [pi / 4, 3 * pi / 4, pi, 5 * pi / 4, 7 * pi / 4]), True)
chk("√3 cos x + sin x = √2", near(roots_in(lambda x: math.sqrt(3) * math.cos(x) + math.sin(x) - math.sqrt(2), 0, 2 * pi), [5 * pi / 12, 2 * pi - pi / 12]), True)
chk("2 sin x tan x + 1 = tan x + 2 sin x", near(roots_in(lambda x: 2 * math.sin(x) * math.tan(x) + 1 - math.tan(x) - 2 * math.sin(x), 0, 2 * pi), [pi / 6, pi / 4, 5 * pi / 6, 5 * pi / 4]), True)

print(f"ALL OK ({c} checks)")
