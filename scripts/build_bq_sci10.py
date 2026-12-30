# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) Class 10 Physics, Chemistry, Biology and Mathematics banks, topics and Urdu text from
scripts/drafts/bq_phys10.py, bq_chem10.py, bq_bio10.py and bq_math10.py (National Curriculum 2006 edition, the edition prescribed
for Class 10 in Balochistan). Bilingual chapter engine (English / Urdu / Both).

The BBISE Class 10 papers have blocks of different marks (see build_patterns_balochistan.py), so the drafts keep
them apart: SHORT (short answers; biology kind "short"), TERM (biology: define the term, kind "term"),
BLANK (chemistry: fill in the blank, kind "blank", 1 mark), LONG (whole detailed questions, kind "descriptive") and NUM (physics: whole numerical questions, kind "numerical").
Usage: python3 scripts/build_bq_sci10.py [physics|chemistry|biology|mathematics|computer|computer11]
"computer11" builds Balochistan Class 11 Computer Science (scripts/drafts/bq_cs11.py, English only); "mathematics12", "computer12"
(English only) and "pakstudies12" (bilingual) build Balochistan Class 12 from bq_math12.py, bq_cs12.py and bq_ps12.py.
TF = true/false statements (kind "tf", 1 mark); MATCH = match-the-columns pairs (kind "match": q = Column A, ans = Column B)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))

