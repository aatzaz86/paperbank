"""Numeric checks for the worked answers in scripts/drafts/fb_ch11.py."""
from math import log10, isclose
def near(a, b, tol=0.02): return abs(a - b) <= tol * abs(b)
c = {
    "Ar Cl": near((35 * 75 + 37 * 25) / 100, 35.5), "CO2 mass": 0.5 * 44 == 22, "STP": 2 * 22.4 == 44.8,
    "limiting": 8.0 / 80 < 8.0 / 40, "NaNO3": near(0.1 * 85, 8.5), "NH3 vol": near(0.1 * 22.4, 2.24), "yield": near(6.8 / 8.5 * 100, 80),
    "Mg/HCl": near(0.10 / 2 * 24, 1.2), "empirical": near(40 / 12, 53.3 / 16) and near(6.7 / 1 / (40 / 12), 2.0, 0.01),
    "water molecules": near(9 / 18 * 6.02e23, 3.01e23), "gas V": near(0.5 * 8.314 * 300 / 100000 * 1000, 12.5),
    "KMnO4": 1 + 7 - 8 == 0, "K2Cr2O7": 2 + 2 * 6 - 14 == 0, "H2SO4 S": 2 + 6 - 8 == 0,
    "Hess CO": -394 - (-283) == -111, "Hess CH4": -394 + 2 * (-286) - (-890) == -76,
    "Kc HI": near(1.6 ** 2 / (0.2 * 0.2), 64), "pH 0.001": near(-log10(0.001), 3), "pH NaOH": near(14 + log10(0.001), 11),
    "pH H2SO4": near(-log10(0.10), 1), "Ag2CrO4 water": near((1.1e-12 / 4) ** (1 / 3), 6.5e-5), "Ag2CrO4 common": near(1.1e-12 / 0.01, 1.1e-10),
}
bad = [k for k, v in c.items() if not v]
print(len(c), "checks; failed:", bad or "none"); assert not bad
