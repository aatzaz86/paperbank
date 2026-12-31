# -*- coding: utf-8 -*-
"""Helpers for the Class 9 Biology end-of-chapter EXERCISE drafts (biology9_exercise*.py).

Book: PECTAA web textbook "Biology 9" English medium, 2025-26 edition (Revised National Curriculum 2023), the edition
listed on pectaa.edu.pk > Curriculum & Compliance > e-books, Class IX, "Biology (EM) 2025-26". Printed page = PDF page.
Exercise sections in the book: A MCQs, B Short answers, C "Write answers in detail" (long), D Inquisitive questions.
On the site: MCQ -> mcq; Short -> short (2 marks); Long and Inquisitive -> long, as part (a) 5 marks or part (b) 4 marks
(chosen per question: a whole process or comparison -> a; a narrower note -> b).

Every item: ex=True, exn = the book's own label ("Long 3.5"), rem = True when ALP 2026-27 (Notification 1238) removes
that exercise item or its topic (read from exclusions-punjab-9-biology.json / the topics file, never typed by hand;
all Inquisitive questions are deleted), board = old-paper keys (src/data/oldpapers-punjab-9-biology.json) of board
questions that ask the SAME question ("type|key" when a key exists for more than one type).
q_ur / o_ur = Urdu (⟨ ⟩ = left-to-right). Questions keep the book's wording; figure-only items are left out."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-9-biology.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-9-biology.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long", "Inquisitive": "inquisitive"}


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"][_CAT[kind]]
    return listed == "all" or no in listed or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, q_ur, board, diff):
    no = f"{ch}.{no}"
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {no}", rem=_rem(ch, kind, no, sec),
                board=list(board), q=q, q_ur=q_ur)


def M(ch, no, page, sec, q, o, a, why, q_ur, o_ur=None, board=(), diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, q_ur, board, diff)
    d.update(o=o, a=a, why=why, o_ur=o_ur)
    return d


def S(ch, no, page, sec, q, ans, q_ur, board=(), diff="easy"):
    """Short answer question (book section B)."""
    d = _base(ch, "Short", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def L(ch, no, page, sec, part, q, ans, q_ur, board=(), diff="medium"):
    """Detailed answer question (book section C), long part (a) or (b)."""
    d = _base(ch, "Long", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans, part=part)
    return d


def I(ch, no, page, sec, q, ans, q_ur, board=(), diff="hard"):
    """Inquisitive question (book section D); all deleted by ALP 2026-27, kept with the "Not in 2027" label."""
    d = _base(ch, "Inquisitive", no, page, sec, q, q_ur, board, diff)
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
