"""Build the Sindh boards Chemistry XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_ch12.py.
Book: Sindh Textbook Board Chemistry for Class XII (Sindh revised curriculum). Chapters and section names follow the
ZUEB Grade XI Chemistry exam syllabus 2025 (12 chapters). Paper: ZUEB HSSC-II pattern (85 theory marks:
17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16, each long = part (a) 8 + part (b) 8).
Outputs src/data/banks/sindh-12-chemistry.json, topics-sindh-12-chemistry.json, urdu/sindh-12-chemistry.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_ch12 as d

UNITS = {13: "Periodic Classification and Periodicity", 14: "s-Block Elements", 15: "p-Block Elements",
         16: "Transition Elements (d- and f-block)", 17: "Fundamental Principles of Organic Chemistry",
         18: "Hydrocarbons", 19: "Alkyl Halides", 20: "Alcohols, Phenols and Ethers",
         21: "Aldehydes and Ketones", 22: "Carboxylic Acids", 23: "Macromolecules and Biochemistry",
         24: "Environmental and Industrial Chemistry"}

SECS = {
    "13.1": "Periodic table and periods/groups", "13.2": "Periodicity of properties", "13.3": "Atomic and ionic radii", "13.4": "Ionization energy and electronegativity",
    "14.1": "General characteristics of s-block", "14.2": "Group IA (alkali metals)", "14.3": "Group IIA (alkaline earth metals)", "14.4": "Important compounds of s-block",
    "15.1": "General characteristics of p-block", "15.2": "Group IIIA and IVA elements", "15.3": "Group VA and VIA elements", "15.4": "Group VIIA (halogens) and noble gases",
    "16.1": "General characteristics of transition elements", "16.2": "Variable oxidation states", "16.3": "Complex (coordination) compounds", "16.4": "Uses of transition elements",
    "17.1": "Introduction and sources of organic compounds", "17.2": "Functional groups and classification", "17.3": "Isomerism", "17.4": "Reaction intermediates",
    "18.1": "Alkanes", "18.2": "Alkenes", "18.3": "Alkynes", "18.4": "Benzene and aromatic hydrocarbons",
    "19.1": "Nomenclature of alkyl halides", "19.2": "Preparation of alkyl halides", "19.3": "Nucleophilic substitution", "19.4": "Elimination and uses",
    "20.1": "Alcohols", "20.2": "Phenols", "20.3": "Ethers", "20.4": "Reactions and uses",
    "21.1": "Nomenclature of aldehydes and ketones", "21.2": "Preparation", "21.3": "Addition and oxidation reactions", "21.4": "Tests and uses",
    "22.1": "Nomenclature of carboxylic acids", "22.2": "Preparation", "22.3": "Acidity and reactions", "22.4": "Derivatives and uses",
    "23.1": "Polymers and polymerization", "23.2": "Carbohydrates", "23.3": "Proteins and amino acids", "23.4": "Lipids and nucleic acids",
    "24.1": "Atmosphere and air pollution", "24.2": "Water pollution", "24.3": "Green chemistry", "24.4": "Industrial chemistry",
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
            order = list(range(4)); random.Random(f"SC12-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SC12-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SC12-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SC12-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SC12-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-12-chemistry"
    json.dump(dict(board="sindh", **{"class": 11}, subject="chemistry",
                   textbook="Sindh Textbook Board, Chemistry for Class XII (Sindh revised curriculum); chapters as in the ZUEB Grade XI Chemistry exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Chemistry XII, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Chemistry XII:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
