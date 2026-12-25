# -*- coding: utf-8 -*-
"""Verify numericals (number-system conversions) in the Balochistan Computer Science 9 draft."""
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

chk("decimal 10 -> binary", format(10, "b"), "1010")
chk("binary 1010 -> decimal", int("1010", 2), 10)
print(f"ALL OK ({c} checks)")
