"""Federal Board (FBISE) paper patterns -> src/data/patterns-federal.json.

Computer Science 9: FBISE Assessment Framework + Model Question Paper, NCP 2022-23,
Inclusive Scheme of Studies 2024, "50% MCQs & 50% Descriptive" (BoG 124th meeting, 28 July 2026;
SSC-I from the Second Annual Examination 2026). 60 marks theory:
Section A 60 MCQs x 0.5 (40 straight + 20 with a stimulus/scenario), 1:20 hours;
Section B 6 SRQs x 3, each with an internal choice (OR); Section C 2 ERQs x 6, each with OR; 1:40 hours.
MCQs per domain follow the model paper's Table of Specifications (A 10, B 8, C 13, D 9, E 10, F 8, H 2);
the two choices of a B/C question come from different SLOs (here: different units), as the ToS note says.
Domain G (Digital Literacy) is not examined in grade IX.
"""
import json, os

CS9_UNITS = [
    (1, "Computer Systems"),
    (2, "Computational Thinking and Algorithms"),
    (3, "Programming Fundamentals"),
    (4, "Data and Analysis"),
    (5, "Applications of Computer Science"),
    (6, "Impacts of Computing"),
    (7, "Entrepreneurship in the Digital Age"),
]
# straight MCQs, scenario MCQs per unit (model paper ToS: 10, 8, 13, 9, 10, 8, 2)
MCQ = {1: (7, 3), 2: (5, 3), 3: (9, 4), 4: (6, 3), 5: (7, 3), 6: (5, 3), 7: (1, 1)}
# Section B / C: the two choices of each question (model paper pairing)
SRQ = [(7, 1), (1, 4), (6, 2), (7, 4), (1, 5), (3, 1)]
ERQ = [(6, 1), (3, 2)]


def cs9():
    secs = [{
        "id": "A", "label": "", "part": "objective", "type": "task", "base": "mcq", "style": "mcq",
        "title": "Choose the correct option. Each question carries 0.5 mark.", "marks_each": 0.5,
        "given": 60, "attempt": 60, "head": "SECTION – A",
        "pick": [{"kind": "obj", "units": [u], "n": a} for u, (a, b) in MCQ.items()]
              + [{"kind": "obj_s", "units": [u], "n": b} for u, (a, b) in MCQ.items()],
    }]
    for i, (x, y) in enumerate(SRQ, 1):
        secs.append({
            "id": f"B{i}", "label": f"{i}.", "part": "subjective", "type": "task", "base": "short", "style": "or",
            "title": "", "marks_each": 3, "given": 2, "attempt": 1,
            **({"head": "SECTION – B (Short response questions: attempt all, each has a choice)"} if i == 1 else {}),
            "pick": [{"kind": "srq", "units": [x], "n": 1}, {"kind": "srq", "units": [y], "n": 1}],
        })
    for i, (x, y) in enumerate(ERQ, len(SRQ) + 1):
        secs.append({
            "id": f"C{i}", "label": f"{i}.", "part": "subjective", "type": "task", "base": "short", "style": "or",
            "title": "", "marks_each": 6, "given": 2, "attempt": 1,
            **({"head": "SECTION – C (Extended response questions: attempt all, each has a choice)"} if i == len(SRQ) + 1 else {}),
            "pick": [{"kind": "erq", "units": [x], "n": 1}, {"kind": "erq", "units": [y], "n": 1}],
        })
    total = 60 * 0.5 + sum(s["marks_each"] for s in secs[1:])
    assert total == 60, total
    assert sum(a + b for a, b in MCQ.values()) == 60 and sum(a for a, _ in MCQ.values()) == 40
    return {
        "subject": "computer", "label": "Computer Science", "class": 9, "total": 60, "strict_units": True,
        "time": {"objective_min": 80, "subjective_min": 100},
        "source": "FBISE Assessment Framework and Model Question Paper, Computer Science Grade IX, NCP 2022-23, Inclusive Scheme of Studies 2024, 50% MCQs & 50% Descriptive (notified 7 Aug 2026)",
        "chapters": [{"no": n, "name": t, "excluded": False} for n, t in CS9_UNITS],
        "sections": secs,
        "notes": "Section A: 60 MCQs (40 straight, 20 with a situation/scenario), 0.5 mark each, 1:20 hours. Section B: 6 questions of 3 marks, Section C: 2 questions of 6 marks, each question with an internal choice (OR), 1:40 hours. Only SLOs marked summative for theory are examined; lab SLOs are assessed in the separate Practical Based Assessment (PBA).",
    }


PH9_UNITS = [(1, "Physical Quantities and Measurement"), (2, "Kinematics"), (3, "Dynamics I"), (4, "Dynamics II"),
             (5, "Pressure and Deformation in Solids"), (6, "Work and Energy"), (7, "Density and Temperature"),
             (8, "Magnetism"), (9, "Nature of Science")]
# Physics SSC-I model paper ToS (MCQs 1-40 straight, 41-60 stimulus-based), mapped to NBF book chapters:
# Measurements 6/0, Kinematics 5/2, Dynamics I 7/4, Dynamics II 5/4 + Modern Physics (orbital speed, planetary data,
# NBF ch 4) 0/2, Pressure and Deformation 4/4, Work and Energy 6/0, Density and Temperature 3/0, Magnetism 1/4, Nature of Science 3/0.
PH9_MCQ = {1: (6, 0), 2: (5, 2), 3: (7, 4), 4: (5, 6), 5: (4, 4), 6: (6, 0), 7: (3, 0), 8: (1, 4), 9: (3, 0)}
PH9_SRQ = [(1, 3), (2, 5), (6, 5), (2, 8), (3, 7), (4, 3)]
PH9_ERQ = [(8, 4), (2, 6)]


def federal(subject, label, cls, units, mcq, srq, erq, source, notes, erq_note="", mcq_mark=0.5, n_mcq=60, n_straight=40, total=60,
            erq_mark=6, time=(80, 100), srq_mark=3):
    secs = [{
        "id": "A", "label": "", "part": "objective", "type": "task", "base": "mcq", "style": "mcq",
        "title": f"Choose the correct option. Each question carries {mcq_mark:g} mark.", "marks_each": mcq_mark,
        "given": n_mcq, "attempt": n_mcq, "head": "SECTION – A",
        "pick": [{"kind": "obj", "units": [u], "n": a} for u, (a, b) in mcq.items() if a]
              + [{"kind": "obj_s", "units": [u], "n": b} for u, (a, b) in mcq.items() if b],
    }]
    for i, (x, y) in enumerate(srq, 1):
        secs.append({
            "id": f"B{i}", "label": f"{i}.", "part": "subjective", "type": "task", "base": "short", "style": "or",
            "title": "", "marks_each": srq_mark, "given": 2, "attempt": 1,
            **({"head": "SECTION – B (Short response questions: attempt all, each has a choice)"} if i == 1 else {}),
            "pick": [{"kind": "srq", "units": [x], "n": 1}, {"kind": "srq", "units": [y], "n": 1}],
        })
    for i, (x, y) in enumerate(erq, len(srq) + 1):
        secs.append({
            "id": f"C{i}", "label": f"{i}.", "part": "subjective", "type": "task", "base": "short", "style": "or",
            "title": "", "marks_each": erq_mark[i - len(srq) - 1] if isinstance(erq_mark, list) else erq_mark, "given": 2, "attempt": 1,
            **({"head": f"SECTION – C (Extended response questions: attempt all, each has a choice{erq_note})"} if i == len(srq) + 1 else {}),
            "pick": [{"kind": "erq", "units": [x], "n": 1}, {"kind": "erq", "units": [y], "n": 1}],
        })
    assert sum(a + b for a, b in mcq.values()) == n_mcq and sum(a for a, _ in mcq.values()) == n_straight, mcq
    assert n_mcq * mcq_mark + sum(s["marks_each"] for s in secs[1:]) == total
    return {"subject": subject, "label": label, "class": cls, "total": total, "strict_units": True,
            "time": {"objective_min": time[0], "subjective_min": time[1]}, "source": source,
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in units], "sections": secs, "notes": notes}


def ph9():
    return federal("physics", "Physics", 9, PH9_UNITS, PH9_MCQ, PH9_SRQ, PH9_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Physics Grade IX, NCP 2022-23, 50% MCQs & 50% Descriptive",
                   "Section A: 60 MCQs (40 straight, 20 with a situation), 0.5 mark each, 1:20 hours. Section B: 6 questions of 3 marks, Section C: 2 questions of 6 marks (three parts of 2 marks), each question with an internal choice (OR), 1:40 hours. Lab-only SLOs (using vernier calipers, screw gauge, measuring cylinder, stopwatch; rounding off; least count; load-extension graphs) are assessed in the separate Practical Based Assessment.",
                   ", 2 + 2 + 2 marks")


CH9_UNITS = [(1, "Nature of Science in Chemistry"), (2, "Matter"), (3, "Atomic Structure"), (4, "Periodic Table and Periodicity of Properties"),
             (5, "Chemical Bonding"), (6, "Stoichiometry"), (7, "Electrochemistry"), (8, "Energetics"), (9, "Chemical Equilibrium"),
             (10, "Acids, Bases and Salts"), (11, "Environmental Chemistry - Air"), (12, "Environmental Chemistry - Water"),
             (13, "Organic Chemistry"), (14, "Hydrocarbons"), (15, "Biochemistry")]
# Chemistry SSC-I model paper ToS (60 MCQs: 40 straight, 20 stimulus); its content areas are the NBF units
# ("Group Properties and Elements" 2 MCQs is part of unit 4). Units 16-19 are formative / PBA only.
CH9_MCQ = {1: (0, 4), 2: (3, 4), 3: (5, 2), 4: (4, 2), 5: (2, 0), 6: (7, 0), 7: (4, 0), 8: (3, 0), 9: (1, 0), 10: (3, 0),
           11: (2, 4), 12: (0, 0), 13: (4, 4), 14: (1, 0), 15: (1, 0)}
CH9_SRQ = [(4, 2), (4, 7), (11, 15), (10, 12), (13, 9), (3, 1)]
CH9_ERQ = [(5, 14), (8, 6)]


def ch9():
    return federal("chemistry", "Chemistry", 9, CH9_UNITS, CH9_MCQ, CH9_SRQ, CH9_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Chemistry Grade IX, NCP 2022-23, 50% MCQs & 50% Descriptive",
                   "Section A: 60 MCQs (40 straight, 20 with a situation), 0.5 mark each, 1:20 hours. Section B: 6 questions of 3 marks, Section C: 2 questions of 6 marks, each question with an internal choice (OR), 1:40 hours. Units 16-19 (empirical data, separation techniques, qualitative analysis, chromatography) are formative or assessed in the Practical Based Assessment, so they are not in the theory paper.")


