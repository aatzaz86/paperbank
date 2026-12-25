# -*- coding: utf-8 -*-
"""Verify the general-formula facts in the Balochistan Chemistry 12 draft."""
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1
# general formulae (n -> number of H)
chk("alkane n=1 CH4", 2*1 + 2, 4)
chk("alkene n=2 C2H4", 2*2, 4)
chk("alkyne n=2 C2H2", 2*2 - 2, 2)
chk("benzene C6H6", 6, 6)
print(f"ALL OK ({c} checks)")
