# -*- coding: utf-8 -*-
"""Helpers for the Class 11 Physics end-of-chapter EXERCISE drafts (physics11_exercise.py, physics11_exercise_b.py).

Book: PECTAA "Physics 11" English medium, 1st edition 2025 (pectaa.edu.pk > Curriculum & Compliance > e-books, Class XI
"Physics 11 2025-26", Drive PDF "Physics 11 NCP 2023 again send.pdf", 276 pages, image only; printed page = PDF page - 3).
The same book as the rest of the Physics 11 bank. Only the EXERCISE at the end of each chapter (owner: "exercise har chapter k
end pay hotay hain"). Book sections: Multiple Choice Questions, Short Answer Questions, Constructed Response Questions (CRQ),
Comprehensive Questions, Numerical Problems. Labels: "MCQ 1.5", "Short 1.2", "CRQ 1.4", "Comprehensive 1.3", "Numerical 1.6"
(chapter.number, as the book and the ALP). On the site: MCQ -> mcq; Short and CRQ -> short; Comprehensive -> long (a) 5 marks;
Numerical -> long (b) 3 marks (the Class 11 pattern: (a) descriptive, (b) numerical).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1239, 06 Nov 2026, pp. 36-37) lists
that exercise item or removes its topic (read from exclusions-punjab-11-physics.json / the topics file, never typed by hand).
Comprehensive questions that the ALP removes only in part are split into a live part and a removed part (labels with (i)/(ii)
or (a)/(b)); `rem=` is then passed explicitly. No chapter is deleted whole.
No board tags: the site has no Class 11 board papers yet (the book is new; catalog oldPapers is empty for Punjab 11).
No Urdu: Class 11 papers are English only on the site (PECTAA ALP 1239 model paper is English only), so q_ur/o_ur stay empty.
Figure-only items are left out; figure data is put into words where the question needs it."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-11-physics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-11-physics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Comprehensive": "cq", "Numerical": "numerical"}
_SEEN = set()


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"].get(_CAT[kind], [])
    return f"{ch}.{no}" in listed or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, diff, sub="", rem=None):
    assert (ch, sec) in _SECS, (ch, sec)
    exn = f"{kind} {ch}.{no}{sub}"
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    r = _rem(ch, kind, no, sec) if rem is None else rem
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=r, board=[], q=q)


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    assert len(o) == 4 and 0 <= a < 4, (ch, no)
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why)
    return d


def S(ch, no, page, sec, q, ans, diff="easy", sub="", rem=None):
    """Short answer question."""
    d = _base(ch, "Short", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans)
    return d


def C(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Constructed response question, asked as a short question."""
    d = _base(ch, "CRQ", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans)
    return d


def D(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None, part="a"):
    """Comprehensive question, long part (a), 5 marks (part="b" for a numerical part of a comprehensive question)."""
    d = _base(ch, "Comprehensive", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans, part=part)
    return d


def N(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Numerical problem, long part (b), 3 marks."""
    d = _base(ch, "Numerical", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans, part="b")
    return d


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[])
    for d in items:
        if "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
