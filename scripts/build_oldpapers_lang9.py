"""Old board papers of the class 9 task subjects (English, Urdu; Islamiat and Tarjuma when typed) -> src/data/oldpapers-punjab-9-*.json."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import oldpapers_lang9 as op
from lang_topics import SEC

PAT = {p["subject"]: p for p in json.load(open("src/data/patterns.json"))["patterns"] if p["class"] == 9}

def key(q):
    return re.sub(r"[^\w]+", "-", (q.get("q") or "") + "|" + "|".join(q.get("o") or []), flags=re.U).strip("-").lower()[:90]

def build(subject, papers):
    removed = {c["no"] for c in PAT[subject]["chapters"] if c["excluded"]}
    out, seen = [], {}
    for pid, p in papers.items():
        items = []
        for n, it in enumerate(p["items"], 1):
            d = dict(it)
            d["id"] = f"OP-{subject[:2].upper()}-{pid}-{n}"
            d["no"] = d["task"]
            d["sec"] = SEC[subject](d)
            d["st"] = "rem" if d["ch"] in removed else "cur"
            d["key"] = key(d)
            seen.setdefault(d["key"], []).append(pid)
            items.append(d)
        parts = pid.split("-"); year = parts[0]; g = parts[-1]
        if subject == "islamiat":
            # the 2026 papers had 20 MCQs in 30 minutes; same tasks as 2027
            pass
        out.append(dict(id=pid, year=int(year), group="I" if g == "G1" else "II", board=p["board"], note=f"Paper code {p['code']}, new course (ALP)", items=items))
    for paper in out:
        for d in paper["items"]:
            d["papers"] = sorted(set(seen[d["key"]]))
            d["asked"] = len(d["papers"])
    json.dump(dict(subject=subject, **{"class": 9}, board="punjab", about="Annual 2026 board papers on the new book (Lahore), typed from the printed papers.", papers=out),
              open(f"src/data/oldpapers-punjab-9-{subject}.json", "w"), indent=1, ensure_ascii=False)
    print(subject, [(p["id"], len(p["items"])) for p in out])

build("english", op.ENGLISH)
build("urdu", op.URDU)
build("islamiat", op.ISLAMIAT)
