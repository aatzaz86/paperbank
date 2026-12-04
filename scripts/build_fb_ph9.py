"""Build the Federal Board (FBISE) Physics 9 bank and topics from scripts/drafts/fb_ph9_c*.py.
Book: National Book Foundation Physics 9 (Model Textbook, NCP 2022-23). Topics = book sections.
SLOs the FBISE Assessment Framework assesses only by practical (PBA) or formatively are left out.
Kinds: obj (straight MCQ), obj_s (MCQ with a situation), srq (3 marks), erq (6 marks, three parts)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_ph9_c1_3 as a, fb_ph9_c4_6 as b, fb_ph9_c7_9 as c

CH = {1: ("Physical Quantities and Measurement", a.C1, 5), 2: ("Kinematics", a.C2, 35), 3: ("Dynamics I", a.C3, 61),
      4: ("Dynamics II", b.C4, 87), 5: ("Pressure and Deformation in Solids", b.C5, 116), 6: ("Work and Energy", b.C6, 138),
      7: ("Density and Temperature", c.C7, 166), 8: ("Magnetism", c.C8, 188), 9: ("Nature of Science", c.C9, 206)}
PBA = {"A-12", "A-13", "A-14", "A-15", "A-16", "A-19", "B-21", "B-22", "B-48", "B-57", "B-58"}
SECS = {
    "1.1": "Introduction to physics and its branches", "1.2": "Physical and non-physical quantities; base and derived quantities",
    "1.3": "International System of Units (SI)", "1.4": "Scientific notation (standard form)", "1.5": "Prefixes",
    "1.6": "Scalars and vectors; resultant of vectors at right angles", "1.7": "Estimates and measuring instruments",
    "1.8": "Errors in measurement", "1.9": "Precision and accuracy", "1.10": "Significant figures and rounding off",
    "2.1": "Rest, motion and types of motion", "2.2": "Distance and displacement", "2.3": "Speed and velocity",
    "2.4": "Acceleration", "2.5": "Motion due to gravity", "2.6": "Graphical analysis of motion",
    "3.1": "Force: contact and non-contact, types, fundamental forces, free-body diagrams", "3.2": "Newton's laws of motion and their limitations",
    "3.3": "Mass and weight", "3.4": "Gravitational field", "3.5": "Momentum, impulse and conservation of momentum",
    "4.1": "Like and unlike parallel forces", "4.2": "Moment of a force and principle of moments", "4.3": "Centre of mass and centre of gravity",
    "4.4": "Equilibrium and its states", "4.5": "Stability", "4.6": "Friction and terminal velocity", "4.7": "Centripetal force",
    "4.8": "Orbital motion and orbital speed", "4.9": "Planetary data",
    "5.1": "Elasticity and Hooke's law", "5.2": "Pressure", "5.3": "Atmospheric pressure and barometer", "5.4": "Pressure in liquids",
    "5.5": "Manometer", "5.6": "Pascal's law and hydraulics",
    "6.1": "Work", "6.2": "Energy, its forms and conservation", "6.3": "Energy resources", "6.4": "Power", "6.5": "Efficiency",
    "7.1": "Density", "7.2": "Measuring densities", "7.3": "States of matter and plasma", "7.5": "Particle motion and temperature",
    "7.6": "Internal energy", "7.8": "Thermometric properties", "7.9": "Fixed points and temperature scales",
    "7.10": "Sensitivity, range and linearity", "7.11": "Liquid-in-glass and thermocouple thermometers", "7.12": "Structure of a liquid-in-glass thermometer",
    "8.1": "Domain theory, magnetisation and demagnetisation", "8.2": "Magnetic poles and materials", "8.3": "Induced magnetism; temporary and permanent magnets",
    "8.4": "Ferromagnetic, paramagnetic and diamagnetic materials", "8.5": "Magnetic fields, Earth's field and shielding", "8.6": "Uses of magnets and electromagnets",
    "9.1": "Physics and its scope", "9.2": "Fields of physics and interdisciplinary science", "9.3": "Hypothesis, theory, law and falsifiability",
    "9.4": "Science, technology and engineering",
}

def build():
    mcq, short, dropped = [], [], 0
    for ch, (_, d, _p) in CH.items():
        for kind, rows in (("obj", d["MCQ"]), ("obj_s", d["MCQ_S"])):
            for sec, page, slo, q, opts, why in rows:
                if slo in PBA: dropped += 1; continue
                assert len(opts) == 4 and len(set(opts)) == 4, q
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                o = opts[:]; random.Random(f"{ch}-{q}").shuffle(o)
                mcq.append(dict(id=f"F9P-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium", status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=f"P-09-{slo}"))
        for kind, rows in (("srq", d["SRQ"]), ("erq", d["ERQ"])):
            for sec, page, slo, q, ans in rows:
                if slo in PBA: dropped += 1; continue
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                short.append(dict(id=f"F9P-{kind[0].upper()}{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium",
                                  status="draft", q=q, ans=ans, slo=f"P-09-{slo}"))
    bank = dict(board="federal", **{"class": 9}, subject="physics",
                textbook="National Book Foundation Physics 9 (Model Textbook, NCP 2022-23); FBISE Assessment Framework SSC-I",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-physics.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for ch, (_, _d, page) in CH.items():
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == ch}, key=lambda s: int(s.split(".")[1]))
        topics[str(ch)] = [dict(sec=s, label=s, name=SECS[s], page=min(q["page"] for q in mcq + short if q["sec"] == s), removed=False) for s in secs]
    json.dump(dict(book="Physics 9 (National Book Foundation, NCP 2022-23)", chapters=topics), open("src/data/topics-federal-9-physics.json", "w"), indent=1)
    for ch, (name, _d, _p) in CH.items():
        print(ch, name, {k: sum(1 for q in mcq + short if q["ch"] == ch and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")})
    print(len(mcq), "MCQs,", len(short), "SRQ/ERQ; dropped (PBA-only SLOs):", dropped)

if __name__ == "__main__":
    build()