SUBJECTS = {
    "physics": dict(
        module="bq_phys10", pre="BQ10PH", short_kind=None,
        long_marks={"descriptive": 5, "numerical": 4},
        textbook="Physics 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
        book="Physics 10, Balochistan Textbook Board (BTBB), Quetta",
        units={10: "Simple Harmonic Motion and Waves", 11: "Sound", 12: "Geometrical Optics", 13: "Electrostatics",
               14: "Current Electricity", 15: "Electromagnetism", 16: "Basic Electronics",
               17: "Information and Communication Technology", 18: "Atomic and Nuclear Physics"},
        secs={"10.1": "Simple harmonic motion", "10.2": "Damped oscillations", "10.3": "Wave motion", "10.4": "Types of waves",
              "10.5": "Ripple tank", "11.1": "Sound waves", "11.2": "Characteristics of sound", "11.3": "Reflection of sound (echo)",
              "11.4": "Speed of sound", "11.5": "Noise pollution", "11.6": "Audible frequency range and ultrasound",
              "12.1": "Reflection of light", "12.2": "Spherical mirrors", "12.3": "Refraction of light", "12.4": "Total internal reflection",
              "12.5": "Lenses", "12.6": "Optical instruments", "12.7": "The human eye and its defects",
              "13.1": "Electric charge", "13.2": "Coulomb's law", "13.3": "Electric field", "13.4": "Electric potential", "13.5": "Capacitors",
              "14.1": "Electric current", "14.2": "Ohm's law", "14.3": "Resistance", "14.4": "Combination of resistors",
              "14.5": "Electrical energy and power", "14.6": "Electrical safety and household wiring",
              "15.1": "Magnetic effect of current", "15.2": "Force on a current-carrying conductor", "15.3": "DC motor",
              "15.4": "Electromagnetic induction", "15.5": "AC generator", "15.6": "Transformer",
              "16.1": "Thermionic emission", "16.2": "Cathode ray oscilloscope", "16.3": "Analogue and digital electronics", "16.4": "Logic gates",
              "17.1": "Components of ICT", "17.2": "Transmission of information", "17.3": "Storage and handling of information", "17.4": "Computer and internet",
              "18.1": "Atom and nucleus", "18.2": "Radioactivity", "18.3": "Half-life", "18.4": "Nuclear transmutation",
              "18.5": "Uses and hazards of radiation", "18.6": "Fission and fusion"}),
    "biology": dict(
        module="bq_bio10", pre="BQ10BI", short_kind="short",
        long_marks={"descriptive": 5},
        textbook="Biology 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
        book="Biology 10, Balochistan Textbook Board (BTBB), Quetta",
        units={10: "Gaseous Exchange", 11: "Homeostasis", 12: "Coordination and Control", 13: "Support and Movement",
               14: "Reproduction", 15: "Inheritance", 16: "Man and His Environment", 17: "Biotechnology", 18: "Pharmacology"},
        secs={"10.1": "Gaseous exchange in plants", "10.2": "Respiratory system of man", "10.3": "Mechanism of breathing",
              "10.4": "Respiratory disorders", "11.0": "Homeostasis", "11.1": "Homeostasis in plants", "11.3": "Kidney and nephron",
              "11.4": "Disorders of the urinary system", "11.5": "Skin and body temperature",
              "12.1": "Nervous system", "12.2": "Neuron", "12.3": "Receptors: eye and ear", "12.4": "Endocrine system",
              "13.1": "Human skeleton", "13.2": "Joints", "13.3": "Muscles and movement", "13.4": "Disorders of the skeletal system",
              "14.1": "Asexual reproduction", "14.2": "Sexual reproduction in plants", "14.3": "Reproduction in man", "14.4": "Germination of seeds",
              "15.1": "Chromosomes and genes", "15.2": "Mendel's laws of inheritance", "15.3": "Variations and evolution",
              "16.1": "Ecosystem", "16.2": "Food chains and food webs", "16.3": "Biogeochemical cycles", "16.5": "Pollution and conservation",
              "17.1": "Biotechnology", "17.2": "Fermentation", "17.3": "Genetic engineering", "17.4": "Single cell protein",
              "18.1": "Medicinal drugs", "18.2": "Addictive drugs", "18.3": "Antibiotics and vaccines"}),
    "mathematics": dict(
        module="bq_math10", pre="BQ10MA", short_kind=None,
        long_marks=lambda unit: 5 if unit <= 7 else 7,
        textbook="Mathematics 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
        book="Mathematics 10, Balochistan Textbook Board (BTBB), Quetta",
        units={1: "Quadratic Equations", 2: "Theory of Quadratic Equations", 3: "Variations", 4: "Partial Fractions",
               5: "Sets and Functions", 6: "Basic Statistics", 7: "Introduction to Trigonometry",
               8: "Projection of a Side of a Triangle", 9: "Chords of a Circle", 10: "Tangent to a Circle",
               11: "Chords and Arcs", 12: "Angle in a Segment of a Circle", 13: "Practical Geometry: Circles"},
        secs={"1.1": "Quadratic equations", "1.2": "Solution by factorization", "1.3": "Completing the square", "1.4": "Quadratic formula",
              "1.5": "Equations reducible to quadratic form", "1.6": "Radical equations",
              "2.1": "Nature of the roots", "2.2": "Cube roots of unity", "2.3": "Roots and coefficients", "2.4": "Symmetric functions of roots",
              "2.5": "Formation of a quadratic equation", "2.6": "Simultaneous equations",
              "3.1": "Ratio and proportion", "3.2": "Direct and inverse variation", "3.4": "Joint variation", "3.5": "k-method",
              "4.1": "Proper and improper fractions", "4.2": "Partial fractions: distinct linear factors", "4.3": "Partial fractions: repeated linear factors",
              "5.1": "Operations on sets", "5.3": "Cartesian product", "5.4": "Binary relations", "5.5": "Functions",
              "6.1": "Frequency distribution", "6.2": "Arithmetic mean", "6.3": "Median and mode", "6.4": "Geometric and harmonic mean",
              "6.5": "Measures of dispersion", "7.1": "Measurement of angles", "7.2": "Sectors of a circle", "7.4": "Trigonometric identities",
              "7.5": "Angles of elevation and depression", "8.1": "Projection theorems", "9.1": "Circle through three points",
              "9.2": "Chords and the centre", "10.1": "Tangent and radius", "10.2": "Tangents from an external point",
              "11.1": "Chords and arcs", "12.1": "Angle in a semicircle", "12.2": "Cyclic quadrilateral",
              "13.1": "Circumscribed circle", "13.2": "Tangents to a circle"}),
    "chemistry": dict(
        module="bq_chem10", pre="BQ10CH", short_kind="short",
        long_marks={"descriptive": 6},
        textbook="Chemistry 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
        book="Chemistry 10, Balochistan Textbook Board (BTBB), Quetta",
        units={9: "Chemical Equilibrium", 10: "Acids, Bases and Salts", 11: "Organic Chemistry", 12: "Hydrocarbons",
               13: "Biochemistry", 14: "Environmental Chemistry-I (The Atmosphere)", 15: "Environmental Chemistry-II (Water)",
               16: "Chemical Industries"},
        secs={"9.1": "Reversible reactions and dynamic equilibrium", "9.2": "Law of mass action", "9.3": "Equilibrium constant",
              "9.4": "Importance of the equilibrium constant", "10.1": "Concepts of acids and bases", "10.2": "The pH scale", "10.3": "Salts",
              "11.1": "Organic compounds", "11.2": "Sources of organic compounds", "11.3": "Uses of organic compounds",
              "11.4": "Alkanes and alkyl radicals", "11.5": "Functional groups", "12.1": "Classification of hydrocarbons", "12.2": "Alkanes",
              "12.3": "Alkenes", "12.4": "Alkynes", "13.1": "Carbohydrates", "13.2": "Proteins", "13.3": "Lipids", "13.4": "Nucleic acids",
              "13.5": "Vitamins", "14.1": "Composition of the atmosphere", "14.2": "Layers of the atmosphere", "14.3": "Air pollutants",
              "14.4": "Acid rain", "14.5": "Ozone depletion", "15.2": "Water as a solvent", "15.3": "Soft and hard water",
              "15.4": "Types of hardness", "15.5": "Removing hardness", "15.7": "Water pollution",
              "16.1": "Basic metallurgical operations", "16.2": "Solvay process", "16.3": "Urea", "16.4": "Petroleum industry"}),
    "computer": dict(
        module="bq_cs10", pre="BQ10CS", short_kind="short", english_only=True,
        long_marks={"descriptive": 10},
        textbook="Computer Science 10 (current BBISE SSC-II course); topics as asked in the BBISE 2022-2024 annual papers (the BTBB book could not be found online)",
        book="Computer Science 10, Balochistan (topics from BBISE annual papers)",
        units={1: "Problem Solving", 2: "Programming in C", 3: "Input / Output Handling", 4: "Control Structures",
               5: "Loop Structures", 6: "Computer Logic and Gates", 7: "World Wide Web"},
        secs={"1.1": "Steps of problem solving", "1.2": "Algorithms", "1.3": "Flowcharts",
              "2.1": "Computer programs and programming languages", "2.2": "C language IDE", "2.3": "Syntax and semantics",
              "2.4": "Variables, constants and data types", "2.5": "Structure of a C program and comments",
              "3.1": "Output: printf() and format specifiers", "3.2": "Input: scanf()", "3.3": "Escape sequences and special characters",
              "3.4": "Operators", "4.1": "Selection: if", "4.2": "if-else and nested if", "4.3": "switch",
              "5.1": "for loop", "5.2": "while loop", "5.3": "do-while loop", "5.4": "Nested loops",
              "6.1": "Boolean algebra", "6.2": "Logic gates", "6.3": "Truth tables",
              "7.1": "Internet, WWW, URL and browsers", "7.2": "Websites and web servers", "7.3": "HTML", "7.4": "Types of websites"}),
    "computer11": dict(
        module="bq_cs11", pre="BQ11CS", short_kind="short", english_only=True, cls=11, subject="computer",
        long_marks={"descriptive": 6},
        textbook="Computer Science 11 (BBISE HSSC-I, National Curriculum 2022-23 course); topics as asked in the BBISE HSSC-I model paper (the BTBB book could not be found online)",
        book="Computer Science 11, Balochistan (National Curriculum 2022-23 topics, from the BBISE model paper)",
        units={1: "Computer Systems and Digital Logic", 2: "Software Development", 3: "Computer Networks", 4: "Cybersecurity",
               5: "Computational Thinking and Algorithms", 6: "Programming in Python", 7: "Data Analysis and Statistics",
               8: "Emerging Technologies", 9: "Digital Literacy", 10: "Entrepreneurship in the Digital Age"},
        secs={"1.1": "Data representation and number systems", "1.2": "Analog and digital signals", "1.3": "Logic gates and truth tables",
              "1.4": "Boolean algebra and Karnaugh maps", "2.1": "Software development life cycle", "2.2": "Development methodologies and testing",
              "3.1": "Network topologies", "3.2": "Network devices, scalability and reliability", "4.1": "Cybersecurity and threats",
              "4.2": "Encryption, firewalls and authentication", "5.1": "Computational thinking", "5.2": "Algorithms, pseudocode and flowcharts",
              "5.3": "Searching and sorting", "6.1": "Python basics: variables, data types, operators, input/output", "6.2": "Selection and loops",
              "6.3": "Lists", "6.4": "Functions and scope", "6.5": "Errors and debugging",
              "7.1": "Data collection, sampling and experimental design", "7.2": "Summary statistics and visualisation",
              "7.3": "Statistical modelling and regression", "8.1": "Artificial intelligence and machine learning",
              "8.2": "Internet of Things and cloud computing", "8.3": "Blockchain", "9.1": "Primary and secondary information",
              "9.2": "Evaluating information, bias and misinformation", "9.3": "Digital citizenship, digital divide and assistive technology",
              "10.1": "Business ideas and digital entrepreneurship", "10.2": "Prototypes and minimum viable products"}),
    "mathematics12": dict(
        module="bq_math12", pre="BQ12MA", short_kind="short", english_only=True, cls=12, subject="mathematics",
        long_marks={"descriptive": 8},
        textbook="Mathematics 12 (BBISE HSSC-II, National Curriculum 2006 course); topics as asked in the BBISE 2021 and 2023 annual papers (the BTBB book could not be found online)",
        book="Mathematics 12, Balochistan (topics from BBISE annual papers)",
        units={1: "Functions and Limits", 2: "Differentiation", 3: "Partial Differentiation", 4: "Integration",
               5: "Differential Equations", 6: "Straight Lines", 7: "The Circle", 8: "Conic Sections"},
        secs={"1.1": "Functions, domain and range", "1.2": "Composite and inverse functions", "1.3": "Limit of a function",
              "1.4": "Important limits", "1.5": "Continuity", "1.6": "Limits of vector-valued functions",
              "2.1": "Derivative from first principles", "2.2": "Rules of differentiation",
              "2.3": "Derivatives of trigonometric and inverse trigonometric functions",
              "2.4": "Exponential and logarithmic functions, logarithmic differentiation", "2.5": "Hyperbolic functions",
              "2.6": "Higher derivatives", "2.7": "Increasing and decreasing functions, maxima and minima", "2.8": "Maclaurin and Taylor series",
              "3.1": "Partial derivatives", "3.2": "Homogeneous functions and Euler's theorem",
              "4.1": "Antiderivatives and standard integrals", "4.2": "Integration by substitution", "4.3": "Integration by parts",
              "4.4": "Integration using partial fractions", "4.5": "Definite integrals", "4.6": "Area under a curve",
              "5.1": "Order and degree", "5.2": "Variables separable", "5.3": "Equations reducible to separable form",
              "6.1": "Distance formula, division of a join, centroid", "6.2": "Slope, parallel and perpendicular lines",
              "6.3": "Equations of a straight line", "6.4": "Angle between two lines, distance of a point from a line",
              "6.5": "Concurrent lines and area of a triangle", "7.1": "Equation of a circle", "7.2": "General equation, centre and radius",
              "7.3": "Tangents and normals to a circle", "7.4": "Circle through three points and circle properties",
              "8.1": "Conics and eccentricity", "8.2": "Parabola", "8.3": "Ellipse", "8.4": "Hyperbola", "8.5": "Tangents to conics"}),
    "computer12": dict(
        module="bq_cs12", pre="BQ12CS", short_kind="short", english_only=True, cls=12, subject="computer",
        long_marks={"descriptive": 10},
        textbook="Computer Science 12 (BBISE HSSC-II course: operating systems, SDLC and C++); topics as asked in the BBISE 2023 annual paper (the BTBB book could not be found online)",
        book="Computer Science 12, Balochistan (topics from the BBISE annual paper)",
        units={1: "Operating Systems", 2: "Systems Development Life Cycle", 3: "Fundamentals of C++", 4: "Control Structures",
               5: "Arrays and Strings", 6: "Functions", 7: "Pointers", 8: "Classes and Objects", 9: "Inheritance and Polymorphism"},
        secs={"1.1": "Operating system and its functions", "1.2": "Types of operating systems", "1.3": "Process management and process states",
              "1.4": "Memory, file and device management", "2.1": "Systems and the SDLC", "2.2": "Planning, feasibility study and requirement analysis",
              "2.3": "System design: algorithms, flowcharts and DFDs", "2.4": "Development, testing, deployment and maintenance",
              "2.5": "Personnel involved in the SDLC", "3.1": "Object-oriented programming and structure of a C++ program",
              "3.2": "Constants, variables and data types", "3.3": "Input and output", "3.4": "Operators and expressions",
              "4.1": "if, if-else and nested if", "4.2": "switch statement", "4.3": "for loop", "4.4": "while and do-while loops",
              "4.5": "break, continue and nested loops", "5.1": "One-dimensional arrays", "5.2": "Two-dimensional arrays", "5.3": "Strings",
              "6.1": "Defining and calling functions", "6.2": "Passing arguments by value and by reference",
              "6.3": "Default arguments, inline functions and overloading", "7.1": "Pointers, & and * operators",
              "7.2": "Pointers and arrays, pointer arithmetic", "8.1": "Classes, objects and members", "8.2": "Access specifiers",
              "8.3": "Constructors and destructors", "9.1": "Inheritance and its types", "9.2": "Access control in inheritance",
              "9.3": "Polymorphism, overriding and virtual functions"}),
    "pakstudies12": dict(
        module="bq_ps12", pre="BQ12PS", short_kind="short", cls=12, subject="pakstudies",
        long_marks={"descriptive": 8},
        textbook="Pakistan Studies 12 (BBISE HSSC-II, compulsory); topics as asked in the BBISE 2023 annual paper (the BTBB book could not be found online)",
        book="Pakistan Studies 12, Balochistan (topics from the BBISE annual paper)",
        units={1: "Ideological Basis of Pakistan", 2: "Muslim Struggle for Pakistan", 3: "Establishment of Pakistan and Early Problems",
               4: "Constitutional Development of Pakistan", 5: "Land and Environment of Pakistan", 6: "Economy of Pakistan",
               7: "Society and Culture of Pakistan", 8: "Pakistan in World Affairs"},
        secs={"1.1": "Ideology of Pakistan and Islam", "1.2": "Two-Nation Theory", "1.3": "Quaid-e-Azam and Allama Iqbal on the ideology",
              "1.4": "Teachings of Islam", "2.1": "War of Independence 1857", "2.2": "Aligarh Movement and Sir Syed Ahmad Khan",
              "2.3": "Congress, Partition of Bengal and Simla Deputation", "2.4": "All-India Muslim League and Lucknow Pact",
              "2.5": "Khilafat Movement", "2.6": "Allahabad address, elections 1936-37 and Congress ministries",
              "2.7": "Lahore Resolution 1940", "2.8": "Cripps Mission, Cabinet Mission and 3rd June Plan",
              "3.1": "Radcliffe Award and boundary demarcation", "3.2": "Refugees and division of assets", "3.3": "Princely states",
              "3.4": "Canal water dispute", "3.5": "Quaid-e-Azam as Governor-General", "4.1": "Objectives Resolution 1949",
              "4.2": "Constitutions of 1956 and 1962", "4.3": "Separation of East Pakistan 1971", "4.4": "The 1973 Constitution",
              "4.5": "Fundamental rights and principles of policy", "4.6": "Parliament: National Assembly and Senate",
              "5.1": "Location and geographical importance", "5.2": "Physical features", "5.3": "Climate and water resources",
              "5.4": "Natural resources", "6.1": "Agriculture", "6.2": "Industry", "6.3": "Trade, transport and communication", "6.4": "Tourism",
              "7.1": "Ancient civilizations", "7.2": "Regional languages and literature", "7.3": "National integration and centrifugal forces",
              "7.4": "Society and education", "8.1": "Foreign policy of Pakistan", "8.2": "Pakistan-China relations",
              "8.3": "Relations with the Muslim world and neighbours", "8.4": "Pakistan and the United Nations"}),
}


