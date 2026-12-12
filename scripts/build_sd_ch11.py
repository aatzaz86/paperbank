"""Build the Sindh boards Chemistry XI (HSSC-I) bank, topics and Urdu text from scripts/drafts/sd_ch11.py.
Book: Sindh Textbook Board Chemistry for Class XI (Sindh revised curriculum). Chapters and section names follow the
ZUEB Grade XI Chemistry exam syllabus 2025 (12 chapters). Paper: ZUEB HSSC-I pattern (85 theory marks:
17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16, each long = part (a) 8 + part (b) 8).
Outputs src/data/banks/sindh-11-chemistry.json, topics-sindh-11-chemistry.json, urdu/sindh-11-chemistry.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_ch11 as d

UNITS = {1: "Stoichiometry", 2: "Atomic Structure", 3: "Theories of Covalent Bonding and Shapes of Molecules",
         4: "States of Matter I: Gases", 5: "States of Matter II: Liquids", 6: "States of Matter III: Solids",
         7: "Chemical Equilibrium", 8: "Acids, Bases and Salts", 9: "Chemical Kinetics",
         10: "Solutions and Colloids", 11: "Thermochemistry", 12: "Electrochemistry"}

SECS = {
    "1.1": "Atomic, molecular and formula mass", "1.2": "The mole concept", "1.3": "Avogadro's number",
    "1.4": "Empirical and molecular formula", "1.5": "Stoichiometric calculations", "1.6": "Limiting reactant and yield",
    "2.1": "Sub-atomic particles", "2.2": "Rutherford and Bohr models", "2.3": "Quantum numbers and orbitals",
    "2.4": "Electronic configuration", "2.5": "Atomic spectrum",
    "3.1": "Covalent bond and VSEPR theory", "3.2": "Hybridization", "3.3": "Valence bond theory",
    "3.4": "Molecular orbital theory", "3.5": "Bond properties",
    "4.1": "Gas laws", "4.2": "Ideal gas equation", "4.3": "Kinetic molecular theory of gases", "4.4": "Dalton's law of partial pressures", "4.5": "Non-ideal behaviour of gases",
    "5.1": "Intermolecular forces", "5.2": "Evaporation and vapour pressure", "5.3": "Boiling point", "5.4": "Hydrogen bonding",
    "6.1": "Types of solids", "6.2": "Crystal lattice and unit cell", "6.3": "Allotropy", "6.4": "Properties of crystalline solids",
    "7.1": "Reversible reactions and equilibrium", "7.2": "Law of mass action and Kc", "7.3": "Le Chatelier's principle", "7.4": "Industrial applications",
    "8.1": "Concepts of acids and bases", "8.2": "pH and pOH", "8.3": "Ionic product of water", "8.4": "Buffer solutions", "8.5": "Salts and hydrolysis",
    "9.1": "Rate of reaction", "9.2": "Factors affecting reaction rate", "9.3": "Order of reaction", "9.4": "Catalysis",
    "10.1": "Concentration units", "10.2": "Solubility", "10.3": "Colligative properties", "10.4": "Colloids",
    "11.1": "System, surroundings and state functions", "11.2": "Enthalpy of reaction", "11.3": "Hess's law", "11.4": "Measurement of enthalpy",
    "12.1": "Oxidation and reduction", "12.2": "Electrolysis", "12.3": "Galvanic (voltaic) cells", "12.4": "Electrode potential",
}

LONG_MARKS = 8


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
            order = list(range(4)); random.Random(f"SC11-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SC11-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SC11-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SC11-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SC11-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-11-chemistry"
    json.dump(dict(board="sindh", **{"class": 11}, subject="chemistry",
                   textbook="Sindh Textbook Board, Chemistry for Class XI (Sindh revised curriculum); chapters as in the ZUEB Grade XI Chemistry exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Chemistry XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Chemistry XI:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
