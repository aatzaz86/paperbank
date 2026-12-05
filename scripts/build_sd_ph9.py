"""Build the Sindh boards Physics 9 bank, topics and Urdu text from scripts/drafts/sd_ph9_a.py and sd_ph9_b.py.
Book: Sindh Textbook Board Physics IX (Sindh revised curriculum); units and sections follow the ZUEB Grade IX Physics
exam syllabus 2025 (same units as the STBB book). Paper: Karachi Board SSC-I 2026 pattern (60 marks).
Outputs src/data/banks/sindh-9-physics.json, src/data/topics-sindh-9-physics.json, src/data/urdu/sindh-9-physics.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_ph9_a as a, sd_ph9_b as b

UNITS = {1: "Physical Quantities and Measurement", 2: "Kinematics", 3: "Dynamics", 4: "Turning Effect of Forces", 5: "Forces and Matter",
         6: "Gravitation", 7: "Energy Sources and Transfer of Energy", 8: "Properties of Matter", 9: "Thermal Properties of Matter"}
SECS = {"1.1": "Introduction to physics", "1.2": "Measuring instruments", "1.3": "Prefixes", "1.4": "Standard form", "1.5": "Density",
        "1.6": "Significant figures", "2.1": "Rest and motion", "2.2": "Types of motion", "2.3": "Describing motion", "2.4": "Scalars and vectors",
        "2.5": "Graphical analysis of motion", "2.6": "Equations of motion", "2.7": "Motion due to gravity", "3.1": "Momentum",
        "3.2": "Newton's laws of motion", "3.3": "Friction", "4.1": "Forces on bodies", "4.2": "Addition of forces", "4.3": "Resolution of forces",
        "4.4": "Moment of force", "4.5": "Principle of moments", "4.6": "Centre of mass", "4.7": "Couple", "4.8": "Equilibrium", "4.9": "Stability",
        "5.1": "Forces acting on solids", "5.2": "Stretching springs", "5.3": "Hooke's law", "5.4": "Pressure", "6.1": "Law of gravitation",
        "6.2": "Weight", "6.3": "Mass of the Earth", "6.4": "Artificial satellites", "7.1": "Work", "7.2": "Forms of energy",
        "7.3": "Conversion of energy", "7.4": "Renewable and non-renewable sources", "7.5": "Efficiency", "7.6": "Power",
        "8.1": "Kinetic molecular model of matter", "8.2": "Forces and kinetic theory", "8.3": "Gases and kinetic theory",
        "9.1": "Heat and temperature", "9.2": "Specific heat capacity", "9.3": "Heat of fusion and vaporisation", "9.4": "Evaporation",
        "9.5": "Thermal expansion"}


def build(drafts, units, secs, key, pre, textbook, book, long_marks=6):
    U = {}
    for d in drafts: U.update(d.U)
    mcq, short, long_, ur = [], [], [], {}
    def tr(en, urd):
        assert en and urd, en
        if en in ur and ur[en] != urd:
            print("  same English, other Urdu kept first:", en, "|", urd); return
        ur[en] = urd
    for u in sorted(U):
        dom = U[u]
        for i, (sec, diff, q, qu, opts, ou, why) in enumerate(dom["MCQ"], 1):
            assert sec in secs and sec.split(".")[0] == str(u) and len(opts) == 4 == len(ou) and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"{pre}-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"{pre}-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom["SHORT"], 1):
            assert sec in secs and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"{pre}-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom["LONG"], 1):
            assert sec in secs and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"{pre}-C{u}-L{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=long_marks, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question"
    board, cls, subject = key.split("-")
    json.dump(dict(board=board, **{"class": int(cls)}, subject=subject, textbook=textbook, mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in units:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=secs[s], page=0, removed=False) for s in used]
    json.dump(dict(book=book, chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    for u in units:
        print(u, units[u], {k: sum(1 for x in lst if x["ch"] == u) for k, lst in (("mcq", mcq), ("short", short), ("long", long_))})

if __name__ == "__main__":
    build([a, b], UNITS, SECS, "sindh-9-physics", "SP9", "Sindh Textbook Board Physics IX (Sindh revised curriculum); units as in the ZUEB Grade IX syllabus 2025",
          "Physics IX, Sindh Textbook Board")
