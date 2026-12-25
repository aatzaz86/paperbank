# -*- coding: utf-8 -*-
"""Reusable English-only chapter-engine builder for Inter (Class 11/12) banks.
Inter (HSSC) science/arts papers are English medium, so these banks print English only (empty Urdu map,
like the Federal Class 11 banks); the app hides the paper-language switch when the Urdu map is empty.
English-only draft format (module with dict U keyed by chapter number):
  MCQ:  (sec, diff, q, [correct, w, w, w], why)
  SHORT:(sec, diff, q, ans)
  LONG: (sec, diff, q, ans)
build() writes src/data/banks/<key>.json, topics-<key>.json and an empty urdu/<key>.json."""
import json, os, random


def build(drafts, units, secs, key, pre, textbook, book, long_marks=8):
    U = {}
    for d in drafts:
        U.update(d.U)
    mcq, short, long_ = [], [], []
    for u in sorted(U):
        dom = U[u]
        for i, (sec, diff, q, opts, why) in enumerate(dom["MCQ"], 1):
            assert sec in secs and sec.split(".")[0] == str(u) and len(opts) == 4 and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"{pre}-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"{pre}-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
        for i, (sec, diff, q, ans) in enumerate(dom["SHORT"], 1):
            assert sec in secs and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"{pre}-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft"))
        for i, (sec, diff, q, ans) in enumerate(dom["LONG"], 1):
            assert sec in secs and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"{pre}-C{u}-L{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=long_marks, kind="descriptive", q=q, ans=ans, status="draft"))
    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question"
    board, cls, subject = key.split("-")
    json.dump(dict(board=board, **{"class": int(cls)}, subject=subject, textbook=textbook, mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in units:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=secs[s], page=0, removed=False) for s in used]
    json.dump(dict(book=book, chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    for u in units:
        print(u, units[u], {k: sum(1 for x in lst if x["ch"] == u) for k, lst in (("mcq", mcq), ("short", short), ("long", long_))})
