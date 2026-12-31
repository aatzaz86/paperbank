# -*- coding: utf-8 -*-
"""Helpers for the Class 9 Chemistry end-of-chapter EXERCISE drafts (chemistry9_exercise*.py).

Book: PECTAA web textbook "Chemistry 9" English medium, 2025-26 edition (Updated/Revised National Curriculum 2023), listed
on pectaa.edu.pk > Curriculum & Compliance > e-books, Class IX, "Chemistry (EM) 2025-26". Printed page = PDF page - 4
(the same page numbers as the topics and exclusions files).
Exercise sections in the book: 1 Tick the correct answer (MCQ), 2 Questions for Short Answers, 3 Constructed Response
Questions (CRQ), 4 Descriptive Questions, 5 Investigative Questions. The book numbers them (i), (ii) ...; we label them
"MCQ 3.4", "Short 3.4", "CRQ 3.4", "Descriptive 3.4", "Investigative 3.1" (chapter.number).
On the site: MCQ -> mcq; Short and CRQ -> short (2 marks); Descriptive and Investigative -> long, part (a) 5 marks or
part (b) 4 marks (chosen per question: a whole process, comparison or two-part question -> a; a narrower note or a
calculation -> b).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 removes that exercise item or its topic (read from
exclusions-punjab-9-chemistry.json / the topics file, never typed by hand), board = old-paper keys
(src/data/oldpapers-punjab-9-chemistry.json) of board questions that ask the SAME question ("type|key" when a key exists
for more than one type). q_ur / o_ur = Urdu (⟨ ⟩ = left-to-right). Questions keep the book's wording (obvious misprints
fixed); figure or table data is put into words; MCQ 9.4 is left out because none of its options is correct."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-9-chemistry.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-9-chemistry.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Descriptive": "dq", "Investigative": "iq"}
_ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii"]


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"].get(_CAT[kind], [])
    return listed == "all" or _ROMAN[no - 1] in listed or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, q_ur, board, diff):
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {ch}.{no}", rem=_rem(ch, kind, no, sec),
                board=list(board), q=q, q_ur=q_ur)


def M(ch, no, page, sec, q, o, a, why, q_ur, o_ur=None, board=(), diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, q_ur, board, diff)
    d.update(o=o, a=a, why=why, o_ur=o_ur)
    return d


def S(ch, no, page, sec, q, ans, q_ur, board=(), diff="easy"):
    """Question for short answer (book section 2)."""
    d = _base(ch, "Short", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def C(ch, no, page, sec, q, ans, q_ur, board=(), diff="medium"):
    """Constructed response question (book section 3), asked as a short question."""
    d = _base(ch, "CRQ", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans)
    return d


def D(ch, no, page, sec, part, q, ans, q_ur, board=(), diff="medium"):
    """Descriptive question (book section 4), long part (a) or (b)."""
    d = _base(ch, "Descriptive", no, page, sec, q, q_ur, board, diff)
    d.update(ans=ans, part=part)
    return d


def I(ch, no, page, sec, part, q, ans, q_ur, board=(), diff="hard"):
    """Investigative question (book section 5), long part (a) or (b)."""
    d = _base(ch, "Investigative", no, page, sec, q, q_ur, board, diff)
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
