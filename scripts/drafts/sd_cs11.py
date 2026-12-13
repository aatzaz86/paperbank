# -*- coding: utf-8 -*-
"""Sindh boards Computer Science XI (HSSC-I) — Sindh revised curriculum (National Curriculum 2022-23).
Units verified against the ZUEB/AKU-EB HSSC-I Computer Science examination syllabus 2025 (7 examinable units;
unit 8 Entrepreneurship is formative-only). Written in our own words; every item carries English and Urdu
(⟨ ⟩ = text that reads LTR; code goes between ``` marks).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each — the two parts of an extended-response question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 1: Computing Systems ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "In a digital computer, data is ultimately represented using:", "ڈیجیٹل کمپیوٹر میں ڈیٹا بالآخر کس صورت میں ظاہر کیا جاتا ہے؟",
 ["binary digits (0 and 1)", "decimal digits (0-9)", "letters A-Z", "hexadecimal only"], ["بائنری ہندسوں (⟨0⟩ اور ⟨1⟩)", "اعشاری ہندسوں (⟨0-9⟩)", "حروف ⟨A-Z⟩", "صرف ہیگزاڈیسیمل"],
 "Computers store and process everything as bits — 0s and 1s."),
("1.1", "easy", "One kibibyte (KiB) is exactly equal to:", "ایک کبی بائٹ (⟨KiB⟩) بالکل برابر ہے:",
 ["1024 bytes", "1000 bytes", "8 bytes", "1024 bits"], ["⟨1024 bytes⟩", "⟨1000 bytes⟩", "⟨8 bytes⟩", "⟨1024 bits⟩"],
 "Binary prefixes use powers of 2: 1 KiB = 2¹⁰ = 1024 bytes."),
("1.2", "medium", "The logic gate whose output is 1 only when all its inputs are 1 is the:", "وہ لاجک گیٹ جس کا آؤٹ پٹ صرف اس وقت ⟨1⟩ ہو جب اس کے تمام ان پٹ ⟨1⟩ ہوں:",
 ["AND gate", "OR gate", "NOT gate", "NOR gate"], ["⟨AND⟩ گیٹ", "⟨OR⟩ گیٹ", "⟨NOT⟩ گیٹ", "⟨NOR⟩ گیٹ"],
 "AND gives 1 only for all-1 inputs; OR gives 1 if any input is 1."),
("1.4", "medium", "A network arrangement in which every device connects to a central hub or switch is called:", "وہ نیٹ ورک ترتیب جس میں ہر آلہ ایک مرکزی ہب یا سوئچ سے جڑتا ہے کہلاتی ہے:",
 ["star topology", "ring topology", "bus topology", "mesh topology"], ["اسٹار ٹوپولوجی", "رنگ ٹوپولوجی", "بس ٹوپولوجی", "میش ٹوپولوجی"],
 "In a star, all nodes connect to one central device."),
("1.5", "medium", "Scrambling data so that only an authorised person can read it is called:", "ڈیٹا کو اس طرح بدلنا کہ صرف مجاز شخص ہی اسے پڑھ سکے، کہلاتا ہے:",
 ["encryption", "compression", "formatting", "debugging"], ["اینکرپشن", "کمپریشن", "فارمیٹنگ", "ڈی بگنگ"],
 "Encryption converts plaintext into unreadable ciphertext needing a key."),
], SHORT=[
("1.1", "easy", "Convert the binary number 1011 into decimal.", "بائنری عدد ⟨1011⟩ کو اعشاری میں تبدیل کیجیے۔",
 "1011 = 1×8 + 0×4 + 1×2 + 1×1 = 8 + 0 + 2 + 1 = 11 in decimal."),
("1.2", "medium", "What is a truth table? Write the truth table of the OR gate.", "ٹروتھ ٹیبل کیا ہے؟ ⟨OR⟩ گیٹ کا ٹروتھ ٹیبل لکھیے۔",
 "A truth table lists every possible combination of inputs and the resulting output of a logic gate. For a two-input OR gate: 0,0→0; 0,1→1; 1,0→1; 1,1→1. The output is 1 if at least one input is 1."),
("1.4", "medium", "Differentiate between a LAN and a WAN.", "⟨LAN⟩ اور ⟨WAN⟩ میں فرق کیجیے۔",
 "A LAN (Local Area Network) covers a small area such as a room, building or campus, is privately owned and has high speed. A WAN (Wide Area Network) covers a large geographical area such as a country or the whole world (e.g. the Internet), often uses public/leased lines and is generally slower than a LAN."),
], LONGA=[
("1.2", "medium", "Describe the three basic logic gates (AND, OR, NOT) with their symbols and truth tables.", "تین بنیادی لاجک گیٹس (⟨AND، OR، NOT⟩) کو ان کی علامات اور ٹروتھ ٹیبلز کے ساتھ بیان کیجیے۔",
 "A logic gate is an electronic circuit that performs a basic logical operation on one or more binary inputs to produce one binary output. (1) AND gate: output is 1 only when both inputs are 1 (0,0→0; 0,1→0; 1,0→0; 1,1→1); it behaves like multiplication. (2) OR gate: output is 1 when at least one input is 1 (0,0→0; 0,1→1; 1,0→1; 1,1→1); it behaves like addition. (3) NOT gate (inverter): has a single input and gives the opposite output (0→1; 1→0). These gates are the building blocks of all digital circuits, and from them other gates such as NAND, NOR and XOR are made."),
], LONGB=[
("1.5", "medium", "What is cybersecurity? Describe any three common cybersecurity threats and how to guard against them.", "سائبر سیکیورٹی کیا ہے؟ کوئی تین عام سائبر سیکیورٹی خطرات اور ان سے بچاؤ بیان کیجیے۔",
 "Cybersecurity is the practice of protecting computers, networks, programs and data from unauthorised access, attack or damage. Common threats: (1) Malware — harmful software such as viruses, worms and ransomware that damage or lock data; guard against it with antivirus software and by not opening unknown files. (2) Phishing — fake emails or websites that trick users into giving passwords or bank details; guard by checking the sender and never sharing credentials. (3) Hacking / unauthorised access — intruders breaking into systems; guard with strong passwords, two-factor authentication, firewalls and regular updates. Encrypting data and taking backups further reduce the harm from attacks."),
])

# ───────────── Unit 2: Computational Thinking and Algorithm ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "Breaking a complex problem into smaller, easier parts is called:", "کسی پیچیدہ مسئلے کو چھوٹے اور آسان حصوں میں تقسیم کرنا کہلاتا ہے:",
 ["decomposition", "abstraction", "iteration", "compilation"], ["ڈی کمپوزیشن", "ایبسٹریکشن", "اٹریشن", "کمپائلیشن"],
 "Decomposition splits a big problem into manageable sub-problems."),
("2.1", "medium", "Ignoring unnecessary details and focusing only on the important information is called:", "غیر ضروری تفصیلات نظر انداز کر کے صرف اہم معلومات پر توجہ دینا کہلاتا ہے:",
 ["abstraction", "decomposition", "debugging", "encryption"], ["ایبسٹریکشن", "ڈی کمپوزیشن", "ڈی بگنگ", "اینکرپشن"],
 "Abstraction hides detail and keeps only what matters."),
("2.2", "easy", "A finite, step-by-step set of instructions to solve a problem is called a/an:", "کسی مسئلے کو حل کرنے کے محدود، مرحلہ وار ہدایات کے مجموعے کو کہتے ہیں:",
 ["algorithm", "program", "compiler", "flowchart"], ["الگورتھم", "پروگرام", "کمپائلر", "فلو چارٹ"],
 "An algorithm is a clear, finite sequence of steps."),
("2.2", "medium", "In a flowchart, the diamond-shaped symbol represents a:", "فلو چارٹ میں ہیرا نما (ڈائمنڈ) علامت ظاہر کرتی ہے:",
 ["decision", "process", "input/output", "start/stop"], ["فیصلہ", "عمل (پروسیس)", "ان پٹ/آؤٹ پٹ", "شروع/ختم"],
 "The diamond is a decision with Yes/No branches."),
], SHORT=[
("2.1", "medium", "Name and define the four pillars of computational thinking.", "کمپیوٹیشنل تھنکنگ کے چار ستونوں کے نام اور تعریف لکھیے۔",
 "(1) Decomposition — breaking a problem into smaller parts. (2) Pattern recognition — finding similarities or trends among problems. (3) Abstraction — focusing on important details and ignoring the rest. (4) Algorithm design — writing step-by-step instructions to solve the problem. Together they help solve problems in a way a computer can carry out."),
("2.2", "easy", "Write any three characteristics of a good algorithm.", "اچھے الگورتھم کی کوئی تین خصوصیات لکھیے۔",
 "A good algorithm has clearly defined inputs and outputs; each step is precise and unambiguous; it is finite (ends after a limited number of steps); it is effective (every step can actually be carried out); and it is general enough to solve all cases of the problem."),
("2.2", "medium", "Write an algorithm to find the sum and average of three numbers.", "تین اعداد کا مجموعہ اور اوسط معلوم کرنے کا الگورتھم لکھیے۔",
 "Step 1: Start. Step 2: Input the three numbers A, B and C. Step 3: Sum = A + B + C. Step 4: Average = Sum / 3. Step 5: Print Sum and Average. Step 6: Stop."),
], LONGA=[
("2.1", "medium", "What is computational thinking? Explain its four main components with an everyday example.", "کمپیوٹیشنل تھنکنگ کیا ہے؟ اس کے چار بنیادی اجزا ایک روزمرہ مثال سے بیان کیجیے۔",
 "Computational thinking is a problem-solving approach that expresses a problem and its solution in steps a computer (or a person) can follow. Its four components, with the example of planning a class party: (1) Decomposition — split the task into parts: invitations, food, venue, music. (2) Pattern recognition — notice that past parties followed similar steps, so reuse what worked. (3) Abstraction — focus on the key details (number of guests, budget) and ignore unimportant ones (colour of plates). (4) Algorithm design — write the ordered steps to organise the party. These skills let us tackle large problems in a structured, reusable way."),
], LONGB=[
("2.2", "medium", "What is a flowchart? Describe its main symbols and draw a flowchart to check whether a number is even or odd.", "فلو چارٹ کیا ہے؟ اس کی اہم علامات بیان کیجیے اور یہ جانچنے کا فلو چارٹ بنائیے کہ عدد جفت ہے یا طاق۔",
 "A flowchart is a diagram that shows the steps of an algorithm using standard symbols joined by arrows. Main symbols: oval — start/stop (terminal); parallelogram — input/output; rectangle — processing; diamond — decision; arrows — flow of control. Flowchart to check even/odd: Start → Input N → compute remainder R = N mod 2 → Decision: is R = 0? → if Yes, print 'Even'; if No, print 'Odd' → Stop. A flowchart makes the logic easy to understand and helps in finding errors before coding."),
])

# ───────────── Unit 3: Programming Fundamentals (Python) ─────────────
U[3] = dict(MCQ=[
("3.2", "easy", "In Python, which function is used to display output on the screen?", "پائتھون میں اسکرین پر آؤٹ پٹ دکھانے کے لیے کون سا فنکشن استعمال ہوتا ہے؟",
 ["print()", "input()", "show()", "display()"], ["⟨print()⟩", "⟨input()⟩", "⟨show()⟩", "⟨display()⟩"],
 "print() sends output to the screen; input() reads from the user."),
("3.2", "easy", "In Python, the input() function always returns a value of type:", "پائتھون میں ⟨input()⟩ فنکشن ہمیشہ کس قسم کی ویلیو واپس کرتا ہے؟",
 ["string", "integer", "float", "boolean"], ["اسٹرنگ", "انٹیجر", "فلوٹ", "بولین"],
 "input() returns a string; convert with int() or float() if a number is needed."),
("3.3", "medium", "In Python, the operator ** is used for:", "پائتھون میں ⟨**⟩ آپریٹر کس کے لیے استعمال ہوتا ہے؟",
 ["exponentiation (power)", "multiplication", "integer division", "modulus"], ["قوت نما (پاور)", "ضرب", "صحیح تقسیم", "موڈیولس"],
 "** raises to a power, e.g. 2**3 = 8."),
("3.4", "medium", "The Python statement used to make a decision between alternatives is:", "پائتھون میں متبادل کے درمیان فیصلہ کرنے کے لیے استعمال ہونے والا بیان ہے:",
 ["if-else", "for", "while", "print"], ["⟨if-else⟩", "⟨for⟩", "⟨while⟩", "⟨print⟩"],
 "if-else is the selection (conditional) statement."),
("3.5", "medium", "A loop that repeats a block a known, fixed number of times in Python is usually written with:", "پائتھون میں کسی بلاک کو معلوم، مقررہ تعداد میں دہرانے والا لوپ عموماً لکھا جاتا ہے:",
 ["for", "if", "def", "import"], ["⟨for⟩", "⟨if⟩", "⟨def⟩", "⟨import⟩"],
 "for loops over a known range; while repeats until a condition changes."),
], SHORT=[
("3.2", "easy", "Differentiate between a constant and a variable.", "کانسٹنٹ اور ویری ایبل میں فرق کیجیے۔",
 "A variable is a named storage location whose value can change while the program runs (e.g. age = 15, later age = 16). A constant is a value that does not change during the program (e.g. PI = 3.14). Variables hold changing data; constants hold fixed data."),
("3.4", "medium", "Write a Python program that reads a number and prints whether it is positive, negative or zero.", "ایک پائتھون پروگرام لکھیے جو ایک عدد پڑھے اور بتائے کہ وہ مثبت، منفی یا صفر ہے۔",
 "```\nn = int(input(\"Enter a number: \"))\nif n > 0:\n    print(\"Positive\")\nelif n < 0:\n    print(\"Negative\")\nelse:\n    print(\"Zero\")\n```\nThe if-elif-else statement selects one of the three messages based on the value of n."),
("3.5", "medium", "What is a loop? Differentiate between a for loop and a while loop.", "لوپ کیا ہے؟ ⟨for⟩ لوپ اور ⟨while⟩ لوپ میں فرق کیجیے۔",
 "A loop is a control structure that repeats a block of statements. A for loop repeats a known, fixed number of times, usually over a range or sequence. A while loop repeats as long as a given condition remains true and is used when the number of repetitions is not known in advance."),
], LONGA=[
("3.5", "medium", "Write a Python program to print the sum of the first N natural numbers using a loop, and explain how it works.", "پہلے ⟨N⟩ قدرتی اعداد کا مجموعہ لوپ کے ذریعے چھاپنے کا پائتھون پروگرام لکھیے اور اس کا طریقۂ کار بیان کیجیے۔",
 "```\nN = int(input(\"Enter N: \"))\ntotal = 0\nfor i in range(1, N + 1):\n    total = total + i\nprint(\"Sum =\", total)\n```\nExplanation: the program reads N from the user and sets total to 0. The for loop runs the variable i from 1 up to N (range(1, N+1) gives 1, 2, ... N). On each pass it adds the current value of i to total. After the loop ends, total holds 1 + 2 + ... + N, which is printed. For example, if N = 5, the loop adds 1+2+3+4+5 and prints Sum = 15."),
], LONGB=[
("3.6", "medium", "What is debugging? Describe the three main types of programming errors with an example of each.", "ڈی بگنگ کیا ہے؟ پروگرامنگ کی تین بڑی اقسام کی غلطیاں ہر ایک کی مثال کے ساتھ بیان کیجیے۔",
 "Debugging is the process of finding and removing errors (bugs) from a program so that it works correctly. The three main types of errors are: (1) Syntax errors — breaking the grammar rules of the language, e.g. forgetting a colon after an if statement; the program will not run until they are fixed. (2) Runtime errors — errors that occur while the program is running, e.g. dividing by zero or converting letters with int(); the program stops with an error message. (3) Logical errors — the program runs without crashing but gives the wrong result because the logic is wrong, e.g. using + instead of * when calculating an area; these are the hardest to find and are detected by testing with known data. Good practice such as testing, using print statements and reading error messages helps in debugging."),
])

# ───────────── Unit 4: Data and Analysis ─────────────
U[4] = dict(MCQ=[
("4.3", "easy", "A chart that shows parts of a whole as slices of a circle is a:", "ایسا چارٹ جو کسی کُل کے حصوں کو دائرے کے ٹکڑوں کی صورت دکھائے، کہلاتا ہے:",
 ["pie chart", "line graph", "bar chart", "histogram"], ["پائی چارٹ", "لائن گراف", "بار چارٹ", "ہسٹوگرام"],
 "A pie chart shows proportions of a whole."),
("4.1", "medium", "The most frequently occurring value in a data set is called the:", "کسی ڈیٹا سیٹ میں سب سے زیادہ بار آنے والی ویلیو کہلاتی ہے:",
 ["mode", "mean", "median", "range"], ["موڈ", "مین (اوسط)", "میڈین", "رینج"],
 "Mode = most frequent value; mean = average; median = middle value."),
("4.1", "medium", "The arithmetic mean of the values 4, 8 and 12 is:", "اقدار ⟨4، 8، 12⟩ کا حسابی اوسط (مین) ہے:",
 ["8", "12", "6", "24"], ["⟨8⟩", "⟨12⟩", "⟨6⟩", "⟨24⟩"],
 "Mean = (4 + 8 + 12) ÷ 3 = 24 ÷ 3 = 8."),
("4.2", "medium", "In an experiment, the variable that is deliberately changed is called the:", "کسی تجربے میں وہ متغیر جسے جان بوجھ کر بدلا جائے، کہلاتا ہے:",
 ["independent variable", "dependent variable", "controlled variable", "random variable"], ["خود مختار متغیر", "منحصر متغیر", "قابو شدہ متغیر", "بے ترتیب متغیر"],
 "The independent variable is changed; the dependent variable is measured."),
], SHORT=[
("4.1", "medium", "Define mean, median and mode.", "مین، میڈین اور موڈ کی تعریف کیجیے۔",
 "Mean is the arithmetic average, found by adding all values and dividing by their number. Median is the middle value when the data is arranged in order (the average of the two middle values if the count is even). Mode is the value that appears most often in the data set."),
("4.3", "medium", "Why is data visualisation useful? Give two examples of charts and their use.", "ڈیٹا ویژولائزیشن کیوں مفید ہے؟ دو چارٹس اور ان کے استعمال کی مثالیں دیجیے۔",
 "Data visualisation presents data as pictures (charts/graphs) so that patterns, trends and comparisons can be understood quickly and clearly. Examples: a bar chart compares quantities across categories (e.g. marks of students); a line graph shows change over time (e.g. temperature during a day). A pie chart shows how a whole is divided into parts."),
("4.2", "medium", "What is a controlled variable in an experiment? Why is it important?", "تجربے میں قابو شدہ متغیر کیا ہوتا ہے؟ یہ کیوں اہم ہے؟",
 "A controlled variable is a factor that is kept the same throughout an experiment so that it does not affect the result. It is important because keeping all other factors constant ensures that any change in the dependent variable is caused only by the independent variable, making the experiment fair and its results reliable."),
], LONGA=[
("4.1", "medium", "What is statistics in data science? Explain measures of central tendency (mean, median, mode) with an example.", "ڈیٹا سائنس میں شماریات کیا ہے؟ مرکزی رجحان کے پیمانے (مین، میڈین، موڈ) ایک مثال سے بیان کیجیے۔",
 "Statistics is the branch of knowledge concerned with collecting, organising, analysing and interpreting data. Measures of central tendency describe a single typical value of a data set. Take the data 3, 5, 5, 7, 10. (1) Mean = (3+5+5+7+10) ÷ 5 = 30 ÷ 5 = 6. (2) Median = the middle value when sorted = 5. (3) Mode = the most frequent value = 5. These measures summarise a large data set in one representative figure and help in making decisions, though they should be read together with the spread (range) of the data."),
], LONGB=[
("4.2", "medium", "Describe the main steps of designing a data-science experiment (experimental design).", "ڈیٹا سائنس کے تجربے کی ڈیزائننگ (تجرباتی ڈیزائن) کے بنیادی مراحل بیان کیجیے۔",
 "Experimental design is the planning of an investigation so that its results are valid and reliable. The main steps are: (1) State the question or hypothesis clearly. (2) Identify the variables — the independent variable to be changed, the dependent variable to be measured, and the controlled variables to be kept constant. (3) Plan the method — decide how data will be collected, the sample size and the tools, keeping it a fair test. (4) Collect the data accurately and record it. (5) Organise and analyse the data using tables, charts and statistics. (6) Interpret the results and draw a conclusion, stating whether the hypothesis is supported and noting any sources of error. Good experimental design reduces bias and makes the findings trustworthy."),
])

# ───────────── Unit 5: Applications of Computer Science ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "A network of everyday physical objects that collect and exchange data over the Internet is called:", "روزمرہ کی طبعی اشیا کا وہ نیٹ ورک جو انٹرنیٹ پر ڈیٹا جمع اور تبادلہ کرے، کہلاتا ہے:",
 ["Internet of Things (IoT)", "World Wide Web", "Intranet", "Blockchain"], ["انٹرنیٹ آف تھنگز (⟨IoT⟩)", "ورلڈ وائڈ ویب", "انٹرانیٹ", "بلاک چین"],
 "IoT connects sensors/devices that send and receive data."),
("5.2", "medium", "In a blockchain, data is stored in linked units called:", "بلاک چین میں ڈیٹا کن مربوط اکائیوں میں محفوظ کیا جاتا ہے؟",
 ["blocks", "cells", "packets", "files"], ["بلاکس", "سیلز", "پیکٹس", "فائلیں"],
 "A blockchain is a chain of blocks, each linked to the previous one."),
("5.2", "medium", "A key feature that makes blockchain records very hard to change is that they are:", "وہ اہم خصوصیت جو بلاک چین ریکارڈز کو تبدیل کرنا بہت مشکل بناتی ہے، یہ ہے کہ وہ:",
 ["distributed and tamper-resistant", "stored on one server", "written in binary", "unencrypted"], ["تقسیم شدہ اور چھیڑ چھاڑ کے خلاف مزاحم ہیں", "ایک ہی سرور پر محفوظ ہیں", "بائنری میں لکھے ہیں", "غیر مرموز ہیں"],
 "Copies on many nodes and cryptographic links make tampering very hard."),
("5.3", "medium", "The people and groups who are affected by or involved in an AI system are called its:", "وہ افراد اور گروہ جو کسی ⟨AI⟩ نظام سے متاثر ہوں یا اس میں شامل ہوں، کہلاتے ہیں:",
 ["stakeholders", "operators", "compilers", "sensors"], ["اسٹیک ہولڈرز", "آپریٹرز", "کمپائلرز", "سینسرز"],
 "Stakeholders include developers, users and those affected by the system."),
], SHORT=[
("5.1", "medium", "What is the Internet of Things (IoT)? Give two everyday examples.", "انٹرنیٹ آف تھنگز (⟨IoT⟩) کیا ہے؟ دو روزمرہ مثالیں دیجیے۔",
 "The Internet of Things is a network of physical devices fitted with sensors and software that connect to the Internet to collect and exchange data, often working automatically. Examples: a smart watch that sends health data to a phone; a smart home system where lights, fans or a thermostat are controlled remotely; smart electricity meters."),
("5.2", "medium", "Write any three features of blockchain technology.", "بلاک چین ٹیکنالوجی کی کوئی تین خصوصیات لکھیے۔",
 "Blockchain is decentralised — copies of the ledger are kept on many computers rather than one central server; it is transparent — all participants can see the recorded transactions; and it is tamper-resistant/secure — each block is cryptographically linked to the previous one, so changing one record would break the chain. It is also append-only, meaning records can be added but not easily altered."),
("5.3", "medium", "Name any three stakeholders in an AI system and their concern.", "کسی ⟨AI⟩ نظام کے کوئی تین اسٹیک ہولڈرز اور ان کی دلچسپی لکھیے۔",
 "Developers/engineers — who build the system and are concerned with its accuracy and fairness; users — who use the system and are concerned with its usefulness, safety and privacy; and society/regulators — who are concerned with the ethical, legal and social impact of the system. Businesses that deploy AI are also stakeholders, concerned with cost and benefit."),
], LONGA=[
("5.1", "medium", "What is the Internet of Things (IoT)? Describe the core technologies that make it work and give its benefits.", "انٹرنیٹ آف تھنگز (⟨IoT⟩) کیا ہے؟ اسے چلانے والی بنیادی ٹیکنالوجیز اور اس کے فوائد بیان کیجیے۔",
 "The Internet of Things (IoT) is a network of physical objects — appliances, vehicles, sensors — embedded with electronics and software that connect to the Internet to collect and exchange data with little human effort. Core technologies that power it: sensors and actuators that sense the environment and act on it; connectivity (Wi-Fi, Bluetooth, mobile networks) to send data; data processing, often using cloud computing, to analyse the data; and a user interface such as a phone app to monitor and control the devices. Benefits: automation and convenience (smart homes), better monitoring (health and industrial sensors), efficient use of resources (smart meters and farming), and quick decision-making from real-time data. Concerns include security and privacy of the data collected."),
], LONGB=[
("5.2", "medium", "What is blockchain? Explain how a blockchain network works and mention one of its applications.", "بلاک چین کیا ہے؟ بلاک چین نیٹ ورک کے کام کرنے کا طریقہ بیان کیجیے اور اس کا ایک استعمال لکھیے۔",
 "A blockchain is a shared, digital ledger of records (transactions) that is stored as a chain of blocks. Each block contains some data, a timestamp and a cryptographic 'hash' of the previous block, which links the blocks together in order. The ledger is distributed — a copy is kept on many computers (nodes) in the network rather than on one central server. When a new transaction occurs, the network nodes verify it (consensus); once accepted, it is added as a new block and the change appears in every copy. Because each block depends on the hash of the one before it, altering any past record would change all the following hashes and be rejected by the other nodes, which makes the chain tamper-resistant. A well-known application is cryptocurrency such as Bitcoin; blockchain is also used for secure record-keeping, supply-chain tracking and digital contracts."),
])

# ───────────── Unit 6: Impacts of Computing ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "Keeping personal data safe from unauthorised access is known as information:", "ذاتی ڈیٹا کو غیر مجاز رسائی سے محفوظ رکھنا کہلاتا ہے معلوماتی:",
 ["privacy and security", "visualisation", "compression", "processing"], ["رازداری اور سلامتی (پرائیویسی اینڈ سیکیورٹی)", "ویژولائزیشن", "کمپریشن", "پروسیسنگ"],
 "Information privacy and security protect personal data."),
("6.2", "medium", "Using someone else's work or ideas as your own without giving credit is called:", "کسی دوسرے کے کام یا خیالات کو حوالہ دیے بغیر اپنا ظاہر کرنا کہلاتا ہے:",
 ["plagiarism", "encryption", "debugging", "backup"], ["سرقہ (پلیجیئرزم)", "اینکرپشن", "ڈی بگنگ", "بیک اپ"],
 "Plagiarism is presenting others' work as one's own."),
("6.1", "medium", "An original work of the mind that is protected by law (software, music, books) is covered by:", "ذہن کی اصل تخلیق جو قانون سے محفوظ ہو (سافٹ ویئر، موسیقی، کتابیں) اس پر لاگو ہوتا ہے:",
 ["intellectual property rights", "network topology", "data visualisation", "cloud storage"], ["دانشورانہ ملکیت کے حقوق (⟨IPR⟩)", "نیٹ ورک ٹوپولوجی", "ڈیٹا ویژولائزیشن", "کلاؤڈ اسٹوریج"],
 "Intellectual property rights protect original creative work."),
("6.3", "medium", "The gap between people who have access to computers and the Internet and those who do not is called the:", "کمپیوٹر اور انٹرنیٹ تک رسائی رکھنے اور نہ رکھنے والوں کے درمیان فرق کہلاتا ہے:",
 ["digital divide", "bandwidth", "firewall", "protocol"], ["ڈیجیٹل ڈیوائیڈ", "بینڈوڈتھ", "فائر وال", "پروٹوکول"],
 "The digital divide is unequal access to digital technology."),
], SHORT=[
("6.2", "medium", "What is meant by the ethical use of information?", "معلومات کے اخلاقی استعمال سے کیا مراد ہے؟",
 "The ethical use of information means using information honestly and responsibly: giving proper credit to sources (avoiding plagiarism), respecting copyright and intellectual property, protecting other people's privacy, not spreading false or harmful information, and using data only for lawful and fair purposes."),
("6.1", "medium", "Write any three ways to protect your information privacy online.", "آن لائن اپنی معلومات کی رازداری محفوظ رکھنے کے کوئی تین طریقے لکھیے۔",
 "Use strong, unique passwords and change them regularly; do not share personal details (address, phone, passwords) with unknown websites or people; adjust privacy settings on social media; avoid clicking suspicious links or downloading unknown files; and use secure (https) websites and two-factor authentication."),
("6.3", "medium", "Write one positive and one negative impact of connectivity (the Internet) on society.", "معاشرے پر کنیکٹیویٹی (انٹرنیٹ) کا ایک مثبت اور ایک منفی اثر لکھیے۔",
 "Positive: connectivity gives quick access to information, online education, communication across the world and new business and job opportunities. Negative: it can cause loss of privacy, spread of misinformation, cyberbullying and addiction, and it widens the gap between those with and without access (the digital divide)."),
], LONGA=[
("6.2", "medium", "Discuss the ethical and social issues of computing: plagiarism, intellectual property and privacy.", "کمپیوٹنگ کے اخلاقی اور سماجی مسائل: سرقہ، دانشورانہ ملکیت اور رازداری پر بحث کیجیے۔",
 "Computing raises important ethical and social issues. (1) Plagiarism is using another person's work or ideas as your own without acknowledgement; it is dishonest and, with digital copy-paste, very easy, so sources must always be credited. (2) Intellectual property rights (IPR) protect original creations such as software, music, books and inventions through copyright, patents and trademarks; copying or distributing such work without permission (piracy) is illegal and harms the creators. (3) Privacy concerns the protection of personal data collected by websites, apps and IoT devices; organisations should collect only needed data, keep it secure and use it fairly, and users should guard their own data. Acting ethically means respecting these rights, being honest, and using technology in ways that do not harm others."),
], LONGB=[
("6.3", "medium", "Describe the positive and negative impacts of connectivity in computing on society, economy and the environment.", "معاشرے، معیشت اور ماحول پر کمپیوٹنگ میں کنیکٹیویٹی کے مثبت اور منفی اثرات بیان کیجیے۔",
 "Connectivity — linking people and devices through networks and the Internet — has wide impacts. Social: it improves communication, access to information and online education, but can cause cyberbullying, misinformation, reduced face-to-face contact and the digital divide between those with and without access. Economic: it creates e-commerce, online banking, remote work and new jobs and makes businesses efficient, but can also cause job losses through automation and enable cybercrime and fraud. Environmental: digital documents and online meetings can reduce paper use and travel, but the manufacture, running and disposal of billions of devices and data centres consume large amounts of energy and create electronic waste (e-waste). Overall, connectivity brings great benefits but must be used responsibly to limit its harms."),
])

# ───────────── Unit 7: Digital Literacy ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "The ability to find, evaluate and use digital information responsibly is called:", "ڈیجیٹل معلومات کو ذمہ داری سے تلاش کرنے، پرکھنے اور استعمال کرنے کی صلاحیت کہلاتی ہے:",
 ["digital literacy", "programming", "encryption", "debugging"], ["ڈیجیٹل لٹریسی", "پروگرامنگ", "اینکرپشن", "ڈی بگنگ"],
 "Digital literacy is using digital tools and information effectively and responsibly."),
("7.2", "medium", "In a search engine, putting a phrase inside double quotation marks will:", "سرچ انجن میں کسی جملے کو دہرے واوین میں رکھنے سے:",
 ["search for that exact phrase", "exclude the phrase", "search any single word", "clear the results"], ["اسی مکمل جملے کی تلاش ہوگی", "جملہ خارج ہو جائے گا", "کوئی ایک لفظ تلاش ہوگا", "نتائج صاف ہو جائیں گے"],
 "Quotes force an exact-phrase match."),
("7.2", "medium", "Which search technique removes results containing a particular word?", "کون سی سرچ تکنیک کسی خاص لفظ والے نتائج کو ہٹا دیتی ہے؟",
 ["the minus sign (-)", "the plus sign (+)", "the asterisk (*)", "the hash (#)"], ["مائنس کا نشان (⟨-⟩)", "پلس کا نشان (⟨+⟩)", "ایسٹرسک (⟨*⟩)", "ہیش (⟨#⟩)"],
 "A minus before a word excludes results containing it."),
("7.3", "easy", "A planned set of questions used to collect data from people is called a:", "لوگوں سے ڈیٹا جمع کرنے کے لیے تیار کردہ سوالات کا مجموعہ کہلاتا ہے:",
 ["questionnaire (survey)", "spreadsheet", "database", "flowchart"], ["سوالنامہ (سروے)", "اسپریڈ شیٹ", "ڈیٹابیس", "فلو چارٹ"],
 "A questionnaire/survey gathers responses from people."),
], SHORT=[
("7.1", "easy", "What is digital literacy? Why is it important for students?", "ڈیجیٹل لٹریسی کیا ہے؟ یہ طلبہ کے لیے کیوں اہم ہے؟",
 "Digital literacy is the ability to use digital devices, software and the Internet to find, evaluate, create and share information effectively, safely and responsibly. It is important for students because it helps them learn and do research online, judge whether information is reliable, communicate and present their work, stay safe from online dangers, and prepare for study and jobs in a digital world."),
("7.2", "medium", "Write any three advanced search techniques that give better results.", "بہتر نتائج دینے والی کوئی تین اعلیٰ سرچ تکنیکیں لکھیے۔",
 "Use double quotation marks for an exact phrase (\"solar system\"); use a minus sign to exclude a word (jaguar -car); use site: to search within one website (site:gov.pk); use specific keywords instead of long sentences; and use filters such as date, file type or region to narrow the results."),
("7.3", "medium", "What should be kept in mind when designing a questionnaire to collect data?", "ڈیٹا جمع کرنے کے لیے سوالنامہ بناتے وقت کن باتوں کا خیال رکھنا چاہیے؟",
 "Questions should be clear, simple and unambiguous; they should relate directly to the aim of the survey; avoid leading or biased questions; use a mix of closed (yes/no, multiple-choice) and a few open questions; keep it short; and respect privacy by not asking for unnecessary personal information. The sample of people chosen should fairly represent the group being studied."),
], LONGA=[
("7.2", "medium", "Explain advanced search techniques with examples and why evaluating sources matters.", "اعلیٰ سرچ تکنیکیں مثالوں کے ساتھ بیان کیجیے اور ذرائع کو پرکھنے کی اہمیت لکھیے۔",
 "Advanced search techniques help find relevant, reliable information quickly. Examples: quotation marks for an exact phrase, e.g. \"law of motion\"; a minus sign to exclude a word, e.g. python -snake; the OR operator to find either term; site: to limit results to one website, e.g. site:edu; and filters for date, language or file type. After finding results, it is important to evaluate the sources: check who the author or organisation is, whether the information is up to date, whether it is supported by evidence, and whether other reliable sites agree. Evaluating sources matters because the Internet contains much inaccurate, biased or false information, and using unreliable sources leads to wrong conclusions."),
], LONGB=[
("7.3", "medium", "Describe the steps of designing a data-collection approach for a simple survey.", "ایک سادہ سروے کے لیے ڈیٹا جمع کرنے کا طریقہ ڈیزائن کرنے کے مراحل بیان کیجیے۔",
 "Designing a data-collection approach means planning how to gather the information needed to answer a question. The steps are: (1) Define the aim — decide clearly what you want to find out. (2) Choose the data needed and the method — for example a questionnaire, interview, observation or online form. (3) Decide the sample — who will be asked and how many, so that they fairly represent the group. (4) Design clear, unbiased questions suited to the aim, mixing closed and open types. (5) Collect the data honestly and record it carefully, respecting the privacy of respondents. (6) Organise the data in a table or spreadsheet and check it for errors, then analyse it with charts and statistics. A well-designed approach produces data that is accurate, relevant and reliable."),
])
