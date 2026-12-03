"""Writes src/data/urdu/punjab-12-pakstudies.json from the UR table in scripts/drafts/pakstudies12.py."""
import json
ns = {}
exec(open("scripts/drafts/pakstudies12.py").read(), ns)
json.dump(dict(sorted(ns["UR"].items())), open("src/data/urdu/punjab-12-pakstudies.json", "w"), indent=0, ensure_ascii=False)
print(len(ns["UR"]), "Urdu strings")
