# -*- coding: utf-8 -*-
"""Verify the numericals in the Balochistan Chemistry 11 draft."""
import math
c = 0
def chk(label, got, exp, tol=1e-9):
    global c
    assert abs(got - exp) <= tol, f"FAIL {label}: {got} != {exp}"
    c += 1
# moles of water: 36 / 18 = 2
chk("moles water", 36 / 18, 2)
chk("molecules", 2 * 6.022e23, 1.2044e24, 1e20)
# Boyle: P1V1 = P2V2 -> V2 = 3*2/6
chk("boyle V2", 3 * 2 / 6, 1)
# pH = -log[H+]
chk("pH", -math.log10(1e-3), 3)
# cell potential E = Ecathode - Eanode
chk("cell EMF", 0.34 - (-0.76), 1.10)
print(f"ALL OK ({c} checks)")
