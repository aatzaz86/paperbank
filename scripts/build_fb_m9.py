"""Build the Federal Board (FBISE) Mathematics 9 bank and topics from scripts/drafts/fb_m9_u*.py.
Book: National Book Foundation Mathematics 9 (Model Textbook, NCP 2022-23). Topics = book sections.
SLOs the FBISE Assessment Framework assesses only formatively are left out.
Kinds: obj (straight MCQ), obj_s (MCQ with a situation), srq (3 marks), erq (6 marks, three parts)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_m9_u1_4 as a, fb_m9_u5_8 as b, fb_m9_u9_11 as c

NAMES = {1: "Real Numbers", 2: "Logarithms", 3: "Sets and Relations", 4: "Factorization and Algebraic Manipulation",
      5: "Linear Equations and Inequalities", 6: "Trigonometry", 7: "Coordinate Geometry", 8: "Geometry of Straight Lines",
      9: "Geometry and Polygons", 10: "Practical Geometry", 11: "Basic Statistics"}
START = {1: 5, 2: 26, 3: 45, 4: 69, 5: 99, 6: 113, 7: 144, 8: 158, 9: 186, 10: 228, 11: 238}
DATA = {1: a.U1, 2: a.U2, 3: a.U3, 4: a.U4, 5: b.U5, 6: b.U6, 7: b.U7, 8: b.U8, 9: c.U9, 10: c.U10, 11: c.U11}
CH = {n: (NAMES[n], DATA[n], START[n]) for n in NAMES}
PBA = {"A-01", "A-02", "A-03", "A-06", "A-12", "A-17", "B-13", "B-14", "B-15", "B-28", "B-29", "B-30", "C-01"}
SECS = {
    "1.1": "History of number systems", "1.2": "Real numbers and their sets", "1.3": "Properties of real numbers",
    "1.4": "Radicals and surds", "1.5": "Laws of exponents (indices)", "1.6": "Real numbers in real-life problems",
    "2.1": "Scientific notation", "2.2": "Logarithm and its definition", "2.3": "Common logarithms and tables",
    "2.4": "Laws of logarithms", "2.5": "Applications of logarithms",
    "3.1": "Sets and their description", "3.2": "Subsets, types of sets and power set", "3.3": "Operations on sets and their properties",
    "3.4": "Venn diagrams and problems on sets", "3.5": "Ordered pairs and Cartesian product", "3.6": "Relations and functions",
    "4.1": "Factorization of algebraic expressions", "4.2": "Remainder and factor theorems", "4.3": "HCF and LCM of algebraic expressions",
    "4.4": "Square root of algebraic expressions", "4.5": "Real-life problems on factorization",
    "5.1": "Linear equations in one variable", "5.2": "Absolute value equations", "5.3": "Linear inequalities", "5.4": "Real-life problems on equations and inequalities",
    "6.1": "Measurement of angles: degrees and radians", "6.2": "Angles in standard position and quadrants", "6.3": "Trigonometric ratios",
    "6.4": "Trigonometric identities", "6.5": "Angles of elevation and depression", "6.6": "Bearings",
    "7.1": "Collinear points and the coordinate plane", "7.2": "Distance formula", "7.3": "Midpoint formula", "7.4": "Coordinate geometry in real life",
    "8.1": "Gradient (slope) of a line", "8.2": "Parallel and perpendicular lines", "8.3": "Equations of a straight line",
    "8.4": "General form of a line", "8.5": "Angle between two lines", "8.6": "Family of lines", "8.7": "Angles of a triangle from gradients",
    "9.1": "Logic: axioms, conjectures, theorems and proofs", "9.2": "Similar figures: lengths, areas and volumes", "9.3": "Polygons and parallelograms", "9.4": "Loci",
    "10.1": "Construction of triangles", "10.2": "Concurrency: medians, altitudes, angle and perpendicular bisectors",
    "11.2": "Measures of central tendency", "11.3": "Probability", "11.4": "Relative and expected frequency",
}

def build():
    mcq, short, dropped = [], [], 0
    for ch, (_, d, _p) in CH.items():
        for kind, rows in (("obj", d["MCQ"]), ("obj_s", d["MCQ_S"])):
            for sec, page, slo, q, opts, why in rows:
                if slo in PBA: dropped += 1; continue
                assert len(opts) == 4 and len(set(opts)) == 4, q
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                o = opts[:]; random.Random(f"{ch}-{q}").shuffle(o)
                mcq.append(dict(id=f"F9M-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium", status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=f"M-09-{slo}"))
        for kind, rows in (("srq", d["SRQ"]), ("erq", d["ERQ"])):
            for sec, page, slo, q, ans in rows:
                if slo in PBA: dropped += 1; continue
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                short.append(dict(id=f"F9M-{kind[0].upper()}{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium",
                                  status="draft", q=q, ans=ans, slo=f"M-09-{slo}"))
    bank = dict(board="federal", **{"class": 9}, subject="mathematics",
                textbook="National Book Foundation Mathematics 9 (Model Textbook, NCP 2022-23); FBISE Assessment Framework SSC-I",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-mathematics.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for ch, (_, _d, page) in CH.items():
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == ch}, key=lambda s: int(s.split(".")[1]))
        topics[str(ch)] = [dict(sec=s, label=s, name=SECS[s], page=min(q["page"] for q in mcq + short if q["sec"] == s), removed=False) for s in secs]
    json.dump(dict(book="Mathematics 9 (National Book Foundation, NCP 2022-23)", chapters=topics), open("src/data/topics-federal-9-mathematics.json", "w"), indent=1)
    for ch, (name, _d, _p) in CH.items():
        print(ch, name, {k: sum(1 for q in mcq + short if q["ch"] == ch and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")})
    print(len(mcq), "MCQs,", len(short), "SRQ/ERQ; dropped (formative-only SLOs):", dropped)

if __name__ == "__main__":
    build()
