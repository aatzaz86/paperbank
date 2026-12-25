# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Computer Science 9 — bilingual (English + Urdu). Written by PaperBank in our own words
from the BTBB Computer Science 9 book (National Curriculum 2022-23), 9 units (domains A-G). Any numericals
(number systems) verified by scripts/check_bq_cs9.py. English answer not translated; code/symbols/numbers in ⟨ ⟩.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Unit 1: Computer Systems ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "The physical parts of a computer that we can touch are called:", "کمپیوٹر کے وہ طبعی حصے جنہیں ہم چھو سکتے ہیں، کہلاتے ہیں:",
  ["Hardware", "Software", "Firmware", "Data"], ["ہارڈویئر", "سافٹ ویئر", "فرم ویئر", "ڈیٹا"], "Hardware is the tangible, physical part of a computer."),
 ("1.2", "medium", "The 'brain' of the computer that carries out instructions is the:", "کمپیوٹر کا 'دماغ' جو ہدایات پر عمل کرتا ہے:",
  ["CPU", "Monitor", "Keyboard", "Printer"], ["⟨سی پی یو (CPU)⟩", "مانیٹر", "کی بورڈ", "پرنٹر"], "The CPU (central processing unit) processes data and executes instructions."),
 ("1.2", "medium", "Which of the following is an input device?", "درج ذیل میں سے کون سا ان پٹ آلہ ہے؟",
  ["Keyboard", "Monitor", "Printer", "Speaker"], ["کی بورڈ", "مانیٹر", "پرنٹر", "اسپیکر"], "A keyboard feeds data into the computer, so it is an input device."),
 ("1.3", "medium", "The binary (base-2) number system uses only the digits:", "ثنائی (base-2) نظامِ اعداد صرف کون سے ہندسے استعمال کرتا ہے؟",
  ["0 and 1", "0 to 9", "1 and 2", "0, 1 and 2"], ["⟨0 اور 1⟩", "⟨0 تا 9⟩", "⟨1 اور 2⟩", "⟨0، 1 اور 2⟩"], "Binary uses only two digits, 0 and 1."),
], SHORT=[
 ("1.1", "easy", "Differentiate between hardware and software.", "ہارڈویئر اور سافٹ ویئر میں فرق واضح کیجیے۔",
  "Hardware is the physical, tangible part of a computer (e.g. CPU, keyboard); software is the set of programs and instructions that tell the hardware what to do (e.g. Windows, MS Word)."),
 ("1.2", "medium", "Name the four main functional units of a computer.", "کمپیوٹر کی چار بنیادی عملی اکائیوں کے نام لکھیے۔",
  "Input unit, central processing unit (CPU), memory (storage) unit, and output unit."),
 ("1.3", "medium", "Convert the decimal number 10 into binary.", "اعشاری عدد ⟨10⟩ کو ثنائی (binary) میں تبدیل کیجیے۔",
  "10 in binary is 1010 (8 + 0 + 2 + 0 = 10)."),
], LONG=[
 ("1.2", "hard", "Describe the main functional units of a computer and how data flows through them.", "کمپیوٹر کی بنیادی عملی اکائیوں اور ان میں ڈیٹا کے بہاؤ کی وضاحت کیجیے۔",
  "A computer has four main units. The input unit takes data and instructions from the user (e.g. keyboard, mouse). The central processing unit (CPU) processes the data: its control unit directs operations and its arithmetic-logic unit (ALU) performs calculations and comparisons. The memory/storage unit holds data and programs. The output unit presents the results to the user (e.g. monitor, printer). Data flows input → processing (CPU with memory) → output."),
])

