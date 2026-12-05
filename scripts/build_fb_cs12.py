"""Build the Federal Board (FBISE) Computer Science 12 (HSSC-II) bank and topics from scripts/drafts/fb_cs12.py.
Units are the FBISE Assessment Framework domains A-H (NCP 2022-23); topics are the SLOs (CS-12-A-01 ... EN-12-H-01).
Kinds: obj (MCQ, 1 mark), srq (3 marks), erq (5 marks)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_cs12 as d

UNITS = {1: "Computer Systems", 2: "Computational Thinking and Algorithms", 3: "Programming Fundamentals", 4: "Data and Analysis",
         5: "Applications of Computer Science", 6: "Impacts of Computing", 7: "Digital Literacy", 8: "Entrepreneurship in the Digital Age"}
SLO = {
    "A-01": "Usability, security and accessibility of devices and connected systems",
    "A-02": "Human-computer interaction: usability, problems, improvements and impacts",
    "A-03": "Usability vs security trade-offs; cybersecurity measures; zero trust",
    "B-01": "Evaluating computational solutions: efficiency, clarity, correctness",
    "B-02": "Data structures and algorithms: lists, stacks, queues, trees, traversals, binary search",
    "C-01": "Programming paradigms: object-oriented and functional programming in Python",
    "C-02": "Python lists, dictionaries, files and databases (keys, normalisation to 3NF, SQL)",
    "D-01": "Machine learning: features, train-test split, metrics, hyperparameters, predictive vs causal",
    "D-02": "Data storytelling, visualization and descriptive statistics",
    "D-03": "Hypothesis testing: null/alternative hypotheses, p-values, significance",
    "E-01": "IoT, cloud computing and blockchain applications for Pakistan",
    "E-02": "Neural networks, deep learning and feature extraction",
    "E-03": "Policies that protect stakeholders' interests",
    "E-04": "Data sharing vs privacy",
    "F-01": "Safe online practices: cyber attacks, 2FA, biometrics, cryptography",
    "F-02": "Security threats, identity theft and secure data transmission",
    "F-03": "Equity and equal access to information",
    "G-01": "Advanced searching, evaluating sources and communicating findings",
    "H-01": "Minimum viable product, riskiest assumption and beachhead market",
}
code = lambda s: f"EN-12-{s}" if s.startswith("H") else f"CS-12-{s}"


def build():
    mcq, short = [], []
    for u, dom in d.D.items():
        for slo, diff, q, opts, why in dom["MCQ"]:
            assert len(opts) == 4 and len(set(opts)) == 4, q
            o = opts[:]; random.Random(f"C12-{q}").shuffle(o)
            mcq.append(dict(id=f"F12C-M{len(mcq)+1:03d}", kind="obj", ch=u, sec=slo, page=0, diff=diff, status="draft",
                            q=q, o=o, a=o.index(opts[0]), why=why, slo=code(slo)))
        for kind in ("SRQ", "ERQ"):
            for slo, diff, q, ans in dom[kind]:
                short.append(dict(id=f"F12C-{kind[0]}{len(short)+1:03d}", kind=kind.lower(), ch=u, sec=slo, page=0, diff=diff,
                                  status="draft", q=q, ans=ans, slo=code(slo)))
    for q in mcq + short:
        assert q["sec"] in SLO and q["sec"][0] == "ABCDEFGH"[q["ch"] - 1], (q["id"], q["sec"])
    bank = dict(board="federal", **{"class": 12}, subject="computer",
                textbook="FBISE Assessment Framework and Model Question Paper, Computer Science HSSC-II (NCP 2022-23); National Book Foundation Computer Science 12",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-12-computer.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in UNITS:
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == u})
        topics[str(u)] = [dict(sec=s, label=f"{u}.{i}", name=f"{SLO[s]} (SLO {code(s)})", page=0, removed=False) for i, s in enumerate(secs, 1)]
    json.dump(dict(book="Computer Science 12 (FBISE HSSC-II, NCP 2022-23), topics = FBISE SLOs", chapters=topics),
              open("src/data/topics-federal-12-computer.json", "w"), indent=1)
    for u in UNITS:
        print(u, UNITS[u], {k: sum(1 for q in mcq + short if q["ch"] == u and q["kind"] == k) for k in ("obj", "srq", "erq")})

if __name__ == "__main__":
    build()
