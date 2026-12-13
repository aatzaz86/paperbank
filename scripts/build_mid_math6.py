"""Build PCTB Mathematics Grade 6 (punjab-6-mathematics) bank, topics and Urdu text from scripts/drafts/mid_math6.py.
Standard school term paper (60 marks). Prints in English and Urdu medium. Book: PCTB Mathematics 6."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import mid_math6 as a

UNITS = {1: "Sets", 2: "Whole Numbers", 3: "Factors and Multiples", 4: "Integers", 5: "Simplifications",
         6: "Ratio and Proportion", 7: "Financial Arithmetic", 8: "Introduction to Algebra", 9: "Linear Equations",
         10: "Geometry", 11: "Perimeter and Area", 12: "Three Dimensional Solids", 13: "Information Handling"}
SECS = {
    "1.1": "Sets and notation", "1.2": "Types of sets",
    "2.1": "Whole numbers and the number line", "2.2": "Operations and properties",
    "3.1": "Factors and HCF", "3.2": "Multiples and LCM",
    "4.1": "Integers and the number line", "4.2": "Operations on integers",
    "5.1": "Order of operations (BODMAS)", "5.2": "Simplifying expressions",
    "6.1": "Ratio", "6.2": "Proportion",
    "7.1": "Percentage", "7.2": "Profit, loss and discount",
    "8.1": "Algebraic terms and expressions", "8.2": "Operations on expressions",
    "9.1": "Forming linear equations", "9.2": "Solving linear equations",
    "10.1": "Lines and angles", "10.2": "Triangles and quadrilaterals",
    "11.1": "Perimeter", "11.2": "Area",
    "12.1": "Solids and their properties", "12.2": "Nets, surface area and volume",
    "13.1": "Data and bar graphs", "13.2": "Average (mean)",
}

if __name__ == "__main__":
    build([a], UNITS, SECS, "punjab-6-mathematics", "P6M",
          "PCTB Mathematics Grade 6, Punjab Curriculum and Textbook Board",
          "Mathematics 6, Punjab Curriculum and Textbook Board", long_marks=6)
