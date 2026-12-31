# -*- coding: utf-8 -*-
"""Helpers for the Class 9 Mathematics end-of-chapter EXERCISE drafts (math9_exercise*.py).

Book: PCTB "Mathematics 9" (new curriculum), 2025-26 English medium, the same page numbers as the topics file (the
Urdu medium web version of the PCTB textbook has the same layout and was used where the scanned copy lacks a page).
The book has numbered exercises in each unit (Exercise 1.1, 1.2, ...) and a Review Exercise at the end of the unit.
Every sub-part (i), (ii) ... is its own item, labelled "1.2 Q3(ii)" or "Review 1 Q1(iv)" (the picker shows
"Exercise 1.2 Q3(ii)"). Review Q1 is the unit's MCQs -> mcq. Small one-step parts -> short (2 marks); a part that
needs a graph, a construction, a table, a proof with several steps or a longer calculation -> long (4 marks; part a
or b, alternating inside a unit, both 4 marks).

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 removes that exercise item or its topic (read from
exclusions-punjab-9-mathematics.json / the topics file), board = board-paper items that ask the SAME question
("@<paper id>:<question no>", from src/data/oldpapers-punjab-9-mathematics.json; kept in math9_exercise_board.py by
label). q_ur / o_ur = Urdu (⟨ ⟩ = left-to-right; an option that is only a formula needs none). Questions keep the
book's wording; obvious misprints are fixed (noted in the answer), figure data is put into words, and the few parts
that cannot be answered as printed are left out. Answers are worked again, not copied from the book's key."""
import json, collections, os, re

_EXC = json.load(open("src/data/exclusions-punjab-9-mathematics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-9-mathematics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_PART = collections.Counter()
BOARD = {}
if os.path.exists("scripts/drafts/math9_exercise_board.py"):
    exec(open("scripts/drafts/math9_exercise_board.py", encoding="utf-8").read())


def _rem(ch, ex, qn, sub, sec):
    lst = _EXC[str(ch)]["exercise"].get(ex, [])
    return lst == "all" or str(qn) in lst or bool(sub and f"{qn}({sub})" in lst) or (ch, sec) in _REMSEC


def _base(ch, ex, qn, sub, page, sec, q, q_ur, diff):
    exn = f"{ex} Q{qn}" + (f"({sub})" if sub else "")
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=exn, rem=_rem(ch, ex, qn, sub, sec),
                board=list(BOARD.get(exn, ())), q=q, q_ur=q_ur)


def M(ch, sub, page, sec, q, o, a, why, q_ur, o_ur=None, diff="easy", qn=1):
    """Review exercise MCQ (Q1 of the review exercise)."""
    d = _base(ch, f"Review {ch}", qn, sub, page, sec, q, q_ur, diff)
    d.update(o=o, a=a, why=why, o_ur=o_ur)
    return d


def S(ch, ex, qn, sub, page, sec, q, ans, q_ur, diff="easy"):
    d = _base(ch, ex, qn, sub, page, sec, q, q_ur, diff)
    d.update(ans=ans)
    return d


def _roman(t):
    """(a)-(d) inside a long part would clash with the paper's parts (a)/(b); export_bank rewrites them in English,
    so the Urdu gets the same (i)-(iv) here."""
    return re.sub(r"\(([a-d])\)", lambda m: "(" + ["i", "ii", "iii", "iv"]["abcd".index(m.group(1))] + ")", t)


def L(ch, ex, qn, sub, page, sec, q, ans, q_ur, diff="medium", kind="numerical"):
    q, q_ur, ans = _roman(q), _roman(q_ur), _roman(ans)
    d = _base(ch, ex, qn, sub, page, sec, q, q_ur, diff)
    _PART[ch] += 1
    d.update(ans=ans, kind=kind, part="a" if _PART[ch] % 2 else "b")
    return d


def G(ch, ex, qn, page, sec, ins, ins_ur, parts, diff="easy", long=False, kind="numerical"):
    """Several parts under one instruction. parts = [(sub, expr, ans), ...] or (sub, expr, ans, expr_ur) when the
    expression itself has words; q = "<ins> <expr>", q_ur = "<ins_ur> ⟨expr⟩" (or "<ins_ur> <expr_ur>")."""
    out = []
    for p in parts:
        sub, expr, ans = p[:3]
        ur = p[3] if len(p) > 3 else f"⟨{expr}⟩"
        q, q_ur = f"{ins} {expr}", f"{ins_ur} {ur}"
        out.append(L(ch, ex, qn, sub, page, sec, q, ans, q_ur, diff, kind) if long else S(ch, ex, qn, sub, page, sec, q, ans, q_ur, diff))
    return out


def flat(items):
    out = []
    for x in items:
        out.extend(x if isinstance(x, list) else [x])
    return out


def split(items):
    """MCQ / SHORT / LONG_A / LONG_B lists for export_bank.py."""
    out = dict(MCQ=[], SHORT=[], LONG_A=[], LONG_B=[])
    labels = collections.Counter()
    turn = collections.Counter()
    for d in flat(items):
        # Mian (2026-12-31): the exercise is the one at the END of each chapter, so only the Review Exercise goes in.
        # The numbered in-chapter exercises (1.1, 1.2, ...) stay written above but are left out here.
        if not d["exn"].startswith("Review "):
            continue
        if "part" in d:  # alternate long items between part a and b within each chapter
            d["part"] = "ab"[turn[d["ch"]] % 2]
            turn[d["ch"]] += 1
        labels[d["exn"]] += 1
        if "o" in d: out["MCQ"].append(d)
        elif "part" not in d: out["SHORT"].append(d)
        else: out["LONG_" + d["part"].upper()].append(d)
    dup = [k for k, v in labels.items() if v > 1]
    if dup: raise SystemExit(f"duplicate exercise labels: {dup}")
    return out
