"""Numeric checks for the Federal Chemistry 9 drafts (run: python3 scripts/check_fb_ch9.py)."""
import math
NA = 6.02e23
M = dict(H=1, C=12, N=14, O=16, Na=23, Mg=24, S=32, Cl=35.5, Ca=40)
C = [
    ("RAM 24/25", (24 * 90 + 25 * 10) / 100 == 24.1), ("RAM Cl", (35 * 75 + 37 * 25) / 100 == 35.5),
    ("RAM Mg", round((24 * 79 + 25 * 10 + 26 * 11) / 100, 2) == 24.32), ("58X neutrons", 58 - 26 == 32),
    ("H2SO4", 2 * M["H"] + M["S"] + 4 * M["O"] == 98), ("NaCl", M["Na"] + M["Cl"] == 58.5),
    ("CaCO3", M["Ca"] + M["C"] + 3 * M["O"] == 100), ("glucose", 6 * 12 + 12 + 6 * 16 == 180), ("Na2CO3", 2 * 23 + 12 + 48 == 106),
    ("CaCl2", M["Ca"] + 2 * M["Cl"] == 111), ("CO2 0.1", 4.4 / 44 == 0.1), ("CaCl2 0.1", math.isclose(11.1 / 111, 0.1)),
    ("Ni atoms", math.isclose(2 * NA, 1.204e24)), ("CO2 mass", math.isclose(3.0e23 / NA * 44, 21.93, rel_tol=1e-3)),
    ("water 36 g", 36 / 18 == 2), ("NaOH", 0.5 * 40 == 20), ("NaHCO3", 2 * (23 + 1 + 12 + 48) == 168),
    ("drop", math.isclose(0.05 / 18 * NA, 1.67e21, rel_tol=1e-2)), ("9 g water", math.isclose(9 / 18 * NA, 3.01e23)),
    ("CH4 8 g", 8 / 16 == 0.5 and 0.5 * 44 == 22), ("C4H8", 56 / 14 == 4),
    ("Mn in KMnO4", 1 + 7 - 8 == 0), ("S in H2SO4", 2 + 6 - 8 == 0), ("Cr", (2 + 2 * 6 - 14) == 0), ("N in HNO3", 1 + 5 - 6 == 0),
    ("C in CO3", 4 - 6 == -2), ("Cl in KClO3", 1 + 5 - 6 == 0),
    ("dH HCl", 436 + 242 - 2 * 431 == -184), ("dH CH4", 4 * 413 + 2 * 498 - (2 * 805 + 4 * 464) == -818),
    ("Fe2(SO4)3", 2 * 3 == 3 * 2), ("Al2O3", 2 * 3 == 3 * 2),
    ("balance Cu/HNO3", (3, 8) == (3, 2 * 3 + 2)),  # 8 N = 6 in nitrate + 2 in NO
    ("C3H8", 3 * 2 + 4 == 5 * 2), ("C2H6 combustion", 4 * 2 + 6 == 7 * 2),
    ("decane", 10 == 8 + 2 and 22 == 18 + 4),
]
bad = [n for n, ok in C if not ok]
print(len(C), "checks,", "all ok" if not bad else f"FAILED: {bad}")
