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


def build():
    patterns = [ph9(), ch9(), bio9(), math9(), en9(), ur9(), mq9(), ph10(), ch10(), bio10(), en10(), ps9(), ps10()]
    out = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-kpk.json")
    data = {"board": "kpk", "exam": "annual 2027", "generated": "scripts/build_patterns_kpk.py", "patterns": patterns}
    json.dump(data, open(out, "w"), indent=1, ensure_ascii=False)
    for p in patterns:
        print(p["subject"], p["class"], p["total"], "marks;", len(p["sections"]), "sections")


if __name__ == "__main__":
    build()
