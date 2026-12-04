# Sub-topics (the "topics" of Make your own paper) for the language/Urdu-medium task subjects of class 9:
# English, Urdu, Islamiat, Tarjuma-tul-Quran. Each item gets a `sec`; each chapter gets its list of topics,
# with the parts the ALP 2026-27 leaves out marked removed (shown "Not in 2027").

# ---------------- English
EN_UNIT = [("v", "Vocabulary: spellings, meanings, words", {"spelling", "meaning", "word", "opposite"}),
           ("c", "Content MCQs", {"cmcq"}),
           ("g", "Grammar (textbook exercises)", {"grammar", "verb", "prep", "correct"}),
           ("q", "Comprehension questions", {"qa", "play"}),
           ("p", "Paragraphs (translation / simple English)", {"para"}),
           ("pu", "Punctuation", {"punct"}),
           ("po", "Poem: summary and stanzas", {"poem", "stanza", "rtc", "crit"})]
EN_GRAMMAR = [("verb", "Verb forms"), ("grammar", "Grammar (parts of speech, tenses, usage)"), ("voice", "Active and passive voice"),
              ("urdu", "Translation into English"), ("letter", "Letters"), ("application", "Applications"), ("story", "Stories"), ("dialogue", "Dialogues"),
              ("essay10", "Ten sentences on a topic"), ("passage", "Comprehension passages"),
              ("narration", "Direct and indirect narration"), ("pair", "Pairs of words"), ("essay", "Essays"), ("paragraph", "Paragraphs on topics"),
              ("urdu_para", "Urdu paragraph into English"), ("idiom_e", "Idioms"), ("phrasal", "Phrasal verbs")]

# ---------------- Urdu
UR_PROSE, UR_POEM, UR_GHAZAL = (3, 4, 5, 6, 7, 8, 9, 10, 11, 15), (1, 2, 12, 13, 14), (16, 17, 18, 19)
UR_GRAMMAR = [("gender", "مذکر مؤنث"), ("number", "واحد جمع"), ("synonym", "مترادف الفاظ"), ("antonym", "متضاد الفاظ"), ("idiom", "محاورات"),
              ("app", "درخواست نویسی"), ("khat", "خط نویسی"), ("kahani", "کہانی نویسی"), ("mukalma", "مکالمہ نویسی"),
              ("durusti", "جملوں کی درستی"), ("misal", "ضرب الامثال")]

# class 10: lessons 3-12 and 16 are prose, 1, 2, 13-15 poems, 17-20 ghazals
UR10_PROSE, UR10_POEM = (3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16), (1, 2, 13, 14, 15)
UR10_GRAMMAR = [("zu_mani", "ذو معنی، مماثل و متشابہ الفاظ"), ("talaffuz", "تلفظ / اعراب"), ("tashbih", "تشبیہ و استعارہ"),
                ("sarf", "صرف و نحو: اسم، فعل، حرف اور ان کی اقسام"), ("mazmoon", "مضمون نویسی"), ("tafheem", "تفہیمِ عبارت")]

# class 11: lessons 3-12 prose, 1, 2, 13-17 poems, 18-22 ghazals
UR11_PROSE, UR11_POEM = (3, 4, 5, 6, 7, 8, 9, 10, 11, 12), (1, 2, 13, 14, 15, 16, 17)
UR11_GRAMMAR = [("gender", "تذکیر و تانیث کی اغلاط"), ("idiom", "محاورات"), ("bayan", "علمِ بیان و علمِ بدیع"), ("istilah", "شعری اصطلاحات"),
                ("mukalma", "مکالمہ نویسی"), ("roodad", "روداد نویسی"), ("roznamcha", "روزنامچہ"), ("darkhwast", "درخواست نویسی"),
                ("raseed", "رسید نویسی"), ("talkhees", "تلخیص نگاری")]

# class 12: lessons 3-12 prose, 1, 2, 13-17 poems, 18-22 ghazals
UR12_PROSE, UR12_POEM = (3, 4, 5, 6, 7, 8, 9, 10, 11, 12), (1, 2, 13, 14, 15, 16, 17)
UR12_GRAMMAR = [("mutabqat", "مطابقت"), ("harf", "حروف کا درست استعمال"), ("ramooz", "رموزِ اوقاف"), ("imdadi", "امدادی افعال"),
                ("mazmoon", "مضمون نویسی"), ("khat", "مکتوب نگاری"), ("aapbeeti", "آپ بیتی")]

