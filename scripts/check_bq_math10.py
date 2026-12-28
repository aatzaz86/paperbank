"""Recalculate the answers of the Balochistan Mathematics 10 bank (scripts/drafts/bq_math10.py)."""
import math
from fractions import Fraction as F

def roots(a, b, c):
    d = b * b - 4 * a * c
    return sorted([(-b + math.sqrt(d)) / (2 * a), (-b - math.sqrt(d)) / (2 * a)])

ok = 0
def eq(x, y):
    global ok
    assert abs(x - y) < 1e-6, (x, y); ok += 1

for r, w in zip(roots(1, -5, 6), [2, 3]): eq(r, w)
for r, w in zip(roots(2, 5, -3), [-3, 0.5]): eq(r, w)
for r, w in zip(roots(1, 6, -7), [-7, 1]): eq(r, w)
for r, w in zip(roots(3, -5, -2), [-1 / 3, 2]): eq(r, w)
sol = [x for x in roots(1, 1, -6) if abs(math.sqrt(x + 7) - (x + 1)) < 1e-9]; eq(len(sol), 1); eq(sol[0], 2)
eq(sorted(s * math.sqrt(y) for y in roots(1, -13, 36) for s in (1, -1)) == [-3, -2, 2, 3], True)
eq(-(-6) / 3, 2)                       # sum of roots MCQ
eq(49 - 24, 25)                        # discriminant
eq(math.sqrt(4 * 16), 8)               # equal roots k
w = complex(-0.5, math.sqrt(3) / 2); eq(abs(w ** 25 + w ** 26 + 1), 0)
eq((3 + (-5)), -2); eq(3 * (-5), -15)  # form equation x² + 2x − 15
eq(5 ** 2 - 2 * 6, 13)                 # α² + β²
for x in roots(1, -7, 12): eq(x ** 2 + (7 - x) ** 2, 25)
eq(36 / 4, 9); eq(math.sqrt(36), 6); eq(3 * 20 / 12, 5); eq(12 / 4 * 7, 21); eq(math.sqrt(144), 12)
eq(4 * 9 / 36, 1); eq(24 / 6 * 5 * 6, 120)
for x in (0.3, 2.7, -4.1):
    eq(F(1, 2) / (x - 1) - F(1, 2) / (x + 1), 1 / ((x - 1) * (x + 1)))
    eq(3 / (x - 1) + 2 / (x + 1), (5 * x + 1) / ((x - 1) * (x + 1)))
    eq(2 / (x + 1) + 1 / (x + 1) ** 2, (2 * x + 3) / (x + 1) ** 2)
A, B, U = {1, 2, 3, 4}, {3, 4, 5, 6}, set(range(1, 9)); eq(U - (A | B) == (U - A) & (U - B) == {7, 8}, True)
eq({(a, b) for a in {1, 2, 3} for b in {2, 4} if a < b} == {(1, 2), (1, 4), (2, 4), (3, 4)}, True)
eq(12 - 3, 9); eq(sum([12, 15, 18, 21, 24]) / 5, 18); eq(sorted([3, 7, 9, 4, 6])[2], 6)
eq(math.sqrt(16), 4); eq(3 / (1 / 2 + 1 / 3 + 1 / 6), 3); eq(sum([12, 15, 18, 20, 25]) / 5, 18)
d = [2, 4, 4, 4, 5, 5, 7, 9]; m = sum(d) / 8; v = sum((x - m) ** 2 for x in d) / 8; eq(v, 4); eq(math.sqrt(v), 2)
eq(150 * math.pi / 180, 5 * math.pi / 6); eq(10 * 1.5, 15); eq(0.5 * 36 * math.pi / 3, 6 * math.pi)
eq(round(50 * math.tan(math.radians(60)), 1), 86.6); eq(math.sqrt(13 ** 2 - 5 ** 2), 12); eq(round(math.sqrt(49 - 9), 2), 6.32)
print(ok, "mathematics 10 answers OK")
