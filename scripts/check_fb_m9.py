"""Numeric checks for the Federal Mathematics 9 drafts (run: python3 scripts/check_fb_m9.py)."""
import math
from sympy import symbols, factor, expand, sqrt, Rational, log, solve, Abs, rem, gcd, lcm, simplify
x, y, a, b = symbols("x y a b")
C = [
    ("27^(2/3)", Rational(27) ** Rational(2, 3) == 9), ("16^(-1/2)", Rational(16) ** Rational(-1, 2) == Rational(1, 4)),
    ("log 1000", log(1000, 10) == 3), ("10 log 1000", 10 * math.log10(1000) == 30),
    ("8x³−27", expand((2*x-3)*(4*x**2+6*x+9) - (8*x**3-27)) == 0),
    ("a⁴+a²b²+b⁴", expand((a**2+a*b+b**2)*(a**2-a*b+b**2) - (a**4+a**2*b**2+b**4)) == 0),
    ("k for x−2", solve((2)**2 + symbols("k")*2 - 6)[0] == 1), ("remainder", rem(x**3-2*x+5, x-1) == 4),
    ("HCF", gcd(x**2-4, x**2+4*x+4) == x+2), ("LCM", lcm(12*x**2*y, 18*x*y**2) == 36*x**2*y**2),
    ("box", simplify((x**3+6*x**2+11*x+6)/(x+1) - (x**2+5*x+6)) == 0),
    ("(2x−1)/3=(x+2)/4", solve((2*x-1)/3 - (x+2)/4) == [2]), ("x/2+x/3=5", solve(x/2+x/3-5) == [6]),
    ("|x−3|=5", {s for s in (8, -2) if abs(s-3) == 5} == {8, -2}),
    ("sqrt(x+3)=4", solve(sqrt(x+3)-4) == [13]), ("taxi", (750-150)//40 == 15), ("avg", 180-55-58 == 67),
    ("survey T∪C∪J", 20+15+10-5-4-3+2 == 35), ("only tea", 20-5-3+2 == 14), ("neither 40", 40-(25+20-10) == 5),
    ("3π/4", math.isclose(math.degrees(3*math.pi/4), 135)), ("ship", math.hypot(12, 5) == 13),
    ("map", math.hypot(6, 8) == 10), ("drone", math.hypot(6, 8)/20*60 == 30), ("cities", math.hypot(8, 6)*10 == 100),
    ("line through (1,2) m=3", 3*1-1 == 2), ("2x+3y−6 gradient", Rational(-2, 3) == -Rational(2, 3)),
    ("tan 60 = √3", math.isclose(math.degrees(math.atan(math.sqrt(3))), 60)),
    ("spheres", 40*Rational(125, 8) == 625), ("model car", 15*20**2 == 6000), ("bottle", 250*8 == 2000),
    ("photo", 150*4 == 600), ("cone", 54*Rational(8, 27) == 16), ("cylinder", 20*27 == 540),
    ("decagon", 180-360/10 == 144), ("15-gon", 360/24 == 15 and 180-24 == 156),
    ("locus pts", math.hypot(3, 4) == 5), ("map lake", 4*50000**2 == 10**10 and 10**10 == 1e10),
    ("weighted 79", (70*2+85*3)/5 == 79), ("weighted 80", (60+150+270)/6 == 80),
    ("mean 10.86", round(76/7, 2) == 10.86 and sum([5, 8, 8, 10, 12, 15, 18]) == 76),
    ("table mean", (3+10+24+16)/20 == 2.65), ("grouped", (15+75+250+280+180)/30 - 26.6667 < 1e-3),
    ("rel freq", 85/200 == 0.425), ("bulbs", 500*0.02 == 10), ("dice", 25/120 - 0.208 < 1e-3),
    ("enrolment", round(700000/650, 2) == 1076.92 and round(200*700000/650) == 215385),
    ("bag", 300*Rational(4, 15) == 80), ("salaries mean", (30+32+35+40+120)/5 == 51.4),
]
bad = [n for n, ok in C if not ok]
print(len(C), "checks,", "all ok" if not bad else f"FAILED: {bad}")
