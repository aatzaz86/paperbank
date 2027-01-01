# -*- coding: utf-8 -*-
"""Helpers for the Class 10 Physics end-of-chapter EXERCISE drafts (physics10_exercise.py, physics10_exercise_b.py).

Book: PECTAA "Physics 10" English medium, 2026-27 (pectaa.edu.pk > Curriculum & Compliance > e-books, Class X
"Physics 10 (EM) (2026-27)", Drive PDF "Physics 10 EM 2026-27 watermark.pdf", 204 pages, image only; printed page = PDF page - 3).
The same book as the rest of the Physics 10 bank. Only the EXERCISE at the end of each chapter (owner: "exercise har chapter k
end pay hotay hain"). Book sections: A Multiple Choice Questions, B Short Answer Questions, C Constructed Response Questions
(CRQ), D Comprehensive Questions, E Numerical Problems (chapter 18 prints it as D; chapters 11, 17, 19 and 21 have none).
Labels: "MCQ 10.2", "Short 10.4", "CRQ 10.4", "Comprehensive 10.3", "Numerical 10.6" (chapter.number, as the book and the ALP).
On the site: MCQ -> mcq; Short and CRQ -> short; Comprehensive -> long (a) 4 marks; Numerical -> long (b) 5 marks.

Every item: ex=True, exn = the label, rem = True when ALP 2026-27 (PECTAA notification 1266, 20 Nov 2026, pp. 27-29) lists
that exercise item or removes its topic (read from exclusions-punjab-10-physics.json / the topics file, never typed by hand).
No chapter is deleted whole. The Physics 10 board papers in the bank (Lahore 2022-2025) were set on the OLD book; `board`
is tagged (exact paper items, "@<paper id>:<no>", in _BOARD below) only where an old paper asked the same question.
Urdu (q_ur / o_ur) comes from scripts/drafts/physics10_exercise_urdu.json, or from src/data/urdu/punjab-10-physics.json
when the same English line is already there (⟨ ⟩ = left-to-right). Figure data is put into words."""
import json, os

_EXC = json.load(open("src/data/exclusions-punjab-10-physics.json", encoding="utf-8"))["chapters"]
_TOP = json.load(open("src/data/topics-punjab-10-physics.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_CAT = {"MCQ": "mcq", "Short": "short", "CRQ": "crq", "Comprehensive": "cq", "Numerical": "numerical"}
_UR = {}
for _p in ("src/data/urdu/punjab-10-physics.json", "scripts/drafts/physics10_exercise_urdu.json"):
    if os.path.exists(_p):
        _UR.update(json.load(open(_p, encoding="utf-8")))
MISSING_UR = []
_BOARD = {
    "MCQ 13.3": ["@2024-G2:4"],                          # An example of a longitudinal wave is:
    "MCQ 13.7": ["@2022-G1:6"],                          # audible frequency range of a normal person
    "MCQ 16.5": ["@2025-G1:3"],                          # Ohm's law is: V = IR
    "MCQ 17.3": ["@2023-G2:5"],                          # part of a D.C. motor that reverses the current every half cycle
    "MCQ 19.4": ["@2025-G1:10"],                         # output of a NAND gate is zero when
    "MCQ 21.1": ["@2025-G2:11", "@2022-G1:3"],           # energy / release of energy in the Sun
    "MCQ 12.7": ["@2023-G1:9"],                          # wavelength of water waves entering shallow water
    "MCQ 13.1": ["@2022-G2:3.i"],                        # what is needed for the production of sound
    "Short 12.1": ["@2024-G2:11"],                       # what a wave transfers
    "Short 13.3": ["@2022-G2:3.ii", "@2022-G1:3.i"],     # factors of loudness
    "Short 14.2": ["@2025-G2:4.ii"],                     # define refractive index
    "Short 14.3": ["@2024-G1:3.v"],                      # how light signals go through an optical fibre
    "Short 14.5": ["@2024-G1:4.i"],                      # power of a lens
    "Short 14.6": ["@2023-G2:2.v"],                      # Snell's law
    "Short 15.1": ["@2022-G2:3.iv", "@2022-G1:3.iv", "@2024-G2:2.iv"],  # Coulomb's law and its mathematical form
    "Short 15.2": ["@2022-G2:3.v"],                      # electric field
    "Short 16.2": ["@2023-G1:4.iii"],                    # D.C. and A.C.
    "Short 16.3": ["@2025-G2:3.v"],                      # e.m.f.
    "Short 16.4": ["@2022-G1:2.ii", "@2022-G2:2.ii"],    # Ohm's law; resistivity (specific resistance)
    "Short 17.4": ["@2023-G1:4.ii", "@2025-G2:4.iv"],    # Fleming's left-hand rule
    "Short 18.1": ["@2023-G2:4.vii"],                    # Lenz's law
    "Short 18.5": ["@2022-G2:2.iv"],                     # transformer and its principle
    "Short 20.6": ["@2024-G1:3.viii"],                   # carbon dating
    "Short 20.7": ["@2024-G2:7a"],                       # nuclear fusion
    "Short 21.4": ["@2022-G2:2.vii"],                    # background radiation
    "CRQ 18.4": ["@2023-G2:4.vi"],                       # transformer on D.C.
    "Comprehensive 12.3": ["@2023-G2:5a"],               # transverse and longitudinal waves with diagrams
    "Comprehensive 12.5": ["@2022-G1:4.i"],              # diffraction of waves
    "Comprehensive 14.2": ["@2022-G1:4.iii", "@2023-G1:2.viii"],  # total internal reflection; critical angle
    "Comprehensive 16.1": ["@2025-G2:3.iv", "@2025-G1:3.iv"],     # electric current
    "Comprehensive 16.3": ["@2022-G1:2.ii"],             # Ohm's law
    "Comprehensive 16.4": ["@2025-G1:6a", "@2024-G2:5a"],  # parallel / series combination of resistors
    "Comprehensive 16.5": ["@2022-G2:2.ii", "@2024-G2:2.viii"],   # resistivity (specific resistance)
    "Comprehensive 17.2": ["@2025-G1:4.iv"],             # right-hand grip rule
    "Comprehensive 18.2": ["@2024-G2:4.v"],              # step-up and step-down transformers
    "Comprehensive 18.4": ["@2022-G1:7a", "@2023-G1:2.i"],  # parts of an oscilloscope
    "Comprehensive 19.4": ["@2025-G1:2.vii", "@2022-G1:4.vii"],   # NAND and OR gates with truth tables
    "Numerical 13.3": ["@2022-G1:3.vii"],                # frequency of a 340 m/s, 0.5 m sound wave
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


def D(ch, no, page, sec, q, ans, diff="medium"):
    """Comprehensive question (book section D), long part (a), 4 marks."""
    d = _base(ch, "Comprehensive", no, page, sec, q, diff)
    d.update(ans=ans, part="a")
    return d


def N(ch, no, page, sec, q, ans, diff="medium"):
    """Numerical problem (book section E), long part (b), 5 marks."""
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
