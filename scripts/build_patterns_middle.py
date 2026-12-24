"""Generate src/data/patterns-punjab-middle.json: PCTB middle-school (Grade 6-8) term-paper patterns.
These are not board patterns (there is no board exam for 6-8); they are a standard school term pattern
(60 marks: 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 whole long questions x 6), the same clean shape
used for the Sindh 60-mark science papers. Chapters follow the current PCTB (SNC) textbooks."""
import json, os


def chapter_paper(subject, label, cls, units, total, mcq, short, short_given, short_attempt, short_mark,
                  long_groups, long_attempt, long_mark, source, time=(15, 105)):
    assert sum(mcq.values()) + short_attempt * short_mark + long_attempt * long_mark == total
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


def task(id_, label, part, base, style, title, marks, given, attempt, pick, head=None):
    s = {"id": id_, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
         "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in pick]}
    if head: s["head"] = head
    return s


def en6():
    """PCTB English 6 term paper (60 marks, task engine, English only). Skill-based; everything is in unit 0
    (Grammar, Comprehension and Composition). 15 (objective MCQs) + 45 (comprehension, grammar, vocabulary,
    translation and composition). No board exam at this level."""
    secs = [
        task("Q1a", "1. (a)", "objective", "mcq", "mcq", "Choose the correct form of the verb.", 1, 5, 5, [("verb", [0], 5)], "SECTION A (OBJECTIVE)"),
        task("Q1b", "(b)", "objective", "mcq", "mcq", "Choose the correct meaning of the underlined word.", 1, 5, 5, [("meaning", [0], 5)]),
        task("Q1c", "(c)", "objective", "mcq", "mcq", "Choose the correct option according to grammar.", 1, 5, 5, [("grammar", [0], 5)]),
        task("Q2", "2.", "subjective", "short", "passage", "Read the following passage carefully and answer the questions given at the end.", 10, 1, 1, [("passage", [0], 1)], "SECTION B (SUBJECTIVE)"),
        task("Q3", "3.", "subjective", "short", "list", "Do as directed (attempt any TEN).", 1, 12, 10, [("fsent", [0], 12)]),
        task("Q4", "4.", "subjective", "short", "grid", "Use any FIVE of the following words / phrases in sentences of your own.", 1, 8, 5, [("word", [0], 8)]),
        task("Q5", "5.", "subjective", "short", "or", "Translate any ONE of the following paragraphs into Urdu.", 5, 2, 1, [("para", [0], 2)]),
        task("Q6", "6.", "subjective", "short", "or", "Attempt any ONE of the following.", 15, 3, 1, [("story", [0], 1), ("letter", [0], 1), ("essay10", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 60, sum(x["marks_each"] * x["attempt"] for x in secs)
    return {"subject": "english", "label": "English", "class": 6, "total": 60, "time": {"objective_min": 15, "subjective_min": 105},
            "source": "PCTB English Grade 6: standard school term paper (60 marks). No board exam at this level.",
            "notes": "Skill-based term paper: grammar, comprehension, vocabulary, translation and composition. Unit 0 = Grammar, Comprehension and Composition.",
            "chapters": [], "sections": secs}


def ur6():
    """PCTB اردو برائے جماعت ششم ٹرم پیپر (60 marks, task engine, prints in Urdu). Skill-based, all in unit 0
    (قواعد، تفہیم اور انشا). 15 objective MCQs + 45 (مختصر سوالات، تفہیم، درستیِ جملہ، ضرب الامثال، انشا).
    No board exam at this level."""
    secs = [
        task("Q1", "1.", "objective", "mcq", "mcq", "درست جواب کا انتخاب کیجیے۔", 1, 15, 15,
             [("mcq_g", [0], 3), ("synonym", [0], 3), ("antonym", [0], 3), ("gender", [0], 2), ("number", [0], 2), ("idiom", [0], 2)], "حصہ معروضی"),
        task("Q2", "2.", "subjective", "short", "list", "درج ذیل میں سے کسی پانچ سوالات کے مختصر جوابات تحریر کیجیے۔", 2, 8, 5, [("sq", [0], 8)], "حصہ انشائی"),
        task("Q3", "3.", "subjective", "short", "passage", "درج ذیل عبارت کو غور سے پڑھیے اور آخر میں دیے گئے سوالات کے جوابات تحریر کیجیے۔", 10, 1, 1, [("tafheem", [0], 1)]),
        task("Q4", "4.", "subjective", "short", "list", "درج ذیل میں سے کسی پانچ جملوں کی درستی کیجیے۔", 1, 8, 5, [("durusti", [0], 8)]),
        task("Q5", "5.", "subjective", "short", "list", "درج ذیل میں سے کوئی پانچ ضرب الامثال مکمل کیجیے۔", 1, 8, 5, [("misal", [0], 8)]),
        task("Q6", "6.", "subjective", "short", "or", "درج ذیل میں سے کسی ایک پر لکھیے (خط / کہانی / مضمون)۔", 15, 3, 1, [("khat", [0], 1), ("kahani", [0], 1), ("mazmoon", [0], 1)]),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 60, sum(x["marks_each"] * x["attempt"] for x in secs)
    return {"subject": "urdu", "label": "Urdu", "class": 6, "total": 60, "time": {"objective_min": 15, "subjective_min": 105},
            "print_lang": "ur",
            "source": "PCTB اردو برائے جماعت ششم: standard school term paper (60 marks). No board exam at this level.",
            "notes": "Skill-based term paper: grammar, comprehension, sentence correction, proverbs and composition. Unit 0 = قواعد، تفہیم اور انشا.",
            "chapters": [], "sections": secs}


def _spread(nums, total):
    """Give `total` questions to the chapters in `nums` as evenly as possible (round-robin)."""
    d = {k: total // len(nums) for k in nums}
    for k in nums[: total % len(nums)]:
        d[k] += 1
    return d


def term60(subject, label, cls, units, source):
    """Standard 60-mark middle term paper: 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 whole long questions x 6.
    MCQs and short questions are spread as evenly as possible over the chapters; long questions are grouped so that
    about 6 groups are offered (attempt any 4). Works for any number of chapters (6-16)."""
    nums = [u[0] for u in units]
    n = len(nums)
    mcq = _spread(nums, 12)
    short = _spread(nums, 12)
    ng = min(6, n)                                   # number of long groups offered
    groups = [nums[i::ng] for i in range(ng)]        # deal chapters round-robin into ng groups
    attempt = min(4, ng)
    return chapter_paper(subject, label, cls, units, 60, mcq, short, 12, 8, 3, groups, attempt, 6, source)


SCI6_UNITS = [(1, "Cellular Organization"), (2, "Reproduction in Plants"), (3, "Balanced Diet"), (4, "Human Digestive System"),
              (5, "Matter as Particles"), (6, "Elements and Compounds"), (7, "Mixtures"), (8, "Energy"),
              (9, "Electricity"), (10, "Magnetism"), (11, "Technology in Everyday Life"), (12, "Solar System")]


def sci6():
    return term60("science", "General Science", 6, SCI6_UNITS,
                  "PCTB (SNC) General Science Grade 6: standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


M6_UNITS = [(1, "Sets"), (2, "Whole Numbers"), (3, "Factors and Multiples"), (4, "Integers"), (5, "Simplifications"),
            (6, "Ratio and Proportion"), (7, "Financial Arithmetic"), (8, "Introduction to Algebra"),
            (9, "Linear Equations"), (10, "Geometry"), (11, "Perimeter and Area"), (12, "Three Dimensional Solids"),
            (13, "Information Handling")]


def math6():
    return term60("mathematics", "Mathematics", 6, M6_UNITS,
                  "PCTB Mathematics Grade 6: standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


SCI7_UNITS = [(1, "Plant System"), (2, "Human Respiratory and Circulatory Systems"), (3, "Immunity and Diseases"),
              (4, "Structure of an Atom"), (5, "Physical and Chemical Changes"), (6, "Chemical Bonds"), (7, "Solutions"),
              (8, "Force and Motion"), (9, "Waves and Energy"), (10, "Heat and Temperature"),
              (11, "Technology in Everyday Life"), (12, "Earth and Space")]


def sci7():
    return term60("science", "General Science", 7, SCI7_UNITS,
                  "PCTB General Science Grade 7 (2025 edition): standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


M7_UNITS = [(1, "Sets"), (2, "Rational Numbers"), (3, "Decimals"), (4, "Squares and Square Roots"), (5, "Ratio and Proportion"),
            (6, "Financial Arithmetic"), (7, "Algebraic Expressions"), (8, "Linear Equations"), (9, "Distance, Time and Speed"),
            (10, "Angles and Polygons"), (11, "Perimeter and Area"), (12, "Surface Area and Volume"), (13, "Data Handling")]


def math7():
    return term60("mathematics", "Mathematics", 7, M7_UNITS,
                  "PCTB Mathematics Grade 7 (SNC 2022): standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


def en7():
    p = en6()
    p["class"] = 7
    p["source"] = "PCTB English Grade 7: standard school term paper (60 marks). No board exam at this level."
    return p


def ur7():
    p = ur6()
    p["class"] = 7
    p["source"] = "PCTB اردو برائے جماعت ہفتم: standard school term paper (60 marks). No board exam at this level."
    return p


SCI8_UNITS = [(1, "Ecology"), (2, "Human Nervous System"), (3, "Variations, Heredity and Cell Division"), (4, "Biotechnology"),
              (5, "Periodic Table"), (6, "Chemical Reactions"), (7, "Acids, Bases and Salts"), (8, "Force and Pressure"),
              (9, "Reflection and Refraction of Light"), (10, "Electricity and Magnetism"), (11, "Technology in Everyday Life"), (12, "Our Universe")]
M8_UNITS = [(1, "Real Numbers"), (2, "Estimation and Approximation"), (3, "Square Roots and Cube Roots"), (4, "Sets"),
            (5, "Ratio, Rate and Proportion"), (6, "Percentage and Financial Arithmetic"), (7, "Number Sequence and Patterns"),
            (8, "Expansion and Factorization"), (9, "Linear Equations and Inequalities"), (10, "Mensuration"),
            (11, "Congruency, Similarity and Transformation"), (12, "Information Handling"), (13, "Probability")]


def sci8():
    return term60("science", "General Science", 8, SCI8_UNITS,
                  "PCTB General Science Grade 8 (2025 edition): standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


def math8():
    return term60("mathematics", "Mathematics", 8, M8_UNITS,
                  "PCTB Mathematics Grade 8 (SNC 2022): standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


def en8():
    q = en6(); q["class"] = 8
    q["source"] = "PCTB English Grade 8: standard school term paper (60 marks). No board exam at this level."
    return q


def ur8():
    q = ur6(); q["class"] = 8
    q["source"] = "PCTB اردو برائے جماعت ہشتم: standard school term paper (60 marks). No board exam at this level."
    return q


PATTERNS = [sci6(), math6(), en6(), ur6(), sci7(), math7(), en7(), ur7(), sci8(), math8(), en8(), ur8()]

if __name__ == "__main__":
    out = {"board": "pctb", "exam": "school term (6-8)", "generated": "scripts/build_patterns_middle.py", "patterns": PATTERNS}
    path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-punjab-middle.json")
    json.dump(out, open(path, "w"), indent=1, ensure_ascii=False)
    print("ok", os.path.abspath(path), "-", len(PATTERNS), "patterns")
