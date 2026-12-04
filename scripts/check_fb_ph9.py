"""Re-computes the numerical answers in the Federal Physics 9 drafts (values as written in the bank)."""
from math import pi, sqrt, isclose
checks = {
    "resultant 3,4": (sqrt(3**2 + 4**2), 5), "resultant 6,8": (sqrt(36 + 64), 10), "GB/MB": (8000 / 512, 15.6),
    "age 15 y in s": (15 * 365 * 24 * 3600, 4.73e8), "25 um in km": (25e-6 / 1e3, 2.5e-8), "72 km/h": (72 / 3.6, 20),
    "car 20 m/s in 5 s": (20 / 5, 4), "dist 50 m": (0.5 * 5 * 20, 50), "avg speed": (180 / 3, 60), "bike": ((0 - 15) / 3, -5),
    "free fall 2 s": (10 * 2, 20), "tower 3 s": (0.5 * 10 * 9, 45), "trapezium": (0.5 * 10 * 20 + 20 * 20 + 0.5 * 10 * 20, 600),
    "track 2*pi*7": (2 * 3.14 * 7, 43.96), "walk 1.2 km/20 min": (1200 / 1200, 1), "F=ma 20/4": (20 / 4, 5),
    "moon weight": (60 * 1.6, 96), "recoil 50 g": (0.05 * 200 / 5, 2), "recoil 20 g": (0.02 * 400 / 4, 2),
    "car force": (1000 * (20 - 10) / 5, 2000), "1500 kg": (1500 * 2, 3000), "686 N": (70 * 9.8, 686),
    "spanner": (20 * 0.3, 6), "seesaw": (300 * 2 / 400, 1.5), "seesaw2": (400 * 1.5 / 300, 2), "rule": (3 * 20 / 2, 30),
    "hammer": (5 * 25**2 / 1.5, 2083.3), "earth orbit": (2 * pi * 1.5e11 / (365 * 86400), 29887), "sat 7000 km": (2 * 3.14 * 7e6 / 6000, 7327),
    "bend": (1000 * 100 / 50, 2000), "spring 4N 2cm": (4 / 0.02, 200), "spring 5N": (5 / 100, 0.05), "box": (600 / 2, 300),
    "diver": (1000 * 10 * 10, 1e5), "press": (50 * 1 / 0.01, 5000), "lift": (10000 * 0.02 / 0.5, 400), "spring 10N 5cm": (10 / 0.05, 200),
    "tank": (1000 * 10 * 5, 5e4), "sea": (1030 * 10 * 20, 2.06e5), "girl": (500 / 0.015, 33333), "manometer": (1000 * 10 * 0.2, 2000),
    "press2": (20000 * 10 / 500, 400), "k 6N 3cm": (6 / 0.03, 200), "x 10N": (10 / 200, 0.05),
    "KE 2kg 3": (0.5 * 2 * 9, 9), "PE": (5 * 10 * 2, 100), "fall 1 kg 5 m": (1 * 10 * 5, 50), "stairs": (500 * 4 / 10, 200),
    "motor": (400 / 500, 0.8), "bulb": (10 / 100, 0.1), "boy 60 kg": (60 * 10 * 5 / 6, 500), "car KE": (0.5 * 1000 * 400, 2e5),
    "stone 2 kg 20 m": (2 * 10 * 20, 400), "motor 50 kg": (50 * 10 * 10 / 20, 250), "eff": (5000 / 6250, 0.8), "horse": (300 * 200, 60000),
    "density 540/200": (540 / 200, 2.7), "stone 156/20": (156 / 20, 7.8), "2 kg 0.001": (2 / 0.001, 2000), "stone 90/30": (90 / 30, 3),
    "27 C": (27 + 273, 300), "37 C": (37 + 273, 310),
}
bad = [k for k, (got, want) in checks.items() if not isclose(got, want, rel_tol=0.01)]
print(len(checks), "checks;", "bad:", bad)
assert not bad
