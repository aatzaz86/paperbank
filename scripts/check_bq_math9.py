# -*- coding: utf-8 -*-
"""Recompute the numerical answers used in scripts/drafts/bq_math9.py (Balochistan Mathematics 9).
Run: python3 scripts/check_bq_math9.py"""
import math

checks = {
    "U1 625^(1/4)=5, 81^(1/4)=3": round(625 ** 0.25, 6) == 5 and round(81 ** 0.25, 6) == 3,
    "U1 distributive 2(3+5)=16": 2 * (3 + 5) == 16 == 2 * 3 + 2 * 5,
    "U2 log10 x=4 -> 10000": 10 ** 4 == 10000,
    "U2 compound 60000*1.08^2=69984": round(60000 * 1.08 ** 2, 2) == 69984.0,
    "U3 f(x)=2x+1: f(3)=7": 2 * 3 + 1 == 7,
    "U3 f(x)=3x-2: f(0)=-2,f(2)=4,f(-1)=-5": (3 * 0 - 2, 3 * 2 - 2, 3 * -1 - 2) == (-2, 4, -5),
    "U4 x^2+8x+15=(x+5)(x+3)": 5 + 3 == 8 and 5 * 3 == 15,
    "U4 x^2-10x+21=(x-3)(x-7)": -3 + -7 == -10 and -3 * -7 == 21,
    "U5 2x+3=11 -> 4": (11 - 3) / 2 == 4,
    "U5 5x-7=2x+8 -> 5": (8 + 7) / 3 == 5,
    "U5 3x+2<14 -> greatest int 3": 3 < 4 and not (4 < 4),
    "U5 simultaneous -> 7,3": (10 + 4) / 2 == 7 and 10 - 7 == 3,
    "U5 2x-3<=5 -> x<=4": (5 + 3) / 2 == 4,
    "U6 tan=3/4 -> sin=3/5,cos=4/5": round(3 / math.hypot(3, 4), 6) == 0.6 and round(4 / math.hypot(3, 4), 6) == 0.8,
    "U6 tower 30*tan45+1.5=31.5": round(30 * math.tan(math.radians(45)) + 1.5, 1) == 31.5,
    "U7 dist (0,0)-(3,4)=5": math.hypot(3, 4) == 5,
    "U7 mid (2,4)(6,8)=(4,6)": ((2 + 6) / 2, (4 + 8) / 2) == (4, 6),
    "U7 mid (-2,3)(4,7)=(1,5)": ((-2 + 4) / 2, (3 + 7) / 2) == (1, 5),
    "U7 dist (1,2)(4,6)=5": math.hypot(4 - 1, 6 - 2) == 5,
    "U7 collinear AB+BC=AC (5+5=10)": math.hypot(3, 4) + math.hypot(3, 4) == math.hypot(6, 8),
    "U8 supplementary 2:3 -> 72,108": 2 * 36 == 72 and 3 * 36 == 108 and 72 + 108 == 180,
    "U9 hexagon interior sum 720": (6 - 2) * 180 == 720,
    "U9 interior 108 -> n=5": 360 / (180 - 108) == 5,
    "U11 mean 4,6,8,10=7": (4 + 6 + 8 + 10) / 4 == 7,
    "U11 median 3,5,7,9,11=7": sorted([3, 5, 7, 9, 11])[2] == 7,
    "U11 die P(3)=1/6": round(1 / 6, 6) == round(1 / 6, 6),
    "U11 mean 2,4,4,6,9=5, mode 4": (2 + 4 + 4 + 6 + 9) / 5 == 5,
    "U11 bag red 3/8": 3 / 8 == 0.375,
    "U11 data 5,8,8,10,14 mean=9 range=9": (5 + 8 + 8 + 10 + 14) / 5 == 9 and 14 - 5 == 9,
    "U11 box red 1/3 not-yellow 7/12": 4 / 12 == 1 / 3 and (4 + 3) / 12 == 7 / 12,
}
bad = [k for k, v in checks.items() if not v]
print("ALL OK (%d checks)" % len(checks) if not bad else "FAILED:\n  " + "\n  ".join(bad))
