# -*- coding: utf-8 -*-
"""Kind-aware Urdu explanation ('why') for language-paper MCQs, shared by the Sindh and Federal Urdu builds.
The correct option text itself carries the explanation for grammar items, so the why states it plainly."""


def why_for(kind, ans):
    a = (ans or "").strip()
    table = {
        "mcq_n": f"متنِ سبق کے مطابق درست جواب «{a}» ہے۔",
        "unasr": f"متنِ سبق کے مطابق درست جواب «{a}» ہے۔",
        "mcq_p": f"نظم/غزل کے مطابق درست جواب «{a}» ہے۔",
        "gender": f"تذکیر و تانیث کے اصول کے مطابق درست جواب «{a}» ہے۔",
        "number": f"واحد/جمع کے اعتبار سے درست جواب «{a}» ہے۔",
        "synonym": f"دیے گئے لفظ کا درست مترادف (ہم معنی) «{a}» ہے۔",
        "antonym": f"دیے گئے لفظ کا درست متضاد (اُلٹ) «{a}» ہے۔",
        "idiom": f"اس محاورے کا درست مفہوم «{a}» ہے۔",
        "mcq_g": f"قواعد کی رو سے درست جواب «{a}» ہے۔",
        "ugram": f"قواعد کی رو سے درست جواب «{a}» ہے۔",
        "umcq": f"درست جواب «{a}» ہے۔",
    }
    return table.get(kind, f"درست جواب «{a}» ہے۔")


def enrich_umcq(q, ans, existing, min_len=12):
    """Enrich a cryptic/short Urdu MCQ explanation using the question text and the correct answer.
    Keeps an existing explanation that is already reasonably long; otherwise derives a clear one."""
    a = (ans or "").strip()
    if existing and len(existing.strip()) >= min_len:
        return existing
    if "متضاد" in q:
        return f"دیے گئے لفظ کا درست متضاد (اُلٹ) «{a}» ہے۔"
    if "مترادف" in q or "ہم معنی" in q:
        return f"دیے گئے لفظ کا درست مترادف (ہم معنی) «{a}» ہے۔"
    if "محاورہ" in q or "کا مطلب" in q or "کا مفہوم" in q:
        return f"اس محاورے/فقرے کا درست مفہوم «{a}» ہے۔"
    if "مذکر" in q or "مؤنث" in q or "جنس" in q:
        return f"تذکیر و تانیث کے اصول کے مطابق درست جواب «{a}» ہے۔"
    if "واحد" in q or "جمع" in q:
        return f"واحد/جمع کے اعتبار سے درست جواب «{a}» ہے۔"
    if "صنعت" in q or "شعر" in q:
        return f"درست جواب «{a}» ہے۔"
    return f"درست جواب «{a}» ہے۔"


def enrich_ur(ans, existing, min_len=12):
    """Generic Urdu explanation for a content MCQ: keep a reasonably long existing why,
    otherwise state the correct answer plainly. Used for Islamiat (content) MCQs."""
    if existing and len(existing.strip()) >= min_len:
        return existing
    return f"درست جواب «{(ans or '').strip()}» ہے۔"
