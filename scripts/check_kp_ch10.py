# -*- coding: utf-8 -*-
"""Verify numericals in the KP Chemistry 10 draft."""
import math
c = 0
def chk(label, got, exp, tol=1e-9):
    global c
    assert abs(got - exp) <= tol, f"FAIL {label}: {got} != {exp}"
    c += 1
chk("pH", -math.log10(1e-4), 4)
print(f"ALL OK ({c} checks)")
