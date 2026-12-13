"""Build the Sindh boards Physics XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_ph12.py.
Book: Sindh Textbook Board "Fundamentals of Physics" for Class XII (Sindh revised curriculum). Units and section names
follow the standard HSSC-II Physics structure (chapters 11-19), complementing the Sindh XI book; verify against the ZUEB Grade XII Physics syllabus 2025.
Paper: ZUEB HSSC-II pattern (85 theory marks: 17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16, each long = part (a) 8 + part (b) 8).
Outputs src/data/banks/sindh-12-physics.json, src/data/topics-sindh-12-physics.json, src/data/urdu/sindh-12-physics.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_ph12 as d

UNITS = {11: "Heat and Thermodynamics", 12: "Electrostatics", 13: "Current Electricity", 14: "Electromagnetism",
         15: "Electromagnetic Induction and Alternating Current", 16: "Physics of Solids and Electronics",
         17: "Dawn of Modern Physics", 18: "Atomic Spectra", 19: "Nuclear Physics"}

SECS = {
    "11.1": "Kinetic molecular theory and gas laws", "11.2": "Internal energy and the first law", "11.3": "Thermodynamic processes", "11.4": "Second law and engines",
    "12.1": "Coulomb's law and electric field", "12.2": "Electric field intensity and flux", "12.3": "Electric potential", "12.4": "Capacitors",
    "13.1": "Current and resistance", "13.2": "Ohm's law and resistivity", "13.3": "EMF and circuits", "13.4": "Kirchhoff's laws and power",
    "14.1": "Magnetic field of a current", "14.2": "Force on a current-carrying conductor", "14.3": "Torque on a current loop", "14.4": "Applications of electromagnetism",
    "15.1": "Electromagnetic induction", "15.2": "Faraday's and Lenz's laws", "15.3": "Transformers and inductance", "15.4": "Alternating current",
    "16.1": "Classification of solids", "16.2": "Semiconductors", "16.3": "The p-n junction diode", "16.4": "Transistors and logic gates",
    "17.1": "Special theory of relativity", "17.2": "Black-body radiation and quantum theory", "17.3": "Photoelectric effect", "17.4": "Wave-particle duality",
    "18.1": "Atomic structure and Bohr's model", "18.2": "Atomic spectra", "18.3": "X-rays", "18.4": "Lasers",
    "19.1": "Structure of the nucleus", "19.2": "Radioactivity", "19.3": "Mass defect and binding energy", "19.4": "Nuclear reactions, fission and fusion",
}

LONG_MARKS = 8  # each ERQ part (a) and (b) is 8 marks in the ZUEB HSSC-I pattern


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
            order = list(range(4)); random.Random(f"SP12-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SP12-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SP12-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SP12-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SP12-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-12-physics"
    json.dump(dict(board="sindh", **{"class": 11}, subject="physics",
                   textbook="Sindh Textbook Board, Fundamentals of Physics for Class XII (Sindh revised curriculum); units as in the ZUEB Grade XI Physics exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Fundamentals of Physics XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Physics XII:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
