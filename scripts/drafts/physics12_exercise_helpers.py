# -*- coding: utf-8 -*-
"""Helpers for the Class 12 Physics end-of-chapter EXERCISE drafts (physics12_exercise_a.py ... _d.py).

Book: PECTAA "Physics 12" English medium, 2026 (chapters numbered 13-21; 186-page PDF "12th Class Physics PECTAA New Text
Book 2026" as shared by taleem360.com; printed page = PDF page - 3), the same book and print as the rest of the Physics 12
bank. Only the EXERCISE at the end of each chapter (owner: "physics 12, only exercise in the end"). Book sections: Multiple
Choice Questions, Short Answer Questions, Constructed Response Questions (CRQ), Comprehensive Questions, Numerical Problems,
every item numbered chapter.number ("13.4"), as the ALP lists them.
Labels: "MCQ 13.5", "Short 13.2", "CRQ 13.4", "Comprehensive 13.3", "Numerical 13.6".
On the site: MCQ -> mcq; Short and CRQ -> short; Comprehensive -> long (a) 5 marks; Numerical -> long (b) 3 marks
(the Class 12 pattern: (a) 5 descriptive + (b) 3 numerical).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1258, 14 Nov 2026, physics pp. 22-23)
lists that exercise item or removes its topic (read from exclusions-punjab-12-physics.json / the topics file, never typed;
pass rem= only for a question split into a live and a removed part). No chapter is deleted whole.
When the site's bank already has the SAME question, the draft lists it with X(...) instead of adding a copy: export_bank.py
then marks that bank question as the exercise question (MCQs included).
No board tags (no board papers of the new book on the site) and no Urdu (Class 12 is English only).
Figure-only items are left out; figure data is put into words where the question needs it."""
import json

_EXC = json.load(open("src/data/exclusions-punjab-12-physics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-12-physics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Comprehensive": "cq", "Numerical": "numerical"}
_SEEN = set()


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"].get(_CAT[kind], [])
    return f"{ch}.{no}" in listed or (ch, sec) in _REMSEC


def _label(kind, ch, no, sub=""):
    return f"{kind} {ch}.{no}{sub}"


def _base(ch, kind, no, page, sec, q, diff, sub="", rem=None):
    assert (ch, sec) in _SECS, (ch, sec)
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    r = _rem(ch, kind, no, sec) if rem is None else rem
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=r, board=[], q=q)


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    """MCQ ch.no; o = the four options in book order, a = index of the right one."""
    assert isinstance(no, int) and len(o) == 4 and 0 <= a < 4, (ch, no)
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


def D(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Comprehensive question, long part (a), 5 marks."""
    d = _base(ch, "Comprehensive", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans, part="a")
    return d


def N(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Numerical problem, long part (b), 3 marks."""
    d = _base(ch, "Numerical", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans, part="b")
    return d


def X(kind, ch, no, sec, bank_q, sub=""):
    """The site's bank already has this question (bank_q = its text, copied exactly): mark it, add no copy."""
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return dict(dup=bank_q, exn=exn, rem=_rem(ch, kind, no, sec))


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B / DUP lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[], DUP=[])
    for d in items:
        if "dup" in d: out["DUP"].append(d)
        elif "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
