"""Build the Sindh boards Biology XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_bio12.py.
Book: Sindh Textbook Board Biology for Class XII. Chapters follow the Sindh revised curriculum Grade XI Biology (14 chapters), verified against the
standard HSSC-II Biology structure (chapters 15-25), complementing the Sindh XI book; verify against the ZUEB Grade XII Biology syllabus 2025.
Paper: ZUEB HSSC-II science pattern (85 theory marks: 17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16,
each long = part (a) 8 + part (b) 8), as used for Physics XI and Chemistry XI.
Outputs src/data/banks/sindh-12-biology.json, topics-sindh-12-biology.json, urdu/sindh-12-biology.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_bio12 as d

UNITS = {15: "Homeostasis", 16: "Support and Movement", 17: "Coordination and Control",
         18: "Reproduction", 19: "Growth and Development", 20: "Chromosomes and DNA",
         21: "Cell Cycle and Inheritance", 22: "Biotechnology", 23: "Evolution",
         24: "Ecosystem and Ecology", 25: "Man and his Environment"}

SECS = {
    "15.1": "Homeostasis in plants", "15.2": "Thermoregulation and osmoregulation", "15.3": "The human kidney and excretion", "15.4": "Kidney disorders",
    "16.1": "Support in plants", "16.2": "The human skeleton", "16.3": "Joints and muscles", "16.4": "Movement and locomotion",
    "17.1": "Nervous coordination", "17.2": "The human nervous system", "17.3": "Chemical coordination (hormones)", "17.4": "Coordination in plants",
    "18.1": "Reproduction in plants", "18.2": "Human reproductive system", "18.3": "Sexual and asexual reproduction", "18.4": "Reproductive health",
    "19.1": "Growth in plants", "19.2": "Development in animals", "19.3": "Embryonic development", "19.4": "Ageing and regeneration",
    "20.1": "Structure of chromosomes", "20.2": "Structure of DNA", "20.3": "DNA replication", "20.4": "Protein synthesis",
    "21.1": "Mitosis and meiosis", "21.2": "Mendel's laws of inheritance", "21.3": "Gene linkage and crossing over", "21.4": "Genetic disorders",
    "22.1": "Introduction to biotechnology", "22.2": "Genetic engineering", "22.3": "Applications in medicine and agriculture", "22.4": "Fermentation and products",
    "23.1": "Theories of evolution", "23.2": "Evidence of evolution", "23.3": "Natural selection", "23.4": "Origin of life",
    "24.1": "Components of an ecosystem", "24.2": "Flow of energy and food chains", "24.3": "Biogeochemical cycles", "24.4": "Ecological succession",
    "25.1": "Human population and resources", "25.2": "Pollution and conservation", "25.3": "Deforestation and biodiversity", "25.4": "Biology and human welfare",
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
            order = list(range(4)); random.Random(f"SB12-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SB12-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SB12-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SB12-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SB12-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-12-biology"
    json.dump(dict(board="sindh", **{"class": 11}, subject="biology",
                   textbook="Sindh Textbook Board, Biology for Class XII; chapters follow the standard FSc Part-1 Biology structure (Sindh revised curriculum)",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Biology XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Biology XII:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
