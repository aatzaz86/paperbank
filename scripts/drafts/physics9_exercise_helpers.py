# -*- coding: utf-8 -*-
"""Helpers for the Class 9 Physics end-of-chapter EXERCISE drafts (physics9_exercise*.py).

Book: PECTAA web textbook "Physics 9" English medium (Updated/Revised National Curriculum 2023), the edition
listed on pectaa.edu.pk > Curriculum & Compliance > e-books, Class IX, "Physics 9 (EM)". Printed page = PDF page.
Exercise sections in the book: A MCQs, B Short Answer, C Constructed Response (CRQ), D Comprehensive, E Numerical.
On the site: MCQ -> mcq; Short and CRQ -> short (2 marks); Comprehensive -> long (a) 4 marks; Numerical -> long (b) 5 marks.

Every item: ex=True, exn = the book's own label ("CRQ 1.5"), rem = True when ALP 2026-27 (Notification 1238)
removes that exercise item or its topic (read from exclusions-punjab-9-physics.json / topics file, not typed by hand),
board = old-paper keys (src/data/oldpapers-punjab-9-physics.json) of board questions that ask the SAME question
("type|key" when a key exists for more than one type). q_ur / o_ur = Urdu (PCTB Urdu-medium terms; ⟨ ⟩ = left-to-right).
Questions keep the book's wording; only figure data is put into words where the book points to a figure."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-9-physics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-9-physics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Comprehensive": "comprehensive", "Numerical": "numerical"}


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"][_CAT[kind]]
    return any(x.split(" ")[0] == no for x in listed) or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, q_ur, board, diff):
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {no}", rem=_rem(ch, kind, no, sec),
                board=list(board), q=q, q_ur=q_ur)


def M(ch, no, page, sec, q, o, a, why, q_ur, o_ur=None, board=(), diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, q_ur, board, diff)
    d.update(o=o, a=a, why=why, o_ur=o_ur)
    return d


def S(ch, no, page, sec, q, ans, q_ur, board=(), diff="easy"):
    """Short Answer question (book section B)."""
    d = _base(ch, "Short", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def C(ch, no, page, sec, q, ans, q_ur, board=(), diff="medium"):
    """Constructed Response Question (book section C), used as a short question."""
    d = _base(ch, "CRQ", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def D(ch, no, page, sec, q, ans, q_ur, board=(), diff="medium"):
    """Comprehensive Question (book section D), used as long part (a)."""
    d = _base(ch, "Comprehensive", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def N(ch, no, page, sec, q, ans, q_ur, board=(), diff="medium"):
    """Numerical Problem (book section E), used as long part (b). Answers checked by scripts/check_physics9_exercise.py."""
    d = _base(ch, "Numerical", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d
