"""Build the Sindh boards Class XI-XII banks that follow the BIEK Karachi Model Paper 2026 from the scripts/drafts/sd_*_biek.py drafts.
One builder for all of them: python3 scripts/build_sd_biek.py [key ...]  (no key = all).
Draft lists per unit: MCQ, SHORT, REASON (give reasons, Zoology), AYAT and HADITH (Islamic Education), LONG (whole question),
LONGA / LONGB (two parts of one question, Physics XII). Every question carries Urdu (both media are printed).
Outputs src/data/banks/<key>.json, src/data/topics-<key>.json, src/data/urdu/<key>.json."""
import importlib, json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))

NOTE = "BIEK Karachi Model Paper 2026"
# key: (draft module, id prefix, class, subject, book line, long marks by unit (default), {unit: marks})
SUBJECTS = {
    "sindh-11-physics": ("sd_ph11_biek", "SP11", 11, "physics", "Sindh Textbook Board Physics XI (new book, 2025-26); topics as asked in the " + NOTE, 8, {}),
    "sindh-12-physics": ("sd_ph12_biek", "SP12", 12, "physics", "Sindh Textbook Board Physics XII; topics as asked in the " + NOTE, 8, {}),
    "sindh-11-mathematics": ("sd_m11_biek", "SM11", 11, "mathematics", "Sindh Textbook Board Mathematics XI (new book, 2025-26); chapters of the national Mathematics XI curriculum as asked in the " + NOTE, 8, {}),
    "sindh-12-mathematics": ("sd_m12_biek", "SM12", 12, "mathematics", "Sindh Textbook Board Mathematics XII; chapters as asked in the " + NOTE, 8, {}),
    "sindh-11-biology": ("sd_bio11_biek", "SB11", 11, "biology", "Sindh Textbook Board Biology XI (new book): Botany and Zoology, topics as asked in the " + NOTE, 8, {u: 9 for u in range(1, 9)}),
    "sindh-12-biology": ("sd_bio12_biek", "SB12", 12, "biology", "Sindh Textbook Board Biology XII: Botany and Zoology, topics as asked in the " + NOTE, 9, {u: 8 for u in range(1, 9)}),
    "sindh-11-computer": ("sd_cs11_biek", "SC11", 11, "computer", "Sindh Textbook Board Computer Science XI (book still examined in the " + NOTE + ")", 10, {}),
    "sindh-12-computer": ("sd_cs12_biek", "SC12", 12, "computer", "Sindh Textbook Board Computer Science XII, programming in C with MS-Access (as in the " + NOTE + ")", 10, {}),
    "sindh-11-islamiat": ("sd_isl11_biek", "SI11", 11, "islamiat", "Islamic Education XI (new book); topics as asked in the " + NOTE, 10, {}),
}


def build(key):
    mod, pre, cls, subject, book, lm_default, lm_unit = SUBJECTS[key]
    d = importlib.import_module(mod)
    U, UNITS, SECS = d.U, d.UNITS, d.SECS
    special = any(k in U[u] for u in U for k in ("REASON", "AYAT", "HADITH"))
    mcq, short, long_, ur = [], [], [], {}

    def tr(en, urd):
        assert en and urd, repr(en)
        if en in ur and ur[en] != urd:
            return
        ur[en] = urd

    def ok(u, sec, q):
        assert sec in SECS and sec.split(".")[0] == str(u), (key, u, sec, q[:60])

    for u in sorted(U):
        dom = U[u]
        for i, (sec, diff, q, qu, opts, ou, why) in enumerate(dom.get("MCQ", []), 1):
            ok(u, sec, q)
            assert len(opts) == 4 == len(ou) and len(set(opts)) == 4, q
            order = list(range(4)); random.Random(f"{pre}-{q}").shuffle(order)
            mcq.append(dict(id=f"{pre}-C{u}-M{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, o=[opts[k] for k in order], a=order.index(0), why=why, status="draft"))
            tr(q, qu); [tr(x, y) for x, y in zip(opts, ou)]
        for lst, tag, kind in (("SHORT", "S", "general" if special else None), ("REASON", "R", "reasoning"), ("AYAT", "A", "ayat"), ("HADITH", "H", "hadith")):
            for i, (sec, diff, q, qu, ans) in enumerate(dom.get(lst, []), 1):
                ok(u, sec, q)
                it = dict(id=f"{pre}-C{u}-{tag}{i:02d}", ch=u, sec=sec, page=0, diff=diff, q=q, ans=ans, status="draft")
                if kind:
                    it["kind"] = kind
                short.append(it); tr(q, qu)
        marks = lm_unit.get(u, lm_default)
        for lst, part, tag in (("LONG", "a", "L"), ("LONGA", "a", "La"), ("LONGB", "b", "Lb")):
            for i, (sec, diff, q, qu, ans) in enumerate(dom.get(lst, []), 1):
                ok(u, sec, q)
                long_.append(dict(id=f"{pre}-C{u}-{tag}{i:02d}", ch=u, sec=sec, page=0, diff=diff, part=part, marks=marks, kind="descriptive", q=q, ans=ans, status="draft"))
                tr(q, qu)

    items = mcq + short + long_
    assert len({x["q"] for x in items}) == len(items), f"{key}: duplicate question text"
    json.dump(dict(board="sindh", **{"class": cls}, subject=subject, textbook=book, mcq=mcq, short=short, long=long_),
              open(f"src/data/banks/{key}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for u in UNITS:
        used = sorted({x["sec"] for x in items if x["ch"] == u}, key=lambda s: [int(p) for p in s.split(".")])
        chapters[str(u)] = [dict(sec=s, label=s, name=SECS[s], page=0, removed=False) for s in used]
    json.dump(dict(book=book, chapters=chapters), open(f"src/data/topics-{key}.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(sorted(ur.items())), open(f"src/data/urdu/{key}.json", "w"), indent=1, ensure_ascii=False)
    print(f"{key}: {len(mcq)} MCQ, {len(short)} short, {len(long_)} long")
    return UNITS


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    for k in sys.argv[1:] or SUBJECTS:
        build(k)
