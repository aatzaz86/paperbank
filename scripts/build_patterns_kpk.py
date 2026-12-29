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


EN9_UNITS = [
    (0, "Grammar and Composition"),
    (1, "Prophet Muhammad (PBUH) the Model of Tolerance"),
    (2, "Iqbal's Message to Youth"),
    (3, "Quaid \u2013 A Great Leader"),
    (4, "The Daffodils (poem)"),
    (5, "The Madina Charter"),
    (6, "Nasiruddin"),
    (7, "The Two Bargains"),
]


def en9():
    """KP boards SSC English 9 (75 marks), textbook-based (KPTBB English Grade 9).
    A: 15 MCQs x1. B (36): any 6 of 8 lesson/grammar short Qs x3 = 18, paraphrase a stanza (5),
    poem stanza with 4 questions (8), unseen comprehension passage of 5 questions (5).
    C (24): translate English->Urdu (6), application or letter (6), story from an outline (6),
    translate Urdu->English (6). Pattern from KP boards' English 9 model paper (BISE); prints English only."""
    def sec(id, label, pick, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": pick}
        if head: d["head"] = head
        return d
    lessons = [1, 2, 3, 4, 5, 6, 7]
    poems = [4]
    secs = [
        sec("Q1a", "1. (a)", [{"kind": "grammar", "units": [0], "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct option according to grammar.", "SECTION \u2013 A", "objective", "mcq"),
        sec("Q1b", "(b)", [{"kind": "meaning", "units": lessons, "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct meaning of the word.", None, "objective", "mcq"),
        sec("Q1c", "(c)", [{"kind": "verb", "units": [0], "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct form of the verb.", None, "objective", "mcq"),
        sec("Q2", "2.", [{"kind": "qa", "units": lessons, "n": 8}], 3, 8, 6, "list",
            "Answer any SIX of the following questions. Each question carries 3 marks.", "SECTION \u2013 B"),
        sec("Q3", "3.", [{"kind": "stanza", "units": poems, "n": 2}], 5, 2, 1, "or",
            "Paraphrase any ONE of the following stanzas."),
        sec("Q4", "4.", [{"kind": "poemq", "units": poems, "n": 2}], 8, 2, 1, "or",
            "Read ONE of the following stanzas and answer the questions given at the end (2 marks each)."),
        sec("Q5", "5.", [{"kind": "passage", "units": [0], "n": 1}], 5, 1, 1, "passage",
            "Read the following passage carefully and answer the questions given at the end (1 mark each)."),
        sec("Q6", "6.", [{"kind": "trans_eu", "units": [0], "n": 6}], 1, 6, 6, "list",
            "Translate the following sentences into Urdu.", "SECTION \u2013 C"),
        sec("Q7", "7.", [{"kind": "letter", "units": [0], "n": 3}], 6, 3, 1, "or",
            "Write ONE of the following: an application, a letter or an invitation."),
        sec("Q8", "8.", [{"kind": "story", "units": [0], "n": 1}, {"kind": "dialogue", "units": [0], "n": 1}], 6, 2, 1, "or",
            "Write ONE of the following: a story from the outline (with its moral) OR a dialogue."),
        sec("Q9", "9.", [{"kind": "urdu", "units": [0], "n": 6}], 1, 6, 6, "list",
            "Translate the following sentences into English."),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75, "marks do not add up"
    return {"subject": "english", "label": "English", "class": 9, "total": 75, "print_lang": "en",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "KP boards SSC English Grade 9 model paper (BISE Peshawar/Malakand); KPTBB A Textbook of English Grade 9",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN9_UNITS], "sections": secs,
            "notes": "Total 75 marks. Section A: 15 MCQs (grammar, word meaning, synonyms), 20 minutes. Section B (36): any six of eight short questions on the lessons and grammar (18), paraphrase of a stanza (5), a poem stanza with four questions (8), an unseen comprehension passage of five questions (5). Section C (24): translation of English sentences into Urdu (6), an application or letter (6), a story from an outline with its moral (6), translation of Urdu sentences into English (6). 2 hours 40 minutes. Textbook-based; the comprehension passage is unseen. The paper is set in English medium only."}


UR9_UNITS = [
    (0, "اردو قواعد و انشا"),
    (1, "اخلاقِ نبویؐ"), (2, "اسلام میں گدا گری کی مذمت"), (3, "قومی اتفاق"),
    (4, "انسان کسی حال میں خوش نہیں رہتا"), (5, "نصوح کا خواب"), (6, "حج اکبر"),
    (7, "دستک"), (8, "غلام"), (9, "آرام و سکون"), (10, "نیلی جھیل"), (11, "سفارش طلب"),
    (12, "حمد"), (13, "نعت"), (14, "برسات کی بہاریں"), (15, "طلوعِ اسلام"),
    (16, "غزل: میر تقی میر"), (17, "غزل: حیدر علی آتش"), (18, "غزل: مرزا غالب"), (19, "غزل: بہادر شاہ ظفر"),
]


def ur9():
    """KP boards SSC Urdu 9 (75 marks), textbook-based (KPTBB Urdu Grade 9), prints in Urdu.
    Pattern from the KP boards' Urdu 9 Table of Specification (BISE Malakand): MCQs 15x1 = 15;
    CRQs 36 (نثر کے مختصر سوالات 8x2=16، خلاصہ/مرکزی خیال 2x5=10، الفاظ 5x2=10);
    ERQs 24 (فہمِ عبارت 6، نظم 6، غزل 6، تخلیقی تحریر 6). Units: 0 قواعد و انشا; 1-11 نثر; 12-15 نظم; 16-19 غزل."""
    prose = list(range(1, 12))
    poems = [12, 13, 14, 15]
    ghazals = [16, 17, 18, 19]

    def sec(id, label, pick, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": pick}
        if head:
            d["head"] = head
        return d

    secs = [
        sec("Q1", "1.", [
            {"kind": "mcq_n", "units": prose, "n": 6}, {"kind": "mcq_p", "units": poems, "n": 2},
            {"kind": "mcq_g", "units": ghazals, "n": 2}, {"kind": "synonym", "units": [0], "n": 2},
            {"kind": "antonym", "units": [0], "n": 2}, {"kind": "idiom", "units": [0], "n": 1},
        ], 1, 15, 15, "mcq", "درست جواب کا انتخاب کیجیے۔", "حصہ معروضی", "objective", "mcq"),
        sec("Q2", "2.", [{"kind": "sq", "units": prose, "n": 12}], 2, 12, 8, "list",
            "درج ذیل میں سے کسی آٹھ سوالوں کے مختصر جواب تحریر کیجیے۔", "حصہ انشائی"),
        sec("Q3", "3.", [{"kind": "khulasa", "units": prose, "n": 2}], 5, 2, 1, "or",
            "درج ذیل میں سے کسی ایک سبق کا خلاصہ تحریر کیجیے۔"),
        sec("Q4", "4.", [{"kind": "markazi", "units": poems, "n": 2}], 5, 2, 1, "or",
            "درج ذیل میں سے کسی ایک نظم کا مرکزی خیال تحریر کیجیے۔"),
        sec("Q5", "5.", [{"kind": "word", "units": [0], "n": 8}], 2, 8, 5, "list",
            "درج ذیل میں سے کسی پانچ الفاظ کو اپنے جملوں میں استعمال کیجیے۔"),
        sec("Q6", "6.", [{"kind": "tafheem", "units": [0], "n": 1}], 6, 1, 1, "passage",
            "درج ذیل عبارت کو غور سے پڑھ کر آخر میں دیے گئے سوالوں کے جواب تحریر کیجیے۔"),
        sec("Q7", "7.", [{"kind": "sher", "units": poems, "n": 2}], 6, 2, 1, "or",
            "درج ذیل میں سے کسی ایک نظم کے اشعار کی تشریح کیجیے۔"),
        sec("Q8", "8.", [{"kind": "sher_g", "units": ghazals, "n": 2}], 6, 2, 1, "or",
            "درج ذیل میں سے کسی ایک غزل کے اشعار کی تشریح کیجیے۔"),
        sec("Q9", "9.", [
            {"kind": "roodad", "units": [0], "n": 1}, {"kind": "aapbeeti", "units": [0], "n": 1},
            {"kind": "mukalma", "units": [0], "n": 1}, {"kind": "khat", "units": [0], "n": 1},
        ], 6, 4, 1, "or", "درج ذیل میں سے کسی ایک پر لکھیے (روداد / آپ بیتی / مکالمہ / خط)۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75, sum(x["marks_each"] * x["attempt"] for x in secs)
    return {"subject": "urdu", "label": "Urdu", "class": 9, "total": 75, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "KP boards SSC Urdu Grade 9 Table of Specification (BISE Malakand/Peshawar); KPTBB اردو جماعت نہم",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR9_UNITS], "sections": secs,
            "notes": "کل 75 نمبر۔ حصہ معروضی: 15 معروضی سوالات (نثر، نظم، غزل، مترادف، متضاد، محاورہ)۔ حصہ انشائی (36): کسی آٹھ مختصر سوالات (16)، کسی ایک سبق کا خلاصہ (5)، کسی ایک نظم کا مرکزی خیال (5)، کسی پانچ الفاظ کا استعمال (10)۔ حصہ انشائی (24): فہمِ عبارت (6)، نظم کے اشعار کی تشریح (6)، غزل کے اشعار کی تشریح (6)، تخلیقی تحریر: روداد/آپ بیتی/مکالمہ/خط (6)۔ نصاب: KPTBB اردو جماعت نہم۔"}


MQ9_UNITS = [
    (1, "قصہ حضرت زکریا علیہ السلام"), (2, "قصہ حضرت مریم علیہا السلام"), (3, "قصہ حضرت عیسیٰ علیہ السلام"),
    (4, "سورۃ مریم"), (5, "سورۃ طٰہٰ"), (6, "سورۃ الانبیاء"), (7, "سورۃ الحج"), (8, "سورۃ الفرقان"),
    (9, "قصہ حضرت لوط علیہ السلام"), (10, "سورۃ الشعراء"), (11, "قصہ حضرت سلیمان علیہ السلام"),
    (12, "سورۃ النمل"), (13, "سورۃ القصص"), (14, "سورۃ العنکبوت"), (15, "سورۃ الروم"), (16, "سورۃ لقمان"),
    (17, "سورۃ السجدہ"), (18, "سورۃ سبا"), (19, "سورۃ فاطر"), (20, "سورۃ یٰسٓ"), (21, "سورۃ صٓ"), (22, "سورۃ الاحقاف"),
]


def mq9():
    """KP boards SSC مطالعہ قرآن حکیم (Mutalea-e-Quran) Grade 9, 50 marks, prints in Urdu.
    The KPTBB Class 9 book (حصہ چہارم) has 22 lessons: five prophet stories (قصے) and 17 surahs
    (Maryam to Al-Ahqاف). 50-mark paper (owner-confirmed total): Section A 10 MCQs x1 = 10;
    Section B کسی چھ مختصر سوالات (2) = 12، کسی چھ قرآنی الفاظ کے معانی (1) = 6، کسی تین آیات کا ترجمہ (2) = 6؛
    Section C کسی دو تفصیلی سوالات (8) = 16. Word meanings and ayat come from the 17 surahs; MCQ, short and
    detailed questions cover both the قصے and the surahs. The exact KP Table of Specification for this
    subject is published only as an image we could not retrieve, so the section split follows the common
    50-mark Quran-study scheme and may be adjusted if the official ToS differs."""
    all_ = [n for n, _ in MQ9_UNITS]
    surahs = [4, 5, 6, 7, 8, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]

    def sec(id, label, pick, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": pick}
        if head:
            d["head"] = head
        return d

    secs = [
        sec("A", "1.", [{"kind": "tmcq", "units": all_, "n": 10}], 1, 10, 10, "mcq",
            "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ معروضی", "objective", "mcq"),
        sec("Q2", "2.", [{"kind": "tsq", "units": all_, "n": 9}], 2, 9, 6, "list",
            "درج ذیل میں سے کسی چھ سوالوں کے مختصر جواب تحریر کیجیے۔", "حصہ انشائی"),
        sec("Q3", "3.", [{"kind": "tlafz", "units": surahs, "n": 8}], 1, 8, 6, "list",
            "درج ذیل میں سے کسی چھ قرآنی الفاظ کے معانی لکھیے۔"),
        sec("Q4", "4.", [{"kind": "tayat", "units": surahs, "n": 5}], 2, 5, 3, "list",
            "درج ذیل میں سے کسی تین آیات کا ترجمہ کیجیے۔"),
        sec("Q5", "5.", [{"kind": "terq", "units": all_, "n": 4}], 8, 4, 2, "or",
            "درج ذیل میں سے کسی دو سوالوں کے تفصیلی جواب تحریر کیجیے۔", "حصہ تفصیلی"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50, sum(x["marks_each"] * x["attempt"] for x in secs)
    return {"subject": "mutalea-quran", "label": "مطالعہ قرآن حکیم", "class": 9, "total": 50, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "KPTBB مطالعہ قرآن حکیم (حصہ چہارم)، جماعت نہم؛ KP boards SSC assessment (50 marks)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in MQ9_UNITS], "sections": secs,
            "notes": "کل 50 نمبر۔ حصہ معروضی: 10 معروضی سوالات۔ حصہ انشائی: کسی چھ مختصر سوالات (12)، کسی چھ قرآنی الفاظ کے معانی (6)، کسی تین آیات کا ترجمہ (6)۔ حصہ تفصیلی: کسی دو تفصیلی سوالات (16)۔ کتاب میں پانچ انبیائے کرامؑ کے قصے اور 17 سورتیں (سورۃ مریم تا سورۃ الاحقاف) شامل ہیں۔ قرآنی الفاظ اور آیات کا ترجمہ سورتوں سے آتا ہے۔ نصاب: KPTBB مطالعہ قرآن حکیم جماعت نہم۔ اس مضمون کی تفصیلی تقسیمِ نمبرات صرف تصویری شکل میں دستیاب ہے، اس لیے یہ خاکہ عام 50 نمبر کے خاکے پر مبنی ہے۔"}


PH10_UNITS = [(10, "Simple Harmonic Motion and Waves"), (11, "Sound"), (12, "Geometrical Optics"), (13, "Electrostatics"),
              (14, "Current Electricity"), (15, "Electromagnetism"), (16, "Introductory Electronics"),
              (17, "Information and Communication Technology"), (18, "Radioactivity")]


def ph10():
    # KP SSC Physics 10: 65 marks. A: 12 MCQs. B: any 8 of 11 RRQs x4 = 32. C: any 3 of 4 ERQs x7 = 21.
    mcq = {10: 1, 11: 2, 12: 2, 13: 1, 14: 2, 15: 1, 16: 1, 17: 1, 18: 1}
    short = {10: 1, 11: 1, 12: 2, 13: 1, 14: 2, 15: 1, 16: 1, 17: 1, 18: 1}
    return chapter_paper("physics", "Physics", 10, PH10_UNITS, 65, mcq, short, 11, 8, 4,
                         [[12], [13], [14], [15]], 3, 7,
                         "KP boards SSC Physics Grade-10 Table of Specification and model paper (BISE Abbottabad/Malakand); KPTBB Physics 10 (National Curriculum 2006)")


CH10_UNITS = [(9, "Chemical Equilibrium"), (10, "Acids, Bases and Salts"), (11, "Organic Chemistry"), (12, "Hydrocarbons"),
              (13, "Biochemistry"), (14, "Environmental Chemistry I (The Atmosphere)"), (15, "Environmental Chemistry II (Water)"),
              (16, "Chemical Industries")]


def ch10():
    # KP SSC Chemistry 10: 65 marks. A: 12 MCQs. B: any 8 of 11 RRQs x4 = 32. C: any 3 of 4 ERQs x7 = 21.
    mcq = {9: 2, 10: 2, 11: 1, 12: 2, 13: 1, 14: 2, 15: 1, 16: 1}
    short = {9: 2, 10: 2, 11: 1, 12: 1, 13: 1, 14: 1, 15: 1, 16: 2}
    return chapter_paper("chemistry", "Chemistry", 10, CH10_UNITS, 65, mcq, short, 11, 8, 4,
                         [[9], [10], [12], [16]], 3, 7,
                         "KP boards SSC Chemistry Grade-10 Table of Specification and model paper (BISE Malakand); KPTBB Chemistry 10 (National Curriculum 2006)")


BIO10_UNITS = [(10, "Gaseous Exchange"), (11, "Homeostasis"), (12, "Coordination and Control"), (13, "Support and Movement"),
               (14, "Reproduction"), (15, "Inheritance"), (16, "Man and His Environment"), (17, "Biotechnology"), (18, "Pharmacology")]


def bio10():
    # KP SSC Biology 10: 65 marks. A: 12 MCQs. B: any 8 of 11 RRQs x4 = 32. C: any 3 of 4 ERQs x7 = 21.
    mcq = {10: 2, 11: 1, 12: 2, 13: 1, 14: 1, 15: 2, 16: 1, 17: 1, 18: 1}
    short = {10: 2, 11: 1, 12: 1, 13: 1, 14: 1, 15: 2, 16: 1, 17: 1, 18: 1}
    return chapter_paper("biology", "Biology", 10, BIO10_UNITS, 65, mcq, short, 11, 8, 4,
                         [[10], [12], [14], [15]], 3, 7,
                         "KP boards SSC Biology Grade-10 Table of Specification and model paper (BISE Malakand); KPTBB Biology 10 (National Curriculum 2006)")


EN10_UNITS = [
    (0, "Grammar and Composition"),
    (1, "Simplicity and Humility of Hazrat Muhammad (PBUH)"),
    (2, "The Champions"),
    (3, "Dreams"),
    (4, "Population Growth and its Impact on Environment"),
    (5, "The Great Masjid of Cordoba and Iqbal"),
    (6, "In Spite of War"),
    (7, "The Aged Mother"),
    (8, "Women's Role in the Pakistan Movement"),
    (9, "Poetry (selected poems)"),
]


def en10():
    """KP boards SSC English 10 (75 marks), textbook-based (KPTBB English Grade 10, National Curriculum 2006).
    Section C follows the KPTBB Grade-10 Grammar & Composition syllabus: Forms of Verbs, Essay/Paragraph writing,
    translation of an Urdu paragraph into English, Pair of Words, and Parts of Speech including Direct and Indirect
    Speech. Lessons are units 1-8; the poetry section (unit 9) uses a public-domain poem. Prints English only."""
    def sec(id, label, pick, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": pick}
        if head:
            d["head"] = head
        return d
    lessons = [1, 2, 3, 4, 5, 6, 7, 8]
    poems = [9]
    secs = [
        sec("Q1a", "1. (a)", [{"kind": "grammar", "units": [0], "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct option (parts of speech / grammar).", "SECTION \u2013 A", "objective", "mcq"),
        sec("Q1b", "(b)", [{"kind": "meaning", "units": lessons, "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct meaning of the word.", None, "objective", "mcq"),
        sec("Q1c", "(c)", [{"kind": "verb", "units": [0], "n": 5}], 1, 5, 5, "mcq",
            "Choose the correct form of the verb.", None, "objective", "mcq"),
        sec("Q2", "2.", [{"kind": "qa", "units": lessons, "n": 8}], 3, 8, 6, "list",
            "Answer any SIX of the following questions. Each question carries 3 marks.", "SECTION \u2013 B"),
        sec("Q3", "3.", [{"kind": "stanza", "units": poems, "n": 2}], 5, 2, 1, "or",
            "Paraphrase any ONE of the following stanzas."),
        sec("Q4", "4.", [{"kind": "poemq", "units": poems, "n": 2}], 8, 2, 1, "or",
            "Read ONE of the following stanzas and answer the questions given at the end (2 marks each)."),
        sec("Q5", "5.", [{"kind": "passage", "units": [0], "n": 1}], 5, 1, 1, "passage",
            "Read the following passage carefully and answer the questions given at the end (1 mark each)."),
        sec("Q6", "6.", [{"kind": "essay", "units": [0], "n": 1}, {"kind": "paragraph", "units": [0], "n": 1}], 8, 2, 1, "or",
            "Write an essay OR a paragraph on ONE of the following.", "SECTION \u2013 C"),
        sec("Q7", "7.", [{"kind": "urdu_para", "units": [0], "n": 2}], 6, 2, 1, "or",
            "Translate ONE of the following Urdu paragraphs into English."),
        sec("Q8", "8.", [{"kind": "narration", "units": [0], "n": 5}], 1, 5, 5, "list",
            "Change the following sentences from direct into indirect speech (or as directed)."),
        sec("Q9", "9.", [{"kind": "pair", "units": [0], "n": 8}], 1, 8, 5, "list",
            "Use any FIVE of the following pairs of words in sentences of your own."),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75, "marks do not add up"
    return {"subject": "english", "label": "English", "class": 10, "total": 75, "print_lang": "en",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "KP boards SSC English Grade 10; KPTBB English Grammar and Composition 9-10 (Grade-10 syllabus) and A Textbook of English Grade 10 (National Curriculum 2006)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN10_UNITS], "sections": secs,
            "notes": "Total 75 marks. Section A: 15 MCQs (parts of speech/grammar, word meaning, forms of verb), 20 minutes. Section B (36): any six of eight short questions on the lessons (18), paraphrase of a stanza (5), a poem stanza with four questions (8), an unseen comprehension passage of five questions (5). Section C (24), following the Grade-10 Grammar & Composition syllabus: an essay OR a paragraph (8), translation of an Urdu paragraph into English (6), direct and indirect speech \u2013 any five sentences (5), and pair of words \u2013 any five pairs used in sentences (5). 2 hours 40 minutes. The comprehension passage and poetry section use unseen/public-domain texts; the paper is set in English medium only."}


PS9_UNITS = [(1, "Ideological Basis of Pakistan"), (2, "Creation of Pakistan"), (3, "Land of Pakistan"), (4, "History of Pakistan")]


def ps9():
    # KP SSC Pakistan Studies 9: 50 marks. A: 10 MCQs. B: any 6 of 9 RRQs x4 = 24. C: any 2 of 4 ERQs x8 = 16.
    mcq = {1: 3, 2: 3, 3: 2, 4: 2}
    short = {1: 3, 2: 2, 3: 2, 4: 2}
    return chapter_paper("pakstudies", "Pakistan Studies", 9, PS9_UNITS, 50, mcq, short, 9, 6, 4,
                         [[1], [2], [3], [4]], 2, 8,
                         "KP boards SSC Pakistan Studies Grade-9 (BISE Peshawar/Malakand); KPTBB Pakistan Studies 9 (National Curriculum 2006)")


PS10_UNITS = [(1, "History of Pakistan"), (2, "Pakistan and the Outside World"), (3, "Economic Development"),
              (4, "Population, Society and Culture of Pakistan")]


def ps10():
    # KP SSC Pakistan Studies 10: 50 marks. A: 10 MCQs. B: any 6 of 9 RRQs x4 = 24. C: any 2 of 4 ERQs x8 = 16.
    mcq = {1: 3, 2: 3, 3: 2, 4: 2}
    short = {1: 3, 2: 2, 3: 2, 4: 2}
    return chapter_paper("pakstudies", "Pakistan Studies", 10, PS10_UNITS, 50, mcq, short, 9, 6, 4,
                         [[1], [2], [3], [4]], 2, 8,
                         "KP boards SSC Pakistan Studies Grade-10 (BISE Peshawar/Malakand); KPTBB Pakistan Studies 10 (National Curriculum 2006)")


# ═══════════════════════ CLASS 11 and 12 (HSSC-I / HSSC-II) ═══════════════════════
# KP boards set HSSC papers on the same SLO-based assessment as SSC. Layout and per-chapter counts come from the
# BISE Peshawar model papers 2024 and their Tables of Specification (bisep.edu.pk/downloads/hssc/ModelPapers2024/):
# science 85 = 18 MCQ + any 10 of 13 RRQ x4 + any 3 of 4 ERQ x9, each ERQ in two parts (5 + 4);
# mathematics 100 = 20 MCQ + any 10 of 13 RRQ x5 + any 3 of 4 ERQ x10 (5 + 5); computer 75 = 15 MCQ + any 9 of 12 x4 +
# any 3 of 4 whole ERQs x8. In the model papers the 4-mark part sometimes comes first; we always print the 5-mark part
# as (a) so every bank keeps one mark value per part.

def inter_paper(subject, label, cls, units, total, mcq, short, short_attempt, short_mark, longs, long_attempt,
                a_marks, b_marks, source, same=False, time=(20, 160), excluded=()):
    """longs: list of (chapters for part a, chapters for part b), one entry per ERQ."""
    short_given = sum(short.values())
    long_mark = a_marks + b_marks
    assert sum(mcq.values()) + short_attempt * short_mark + long_attempt * long_mark == total, "marks do not add up"
    secs = [{"id": "Q1", "part": "objective", "type": "mcq", "marks_each": 1, "given": sum(mcq.values()), "attempt": sum(mcq.values()),
             "from_chapters": {str(k): v for k, v in mcq.items() if v}},
            {"id": "Q2", "part": "subjective", "type": "short", "marks_each": short_mark, "given": short_given, "attempt": short_attempt,
             "from_chapters": {str(k): v for k, v in short.items() if v}}]
    rule = "one question from one chapter: parts (a) and (b) from the same chapter" if same else "parts (a) and (b) from different chapters"
    for i, (ca, cb) in enumerate(longs, 3):
        secs.append({"id": f"Q{i}", "part": "subjective", "type": "long", "group": "long",
                     "parts": [{"label": "a", "chapters": ca, "marks": a_marks}, {"label": "b", "chapters": cb, "marks": b_marks}],
                     "marks_each": long_mark, "rule": rule})
    return {"subject": subject, "label": label, "class": cls, "total": total, "time": {"objective_min": time[0], "subjective_min": time[1]},
            "source": source, "chapters": [{"no": n, "name": t, "excluded": n in excluded} for n, t in units], "sections": secs,
            "choice_groups": {"long": {"attempt": long_attempt, "of": [s["id"] for s in secs if s["type"] == "long"]}}}


PH11_UNITS = [(1, "Measurement"), (2, "Vectors and Equilibrium"), (3, "Forces and Motion"), (4, "Work and Energy"),
              (5, "Rotational and Circular Motion"), (6, "Fluid Dynamics"), (7, "Oscillations"), (8, "Waves"),
              (9, "Physical Optics"), (10, "Thermodynamics")]


def ph11():
    # BISE Peshawar ToS Physics 1st Year: MCQ {1:1,2:3,3:3,4:3,5:3,6..10:1}; RRQ {1:2,2:2,4:2,6:2,8:3,9:2};
    # ERQ ch 3, 5, 7, 10 (model paper: projectile, centripetal, SHM/pendulum, thermodynamics), (a) 5 + (b) 4 same chapter.
    mcq = {1: 1, 2: 3, 3: 3, 4: 3, 5: 3, 6: 1, 7: 1, 8: 1, 9: 1, 10: 1}
    short = {1: 2, 2: 2, 4: 2, 6: 2, 8: 3, 9: 2}
    return inter_paper("physics", "Physics", 11, PH11_UNITS, 85, mcq, short, 10, 4,
                       [([3], [3]), ([5], [5]), ([7], [7]), ([10], [10])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Physics Grade XI (2024) and Table of Specification; KPTBB Physics 11", same=True)


PH12_UNITS = [(11, "Electrostatics"), (12, "Current Electricity"), (13, "Electromagnetism"), (14, "Electromagnetic Induction"),
              (15, "Alternating Current"), (16, "Physics of Solids"), (17, "Electronics"), (18, "Dawn of Modern Physics"),
              (19, "Atomic Spectra"), (20, "Nuclear Physics")]


def ph12():
    # BISE Peshawar ToS Physics Grade 12: MCQ {11:3,12:2,13:1,14:1,15:2,16:3,17:1,18:2,19:2,20:1};
    # RRQ {12:2,14:3,16:1,17:2,19:2,20:3}; ERQ ch 11, 13, 15, 18, (a) 5 + (b) 4 same chapter.
    mcq = {11: 3, 12: 2, 13: 1, 14: 1, 15: 2, 16: 3, 17: 1, 18: 2, 19: 2, 20: 1}
    short = {12: 2, 14: 3, 16: 1, 17: 2, 19: 2, 20: 3}
    return inter_paper("physics", "Physics", 12, PH12_UNITS, 85, mcq, short, 10, 4,
                       [([11], [11]), ([13], [13]), ([15], [15]), ([18], [18])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Physics Grade 12 (2024), marking scheme and Table of Specification; KPTBB Physics 12", same=True)


CH11_UNITS = [(1, "Stoichiometry"), (2, "Atomic Structure"), (3, "Theories of Covalent Bonding and Shapes of Molecules"),
              (4, "States of Matter I: Gases"), (5, "States of Matter II: Liquids"), (6, "States of Matter III: Solids"),
              (7, "Chemical Equilibrium"), (8, "Acids, Bases and Salts"), (9, "Chemical Kinetics"), (10, "Solutions and Colloids"),
              (11, "Thermochemistry"), (12, "Electrochemistry")]


def ch11():
    # BISE Peshawar ToS Chemistry 1st Year: MCQ {1:1,2:1,3:2,4:1,5:2,6:3,7:2,8:2,9:1,10:1,11:1,12:1};
    # RRQ {1:2,2:1,3:1,4:2,5:2,8:1,9:1,10:1,11:1,12:1}; ERQ parts: 5-mark from ch 3, 6, 7, 10 and 4-mark from ch 2, 4, 11, 12
    # (model paper: Q2 atomic radius | molecular shapes, Q3 gases | solids, Q4 thermochemistry | equilibrium, Q5 colligative | redox).
    mcq = {1: 1, 2: 1, 3: 2, 4: 1, 5: 2, 6: 3, 7: 2, 8: 2, 9: 1, 10: 1, 11: 1, 12: 1}
    short = {1: 2, 2: 1, 3: 1, 4: 2, 5: 2, 8: 1, 9: 1, 10: 1, 11: 1, 12: 1}
    return inter_paper("chemistry", "Chemistry", 11, CH11_UNITS, 85, mcq, short, 10, 4,
                       [([3], [2]), ([6], [4]), ([7], [11]), ([10], [12])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Chemistry 1st Year (2024) and Table of Specification; KPTBB Chemistry 11")


CH12_UNITS = [(13, "s- and p-Block Elements"), (14, "d- and f-Block Elements"), (15, "Organic Compounds"), (16, "Hydrocarbons"),
              (17, "Alkyl Halides and Amines"), (18, "Alcohols, Phenols and Ethers"), (19, "Carbonyl Compounds I: Aldehydes and Ketones"),
              (20, "Carbonyl Compounds II: Carboxylic Acids and Functional Derivatives"), (21, "Biochemistry"),
              (22, "Industrial Chemistry"), (23, "Environmental Chemistry"), (24, "Analytical Chemistry")]


def ch12():
    # BISE Peshawar Chemistry Grade 12 model paper (2024); its ToS file was not readable, so counts follow the model paper:
    # MCQ {13:3,14:1,15:2,16:1,17:1,18:2,19:1,20:1,21:2,22:1,23:2,24:1}; RRQ {13:3,15:2,16:1,17:1,18:1,20:1,21:1,22:1,24:2};
    # ERQ Q3 halogens | coordination names, Q4 alkanes | E1/E2, Q5 alcohols/phenols | carbonyl isomerism, Q6 spectroscopy | atmosphere.
    mcq = {13: 3, 14: 1, 15: 2, 16: 1, 17: 1, 18: 2, 19: 1, 20: 1, 21: 2, 22: 1, 23: 2, 24: 1}
    short = {13: 3, 15: 2, 16: 1, 17: 1, 18: 1, 20: 1, 21: 1, 22: 1, 24: 2}
    return inter_paper("chemistry", "Chemistry", 12, CH12_UNITS, 85, mcq, short, 10, 4,
                       [([13], [14]), ([16], [17]), ([18], [19]), ([24], [23])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Chemistry Grade 12 (2024); KPTBB Chemistry 12")


BIO11_UNITS = [(1, "Cell Structure and Function"), (2, "Biological Molecules"), (3, "Enzymes"), (4, "Bioenergetics"),
               (5, "Acellular Life"), (6, "Prokaryotes"), (7, "Protists and Fungi"), (8, "Diversity among Plants"),
               (9, "Diversity among Animals"), (10, "Form and Functions in Plants"), (11, "Digestion"), (12, "Circulation"),
               (13, "Immunity")]


def bio11():
    # BISE Peshawar ToS Biology XI: MCQ {1:2,2:2,3:1,4:2,5:1,6:2,7:1,8:1,9:1,10:2,11:1,12:1,13:1}; RRQ one per chapter;
    # ERQ parts: 5-mark from ch 2, 6, 9, 10 and 4-mark from ch 1, 3, 4, 12 (model paper Q2 1|2, Q3 3|6, Q4 4|9, Q5 10|12).
    mcq = {1: 2, 2: 2, 3: 1, 4: 2, 5: 1, 6: 2, 7: 1, 8: 1, 9: 1, 10: 2, 11: 1, 12: 1, 13: 1}
    short = {c: 1 for c in range(1, 14)}
    return inter_paper("biology", "Biology", 11, BIO11_UNITS, 85, mcq, short, 10, 4,
                       [([2], [1]), ([6], [3]), ([9], [4]), ([10], [12])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Biology Class XI (2024) and Table of Specification; KPTBB Biology 11")


BIO12_UNITS = [(14, "Respiration"), (15, "Homeostasis"), (16, "Support and Movement"), (17, "Nervous Coordination"),
               (18, "Chemical Coordination"), (19, "Behaviour"), (20, "Reproduction"), (21, "Development and Ageing"),
               (22, "Inheritance"), (23, "Chromosomes and DNA"), (24, "Evolution"), (25, "Man and His Environment"),
               (26, "Biotechnology"), (27, "Biology and Human Welfare")]


def bio12():
    # BISE Peshawar Biology Grade 12 model paper (2024); its ToS file was not readable, so counts follow the model paper:
    # MCQ {14:2,15:1,16:1,17:2,19:1,20:1,21:2,22:2,23:2,24:1,25:1,26:2}; RRQ one per chapter except 21;
    # ERQ Q3 respiration | homeostasis, Q4 support | behaviour, Q5 nervous | development, Q6 chromosomes and DNA | inheritance.
    mcq = {14: 2, 15: 1, 16: 1, 17: 2, 18: 0, 19: 1, 20: 1, 21: 2, 22: 2, 23: 2, 24: 1, 25: 1, 26: 2, 27: 0}
    short = {c: 1 for c in range(14, 28) if c != 21}
    return inter_paper("biology", "Biology", 12, BIO12_UNITS, 85, mcq, short, 10, 4,
                       [([14], [15]), ([16], [19]), ([17], [21]), ([23], [22])], 3, 5, 4,
                       "BISE Peshawar HSSC model paper Biology Grade 12 (2024); KPTBB Biology 12")


M11_UNITS = [(1, "Complex Numbers"), (2, "Matrices and Determinants"), (3, "Vectors"), (4, "Sequences and Series"),
             (5, "Miscellaneous Series"), (6, "Permutation, Combination and Probability"), (7, "Mathematical Induction and Binomial Theorem"),
             (8, "Functions and Graphs"), (9, "Linear Programming"), (10, "Trigonometric Identities of Sum and Difference of Angles"),
             (11, "Application of Trigonometry"), (12, "Graphs of Trigonometric and Inverse Trigonometric Functions and Solution of Trigonometric Equations")]


def math11():
    # BISE Peshawar ToS Maths 11: MCQ {1:1,2:3,3:2,4:1,5:1,6:2,7:2,8:2,9:1,10:2,11:1,12:2}; RRQ (5 marks) all but ch 9
    # (2 each from ch 2, 3); ERQ parts (5 + 5) from ch 1, 2, 3, 4, 6, 9, 11, 12 (model paper Q2 11|2, Q3 4|9, Q4 3|1, Q5 6|12).
    mcq = {1: 1, 2: 3, 3: 2, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2, 9: 1, 10: 2, 11: 1, 12: 2}
    short = {1: 1, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1, 10: 1, 11: 1, 12: 1}
    return inter_paper("mathematics", "Mathematics", 11, M11_UNITS, 100, mcq, short, 10, 5,
                       [([11], [2]), ([4], [9]), ([3], [1]), ([6], [12])], 3, 5, 5,
                       "BISE Peshawar HSSC model paper Mathematics 1st Year (2024) and Table of Specification; KPTBB Mathematics 11")


M12_UNITS = [(1, "Introduction to Symbolic Package: Maple"), (2, "Functions and Limits"), (3, "Differentiation"),
             (4, "Higher Order Derivatives and Applications"), (5, "Differentiation of Vector Functions"), (6, "Integration"),
             (7, "Plane Analytic Geometry: Straight Line"), (8, "Conics I"), (9, "Conics II"), (10, "Differential Equations"),
             (11, "Partial Differentiation"), (12, "Introduction to Numerical Methods")]


def math12():
    # BISE Peshawar ToS Mathematics Class 12: unit 1 (Maple) has 0% weight; MCQ {2:2,3:2,4:1,5:1,6:4,7:2,8:1,9:2,10:2,11:1,12:2};
    # RRQ {2:1,3:1,4:1,5:1,6:2,7:2,8:1,9:2,10:1,12:1}; ERQ parts from ch 2, 3, 6, 7, 8, 9, 11, 12
    # (model paper Q3 2|3, Q4 6|7, Q5 9|8, Q6 11|12).
    mcq = {2: 2, 3: 2, 4: 1, 5: 1, 6: 4, 7: 2, 8: 1, 9: 2, 10: 2, 11: 1, 12: 2}
    short = {2: 1, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 1, 9: 2, 10: 1, 12: 1}
    return inter_paper("mathematics", "Mathematics", 12, M12_UNITS, 100, mcq, short, 10, 5,
                       [([2], [3]), ([6], [7]), ([9], [8]), ([11], [12])], 3, 5, 5,
                       "BISE Peshawar HSSC model paper Mathematics Class 12 (2024) and Table of Specification; KPTBB Mathematics 12",
                       excluded=(1,))


CS11_UNITS = [(1, "Overview of Computer System"), (2, "Computer Memory"), (3, "Central Processing Unit"), (4, "Inside System Unit"),
              (5, "Network Communication and Protocols"), (6, "Wireless Communications"), (7, "Database Fundamentals"),
              (8, "Database Development")]


def cs11():
    # BISE Peshawar ToS Computer Science 1st Year: 75 marks. MCQ {1:2,2:2,3:2,4:2,5:3,6:1,7:1,8:2};
    # RRQ {1:1,2:2,3:1,4:2,5:1,6:2,7:2,8:1} attempt 9 of 12 x4; ERQ whole 8-mark questions from units 1, 3, 5, 7, attempt 3.
    mcq = {1: 2, 2: 2, 3: 2, 4: 2, 5: 3, 6: 1, 7: 1, 8: 2}
    short = {1: 1, 2: 2, 3: 1, 4: 2, 5: 1, 6: 2, 7: 2, 8: 1}
    return chapter_paper("computer", "Computer Science", 11, CS11_UNITS, 75, mcq, short, 12, 9, 4,
                         [[1], [3], [5], [7]], 3, 8,
                         "BISE Peshawar HSSC model paper Computer Science 1st Year (2024) and Table of Specification; KPTBB Computer Science 11",
                         time=(15, 165))


CS12_UNITS = [(1, "Operating System"), (2, "System Development Life Cycle"), (3, "Object Oriented Programming Using C++"),
              (4, "Control Structures"), (5, "Arrays and Strings"), (6, "Functions"), (7, "Pointers"), (8, "Objects and Classes"),
              (9, "File Handling")]


def cs12():
    # No Class 12 Computer Science model paper is published in the BISE Peshawar 2024 set, so this follows the 1st-year
    # layout (75 = 15 MCQ + any 9 of 12 x4 + any 3 of 4 whole ERQs x8) spread over the nine KPTBB Class 12 chapters.
    mcq = {1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 1}
    short = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 1}
    return chapter_paper("computer", "Computer Science", 12, CS12_UNITS, 75, mcq, short, 12, 9, 4,
                         [[1, 2], [4, 5], [6, 7], [8, 9]], 3, 8,
                         "BISE Peshawar HSSC Computer Science layout (1st Year model paper 2024; no Class 12 model paper published); KPTBB Computer Science 12",
                         time=(15, 165))


# ─────────── KP Class 11 and 12 language and compulsory papers (BISE Peshawar 2024 model papers + ToS) ───────────

def task_sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
    s = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
         "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
    if head: s["head"] = head
    return s


EN11_KP_UNITS = [(1, "Responsibilities of the Youth"), (2, "His First Flight"), (3, "Good Timber"), (4, "From Mother with Love"),
                 (5, "It's Country for Me"), (6, "Mother to Son"), (7, "Choice of Career"), (8, "Wasteland"), (9, "The White Lamb"),
                 (10, "The World Is Too Much with Us"), (11, "The Importance of Family"), (12, "The Blanket"), (13, "Ozymandias"),
                 (14, "A Long Walk Home"), (15, "University Days"), (16, "School vs Education"), (17, "What You Do Is What You Are"),
                 (18, "A Dream within a Dream"), (19, "Drug Abuse in the Youth of Pakistan"), (20, "How to Take a Job Interview"),
                 (21, "The Road Not Taken"), (22, "Progress (a play in one act)"), (23, "Grammar and Vocabulary"),
                 (24, "Unseen Passages"), (25, "Writing")]
EN11_BOOK = list(range(1, 23))
EN11_POEMS = [6, 10, 13, 18, 21]   # public-domain poems of the book whose lines can be printed


def en11():
    # BISE Peshawar model paper English 1st Year (2024) + ToS: 100 marks. A: 20 MCQs (11 formal/lexical, 9 reading and
    # literature). B: Q2 textbook questions any 5 of 7 x5; Q3 unseen passage (5+3+3+3); Q4 stanza questions (6);
    # Q5 translation into Urdu (5). C: Q6 letter/application, Q7 literary question on a textbook lesson, Q8 story; each one of two x10.
    secs = [
        task_sec("A", "1.", [("fmcq", [23], 11), ("tmcq", EN11_BOOK, 9)], 1, 20, 20, "mcq",
                 "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        task_sec("Q2", "2.", [("tsq", EN11_BOOK, 7)], 5, 7, 5, "list",
                 "This question is based on your understanding of the textbook. Attempt any FIVE of the following questions. Each question carries 5 marks.", "SECTION – B"),
        task_sec("Q3", "3.", [("fpassage", [24], 1)], 14, 1, 1, "passage",
                 "Read the following passage carefully and answer the questions given at the end. Part (i) carries 5 marks and the rest 3 marks each."),
        task_sec("Q4", "4.", [("fpoemq", EN11_POEMS, 1)], 6, 1, 1, "passage",
                 "Read the following poetic lines and answer the questions appended to them."),
        task_sec("Q5", "5.", [("etrans", [25], 1)], 5, 1, 1, "passage", "Translate the following passage into Urdu."),
        task_sec("Q6", "6.", [("letter", [25], 2)], 10, 2, 1, "or", "Write a letter or an application on ONE of the following.", "SECTION – C"),
        task_sec("Q7", "7.", [("lit", EN11_BOOK, 2)], 10, 2, 1, "or", "Answer ONE of the following in at least 100 words."),
        task_sec("Q8", "8.", [("story", [25], 2)], 10, 2, 1, "or", "Write a story on ONE of the following. It must have a beginning, a middle and an end."),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 11, "total": 100, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BISE Peshawar HSSC model paper English 1st Year (2024) and Table of Specification; KPTBB English 11",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN11_KP_UNITS], "sections": secs,
            "notes": "Total 100 marks. Section A: 20 MCQs (grammar, vocabulary, literary terms, textbook). Section B: textbook questions any 5 of 7 (25), unseen passage (14), poem lines with questions (6), translation into Urdu (5). Section C: letter/application (10), literary question on a lesson (10), story (10), each with a choice."}


EN12_KP_UNITS = [(1, "Seerat-e-Tayyiba and the Muslim Youth"), (2, "Jinnah's Vision of Pakistan"), (3, "The Solitary Reaper"),
                 (4, "Truck Art"), (5, "The Last Leaf"), (6, "If"), (7, "Hubble"), (8, "Lessons from the Battle of Uhud"),
                 (9, "The Toys"), (10, "Gender Inequality and its Implications"), (11, "Jahangir Khan the Conqueror"),
                 (12, "All the World's a Stage"), (13, "Technical Education"), (14, "Lingkuan Gorge"), (15, "Once Upon a Time"),
                 (16, "Tourist Attractions in Pakistan"), (17, "Désirée's Baby"), (18, "Lines from The Deserted Village"),
                 (19, "Lord of the Flies"), (20, "Grammar and Vocabulary"), (21, "Unseen Passages"), (22, "Writing")]
EN12_BOOK = list(range(1, 20))
EN12_POEMS = [3, 6, 9, 12, 18]        # public-domain poems of the book whose lines can be printed
EN12_PROSE = [1, 2, 4, 5, 7, 8, 10, 11, 13, 14, 16, 17]


def en12():
    # BISE Peshawar model paper English Grade 12 (2024) + ToS: 100 marks. A: 20 MCQs. B: Q2 unseen passage, 8 questions x5;
    # Q3 reference to the context, one of two stanzas (5); Q4 paraphrase, one of two stanzas (5). C: Q5 essay (compulsory, 10);
    # any two of Q6 narration + pairs of words, Q7 a prose lesson (e.g. summary of "The Last Leaf"), Q8 the novel (10 each).
    secs = [
        task_sec("A", "1.", [("fmcq", [20], 14), ("tmcq", EN12_BOOK, 6)], 1, 20, 20, "mcq",
                 "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        task_sec("Q2", "2.", [("fpassage", [21], 1)], 40, 1, 1, "passage",
                 "Read the following passage carefully and answer the questions given at the end. Each question carries 5 marks.", "SECTION – B"),
        task_sec("Q3", "3.", [("rtc", EN12_POEMS, 2)], 5, 2, 1, "or", "Explain with reference to the context any ONE of the following stanzas."),
        task_sec("Q4", "4.", [("fstanza", EN12_POEMS, 2)], 5, 2, 1, "or", "Paraphrase any ONE of the following stanzas."),
        task_sec("Q5", "5.", [("essay", [22], 3)], 10, 3, 1, "or", "Write an essay of about 250 words on any ONE of the following topics. (Compulsory)", "SECTION – C"),
        task_sec("Q6", "6.", [("gram12", [20], 1), ("tprose", EN12_PROSE, 1), ("novel", [19], 1)], 10, 3, 2, "list",
                 "Answer any TWO of the following questions."),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 12, "total": 100, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BISE Peshawar HSSC model paper English Grade 12 (2024) and Table of Specification; KPTBB English 12",
            "chapters": [{"no": n, "name": t, "excluded": n == 15} for n, t in EN12_KP_UNITS], "sections": secs,
            "notes": "Total 100 marks. Section A: 20 MCQs. Section B: unseen passage with 8 questions (40), explanation of one of two stanzas (5), paraphrase of one of two stanzas (5). Section C: essay (compulsory, 10) and any two of: narration and pairs of words, a question on a prose lesson, a question on Lord of the Flies (10 each). Unit 15 (Once Upon a Time) is a recent poem whose lines are not printed here."}


UR_KP_UNITS = [(1, "نثر"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def ur11():
    # BISE Peshawar model paper Urdu 11th (2024) + ToS: 100 marks, prints in Urdu. A: 20 MCQs. B: Q2(a) prose passage, any 5 of 6
    # questions x5 = 25; (b) nazm with questions, any 3 of 4 x5 = 15; (c) grammar, one of two (5); (d) one of two shers to explain (5).
    # C: Q3 one of two prose extracts to explain (10); Q4 one of two nazm extracts to explain (10); Q5 dialogue or autobiography (5);
    # Q6 letter or application (5).
    secs = [
        task_sec("A", "۱۔", [("umcq", [3], 20)], 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        task_sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 25, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور کوئی سے پانچ سوالات کے جوابات لکھیں۔ (ہر سوال کے پانچ نمبر)", "حصہ دوم"),
        task_sec("Q2b", "(ب)", [("upoemq", [2], 1)], 15, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور کوئی سے تین سوالات کے جوابات لکھیں۔ (ہر سوال کے پانچ نمبر)"),
        task_sec("Q2c", "(ج)", [("ugram", [3], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک کا جواب لکھیں۔"),
        task_sec("Q2d", "(د)", [("sher", [2], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک شعر کی تشریح کیجیے۔"),
        task_sec("Q3", "۳۔", [("unasr", [1], 2)], 10, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی سیاق و سباق کے حوالے سے تشریح کیجیے۔", "حصہ سوم"),
        task_sec("Q4", "۴۔", [("unazm", [2], 2)], 10, 2, 1, "or", "درج ذیل میں سے کسی ایک نظمیہ حصے کی تشریح کیجیے۔ نظم کا عنوان اور شاعر کا نام بھی لکھیے۔"),
        task_sec("Q5", "۵۔", [("aapbeeti", [4], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک پر مکالمہ یا آپ بیتی لکھیے۔"),
        task_sec("Q6", "۶۔", [("khat", [4], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر خط یا درخواست لکھیے۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 11, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BISE Peshawar HSSC model paper Urdu 11th (2024) and Table of Specification; KPTBB Urdu 11",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_KP_UNITS], "sections": secs,
            "notes": "کل ۱۰۰ نمبر۔ حصہ اول: ۲۰ معروضی سوالات۔ حصہ دوم: عبارت پر سوالات (۲۵)، نظم پر سوالات (۱۵)، قواعد (۵)، شعر کی تشریح (۵)۔ حصہ سوم: نثر کی تشریح (۱۰)، نظم کی تشریح (۱۰)، مکالمہ یا آپ بیتی (۵)، خط یا درخواست (۵)۔ عبارتیں اور اشعار نصاب کی سطح کے ہیں؛ پرچہ اردو میں چھپتا ہے۔"}


def ur12():
    # BISE Peshawar model paper Urdu Grade 12 (2024) + ToS: 100 marks, prints in Urdu. A: 20 MCQs. B: Q2(a) prose passage, 5 questions x5;
    # (b) nazm with questions, any 3 of 4 x5; (c) two grammar / literary-term questions x5. C: Q3 prose extract (10), Q4 nazm (10),
    # Q5 essay or news report (10), each with a choice.
    secs = [
        task_sec("A", "۱۔", [("umcq", [3], 20)], 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        task_sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 25, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور سوالات کے جوابات لکھیں۔ (ہر سوال کے پانچ نمبر)", "حصہ دوم"),
        task_sec("Q2b", "(ب)", [("upoemq", [2], 1)], 15, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور کوئی سے تین سوالات کے جوابات لکھیں۔ (ہر سوال کے پانچ نمبر)"),
        task_sec("Q2c", "(ج)", [("ugram", [3], 2)], 5, 2, 2, "list", "درج ذیل سوالات کے جوابات لکھیں۔ (ہر سوال کے پانچ نمبر)"),
        task_sec("Q3", "۳۔", [("unasr", [1], 2)], 10, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی سیاق و سباق کے حوالے سے تشریح کیجیے۔", "حصہ سوم"),
        task_sec("Q4", "۴۔", [("unazm", [2], 2)], 10, 2, 1, "or", "درج ذیل میں سے کسی ایک نظمیہ حصے کی تشریح کیجیے۔ نظم کا عنوان اور شاعر کا نام بھی لکھیے۔"),
        task_sec("Q5", "۵۔", [("umazmoon", [4], 3)], 10, 3, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر مضمون یا خبر لکھیے۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 12, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "BISE Peshawar HSSC model paper Urdu Grade 12 (2024) and Table of Specification; KPTBB Urdu 12",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_KP_UNITS], "sections": secs,
            "notes": "کل ۱۰۰ نمبر۔ حصہ اول: ۲۰ معروضی سوالات۔ حصہ دوم: عبارت پر سوالات (۲۵)، نظم پر سوالات (۱۵)، قواعد اور ادبی اصطلاحات (۱۰)۔ حصہ سوم: نثر کی تشریح (۱۰)، نظم کی تشریح (۱۰)، مضمون یا خبر نویسی (۱۰)۔ پرچہ اردو میں چھپتا ہے۔"}


ISL11_KP_UNITS = [(1, "ایمانیات: توحید"), (2, "ایمانیات: رسالت"), (3, "ایمانیات: کتبِ سماوی اور آخرت"), (4, "ارکانِ اسلام"),
                  (5, "حقوق العباد"), (6, "معاشرتی ذمہ داریاں"), (7, "اخلاقی برائیاں"), (8, "سیرتِ طیبہ"),
                  (9, "تعارفِ قرآن اور منتخب آیات"), (10, "حدیث و سنت اور منتخب احادیث")]


def isl11():
    # BISE Peshawar model paper Islamiyat (Compulsory) 11th (2024) + ToS: 50 marks, prints in Urdu. A: 10 MCQs, one per unit.
    # B: any 6 of 8 short x4 (units 1, 3, 4, 5, 6, 7, 8, 9). C: any 2 of 3 detailed questions x8, each in two parts of 4.
    mcq = [("imcq", [u], 1) for u in range(1, 11)]
    srq = [("isrq", [u], 1) for u in (1, 3, 4, 5, 6, 7, 8, 9)]
    secs = [
        task_sec("A", "سوال نمبر ۱:", mcq, 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        task_sec("Q2", "سوال نمبر ۲:", srq, 4, 8, 6, "list", "درج ذیل میں سے کوئی سے چھ سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے چار نمبر)", "حصہ دوم"),
        task_sec("Q3", "سوال نمبر ۳:", [("ierq", [2, 5, 6], 1), ("ierq", [3, 7, 8, 9], 1), ("ierq", [1, 4, 10], 1)], 8, 3, 2, "list",
                 "درج ذیل میں سے کوئی سے دو سوالات کے تفصیلی جوابات تحریر کیجیے۔ (ہر سوال کے آٹھ نمبر)", "حصہ سوم"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "islamiat", "label": "Islamiat", "class": 11, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 105},
            "source": "BISE Peshawar HSSC model paper Islamiyat (Compulsory) 11th (2024) and Table of Specification; KPTBB Islamiyat 11",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in ISL11_KP_UNITS], "sections": secs,
            "notes": "کل ۵۰ نمبر۔ حصہ اول: ۱۰ معروضی سوالات (ہر یونٹ سے ایک)۔ حصہ دوم: آٹھ میں سے کوئی چھ مختصر سوالات (ہر ایک ۴ نمبر)۔ حصہ سوم: تین میں سے کوئی دو تفصیلی سوالات (ہر ایک ۸ نمبر، دو حصے)۔ پرچہ اردو میں چھپتا ہے۔"}


PS12_KP_UNITS = [(1, "Genesis of the Islamic Republic of Pakistan"), (2, "Initial Problems of Pakistan"), (3, "Land of Pakistan"),
                 (4, "Steps towards an Islamic Republic of Pakistan"), (5, "Administrative Structure of Pakistan and Good Governance"),
                 (6, "Culture of Pakistan"), (7, "Languages of Pakistan"), (8, "National Integration and Prosperity"),
                 (9, "Economic Planning and Development in Pakistan"), (10, "Foreign Policy of Pakistan"), (11, "Problems of Pakistan")]


def ps12():
    # BISE Peshawar model paper Pakistan Studies Grade 12 (2024) + ToS: 50 marks = 10 MCQs + any 6 of 8 short x4 + any 2 of 3
    # whole long questions x8 (model paper: Objectives Resolution, industrial development, duties of citizens).
    mcq = {1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 8: 1, 9: 1, 10: 1, 11: 1}
    short = {1: 1, 2: 1, 4: 1, 5: 1, 7: 1, 9: 1, 10: 1, 11: 1}
    return chapter_paper("pakstudies", "Pakistan Studies", 12, PS12_KP_UNITS, 50, mcq, short, 8, 6, 4,
                         [[1, 2, 4], [5, 9, 11], [3, 6, 8, 10]], 2, 8,
                         "BISE Peshawar HSSC model paper Pakistan Studies Grade 12 (2024) and Table of Specification; KPTBB Pakistan Studies 12",
                         time=(15, 120))


# ─────────── KP Class 9 and 10: Mathematics 10, Computer Science 9 and 10, Urdu 10 (BISE Malakand SSC model papers + ToS) ───────────
# Sources (read Dec 2026): BISE Malakand "SSC Model Papers, TOS and Rubrics" (web.bisemalakand.edu.pk/downloadforms):
# MATHEMATICS_TABLE_OF_SPECIFICATION_CLASS_10 + MATHEMATICS_MODEL_PAPER_10; CS_TOS_10Th + CS_Model_Paper_10Th;
# Table_of_Specification_CS_9th + TOS_CS_Model_Paper_9th + Computer_Science_Model_Paper_9TH;
# URDU_TABLE_OF_SPECIFICATIONS_10th + Urdu_Model_Paper_10. BISE Peshawar SSC Annual-I 2026 date sheet lists all four papers
# (Computer Science 2 1/2 hours theory + 20 practical marks).

M10_UNITS = [(1, "Quadratic Equations"), (2, "Theory of Quadratic Equations"), (3, "Variations"), (4, "Partial Fractions"),
             (5, "Sets and Functions"), (6, "Basic Statistics"), (7, "Introduction to Trigonometry"),
             (8, "Projection of a Side of a Triangle"), (9, "Chords of a Circle"), (10, "Tangent to a Circle"),
             (11, "Chords and Arcs"), (12, "Angle in a Segment of a Circle"), (13, "Practical Geometry \u2014 Circles")]


def math10():
    # KP SSC Mathematics 10: 75 marks. A: 15 MCQs x1. B: any 9 of 12 RRQs x4 = 36. C: any 3 of 4 ERQs x8 = 24 (whole questions).
    # ToS (BISE Malakand, class 10): MCQ {1:2,2:2,3:2,4:1,5:3,6:2,7:2,9:1}; RRQ {1:2,2:2,3:1,4:1,5:1,6:1,7:2,10:1,11:1};
    # ERQ one each from units 8, 9, 12, 13 (model paper: projection, chord theorem, angle in a semicircle, circumcircle).
    mcq = {1: 2, 2: 2, 3: 2, 4: 1, 5: 3, 6: 2, 7: 2, 9: 1}
    short = {1: 2, 2: 2, 3: 1, 4: 1, 5: 1, 6: 1, 7: 2, 10: 1, 11: 1}
    return chapter_paper("mathematics", "Mathematics", 10, M10_UNITS, 75, mcq, short, 12, 9, 4,
                         [[8], [9], [12], [13]], 3, 8,
                         "KP boards SSC Mathematics Grade-10 Table of Specification and model paper (BISE Malakand); KPTBB Mathematics 10 (National Curriculum 2006)")


CS9_UNITS = [(1, "Fundamentals of Computer"), (2, "Fundamentals of Operating System"), (3, "Office Automation"),
             (4, "Data Communication"), (5, "Computer Networks"), (6, "Computer Security and Ethics")]


def cs9():
    # KP SSC Computer Science 9: theory 55 marks (+20 practical). A: 11 MCQs x1. B: any 7 of 9 RRQs x4 = 28.
    # C: any 2 of 3 ERQs x8 = 16. ToS (BISE Malakand): MCQ {1:2,2:2,3:3,4:2,5:1,6:1}; RRQ {1:1,2:1,3:3,4:2,5:1,6:1};
    # ERQ from units 2, 4, 5. English only (the board paper is set in English).
    mcq = {1: 2, 2: 2, 3: 3, 4: 2, 5: 1, 6: 1}
    short = {1: 1, 2: 1, 3: 3, 4: 2, 5: 1, 6: 1}
    return chapter_paper("computer", "Computer Science", 9, CS9_UNITS, 55, mcq, short, 9, 7, 4,
                         [[2], [4], [5]], 2, 8,
                         "KP boards SSC Computer Science Grade-9 Table of Specification and model paper (BISE Malakand); KPTBB Computer Science 9 (theory 55 + practical 20)",
                         time=(15, 135))


CS10_UNITS = [(1, "Programming Techniques"), (2, "Programming in C"), (3, "Input and Output Handling"),
              (4, "Control Structure"), (5, "Loop Structure"), (6, "Computer Logic and Gates"), (7, "World Wide Web and HTML")]


def cs10():
    # KP SSC Computer Science 10: theory 55 marks (+20 practical). A: 11 MCQs x1. B: any 7 of 9 RRQs x4 = 28.
    # C: any 2 of 3 ERQs x8 = 16. ToS (BISE Malakand): MCQ {1:1,2:2,3:2,4:2,5:2,6:1,7:1}; RRQ {1:1,2:2,3:2,4:1,5:1,6:1,7:1};
    # ERQ from units 2, 3, 5 (model paper: IDE, Fahrenheit to Celsius program, factorial program). English only.
    mcq = {1: 1, 2: 2, 3: 2, 4: 2, 5: 2, 6: 1, 7: 1}
    short = {1: 1, 2: 2, 3: 2, 4: 1, 5: 1, 6: 1, 7: 1}
    return chapter_paper("computer", "Computer Science", 10, CS10_UNITS, 55, mcq, short, 9, 7, 4,
                         [[2], [3], [5]], 2, 8,
                         "KP boards SSC Computer Science Grade-10 Table of Specification and model paper (BISE Malakand); KPTBB Computer Science 10 (theory 55 + practical 20)",
                         time=(15, 135))


def ur10():
    # KP SSC Urdu 10 (BISE Malakand ToS + model paper): 75 marks, prints in Urdu.
    # A (20 min): 15 MCQs on grammar and literary devices (lexical). B: Q1(a) a prose passage with 9 questions, any 8 x2 = 16;
    # (b) a poem extract with 6 questions, any 5 x2 = 10; (c) 6 grammar questions, any 5 x2 = 10.
    # C: Q2 one of two prose extracts, explain with author and context (5); Q3 one of two nazm extracts (5);
    # Q4 one of two ghazal shers (5); Q5 an essay of 200-300 words on one of two topics (9).
    secs = [
        task_sec("A", "۱۔", [("umcq", [3], 15)], 1, 15, 15, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "سیکشن الف", "objective", "mcq"),
        task_sec("Q1a", "۱۔ (الف)", [("upassage", [1], 1)], 16, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور نیچے دیے گئے سوالات میں سے کوئی سے آٹھ کے جوابات اپنے الفاظ میں تحریر کریں۔ (ہر سوال کے دو نمبر)", "سیکشن ب"),
        task_sec("Q1b", "(ب)", [("upoemq", [2], 1)], 10, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور آخر میں دیے گئے سوالات میں سے کوئی سے پانچ کے جوابات تحریر کریں۔ (ہر سوال کے دو نمبر)"),
        task_sec("Q1c", "(ج)", [("ugram", [3], 6)], 2, 6, 5, "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے جوابات تحریر کریں۔ (ہر سوال کے دو نمبر)"),
        task_sec("Q2", "۲۔", [("unasr", [1], 2)], 5, 2, 1, "or", "مصنف اور سیاق و سباق کے حوالے سے کسی ایک جز کی تشریح کریں۔", "سیکشن ج"),
        task_sec("Q3", "۳۔", [("unazm", [2], 2)], 5, 2, 1, "or", "نظم اور شاعر کا حوالہ دے کر درج ذیل میں سے کسی ایک جز کی تشریح کریں۔"),
        task_sec("Q4", "۴۔", [("ughazal", [2], 2)], 5, 2, 1, "or", "کسی ایک غزل کے شعر کی تشریح کریں اور شاعر کا حوالہ دیں۔"),
        task_sec("Q5", "۵۔", [("umazmoon", [4], 2)], 9, 2, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر دو سو سے تین سو الفاظ پر مشتمل مضمون لکھیں۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "urdu", "label": "Urdu", "class": 10, "total": 75, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "KP boards SSC Urdu Grade-10 Table of Specification and model paper (BISE Malakand); KPTBB اردو جماعت دہم",
            "syllabus_note": "The KPTBB Urdu 10 book's lesson list could not be found online, so this paper follows the board's Table of Specification and model paper with our own prose passages and classical poetry (Mir, Ghalib, Hali, Nazir, Iqbal's Bang-e-Dara and others). In the board exam, the passages and verses for explanation come from the textbook.",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_KP_UNITS], "sections": secs,
            "notes": "کل ۷۵ نمبر۔ سیکشن الف: ۱۵ معروضی سوالات (قواعد اور ادبی اصطلاحات)۔ سیکشن ب (۳۶): عبارت پر سوالات، کوئی آٹھ (۱۶)؛ اشعار پر سوالات، کوئی پانچ (۱۰)؛ قواعد کے سوالات، کوئی پانچ (۱۰)۔ سیکشن ج (۲۴): نثر پارے کی تشریح (۵)، نظم کی تشریح (۵)، غزل کے شعر کی تشریح (۵)، مضمون (۹)۔ عبارتیں ہماری اپنی لکھی ہوئی ہیں اور اشعار کلاسیکی شعرا کے ہیں؛ بورڈ کا پرچہ درسی کتاب کی عبارتوں اور اشعار سے آتا ہے۔ پرچہ اردو میں چھپتا ہے۔"}


# ─────────── KP Class 9 and 10: Islamiyat (Compulsory) 9 and 10, Mutala-e-Quran Hakeem 10 ───────────
# Islamiyat: BISE Malakand SSC model papers + ToS (Islamiat Compulsory 9th and 10th) and the BISE Malakand annual papers
# IC-9th / IC-10th 2026: 50 marks = 10 MCQs + any 6 of 8 short x4 + any 2 of 3 long x8 (each long in two parts of 4).
# Mutala-e-Quran 10: BISE Malakand "MQH 10th Model Paper 2024" (MCQ + RRQ/ERQ): 50 = 10 MCQs + any 6 of 8 x4 + any 2 of 4 x8.
# BISE Peshawar notification: Mutaliae-Quran-e-Hakeem is a 50-mark compulsory paper in Class 10 from 2023-24.

ISL9_KP_UNITS = [(1, "سورۃ الانفال (آیات ۱ تا ۴۰)"), (2, "سورۃ الانفال (آیات ۴۱ تا ۷۵)"), (3, "قرآن مجید کا تعارف"),
                 (4, "حدیث"), (5, "ایمانیات و عبادات"), (6, "سیرتِ طیبہ و اخلاق")]
ISL10_KP_UNITS = [(1, "سورۃ الاحزاب"), (2, "سورۃ الممتحنہ"), (3, "حدیث اور خطبہ حجۃ الوداع"), (4, "عبادات: زکوٰۃ اور جمعہ"),
                  (5, "جہاد اور ہجرت"), (6, "اخلاق و معاشرت")]


def isl_ssc(cls, units, mcq_units, srq_units, erq_groups, source):
    secs = [
        task_sec("A", "سوال نمبر ۱:", [("imcq", [u], n) for u, n in mcq_units], 1, 10, 10, "mcq",
                 "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ الف", "objective", "mcq"),
        task_sec("Q2", "سوال نمبر ۲:", [("isrq", [u], n) for u, n in srq_units], 4, 8, 6, "list",
                 "درج ذیل میں سے کوئی سے چھ سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے چار نمبر)", "حصہ ب"),
        task_sec("Q3", "سوال نمبر ۳:", [("ierq", g, 1) for g in erq_groups], 8, 3, 2, "list",
                 "درج ذیل میں سے کوئی سے دو سوالات کے جوابات تحریر کیجیے۔ ہر سوال کے دو حصے ہیں۔ (ہر سوال کے آٹھ نمبر)", "حصہ ج"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    assert sum(n for _, n in mcq_units) == 10 and sum(n for _, n in srq_units) == 8
    return {"subject": "islamiat", "label": "Islamiat", "class": cls, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 90}, "source": source,
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in units], "sections": secs,
            "syllabus_note": "Units are grouped from the topics the KP boards' 2026 papers and model papers ask, not from the KPTBB book's own lesson numbers.",
            "notes": "کل ۵۰ نمبر۔ حصہ الف: ۱۰ معروضی سوالات۔ حصہ ب: آٹھ میں سے کوئی چھ مختصر سوالات (ہر ایک ۴ نمبر)۔ حصہ ج: تین میں سے کوئی دو سوالات (ہر ایک ۸ نمبر، دو حصے)۔ پرچہ اردو میں چھپتا ہے۔"}


def isl9():
    # IC-9th 2026 (BISE Malakand): Q2 Anfal x4, hadith, Quran (revelation/compilation), Quran (followers), ghusl;
    # Q3 Anfal/Badr + love of the Prophet; Durood + good character; belief + hadith on cleanliness.
    return isl_ssc(9, ISL9_KP_UNITS, [(1, 2), (2, 2), (3, 1), (4, 2), (5, 2), (6, 1)],
                   [(1, 2), (2, 2), (3, 1), (4, 1), (5, 1), (6, 1)], [[1, 2], [4, 6], [3, 5]],
                   "KP boards SSC Islamiyat (Compulsory) Grade-9 model paper and ToS (BISE Malakand) and BISE Malakand 2026 paper; KPTBB Islamiyat 9")


def isl10():
    # IC-10th 2026 (BISE Malakand): Q2 Ahzab x3, Mumtahina, jihad x2, zakat, family (An-Nisa 34);
    # Q3 Quran + Ahzab; Mumtahina + Juma; sabr + Hajjatul Wida.
    return isl_ssc(10, ISL10_KP_UNITS, [(1, 3), (2, 1), (3, 1), (4, 2), (5, 1), (6, 2)],
                   [(1, 3), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)], [[1, 2], [3, 4], [5, 6]],
                   "KP boards SSC Islamiyat (Compulsory) Grade-10 model paper and ToS (BISE Malakand) and BISE Malakand 2026 paper; KPTBB Islamiyat 10")


MQ10_UNITS = [(1, "سورۃ الانعام"), (2, "سورۃ یونس"), (3, "سورۃ الرعد"), (4, "سورۃ ابراہیم"), (5, "سورۃ الحجر"),
              (6, "سورۃ النحل"), (7, "سورۃ بنی اسرائیل"), (8, "سورۃ الزمر"), (9, "سورۃ المؤمن"), (10, "واقعۂ معراج"),
              (11, "تاریخِ بنی اسرائیل")]


def mq10():
    all_ = [n for n, _ in MQ10_UNITS]
    secs = [
        task_sec("A", "1.", [("tmcq", all_, 10)], 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ الف", "objective", "mcq"),
        task_sec("Q2", "2.", [("tsq", all_, 8)], 4, 8, 6, "list",
                 "درج ذیل میں سے کوئی سے چھ سوالات کے جوابات تحریر کیجیے۔ (ہر سوال کے چار نمبر)", "حصہ ب"),
        task_sec("Q3", "3.", [("terq", all_, 4)], 8, 4, 2, "list",
                 "درج ذیل میں سے کوئی سے دو سوالات کے جوابات تحریر کیجیے۔ (ہر سوال کے آٹھ نمبر)", "حصہ ج"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "mutalea-quran", "label": "مطالعہ قرآن حکیم", "class": 10, "total": 50, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 105},
            "source": "BISE Malakand MQH 10th model paper 2024 (MCQ, RRQ and ERQ); KPTBB مطالعہ قرآن حکیم جماعت دہم",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in MQ10_UNITS], "sections": secs,
            "syllabus_note": "The surah list follows the contents of the KPTBB Class 10 teacher guide (Al-An'am, Yunus, Ar-Ra'd, Ibrahim, Al-Hijr, An-Nahl, Bani Isra'il, Az-Zumar, Al-Mu'min, the Mi'raj and the history of Bani Isra'il); the book itself could not be checked online. Arabic text, where printed, is the Tanzil text with Fateh Muhammad Jalandhari's translation.",
            "notes": "کل ۵۰ نمبر۔ حصہ الف: ۱۰ معروضی سوالات۔ حصہ ب: آٹھ میں سے کوئی چھ سوالات (ترجمہ اور مختصر سوال، ہر ایک ۴ نمبر)۔ حصہ ج: چار میں سے کوئی دو سوالات (ہر ایک ۸ نمبر، دو حصے)۔ پرچہ اردو میں چھپتا ہے۔"}


def build():
    patterns = [ph9(), ch9(), bio9(), math9(), en9(), ur9(), mq9(), ph10(), ch10(), bio10(), en10(), ps9(), ps10(),
                ph11(), ch11(), bio11(), math11(), cs11(), ph12(), ch12(), bio12(), math12(), cs12(),
                en11(), ur11(), isl11(), en12(), ur12(), ps12(),
                math10(), cs9(), cs10(), ur10(), isl9(), isl10(), mq10()]
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-kpk.json")
    data = {"board": "kpk", "exam": "annual 2027", "generated": "scripts/build_patterns_kpk.py", "patterns": patterns}
    json.dump(data, open(out, "w"), indent=1, ensure_ascii=False)
    for p in patterns:
        print(p["subject"], p["class"], p["total"], "marks;", len(p["sections"]), "sections")


if __name__ == "__main__":
    build()
