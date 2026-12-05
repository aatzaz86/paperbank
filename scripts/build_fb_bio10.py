"""Build the Federal Board (FBISE) Biology 10 (SSC-II) bank and topics from scripts/drafts/fb_bio10.py.
Units are the 11 chapters of the FBISE model paper ToS (AF 2025, NCP 2022-23).
Kinds: obj (MCQ, 1 mark), srq (3 marks), erq (5 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_bio10 as d
from fb12_build import build

UNITS = {1: "Coordination", 2: "Reproduction", 3: "Inheritance", 4: "Diseases", 5: "Immunity", 6: "Biotechnology",
         7: "Biostatistics and Data Analysis", 8: "Digestive System", 9: "Circulatory System", 10: "Respiratory System", 11: "Urinary System"}
LETTER = {1: "G", 2: "H", 3: "I", 4: "J", 5: "K", 6: "R", 7: "R", 8: "G", 9: "G", 10: "G", 11: "G"}
SLO = {"G-01": "Nervous system: neurons, brain, reflex arc", "G-02": "Endocrine glands and hormones", "G-03": "Sense organs: eye and ear",
       "G-04": "Human digestive system", "G-05": "Heart, blood vessels and blood", "G-06": "Human respiratory system",
       "G-07": "Kidney, nephron and urine formation", "H-01": "Sexual reproduction in humans and animals", "H-02": "Asexual reproduction",
       "I-01": "Mendel's laws: monohybrid and dihybrid crosses", "I-02": "Codominance and incomplete dominance",
       "J-01": "Infectious diseases and antibiotic resistance", "J-02": "Diabetes and non-communicable diseases",
       "K-01": "Immunity, white blood cells and vaccines", "R-01": "Biotechnology and genetic engineering",
       "R-02": "Bioremediation", "R-03": "Biostatistics and data analysis"}

if __name__ == "__main__":
    build(d, "B", "biology", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Biology SSC-II (NCP 2022-23, 2025)",
          "Biology 10 (FBISE SSC-II, NCP 2022-23), units = model paper chapters", "B", cls=10)
