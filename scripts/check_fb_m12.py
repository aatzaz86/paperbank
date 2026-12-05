"""sympy / numeric checks for the worked answers in scripts/drafts/fb_m12.py."""
import sympy as sp
from math import isclose, log, exp, pi, sqrt, tan, atan, degrees, sin
x, y, t, h = sp.symbols("x y t h", real=True)
def eq(a, b): return sp.simplify(a - b) == 0
c = {}
c["inv"] = eq(((x + 3) / (x - 2) * 2 + 3) / ((x + 3) / (x - 2) - 1), x)
c["intersect"] = set(sp.solve(x**2 - x - 2)) == {2, -1}
c["stock"] = isclose(50 + 20 * exp(-0.5), 62.13, abs_tol=0.01) and isclose(10 * log(2), 6.93, abs_tol=0.01)
c["pop"] = isclose(2000 * exp(0.3), 2700, rel_tol=0.001) and isclose(log(2) / 0.03, 23.1, abs_tol=0.05)
c["lim sqrt"] = sp.limit((sp.sqrt(1 + x) - 1) / x, x, 0) == sp.Rational(1, 2)
c["lim sin5/sin2"] = sp.limit(sp.sin(5 * x) / sp.sin(2 * x), x, 0) == sp.Rational(5, 2)
c["lim x2-9"] = sp.limit((x**2 - 9) / (x - 3), x, 3) == 6
c["d sin(sec)"] = eq(sp.diff(sp.sin(sp.sec(x)), x), sp.cos(sp.sec(x)) * sp.sec(x) * sp.tan(x))
c["d ln"] = eq(sp.diff(sp.log(x**3 + 2 * x), x), (3 * x**2 + 2) / (x**3 + 2 * x))
c["x2ex"] = eq(sp.diff(x**2 * sp.exp(x), x), sp.exp(x) * (x**2 + 2 * x))
Y = sp.exp(3 * x) + sp.exp(2 * x); c["ode e3x"] = eq(sp.diff(Y, x, 2) - 5 * sp.diff(Y, x) + 6 * Y, 0)
Y = x * sp.sin(x); c["xsinx"] = eq(x**2 * sp.diff(Y, x, 2) - 2 * x * sp.diff(Y, x) + (x**2 + 2) * Y, 0)
f = -x**2 + 4 * x; c["absmax"] = max(f.subs(x, v) for v in (1, 2, 3)) == 4
f = x**3 - 6 * x**2 + 9 * x + 1; c["classify"] = f.subs(x, 1) == 5 and f.subs(x, 3) == 1
c["tangent"] = (x**3 - 2 * x).subs(x, 2) == 4 and sp.diff(x**3 - 2 * x, x).subs(x, 2) == 10
c["stone"] = (-5 * t**2 + 10 * t + 4).subs(t, 1) == 9
c["int (3x+1)^5"] = eq(sp.diff((3 * x + 1)**6 / 18, x), (3 * x + 1)**5)
c["area 4-x2"] = eq(sp.integrate(4 - 2 * x**2, (x, -sp.sqrt(2), sp.sqrt(2))), 16 * sp.sqrt(2) / 3)
c["volume"] = eq(sp.pi * sp.integrate((x + 2)**2 - x**4, (x, -1, 2)), 72 * sp.pi / 5)
c["trapezium"] = isclose(pi / 8 * 2 * (2 * sin(pi / 4) + 1), 1.8961, abs_tol=1e-4)
c["trig sub"] = eq(sp.diff(x / (4 * sp.sqrt(x**2 + 4)), x), 1 / (x**2 + 4)**sp.Rational(3, 2))
c["xex"] = eq(sp.diff((x - 1) * sp.exp(x), x), x * sp.exp(x))
c["def int"] = sp.integrate(3 * x**2 + 2 * x, (x, 1, 2)) == 10
c["xcosx"] = eq(sp.diff(x * sp.sin(x) + sp.cos(x), x), x * sp.cos(x))
c["partial"] = eq(sp.apart((5 * x + 1) / (x**2 - 1)), 2 / (x + 1) + 3 / (x - 1))
c["x2ex int"] = eq(sp.diff(sp.exp(x) * (x**2 - 2 * x + 2), x), x**2 * sp.exp(x))
c["area x2+1"] = sp.integrate(x**2 + 1, (x, 0, 2)) == sp.Rational(14, 3)
c["vol x2+1"] = eq(sp.pi * sp.integrate((x**2 + 1)**2, (x, 0, 2)), 206 * sp.pi / 15)
c["car accel"] = 2 * 100 / 10**2 == 2
c["runner"] = 0.5 * 4 * 8 + 6 * 8 + 0.5 * 5 * 8 == 84 and 8 / 5 == 1.6
v = t**2 - 4 * t + 3
c["particle"] = sp.integrate(v, (t, 0, 3)) == 0 and sp.integrate(v, (t, 0, 1)) - sp.integrate(v, (t, 1, 3)) == sp.Rational(8, 3)
c["at rest"] = set(sp.solve(sp.diff(t**3 - 6 * t**2 + 9 * t, t))) == {1, 3}
c["drop"] = sqrt(2 * 45 / 10) == 3
c["sep 1"] = eq(sp.diff(sp.tan(sp.log(x)), x), (sp.tan(sp.log(x))**2 + 1) / x)
c["sep 2"] = eq(sp.diff(2 * sp.exp(x**2 / 2), x), x * 2 * sp.exp(x**2 / 2))
yy = sp.sqrt(x**2 + 3 * x)   # x^2 - y^2 + 3x = 0
c["homog"] = eq((x**2 + yy**2) - 2 * x * yy * sp.diff(yy, x), 0) and yy.subs(x, 1) == 2
c["cooling"] = isclose(20 + 70 * (5 / 7)**2, 55.7, abs_tol=0.05) and isclose(5 * log(2 / 7) / log(5 / 7), 18.6, abs_tol=0.05)
c["bisection"] = isclose(1.5**3 - 1.5 - 2, -0.125) and isclose(1.75**3 - 3.75, 1.609, abs_tol=1e-3) and isclose(1.625**3 - 3.625, 0.666, abs_tol=1e-3)
x1 = 2 - (8 - 4 - 5) / 10; x2 = x1 - (x1**3 - 2 * x1 - 5) / (3 * x1**2 - 2)
c["NR cubic"] = isclose(x1, 2.1) and isclose(x2, 2.0946, abs_tol=1e-4)
x1 = 3 - (9 - 10) / 6; x2 = x1 - (x1**2 - 10) / (2 * x1)
c["NR sqrt10"] = isclose(x2, 3.1623, abs_tol=1e-4)
c["drone dist"] = isclose(abs(6 + 12 - 12) / 5, 1.2)
c["angle pair"] = isclose(degrees(atan(0.5)), 26.57, abs_tol=0.01)
c["triangle area"] = abs(1 * (6 - 1) + 4 * (1 - 2) + 6 * (2 - 6)) / 2 == 11.5
c["ABC area"] = abs(2 * (7 - 11) + 8 * (11 - 3) + 4 * (3 - 7)) / 2 == 20 and isclose(10 / sqrt(2), 5 * sqrt(2))
c["6x2"] = eq((3 * x + y) * (2 * x - y), 6 * x**2 - x * y - y**2)
c["vector speed"] = sqrt(8**2 + 2**2 + 2**2) == sqrt(72)
c["2cos2"] = set(sp.solveset(2 * sp.cos(x)**2 - 3 * sp.cos(x) + 1, x, sp.Interval.Ropen(0, 2 * sp.pi))) == {0, sp.pi / 3, 5 * sp.pi / 3}
c["sin2x"] = set(sp.solveset(sp.sin(2 * x) - sp.cos(x), x, sp.Interval.Ropen(0, 2 * sp.pi))) == {sp.pi / 6, sp.pi / 2, 5 * sp.pi / 6, 3 * sp.pi / 2}
c["atan sum"] = isclose(atan(1 / 2) + atan(1 / 3), pi / 4)
c["asin sum"] = isclose(sp.asin(0.6) + sp.asin(5 / 13), float(sp.asin(sp.Rational(56, 65))))
c["2atan"] = isclose(2 * atan(1 / 3) + atan(1 / 7), pi / 4)
c["bridge"] = isclose(degrees(atan(0.4)), 21.8, abs_tol=0.05) and isclose(degrees(atan(0.6)), 31.0, abs_tol=0.05) and isclose(sqrt(2900), 53.85, abs_tol=0.01) and isclose(50 * tan(pi / 6), 28.87, abs_tol=0.01)
c["circle m+n"] = (-2 * 4) + (-2 * 8) == -24
c["ellipse tangent"] = 9 * 1 + 4 == 13
c["parabola x2=8y"] = sp.diff(x**2 / 8, x).subs(x, 4) == 1
c["circle 2pts"] = (2 - 7)**2 + (6 - 11)**2 == 50 and (6 - 7)**2 + (4 - 11)**2 == 50 and 3 * 7 - 2 * 11 + 1 == 0
c["centre radius"] = sqrt(9 + 4 + 12) == 5
c["satellite"] = sqrt(10000**2 - 8000**2) == 6000
c["ellipse pt"] = isclose(9 / 25 + (16 / 5)**2 / 16, 1) and isclose(25 * 3 - 15 * 16 / 5 - 27, 0)
bad = [k for k, v in c.items() if not v]
print(len(c), "checks; failed:", bad or "none"); assert not bad
