# Punjab Class 9 Computer Science & Entrepreneurship annual board papers, typed from the printed papers (English text).
# Only 2026 is used: the book changed completely in 2025-26, so older computer papers do not match the course.
# The 2026 papers (session 2025-2027, "New course / ALP") were set from the 2025-26 edition; ch/sec = matching unit/topic
# in the revised 2026-27 book. st = "cur" (in the 2027 syllabus), "rem" (removed by ALP 2026-27: unit 2, number systems
# and data representation, CSS/JavaScript, intellectual property rights), "old" (not in the revised book).
# Layout: Q1 10 MCQs; Q2-Q4 any 4 of 6 short (2 marks); Q5-Q7 one 8-mark question each, attempt any 2. Total 10 + 24 + 16 = 50.

PAPERS = []

def paper(pid, year, group, board, items, note=""):
    PAPERS.append(dict(id=pid, year=year, group=group, board=board, items=items, note=note))

def M(no, q, o, a, ch, sec, st, key): return dict(type="mcq", no=no, q=q, o=o, a=a, ch=ch, sec=sec, st=st, key=key)
def S(no, q, ch, sec, st, key): return dict(type="short", no=no, q=q, ch=ch, sec=sec, st=st, key=key)
def L(no, q, marks, ch, sec, st, key): return dict(type="long", no=no, q=q, marks=marks, ch=ch, sec=sec, st=st, key=key)

NUM = (1, "1.4", "rem")     # number systems, conversions, data representation (pp 8-16) removed; unit 2 is removed in full
IPR = (8, "8.4", "rem")     # intellectual property rights removed
JS = (5, "5.7", "rem")      # JavaScript removed

# ---------------- 2026 Group I (Lahore Board, paper code 5835)
paper("2026-G1", 2026, "I", "BISE Lahore", [
 M("1", "______ collects data from the environment.", ["Actuators", "Sensors", "Devices", "Networks"], 1, 7, "7.3", "cur", "iot-sensors"),
 M("2", "Which device is used to connect multiple networks and direct data packets between them?", ["Switch", "Hub", "Router", "Modem"], 2, 3, "3.3", "cur", "router-connect-networks"),
 M("3", "In a flowchart the oval symbol is used for:", ["Start or end", "Process", "Input", "Decision making"], 0, 4, "4.3", "cur", "flowchart-start-end"),
 M("4", "With respect to storage and processing, data has ______ types.", ["2", "3", "4", "5"], 0, 6, "6.4", "cur", "structured-unstructured-types"),
 M("5", "Which of the following Boolean expressions represents the OR operation?", ["A + B", "A.B", "A", "A ⊕ B"], 0, 2, "2.2", "rem", "boolean-or"),
 M("6", "______ makes it much harder for someone to hack into your account.", ["Authentication", "Factor", "2FA", "3FA"], 2, 8, "8.2", "cur", "2fa"),
 M("7", "Which of the following is a valid binary number?", ["1101102", "11011", "1101B", "A1101"], 1, *NUM, "valid-binary"),
 M("8", "A systematic approach to troubleshooting involves the following number of steps:", ["2", "3", "5", "7"], 3, 2, "2.5", "rem", "troubleshooting-steps"),
 M("9", "Which of the following tags is used to create an ordered list in HTML?", ["<link>", "<a>", "<ol>", "<ul>"], 2, 5, "5.5", "cur", "html-ordered-list"),
 M("10", "What is the primary function of a system?", ["To work independently", "To achieve a common goal", "To create new systems", "To provide entertainment"], 1, 1, "1.1", "cur", "system-function"),
 S("2.i", "Define the term sequential execution.", None, None, "old", "sequential-execution"),
 S("2.ii", "What is meant by the binary system?", *NUM, "binary-system"),
 S("2.iii", "Convert 58 (decimal) into binary.", *NUM, "decimal-to-binary"),
 S("2.iv", "Write about digital signal.", 2, "2.1", "rem", "digital-signal"),
 S("2.v", "What do you know about ADC?", 2, "2.1", "rem", "adc"),
 S("2.vi", "What is the systematic process of troubleshooting?", 2, "2.5", "rem", "troubleshooting-process"),
 S("3.i", "Give two examples of operating systems.", 1, "1.2", "cur", "os-examples"),
 S("3.ii", "Why are switches used?", 3, "3.3", "cur", "switch-use"),
 S("3.iii", "Define abstraction.", 4, "4.1", "cur", "abstraction"),
 S("3.iv", "Differentiate between flowchart and pseudocode.", 4, "4.3", "cur", "flowchart-vs-pseudocode"),
 S("3.v", "Write the names of any two back-end programming languages.", 5, "5.2", "cur", "backend-languages"),
 S("3.vi", "What are paired tags in HTML?", 5, "5.4", "cur", "html-tag-types"),
 S("4.i", "Write a note on structured data.", 6, "6.4", "cur", "structured-data"),
 S("4.ii", "What is deep learning?", 7, "7.1", "cur", "deep-learning"),
 S("4.iii", "What is robotics?", 7, "7.1", "cur", "robotics"),
 S("4.iv", "Give an example of a patent.", *IPR, "patent"),
 S("4.v", "Define software piracy.", *IPR, "software-piracy"),
 S("4.vi", "Explain cloud computing.", 9, "9.2", "cur", "cloud-computing"),
 L("5", "Write down the advantages and disadvantages of the Von Neumann architecture.", 8, 1, "1.3", "cur", "von-neumann"),
 L("6", "Define topology and explain any two of its types.", 8, 3, "3.4", "cur", "topology"),
 L("7", "Explain the digital marketing strategies.", 8, 9, "9.2", "cur", "digital-marketing"),
])

