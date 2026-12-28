"""Recalculate the numerical answers of the Balochistan Physics 10 bank (scripts/drafts/bq_phys10.py)."""
import math
checks = {
    "pendulum T, f": (20 / 40, 1 / (20 / 40)), "wave speed": 50 * 0.4,
    "spring T": 2 * 3.14 * math.sqrt(0.5 / 200), "echo cliff": 340 * 2 / 2, "sound wavelength": 340 / 680,
    "concave mirror q, m": (1 / (1 / 10 - 1 / 30), (1 / (1 / 10 - 1 / 30)) / 30), "refractive index": 3e8 / 2e8,
    "convex lens q, m": (1 / (1 / 15 - 1 / 10), abs(1 / (1 / 15 - 1 / 10)) / 10),
    "coulomb force": 9e9 * 2e-6 * 4e-6 / 0.3 ** 2, "capacitor charge": 50e-6 * 12,
    "parallel R, I": (1 / (1 / 4 + 1 / 6 + 1 / 12), 12 / (1 / (1 / 4 + 1 / 6 + 1 / 12))), "energy kWh, cost": (0.1 * 5 * 30, 0.1 * 5 * 30 * 50),
    "series I, V1, V2": (16 / 8, 2 * 3, 2 * 5), "transformer Ns": 1100 * 12 / 220, "step-up Vs": 230 * 2000 / 200,
    "half-life left": 160 * 0.5 ** (12 / 3), "radium A, Z": (226 - 4, 88 - 2), "echo distance (MCQ)": 340 * 0.1 / 2,
    "lens power (MCQ)": 1 / 0.5,
}
want = {"pendulum T, f": (0.5, 2), "wave speed": 20, "spring T": 0.314, "echo cliff": 340, "sound wavelength": 0.5,
        "concave mirror q, m": (15, 0.5), "refractive index": 1.5, "convex lens q, m": (-30, 3), "coulomb force": 0.8,
        "capacitor charge": 6e-4, "parallel R, I": (2, 6), "energy kWh, cost": (15, 750), "series I, V1, V2": (2, 6, 10),
        "transformer Ns": 60, "step-up Vs": 2300, "half-life left": 10, "radium A, Z": (222, 86), "echo distance (MCQ)": 17,
        "lens power (MCQ)": 2}
for k, v in checks.items():
    a = v if isinstance(v, tuple) else (v,)
    b = want[k] if isinstance(want[k], tuple) else (want[k],)
    assert all(abs(x - y) <= 1e-3 * max(1, abs(y)) for x, y in zip(a, b)), (k, a, b)
print(len(checks), "physics 10 answers OK")
