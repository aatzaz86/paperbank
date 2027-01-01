# -*- coding: utf-8 -*-
"""Helpers for the Class 10 Chemistry end-of-chapter EXERCISE drafts (chemistry10_exercise.py, chemistry10_exercise_b.py).

Book: PECTAA "Chemistry 10" English medium, 2026-27 (chapters 14-26; the same book as the rest of the Chemistry 10 bank,
read chapter by chapter from the ilmkidunya chapter PDFs of the new book). Printed page = the topics file's page numbers.
Only the EXERCISE at the end of each chapter (owner: "exercise har chapter k end pay hotay hain"). Book sections:
A Multiple Choice Questions, B Short Answer Questions, C Constructed Response Questions (CRQ), D Descriptive Questions
(chapter 15 has D Numerical Problems instead). Labels: "MCQ 14.2", "Short 14.4", "CRQ 14.4", "Descriptive 14.3",
"Numerical 15.6" (chapter.number, as the book and the ALP number them).
On the site: MCQ -> mcq; Short and CRQ -> short; Descriptive and Numerical -> long, part (a) 5 marks for a whole process,
comparison or two-part question, part (b) 4 marks for a narrower note or a calculation.

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1266, 20 Nov 2026) lists that
exercise item or removes its topic (read from exclusions-punjab-10-chemistry.json / the topics file, never typed by hand).
No chapter is deleted whole. The Chemistry 10 board papers in the bank (Lahore 2022-2025) were set on the OLD book;
`board` is tagged (exact paper items, "@<paper id>:<no>", in _BOARD below) only where an old paper asked the same
question (checked by wording against oldpapers-punjab-10-chemistry.json when this was added).
Urdu (q_ur / o_ur) comes from scripts/drafts/chemistry10_exercise_urdu.json, or from src/data/urdu/punjab-10-chemistry.json
when the same English line is already there (⟨ ⟩ = left-to-right). Figure/table data is put into words."""
import json, os

_EXC = json.load(open("src/data/exclusions-punjab-10-chemistry.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-10-chemistry.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Descriptive": "dq", "Numerical": "numerical"}
_UR = {}
for _p in ("src/data/urdu/punjab-10-chemistry.json", "scripts/drafts/chemistry10_exercise_urdu.json"):
    if os.path.exists(_p):
        _UR.update(json.load(open(_p, encoding="utf-8")))
MISSING_UR = []
_BOARD = {
    "Short 25.1": ["@2024-G1:3.v"],                  # Differentiate between glucose and fructose.
    "CRQ 25.1": ["@2023-G2:3.i"],                    # What is the function of DNA?
    "Descriptive 18.2": ["@2025-G1:5a", "@2023-G1:7a"],  # Define salts. Explain the preparation of soluble salts.
    "Descriptive 21.2": ["@2024-G1:2.iv"],           # Define structural formula. Give an example.
    "Descriptive 21.3": ["@2022-G1:2.iv"],           # Write down two characteristics of a homologous series.
    "Descriptive 22.2": ["@2025-G1:7a"],             # ... explain the fractional distillation of petroleum.
    "Descriptive 22.5": ["@2025-G2:6a", "@2022-G2:7b"],  # Explain five / Write four uses of acetylene.
}


def _ur(en):
    if en in _UR:
        return _UR[en]
    MISSING_UR.append(en)
    return None


def _rem(ch, kind, no, sec):
    listed = _EXC[str(ch)]["exercise"].get(_CAT[kind], [])
    return f"{ch}.{no}" in listed or (ch, sec) in _REMSEC


def _base(ch, kind, no, page, sec, q, diff):
    assert (ch, sec) in _SECS, (ch, sec)
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=f"{kind} {ch}.{no}", rem=_rem(ch, kind, no, sec),
                board=list(_BOARD.get(f"{kind} {ch}.{no}", ())), q=q, q_ur=_ur(q))


def M(ch, no, page, sec, q, o, a, why, diff="easy"):
    d = _base(ch, "MCQ", no, page, sec, q, diff)
    d.update(o=o, a=a, why=why, o_ur=[_ur(x) for x in o])
    return d


def S(ch, no, page, sec, q, ans, diff="easy"):
    """Short answer question (book section B)."""
    d = _base(ch, "Short", no, page, sec, q, diff)
    d.update(ans=ans)
    return d


def C(ch, no, page, sec, q, ans, diff="medium"):
    """Constructed response question (book section C), asked as a short question."""
    d = _base(ch, "CRQ", no, page, sec, q, diff)
    d.update(ans=ans)
    return d


def D(ch, no, page, sec, part, q, ans, diff="medium"):
    """Descriptive question (book section D), long part (a) or (b)."""
    d = _base(ch, "Descriptive", no, page, sec, q, diff)
    d.update(ans=ans, part=part)
    return d


def N(ch, no, page, sec, q, ans, diff="medium"):
    """Numerical problem (chapter 15 section D), long part (b)."""
    d = _base(ch, "Numerical", no, page, sec, q, diff)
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