def ur_topics(ch, cls=9):
    prose, grammar = {10: (UR10_PROSE, UR10_GRAMMAR), 11: (UR11_PROSE, UR11_GRAMMAR), 12: (UR12_PROSE, UR12_GRAMMAR)}.get(cls, (UR_PROSE, UR_GRAMMAR))
    poem = {10: UR10_POEM, 11: UR11_POEM, 12: UR12_POEM}.get(cls, UR_POEM)
    if ch == 0:
        return [(k, n, False) for k, n in grammar]
    if ch in prose:
        return [("m", "معروضی سوالات", False), ("t", "اقتباس کی تشریح", False), ("s", "مختصر سوالات", False), ("k", "سبق کا خلاصہ", False), ("a", "مصنف کا تعارف", True)]
    if ch in poem:
        return [("m", "معروضی سوالات", False), ("t", "اشعار کی تشریح", False), ("s", "مختصر سوالات", False), ("k", "نظم کا خلاصہ / مرکزی خیال", False), ("a", "شاعر کا تعارف", True)]
    return [("m", "معروضی سوالات", False), ("t", "اشعار کی تشریح", False), ("s", "مختصر سوالات", False), ("a", "شاعر کا تعارف", True)]

def ur_sec(q):
    k = q["kind"]
    if q["ch"] == 0: return k
    return {"sher": "t", "sher_g": "t", "para": "t", "sq": "s", "khulasa": "k", "markazi": "k", "khulasa_nazm": "k"}.get(k, "m")

# ---------------- Islamiat: the book's lessons (book pages), removed lessons marked
IS_LESSONS = {
 1: [("q", "قرآن مجید: تعارف، جمع و تدوین", 1, 3, False), ("d", "حدیث: مفہوم، جمع و تدوین", 4, 7, False), ("h", "منتخب احادیث", 8, 10, False),
     ("hr", "احادیث نمبر 3، 6، 7، 12، 14", 0, -1, True), ("n", "اسمائے حسنیٰ", 10, 11, False)],
 2: [("1", "توحید", 12, 15, False), ("2", "رسالت و ختمِ نبوت", 16, 18, False), ("3", "ملائکہ", 19, 20, False), ("4", "کتبِ سماویہ", 21, 24, False),
     ("5", "آخرت", 25, 28, False), ("6", "نماز", 29, 31, False), ("7", "روزہ", 32, 34, False), ("8", "زکوٰۃ و عشر", 35, 37, False), ("9", "حج و قربانی", 38, 40, False)],
 3: [("1", "فتحِ مکہ", 41, 43, False), ("2", "غزوۂ حنین", 44, 46, False), ("3", "عام الوفود", 47, 49, False), ("4", "غزوۂ تبوک", 50, 53, False),
     ("5", "حجۃ الوداع", 54, 56, False), ("6", "وصالِ نبوی ﷺ", 57, 59, False), ("7", "خدمتِ خلق، شجاعت اور حسنِ معاملات", 60, 63, False),
     ("8", "ذوقِ عبادت اور میانہ روی", 64, 66, False), ("9", "سخاوت", 67, 69, False), ("10", "صلہ رحمی", 70, 72, False),
     ("11", "خواتین کے ساتھ حسنِ سلوک", 73, 75, False), ("12", "اندازِ تربیت", 76, 78, False)],
 4: [("1", "شکر و قناعت", 79, 79, False), ("2", "امانت و دیانت", 80, 81, False), ("3", "اخلاص و تقویٰ", 0, -1, True), ("4", "پردہ پوشی", 0, -1, True),
     ("5", "تکبر", 85, 85, False), ("6", "حسد", 86, 86, False), ("7", "جھوٹ", 0, -1, True), ("8", "غیبت اور بہتان", 0, -1, True), ("9", "جادو، فال اور توہم پرستی", 0, -1, True)],
 5: [("1", "گواہی (شہادت)", 94, 99, False), ("2", "قسم کے احکام و مسائل", 0, -1, True), ("3", "ہمسایوں کے حقوق", 100, 102, False),
     ("4", "سود کی حرمت", 103, 105, False), ("5", "اسلامی ریاست", 0, -1, True), ("6", "جہاد", 106, 111, False)],
 6: [("1", "اہلِ بیتِ اطہار: امام زین العابدینؒ، امام زید بن علیؒ", 112, 118, False), ("2", "صحابہ کرامؓ: ابوموسیٰ اشعریؓ، عمرو بن العاصؓ، انس بن مالکؓ", 119, 134, False),
     ("2r", "حضرت عمرو بن اُمیہؓ، حضرت عبداللہ بن عمرو بن العاصؓ، حضرت جابر بن عبداللہؓ", 0, -1, True),
     ("3", "صحابیاتؓ: اُمِّ ایمنؓ، اُمِّ عمارہؓ، اسماء بنت ابی بکرؓ", 135, 140, False), ("3r", "حضرت شفاؓ، حضرت اُمِّ سلیمؓ، حضرت اُمِّ عطیہؓ", 0, -1, True),
     ("4", "صوفیائے کرام: نظام الدین اولیاؒ، شاہ عبداللطیفؒ، لعل شہباز قلندرؒ", 141, 146, False), ("4r", "امام قشیریؒ، شیخ فرید الدین عطارؒ، مولانا جامیؒ", 0, -1, True),
     ("5", "علما و مفکرین: ابن خلدونؒ، ابن عربیؒ، شاہ عبدالعزیزؒ", 147, 151, False), ("5r", "امام شاطبیؒ، امام سیوطیؒ، ابن رشدؒ", 0, -1, True)],
 7: [("1", "اسلامی تعلیمات اور عصرِ حاضر کے تقاضے", 152, 170, True)],
}

