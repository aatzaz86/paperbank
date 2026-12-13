"""Build the Sindh boards Computer Science XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_cs12.py.
Units follow the Sindh revised curriculum Grade XII Computer Science (National Curriculum 2022-23), verified against
the ZUEB/AKU-EB HSSC-II Computer Science examination syllabus 2025. Units cover the HSSC-II Computer Science topics (OOP, data structures, databases, web, networks, AI, software engineering).
Paper: same 85-mark HSSC-II shape as Physics XI / Chemistry XI / Biology XI (17 MCQ + any 9 of 14 short x 4 +
any 2 of 3 extended questions, two parts 8+8). NOTE: the exact ZUEB Computer Science marks grid (whether it uses the
50% MCQ model) could not be fetched; realign if ZUEB's grid differs.
Outputs src/data/banks/sindh-12-computer.json, topics-sindh-12-computer.json, urdu/sindh-12-computer.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_cs12 as d

UNITS = {8: "Object-Oriented Programming", 9: "Data Structures and Algorithms", 10: "Database Systems and SQL",
         11: "Web Development", 12: "Computer Networks and Data Communication", 13: "Artificial Intelligence and Machine Learning",
         14: "Software Engineering and Project Management"}

SECS = {
    "8.1": "Classes and objects", "8.2": "Encapsulation and abstraction", "8.3": "Inheritance", "8.4": "Polymorphism",
    "9.1": "Arrays and lists", "9.2": "Stacks and queues", "9.3": "Searching algorithms", "9.4": "Sorting algorithms",
    "10.1": "Databases and DBMS", "10.2": "The relational model, keys", "10.3": "SQL queries", "10.4": "Normalization",
    "11.1": "HTML and web pages", "11.2": "CSS and styling", "11.3": "Client and server side", "11.4": "Web and databases",
    "12.1": "Networks and topologies", "12.2": "The OSI and TCP/IP models", "12.3": "IP addressing and protocols", "12.4": "Network security",
    "13.1": "Introduction to artificial intelligence", "13.2": "Machine learning", "13.3": "Neural networks", "13.4": "Applications and ethics of AI",
    "14.1": "The software development life cycle", "14.2": "Requirements and design", "14.3": "Testing and maintenance", "14.4": "Project management",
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
            order = list(range(4)); random.Random(f"SCS12-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SCS12-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SCS12-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SCS12-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SCS12-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-12-computer"
    json.dump(dict(board="sindh", **{"class": 11}, subject="computer",
                   textbook="Sindh revised curriculum Grade XII Computer Science (National Curriculum 2022-23); units verified against the ZUEB/AKU-EB HSSC-I Computer Science syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Computer Science XI (Sindh revised curriculum)", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Computer Science XII:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
