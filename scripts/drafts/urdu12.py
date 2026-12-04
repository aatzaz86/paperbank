# Class 12 Urdu (PECTAA اُردو 12; ALP 1258 for 2027): every question of the 100-mark language paper.
# Lesson data comes from urdu12_book.py (read from the book page images). Unit 0 = پنجاب کی اُردو قواعد و انشا 11-12 (PECTAA):
# grammar MCQs (urdu12_grammar.py, from pp. 13-30), essay topics (the book's نمونے کے مضامین pp. 146-191 and the list on p. 192),
# letters (pp. 79-89 samples) and آپ بیتی topics (pp. 114-128).
from urdu12_book import L
import urdu12_grammar as G

PROSE = (3, 4, 5, 6, 8, 12)
POEM = (1, 2, 13, 14, 15, 17)
GHAZAL = (18, 19, 20, 21)
UR_NUM = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

def M(kind, ch, q, o, a, page=0):
    return dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, o=o, a=a, why="")

def S(kind, ch, q, ans, page=0, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, ans=ans); d.update(kw); return d

def rot(items, kind):
    out = []
    for i, (q, opts) in enumerate(items):
        k = i % 4
        o = opts[-k:] + opts[:-k] if k else list(opts)
        out.append(M(kind, 0, q, o, o.index(opts[0])))
    return out

def n(x):
    return str(x).translate(UR_NUM)

MCQ_L = [M("mcq_n", u, q, o, a, page=L[u]["page"]) for u in PROSE for q, o, a in L[u]["mcq"]]
MCQ = MCQ_L + rot(G.MUTABQAT, "mutabqat") + rot(G.HARF, "harf") + rot(G.RAMOOZ, "ramooz") + rot(G.IMDADI, "imdadi")

EXPL_A = "نظم کا عنوان (۱)، شاعر کا نام (۱)، تشریح (۸): جوابات مختلف ہو سکتے ہیں۔"
EXPL_B = "شاعر کا نام (۱)، ہر شعر کی تشریح (۳+۳+۳): جوابات مختلف ہو سکتے ہیں۔"

def ref_shers(u, size):
    k = L[u]["nsher"]
    first = L[u].get("first")
    name = f"غزل «{first}…»" if first else f"نظم «{L[u]['title']}»"
    out = []
    for a in range(1, k - size + 2, size if k >= 2 * size else 1):
        out.append(f"درسی کتاب (صفحہ {n(L[u]['page'])}): {name} کے اشعار {n(a)} تا {n(a + size - 1)}")
    return out

def chunks(shers, size):
    k = len(shers)
    starts = list(range(0, k - size + 1, size))
    if starts[-1] + size < k: starts.append(k - size)
    return ["\n".join(shers[s:s + size]) for s in starts]

SHERS = []
for u in POEM:
    for t in (L[u].get("shers") or ref_shers(u, 2)):
        SHERS.append(S("sher", u, t, EXPL_A, page=L[u]["page"], title=L[u]["title"]))
for u in GHAZAL:
    texts = chunks(L[u]["shers"], 3) if "shers" in L[u] else ref_shers(u, 3)
    for t in texts:
        SHERS.append(S("sher_g", u, t, EXPL_B, page=L[u]["page"], title=L[u]["title"]))

def para_ans(u):
    return f"سبق: {L[u]['title']}؛ مصنف: {L[u]['author']}۔ سیاق و سباق اور تشریح: جوابات مختلف ہو سکتے ہیں۔"
PARA = []
for u in PROSE:
    for t in L[u].get("paras", []):
        PARA.append(S("para", u, t, para_ans(u), page=L[u]["page"]))
    for pg, start in L[u].get("refparas", []):
        PARA.append(S("para", u, f"درسی کتاب (صفحہ {n(pg)}) کا وہ اقتباس جو ان الفاظ سے شروع ہوتا ہے: «{start}…»", para_ans(u), page=pg))

KHULASA = [S("khulasa", u, f"سبق \"{L[u]['title']}\" کا خلاصہ تحریر کیجیے اور مصنف کا نام لکھیے۔",
             f"مصنف: {L[u]['author']}۔ " + L[u]["khulasa"], page=L[u]["page"]) for u in PROSE]
MARKAZI = [S("markazi", u, f"نظم \"{L[u]['title']}\" کا خلاصہ / مرکزی خیال تحریر کیجیے اور شاعر کا نام لکھیے۔",
             f"شاعر: {L[u]['author']}۔ " + L[u]["khulasa"], page=L[u]["page"]) for u in POEM]

