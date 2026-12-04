"""Build the Federal Board (FBISE) Chemistry 9 bank and topics from scripts/drafts/fb_ch9_u*.py.
Book: National Book Foundation Chemistry 9 (Model Textbook, NCP 2022-23). Topics = book sections.
Units 16-19 (empirical data, separation, qualitative analysis, chromatography) are formative or PBA-only, so not in the theory bank.
Kinds: obj (straight MCQ), obj_s (MCQ with a situation), srq (3 marks), erq (6 marks)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_ch9_u1_5 as a, fb_ch9_u6_10 as b, fb_ch9_u11_15 as c

NAMES = {1: "Nature of Science in Chemistry", 2: "Matter", 3: "Atomic Structure", 4: "Periodic Table and Periodicity of Properties",
         5: "Chemical Bonding", 6: "Stoichiometry", 7: "Electrochemistry", 8: "Energetics", 9: "Chemical Equilibrium",
         10: "Acids, Bases and Salts", 11: "Environmental Chemistry - Air", 12: "Environmental Chemistry - Water",
         13: "Organic Chemistry", 14: "Hydrocarbons", 15: "Biochemistry"}
START = {1: 5, 2: 15, 3: 27, 4: 45, 5: 73, 6: 96, 7: 114, 8: 129, 9: 137, 10: 143, 11: 153, 12: 166, 13: 177, 14: 195, 15: 200}
DATA = {n: getattr(a if n <= 5 else b if n <= 10 else c, f"C{n}") for n in NAMES}
CH = {n: (NAMES[n], DATA[n], START[n]) for n in NAMES}
PBA = {"A-04", "B-12"}  # formative-only in the Assessment Framework
SECS = {
    "1.1": "Definition of chemistry", "1.2": "Branches of chemistry", "1.3": "Essential questions for the branches of chemistry",
    "1.4": "Daily life applications of chemistry",
    "2.1": "States of matter", "2.2": "Elements, compounds and mixtures", "2.3": "Allotropes", "2.4": "Solutions and solubility", "2.5": "Colloids and suspensions",
    "3.1": "Atomic models", "3.2": "Subatomic particles", "3.3": "Proton (atomic) number", "3.4": "Relative atomic mass and atomic mass unit",
    "3.5": "Isotopes", "3.6": "Cations and anions", "3.7": "Electronic configuration",
    "4.1": "Periodic table: periods and groups", "4.2": "Group number and charge on an ion", "4.3": "Periodicity of properties",
    "4.4": "Characteristic properties; alkali metals", "4.5": "Transition elements", "4.7": "Halogens", "4.8": "Noble gases",
    "4.9": "Physical properties of metals and non-metals",
    "5.1": "Why do atoms react?", "5.3": "Types of bonds", "5.4": "Intermolecular forces", "5.5": "Bonding, structure and properties", "5.6": "Metallic bonds",
    "6.1": "Empirical and molecular formula", "6.2": "Molecular mass and formula mass", "6.3": "Formulae of ionic compounds",
    "6.4": "Avogadro's number and mole", "6.5": "Chemical calculations", "6.6": "Chemical equations and balancing", "6.7": "Molecular and structural formula",
    "7.1": "Oxidation and reduction", "7.2": "Oxidation states and rules", "7.3": "Formula of an ionic compound", "7.4": "Oxidizing and reducing agents",
    "7.5": "Corrosion and its prevention",
    "8.2": "Exothermic and endothermic reactions", "8.3": "Enthalpy of reaction", "8.4": "Bond energy", "8.5": "Activation energy and energy profiles",
    "8.6": "Catalyst", "8.7": "Respiration",
    "9.1": "Reversible reactions and dynamic equilibrium", "9.2": "Conditions for equilibrium", "9.3": "Effect of conditions on equilibrium",
    "10.1": "Concepts of acids and bases", "10.2": "Strength of acids and bases; pH", "10.3": "Characteristic properties of acids",
    "10.4": "Characteristic properties of bases", "10.5": "Oxides, hydroxides and acid rain",
    "11.1": "Composition of the atmosphere", "11.2": "Air pollutants", "11.3": "Sources of air pollution", "11.4": "Global warming",
    "11.5": "Acid rain and its effects", "11.6": "Catalytic converters", "11.7": "Strategies to reduce environmental problems",
    "11.8": "Photosynthesis", "11.9": "Personal protective measures against pollution", "11.10": "Risk factors",
    "12.1": "Properties of water", "12.2": "Treatment of domestic water supply", "12.3": "Water pollution", "12.4": "Waterborne diseases",
    "12.6": "Water scarcity in Pakistan", "12.7": "Fertilizers",
    "13.1": "Organic compounds", "13.2": "Homologous series", "13.3": "Structural formula and isomers", "13.4": "Saturated and unsaturated hydrocarbons",
    "13.6": "Classification of organic compounds", "13.7": "Functional groups",
    "14.1": "Alkanes", "14.2": "Preparation of alkanes", "14.3": "Properties of alkanes",
    "15.1": "Nutrition and healthy eating", "15.2": "Biomolecules", "15.3": "Carbohydrates: a source of energy", "15.4": "Proteins",
    "15.5": "Lipids", "15.6": "Nucleic acids", "15.8": "Required daily intake for young adults",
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
                mcq.append(dict(id=f"F9C-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium", status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=f"C-09-{slo}"))
        for kind, rows in (("srq", d["SRQ"]), ("erq", d["ERQ"])):
            for sec, page, slo, q, ans in rows:
                if slo in PBA: dropped += 1; continue
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                short.append(dict(id=f"F9C-{kind[0].upper()}{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium",
                                  status="draft", q=q, ans=ans, slo=f"C-09-{slo}"))
    bank = dict(board="federal", **{"class": 9}, subject="chemistry",
                textbook="National Book Foundation Chemistry 9 (Model Textbook, NCP 2022-23); FBISE Assessment Framework SSC-I",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-chemistry.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for ch, (_, _d, page) in CH.items():
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == ch}, key=lambda s: int(s.split(".")[1]))
        topics[str(ch)] = [dict(sec=s, label=s, name=SECS[s], page=min(q["page"] for q in mcq + short if q["sec"] == s), removed=False) for s in secs]
    json.dump(dict(book="Chemistry 9 (National Book Foundation, NCP 2022-23)", chapters=topics), open("src/data/topics-federal-9-chemistry.json", "w"), indent=1)
    for ch, (name, _d, _p) in CH.items():
        print(ch, name, {k: sum(1 for q in mcq + short if q["ch"] == ch and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")})
    print(len(mcq), "MCQs,", len(short), "SRQ/ERQ; dropped (formative-only SLOs):", dropped)

if __name__ == "__main__":
    build()
