"""Build the Sindh boards Mathematics XI (HSSC-I) bank, topics and Urdu text from scripts/drafts/sd_m11.py.
Book: Sindh Textbook Board Mathematics for Class XI (Sindh revised curriculum). Chapters and section names follow the
ZUEB Grade XI Mathematics exam syllabus 2025 (12 chapters, 100 theory marks). Paper: ZUEB HSSC scheme of assessment
(20% MCQ, 40% short, 40% extended) -> 20 MCQ + any 10 of 14 short x 4 + any 2 of 3 long x 20 (each long = (a) 10 + (b) 10).
Outputs src/data/banks/sindh-11-mathematics.json, topics-sindh-11-mathematics.json, urdu/sindh-11-mathematics.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_m11 as d

UNITS = {1: "Complex Number", 2: "Matrices and Determinants", 3: "Sequences and Series", 4: "Mathematical Induction",
         5: "Binomial Theorem", 6: "Division of Polynomial", 7: "Vectors in Space", 8: "Fundamental Law of Trigonometry",
         9: "Trigonometric Functions", 10: "Graphs of Trigonometric Functions", 11: "Permutation and Combination", 12: "Laws of Probability"}

SECS = {
    "1.1": "Complex numbers and iota", "1.2": "Operations on complex numbers", "1.3": "Conjugate and modulus", "1.4": "Argand diagram and polar form",
    "2.1": "Types of matrices", "2.2": "Operations on matrices", "2.3": "Determinants", "2.4": "Inverse of a matrix", "2.5": "Solution of linear equations",
    "3.1": "Arithmetic progression", "3.2": "Geometric progression", "3.3": "Harmonic progression", "3.4": "Means", "3.5": "Sum of series",
    "4.1": "Principle of mathematical induction", "4.2": "Applications of induction",
    "5.1": "Binomial theorem for positive index", "5.2": "General term", "5.3": "Binomial series",
    "6.1": "Remainder theorem", "6.2": "Factor theorem", "6.3": "Synthetic division",
    "7.1": "Vectors in space", "7.2": "Scalar (dot) product", "7.3": "Vector (cross) product", "7.4": "Scalar triple product",
    "8.1": "Fundamental law of trigonometry", "8.2": "Allied angles", "8.3": "Sum and difference formulae",
    "9.1": "Trigonometric identities", "9.2": "Double and half angle formulae", "9.3": "Sum and product formulae", "9.4": "Solution of triangles",
    "10.1": "Domain, range and period", "10.2": "Graphs of trigonometric functions", "10.3": "Inverse trigonometric functions",
    "11.1": "Factorial and fundamental principle", "11.2": "Permutations", "11.3": "Combinations",
    "12.1": "Basic probability", "12.2": "Addition law of probability", "12.3": "Multiplication law of probability",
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
            order = list(range(4)); random.Random(f"SM11-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SM11-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SM11-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SM11-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SM11-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-11-mathematics"
    json.dump(dict(board="sindh", **{"class": 11}, subject="mathematics",
                   textbook="Sindh Textbook Board, Mathematics for Class XI (Sindh revised curriculum); chapters as in the ZUEB Grade XI Mathematics exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Mathematics XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Mathematics XI:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
