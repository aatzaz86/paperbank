# -*- coding: utf-8 -*-
"""Verify genetics ratios in the Balochistan Biology 12 draft."""
c = 0
def chk(label, got, exp):
    global c
    assert got == exp, f"FAIL {label}: {got} != {exp}"
    c += 1

# Monohybrid F2: genotype 1 TT : 2 Tt : 1 tt -> phenotype 3 tall : 1 short
geno = {"TT": 0, "Tt": 0, "tt": 0}
for a in "Tt":
    for b in "Tt":
        g = "".join(sorted(a + b, key=lambda x: x != "T"))
        geno[g if g in geno else g[::-1]] += 1
chk("monohybrid genotype 1:2:1", (geno["TT"], geno["Tt"], geno["tt"]), (1, 2, 1))
tall = sum(v for k, v in geno.items() if "T" in k)
short = geno["tt"]
chk("monohybrid phenotype 3:1", (tall, short), (3, 1))

# Dihybrid F2 phenotypic ratio 9:3:3:1
from itertools import product
cnt = {"AB": 0, "Ab": 0, "aB": 0, "ab": 0}
gametes = ["AB", "Ab", "aB", "ab"]
for g1, g2 in product(gametes, repeat=2):
    aa = g1[0] + g2[0]
    bb = g1[1] + g2[1]
    domA = "A" in aa
    domB = "B" in bb
    cnt["AB" if domA and domB else "Ab" if domA else "aB" if domB else "ab"] += 1
chk("dihybrid 9:3:3:1", (cnt["AB"], cnt["Ab"], cnt["aB"], cnt["ab"]), (9, 3, 3, 1))

print(f"ALL OK ({c} checks)")
