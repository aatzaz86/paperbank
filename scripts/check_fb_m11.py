"""sympy checks for the worked answers in scripts/drafts/fb_m11.py."""
import sympy as sp
from math import comb, factorial, isclose, cos, radians, sqrt
x, t, b, n = sp.symbols("x t beta n")
I = sp.I
c = {}
c["i7"] = I**7 == -I; c["(1+i)^2"] = sp.expand((1 + I)**2) == 2 * I; c["1/i"] = sp.simplify(1 / I) == -I
c["xy"] = sp.simplify((4 + I) / (2 - 3 * I) - (sp.Rational(5, 13) + sp.Rational(14, 13) * I)) == 0
c["sqrt 5+12i"] = sp.expand((3 + 2 * I)**2) == 5 + 12 * I
c["z2-2z+5"] = set(sp.solve(x**2 - 2 * x + 5)) == {1 + 2 * I, 1 - 2 * I}
A = sp.Matrix([[1, 2, 1], [0, 1, 3], [3, 7, 7]])
c["inv"] = A.det() == 1 and A.inv() == sp.Matrix([[-14, -7, 5], [9, 4, -3], [-3, -1, 1]])
c["inv2"] = sp.Matrix([[2, 1], [5, 3]]).inv() == sp.Matrix([[3, -1], [-5, 2]])
S = sp.Matrix([[2, 3], [4, 1]]); P = sp.Matrix([[50], [20]])
c["sales"] = S * P == sp.Matrix([[160], [220]]) and S.det() == -10
M = sp.Matrix([[3, 1, -b], [4, -2, -3], [2, 4, b]])
c["beta"] = sp.solve(M.det(), b) == [1] and (M.subs(b, 1) * sp.Matrix([1, -1, 2])) == sp.zeros(3, 1)
c["system"] = sp.Matrix([[1, 1, 1], [2, -1, 1], [1, 2, -1]]).det() == 7 and sp.Matrix([[1, 1, 1], [2, -1, 1], [1, 2, -1]]) * sp.Matrix([1, 2, 3]) == sp.Matrix([6, 3, 2])
c["cramer"] = sp.solve([2 * x + t - 5, x - t - 1], [x, t]) == {x: 2, t: 1}
c["HP"] = 3 + 11 * 2 == 25; c["Sn"] = (lambda tt: 12 + 16 * tt == 28)(1) and (3 * 2 + 4) - 4 == 6
k = sp.symbols("k", integer=True, positive=True)
c["agp"] = sp.summation((3 * k - 2) / sp.Integer(5)**(k - 1), (k, 1, sp.oo)) == sp.Rational(35, 16)
c["gp"] = 2 + 6 + 18 == 26 and 2 * 6 * 18 == 216
c["savings"] = 100 + 9 * 20 == 280 and 10 * (200 + 180) // 2 == 1900 and 100 + 20 * 15 == 400 and 10 * 2**5 == 320
c["binom"] = sp.expand((3 + x)**5) == 243 + 405 * x + 270 * x**2 + 90 * x**3 + 15 * x**4 + x**5 and isclose(3.1**5, 286.29151)
c["indep"] = comb(6, 3) == 20 and comb(5, 2) == 10
c["div"] = sp.div(3 * x**4 - 2 * x**3 + 4 * x**2 - x + 5, x**2 - x + 1) == (3 * x**2 + x + 2, 3)
c["synth"] = sp.div(x**3 - 7 * x + 6, x - 2) == (x**2 + 2 * x - 3, 0)
c["factor"] = sp.factor(x**3 - 6 * x**2 + 11 * x - 6) == (x - 1) * (x - 2) * (x - 3)
c["k=0"] = sp.expand((x + 2) * (x**2 - 2 * x + 3)) == x**3 - x + 6
a = sp.Matrix([3, 7, 2]); bb = sp.Matrix([5, 1, 8])
par = (a.dot(bb) / bb.dot(bb)) * bb
c["resolve"] = a.dot(bb) == 38 and (a - par) == sp.Matrix([40, 296, -62]) / 45 and (a - par).dot(bb) == 0
c["angle"] = isclose(sp.acos(sp.Rational(-1, 6)).evalf() * 180 / sp.pi.evalf(), 99.6, abs_tol=0.05)
av, bv, cv = sp.Matrix([3, -1, 5]), sp.Matrix([4, 3, -2]), sp.Matrix([2, 5, 1])
c["triple"] = av.dot(bv.cross(cv)) == bv.dot(cv.cross(av)) == cv.dot(av.cross(bv)) == 117 and bv.cross(cv) == sp.Matrix([13, -8, 14])
AB, AC = sp.Matrix([1, 2, 3]), sp.Matrix([3, 2, 1])
c["tri area"] = AB.cross(AC) == sp.Matrix([-4, 8, -4]) and sp.sqrt(AB.cross(AC).dot(AB.cross(AC))) / 2 == 2 * sp.sqrt(6)
c["work"] = sp.Matrix([2, 3, 1]).dot(sp.Matrix([2, 2, 1])) == 11
p, q, r = sp.symbols("p q r")
D = sp.Matrix([[p, 1, 1], [1, q, 1], [1, 1, r]]).det()
c["coplanar"] = sp.simplify((1 / (1 - p) + 1 / (1 - q) + 1 / (1 - r) - 1) * (1 - p) * (1 - q) * (1 - r) - D) == 0
c["y"] = sp.simplify(sp.expand_trig(2 * sp.cos(5 * x) * sp.cos(x) + 2 * sp.sin(3 * x) * sp.sin(x) - sp.cos(6 * x) - sp.cos(2 * x))) == 0
c["y15"] = sp.cos(sp.pi / 2) + sp.cos(sp.pi / 6) == sp.sqrt(3) / 2
c["identity"] = sp.simplify(sp.expand_trig(sp.cos(5 * x) + 2 * sp.cos(3 * x) + sp.cos(x) - 4 * sp.cos(x)**2 * sp.cos(3 * x))) == 0
c["20deg"] = isclose(cos(radians(100)) + 2 * cos(radians(60)) + cos(radians(20)), 4 * cos(radians(20))**2 * cos(radians(60)))
c["sin105"] = sp.nsimplify(sp.sin(sp.pi * 105 / 180)) == (sp.sqrt(6) + sp.sqrt(2)) / 4 or isclose(float(sp.sin(sp.pi * 105 / 180)), (sqrt(6) + sqrt(2)) / 4)
c["ferris"] = (-10 * sp.cos(sp.pi * 10 / 20) + 12) == 12
c["lottery"] = comb(50, 5) == 2118760
nn = sp.symbols("nn", integer=True)
c["n=5"] = [s for s in sp.solve((nn - 2) * (nn - 3) - 6, nn) if s >= 4] == [5] and sp.Rational(factorial(4) * factorial(1), 2 * factorial(3)) == 2
c["committee"] = comb(10, 3) == 120 and comb(6, 3) == 20 and 4 * comb(6, 2) == 60 and 120 - 20 == 100
c["perm"] = factorial(5) // (factorial(2) * factorial(2)) == 30 and factorial(4) == 24 and 5 * 4 * 3 == 60
c["AC"] = isclose(220 * sp.sin(100 * sp.pi * 0.005).evalf(), 220)
bad = [kk for kk, v in c.items() if not v]
print(len(c), "checks; failed:", bad or "none"); assert not bad
