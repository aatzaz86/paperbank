# -*- coding: utf-8 -*-
"""Verify the numericals in the Balochistan Physics 12 draft."""
c = 0
def chk(label, got, exp, tol=1e-9):
    global c
    assert abs(got - exp) <= tol, f"FAIL {label}: {got} != {exp}"
    c += 1
# Capacitor energy E = 1/2 C V^2
chk("cap energy", 0.5 * 2e-6 * 100**2, 0.01)
# Ohm: I = V/R, P = VI
chk("ohm current", 12 / 6, 2)
chk("ohm power", 12 * (12/6), 24)
# Transformer Vs = Vp * Ns/Np
chk("transformer", 220 * (500/100), 1100)
# Impedance Z = sqrt(R^2 + (XL-XC)^2)
chk("impedance", (3**2 + (7-3)**2) ** 0.5, 5)
# Photoelectric KE = E - W
chk("photoelectric eV", 5 - 2, 3)
chk("photoelectric J", (5-2) * 1.6e-19, 4.8e-19, 1e-28)
# Half-life: N = N0 (1/2)^n
chk("half-life n", 15 / 5, 3)
chk("half-life N", 8000 * (0.5)**3, 1000)
print(f"ALL OK ({c} checks)")
