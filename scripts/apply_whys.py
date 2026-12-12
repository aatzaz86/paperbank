"""Apply fuller 'Why' explanations to any bank: python3 scripts/apply_whys.py <bank-key>
Reads src/data/banks/<key>.json and scripts/drafts/why_<key>.json (a map question-text -> explanation),
and overwrites the 'why' of every MCQ whose question text is in the map. Works for Punjab, Federal and
Sindh banks alike. (Punjab banks also get the same map applied automatically when rebuilt by export_bank.py.)"""
import json, os, sys

key = sys.argv[1]
bank_path = f"src/data/banks/{key}.json"
why_path = f"scripts/drafts/why_{key}.json"
assert os.path.exists(bank_path), f"no bank: {bank_path}"
assert os.path.exists(why_path), f"no why file: {why_path}"
bank = json.load(open(bank_path, encoding="utf-8"))
whys = json.load(open(why_path, encoding="utf-8"))
applied = 0
for m in bank["mcq"]:
    if m["q"] in whys:
        m["why"] = whys[m["q"]]
        applied += 1
missing = [m["q"] for m in bank["mcq"] if m["q"] not in whys]
json.dump(bank, open(bank_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{key}: applied {applied}/{len(bank['mcq'])} explanations; {len(missing)} MCQs without an explanation")
if missing:
    print("  first few without:", missing[:3])
