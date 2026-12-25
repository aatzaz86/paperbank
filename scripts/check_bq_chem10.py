# -*- coding: utf-8 -*-
"""Verify numericals in the Balochistan Chemistry 10 draft."""
import math
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

# Ch 10 pH
chk("pH of 1e-3 H+", -math.log10(1e-3), 3.0)
chk("neutral pH", 7, 7)

# Ch 12 hydrocarbon general formulae (n=1 methane, n=2 ethane, n=3 propane)
chk("alkane CnH2n+2 n=1 -> H4", 2*1 + 2, 4)
chk("alkane n=2 -> H6", 2*2 + 2, 6)
chk("alkane n=3 -> H8", 2*3 + 2, 8)
chk("alkene CnH2n n=2 -> H4", 2*2, 4)

print(f"ALL OK ({c} checks)")
