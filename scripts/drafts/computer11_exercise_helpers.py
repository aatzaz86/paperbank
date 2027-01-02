# -*- coding: utf-8 -*-
"""Helpers for the Class 11 Computer Science & Entrepreneurship end-of-unit EXERCISE drafts (computer11_exercise*.py).

Book: PECTAA textbook "Computer Science and Entrepreneurship 11" (1st edition 2025), listed on pectaa.edu.pk >
Curriculum & Compliance > e-books, Class XI, "Computer 11 2025-26" (Drive PDF "computer 11 SC 20-6-2025 1_Compressed.pdf",
144 pages, image only). Printed page = PDF page - 3, the same book the rest of the Computer 11 bank was written from.
Only the EXERCISE at the end of each unit (owner: "exercise har chapter k end pay hotay hain"). Book sections: Multiple
Choice Questions, Short Questions, Long Questions; labels "MCQ 3.4", "Short 3.4", "Long 3.4" (unit.number). The book prints
an MCQ answer key on p. 141; every answer was worked again (key errors are noted in the drafts).
On the site: MCQ -> mcq; Short -> short; Long -> long, 4 marks, part (a) and (b) alternating within a unit (the board asks
one 8-mark question per unit, printed as (a) + (b) from the same unit).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (notification 1239) lists that exercise item (read from
src/data/exclusions-punjab-11-computer.json, never typed by hand; only unit 2 long 1 is listed by part, so its parts are
split). The ALP lists exercise numbers one by one, so an item it does not list stays live even if it touches a removed
topic; its sec is then a live topic. No unit is deleted whole.
When the site's bank already has the SAME question (same meaning; for MCQs also the same options and answer), the draft
lists it with X(...) instead of adding a copy: export_bank.py then marks that bank question as the exercise question.
No board tags (no Class 11 board papers on the site) and no Urdu (Class 11 is English only)."""
import json, collections

_EXC = json.load(open("src/data/exclusions-punjab-11-computer.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-11-computer.json", encoding="utf-8"))["chapters"]
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "Long": "long"}
_PART = collections.Counter()
_SEEN = set()


def _rem(ch, kind, no, sub=""):
    ex = _EXC.get(str(ch), {}).get("exercise", {})
    if ex == "all":
        return True
    if no in ex.get(_CAT[kind], []):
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
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=_rem(ch, kind, no, sub), board=[], q=q)


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    """MCQ number no; o = the four options in book order, a = index of the right one."""
    assert len(o) == 4 and 0 <= a < 4, (ch, no)
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why)
    return d


def S(ch, no, page, sec, q, ans, diff="easy"):
    d = _base(ch, "Short", no, page, sec, q, diff)
    d.update(ans=ans)
    return d


def L(ch, no, page, sec, q, ans, diff="medium", sub=""):
    """Long question, 4 marks; parts (a)/(b) alternate within a unit."""
    d = _base(ch, "Long", no, page, sec, q, diff, sub)
    _PART[ch] += 1
    d.update(ans=ans, kind="descriptive", part="a" if _PART[ch] % 2 else "b")
    return d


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
