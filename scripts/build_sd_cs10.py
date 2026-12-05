"""Build the Sindh boards Computer Science 10 bank, topics and Urdu text (STBB Computer Science 10, 2021: seven units)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_cs10 as a

UNITS = {1: "Problem Solving and Algorithm Designing", 2: "Basics of Programming in C++", 3: "Input/Output Handling in C++", 4: "Control Structure",
         5: "Functions", 6: "Digital Logic and Design", 7: "Introduction to Scratch"}
SECS = {"1.1": "Problem solving and algorithms", "1.2": "Flowcharts", "1.3": "Testing and debugging",
        "2.1": "Programming languages and translators", "2.2": "Structure of a C++ program", "2.3": "Variables and constants", "2.4": "Data types", "2.5": "Operators",
        "3.1": "cout and cin", "3.2": "Escape sequences", "3.3": "Manipulators",
        "4.1": "Selection: if, if-else, switch", "4.2": "Loops: for, while, do-while", "4.3": "break and continue",
        "5.1": "Functions and their advantages", "5.2": "Prototype, definition and call", "5.3": "Parameters and scope",
        "6.1": "Binary number system", "6.2": "Logic gates", "6.3": "Boolean algebra",
        "7.1": "Scratch and sprites", "7.2": "Scratch interface", "7.3": "Blocks and scripts"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-10-computer", "SCS10", "Sindh Textbook Board Computer Science for Grade 10 (2021, C++)", "Computer Science 10, Sindh Textbook Board")
