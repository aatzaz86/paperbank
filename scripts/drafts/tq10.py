# Class 10 Tarjuma-tul-Quran (PCTB book, 2023-24 print, 15 surahs, Al-An'am to Ash-Shura). Built from tq10_book.py (read from the page images).
# No ALP part was published for this subject (PECTAA 2026-27 grade 10 ALP: full book); the pattern follows the book's model paper (p. 232-233)
# and the 2025 pairing scheme. Selected ayat for translation: Al-An'am 151-153, Al-A'raf 157-158, An-Nahl 89-90, Bani Israil 23-40,
# Al-Kahf 1-12 and 110, Al-Mu'minun 1-11, Az-Zumar 7-14 and 53, Ash-Shura 23 and 37-38.
# Arabic text: Tanzil "simple" (fawazahmed0/quran-api, ara-quransimple); Urdu: Fateh Muhammad Jalandhari (urd-fatehmuhammadja).
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tq10_book import EX, INTRO

# surah: (name, number in the Quran, ayat, book page)
SURAH = {1: ("الانعام", 6, 165, 5), 2: ("الاعراف", 7, 206, 32), 3: ("یونس", 10, 109, 61), 4: ("ہود", 11, 123, 78), 5: ("الرعد", 13, 43, 96),
         6: ("ابراہیم", 14, 52, 106), 7: ("الحجر", 15, 99, 116), 8: ("النحل", 16, 128, 125), 9: ("بنی اسرائیل", 17, 111, 143), 10: ("الکہف", 18, 110, 159),
         11: ("المؤمنون", 23, 118, 175), 12: ("الزمر", 39, 75, 187), 13: ("المؤمن", 40, 85, 200), 14: ("حٰمٓ السجدہ", 41, 54, 212), 15: ("الشوریٰ", 42, 53, 222)}
CHUNKS = {1: [(151, 151), (152, 152), (153, 153)], 2: [(157, 157), (158, 158)], 8: [(89, 89), (90, 90)],
          9: [(23, 24), (25, 26), (27, 28), (29, 30), (31, 32), (33, 33), (34, 35), (36, 37), (38, 40)],
          10: [(1, 3), (4, 5), (6, 8), (9, 10), (11, 12), (110, 110)], 11: [(1, 4), (5, 7), (8, 11)],
          12: [(7, 7), (8, 8), (9, 9), (10, 10), (11, 13), (14, 14), (53, 53)], 15: [(23, 23), (37, 37), (38, 38)]}

def M(ch, q, o, a):
    return dict(kind="mcq", ch=ch, sec=str(ch), page=SURAH[ch][3], q=q, o=o, a=a, why="")

def S(kind, ch, q, ans, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=SURAH[ch][3], q=q, ans=ans); d.update(kw); return d

MCQ = [M(c, q, o, a) for c in SURAH for q, o, a in EX[c]["mcq"]]

# Surah Al-Mu'min: answers for the book's short questions (the intro page lists the rest)
EXTRA13 = [("حوامیم میں کتنی سورتیں شامل ہیں؟", "حٰمٓ سے شروع ہونے والی سات سورتیں (سورۃ المؤمن سے سورۃ الاحقاف تک) حوامیم یا آلِ حٰمٓ کہلاتی ہیں۔"),
           ("سورۃ المؤمن کے مطابق قومِ نوح کی ہلاکت کے اسباب تحریر کریں۔", "انھوں نے اپنے رسول کو جھٹلایا، حق کو مٹانے کے لیے باطل کے ساتھ جھگڑا کیا اور رسول کو گرفتار کرنے کا ارادہ کیا، اس لیے اللہ کی پکڑ آ گئی۔"),
           ("سورۃ المؤمن کے مطابق اہلِ جہنم کو غصے میں دیکھ کر فرشتے انھیں کیا کہیں گے؟", "انھیں پکار کر کہا جائے گا کہ جب تمھیں ایمان کی طرف بلایا جاتا تھا اور تم انکار کرتے تھے تو اللہ کی بیزاری اس سے کہیں بڑھ کر تھی جتنی آج تم اپنے آپ سے بیزار ہو۔"),
           ("سورۃ المؤمن کے آغاز میں وحی کو جھٹلانے والوں کا کیا انجام بیان ہوا ہے؟", "ان کی خوش حالی سے دھوکا نہ کھایا جائے؛ ان سے پہلے نوحؑ کی قوم اور دوسرے گروہوں نے بھی جھٹلایا تو اللہ نے انھیں پکڑ لیا اور یہ لوگ دوزخ والے ہیں۔"),
           ("قرآن مجید میں سابقہ اقوام کی ہلاکت کے بیان سے ہمیں کیا سبق ملتا ہے؟", "ہم ان کے انجام سے عبرت حاصل کریں، حق کو جھٹلانے اور تکبر سے بچیں اور اللہ اور اس کے رسول ﷺ کی اطاعت کریں۔"),
           ("آلِ فرعون کے مومن نے حضرت موسیٰؑ کے بارے میں اپنی قوم سے کیا کہا؟", "کیا تم ایک شخص کو اس لیے قتل کرو گے کہ وہ کہتا ہے میرا رب اللہ ہے، حالاں کہ وہ تمھارے رب کی طرف سے واضح نشانیاں لے کر آیا ہے۔")]

