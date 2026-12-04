"""Build the Federal Board (FBISE) Biology 9 bank and topics from scripts/drafts/fb_bio9_u*.py.
Book: National Book Foundation Biology 9 (Model Textbook, NCP 2022-23). Topics = book sections.
Kinds: obj (straight MCQ), obj_s (MCQ with a situation), srq (3 marks), erq (6 marks)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_bio9_u1_5 as a, fb_bio9_u6_10 as b

NAMES = {1: "The Science of Biology", 2: "Biodiversity", 3: "Cell", 4: "Cell Cycle", 5: "Tissues, Organs and Organ Systems",
         6: "Molecular Biology", 7: "Metabolism", 8: "Plant Physiology", 9: "Plant Reproduction", 10: "Evolution"}
START = {1: 5, 2: 20, 3: 31, 4: 48, 5: 64, 6: 77, 7: 93, 8: 112, 9: 129, 10: 146}
DATA = {n: getattr(a if n <= 5 else b, f"U{n}") for n in NAMES}
CH = {n: (NAMES[n], DATA[n], START[n]) for n in NAMES}
PBA = {"B-04"}  # formative-only in the Assessment Framework
SECS = {
    "1.1": "Introduction to biology", "1.2": "Major fields and sub-fields of biology", "1.3": "Relationship of biology with other sciences",
    "1.4": "Careers in biology", "1.5": "Science as a collaborative field", "1.6": "Biological method", "1.7": "Hypothesis, theory and law",
    "1.8": "Malaria: an example of the biological method",
    "2.1": "Biodiversity", "2.2": "Classification", "2.3": "History of classification", "2.4": "Five kingdoms and the three-domain system",
    "2.5": "Taxonomic ranks", "2.7": "Binomial nomenclature", "2.8": "Complications of classifying viruses",
    "3.1": "Cell structure and organelles", "3.2": "Cell specialization", "3.3": "Division of labour",
    "4.1": "Cell cycle, interphase and cancer", "4.2": "Spindle apparatus", "4.3": "Mitosis", "4.4": "Stem cells", "4.5": "Meiosis and its significance",
    "5.1": "Levels of organization", "5.2": "Homeostasis", "5.3": "Plant tissues, organs and the leaf",
    "6.1": "Molecular biology", "6.3": "Proteins", "6.4": "Lipids", "6.5": "Carbohydrates", "6.6": "Classification of carbohydrates",
    "6.7": "Nucleic acids and DNA structure", "6.8": "DNA as carrier of genetic information", "6.9": "Structure of RNA", "6.11": "Flow of genetic information",
    "7.1": "Metabolism and its types", "7.2": "Enzymes and their characteristics", "7.3": "Mechanism of enzyme action", "7.4": "Factors affecting enzyme activity",
    "7.5": "Enzyme inhibition", "7.6": "ATP: the energy currency", "7.7": "Photosynthesis", "7.8": "Respiration",
    "8.1": "Plant nutrients", "8.2": "Transport in plants and transpiration", "8.3": "Gas exchange in plants", "8.4": "Homeostasis and excretion in plants",
    "9.1": "Asexual reproduction", "9.2": "Sexual reproduction, seeds and germination",
    "10.1": "Variation, adaptation and natural selection", "10.2": "Evidences of evolution", "10.3": "Speciation",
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
                mcq.append(dict(id=f"F9B-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium", status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=f"B-09-{slo}"))
        for kind, rows in (("srq", d["SRQ"]), ("erq", d["ERQ"])):
            for sec, page, slo, q, ans in rows:
                if slo in PBA: dropped += 1; continue
                assert sec.split(".")[0] == str(ch) and sec in SECS, (ch, sec, q)
                short.append(dict(id=f"F9B-{kind[0].upper()}{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=page, diff="medium",
                                  status="draft", q=q, ans=ans, slo=f"B-09-{slo}"))
    bank = dict(board="federal", **{"class": 9}, subject="biology",
                textbook="National Book Foundation Biology 9 (Model Textbook, NCP 2022-23); FBISE Assessment Framework SSC-I",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-biology.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for ch, (_, _d, page) in CH.items():
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == ch}, key=lambda s: int(s.split(".")[1]))
        topics[str(ch)] = [dict(sec=s, label=s, name=SECS[s], page=min(q["page"] for q in mcq + short if q["sec"] == s), removed=False) for s in secs]
    json.dump(dict(book="Biology 9 (National Book Foundation, NCP 2022-23)", chapters=topics), open("src/data/topics-federal-9-biology.json", "w"), indent=1)
    for ch, (name, _d, _p) in CH.items():
        print(ch, name, {k: sum(1 for q in mcq + short if q["ch"] == ch and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")})
    print(len(mcq), "MCQs,", len(short), "SRQ/ERQ; dropped (formative-only SLOs):", dropped)

if __name__ == "__main__":
    build()
