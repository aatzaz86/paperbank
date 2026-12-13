"""Build the Sindh boards Biology XI (HSSC-I) bank, topics and Urdu text from scripts/drafts/sd_bio11.py.
Book: Sindh Textbook Board Biology for Class XI. Chapters follow the Sindh revised curriculum Grade XI Biology (14 chapters), verified against the
ZUEB/AKU-EB HSSC-I Biology examination syllabus 2025 (Introduction to Biology ... Transport).
Paper: ZUEB HSSC-I science pattern (85 theory marks: 17 MCQ + any 9 of 14 short x 4 + any 2 of 3 long x 16,
each long = part (a) 8 + part (b) 8), as used for Physics XI and Chemistry XI.
Outputs src/data/banks/sindh-11-biology.json, topics-sindh-11-biology.json, urdu/sindh-11-biology.json."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_bio11 as d

UNITS = {1: "Introduction to Biology", 2: "Biological Molecules", 3: "Enzymes", 4: "The Cell",
         5: "Classification and Acellular Life", 6: "Kingdom Prokaryotae (Monera)", 7: "Kingdom Protista",
         8: "Kingdom Fungi", 9: "Kingdom Plantae", 10: "Kingdom Animalia", 11: "Bioenergetics",
         12: "Nutrition", 13: "Gaseous Exchange", 14: "Transport"}

SECS = {
    "1.1": "Branches and scope of biology", "1.2": "Levels of organization", "1.3": "The biological method", "1.4": "Major themes of biology",
    "2.1": "Importance of water and carbohydrates", "2.2": "Lipids", "2.3": "Proteins", "2.4": "Nucleic acids", "2.5": "Conjugated molecules",
    "3.1": "Nature and characteristics of enzymes", "3.2": "Mechanism of enzyme action", "3.3": "Factors affecting enzyme activity", "3.4": "Enzyme inhibition",
    "4.1": "Cell theory and microscopy", "4.2": "Prokaryotic and eukaryotic cells", "4.3": "Cell organelles", "4.4": "Cell membrane and transport",
    "5.1": "Classification and five kingdoms", "5.2": "Viruses", "5.3": "Bacteriophage", "5.4": "Viral diseases",
    "6.1": "Structure of bacteria", "6.2": "Nutrition and respiration in bacteria", "6.3": "Reproduction in bacteria", "6.4": "Importance of bacteria",
    "7.1": "Characteristics of Protista", "7.2": "Algae", "7.3": "Protozoa", "7.4": "Importance of Protista",
    "8.1": "Characteristics of fungi", "8.2": "Nutrition in fungi", "8.3": "Reproduction in fungi", "8.4": "Importance of fungi",
    "9.1": "Division Bryophyta", "9.2": "Division Tracheophyta", "9.3": "Alternation of generations", "9.4": "Adaptations of plants",
    "10.1": "Grades of organization", "10.2": "Invertebrate phyla", "10.3": "Chordates", "10.4": "Importance of animals",
    "11.1": "ATP and energy", "11.2": "Photosynthesis", "11.3": "Respiration",
    "12.1": "Autotrophic nutrition", "12.2": "Heterotrophic nutrition", "12.3": "Human digestive system", "12.4": "Nutritional disorders",
    "13.1": "Gaseous exchange in plants", "13.2": "Gaseous exchange in humans", "13.3": "Respiratory disorders",
    "14.1": "Transport in plants", "14.2": "Transpiration", "14.3": "Human heart and circulation", "14.4": "Blood and its functions",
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
            order = list(range(4)); random.Random(f"SB11-{q}").shuffle(order)
            o = [opts[k] for k in order]
            mcq.append(dict(id=f"SB11-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=o, a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("SHORT", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            short.append(dict(id=f"SB11-C{u}-S{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGA", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SB11-C{u}-La{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="a", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)
        for i, (sec, diff, q, qu, ans) in enumerate(dom.get("LONGB", []), 1):
            assert sec in SECS and sec.split(".")[0] == str(u), q
            long_.append(dict(id=f"SB11-C{u}-Lb{i:02d}", ch=u, sec=sec, page=0, diff=diff, part="b", marks=LONG_MARKS, kind="descriptive", q=q, ans=ans, status="draft")); tr(q, qu)

    assert len({x["q"] for x in mcq + short + long_}) == len(mcq + short + long_), "duplicate question text"
    key = "sindh-11-biology"
    json.dump(dict(board="sindh", **{"class": 11}, subject="biology",
                   textbook="Sindh Textbook Board, Biology for Class XI; chapters follow the standard FSc Part-1 Biology structure (Sindh revised curriculum)",
                   mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in mcq + short + long_ if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book="Biology XI, Sindh Textbook Board", chapters=chapters),
              open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print("Biology XI:", len(mcq), "MCQ,", len(short), "short,", len(long_), "long parts")
    for u in UNITS:
        a = sum(1 for x in long_ if x["ch"] == u and x["part"] == "a"); bb = sum(1 for x in long_ if x["ch"] == u and x["part"] == "b")
        print(f"  C{u} {UNITS[u]}: {sum(1 for x in mcq if x['ch']==u)} mcq, {sum(1 for x in short if x['ch']==u)} short, {a}a+{bb}b long")


if __name__ == "__main__":
    build()