def build(name):
    cfg = SUBJECTS[name]
    d = __import__(cfg["module"])
    units, secs, pre = cfg["units"], cfg["secs"], cfg["pre"]
    cls, subject = cfg.get("cls", 10), cfg.get("subject", name)
    key = f"balochistan-{cls}-{subject}"
    mcq, short, long_, ur = [], [], [], {}

    eng = cfg.get("english_only", False)

    def tr(en, urd):
        if eng:
            return
        assert en and urd, en
        if en in ur and ur[en] != urd:
            print("  same English, other Urdu kept first:", en, "|", urd)
            return
        ur[en] = urd

    def check(sec, u, q):
        assert sec in secs and sec.split(".")[0] == str(u), (sec, q)

    for u in sorted(d.U):
        dom = d.U[u]
        for i, t in enumerate(dom.get("MCQ", []), 1):
            sec, diff, q, qu, opts, ou, why = (t[0], t[1], t[2], None, t[3], [None] * 4, t[4]) if eng else t
            check(sec, u, q)
            assert len(opts) == 4 == len(ou) and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"{pre}-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"{pre}-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        n = 0
        for lst, kind in (("SHORT", cfg["short_kind"]), ("TERM", "term"), ("BLANK", "blank"), ("SYM", "symbol"), ("TF", "tf"), ("MATCH", "match")):
            for t in dom.get(lst, []):
                ansu = None
                if lst == "MATCH" and not eng:
                    sec, diff, q, qu, ans, ansu = t
                else:
                    sec, diff, q, qu, ans = (t[0], t[1], t[2], None, t[3]) if eng else t
                check(sec, u, q)
                if lst == "TF":
                    assert ans.startswith(("True", "False")), q
                n += 1
                item = dict(id=f"{pre}-C{u}-S{n:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")
                if kind:
                    item["kind"] = kind
                short.append(item); tr(q, qu)
                if ansu:
                    tr(ans, ansu)
        n = 0
        for lst, kind in (("LONG", "descriptive"), ("NUM", "numerical")):
            for t in dom.get(lst, []):
                sec, diff, q, qu, ans = (t[0], t[1], t[2], None, t[3]) if eng else t
                check(sec, u, q)
                n += 1
                marks = cfg["long_marks"](u) if callable(cfg["long_marks"]) else cfg["long_marks"][kind]
                long_.append(dict(id=f"{pre}-C{u}-L{n:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=marks, kind=kind,
                                  q=q, ans=ans, status="draft"))
                tr(q, qu)
    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question"
    match = [x["ans"] for x in short if x.get("kind") == "match"]
    assert len(set(match)) == len(match), "two match items share a Column B answer"
    json.dump(dict(board="balochistan", **{"class": cls}, subject=subject, textbook=cfg["textbook"], mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in units:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=secs[s], page=0, removed=False) for s in used]
    json.dump(dict(book=cfg["book"], chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print(key, len(mcq), "MCQs,", len(short), "short,", len(long_), "long")
    for u in units:
        print(" ", u, units[u], {k: sum(1 for x in lst if x["ch"] == u) for k, lst in (("mcq", mcq), ("short", short), ("long", long_))})


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    for name in (sys.argv[1:] or list(SUBJECTS)):
        build(name)
