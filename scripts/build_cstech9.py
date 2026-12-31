"""Build the Computer Science & Entrepreneurship (TECH) 9 bank, topics and Urdu text for the 2027 exam.

Book: "Computer Science and Entrepreneurship 9 (Tech)", PECTAA web textbook 2026-27 (Revised National
Curriculum 2023), 6 units. Its units are the general Computer Science & Entrepreneurship 9 book's
units 1, 2, 3, 4, 6 and 9, word for word (same sections, exercises and even figure numbers), only
renumbered and repaginated:

    Tech unit 1 Introduction to Computational Systems  = general unit 1, same pages
    Tech unit 2 System Design and Troubleshooting      = general unit 2 (removed whole for 2027)
    Tech unit 3 Introduction to Computer Networks      = general unit 3, page - 8
    Tech unit 4 Computational Thinking                 = general unit 4, page - 8
    Tech unit 5 Data Science and Data Gathering        = general unit 6, page - 31, section 6.x -> 5.x
    Tech unit 6 Entrepreneurship in Digital Age        = general unit 9, page - 51, section 9.x -> 6.x

Checked against the Tech book itself (e.g. 3.2 p41, 3.3 p42, LARP p75, 5.1 p84, 5.4 p88, 5.5/5.6 p89,
6.3 p104, exercise long Q5 of unit 4 on p82). So the Tech bank is made from the general Punjab 9 bank
(src/data/banks/punjab-9-computer.json), which already leaves out what PECTAA removed for 2027.
PECTAA Matric-Tech ALP 1253 (14 Nov 2026) removes for Tech exactly what ALP 1255 removes from the same
units of the general book: unit 1 pp 8-16 and exercise MCQ 8, short 7/10/11, long 5-6; unit 2 whole;
unit 4 LARP pp 75-76, debugging pp 77-78 and exercise long Q5 (p 82).

Long questions are whole 7-mark questions (part "a", 7 marks), as the Tech paper asks them.

Outputs src/data/banks/punjab-9-computertech.json, topics-punjab-9-computertech.json and
urdu/punjab-9-computertech.json.
"""
import copy
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "src", "data")

# general unit -> (tech unit, page offset)
MAP = {1: (1, 0), 2: (2, -1), 3: (3, -8), 4: (4, -8), 6: (5, -31), 9: (6, -51)}
BOOK = "Computer Science and Entrepreneurship 9 (Tech), PECTAA web textbook 2026-27"


def load(*p):
    with open(os.path.join(DATA, *p), encoding="utf-8") as f:
        return json.load(f)


def save(obj, *p):
    with open(os.path.join(DATA, *p), "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def sec_of(sec, gen, tech):
    head, _, rest = sec.partition(".")
    assert int(head) == gen, sec
    return f"{tech}.{rest}"


def main():
    gen = load("banks", "punjab-9-computer.json")
    gtop = load("topics-punjab-9-computer.json")
    gur = load("urdu", "punjab-9-computer.json")

    bank = {"board": "punjab", "class": 9, "subject": "computertech", "textbook": BOOK,
            "mcq": [], "short": [], "long": []}
    used = set()
    for kind, tag in (("mcq", "M"), ("short", "S"), ("long", "L")):
        count = {}
        for q in sorted(gen[kind], key=lambda x: (MAP.get(x["ch"], (99,))[0], x["id"])):
            if q["ch"] not in MAP or q.get("ex"):
                continue  # ex: the general book's end-of-chapter exercise items carry its page numbers and board papers
            tech, off = MAP[q["ch"]]
            n = copy.deepcopy(q)
            count[tech] = count.get(tech, 0) + 1
            n["id"] = f"P9CT-C{tech}-{tag}{count[tech]:02d}"
            n["ch"] = tech
            n["sec"] = sec_of(q["sec"], q["ch"], tech)
            n["page"] = q["page"] + off
            if kind == "long":
                n["part"] = "a"
                n["marks"] = 7
            bank[kind].append(n)
            for f in ("q", "ans", "why"):
                if n.get(f):
                    used.add(n[f])
            used.update(n.get("o", []))
    save(bank, "banks", "punjab-9-computertech.json")

    chapters = {}
    for g, (tech, off) in MAP.items():
        chapters[str(tech)] = [
            {**t, "sec": sec_of(t["sec"], g, tech), "page": t["page"] + off}
            for t in gtop["chapters"][str(g)]
        ]
    save({"book": BOOK,
          "note": "Unit 2 (System Design and Troubleshooting) is removed completely for 2027. Some exercise questions in live units are also excluded.",
          "chapters": chapters}, "topics-punjab-9-computertech.json")

    ur = {k: v for k, v in gur.items() if k in used}
    missing = [s for s in used if s not in gur]
    save(ur, "urdu", "punjab-9-computertech.json")
    print({k: len(bank[k]) for k in ("mcq", "short", "long")}, "urdu", len(ur), "no urdu (ok if not needed)", len(missing))


if __name__ == "__main__":
    main()