def is_sec(q):
    ch, k, p = q["ch"], q["kind"], q.get("page", 0)
    if ch == 1:
        if k == "hadith": return "h"
        if k == "husna": return "n"
        if k == "mcq" and q["q"].startswith("اَل"): return "n"
    if ch == 4:
        t = q["q"] + q.get("ans", "")
        for kw, s in (("شکر", "1"), ("قناعت", "1"), ("امانت", "2"), ("دیانت", "2"), ("حسد", "6"), ("رشک", "6"), ("قابیل", "6"), ("یہود", "6"), ("معوذتین", "6"),
                      ("تکبر", "5"), ("ابلیس", "5"), ("مستکبر", "5")):
            if kw in t: return s
    for s, _n, a, b, removed in IS_LESSONS[ch]:
        if not removed and a <= p <= b: return s
    return next(s for s, *_r, removed in IS_LESSONS[ch] if not removed)

# ---------------- Tarjuma-tul-Quran
TQ_SELECTED = {1: "30–36", 2: "25–37", 3: "30–35", 4: "65–69", 5: "63–77", 18: "13–15"}  # class 9
TQ11_SELECTED = {1: "1–7، 255، 275، 284–286", 2: "26–27، 102–104، 123–125، 134، 190–194", 3: "1–4، 15، 45–48", 4: "24، 38–41، 60، 71–72، 100، 119، 128–129"}
TQ12_SELECTED = {1: "1–2، 9–10، 29–32، 58–59", 2: "8–10، 38–40، 48–49، 83–86", 3: "1–3، 28–31، 55–56", 4: "35–36، 40–48، 56–59، 70–71", 6: "18، 29", 7: "1–5، 10–13", 10: "18–24"}
TQ10_SELECTED = {1: "151–153", 2: "157–158", 8: "89–90", 9: "23–40", 10: "1–12، 110", 11: "1–11", 12: "7–14، 53", 15: "23، 37–38"}

def tq_topics(ch, selected=TQ_SELECTED):
    t = [("t", "تعارف، مرکزی مضامین اور خلاصہ", False)]
    if ch in selected:
        t += [("a", f"منتخب آیات ({selected[ch]}) کا بامحاورہ ترجمہ", False), ("w", "ذخیرۂ الفاظ", False)]
    return t

def tq_sec(q):
    return {"ayat": "a", "phrase": "a", "word": "w"}.get(q["kind"], "t")

def topics_json(subject, names, pages, items, removed_chapters=(), tq_selected=TQ_SELECTED, en_poems=(3, 7), cls=9):
    have = {(q["ch"], q["sec"]) for q in items}
    out = {}
    for c, nm in names.items():
        if subject == "english":
            rows = [(k, n, False) for k, n in EN_GRAMMAR] if c == 0 else [(s, n, False) for s, n, ks in EN_UNIT if not (ks & {"poem", "stanza", "rtc"}) or c in en_poems]
        elif subject == "urdu":
            rows = ur_topics(c, cls)
        elif subject == "islamiat":
            rows = [(s, n, r) for s, n, _a, _b, r in IS_LESSONS[c]]
        else:
            rows = tq_topics(c, tq_selected)
        keep = [(s, n, r) for s, n, r in rows if r or c in removed_chapters or (c, s) in have]
        out[str(c)] = [dict(sec=s, label=f"{c}.{i}" if c else f"{i}.", name=n, page=pages[c], removed=bool(r or c in removed_chapters))
                       for i, (s, n, r) in enumerate(keep, 1)]
    return out

def en_sec(q):
    if q["ch"] == 0: return q["kind"]
    return next(s for s, _n, ks in EN_UNIT if q["kind"] in ks)

SEC = {"english": en_sec, "urdu": ur_sec, "islamiat": is_sec, "tarjuma": tq_sec}
