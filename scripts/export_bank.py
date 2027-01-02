"""Build the app's data files from the question drafts.
Usage: python3 scripts/export_bank.py            (all subjects; class 10 entries are named e.g. physics10)
       python3 scripts/export_bank.py chemistry  (one subject)
For each subject:
- src/data/banks/punjab-9-<subject>.json      (textbook-based questions)
- src/data/oldpapers-punjab-9-<subject>.json  (board papers 2022-2025 with repeat counts)
MCQ options are shuffled with a fixed seed so correct answers are spread over a-d."""
import json, os, random, collections, sys, re

ROMAN = {"a": "i", "b": "ii", "c": "iii", "d": "iv"}
def roman_parts(t):
    """(a) (b) inside one long part would clash with the paper's own parts (a)/(b): write them (i) (ii) instead."""
    return re.sub(r"\(([a-d])\)", lambda m: f"({ROMAN[m.group(1)]})", t)

SUBJECTS = {
    "physics": dict(prefix="P9", textbook="PCTB 2026-27, English medium",
                    drafts=["scripts/drafts/physics9_ch1_3.py", "scripts/drafts/physics9_ch4_9.py", "scripts/drafts/physics9_exercise.py",
                            "scripts/drafts/physics9_exercise_b.py", "scripts/drafts/physics9_exercise_c.py"],
                    long_marks={"a": 4, "b": 5}, long_kind={"a": "descriptive", "b": "numerical"},
                    oldpapers="scripts/drafts/oldpapers_p9.py",
                    # 2022 was a smart-syllabus year in physics: any 4 of 8 short questions for 10 marks
                    short_rule={2022: (4, 2.5)}),
    "chemistry": dict(prefix="C9", textbook="PCTB new curriculum, 2025-26 English medium",
                      drafts=["scripts/drafts/chemistry9_ch1_4.py", "scripts/drafts/chemistry9_ch5_11.py", "scripts/drafts/chemistry9_exercise.py",
                              "scripts/drafts/chemistry9_exercise_b.py", "scripts/drafts/chemistry9_exercise_c.py"],
                      long_marks={"a": 5, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"},
                      oldpapers="scripts/drafts/oldpapers_c9.py", short_rule={}),
    "biology": dict(prefix="B9", textbook="PCTB new curriculum, 2025-26 English medium",
                    drafts=["scripts/drafts/biology9_ch1_5.py", "scripts/drafts/biology9_ch6_10.py", "scripts/drafts/biology9_exercise.py",
                            "scripts/drafts/biology9_exercise_b.py", "scripts/drafts/biology9_exercise_c.py"],
                    long_marks={"a": 5, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"},
                    oldpapers="scripts/drafts/oldpapers_b9.py", short_rule={}),
    "mathematics": dict(prefix="M9", textbook="PCTB new curriculum, 2025-26 English medium",
                        drafts=["scripts/drafts/math9_ch1_6.py", "scripts/drafts/math9_ch7_13.py", "scripts/drafts/math9_exercise.py",
                                "scripts/drafts/math9_exercise_b.py", "scripts/drafts/math9_exercise_c.py"],
                        long_marks={"a": 4, "b": 4}, long_kind={"a": "numerical", "b": "numerical"},
                        oldpapers="scripts/drafts/oldpapers_m9.py",
                        # old maths papers: any 6 of 9 short questions (2 marks); 3 long questions with Q9 compulsory,
                        # but 2022 (smart syllabus) asked for any 2
                        roman_subparts=True, short_default=(6, 2), long_attempt=3, long_rule={2022: 2},
                        long_note="Attempt any 3 questions; question 9 is compulsory.",
                        long_note_rule={2022: "Attempt any 2 questions."}, short_rule={}),
    "computer": dict(prefix="CS9", textbook="PCTB revised 2026-27 (Computer Science & Entrepreneurship)",
                     drafts=["scripts/drafts/computer9_ch1_4.py", "scripts/drafts/computer9_ch5_9.py", "scripts/drafts/computer9_exercise.py",
                             "scripts/drafts/computer9_exercise_b.py", "scripts/drafts/computer9_exercise_u2.py"],
                     why="scripts/drafts/why_punjab-9-computer.json",
                     long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"},
                     oldpapers="scripts/drafts/oldpapers_cs9.py",
                     # 2026 papers: any 4 of 6 short questions (2 marks); Q5-Q7 one 8-mark question each, attempt any 2
                     short_default=(4, 2), long_attempt=2, long_rule={}, long_note="Attempt any 2 questions.",
                     long_note_rule={}, short_rule={}),
    "physics10": dict(subject="physics", cls=10, prefix="P10", textbook="PECTAA 2026-27, English medium",
                      drafts=["scripts/drafts/physics10_ch10_15.py", "scripts/drafts/physics10_ch16_21.py",
                              "scripts/drafts/physics10_exercise.py", "scripts/drafts/physics10_exercise_b.py"],
                      long_marks={"a": 4, "b": 5}, long_kind={"a": "descriptive", "b": "numerical"},
                      oldpapers="scripts/drafts/oldpapers_p10.py", short_rule={}),
    "chemistry10": dict(subject="chemistry", cls=10, prefix="C10", textbook="PECTAA 2026-27, English medium",
                        drafts=["scripts/drafts/chemistry10_ch14_19.py", "scripts/drafts/chemistry10_ch20_26.py",
                                "scripts/drafts/chemistry10_exercise.py", "scripts/drafts/chemistry10_exercise_b.py"],
                        long_marks={"a": 5, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"},
                        oldpapers="scripts/drafts/oldpapers_c10.py", short_rule={}),
    "mathematics10": dict(subject="mathematics", cls=10, prefix="M10", textbook="PCTB new curriculum, 2025-26 English medium",
                          drafts=["scripts/drafts/math10_ch1_6.py", "scripts/drafts/math10_ch7_12.py"],
                          long_marks={"a": 4, "b": 4}, long_kind={"a": "numerical", "b": "numerical"},
                          oldpapers="scripts/drafts/oldpapers_math10.py", roman_subparts=True, short_rule={}),
    "biology10": dict(subject="biology", cls=10, prefix="B10", textbook="PCTB new curriculum, 2025-26 English medium",
                      drafts=["scripts/drafts/bio10_ch1_5.py", "scripts/drafts/bio10_ch6_10.py", "scripts/drafts/biology10_exercise.py", "scripts/drafts/biology10_exercise_b.py"],
                      long_marks={"a": 5, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"},
                      oldpapers="scripts/drafts/oldpapers_bio10.py", short_rule={}),
    # whole 10-mark long questions (exercise questions), stored as part "a"; no part "b"
    "pakstudies10": dict(subject="pakstudies", cls=10, prefix="PS10", textbook="PCTB Mutalia-e-Pakistan 10, Urdu medium (questions in English, Urdu wording in the Urdu file)",
                         drafts=["scripts/drafts/pakstudies10_ch1_3.py", "scripts/drafts/pakstudies10_ch5_8.py"],
                         # MCQs only from the book exercise (the first N of each chapter in the drafts); counts read from the book
                         ex_mcq={1: 8, 2: 10, 3: 10, 5: 8, 6: 8, 8: 8},
                         long_marks={"a": 10, "b": 10}, long_kind={"a": "descriptive", "b": "descriptive"},
                         oldpapers="scripts/drafts/oldpapers_ps10.py", short_rule={}),
    # new book in 2026-27: no board papers yet
    "computer10": dict(subject="computer", cls=10, prefix="CS10", textbook="PECTAA 2026-27 (Computer Science & Entrepreneurship), English medium",
                       drafts=["scripts/drafts/computer10_ch1_4.py", "scripts/drafts/computer10_ch5_8.py",
                               "scripts/drafts/computer10_exercise.py", "scripts/drafts/computer10_exercise_b.py"],
                       long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    # Class 11 (1st year): new PECTAA book 2025; part (a) 5 marks descriptive, part (b) 3 marks numerical
    "physics11": dict(subject="physics", cls=11, prefix="P11", textbook="PECTAA 1st edition 2025, English medium",
                      drafts=["scripts/drafts/physics11_ch1_4.py", "scripts/drafts/physics11_ch5_8.py", "scripts/drafts/physics11_ch9_12.py",
                              "scripts/drafts/physics11_exercise.py", "scripts/drafts/physics11_exercise_b.py", "scripts/drafts/physics11_exercise_c.py"],
                      long_marks={"a": 5, "b": 3}, long_kind={"a": "descriptive", "b": "numerical"}, oldpapers=None),
    "mathematics11": dict(subject="mathematics", cls=11, prefix="M11", textbook="PECTAA 1st edition 2025, English medium",
                          drafts=["scripts/drafts/math11_ch1_7.py", "scripts/drafts/math11_ch9_14.py",
                                  "scripts/drafts/math11_exercise_u1_3.py", "scripts/drafts/math11_exercise_u4_5.py", "scripts/drafts/math11_exercise_u6.py",
                                  "scripts/drafts/math11_exercise_u7_9.py", "scripts/drafts/math11_exercise_u10_11.py", "scripts/drafts/math11_exercise_u12_13.py",
                                  "scripts/drafts/math11_exercise_u14.py"],
                          long_marks={"a": 5, "b": 5}, long_kind={"a": "numerical", "b": "numerical"}, oldpapers=None, roman_subparts=True, short_rule={}),
    "biology11": dict(subject="biology", cls=11, prefix="B11", textbook="PECTAA 1st edition 2025, English medium",
                      drafts=["scripts/drafts/bio11_ch1_6.py", "scripts/drafts/bio11_ch8_12.py",
                              "scripts/drafts/biology11_exercise_a.py", "scripts/drafts/biology11_exercise_b.py",
                              "scripts/drafts/biology11_exercise_c.py", "scripts/drafts/biology11_exercise_d.py"],
                      long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    "chemistry11": dict(subject="chemistry", cls=11, prefix="C11", textbook="PECTAA 1st edition 2025, English medium",
                        drafts=["scripts/drafts/chem11_ch1_7.py", "scripts/drafts/chem11_ch8_14.py",
                                "scripts/drafts/chemistry11_exercise_a.py", "scripts/drafts/chemistry11_exercise_b.py",
                                "scripts/drafts/chemistry11_exercise_c.py", "scripts/drafts/chemistry11_exercise_d.py"],
                        long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    # Class 12 (2nd year): new PECTAA book 2026; chapters numbered 13-21
    "physics12": dict(subject="physics", cls=12, prefix="P12", textbook="PECTAA 2026, English medium",
                      drafts=["scripts/drafts/physics12_ch13_15.py", "scripts/drafts/physics12_ch16_18.py", "scripts/drafts/physics12_ch19_21.py",
                              "scripts/drafts/physics12_exercise_a.py", "scripts/drafts/physics12_exercise_b.py",
                              "scripts/drafts/physics12_exercise_c.py", "scripts/drafts/physics12_exercise_d.py"],
                      long_marks={"a": 5, "b": 3}, long_kind={"a": "descriptive", "b": "numerical"}, oldpapers=None),
    "mathematics12": dict(subject="mathematics", cls=12, prefix="M12", textbook="PECTAA 2026, English medium",
                          drafts=["scripts/drafts/math12_ch1_6.py", "scripts/drafts/math12_ch7_11.py"],
                          long_marks={"a": 5, "b": 5}, long_kind={"a": "numerical", "b": "numerical"}, oldpapers=None, roman_subparts=True, short_rule={}),
    "chemistry12": dict(subject="chemistry", cls=12, prefix="C12", textbook="PECTAA 2026, English medium",
                        drafts=["scripts/drafts/chem12_ch17_24.py", "scripts/drafts/chem12_ch25_33.py",
                                "scripts/drafts/chemistry12_exercise_a.py", "scripts/drafts/chemistry12_exercise_b.py",
                                "scripts/drafts/chemistry12_exercise_c.py", "scripts/drafts/chemistry12_exercise_d.py"],
                        long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    "biology12": dict(subject="biology", cls=12, prefix="B12", textbook="PECTAA 2026, English medium",
                      drafts=["scripts/drafts/bio12_ch13_18.py", "scripts/drafts/bio12_ch19_25.py"],
                      long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    "computer12": dict(subject="computer", cls=12, prefix="CS12", textbook="PECTAA 2026 (Computer Science & Entrepreneurship), English medium",
                       drafts=["scripts/drafts/cs12_ch1_4.py", "scripts/drafts/cs12_ch6_9.py"],
                       long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    # Class 12 Pakistan Studies: whole 8-mark long questions (exercise questions), stored as part "a"; no part "b"
    "pakstudies12": dict(subject="pakstudies", cls=12, prefix="PS12", textbook="PECTAA Mutalia-e-Pakistan 12 (2026), Urdu medium (questions in English, Urdu wording in the Urdu file)",
                         drafts=["scripts/drafts/pakstudies12.py", "scripts/drafts/pakstudies12_exercise.py"],
                         ex_mcq={1: 8, 2: 10, 4: 5, 5: 10},
                         long_marks={"a": 8, "b": 8}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
    "computer11": dict(subject="computer", cls=11, prefix="CS11", textbook="PECTAA 2025 (Computer Science & Entrepreneurship), English medium",
                       drafts=["scripts/drafts/cs11_ch1_5.py", "scripts/drafts/cs11_ch6_9.py",
                               "scripts/drafts/computer11_exercise.py", "scripts/drafts/computer11_exercise_b.py"],
                       why="scripts/drafts/why_punjab-11-computer.json",
                       long_marks={"a": 4, "b": 4}, long_kind={"a": "descriptive", "b": "descriptive"}, oldpapers=None),
}

def load(path):
    ns = {}
    exec(open(path, encoding="utf-8").read(), ns)
    return ns


def board_papers(cfg):
    """(type, key) -> set of board paper ids, from the old-papers draft."""
    seen = collections.defaultdict(set)
    if cfg.get("oldpapers"):
        for p in load(cfg["oldpapers"])["PAPERS"]:
            for it in p["items"]:
                seen[(it["type"], it["key"])].add(p["id"])
                seen[("@", f"{p['id']}:{it['no']}")].add(p["id"])  # one exact paper item, for exercise board tags
    return seen


def exercise_fields(q, kind, seen):
    """Extra fields of a book-exercise question: exn (the book's label, "CRQ 1.5"), rem (removed by ALP 2026-27)
    and bp (ids of board papers that asked the same question, newest first). Board keys are "type|key", or a bare key
    that belongs to one question type in the old papers (the item's own type wins when the key has several), or
    "@<paper id>:<question no>" for one exact question of one paper (maths, where the keys name a whole topic)."""
    if not q.get("ex"):
        return {}
    out = {"ex": True}
    if q.get("exn"): out["exn"] = q["exn"]
    if q.get("rem"): out["rem"] = True
    pids = set()
    for k in q.get("board", ()):
        if k.startswith("@"):  # "@2026L-G1:5a": that one question of that paper
            hit = seen.get(("@", k[1:]))
        elif "|" in k:
            t, k2 = k.split("|", 1)
            hit = seen.get((t, k2))
        else:
            types = [t for (t, kk) in seen if kk == k]
            t = kind if kind in types else (types[0] if len(types) == 1 else None)
            hit = seen.get((t, k)) if t else None
        if not hit:
            raise SystemExit(f"board key not found or ambiguous: {k!r} on {q.get('exn')} ({q['q'][:50]})")
        pids |= hit
    if pids:
        out["bp"] = sorted(pids, key=lambda i: (i[:4], i), reverse=True)
    return out

def export(name, cfg):
    subject, cls = cfg.get("subject", name), cfg.get("cls", 9)
    drafts = [load(p) for p in cfg["drafts"] if os.path.exists(p)]
    # Optional fuller "Why" explanations for the online test: scripts/drafts/why_<name>.json maps question text -> explanation.
    why_path = cfg.get("why", f"scripts/drafts/why_{name}.json")
    why_override = json.load(open(why_path, encoding="utf-8")) if os.path.exists(why_path) else {}
    bank = {"board": "punjab", "class": cls, "subject": subject, "textbook": cfg["textbook"], "mcq": [], "short": [], "long": []}
    count = collections.Counter()

    def nid(ch, kind):
        count[(ch, kind)] += 1
        return f"{cfg['prefix']}-C{ch}-{kind}{count[(ch, kind)]:02d}"

    seen = board_papers(cfg)
    urdu = {}  # English -> Urdu typed with the question (q_ur / o_ur), merged into src/data/urdu at the end
    def add_ur(q):
        if q.get("q_ur"): urdu[q["q"]] = q["q_ur"]
        for en, ur in zip(q.get("o") or [], q.get("o_ur") or []):
            if ur: urdu[en] = ur
    rng = random.Random(20261128)
    # DUP: a book-exercise question that the bank already has (same text): that bank question becomes the exercise item
    same = {x["dup"]: x for d in drafts for x in d.get("DUP", [])}
    used = set()
    def ex_same(q):
        x = same.get(q["q"])
        if x is None or q.get("ex"):
            return q
        used.add(q["q"])
        return dict(q, ex=True, exn=x["exn"], rem=x["rem"], board=[])
    for d in drafts:
        d["MCQ"] = [ex_same(q) for q in d["MCQ"]]
        d["SHORT"] = [ex_same(q) for q in d["SHORT"]]
        d["LONG_A"] = [ex_same(q) for q in d["LONG_A"]]
        d["LONG_B"] = [ex_same(q) for q in d["LONG_B"]]
    if set(same) - used:
        raise SystemExit(f"DUP text not found in the bank: {sorted(set(same) - used)[:3]}")
    for d in drafts:
        for q in d["MCQ"]:
            if "ex_mcq" in cfg and not q.get("ex") and count[(q["ch"], "M")] >= cfg["ex_mcq"].get(q["ch"], 0):
                continue  # text MCQ, not in the book exercise: the board sets MCQs from the exercise only
            order = list(range(4))
            rng.shuffle(order)
            opts = [q["o"][i] for i in order]
            bank["mcq"].append({"id": nid(q["ch"], "M"), "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"],
                                "q": q["q"], "o": opts, "a": order.index(q["a"]), "why": why_override.get(q["q"], q["why"]), "status": "draft",
                                **exercise_fields(q, "mcq", seen)})
            add_ur(q)
        for q in d["SHORT"]:
            bank["short"].append({"id": nid(q["ch"], "S"), "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"],
                                  "q": q["q"], "ans": q["ans"], "status": "draft", **exercise_fields(q, "short", seen)})
            add_ur(q)
        for part, key in (("a", "LONG_A"), ("b", "LONG_B")):
            for q in d[key]:
                kind = q.get("kind", cfg["long_kind"][part])
                if cfg.get("roman_subparts"):
                    q = dict(q, q=roman_parts(q["q"]), ans=roman_parts(q["ans"]))
                bank["long"].append({"id": nid(q["ch"], "L" + part.upper()), "ch": q["ch"], "sec": q["sec"], "page": q["page"],
                                     "diff": q["diff"], "part": part, "marks": cfg["long_marks"][part], "kind": kind, "q": q["q"],
                                     "ans": q["ans"], "status": "draft", **exercise_fields(q, "long", seen)})
                add_ur(q)
    json.dump(bank, open(f"src/data/banks/punjab-{cls}-{subject}.json", "w"), ensure_ascii=False, indent=1)
    print(name, "bank:", {k: len(v) for k, v in bank.items() if isinstance(v, list)}, "answers:", dict(collections.Counter(q["a"] for q in bank["mcq"])))
    if urdu:
        upath = f"src/data/urdu/punjab-{cls}-{subject}.json"
        have = json.load(open(upath, encoding="utf-8"))
        new = {k: v for k, v in urdu.items() if k not in have}  # an Urdu line already in the file is kept as it is
        if new:
            have.update(new)
            json.dump(have, open(upath, "w", encoding="utf-8"), ensure_ascii=False, indent=1)  # new lines go at the end
        clash = sum(1 for k, v in urdu.items() if k in have and have[k] != v and k not in new)
        print(name, "urdu: added", len(new), "already there", len(urdu) - len(new), "(of which worded differently:", clash, ")")

    if not cfg.get("oldpapers"):
        return  # new book with no board papers yet
    op = load(cfg["oldpapers"])["PAPERS"]
    papers = []
    for p in sorted(op, key=lambda p: (-p["year"], p["group"])):
        items = []
        for it in p["items"]:
            pids = sorted(seen[(it["type"], it["key"])], reverse=True)
            # a long question printed whole (maths Q9) would share its number with an MCQ, so it gets "L"
            whole = it["type"] == "long" and it["no"].isdigit()
            row = {"id": f"OP-{p['id']}-{it['no']}{'L' if whole else ''}", "type": it["type"], "no": it["no"], "q": it["q"], "ch": it["ch"], "sec": it["sec"],
                   "st": it["st"], "key": it["key"], "asked": len(pids), "papers": pids}
            if it["type"] == "mcq":
                row["o"] = it["o"]
                if it["a"] is not None: row["a"] = it["a"]
            if it["type"] == "long": row.update(marks=it["marks"], part=it["no"][-1])
            items.append(row)
        paper = {"id": p["id"], "year": p["year"], "group": p["group"], "board": p["board"], "note": p.get("note", ""), "items": items}
        rule = cfg["short_rule"].get(p["year"], cfg.get("short_default"))
        if rule:
            paper["shortAttempt"], paper["shortMarks"] = rule
        if "long_attempt" in cfg:
            paper["longAttempt"] = cfg["long_rule"].get(p["year"], cfg["long_attempt"])
            paper["longNote"] = cfg["long_note_rule"].get(p["year"], cfg["long_note"])
        papers.append(paper)
    out = {"subject": subject, "class": cls, "board": "punjab",
           "about": "Annual board papers typed from scans (physics, chemistry, biology, maths: 2022-2025, old textbook; computer: 2026 only). st: cur = topic in the 2026-27 syllabus, rem = topic removed by ALP 2026-27, old = not in the new book.",
           "papers": papers}
    json.dump(out, open(f"src/data/oldpapers-punjab-{cls}-{subject}.json", "w"), ensure_ascii=False, indent=1)
    print(name, "old papers:", len(papers), "questions:", sum(len(p["items"]) for p in papers))

for s in (sys.argv[1:] or SUBJECTS):
    export(s, SUBJECTS[s])
