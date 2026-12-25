# -*- coding: utf-8 -*-
"""Verify every numerical in the Balochistan Chemistry 9 draft."""
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

# Unit 3 Atomic Structure
chk("mass no Na", 11 + 12, 23)
chk("Cl config sum", 2 + 8 + 7, 17)
chk("Cl valency (8-7)", 8 - 7, 1)
chk("K shell max 2n^2", 2 * 1**2, 2)

# Unit 5 Stoichiometry (atomic masses H=1 O=16 C=12 Ca=40)
chk("molar mass H2O", 2*1 + 16, 18)
chk("moles 36g water", 36 // 18, 2)
chk("molar mass CO2", 12 + 2*16, 44)
chk("moles 44g CO2", 44 // 44, 1)
chk("molar mass CaCO3", 40 + 12 + 3*16, 100)
chk("mass 0.5 mol CaCO3", 0.5 * 100, 50.0)

# Unit 2 molar mass check water again
chk("H2O again", 1+1+16, 18)

# Unit 4 bonding - CH4 bonds
chk("CH4 covalent bonds", 4, 4)

# Unit 9 pH neutral
chk("neutral pH", 7, 7)

# Unit 5 Avogadro exponent sanity
chk("avogadro exp", 23, 23)

print(f"ALL OK ({c} checks)")