# ───────── Unit 2: Computer Software ─────────
U[2] = dict(MCQ=[
 ("2.1", "easy", "The software that manages all the hardware and other software is the:", "وہ سافٹ ویئر جو تمام ہارڈویئر اور دیگر سافٹ ویئر کو چلاتا ہے:",
  ["Operating system", "Word processor", "Web browser", "Antivirus"], ["آپریٹنگ سسٹم", "ورڈ پروسیسر", "ویب براؤزر", "اینٹی وائرس"], "The operating system manages the computer's resources."),
 ("2.1", "medium", "MS Word and MS Excel are examples of:", "⟨MS Word⟩ اور ⟨MS Excel⟩ کس کی مثالیں ہیں؟",
  ["Application software", "System software", "Operating systems", "Hardware"], ["اطلاقی سافٹ ویئر (application software)", "نظامی سافٹ ویئر", "آپریٹنگ سسٹم", "ہارڈویئر"], "Programs that do specific user tasks are application software."),
 ("2.2", "medium", "Which of the following is system software?", "درج ذیل میں سے کون سا نظامی سافٹ ویئر ہے؟",
  ["Device driver", "MS PowerPoint", "A video game", "A web page"], ["ڈیوائس ڈرائیور", "⟨MS PowerPoint⟩", "ویڈیو گیم", "ویب صفحہ"], "A device driver is system software that lets the OS control a hardware device."),
], SHORT=[
 ("2.1", "easy", "Differentiate between system software and application software.", "نظامی اور اطلاقی سافٹ ویئر میں فرق واضح کیجیے۔",
  "System software runs and manages the computer and its hardware (e.g. the operating system); application software is designed for specific user tasks (e.g. a word processor or spreadsheet)."),
 ("2.2", "medium", "State any three functions of an operating system.", "آپریٹنگ سسٹم کے کوئی تین کام بیان کیجیے۔",
  "It manages memory and storage, controls input/output devices, and manages files and running programs (processes); it also provides a user interface."),
], LONG=[])

# ───────── Unit 3: Data Communication & Networks ─────────
U[3] = dict(MCQ=[
 ("3.1", "easy", "A group of computers connected together to share data is called a:", "ڈیٹا کے تبادلے کے لیے آپس میں جڑے کمپیوٹروں کا گروہ کہلاتا ہے:",
  ["Network", "Database", "Spreadsheet", "Program"], ["نیٹ ورک", "ڈیٹابیس", "اسپریڈ شیٹ", "پروگرام"], "A network is interconnected computers that share resources and data."),
 ("3.2", "medium", "A network limited to a single building or campus is a:", "ایک عمارت یا کیمپس تک محدود نیٹ ورک کہلاتا ہے:",
  ["LAN", "WAN", "MAN", "Internet"], ["⟨لین (LAN)⟩", "⟨وین (WAN)⟩", "⟨مین (MAN)⟩", "انٹرنیٹ"], "A LAN (local area network) covers a small area such as one building."),
 ("3.3", "medium", "A set of rules that governs communication over a network is a:", "نیٹ ورک پر رابطے کو کنٹرول کرنے والے اصولوں کا مجموعہ کہلاتا ہے:",
  ["Protocol", "Browser", "Topology", "Server"], ["پروٹوکول", "براؤزر", "ٹوپولوجی", "سرور"], "A protocol is the set of rules for data communication."),
], SHORT=[
 ("3.1", "easy", "What is a computer network? State one of its benefits.", "کمپیوٹر نیٹ ورک کیا ہے؟ اس کا ایک فائدہ بتائیے۔",
  "A computer network is two or more computers connected together to share data and resources. One benefit is resource sharing — several users can share one printer, files or an internet connection."),
 ("3.2", "medium", "Differentiate between a LAN and a WAN.", "⟨LAN⟩ اور ⟨WAN⟩ میں فرق واضح کیجیے۔",
  "A LAN (local area network) connects computers within a small area such as a building or campus; a WAN (wide area network) connects computers over a large geographical area, such as cities or countries (the Internet is the largest WAN)."),
], LONG=[
 ("3.1", "medium", "What is a computer network? Describe any two common network topologies.", "کمپیوٹر نیٹ ورک کیا ہے؟ کوئی دو عام نیٹ ورک ٹوپولوجیز بیان کیجیے۔",
  "A computer network is a collection of connected computers that share data and resources. In a star topology, every computer connects to a central device (hub or switch); it is reliable because a single cable fault affects only one computer. In a bus topology, all computers connect to one main cable (the backbone); it is cheap and simple but the whole network fails if the main cable breaks."),
])