W = "جوابات مختلف ہو سکتے ہیں؛ موضوع سے مطابقت، ترتیب، زبان و بیان اور صنف کے لوازم دیکھیں۔"
MAZMOON_T = ["سیرتِ طیبہ ﷺ", "قائد اعظمؒ اور دو قومی نظریہ", "پاکستان میں آبادی کے مسائل", "زراعت و صنعت", "پاکستان کا قومی کھیل",
             "تعلیمِ نسواں", "سائنس کے کرشمے", "برداشت اور رواداری", "ٹریفک قوانین", "رزقِ حلال", "قدرتی آفات", "احساسِ تحفظ",
             "بدعنوانی (کرپشن) سے نجات", "پاکستان چین اقتصادی راہداری", "توہم پرستی اور ہمارا معاشرہ", "اُردو کی مقبولیت کے اسباب",
             "اتحادِ عالمِ اسلام", "عمل سے زندگی بنتی ہے جنت بھی جہنم بھی", "قومی تہوار", "اپنی مدد آپ", "سیلاب کی تباہ کاریاں", "تحریکِ پاکستان",
             "شہری زندگی کے مسائل", "حب الوطنی", "تندرستی ہزار نعمت ہے", "کتاب دوستی", "دہشت گردی: ایک ناسور", "ڈینگی بخار اور حفاظتی تدابیر",
             "ای کامرس: جدید اندازِ تجارت", "میرا پسندیدہ شاعر", "میری پسندیدہ کتاب", "گیا وقت پھر ہاتھ آتا نہیں", "محنت میں عظمت",
             "ہمارا ماحول اور شجر کاری", "تعمیرِ وطن میں طلبہ کا کردار", "اطاعتِ والدین", "فوگ اور سموگ سے بچاؤ", "انفارمیشن ٹیکنالوجی",
             "آدابِ مطالعہ", "سوشل میڈیا: فوائد اور نقصانات", "مسئلۂ کشمیر", "ٹیکنیکل ایجوکیشن"]
MAZMOON = [S("mazmoon", 0, t, W) for t in MAZMOON_T]

KHAT_T = ["اپنے دوست کے نام خط لکھیے جس میں اسے امتحان میں کامیابی پر مبارک باد دی گئی ہو۔",
          "چچا جان کے نام خط لکھیے جس میں تحفہ ملنے پر شکریہ ادا کیا گیا ہو۔",
          "والد صاحب کے نام خط لکھیے جس میں کسی تفریحی مقام کی سیر کا حال بیان کیا گیا ہو۔",
          "اپنے دوست کے نام خط لکھیے جس میں اس کی والدہ کی وفات پر تعزیت کی گئی ہو۔",
          "والد کے نام خط لکھیے جس میں ہاسٹل کی زندگی کے بارے میں بتایا گیا ہو۔",
          "اپنے دوست کے نام خط لکھیے جس میں امتحان میں ناکامی پر تسلی دی گئی ہو۔",
          "کسی اخبار کے مدیر کے نام خط لکھیے جس میں ٹریفک کے بڑھتے ہوئے حادثات کی طرف توجہ دلائی گئی ہو۔",
          "کسی اخبار کے مدیر کے نام خط لکھیے جس میں ہم نصابی سرگرمیوں کی اہمیت بیان کی گئی ہو۔",
          "اپنی چھوٹی بہن کے نام خط لکھیے جس میں اسے وقت کی پابندی کی نصیحت کی گئی ہو۔",
          "اپنے دوست کو اپنی بہن کی شادی میں شرکت کی دعوت دیتے ہوئے خط لکھیے۔"]
KHAT = [S("khat", 0, t, W) for t in KHAT_T]
AAP_T = ["ایک درخت", "اُردو زبان", "سو روپے کا نوٹ", "ایک کوٹ", "ایک کوڑے دان", "ایک پھول", "ایک کتاب", "ایک پرانی سائیکل", "ایک قلم",
         "ایک گھڑی", "ایک موبائل فون", "ایک بوڑھے کسان"]
AAPBEETI = [S("aapbeeti", 0, f"{t} کی آپ بیتی تحریر کیجیے۔", W) for t in AAP_T]

SHORT = SHERS + PARA + KHULASA + MARKAZI + MAZMOON + KHAT + AAPBEETI
