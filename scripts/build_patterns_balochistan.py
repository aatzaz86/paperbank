# -*- coding: utf-8 -*-
"""Balochistan boards (BBISE Quetta) SSC paper patterns -> src/data/patterns-balochistan.json.
Patterns follow the BBISE Quetta SSC-I model papers (new syllabus 2026 onwards). Science subjects are 60-mark
theory papers (PBA/practical are assessed separately and are not part of the generated paper). Reuses the
chapter-engine pattern helper from build_patterns_kpk.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_patterns_kpk import chapter_paper

PH9_UNITS = [(1, "Introduction"), (2, "Physical Quantities"), (3, "Kinematics"), (4, "Dynamics and Forces"),
             (5, "Momentum"), (6, "Turning Effect of Forces"), (7, "Centripetal Force"), (8, "Work, Energy and Power"),
             (9, "Pressure"), (10, "Deformation of Solids"), (11, "Density")]


def ph9():
    # BBISE Quetta SSC-I Physics: 60 marks. A: 12 MCQs (1 each). B: any 10 of 12 short (RRQ) x3 = 30.
    # C: any 3 of 6 long (ERQ, whole 6-mark questions) = 18. (Units 12-13 pending a complete book PDF.)
    mcq = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 0, 11: 1}
    short = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 1, 7: 0, 8: 2, 9: 1, 10: 0, 11: 1}
    return chapter_paper("physics", "Physics", 9, PH9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[3], [4], [8], [9], [2], [6]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Physics 9 (National Curriculum 2022-23)")


def build():
    patterns = [ph9()]
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-balochistan.json")
    json.dump({"board": "balochistan", "exam": "annual 2027", "generated": "scripts/build_patterns_balochistan.py", "patterns": patterns},
              open(out, "w"), indent=1, ensure_ascii=False)
    for p in patterns:
        print(p["subject"], p["class"], p["total"], "marks;", len(p["sections"]), "sections")


if __name__ == "__main__":
    build()
