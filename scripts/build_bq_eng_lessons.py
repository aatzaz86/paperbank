# -*- coding: utf-8 -*-
"""Shared builder for Balochistan (BBISE Quetta) English 9 and 11 after the Dec 2026 rebuild to BBISE's official
model papers (SSC-I and HSSC-I). Units: 1 Prose lessons, 2 Poems, 3 Grammar, 4 Writing (and translation, class 9).
The new BTBB books are not online, so lesson questions cover only lessons named in the model papers whose texts
are well known (see each draft's notes); grammar, writing, passages and translations are original."""
import json, random, re
from collections import Counter

TOPIC = {"pos": "Parts of speech", "prep": "Prepositions", "article": "Articles", "tense": "Tenses",
         "voice": "Voice and narration", "agree": "Subject-verb agreement", "conj": "Conjunctions and transitional devices",
         "vocab": "Vocabulary: synonyms, antonyms, spelling, idioms"}
NOTE = "Answers will vary; check format, content, organisation and language."


def lesson_secs(e):
    """One topic per lesson, in the order the lessons first appear in the drafts."""
    order = []
    for row in e.LMCQ + e.LSQ:
        if (row[0], row[1]) not in order:
            order.append((row[0], row[1]))
    return {t: (u, f"{u}.L{i + 1}") for i, (u, t) in enumerate(order)}


def build(e, cls, pre, extra_short, writing_secs, grammar_extra_secs, textbook):
    mcq, short = [], []
    def S(kind, ch, sec, q, ans, **x):
        short.append(dict(id=f"{pre}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft", q=q, ans=ans, **x))
    def M(kind, ch, sec, q, opts, why, seed):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{seed}-{q}").shuffle(o)
        mcq.append(dict(id=f"{pre}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=why))
    ls = lesson_secs(e)
    for topic, q, opts, why in e.MCQ:
        assert topic in TOPIC, q
        M("fmcq", 3, "fmcq-" + topic, q, opts, why, f"BQE{cls}")
    for u, t, q, opts, why in e.LMCQ:
        M("lmcq", u, ls[t][1], f"({t}) {q}" if t != "General" else q, opts, why, f"BQE{cls}L")
    for u, t, q, ans in e.LSQ:
        S("lsq", u, ls[t][1], f"({t}) {q}" if t != "General" else q, ans)
    for q, ans in e.GSQ:
        S("gsq", 3, "gsq", q, ans)
    extra_short(S, ls)
    assert len({x["q"] + "|".join(x.get("o", [])) for x in mcq + short}) == len(mcq + short), "duplicate question"
    bank = dict(board="balochistan", **{"class": cls}, subject="english", textbook=textbook, mcq=mcq, short=short, long=[])
    json.dump(bank, open(f"src/data/banks/balochistan-{cls}-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {"1": [], "2": [], "3": [], "4": []}
    for t, (u, sec) in ls.items():
        topics[str(u)].append(dict(sec=sec, label=f"{u}.{len(topics[str(u)]) + 1}", name=t, page=0, removed=False))
    g = [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("gsq", "Grammar and literary terms: short questions")] + grammar_extra_secs
    for sec, name in g:
        topics["3"].append(dict(sec=sec, label=f"3.{len(topics['3']) + 1}", name=name, page=0, removed=False))
    for sec, name in writing_secs:
        topics["4"].append(dict(sec=sec, label=f"4.{len(topics['4']) + 1}", name=name, page=0, removed=False))
    used = {x["sec"] for x in mcq + short}
    for u in topics:
        topics[u] = [t for t in topics[u] if t["sec"] in used]
    json.dump(dict(book=f"English Grade {cls}, Balochistan Textbook Board (new book not online; built from BBISE's model paper)", chapters=topics),
              open(f"src/data/topics-balochistan-{cls}-english.json", "w"), indent=1, ensure_ascii=False)
    print(len(mcq), "MCQs", Counter(q["kind"] for q in mcq), Counter(q["kind"] for q in short))
