"""Numeric checks for the worked answers in scripts/drafts/fb_ch12.py."""
from math import sqrt, log10
def near(a, b, tol=0.02): return abs(a - b) <= tol * abs(b)
c = {
    "Daniell": near(0.34 + 0.76, 1.10),
    "Zn/HNO3 electrons": 4 * 2 == 2 * 4,                  # 4 Zn lose 8 e-, 2 N gain 8 e-
    "Zn/HNO3 N atoms": 10 == 4 * 2 + 2,                  # 8 nitrate N + 2 N in N2O
    "Zn/HNO3 O atoms": 10 * 3 == 4 * 6 + 1 + 5,
    "Cu mass": near(2.0 * 1800 / 96500 / 2 * 63.5, 1.18),
    "Nernst": near(0.34 + 0.059 / 2 * log10(0.010), 0.28),
    "Kpc": near((0.80 / 50) / (0.20 / 100), 8),
    "Kc HI": near(0.70**2 / (0.10 * 0.10), 49),
    "AgCl s": near(sqrt(1.8e-10), 1.34e-5),
    "pH HCl": near(-log10(0.010), 2),
    "pH HAc": near(-log10(sqrt(1.8e-5 * 0.10)), 2.87),
    "buffer": near(4.76 + log10(0.20 / 0.10), 5.06),
    "pH NaOH": near(14 + log10(1e-3), 11),
    "titration end vol": near(0.200 * 20.0 / 0.100, 40.0),
    "Fe3+/Cl-": near(0.77 - 1.36, -0.59), "Fe3+/I-": near(0.77 - 0.54, 0.23), "Cr2+/I2": near(0.54 + 0.41, 0.95),
    "Kstab": near(2.5e16 * 2.0e-10 * 5.0e-8, 0.25),
    "Co complex ions": 1 + 3 == 4,
    "M+1 6.6": near(6.6 / 1.1, 6), "M+1 3.3": near(3.3 / 1.1, 3), "C3H7Br": 3 * 12 + 7 + 79 == 122,
    "Rf": near(3.0 / 7.5, 0.40),
    "strongest base": max({"W": 1.2e-4, "X": 3.5e-2, "Y": 6.8e-6, "Z": 2.1e-3}.items(), key=lambda t: t[1])[0] == "X",
    "HNO3 N": 1 + 5 - 6 == 0,
}
bad = [k for k, v in c.items() if not v]
print(len(c), "checks; failed:", bad or "none"); assert not bad
