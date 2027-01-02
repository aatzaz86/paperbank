# -*- coding: utf-8 -*-
"""Helpers for the Class 11 Biology end-of-chapter EXERCISE drafts (biology11_exercise_a.py ... _d.py).

Book: PECTAA textbook "Biology 11" English medium (1st edition 2025), listed on pectaa.edu.pk > Curriculum & Compliance >
e-books, Class XI, "Biology 11 2025-26" (Drive PDF "Biology 11 PDF_Compressed.pdf", 282 pages, image only).
Printed page = PDF page - 3, the same book the rest of the Biology 11 bank (bio11_ch1_6.py / bio11_ch8_12.py) was written from.
Only the EXERCISE at the end of each chapter. Book sections: Section 1 Multiple Choice Questions, Section 2 Short Questions,
Section 3 Long Questions, Inquisitive Questions; labels "MCQ 3.4", "Short 3.4", "Long 3.4", "Inquisitive 3.1" (chapter.number).
The book prints no answer key; every answer was worked out.
On the site: MCQ -> mcq; Short -> short; Long and Inquisitive -> long, 4 marks, part (a) and (b) alternating within a chapter.

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (notification 1239) lists that exercise item (read from
src/data/exclusions-punjab-11-biology.json, never typed by hand). Chapter 7 is deleted whole, and every chapter's Inquisitive
questions are excluded. Chapter 12 short 15 is excluded only in two of its parts, so those parts are split ("Short 12.15(ii)").
An exercise item the ALP does not list stays live even if it touches a removed topic; its sec is then a live topic.
When the site's bank already has the SAME question (same meaning; for MCQs also the same options and answer), the draft lists
it with X(...) instead of adding a copy: export_bank.py then marks that bank question as the exercise question.
No board tags (no Class 11 board papers on the site) and no Urdu (Class 11 is English only)."""
import json, collections

_EXC = json.load(open("src/data/exclusions-punjab-11-biology.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-11-biology.json", encoding="utf-8"))["chapters"]
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_LIVE = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if not t["removed"]}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long", "Inquisitive": "inquisitive"}
_PART = collections.Counter()
_SEEN = set()


def _rem(ch, kind, no, sub=""):
    ex = _EXC.get(str(ch), {}).get("exercise", {})
    if ex == "all":
        return True
    lst = ex.get(_CAT[kind], [])
    if lst == "all" or no in lst:
        return True
    parts = ex.get(_CAT[kind] + "_parts", {}).get(str(no))
    return bool(parts) and bool(sub) and all(p in parts for p in sub.strip("()").replace(" ", "").split(","))


def _label(kind, ch, no, sub=""):
    return f"{kind} {ch}.{no}{sub}"


def _base(ch, kind, no, page, sec, q, diff, sub=""):
    assert (ch, sec) in _SECS, (ch, sec)
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    rem = _rem(ch, kind, no, sub)
    # a live exercise item must sit on a live topic, or the picker would hide it
    assert rem or (ch, sec) in _LIVE, f"{exn}: live item on removed topic {sec}"
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=rem, board=[], q=q)


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    """MCQ number no; o = the four options in book order, a = index of the right one."""
    assert len(o) == 4 and 0 <= a < 4, (ch, no)
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why)
    return d


def S(ch, no, page, sec, q, ans, diff="easy", sub=""):
    d = _base(ch, "Short", no, page, sec, q, diff, sub)
    d.update(ans=ans)
    return d


def _long(kind, ch, no, page, sec, q, ans, diff, sub):
    d = _base(ch, kind, no, page, sec, q, diff, sub)
    _PART[ch] += 1
    d.update(ans=ans, kind="descriptive", part="a" if _PART[ch] % 2 else "b")
    return d


def L(ch, no, page, sec, q, ans, diff="medium", sub=""):
    """Long question, 4 marks; parts (a)/(b) alternate within a chapter."""
    return _long("Long", ch, no, page, sec, q, ans, diff, sub)


def I(ch, no, page, sec, q, ans, diff="hard"):
    """Inquisitive question (all excluded by the ALP), stored as a long question."""
    return _long("Inquisitive", ch, no, page, sec, q, ans, diff, "")


def X(kind, ch, no, sec, bank_q, sub=""):
    """The site's bank already has this question (bank_q = its text, copied exactly): mark it, add no copy."""
    assert (ch, sec) in _SECS, (ch, sec)
    exn = _label(kind, ch, no, sub)
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return dict(dup=bank_q, exn=exn, rem=_rem(ch, kind, no, sub))


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B / DUP lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[], DUP=[])
    for d in items:
        if "dup" in d: out["DUP"].append(d)
        elif "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    return out
