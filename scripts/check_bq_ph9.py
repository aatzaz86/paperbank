# -*- coding: utf-8 -*-
"""Recompute the numerical answers used in scripts/drafts/bq_ph9.py (Balochistan Physics 9).
Run: python3 scripts/check_bq_ph9.py  ->  prints OK if every value matches, else lists failures."""

g = 9.8
checks = {
    "U3 stone 80 m, 5 s -> v = 49 m/s": 0 + g * 5 == 49.0,
    "U3 ball up 49 m/s -> t = 5 s, h = 122.5 m": 49 / g == 5.0 and round(49 * 5 - 0.5 * g * 25, 1) == 122.5,
    "U3 train a1 = 0.25, a3 = -0.5, dist = 2000 m": (20 - 0) / 80 == 0.25 and (0 - 20) / 40 == -0.5
        and (0.5 * 80 * 20 + 40 * 20 + 0.5 * 40 * 20) == 2000,
    "U4 car a = -4, F = -6000, S = 50 m": (0 - 20) / 5 == -4 and 1500 * -4 == -6000 and (20 + 0) / 2 * 5 == 50,
    "U4 weight 14700 N; mass 490/9.8 = 50 kg": round(1500 * g, 1) == 14700.0 and round(490 / g, 1) == 50.0,
    "U4 a = 2.5 and a = 6 m/s^2": 250 / 100 == 2.5 and 30 / 5 == 6,
    "U5 sprinter 36 km/h = 10 m/s -> p = 450": 36 * 1000 / 3600 == 10 and 45 * 10 == 450,
    "U5 rifle recoil = 0.64 m/s": round(0.008 * 400 / 5.0, 2) == 0.64,
    "U6 torque = 30 N m": 150 * 0.2 == 30,
    "U6 balance rod F = 40 N": 20 * 10 / 5 == 40,
    "U7 centripetal F = 40000 N": 2000 * 10 ** 2 / 5 == 40000,
    "U8 work = 1125 J": 150 * 7.5 == 1125.0,
    "U8 KE = 2250 J": 0.5 * 45 * 100 == 2250,
    "U8 power = 100 W": 300 * 2 / 6 == 100,
    "U9 tank P = 14700 Pa, F = 588000 N": 1000 * g * 1.5 == 14700.0 and 14700 * 40 == 588000,
    "U9 nail P = 2.5e6 Pa": 2.5 / 1e-6 == 2.5e6,
    "U10 spring k = 2000 N/m": 10 / 0.005 == 2000,
    "U11 cooking oil density = 0.718 g/cm^3 (718 kg/m^3)": round((222.5 - 150.7) / 100, 3) == 0.718,
    "U11 iron cube V = 8e-3 m^3, m = 63.2 kg": round(0.2 ** 3, 4) == 0.008 and round(7900 * 0.008, 1) == 63.2,
    "U12 27 C -> 300 K": 27 + 273 == 300,
    "U12 373 K -> 100 C": 373 - 273 == 100,
    "U12 absolute zero": 0 - 273 == -273,
}

bad = [k for k, v in checks.items() if not v]
print("ALL OK (%d checks)" % len(checks) if not bad else "FAILED:\n  " + "\n  ".join(bad))
