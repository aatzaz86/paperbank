# -*- coding: utf-8 -*-
"""Generate Urdu 'why' explanations for the Urdu-medium banks (Urdu / Islamiat / Tarjuma) and apply them.
Grammar and vocabulary MCQs (gender, number, synonym, antonym, idiom) get a precise rule-based explanation;
content-recall MCQs get a short Urdu statement confirming the correct answer in the question's own language.
Usage: python3 scripts/gen_why_urdu.py <bank-key> [<bank-key> ...]   (--dry prints a sample instead of writing)"""
import json, re, sys, subprocess

def quoted(q):
    m = re.search(r'["“”«»‘’]([^"“”«»‘’]+)["“”«»‘’]', q)
    return m.group(1).strip() if m else None

def why_for(m):
    q = m["q"]; ans = m["o"][m["a"]]; w = quoted(q); kind = (m.get("kind") or "")
    if kind == "gender" or (("مذکر" in q or "مؤنث" in q or "مونث" in q) and w):
        g = "مذکر" if "مذکر" in q else "مؤنث"
        return f"‹{w}› کا {g} ‹{ans}› ہے۔" if w else f"اس کا {g} ‹{ans}› ہے۔"
    if kind == "number" or (("واحد" in q or "جمع" in q) and w):
        rel = "کا واحد" if "واحد" in q else "کی جمع"
        return f"‹{w}› {rel} ‹{ans}› ہے۔" if w else f"اس {rel} ‹{ans}› ہے۔"
    if kind == "synonym" or ("مترادف" in q and w):
        return f"‹{w}› کا مترادف (ہم معنی لفظ) ‹{ans}› ہے۔"
    if kind == "antonym" or ("متضاد" in q and w):
        return f"‹{w}› کا متضاد (الٹ) ‹{ans}› ہے۔"
    if kind == "idiom" or (("محاورہ" in q or "محاورے" in q) and w):
        return f"محاورے ‹{w}› کا مطلب ‹{ans}› ہے۔"
    # content recall (prose, poetry, Islamiat, Quran translation, etc.)
    return f"درست جواب ‹{ans}› ہے — متنِ سبق کے مطابق یہی جواب صحیح ہے۔"

def run(key, dry):
    bank = json.load(open(f"src/data/banks/{key}.json", encoding="utf-8"))
    out = {}
    for m in bank["mcq"]:
        if m["q"].strip():
            out[m["q"]] = why_for(m)
    if dry:
        import collections
        seen = collections.OrderedDict()
        for m in bank["mcq"]:
            k = m.get("kind") or "-"
            if k not in seen and m["q"].strip():
                seen[k] = (m["q"], out[m["q"]])
        print("====", key, "====")
        for k, (q, w) in seen.items():
            print(f"[{k}] Q: {q[:55]}\n    WHY: {w}")
        return
    json.dump(out, open(f"scripts/drafts/why_{key}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(subprocess.run(["python3", "scripts/apply_whys.py", key], capture_output=True, text=True).stdout.strip())

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry"]
    dry = "--dry" in sys.argv
    for key in args:
        run(key, dry)
