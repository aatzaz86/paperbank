# -*- coding: utf-8 -*-
"""Verify the Mendelian ratios in the KP Biology 10 draft (monohybrid Tt x Tt)."""
from collections import Counter
c = 0
def chk(label, cond):
    global c
    assert cond, f"FAIL {label}"
    c += 1
gam = ["T", "t"]
geno = Counter("".join(sorted(a + b)) for a in gam for b in gam)  # TT, Tt, Tt, tt
chk("genotype 1:2:1", geno == Counter({"Tt": 2, "TT": 1, "tt": 1}))
tall = sum(v for g, v in geno.items() if "T" in g)
chk("phenotype 3:1", tall == 3 and geno["tt"] == 1)
print(f"ALL OK ({c} checks)")
