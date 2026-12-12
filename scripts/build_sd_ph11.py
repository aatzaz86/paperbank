"""Build the Sindh boards Physics XI (HSSC-I) bank, topics and Urdu text from scripts/drafts/sd_ph11.py.
Book: Sindh Textbook Board "Fundamentals of Physics" for Class XI (Sindh revised curriculum). Units and section names
follow the ZUEB Grade XI Physics exam syllabus 2025 (same chapter structure as the STBB book, 10 chapters).
Paper: ZUEB HSSC-I pattern (85 theory marks: 17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16, each long = part (a) 8 + part (b) 8).
Outputs src/data/banks/sindh-11-physics.json, src/data/topics-sindh-11-physics.json, src/data/urdu/sindh-11-physics.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_ph11 as d

UNITS = {1: "Scope of Physics", 2: "Scalars and Vectors", 3: "Motion", 4: "Motion in Two Dimensions",
         5: "Torque, Angular Momentum and Equilibrium", 6: "Gravitation", 7: "Work, Power and Energy",
         8: "Wave Motion and Sound", 9: "Nature of Light", 10: "Geometrical Optics"}

SECS = {
    "1.1": "Physical quantities", "1.2": "International system of units", "1.3": "Errors and uncertainties",
    "1.4": "Significant figures", "1.5": "Dimensions of physical quantities", "1.6": "Scope of physics",
    "2.1": "Scalars and vectors", "2.2": "Rectangular components of a vector", "2.3": "Addition of vectors",
    "2.4": "Scalar (dot) product", "2.5": "Vector (cross) product",
    "3.1": "Displacement, velocity and acceleration", "3.2": "Equations of motion", "3.3": "Newton's laws of motion",
    "3.4": "Momentum and impulse", "3.5": "Law of conservation of momentum", "3.6": "Elastic and inelastic collisions",
    "4.1": "Projectile motion", "4.2": "Uniform circular motion", "4.3": "Centripetal force", "4.4": "Applications of circular motion",
    "5.1": "Torque", "5.2": "Couple", "5.3": "Equilibrium", "5.4": "Angular momentum",
    "6.1": "Law of gravitation", "6.2": "Variation of g", "6.3": "Artificial satellites", "6.4": "Orbital velocity and weightlessness",
    "7.1": "Work and its units", "7.2": "Power", "7.3": "Kinetic and potential energy", "7.4": "Work-energy principle", "7.5": "Conservation of energy",
    "8.1": "Types of waves", "8.2": "Properties of waves", "8.3": "Sound and its characteristics", "8.4": "Speed of sound", "8.5": "Superposition, beats and resonance",
    "9.1": "Wave nature of light", "9.2": "Interference of light", "9.3": "Diffraction of light", "9.4": "Polarization of light",
    "10.1": "Reflection and spherical mirrors", "10.2": "Refraction of light", "10.3": "Thin lenses and lens formula", "10.4": "Optical instruments",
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
            order = list(range(4)); random.Random(f"SP11-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SP11-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SP11-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SP11-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SP11-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-11-physics"
    json.dump(dict(board="sindh", **{"class": 11}, subject="physics",
                   textbook="Sindh Textbook Board, Fundamentals of Physics for Class XI (Sindh revised curriculum); units as in the ZUEB Grade XI Physics exam syllabus 2025",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Fundamentals of Physics XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Physics XI:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