BIO9_UNITS = [(1, "The Science of Biology"), (2, "Biodiversity"), (3, "Cell"), (4, "Cell Cycle"), (5, "Tissues, Organs and Organ Systems"),
              (6, "Molecular Biology"), (7, "Metabolism"), (8, "Plant Physiology"), (9, "Plant Reproduction"), (10, "Evolution")]
# Biology SSC-I model paper ToS (MCQs 1-40 straight, 41-60 stimulus-based); its units are the NBF book units.
BIO9_MCQ = {1: (6, 0), 2: (4, 0), 3: (6, 0), 4: (6, 0), 5: (6, 0), 6: (7, 0), 7: (1, 8), 8: (2, 4), 9: (2, 4), 10: (0, 4)}
BIO9_SRQ = [(2, 9), (6, 1), (8, 1), (6, 10), (9, 4), (4, 7)]
BIO9_ERQ = [(5, 3), (7, 8)]


def bio9():
    return federal("biology", "Biology", 9, BIO9_UNITS, BIO9_MCQ, BIO9_SRQ, BIO9_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Biology Grade IX, NCP 2022-23, 50% MCQs & 50% Descriptive",
                   "Section A: 60 MCQs (40 straight, 20 with a situation), 0.5 mark each, 1:20 hours. Section B: 6 questions of 3 marks, Section C: 2 questions of 6 marks, each question with an internal choice (OR), 1:40 hours. Practical SLOs are assessed in the separate Practical Based Assessment.")


