"""Build the Sindh boards Urdu 9 bank and topics from scripts/drafts/sd_urdu9.py (task engine, prints in Urdu).
Book: Sindh Textbook Board Urdu IX (prose 1-15, nazm 16-23, ghazal 24-30); unit 0 = قواعد و انشا."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import why_for
import sd_urdu9 as u

KEY, PRE, CLS = "sindh-9-urdu", "SU9", 9


def build(KEY=KEY, PRE=PRE, CLS=CLS):
    mcq, short = [], []
    def M(kind, ch, q, opts):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=why_for(kind, opts[0])))
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for ch, q, o in u.MCQ_N: M("mcq_n", ch, q, o)
    for ch, q, o in u.MCQ_P: M("mcq_p", ch, q, o)
    for kind, q, o in u.MCQ_G: M(kind, 0, q, o)
    for ch, poet, sher in u.SHER: S("sher_g", ch, sher, f"تشریح: شعر کا مفہوم اور شاعر ({poet}) کا نام لکھیں؛ جوابات مختلف ہو سکتے ہیں۔", title=u.UNITS[ch], poet=poet)
    for ch, q, a in u.SQ: S("sq", ch, q, a)
    for ch in u.KHULASA: S("khulasa", ch, f"سبق \"{u.UNITS[ch]}\" کا خلاصہ تحریر کیجیے۔", "خلاصہ: جوابات مختلف ہو سکتے ہیں۔", title=u.UNITS[ch])
    for ch in u.MARKAZI: S("markazi", ch, f"نظم \"{u.UNITS[ch]}\" کا مرکزی خیال تحریر کیجیے۔", "مرکزی خیال: جوابات مختلف ہو سکتے ہیں۔", title=u.UNITS[ch])
    for q, a in u.DURUSTI: S("durusti", 0, q, a)
    for q, a in u.MISAL: S("misal", 0, q, a)
    note = "جوابات مختلف ہو سکتے ہیں؛ ترتیب، مواد اور زبان دیکھیں۔"
    for t in u.MAZMOON: S("mazmoon", 0, t, note)
    for t in u.KHAT: S("khat", 0, t, note)
    for t in u.DARKHWAST: S("darkhwast", 0, t, note)
    for t in u.KAHANI: S("kahani", 0, f"کہانی لکھیے: {t}", note)
    for t in u.MUKALMA: S("mukalma", 0, t, note)
    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate"
    json.dump(dict(board="sindh", **{"class": CLS}, subject="urdu", textbook="Sindh Textbook Board Urdu IX-X (one book for Classes IX and X)", mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    names = {"mcq_n": "نثر: معروضی", "mcq_p": "نظم: معروضی", "synonym": "مترادف", "antonym": "متضاد", "gender": "تذکیر و تانیث", "number": "واحد جمع",
             "idiom": "محاورات", "sher_g": "اشعار کی تشریح", "sq": "مختصر سوالات", "khulasa": "خلاصہ", "markazi": "مرکزی خیال", "durusti": "جملوں کی درستی",
             "misal": "ضرب الامثال", "mazmoon": "مضمون", "khat": "خط", "darkhwast": "درخواست", "kahani": "کہانی", "mukalma": "مکالمہ"}
    chapters = {}
    for ch in range(0, 31):
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=list(names).index)
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="اردو نہم و دہم، سندھ ٹیکسٹ بک بورڈ", chapters=chapters), open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))
    print(len(mcq), "MCQs", Counter(q["kind"] for q in mcq), Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
    build("sindh-10-urdu", "SU10", 10)  # Class X uses the same IX-X book
