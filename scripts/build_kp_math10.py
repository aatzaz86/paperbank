"""Build the KP (Khyber Pakhtunkhwa) boards Mathematics 10 bank, topics and Urdu text
from scripts/drafts/kp_math10_a.py (units 1-7) and kp_math10_b.py (units 8-13).
Book: KPTBB Peshawar Mathematics 10 (National Curriculum 2006, science group).
Paper: KP boards SSC pattern (75 marks, BISE Malakand ToS + model paper): 15 MCQ x1 + 9 of 12 short x4 + 3 of 4 whole long x8.
Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_math10_a as a, kp_math10_b as b

UNITS = {1: "Quadratic Equations", 2: "Theory of Quadratic Equations", 3: "Variations", 4: "Partial Fractions",
         5: "Sets and Functions", 6: "Basic Statistics", 7: "Introduction to Trigonometry",
         8: "Projection of a Side of a Triangle", 9: "Chords of a Circle", 10: "Tangent to a Circle",
         11: "Chords and Arcs", 12: "Angle in a Segment of a Circle", 13: "Practical Geometry \u2014 Circles"}
SECS = {**a.SECS, **b.SECS}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([a, b], UNITS, SECS, "kpk-10-mathematics", "KP10MA",
          "Mathematics 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar (National Curriculum 2006)",
          "Mathematics 10, KPTBB Peshawar", long_marks=8)