EN9_UNITS = [(1, "Reading: unseen passages"), (2, "Poetry: unseen stanzas"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def en9():
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head: d["head"] = head
        return d
    secs = [
        sec("A", "1.", "fmcq", [3], 15, 1, 15, 15, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 18, 1, 1, "passage", "Read the following passage carefully and answer any FIVE questions including Question No. (i). Question (i) carries 6 marks (summary 5 + title 1); the rest carry 3 marks each.", "SECTION – B"),
        sec("Q3a", "3. (a)", "fstanza", [2], 2, 3, 2, 1, "or", "Paraphrase any ONE of the following stanzas:"),
        sec("Q3b", "(b)", "fpoemq", [2], 2, 6, 2, 1, "or", "Read the following stanza carefully and answer the questions given at the end (2 marks each):"),
        sec("Q4a", "4. (a)", "ftrans", [3], 1, 4, 1, 1, "list", "Fill any FOUR of the blanks in the passage using appropriate transitional devices given in the bar."),
        sec("Q4b", "(b)", "fsent", [3], 8, 1, 8, 6, "list", "Attempt any SIX of the given sentences as per the direction given in the bracket."),
        sec("Q4c", "(c)", "punct", [3], 1, 3, 1, 1, "list", "Punctuate the following para/line(s). Spot at least six mistakes and rewrite after correcting them."),
        sec("Q5", "5.", "letter", [4], 2, 8, 2, 1, "or", "Write a letter on ONE of the following:", "SECTION – C"),
        sec("Q6", "6.", "paragraph", [4], 2, 6, 2, 1, "or", "Write a paragraph of about 80 to 100 words on any ONE of the following topics:"),
        sec("Q7", "7.", "dialogue", [4], 2, 6, 2, 1, "or", "Write a dialogue on ONE of the following (at least six sets of conversation; setting in brackets):"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "english", "label": "English", "class": 9, "total": 75, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "FBISE Assessment Framework and Model Question Paper, English (Compulsory) SSC-I, NCP 2022-23",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN9_UNITS], "sections": secs,
            "notes": "Total 75 marks. Section A: 15 MCQs (vocabulary and grammar), 20 minutes. Section B (40): unseen passage with summary and questions (18), stanza paraphrase (3) and stanza questions (6), transitional devices (4), sentences as directed (6), punctuation (3). Section C (20): formal letter (8), paragraph (6), dialogue (6). 2 hours 40 minutes. The paper is curriculum-based, not textbook-based: passages and stanzas are unseen."}


EN10_UNITS = [(1, "Reading: unseen passages"), (2, "Poetry: unseen extracts"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def en10():
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head: d["head"] = head
        return d
    secs = [
        sec("A", "1.", "fmcq", [3], 15, 1, 15, 15, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 18, 1, 1, "passage", "Read the following passage carefully and answer ALL the questions. Question (i) carries 6 marks (precis 5 + title 1); the rest carry 3 marks each. Attempt one option where a choice is given.", "SECTION – B"),
        sec("Q3a", "3. (A)", "fstanza", [2], 2, 3, 2, 1, "or", "Paraphrase any ONE of the following stanzas:"),
        sec("Q3b", "(B)", "fpoemq", [2], 2, 6, 2, 1, "or", "Read the following poetic extracts and answer the questions given at the end of any ONE (2 marks each):"),
        sec("Q4a", "4. (A)", "fmodal", [3], 1, 4, 1, 1, "list", "Fill in any FOUR of the six blanks with suitable modal auxiliaries using the hints given."),
        sec("Q4b", "(B)", "fadverb", [3], 1, 4, 1, 1, "list", "Rewrite any FOUR of the six sentences using suitable adverbs in place of the words in capitals."),
        sec("Q4c", "(C)", "fnarr", [3], 1, 4, 1, 1, "list", "Change the narration of the following paragraph."),
        sec("Q5", "5.", "narrative", [4], 3, 6, 3, 1, "or", "Write a narrative of about 100-125 words on ANY ONE of the following:", "SECTION – C"),
        sec("Q6", "6.", "fconj", [3], 1, 5, 1, 1, "list", "Fill in any FIVE of the six blanks using appropriate conjunctions from the bar."),
        sec("Q7", "7.", "essay", [4], 3, 10, 3, 1, "or", "Write a multi-paragraph informative/explanatory essay of about 200-250 words on ANY ONE of the following topics:"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "english", "label": "English", "class": 10, "total": 75, "strict_units": True,
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "FBISE Assessment Framework and Model Question Paper, English (Compulsory) SSC-II, NCP 2022-23 (2025)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN10_UNITS], "sections": secs,
            "notes": "Total 75 marks. Section A: 15 MCQs (mainly vocabulary and grammar), 20 minutes. Section B (39): unseen passage with precis and title (6) and four questions of 3 marks (18), stanza paraphrase (3), poetic extract questions (6), modal auxiliaries (4), adverbs (4), direct and indirect speech (4). Section C (21): narrative of 100-125 words (6), conjunctions in a passage (5), informative essay of 200-250 words (10). 2 hours 40 minutes. The paper is curriculum-based, not textbook-based: passages and extracts are unseen."}


EN12_UNITS = [(1, "Reading and Critical Thinking"), (2, "Poetry and Fiction"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def en12():
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head: d["head"] = head
        return d
    secs = [
        sec("A", "1.", "fmcq", [3], 20, 1, 20, 20, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 28, 1, 1, "passage", "Read the following passage carefully and answer ALL the questions. Question (i) carries 8 marks (summary 7 + title 1); the rest carry 4 marks each. Attempt one option where a choice is given.", "SECTION – B"),
        sec("Q3a", "3. A.", "fpoemq", [2], 2, 6, 2, 1, "or", "Read the following extracts and answer the questions given at the end of any ONE (2 marks each):"),
        sec("Q3b", "B.", "fiction", [2], 2, 6, 2, 1, "or", "Answer ANY ONE of the following questions in 90-120 words:"),
        sec("Q4", "4.", "essay", [4], 2, 12, 2, 1, "or", "Write an essay of 250-300 words on ANY ONE of the following topics, using the outline given:", "SECTION – C"),
        sec("Q5a", "5. A.", "edit", [4], 1, 6, 1, 1, "list", "Rewrite the following paragraph after correcting SIX errors (sentence structure, agreement, connectives, punctuation and spelling)."),
        sec("Q5b", "B.", "fprep", [3], 1, 6, 1, 1, "list", "Fill in the blanks using the prepositions / prepositional phrases given in the bar."),
        sec("Q5c", "C.", "fverb", [3], 8, 1, 8, 6, "list", "Attempt any SIX of the following. Choose the correct form of the verb / verbal given in brackets."),
        sec("Q6", "6.", "wordform", [3], 1, 5, 1, 1, "list", "Complete any FIVE blanks of the paragraph by changing the root word in brackets into the correct form."),
        sec("Q7", "7.", "ftrans", [3], 1, 5, 1, 1, "list", "Fill any FIVE of the blanks in the passage using appropriate transitional devices given in the bar."),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 12, "total": 100, "strict_units": True,
            "time": {"objective_min": 25, "subjective_min": 155},
            "source": "FBISE Assessment Framework and Model Question Paper, English (Compulsory) HSSC-II, NCP 2022-23",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN12_UNITS], "sections": secs,
            "notes": "Total 100 marks. Section A: 20 MCQs (parts of speech, phrases and sentences, vocabulary, figurative language, elements of fiction), 25 minutes. Section B (40): unseen passage (28: summary and title 8, four questions of 4 marks with internal choices, contextual meanings 4), poetic extract questions (6) and a fiction question (6). Section C (40): essay (12), editing (6), prepositions (6), verbs and tenses (6), word formation (5), transitional devices (5). 2 hours 35 minutes. Passages and extracts are unseen; poems are public domain."}


EN11_UNITS = [(1, "Reading and Critical Thinking"), (2, "Poetry and Drama"), (3, "Vocabulary and Grammar"), (4, "Writing")]


def en11():
    def sec(id, label, kind, units, n, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": kind, "units": units, "n": n}]}
        if head: d["head"] = head
        return d
    secs = [
        sec("A", "1.", "fmcq", [3], 20, 1, 20, 20, "mcq", "Choose the correct option. Each question carries 1 mark.", "SECTION – A", "objective", "mcq"),
        sec("Q2", "2.", "fpassage", [1], 1, 28, 1, 1, "passage", "Read the following passage carefully and answer the questions. Question (i) carries 8 marks (summary 7 + title 1); the rest carry 4 marks each. Attempt one option where a choice is given.", "SECTION – B"),
        sec("Q3a", "3. (a)", "fpoemq", [2], 2, 6, 2, 1, "or", "Read the following extracts and answer the questions given at the end of any ONE (2 marks each):"),
        sec("Q3b", "(b)", "drama", [2], 2, 6, 2, 1, "or", "Answer ANY ONE of the following questions:"),
        sec("Q4", "4.", "letter", [4], 2, 8, 2, 1, "or", "Write a job application or formal letter on ONE of the following:", "SECTION – C"),
        sec("Q5a", "5. (a)", "fidiom", [3], 8, 1, 8, 6, "list", "Choose the correct meaning of any SIX of the following idioms."),
        sec("Q5b", "(b)", "fnarr", [3], 1, 6, 1, 1, "list", "Change the narration of the following paragraph (six changes)."),
        sec("Q5c", "(c)", "punct", [3], 1, 4, 1, 1, "list", "Punctuate the following passage and use capital letters where needed (eight errors, ½ mark each)."),
        sec("Q6", "6.", "report", [4], 2, 8, 2, 1, "or", "Write a report on ONE of the following:"),
        sec("Q7", "7.", "paragraph", [4], 2, 8, 2, 1, "or", "Write a paragraph of about 100-120 words on ONE of the following topics:"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "english", "label": "English", "class": 11, "total": 100, "strict_units": True,
            "time": {"objective_min": 25, "subjective_min": 155},
            "source": "FBISE Assessment Framework and Model Question Paper, English (Compulsory) HSSC-I, NCP 2022-23",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in EN11_UNITS], "sections": secs,
            "notes": "Total 100 marks. Section A: 20 MCQs (grammar, literary terms, vocabulary), 25 minutes. Section B (40): unseen passage (28) and poetic extract (6) or drama/story question (6). Section C (40): job application or formal letter (8), idioms (6), narration (6), punctuation (4), report (8), paragraph (8). 2 hours 35 minutes. Passages and extracts are unseen; poems are public domain."}


UR9_UNITS = [(1, "نثر (غیر درسی عبارات)"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def ur9():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    secs = [
        sec("A", "۱۔", [("umcq", [3], 15)], 1, 15, 15, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 16, 1, 1, "passage", "درج ذیل عبارت کو فہم کے ساتھ پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیں۔ (ہر سوال کے دو نمبر)", "حصہ دوم"),
        sec("Q2b", "(ب)", [("upoemq", [2], 1)], 10, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیے۔ (ہر سوال کے دو نمبر)"),
        sec("Q2c", "(ج)", [("ugram", [3], 4)], 2, 4, 4, "list", "درج ذیل اجزا کے جوابات لکھیں۔"),
        sec("Q3", "۳۔", [("unasr", [1], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی تشریح کریں۔", "حصہ سوم"),
        sec("Q4", "۴۔", [("unazm", [2], 2)], 5, 2, 1, "or", "درج ذیل نظمیہ اشعار کو غور سے پڑھ کر کسی ایک جز کی تشریح کریں۔"),
        sec("Q5", "۵۔", [("ughazal", [2], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک غزلیہ جز کی تشریح کیجیے۔"),
        sec("Q6", "۶۔", [("aapbeeti", [4], 1), ("roodad", [4], 1)], 6, 2, 1, "or", ""),
        sec("Q7", "۷۔", [("umazmoon", [4], 1), ("email", [4], 1)], 5, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "urdu", "label": "Urdu", "class": 9, "total": 75, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "FBISE Assessment Framework and Model Question Paper, Urdu (Compulsory) SSC-I, NCP 2022-23",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR9_UNITS], "sections": secs,
            "notes": "Total 75 marks. Part I: 15 MCQs (grammar, literary terms, genres), 20 minutes. Part II (34): unseen prose passage with 8 questions (16), verses with 5 questions (10), 4 grammar/literary questions (8). Part III (26): explanation of one prose extract (5), one nazm extract (5) and one ghazal extract (5), aap beeti or roodad (6), essay or e-mail (5). 2 hours 40 minutes. The paper is SLO-based: the texts are unseen, not from textbook lessons. Paper prints in Urdu."}


UR_H_UNITS = [(1, "نثر (غیر درسی عبارات)"), (2, "نظم و غزل"), (3, "قواعد و ادبی اصطلاحات"), (4, "تحریر")]


def _ur_sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
    d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
         "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
    if head: d["head"] = head
    return d


def ur10():
    sec = _ur_sec
    secs = [
        sec("A", "۱۔", [("umcq", [3], 15)], 1, 15, 15, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 16, 1, 1, "passage", "درج ذیل عبارت کو فہم کے ساتھ پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیں۔ (ہر سوال کے دو نمبر)", "حصہ دوم"),
        sec("Q2b", "(ب)", [("upoemq", [2], 1)], 10, 1, 1, "passage", "درج ذیل اشعار کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیے۔ (ہر سوال کے دو نمبر)"),
        sec("Q2c", "(ج)", [("ugram", [3], 4)], 2, 4, 4, "list", "درج ذیل اجزا کے جوابات لکھیں۔"),
        sec("Q3", "۳۔", [("unasr", [1], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی تشریح کریں۔", "حصہ سوم"),
        sec("Q4", "۴۔", [("unazm", [2], 2)], 5, 2, 1, "or", "درج ذیل نظمیہ اشعار کو غور سے پڑھ کر کسی ایک جز کی تشریح کریں۔"),
        sec("Q5", "۵۔", [("ughazal", [2], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک غزلیہ جز کی تشریح کیجیے۔"),
        sec("Q6", "۶۔", [("khat", [4], 1), ("darkhwast", [4], 1)], 6, 2, 1, "or", ""),
        sec("Q7", "۷۔", [("umazmoon", [4], 1), ("kahani", [4], 1)], 5, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 75
    return {"subject": "urdu", "label": "Urdu", "class": 10, "total": 75, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 20, "subjective_min": 160},
            "source": "FBISE Urdu (Compulsory) SSC-II, NCP 2022-23; format of the SSC-I Assessment Framework model paper",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_H_UNITS], "sections": secs,
            "notes": "Total 75 marks. The Urdu text of the SSC-II model paper PDF could not be read (embedded Urdu font without a text layer), so the paper follows the SSC-I model paper format of the same NCP framework: Part I 15 MCQs, 20 minutes; Part II: unseen passage with 8 questions (16), verses with 5 questions (10), 4 grammar/literary questions (8); Part III: explanation of one prose, one nazm and one ghazal extract (5 each), letter or application (6), essay or story (5). 2 hours 40 minutes. Texts are unseen. Paper prints in Urdu."}


def ur11():
    sec = _ur_sec
    secs = [
        sec("A", "۱۔", [("umcq", [3], 20)], 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 24, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیں۔ (ہر سوال کے چار نمبر)", "حصہ دوم"),
        sec("Q2b", "(ب)", [("upoemq", [2], 1)], 12, 1, 1, "passage", "درج ذیل نظمیہ اشعار کو غور سے پڑھیں اور سوالات کے جوابات لکھیے۔ (ہر سوال کے چار نمبر)"),
        sec("Q2c", "(ج)", [("ughazq", [2], 1)], 4, 1, 1, "passage", "درج ذیل غزلیہ اشعار پڑھ کر سوالات کے جوابات لکھیے۔ (ہر سوال کے دو نمبر)"),
        sec("Q2d", "(د)", [("ugram", [3], 4)], 2, 4, 4, "list", "درج ذیل اجزا کے جوابات لکھیں۔"),
        sec("Q3", "۳۔", [("unasr", [1], 2)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی تشریح کریں۔", "حصہ سوم"),
        sec("Q4", "۴۔", [("unazm", [2], 2)], 7, 2, 1, "or", "درج ذیل نظمیہ اشعار میں سے کسی ایک جز کی تشریح کریں۔ نظم کا عنوان اور شاعر کا نام بھی لکھیے۔"),
        sec("Q5", "۵۔", [("ughazal", [2], 1)], 9, 1, 1, "passage", "درج ذیل غزلیہ اشعار کی تشریح کیجیے۔ (ہر شعر کے تین نمبر)"),
        sec("Q6", "۶۔", [("darkhwast", [4], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر درخواست لکھیے۔"),
        sec("Q7", "۷۔", [("urapat", [4], 2)], 5, 2, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر رپورٹ لکھیے۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 11, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 25, "subjective_min": 155},
            "source": "FBISE Model Question Paper, Urdu (Compulsory) HSSC-I (SLO-based)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_H_UNITS], "sections": secs,
            "notes": "Total 100 marks, 3 hours (25 minutes for Section A assumed). Section A: 20 MCQs on grammar, literary terms and genres. Section B (48): unseen prose passage with 6 questions of 4 marks (24), nazm verses with 3 questions of 4 marks (12), ghazal verses with 2 questions of 2 marks (4), 4 grammar/literary questions of 2 marks (8). Section C (32): explanation of one prose extract (6), one nazm extract (7), three ghazal couplets (9), an application (5) and a report (5), each writing task with a choice. The texts are unseen, not from textbook lessons; the marks split was read from a scanned model paper and may differ slightly. Paper prints in Urdu."}


def ur12():
    sec = _ur_sec
    secs = [
        sec("A", "۱۔", [("umcq", [3], 20)], 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "۲۔ (الف)", [("upassage", [1], 1)], 18, 1, 1, "passage", "درج ذیل عبارت کو غور سے پڑھیں اور نیچے دیے گئے سوالات کے جوابات لکھیں۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        sec("Q2b", "(ب)", [("upoemq", [2], 1)], 9, 1, 1, "passage", "درج ذیل نظمیہ اشعار کو غور سے پڑھیں اور سوالات کے جوابات لکھیے۔ (ہر سوال کے تین نمبر)"),
        sec("Q2c", "(ج)", [("ughazq", [2], 1)], 6, 1, 1, "passage", "درج ذیل غزلیہ اشعار پڑھ کر سوالات کے جوابات لکھیے۔ (ہر سوال کے تین نمبر)"),
        sec("Q2d", "(د)", [("ugram", [3], 3)], 2, 3, 3, "list", "درج ذیل اجزا کے جوابات لکھیں۔"),
        sec("Q3", "۳۔", [("unasr", [1], 2)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک عبارت کی تشریح کریں۔", "حصہ سوم"),
        sec("Q4", "۴۔", [("unazm", [2], 2)], 6, 2, 1, "or", "درج ذیل نظمیہ اشعار میں سے کسی ایک جز کی تشریح کریں۔ نظم کا عنوان اور شاعر کا نام بھی لکھیے۔"),
        sec("Q5", "۵۔", [("ughazal", [2], 1)], 9, 1, 1, "passage", "درج ذیل غزلیہ اشعار کی تشریح کیجیے۔ (ہر شعر کے تین نمبر)"),
        sec("Q6", "۶۔", [("khat", [4], 2)], 8, 2, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر خط / ای میل / دعوت نامہ لکھیے۔"),
        sec("Q7", "۷۔", [("umazmoon", [4], 3)], 12, 3, 1, "or", "درج ذیل میں سے کسی ایک موضوع پر مضمون تحریر کیجیے۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "urdu", "label": "Urdu", "class": 12, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 25, "subjective_min": 155},
            "source": "FBISE Model Question Paper, Urdu (Compulsory) HSSC-II (SLO-based)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in UR_H_UNITS], "sections": secs,
            "notes": "Total 100 marks, 3 hours (the split between Section A and the rest is not stated; 25 + 155 minutes assumed). Section A: 20 MCQs. Section B (39): unseen prose passage with 6 questions of 3 marks (18), nazm verses with 3 questions (9), ghazal verses with 2 questions (6), 3 grammar/literary questions of 2 marks (6). Section C (41): explanation of one prose extract (6), one nazm extract (6), three ghazal couplets (9), a letter / e-mail / invitation with a choice (8) and an essay on one of three topics (12). The texts are unseen. Paper prints in Urdu."}


IS9_UNITS = [(1, "قرآن مجید"), (2, "حدیث و سنت"), (3, "سیرتِ طیبہ"), (4, "ایمانیات و عبادات"), (5, "اخلاق و آداب"), (6, "احکام و معاملات"),
             (7, "سیرتِ صحابہ و صحابیات"), (8, "اسلامی تعلیمات اور عصرِ حاضر"), (9, "مشاہیرِ اسلام")]


def is9():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    mcq = [("imcq", [u], n) for u, n in {1: 3, 2: 2, 3: 3, 4: 3, 5: 2, 6: 2, 7: 2, 8: 1, 9: 2}.items()]
    srq = [("isrq", [u], n) for u, n in {1: 1, 2: 1, 3: 2, 4: 2, 5: 1, 6: 2, 7: 1, 8: 1, 9: 1}.items()]
    secs = [
        sec("A", "سوال نمبر ۱:", mcq, 1, 20, 20, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2", "سوال نمبر ۲:", srq, 3, 12, 12, "list", "تمام سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        sec("Q3", "سوال نمبر ۳:", [("ierq", [4], 1), ("ierq", [8, 1], 1)], 10, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("ierq", [3], 1), ("ierq", [5, 6], 1)], 10, 2, 1, "or", ""),
        sec("Q5", "سوال نمبر ۵:", [("ierq", [7], 1), ("ierq", [9, 6, 1], 1)], 10, 2, 1, "or", ""),
        sec("Q6a", "سوال نمبر ۶: (الف)", [("ihadith", [2], 1)], 7, 1, 1, "passage", "درج ذیل حدیثِ مبارکہ کو غور سے پڑھیں اور سوالات کے جوابات دیں۔", "حصہ چہارم"),
        sec("Q6b", "(ب)", [("ihadith", [2], 1)], 7, 1, 1, "passage", "درج ذیل حدیثِ مبارکہ کو غور سے پڑھیں اور سوالات کے جوابات دیں۔"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 100
    return {"subject": "islamiat", "label": "Islamiat", "class": 9, "total": 100, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 30, "subjective_min": 150},
            "source": "FBISE Assessment Framework and Model Question Paper, Islamiyat (Compulsory) SSC-I, NCP 2022-23, Inclusive Scheme of Studies 2024",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in IS9_UNITS], "sections": secs,
            "notes": "Total 100 marks, 3 hours (the split between Section A and the rest is not stated; 30 + 150 minutes assumed). Section A: 20 MCQs. Section B: 12 short response questions of 3 marks. Section C: 3 extended response questions of 10 marks, each with an internal choice. Section D: two ahadith with translation, explanation and practical application (2 + 3 + 2). Islamiyat is examined only at SSC-I (100 marks) in the Inclusive Scheme of Studies 2024; the paper is SLO-based. Paper prints in Urdu."}


IS11_UNITS = [(1, "قرآن مجید"), (2, "ایمانیات و عبادات"), (3, "سیرتِ طیبہ"), (4, "اخلاق و آداب"), (5, "حسنِ معاملات و معاشرت"),
              (6, "اسلام کے رسوم و شعائر"), (7, "اسلام اور عصرِ حاضر کے تقاضے")]


def is11():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    mcq = [("imcq", [u], n) for u, n in {1: 3, 2: 3, 3: 1, 4: 1, 5: 1, 7: 1}.items()]
    srq = [("isrq", [u], n) for u, n in {2: 2, 3: 1, 4: 1, 5: 1, 6: 1}.items()]
    secs = [
        sec("A", "سوال نمبر ۱:", mcq, 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2", "سوال نمبر ۲:", srq, 3, 6, 6, "list", "تمام سوالات کے مختصر جوابات تحریر کیجیے۔ (ہر سوال کے تین نمبر)", "حصہ دوم"),
        sec("Q3", "سوال نمبر ۳:", [("ierq", [3], 1), ("ierq", [2], 1)], 8, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("ierq", [4], 1), ("ierq", [7], 1)], 8, 2, 1, "or", ""),
        sec("Q5", "سوال نمبر ۵:", [("iquran", [1], 2)], 6, 2, 1, "or", "درج ذیل میں سے کسی ایک آیت / حدیث کا ترجمہ اور تشریح کیجیے۔ (۲ + ۴)"),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "islamiat", "label": "Islamiat", "class": 11, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "FBISE Assessment Framework and Model Question Paper, Islamiyat (Compulsory) HSSC-I, Inclusive Scheme of Studies 2024",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in IS11_UNITS], "sections": secs,
            "notes": "Total 50 marks. Section A: 10 MCQs. Section B: 6 short questions of 3 marks. Section C: two extended questions of 8 marks (Seerat or Iman/Ibadat; Akhlaq or Islam and the present age), each with an internal choice, and a Quran/Hadith passage for translation and explanation (2 + 4). The marks of Q3 and Q4 and the time split (15 + 135 minutes) are read from a partly illegible model paper and should be checked. Paper prints in Urdu."}


TQ9_UNITS = [(1, "سورۃ مریم"), (2, "سورۃ طٰہٰ"), (3, "سورۃ الانبیاء"), (4, "سورۃ الحج"), (5, "سورۃ الفرقان"), (6, "سورۃ الشعراء"),
             (7, "سورۃ النمل"), (8, "سورۃ القصص"), (9, "سورۃ العنکبوت"), (10, "سورۃ الروم"), (11, "سورۃ لقمان"), (12, "سورۃ السجدہ"),
             (13, "سورۃ سبا"), (14, "سورۃ فاطر"), (15, "سورۃ یٰسٓ"), (16, "سورۃ صٓ"), (17, "سورۃ الاحقاف")]


TQ10_UNITS = [(1, "سورۃ الانعام"), (2, "سورۃ الاعراف"), (3, "سورۃ یونس"), (4, "سورۃ ہود"), (5, "سورۃ الرعد"), (6, "سورۃ ابراہیم"),
              (7, "سورۃ الحجر"), (8, "سورۃ النحل"), (9, "سورۃ بنی اسرائیل"), (10, "سورۃ الکہف"), (11, "سورۃ المؤمنون"), (12, "سورۃ الزمر"),
              (13, "سورۃ المؤمن (غافر)"), (14, "سورۃ حٰمٓ السجدہ (فصلت)"), (15, "سورۃ الشوریٰ")]


def tq10():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    all_ = list(range(1, 16))
    secs = [
        sec("A", "سوال نمبر ۱:", [("tmcq", all_, 10)], 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "سوال نمبر ۲: (الف)", [("tsq", all_, 10)], 2, 10, 5, "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے مختصر جوابات لکھیں۔", "حصہ دوم"),
        sec("Q2b", "(ب)", [("tlafz", all_, 5)], 1, 5, 5, "list", "درج ذیل قرآنی الفاظ کے معانی لکھیں۔"),
        sec("Q2c", "(ج)", [("tayat", all_, 3)], 3, 3, 3, "list", "درج ذیل آیات کا ترجمہ کریں اور مختصر وضاحت لکھیں۔"),
        sec("Q3", "سوال نمبر ۳:", [("terq", list(range(1, 9)), 1), ("terq", list(range(1, 9)), 1)], 8, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("terq", list(range(9, 16)), 1), ("terq", list(range(9, 16)), 1)], 8, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "tarjuma", "label": "Tarjuma-tul-Quran", "class": 10, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "FBISE Translation of the Holy Quran SSC-II, Inclusive Scheme of Studies 2024 (Grade X surahs from the FBISE Scheme of Studies)",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in TQ10_UNITS], "sections": secs,
            "notes": "Total 50 marks, 2 hours 30 minutes (Section A 15 minutes), the same structure as SSC-I and HSSC: 10 MCQs; 5 of 10 short questions (10), 5 word meanings (5), translation and explanation of 3 ayaat (9); two extended questions of 8 marks with an internal choice (Q3 from Al-An'am to An-Nahl, Q4 from Bani Isra'il to Ash-Shura). 15 prescribed surahs, Al-An'am to Ash-Shura. The Urdu text of the SSC-II model paper PDF could not be read, so the structure follows the SSC-I/HSSC model papers. Paper prints in Urdu."}


def tq9():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    all_ = list(range(1, 18))
    prophets = [1, 2, 3, 6, 7, 8, 16]
    others = [4, 5, 9, 10, 11, 13, 15, 17]
    secs = [
        sec("A", "سوال نمبر ۱:", [("tmcq", all_, 10)], 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "سوال نمبر ۲: (الف)", [("tsq", all_, 10)], 2, 10, 5, "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے مختصر جوابات لکھیں۔", "حصہ دوم"),
        sec("Q2b", "(ب)", [("tlafz", all_, 5)], 1, 5, 5, "list", "درج ذیل قرآنی الفاظ کے معانی لکھیں۔"),
        sec("Q2c", "(ج)", [("tayat", all_, 3)], 3, 3, 3, "list", "درج ذیل آیات کا ترجمہ کریں اور مختصر وضاحت لکھیں۔"),
        sec("Q3", "سوال نمبر ۳:", [("terq", prophets, 1), ("terq", prophets, 1)], 8, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("terq", others, 1), ("terq", others, 1)], 8, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "tarjuma", "label": "Tarjuma-tul-Quran", "class": 9, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "FBISE Assessment Framework and Model Question Paper, Translation of the Holy Quran SSC-I, Inclusive Scheme of Studies 2024",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in TQ9_UNITS], "sections": secs,
            "notes": "Total 50 marks, 2 hours 30 minutes (Section A 15 minutes). Section A: 10 MCQs. Section B (24): 5 short questions of 2 marks (each with a choice in the model paper; here any 5 of 10), 5 Quranic word meanings (5), translation and explanation of 3 ayaat (9). Section C (16): two extended questions of 8 marks, each with an internal choice. 17 prescribed surahs: Maryam to Al-Ahqaf. Paper prints in Urdu."}


TQ12_UNITS = [(1, "سورۃ النساء"), (2, "سورۃ المائدہ"), (3, "سورۃ النور"), (4, "سورۃ الاحزاب"), (5, "سورۃ محمد"), (6, "سورۃ الفتح"),
              (7, "سورۃ الحجرات"), (8, "سورۃ الحدید"), (9, "سورۃ المجادلہ"), (10, "سورۃ الحشر"), (11, "سورۃ الممتحنہ"), (12, "سورۃ الصف"),
              (13, "سورۃ الجمعہ"), (14, "سورۃ المنافقون"), (15, "سورۃ التغابن"), (16, "سورۃ الطلاق"), (17, "سورۃ التحریم")]


def tq12():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    all_ = list(range(1, 18))
    first = list(range(1, 9))     # An-Nisa to Al-Hadid
    second = list(range(9, 18))   # Al-Mujadilah to At-Tahrim
    secs = [
        sec("A", "سوال نمبر ۱:", [("tmcq", all_, 10)], 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "سوال نمبر ۲: (الف)", [("tsq", all_, 10)], 2, 10, 5, "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے مختصر جوابات لکھیں۔", "حصہ دوم"),
        sec("Q2b", "(ب)", [("tlafz", all_, 5)], 1, 5, 5, "list", "درج ذیل قرآنی الفاظ کے معانی لکھیں۔"),
        sec("Q2c", "(ج)", [("tayat", all_, 3)], 3, 3, 3, "list", "درج ذیل آیات کا ترجمہ کریں اور مختصر وضاحت لکھیں۔"),
        sec("Q3", "سوال نمبر ۳:", [("terq", first, 1), ("terq", first, 1)], 8, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("terq", second, 1), ("terq", second, 1)], 8, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "tarjuma", "label": "Tarjuma-tul-Quran", "class": 12, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "FBISE Assessment Framework and Model Question Paper, Translation of the Holy Quran HSSC-II, Inclusive Scheme of Studies 2024",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in TQ12_UNITS], "sections": secs,
            "notes": "Total 50 marks, 2 hours 30 minutes (Section A 15 minutes). Section A: 10 MCQs. Section B (24): 5 short questions of 2 marks (each with a choice in the model paper; here any 5 of 10), 5 Quranic word meanings (5), translation and explanation of 3 ayaat (9). Section C (16): two extended questions of 8 marks, each with an internal choice. 17 prescribed surahs: An-Nisa to At-Tahrim. Q3 draws from An-Nisa to Al-Hadid, Q4 from Al-Mujadilah to At-Tahrim. Paper prints in Urdu."}


CS12_UNITS = [(1, "Computer Systems"), (2, "Computational Thinking and Algorithms"), (3, "Programming Fundamentals"), (4, "Data and Analysis"),
              (5, "Applications of Computer Science"), (6, "Impacts of Computing"), (7, "Digital Literacy"), (8, "Entrepreneurship in the Digital Age")]
# HSSC-II model paper (FBISE AF 2025): 13 MCQs x 1, 14 SRQs x 3 (each with an OR), 4 ERQs x 5 (each with an OR); units = AF domains A-H.
CS12_MCQ = {1: (2, 0), 2: (2, 0), 3: (1, 0), 4: (2, 0), 5: (2, 0), 6: (1, 0), 7: (2, 0), 8: (1, 0)}
CS12_SRQ = [(1, 4), (2, 6), (2, 1), (4, 6), (1, 6), (3, 3), (1, 4), (1, 2), (2, 3), (2, 7), (6, 2), (7, 5), (5, 4), (5, 1)]
CS12_ERQ = [(1, 8), (4, 6), (5, 7), (3, 2)]


def cs12():
    return federal("computer", "Computer Science", 12, CS12_UNITS, CS12_MCQ, CS12_SRQ, CS12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Computer Science HSSC-II, NCP 2022-23",
                   "Theory 75 marks. Section A: 13 MCQs of 1 mark, 20 minutes. Section B: 14 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 5 marks, each with an internal choice. 2 hours 40 minutes for B and C. Units are the Assessment Framework domains A-H. Lab SLOs (nested lists, debugging, MVP testing) are in the Practical Based Assessment.",
                   mcq_mark=1, n_mcq=13, n_straight=13, total=75, erq_mark=5, time=(20, 160))


CS10_UNITS = [(1, "Computer Systems"), (2, "Computational Thinking and Algorithms"), (3, "Programming Fundamentals"), (4, "Data and Analysis"),
              (5, "Applications of Computer Science"), (6, "Impacts of Computing"), (7, "Digital Literacy"), (8, "Entrepreneurship")]
# Computer Science SSC-II model paper (2025 AF) alignment: MCQs A3 B2 D2 E2 F2 G1 H1; SRQ first choices A A D C A D B B D D E
# (second choices from the question topics); ERQs Q3 A/G, Q4 B/C, Q5 E/F, Q6 D/H.
CS10_MCQ = {1: (3, 0), 2: (2, 0), 3: (0, 0), 4: (2, 0), 5: (2, 0), 6: (2, 0), 7: (1, 0), 8: (1, 0)}
CS10_SRQ = [(1, 4), (1, 2), (4, 1), (3, 1), (1, 5), (4, 6), (2, 3), (2, 7), (4, 6), (4, 6), (5, 6)]
CS10_ERQ = [(1, 7), (2, 3), (5, 6), (4, 8)]


def cs10():
    return federal("computer", "Computer Science", 10, CS10_UNITS, CS10_MCQ, CS10_SRQ, CS10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Computer Science SSC-II, NCP 2022-23 (2025)",
                   "Theory 55 marks. Section A: 13 MCQs of 1 mark, 20 minutes. Section B: 11 short response questions of 2 marks, each with an internal choice (OR). Section C: 4 extended response questions of 5 marks, each with an internal choice. 2 hours 40 minutes for B and C. Units are the Assessment Framework domains A-H. This is the 2027 SSC-II pattern for students who took SSC-I under the old pattern; the 50% MCQ pattern applies to SSC-II only for students who took SSC-I under it.",
                   mcq_mark=1, n_mcq=13, n_straight=13, total=55, erq_mark=5, time=(20, 160), srq_mark=2)


PH10_UNITS = [(1, "Heat Capacity and Heat Transfer"), (2, "Thermal Expansion and Change of State"), (3, "Waves"), (4, "Sound"), (5, "Optics"),
              (6, "Electrostatics"), (7, "Current Electricity"), (8, "Electric Circuits"), (9, "Electronics"), (10, "Electromagnetism"),
              (11, "Electromagnetic Waves"), (12, "Nuclear Physics")]
# Physics SSC-II model paper (2025 AF): units = its 12 ToS content areas; MCQs, SRQ OR-pairs and ERQ OR-pairs follow the model paper questions.
PH10_MCQ = {1: (1, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (1, 0), 6: (1, 0), 7: (1, 0), 8: (0, 0), 9: (1, 0), 10: (2, 0), 11: (1, 0), 12: (1, 0)}
PH10_SRQ = [(12, 1), (6, 9), (3, 8), (7, 5), (10, 7), (10, 2), (4, 6), (11, 7), (12, 5), (5, 3), (2, 5)]
PH10_ERQ = [(1, 12), (4, 5), (2, 8), (10, 9)]


def ph10():
    return federal("physics", "Physics", 10, PH10_UNITS, PH10_MCQ, PH10_SRQ, PH10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Physics SSC-II, NCP 2022-23 (2025)",
                   "Theory 65 marks. Section A: 12 MCQs of 1 mark, 20 minutes. Section B: 11 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 5 marks, each with an internal choice. 2 hours 40 minutes for B and C. Units are the 12 content areas of the model paper's Table of Specification. PBA-only SLOs are not in the theory paper. This is the 2027 SSC-II pattern for students who took SSC-I under the old pattern.",
                   mcq_mark=1, n_mcq=12, n_straight=12, total=65, erq_mark=5, time=(20, 160))


CH10_UNITS = [(1, "History of Chemistry"), (2, "Matter"), (3, "Stoichiometry"), (4, "Electrochemistry"), (5, "Kinetics"), (6, "Salts"),
              (7, "Nitrogen, Sulphur and Metals"), (8, "Oxides"), (9, "Basics of Organic Chemistry"), (10, "Hydrocarbons"),
              (11, "Hydroxy Compounds"), (12, "Carbonyl Compounds"), (13, "Polymers"), (14, "Biochemistry and Energy")]
# Chemistry SSC-II model paper (2025 AF): units = its 14 ToS content domains; Section C is Q3 (4), Q4 (6), Q5 (6), Q6 (4).
CH10_MCQ = {1: (1, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (1, 0), 6: (1, 0), 7: (1, 0), 8: (1, 0), 9: (1, 0), 10: (1, 0),
            11: (0, 0), 12: (1, 0), 13: (0, 0), 14: (1, 0)}
CH10_SRQ = [(4, 3), (7, 3), (3, 9), (13, 14), (7, 4), (12, 6), (2, 8), (10, 11), (8, 14), (14, 11), (4, 2)]
CH10_ERQ = [(9, 7), (3, 6), (5, 7), (4, 13)]


def ch10():
    return federal("chemistry", "Chemistry", 10, CH10_UNITS, CH10_MCQ, CH10_SRQ, CH10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Chemistry SSC-II, NCP 2022-23 (2025)",
                   "Theory 65 marks. Section A: 12 MCQs of 1 mark, 20 minutes. Section B: 11 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions (4, 6, 6 and 4 marks), each with an internal choice. 2 hours 40 minutes for B and C. Units are the 14 content domains of the model paper's Table of Specification; lab and practical skills (domain G) are assessed in the PBA. This is the 2027 SSC-II pattern for students who took SSC-I under the old pattern.",
                   mcq_mark=1, n_mcq=12, n_straight=12, total=65, erq_mark=[4, 6, 6, 4], time=(20, 160))


BIO10_UNITS = [(1, "Coordination"), (2, "Reproduction"), (3, "Inheritance"), (4, "Diseases"), (5, "Immunity"), (6, "Biotechnology"),
               (7, "Biostatistics and Data Analysis"), (8, "Digestive System"), (9, "Circulatory System"), (10, "Respiratory System"),
               (11, "Urinary System")]
# Biology SSC-II model paper (2025 AF): units = its 11 ToS chapters; questions follow the model paper.
BIO10_MCQ = {1: (3, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (0, 0), 6: (1, 0), 7: (1, 0), 8: (1, 0), 9: (1, 0), 10: (1, 0), 11: (1, 0)}
BIO10_SRQ = [(8, 11), (9, 3), (10, 4), (1, 1), (9, 1), (2, 8), (3, 4), (5, 6), (7, 2), (5, 10), (9, 6)]
BIO10_ERQ = [(9, 11), (8, 3), (6, 10), (1, 7)]


def bio10():
    return federal("biology", "Biology", 10, BIO10_UNITS, BIO10_MCQ, BIO10_SRQ, BIO10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Biology SSC-II, NCP 2022-23 (2025)",
                   "Theory 65 marks. Section A: 12 MCQs of 1 mark, 20 minutes. Section B: 11 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 5 marks, each with an internal choice. 2 hours 40 minutes for B and C. Units are the 11 chapters of the model paper's Table of Specification; practical SLOs are in the PBA. This is the 2027 SSC-II pattern for students who took SSC-I under the old pattern.",
                   mcq_mark=1, n_mcq=12, n_straight=12, total=65, erq_mark=5, time=(20, 160))


M10_UNITS = [(1, "Complex Numbers"), (2, "Quadratic Equations and Inequalities"), (3, "Matrices and Determinants"),
             (4, "Functions and Absolute Value"), (5, "Rational Expressions and Equations"), (6, "Linear Inequalities and Graphs of Functions"),
             (7, "Vectors"), (8, "Trigonometry"), (9, "Circles: Chords, Arcs and Tangents"), (10, "Practical Geometry of Circles"),
             (11, "Statistics and Probability")]
# Mathematics SSC-II model paper (2025 AF): MCQs A8 B5 C2; SRQ OR-pairs and ERQ OR-pairs follow the model paper questions.
M10_MCQ = {1: (2, 0), 2: (2, 0), 3: (1, 0), 4: (1, 0), 5: (1, 0), 6: (1, 0), 7: (1, 0), 8: (1, 0), 9: (2, 0), 10: (1, 0), 11: (2, 0)}
M10_SRQ = [(1, 2), (3, 1), (4, 5), (2, 6), (6, 7), (7, 4), (8, 9), (11, 5), (9, 10)]
M10_ERQ = [(2, 1), (7, 11), (6, 10)]


def m10():
    return federal("mathematics", "Mathematics", 10, M10_UNITS, M10_MCQ, M10_SRQ, M10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Mathematics SSC-II, NCP 2022-23 (2025)",
                   "Total 75 marks. Section A: 15 MCQs of 1 mark, 20 minutes. Section B: 9 short response questions of 4 marks, each with an internal choice (OR). Section C: 3 extended response questions of 8 marks, each with an internal choice. 2 hours 40 minutes for B and C. Units group the Assessment Framework SLOs (domains A Numbers and Algebra, B Geometry, C Information Handling). This is the 2027 SSC-II pattern for students who took SSC-I under the old pattern.",
                   mcq_mark=1, n_mcq=15, n_straight=15, total=75, erq_mark=8, time=(20, 160), srq_mark=4)


PS10_UNITS = [(1, "History of Pakistan"), (2, "Geography of Pakistan"), (3, "Resources and Economic Development"),
              (4, "Cultural Diversity in Pakistan"), (5, "Constitution of Pakistan"), (6, "Pakistan and International Affairs")]
# Pakistan Studies SSC-II model paper (2026-27): MCQs A2 B2 C1 D8 E6 F1; SRQ and ERQ OR-pairs follow its alignment chart.
PS10_MCQ = {1: (2, 0), 2: (2, 0), 3: (1, 0), 4: (8, 0), 5: (6, 0), 6: (1, 0)}
PS10_SRQ = [(1, 6), (6, 2), (5, 3), (1, 4), (2, 6), (3, 6), (1, 3), (2, 4), (3, 5), (3, 6)]
PS10_ERQ = [(3, 6), (5, 2), (1, 4)]


def ps10():
    return federal("pakstudies", "Pakistan Studies", 10, PS10_UNITS, PS10_MCQ, PS10_SRQ, PS10_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Pakistan Studies SSC-II, NCP 2022-23, Scheme of Studies 2024",
                   "Total 100 marks (SLOs of SSC-I and SSC-II). Section A: 20 MCQs of 1 mark, 25 minutes. Section B: 10 short response questions of 5 marks (five points), each with an internal choice (OR). Section C: 3 extended response questions of 10 marks, each with an internal choice. 2 hours 35 minutes for B and C. Units are the Assessment Framework domains A-F. Pakistan Studies is examined at SSC-II only from the 2026-27 session.",
                   ", 10 marks each", mcq_mark=1, n_mcq=20, n_straight=20, total=100, erq_mark=10, time=(25, 155), srq_mark=5)


M9_UNITS = [(1, "Real Numbers"), (2, "Logarithms"), (3, "Sets and Relations"), (4, "Factorization and Algebraic Manipulation"),
            (5, "Linear Equations and Inequalities"), (6, "Trigonometry"), (7, "Coordinate Geometry"), (8, "Geometry of Straight Lines"),
            (9, "Geometry and Polygons"), (10, "Practical Geometry"), (11, "Basic Statistics")]
# Mathematics SSC-I model paper ToS (48 MCQs x 0.75: 32 straight, 16 with a situation), mapped to NBF book units.
M9_MCQ = {1: (2, 0), 2: (1, 0), 3: (1, 4), 4: (5, 0), 5: (2, 0), 6: (4, 0), 7: (2, 4), 8: (5, 0), 9: (5, 4), 10: (3, 0), 11: (2, 4)}
M9_SRQ = [(1, 8), (5, 9), (8, 6), (4, 5), (11, 2), (9, 6), (3, 6)]
M9_ERQ = [(3, 9), (4, 6), (10, 11)]


PH12_UNITS = [(1, "Gravitational Field and Potential"), (2, "Kinetic Model of Gases"), (3, "Oscillations: SHM, Damping and Resonance"),
              (4, "Diffraction and Interference"), (5, "Electrostatics and Capacitors"), (6, "Alternating Current, Rectification and Inductance"),
              (7, "Quantum Physics"), (8, "Nuclear Physics"), (9, "Cosmology and Stars"), (10, "Earth's Climate"), (11, "Medical Imaging")]
# Physics HSSC-II model paper ToS: MCQs B2 C1 D2 E4 F8; SRQs B2 C2 D3 E1 F6 (each with OR); ERQs Q3 B/D, Q4 D/E, Q5 E/F, Q6 F/F.
PH12_MCQ = {1: (2, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (2, 0), 6: (2, 0), 7: (4, 0), 8: (1, 0), 9: (1, 0), 10: (1, 0), 11: (1, 0)}
PH12_SRQ = [(1, 2), (1, 2), (2, 3), (3, 4), (4, 3), (5, 6), (7, 8), (7, 8), (7, 9), (9, 10), (10, 11), (11, 7), (6, 5), (8, 11)]
PH12_ERQ = [(1, 3), (4, 5), (6, 7), (9, 8)]


def ph12():
    return federal("physics", "Physics", 12, PH12_UNITS, PH12_MCQ, PH12_SRQ, PH12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Physics HSSC-II, NCP 2022-23",
                   "Theory 85 marks. Section A: 17 MCQs of 1 mark, 25 minutes. Section B: 14 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 7, 6, 7 and 6 marks, each with an internal choice. 2 hours 45 minutes for B and C. Units are the content areas of the Assessment Framework (gravitation, kinetic theory, waves, electricity, modern physics); domains G and H and lab SLOs are formative or in the Practical Based Assessment.",
                   ", 7 / 6 / 7 / 6 marks", mcq_mark=1, n_mcq=17, n_straight=17, total=85, erq_mark=[7, 6, 7, 6], time=(25, 165))


CH12_UNITS = [(1, "Electrochemistry"), (2, "Chemical Equilibrium"), (3, "Acid-Base Chemistry"), (4, "Group 2 Elements"),
              (5, "Transition Elements"), (6, "Stereoisomerism"), (7, "Hydrocarbons (Arenes)"), (8, "Halogenoalkanes"),
              (9, "Hydroxy Compounds"), (10, "Carbonyl Compounds and Carboxylic Acids"), (11, "Nitrogen Compounds"), (12, "Polymers"),
              (13, "Biochemistry"), (14, "Analytical Techniques"), (15, "Chemistry in Materials, Medicine, Agriculture and Industry")]
# Chemistry HSSC-II model paper alignment: MCQs B3 C4 E9 F1; SRQs B2 C4 E6 F2 (each with OR); ERQs Q3 C, Q4 B/E, Q5 E, Q6 F/C.
CH12_MCQ = {1: (1, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (3, 0), 6: (1, 0), 7: (2, 0), 8: (1, 0), 9: (1, 0), 10: (1, 0),
            11: (1, 0), 12: (1, 0), 13: (1, 0), 14: (1, 0), 15: (0, 0)}
CH12_SRQ = [(5, 10), (12, 14), (13, 5), (14, 9), (10, 10), (7, 7), (1, 3), (13, 5), (6, 12), (6, 10), (4, 15), (4, 8), (2, 1), (4, 1)]
CH12_ERQ = [(5, 5), (3, 8), (11, 9), (14, 4)]


def ch12():
    return federal("chemistry", "Chemistry", 12, CH12_UNITS, CH12_MCQ, CH12_SRQ, CH12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Chemistry HSSC-II, NCP 2022-23",
                   "Theory 85 marks. Section A: 17 MCQs of 1 mark, 25 minutes. Section B: 14 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 6, 6, 7 and 7 marks, each with an internal choice. 2 hours 35 minutes for B and C. Units are the content areas of the Assessment Framework (physical, inorganic, organic chemistry and empirical data); Nature of Science and lab skills (PBA) are not in the theory paper.",
                   ", 6 / 6 / 7 / 7 marks", mcq_mark=1, n_mcq=17, n_straight=17, total=85, erq_mark=[6, 6, 7, 7], time=(25, 155))


BIO12_UNITS = [(1, "Gaseous Exchange"), (2, "Excretion and Osmoregulation"), (3, "Digestion"), (4, "Circulation"), (5, "Support and Movement"),
               (6, "Thermoregulation and Homeostasis"), (7, "Nervous System and Sense Receptors"), (8, "Endocrine System"), (9, "Immunity"),
               (10, "Biotechnology"), (11, "Biostatistics and Data Handling"), (12, "Structural and Computational Biology"),
               (13, "Pharmacological Drugs"), (14, "Climate Change"), (15, "Selected Topics")]
# Biology HSSC-II model paper alignment: MCQs R7 G2 I1 J2 K1 L1 T1 U1 V1; SRQ and ERQ pairs follow the model paper's OR options.
BIO12_MCQ = {1: (1, 0), 2: (1, 0), 3: (1, 0), 4: (1, 0), 5: (2, 0), 6: (1, 0), 7: (1, 0), 8: (1, 0), 9: (1, 0), 10: (2, 0),
             11: (1, 0), 12: (1, 0), 13: (1, 0), 14: (1, 0), 15: (1, 0)}
BIO12_SRQ = [(2, 1), (2, 1), (5, 3), (11, 4), (13, 5), (7, 9), (5, 4), (7, 3), (8, 2), (9, 14), (10, 2), (15, 14), (12, 7), (6, 13)]
BIO12_ERQ = [(14, 5), (8, 9), (3, 4), (1, 10)]


def bio12():
    return federal("biology", "Biology", 12, BIO12_UNITS, BIO12_MCQ, BIO12_SRQ, BIO12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Biology HSSC-II, NCP 2022-23",
                   "Theory 85 marks. Section A: 17 MCQs of 1 mark, 25 minutes. Section B: 14 short response questions of 3 marks, each with an internal choice (OR). Section C: 4 extended response questions of 7, 6, 7 and 6 marks, each with an internal choice. 2 hours 35 minutes for B and C. Units are the content areas of the Assessment Framework (human physiology, nervous and endocrine systems, immunity, biotechnology, biostatistics, structural biology, drugs, climate change, selected topics); experimentation skills are in the Practical Based Assessment.",
                   ", 7 / 6 / 7 / 6 marks", mcq_mark=1, n_mcq=17, n_straight=17, total=85, erq_mark=[7, 6, 7, 6], time=(25, 155))


M12_UNITS = [(1, "Functions and Graphs"), (2, "Limits and Continuity"), (3, "Differentiation"), (4, "Applications of Derivatives"),
             (5, "Integration"), (6, "Kinematics"), (7, "Differential Equations"), (8, "Numerical Methods"), (9, "Analytical Geometry"),
             (10, "Vector Valued Functions"), (11, "Inverse Trigonometric Functions"), (12, "Conic Sections")]
# Mathematics HSSC-II model paper alignment: MCQs A11 (i-xi) B9 (xii-xx); SRQ first choices from domain A, OR options mostly B;
# ERQs Q3 A/A, Q4 B/B, Q5 A/B, Q6 A/A.
M12_MCQ = {1: (1, 0), 2: (1, 0), 3: (2, 0), 4: (1, 0), 5: (3, 0), 6: (1, 0), 7: (1, 0), 8: (1, 0), 9: (2, 0), 10: (2, 0), 11: (2, 0), 12: (3, 0)}
M12_SRQ = [(1, 7), (2, 8), (2, 9), (3, 9), (4, 10), (3, 10), (4, 12), (5, 11), (5, 11), (6, 12), (5, 12), (5, 11)]
M12_ERQ = [(3, 5), (9, 11), (7, 12), (6, 1)]


def m12():
    return federal("mathematics", "Mathematics", 12, M12_UNITS, M12_MCQ, M12_SRQ, M12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Mathematics HSSC-II, NCP 2022-23",
                   "Total 100 marks. Section A: 20 MCQs of 1 mark, 25 minutes. Section B: 12 short response questions of 4 marks, each with an internal choice (OR). Section C: 4 extended response questions of 8 marks, each with an internal choice. 2 hours 35 minutes for B and C. Units are the content areas of the Assessment Framework: Numbers and Algebra (functions, calculus, kinematics, differential equations, numerical methods) and Geometry (lines, vector functions, inverse trigonometric functions, conics).",
                   ", 8 marks each", mcq_mark=1, n_mcq=20, n_straight=20, total=100, erq_mark=8, time=(25, 155), srq_mark=4)


PS12_UNITS = [(1, "Ideology and Establishment of Pakistan"), (2, "Governments, Wars and Regional Conflicts"), (3, "Location and Forests"),
              (4, "Climate Change and Natural Hazards"), (5, "Minerals and Energy"), (6, "Industry and Employment"),
              (7, "Livestock, Fisheries and CPEC"), (8, "Communication and Telecommunication"), (9, "National Cohesion and Minorities"),
              (10, "Welfare State and Tourism"), (11, "Constitution and Citizens' Rights"), (12, "Foreign Policy"), (13, "International Organisations")]
# Pakistan Studies HSSC-II model paper alignment: MCQs A5 B1 C1 F3; SRQ and ERQ OR-pairs follow the model paper.
PS12_MCQ = {1: (5, 0), 3: (1, 0), 5: (1, 0), 12: (2, 0), 13: (1, 0)}
PS12_SRQ = [(2, 10), (9, 11), (11, 5), (3, 4), (4, 6), (9, 7), (3, 7), (4, 8)]
PS12_ERQ = [(9, 8), (13, 2)]


def ps12():
    return federal("pakstudies", "Pakistan Studies", 12, PS12_UNITS, PS12_MCQ, PS12_SRQ, PS12_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Pakistan Studies HSSC-II, NCP 2022-23",
                   "Total 50 marks. Section A: 10 MCQs of 1 mark, 15 minutes. Section B: 8 short response questions of 3 marks, each with an internal choice (OR). Section C: 2 extended response questions of 8 marks, each with an internal choice. 2 hours 15 minutes for B and C. Units are the content areas of the Assessment Framework: history, geography, resources and economy, cultural diversity, constitution, and international affairs.",
                   ", 8 marks each", mcq_mark=1, n_mcq=10, n_straight=10, total=50, erq_mark=8, time=(15, 135))


CS11_UNITS = CS12_UNITS
# Computer Science HSSC-I, 50% MCQ pattern (FBISE notification 2026): 80 MCQs x 0.5 (56 straight, 24 situation-based),
# 7 SRQs x 4 and 2 ERQs x 6, each with an OR; MCQ counts per AF domain follow the model paper's alignment table.
CS11_MCQ = {1: (12, 2), 2: (7, 4), 3: (16, 4), 4: (6, 2), 5: (7, 2), 6: (2, 4), 7: (4, 4), 8: (2, 2)}
CS11_SRQ = [(1, 3), (1, 2), (2, 5), (4, 6), (1, 8), (3, 7), (3, 4)]
CS11_ERQ = [(5, 2), (1, 3)]


def cs11():
    return federal("computer", "Computer Science", 11, CS11_UNITS, CS11_MCQ, CS11_SRQ, CS11_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Computer Science HSSC-I, 50% MCQs & 50% Descriptive (2026)",
                   "Total 80 marks. Section A: 80 MCQs of 0.5 mark (56 straight, 24 situation-based), 1 hour 40 minutes. Section B: 7 short response questions of 4 marks, Section C: 2 extended response questions of 6 marks, each with an internal choice (OR), 1 hour 20 minutes. Units are the Assessment Framework domains A-H.",
                   ", 6 marks each", mcq_mark=0.5, n_mcq=80, n_straight=56, total=80, erq_mark=6, time=(100, 80), srq_mark=4)


PH11_UNITS = [(1, "Measurements"), (2, "Vectors and Equilibrium"), (3, "Translatory Motion and Momentum"), (4, "Rotational and Circular Motion"),
              (5, "Deformation of Solids"), (6, "Work, Energy and Power"), (7, "Fluid Dynamics"), (8, "Heat and Thermodynamics"), (9, "Waves"),
              (10, "Electrostatics"), (11, "Current Electricity"), (12, "Magnetism and Electromagnetic Induction"), (13, "Special Relativity"),
              (14, "Particle Physics")]
# Physics HSSC-I, 50% MCQ pattern (FBISE 2026): 80 MCQs x 0.5 (56 straight, 24 in six situation sets: projectile, Ferris wheel,
# fluids, Doppler, resistors, fundamental forces), 7 SRQs x 4 and 2 ERQs x 6 with OR; counts follow the model paper.
PH11_MCQ = {1: (8, 0), 2: (2, 0), 3: (2, 4), 4: (3, 4), 5: (4, 0), 6: (4, 0), 7: (0, 4), 8: (6, 0), 9: (3, 4), 10: (4, 0),
            11: (4, 4), 12: (4, 0), 13: (5, 0), 14: (7, 4)}
PH11_SRQ = [(2, 13), (3, 5), (7, 6), (11, 12), (9, 8), (10, 9), (14, 7)]
PH11_ERQ = [(8, 9), (12, 4)]


def ph11():
    return federal("physics", "Physics", 11, PH11_UNITS, PH11_MCQ, PH11_SRQ, PH11_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Physics HSSC-I, 50% MCQs & 50% Descriptive (2026)",
                   "Total 80 marks. Section A: 80 MCQs of 0.5 mark (56 straight, 24 situation-based), 1 hour 40 minutes. Section B: 7 short response questions of 4 marks, Section C: 2 extended response questions of 6 marks, each with an internal choice (OR), 1 hour 20 minutes. Units are the content areas of the Assessment Framework; experimentation skills (domain N) are in the Practical Based Assessment.",
                   ", 6 marks each", mcq_mark=0.5, n_mcq=80, n_straight=56, total=80, erq_mark=6, time=(100, 80), srq_mark=4)


M11_UNITS = [(1, "Complex Numbers"), (2, "Matrices and Determinants"), (3, "Sequences and Series"), (4, "Mathematical Induction and Binomial Theorem"),
             (5, "Division of Polynomials"), (6, "Vectors in Space"), (7, "Fundamental Law of Trigonometry"), (8, "Trigonometric Functions"),
             (9, "Permutation and Combination")]
# Mathematics HSSC-I, 50% MCQ pattern (FBISE 2026): 64 MCQs x 0.75 (40 straight, 24 in six situation sets), 7 SRQs x 4, 3 ERQs x 8.
M11_MCQ = {1: (3, 4), 2: (3, 4), 3: (4, 4), 4: (4, 0), 5: (3, 0), 6: (6, 4), 7: (6, 0), 8: (5, 4), 9: (6, 4)}
M11_SRQ = [(1, 2), (3, 1), (6, 5), (9, 6), (7, 3), (9, 8), (8, 9)]
M11_ERQ = [(2, 4), (3, 5), (6, 7)]


def m11():
    return federal("mathematics", "Mathematics", 11, M11_UNITS, M11_MCQ, M11_SRQ, M11_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Mathematics HSSC-I, 50% MCQs & 50% Descriptive (2026)",
                   "Total 100 marks. Section A: 64 MCQs of 0.75 mark (40 straight, 24 situation-based), 1 hour 40 minutes. Section B: 7 short response questions of 4 marks, Section C: 3 extended response questions of 8 marks, each with an internal choice (OR), 1 hour 20 minutes. Units are the topics of the Assessment Framework.",
                   ", 8 marks each", mcq_mark=0.75, n_mcq=64, n_straight=40, total=100, erq_mark=8, time=(100, 80), srq_mark=4)


CH11_UNITS = [(1, "Atomic Structure"), (2, "Chemical Bonding"), (3, "Stoichiometry"), (4, "States of Matter"), (5, "Electrochemistry"),
              (6, "Energetics"), (7, "Chemical Kinetics"), (8, "Chemical Equilibrium"), (9, "Acids, Bases and Salts"),
              (10, "Periodic Table and Periodicity"), (11, "Halogens, Nitrogen and Sulphur"), (12, "Environmental Chemistry"), (13, "Hydrocarbons"),
              (14, "Halogenoalkanes and Hydroxy Compounds"), (15, "Carbonyl and Nitrogen Compounds"), (16, "Energy Resources")]
# Chemistry HSSC-I, 50% MCQ pattern (FBISE 2026): 80 MCQs x 0.5 (56 straight, 24 in six situation sets: bonding, acids, stoichiometry,
# periodic table, Haber process, alcohols), 7 SRQs x 4 and 2 ERQs x 6 with OR; SRQ/ERQ pairs follow the model paper.
CH11_MCQ = {1: (5, 0), 2: (5, 4), 3: (4, 4), 4: (4, 0), 5: (3, 0), 6: (4, 0), 7: (3, 0), 8: (3, 4), 9: (4, 4), 10: (3, 4),
            11: (4, 0), 12: (3, 0), 13: (4, 0), 14: (3, 4), 15: (2, 0), 16: (2, 0)}
CH11_SRQ = [(3, 9), (13, 12), (7, 13), (11, 15), (14, 8), (13, 15), (6, 10)]
CH11_ERQ = [(8, 2), (9, 6)]


def ch11():
    return federal("chemistry", "Chemistry", 11, CH11_UNITS, CH11_MCQ, CH11_SRQ, CH11_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Chemistry HSSC-I, 50% MCQs & 50% Descriptive (2026)",
                   "Total 80 marks. Section A: 80 MCQs of 0.5 mark (56 straight, 24 situation-based), 1 hour 40 minutes. Section B: 7 short response questions of 4 marks, Section C: 2 extended response questions of 6 marks, each with an internal choice (OR), 1 hour 20 minutes. Units are the content areas of the Assessment Framework; practical skills (domain G) are in the Practical Based Assessment.",
                   ", 6 marks each", mcq_mark=0.5, n_mcq=80, n_straight=56, total=80, erq_mark=6, time=(100, 80), srq_mark=4)


BIO11_UNITS = [(1, "Cell Biology"), (2, "Biomolecules"), (3, "Enzymes"), (4, "Bioenergetics"), (5, "Viruses"), (6, "Bacteria"),
               (7, "Fungi and Protists"), (8, "Plant Diversity"), (9, "Plant Structure and Physiology"), (10, "Animal Diversity"),
               (11, "Ecology and Environment"), (12, "Evolution"), (13, "Molecular Biology"), (14, "Genetics and Inheritance"), (15, "Human Reproduction")]
# Biology HSSC-I, 50% MCQ pattern (FBISE 2026): 80 MCQs x 0.5 (56 straight by the model paper's topic counts; 24 in six situation sets:
# cell signalling, Griffith, DNA structure, greenhouse gases, sex determination, Calvin cycle), 7 SRQs x 4 and 2 ERQs x 6 with OR.
BIO11_MCQ = {1: (5, 4), 2: (4, 0), 3: (2, 0), 4: (5, 4), 5: (5, 0), 6: (2, 0), 7: (4, 0), 8: (3, 0), 9: (7, 0), 10: (3, 0),
             11: (1, 4), 12: (4, 0), 13: (3, 8), 14: (3, 4), 15: (5, 0)}
BIO11_SRQ = [(7, 9), (1, 6), (3, 10), (8, 11), (5, 9), (15, 12), (13, 4)]
BIO11_ERQ = [(4, 2), (13, 14)]


def bio11():
    return federal("biology", "Biology", 11, BIO11_UNITS, BIO11_MCQ, BIO11_SRQ, BIO11_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Biology HSSC-I, 50% MCQs & 50% Descriptive (2026)",
                   "Total 80 marks. Section A: 80 MCQs of 0.5 mark (56 straight, 24 situation-based), 1 hour 40 minutes. Section B: 7 short response questions of 4 marks, Section C: 2 extended response questions of 6 marks, each with an internal choice (OR), 1 hour 20 minutes. Units are the topics of the model paper.",
                   ", 6 marks each", mcq_mark=0.5, n_mcq=80, n_straight=56, total=80, erq_mark=6, time=(100, 80), srq_mark=4)


TQ11_UNITS = [(1, "سورۃ البقرہ"), (2, "سورۃ آل عمران"), (3, "سورۃ الانفال"), (4, "سورۃ التوبہ")]


def tq11():
    def sec(id, label, picks, marks, given, attempt, style, title, head=None, part="subjective", base="short"):
        d = {"id": id, "label": label, "part": part, "type": "task", "base": base, "style": style, "title": title,
             "marks_each": marks, "given": given, "attempt": attempt, "pick": [{"kind": k, "units": u, "n": n} for k, u, n in picks]}
        if head: d["head"] = head
        return d
    all_ = [1, 2, 3, 4]
    first = [1]           # Al-Baqarah
    second = [2, 3, 4]    # Aal-e-Imran, Al-Anfal, At-Tawbah
    secs = [
        sec("A", "سوال نمبر ۱:", [("tmcq", all_, 10)], 1, 10, 10, "mcq", "درست جواب کا انتخاب کیجیے۔ ہر جز کا ایک نمبر ہے۔", "حصہ اول", "objective", "mcq"),
        sec("Q2a", "سوال نمبر ۲: (الف)", [("tsq", all_, 10)], 2, 10, 5, "list", "درج ذیل میں سے کوئی سے پانچ سوالات کے مختصر جوابات لکھیں۔", "حصہ دوم"),
        sec("Q2b", "(ب)", [("tlafz", all_, 5)], 1, 5, 5, "list", "درج ذیل قرآنی الفاظ کے معانی لکھیں۔"),
        sec("Q2c", "(ج)", [("tayat", all_, 3)], 3, 3, 3, "list", "درج ذیل آیات کا ترجمہ کریں اور مختصر وضاحت لکھیں۔"),
        sec("Q3", "سوال نمبر ۳:", [("terq", first, 1), ("terq", first, 1)], 8, 2, 1, "or", "", "حصہ سوم (تفصیلی سوالات: ہر سوال میں ایک کا جواب دیں)"),
        sec("Q4", "سوال نمبر ۴:", [("terq", second, 1), ("terq", second, 1)], 8, 2, 1, "or", ""),
    ]
    assert sum(x["marks_each"] * x["attempt"] for x in secs) == 50
    return {"subject": "tarjuma", "label": "Tarjuma-tul-Quran", "class": 11, "total": 50, "strict_units": True, "print_lang": "ur",
            "time": {"objective_min": 15, "subjective_min": 135},
            "source": "FBISE Assessment Framework and Model Question Paper, Translation of the Holy Quran HSSC-I, Inclusive Scheme of Studies 2024",
            "chapters": [{"no": n, "name": t, "excluded": False} for n, t in TQ11_UNITS], "sections": secs,
            "notes": "Total 50 marks, 2 hours 30 minutes (Section A 15 minutes). Section A: 10 MCQs. Section B (24): 5 short questions of 2 marks (each with a choice in the model paper; here any 5 of 10), 5 Quranic word meanings (5), translation and explanation of 3 ayaat (9). Section C (16): two extended questions of 8 marks, each with an internal choice. 4 prescribed surahs: Al-Baqarah, Aal-e-Imran, Al-Anfal and At-Tawbah. Q3 draws from Al-Baqarah, Q4 from the other three (as in the model paper). Paper prints in Urdu."}


def m9():
    return federal("mathematics", "Mathematics", 9, M9_UNITS, M9_MCQ, M9_SRQ, M9_ERQ,
                   "FBISE Assessment Framework and Model Question Paper, Mathematics Grade IX, NCP 2022-23, 50% MCQs & 50% Descriptive",
                   "Total 75 marks. Section A: 48 MCQs (32 straight, 16 with a situation), 0.75 mark each. Section B: 7 questions of 3 marks, Section C: 3 questions of 6 marks, each question with an internal choice (OR). SLOs the Assessment Framework marks as formative only (e.g. history of numbers, logic, constructions of quadrilaterals) are not examined in the theory paper.",
                   "", mcq_mark=0.75, n_mcq=48, n_straight=32, total=75)


out = {"board": "federal", "exam": "FBISE SSC annual examination", "generated": "scripts/build_patterns_federal.py", "patterns": [cs9(), ph9(), ch9(), bio9(), m9(), en9(), ur9(), is9(), tq9(), cs12(), ph12(), ch12(), bio12(), m12(), ps12(), tq12(), en12(), cs11(), ph11(), m11(), ch11(), bio11(), en11(), is11(), tq11(), ur11(), ur12(), cs10(), ph10(), ch10(), bio10(), m10(), en10(), ur10(), ps10(), tq10()]}
path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-federal.json")
json.dump(out, open(path, "w"), ensure_ascii=False, indent=1)
print("ok", path)