# ───────── Unit 4: Computational Thinking & Algorithms ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "A step-by-step set of instructions to solve a problem is called a(n):", "کسی مسئلے کو حل کرنے کے لیے قدم بہ قدم ہدایات کا مجموعہ کہلاتا ہے:",
  ["Algorithm", "Network", "Database", "Browser"], ["الگورتھم (algorithm)", "نیٹ ورک", "ڈیٹابیس", "براؤزر"], "An algorithm is an ordered sequence of steps that solves a problem."),
 ("4.2", "medium", "A diagram that shows the steps of an algorithm using symbols is a:", "علامتوں کے ذریعے الگورتھم کے مراحل دکھانے والا خاکہ ہے:",
  ["Flowchart", "Pie chart", "Histogram", "Table"], ["فلو چارٹ (flowchart)", "دائرہ نما گراف", "ہسٹوگرام", "جدول"], "A flowchart represents an algorithm with standard symbols."),
 ("4.2", "medium", "In a flowchart, the diamond (rhombus) shape represents a:", "فلو چارٹ میں ہیرے (rhombus) کی شکل ظاہر کرتی ہے:",
  ["Decision", "Process", "Start/Stop", "Input"], ["فیصلہ (decision)", "عمل", "آغاز/اختتام", "ان پٹ"], "A diamond represents a decision (a yes/no condition)."),
], SHORT=[
 ("4.1", "easy", "What is an algorithm?", "الگورتھم (algorithm) کیا ہے؟",
  "An algorithm is a finite, step-by-step set of well-defined instructions for solving a particular problem or completing a task."),
 ("4.2", "medium", "What is a flowchart? Name any two flowchart symbols and what they mean.", "فلو چارٹ کیا ہے؟ کوئی دو فلو چارٹ علامتیں اور ان کے معنی لکھیے۔",
  "A flowchart is a diagram that shows the steps of an algorithm using standard symbols. An oval shows start/stop (terminator); a rectangle shows a process (an action); a diamond shows a decision."),
 ("4.1", "medium", "What is computational thinking?", "حسابی سوچ (computational thinking) کیا ہے؟",
  "Computational thinking is a problem-solving approach that breaks a problem into smaller parts (decomposition), finds patterns, ignores unnecessary details (abstraction), and designs step-by-step solutions (algorithms)."),
], LONG=[
 ("4.1", "medium", "Write an algorithm and the steps to find the sum of two numbers.", "دو اعداد کا مجموعہ معلوم کرنے کا الگورتھم اور اس کے مراحل لکھیے۔",
  "Algorithm to add two numbers: Step 1 Start. Step 2 Input the first number A. Step 3 Input the second number B. Step 4 Compute Sum = A + B. Step 5 Display (output) the Sum. Step 6 Stop. This takes two inputs, processes their addition and outputs the result."),
])

# ───────── Unit 5: Web Designing ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The language used to create web pages is:", "ویب صفحات بنانے کے لیے استعمال ہونے والی زبان ہے:",
  ["HTML", "C++", "Python", "SQL"], ["⟨ایچ ٹی ایم ایل (HTML)⟩", "⟨C++⟩", "⟨پائتھن (Python)⟩", "⟨SQL⟩"], "HTML (HyperText Markup Language) is used to build web pages."),
 ("5.2", "medium", "In HTML, instructions are written using:", "⟨HTML⟩ میں ہدایات لکھنے کے لیے استعمال ہوتے ہیں:",
  ["Tags", "Cells", "Rows", "Slides"], ["ٹیگز (tags)", "خانے", "قطاریں", "سلائیڈز"], "HTML uses tags (written in angle brackets) to mark up content."),
 ("5.2", "medium", "A software used to view web pages is called a:", "ویب صفحات دیکھنے کے لیے استعمال ہونے والا سافٹ ویئر کہلاتا ہے:",
  ["Web browser", "Compiler", "Spreadsheet", "Database"], ["ویب براؤزر", "کمپائلر", "اسپریڈ شیٹ", "ڈیٹابیس"], "A web browser (e.g. Chrome) displays web pages."),
], SHORT=[
 ("5.1", "easy", "What is HTML?", "⟨HTML⟩ کیا ہے؟",
  "HTML (HyperText Markup Language) is the standard markup language used to create and structure the content of web pages, using tags."),
 ("5.2", "medium", "What is an HTML tag? Give one example.", "⟨HTML⟩ ٹیگ کیا ہے؟ ایک مثال دیجیے۔",
  "An HTML tag is a keyword enclosed in angle brackets that tells the browser how to display content, e.g. the paragraph tag marks a paragraph; most tags have an opening and a closing form."),
], LONG=[])

