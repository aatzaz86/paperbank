# -*- coding: utf-8 -*-
"""Helpers for the Class 12 Chemistry end-of-chapter EXERCISE drafts (chemistry12_exercise*.py).

Book: PECTAA "Chemistry 12" English medium (2026 new book, chapters 17-33, 266-page PDF, text layer; printed page = PDF page - 3),
the same book as the rest of the Chemistry 12 bank (chem12_sec.py). Read from the 266-page PDF copy shared on Google Drive
(file "2nd Year Chemistry New Text Book", id 1UrQyX4wNZW0qaAELDnLw9dxEYJouo8Vw); PECTAA's own e-book page lists only the
2020 edition for Class XII. Only the EXERCISE at the end of each chapter (owner: "exercise har chapter k end pay hotay hain").
Book sections: Q1 Multiple Choice Questions (I, II, ...), Q2 Short Answer Questions (a, b, ...), Q3 Constructed Response
Questions (a, b, ...), Descriptive Questions (Q4, Q5, ...) and, where printed, Numerical Problems (numbered on).
Labels: "MCQ 17.3" (= MCQ III of chapter 17), "Short 17(c)", "CRQ 17(a)", "Descriptive 17.5" (= Q5), "Numerical 28.8".
On the site: MCQ -> mcq; Short and CRQ -> short; Descriptive and Numerical -> long, 4 marks, parts (a)/(b) alternating inside
a chapter (the Class 12 pattern asks (a) 4 + (b) 4, so every chapter needs both parts).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1258, 14 Nov 2026) lists that exercise
item or removes its topic (no chapter is deleted whole). rem is read from exclusions-punjab-12-chemistry.json / the topics file,
never typed (pass rem= only for a question split into a live and a removed part, e.g. Short 22(c)).
When the site's bank already has the SAME question, the draft lists it with X(...) instead of adding a copy: export_bank.py then
marks that bank question as the exercise question (MCQs included).
No board tags (no board papers of the new book on the site) and no Urdu (Class 12 is English only).
The book prints no answer key: every answer is worked out. Figure-only items are left out; figure data is put into words."""
import json, collections

_EXC = json.load(open("src/data/exclusions-punjab-12-chemistry.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-12-chemistry.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Descriptive": "descriptive", "Numerical": "numerical"}
_PART = collections.Counter()
_SEEN = set()


def _label(kind, ch, no, sub=""):
    return f"{kind} {ch}({no}){sub}" if kind in ("Short", "CRQ") else f"{kind} {ch}.{no}{sub}"


def _rem(ch, kind, no, sec, sub=""):
    e = _EXC[str(ch)]
    if e.get("whole"):
        return True
    lst = e["exercise"].get(_CAT[kind], [])
    return no in lst or (sub and f"{no}{sub}" in lst) or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, diff, sub="", rem=None):
    assert (ch, sec) in _SECS, (ch, sec)
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    r = _rem(ch, kind, no, sec, sub) if rem is None else rem
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=r, board=[], q=q)


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    """MCQ number no (I = 1, II = 2, ...); o = the four options in book order, a = index of the right one."""
    assert isinstance(no, int) and len(o) == 4 and 0 <= a < 4, (ch, no)
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why)
    return d


def S(ch, no, page, sec, q, ans, diff="easy", sub="", rem=None):
    """Short answer question, no = its letter ("a", "b", ...)."""
    d = _base(ch, "Short", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans)
    return d


def C(ch, no, page, sec, q, ans, diff="easy", sub="", rem=None):
    """Constructed response question, no = its letter ("a", "b", ...); asked as a short question."""
    d = _base(ch, "CRQ", no, page, sec, q, diff, sub, rem)
    d.update(ans=ans)
    return d


def _long(ch, kind, no, page, sec, q, ans, diff, sub, rem, lk):
    d = _base(ch, kind, no, page, sec, q, diff, sub, rem)
    _PART[ch] += 1
    d.update(ans=ans, kind=lk, part="a" if _PART[ch] % 2 else "b")
    return d


def L(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Descriptive question Q.no, long part, 4 marks."""
    return _long(ch, "Descriptive", no, page, sec, q, ans, diff, sub, rem, "descriptive")


def N(ch, no, page, sec, q, ans, diff="medium", sub="", rem=None):
    """Numerical problem Q.no, long part, 4 marks."""
    return _long(ch, "Numerical", no, page, sec, q, ans, diff, sub, rem, "numerical")


def X(kind, ch, no, sec, bank_q, sub=""):
    """The site's bank already has this question (bank_q = its text, copied exactly): mark it, add no copy."""
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return dict(dup=bank_q, exn=exn, rem=_rem(ch, kind, no, sec, sub))


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B / DUP lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[], DUP=[])
    for d in items:
        if "dup" in d: out["DUP"].append(d)
        elif "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
