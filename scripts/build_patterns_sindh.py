"""Sindh boards paper patterns -> src/data/patterns-sindh.json.
Sindh boards (Karachi, Hyderabad, Sukkur, Larkana, Mirpurkhas, Shaheed Benazirabad) set Class IX-X papers on one Uniform
Examination Syllabus from 2026. Patterns follow the Board of Secondary Education Karachi SSC 2026 papers; each paper is
printed in English and Urdu medium, so the banks carry Urdu text (src/data/urdu/sindh-*.json)."""
import json, os


def chapter_paper(subject, label, cls, units, total, mcq, short, short_given, short_attempt, short_mark, long_groups, long_attempt, long_mark,
                  source, time=(20, 160)):
    """MCQs from units; one block of short questions (attempt some); whole long questions, attempt some."""
    assert sum(mcq.values()) * 1 + short_attempt * short_mark + long_attempt * long_mark == total
    assert sum(short.values()) == short_given
    secs = [{"id": "Q1", "part": "objective", "type": "mcq", "marks_each": 1, "given": sum(mcq.values()), "attempt": sum(mcq.values()),
             "from_chapters": {str(k): v for k, v in mcq.items() if v}},
            {"id": "Q2", "part": "subjective", "type": "short", "marks_each": short_mark, "given": short_given, "attempt": short_attempt,
             "from_chapters": {str(k): v for k, v in short.items() if v}}]
    for i, chs in enumerate(long_groups, 3):
        secs.append({"id": f"Q{i}", "part": "subjective", "type": "long", "group": "long",
                     "parts": [{"label": "a", "chapters": chs, "marks": long_mark}], "marks_each": long_mark, "rule": "one whole question"})
    return {"subject": subject, "label": label, "class": cls, "total": total, "time": {"objective_min": time[0], "subjective_min": time[1]},
            "source": source, "chapters": [{"no": n, "name": t, "excluded": False} for n, t in units], "sections": secs,
            "choice_groups": {"long": {"attempt": long_attempt, "of": [s["id"] for s in secs if s["type"] == "long"]}}}


PH9_UNITS = [(1, "Physical Quantities and Measurement"), (2, "Kinematics"), (3, "Dynamics"), (4, "Turning Effect of Forces"), (5, "Forces and Matter"),
             (6, "Gravitation"), (7, "Energy Sources and Transfer of Energy"), (8, "Properties of Matter"), (9, "Thermal Properties of Matter")]


def ph9():
    # Karachi Board SSC-I 2026 Physics Paper-I: 60 marks, 3 hours. A: 12 MCQs. B: any 8 of 12 short (3 each).
    # C: any 4 of 6 descriptive (6 each): kinematics, dynamics, two on turning effect, energy, thermal properties.
    w = {1: 1, 2: 2, 3: 1, 4: 2, 5: 1, 6: 1, 7: 2, 8: 1, 9: 1}  # ZUEB unit weighting (12, 15, 8, 19, 8, 8, 13, 6, 11 %)
    return chapter_paper("physics", "Physics", 9, PH9_UNITS, 60, w, w, 12, 8, 3, [[1, 2], [3, 5], [4], [4, 6], [7, 8], [9]], 4, 6,
                         "Board of Secondary Education Karachi, SSC-I annual examination 2026, Physics (Theory) Paper-I; Sindh Uniform Examination Syllabus")


CH9_UNITS = [(1, "Fundamentals of Chemistry"), (2, "Structure of Atoms"), (3, "Periodic Table and Periodicity of Properties"),
             (4, "Structure of Molecules (Chemical Bonding)"), (5, "Physical States of Matter"), (6, "Solutions"), (7, "Electrochemistry"), (8, "Chemical Reactivity")]


def ch9():
    # Karachi Board SSC-I 2026 Chemistry: 60 marks. A: 12 MCQs. B: any 8 of 12 short (3 each). C: any 4 of 6 (6 each).
    w = {1: 1, 2: 2, 3: 1, 4: 2, 5: 1, 6: 2, 7: 2, 8: 1}  # ZUEB weighting 12, 14, 8, 14, 12, 16, 12, 12 %
    return chapter_paper("chemistry", "Chemistry", 9, CH9_UNITS, 60, w, w, 12, 8, 3, [[1], [2], [3, 4], [5], [6], [7, 8]], 4, 6,
                         "Board of Secondary Education Karachi, SSC-I annual examination 2026, Chemistry (Theory); ZUEB Grade IX Chemistry exam syllabus 2025 (12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6)")