def intro_text(c):
    i = INTRO[c]; nm = SURAH[c][0]
    t = f"سورۃ {nm} قرآن مجید کی سورت نمبر {i['no']} ہے جو پارہ نمبر {i['para']} میں ہے۔ یہ {'مکی' if i['makki'] else 'مدنی'} سورت ہے، اس میں {i['ruku']} رکوع اور {i['ayat']} آیات ہیں۔"
    if i.get("other"): t += f" اس کا دوسرا نام {i['other']} ہے۔"
    return t

SQ = []
for c, (nm, *_r) in SURAH.items():
    i = INTRO[c]
    SQ.append(S("sq", c, f"سورۃ {nm} کا مختصر تعارف لکھیں۔", intro_text(c)))
    SQ.append(S("sq", c, f"سورۃ {nm} کو یہ نام کیوں دیا گیا؟", i["name"]))
    SQ.append(S("sq", c, f"سورۃ {nm} کا مرکزی موضوع تحریر کریں۔", i["theme"]))
    SQ.append(S("sq", c, f"سورۃ {nm} میں کتنے رکوع اور آیات ہیں؟", f"اس میں {i['ruku']} رکوع اور {i['ayat']} آیات ہیں۔"))
    if i.get("fazilat"):
        SQ.append(S("sq", c, f"سورۃ {nm} کی فضیلت میں ایک حدیثِ مبارک کا مفہوم لکھیں۔", i["fazilat"]))
    if i.get("points"):
        SQ.append(S("sq", c, f"سورۃ {nm} کے دو اہم عملی نکات تحریر کریں۔", i["points"]))
    if i.get("nuzool"):
        SQ.append(S("sq", c, f"سورۃ {nm} کا زمانۂ نزول تحریر کریں۔", i["nuzool"]))
    for q, a in i.get("extra", []) + (EXTRA13 if c == 13 else []):
        SQ.append(S("sq", c, q, a))
    for ar, ur in i.get("duas", []) + EX[c].get("duas", []):
        SQ.append(S("sq", c, f"\"{ar}\" کا ترجمہ لکھیں۔", ur, ar=ar))
_seen = set(); SQ = [q for q in SQ if not (q["q"] in _seen or _seen.add(q["q"]))]

WORDS = [S("word", c, a, m, ar=a) for c in SURAH for a, m in EX[c]["words"]]

AYAT_TEXT = json.load(open(os.path.join(os.path.dirname(__file__), "tq10_ayat.json")))

def _ayat():
    out = []
    for c, parts in CHUNKS.items():
        s = SURAH[c][1]
        for a, b in parts:
            arabic = " ".join(f"{AYAT_TEXT[f'{s}:{n}'][0]} ﴿{n}﴾" for n in range(a, b + 1))
            urdu = " ".join(AYAT_TEXT[f"{s}:{n}"][1] for n in range(a, b + 1))
            out.append(S("ayat", c, arabic, f"{urdu} (ترجمہ: فتح محمد جالندھری)", ar=arabic, ref=f"{SURAH[c][0]}: {a}" + (f"–{b}" if b > a else "")))
    return out
AYAT = _ayat()

# Q5: one note per surah (the book's long question), answered from the intro pages
NOTES = [S("note", c, EX[c]["long"],
           f"تعارف: {intro_text(c)} مرکزی موضوع: {INTRO[c]['theme']} بنیادی مضامین: {INTRO[c]['summary']}")
         for c in SURAH]

SHORT = SQ + WORDS + AYAT + NOTES
