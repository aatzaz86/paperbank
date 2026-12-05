"""Shared builder for Federal Board HSSC science banks whose drafts are U[unit] = dict(MCQ, SRQ, ERQ)."""
import json, random


def build(d, pre, subject, units, letter, slo_names, textbook, book, slo_prefix, cls=12):
    mcq, short = [], []
    for u, dom in d.U.items():
        for kind, key in (("obj", "MCQ"), ("obj_s", "MCQS")):
            for slo, diff, q, opts, why in dom.get(key, []):
                assert len(opts) == 4 and len(set(opts)) == 4, q
                o = opts[:]; random.Random(f"{pre}-{q}").shuffle(o)
                mcq.append(dict(id=f"F{cls}{pre}-M{len(mcq)+1:03d}", kind=kind, ch=u, sec=slo, page=0, diff=diff, status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=f"{slo_prefix}-{cls}-{slo}"))
        for kind in ("SRQ", "ERQ"):
            for slo, diff, q, ans in dom[kind]:
                short.append(dict(id=f"F{cls}{pre}-{kind[0]}{len(short)+1:03d}", kind=kind.lower(), ch=u, sec=slo, page=0, diff=diff,
                                  status="draft", q=q, ans=ans, slo=f"{slo_prefix}-{cls}-{slo}"))
    for q in mcq + short:
        assert q["sec"] in slo_names and q["sec"][0] == letter[q["ch"]], (q["id"], q["sec"])
    assert len({q["q"] for q in mcq + short}) == len(mcq + short), "duplicate question"
    bank = dict(board="federal", **{"class": cls}, subject=subject, textbook=textbook, mcq=mcq, short=short, long=[])
    json.dump(bank, open(f"src/data/banks/federal-{cls}-{subject}.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in units:
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == u})
        topics[str(u)] = [dict(sec=s, label=f"{u}.{i}", name=slo_names[s], page=0, removed=False) for i, s in enumerate(secs, 1)]
    json.dump(dict(book=book, chapters=topics), open(f"src/data/topics-federal-{cls}-{subject}.json", "w"), indent=1, ensure_ascii=False)
    for u in units:
        print(u, units[u], {k: sum(1 for q in mcq + short if q["ch"] == u and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")})
