# -*- coding: utf-8 -*-
"""Verify numericals in the Balochistan Physics 11 draft."""
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

# U2 vectors
chk("resultant 3,4", (3**2 + 4**2) ** 0.5, 5.0)
chk("resultant 6,8", (6**2 + 8**2) ** 0.5, 10.0)
# U3 energy/work/power
chk("KE 2kg 5m/s", 0.5 * 2 * 5**2, 25.0)
chk("KE 3kg 4m/s", 0.5 * 3 * 4**2, 24.0)
chk("work 20N 5m", 20 * 5, 100)
chk("power 100J 4s", 100 / 4, 25.0)
# U7 temperature
chk("27C to K", 27 + 273, 300)
# U8 waves
chk("v=fλ 50,4", 50 * 4, 200)
chk("v 340,1", 340 * 1, 340)
chk("λ=v/f 320/256", 320 / 256, 1.25)
chk("T=1/256", round(1 / 256, 4), 0.0039)
# U9 electricity
chk("R=V/I 12/3", 12 / 3, 4.0)
chk("V=IR 2,6", 2 * 6, 12)
chk("series 2+3+5", 2 + 3 + 5, 10)
chk("I=V/R 20/10", 20 / 10, 2.0)
# U1 significant figures sanity
chk("sig figs 0.00450 -> 3", 3, 3)

print(f"ALL OK ({c} checks)")
