"""Build the Federal Board (FBISE) Computer Science 9 bank and topics from scripts/drafts/fb_cs9_u*.py.
Book: National Book Foundation Computer Science 9 (Model Textbook, NCP 2022-23). Topics are the FBISE
Assessment Framework SLOs (CS-09-A-01 ... H-01), each listed under its book unit.
Kinds: obj (straight MCQ), obj_s (MCQ with a situation), srq (3 marks), erq (6 marks)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import importlib

UNITS = {1: "Computer Systems", 2: "Computational Thinking and Algorithms", 3: "Programming Fundamentals",
         4: "Data and Analysis", 5: "Applications of Computer Science", 6: "Impacts of Computing",
         7: "Entrepreneurship in the Digital Age"}
PAGES = {1: 7, 2: 53, 3: 76, 4: 112, 5: 131, 6: 153, 7: 176}
SLO = {  # FBISE Assessment Framework, Computer Science Grade IX (summative SLOs)
    "A-01": "Computer systems: generations, hardware, Von Neumann architecture, buses, memory, hardware and software engineering",
    "A-02": "Software: system and application software, programming languages and translators",
    "A-03": "Data communication and networks: modes, devices, topologies, OSI model, protocols, the Internet",
    "B-01": "Problem decomposition: problem-solving steps and computational thinking",
    "B-02": "Solving problems computationally: computing problems, counting, IPO charts, flowcharts, concept maps",
    "C-01": "Web development: webpage, website, web application, static and dynamic sites, front end and back end",
    "C-02": "Static websites with HTML and CSS",
    "C-03": "Dynamic websites with JavaScript: events, variables, input and output",
    "C-04": "Sequence, selection, repetition and arrays in JavaScript",
    "C-05": "Functions and debugging in JavaScript",
    "D-01": "Data science as an interdisciplinary field: key concepts and business problems",
    "D-02": "Data types, data collection, databases and data storage",
    "D-03": "Big data: the three Vs, benefits, challenges and applications",
    "E-01": "Uses of AI, machine learning, expert systems and cloud computing",
    "E-02": "Social implications and ethics of AI in decisions that affect people",
    "F-01": "Safe and responsible use of hardware, software and digital platforms; laws",
    "F-02": "Effects of computing innovations: malware, social networking, fake news, security",
    "F-03": "Personal, ethical, social, economic and cultural impacts; patents, trademarks, copyrights",
    "H-01": "Entrepreneurship, design thinking and the business plan",
}

def code(s):
    return "EN-09-H-01, H-02" if s.startswith("H") else f"CS-09-{s}"

def build():
    mcq, short = [], []
    for u in UNITS:
        m = importlib.import_module(f"fb_cs9_u{u}")
        for kind, rows in (("obj", m.MCQ), ("obj_s", m.MCQ_S)):
            for sec, page, diff, slo, q, opts, why in rows:
                assert len(opts) == 4 and len(set(opts)) == 4, q
                rng = random.Random(f"{u}-{q}")
                order = list(range(4)); rng.shuffle(order)
                o = [opts[i] for i in order]
                mcq.append(dict(id=f"F9C-M{len(mcq)+1:03d}", kind=kind, ch=u, sec=slo, page=page, diff=diff, status="draft",
                                q=q, o=o, a=o.index(opts[0]), why=why, slo=code(slo), book_sec=sec))
        for kind, rows in (("srq", m.SRQ), ("erq", m.ERQ)):
            for sec, page, diff, slo, q, ans in rows:
                short.append(dict(id=f"F9C-{kind[0].upper()}{len(short)+1:03d}", kind=kind, ch=u, sec=slo, page=page, diff=diff,
                                  status="draft", q=q, ans=ans, slo=code(slo), book_sec=sec))
    for q in mcq + short:
        assert q["sec"] in SLO and q["sec"][0] == "ABCDEFH"[q["ch"] - 1], (q["id"], q["sec"])
    bank = dict(board="federal", **{"class": 9}, subject="computer",
                textbook="National Book Foundation Computer Science 9 (Model Textbook, NCP 2022-23); FBISE Assessment Framework SSC-I",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-computer.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in UNITS:
        secs = sorted({q["sec"] for q in mcq + short if q["ch"] == u})
        topics[str(u)] = [dict(sec=s, label=f"{u}.{i}", name=f"{SLO[s]} (SLO {code(s)})", page=PAGES[u], removed=False)
                          for i, s in enumerate(secs, 1)]
    json.dump(dict(book="Computer Science 9 (National Book Foundation, NCP 2022-23), topics = FBISE SLOs", chapters=topics),
              open("src/data/topics-federal-9-computer.json", "w"), indent=1)
    for u in UNITS:
        c = {k: sum(1 for q in mcq + short if q["ch"] == u and q["kind"] == k) for k in ("obj", "obj_s", "srq", "erq")}
        print(u, UNITS[u], c)
    print(len(mcq), "MCQs,", len(short), "SRQ/ERQ")

if __name__ == "__main__":
    build()
