# -*- coding: utf-8 -*-
"""Verify numericals in the KP Physics 10 draft."""
c = 0
def chk(label, got, exp, tol=1e-9):
    global c
    assert abs(got - exp) <= tol, f"FAIL {label}: {got} != {exp}"
    c += 1
chk("refractive index", 3e8/2e8, 1.5)
chk("lens image dist", 1/(1/10 - 1/30), 15)
chk("coulomb force", 9e9 * (2e-6*3e-6) / 0.1**2, 5.4)
chk("ohm current", 12/4, 3)
chk("ohm power", 12*(12/4), 36)
chk("transformer Vs", 220*(1000/200), 1100)
chk("half-life mass", 80*(0.5)**3, 10)
print(f"ALL OK ({c} checks)")
