"""Numeric checks for the worked answers in scripts/drafts/fb_ph11.py."""
from math import sqrt, sin, radians, atan, degrees, pi
import numpy as np
g = 9.8
def near(a, b, tol=0.02): return abs(a - b) <= tol * abs(b) if b else abs(a) < 1e-9
c = {
    "pct V": near(3 * 0.1 / 2.0 * 100, 15), "screw gauge": near(3 * 0.01 / 1.25 * 100, 2.4),
    "Fy": near(sqrt(25 - 9), 4), "resultant": near(sqrt(34), 5.83),
    "turtle": near(45 / (20 / 60), 135), "tan=4": near(degrees(atan(4)), 76, 0.01),
    "T": near(2 * 20 * sin(radians(30)) / g, 2.04), "H": near(400 * 0.25 / (2 * g), 5.1), "R": near(400 * sin(radians(60)) / g, 35.3),
    "collision": (2 - 1) * 3 / 3 == 1 and 2 * 2 * 3 / 3 == 4,
    "centripetal": near(0.5 * 16 / 1, 8), "tension": near(0.2 * 25 / 0.5, 10), "rot KE": near(0.5 * 2 * 9, 9),
    "Cu/Al": near(sqrt(7.0e10 / 1.1e11), 0.80), "Y": near(100 * 2 / (1e-6 * 1e-3), 2e11),
    "fall": near(sqrt(2 * g * 20), 19.8), "power": near(500 * g * 10 / 20, 2450),
    "rocket v": near(sqrt(2 * 2352 / 3), 39.6), "rocket h": near(2352 / (3 * g), 80),
    "pipe": near((3 / 2) ** 2, 9 / 4), "torricelli": near(sqrt(2 * g * 5), 9.9),
    "carnot": near(1 - 300 / 500, 0.4), "dU": 500 - 200 == 300, "PV": near(2 * 8.31 * 300 / 0.05, 1.0e5),
    "antinode": near(340 / 500 / 2, 0.34), "beats": (456 - 452) * 10 == 40, "doppler": near(500 * 340 / 320, 531),
    "coulomb": near(9e9 * (2e-6) ** 2 / 0.09, 0.4), "E field": near(9e9 * 5e-6 / 0.25, 1.8e5), "V": 60 / 5 == 12,
    "bulb": near(220 ** 2 / 100, 484), "BIL": near(0.5 * 2 * 0.4, 0.4), "faraday": near(100 * 0.02 / 0.1, 20),
    "length": near(10 * sqrt(1 - 0.36), 8), "mass": near(1 / sqrt(1 - 0.36), 1.25), "dilation": near(6 / sqrt(1 - 0.64), 10),
}
c.update({"doppler in": near(700 * 340 / 310, 768), "doppler out": near(700 * 340 / 370, 643),
          "plane t": near(sqrt(2 * 490 / g), 10), "ferris w": near(2 * pi / 40, 0.157), "ferris a": near(1.57 ** 2 / 10, 0.25, 0.03),
          "pipe": near(2 * 4 / 1, 8), "flow": near(4e-4 * 2, 8e-4), "series": 2 + 3 + 6 == 11, "parallel": near(1 / (1/2 + 1/3 + 1/6), 1),
          "mixed": near(12 / (2 + 1 / (1/3 + 1/6)), 3), "string": [n * 200 / 2 for n in (1, 2, 3)] == [100, 200, 300],
          "solenoid": near(4 * pi * 1e-7 * 1000 * 2, 2.51e-3), "proj vx": near(20 * 0.866, 17.3), "proj t": near(10 / g, 1.02)})
v = sqrt(2 * 2352 / 3); v25 = v - g * 2.5; ke = 0.5 * 3 * v25 ** 2
c["rocket KE"] = near(ke, 342, 0.03) and near(2352 - ke, 2010, 0.01)
I1, I2 = np.linalg.solve([[8, 6], [6, 10]], [12, 6])
c["kirchhoff"] = near(I1, 1.91) and near(I2, -0.545) and near(I1 + I2, 1.36)
bad = [k for k, ok in c.items() if not ok]
print(len(c), "checks; failed:", bad or "none"); assert not bad
