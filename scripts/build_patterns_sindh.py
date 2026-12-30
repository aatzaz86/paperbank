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


EN9_UNITS = [(1, "The Last Sermon of the Holy Prophet (PBUH)"), (2, "Shah Abdul Latif Bhittai"), (3, "Education and Careers"), (4, "The Great Visionaries"),
             (5, "Health Problems"), (6, "The Role of Women in Pakistan's Creation and Development"), (7, "Life Skills"), (8, "People and Places"),
             (9, "Poetry: Daffodils")]


def task(id_, label, part, base, style, title, marks, given, attempt, pick, head=None):
    s = {"id": id_, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title, "marks_each": marks,
         "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in pick]}
    if head: s["head"] = head
    return s


def en9():
    # Sindh uniform scheme 2026, English (Compulsory) IX: 100 marks. A: 20 MCQs (textbook and language). B (40): short questions on the
    # units (any 5 of 7), 'do as directed' (20 points), a stanza, words in sentences. C (40): comprehension passage, letter/application,
    # essay, translation. (ZUEB model paper 2026, ilmkidunya summary of the Sindh model paper; Dawn, 14 Mar 2026.)
    T = list(range(1, 9))
    secs = [
        task("Q1a", "1. (a)", "objective", "mcq", "mcq", "Choose the correct answer (textbook).", 1, 10, 10, [("cmcq", T + [9], 10)], "SECTION “A” (MCQs)"),
        task("Q1b", "(b)", "objective", "mcq", "mcq", "Choose the correct answer (language).", 1, 10, 10, [("grammar", [0], 10)]),
        task("Q2", "2.", "subjective", "short", "list", "Answer any FIVE of the following questions in two to three sentences each.", 2, 7, 5, [("qa", T, 7)], "SECTION “B” (SHORT ANSWER QUESTIONS)"),
        task("Q3", "3.", "subjective", "short", "list", "Do as directed (any TWENTY).", 1, 24, 20, [("fsent", [0], 24)]),
        task("Q4", "4.", "subjective", "short", "or", "Paraphrase any ONE of the following stanzas with reference to the context.", 5, 2, 1, [("stanza", [9], 2)]),
        task("Q5", "5.", "subjective", "short", "grid", "Use any FIVE of the following words / phrases in sentences of your own.", 1, 8, 5, [("word", T, 8)]),
        task("Q6", "6.", "subjective", "short", "passage", "Read the following passage carefully and answer the questions given at the end.", 10, 1, 1, [("passage", [0], 1)], "SECTION “C” (DESCRIPTIVE ANSWER QUESTIONS)"),
        task("Q7", "7.", "subjective", "short", "or", "Write a letter OR an application on ONE of the following:", 10, 2, 1, [("letter", [0], 1), ("application", [0], 1)]),
        task("Q8", "8.", "subjective", "short", "or", "Write an essay of about 200-250 words on any ONE of the following:", 15, 3, 1, [("essay", [0], 3)]),
        task("Q9", "9.", "subjective", "short", "rtl", "Translate any FIVE of the following sentences into English.", 1, 8, 5, [("urdu", [0], 8)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 9, "total": 100, "time": {"objective_min": 20, "subjective_min": 160},
            "source": "Sindh uniform examination scheme 2026, English (Compulsory) SSC-I: ZUEB model paper 2026 (20 MCQs; Section B any five of seven short questions), "
                      "Sindh model paper summary (essay, letter/application, comprehension in Section C)",
            "notes": "Unit 0 = grammar and composition. Poetry: 'Daffodils' (in the 2026 model paper).",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN9_UNITS], "sections": secs}


UR9_UNITS = [(1, "اخلاقِ نبوی ﷺ"), (2, "امید کی خوشی"), (3, "قومی ہمدردی"), (4, "رشتہ ناتا"), (5, "نظریۂ پاکستان"), (6, "اصغری"), (7, "بوڑھی کاکی"),
             (8, "سیانا بادشاہ"), (9, "شہید"), (10, "نام دیو مالی"), (11, "ڈسٹرکٹ بورڈ"), (12, "طنز و مزاح"), (13, "کچھ ورق تاریخ سے"),
             (14, "خط بنام گوپال تفتہ"), (15, "خط بنام میر مہدی مجروح"), (16, "حمد"), (17, "نعت"), (18, "برسات کا تماشا"), (19, "دنیائے اسلام"),
             (20, "سرِ راہِ شہادت"), (21, "گرمی کی شدت"), (22, "جیوے جیوے پاکستان"), (23, "کرکٹ"), (24, "میر تقی میر (غزل)"),
             (25, "خواجہ حیدر علی آتش (غزل)"), (26, "مرزا غالب (غزل)"), (27, "بہادر شاہ ظفر (غزل)"), (28, "حسرت موہانی (غزل)"),
             (29, "جگر مراد آبادی (غزل)"), (30, "ادا جعفری (غزل)")]


def ur9():
    # Sindh uniform scheme 2026, Urdu IX: 75 marks, 3 hours. A: 15 MCQs. B: 35 marks. C: 25 marks (Sindh model paper summary).
    prose, poems, ghazal = list(range(1, 16)), list(range(16, 24)), list(range(24, 31))
    secs = [
        task("Q1", "۱۔", "objective", "mcq", "mcq", "درست جواب کا انتخاب کیجیے۔", 1, 15, 15,
             [("mcq_n", prose, 6), ("mcq_p", poems + ghazal, 4), ("synonym", [0], 1), ("antonym", [0], 1), ("gender", [0], 1), ("number", [0], 1), ("idiom", [0], 1)], "حصہ ”الف“"),
        task("Q2", "۲۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے دو اشعار کی تشریح کیجیے۔ شاعر کا نام بھی لکھیے۔", 4, 3, 2, [("sher_g", ghazal, 3)], "حصہ ”ب“"),
        task("Q3", "۳۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے مختصر جوابات تحریر کیجیے۔", 3, 8, 5, [("sq", prose, 6), ("sq", poems + ghazal, 2)]),
        task("Q4", "۴۔", "subjective", "short", "or", "", 6, 2, 1, [("khulasa", prose, 1), ("markazi", poems, 1)]),
        task("Q5", "۵۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے چھ جملوں کی درستی / ضرب الامثال کی تکمیل کیجیے۔", 1, 8, 6, [("durusti", [0], 4), ("misal", [0], 4)]),
        task("Q6", "۶۔", "subjective", "short", "or", "درج ذیل میں سے کسی ایک عنوان پر مضمون لکھیے۔", 12, 3, 1, [("mazmoon", [0], 3)], "حصہ ”ج“"),
        task("Q7", "۷۔", "subjective", "short", "or", "", 8, 2, 1, [("khat", [0], 1), ("darkhwast", [0], 1)]),
        task("Q8", "۸۔", "subjective", "short", "or", "", 5, 2, 1, [("kahani", [0], 1), ("mukalma", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "urdu", "label": "Urdu", "class": 9, "total": 75, "print_lang": "ur", "time": {"objective_min": 20, "subjective_min": 160},
            "source": "Sindh uniform examination scheme 2026, Urdu SSC-I: 75 marks, Section A 15, B 35, C 25 (Sindh model paper summary)",
            "notes": "Unit 0 = اردو قواعد و انشا. Paper prints in Urdu (right to left).",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR9_UNITS], "sections": secs}


IS9_UNITS = [(1, "Holy Quran"), (2, "Hadith"), (3, "Faith and Worship"), (4, "Seerah"), (5, "Akhlaq and Adab"), (6, "Sources of Guidance: Famous Muslims")]


def is9():
    # Sindh uniform scheme / ZUEB Grade IX Islamic Studies 2025: 75 marks, 3 hours. A: 15 MCQs (15). B: short answers (30).
    # C: detailed answers (30). Here: any 6 of 9 short (5 each), any 3 of 5 long (10 each). Printed in Urdu and English medium.
    mcq = {1: 3, 2: 3, 3: 3, 4: 3, 5: 2, 6: 1}
    short = {1: 2, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1}
    return chapter_paper("islamiat", "Islamiat", 9, IS9_UNITS, 75, mcq, short, 9, 6, 5, [[1], [2], [3], [4], [5, 6]], 3, 10,
                         "ZUEB Grade IX Islamic Studies model paper 2025 and exam syllabus 2025 (75 marks: Section A 15 MCQs, Section B 30, Section C 30); Sindh uniform scheme 2026")


PH10_UNITS = [(10, "General Wave Properties"), (11, "Sound"), (12, "Electromagnetic Spectrum"), (13, "Geometrical Optics"), (14, "Electrostatics"),
              (15, "Current Electricity"), (16, "Electromagnetism"), (17, "Introductory Electronics"), (18, "Information and Communication Technology"),
              (19, "Atomic Structure"), (20, "Nuclear Structure")]


def ph10():
    # Sindh uniform scheme, Physics Part II: 60 theory (+15 PBA); same layout as Part I. ZUEB weights 10,10,5,10,12,14,14,10,5,5,5 %.
    w = {10: 1, 11: 1, 12: 1, 13: 1, 14: 1, 15: 2, 16: 2, 17: 1, 18: 1, 19: 0, 20: 1}
    return chapter_paper("physics", "Physics", 10, PH10_UNITS, 60, w, w, 12, 8, 3, [[10, 11], [12, 13], [14], [15], [16, 17], [18, 19, 20]], 4, 6,
                         "Sindh uniform scheme SSC-II Physics (60 theory: 12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6); units and weights from the ZUEB Grade X Physics exam syllabus 2025")


CH10_UNITS = [(1, "Chemical Equilibrium"), (2, "Acids, Bases and Salts"), (3, "Organic Chemistry"), (4, "Biochemistry"),
              (5, "Environmental Chemistry I: The Atmosphere"), (6, "Environmental Chemistry II: Water"), (7, "Analytical Chemistry"), (8, "Chemical Industries")]


def ch10():
    # Sindh uniform scheme, Chemistry Part II: 60 theory. ZUEB weights 12, 15, 15, 11, 10, 10, 12, 15 %; ZUEB grid has no long question on unit 1.
    w = {1: 1, 2: 2, 3: 2, 4: 2, 5: 1, 6: 1, 7: 1, 8: 2}
    s = {1: 2, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2}
    return chapter_paper("chemistry", "Chemistry", 10, CH10_UNITS, 60, w, s, 12, 8, 3, [[2], [3], [4], [5, 6], [7], [8]], 4, 6,
                         "Sindh uniform scheme SSC-II Chemistry (60 theory: 12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6); units, weights and question grid from the ZUEB Grade X Chemistry exam syllabus 2025")


BIO10_UNITS = [(1, "Gaseous Exchange"), (2, "Homeostasis"), (3, "Control and Coordination"), (4, "Support and Movement"), (5, "Reproduction"),
               (6, "Inheritance"), (7, "Man and his Environment"), (8, "Biotechnology"), (9, "Pharmacology")]


def bio10():
    # ZUEB Grade X Biology 2025: 60 theory = 12 MCQ + 8 of 12 CRQ (3) + 4 of 6 ERQ (6). Life processes 59 %, continuity 14 %, ecology 6 %, applications 8 %.
    w = {1: 2, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 9: 1}
    return chapter_paper("biology", "Biology", 10, BIO10_UNITS, 60, w, w, 12, 8, 3, [[1], [2], [3], [4], [5, 6], [7, 8, 9]], 4, 6,
                         "ZUEB Grade X Biology exam syllabus 2025 (12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6 = 60); Sindh uniform scheme SSC-II")


M10_UNITS = [(1, "Complex Numbers"), (2, "Matrices and Determinants"), (3, "Functions and Graphs"), (4, "Algebraic Fractions"),
             (5, "Linear Inequalities in Two Variables"), (6, "Quadratic Equations"), (7, "Co-ordinate Geometry"), (8, "Angle between Lines"),
             (9, "Vectors in Plane"), (10, "Application of Trigonometry"), (11, "Chords and Arcs of a Circle"), (12, "Tangent and Angles of a Circle"),
             (13, "Practical Geometry of Circles"), (14, "Tangent to the Circle"), (15, "Cumulative Frequency and Measures of Dispersion"),
             (16, "Probability of Combined Events")]


def m10():
    # ZUEB Grade X Mathematics 2025: 75 theory marks, no PBA; the same layout as Grade IX (25 MCQs + 10 of 12 five-mark questions) is used.
    mcq = {1: 2, 2: 2, 3: 2, 4: 2, 5: 1, 6: 3, 7: 2, 8: 1, 9: 2, 10: 2, 11: 1, 12: 2, 13: 0, 14: 0, 15: 2, 16: 1}
    short = {1: 1, 2: 1, 3: 1, 4: 1, 6: 2, 7: 1, 9: 1, 10: 1, 12: 1, 15: 1, 16: 1}
    p = chapter_paper("mathematics", "Mathematics", 10, M10_UNITS, 75, mcq, short, 12, 10, 5, [], 0, 0,
                      "ZUEB Grade X Mathematics exam syllabus 2025 (75 theory, no PBA); layout as Grade IX (25 MCQ x 1, 10 of 12 CRQ x 5); Sindh uniform scheme",
                      time=(30, 150))
    del p["choice_groups"]
    return p


CS10_UNITS = [(1, "Problem Solving and Algorithm Designing"), (2, "Basics of Programming in C++"), (3, "Input/Output Handling in C++"),
              (4, "Control Structure"), (5, "Functions"), (6, "Digital Logic and Design"), (7, "Introduction to Scratch")]


def cs10():
    # Karachi Board SSC-II Computer Studies Theory-II: 60 theory (+15 practical), uniform layout.
    w = {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 1, 7: 1}
    return chapter_paper("computer", "Computer Science", 10, CS10_UNITS, 60, w, w, 12, 8, 3, [[1], [2], [3], [4], [5], [6, 7]], 4, 6,
                         "Board of Secondary Education Karachi SSC-II 2026 Computer Studies Theory-II; Sindh uniform scheme (12 MCQ, 8 of 12 CRQ x 3, 4 of 6 ERQ x 6); STBB Computer Science 10 units")


PS10_UNITS = [(1, "Ideological Basis of Pakistan"), (2, "Making of Pakistan"), (3, "Constitutional Development in Islamic Republic of Pakistan"),
              (4, "Land and Climate of Pakistan"), (5, "Resources of Pakistan"), (6, "Industrial Development in Pakistan"), (7, "The Population of Pakistan"),
              (8, "Culture of Pakistan"), (9, "Education in Pakistan"), (10, "Pakistan - A Welfare State"), (11, "The Civic Life in Pakistan"),
              (12, "Protection of Human Rights"), (13, "Protection of Citizen's Rights and the Role of Institutions")]


def ps10():
    # ZUEB Pakistan Studies IX-X (Sindh textbook 2023): 75 = 15 MCQ + CRQs (30) + ERQs (30). Here: any 10 of 13 short x 3,
    # any 6 of 8 long x 5. MCQ and long-question chapters follow the ZUEB grid (ERQs from chapters 1, 2, 3, 5, 6, 10).
    mcq = {1: 1, 2: 2, 3: 1, 4: 1, 5: 2, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1, 11: 1, 12: 1, 13: 1}
    short = {c: 1 for c in range(1, 14)}
    return chapter_paper("pakstudies", "Pakistan Studies", 10, PS10_UNITS, 75, mcq, short, 13, 10, 3,
                         [[1], [2], [3], [5], [6], [10], [4, 7, 8, 9], [11, 12, 13]], 6, 5,
                         "ZUEB SSC Pakistan Studies IX-X syllabus (Sindh textbook 2023): 75 marks = 15 MCQ + 30 CRQ + 30 ERQ; Sindh uniform scheme SSC-II")


EN10_UNITS = [(1, "The Voice of God"), (2, "Dignity of Work"), (3, "King Bruce and the Spider (poem)"), (4, "Social Media"), (5, "A Bad Dream"),
              (6, "Speak Gently (poem)"), (7, "Struggle for an Education"), (8, "Civic Sense and Civic Activities")]


def en10():
    # Same layout as English 9 (Sindh uniform scheme, 100 marks); poems in units 3 and 6.
    p = en9()
    T = list(range(1, 9))
    for sec in p["sections"]:
        for g in sec["pick"]:
            if g["units"] != [0]:
                g["units"] = [3, 6] if g["kind"] == "stanza" else T
    p.update({"class": 10, "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN10_UNITS],
              "source": "Sindh uniform examination scheme, English (Compulsory) SSC-II: same section totals as SSC-I (ZUEB model paper 2026; Sindh model paper summary); units from the ZUEB Grade X English syllabus 2025",
              "notes": "Unit 0 = grammar and composition. Poems: 'King Bruce and the Spider' (unit 3) and 'Speak Gently' (unit 6)."})
    return p


def ur10():
    # The Sindh Urdu book is one book for Classes IX and X; Class X uses the same layout (75 marks).
    p = ur9()
    p.update({"class": 10, "source": "Sindh uniform examination scheme, Urdu SSC-II: 75 marks, Section A 15, B 35, C 25 (Sindh model paper summary); STBB Urdu IX-X book"})
    return p


# ─────────────────────────── HSSC (Class XI–XII) ───────────────────────────
BIEK = "BIEK Karachi Model Paper 2026"


def biek_paper(subject, label, cls, units, total, mcq, shorts, longs, source, note, mcq_marks=1, time=(20, 160)):
    """BIEK Karachi Model Paper 2026 layout. mcq: {ch: n}. shorts: [dict(from={ch: n}, attempt, marks, kind=None, title=None)].
    longs: [dict(groups=[[chs], ...] or [dict(a=[chs], b=[chs]), ...], attempt, marks)] -> one choice group per block;
    a group given as dict(a=..., b=...) is one question in two parts of `marks` each (Physics XII)."""
    secs = [{"id": "Q1", "part": "objective", "type": "mcq", "marks_each": mcq_marks, "given": sum(mcq.values()), "attempt": sum(mcq.values()),
             "from_chapters": {str(k): v for k, v in mcq.items() if v}}]
    marks = sum(mcq.values()) * mcq_marks
    for i, b in enumerate(shorts, 2):
        sec = {"id": f"Q{i}", "part": "subjective", "type": "short", "marks_each": b["marks"], "given": sum(b["from"].values()), "attempt": b["attempt"],
               "from_chapters": {str(k): v for k, v in b["from"].items() if v}}
        for k in ("kind", "title"):
            if b.get(k):
                sec[k] = b[k]
        secs.append(sec)
        marks += b["attempt"] * b["marks"]
    groups, n = {}, len(secs) + 1
    for gi, b in enumerate(longs, 1):
        ids = []
        for g in b["groups"]:
            if isinstance(g, dict):
                parts = [{"label": "a", "chapters": g["a"], "marks": b["marks"]}, {"label": "b", "chapters": g["b"], "marks": b["marks"]}]
                secs.append({"id": f"Q{n}", "part": "subjective", "type": "long", "group": f"long{gi}", "parts": parts,
                             "marks_each": 2 * b["marks"], "rule": "parts (a) and (b)"})
                q_marks = 2 * b["marks"]
            else:
                secs.append({"id": f"Q{n}", "part": "subjective", "type": "long", "group": f"long{gi}",
                             "parts": [{"label": "a", "chapters": g, "marks": b["marks"]}], "marks_each": b["marks"], "rule": "one whole question"})
                q_marks = b["marks"]
            ids.append(f"Q{n}")
            n += 1
        groups[f"long{gi}"] = {"attempt": b["attempt"], "of": ids}
        marks += b["attempt"] * q_marks
    assert abs(marks - total) < 1e-9, (subject, cls, marks, total)
    return {"subject": subject, "label": label, "class": cls, "total": total, "time": {"objective_min": time[0], "subjective_min": time[1]},
            "source": source, "syllabus_note": note, "chapters": [{"no": n_, "name": t, "excluded": False} for n_, t in units],
            "sections": secs, "choice_groups": groups}


EN11_UNITS = [(1, "My Financial Career (Stephen Leacock)"), (2, "Singapore"), (3, "King John and the Abbot of Canterbury"),
              (4, "A Statement by Quaid-e-Azam"), (5, "An Essay by Ralph Waldo Emerson"),
              (6, "The Character of a Happy Life (Sir Henry Wotton)"), (7, "Ozymandias (P. B. Shelley)"),
              (8, "Lucy Gray (William Wordsworth)"), (9, "Don't Quit"), (10, "Good Timber (Douglas Malloch)"),
              (11, "Visit to a Small Planet (Gore Vidal)")]


def en11():
    # ZUEB Grade XI English (Compulsory) model paper 2026: 100 marks. A: 20 MCQs. B (40): any 6 of 10 short on
    # prose/poetry/play (4 each) + any 4 of 5 grammar items (4 each). C (40): comprehension, letter/report,
    # narrative/essay, covering letter with CV (10 each).
    T = list(range(1, 12))
    secs = [
        task("Q1a", "1. (a)", "objective", "mcq", "mcq", "Choose the correct answer (textbook).", 1, 10, 10, [("cmcq", T, 10)], "SECTION “A” (MCQs)"),
        task("Q1b", "(b)", "objective", "mcq", "mcq", "Choose the correct answer (vocabulary and grammar).", 1, 10, 10, [("meaning", [0], 5), ("grammar", [0], 5)]),
        task("Q2", "2.", "subjective", "short", "list", "Answer any SIX of the following questions in three to four sentences each.", 4, 10, 6, [("qa", T, 8), ("play", [11], 2)], "SECTION “B” (SHORT ANSWER QUESTIONS)"),
        task("Q3", "3.", "subjective", "short", "list", "Attempt any FOUR of the following grammar questions.", 4, 5, 4, [("fsent", [0], 2), ("narration", [0], 1), ("voice", [0], 1), ("punct", [0], 1)]),
        task("Q4", "4.", "subjective", "short", "passage", "Read the following passage carefully and answer the questions given at the end.", 10, 1, 1, [("passage", [0], 1)], "SECTION “C” (DESCRIPTIVE ANSWER QUESTIONS)"),
        task("Q5", "5.", "subjective", "short", "or", "Write a letter OR a report on ONE of the following:", 10, 2, 1, [("letter", [0], 1), ("report", [0], 1)]),
        task("Q6", "6.", "subjective", "short", "or", "Write a narrative OR an essay on ONE of the following:", 10, 2, 1, [("narrative", [0], 1), ("essay", [0], 1)]),
        task("Q7", "7.", "subjective", "short", "or", "Write a covering letter along with your CV in response to the following advertisement:", 10, 1, 1, [("cv", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 11, "total": 100, "time": {"objective_min": 20, "subjective_min": 160},
            "source": "ZUEB Grade XI English (Compulsory) model paper 2026 (HSSC-I): 100 marks = Section A 20 MCQs, Section B any 6 of 10 short (4 each) + any 4 of 5 grammar items (4 each), Section C comprehension + letter/report + narrative/essay + covering letter with CV (10 each)",
            "notes": "Unit 0 = grammar and composition. Prose, poetry and play from the ZUEB Grade XI English model paper 2026; English medium only.",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN11_UNITS], "sections": secs}


UR11_UNITS = [(1, "سرسید احمد خان (نثر)"), (2, "مولانا الطاف حسین حالی (نثر)"), (3, "مرزا غالب کے خطوط (نثر)"),
              (4, "علامہ اقبال (نظم)"), (5, "مرزا اسد اللہ خان غالب (غزل)"), (6, "میر تقی میر (غزل)"), (7, "مسدسِ حالی (نظم)")]


def ur11():
    # ZUEB HSSC compulsory shape (as English XI): 100 marks, prints in Urdu. A: 20 MCQs. B: 40 (ashaar, short, khulasa/markazi).
    # C: 40 (mazmoon, khat/darkhwast, tafheem, roodad/mukalma). Literature from well-known classical content; align to the book.
    prose, poems, ghazal = [1, 2, 3], [4, 7], [5, 6]
    T = list(range(1, 8))
    secs = [
        task("Q1", "۱۔", "objective", "mcq", "mcq", "درست جواب کا انتخاب کیجیے۔", 1, 20, 20,
             [("mcq_n", prose, 6), ("mcq_p", poems + ghazal, 4), ("gender", [0], 2), ("synonym", [0], 2), ("antonym", [0], 2), ("idiom", [0], 4)], "حصہ ”الف“"),
        task("Q2", "۲۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے دو اشعار کی تشریح کیجیے۔ شاعر کا نام بھی لکھیے۔", 5, 3, 2, [("sher_g", ghazal, 3)], "حصہ ”ب“"),
        task("Q3", "۳۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے چھ سوالات کے مختصر جواب تحریر کیجیے۔", 3, 9, 6, [("sq", T, 9)]),
        task("Q4", "۴۔", "subjective", "short", "or", "", 12, 2, 1, [("khulasa", prose, 1), ("markazi", poems, 1)]),
        task("Q5", "۵۔", "subjective", "short", "or", "درج ذیل میں سے کسی ایک عنوان پر مضمون لکھیے۔", 15, 3, 1, [("mazmoon", [0], 3)], "حصہ ”ج“"),
        task("Q6", "۶۔", "subjective", "short", "or", "", 10, 2, 1, [("khat", [0], 1), ("darkhwast", [0], 1)]),
        task("Q7", "۷۔", "subjective", "short", "passage", "درج ذیل عبارت کو غور سے پڑھیے اور آخر میں دیے گئے سوالات کے جواب لکھیے۔", 10, 1, 1, [("tafheem", [0], 1)]),
        task("Q8", "۸۔", "subjective", "short", "or", "", 5, 2, 1, [("roodad", [0], 1), ("mukalma", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 11, "total": 100, "print_lang": "ur", "time": {"objective_min": 20, "subjective_min": 160},
            "source": "ZUEB HSSC-I compulsory-subject scheme (100 marks: Section A 20 MCQs, B 40, C 40), same shape as English XI; the Sindh XI Urdu book lesson list could not be confirmed, so literature items use well-known classical content and must be aligned to the prescribed book",
            "notes": "Unit 0 = قواعد و انشا. Paper prints in Urdu (right to left). Literature items (prose/poetry/ghazal) are classical drafts to be aligned to the Sindh XI Urdu book.",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR11_UNITS], "sections": secs}


UR12_UNITS = [(1, "مولانا ابوالکلام آزاد (نثر)"), (2, "ڈپٹی نذیر احمد (نثر)"), (3, "علامہ اقبال کی نثر/خطبات (نثر)"),
              (4, "علامہ اقبال (نظم)"), (5, "مرزا اسد اللہ خان غالب (غزل)"), (6, "شیخ ابراہیم ذوق (غزل)"), (7, "خواجہ میر درد (غزل)")]


def ur12():
    # ZUEB HSSC-II compulsory shape (as English XII): 100 marks, prints in Urdu. Literature from well-known classical
    # content; align to the Sindh XII Urdu book.
    prose, poems, ghazal = [1, 2, 3], [4], [5, 6, 7]
    T = list(range(1, 8))
    secs = [
        task("Q1", "۱۔", "objective", "mcq", "mcq", "درست جواب کا انتخاب کیجیے۔", 1, 20, 20,
             [("mcq_n", prose, 6), ("mcq_p", poems + ghazal, 4), ("gender", [0], 2), ("synonym", [0], 2), ("antonym", [0], 2), ("idiom", [0], 4)], "حصہ ”الف“"),
        task("Q2", "۲۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے دو اشعار کی تشریح کیجیے۔ شاعر کا نام بھی لکھیے۔", 5, 3, 2, [("sher_g", ghazal, 3)], "حصہ ”ب“"),
        task("Q3", "۳۔", "subjective", "short", "list", "درج ذیل میں سے کوئی سے چھ سوالات کے مختصر جواب تحریر کیجیے۔", 3, 9, 6, [("sq", T, 9)]),
        task("Q4", "۴۔", "subjective", "short", "or", "", 12, 2, 1, [("khulasa", prose, 1), ("markazi", poems, 1)]),
        task("Q5", "۵۔", "subjective", "short", "or", "درج ذیل میں سے کسی ایک عنوان پر مضمون لکھیے۔", 15, 3, 1, [("mazmoon", [0], 3)], "حصہ ”ج“"),
        task("Q6", "۶۔", "subjective", "short", "or", "", 10, 2, 1, [("khat", [0], 1), ("darkhwast", [0], 1)]),
        task("Q7", "۷۔", "subjective", "short", "passage", "درج ذیل عبارت کو غور سے پڑھیے اور آخر میں دیے گئے سوالات کے جواب لکھیے۔", 10, 1, 1, [("tafheem", [0], 1)]),
        task("Q8", "۸۔", "subjective", "short", "or", "", 5, 2, 1, [("roodad", [0], 1), ("mukalma", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 12, "total": 100, "print_lang": "ur", "time": {"objective_min": 20, "subjective_min": 160},
            "source": "ZUEB HSSC-II compulsory-subject scheme (100 marks: Section A 20 MCQs, B 40, C 40), same shape as English XII; the Sindh XII Urdu book lesson list could not be confirmed, so literature items use well-known classical content and must be aligned to the prescribed book",
            "notes": "Unit 0 = قواعد و انشا. Paper prints in Urdu (right to left). Literature items are classical drafts to be aligned to the Sindh XII Urdu book.",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR12_UNITS], "sections": secs}


PS12_UNITS = [(1, "Ideology of Pakistan"), (2, "The Pakistan Movement"), (3, "Land and Geography of Pakistan"),
              (4, "Constitutional Development"), (5, "Economy of Pakistan"), (6, "Society and Culture of Pakistan"),
              (7, "Pakistan and the World")]


def ps12():
    # BIEK (Karachi intermediate board) Model Paper 2026, Pakistan Studies (Compulsory): Section A 10 MCQs; Section B
    # any 5 of 8 short x4 = 20; Section C any 2 of 3 detailed questions x10 = 20 (B + C = 40, 1 h 45 min). Printed in Urdu and English medium.
    mcq = {1: 2, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2}
    short = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2}
    return chapter_paper("pakstudies", "Pakistan Studies", 12, PS12_UNITS, 50, mcq, short, 8, 5, 4, [[1, 2], [3, 4, 5], [6, 7]], 2, 10,
                         "BIEK Karachi Model Paper 2026, Pakistan Studies (Compulsory): 50 marks = Section A 10 MCQs, Section B any 5 of 8 short (4 each), Section C any 2 of 3 detailed questions (10 each)")


# ---------- Class XI-XII: BIEK Karachi Model Paper 2026 (the Karachi intermediate board; other Sindh boards follow the same scheme)
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))


def _units(mod):
    m = __import__(mod)
    return sorted(m.UNITS.items())


def spread(chs, n):
    """n questions spread as evenly as possible over chapters chs (earlier chapters get the extra ones)."""
    base, extra = divmod(n, len(chs))
    return {c: base + (1 if i < extra else 0) for i, c in enumerate(chs)}


NEW_BOOK = "The new Sindh Textbook Board book is not online yet, so the chapters here are the topics the BIEK model paper asks; align them with the book when it is published."
BIEK_SRC = "BIEK Karachi Model Paper 2026 (https://www.biek.edu.pk/ModelPaper/2026/Model%20Paper%202026.pdf)"


def ph11():
    # BIEK 2026 Physics Paper I (new book): A 17 MCQ; B any 9 of 10 short x4 (36); C any 4 of 5 long x8 (32) = 85.
    U = _units("sd_ph11_biek"); chs = [n for n, _ in U]
    return biek_paper("physics", "Physics", 11, U, 85, spread(chs, 17), [dict(**{"from": spread(chs, 10)}, attempt=9, marks=4)],
                      [dict(groups=[[1, 2, 3], [4, 5], [6, 7, 8], [9, 10], [11, 12]], attempt=4, marks=8)],
                      BIEK_SRC + ", Physics Paper I: 17 MCQ + any 9 of 10 short (4 each) + any 4 of 5 long (8 each)",
                      NEW_BOOK + " Some short questions in the board paper give an internal choice (either/or); here each is one question.")


def ph12():
    # BIEK 2026 Physics Paper II: A 17 MCQ; B any 9 of 13 short x4 (36); C any 2 of 3 questions, each (a) 8 + (b) 8 (32) = 85.
    # Model paper pairs: AC generator | photoelectric effect; Carnot engine | mass spectrograph; e/m of electron | Bohr's model.
    U = _units("sd_ph12_biek"); chs = [n for n, _ in U]
    return biek_paper("physics", "Physics", 12, U, 85, spread(chs, 17), [dict(**{"from": spread(chs, 13)}, attempt=9, marks=4)],
                      [dict(groups=[dict(a=[3, 4], b=[7, 8]), dict(a=[1, 5], b=[2, 6]), dict(a=[2], b=[9, 10])], attempt=2, marks=8)],
                      BIEK_SRC + ", Physics Paper II: 17 MCQ + any 9 of 13 short (4 each) + any 2 of 3 long questions, each part (a) 8 + part (b) 8",
                      "Chapters as asked in the BIEK model paper (the Sindh Physics XII book).")


CH11_UNITS = [(1, "Stoichiometry"), (2, "Atomic Structure"), (3, "Theories of Covalent Bonding and Shapes of Molecules"),
              (4, "States of Matter I: Gases"), (5, "States of Matter II: Liquids"), (6, "States of Matter III: Solids"),
              (7, "Chemical Equilibrium"), (8, "Acids, Bases and Salts"), (9, "Chemical Kinetics"),
              (10, "Solutions and Colloids"), (11, "Thermochemistry"), (12, "Electrochemistry")]


def ch11():
    # BIEK 2026 Chemistry Paper I (current Sindh Chemistry XI book): A 17 MCQ; B any 9 of 10 short x4; C any 4 of 5 long x8 = 85.
    chs = [n for n, _ in CH11_UNITS]
    return biek_paper("chemistry", "Chemistry", 11, CH11_UNITS, 85, spread(chs, 17), [dict(**{"from": spread(chs, 10)}, attempt=9, marks=4)],
                      [dict(groups=[[1, 2, 3], [4, 5, 6], [7, 8], [9, 10], [11, 12]], attempt=4, marks=8)],
                      BIEK_SRC + ", Chemistry Paper I: 17 MCQ + any 9 of 10 short (4 each) + any 4 of 5 long (8 each)",
                      "Chapters of the Sindh Textbook Board Chemistry XI book, as asked in the BIEK model paper.")


CH12_UNITS = [(13, "Periodic Classification and Periodicity"), (14, "s-Block Elements"), (15, "p-Block Elements"),
              (16, "Transition Elements (d- and f-block)"), (17, "Fundamental Principles of Organic Chemistry"),
              (18, "Hydrocarbons"), (19, "Alkyl Halides"), (20, "Alcohols, Phenols and Ethers"),
              (21, "Aldehydes and Ketones"), (22, "Carboxylic Acids"), (23, "Macromolecules and Biochemistry"),
              (24, "Environmental and Industrial Chemistry")]


def ch12():
    # BIEK 2026 Chemistry Paper II: A 17 MCQ; B 7 inorganic (attempt 4) + 7 organic (attempt 5) short x4 (36);
    # C 3 inorganic + 3 organic long, attempt 2 + 2, x8 (32) = 85.
    inorg, org = [13, 14, 15, 16, 24], [17, 18, 19, 20, 21, 22, 23]
    return biek_paper("chemistry", "Chemistry", 12, CH12_UNITS, 85, spread(inorg + org, 17),
                      [dict(**{"from": spread(inorg, 7)}, attempt=4, marks=4, title="Inorganic Chemistry: answer any FOUR questions."),
                       dict(**{"from": spread(org, 7)}, attempt=5, marks=4, title="Organic Chemistry: answer any FIVE questions.")],
                      [dict(groups=[[13, 14], [15, 24], [16]], attempt=2, marks=8), dict(groups=[[17, 18], [19, 20, 21], [22, 23]], attempt=2, marks=8)],
                      BIEK_SRC + ", Chemistry Paper II: 17 MCQ + inorganic any 4 of 7 and organic any 5 of 7 short (4 each) + inorganic 2 of 3 and organic 2 of 3 long (8 each)",
                      "Chapters of the Sindh Textbook Board Chemistry XII book, as asked in the BIEK model paper.")


def m11():
    # BIEK 2026 Mathematics Paper I (new book): A 20 MCQ; B all 10 short x4 (each with an internal choice); C all of Q3-Q7 x8,
    # with OR in every question except Q4 = 100.
    U = _units("sd_m11_biek"); chs = [n for n, _ in U]
    return biek_paper("mathematics", "Mathematics", 11, U, 100, spread(chs, 20),
                      [dict(**{"from": {1: 1, 2: 1, 3: 1, 4: 1, 6: 1, 7: 1, 8: 1, 10: 1, 12: 1, 14: 1}}, attempt=10, marks=4)],
                      [dict(groups=[[1, 2], [3]], attempt=1, marks=8), dict(groups=[[4, 5, 6]], attempt=1, marks=8),
                       dict(groups=[[7], [8, 9]], attempt=1, marks=8), dict(groups=[[10, 11], [12]], attempt=1, marks=8),
                       dict(groups=[[13], [14]], attempt=1, marks=8)],
                      BIEK_SRC + ", Mathematics Paper I: 20 MCQ + all 10 short (4 each) + all five long questions Q3-Q7 (8 each), OR in every one except Q4",
                      NEW_BOOK + " In the board paper each short question also gives an internal choice (either/or); here each is one question.",
                      time=(25, 155))


def m12():
    # BIEK 2026 Mathematics Paper II: A 20 MCQ (Maple included); B any 10 of 14 short x4; C any 5 of 7 long x8 = 100.
    U = _units("sd_m12_biek"); chs = [n for n, _ in U]
    return biek_paper("mathematics", "Mathematics", 12, U, 100, spread(chs, 20), [dict(**{"from": spread(chs, 14)}, attempt=10, marks=4)],
                      [dict(groups=[[2], [3], [4, 5], [6], [7], [8, 9], [10, 11, 12]], attempt=5, marks=8)],
                      BIEK_SRC + ", Mathematics Paper II: 20 MCQ + any 10 of 14 short (4 each) + any 5 of 7 long (8 each)",
                      "Chapters as asked in the BIEK model paper (Sindh Mathematics XII book, including Maple in the MCQs).",
                      time=(25, 155))


def bio11():
    # BIEK 2026: separate Botany I and Zoology I papers, printed here as one Biology paper (85).
    # Botany I: 18 MCQ x0.5; B all 9 short x2; C any 2 of 3 long x9 (45). Zoology I: 16 MCQ x0.5; B 5 give-reasons + 4 other,
    # attempt 4 + 4, x2; C any 2 of 3 long x8 (40).
    U = _units("sd_bio11_biek"); bot, zoo = list(range(1, 9)), list(range(9, 16))
    return biek_paper("biology", "Biology", 11, U, 85, {**spread(bot, 18), **spread(zoo, 16)},
                      [dict(**{"from": {**spread(bot, 9)}}, attempt=9, marks=2, kind="general", title="Botany: answer ALL the following questions."),
                       dict(**{"from": spread(zoo, 5)}, attempt=4, marks=2, kind="reasoning", title="Zoology: give reasons (any FOUR)."),
                       dict(**{"from": spread(zoo[::-1], 4)}, attempt=4, marks=2, kind="general", title="Zoology: answer any FOUR questions.")],
                      [dict(groups=[[1, 2], [3, 4, 5], [6, 7, 8]], attempt=2, marks=9), dict(groups=[[9, 10], [11, 12], [13, 14, 15]], attempt=2, marks=8)],
                      BIEK_SRC + ", Botany Paper I (18 MCQ x 0.5 + all 9 short x 2 + 2 of 3 long x 9) and Zoology Paper I (16 MCQ x 0.5 + 4 of 5 reasons and 4 of 4 short x 2 + 2 of 3 long x 8)",
                      NEW_BOOK + " Chapters 1-8 are Botany and 9-15 Zoology; the board sets them as two papers.",
                      mcq_marks=0.5)


def bio12():
    # BIEK 2026: Botany II: 16 MCQ x0.5; B any 8 of 14 short x2; C any 2 of 3 long x8 (40). Zoology II: 18 MCQ x0.5;
    # B 8 give-reasons + 7 other, attempt 5 + 4, x2; C any 2 of 3 long x9 (45). Biology II = 85.
    U = _units("sd_bio12_biek"); bot, zoo = list(range(1, 9)), list(range(9, 16))
    return biek_paper("biology", "Biology", 12, U, 85, {**spread(bot, 16), **spread(zoo, 18)},
                      [dict(**{"from": spread(bot, 14)}, attempt=8, marks=2, kind="general", title="Botany: answer any EIGHT questions."),
                       dict(**{"from": spread(zoo, 8)}, attempt=5, marks=2, kind="reasoning", title="Zoology: give reasons (any FIVE)."),
                       dict(**{"from": spread(zoo[::-1], 7)}, attempt=4, marks=2, kind="general", title="Zoology: answer any FOUR questions.")],
                      [dict(groups=[[1], [2, 3], [4, 5, 6, 7, 8]], attempt=2, marks=8), dict(groups=[[9, 10], [11, 12], [13, 14, 15]], attempt=2, marks=9)],
                      BIEK_SRC + ", Botany Paper II (16 MCQ x 0.5 + 8 of 14 short x 2 + 2 of 3 long x 8) and Zoology Paper II (18 MCQ x 0.5 + 5 of 8 reasons and 4 of 7 short x 2 + 2 of 3 long x 9)",
                      "Chapters as asked in the BIEK model paper; chapters 1-8 are Botany and 9-15 Zoology, set by the board as two papers.",
                      mcq_marks=0.5)


def cs11():
    # BIEK 2026 Computer Science Paper I (the current Computer Science XI book): A 15 MCQ; B all 10 short x3 (each either/or);
    # C all 3 long x10, each with OR = 75 (theory; the practical is separate).
    U = _units("sd_cs11_biek"); chs = [n for n, _ in U]
    return biek_paper("computer", "Computer Science", 11, U, 75, spread(chs, 15), [dict(**{"from": spread(chs, 10)}, attempt=10, marks=3)],
                      [dict(groups=[[5], [3]], attempt=1, marks=10), dict(groups=[[6], [4]], attempt=1, marks=10), dict(groups=[[7], [1, 2, 8]], attempt=1, marks=10)],
                      BIEK_SRC + ", Computer Science Paper I: 15 MCQ + all 10 short (3 each) + all 3 long, each with OR (10 each); practical separate",
                      "The BIEK model paper still follows the current Sindh Computer Science XI book. In the board paper each short question gives an internal choice (either/or); here each is one question.",
                      time=(20, 160))


def cs12():
    # BIEK 2026 Computer Science Paper II, option: programming in C (with DBMS / MS-Access): A 15 MCQ; B any 10 of 15 short x3;
    # C any 3 of 5 long x10 = 75.
    U = _units("sd_cs12_biek"); chs = [n for n, _ in U]
    return biek_paper("computer", "Computer Science", 12, U, 75, spread(chs, 15), [dict(**{"from": spread(chs, 15)}, attempt=10, marks=3)],
                      [dict(groups=[[6, 7], [3, 4], [5, 8], [1], [2]], attempt=3, marks=10)],
                      BIEK_SRC + ", Computer Science Paper II (programming in C option): 15 MCQ + any 10 of 15 short (3 each) + any 3 of 5 long (10 each); practical separate",
                      "Programming in C option (DBMS, MS-Access and C), as in the BIEK model paper. The Visual Basic option is not covered here.")


def is11():
    # BIEK 2026 Islamic Education (new book): A 10 MCQ; B Q2(a) any 4 of 8 ayat x2, Q2(b) any 2 of 4 ahadith x2, Q3 any 4 of 8
    # short x2; C any 2 of 3 long x10 = 50.
    U = _units("sd_isl11_biek"); chs = [n for n, _ in U]
    return biek_paper("islamiat", "Islamiat", 11, U, 50, spread(chs, 10),
                      [dict(**{"from": {1: 8}}, attempt=4, marks=2, kind="ayat", title="Translate any FOUR of the following ayat."),
                       dict(**{"from": {2: 4}}, attempt=2, marks=2, kind="hadith", title="Translate and explain any TWO of the following ahadith."),
                       dict(**{"from": spread(chs, 8)}, attempt=4, marks=2, kind="general", title="Answer any FOUR of the following questions.")],
                      [dict(groups=[[3, 4], [5], [6, 7]], attempt=2, marks=10)],
                      BIEK_SRC + ", Islamic Education: 10 MCQ + any 4 of 8 ayat and any 2 of 4 ahadith (2 each) + any 4 of 8 short (2 each) + any 2 of 3 long (10 each)",
                      NEW_BOOK)


EN12_UNITS = [(1, "I Have a Dream (Martin Luther King Jr.)"), (2, "Icarus and Daedalus"), (3, "How Much Land Does a Man Need? (Leo Tolstoy)"),
              (4, "Funeral Blues (W. H. Auden)"), (5, "Iqbal: The Age of Infancy"), (6, "If (Rudyard Kipling)"), (7, "Great Expectations (Charles Dickens)")]


def en12():
    # BIEK 2026 English Paper II (new book): A 20 MCQ; B-I any 6 of 10 textbook short x4 + B-II any 4 of 5 grammar x4;
    # C x10: personal statement OR email, essay (one of four), translation into Urdu/Sindhi, comprehension OR précis = 100.
    T = list(range(1, 8))
    secs = [
        task("Q1a", "1. (a)", "objective", "mcq", "mcq", "Choose the correct answer (textbook).", 1, 10, 10, [("cmcq", T, 10)], "SECTION “A” (MCQs)"),
        task("Q1b", "(b)", "objective", "mcq", "mcq", "Choose the correct answer (vocabulary and grammar).", 1, 10, 10, [("meaning", [0], 5), ("grammar", [0], 5)]),
        task("Q2", "2.", "subjective", "short", "list", "Answer any SIX of the following questions in three to four sentences each.", 4, 10, 6, [("qa", T, 10)], "SECTION “B” (SHORT ANSWER QUESTIONS)"),
        task("Q3", "3.", "subjective", "short", "list", "Attempt any FOUR of the following grammar questions.", 4, 5, 4, [("fsent", [0], 2), ("narration", [0], 1), ("voice", [0], 1), ("punct", [0], 1)]),
        task("Q4", "4.", "subjective", "short", "or", "Write a personal statement OR an email on ONE of the following:", 10, 2, 1, [("pstatement", [0], 1), ("femail", [0], 1)], "SECTION “C” (DESCRIPTIVE ANSWER QUESTIONS)"),
        task("Q5", "5.", "subjective", "short", "or", "Write an essay on ONE of the following topics:", 10, 4, 1, [("essay", [0], 4)]),
        task("Q6", "6.", "subjective", "short", "list", "Translate the following paragraph into Urdu or Sindhi.", 10, 1, 1, [("para", [0], 1)]),
        task("Q7", "7.", "subjective", "short", "or", "Read the passage and answer the questions OR write a précis of the passage:", 10, 2, 1, [("passage", [0], 1), ("precis", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 12, "total": 100, "time": {"objective_min": 20, "subjective_min": 160},
            "source": BIEK_SRC + ", English Paper II: 20 MCQ + any 6 of 10 textbook short and any 4 of 5 grammar (4 each) + personal statement/email, essay, translation and comprehension/précis (10 each)",
            "syllabus_note": NEW_BOOK,
            "notes": "Unit 0 = grammar and composition. Texts from the new English XII book named in the BIEK model paper; English medium only.",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN12_UNITS], "sections": secs}



out = {"board": "sindh", "exam": "annual 2027", "generated": "scripts/build_patterns_sindh.py", "patterns": [ph9(), ch9(), bio9(), m9(), cs9(), en9(), ur9(), is9(), ph10(), ch10(), bio10(), m10(), cs10(), ps10(), en10(), ur10(), ph11(), ch11(), m11(), bio11(), cs11(), en11(), is11(), ur11(), ph12(), ch12(), bio12(), m12(), cs12(), en12(), ur12(), ps12()]}
path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-sindh.json")
json.dump(out, open(path, "w"), indent=1, ensure_ascii=False)
print("ok", os.path.abspath(path))