# ───────── Unit 6: Data & Analysis ─────────
U[6] = dict(MCQ=[
 ("6.1", "easy", "Raw, unprocessed facts and figures are called:", "خام، غیر عملکردہ حقائق اور اعداد کہلاتے ہیں:",
  ["Data", "Information", "Knowledge", "Programs"], ["ڈیٹا (data)", "معلومات", "علم", "پروگرام"], "Data are raw facts; when processed and given meaning they become information."),
 ("6.1", "medium", "Processed data that is meaningful and useful is called:", "عملکردہ ڈیٹا جو بامعنی اور کارآمد ہو، کہلاتا ہے:",
  ["Information", "Data", "Noise", "A file"], ["معلومات (information)", "ڈیٹا", "شور", "فائل"], "Information is processed, organized data that has meaning."),
 ("6.2", "medium", "Software used to organize data in rows and columns and perform calculations is a:", "ڈیٹا کو قطاروں اور کالموں میں ترتیب دینے اور حساب کرنے والا سافٹ ویئر ہے:",
  ["Spreadsheet", "Browser", "Compiler", "Operating system"], ["اسپریڈ شیٹ", "براؤزر", "کمپائلر", "آپریٹنگ سسٹم"], "A spreadsheet (e.g. MS Excel) stores data in cells and does calculations."),
], SHORT=[
 ("6.1", "easy", "Differentiate between data and information.", "ڈیٹا اور معلومات میں فرق واضح کیجیے۔",
  "Data are raw, unprocessed facts and figures; information is data that has been processed, organized and given meaning so it is useful for decision making."),
 ("6.2", "medium", "What is a spreadsheet and what is it used for?", "اسپریڈ شیٹ کیا ہے اور کس لیے استعمال ہوتی ہے؟",
  "A spreadsheet is application software that arranges data in a grid of rows and columns (cells); it is used to store, organize, calculate (with formulas) and analyse numerical data and to make charts."),
], LONG=[])

# ───────── Unit 7: Applications of Computer Science ─────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "The ability of machines to perform tasks that normally need human intelligence is:", "مشینوں کی وہ صلاحیت جو عام طور پر انسانی ذہانت درکار کاموں کو انجام دے، کہلاتی ہے:",
  ["Artificial intelligence", "Networking", "Word processing", "Browsing"], ["مصنوعی ذہانت (AI)", "نیٹ ورکنگ", "ورڈ پروسیسنگ", "براؤزنگ"], "Artificial intelligence (AI) lets machines perform tasks requiring human-like intelligence."),
 ("7.2", "medium", "The branch of technology that deals with the design and use of robots is:", "ٹیکنالوجی کی وہ شاخ جو روبوٹس کی ڈیزائننگ اور استعمال سے متعلق ہے:",
  ["Robotics", "Networking", "Web designing", "Databases"], ["روبوٹکس (robotics)", "نیٹ ورکنگ", "ویب ڈیزائننگ", "ڈیٹابیسز"], "Robotics deals with the design, construction and use of robots."),
], SHORT=[
 ("7.1", "easy", "What is artificial intelligence (AI)? Give one everyday example.", "مصنوعی ذہانت ⟨(AI)⟩ کیا ہے؟ روزمرہ کی ایک مثال دیجیے۔",
  "Artificial intelligence is the ability of computers or machines to perform tasks that normally require human intelligence, such as learning and decision making. An everyday example is a voice assistant like Siri or Google Assistant."),
 ("7.2", "medium", "Name any two fields where computer science is applied and state how.", "کوئی دو شعبے بتائیے جہاں کمپیوٹر سائنس استعمال ہوتی ہے اور کیسے۔",
  "In medicine, computers are used for diagnosis, patient records and medical imaging; in education, they are used for e-learning and online classes. (Other fields: banking, weather forecasting, entertainment.)"),
], LONG=[
 ("7.1", "medium", "Describe any three real-life applications of computer science.", "کمپیوٹر سائنس کے کوئی تین حقیقی زندگی کے اطلاقات بیان کیجیے۔",
  "In healthcare, computers store patient records, run diagnostic machines (such as MRI and CT scanners) and help doctors analyse results. In education, they enable e-learning, online classes and digital libraries. In banking, computers manage accounts, ATMs and online transactions quickly and securely. These applications save time, reduce errors and improve services."),
])

