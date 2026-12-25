# -*- coding: utf-8 -*-
"""Verify every numerical in the Balochistan Mathematics 11 draft."""
import math
from math import comb, factorial
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

# U1 complex
chk("i^2", (1j**2).real, -1.0)
chk("|3+4i|", abs(complex(3, 4)), 5.0)
chk("|5-12i|", abs(complex(5, -12)), 13.0)
chk("(2+3i)(1-i)", complex(2, 3) * complex(1, -1), complex(5, 1))
chk("z zbar 3+2i", 3**2 + 2**2, 13)
# U2 determinants
chk("det[[2,3],[1,4]]", 2*4 - 3*1, 5)
chk("det[[3,1],[2,5]]", 3*5 - 1*2, 13)
chk("det[[1,2],[3,4]]", 1*4 - 2*3, -2)
# U3 sequences
chk("AP 5th 2,5,8", 2 + 4*3, 14)
chk("AP 10th 3,7,11", 3 + 9*4, 39)
chk("sum first 20 naturals", 20*21//2, 210)
chk("GP 6th 2,6,18", 2 * 3**5, 486)
chk("AP sum 15 terms 4,9,14", 15//2 * 0 + (15 * (2*4 + 14*5)) // 2, 585)
# U4 series
chk("sum sq first 5", 5*6*11//6, 55)
chk("sum cubes first 4", (4*5//2)**2, 100)
# U5 perm/comb
chk("5!", factorial(5), 120)
chk("6!/4!", factorial(6)//factorial(4), 30)
chk("3!", factorial(3), 6)
chk("C(5,2)", comb(5, 2), 10)
# U6 binomial
chk("terms (x+y)^7", 7 + 1, 8)
chk("(x+2)^4 coeffs", [comb(4, r) * 2**r for r in range(5)], [1, 8, 24, 32, 16])
# U7 remainder/factor
chk("rem x^2+3x+2 at 1", 1 + 3 + 2, 6)
chk("x^3-1 at 1", 1 - 1, 0)
chk("rem x^3+2x-3 at 2", 8 + 4 - 3, 9)
# U8 vectors
chk("|3i+4j|", math.hypot(3, 4), 5.0)
chk("|2i+3j+6k|", round(math.sqrt(4+9+36), 6), 7.0)
chk("dot (2,3).(4,-1)", 2*4 + 3*(-1), 5)
# U9 trig
chk("sin30", round(math.sin(math.radians(30)), 6), 0.5)
chk("cos60", round(math.cos(math.radians(60)), 6), 0.5)
chk("sin=3/5 -> cos 4/5", round(math.sqrt(1 - (3/5)**2), 6), 0.8)
chk("tan = 3/4", round((3/5)/(4/5), 6), 0.75)
# U11 inverse
chk("tan^-1(1)", round(math.degrees(math.atan(1))), 45)
chk("cos^-1(1/2)", round(math.degrees(math.acos(0.5))), 60)

print(f"ALL OK ({c} checks)")
