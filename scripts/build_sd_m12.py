"""Build the Sindh boards Mathematics XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_m12.py.
Book: Sindh Textbook Board Mathematics for Class XII (Sindh revised curriculum). Chapters and section names follow the
ZUEB Grade XI Mathematics exam syllabus 2025 (12 chapters, 100 theory marks). Paper: ZUEB HSSC scheme of assessment
(20% MCQ, 40% short, 40% extended) -> 20 MCQ + any 10 of 14 short x 4 + any 2 of 3 long x 20 (each long = (a) 10 + (b) 10).
Outputs src/data/banks/sindh-12-mathematics.json, topics-sindh-12-mathematics.json, urdu/sindh-12-mathematics.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_m12 as d

UNITS = {13: "Functions and Limits", 14: "Differentiation", 15: "Integration",
         16: "Introduction to Analytic Geometry", 17: "Linear Inequalities and Linear Programming",
         18: "Conic Sections", 19: "Differential Equations"}

SECS = {
    "13.1": "Functions and their types", "13.2": "Composition and inverse of functions", "13.3": "Limit of a function", "13.4": "Continuity",
    "14.1": "Derivative and its meaning", "14.2": "Rules of differentiation", "14.3": "Derivatives of trigonometric, exponential and log functions", "14.4": "Applications of derivatives (maxima and minima)",
    "15.1": "Integration as anti-derivative", "15.2": "Methods of integration", "15.3": "Definite integrals", "15.4": "Area under a curve",
    "16.1": "The straight line", "16.2": "Slope and equations of a line", "16.3": "Distance and angle between lines", "16.4": "Pair of straight lines",
    "17.1": "Linear inequalities", "17.2": "Feasible region", "17.3": "Linear programming problems", "17.4": "Optimal solution",
    "18.1": "The circle", "18.2": "The parabola", "18.3": "The ellipse", "18.4": "The hyperbola",
    "19.1": "Order and degree of a differential equation", "19.2": "Formation of differential equations", "19.3": "Solution by separation of variables", "19.4": "Applications of differential equations",
}

LONG_MARKS = 10


def build():
    U = d.U
    mcq, short, long_, ur = [], [], [], {}

    def tr(en, urd):
        assert en and urd, repr(en)
        if en in ur and ur[en] != urd:
            print("  same English, other Urdu kept first:", en, "|", urd); return
        ur[en] = urd

    for u in sorted(U):
        dom = U[u]
        for i, (sec, diff, q, qu, opts, ou, why) in enumerate(dom.get("MCQ", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u) and len(opts) == 4 == len(ou) and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"SM12-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SM12-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SM12-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SM12-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SM12-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-12-mathematics"
    json.dump(dict(board="sindh", **{"class": 11}, subject="mathematics",
                   textbook="Sindh Textbook Board, Mathematics for Class XII (Sindh revised curriculum); chapters as in the ZUEB Grade XI Mathematics exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Mathematics XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Mathematics XII:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
