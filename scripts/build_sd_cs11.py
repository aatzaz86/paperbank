"""Build the Sindh boards Computer Science XI (HSSC-I) bank, topics and Urdu text from scripts/drafts/sd_cs11.py.
Units follow the Sindh revised curriculum Grade XI Computer Science (National Curriculum 2022-23), verified against
the ZUEB/AKU-EB HSSC-I Computer Science examination syllabus 2025. Unit 8 (Entrepreneurship in the Digital Age) is
formative-only, so it is not examined; the paper covers units 1-7.
Paper: same 85-mark HSSC-I shape as Physics XI / Chemistry XI / Biology XI (17 MCQ + any 9 of 14 short x 4 +
any 2 of 3 extended questions, two parts 8+8). NOTE: the exact ZUEB Computer Science marks grid (whether it uses the
50% MCQ model) could not be fetched; realign if ZUEB's grid differs.
Outputs src/data/banks/sindh-11-computer.json, topics-sindh-11-computer.json, urdu/sindh-11-computer.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_cs11 as d

UNITS = {1: "Computing Systems", 2: "Computational Thinking and Algorithm", 3: "Programming Fundamentals (Python)",
         4: "Data and Analysis", 5: "Applications of Computer Science", 6: "Impacts of Computing", 7: "Digital Literacy"}

SECS = {
    "1.1": "Data representation in a digital computer", "1.2": "Logic gates and K-map", "1.3": "Software development",
    "1.4": "Networks and cloud computing", "1.5": "Cybersecurity fundamentals",
    "2.1": "Computational thinking and artefacts", "2.2": "Algorithms",
    "3.1": "Programming basics", "3.2": "Variables and input/output", "3.3": "Operators",
    "3.4": "Selection statements", "3.5": "Repetition (loops)", "3.6": "Libraries and debugging",
    "4.1": "Statistical modelling", "4.2": "Experimental design in data science", "4.3": "Statistics and data visuals",
    "5.1": "Internet of Things (IoT)", "5.2": "Blockchain and blockchain networks", "5.3": "AI systems and stakeholders",
    "6.1": "Information sources, privacy and security", "6.2": "Ethical use of information", "6.3": "Impacts of connectivity",
    "7.1": "Introduction to digital literacy", "7.2": "Advanced search techniques", "7.3": "Designing data-collection approaches",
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
    key = "sindh-11-computer"
    json.dump(dict(board="sindh", **{"class": 11}, subject="computer",
                   textbook="Sindh revised curriculum Grade XI Computer Science (National Curriculum 2022-23); units verified against the ZUEB/AKU-EB HSSC-I Computer Science syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Computer Science XI (Sindh revised curriculum)", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Computer Science XI:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
