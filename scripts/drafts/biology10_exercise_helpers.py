# -*- coding: utf-8 -*-
"""Helpers for the Class 10 Biology end-of-chapter EXERCISE drafts (biology10_exercise.py, biology10_exercise_b.py).

Book: PECTAA web textbook "Biology 10" English medium, 2026-27 (Revised National Curriculum 2023), listed on
pectaa.edu.pk > Curriculum & Compliance > e-books, Class X, "Biology EM (2026-27)" (Drive PDF "biology 10 EM 2026 WM.pdf").
Printed page = PDF page - 4 (the same page numbers as the topics file). Only the EXERCISE at the end of each chapter
(owner: "exercise har chapter k end pay hotay hain"). Book sections: A MCQs, B "Write short answers",
C "Write answers in detail" (long), D "Inquisitive questions"; labels "MCQ 3.4", "Short 3.4", "Long 3.4", "Inquisitive 3.1".
On the site: MCQ -> mcq; Short -> short; Long -> long (a) 5 marks for a whole process or comparison, (b) 4 marks for a
narrower note; Inquisitive -> long (a).

Every item: ex=True, exn = the book's label, rem = True when ALP 2026-27 (PECTAA notification 1266, 20 Nov 2026) lists
that exercise item or removes its topic (read from exclusions-punjab-10-biology.json / the topics file, never typed by
hand; all Inquisitive questions are deleted). No board mentions: the new book is examined for the first time in 2027,
so there are no board papers on it yet (oldpapers-punjab-10-biology.json is empty).
Urdu (q_ur / o_ur) comes from scripts/drafts/biology10_exercise_urdu.json, or from src/data/urdu/punjab-10-biology.json
when the same English line is already there. Figure-only items (label a diagram) are left out."""
import json, os

_EXC = json.load(open("src/data/exclusions-punjab-10-biology.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-10-biology.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long", "Inquisitive": "inquisitive"}
_UR = {}
for _p in ("src/data/urdu/punjab-10-biology.json", "scripts/drafts/biology10_exercise_urdu.json"):
    if os.path.exists(_p):
        _UR.update(json.load(open(_p, encoding="utf-8")))
MISSING_UR = []


def _ur(en):
    if en in _UR:
        return _UR[en]
    MISSING_UR.append(en)
    return None


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"].get(_CAT[kind], [])
    return listed == "all" or f"{ch}.{no}" in listed or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, diff):
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {ch}.{no}", rem=_rem(ch, kind, no, sec),
                board=[], q=q, q_ur=_ur(q))


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why, o_ur=[_ur(x) for x in o])
    return d


def S(ch, no, page, sec, q, ans, diff="easy"):
    d = _base(ch, "Short", no, page, sec, q, diff)
    d.update(ans=ans)
    return d


def L(ch, no, page, sec, part, q, ans, diff="medium"):
    d = _base(ch, "Long", no, page, sec, q, diff)
    d.update(ans=ans, part=part)
    return d


def I(ch, no, page, sec, q, ans, diff="hard"):
    """Inquisitive question (book section D); all deleted by ALP 2026-27, kept with the "Not in 2027" label."""
    d = _base(ch, "Inquisitive", no, page, sec, q, diff)
    d.update(ans=ans, part="a")
    return d


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[])
    for d in items:
        if "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