# ───────── Unit 8: Impacts of Computing ─────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "Protecting computer systems and data from attacks and theft is called:", "کمپیوٹر نظاموں اور ڈیٹا کو حملوں اور چوری سے بچانا کہلاتا ہے:",
  ["Cyber security", "Networking", "Browsing", "Programming"], ["سائبر سکیورٹی", "نیٹ ورکنگ", "براؤزنگ", "پروگرامنگ"], "Cyber security protects systems, networks and data from digital attacks."),
 ("8.2", "medium", "Copying someone else's work and presenting it as your own is called:", "کسی دوسرے کا کام نقل کر کے اسے اپنا ظاہر کرنا کہلاتا ہے:",
  ["Plagiarism", "Encryption", "Backup", "Debugging"], ["سرقہ (plagiarism)", "رمز کاری", "بیک اپ", "ڈیبگنگ"], "Presenting another's work as one's own is plagiarism."),
 ("8.1", "medium", "A program designed to harm a computer or steal data is called:", "کمپیوٹر کو نقصان پہنچانے یا ڈیٹا چرانے کے لیے بنایا گیا پروگرام کہلاتا ہے:",
  ["Malware", "Browser", "Driver", "Compiler"], ["مال ویئر (malware)", "براؤزر", "ڈرائیور", "کمپائلر"], "Malware (malicious software) is designed to damage or gain unauthorized access."),
], SHORT=[
 ("8.1", "easy", "What is cyber security? Name one way to protect your data.", "سائبر سکیورٹی کیا ہے؟ اپنے ڈیٹا کی حفاظت کا ایک طریقہ بتائیے۔",
  "Cyber security is the practice of protecting computers, networks and data from unauthorized access, attacks and theft. One way to protect data is to use strong, unique passwords (and keep antivirus software updated)."),
 ("8.2", "medium", "What is digital citizenship?", "ڈیجیٹل شہریت (digital citizenship) کیا ہے؟",
  "Digital citizenship is the responsible, safe and ethical use of technology and the internet — respecting others, protecting privacy, avoiding plagiarism and following online rules."),
], LONG=[
 ("8.1", "medium", "What are the positive and negative impacts of computing on society?", "معاشرے پر کمپیوٹنگ کے مثبت اور منفی اثرات کیا ہیں؟",
  "Positive impacts: computing makes work faster and more accurate, improves communication (email, social media), supports education and healthcare, and creates new jobs. Negative impacts: it can cause health problems from long screen use, reduce physical activity and face-to-face contact, lead to job losses through automation, and create risks such as cybercrime, privacy loss and misinformation. Technology should be used responsibly to maximise benefits and reduce harm."),
])

# ───────── Unit 9: Entrepreneurship in Digital Age ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "Starting and running a new business by taking a risk to earn profit is called:", "منافع کمانے کے لیے خطرہ مول لے کر نیا کاروبار شروع اور چلانا کہلاتا ہے:",
  ["Entrepreneurship", "Networking", "Programming", "Browsing"], ["انٹرپرینیورشپ (entrepreneurship)", "نیٹ ورکنگ", "پروگرامنگ", "براؤزنگ"], "Entrepreneurship is setting up and running a business while bearing its risks."),
 ("9.2", "medium", "Buying and selling goods and services over the internet is called:", "انٹرنیٹ پر اشیاء اور خدمات کی خرید و فروخت کہلاتی ہے:",
  ["E-commerce", "E-mail", "Browsing", "Blogging"], ["برقی تجارت (e-commerce)", "ای میل", "براؤزنگ", "بلاگنگ"], "E-commerce is commercial buying and selling conducted online."),
 ("9.2", "medium", "Offering your skills and services to clients online for payment is called:", "آن لائن اپنی مہارت اور خدمات معاوضے کے عوض فراہم کرنا کہلاتا ہے:",
  ["Freelancing", "Gaming", "Hacking", "Surfing"], ["فری لانسنگ (freelancing)", "گیمنگ", "ہیکنگ", "سرفنگ"], "Freelancing is selling one's skills/services to clients independently, often online."),
], SHORT=[
 ("9.1", "easy", "What is entrepreneurship?", "انٹرپرینیورشپ (entrepreneurship) کیا ہے؟",
  "Entrepreneurship is the process of starting, organizing and running a new business venture, taking on its financial risks in the hope of making a profit."),
 ("9.2", "medium", "What is e-commerce? Give one example.", "برقی تجارت (e-commerce) کیا ہے؟ ایک مثال دیجیے۔",
  "E-commerce is the buying and selling of goods and services over the internet, for example ordering products from an online store such as Daraz or Amazon."),
], LONG=[
 ("9.2", "medium", "How has the digital age created new opportunities for entrepreneurs?", "ڈیجیٹل دور نے کاروباری افراد کے لیے کیسے نئے مواقع پیدا کیے ہیں؟",
  "The digital age lets entrepreneurs reach customers worldwide at low cost through e-commerce websites and social media, instead of needing a physical shop. People can earn through freelancing (selling skills online), start-ups and digital services, work from home, and use online payments and digital marketing to grow quickly. This has lowered the cost of starting a business and opened global markets to small entrepreneurs."),
])
