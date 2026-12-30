"""Recompute the Class 9 Physics exercise numericals (g = 10 m s⁻²) and check that each result appears in the typed answer.
Usage: python3 scripts/check_physics9_exercise.py      (run after scripts/export_bank.py physics)"""
import json, math, re, sys

g = 10
# exercise label -> numbers that must appear in the answer, as the answer writes them
EXPECT = {
    "1.1": [24 * 3600, 7 * 24 * 3600, 30 * 24 * 3600, 86.4, 604.8, 2.592],
    "1.3": [4.3, -2.66], "1.4": [1.5, 2.0], "1.5": [3e2 * 4e3 / 5e2 / 1e3],
    "1.9": [3.0 * 365 * 24 * 3600 * 1e8 / 1e15], "1.10": [13.6 / 10],
    "2.2": [360 / 72], "2.3": [25 / 50], "2.4": [5 + 1.5 * 5], "2.5": [5 * 10 + 0.5 * 2 * 100],
    "2.6": [-(15 ** 2) / (2 * 25)], "2.7": [math.sqrt(2 * 45 / g), g * 3],
    "2.8": [round(10800 / 700, 1)], "2.9": [0.5 * g * 25, g * 5], "2.10": [g * 3, 900 / 20, 46],
    "3.1": [5 / 10, 0.5 * 5], "3.2": [80 * g, 80 * 1.6], "3.3": [(30 - 10) / 10, 800 * 2],
    "3.4": [0.005 * 300 / 10], "3.5": [0.3 * 3.5 / 70 * 100, 0.015 * 1800],
    "3.6": [round((6.5e3 * 0.8 + 9.2e3 * 1.2) / 15.7e3, 2)],
    "3.7": [90 / 60, 0.5 * 1.5 * 64, 12 * 8, 48 + 96], "3.8": [math.sqrt(2 * g * 1.8), math.sqrt(2 * g * 0.8), 0.4 * 10],
    "3.9": [(0.2 * 20 - 0.4 * 5 - 0.2 * 6) / 0.4],
    "4.1": [round(200 * math.cos(math.radians(30)), 1), 200 * 0.5], "4.2": [1.2 * 300], "4.3": [4 * 30 / 40],
    "4.4": [30 * g * 2, 40 * g * 1.5], "4.5": [250 * 30 / 5], "4.6": [150 / 0.30],
    "4.7": [round(5 / math.sin(math.radians(60)), 1), round(5 / math.sin(math.radians(60)) * 0.5, 1)],
    "4.8": [100], "4.9": [30 * 1.6 / 40],
    "5.1": [20 * 3 * 0.5], "5.2": [60], "5.3": [100 * g * 80 / 25], "5.4": [0.5 * 20 * (40 / 20 * 5) ** 2],
    "5.5": [0.16 * g * 20], "5.6": [35 ** 2 / (2 * g)], "5.7": [math.sqrt(2 * g * 0.8)],
    "5.8": [round(50 * 20 * math.cos(math.radians(45)))], "5.9": [5 * g * 0.5 * 10, 5 * g * 5],
    "5.10": [round(10 * g * 5 / (80 * 15) * 100, 1)], "5.11": [600 * 5 / 15], "5.12": [40 * g * 10 / 8],
    "6.1": [40 / 0.020, 2000 * 0.016], "6.2": [4.5 / 0.005 / 1000], "6.3": [60 / 4], "6.4": [8e3 * 60e-6],
    "6.5": [5 * g / (0.05 * 0.10) / 1e4, 5 * g / (0.10 * 0.20) / 100], "6.6": [round(13.6e3 * 0.76 / 1000, 1)],
    "6.7": [500 / 5e-4 / 1e6, 1e6 * 20e-4], "6.8": [1030 * g * 10 / 1e5], "6.9": [4000 * 10 / 100],
    "6.11": [10 * 50], "6.12": [500 / 5e-4 / 1e6, 1e6 * 20e-4],
    "7.1": [5 / 9 * (98.6 - 32), 310], "7.2": [-40], "7.3": [5 / 9 * (5 - 32), 258],
    "7.4": [9 / 5 * 25 + 32, 298], "7.5": [67.2 / 192 * 100], "7.6": [4.5 / 20 * 100, 9 / 5 * 22.5 + 32],
}


def numbers(text):
    t = text.replace("−", "-").replace(",", "")
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", t)]


def main():
    bank = json.load(open("src/data/banks/punjab-9-physics.json", encoding="utf-8"))
    ans = {q["exn"].split(" ")[1]: q["ans"] for q in bank["long"] if q.get("exn", "").startswith("Numerical ")}
    bad = 0
    for no, want in EXPECT.items():
        if no not in ans:
            print("missing in bank:", no); bad += 1; continue
        have = numbers(ans[no])
        for w in want:
            if not any(math.isclose(abs(h), abs(w), rel_tol=2e-3, abs_tol=1e-9) for h in have):
                print(f"Numerical {no}: {w:g} not found in answer: {ans[no]}"); bad += 1
    print(f"checked {len(EXPECT)} numericals, {bad} problems")
    sys.exit(1 if bad else 0)


main()
