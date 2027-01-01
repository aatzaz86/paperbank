# -*- coding: utf-8 -*-
"""Helpers for the Class 10 Computer Science & Entrepreneurship end-of-unit EXERCISE drafts (computer10_exercise*.py).

Book: PECTAA web textbook "Computer Science and Entrepreneurship 10", 2026-27 (Revised National Curriculum 2023), listed on
pectaa.edu.pk > Curriculum & Compliance > e-books, Class X, "Computer 10 (2026-27)" (Drive PDF "Computer 10 web version.pdf",
140 pages, image only). Printed page = PDF page - 3. This is a slightly later printing than the one the rest of the
Computer 10 bank was written from (its pages run about 2 ahead, and some exercise questions were reworded or replaced), and
it is the printing the ALP 2026-27 page numbers refer to. Only the EXERCISE at the end of each unit (owner: "exercise har
chapter k end pay hotay hain"). Unit 2 is deleted for 2027 but is added anyway, every item marked (owner: "2 b daal do but
likh do sath not in alp 2027"). Book sections: Multiple Choice Questions, Short Questions, Long Questions; labels
"MCQ 3.4", "Short 3.4", "Long 3.4" (unit.number).
On the site: MCQ -> mcq; Short -> short; Long -> long, 4 marks, part (a) and (b) alternating within a unit (the board asks
one 8-mark question per unit, printed as (a) + (b) from the same unit).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (notification 1266) lists that exercise item or removes
its unit (read from src/data/exclusions-punjab-10-computer.json, never typed by hand). The ALP lists exercise numbers
one by one, so an item it does not list stays live even if it touches a removed topic; its sec is then a live topic.
No board tags: the book is new in 2026-27, so there are no board papers yet.
Urdu (q_ur / o_ur) comes from scripts/drafts/computer10_exercise_urdu.json, or from src/data/urdu/punjab-10-computer.json
when the same English line is already there (⟨ ⟩ = left-to-right). Book misprints are fixed and noted at the item."""
import json, os

_EXC = json.load(open("src/data/exclusions-punjab-10-computer.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-10-computer.json", encoding="utf-8"))["chapters"]
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long"}
_UR = {}
for _p in ("src/data/urdu/punjab-10-computer.json", "scripts/drafts/computer10_exercise_urdu.json"):
    if os.path.exists(_p):
        _UR.update(json.load(open(_p, encoding="utf-8")))
MISSING_UR = []


def _ur(en):
    if en in _UR:
        return _UR[en]
    MISSING_UR.append(en)
    return None


def _rem(ch, kind, no):
    ex = _EXC.get(str(ch), {}).get("exercise", {})
    return ex == "all" or no in ex.get(_CAT[kind], [])


def _base(ch, kind, no, page, sec, q, diff):
    assert (ch, sec) in _SECS, (ch, sec)
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {ch}.{no}", rem=_rem(ch, kind, no),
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


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[])
    for d in items:
        if "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
