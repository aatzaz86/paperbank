"""Numeric checks for the worked answers in scripts/drafts/fb_ph12.py."""
from math import sqrt, pi, asin, degrees, e, log
G, M, R, h, c, q, me, k = 6.67e-11, 6.0e24, 6.4e6, 6.63e-34, 3e8, 1.6e-19, 9.11e-31, 1.38e-23
def near(a, b, tol=0.03): return abs(a - b) <= tol * abs(b)
checks = {
    "orbital speed 2R": near(sqrt(G*M/(2*R)), 5.6e3),
    "g surface": near(G*M/R**2, 9.8),
    "PE satellite": near(-G*M*1000/7e6, -5.7e10),
    "geostationary r": near((G*M*86400**2/(4*pi**2))**(1/3), 4.2e7),
    "rms O2": near(sqrt(3*k*300/5.3e-26), 484),
    "spring omega": near(sqrt(200/0.8), 15.8),
    "spring v": near(sqrt(250)*sqrt(0.09-0.0144), 4.35),
    "spring a": near(250*0.12, 30),
    "slit d": near(500e-9*1/2e-3, 2.5e-4),
    "grating angle": near(degrees(asin(600e-9/2e-6)), 17.5),
    "parallel Q": near(10e-6*100, 1e-3),
    "cap energy": near(0.5*50e-6*200**2, 1.0),
    "potential": near(9e9*3e-6/0.3, 9e4),
    "tau": near(10e3*100e-6, 1.0),
    "series+parallel": near(1/(1/2+1/3)+4, 5.2),
    "Xc": near(1/(2000*0.5e-6), 1000),
    "peak mains": near(220*sqrt(2), 311),
    "Z": near(sqrt(30**2+40**2), 50),
    "gamma 1A": near(h*c/1e-10/q, 12.4e3),
    "pair 1.02 MeV": near(2*me*c**2/q/1e6, 1.02),
    "photo KE": near(h*1e15/q - 2.0, 2.14),
    "de Broglie": near(h/(me*1e6), 7.3e-10),
    "half-life 1/16": near(0.5**4, 1/16),
    "mc2": near(1e-3*c**2, 9e13),
    "ln2": near(log(2), 0.693),
    "T^4 x16": 2**4 == 16,
    "Wien sun": near(2.9e-3/5e-7, 5800),
    "Xray lambda": near(h*c/(q*1e5), 1.24e-11),
    "star radius": near(sqrt(3.8e26/(4*pi*5.67e-8*5800**4)), 6.9e8),
    "annihilation 0.511": near(me*c**2/q/1e6, 0.511),
}
bad = [n for n, ok in checks.items() if not ok]
print(len(checks), "checks;", "failed:", bad or "none")
assert not bad
