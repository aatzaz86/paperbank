"""Build the KP (Khyber Pakhtunkhwa) boards Physics 9 bank, topics and Urdu text from scripts/drafts/kp_ph9_a.py and kp_ph9_b.py.
Book: Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar — Physics 9 (English medium). Paper: KP boards SSC pattern
(65 marks): 12 MCQ x1 + 8 of 11 short (RRQ) x4 + 3 of 4 long (ERQ) x7. Questions written in our own words from the book.
Outputs src/data/banks/kpk-9-physics.json, src/data/topics-kpk-9-physics.json, src/data/urdu/kpk-9-physics.json.

Draft item format (English + Urdu; ⟨ ⟩ marks text that reads left-to-right):
  MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur_correct, ur_w, ur_w, ur_w], why)
  SHORT: (sec, diff, q, q_ur, ans)            # 4-mark RRQ
  LONG:  (sec, diff, q, q_ur, ans)            # 7-mark ERQ, whole question (stored as part a)
"""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_ph9_a as a, kp_ph9_b as b

UNITS = {1: "Physical Quantities and Measurement", 2: "Kinematics", 3: "Dynamics", 4: "Turning Effect of Forces",
         5: "Gravitation", 6: "Work and Energy", 7: "Properties of Matter", 8: "Thermal Properties of Matter",
         9: "Transfer of Heat"}

SECS = {
    # Unit 1
    "1.1": "Physics", "1.2": "Physical quantities", "1.3": "International System of Units",
    "1.4": "Scientific notation", "1.5": "Prefixes", "1.6": "Measuring instruments", "1.7": "Significant figures",
    # Unit 2
    "2.1": "Rest and motion", "2.2": "Types of motion", "2.3": "Scalars and vectors",
    "2.4": "Graphs and equations of motion", "2.5": "Motion due to gravity",
    # Unit 3
    "3.1": "Force and inertia", "3.2": "Newton's laws of motion", "3.3": "Momentum",
    "3.4": "Mass and weight", "3.5": "Collision and explosion", "3.6": "Friction", "3.7": "Uniform circular motion",
    # Unit 4
    "4.1": "Parallel forces", "4.2": "Addition of forces", "4.3": "Resolution of forces", "4.4": "Moment of a force",
    "4.5": "Principle of moments", "4.6": "Centre of mass and centre of gravity", "4.7": "Couple", "4.8": "Equilibrium and stability",
    # Unit 5
    "5.1": "Law of gravitation", "5.2": "Mass of the Earth", "5.3": "Gravitational field and g",
    "5.4": "Variation of g", "5.5": "Artificial satellites",
    # Unit 6
    "6.1": "Work", "6.2": "Energy and its units", "6.3": "Kinetic energy", "6.4": "Potential energy",
    "6.5": "Interconversion and conservation of energy", "6.6": "Sources of energy", "6.7": "Efficiency", "6.8": "Power",
    # Unit 7
    "7.1": "States of matter (kinetic molecular model)", "7.2": "Density", "7.3": "Pressure", "7.4": "Pressure in liquids",
    "7.5": "Atmospheric pressure", "7.6": "Pascal's law", "7.7": "Upthrust and Archimedes' principle",
    "7.8": "Principle of floatation", "7.9": "Elasticity",
    # Unit 8
    "8.1": "Temperature and heat", "8.2": "Internal energy", "8.3": "Thermometer and temperature scales",
    "8.4": "Thermal expansion of solids", "8.5": "Thermal expansion of liquids",
    "8.6": "Heat capacity and specific heat capacity", "8.7": "Change of state and latent heat", "8.8": "Evaporation",
    # Unit 9
    "9.1": "Transfer of heat", "9.2": "Conduction", "9.3": "Convection", "9.4": "Radiation",
    "9.5": "Applications of heat transfer", "9.6": "Greenhouse effect and global warming",
}


def build(drafts, units, secs, key, pre, textbook, book, long_marks=7):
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
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([a, b], UNITS, SECS, "kpk-9-physics", "KP9PH",
          "Physics 9, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Physics 9, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