# ---------------- 2026 Group II (Lahore Board, paper code 5836)
paper("2026-G2", 2026, "II", "BISE Lahore", [
 M("1", "______ is a rapidly growing field.", ["AI", "JavaScript", "CSS", "HTML"], 0, 7, "7.1", "cur", "ai-growing"),
 M("2", "Which network topology connects all devices to a central hub?", ["Ring", "Mesh", "Bus", "Star"], 3, 3, "3.4", "cur", "star-topology"),
 M("3", "Which symbol is used for the start or end of a process in a flowchart?", ["Rectangle", "Oval", "Arrow", "Diamond"], 1, 4, "4.3", "cur", "flowchart-start-end"),
 M("4", "Which of the following is an example of qualitative data?", ["Temperature reading", "Number of students in a class", "Test scores out of 100", "Favourite ice cream flavours"], 3, 6, "6.2", "cur", "qualitative-example"),
 M("5", "What is the dual of the Boolean expression A + 1 = 1?", ["A + 0 = A", "A.1 = A", "A + A' = 1", "A.0 = 0"], 3, 2, "2.2", "rem", "boolean-dual"),
 M("6", "Which of these is an example of a cloud service?", ["Facebook", "Google Drive", "WhatsApp", "YouTube"], 1, 8, "8.3", "cur", "cloud-service"),
 M("7", "Which of the following is a valid binary number?", ["101102", "110.113", "11011", "1101A"], 2, *NUM, "valid-binary"),
 M("8", "After implementing a solution, what is the next step in the troubleshooting process?", ["Verify full system functionality", "Document findings, actions and outcomes", "Test the theory to determine the cause", "Establish a plan of action to resolve the problem"], 0, 2, "2.5", "rem", "troubleshooting-steps"),
 M("9", "Which tag is used to display a horizontal line in HTML?", ["<br>", "<line>", "<hr>", "<hline>"], 2, 5, "5.5", "cur", "html-hr"),
 M("10", "What is one of the fundamental concepts of any system?", ["Its size", "Its objective", "Its age", "Its price"], 1, 1, "1.1", "cur", "system-concept"),
 S("2.i", "What do you know about an information system?", 1, "1.1", "cur", "information-system"),
 S("2.ii", "Solve: (11)₁₀ = (?)₂", *NUM, "decimal-to-binary"),
 S("2.iii", "How is a set of integers represented?", 1, "1.5", "rem", "integer-representation"),
 S("2.iv", "Draw a truth table for the OR operation.", 2, "2.2", "rem", "boolean-or"),
 S("2.v", "Differentiate between digital signal and analog signal.", 2, "2.1", "rem", "digital-signal"),
 S("2.vi", "Describe the importance of troubleshooting.", 2, "2.5", "rem", "troubleshooting-process"),
 S("3.i", "Define application software.", 1, "1.2", "cur", "application-software"),
 S("3.ii", "Write the names of networking devices.", 3, "3.3", "cur", "networking-devices"),
 S("3.iii", "Write one difference between flowchart and pseudocode.", 4, "4.3", "cur", "flowchart-vs-pseudocode"),
 S("3.iv", "Define function.", *JS, "js-function"),
 S("3.v", "How many types of HTML tags are there?", 5, "5.4", "cur", "html-tag-types"),
 S("3.vi", "What is JavaScript?", *JS, "javascript"),
 S("4.i", "Write the names of data collection methods.", 6, "6.3", "cur", "data-collection-methods"),
 S("4.ii", "Provide two examples of AI applications in healthcare.", 7, "7.1", "cur", "ai-healthcare"),
 S("4.iii", "What do you know about deep learning?", 7, "7.1", "cur", "deep-learning"),
 S("4.iv", "What is a trademark?", *IPR, "trademark"),
 S("4.v", "What is a patent?", *IPR, "patent"),
 S("4.vi", "Define entrepreneurship.", 9, "9.1", "cur", "entrepreneurship"),
 L("5", "In the Von Neumann model, explain the fetching, decoding, execution and storing cycle.", 8, 1, "1.3", "cur", "von-neumann-cycle"),
 L("6", "Define transmission modes and explain its primary modes.", 8, 3, "3.5", "cur", "transmission-modes"),
 L("7", "Describe the role of digital technologies in entrepreneurship.", 8, 9, "9.2", "cur", "digital-technologies"),
])
