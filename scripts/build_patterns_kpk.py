"""KP (Khyber Pakhtunkhwa) boards paper patterns -> src/data/patterns-kpk.json.

The eight KP boards (BISE Peshawar, Mardan, Abbottabad, Swat, Kohat, Bannu, D.I.Khan, Malakand) set SSC papers on a
common SLO-based assessment framework. Physics 9 (65 marks) follows the KP boards' Table of Specification / model paper:
  Section A: 12 MCQs x 1                                  = 12
  Section B (RRQs, short): attempt 8 of 11, each 4 marks  = 32
  Section C (ERQs, long):  attempt 3 of 4, each 7 marks   = 21  (whole questions, no a/b split)
  Total                                                   = 65
Books are the KP Textbook Board (KPTBB), Peshawar editions; papers print in English (Urdu text carried for the app's
Both/Urdu modes). Question-to-chapter mapping comes from the BISE Abbottabad TOS for Physics Grade 9.
"""
import json, os


def chapter_paper(subject, label, cls, units, total, mcq, short, short_given, short_attempt, short_mark,
                  long_groups, long_attempt, long_mark, source, time=(15, 160)):
    """MCQs from chapters; one block of short (RRQ) questions (attempt some); whole long (ERQ) questions, attempt some."""
    assert sum(mcq.values()) * 1 + short_attempt * short_mark + long_attempt * long_mark == total, "marks mismatch"
    assert sum(short.values()) == short_given, "short count != given"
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
    # BISE (KP) Physics 9: 65 marks. A: 12 MCQs. B: any 8 of 11 short x 4. C: any 3 of 4 long x 7 (whole questions).
    # Abbottabad TOS mapping: MCQ ch1-1,2-1,3-2,4-2,5-1,6-2,7-1,8-1,9-1 ; RRQ ch1-1,2-1,3-2,4-2,5-1,6-2,7-1,9-1 ; ERQ ch2,5,7,8.
    mcq = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 8: 1, 9: 1}
    short = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 9: 1}
    return chapter_paper("physics", "Physics", 9, PH9_UNITS, 65, mcq, short, 11, 8, 4,
                         [[2], [5], [7], [8]], 3, 7,
                         "KP boards (BISE Peshawar/Abbottabad/Mardan ...) SSC Physics Grade-9 Table of Specification & model paper; KPTBB textbook. 12 MCQ x1 + 8 of 11 RRQ x4 + 3 of 4 ERQ x7 = 65.")


def main():
    patterns = {"physics": {"9": ph9()}}
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-kpk.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(patterns, f, ensure_ascii=False, indent=1)
    print("wrote", os.path.relpath(out))
    for subj, byc in patterns.items():
        for c, p in byc.items():
            print(f"  {subj} {c}: total {p['total']}, {len(p['sections'])} sections, {len(p['chapters'])} chapters")


if __name__ == "__main__":
    main()
