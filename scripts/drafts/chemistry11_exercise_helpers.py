# -*- coding: utf-8 -*-
"""Helpers for the Class 11 Chemistry end-of-chapter EXERCISE drafts (chemistry11_exercise*.py).

Book: PECTAA "Chemistry 11" English medium, 1st edition 2025 (pectaa.edu.pk > Curriculum & Compliance > e-books, Class XI
"Chemistry 11 2025-26", Drive PDF "Chemistry 11 Watermark 09-07-25.pdf", 344 pages, text PDF; printed page = PDF page - 4).
The same book as the rest of the Chemistry 11 bank. Only the EXERCISE at the end of each chapter (owner: "exercise har chapter k
end pay hotay hain"). Book sections: Q.1 Multiple Choice Questions (I, II, ...), Q.2 Short Answer Questions (a, b, ...),
Descriptive Questions (Q.3, Q.4, ...) and, in some chapters, Numerical Problems (numbered on from the descriptive questions).
Labels: "MCQ 1.3" (= MCQ III of chapter 1), "Short 1(c)", "Descriptive 1.5" (= Q.5), "Numerical 4.6" (= Q.6).
On the site: MCQ -> mcq; Short -> short; Descriptive and Numerical -> long, 4 marks, parts (a)/(b) alternating inside a chapter
(the Class 11 pattern asks (a) 4 + (b) 4 from different chapters, so every chapter needs both parts).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1239, 06 Nov 2026) lists that exercise item,
removes its topic, or deletes the chapter (15 and 16 are deleted whole; shown "Not in ALP 2027" on the Exercise card). rem is read
from exclusions-punjab-11-chemistry.json / the topics file, never typed (pass rem= only for a question split into a live and a
removed part).
When the site's bank already has the SAME question, the draft lists it with X(...) instead of adding a copy: export_bank.py then
marks that bank question as the exercise question (MCQs included).
No board tags (no Class 11 board papers on the site) and no Urdu (Class 11 is English only).
The book prints no answer key: every answer is worked out. Figure-only items are left out; figure data is put into words."""
import json, collections

_EXC = json.load(open("src/data/exclusions-punjab-11-chemistry.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-11-chemistry.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "Descriptive": "descriptive", "Numerical": "numerical"}
_PART = collections.Counter()
_SEEN = set()


def _label(kind, ch, no, sub=""):
    return f"{kind} {ch}({no}){sub}" if kind == "Short" else f"{kind} {ch}.{no}{sub}"


def _rem(ch, kind, no, sec):
    e = _EXC[str(ch)]
    if e.get("whole"):
        return True
    return no in e["exercise"].get(_CAT[kind], []) or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, diff, sub="", rem=None):
    assert (ch, sec) in _SECS, (ch, sec)
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    r = _rem(ch, kind, no, sec) if rem is None else rem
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