BIO9_UNITS = [(1, "Introduction to Biology"), (2, "Solving a Biological Problem"), (3, "Biodiversity"), (4, "Cells and Tissues"), (5, "Cell Cycle"),
              (6, "Enzymes"), (7, "Bioenergetics"), (8, "Nutrition"), (9, "Transport")]


def bio9():
    # Karachi Board SSC-I 2026 Biology: 60 marks. A: 12 MCQs. B: any 8 of 12 short (3 each). C: any 4 of 6 (6 each).
    w = {1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 2, 8: 2, 9: 1}  # ZUEB: study of life 9 %, cell biology 23 %, life processes 40 %
    return chapter_paper("biology", "Biology", 9, BIO9_UNITS, 60, w, w, 12, 8, 3, [[1, 2, 3], [4], [5, 6], [7], [8], [9]], 4, 6,
                         "Board of Secondary Education Karachi, SSC-I annual examination 2026, Biology (Theory); ZUEB Grade IX Biology exam syllabus 2025 (12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6)")


M9_UNITS = [(1, "Real and Complex Numbers"), (2, "Ratio and Proportion"), (3, "Algebraic Expressions and Algebraic Formulas"), (4, "Factorization"),
            (5, "Linear Equations and Inequalities"), (6, "Sets and Functions"), (7, "Basic Statistics"), (8, "Linear Graphs and their Applications"),
            (9, "Pythagoras' Theorem"), (10, "Congruent Triangles"), (11, "Parallelograms and Triangles"), (12, "Line Bisectors and Angle Bisectors"),
            (13, "Sides and Angles of a Triangle"), (14, "Projection of a Side of a Triangle"), (15, "Practical Geometry (Triangles)")]


def m9():
    # ZUEB Grade IX Mathematics exam syllabus 2025 (Sindh uniform scheme): 75 marks, no practical. A: 25 MCQs (1 each).
    # B: ten constructed-response questions of 5 marks; the paper offers a choice (12 given, attempt 10). No long questions.
    mcq = {1: 3, 2: 1, 3: 5, 4: 2, 5: 1, 6: 3, 7: 2, 8: 2, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: 0}  # weights 12, 3, 20, 6, 6, 12, 9, 9, 2-5 %
    short = {1: 1, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 11: 1, 13: 1, 15: 1}
    p = chapter_paper("mathematics", "Mathematics", 9, M9_UNITS, 75, mcq, short, 12, 10, 5, [], 0, 0,
                      "ZUEB Grade IX Mathematics exam syllabus 2025, Sindh uniform scheme (25 MCQ x 1, 10 CRQ x 5 = 75); Board of Secondary Education Karachi SSC-I 2026",
                      time=(30, 150))
    del p["choice_groups"]
    return p


CS9_UNITS = [(1, "Fundamentals of Computer"), (2, "Fundamentals of Operating System"), (3, "Office Automation"),
             (4, "Data Communication and Computer Networks"), (5, "Computer Security and Ethics"), (6, "Web Development")]


def cs9():
    # Karachi Board SSC-I 2026 Computer Studies Theory-I: 60 marks theory (+15 practical), same uniform layout as the sciences.
    w = {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2}
    return chapter_paper("computer", "Computer Science", 9, CS9_UNITS, 60, w, w, 12, 8, 3, [[1], [2], [3], [4], [5], [6]], 4, 6,
                         "Board of Secondary Education Karachi, SSC-I annual examination 2026, Computer Studies Theory-I; Sindh uniform scheme (12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6)")


out = {"board": "sindh", "exam": "annual 2027", "generated": "scripts/build_patterns_sindh.py", "patterns": [ph9(), ch9(), bio9(), m9(), cs9()]}
path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-sindh.json")
json.dump(out, open(path, "w"), indent=1, ensure_ascii=False)
print("ok", os.path.abspath(path))
