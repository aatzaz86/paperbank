"""Generate src/data/patterns-punjab-middle.json: PCTB middle-school (Grade 6-8) term-paper patterns.
These are not board patterns (there is no board exam for 6-8); they are a standard school term pattern
(60 marks: 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 whole long questions x 6), the same clean shape
used for the Sindh 60-mark science papers. Chapters follow the current PCTB (SNC) textbooks."""
import json, os


def chapter_paper(subject, label, cls, units, total, mcq, short, short_given, short_attempt, short_mark,
                  long_groups, long_attempt, long_mark, source, time=(15, 105)):
    assert sum(mcq.values()) + short_attempt * short_mark + long_attempt * long_mark == total
    assert sum(short.values()) == short_given
    secs = [{"id": "Q1", "part": "objective", "type": "mcq", "marks_each": 1, "given": sum(mcq.values()), "attempt": sum(mcq.values()),
             "from_chapters": {str(k): v for k, v in mcq.items() if v}},
            {"id": "Q2", "part": "subjective", "type": "short", "marks_each": short_mark, "given": short_given, "attempt": short_attempt,
             "from_chapters": {str(k): v for k, v in short.items() if v}}]
    for i, chs in enumerate(long_groups, 3):
        secs.append({"id": f"Q{i}", "part": "subjective", "type": "long", "group": "long",
                     "parts": [{"label": "a", "chapters": chs, "marks": long_mark}], "marks_each": long_mark, "rule": "one whole question"})
    return {"subject": subject, "label": label, "class": cls, "total": total, "time": {"objective_min": time[0], "subjective_min": time[1]},
            "source": source, "chapters": [{"no": n, "name": t, "excluded": False} for n, t in units], "sections": secs,
            "choice_groups": {"long": {"attempt": long_attempt, "of": [s["id"] for s in secs if s["type"] == "long"]}}}


def _spread(nums, total):
    """Give `total` questions to the chapters in `nums` as evenly as possible (round-robin)."""
    d = {k: total // len(nums) for k in nums}
    for k in nums[: total % len(nums)]:
        d[k] += 1
    return d


def term60(subject, label, cls, units, source):
    """Standard 60-mark middle term paper: 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 whole long questions x 6.
    MCQs and short questions are spread as evenly as possible over the chapters; long questions are grouped so that
    about 6 groups are offered (attempt any 4). Works for any number of chapters (6-16)."""
    nums = [u[0] for u in units]
    n = len(nums)
    mcq = _spread(nums, 12)
    short = _spread(nums, 12)
    ng = min(6, n)                                   # number of long groups offered
    groups = [nums[i::ng] for i in range(ng)]        # deal chapters round-robin into ng groups
    attempt = min(4, ng)
    return chapter_paper(subject, label, cls, units, 60, mcq, short, 12, 8, 3, groups, attempt, 6, source)


SCI6_UNITS = [(1, "Cellular Organization"), (2, "Reproduction in Plants"), (3, "Balanced Diet"), (4, "Human Digestive System"),
              (5, "Matter as Particles"), (6, "Elements and Compounds"), (7, "Mixtures"), (8, "Energy"),
              (9, "Electricity"), (10, "Magnetism"), (11, "Technology in Everyday Life"), (12, "Solar System")]


def sci6():
    return term60("science", "General Science", 6, SCI6_UNITS,
                  "PCTB (SNC) General Science Grade 6: standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


M6_UNITS = [(1, "Sets"), (2, "Whole Numbers"), (3, "Factors and Multiples"), (4, "Integers"), (5, "Simplifications"),
            (6, "Ratio and Proportion"), (7, "Financial Arithmetic"), (8, "Introduction to Algebra"),
            (9, "Linear Equations"), (10, "Geometry"), (11, "Perimeter and Area"), (12, "Three Dimensional Solids"),
            (13, "Information Handling")]


def math6():
    return term60("mathematics", "Mathematics", 6, M6_UNITS,
                  "PCTB Mathematics Grade 6: standard school term paper (60 marks = 12 MCQ + any 8 of 12 short x 3 + any 4 of 6 long x 6). No board exam at this level.")


PATTERNS = [sci6(), math6()]

if __name__ == "__main__":
    out = {"board": "punjab", "exam": "school term (6-8)", "generated": "scripts/build_patterns_middle.py", "patterns": PATTERNS}
    path = os.path.join(os.path.dirname(__file__), "..", "src", "data", "patterns-punjab-middle.json")
    json.dump(out, open(path, "w"), indent=1, ensure_ascii=False)
    print("ok", os.path.abspath(path), "-", len(PATTERNS), "patterns")
