# -*- coding: utf-8 -*-
"""Builder for KP (Khyber Pakhtunkhwa) task papers (English, Urdu, Islamiat) of Class 11 and 12.

The papers use the task engine (src/lib/lang.ts): each question has a kind (fmcq, tsq, fpassage ...) and a unit (chapter).
Draft format: a module with
  KINDS = {"kind": "name shown in the topic picker", ...}
  MCQ   = [(kind, unit, diff, q, [correct, wrong, wrong, wrong], why), ...]
  SHORT = [(kind, unit, diff, q, ans, extra), ...]     extra = {} or {"qs": [...], "title": "..."}
build() writes src/data/banks/<key>.json, topics-<key>.json and an empty urdu/<key>.json (task papers carry their own language)."""
import json, random


def build(d, key, pre, units, textbook, book):
    mcq, short = [], []
    for kind, unit, diff, q, opts, why in d.MCQ:
        assert kind in d.KINDS and unit in units, (kind, unit, q)
        assert diff in ("easy", "medium", "hard"), q
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{pre}-{q}").shuffle(o)
        mcq.append(dict(id=f"{pre}-M{len(mcq)+1:03d}", kind=kind, ch=unit, sec=kind, page=0, diff=diff, status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    for kind, unit, diff, q, ans, extra in d.SHORT:
        assert kind in d.KINDS and unit in units, (kind, unit, q[:60])
        assert diff in ("easy", "medium", "hard"), q[:60]
        assert set(extra) <= {"qs", "title"}, extra
        short.append(dict(id=f"{pre}-S{len(short)+1:03d}", kind=kind, ch=unit, sec=kind, page=0, diff=diff, status="draft",
                          q=q, ans=ans, **extra))
    qs = [x["q"] for x in mcq + short]
    dup = {q[:80] for q in qs if qs.count(q) > 1}
    assert not dup, f"duplicate question: {dup}"
    board, cls, subject = key.split("-", 2)
    json.dump(dict(board=board, **{"class": int(cls)}, subject=subject, textbook=textbook, mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in units:
        kinds = [k for k in d.KINDS if any(x["ch"] == u and x["kind"] == k for x in mcq + short)]
        if kinds:
            chapters[str(u)] = [dict(sec=k, label=f"{u}.{i + 1}", name=d.KINDS[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book=book, chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(key, len(mcq), "MCQs;", dict(Counter(x["kind"] for x in mcq)), dict(Counter(x["kind"] for x in short)))
