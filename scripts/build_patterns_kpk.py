"""KP (Khyber Pakhtunkhwa) boards paper patterns -> src/data/patterns-kpk.json.
KP boards (BISE Peshawar, Mardan, Abbottabad, Swat, Kohat, Bannu, D.I.Khan, Malakand) set SSC papers on a shared
SLO-based assessment framework. Books are KPTBB (Khyber Pakhtunkhwa Textbook Board, Peshawar). Pattern follows the
KP boards' Table of Specification + model papers: MCQs (12), RRQs/short (attempt 8 of 11 x 4), ERQs/long
(attempt 3 of 4 x 7, whole questions). Each paper prints in English and Urdu medium, so banks carry Urdu text."""
import json, os


def chapter_paper(subject, label, cls, units, total, mcq, short, short_given, short_attempt, short_mark,
                  long_groups, long_attempt, long_mark, source, time=(20, 160)):
    """MCQs from chapters; one block of short questions (attempt some of given); whole long questions, attempt some of given."""
    assert sum(mcq.values()) * 1 + short_attempt * short_mark + long_attempt * long_mark == total, "marks do not add up"
    assert sum(short.values()) == short_given, "short counts != given"
    assert len(long_groups) >= long_attempt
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


PH9_UNITS = [(1, "Physical Quantities and Measurement"), (2, "Kinematics"), (3, "Dynamics"), (4, "Turning Effect of Forces"),
             (5, "Gravitation"), (6, "Work and Energy"), (7, "Properties of Matter"), (8, "Thermal Properties of Matter"),
             (9, "Transfer of Heat")]


def ph9():
    # KP SSC Physics 9: 65 marks. A: 12 MCQs (1 each). B: any 8 of 11 RRQs (4 each) = 32. C: any 3 of 4 ERQs (7 each) = 21.
    # TOS (BISE Abbottabad): MCQ per chapter {1:1,2:1,3:2,4:2,5:1,6:2,7:1,8:1,9:1}; RRQ {1:1,2:1,3:2,4:2,5:1,6:2,7:1,9:1} (ch8 none);
    # ERQ (whole 7-mark) from chapters 2, 5, 7, 8 (attempt 3 of 4).
    mcq = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 8: 1, 9: 1}
    short = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 8: 0, 9: 1}
    return chapter_paper("physics", "Physics", 9, PH9_UNITS, 65, mcq, short, 11, 8, 4,
                         [[2], [5], [7], [8]], 3, 7,
                         "KP boards SSC Physics Grade-9 Table of Specification and model paper (BISE Abbottabad/Malakand); KPTBB Physics 9")


CH9_UNITS = [(1, "Fundamentals of Chemistry"), (2, "Structure of Atom"), (3, "Periodic Table and Periodicity of Properties"),
             (4, "Structure of Molecules"), (5, "Physical States of Matter"), (6, "Solutions"),
             (7, "Electrochemistry"), (8, "Chemical Reactivity")]


def ch9():
    # KP SSC Chemistry 9: 65 marks. A: 12 MCQs (1 each). B: any 8 of 11 RRQs (4 each) = 32. C: any 3 of 4 ERQs (7 each) = 21.
    # TOS (BISE Malakand SLOs & ToS Chemistry 9): MCQ {1:2,2:1,3:1,4:2,5:1,6:2,7:2,8:1}; RRQ {1:1,2:1,3:2,4:2,5:1,6:2,7:1,8:1};
    # ERQ (whole 7-mark) from chapters 2, 4, 6, 7 (attempt 3 of 4).
    mcq = {1: 2, 2: 1, 3: 1, 4: 2, 5: 1, 6: 2, 7: 2, 8: 1}
    short = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 8: 1}
    return chapter_paper("chemistry", "Chemistry", 9, CH9_UNITS, 65, mcq, short, 11, 8, 4,
                         [[2], [4], [6], [7]], 3, 7,
                         "KP boards SSC Chemistry Grade-9 Table of Specification and model paper (BISE Malakand); KPTBB Chemistry 9")


BIO9_UNITS = [(1, "Introduction to Biology"), (2, "Solving a Biological Problem"), (3, "Biodiversity"),
              (4, "Cells and Tissues"), (5, "Cell Cycle"), (6, "Enzymes"), (7, "Bioenergetics"),
              (8, "Nutrition"), (9, "Transport")]


def bio9():
    # KP SSC Biology 9: 65 marks. A: 12 MCQs (1 each). B: any 8 of 11 RRQs (4 each) = 32. C: any 3 of 4 ERQs (7 each) = 21.
    # TOS (KP boards SSC Biology Grade-9 model paper / BISE Malakand); per-chapter allocation spread by chapter weight.
    # ERQ (whole 7-mark) from chapters 4, 7, 8, 9 (attempt 3 of 4).
    mcq = {1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 2, 8: 2, 9: 1}
    short = {1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 1, 8: 2, 9: 1}
    return chapter_paper("biology", "Biology", 9, BIO9_UNITS, 65, mcq, short, 11, 8, 4,
                         [[4], [7], [8], [9]], 3, 7,
                         "KP boards SSC Biology Grade-9 Table of Specification and model paper (BISE Malakand); KPTBB Biology 9")


M9_UNITS = [(1, "Matrices"), (2, "Real and Complex Numbers"), (3, "Logarithm"),
            (4, "Algebraic Expressions and Formulas"), (5, "Factorization"), (6, "Algebraic Manipulation"),
            (7, "Linear Equations and Inequalities"), (8, "Linear Graphs and Their Applications"),
            (9, "Introduction to Coordinate Geometry"), (10, "Congruent Triangles"), (11, "Parallelograms and Triangles"),
            (12, "Line Bisectors and Angle Bisectors"), (13, "Sides and Angles of a Triangle"), (14, "Ratio and Proportion"),
            (15, "Pythagoras Theorem"), (16, "Theorems Related with Area"), (17, "Practical Geometry Triangles")]


def math9():
    # KP SSC Mathematics 9: 75 marks. A: 15 MCQs (1 each). B: any 9 of 12 RRQs (4 each) = 36. C: any 4 of 6 ERQs (6 each) = 24.
    # TOS header: MCQ=1, RRQ=4, ERQ=6 (BISE Malakand Elective Maths 9). Per-chapter allocation spread by chapter weight.
    # ERQ (whole 6-mark) from chapters 1, 4, 5, 7, 11, 17 (attempt 4 of 6).
    mcq = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1}
    short = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 9: 1, 13: 1, 14: 1, 15: 1, 16: 1}
    return chapter_paper("mathematics", "Mathematics", 9, M9_UNITS, 75, mcq, short, 12, 9, 4,
                         [[1], [4], [5], [7], [11], [17]], 4, 6,
                         "KP boards SSC Mathematics Grade-9 Table of Specification and model paper (BISE Malakand); KPTBB Mathematics 9",
                         time=(25, 155))


def build():
    patterns = [ph9(), ch9(), bio9(), math9()]
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-kpk.json")
    data = {"board": "kpk", "exam": "annual 2027", "generated": "scripts/build_patterns_kpk.py", "patterns": patterns}
    json.dump(data, open(out, "w"), indent=1, ensure_ascii=False)
    for p in patterns:
        print(p["subject"], p["class"], p["total"], "marks;", len(p["sections"]), "sections")


if __name__ == "__main__":
    build()
