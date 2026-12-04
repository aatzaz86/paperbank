"""Checks for the Federal Computer Science 9 bank: JavaScript MCQ outputs (run with node) and sums."""
import json, subprocess
b = json.load(open("src/data/banks/federal-9-computer.json"))
bad = 0
for q in b["mcq"]:
    if "```" not in q["q"] or "loop run" in q["q"] or "How many times" in q["q"]:
        continue
    code = q["q"].split("```")[1]
    pre = "var kid_age = 3;" if "kid_age" in code and "var kid_age" not in code else ""
    js = "let out='';const document={write:(...a)=>{out+=a.join('')}};" + pre + code + ";process.stdout.write(out)"
    got = subprocess.run(["node", "-e", js], capture_output=True, text=True).stdout.strip()
    want = q["o"][q["a"]]
    ok = got == want
    bad += not ok
    print("OK " if ok else "BAD", q["id"], repr(got), "| key:", want)
for q in b["mcq"]:
    if "How many times" in q["q"]:
        code = q["q"].split("```")[1].replace("document.write", "n++;void")
        got = subprocess.run(["node", "-e", "let n=0;" + code + ";process.stdout.write(String(n))"], capture_output=True, text=True).stdout
        print("OK " if got == q["o"][q["a"]] else "BAD", q["id"], got)
        bad += got != q["o"][q["a"]]
assert round(72.35 * 1.5, 2) == 108.53 or abs(72.35 * 1.5 - 108.525) < 1e-9
assert 1000 * 100 - 1000 * 72.35 == 27650
assert 9 * 10**6 == 9000000 and 2**20 == 1048576 and 40320 == 8*7*6*5*4*3*2
print("bad:", bad)
