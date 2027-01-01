# -*- coding: utf-8 -*-
"""Helpers for the Class 11 Mathematics book EXERCISE drafts (math11_exercise*.py).

Book: PECTAA "Mathematics 11" English medium, 1st edition 2025 (pectaa.edu.pk > Curriculum & Compliance > e-books,
Class XI "Math 11 2025-26", Drive PDF "MATH 11 pdf for web.pdf", 312 pages, image only; printed page = PDF page - 3).
The same book as the rest of the Maths 11 bank. This book has NO review exercise at the end of a unit: each unit has
numbered exercises after its sections (Exercise 1.1 ... 1.5), and the unit ends with its last exercise. The owner chose
ALL the exercises (Jan 1 2027, "Saari exercises").

Every sub-part (i), (ii) ... is its own item, labelled "1.2 Q3(ii)" (the picker shows "Exercise 1.2 Q3(ii)").
There are no MCQs in these exercises. One-step parts -> short (2 marks); a part that needs several steps, a proof,
a graph or a longer calculation -> long (5 marks; part a or b, alternating inside a unit, both 5 marks).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1239, 06 Nov 2026) lists that
exercise question or removes its topic (read from exclusions-punjab-11-mathematics.json / the topics file, never typed
by hand). Unit 8 is removed whole (shown "Not in ALP 2027" on the Exercise card).
No board tags (no Class 11 board papers on the site) and no Urdu (Class 11 is English only).
When the site's bank already has the SAME question (same wording and numbers), the draft lists it with D(...) instead
of adding a copy: export_bank.py then marks that bank question as the exercise question.
Questions keep the book's wording; obvious misprints are fixed (noted in the answer or a comment), figure data is put
into words, and parts that cannot be answered as printed are left out. Answers are worked again, not copied from the
book's key."""
import json, collections, re

_EXC = json.load(open("src/data/exclusions-punjab-11-mathematics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-11-mathematics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_PART = collections.Counter()
_SEEN = set()


def _rem(ch, ex, qn, sub, sec):
    lst = _EXC[str(ch)]["exercise"].get(ex, [])
    return lst == "all" or str(qn) in lst or bool(sub and f"{qn}({sub})" in lst) or (ch, sec) in _REMSEC


def _label(ex, qn, sub):
    return f"{ex} Q{qn}" + (f"({sub})" if sub else "")


def _base(ch, ex, qn, sub, page, sec, q, diff):
    assert (ch, sec) in _SECS, (ch, sec)
    assert ex.split(".")[0] == str(ch), (ch, ex)
    exn = _label(ex, qn, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=_rem(ch, ex, qn, sub, sec), board=[], q=q)


def S(ch, ex, qn, sub, page, sec, q, ans, diff="easy"):
    """Short question (2 marks)."""
    d = _base(ch, ex, qn, sub, page, sec, q, diff)
    d.update(ans=ans)
    return d


def _roman(t):
    """(a)-(d) inside a long part would clash with the paper's parts (a)/(b); write them (i)-(iv)."""
    return re.sub(r"\(([a-d])\)", lambda m: "(" + ["i", "ii", "iii", "iv"]["abcd".index(m.group(1))] + ")", t)


def L(ch, ex, qn, sub, page, sec, q, ans, diff="medium", kind="numerical"):
    """Long question part (5 marks); parts alternate a / b inside a unit."""
    d = _base(ch, ex, qn, sub, page, sec, _roman(q), diff)
    _PART[ch] += 1
    d.update(ans=_roman(ans), kind=kind, part="a" if _PART[ch] % 2 else "b")
    return d


def D(ch, ex, qn, sub, sec, bank_q):
    """The site's bank already has this exact question (bank_q = its text, copied exactly): mark it, add no copy."""
    exn = _label(ex, qn, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return dict(dup=bank_q, exn=exn, rem=_rem(ch, ex, qn, sub, sec))


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B / DUP lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[], DUP=[])
    for d in items:
        if "dup" in d: out["DUP"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
