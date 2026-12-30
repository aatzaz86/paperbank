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
             (9, "Pressure"), (10, "Deformation of Solids"), (11, "Density"), (12, "Particle Theory of Matter"),
             (13, "Magnetism")]


def ph9():
    # BBISE Quetta SSC-I Physics: 60 marks. A: 12 MCQs (1 each). B: any 10 of 12 short (RRQ) x3 = 30.
    # C: any 3 of 6 long (ERQ, whole 6-mark questions) = 18. All 13 units covered.
    mcq = {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 1, 7: 0, 8: 1, 9: 1, 10: 0, 11: 1, 12: 1, 13: 0}
    short = {1: 1, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 0, 8: 1, 9: 1, 10: 0, 11: 1, 12: 1, 13: 1}
    return chapter_paper("physics", "Physics", 9, PH9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[3], [4], [8], [12], [11], [13]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Physics 9 (National Curriculum 2022-23)")


M9_UNITS = [(1, "Real Numbers"), (2, "Logarithms"), (3, "Sets and Functions"), (4, "Factorization and Algebraic Manipulation"),
            (5, "Linear Equations and Inequalities"), (6, "Trigonometry and Bearing"), (7, "Coordinate Geometry"),
            (8, "Geometry of Straight Lines"), (9, "Mathematical Logic and Polygons"), (10, "Practical Geometry of Triangles"),
            (11, "Basic Statistics and Probability")]


def math9():
    # BBISE Quetta SSC-I Mathematics: 75 marks. A: 15 MCQs (1 each). B: any 12 of 14 short x3 = 36.
    # C: any 4 of 6 long (whole 6-mark questions) = 24.
    mcq = {1: 2, 2: 2, 3: 1, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 1, 10: 0, 11: 1}
    short = {1: 2, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 11: 3}
    return chapter_paper("mathematics", "Mathematics", 9, M9_UNITS, 75, mcq, short, 14, 12, 3,
                         [[1], [2], [4], [5], [6], [11]], 4, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Mathematics 9 (National Curriculum 2022-23)")


CH9_UNITS = [(1, "Nature of Science in Chemistry"), (2, "Matter"), (3, "Atomic Structure"), (4, "Chemical Bonding"),
             (5, "Stoichiometry"), (6, "Electrochemistry"), (7, "Chemical Energetics"), (8, "Chemical Equilibrium"),
             (9, "Acids and Bases"), (10, "Periodic Table and Group Properties"), (11, "Environmental Chemistry"),
             (12, "Organic Chemistry"), (13, "Biochemistry"), (14, "Empirical Data Collection and Analysis"),
             (15, "Separation Techniques"), (16, "Qualitative Analysis")]


def chem9():
    # BBISE Quetta SSC-I Chemistry: 60 marks. A: 12 MCQs. B: any 10 of 12 short x3 = 30.
    # C: any 3 of 6 long (whole 6-mark questions) = 18.
    mcq = {2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 15: 1}
    short = {2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 15: 1}
    return chapter_paper("chemistry", "Chemistry", 9, CH9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[3], [4], [5], [9], [10], [7]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Chemistry 9 (National Curriculum 2022-23)")


BIO9_UNITS = [(1, "Nature of Science in Biology"), (2, "Molecular Biology"), (3, "Cell and Subcellular Organelles"),
              (4, "Tissues, Organs and Systems"), (5, "Metabolism"), (6, "Biodiversity"),
              (7, "Form and Function in Plants"), (8, "Evolution and Natural Selection")]


def bio9():
    # BBISE Quetta SSC-I Biology: 60 marks. A: 12 MCQs. B: any 10 of 12 short x3 = 30.
    # C: any 3 of 6 long (whole 6-mark questions) = 18.
    mcq = {1: 1, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 2, 8: 2}
    short = {1: 1, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 2, 8: 2}
    return chapter_paper("biology", "Biology", 9, BIO9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[2], [3], [4], [5], [7], [8]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Biology 9 (National Curriculum 2022-23)")


CS9_UNITS = [(1, "Computer Systems"), (2, "Computer Software"), (3, "Data Communication & Networks"),
             (4, "Computational Thinking & Algorithms"), (5, "Web Designing"), (6, "Data & Analysis"),
             (7, "Applications of Computer Science"), (8, "Impacts of Computing"), (9, "Entrepreneurship in Digital Age")]


def cs9():
    # BBISE Quetta SSC-I Computer Science (theory): 60 marks. A: 12 MCQs. B: any 10 of 12 short x3 = 30.
    # C: any 3 of 6 long (whole 6-mark questions) = 18.
    mcq = {1: 2, 2: 1, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2, 9: 1}
    short = {1: 2, 2: 1, 3: 1, 4: 2, 5: 1, 6: 1, 7: 1, 8: 1, 9: 2}
    return chapter_paper("computer", "Computer Science", 9, CS9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[1], [3], [4], [7], [8], [9]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Computer Science 9 (National Curriculum 2022-23)")


ISL9_UNITS = [(1, "قرآن مجید"), (2, "الحدیث"), (3, "ایمانیات و عبادات"), (4, "سیرتِ طیبہ"),
              (5, "اخلاق و آداب"), (6, "مشاہیرِ اسلام")]


def _tsec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
    s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
         "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
    if head: s["head"] = head
    return s


def isl9():
    # BBISE Quetta SSC-I Islamiat (Lazmi) official model paper (new syllabus 2026): 100 marks, 3 hours, printed in Urdu.
    # Part I: 19 MCQ x1. Part II: any 17 of 21 short x3 = 51. Part III: Q3-Q7, each one of two x6 = 30.
    # (Until Dec 2026 this was 20 MCQ + 12 short + 3 detailed x10 + two ahadith.)
    mcq = [("imcq", [u], n) for u, n in {1: 2, 2: 1, 3: 1, 4: 4, 5: 8, 6: 3}.items()]
    srq = [("isrq", [u], n) for u, n in {1: 2, 2: 1, 3: 5, 4: 3, 5: 8, 6: 2}.items()]
    secs = [
        _tsec("A", "سوال نمبر ۱:", mcq, 1, 19, 19, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        _tsec("Q2", "سوال نمبر ۲:", srq, 3, 21, 17, "list", "درج ذیل میں سے کوئی سے سترہ (17) سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        _tsec("Q3", "سوال نمبر ۳:", [("ierq", [4], 1), ("ierq", [6], 1)], 6, 2, 1, "or", "", "حصہ سوم (ہر سوال کے دو متبادل دیے گئے ہیں، صرف ایک متبادل حل کریں۔ ہر سوال کے چھ نمبر)"),
        _tsec("Q4", "سوال نمبر ۴:", [("ierq", [3], 1), ("ierq", [3], 1)], 6, 2, 1, "or", ""),
        _tsec("Q5", "سوال نمبر ۵:", [("ierq", [5], 1), ("ierq", [5], 1)], 6, 2, 1, "or", ""),
        _tsec("Q6", "سوال نمبر ۶:", [("ierq", [2], 1), ("ierq", [2], 1)], 6, 2, 1, "or", ""),
        _tsec("Q7", "سوال نمبر ۷:", [("ierq", [2], 1), ("ierq", [5], 1)], 6, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "islamiat", "label": "Islamiat", "class": 9, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 25, "subjective_min": 155},
            "source": "BBISE Quetta SSC-I Islamiat model paper (new syllabus 2026); BTBB Islamiat 9 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in ISL9_UNITS], "sections": secs,
            "syllabus_note": "The new BTBB Islamiat 9 book was not checked page by page. Questions follow the topics that BBISE's SSC-I model paper asks, grouped into six units; they are not the book's own lesson numbers.",
            "notes": "کل ۱۰۰ نمبر، وقت تین گھنٹے۔ حصہ اول: ۱۹ معروضی سوالات۔ حصہ دوم: ۲۱ میں سے کوئی سے ۱۷ مختصر سوالات (ہر ایک ۳ نمبر)۔ حصہ سوم: پانچ سوالات، ہر سوال کے دو متبادل، ایک حل کریں (ہر ایک ۶ نمبر)۔ پرچہ اردو میں چھپتا ہے۔"}


UR9_UNITS = [(1, "نثر (اسباق اور مصنفین)"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def urdu9():
    # BBISE Quetta SSC-I Urdu official model paper (new syllabus 2026): 75 marks, 3 hours, printed in Urdu.
    # Part I: 15 MCQ x1. Part II: 12 short x3 = 36 (all compulsory). Part III: five questions Q3-Q7, each with two
    # alternatives; the heading says 24 = 6 x 4, so any four are attempted (the paper's printed total is 75).
    secs = [
        _tsec("A", "۱۔", [("ulmcq", [1, 2], 5), ("umcq", [3], 10)], 1, 15, 15, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        _tsec("Q2", "۲۔", [("ulsq", [1, 2], 4), ("ugram", [3], 8)], 3, 12, 12, "list", "درج ذیل سوالات کے جوابات مختصراً تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        _tsec("Q3", "۳۔", [("unasr", [1], 2)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی سیاق و سباق کے حوالے سے تشریح کیجیے۔",
              "حصہ سوم (کوئی سے چار سوالات حل کیجیے۔ ہر سوال کے چھ نمبر: 24 = 6x4)"),
        _tsec("Q4", "۴۔", [("unazm", [2], 1), ("ughazal", [2], 1)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک شعر کی حوالے کے ساتھ تشریح کیجیے۔"),
        _tsec("Q5", "۵۔", [("app", [4], 1), ("khat", [4], 1)], 6, 2, 1, "or", ""),
        _tsec("Q6", "۶۔", [("khaka", [4], 1), ("uistilah", [3], 1)], 6, 2, 1, "or", ""),
        _tsec("Q7", "۷۔", [("ukhulasa", [1], 1), ("umazmoon", [4], 1)], 6, 2, 1, "or", ""),
    ]
    return {"subject": "urdu", "label": "Urdu", "class": 9, "total": 75, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta SSC-I Urdu model paper (new syllabus 2026); BTBB Urdu 9 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR9_UNITS], "sections": secs,
            "task_choice": {"of": ["Q3", "Q4", "Q5", "Q6", "Q7"], "attempt": 4},
            "syllabus_note": "The new BTBB Urdu 9 book's lessons could not be checked, so lesson questions here come only from well-known texts and Urdu literature; the rest are grammar, literary terms, explanation of prose and verse, and writing, as in BBISE's SSC-I model paper. Verses are classical.",
            "notes": "کل ۷۵ نمبر، وقت تین گھنٹے۔ حصہ اول: ۱۵ معروضی سوالات۔ حصہ دوم: ۱۲ مختصر سوالات (ہر ایک ۳ نمبر)۔ حصہ سوم: پانچ سوالات (ہر ایک میں دو متبادل) میں سے کوئی سے چار (ہر ایک ۶ نمبر): عبارت کی تشریح، شعر کی تشریح، درخواست یا خط، خاکہ یا ادبی اصطلاح، خلاصہ یا مضمون۔"}


PS9_UNITS = [(1, "Ideological Basis of Pakistan"), (2, "Establishment of Pakistan"), (3, "Land of Pakistan"),
             (4, "The Natural Topography and Vegetation of Pakistan"), (5, "Climate of Pakistan and Environmental Hazards"),
             (6, "Water Resources"), (7, "Population Structure and Growth"), (8, "Agriculture, Livestock and Fisheries"),
             (9, "Transport and Trade")]


def ps9():
    # BBISE Quetta SSC-I Pakistan Studies: 60 marks. A: 12 MCQs. B: any 10 of 12 short x3 = 30.
    # C: any 3 of 6 long (whole 6-mark questions) = 18.
    mcq = {1: 2, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2, 9: 1}
    short = {1: 1, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2, 9: 2}
    return chapter_paper("pakstudies", "Pakistan Studies", 9, PS9_UNITS, 60, mcq, short, 12, 10, 3,
                         [[1], [2], [4], [5], [6], [8]], 3, 6,
                         "BBISE Quetta SSC-I model paper (new syllabus 2026); BTBB Pakistan Studies 9 (National Curriculum 2022-23)")


EN9_UNITS = [(1, "Prose lessons"), (2, "Poems"), (3, "Grammar and vocabulary"), (4, "Writing and translation")]


def eng9():
    # BBISE Quetta SSC-I English official model paper (new syllabus 2026): 75 marks.
    # Part I: 15 MCQ x1. Part II: any 12 of 15 short x3 = 36. Part III: Q3 poem OR stanza summary, Q4 letter OR dialogue,
    # Q5 passage with five questions (compulsory), Q6 translation into Urdu OR into English; 6 marks each = 24.
    secs = [
        _tsec("A", "1.", [("lmcq", [1, 2], 6), ("fmcq", [3], 9)], 1, 15, 15, "mcq", "Choose the correct option. Each question carries 1 mark.", "PART – I", "objective", "mcq"),
        _tsec("Q2", "2.", [("lsq", [1, 2], 7), ("gsq", [3], 8)], 3, 15, 12, "list", "Briefly state the answers of any TWELVE of the following. (3 marks each)", "PART – II"),
        _tsec("Q3", "3.", [("poem", [2], 1), ("stanza", [2], 1)], 6, 2, 1, "or", "Write the summary of the poem OR of the stanza given below.", "PART – III"),
        _tsec("Q4", "4.", [("letter", [4], 1), ("dialogue", [4], 1)], 6, 2, 1, "or", ""),
        _tsec("Q5", "5.", [("fpassage", [1], 1)], 6, 1, 1, "passage", "Read the following passage carefully and answer the questions given at the end."),
        _tsec("Q6", "6.", [("tourdu", [4], 1), ("toenglish", [4], 1)], 6, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "english", "label": "English", "class": 9, "total": 75, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta SSC-I English model paper (new syllabus 2026); BTBB English 9 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN9_UNITS], "sections": secs,
            "syllabus_note": "The new BTBB English 9 book is not online, so lesson questions cover only lessons named in BBISE's SSC-I model paper whose texts we know (Hazrat Bilal, the glass of water, From a Railway Carriage) and general topics; the rest are grammar, writing and translation, as in the model paper. Passages are original.",
            "notes": "Total 75 marks. Part I: 15 MCQs. Part II: any 12 of 15 short questions, 3 marks each. Part III: summary of a poem or a stanza (6), letter or dialogue (6), passage with five questions (6), translation into Urdu or into English (6)."}


# ═══════════════════════ CLASS 10 (National Curriculum 2006 edition, currently prescribed) ═══════════════════════

CH10_UNITS = [(9, "Chemical Equilibrium"), (10, "Acids, Bases and Salts"), (11, "Organic Chemistry"), (12, "Hydrocarbons"),
              (13, "Biochemistry"), (14, "Environmental Chemistry-I (The Atmosphere)"), (15, "Environmental Chemistry-II (Water)"),
              (16, "Chemical Industries")]


def chem10():
    # BBISE SSC Chemistry 10th (annual 2023 and 2024 papers): 63 marks, 3 hours, printed in Urdu and English.
    # Q1 (a) 10 MCQs; (b) fill in the blanks 5 x 1. Q2 any 10 of 12-13 short answers x 3 = 30.
    # Part III any 3 of 5 detailed questions (Q3-Q7) x 6 = 18 (Q7 is short notes on any two of three).
    return blocks_paper("chemistry", "Chemistry", 10, CH10_UNITS, 63,
                        {9: 1, 10: 2, 11: 1, 12: 1, 13: 1, 14: 2, 15: 1, 16: 1},
                        [dict(**{"from": {9: 1, 11: 1, 13: 1, 14: 1, 16: 1}}, attempt=5, marks=1, kind="blank",
                              title="Fill in the blanks with suitable words.", title_ur="خالی جگہ کو مناسب الفاظ سے پُر کریں۔"),
                         dict(**{"from": {9: 2, 10: 2, 11: 1, 12: 2, 13: 1, 14: 2, 15: 1, 16: 1}}, attempt=10, marks=3, kind="short",
                              title="Give short answers to any ten questions.", title_ur="درج ذیل میں سے کسی دس سوالات کے مختصر جوابات تحریر کریں۔")],
                        [dict(groups=[[9, 10], [11, 12], [13], [14, 15], [16]], attempt=3, marks=6)],
                        "BBISE Quetta SSC Chemistry 10th annual papers (2023 and 2024 layout, 63 marks); BTBB Chemistry 10 (National Curriculum 2006 edition, currently prescribed)")


PS10_UNITS = [(1, "History of Pakistan (Period-II)"), (2, "Pakistan in World Affairs"), (3, "Economic Developments (Part-I)"),
              (4, "Economic Developments (Part-II)"), (5, "Population, Society and Culture")]


def ps10():
    # BBISE Quetta SSC-II Pakistan Studies: 60 marks. A: 12 MCQs. B: any 10 of 12 short x3 = 30. C: any 3 of 6 long x6 = 18.
    mcq = {1: 3, 2: 3, 3: 2, 4: 2, 5: 2}
    short = {1: 3, 2: 3, 3: 2, 4: 2, 5: 2}
    return chapter_paper("pakstudies", "Pakistan Studies", 10, PS10_UNITS, 60, mcq, short, 12, 10, 3,
                         [[1], [2], [3], [4], [5], [1]], 3, 6,
                         "BBISE Quetta SSC-II model paper; BTBB Pakistan Studies 10 (National Curriculum 2006 edition, currently prescribed)")


ISL10_UNITS = [(1, "قرآن مجید"), (2, "الحدیث"), (3, "ایمانیات و عبادات"), (4, "سیرتِ طیبہ"),
               (5, "اخلاق و آداب"), (6, "مشاہیرِ اسلام")]


def isl10():
    # BBISE Quetta SSC-II Islamiat (Lazmi): 100 marks, task paper printed in Urdu (same layout as SSC-I).
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: s["head"] = head
        return s
    mcq = [("imcq", [u], n) for u, n in {1: 4, 2: 3, 3: 4, 4: 4, 5: 3, 6: 2}.items()]
    srq = [("isrq", [u], n) for u, n in {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2}.items()]
    secs = [
        sec("A", "سوال نمبر ۱:", mcq, 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2", "سوال نمبر ۲:", srq, 3, 12, 12, "list", "تمام سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        sec("Q3", "سوال نمبر ۳:", [("ierq", [3], 1), ("ierq", [5], 1)], 10, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں کسی ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("ierq", [4], 1), ("ierq", [1], 1)], 10, 2, 1, "or", ""),
        sec("Q5", "سوال نمبر ۵:", [("ierq", [5, 3], 1), ("ierq", [6, 1], 1)], 10, 2, 1, "or", ""),
        sec("Q6a", "سوال نمبر ۶: (الف)", [("ihadith", [2], 1)], 7, 1, 1, "passage", "درج ذیل حدیثِ مبارکہ کو غور سے پڑھیں اور سوالات کے جوابات دیں۔", "حصہ چہارم"),
        sec("Q6b", "(ب)", [("ihadith", [2], 1)], 7, 1, 1, "passage", "درج ذیل حدیثِ مبارکہ کو غور سے پڑھیں اور سوالات کے جوابات دیں۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "islamiat", "label": "Islamiat", "class": 10, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 30, "subjective_min": 150},
            "source": "BBISE Quetta SSC-II Islamiat (Lazmi); BTBB Islamiat 10 (National Curriculum 2006 edition, currently prescribed)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in ISL10_UNITS], "sections": secs,
            "notes": "کل ۱۰۰ نمبر۔ حصہ اول: ۲۰ معروضی سوالات۔ حصہ دوم: ۱۲ مختصر سوالات (ہر ایک ۳ نمبر)۔ حصہ سوم: ۳ تفصیلی سوالات (ہر ایک میں انتخاب، ۱۰ نمبر)۔ حصہ چہارم: دو احادیث۔ پرچہ اردو میں چھپتا ہے۔"}


EN10_UNITS = [(1, "Reading: unseen passages"), (2, "Poetry: unseen extracts"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def eng10():
    # BBISE Quetta SSC-II English: 75 marks, task paper (curriculum-based, unseen texts). Same layout as eng9().
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head: s["head"] = head
        return s
    secs = [
        sec("A", "1.", "fmcq", [3], 15, 1, 15, 15, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 18, 1, 1, "passage", "Read the following passage carefully and answer any FIVE questions including Question No. (i). Question (i) carries 6 marks (summary 5 + title 1); the rest carry 3 marks each.", "SECTION – B"),
        sec("Q3a", "3. (a)", "fstanza", [2], 2, 3, 2, 1, "or", "Paraphrase any ONE of the following stanzas:"),
        sec("Q3b", "(b)", "fpoemq", [2], 2, 6, 2, 1, "or", "Read the following stanza carefully and answer the questions given at the end (2 marks each):"),
        sec("Q4a", "4. (a)", "ftrans", [3], 1, 4, 1, 1, "list", "Fill any FOUR of the blanks in the passage using appropriate transitional devices given in the bar."),
        sec("Q4b", "(b)", "fsent", [3], 8, 1, 8, 6, "list", "Attempt any SIX of the given sentences as per the direction given in the bracket."),
        sec("Q4c", "(c)", "punct", [3], 1, 3, 1, 1, "list", "Punctuate the following para/line(s). Spot at least six mistakes and rewrite after correcting them."),
        sec("Q5", "5.", "letter", [4], 2, 8, 2, 1, "or", "Write a letter/application on ONE of the following:", "SECTION – C"),
        sec("Q6", "6.", "paragraph", [4], 2, 6, 2, 1, "or", "Write a paragraph of about 100 words on any ONE of the following topics:"),
        sec("Q7", "7.", "dialogue", [4], 2, 6, 2, 1, "or", "Write a dialogue on ONE of the following (at least six sets of conversation; setting in brackets):"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "english", "label": "English", "class": 10, "total": 75, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta SSC-II English; BTBB English 10 (National Curriculum 2006 edition, currently prescribed); unseen texts",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN10_UNITS], "sections": secs,
            "notes": "Total 75 marks. Section A: 15 MCQs (vocabulary and grammar). Section B: unseen passage (18), stanza paraphrase (3) and stanza questions (6), transitional devices (4), sentences as directed (6), punctuation (3). Section C: letter/application (8), paragraph (6), dialogue (6). The paper is curriculum-based: passages and stanzas are unseen."}


# Class 10 science and maths papers of the current (2006 curriculum) course are not 60-mark papers: the BBISE SSC
# annual papers (2024, typed from the printed papers; SSC-II has one course, see the SSC Annual 2027 date sheet of
# 16 Oct 2026, papers 6210/6221/6241) are 63 marks for physics and biology and 75 for mathematics, with blocks of
# different marks. blocks_paper() writes such a paper: MCQs, short blocks (optionally of one kind, e.g. "term"),
# and long blocks of whole questions, each block its own choice group with its own marks.

def blocks_paper(subject, label, cls, units, total, mcq, shorts, longs, source, time=(20, 160)):
    """mcq: {ch: n}. shorts: [dict(from={ch: n}, attempt, marks, kind=None, title=None, title_ur=None)].
    longs: [dict(groups=[[chs], ...], attempt, marks, kind=None)] -> one choice group per block."""
    # a paper with no MCQs (Pakistan Studies 12: blanks, match the columns, true/false) starts at Q1 with its first short block
    secs = [{"id": "Q1", "part": "objective", "type": "mcq", "marks_each": 1, "given": sum(mcq.values()), "attempt": sum(mcq.values()),
             "from_chapters": {str(k): v for k, v in mcq.items() if v}}] if sum(mcq.values()) else []
    marks = sum(mcq.values())
    for i, b in enumerate(shorts, len(secs) + 1):
        given = sum(b["from"].values())
        sec = {"id": f"Q{i}", "part": "subjective", "type": "short", "marks_each": b["marks"], "given": given, "attempt": b["attempt"],
               "from_chapters": {str(k): v for k, v in b["from"].items() if v}}
        for k in ("kind", "title", "title_ur"):
            if b.get(k):
                sec[k] = b[k]
        secs.append(sec)
        marks += b["attempt"] * b["marks"]
    groups, n = {}, len(secs) + 1
    for gi, b in enumerate(longs, 1):
        ids = []
        for chs in b["groups"]:
            part = {"label": "a", "chapters": chs, "marks": b["marks"]}
            if b.get("kind"):
                part["kind"] = b["kind"]
            secs.append({"id": f"Q{n}", "part": "subjective", "type": "long", "group": f"long{gi}", "parts": [part],
                         "marks_each": b["marks"], "rule": "one whole question"})
            ids.append(f"Q{n}")
            n += 1
        groups[f"long{gi}"] = {"attempt": b["attempt"], "of": ids}
        marks += b["attempt"] * b["marks"]
    assert marks == total, (subject, cls, marks, total)
    return {"subject": subject, "label": label, "class": cls, "total": total, "time": {"objective_min": time[0], "subjective_min": time[1]},
            "source": source, "chapters": [{"no": n_, "name": t, "excluded": False} for n_, t in units], "sections": secs,
            "choice_groups": groups}


PH10_UNITS = [(10, "Simple Harmonic Motion and Waves"), (11, "Sound"), (12, "Geometrical Optics"), (13, "Electrostatics"),
              (14, "Current Electricity"), (15, "Electromagnetism"), (16, "Basic Electronics"),
              (17, "Information and Communication Technology"), (18, "Atomic and Nuclear Physics")]


def phys10():
    # BBISE SSC Physics 10th (annual 2024): 63 marks, 3 hours, printed in Urdu and English.
    # Part I 12 MCQs. Part II any 12 of 15 short answers x2 = 24. Part III any 3 of 5 detailed questions x5 = 15.
    # Part IV any 3 of 4 numericals x4 = 12.
    return blocks_paper("physics", "Physics", 10, PH10_UNITS, 63,
                        {10: 2, 11: 1, 12: 2, 13: 1, 14: 2, 15: 1, 16: 1, 17: 1, 18: 1},
                        [dict(**{"from": {10: 2, 11: 2, 12: 2, 13: 2, 14: 2, 15: 2, 16: 1, 17: 1, 18: 1}}, attempt=12, marks=2)],
                        [dict(groups=[[10, 11], [12], [13, 14], [15], [16, 17, 18]], attempt=3, marks=5, kind="descriptive"),
                         dict(groups=[[10, 11], [12], [13, 14], [15, 18]], attempt=3, marks=4, kind="numerical")],
                        "BBISE Quetta SSC Physics 10th annual paper (2024 layout, 63 marks); BTBB Physics 10 (National Curriculum 2006 edition, currently prescribed)")


BIO10_UNITS = [(10, "Gaseous Exchange"), (11, "Homeostasis"), (12, "Coordination and Control"), (13, "Support and Movement"),
               (14, "Reproduction"), (15, "Inheritance"), (16, "Man and His Environment"), (17, "Biotechnology"),
               (18, "Pharmacology")]


def bio10():
    # BBISE SSC Biology 10th (annual 2024): 63 marks, 3 hours, printed in Urdu and English.
    # Q1 (a) 10 MCQs; (b) define 4 terms x2 = 8. Q2 10 short questions x3 = 30 (all). Part III: Q3-Q5, each one of
    # two (OR) x5 = 15.
    return blocks_paper("biology", "Biology", 10, BIO10_UNITS, 63,
                        {10: 1, 11: 1, 12: 2, 13: 1, 14: 1, 15: 1, 16: 1, 17: 1, 18: 1},
                        [dict(**{"from": {11: 1, 12: 1, 15: 1, 16: 1}}, attempt=4, marks=2, kind="term",
                              title="Define the following terms.", title_ur="درج ذیل اصطلاحات کی تعریف کیجیے۔"),
                         dict(**{"from": {10: 1, 11: 1, 12: 1, 13: 1, 14: 2, 15: 1, 16: 1, 17: 1, 18: 1}}, attempt=10, marks=3, kind="short",
                              title="Give short answers to the following questions.", title_ur="درج ذیل سوالات کے مختصر جوابات تحریر کیجیے۔")],
                        [dict(groups=[[12], [10]], attempt=1, marks=5), dict(groups=[[14], [13]], attempt=1, marks=5),
                         dict(groups=[[16], [11, 15, 17]], attempt=1, marks=5)],
                        "BBISE Quetta SSC Biology 10th annual paper (2024 layout, 63 marks); BTBB Biology 10 (National Curriculum 2006 edition, currently prescribed)")


M10_UNITS = [(1, "Quadratic Equations"), (2, "Theory of Quadratic Equations"), (3, "Variations"), (4, "Partial Fractions"),
             (5, "Sets and Functions"), (6, "Basic Statistics"), (7, "Introduction to Trigonometry"),
             (8, "Projection of a Side of a Triangle"), (9, "Chords of a Circle"), (10, "Tangent to a Circle"),
             (11, "Chords and Arcs"), (12, "Angle in a Segment of a Circle"), (13, "Practical Geometry: Circles")]


def math10():
    # BBISE SSC Mathematics 10th (annual 2024): 75 marks, 3 hours (English and Urdu medium versions).
    # Part I 12 MCQs. Part II any 8 of 10 x3 = 24. Part III any 5 of 8 x5 = 25 (algebra, statistics, trigonometry).
    # Part IV any 2 of 4 x7 = 14 (theorems and constructions).
    return blocks_paper("mathematics", "Mathematics", 10, M10_UNITS, 75,
                        {1: 1, 2: 1, 3: 1, 4: 1, 5: 2, 6: 1, 7: 1, 9: 1, 10: 1, 11: 1, 12: 1},
                        [dict(**{"from": {1: 2, 2: 2, 3: 1, 4: 1, 5: 1, 6: 2, 7: 1}}, attempt=8, marks=3)],
                        [dict(groups=[[1], [1, 2], [2], [3], [4], [5], [6], [7]], attempt=5, marks=5),
                         dict(groups=[[8, 9], [10], [11, 12], [13]], attempt=2, marks=7)],
                        "BBISE Quetta SSC Mathematics 10th annual paper (2024 layout, 75 marks); BTBB Mathematics 10 (National Curriculum 2006 edition, currently prescribed)")


# ═══════════════════════ CLASS 11 (HSSC-I, National Curriculum 2022-23) ═══════════════════════

BIO11_UNITS = [(1, "Cell Structure and Function"), (2, "Stem Cell and Cell Cycle"), (3, "Biological Molecules"), (4, "Enzymes"),
               (5, "Bioenergetics"), (6, "Acellular Life"), (7, "Prokaryotes"), (8, "Protists and Fungi"), (9, "Diversity among Plants"),
               (10, "Form and Functions in Plants"), (11, "Biodiversity of Animals"), (12, "Chromosome and DNA"), (13, "Evolution"),
               (14, "Ecology")]


def bio11():
    # BBISE Quetta HSSC-I Biology model paper (National Curriculum 2022-23, from the 2026 session): 80 written + 10 practical,
    # 3 hours, English. Section I: 17 MCQs. Section II: any 13 of 18 short x3 = 39. Section III: Q3-Q6, each one of two x6 = 24.
    # Section IV (practical-based 8 + favourite practical 2) is not generated. Was 85 (17 + 22 of 28 x2 + 3 of 5 x8) until Dec 2026.
    p = blocks_paper("biology", "Biology", 11, BIO11_UNITS, 80,
                     {1: 2, 2: 2, 3: 1, 4: 1, 5: 2, 6: 1, 7: 1, 8: 1, 9: 1, 10: 2, 11: 2, 12: 1},
                     [dict(**{"from": {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 2, 10: 2, 11: 2, 12: 2, 13: 1, 14: 1}},
                           attempt=13, marks=3, kind=None, title="Write short answers to any THIRTEEN of the following questions.")],
                     [dict(groups=[[1], [2]], attempt=1, marks=6), dict(groups=[[3], [4]], attempt=1, marks=6),
                      dict(groups=[[5], [10]], attempt=1, marks=6), dict(groups=[[11], [9]], attempt=1, marks=6)],
                     "BBISE Quetta HSSC-I Biology model paper (80 + 10 practical); BTBB Biology Grade 11 (National Curriculum 2022-23)")
    p["notes"] = "Total 80 written marks (the board adds 10 practical marks). Section I: 17 MCQs. Section II: any 13 of 18 short questions, 3 marks each. Section III: four questions, attempt one of the two choices in each, 6 marks each. English only."
    return p


M11_UNITS = [(1, "Complex Numbers"), (2, "Matrices and Determinants"), (3, "Sequences and Series"), (4, "Miscellaneous Series"),
             (5, "Permutation, Combination and Probability"), (6, "Mathematical Induction and Binomial Theorem"),
             (7, "Division of Polynomials"), (8, "Vectors in Space"), (9, "Fundamental Law of Trigonometry"),
             (10, "Trigonometric Functions and Their Graphs"), (11, "Inverse Trigonometric Functions"),
             (12, "Solution of Trigonometric Equations")]


def math11():
    # BBISE Quetta HSSC-I Mathematics official model paper (National Curriculum 2022-23): 100 marks, 3 hours, English.
    # Section I: 19 MCQ x1. Section II: any 17 of 21 short x3 = 51. Section III: Q3-Q7, each one of two x6 = 30.
    # Alternatives as in the model paper: Q3 complex numbers | matrices (Cramer), Q4 sequences | series, Q5 induction |
    # binomial, Q6 polynomials | vectors, Q7 trigonometric identities | trigonometric equations.
    # (Was 20 MCQ + 20 of 24 x2 + 4 of 6 x10 until Dec 2026.)
    p = blocks_paper("mathematics", "Mathematics", 11, M11_UNITS, 100,
                     {1: 2, 2: 2, 3: 2, 4: 1, 5: 2, 6: 1, 7: 1, 8: 2, 9: 2, 10: 1, 11: 2, 12: 1},
                     [dict(**{"from": {1: 2, 2: 2, 3: 2, 4: 2, 5: 3, 6: 2, 7: 2, 8: 2, 9: 1, 10: 1, 11: 1, 12: 1}}, attempt=17, marks=3,
                           title="Attempt any SEVENTEEN (17) questions. Answer concisely with relevant explanation.")],
                     [dict(groups=[[1], [2]], attempt=1, marks=6), dict(groups=[[3], [4]], attempt=1, marks=6),
                      dict(groups=[[6], [6]], attempt=1, marks=6), dict(groups=[[7], [8]], attempt=1, marks=6),
                      dict(groups=[[9], [12]], attempt=1, marks=6)],
                     "BBISE Quetta HSSC-I Mathematics model paper; BTBB Mathematics Grade 11 (National Curriculum 2022-23)", time=(25, 155))
    p["notes"] = "Total 100 marks, 3 hours. Section I: 19 MCQs. Section II: any 17 of 21 short questions, 3 marks each. Section III: five questions, attempt one of the two alternatives in each, 6 marks each. English only."
    return p


EN11_UNITS = [(1, "Prose lessons"), (2, "Poems"), (3, "Grammar"), (4, "Writing")]


def eng11():
    # BBISE Quetta HSSC-I English official model paper (National Curriculum 2022-23): 100 marks, 3 hours.
    # Section I: 19 MCQ x1 (textbook + grammar). Section II: any 17 of 20 short x3 = 51 (16 textbook + 4 grammar).
    # Section III: Q3-Q7, each one of two x6 = 30: essay | paragraph, letter | email, story | critical review,
    # precis | reflective paragraph, dialogue | error correction.
    secs = [
        _tsec("A", "1.", [("lmcq", [1, 2], 12), ("fmcq", [3], 7)], 1, 19, 19, "mcq", "Write the Question No. and the complete correct option on the answer script.", "SECTION – I", "objective", "mcq"),
        _tsec("Q2", "2.", [("lsq", [1, 2], 16), ("gsq", [3], 4)], 3, 20, 17, "list", "Attempt any SEVENTEEN (17) questions. Answer concisely with relevant explanation. (3 marks each)", "SECTION – II"),
        _tsec("Q3", "3.", [("essay", [4], 1), ("paragraph", [4], 1)], 6, 2, 1, "or", "", "SECTION – III (Each question has two alternatives. Attempt only one alternative from each question. 6 marks each)"),
        _tsec("Q4", "4.", [("letter", [4], 1), ("femail", [4], 1)], 6, 2, 1, "or", ""),
        _tsec("Q5", "5.", [("story", [4], 1), ("review", [1, 2], 1)], 6, 2, 1, "or", ""),
        _tsec("Q6", "6.", [("precis", [4], 1), ("rpara", [4], 1)], 6, 2, 1, "or", ""),
        _tsec("Q7", "7.", [("dialogue", [4], 1), ("errcorr", [3], 1)], 6, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 11, "total": 100, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta HSSC-I English model paper; BTBB English Grade 11 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN11_UNITS], "sections": secs,
            "syllabus_note": "The new BTBB English Grade 11 book is not online, so lesson questions cover only the lessons named in BBISE's HSSC-I model paper whose texts we know: Of Studies, A Handful of Clay, The Last Leaf, The Lottery Ticket, A Poison Tree, Nature and Youth and Age. Other lessons of the book have no questions yet.",
            "notes": "Total 100 marks, 3 hours. Section I: 19 MCQs (lessons and grammar). Section II: any 17 of 20 short questions, 3 marks each. Section III: five questions with two alternatives each, 6 marks: essay or paragraph, letter or email, story or critical review, précis or reflective paragraph, dialogue or error correction."}


ISL11_UNITS = [(1, "القرآن و الحدیث"), (2, "ایمانیات و عبادات"), (3, "سیرتِ طیبہ"), (4, "اخلاق و آداب"),
               (5, "حسنِ معاملات و معاشرت"), (6, "مشاہیرِ اسلام"), (7, "اسلامی تعلیمات اور عصرِ حاضر")]


def isl11():
    # BBISE Quetta HSSC-I Islamic Education official model paper: 50 marks, 2 hours, printed in Urdu.
    # Section I: 11 MCQ x1. Section II: any 8 of 12 short x3 = 24. Section III: Q3-Q5, each one of two x5 = 15.
    mcq = [("imcq", [u], n) for u, n in {1: 3, 2: 2, 3: 1, 4: 1, 5: 2, 6: 1, 7: 1}.items()]
    srq = [("isrq", [u], n) for u, n in {1: 2, 2: 2, 3: 2, 4: 1, 5: 2, 6: 2, 7: 1}.items()]
    secs = [
        _tsec("A", "سوال نمبر ۱:", mcq, 1, 11, 11, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        _tsec("Q2", "سوال نمبر ۲:", srq, 3, 12, 8, "list", "درج ذیل میں سے کوئی سے آٹھ سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        _tsec("Q3", "سوال نمبر ۳:", [("ierq", [1], 1), ("ierq", [1], 1)], 5, 2, 1, "or", "", "حصہ سوم (ہر سوال کے دو متبادل دیے گئے ہیں، صرف ایک متبادل حل کریں۔ ہر سوال کے پانچ نمبر)"),
        _tsec("Q4", "سوال نمبر ۴:", [("ierq", [3], 1), ("ierq", [2], 1)], 5, 2, 1, "or", ""),
        _tsec("Q5", "سوال نمبر ۵:", [("ierq", [5], 1), ("ierq", [7], 1)], 5, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "islamiat", "label": "Islamiat", "class": 11, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 105},
            "source": "BBISE Quetta HSSC-I Islamic Education model paper; BTBB Islamiat Grade 11 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in ISL11_UNITS], "sections": secs,
            "syllabus_note": "The new BTBB Islamiat Grade 11 book was not checked page by page. Questions follow the topics that BBISE's HSSC-I model paper asks, grouped into seven units; they are not the book's own lesson numbers.",
            "notes": "کل ۵۰ نمبر، وقت دو گھنٹے۔ حصہ اول: ۱۱ معروضی سوالات۔ حصہ دوم: ۱۲ میں سے کوئی سے ۸ مختصر سوالات (ہر ایک ۳ نمبر)۔ حصہ سوم: تین سوالات، ہر سوال کے دو متبادل، ایک حل کریں (ہر ایک ۵ نمبر)۔ پرچہ اردو میں چھپتا ہے۔"}


PH11_UNITS = [(1, "Measurements"), (2, "Vectors and Scalar Quantities"), (3, "Mechanics"), (4, "Rotational Motion"),
              (5, "Physics of Solids"), (6, "Fluid Dynamics"), (7, "Thermodynamics"), (8, "Waves"),
              (9, "Electrostatics and Electricity"), (10, "Electromagnetism"), (11, "Modern Physics")]


def phys11():
    # BBISE Quetta HSSC-I Physics model paper (National Curriculum 2022-23, from the 2026 session): 80 written + 10 practical,
    # 3 hours, English. Section I: 17 MCQs. Section II: any 13 of 16 short x3 = 39. Section III: Q3-Q6, each one of two x6 = 24.
    # Section IV (practical-based 8 + favourite experiment 2) is not generated. Was 85 (17 + 18 of 22 x2 + 4 of 6 x8) until Dec 2026.
    p = blocks_paper("physics", "Physics", 11, PH11_UNITS, 80,
                     {1: 2, 2: 1, 3: 2, 4: 2, 5: 1, 6: 1, 7: 2, 8: 2, 9: 2, 10: 1, 11: 1},
                     [dict(**{"from": {1: 2, 2: 1, 3: 2, 4: 1, 5: 2, 6: 1, 7: 2, 8: 1, 9: 1, 10: 2, 11: 1}},
                           attempt=13, marks=3, kind=None, title="Write short answers to any THIRTEEN of the following questions.")],
                     [dict(groups=[[1, 3], [4]], attempt=1, marks=6), dict(groups=[[2], [9, 10]], attempt=1, marks=6),
                      dict(groups=[[6], [7, 8]], attempt=1, marks=6), dict(groups=[[5], [11]], attempt=1, marks=6)],
                     "BBISE Quetta HSSC-I Physics model paper (80 + 10 practical); BTBB Physics Grade 11 (National Curriculum 2022-23)")
    p["notes"] = "Total 80 written marks (the board adds 10 practical marks). Section I: 17 MCQs. Section II: any 13 of 16 short questions, 3 marks each. Section III: four questions, attempt one of the two choices in each, 6 marks each. English only."
    return p


UR11_UNITS = [(1, "نثر (اسباق اور مصنفین)"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def urdu11():
    # BBISE Quetta HSSC-I Urdu official model paper: 100 marks, 3 hours, printed in Urdu.
    # Section I: 19 MCQ x1. Section II: any 17 of 22 short x3 = 51. Section III: Q3 summary with title, Q4 prose explanation
    # (one of two), Q5 nazm OR ghazal couplet, Q6 application OR letter, Q7 dialogue OR report; 6 marks each = 30.
    secs = [
        _tsec("A", "۱۔", [("ulmcq", [1, 2], 9), ("umcq", [3], 10)], 1, 19, 19, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        _tsec("Q2", "۲۔", [("ulsq", [1, 2], 12), ("ugram", [3], 10)], 3, 22, 17, "list", "درج ذیل میں سے کوئی سے سترہ (17) سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        _tsec("Q3", "۳۔", [("ukhulasa", [1], 1)], 6, 1, 1, "list", "درج ذیل عبارت کا خلاصہ لکھیے اور مناسب عنوان تجویز کیجیے۔",
              "حصہ سوم (سوال ۴ تا ۷: ہر سوال کے دو متبادل دیے گئے ہیں، صرف ایک متبادل حل کریں۔ ہر سوال کے چھ نمبر)"),
        _tsec("Q4", "۴۔", [("unasr", [1], 2)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی سیاق و سباق کے حوالے سے تشریح کیجیے۔"),
        _tsec("Q5", "۵۔", [("unazm", [2], 1), ("ughazal", [2], 1)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک شعر کی حوالے کے ساتھ تشریح کیجیے۔"),
        _tsec("Q6", "۶۔", [("app", [4], 1), ("khat", [4], 1)], 6, 2, 1, "or", ""),
        _tsec("Q7", "۷۔", [("mukalma", [4], 1), ("roodad", [4], 1)], 6, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 11, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta HSSC-I Urdu model paper; BTBB Urdu Grade 11 (National Curriculum 2022-23)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR11_UNITS], "sections": secs,
            "syllabus_note": "The new BTBB Urdu Grade 11 book is not online, so lesson questions cover only well-known lessons that BBISE's HSSC-I model paper names (عیدگاہ، نیا قانون، چارپائی، غالب کے خطوط، سیرت النبی ﷺ، آنگن); the rest are grammar, literary terms, explanation of prose and classical verse, and writing.",
            "notes": "کل ۱۰۰ نمبر، وقت تین گھنٹے۔ حصہ اول: ۱۹ معروضی سوالات۔ حصہ دوم: ۲۲ میں سے کوئی سے ۱۷ مختصر سوالات (ہر ایک ۳ نمبر)۔ حصہ سوم: خلاصہ اور عنوان، عبارت کی تشریح، شعر کی تشریح، درخواست یا خط، مکالمہ یا روداد (ہر ایک ۶ نمبر)۔"}


CS10_UNITS = [(1, "Problem Solving"), (2, "Programming in C"), (3, "Input / Output Handling"), (4, "Control Structures"),
              (5, "Loop Structures"), (6, "Computer Logic and Gates"), (7, "World Wide Web")]


def cs10():
    # BBISE SSC Computer Science 10th (annual 2023 and 2024): 56 marks (theory), 3 hours, printed in English.
    # Part I: Q1(a) 8 MCQs x1, (b) meaning of 4 escape sequences / special characters of C x1.
    # Part II: any 7 of 10 short answers x2 = 14. Part III: any 3 of 6 whole questions x10 = 30.
    # The BTBB book was not found online, so the seven topic groups follow what these papers ask.
    p = blocks_paper("computer", "Computer Science", 10, CS10_UNITS, 56,
                        {1: 1, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1},
                        [dict(**{"from": {3: 4}}, attempt=4, marks=1, kind="symbol",
                              title="Write the meaning of the following escape sequences / special characters used in C language."),
                         dict(**{"from": {1: 2, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2}}, attempt=7, marks=2, kind="short")],
                        [dict(groups=[[1], [1], [2], [3], [4, 5], [6, 7]], attempt=3, marks=10, kind="descriptive")],
                        "BBISE Quetta SSC-II Computer Science annual papers 2023 and 2024; topics from these papers (BTBB book not found online)")
    p["syllabus_note"] = "The Balochistan Textbook Board book for Computer Science 10 was not available online, so these seven topic groups are the topics that the BBISE 2022-2024 annual papers ask about, not the book's own chapter numbers."
    return p


CS11_UNITS = [(1, "Computer Systems and Digital Logic"), (2, "Software Development"), (3, "Computer Networks"), (4, "Cybersecurity"),
              (5, "Computational Thinking and Algorithms"), (6, "Programming in Python"), (7, "Data Analysis and Statistics"),
              (8, "Emerging Technologies"), (9, "Digital Literacy"), (10, "Entrepreneurship in the Digital Age")]


def cs11():
    # BBISE Quetta HSSC-I Computer Science model paper (National Curriculum 2022-23 course): 80 written + 10 practical, 3 hours,
    # printed in English. Section I: 17 MCQs x1. Section II: any 13 of 17 short x3 = 39. Section III: Q3-Q6, each one of two x6 = 24.
    # Section IV (practical-based questions 8 + practical write-up 2) is not generated. The BTBB book was not found online,
    # so the ten topic groups are the curriculum's HSSC-I domains as the model paper asks them.
    p = blocks_paper("computer", "Computer Science", 11, CS11_UNITS, 80,
                     {1: 3, 2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 3, 8: 2, 9: 1, 10: 1},
                     [dict(**{"from": {1: 1, 2: 1, 3: 2, 4: 1, 5: 3, 6: 4, 7: 1, 8: 2, 9: 1, 10: 1}}, attempt=13, marks=3, kind="short",
                           title="Write short answers to any THIRTEEN of the following questions.")],
                     [dict(groups=[[1], [4]], attempt=1, marks=6, kind="descriptive"),
                      dict(groups=[[1], [6]], attempt=1, marks=6, kind="descriptive"),
                      dict(groups=[[6], [5]], attempt=1, marks=6, kind="descriptive"),
                      dict(groups=[[9], [8]], attempt=1, marks=6, kind="descriptive")],
                     "BBISE Quetta HSSC-I Computer Science model paper (80 + 10 practical); National Curriculum 2022-23 topics (BTBB book not found online)",
                     time=(20, 160))
    p["syllabus_note"] = "The Balochistan Textbook Board book for Computer Science 11 was not available online, so these ten topic groups are the National Curriculum 2022-23 topics that the BBISE HSSC-I model paper asks about, not the book's own chapter numbers. The paper here is the 80-mark written part; the board's 10 practical marks are not included."
    p["notes"] = "Total 80 written marks (the board adds 10 practical marks). Section I: 17 MCQs. Section II: any 13 of 17 short questions, 3 marks each. Section III: four questions, attempt one of the two choices in each, 6 marks each. English only."
    return p


UR10_UNITS = [(0, "قواعد و انشا"), (1, "پاکستان کی نظریاتی بنیادیں"), (2, "اردو زبان کا آغاز و ارتقا"), (3, "اپنی مدد آپ"),
              (4, "دو بیل"), (5, "مولوی عبدالحق"), (6, "حکیم محمد سعید"), (7, "احسان دانش کا بچپن"), (8, "جگر مراد آبادی"),
              (9, "چین"), (10, "ہندوستان میں مسلمانوں کی آمد"), (11, "سفارش"), (12, "نئی بستی"), (13, "آرام و سکون"),
              (14, "آزادی"), (15, "واپسی"), (16, "کسان (نظم)"), (17, "اشعار (حمد، غزل، نظم)")]


def urdu10():
    # BBISE SSC-II Urdu (annual 2022, 2023, 2024): 75 marks, 3 hours, textbook-based, printed in Urdu.
    # Q1 15 MCQ x1. Q2 any 10 of 12 short x3 = 30. Q3 one of two prose extracts (1+1+3) = 5.
    # Q4 summary of one of two lessons = 5. Q5 two of three couplets (1+1+3 each) = 10. Q6 essay, one of two = 10.
    # The BTBB book was not found online: units are the lessons those papers ask about; prose extracts are practice texts.
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: s["head"] = head
        return s
    lessons = list(range(1, 17))
    secs = [
        sec("A", "سوال نمبر ۱:", [("mcq_n", lessons, 9), ("sarf", [0], 2), ("gender", [0], 1), ("number", [0], 1), ("antonym", [0], 1), ("idiom", [0], 1)],
            1, 15, 15, "mcq", "ہر سوال کے چار ممکنہ جوابات دیے گئے ہیں۔ درسی کتاب کے مطابق درست جواب کا انتخاب کریں۔", "حصہ اول", "objective", "mcq"),
        sec("Q2", "سوال نمبر ۲:", [("sq", lessons, 9), ("sq", [0], 3)], 3, 12, 10, "list",
            "مندرجہ ذیل سوالات میں سے دس (۱۰) کے مختصر جوابات تحریر کیجیے۔", "حصہ دوم"),
        sec("Q3", "سوال نمبر ۳:", [("unasr", [0], 2)], 5, 2, 1, "or",
            "درج ذیل میں سے کسی ایک نثر پارے کی سلیس اردو میں تشریح کیجیے۔ (۱+۱+۳=۵)", "حصہ سوم"),
        sec("Q4", "سوال نمبر ۴:", [("khulasa", [3, 4, 12, 13, 14, 15], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک کا خلاصہ تحریر کیجیے۔"),
        sec("Q5", "سوال نمبر ۵:", [("sher", [17], 3)], 5, 3, 2, "list",
            "درج ذیل اشعار میں سے صرف دو (۲) کی تشریح کیجیے۔ نیز شاعر اور نظم کا نام بھی تحریر کیجیے۔ (۱+۱+۳=۵)"),
        sec("Q6", "سوال نمبر ۶:", [("mazmoon", [0], 2)], 10, 2, 1, "or", "درج ذیل میں سے کسی ایک عنوان پر مضمون تحریر کیجیے۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "urdu", "label": "Urdu", "class": 10, "total": 75, "strict_units": False, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta SSC-II Urdu annual papers 2022-2024; lessons from these papers (BTBB book not found online)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR10_UNITS], "sections": secs,
            "syllabus_note": "The Balochistan Textbook Board book for Urdu 10 was not available online, so these are the lessons that the BBISE 2022-2024 annual papers ask about. Prose passages for explanation are practice passages.",
            "notes": "کل ۷۵ نمبر۔ حصہ اول: ۱۵ معروضی سوالات۔ حصہ دوم: بارہ میں سے دس مختصر سوالات (۳۰)۔ حصہ سوم: نثر پارے کی تشریح (۵)، خلاصہ (۵)، دو اشعار کی تشریح (۱۰) اور مضمون (۱۰)۔ اسباق BBISE کے 2022-2024 کے سالانہ پرچوں سے لیے گئے ہیں کیونکہ BTBB کی کتاب آن لائن نہیں ملی؛ تشریح کی نثری عبارتیں مشق کے لیے ہیں۔"}


# ═══════════════════════ CLASS 12 (HSSC-II, National Curriculum 2006 edition, currently prescribed) ═══════════════════════

BIO12_UNITS = [(14, "Respiration"), (15, "Homeostasis"), (16, "Support and Movement"), (17, "Nervous Coordination"),
               (18, "Chemical Coordination"), (19, "Behaviour"), (20, "Reproduction"), (21, "Development and Ageing"),
               (22, "Inheritance"), (23, "Chromosome and DNA"), (24, "Evolution"), (25, "Man and His Environment"),
               (26, "Biotechnology"), (27, "Biology and Human Welfare")]


def bio12():
    # BBISE Quetta HSSC-II Biology (theory): 85 marks. A: 17 MCQs. B: any 22 of 28 short x2 = 44.
    # C: any 3 of 5 long (whole 8-mark questions) = 24. (English medium.)
    mcq = {14: 1, 15: 1, 16: 1, 17: 1, 18: 1, 19: 1, 20: 1, 21: 1, 22: 2, 23: 2, 24: 2, 25: 1, 26: 1, 27: 1}
    short = {c: 2 for c in range(14, 28)}
    return chapter_paper("biology", "Biology", 12, BIO12_UNITS, 85, mcq, short, 28, 22, 2,
                         [[14], [17], [22], [23], [24]], 3, 8,
                         "BBISE Quetta HSSC-II model paper; BTBB Biology Grade 12 (National Curriculum 2006 edition, currently prescribed)")


CH12_UNITS = [(13, "s- and p-Block Elements"), (14, "d- and f-Block Elements (Transition Elements)"), (15, "Organic Compounds"),
              (16, "Hydrocarbons"), (17, "Alkyl Halides and Amines"), (18, "Alcohols, Phenols and Ethers"),
              (19, "Aldehydes and Ketones"), (20, "Carboxylic Acids and their Derivatives"), (21, "Biochemistry"),
              (22, "Industrial Chemistry"), (23, "Environmental Chemistry"), (24, "Analytical Chemistry")]


def chem12():
    # BBISE Quetta HSSC-II Chemistry (theory): 85 marks. A: 17 MCQs. B: any 22 of 24 short x2 = 44.
    # C: any 3 of 5 long (whole 8-mark questions) = 24. (English medium.)
    mcq = {13: 2, 14: 1, 15: 1, 16: 2, 17: 1, 18: 2, 19: 1, 20: 2, 21: 1, 22: 1, 23: 2, 24: 1}
    short = {c: 2 for c in range(13, 25)}
    return chapter_paper("chemistry", "Chemistry", 12, CH12_UNITS, 85, mcq, short, 24, 22, 2,
                         [[13], [16], [18], [20], [23]], 3, 8,
                         "BBISE Quetta HSSC-II model paper; BTBB Chemistry Grade 12 (National Curriculum 2006 edition, currently prescribed)")


PH12_UNITS = [(11, "Electrostatics"), (12, "Current Electricity"), (13, "Electromagnetism"), (14, "Electromagnetic Induction"),
              (15, "Alternating Current"), (16, "Physics of Solids"), (17, "Electronics"), (18, "Dawn of Modern Physics"),
              (19, "Atomic Spectra"), (20, "Nuclear Physics")]


def phys12():
    # BBISE Quetta HSSC-II Physics (theory): 85 marks. A: 17 MCQs. B: any 22 of 24 short x2 = 44.
    # C: any 3 of 5 long (whole 8-mark questions) = 24. (English medium.)
    mcq = {11: 2, 12: 2, 13: 2, 14: 2, 15: 2, 16: 1, 17: 2, 18: 2, 19: 1, 20: 1}
    short = {11: 3, 12: 3, 13: 3, 14: 3, 15: 2, 16: 2, 17: 2, 18: 2, 19: 2, 20: 2}
    return chapter_paper("physics", "Physics", 12, PH12_UNITS, 85, mcq, short, 24, 22, 2,
                         [[11], [13], [14], [17], [20]], 3, 8,
                         "BBISE Quetta HSSC-II model paper; BTBB Physics Grade 12 (National Curriculum 2006 edition, currently prescribed)")


EN12_UNITS = [(1, "Reading and comprehension"), (2, "Poetry"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def eng12():
    # BBISE Quetta HSSC-II English: 100 marks, task paper (curriculum-based, unseen texts). English medium.
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head:
            s["head"] = head
        return s
    secs = [
        sec("A", "1.", "fmcq", [3], 20, 1, 20, 20, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 20, 1, 1, "passage", "Read the following passage carefully and answer the questions given at the end. (summary and comprehension)", "SECTION – B"),
        sec("Q3a", "3. (a)", "fstanza", [2], 2, 5, 2, 1, "or", "Paraphrase any ONE of the following stanzas:"),
        sec("Q3b", "(b)", "fpoemq", [2], 2, 10, 2, 1, "or", "Read the following stanza carefully and answer the questions given at the end:"),
        sec("Q4a", "4. (a)", "ftrans", [3], 1, 5, 1, 1, "list", "Fill any FIVE of the blanks in the passage using appropriate transitional devices given in the bar."),
        sec("Q4b", "(b)", "fsent", [3], 10, 2, 10, 5, "list", "Attempt any FIVE of the given sentences as per the direction given in the bracket. (2 marks each)"),
        sec("Q4c", "(c)", "punct", [3], 1, 5, 1, 1, "list", "Punctuate the following para/line(s)."),
        sec("Q5", "5.", "letter", [4], 2, 10, 2, 1, "or", "Write a letter/application on ONE of the following:", "SECTION – C"),
        sec("Q6", "6.", "essay", [4], 2, 15, 2, 1, "or", "Write an essay on ONE of the following topics:"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 12, "total": 100, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta HSSC-II English; BTBB English Grade 12 (National Curriculum 2006 edition, currently prescribed); unseen texts",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN12_UNITS], "sections": secs,
            "notes": "Total 100 marks. Section A: 20 MCQs. Section B: unseen passage (20), stanza paraphrase (5), stanza questions (10), transitional devices (5), sentences as directed (10), punctuation (5). Section C: letter/application (10), essay (15). The paper is curriculum-based: passages and stanzas are unseen."}


UR12_UNITS = [(1, "نثر"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def urdu12():
    # BBISE Quetta HSSC-II Urdu: 100 marks, task paper printed in Urdu (curriculum-based, unseen texts).
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head:
            s["head"] = head
        return s
    secs = [
        sec("A", "۱۔", [("umcq", [3], 20)], 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 20, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیں۔", "حصہ دوم"),
        sec("Q2b", "(ب)", [("upoemq", [2], 1)], 10, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیے۔"),
        sec("Q2c", "(ج)", [("ugram", [3], 5)], 2, 5, 5, "list", "درج ذیل اجزا کے جوابات لکھیں۔"),
        sec("Q3", "۳۔", [("unasr", [1], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی تشریح کریں۔", "حصہ سوم"),
        sec("Q4", "۴۔", [("unazm", [2], 2)], 5, 2, 1, "or", "درج ذیل نظمیہ اشعار میں سے کسی ایک کی تشریح کریں۔"),
        sec("Q5", "۵۔", [("ughazal", [2], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک غزلیہ جز کی تشریح کیجیے۔"),
        sec("Q6", "۶۔", [("aapbeeti", [4], 1), ("roodad", [4], 1)], 10, 2, 1, "or", ""),
        sec("Q7", "۷۔", [("umazmoon", [4], 1), ("email", [4], 1)], 15, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 12, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BBISE Quetta HSSC-II Urdu; BTBB Urdu Grade 12 (National Curriculum 2006 edition, currently prescribed); unseen texts",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR12_UNITS], "sections": secs,
            "notes": "کل ۱۰۰ نمبر۔ حصہ اول: ۲۰ معروضی سوالات۔ حصہ دوم: غیر درسی عبارت (۲۰)، اشعار پر سوالات (۱۰)، قواعد کے ۵ سوالات (۱۰)۔ حصہ سوم: تشریحات، روداد/آپ بیتی اور مضمون/خط۔ پرچہ اردو میں، متون غیر درسی۔"}


CH11_UNITS = [(1, "Atomic Structure"), (2, "Chemical Bonding"), (3, "Stoichiometry"), (4, "States of Matter"),
              (5, "Oxidation and Reduction"), (6, "Chemical Energetics"), (7, "Reaction Kinetics"), (8, "Chemical Equilibrium"),
              (9, "Acids and Bases"), (10, "Periodic Table and Periodicity"), (11, "Chemistry of Selected Elements"),
              (12, "Environmental Chemistry"), (13, "Fundamentals of Organic Chemistry and Hydrocarbons"),
              (14, "Alkyl Halides and Alcohols"), (15, "Aldehydes, Ketones and Amines"), (16, "Fuels and Energy")]


def chem11():
    # BBISE Quetta HSSC-I Chemistry model paper (National Curriculum 2022-23 course, from the 2026 session): 80 written
    # + 10 practical, 3 hours, English. Section I: 17 MCQs. Section II: any 13 of 16 short x3 = 39. Section III: Q3-Q6,
    # each one of two x6 = 24 (boiling point | Bronsted acids; sigma/pi bonds | Le Chatelier; atmosphere | bond fission;
    # amines | preparing alcohols). Section IV (practical) is not generated. Was 85 on the old NC 2006 book until Dec 2026.
    p = blocks_paper("chemistry", "Chemistry", 11, CH11_UNITS, 80,
                     {1: 2, 2: 1, 3: 2, 4: 2, 6: 1, 7: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1, 14: 2, 15: 1},
                     [dict(**{"from": {1: 1, 2: 2, 3: 2, 4: 1, 6: 1, 7: 1, 8: 1, 10: 2, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1}},
                           attempt=13, marks=3, title="Write short answers to any THIRTEEN of the following questions.")],
                     [dict(groups=[[4], [9]], attempt=1, marks=6), dict(groups=[[2], [8]], attempt=1, marks=6),
                      dict(groups=[[12], [13]], attempt=1, marks=6), dict(groups=[[15], [14]], attempt=1, marks=6)],
                     "BBISE Quetta HSSC-I Chemistry model paper (80 + 10 practical); National Curriculum 2022-23 topics (new BTBB book not found online)")
    p["syllabus_note"] = "From the 2026 session BBISE examines the new National Curriculum 2022-23 chemistry course. The new Balochistan Textbook Board book was not available online, so these 16 units are the curriculum topics that the BBISE HSSC-I model paper asks about, not the book's own chapter numbers. The paper here is the 80-mark written part; the board's 10 practical marks are not included."
    p["notes"] = "Total 80 written marks (the board adds 10 practical marks). Section I: 17 MCQs. Section II: any 13 of 16 short questions, 3 marks each. Section III: four questions, attempt one of the two choices in each, 6 marks each. English only."
    return p


# ═══════════════════════ CLASS 12: Maths, Computer, Pakistan Studies (Dec 2026) ═══════════════════════
# BBISE publishes no Grade XII model papers, and HSSC-II 2027 is still the old (2006-curriculum) course, so these follow the
# BBISE HSSC-II annual papers. The BTBB books are not online: units are the topic groups those papers ask about (syllabus_note).

M12_UNITS = [(1, "Functions and Limits"), (2, "Differentiation"), (3, "Partial Differentiation"), (4, "Integration"),
             (5, "Differential Equations"), (6, "Straight Lines"), (7, "The Circle"), (8, "Conic Sections")]


def math12():
    # BBISE HSSC-II Mathematics ("Mathematics - B") annual papers 2021 and 2023: 100 marks, 3 hours, English, calculator allowed.
    # Part I Q1 (a) 5 fill in the blanks x2, (b) 10 MCQs x1. Part II Q2 any 10 of 15 short x4 = 40.
    # Part III Q3-Q9 any 5 of 7 whole questions x8 = 40 (limit, derivative, integral, lines, circle, conic, differential equation).
    p = blocks_paper("mathematics", "Mathematics", 12, M12_UNITS, 100,
                     {1: 2, 2: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2},
                     [dict(**{"from": {1: 1, 2: 1, 4: 1, 6: 1, 8: 1}}, attempt=5, marks=2, kind="blank", title="Fill in the blanks."),
                      dict(**{"from": {1: 3, 2: 3, 3: 2, 4: 3, 6: 2, 7: 1, 8: 1}}, attempt=10, marks=4, kind="short",
                           title="Attempt any TEN parts. All parts carry equal marks.")],
                     [dict(groups=[[1], [2, 3], [4], [6], [6, 7], [7, 8], [5]], attempt=5, marks=8)],
                     "BBISE Quetta HSSC-II Mathematics annual papers 2021 and 2023 (100 marks); topics from those papers (BTBB book not found online)")
    p["syllabus_note"] = "The Balochistan Textbook Board book for Mathematics 12 was not available online, so these eight units are the topic groups that the BBISE 2021 and 2023 HSSC-II annual papers ask about, not the book's own chapter numbers."
    p["notes"] = "Total 100 marks, 3 hours. Fill in the blanks 5 x 2 and 10 MCQs; any 10 of 15 short questions, 4 marks each; any 5 of 7 whole questions, 8 marks each. English only; scientific calculator allowed."
    return p


CS12_UNITS = [(1, "Operating Systems"), (2, "Systems Development Life Cycle"), (3, "Fundamentals of C++"), (4, "Control Structures"),
              (5, "Arrays and Strings"), (6, "Functions"), (7, "Pointers"), (8, "Classes and Objects"), (9, "Inheritance and Polymorphism")]


def cs12():
    # BBISE HSSC-II Computer Science ("Computer Science - B") annual paper 2023: 75 theory marks, 3 hours, English.
    # Part I Q1 (a) 5 MCQs x1, (b) 5 true/false x1. Part II Q2 any 7 of 10 short x5 = 35. Part III Q3-Q7 any 3 of 5 x10 = 30.
    p = blocks_paper("computer", "Computer Science", 12, CS12_UNITS, 75,
                     {1: 1, 2: 1, 3: 2, 5: 1},
                     [dict(**{"from": {1: 1, 2: 1, 3: 1, 5: 1, 7: 1}}, attempt=5, marks=1, kind="tf", title="Write T for true and F for false."),
                      dict(**{"from": {1: 1, 2: 1, 3: 3, 4: 2, 7: 1, 8: 1, 9: 1}}, attempt=7, marks=5, kind="short",
                           title="Write short answers to any SEVEN of the following.")],
                     [dict(groups=[[4], [1], [8, 9], [5, 6, 7], [2]], attempt=3, marks=10)],
                     "BBISE Quetta HSSC-II Computer Science annual paper 2023 (75 theory marks); topics from that paper (BTBB book not found online)")
    p["syllabus_note"] = "The Balochistan Textbook Board book for Computer Science 12 was not available online, so these units are the topics that the BBISE 2023 HSSC-II annual paper asks about (operating systems, SDLC and C++), with the usual C++ chapter on functions added. The paper here is the 75-mark theory part; practical marks are not included."
    p["notes"] = "Total 75 theory marks, 3 hours. 5 MCQs and 5 true/false; any 7 of 10 short questions, 5 marks each; any 3 of 5 long questions, 10 marks each. English only."
    return p


PS12_UNITS = [(1, "Ideological Basis of Pakistan"), (2, "Muslim Struggle for Pakistan"), (3, "Establishment of Pakistan and Early Problems"),
              (4, "Constitutional Development of Pakistan"), (5, "Land and Environment of Pakistan"), (6, "Economy of Pakistan"),
              (7, "Society and Culture of Pakistan"), (8, "Pakistan in World Affairs")]


def ps12():
    # BBISE HSSC-II Pakistan Studies annual paper 2023: 50 marks, 2 hours, printed in Urdu and English. No MCQs.
    # Q1 (a) 5 fill in the blanks x1, (b) match the columns 5 x1, (c) 6 true/false x1. Q2 any 6 of 9 short x3 = 18.
    # Part III Q3-Q6 any 2 of 4 x8 = 16.
    p = blocks_paper("pakstudies", "Pakistan Studies", 12, PS12_UNITS, 50, {},
                     [dict(**{"from": {1: 1, 2: 1, 3: 1, 4: 1, 7: 1}}, attempt=5, marks=1, kind="blank",
                           title="Fill in the blanks.", title_ur="خالی جگہ پُر کریں۔"),
                      dict(**{"from": {2: 3, 3: 1, 4: 1}}, attempt=5, marks=1, kind="match",
                           title="Match Column A with the right part of Column B.", title_ur="کالم (الف) کو کالم (ب) سے ملائیں۔"),
                      dict(**{"from": {1: 1, 2: 1, 3: 2, 7: 1, 8: 1}}, attempt=6, marks=1, kind="tf",
                           title="Indicate whether each statement is true or false.", title_ur="درست اور غلط کی نشاندہی کریں۔"),
                      dict(**{"from": {1: 1, 2: 2, 3: 1, 4: 2, 6: 1, 7: 1, 8: 1}}, attempt=6, marks=3, kind="short",
                           title="Answer any SIX of the following questions in 2 to 3 lines.", title_ur="درج ذیل میں سے کسی چھ سوالات کے جوابات دو سے تین سطروں میں لکھیں۔")],
                     [dict(groups=[[1, 2], [3, 5], [4], [6, 7, 8]], attempt=2, marks=8)],
                     "BBISE Quetta HSSC-II Pakistan Studies annual paper 2023 (50 marks); topics from that paper (BTBB book not found online)",
                     time=(0, 120))
    p["syllabus_note"] = "The Balochistan Textbook Board book for Pakistan Studies 12 was not available online, so these eight units are the topic groups that the BBISE 2023 HSSC-II annual paper asks about, not the book's own chapter numbers."
    p["notes"] = "Total 50 marks, 2 hours. Fill in the blanks (5), match the columns (5) and true/false (6); any 6 of 9 short questions, 3 marks each; any 2 of 4 long questions, 8 marks each. Printed in Urdu and English."
    return p


def build():
    patterns = [ph9(), math9(), chem9(), bio9(), cs9(), isl9(), urdu9(), ps9(), eng9(), chem10(), ps10(), isl10(), eng10(), phys10(), bio10(), math10(), cs10(), urdu10(), cs11(), bio11(), math11(), eng11(), isl11(), phys11(), urdu11(), chem11(), bio12(), chem12(), phys12(), eng12(), urdu12(), math12(), cs12(), ps12()]
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-balochistan.json")
    json.dump({"board": "balochistan", "exam": "annual 2027", "generated": "scripts/build_patterns_balochistan.py", "patterns": patterns},
              open(out, "w"), indent=1, ensure_ascii=False)
    for p in patterns:
        print(p["subject"], p["class"], p["total"], "marks;", len(p["sections"]), "sections")


if __name__ == "__main__":
    build()
