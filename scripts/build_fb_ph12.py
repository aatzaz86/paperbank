"""Build the Federal Board (FBISE) Physics 12 (HSSC-II) bank and topics from scripts/drafts/fb_ph12.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23); topics are groups of SLOs.
Kinds: obj (MCQ, 1 mark), srq (3 marks), erq (6-7 marks)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_ph12 as d

UNITS = {1: "Gravitational Field and Potential", 2: "Kinetic Model of Gases", 3: "Oscillations: SHM, Damping and Resonance",
         4: "Diffraction and Interference", 5: "Electrostatics and Capacitors", 6: "Alternating Current, Rectification and Inductance",
         7: "Quantum Physics", 8: "Nuclear Physics", 9: "Cosmology and Stars", 10: "Earth's Climate", 11: "Medical Imaging"}
LETTER = {1: "B", 2: "C", 3: "D", 4: "D", 5: "E", 6: "E", 7: "F", 8: "F", 9: "F", 10: "F", 11: "F"}
SLO = {
    "B-01": "Gravitational field strength", "B-02": "Gravitational field lines", "B-03": "Newton's law of gravitation",
    "B-04": "Circular orbits and orbital speed", "B-05": "Geostationary satellites", "B-06": "Variation of g with height",
    "B-07": "g near the Earth's surface", "B-08": "Gravitational potential", "B-09": "Gravitational potential energy",
    "C-01": "Kinetic theory and gas pressure", "C-02": "Assumptions and pV = ⅓Nm⟨c²⟩", "C-03": "Root mean square speed",
    "C-04": "Kinetic energy and temperature",
    "D-02": "Amplitude, period and frequency", "D-03": "Angular frequency", "D-04": "Conditions for SHM", "D-05": "Mass-spring system",
    "D-06": "SHM calculations", "D-08": "Energy in SHM", "D-09": "Total energy of an oscillator", "D-10": "Damping",
    "D-12": "Light, critical and heavy damping", "D-13": "Resonance", "D-14": "Free and forced oscillations",
    "D-18": "Uses of critical damping", "D-19": "Examples of resonance",
    "D-20": "Diffraction", "D-21": "Coherence and interference", "D-22": "Young's double-slit experiment", "D-23": "Diffraction grating",
    "E-01": "Electric potential", "E-02": "Potential gradient", "E-05": "Capacitors in series and parallel", "E-06": "Energy stored in a capacitor",
    "E-07": "Capacitance", "E-08": "Charging and discharging", "E-09": "Time constant", "E-10": "Uses of capacitors",
    "E-14": "Alternating current", "E-16": "Peak and rms values", "E-20": "Rectification", "E-21": "Smoothing",
    "E-22": "Self and mutual inductance", "E-23": "Phase in AC circuits", "E-24": "Inductor as a choke", "E-25": "Reactance",
    "E-26": "Impedance",
    "F-02": "Photon energy", "F-03": "Photon momentum", "F-06": "Photocells", "F-07": "Photoelectric effect",
    "F-08": "Intensity and photoelectric current", "F-09": "Einstein's photoelectric equation", "F-12": "De Broglie wavelength",
    "F-14": "Energy levels and line spectra", "F-16": "Pair production", "F-17": "Compton effect", "F-18": "Electron microscopes",
    "F-20": "Uncertainty principle",
    "F-22": "Mass-energy equivalence", "F-23": "Mass defect and binding energy", "F-25": "Binding energy per nucleon",
    "F-26": "Fission and fusion", "F-27": "Chain reaction", "F-29": "Control rods", "F-30": "Nuclear reactor",
    "F-32": "Radioactive decay", "F-34": "Half-life and decay constant", "F-35": "Half-life calculations",
    "F-43": "Luminosity and radiant flux", "F-44": "Inverse square law", "F-46": "Wien's displacement law",
    "F-47": "Stefan-Boltzmann law", "F-48": "Radius of a star", "F-49": "Redshift", "F-50": "Hubble's law",
    "F-52": "Components of the climate system", "F-54": "Climate inertia", "F-55": "Internal variability and external forcing",
    "F-56": "Earth's energy budget", "F-58": "Ocean density and circulation",
    "F-61": "Ultrasound and the piezoelectric effect", "F-62": "X-ray production", "F-63": "X-ray imaging", "F-64": "CT scanning",
}


def build():
    mcq, short = [], []
    for u, dom in d.U.items():
        for slo, diff, q, opts, why in dom["MCQ"]:
            assert len(opts) == 4 and len(set(opts)) == 4, q
            o = opts[:]; random.Random(f"P12-{q}").shuffle(o)
            mcq.append(dict(id=f"F12P-M{len(mcq)+1:03d}", kind="obj", ch=u, sec=slo, page=0, diff=diff, status="draft",
                            q=q, o=o, a=o.index(opts[0]), why=why, slo=f"P-12-{slo}"))
        for kind in ("SRQ", "ERQ"):
            for slo, diff, q, ans in dom[kind]:
                short.append(dict(id=f"F12P-{kind[0]}{len(short)+1:03d}", kind=kind.lower(), ch=u, sec=slo, page=0, diff=diff,
                                  status="draft", q=q, ans=ans, slo=f"P-12-{slo}"))
    for q in mcq + short:
        assert q["sec"] in SLO and q["sec"][0] == LETTER[q["ch"]], (q["id"], q["sec"])
    bank = dict(board="federal", **{"class": 12}, subject="physics",
                textbook="FBISE Assessment Framework and Model Question Paper, Physics HSSC-II (NCP 2022-23); National Book Foundation Physics 12",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-12-physics.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in UNITS:
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == u})
        topics[str(u)] = [dict(sec=s, label=f"{u}.{i}", name=SLO[s], page=0, removed=False) for i, s in enumerate(secs, 1)]
    json.dump(dict(book="Physics 12 (FBISE HSSC-II, NCP 2022-23), topics = Assessment Framework content areas", chapters=topics),
              open("src/data/topics-federal-12-physics.json", "w"), indent=1, ensure_ascii=False)
    for u in UNITS:
        print(u, UNITS[u], {k: sum(1 for q in mcq + short if q["ch"] == u and q["kind"] == k) for k in ("obj", "srq", "erq")})

if __name__ == "__main__":
    build()
