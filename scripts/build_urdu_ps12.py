"""Writes src/data/urdu/punjab-12-pakstudies.json from the UR tables in scripts/drafts/pakstudies12.py and
pakstudies12_exercise.py (the exercise of chapters 3 and 6)."""
import json
ns = {}
exec(open("scripts/drafts/pakstudies12.py").read(), ns)
ex = {}
exec(open("scripts/drafts/pakstudies12_exercise.py", encoding="utf-8").read(), ex)
clash = [k for k, v in ex["UR"].items() if k in ns["UR"] and ns["UR"][k] != v]
assert not clash, clash
ns["UR"].update(ex["UR"])
json.dump(dict(sorted(ns["UR"].items())), open("src/data/urdu/punjab-12-pakstudies.json", "w"), indent=0, ensure_ascii=False)
print(len(ns["UR"]), "Urdu strings")
