# -*- coding: utf-8 -*-
"""Helpers for the Class 9 Computer Science & Entrepreneurship end-of-unit EXERCISE drafts (computer9_exercise*.py).

Book: PECTAA web textbook "Computer Science and Entrepreneurship 9", 2026-27 (Revised National Curriculum 2023), listed
on pectaa.edu.pk > Curriculum & Compliance > e-books, Class IX, "Computer and Entrepreneur 9 (2026-27)" (Drive PDF
"Computer 9 web version 21-5-2026.pdf"). Printed page = PDF page - 3 (the same page numbers as the topics file).
Only the EXERCISE at the end of each unit (owner: "exercise har chapter k end pay hotay hain"). Unit 2 is deleted for
2027, so its exercise is not added. Book sections: Multiple Choice Questions, Short Questions, Long Questions; we label
them "MCQ 3.4", "Short 3.4", "Long 3.4" (unit.number).
On the site: MCQ -> mcq; Short -> short (2 marks); Long -> long, 4 marks, part (a) and (b) alternating within a unit so
every unit has both parts (the board prints one 8-mark question per unit as (a) + (b) from the same unit).

Every item: ex=True, exn = the label, rem = True when ALP 1255 (14 Nov 2026) lists that exercise item or removes its topic
(read from exclusions-punjab-9-computer.json / the topics file, never typed by hand), board = old-paper keys
(src/data/oldpapers-punjab-9-computer.json, 2026 Lahore papers) of board questions that ask the SAME question.
q_ur / o_ur = Urdu (⟨ ⟩ = left-to-right). Questions keep the book's wording (obvious misprints fixed)."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-9-computer.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-9-computer.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long"}


def _rem(ch, kind, no, sec):
    ex = _EXC.get(str(ch), {}).get("exercise", {})
    if ex == "all":
        return True
    return no in ex.get(_CAT[kind], []) or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, q_ur, board, diff):
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {ch}.{no}", rem=_rem(ch, kind, no, sec),
                board=list(board), q=q, q_ur=q_ur)


def M(ch, no, page, sec, q, o, a, why, q_ur, o_ur, board=(), diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, q_ur, board, diff)
    d.update(o=o, a=a, why=why, o_ur=o_ur)
    return d


def S(ch, no, page, sec, q, ans, q_ur, board=(), diff="easy"):
    d = _base(ch, "Short", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def L(ch, no, page, sec, part, q, ans, q_ur, board=(), diff="medium"):
    d = _base(ch, "Long", no, page, sec, q, q_ur, board, diff)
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
