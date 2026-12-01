"""Urdu translation helper.
  python3 scripts/urdu_todo.py <subject> list [start] [count]   -> prints untranslated English strings, numbered (stable order)
  python3 scripts/urdu_todo.py <subject> merge <file>           -> merges lines "N|urdu" from file into src/data/urdu/punjab-9-<subject>.json
  python3 scripts/urdu_todo.py <subject> stats        (class 10: physics10, chemistry10, ...)
Strings: question text of bank questions and of board questions in the 2027 syllabus (cur/rem), and MCQ options with words.
In Urdu, ⟨ ⟩ marks text that must read left-to-right (formulas, symbols, English names)."""
import json, re, sys

def needs(s):
    s2 = re.sub(r"\b(sin|cos|tan|cot|sec|cosec|log|ln|antilog|mod|LCM|HCF|cm|mm|km|kg|mol|min)\b", "", s)
    return re.search(r"[A-Za-z]{3,}", s2) is not None or re.search(r"\b(is|an|of|to|in|on|if|or|at|by|as|be|it)\b", s2) is not None

def split(name):
    """physics -> (physics, 9); physics10 -> (physics, 10)"""
    m = re.match(r"([a-z]+?)(10)?$", name)
    return m.group(1), int(m.group(2) or 9)

def strings(name):
    subject, cls = split(name)
    b = json.load(open(f"src/data/banks/punjab-{cls}-{subject}.json"))
    try:
        o = json.load(open(f"src/data/oldpapers-punjab-{cls}-{subject}.json"))
    except FileNotFoundError:  # new book with no board papers yet
        o = {"papers": []}
    out, seen = [], set()
    def add(t):
        if t and t not in seen and needs(t):
            seen.add(t); out.append(t)
    for k in ("mcq", "short", "long"):
        for q in b[k]:
            add(q["q"]); [add(x) for x in q.get("o", [])]
    # board questions in the 2027 syllabus first, then old-book questions (only shown in old papers)
    for st in (("cur", "rem"), ("old",)):
        for p in o["papers"]:
            for i in p["items"]:
                if i["st"] in st:
                    add(i["q"]); [add(x) for x in i.get("o", [])]
    return out

def main():
    subject, cmd = sys.argv[1], sys.argv[2]
    sub, cls = split(subject)
    path = f"src/data/urdu/punjab-{cls}-{sub}.json"
    have = json.load(open(path))
    allS = strings(subject)
    if cmd == "stats":
        done = sum(1 for s in allS if s in have)
        print(f"{subject}: {done}/{len(allS)} translated")
    elif cmd == "list":
        start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        count = int(sys.argv[4]) if len(sys.argv) > 4 else 80
        todo = [(n, s) for n, s in enumerate(allS) if s not in have]
        for n, s in todo[start:start + count]:
            print(f"{n}|{s}")
        print(f"-- {len(todo)} left", file=sys.stderr)
    elif cmd == "merge":
        bad = 0
        for line in open(sys.argv[3], encoding="utf-8"):
            line = line.rstrip("\n")
            if not line.strip() or "|" not in line: continue
            n, u = line.split("|", 1)
            n = int(n.strip()); u = u.strip()
            if n >= len(allS) or not u: bad += 1; continue
            if u.count("⟨") != u.count("⟩"): print("unbalanced:", n, u); bad += 1; continue
            have[allS[n]] = u
        json.dump(have, open(path, "w"), ensure_ascii=False, indent=0, sort_keys=True)
        print(f"merged; {sum(1 for s in allS if s in have)}/{len(allS)} done; {bad} bad lines")
main()
