# -*- coding: utf-8 -*-
"""Builder for KP (Khyber Pakhtunkhwa) Inter banks, Class 11 and 12 (HSSC-I / HSSC-II).

KP Inter science, maths and computer papers are English medium, so these banks print English only (empty Urdu map,
like the Balochistan and Federal Class 11 banks; the app hides the paper-language switch when the Urdu map is empty).

The KP HSSC paper (BISE Peshawar model papers 2024 + Table of Specification) has long questions (ERQs) of two parts:
science (a) 5 + (b) 4 = 9 marks, mathematics (a) 5 + (b) 5 = 10 marks. Computer Science asks whole 8-mark ERQs.

Draft format: a module with dict U keyed by chapter number:
  MCQ:   (sec, diff, q, [correct, wrong, wrong, wrong], why)
  SHORT: (sec, diff, q, ans)
  LONG:  (sec, diff, part, q, ans)      part = "a" (the 5-mark part) or "b" (the 4-mark / second part)
build() writes src/data/banks/<key>.json, topics-<key>.json and an empty urdu/<key>.json."""
import json, random

KINDS = {"a": "descriptive", "b": "numerical"}


def build(drafts, units, secs, key, pre, textbook, book, part_marks):
    U = {}
    for d in drafts:
        for k, v in d.U.items():
            assert k not in U, f"chapter {k} twice"
            U[k] = v
    mcq, short, long_ = [], [], []
    for u in sorted(U):
        assert u in units, f"chapter {u} not in UNITS"
        dom = U[u]

        def chk(sec, q):
            assert sec in secs, f"unknown section {sec}: {q}"
            assert sec.split(".")[0] == str(u), f"section {sec} not in chapter {u}: {q}"

        for i, (sec, diff, q, opts, why) in enumerate(dom["MCQ"], 1):
            chk(sec, q)
            assert diff in ("easy", "medium", "hard"), q
            assert len(opts) == 4 and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"{pre}-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"{pre}-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
        for i, (sec, diff, q, ans) in enumerate(dom["SHORT"], 1):
            chk(sec, q)
            short.append(dict(id=f"{pre}-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft"))
        for i, (sec, diff, part, q, ans) in enumerate(dom.get("LONG", []), 1):
            chk(sec, q)
            assert part in part_marks, f"part {part}: {q}"
            long_.append(dict(id=f"{pre}-C{u}-L{i:02d}", ch=u, sec=sec, page=0, diff=diff, part=part, marks=part_marks[part],
                              kind=KINDS[part], q=q, ans=ans, status="draft"))
    qs = [x["q"] for x in mcq + short + long_]
    dup = {q for q in qs if qs.count(q) > 1}
    assert not dup, f"duplicate question: {dup}"
    board, cls, subject = key.split("-", 2)
    json.dump(dict(board=board, **{"class": int(cls)}, subject=subject, textbook=textbook, mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in units:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        if used:
            chapters[str(u)] = [dict(sec=s, label=s, name=secs[s], page=0, removed=False) for s in used]
    json.dump(dict(book=book, chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    for u in units:
        if u in U:
            c = {k: sum(1 for x in lst if x["ch"] == u) for k, lst in (("mcq", mcq), ("short", short))}
            c.update({f"long_{p}": sum(1 for x in long_ if x["ch"] == u and x["part"] == p) for p in part_marks})
            print(u, units[u], c)
    print(key, "total", len(mcq), len(short), len(long_))
