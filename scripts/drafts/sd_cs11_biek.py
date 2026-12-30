# -*- coding: utf-8 -*-
"""Computer Science XI (HSSC-I) — Sindh boards, BIEK Karachi Model Paper 2026 (old STBB Computer Science XI book,
not the new curriculum). Units and topics follow the BIEK 2026 model paper (Paper I: 15 MCQ x 1; Section B 10 short
questions x 3, each with an internal either/or; Section C 3 long questions x 10, each with an OR). Written in our own
words from standard HSSC-I Computer Science content; every item has English and Urdu (⟨ ⟩ = text read left-to-right).
MCQ:  (sec, diff, q, q_ur, [correct, w, w, w], [ur_correct, ur_w, ur_w, ur_w], why)
SHORT (3 marks): (sec, diff, q, q_ur, ans)
LONG (10 marks, whole question): (sec, diff, q, q_ur, ans)"""

UNITS = {
 1: "Basics of Information Technology",
 2: "Input and Output Devices",
 3: "Central Processing Unit",
 4: "Memory and Storage",
 5: "Operating System and Software",
 6: "Data Communication",
 7: "Computer Networks",
 8: "Internet, E-mail and Computer Security",
}

SECS = {
 "1.1": "Data, information and information technology", "1.2": "Uses of information technology",
 "1.3": "Abuses of information technology", "1.4": "Hardcopy and softcopy",
 "1.5": "Hardware, software and language translators", "1.6": "Common computer abbreviations",
 "2.1": "Keyboard and pointing devices", "2.2": "Scanners, OCR, OMR, MICR and bar code readers",
 "2.3": "Printers and plotters", "2.4": "Monitors and display standards",
 "3.1": "ALU and control unit", "3.2": "Registers", "3.3": "Buses", "3.4": "Machine (fetch-execute) cycle",
 "4.1": "Primary memory: RAM, ROM and cache", "4.2": "Secondary storage", "4.3": "Magnetic storage devices",
 "4.4": "Optical and flash storage", "4.5": "Memory units, memory modules (SIMM/DIMM) and BIOS",
 "5.1": "System and application software", "5.2": "Language translators",
 "5.3": "Operating system, its types and functions", "5.4": "User interfaces (CLI and GUI)",
 "6.1": "Components of data communication", "6.2": "Signals, modulation and modem", "6.3": "Transmission modes",
 "6.4": "Synchronous and asynchronous transmission", "6.5": "Communication channels and media",
 "7.1": "Networks by scale (LAN, MAN, WAN)", "7.2": "Network topologies", "7.3": "Network devices",
 "7.4": "Broadcast and point-to-point networks", "7.5": "OSI reference model",
 "8.1": "Internet, WWW and e-mail", "8.2": "HTML", "8.3": "Internet protocols",
 "8.4": "Computer viruses and their types", "8.5": "Spread and symptoms of viruses",
 "8.6": "Antivirus software and protection",
}

U = {}

# ───────────────────────── Unit 1: Basics of Information Technology ─────────────────────────
U[1] = dict(MCQ=[
("1.1", "easy", "Raw facts and figures that have not yet been processed are called:", "وہ خام حقائق اور اعداد جن پر ابھی عمل نہ کیا گیا ہو کہلاتے ہیں:",
 ["data", "information", "knowledge", "software"], ["ڈیٹا", "معلومات (انفارمیشن)", "علم", "سافٹ ویئر"],
 "Unprocessed facts are data; processed data is information."),
("1.1", "easy", "Data that has been processed into a meaningful form is called:", "وہ ڈیٹا جسے بامعنی شکل میں ڈھال لیا گیا ہو کہلاتا ہے:",
 ["information", "raw data", "hardware", "a program"], ["معلومات (انفارمیشن)", "خام ڈیٹا", "ہارڈ ویئر", "پروگرام"],
 "Information is the meaningful result of processing data."),
("1.1", "easy", "Information Technology combines computer technology with:", "انفارمیشن ٹیکنالوجی کمپیوٹر ٹیکنالوجی کو کس کے ساتھ ملاتی ہے؟",
 ["communication technology", "agricultural technology", "mechanical engineering", "printing technology only"], ["مواصلاتی ٹیکنالوجی", "زرعی ٹیکنالوجی", "مکینیکل انجینئرنگ", "صرف طباعتی ٹیکنالوجی"],
 "IT is the use of computers together with telecommunication to handle information."),
("1.2", "easy", "A device used at a superstore checkout to read the code printed on products is the:", "سپر اسٹور کے کاؤنٹر پر اشیا پر چھپا کوڈ پڑھنے والا آلہ ہے:",
 ["bar code reader", "plotter", "joystick", "light pen"], ["بار کوڈ ریڈر", "پلاٹر", "جوائے اسٹک", "لائٹ پین"],
 "A bar code reader scans the product code at the point of sale."),
("1.2", "medium", "Withdrawing cash from a bank at any time through a machine is possible because of:", "کسی بھی وقت مشین کے ذریعے بینک سے رقم نکالنا کس کی بدولت ممکن ہے؟",
 ["ATM", "MICR", "OMR", "CAD"], ["⟨ATM⟩", "⟨MICR⟩", "⟨OMR⟩", "⟨CAD⟩"],
 "An Automated Teller Machine gives round-the-clock banking."),
("1.2", "medium", "Teaching or learning through a computer and its software is known as:", "کمپیوٹر اور اس کے سافٹ ویئر کے ذریعے پڑھنا یا پڑھانا کہلاتا ہے:",
 ["computer-aided instruction (CAI)", "computer-aided design (CAD)", "electronic funds transfer (EFT)", "point of sale (POS)"], ["کمپیوٹر کی مدد سے تدریس ⟨(CAI)⟩", "کمپیوٹر کی مدد سے ڈیزائن ⟨(CAD)⟩", "برقی رقم کی منتقلی ⟨(EFT)⟩", "پوائنٹ آف سیل ⟨(POS)⟩"],
 "CAI uses computers to deliver lessons."),
("1.3", "medium", "Illegal copying and distribution of copyrighted software is called:", "کاپی رائٹ والے سافٹ ویئر کی غیر قانونی نقل اور تقسیم کہلاتی ہے:",
 ["software piracy", "data processing", "software testing", "debugging"], ["سافٹ ویئر پائریسی (چوری)", "ڈیٹا پروسیسنگ", "سافٹ ویئر ٹیسٹنگ", "ڈی بگنگ"],
 "Piracy is the unauthorised copying of software."),
("1.3", "medium", "A person who gains unauthorised access to another computer system is usually called a:", "جو شخص کسی دوسرے کے کمپیوٹر سسٹم تک بلا اجازت رسائی حاصل کرے وہ عموماً کہلاتا ہے:",
 ["hacker", "programmer", "data entry operator", "system analyst"], ["ہیکر", "پروگرامر", "ڈیٹا انٹری آپریٹر", "سسٹم اینالسٹ"],
 "Breaking into computer systems without permission is hacking."),
("1.4", "easy", "Output printed on paper is called:", "کاغذ پر چھپا ہوا آؤٹ پٹ کہلاتا ہے:",
 ["hardcopy", "softcopy", "firmware", "freeware"], ["ہارڈ کاپی", "سافٹ کاپی", "فرم ویئر", "فری ویئر"],
 "Printed, permanent output is hardcopy."),
("1.4", "easy", "Output displayed on a monitor screen is called:", "مانیٹر کی اسکرین پر دکھایا جانے والا آؤٹ پٹ کہلاتا ہے:",
 ["softcopy", "hardcopy", "printout", "carbon copy"], ["سافٹ کاپی", "ہارڈ کاپی", "پرنٹ آؤٹ", "کاربن کاپی"],
 "Screen output is temporary softcopy."),
("1.5", "easy", "The physical parts of a computer that can be seen and touched are called:", "کمپیوٹر کے وہ طبعی حصے جنہیں دیکھا اور چھوا جا سکے کہلاتے ہیں:",
 ["hardware", "software", "data", "programs"], ["ہارڈ ویئر", "سافٹ ویئر", "ڈیٹا", "پروگرام"],
 "Hardware is the physical equipment of a computer."),
("1.5", "medium", "A program written in a high-level language is converted into machine language by a:", "ہائی لیول زبان میں لکھے گئے پروگرام کو مشینی زبان میں کون تبدیل کرتا ہے؟",
 ["language translator", "device driver", "word processor", "web browser"], ["لینگویج ٹرانسلیٹر", "ڈیوائس ڈرائیور", "ورڈ پروسیسر", "ویب براؤزر"],
 "Compilers and interpreters translate high-level code into machine code."),
("1.6", "easy", "OCR stands for:", "⟨OCR⟩ سے مراد ہے:",
 ["Optical Character Recognition", "Optical Code Reader", "Output Character Recognition", "Optical Computer Reading"], ["⟨Optical Character Recognition⟩", "⟨Optical Code Reader⟩", "⟨Output Character Recognition⟩", "⟨Optical Computer Reading⟩"],
 "OCR = Optical Character Recognition."),
("1.6", "easy", "GUI stands for:", "⟨GUI⟩ سے مراد ہے:",
 ["Graphical User Interface", "General User Instruction", "Graphic Unit Interface", "Global User Interface"], ["⟨Graphical User Interface⟩", "⟨General User Instruction⟩", "⟨Graphic Unit Interface⟩", "⟨Global User Interface⟩"],
 "GUI = Graphical User Interface."),
("1.6", "medium", "SVGA stands for:", "⟨SVGA⟩ سے مراد ہے:",
 ["Super Video Graphics Array", "Standard Visual Graphics Adapter", "Super Visual Graphic Access", "System Video Graphics Area"], ["⟨Super Video Graphics Array⟩", "⟨Standard Visual Graphics Adapter⟩", "⟨Super Visual Graphic Access⟩", "⟨System Video Graphics Area⟩"],
 "SVGA = Super Video Graphics Array, an improved form of VGA."),
], SHORT=[
("1.1", "easy", "Define Information Technology. Name its two main components.", "انفارمیشن ٹیکنالوجی کی تعریف کیجیے۔ اس کے دو بنیادی اجزا کے نام لکھیے۔",
 "Information Technology (IT) is the use of computers and telecommunication equipment to collect, process, store, retrieve and transmit information. Its two main components are computer technology (hardware and software that process and store information) and communication technology (networks and devices that send information from one place to another)."),
("1.1", "easy", "Differentiate between data and information with an example.", "ڈیٹا اور معلومات میں فرق ایک مثال سے واضح کیجیے۔",
 "Data are raw, unorganised facts and figures, e.g. the marks of students in different subjects. Information is data that has been processed into a meaningful and useful form, e.g. a result sheet showing each student's total, percentage and grade. Data is the input of processing; information is its output."),
("1.2", "medium", "How is a bar code reader used in a superstore?", "سپر اسٹور میں بار کوڈ ریڈر کس طرح استعمال ہوتا ہے؟",
 "Each product carries a bar code (a pattern of dark bars and spaces that stands for a number). At the checkout the bar code reader shines light on it and reads the reflected pattern. The computer looks up the code in its database, shows the item's name and price, adds it to the customer's bill and reduces the stock record. This makes billing fast and accurate and keeps inventory up to date."),
("1.2", "medium", "Write three uses of information technology in banking.", "بینکاری میں انفارمیشن ٹیکنالوجی کے تین استعمال لکھیے۔",
 "(i) ATMs let customers withdraw cash and check balances at any time. (ii) Online and mobile banking allow funds transfer and bill payment from home. (iii) Computers keep customer accounts, calculate interest and process cheques quickly (e.g. MICR reading of cheques). Electronic funds transfer (EFT) also moves money between banks instantly."),
("1.2", "easy", "Give three uses of information technology in education.", "تعلیم میں انفارمیشن ٹیکنالوجی کے تین استعمال بیان کیجیے۔",
 "(i) Computer-aided instruction (CAI) and educational software help students learn at their own pace. (ii) Distance and online learning let students attend lectures and submit work over the Internet. (iii) Schools use computers for admissions, attendance, timetables and preparing results. Students also use the Internet for research."),
("1.3", "medium", "Describe any three abuses of information technology.", "انفارمیشن ٹیکنالوجی کے کوئی سے تین غلط استعمال بیان کیجیے۔",
 "(i) Software piracy: illegal copying and selling of copyrighted software. (ii) Hacking: unauthorised entry into computer systems to steal or damage data. (iii) Spreading computer viruses that destroy data. Other abuses include online fraud, identity theft and invasion of privacy by misusing personal data."),
("1.3", "medium", "What is meant by invasion of privacy in the context of IT?", "انفارمیشن ٹیکنالوجی کے حوالے سے پرائیویسی میں مداخلت سے کیا مراد ہے؟",
 "Organisations store large amounts of personal data such as names, addresses, phone numbers, bank and medical records. Invasion of privacy means collecting, using, selling or disclosing such personal information without the person's permission, e.g. leaking customer records or tracking someone's online activities. It can lead to fraud, harassment and loss of trust."),
("1.4", "easy", "Differentiate between hardcopy and softcopy.", "ہارڈ کاپی اور سافٹ کاپی میں فرق بیان کیجیے۔",
 "Hardcopy is output printed on paper or film by a printer or plotter; it is permanent, can be read without a computer and can be carried easily. Softcopy is output shown on a monitor or heard through speakers; it is temporary, needs a computer to view, but can be edited and sent electronically without paper."),
("1.4", "medium", "Name two hardcopy output devices and two softcopy output devices.", "دو ہارڈ کاپی آؤٹ پٹ آلات اور دو سافٹ کاپی آؤٹ پٹ آلات کے نام لکھیے۔",
 "Hardcopy output devices: printer (e.g. laser or dot-matrix printer) and plotter. Softcopy output devices: monitor (CRT or LCD) and speakers / multimedia projector. Hardcopy devices produce permanent output on paper; softcopy devices give temporary output."),
("1.5", "easy", "Differentiate between hardware and software.", "ہارڈ ویئر اور سافٹ ویئر میں فرق بیان کیجیے۔",
 "Hardware is the physical, touchable equipment of a computer, such as the keyboard, monitor, CPU, memory and printer. Software is a set of programs (instructions) that tells the hardware what to do, such as Windows, MS Word and antivirus programs; it cannot be touched. Hardware cannot work without software, and software needs hardware to run on."),
("1.6", "easy", "Write the full forms of: OCR, GUI, SVGA, CRT, BIOS.", "ان کے مکمل نام لکھیے: ⟨OCR، GUI، SVGA، CRT، BIOS⟩۔",
 "OCR — Optical Character Recognition.\n"
 "GUI — Graphical User Interface.\n"
 "SVGA — Super Video Graphics Array.\n"
 "CRT — Cathode Ray Tube.\n"
 "BIOS — Basic Input Output System."),
("1.6", "easy", "Write the full forms of: MICR, OMR, ALU, ROM, LAN, WWW.", "ان کے مکمل نام لکھیے: ⟨MICR، OMR، ALU، ROM، LAN، WWW⟩۔",
 "MICR — Magnetic Ink Character Recognition.\n"
 "OMR — Optical Mark Recognition (Reader).\n"
 "ALU — Arithmetic Logic Unit.\n"
 "ROM — Read Only Memory.\n"
 "LAN — Local Area Network.\n"
 "WWW — World Wide Web."),
], LONG=[
("1.2", "medium", "What is Information Technology? Describe its uses in any four fields of life.", "انفارمیشن ٹیکنالوجی کیا ہے؟ زندگی کے کوئی سے چار شعبوں میں اس کے استعمال بیان کیجیے۔",
 "Information Technology is the use of computer and communication technologies to collect, process, store and distribute information quickly and accurately.\n"
 "1. Education: computer-aided instruction, e-books and educational software; online and distance learning; schools keep student records, prepare timetables and results by computer; students search the Internet for research.\n"
 "2. Banking and business: ATMs, online banking and electronic funds transfer; computerised accounts, payroll and inventory; e-commerce lets firms sell products online; bar code readers at superstores speed up billing.\n"
 "3. Medicine: patient records are kept on computers; diagnostic equipment such as CT scan and MRI is computer-controlled; doctors use the Internet for consultation (telemedicine) and medical research.\n"
 "4. Communication: e-mail, video conferencing, mobile phones and social networks let people exchange messages instantly anywhere in the world.\n"
 "Other fields: engineering and design (CAD), entertainment, weather forecasting, offices and government (e-governance), and the defence sector."),
("1.3", "medium", "Discuss the abuses of information technology. How can they be prevented?", "انفارمیشن ٹیکنالوجی کے غلط استعمال پر بحث کیجیے۔ انہیں کیسے روکا جا سکتا ہے؟",
 "Abuses of IT:\n"
 "1. Software piracy: making and selling illegal copies of copyrighted software, which harms software developers.\n"
 "2. Hacking: breaking into computer systems without permission to steal, change or destroy data.\n"
 "3. Computer viruses: writing and spreading programs that damage data and software.\n"
 "4. Computer fraud and cyber crime: stealing money through fake online transactions, credit card fraud and identity theft.\n"
 "5. Invasion of privacy: misuse of personal data stored in databases.\n"
 "6. Spreading false or harmful material on the Internet, and misuse of social media.\n"
 "Prevention:\n"
 "• Use strong passwords and user authentication; keep passwords secret.\n"
 "• Install and update antivirus software and firewalls.\n"
 "• Buy licensed software and respect copyright laws.\n"
 "• Encrypt sensitive data and take regular backups.\n"
 "• Governments should enforce cyber-crime laws (in Pakistan, the Prevention of Electronic Crimes Act 2016).\n"
 "• Educate users about ethical use of computers."),
("1.4", "easy", "Define data, information and information technology. Explain hardcopy and softcopy with examples of the devices that produce them.", "ڈیٹا، معلومات اور انفارمیشن ٹیکنالوجی کی تعریف کیجیے۔ ہارڈ کاپی اور سافٹ کاپی کی وضاحت انہیں تیار کرنے والے آلات کی مثالوں سے کیجیے۔",
 "Data: raw facts and figures, such as numbers, names or marks, that have not been processed.\n"
 "Information: processed, organised and meaningful data that helps in decision making, e.g. a mark sheet with totals and grades.\n"
 "Information Technology: the use of computers and telecommunication to collect, process, store and transmit information.\n"
 "Hardcopy: output that is printed on paper (or film). It is permanent and can be read without a computer, but it cannot be edited and uses paper. Devices: printers (dot-matrix, inkjet, laser) and plotters.\n"
 "Softcopy: output shown on a screen or produced as sound. It is temporary and needs a computer or display to view, but it can be edited, stored and sent electronically. Devices: monitors (CRT, LCD/LED), multimedia projectors and speakers.\n"
 "Comparison: hardcopy is permanent and portable, softcopy is temporary but flexible and paper-free."),
])

# ───────────────────────── Unit 2: Input and Output Devices ─────────────────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The most commonly used input device for entering text is the:", "متن داخل کرنے کے لیے سب سے زیادہ استعمال ہونے والا ان پٹ آلہ ہے:",
 ["keyboard", "monitor", "printer", "plotter"], ["کی بورڈ", "مانیٹر", "پرنٹر", "پلاٹر"],
 "The keyboard is the standard text-input device."),
("2.1", "easy", "Keys F1 to F12 on a keyboard are called:", "کی بورڈ پر ⟨F1⟩ سے ⟨F12⟩ تک کی کیز کہلاتی ہیں:",
 ["function keys", "cursor keys", "numeric keys", "alphabet keys"], ["فنکشن کیز", "کرسر کیز", "عددی کیز", "حروفِ تہجی کی کیز"],
 "F1–F12 are programmable function keys."),
("2.1", "easy", "A pointing device that is moved on a flat surface to control a pointer on the screen is the:", "جو پوائنٹنگ آلہ ہموار سطح پر حرکت دے کر اسکرین پر پوائنٹر کو کنٹرول کرتا ہے وہ ہے:",
 ["mouse", "plotter", "scanner", "speaker"], ["ماؤس", "پلاٹر", "اسکینر", "اسپیکر"],
 "A mouse moves the on-screen pointer."),
("2.2", "medium", "Software that converts a scanned image of printed text into editable text uses:", "جو سافٹ ویئر چھپے ہوئے متن کی اسکین شدہ تصویر کو قابلِ ترمیم متن میں بدلتا ہے وہ استعمال کرتا ہے:",
 ["OCR", "MICR", "CAD", "GUI"], ["⟨OCR⟩", "⟨MICR⟩", "⟨CAD⟩", "⟨GUI⟩"],
 "Optical Character Recognition turns images of characters into text."),
("2.2", "medium", "The device used by banks to read the special magnetic-ink numbers printed on cheques is:", "بینک چیک پر مقناطیسی روشنائی سے چھپے خاص اعداد پڑھنے کے لیے جو آلہ استعمال کرتے ہیں وہ ہے:",
 ["MICR reader", "OMR reader", "bar code reader", "plotter"], ["⟨MICR⟩ ریڈر", "⟨OMR⟩ ریڈر", "بار کوڈ ریڈر", "پلاٹر"],
 "Magnetic Ink Character Recognition reads cheque numbers."),
("2.2", "easy", "A scanner that is moved by hand over a page is called a:", "جو اسکینر ہاتھ سے صفحے پر پھیرا جائے وہ کہلاتا ہے:",
 ["hand-held scanner", "flatbed scanner", "drum scanner", "sheet-fed plotter"], ["ہینڈ ہیلڈ اسکینر", "فلیٹ بیڈ اسکینر", "ڈرم اسکینر", "شیٹ فیڈ پلاٹر"],
 "Hand-held scanners are dragged across the document."),
("2.2", "easy", "MCQ answer sheets filled with pencil marks are checked automatically by:", "پنسل کے نشانات والی ⟨MCQ⟩ جوابی کاپیاں خودکار طور پر کس سے جانچی جاتی ہیں؟",
 ["OMR", "MICR", "plotter", "light pen"], ["⟨OMR⟩", "⟨MICR⟩", "پلاٹر", "لائٹ پین"],
 "Optical Mark Recognition senses marks at fixed positions."),
("2.3", "easy", "Which one of the following is an impact printer?", "درج ذیل میں سے کون سا امپیکٹ پرنٹر ہے؟",
 ["Dot-matrix printer", "Laser printer", "Inkjet printer", "Thermal printer"], ["ڈاٹ میٹرکس پرنٹر", "لیزر پرنٹر", "انک جیٹ پرنٹر", "تھرمل پرنٹر"],
 "A dot-matrix printer strikes pins against an inked ribbon."),
("2.3", "medium", "Which printer works like a photocopier, using a drum and toner?", "کون سا پرنٹر فوٹو کاپی مشین کی طرح ڈرم اور ٹونر سے کام کرتا ہے؟",
 ["Laser printer", "Daisy-wheel printer", "Dot-matrix printer", "Line printer"], ["لیزر پرنٹر", "ڈیزی وہیل پرنٹر", "ڈاٹ میٹرکس پرنٹر", "لائن پرنٹر"],
 "A laser printer charges a drum, attracts toner and fuses it onto paper."),
("2.3", "easy", "Large engineering drawings, maps and building plans are best produced on a:", "انجینئرنگ کی بڑی ڈرائنگز، نقشے اور عمارتوں کے پلان بہترین طور پر کس پر تیار ہوتے ہیں؟",
 ["plotter", "dot-matrix printer", "scanner", "monitor"], ["پلاٹر", "ڈاٹ میٹرکس پرنٹر", "اسکینر", "مانیٹر"],
 "Plotters draw large, accurate line drawings with pens."),
("2.4", "easy", "CRT in CRT monitor stands for:", "⟨CRT⟩ مانیٹر میں ⟨CRT⟩ سے مراد ہے:",
 ["Cathode Ray Tube", "Colour Resolution Technology", "Central Ray Terminal", "Computer Refresh Tube"], ["⟨Cathode Ray Tube⟩", "⟨Colour Resolution Technology⟩", "⟨Central Ray Terminal⟩", "⟨Computer Refresh Tube⟩"],
 "A CRT monitor uses an electron beam in a cathode ray tube."),
("2.4", "medium", "The smallest dot of light on a monitor screen that forms an image is called a:", "مانیٹر کی اسکرین پر تصویر بنانے والا روشنی کا سب سے چھوٹا نقطہ کہلاتا ہے:",
 ["pixel", "byte", "track", "sector"], ["پکسل", "بائٹ", "ٹریک", "سیکٹر"],
 "A pixel (picture element) is the smallest unit of a screen image."),
("2.4", "medium", "A standard SVGA display has a resolution of at least:", "ایک معیاری ⟨SVGA⟩ ڈسپلے کی ریزولیوشن کم از کم ہوتی ہے:",
 ["800 × 600 pixels", "640 × 480 pixels", "320 × 200 pixels", "80 × 25 pixels"], ["⟨800 × 600⟩ پکسل", "⟨640 × 480⟩ پکسل", "⟨320 × 200⟩ پکسل", "⟨80 × 25⟩ پکسل"],
 "VGA is 640 × 480; Super VGA starts at 800 × 600."),
], SHORT=[
("2.1", "easy", "Describe the main groups of keys on a computer keyboard.", "کمپیوٹر کی بورڈ پر کیز کے بنیادی گروپ بیان کیجیے۔",
 "(i) Alphanumeric (typing) keys: letters, digits and symbols, with Space, Enter, Shift and Backspace. (ii) Function keys F1–F12 that perform special tasks set by programs. (iii) Cursor-control keys: arrow keys, Home, End, Page Up, Page Down. (iv) Numeric keypad for fast entry of numbers. (v) Special/modifier keys such as Ctrl, Alt, Esc, Delete and Insert."),
("2.1", "easy", "What is a mouse? Describe its common operations.", "ماؤس کیا ہے؟ اس کے عام افعال بیان کیجیے۔",
 "A mouse is a pointing input device that is moved on a flat surface to move a pointer on the screen. Common operations: (i) click — press and release the left button to select an item; (ii) double-click — press twice quickly to open a file or program; (iii) right-click — opens a shortcut menu; (iv) drag and drop — hold the button while moving to move an item. Types include mechanical (ball), optical and wireless mice."),
("2.2", "medium", "What is a scanner? Name its types.", "اسکینر کیا ہے؟ اس کی اقسام کے نام لکھیے۔",
 "A scanner is an input device that converts pictures, photographs or printed documents on paper into digital images that a computer can store, display and edit. Types: (i) flatbed scanner, where the page is placed on a glass plate; (ii) hand-held scanner, which is moved by hand over the page; (iii) sheet-fed scanner, which pulls pages through rollers; (iv) drum scanner, used for very high quality images."),
("2.2", "medium", "What is OCR? Write two of its uses.", "⟨OCR⟩ کیا ہے؟ اس کے دو استعمال لکھیے۔",
 "OCR (Optical Character Recognition) is a technology in which a scanner reads printed or typed characters and software recognises their shapes and converts them into editable text that can be used in a word processor. Uses: (i) converting printed books and documents into editable digital text; (ii) reading utility bills, passports and forms automatically, saving data-entry time."),
("2.2", "medium", "Differentiate between OCR and OMR.", "⟨OCR⟩ اور ⟨OMR⟩ میں فرق بیان کیجیے۔",
 "OCR (Optical Character Recognition) reads the shapes of printed or typed characters and converts them into editable text. OMR (Optical Mark Recognition) only detects the presence or absence of pencil or pen marks in fixed positions on a form; it is used for marking MCQ answer sheets, surveys and ballot papers. OCR understands characters; OMR only senses marks."),
("2.2", "medium", "What is MICR? Where is it used and why?", "⟨MICR⟩ کیا ہے؟ یہ کہاں اور کیوں استعمال ہوتا ہے؟",
 "MICR (Magnetic Ink Character Recognition) is an input method in which characters printed with special ink containing iron oxide are magnetised and read by an MICR reader. It is used mainly by banks to read the cheque number, bank/branch code and account number printed at the bottom of cheques. It is fast and accurate, and the characters can be read even if stamped or written over, which helps prevent forgery."),
("2.3", "easy", "Differentiate between impact and non-impact printers with examples.", "امپیکٹ اور نان امپیکٹ پرنٹرز میں مثالوں کے ساتھ فرق بیان کیجیے۔",
 "Impact printers print by physically striking a print head or hammer against an inked ribbon and the paper. They are noisy, slower, can print carbon copies; e.g. dot-matrix, daisy-wheel and line printers. Non-impact printers form characters without striking the paper, using ink spray, laser and toner, or heat. They are quiet, faster and give better quality; e.g. inkjet, laser and thermal printers."),
("2.3", "medium", "What is a plotter? Name its two types.", "پلاٹر کیا ہے؟ اس کی دو اقسام کے نام لکھیے۔",
 "A plotter is a hardcopy output device that draws high-quality line drawings, graphs, maps and engineering or architectural designs on large sheets of paper, usually with pens. Types: (i) flatbed plotter, in which the paper lies flat and the pens move over it; (ii) drum plotter, in which the paper is wrapped on a rotating drum while the pens move across it."),
("2.3", "medium", "How does an inkjet printer work?", "انک جیٹ پرنٹر کیسے کام کرتا ہے؟",
 "An inkjet printer is a non-impact printer. Its print head has many tiny nozzles that spray very small droplets of ink onto the paper as the head moves across the page, forming characters and images out of dots. Colour inkjet printers use cyan, magenta, yellow and black ink cartridges. They are quiet and cheap to buy and give good colour output, but ink is costly."),
("2.4", "medium", "Differentiate between CRT and flat-panel (LCD) monitors.", "⟨CRT⟩ اور فلیٹ پینل ⟨(LCD)⟩ مانیٹرز میں فرق بیان کیجیے۔",
 "A CRT monitor uses a cathode ray tube in which an electron gun fires beams onto a phosphor-coated screen; it is large, heavy, uses more power and emits more heat. An LCD (flat-panel) monitor uses liquid crystals between glass plates lit from behind; it is thin, light, uses less power and gives less screen flicker, so it has replaced CRT monitors."),
("2.4", "medium", "What is meant by the resolution of a monitor? What are VGA and SVGA?", "مانیٹر کی ریزولیوشن سے کیا مراد ہے؟ ⟨VGA⟩ اور ⟨SVGA⟩ کیا ہیں؟",
 "Resolution is the number of pixels a monitor displays horizontally and vertically, e.g. 1024 × 768; higher resolution gives a sharper image. VGA (Video Graphics Array) is a display standard of 640 × 480 pixels with 16 colours (256 at lower resolution). SVGA (Super VGA) is an improved standard starting at 800 × 600 pixels with many more colours."),
], LONG=[
("2.2", "medium", "What are input devices? Explain keyboard, scanner, OCR and bar code reader.", "ان پٹ آلات کیا ہیں؟ کی بورڈ، اسکینر، ⟨OCR⟩ اور بار کوڈ ریڈر کی وضاحت کیجیے۔",
 "Input devices are hardware used to enter data and instructions into the computer, e.g. keyboard, mouse, scanner, microphone.\n"
 "1. Keyboard: the main text-input device. It has alphanumeric keys, function keys (F1–F12), cursor-control keys, a numeric keypad and special keys (Ctrl, Alt, Esc, Enter). Pressing a key sends a code for that character to the computer.\n"
 "2. Scanner: converts printed text, pictures and photographs into digital images. Light is reflected from the page and sensed by light-sensitive cells. Types: flatbed, hand-held, sheet-fed and drum scanners.\n"
 "3. OCR (Optical Character Recognition): a scanner with OCR software reads printed or typed characters and converts them into editable text, so documents need not be retyped. Used for digitising books, reading bills and passports.\n"
 "4. Bar code reader: reads bar codes (patterns of thick and thin bars representing a number) printed on products. It shines light on the code and senses the reflected pattern; the computer finds the product's name and price in its database. Used in superstores, libraries and warehouses for fast, accurate billing and stock control."),
("2.3", "medium", "What is a printer? Differentiate between impact and non-impact printers and explain any two printers of each type.", "پرنٹر کیا ہے؟ امپیکٹ اور نان امپیکٹ پرنٹرز میں فرق بیان کیجیے اور ہر قسم کے کوئی سے دو پرنٹرز کی وضاحت کیجیے۔",
 "A printer is an output device that produces hardcopy (text and graphics) on paper.\n"
 "Impact printers strike the paper through an inked ribbon; they are noisy, slower, can make carbon copies. Non-impact printers form images without striking; they are quiet, faster and give higher quality.\n"
 "Impact printers:\n"
 "1. Dot-matrix printer: its print head has 9 or 24 pins that strike the ribbon to form characters out of dots. Cheap to run; used for multi-part forms and bills.\n"
 "2. Daisy-wheel printer: has a wheel with fully formed characters on its 'petals'; a hammer strikes the required character. Letter-quality text but slow, no graphics.\n"
 "(Line printers print a whole line at a time and are used with large computers.)\n"
 "Non-impact printers:\n"
 "1. Inkjet printer: sprays tiny droplets of ink from nozzles onto paper; good colour quality, low purchase cost.\n"
 "2. Laser printer: a laser beam draws the page image on a charged drum, toner powder sticks to the charged areas and is fused onto paper by heat. Fast, very high quality, quiet.\n"
 "(Thermal printers use heat on special paper, e.g. in cash registers.)"),
("2.4", "medium", "Explain monitors and plotters as output devices. Describe CRT monitors and the VGA/SVGA display standards.", "مانیٹر اور پلاٹر کی بطور آؤٹ پٹ آلات وضاحت کیجیے۔ ⟨CRT⟩ مانیٹر اور ⟨VGA/SVGA⟩ ڈسپلے معیارات بیان کیجیے۔",
 "Monitor: the main softcopy output device that displays text, graphics and video on a screen. The image is made of pixels; resolution is the number of pixels across and down.\n"
 "CRT monitor: contains a cathode ray tube. An electron gun at the back fires beams of electrons that are deflected to scan the screen line by line. The inside of the screen is coated with phosphor that glows where the beam strikes. Colour CRTs use three guns (red, green, blue). CRTs are bulky, heavy and use more power; flat-panel LCD/LED monitors have largely replaced them.\n"
 "Display standards: VGA (Video Graphics Array) gives 640 × 480 pixels with 16 colours; SVGA (Super VGA) gives 800 × 600 pixels and more (e.g. 1024 × 768) with thousands to millions of colours. XGA and higher standards give even greater resolution.\n"
 "Plotter: a hardcopy output device that draws precise line drawings on large paper with pens. Flatbed plotters keep paper flat while the pen moves; drum plotters roll the paper on a drum. Plotters are used by engineers and architects for building plans, maps, charts and CAD designs that are too large for ordinary printers."),
])

# ───────────────────────── Unit 3: Central Processing Unit ─────────────────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The part of the CPU that performs arithmetic and logical operations is the:", "سی پی یو کا وہ حصہ جو حسابی اور منطقی عمل انجام دیتا ہے:",
 ["ALU", "control unit", "register file only", "address bus"], ["⟨ALU⟩", "کنٹرول یونٹ", "صرف رجسٹر فائل", "ایڈریس بس"],
 "The Arithmetic Logic Unit carries out calculations and comparisons."),
("3.1", "easy", "The part of the CPU that directs and coordinates all other units of the computer is the:", "سی پی یو کا وہ حصہ جو کمپیوٹر کے دیگر تمام یونٹس کی رہنمائی اور ہم آہنگی کرتا ہے:",
 ["control unit", "ALU", "hard disk", "data bus"], ["کنٹرول یونٹ", "⟨ALU⟩", "ہارڈ ڈسک", "ڈیٹا بس"],
 "The CU decodes instructions and issues control signals."),
("3.1", "medium", "Comparing two numbers to see which is larger is an example of a/an:", "دو اعداد کا موازنہ کر کے یہ دیکھنا کہ کون سا بڑا ہے مثال ہے:",
 ["logical operation", "input operation", "storage operation", "output operation"], ["منطقی عمل کی", "ان پٹ عمل کی", "اسٹوریج عمل کی", "آؤٹ پٹ عمل کی"],
 "Comparisons are logical operations done in the ALU."),
("3.2", "easy", "The register that holds the address of the next instruction to be executed is the:", "جو رجسٹر اگلی انجام دی جانے والی ہدایت کا پتہ رکھتا ہے وہ ہے:",
 ["program counter", "accumulator", "instruction register", "memory buffer register"], ["پروگرام کاؤنٹر", "ایکومولیٹر", "انسٹرکشن رجسٹر", "میموری بفر رجسٹر"],
 "The PC points to the next instruction."),
("3.2", "medium", "The register that holds the instruction currently being decoded and executed is the:", "جو رجسٹر اس وقت ڈی کوڈ اور انجام دی جانے والی ہدایت رکھتا ہے وہ ہے:",
 ["instruction register", "program counter", "memory address register", "stack pointer"], ["انسٹرکشن رجسٹر", "پروگرام کاؤنٹر", "میموری ایڈریس رجسٹر", "اسٹیک پوائنٹر"],
 "The IR keeps the current instruction for the control unit."),
("3.2", "medium", "The register that commonly stores the results of ALU operations is the:", "جو رجسٹر عموماً ⟨ALU⟩ کے عمل کے نتائج محفوظ کرتا ہے وہ ہے:",
 ["accumulator", "program counter", "memory address register", "instruction register"], ["ایکومولیٹر", "پروگرام کاؤنٹر", "میموری ایڈریس رجسٹر", "انسٹرکشن رجسٹر"],
 "The accumulator holds intermediate and final ALU results."),
("3.3", "easy", "The bus that carries data in both directions between the CPU and memory is the:", "جو بس سی پی یو اور میموری کے درمیان دونوں سمتوں میں ڈیٹا لے جاتی ہے وہ ہے:",
 ["data bus", "address bus", "control bus", "power bus"], ["ڈیٹا بس", "ایڈریس بس", "کنٹرول بس", "پاور بس"],
 "The data bus is bidirectional."),
("3.3", "medium", "The address bus is:", "ایڈریس بس ہوتی ہے:",
 ["unidirectional", "bidirectional", "used only for printing", "a type of register"], ["یک سمتی", "دو سمتی", "صرف پرنٹنگ کے لیے", "رجسٹر کی ایک قسم"],
 "Addresses travel only from the CPU to memory and devices."),
("3.3", "hard", "A CPU with a 16-bit address bus can address at most:", "⟨16-bit⟩ ایڈریس بس والا سی پی یو زیادہ سے زیادہ کتنے میموری مقامات کو ایڈریس کر سکتا ہے؟",
 ["65,536 locations", "16 locations", "256 locations", "1,048,576 locations"], ["⟨65,536⟩ مقامات", "⟨16⟩ مقامات", "⟨256⟩ مقامات", "⟨1,048,576⟩ مقامات"],
 "2¹⁶ = 65,536 distinct addresses."),
("3.4", "easy", "The correct order of the machine cycle is:", "مشین سائیکل کی درست ترتیب ہے:",
 ["fetch, decode, execute", "execute, fetch, decode", "decode, execute, fetch", "fetch, execute, decode"], ["فیچ، ڈی کوڈ، ایگزیکیوٹ", "ایگزیکیوٹ، فیچ، ڈی کوڈ", "ڈی کوڈ، ایگزیکیوٹ، فیچ", "فیچ، ایگزیکیوٹ، ڈی کوڈ"],
 "An instruction is fetched, then decoded, then executed."),
], SHORT=[
("3.1", "easy", "What is the CPU? Name its main parts.", "سی پی یو کیا ہے؟ اس کے بنیادی حصوں کے نام لکھیے۔",
 "The CPU (Central Processing Unit) is the 'brain' of the computer that interprets and executes program instructions and controls all other parts. Its main parts are: (i) the Arithmetic Logic Unit (ALU), which performs calculations and comparisons; (ii) the Control Unit (CU), which fetches and decodes instructions and directs the other units; (iii) registers, small high-speed storage locations inside the CPU."),
("3.1", "medium", "Describe the functions of the Arithmetic Logic Unit.", "ارتھمیٹک لاجک یونٹ کے افعال بیان کیجیے۔",
 "The ALU performs (i) arithmetic operations: addition, subtraction, multiplication and division; (ii) logical operations: comparisons such as equal to, greater than and less than, and logical AND, OR, NOT. It takes operands from registers, performs the operation as directed by the control unit, and places the result in a register such as the accumulator; it also sets flags (e.g. zero, carry)."),
("3.1", "medium", "Write the functions of the Control Unit.", "کنٹرول یونٹ کے افعال لکھیے۔",
 "(i) It fetches instructions from main memory one by one. (ii) It decodes (interprets) each instruction to find what operation is required. (iii) It sends control signals to the ALU, memory and input/output devices so that the instruction is executed. (iv) It controls the timing and flow of data between the CPU, memory and other devices. It does not itself process data."),
("3.2", "medium", "What are registers? Name any four registers.", "رجسٹر کیا ہیں؟ کوئی سے چار رجسٹرز کے نام لکھیے۔",
 "Registers are small, very fast storage locations inside the CPU that temporarily hold data, instructions and addresses during processing. Examples: (i) Program Counter (PC): address of the next instruction; (ii) Instruction Register (IR): the current instruction; (iii) Memory Address Register (MAR): address of the memory location being accessed; (iv) Memory Buffer/Data Register (MBR/MDR): data read from or written to memory; also the Accumulator (AC)."),
("3.2", "medium", "Differentiate between MAR and MBR.", "⟨MAR⟩ اور ⟨MBR⟩ میں فرق بیان کیجیے۔",
 "The Memory Address Register (MAR) holds the address of the memory location that is to be read from or written to; it is connected to the address bus. The Memory Buffer Register (MBR, also called MDR) holds the actual data or instruction that has just been read from memory or is about to be written to memory; it is connected to the data bus."),
("3.3", "easy", "What is a bus? Name its types.", "بس کیا ہے؟ اس کی اقسام کے نام لکھیے۔",
 "A bus is a set of parallel electrical lines (wires) that carries signals between the CPU, memory and input/output devices. Types: (i) data bus, which carries data and instructions in both directions; (ii) address bus, which carries memory or device addresses from the CPU (one direction); (iii) control bus, which carries control and timing signals such as memory read, memory write and interrupt."),
("3.3", "medium", "Why is the address bus unidirectional while the data bus is bidirectional?", "ایڈریس بس یک سمتی جبکہ ڈیٹا بس دو سمتی کیوں ہوتی ہے؟",
 "Only the CPU decides which memory location or device it wants to use, so addresses always travel from the CPU to memory and devices; hence the address bus is unidirectional. Data, however, must move both ways: from memory or input devices to the CPU when reading, and from the CPU to memory or output devices when writing; hence the data bus is bidirectional."),
("3.4", "medium", "What is meant by the fetch-execute cycle?", "فیچ ایگزیکیوٹ سائیکل سے کیا مراد ہے؟",
 "The fetch-execute (machine or instruction) cycle is the basic sequence of steps the CPU repeats for every instruction: (i) fetch: the instruction at the address in the program counter is brought from memory into the instruction register and the PC is incremented; (ii) decode: the control unit interprets the instruction; (iii) execute: the operation is performed (e.g. by the ALU) and the result stored. The cycle then repeats for the next instruction."),
("3.4", "hard", "If a CPU executes one instruction every 2 nanoseconds, how many instructions can it execute in one second?", "اگر ایک سی پی یو ہر ⟨2⟩ نینو سیکنڈ میں ایک ہدایت انجام دے تو ایک سیکنڈ میں کتنی ہدایات انجام دے سکتا ہے؟",
 "Time per instruction = 2 ns = 2 × 10⁻⁹ s. Instructions per second = 1 ÷ (2 × 10⁻⁹) = 5 × 10⁸ = 500,000,000 instructions per second (500 MIPS)."),
], LONG=[
("3.1", "medium", "What is the Central Processing Unit? Explain the functions of its ALU, control unit and registers.", "سنٹرل پروسیسنگ یونٹ کیا ہے؟ اس کے ⟨ALU⟩، کنٹرول یونٹ اور رجسٹرز کے افعال کی وضاحت کیجیے۔",
 "The CPU is the main processing part of the computer. It carries out the instructions of programs and controls all other devices. In a microcomputer it is a single chip called the microprocessor. It has three main parts:\n"
 "1. Arithmetic Logic Unit (ALU): performs arithmetic operations (+, −, ×, ÷) and logical operations (comparisons such as =, <, > and logic AND, OR, NOT). It receives data from registers, processes it under the direction of the control unit and stores results in the accumulator or other registers.\n"
 "2. Control Unit (CU): manages the whole computer. It fetches instructions from memory, decodes them, and generates control and timing signals that tell the ALU, memory and I/O devices what to do and when. It controls the flow of data on the buses.\n"
 "3. Registers: very fast, small storage locations inside the CPU used during processing. Important registers: Program Counter (address of next instruction), Instruction Register (current instruction), Memory Address Register, Memory Buffer Register, Accumulator (results) and general-purpose registers.\n"
 "The CPU is connected with main memory and I/O devices by the system bus (data, address and control buses). Its speed is measured in hertz (e.g. GHz)."),
("3.2", "medium", "What are registers? Describe the different types of registers used in a CPU.", "رجسٹر کیا ہیں؟ سی پی یو میں استعمال ہونے والے مختلف رجسٹرز بیان کیجیے۔",
 "Registers are high-speed storage cells built inside the CPU. They hold data, instructions and addresses that the CPU is working on at the moment. They are much faster than main memory but very few in number; their size (e.g. 32-bit or 64-bit) is related to the word size of the processor.\n"
 "Types:\n"
 "1. Program Counter (PC): holds the address of the next instruction to be fetched; incremented after each fetch or changed by jump instructions.\n"
 "2. Instruction Register (IR): holds the instruction currently being decoded and executed.\n"
 "3. Memory Address Register (MAR): holds the address of the memory location to be read or written; connected to the address bus.\n"
 "4. Memory Buffer (Data) Register (MBR/MDR): holds the data or instruction read from or to be written into memory; connected to the data bus.\n"
 "5. Accumulator (AC): holds one operand and the result of ALU operations.\n"
 "6. General-purpose registers: used by programs to store temporary data and intermediate results.\n"
 "7. Special registers such as the status/flag register (zero, carry, sign flags) and the stack pointer.\n"
 "Registers may also be grouped as user-visible registers (usable by programmers) and control and status registers (used by the CU)."),
("3.3", "medium", "What is a system bus? Explain the data bus, address bus and control bus with a diagram description.", "سسٹم بس کیا ہے؟ ڈیٹا بس، ایڈریس بس اور کنٹرول بس کی وضاحت خاکے کی تفصیل کے ساتھ کیجیے۔",
 "A bus is a group of parallel wires that carries signals between components. The system bus connects the CPU with main memory and I/O devices. Diagram: the CPU, memory and I/O modules are drawn as boxes, all connected to three horizontal lines labelled data bus, address bus and control bus; arrows on the data bus point both ways, on the address bus only away from the CPU.\n"
 "1. Data bus: carries data and instructions between the CPU, memory and I/O devices. It is bidirectional. Its width (8, 16, 32, 64 lines) is the number of bits moved at one time; a wider data bus gives faster transfer.\n"
 "2. Address bus: carries the address of the memory location or I/O device the CPU wants to access. It is unidirectional (from the CPU). Its width fixes the maximum memory that can be addressed: n lines address 2ⁿ locations, e.g. 16 lines → 65,536 locations, 32 lines → about 4 GB.\n"
 "3. Control bus: carries control and timing signals from the control unit, e.g. memory read, memory write, I/O read/write, clock, interrupt request and reset, and status signals back to the CPU.\n"
 "Working example: to read memory, the CPU places the address on the address bus, sends a 'memory read' signal on the control bus, and memory returns the data on the data bus."),
("3.4", "hard", "Explain the fetch-execute cycle with the help of a diagram.", "خاکے کی مدد سے فیچ ایگزیکیوٹ سائیکل کی وضاحت کیجیے۔",
 "The fetch-execute cycle (instruction cycle) is the process by which the CPU carries out each instruction of a program stored in memory. It is repeated continuously from the time the computer is switched on.\n"
 "Diagram: a circle (loop) with arrows: Start → Fetch instruction → Decode instruction → Fetch operands (if needed) → Execute → Store result → back to Fetch (next instruction); a branch leaves the loop at Halt.\n"
 "Steps:\n"
 "1. Fetch: the address in the Program Counter (PC) is copied to the MAR. A memory-read signal is sent on the control bus; the instruction at that address comes over the data bus into the MBR and is copied into the Instruction Register (IR). The PC is incremented to point to the next instruction.\n"
 "2. Decode: the control unit examines the operation code in the IR to find which operation is required and which operands are needed.\n"
 "3. Fetch operands: if the instruction needs data from memory, its address is put in the MAR and the data is read into the MBR / registers.\n"
 "4. Execute: the control unit sends signals to the ALU or other units; the operation (e.g. add, compare, move, jump) is performed. A jump instruction loads a new address into the PC.\n"
 "5. Store: the result is placed in the accumulator/register or written back to memory.\n"
 "The cycle then starts again with the next instruction until a halt instruction is reached. The time for one cycle is called the machine cycle time."),
])

# ───────────────────────── Unit 4: Memory and Storage ─────────────────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Which memory is volatile?", "کون سی میموری عارضی (وولاٹائل) ہے؟",
 ["RAM", "ROM", "Hard disk", "CD-ROM"], ["⟨RAM⟩", "⟨ROM⟩", "ہارڈ ڈسک", "⟨CD-ROM⟩"],
 "RAM loses its contents when power is switched off."),
("4.1", "easy", "The contents of ROM:", "⟨ROM⟩ کا مواد:",
 ["remain when power is switched off", "are lost when power is switched off", "change every second", "can be written by every program"], ["بجلی بند ہونے پر بھی برقرار رہتا ہے", "بجلی بند ہونے پر ختم ہو جاتا ہے", "ہر سیکنڈ بدلتا ہے", "ہر پروگرام لکھ سکتا ہے"],
 "ROM is non-volatile read-only memory."),
("4.1", "medium", "The type of ROM that can be erased with ultraviolet light and reprogrammed is:", "جس قسم کی ⟨ROM⟩ کو بالائے بنفشی شعاعوں سے مٹا کر دوبارہ پروگرام کیا جا سکے وہ ہے:",
 ["EPROM", "PROM", "SRAM", "DRAM"], ["⟨EPROM⟩", "⟨PROM⟩", "⟨SRAM⟩", "⟨DRAM⟩"],
 "Erasable PROM is wiped by UV light."),
("4.1", "medium", "Very fast memory placed between the CPU and main memory is called:", "سی پی یو اور مین میموری کے درمیان رکھی گئی بہت تیز میموری کہلاتی ہے:",
 ["cache memory", "virtual memory", "secondary memory", "optical memory"], ["کیش میموری", "ورچوئل میموری", "ثانوی میموری", "آپٹیکل میموری"],
 "Cache holds frequently used data close to the CPU."),
("4.2", "easy", "Which one of the following is a secondary storage device?", "درج ذیل میں سے کون سا ثانوی اسٹوریج آلہ ہے؟",
 ["Hard disk", "RAM", "Cache", "Register"], ["ہارڈ ڈسک", "⟨RAM⟩", "کیش", "رجسٹر"],
 "Hard disks store data permanently outside main memory."),
("4.3", "easy", "Concentric circles on the surface of a magnetic disk are called:", "مقناطیسی ڈسک کی سطح پر ہم مرکز دائرے کہلاتے ہیں:",
 ["tracks", "sectors", "cylinders", "pixels"], ["ٹریک", "سیکٹر", "سلنڈر", "پکسل"],
 "Data is recorded along concentric tracks."),
("4.3", "medium", "Magnetic tape allows data to be accessed only:", "مقناطیسی ٹیپ پر ڈیٹا تک رسائی صرف ممکن ہے:",
 ["sequentially", "randomly", "directly by address", "in parallel"], ["ترتیب وار (سیکوینشل)", "بے ترتیب (رینڈم)", "براہِ راست پتے سے", "متوازی طور پر"],
 "Tape must be wound to reach a record, so access is sequential."),
("4.4", "easy", "Data on a CD is read by using a:", "سی ڈی پر ڈیٹا کس کے ذریعے پڑھا جاتا ہے؟",
 ["laser beam", "magnetic head", "electron gun", "print head"], ["لیزر شعاع", "مقناطیسی ہیڈ", "الیکٹران گن", "پرنٹ ہیڈ"],
 "Optical discs are read with a laser."),
("4.4", "medium", "The approximate capacity of a standard single-layer DVD is:", "ایک معیاری سنگل لیئر ⟨DVD⟩ کی گنجائش تقریباً ہوتی ہے:",
 ["4.7 GB", "700 MB", "1.44 MB", "25 GB"], ["⟨4.7 GB⟩", "⟨700 MB⟩", "⟨1.44 MB⟩", "⟨25 GB⟩"],
 "A single-layer DVD holds about 4.7 GB."),
("4.4", "easy", "A USB flash drive stores data using:", "⟨USB⟩ فلیش ڈرائیو ڈیٹا کس کے ذریعے محفوظ کرتی ہے؟",
 ["flash memory chips", "magnetic tape", "a laser and pits", "a phosphor screen"], ["فلیش میموری چپس", "مقناطیسی ٹیپ", "لیزر اور گڑھوں (پِٹس)", "فاسفر اسکرین"],
 "Flash drives use non-volatile flash memory with no moving parts."),
("4.5", "medium", "BIOS is stored in:", "⟨BIOS⟩ کہاں محفوظ ہوتا ہے؟",
 ["ROM (flash memory) on the motherboard", "the hard disk only", "RAM", "a CD-ROM"], ["مدر بورڈ پر ⟨ROM⟩ (فلیش میموری) میں", "صرف ہارڈ ڈسک میں", "⟨RAM⟩ میں", "⟨CD-ROM⟩ میں"],
 "BIOS must survive power-off, so it is kept in non-volatile ROM."),
("4.5", "easy", "The smallest unit of data in a computer is a:", "کمپیوٹر میں ڈیٹا کی سب سے چھوٹی اکائی ہے:",
 ["bit", "byte", "nibble", "word"], ["بٹ", "بائٹ", "نبل", "ورڈ"],
 "A bit is a single binary digit, 0 or 1."),
("4.5", "easy", "One byte is equal to:", "ایک بائٹ برابر ہے:",
 ["8 bits", "4 bits", "16 bits", "1024 bits"], ["⟨8⟩ بٹس", "⟨4⟩ بٹس", "⟨16⟩ بٹس", "⟨1024⟩ بٹس"],
 "A byte is a group of 8 bits."),
("4.5", "medium", "One gigabyte (GB) is equal to:", "ایک گیگا بائٹ ⟨(GB)⟩ برابر ہے:",
 ["1024 MB", "1024 KB", "1000 bytes", "1024 TB"], ["⟨1024 MB⟩", "⟨1024 KB⟩", "⟨1000 bytes⟩", "⟨1024 TB⟩"],
 "In binary units, 1 GB = 2¹⁰ MB = 1024 MB."),
("4.5", "medium", "SIMM stands for:", "⟨SIMM⟩ سے مراد ہے:",
 ["Single In-line Memory Module", "Serial Integrated Memory Machine", "Static Internal Memory Module", "Single Input Memory Map"], ["⟨Single In-line Memory Module⟩", "⟨Serial Integrated Memory Machine⟩", "⟨Static Internal Memory Module⟩", "⟨Single Input Memory Map⟩"],
 "A SIMM is a small circuit board carrying RAM chips."),
("4.5", "hard", "The main difference between a DIMM and a SIMM is that a DIMM has:", "⟨DIMM⟩ اور ⟨SIMM⟩ میں بنیادی فرق یہ ہے کہ ⟨DIMM⟩ میں ہوتے ہیں:",
 ["separate electrical contacts on both sides of the module", "no electrical contacts at all", "only ROM chips", "a magnetic coating"], ["ماڈیول کی دونوں جانب الگ الگ برقی رابطے", "کوئی برقی رابطہ نہیں", "صرف ⟨ROM⟩ چپس", "مقناطیسی تہہ"],
 "On a SIMM the contacts on both sides are joined; a DIMM has independent contacts on each side, giving a wider data path."),
], SHORT=[
("4.1", "easy", "Differentiate between RAM and ROM.", "⟨RAM⟩ اور ⟨ROM⟩ میں فرق بیان کیجیے۔",
 "RAM (Random Access Memory) is read-write memory that holds the programs and data currently in use; it is volatile, so its contents are lost when power is switched off. ROM (Read Only Memory) holds permanent instructions written by the manufacturer, such as the BIOS start-up program; it can only be read by normal programs and is non-volatile."),
("4.1", "medium", "Name the types of ROM and state one feature of each.", "⟨ROM⟩ کی اقسام کے نام لکھیے اور ہر ایک کی ایک خصوصیت بیان کیجیے۔",
 "(i) Mask ROM: contents written at the factory and cannot be changed. (ii) PROM (Programmable ROM): blank when made and can be programmed only once by the user with a special device. (iii) EPROM (Erasable PROM): can be erased by ultraviolet light and reprogrammed. (iv) EEPROM (Electrically Erasable PROM): can be erased and rewritten electrically; flash memory is a type of EEPROM."),
("4.1", "medium", "What is cache memory? Why is it used?", "کیش میموری کیا ہے؟ یہ کیوں استعمال ہوتی ہے؟",
 "Cache memory is a small, very fast memory (usually SRAM) placed between the CPU and main memory (RAM), often built into the processor. It keeps copies of the instructions and data that the CPU uses most often. Because the CPU is much faster than RAM, it would otherwise wait for data; with cache, most data is found in the fast cache, so overall processing speed increases."),
("4.2", "easy", "Differentiate between primary and secondary storage.", "ابتدائی (پرائمری) اور ثانوی (سیکنڈری) اسٹوریج میں فرق بیان کیجیے۔",
 "Primary storage (main memory: RAM and ROM) is directly accessed by the CPU; it is fast, costly and of limited capacity, and RAM is volatile. Secondary storage (hard disk, CD/DVD, flash drive, tape) is not directly accessed by the CPU; it is slower and cheaper per byte, has large capacity and stores data permanently (non-volatile)."),
("4.2", "medium", "Why is secondary storage needed? Give two examples.", "ثانوی اسٹوریج کی ضرورت کیوں ہوتی ہے؟ دو مثالیں دیجیے۔",
 "Secondary storage is needed because main memory (RAM) is volatile and loses its contents when the computer is switched off, and its capacity is limited and costly. Secondary storage keeps programs and data permanently, in large amounts, at low cost, and allows data to be backed up and carried to other computers. Examples: hard disk and USB flash drive (also CD/DVD and magnetic tape)."),
("4.3", "medium", "Differentiate between sequential access and direct access storage.", "ترتیب وار رسائی اور براہِ راست رسائی والی اسٹوریج میں فرق بیان کیجیے۔",
 "In sequential access, data is read in the order in which it was stored; to reach a record all the records before it must be passed, as on magnetic tape, so access is slow. In direct (random) access, any record can be reached directly using its address without reading the others, as on a hard disk, CD or flash drive, so access is fast."),
("4.3", "medium", "What are tracks and sectors on a magnetic disk?", "مقناطیسی ڈسک پر ٹریک اور سیکٹر کیا ہوتے ہیں؟",
 "The surface of a magnetic disk is divided into concentric circles called tracks, on which data is recorded. Each track is further divided into pie-shaped (arc) parts called sectors; a sector is the smallest unit of storage that is read or written, commonly 512 bytes. Formatting a disk creates its tracks and sectors. The same track on all surfaces of a hard disk forms a cylinder."),
("4.4", "medium", "How is data stored and read on an optical disc?", "آپٹیکل ڈسک پر ڈیٹا کیسے محفوظ کیا اور پڑھا جاتا ہے؟",
 "On an optical disc (CD, DVD, Blu-ray) data is recorded along a spiral track as tiny pits (depressions) and lands (flat areas) using a laser. When reading, a low-power laser beam is shone on the track; lands reflect the light strongly and pits scatter it, and a sensor converts these changes in reflection into 0s and 1s."),
("4.4", "easy", "Differentiate between CD-ROM, CD-R and CD-RW.", "⟨CD-ROM⟩، ⟨CD-R⟩ اور ⟨CD-RW⟩ میں فرق بیان کیجیے۔",
 "CD-ROM (Compact Disc Read Only Memory): data is written at the factory and can only be read. CD-R (CD-Recordable): the user can write data once using a CD writer, then it can be read many times. CD-RW (CD-ReWritable): data can be written, erased and rewritten many times. A CD holds about 700 MB."),
("4.4", "easy", "Write any three advantages of a USB flash drive.", "⟨USB⟩ فلیش ڈرائیو کے کوئی سے تین فوائد لکھیے۔",
 "(i) It is small, light and easy to carry. (ii) It has no moving parts, so it is durable and accesses data quickly. (iii) It is plug-and-play: it connects to any USB port without a separate power supply. It also offers large capacity (many gigabytes) at low cost and can be rewritten many times."),
("4.5", "medium", "What is BIOS? Write its functions.", "⟨BIOS⟩ کیا ہے؟ اس کے افعال لکھیے۔",
 "BIOS (Basic Input Output System) is a set of programs stored in ROM/flash memory on the motherboard. Functions: (i) it performs the Power-On Self-Test (POST) to check hardware such as RAM, keyboard and disk drives when the computer is switched on; (ii) it runs the bootstrap loader, which finds the operating system on a disk and loads it into RAM; (iii) it provides basic routines for communication between the OS and hardware devices."),
("4.5", "easy", "Write the units of memory from bit to terabyte and the relation between them.", "بٹ سے ٹیرا بائٹ تک میموری کی اکائیاں اور ان کا باہمی تعلق لکھیے۔",
 "Bit: a single binary digit (0 or 1).\n"
 "4 bits = 1 nibble; 8 bits = 1 byte.\n"
 "1 kilobyte (KB) = 1024 bytes.\n"
 "1 megabyte (MB) = 1024 KB.\n"
 "1 gigabyte (GB) = 1024 MB.\n"
 "1 terabyte (TB) = 1024 GB."),
("4.5", "medium", "What are SIMM and DIMM? Differentiate between them.", "⟨SIMM⟩ اور ⟨DIMM⟩ کیا ہیں؟ ان میں فرق بیان کیجیے۔",
 "SIMM (Single In-line Memory Module) and DIMM (Dual In-line Memory Module) are small circuit boards carrying RAM chips that plug into memory slots on the motherboard. On a SIMM the contacts on the two sides of the board are connected together, so it has one set of signals and a 32-bit data path; it was used in older computers. A DIMM has separate contacts on each side, giving a 64-bit data path, so it transfers more data at a time; modern computers use DIMMs (e.g. DDR modules)."),
("4.5", "hard", "Convert 4 GB into kilobytes and into bytes.", "⟨4 GB⟩ کو کلو بائٹس اور بائٹس میں تبدیل کیجیے۔",
 "4 GB = 4 × 1024 MB = 4096 MB.\n"
 "4096 MB = 4096 × 1024 KB = 4,194,304 KB.\n"
 "4,194,304 KB = 4,194,304 × 1024 bytes = 4,294,967,296 bytes (= 2³² bytes)."),
], LONG=[
("4.1", "medium", "What is primary memory? Explain RAM and ROM and their types.", "ابتدائی میموری کیا ہے؟ ⟨RAM⟩ اور ⟨ROM⟩ اور ان کی اقسام کی وضاحت کیجیے۔",
 "Primary (main) memory is the memory that the CPU accesses directly. It holds the programs and data being processed. It is fast but limited in capacity.\n"
 "RAM (Random Access Memory): read-write memory; any location can be reached directly. It is volatile, losing its data when power is off. Types:\n"
 "• Dynamic RAM (DRAM): stores each bit as a charge in a capacitor that must be refreshed thousands of times per second; cheaper and denser, used as main memory.\n"
 "• Static RAM (SRAM): stores bits in flip-flops that need no refreshing; faster and costlier, used as cache memory.\n"
 "ROM (Read Only Memory): non-volatile memory whose contents are written permanently and can only be read in normal use. It holds the BIOS and start-up (boot) instructions. Types:\n"
 "• Mask ROM: programmed during manufacture.\n"
 "• PROM: programmed once by the user with a PROM programmer.\n"
 "• EPROM: erased by ultraviolet light and reprogrammed.\n"
 "• EEPROM: erased and reprogrammed electrically; flash memory is a fast form of EEPROM.\n"
 "Cache memory is a small, very fast memory between the CPU and RAM that keeps frequently used instructions and data."),
("4.2", "medium", "What is secondary storage? Differentiate it from primary storage and describe any three secondary storage devices.", "ثانوی اسٹوریج کیا ہے؟ اسے ابتدائی اسٹوریج سے ممتاز کیجیے اور کوئی سے تین ثانوی اسٹوریج آلات بیان کیجیے۔",
 "Secondary storage is non-volatile storage used to keep programs and data permanently. The CPU cannot access it directly; data is first loaded into RAM.\n"
 "Differences: primary storage is fast, costly, small in capacity and (RAM) volatile; secondary storage is slower, cheaper per byte, large in capacity and permanent.\n"
 "1. Hard disk: one or more rigid metal platters coated with magnetic material rotate at high speed (e.g. 5400–7200 rpm); read/write heads on an arm move across the surfaces. Data is stored on tracks, sectors and cylinders. Large capacity (hundreds of GB to several TB) and fast direct access.\n"
 "2. Optical discs (CD, DVD, Blu-ray): data stored as pits and lands read by a laser; CD ≈ 700 MB, DVD ≈ 4.7 GB (single layer), Blu-ray ≈ 25 GB. Cheap and portable; used for software and video distribution.\n"
 "3. USB flash drive / memory card: uses flash memory chips with no moving parts; small, durable, fast and rewritable.\n"
 "(Magnetic tape is used for backup and allows only sequential access; solid-state drives (SSD) use flash memory in place of hard disks.)"),
("4.3", "medium", "Explain magnetic storage devices. Describe the hard disk and magnetic tape, and compare their methods of access.", "مقناطیسی اسٹوریج آلات کی وضاحت کیجیے۔ ہارڈ ڈسک اور مقناطیسی ٹیپ بیان کیجیے اور ان کے رسائی کے طریقوں کا موازنہ کیجیے۔",
 "Magnetic storage devices record data by magnetising tiny areas of a magnetic coating in one of two directions, representing 0 and 1. A read/write head writes and senses these magnetic patterns.\n"
 "Hard disk: consists of several rigid platters mounted on a spindle inside a sealed case. Each surface has a read/write head on an access arm. Surfaces are divided into tracks (concentric circles) and sectors; matching tracks on all surfaces form a cylinder. The platters spin at high speed and the heads float just above the surface. Access time = seek time (moving the head to the track) + rotational delay (waiting for the sector) + transfer time. It has large capacity and fast direct access.\n"
 "Magnetic tape: a long plastic ribbon coated with magnetic oxide, wound on reels or in cartridges. Data is recorded in frames along the length of the tape and grouped into blocks separated by inter-block gaps. It is cheap and holds very large amounts of data, so it is used for backups and archives.\n"
 "Comparison of access: hard disk gives direct (random) access, so any record can be reached quickly by its address. Tape gives only sequential access: to read a record the tape must be wound past all earlier records, so it is slow for finding individual records.\n"
 "(Floppy disks were older low-capacity (1.44 MB) magnetic disks.)"),
("4.4", "medium", "Describe optical storage devices: CD-ROM, CD-R, CD-RW and DVD. Give their advantages and disadvantages.", "آپٹیکل اسٹوریج آلات ⟨CD-ROM⟩، ⟨CD-R⟩، ⟨CD-RW⟩ اور ⟨DVD⟩ بیان کیجیے۔ ان کے فوائد اور نقصانات بتائیے۔",
 "Optical storage devices use laser light to write and read data. Data is recorded along a single spiral track as pits and lands; the reflection of a laser beam from them is converted into binary 0s and 1s.\n"
 "• CD-ROM: data is pressed at the factory; read only; about 700 MB. Used to distribute software, encyclopedias and music.\n"
 "• CD-R: recordable once by the user with a CD writer (a dye layer is changed by the laser), then readable many times (write once, read many).\n"
 "• CD-RW: rewritable; a special phase-change layer lets data be erased and written again many times.\n"
 "• DVD (Digital Versatile Disc): same size as a CD but with smaller pits and tighter tracks; about 4.7 GB single layer and 8.5 GB dual layer; used for movies and large software. DVD-R/DVD+R and DVD-RW versions also exist. Blu-ray discs (≈25 GB per layer) use a blue-violet laser.\n"
 "Advantages: cheap, portable, large capacity, not affected by magnetic fields, long life, direct access.\n"
 "Disadvantages: slower than hard disks; can be scratched; read-only and write-once discs cannot be changed; need an optical drive."),
])

# ───────────────────────── Unit 5: Operating System and Software ─────────────────────────
U[5] = dict(MCQ=[
("5.1", "easy", "Software that controls and manages the hardware of a computer is called:", "جو سافٹ ویئر کمپیوٹر کے ہارڈ ویئر کو کنٹرول اور منظم کرتا ہے وہ کہلاتا ہے:",
 ["system software", "application software", "freeware", "shareware"], ["سسٹم سافٹ ویئر", "ایپلی کیشن سافٹ ویئر", "فری ویئر", "شیئر ویئر"],
 "System software such as the OS runs the hardware."),
("5.1", "easy", "MS Word is an example of:", "⟨MS Word⟩ مثال ہے:",
 ["application software", "an operating system", "a language translator", "a utility program"], ["ایپلی کیشن سافٹ ویئر کی", "آپریٹنگ سسٹم کی", "لینگویج ٹرانسلیٹر کی", "یوٹیلیٹی پروگرام کی"],
 "A word processor is application software."),
("5.1", "medium", "Software written specially for the needs of one particular organisation is called:", "جو سافٹ ویئر کسی خاص ادارے کی ضروریات کے لیے خاص طور پر لکھا جائے وہ کہلاتا ہے:",
 ["custom-built software", "packaged software", "system software", "firmware"], ["کسٹم بلٹ سافٹ ویئر", "پیکیجڈ سافٹ ویئر", "سسٹم سافٹ ویئر", "فرم ویئر"],
 "Custom software is tailor-made; packaged software is sold to the public."),
("5.2", "easy", "A program that translates a whole high-level program into machine code at once is a:", "جو پروگرام پورے ہائی لیول پروگرام کو ایک ساتھ مشینی کوڈ میں ترجمہ کرے وہ ہے:",
 ["compiler", "interpreter", "assembler", "loader"], ["کمپائلر", "انٹرپریٹر", "اسمبلر", "لوڈر"],
 "A compiler translates the entire source program before execution."),
("5.2", "medium", "A program that translates and executes a high-level program one statement at a time is a/an:", "جو پروگرام ہائی لیول پروگرام کو ایک ایک بیان کر کے ترجمہ اور انجام دے وہ ہے:",
 ["interpreter", "compiler", "assembler", "linker"], ["انٹرپریٹر", "کمپائلر", "اسمبلر", "لنکر"],
 "An interpreter works line by line."),
("5.2", "medium", "Assembly language is converted into machine language by a/an:", "اسمبلی لینگویج کو مشینی زبان میں کون بدلتا ہے؟",
 ["assembler", "compiler", "interpreter", "editor"], ["اسمبلر", "کمپائلر", "انٹرپریٹر", "ایڈیٹر"],
 "An assembler translates mnemonics into machine code."),
("5.3", "easy", "Which one of the following is an operating system?", "درج ذیل میں سے کون سا آپریٹنگ سسٹم ہے؟",
 ["Windows", "MS Excel", "Norton Antivirus", "Adobe Photoshop"], ["⟨Windows⟩", "⟨MS Excel⟩", "⟨Norton Antivirus⟩", "⟨Adobe Photoshop⟩"],
 "Windows manages the computer's resources."),
("5.3", "medium", "An operating system that allows one user to run several programs at the same time is called:", "جو آپریٹنگ سسٹم ایک صارف کو ایک ہی وقت میں کئی پروگرام چلانے دے وہ کہلاتا ہے:",
 ["multitasking", "single-tasking", "batch processing only", "real-time only"], ["ملٹی ٹاسکنگ", "سنگل ٹاسکنگ", "صرف بیچ پروسیسنگ", "صرف ریئل ٹائم"],
 "Multitasking OSs switch the CPU among many programs."),
("5.4", "easy", "An interface in which the user works with icons, menus and windows using a mouse is a:", "جس انٹرفیس میں صارف ماؤس سے آئیکنز، مینیوز اور ونڈوز کے ساتھ کام کرے وہ ہے:",
 ["GUI", "CLI", "BIOS", "POST"], ["⟨GUI⟩", "⟨CLI⟩", "⟨BIOS⟩", "⟨POST⟩"],
 "Graphical User Interface uses pictures instead of typed commands."),
("5.4", "medium", "MS-DOS is an example of a:", "⟨MS-DOS⟩ مثال ہے:",
 ["command-line interface", "graphical user interface", "touch interface", "voice interface"], ["کمانڈ لائن انٹرفیس کی", "گرافیکل یوزر انٹرفیس کی", "ٹچ انٹرفیس کی", "وائس انٹرفیس کی"],
 "DOS commands are typed at a prompt."),
], SHORT=[
("5.1", "easy", "Differentiate between system software and application software.", "سسٹم سافٹ ویئر اور ایپلی کیشن سافٹ ویئر میں فرق بیان کیجیے۔",
 "System software controls and manages the computer hardware and provides a platform for other programs, e.g. operating systems (Windows, Linux), language translators and utility programs. Application software is designed to perform specific tasks for the user, e.g. MS Word for word processing, MS Excel for spreadsheets, and payroll or inventory programs. Application software runs on top of system software."),
("5.1", "medium", "What are utility programs? Give two examples.", "یوٹیلیٹی پروگرام کیا ہیں؟ دو مثالیں دیجیے۔",
 "Utility programs are system software that perform maintenance and housekeeping tasks to keep the computer working efficiently. Examples: (i) antivirus programs that detect and remove viruses; (ii) disk defragmenter that rearranges file fragments for faster access. Others include disk cleanup, backup software and file compression programs (e.g. WinZip)."),
("5.2", "medium", "Differentiate between a compiler and an interpreter.", "کمپائلر اور انٹرپریٹر میں فرق بیان کیجیے۔",
 "A compiler translates the whole source program into machine code (object program) in one go; errors are listed after compilation, and the object program can then run many times without the compiler, so execution is fast (e.g. C compiler). An interpreter translates and executes the program one statement at a time; it stops at the first error, needs to translate every time the program runs, so execution is slower (e.g. BASIC, Python)."),
("5.2", "easy", "What is a language translator? Name its types.", "لینگویج ٹرانسلیٹر کیا ہے؟ اس کی اقسام کے نام لکھیے۔",
 "A language translator is system software that converts a program written in assembly or a high-level language (source code) into machine language (object code) that the computer can understand. Types: (i) assembler (assembly language to machine code); (ii) compiler (whole high-level program at once); (iii) interpreter (high-level program line by line)."),
("5.3", "easy", "Define operating system. Give two examples.", "آپریٹنگ سسٹم کی تعریف کیجیے۔ دو مثالیں دیجیے۔",
 "An operating system (OS) is the most important system software. It manages all hardware and software resources of the computer, acts as an interface between the user and the hardware, and provides an environment in which application programs run. Examples: Microsoft Windows and Linux (also UNIX, macOS, MS-DOS, Android)."),
("5.3", "medium", "Write any three functions of an operating system.", "آپریٹنگ سسٹم کے کوئی سے تین افعال لکھیے۔",
 "(i) Processor (process) management: decides which program uses the CPU and for how long. (ii) Memory management: allocates and frees main memory for programs. (iii) File management: creates, saves, copies, deletes and organises files and folders on disks. It also manages input/output devices, provides security through passwords, and provides a user interface."),
("5.3", "medium", "Differentiate between multitasking and multiprocessing operating systems.", "ملٹی ٹاسکنگ اور ملٹی پروسیسنگ آپریٹنگ سسٹمز میں فرق بیان کیجیے۔",
 "A multitasking operating system allows a single CPU to run several programs (tasks) at the same time by switching rapidly among them, so they appear to run together, e.g. Windows. A multiprocessing operating system uses two or more CPUs (processors) in one computer, so different programs or parts of a program actually run at the same time on different processors, giving more speed and reliability."),
("5.4", "easy", "What is a GUI? Write two of its advantages.", "⟨GUI⟩ کیا ہے؟ اس کے دو فوائد لکھیے۔",
 "A GUI (Graphical User Interface) is a user interface in which the user interacts with the computer through graphical elements such as windows, icons, menus and buttons, using a pointing device like a mouse (WIMP). Advantages: (i) it is easy to learn and use because commands need not be memorised; (ii) several programs can be seen and used at the same time in different windows. Example: Microsoft Windows."),
], LONG=[
("5.1", "easy", "What is software? Explain system software and application software with examples.", "سافٹ ویئر کیا ہے؟ سسٹم سافٹ ویئر اور ایپلی کیشن سافٹ ویئر کی مثالوں کے ساتھ وضاحت کیجیے۔",
 "Software is a set of programs (instructions) that tells the computer hardware what to do. Without software, hardware cannot work. Software is mainly of two types:\n"
 "1. System software: programs that control and manage the computer's hardware and provide a base for application software. Kinds:\n"
 "• Operating systems: manage the whole computer, e.g. Windows, Linux, UNIX, MS-DOS.\n"
 "• Language translators: convert source programs into machine code — assemblers, compilers and interpreters.\n"
 "• Utility programs: perform maintenance tasks — antivirus, disk defragmenter, backup, file compression.\n"
 "• Device drivers: let the OS communicate with devices such as printers.\n"
 "2. Application software: programs that perform particular tasks for users. Kinds:\n"
 "• Packaged (general-purpose) software: made for many users, e.g. MS Word (word processing), MS Excel (spreadsheet), MS Access (database), PowerPoint (presentations), web browsers.\n"
 "• Custom-built (tailor-made) software: written for a specific organisation's needs, e.g. a bank's accounts system, a school result system, payroll and inventory programs.\n"
 "Relation: application software runs on top of system software; the user works with applications, which use the OS to access hardware."),
("5.2", "medium", "What are language translators? Explain the assembler, compiler and interpreter, and differentiate between a compiler and an interpreter.", "لینگویج ٹرانسلیٹر کیا ہیں؟ اسمبلر، کمپائلر اور انٹرپریٹر کی وضاحت کیجیے اور کمپائلر اور انٹرپریٹر میں فرق بیان کیجیے۔",
 "A computer understands only machine language (0s and 1s). Programs written in assembly or high-level languages (source programs) must be converted to machine code (object programs). The system software that does this is called a language translator.\n"
 "1. Assembler: translates assembly language (mnemonics such as ADD, MOV) into machine code.\n"
 "2. Compiler: translates the entire high-level program (e.g. C, C++, Pascal) into machine code at once. It reports all syntax errors after scanning the program; after successful compilation an object/executable file is produced, which can be run again and again without the compiler.\n"
 "3. Interpreter: translates one statement of a high-level program, executes it, then moves to the next (e.g. BASIC, Python). It stops when it finds an error. No separate object file is made.\n"
 "Compiler vs interpreter:\n"
 "• Translation: whole program at once / one statement at a time.\n"
 "• Object code: produced and saved / not produced.\n"
 "• Speed of execution: fast / slower, because translation is repeated every run.\n"
 "• Errors: listed together after compiling / shown one at a time, so debugging is easier with an interpreter.\n"
 "• Memory: the compiler is not needed at run time / the interpreter must be in memory whenever the program runs."),
("5.3", "medium", "What is an operating system? Explain its functions in detail.", "آپریٹنگ سسٹم کیا ہے؟ اس کے افعال تفصیل سے بیان کیجیے۔",
 "An operating system (OS) is system software that manages the computer's hardware and software resources and acts as an interface between the user and the computer. It is loaded into memory when the computer starts (booting). Examples: Windows, Linux, UNIX, macOS, MS-DOS.\n"
 "Functions:\n"
 "1. Process (processor) management: schedules programs, decides which process gets the CPU and for how long, and handles multitasking.\n"
 "2. Memory management: keeps track of which parts of main memory are in use, allocates memory to programs and frees it when they finish; may use virtual memory.\n"
 "3. File management: organises data into files and folders; creates, opens, saves, copies, renames and deletes files; keeps track of where files are stored on disk.\n"
 "4. Device (I/O) management: controls input/output devices such as keyboard, printer and disk drives through device drivers; handles spooling of print jobs.\n"
 "5. User interface: provides a command-line interface (e.g. DOS) or a graphical user interface (e.g. Windows) through which users give commands.\n"
 "6. Security: protects data and resources with user accounts and passwords and controls access rights.\n"
 "7. Error handling and resource monitoring: detects hardware and software errors and reports them; keeps a record of system use.\n"
 "8. Booting: with the help of BIOS, loads itself into memory and prepares the computer for use."),
("5.4", "medium", "Describe user interfaces of operating systems. Differentiate between command-line interface and GUI, and explain the role of BIOS in starting a computer.", "آپریٹنگ سسٹمز کے یوزر انٹرفیس بیان کیجیے۔ کمانڈ لائن انٹرفیس اور ⟨GUI⟩ میں فرق بیان کیجیے اور کمپیوٹر شروع کرنے میں ⟨BIOS⟩ کا کردار واضح کیجیے۔",
 "A user interface is the part of the operating system through which the user communicates with the computer.\n"
 "1. Command-line interface (CLI): the user types commands at a prompt (e.g. C:\\>) using the keyboard, e.g. MS-DOS, UNIX shell. It needs less memory and is fast for experts, but commands must be memorised and typed exactly.\n"
 "2. Graphical User Interface (GUI): the user works with windows, icons, menus and pointers (WIMP) using a mouse, e.g. Windows, macOS. It is easy to learn and user-friendly and supports multitasking in windows, but needs more memory and processing power.\n"
 "(Menu-driven interfaces show lists of options; touch interfaces are used on smartphones.)\n"
 "Role of BIOS: BIOS (Basic Input Output System) is firmware stored in ROM/flash on the motherboard. When the computer is switched on:\n"
 "• The CPU starts executing the BIOS program.\n"
 "• BIOS performs the Power-On Self-Test (POST) to check RAM, keyboard, video and drives; errors are reported by beeps or messages.\n"
 "• It reads its settings (boot order, date and time) from CMOS memory.\n"
 "• The bootstrap loader finds the boot device and loads the operating system into RAM, after which the OS takes control.\n"
 "• BIOS also provides low-level routines for basic input/output with hardware."),
])

# ───────────────────────── Unit 6: Data Communication ─────────────────────────
U[6] = dict(MCQ=[
("6.1", "easy", "In data communication, the device that sends the message is called the:", "ڈیٹا کمیونیکیشن میں پیغام بھیجنے والا آلہ کہلاتا ہے:",
 ["sender", "receiver", "medium", "protocol"], ["سینڈر (بھیجنے والا)", "ریسیور (وصول کنندہ)", "میڈیم", "پروٹوکول"],
 "The sender (source) originates the message."),
("6.1", "medium", "A set of rules that governs data communication is called a:", "ڈیٹا کمیونیکیشن کو کنٹرول کرنے والے اصولوں کا مجموعہ کہلاتا ہے:",
 ["protocol", "medium", "modem", "topology"], ["پروٹوکول", "میڈیم", "موڈیم", "ٹوپولوجی"],
 "Protocols are agreed rules for communication."),
("6.2", "easy", "A signal that varies continuously, like a sound wave, is a/an:", "جو سگنل آواز کی لہر کی طرح مسلسل بدلتا رہے وہ ہے:",
 ["analog signal", "digital signal", "binary signal", "discrete signal"], ["اینالاگ سگنل", "ڈیجیٹل سگنل", "بائنری سگنل", "منقطع (ڈسکریٹ) سگنل"],
 "Analog signals are continuous waves."),
("6.2", "easy", "The device that converts digital signals into analog signals and back is a:", "جو آلہ ڈیجیٹل سگنلز کو اینالاگ میں اور واپس ڈیجیٹل میں بدلے وہ ہے:",
 ["modem", "hub", "repeater", "switch"], ["موڈیم", "ہب", "ریپیٹر", "سوئچ"],
 "MOdulator-DEModulator."),
("6.2", "medium", "Converting digital data into an analog signal for sending over a telephone line is called:", "ٹیلی فون لائن پر بھیجنے کے لیے ڈیجیٹل ڈیٹا کو اینالاگ سگنل میں بدلنا کہلاتا ہے:",
 ["modulation", "demodulation", "multiplexing", "compilation"], ["ماڈیولیشن", "ڈی ماڈیولیشن", "ملٹی پلیکسنگ", "کمپائلیشن"],
 "Modulation imposes data on a carrier wave."),
("6.3", "easy", "Radio and television broadcasting is an example of:", "ریڈیو اور ٹیلی وژن کی نشریات مثال ہیں:",
 ["simplex mode", "half-duplex mode", "full-duplex mode", "parallel mode"], ["سمپلیکس موڈ کی", "ہاف ڈوپلیکس موڈ کی", "فل ڈوپلیکس موڈ کی", "پیرالل موڈ کی"],
 "Data flows only from the station to the listeners."),
("6.3", "medium", "A walkie-talkie works in:", "واکی ٹاکی کس موڈ میں کام کرتا ہے؟",
 ["half-duplex mode", "simplex mode", "full-duplex mode", "synchronous parallel mode"], ["ہاف ڈوپلیکس موڈ", "سمپلیکس موڈ", "فل ڈوپلیکس موڈ", "سنکرونس پیرالل موڈ"],
 "Both sides can talk, but only one at a time."),
("6.3", "easy", "A telephone conversation in which both people can talk at the same time uses:", "ٹیلی فون پر بات چیت جس میں دونوں افراد ایک ساتھ بول سکیں، استعمال کرتی ہے:",
 ["full-duplex mode", "simplex mode", "half-duplex mode", "broadcast mode only"], ["فل ڈوپلیکس موڈ", "سمپلیکس موڈ", "ہاف ڈوپلیکس موڈ", "صرف براڈکاسٹ موڈ"],
 "Full duplex allows simultaneous two-way flow."),
("6.4", "medium", "In asynchronous transmission, each character is sent with:", "اے سنکرونس ترسیل میں ہر حرف کس کے ساتھ بھیجا جاتا ہے؟",
 ["a start bit and a stop bit", "a clock signal only", "no extra bits", "a block header only"], ["اسٹارٹ بٹ اور اسٹاپ بٹ", "صرف کلاک سگنل", "کوئی اضافی بٹ نہیں", "صرف بلاک ہیڈر"],
 "Start and stop bits frame each character."),
("6.5", "easy", "The transmission medium that carries data as pulses of light is:", "جو ترسیلی میڈیم ڈیٹا کو روشنی کی دھڑکنوں کی صورت میں لے جاتا ہے وہ ہے:",
 ["fibre-optic cable", "twisted-pair cable", "coaxial cable", "microwave"], ["فائبر آپٹک کیبل", "ٹوئسٹڈ پیئر کیبل", "کواکسیل کیبل", "مائیکرو ویو"],
 "Optical fibres carry light by total internal reflection."),
("6.5", "medium", "Which one of the following is an unguided (wireless) medium?", "درج ذیل میں سے کون سا غیر رہنما (وائرلیس) میڈیم ہے؟",
 ["Satellite microwave", "Coaxial cable", "Twisted-pair cable", "Fibre-optic cable"], ["سیٹلائٹ مائیکرو ویو", "کواکسیل کیبل", "ٹوئسٹڈ پیئر کیبل", "فائبر آپٹک کیبل"],
 "Satellite links send signals through the air/space."),
], SHORT=[
("6.1", "easy", "What is data communication? Name its basic components.", "ڈیٹا کمیونیکیشن کیا ہے؟ اس کے بنیادی اجزا کے نام لکھیے۔",
 "Data communication is the exchange of data between two devices through some transmission medium such as a cable or radio waves. Its basic components are: (i) message (the data to be sent); (ii) sender; (iii) receiver; (iv) transmission medium (the path); (v) protocol (rules that govern the communication)."),
("6.2", "easy", "Differentiate between analog and digital signals.", "اینالاگ اور ڈیجیٹل سگنلز میں فرق بیان کیجیے۔",
 "An analog signal is a continuous wave whose value changes smoothly over time and can take any value in a range, e.g. human voice on a telephone line. A digital signal is discrete; it has only a limited number of levels, usually two (0 and 1), and changes in steps, e.g. data inside a computer. Digital signals are less affected by noise; analog signals are distorted more easily."),
("6.2", "medium", "What is a modem? Why is it needed?", "موڈیم کیا ہے؟ اس کی ضرورت کیوں پیش آتی ہے؟",
 "A modem (modulator-demodulator) is a device that converts digital signals from a computer into analog signals for transmission over telephone lines (modulation), and converts the received analog signals back into digital form (demodulation). It is needed because computers produce digital data while ordinary telephone lines were designed to carry analog (voice) signals."),
("6.2", "medium", "Differentiate between modulation and demodulation.", "ماڈیولیشن اور ڈی ماڈیولیشن میں فرق بیان کیجیے۔",
 "Modulation is the process of converting digital data into an analog signal by changing a property (amplitude, frequency or phase) of a carrier wave, so that it can travel over an analog medium; it is done at the sending end. Demodulation is the reverse process of extracting the original digital data from the received modulated analog signal; it is done at the receiving end."),
("6.3", "easy", "Describe simplex, half-duplex and full-duplex modes with an example of each.", "سمپلیکس، ہاف ڈوپلیکس اور فل ڈوپلیکس موڈز ہر ایک کی مثال کے ساتھ بیان کیجیے۔",
 "Simplex: data flows in one direction only, e.g. radio/TV broadcast, keyboard to computer. Half-duplex: data flows in both directions but only one direction at a time, e.g. walkie-talkie. Full-duplex: data flows in both directions at the same time, e.g. telephone conversation."),
("6.4", "medium", "Differentiate between synchronous and asynchronous transmission.", "سنکرونس اور اے سنکرونس ترسیل میں فرق بیان کیجیے۔",
 "In asynchronous transmission data is sent one character (byte) at a time; each character has a start bit and one or more stop bits, and gaps between characters can be irregular. It is simple and cheap but slower, e.g. keyboard to computer. In synchronous transmission data is sent as continuous blocks (frames) of characters with no start/stop bits per character; sender and receiver are kept in step by a common clock/synchronising characters. It is faster and efficient, used between computers."),
("6.5", "medium", "What is a communication medium? Classify it with examples.", "مواصلاتی میڈیم کیا ہے؟ مثالوں کے ساتھ اس کی درجہ بندی کیجیے۔",
 "A communication medium (channel) is the physical path through which data travels from sender to receiver. It is classified as: (i) guided (wired) media, in which signals travel along a solid path, e.g. twisted-pair cable, coaxial cable and fibre-optic cable; (ii) unguided (wireless) media, in which signals travel through air or space, e.g. radio waves, microwaves, satellite and infrared."),
("6.5", "medium", "Write any three advantages of fibre-optic cable.", "فائبر آپٹک کیبل کے کوئی سے تین فوائد لکھیے۔",
 "(i) Very high bandwidth, so it carries huge amounts of data at very high speed. (ii) Signals (light) are not affected by electromagnetic interference or noise. (iii) Very low signal loss, so data travels long distances without repeaters; it is also thin, light and difficult to tap, which gives better security."),
("6.5", "hard", "How does communication through a satellite take place?", "سیٹلائٹ کے ذریعے مواصلات کیسے ہوتی ہے؟",
 "A communication satellite is placed in geostationary orbit about 36,000 km above the equator, so it appears fixed relative to the Earth. A ground (earth) station sends microwave signals up to the satellite (uplink). The satellite's transponder receives, amplifies and changes the frequency of the signal and sends it back to another earth station (downlink). In this way signals cover very large distances, e.g. TV broadcasts and international calls."),
], LONG=[
("6.1", "medium", "What is data communication? Explain its components with a diagram.", "ڈیٹا کمیونیکیشن کیا ہے؟ خاکے کے ساتھ اس کے اجزا کی وضاحت کیجیے۔",
 "Data communication is the electronic transfer of data (text, numbers, images, sound, video) from one device to another through a transmission medium.\n"
 "Diagram: [Sender] —(Message)→ [Transmission medium] → [Receiver], with the word 'Protocol' written over both the sender and the receiver to show that both follow the same rules.\n"
 "Components:\n"
 "1. Message: the information to be communicated — text, numbers, pictures, audio or video.\n"
 "2. Sender (source/transmitter): the device that sends the message, e.g. a computer, telephone or video camera.\n"
 "3. Receiver (destination): the device that receives the message, e.g. a computer, printer or television.\n"
 "4. Transmission medium: the physical path through which the message travels, e.g. twisted-pair cable, coaxial cable, fibre-optic cable, radio waves, microwaves or satellite.\n"
 "5. Protocol: a set of rules agreed by sender and receiver about how data is formatted, sent, checked and received (e.g. TCP/IP). Without a protocol the devices may be connected but cannot understand each other.\n"
 "Encoders/decoders such as modems may be used to convert signals to suit the medium.\n"
 "Characteristics of effective communication: delivery to the correct receiver, accuracy, and timeliness."),
("6.2", "medium", "Differentiate between analog and digital signals. What are modulation and demodulation? Explain the working of a modem.", "اینالاگ اور ڈیجیٹل سگنلز میں فرق بیان کیجیے۔ ماڈیولیشن اور ڈی ماڈیولیشن کیا ہیں؟ موڈیم کا طریقۂ کار بیان کیجیے۔",
 "Analog signal: a continuous wave that can have any value within a range, described by amplitude, frequency and phase; e.g. human voice, ordinary telephone signals. It is easily affected by noise.\n"
 "Digital signal: a discrete signal with a limited number of values, usually two voltage levels for 1 and 0; e.g. data inside computers. It is more reliable and less affected by noise.\n"
 "Modulation: changing a property of a high-frequency carrier wave according to the digital data so it can travel through an analog channel. Types: amplitude modulation (AM/ASK — amplitude changes for 0 and 1), frequency modulation (FM/FSK — frequency changes), phase modulation (PM/PSK — phase changes).\n"
 "Demodulation: recovering the original digital data from the received modulated analog signal.\n"
 "Modem (MOdulator–DEModulator): a device placed between a computer and the telephone line.\n"
 "Working: at the sending end, the modem receives digital data from the computer and modulates it into analog signals that travel over the telephone line. At the receiving end another modem demodulates the analog signal back into digital data for the computer. Modems can be internal (a card inside the computer), external (connected through a port) or built-in (e.g. DSL routers). Speed is measured in bits per second (bps)."),
("6.3", "medium", "What is a transmission mode? Explain simplex, half-duplex and full-duplex modes with diagrams and examples.", "ترسیلی موڈ کیا ہے؟ سمپلیکس، ہاف ڈوپلیکس اور فل ڈوپلیکس موڈز کی خاکوں اور مثالوں کے ساتھ وضاحت کیجیے۔",
 "Transmission mode is the direction in which data flows between two connected devices.\n"
 "1. Simplex mode: communication is in one direction only. One device can only send and the other can only receive. Diagram: A ——→ B (single arrow). Examples: radio and TV broadcasting, keyboard to computer, computer to monitor. Advantage: the full channel capacity is used in one direction; disadvantage: no reply is possible.\n"
 "2. Half-duplex mode: both devices can send and receive, but not at the same time; when one sends, the other receives. Diagram: A ←→ B with a note 'one direction at a time' (or two arrows used alternately). Example: walkie-talkie, police wireless. It allows two-way communication on one channel, but there is a delay as the direction changes.\n"
 "3. Full-duplex mode: both devices can send and receive at the same time. Diagram: A ⇄ B (two arrows in opposite directions at once). Example: telephone and mobile phone conversation, modern computer networks. It is the fastest and most efficient, but needs two channels or a divided channel capacity.\n"
 "Comparison: simplex — one way; half duplex — two way, alternate; full duplex — two way, simultaneous."),
("6.4", "medium", "Explain synchronous and asynchronous transmission with diagrams. Give their advantages and disadvantages.", "سنکرونس اور اے سنکرونس ترسیل کی خاکوں کے ساتھ وضاحت کیجیے۔ ان کے فوائد اور نقصانات بیان کیجیے۔",
 "Asynchronous transmission: data is sent one character (byte) at a time. Each character is framed by a start bit (0) before it and one or more stop bits (1) after it; the receiver uses the start bit to know a character is coming. The time between characters is not fixed.\n"
 "Diagram: | stop | 8 data bits | start | gap | stop | 8 data bits | start | → (each byte boxed with its own start and stop bits, gaps between bytes).\n"
 "Advantages: simple, cheap, no clock synchronisation needed; suitable for low-speed devices such as keyboards and mice. Disadvantages: slower; extra start/stop bits (about 20% overhead for 8-bit characters) waste bandwidth.\n"
 "Synchronous transmission: data is sent in continuous blocks (frames) of many characters without start/stop bits for each character. Sender and receiver clocks are kept synchronised by a clock signal or special SYN characters at the beginning of each block.\n"
 "Diagram: | SYN | SYN | header | data bytes ………… | check | SYN | → (one long frame, no gaps).\n"
 "Advantages: fast and efficient, little overhead; used for large data transfer between computers and in networks. Disadvantages: more complex and costly equipment; if synchronisation is lost, the whole block may be lost and must be resent.\n"
 "(Isochronous transmission, used for real-time audio/video, sends data at regular fixed intervals.)"),
("6.5", "medium", "What are communication channels (media)? Describe guided and unguided media with examples.", "مواصلاتی چینلز (میڈیا) کیا ہیں؟ رہنما اور غیر رہنما میڈیا کی مثالوں کے ساتھ وضاحت کیجیے۔",
 "A communication channel (medium) is the path along which data travels from sender to receiver.\n"
 "A. Guided (bounded/wired) media — signals travel along a physical cable:\n"
 "1. Twisted-pair cable: pairs of insulated copper wires twisted together to reduce interference; unshielded (UTP) and shielded (STP); cheap, used in telephone lines and LANs; limited distance and speed.\n"
 "2. Coaxial cable: a central copper conductor surrounded by insulation, a braided metal shield and an outer cover; higher bandwidth and less noise than twisted pair; used for cable TV and older LANs.\n"
 "3. Fibre-optic cable: thin strands of glass or plastic that carry data as light pulses by total internal reflection; very high speed and bandwidth, immune to electrical interference, secure, long distance; costly and difficult to install and join.\n"
 "B. Unguided (unbounded/wireless) media — signals travel through air or space:\n"
 "1. Radio waves: travel in all directions; used in radio, Wi-Fi, mobile phones.\n"
 "2. Microwaves (terrestrial): high-frequency waves sent in straight lines between dish antennas on towers in line of sight, about every 30–50 km.\n"
 "3. Satellite communication: microwave signals are sent from an earth station to a satellite in geostationary orbit (about 36,000 km high), which amplifies them and sends them back to another earth station; covers very large areas.\n"
 "4. Infrared: short-range, line-of-sight, e.g. TV remote controls.\n"
 "Choice of medium depends on cost, speed (bandwidth), distance, security and installation."),
])

# ───────────────────────── Unit 7: Computer Networks ─────────────────────────
U[7] = dict(MCQ=[
("7.1", "easy", "A network that connects computers within a building or a campus is a:", "جو نیٹ ورک کسی عمارت یا کیمپس کے اندر کمپیوٹرز کو جوڑے وہ ہے:",
 ["LAN", "WAN", "MAN", "satellite network"], ["⟨LAN⟩", "⟨WAN⟩", "⟨MAN⟩", "سیٹلائٹ نیٹ ورک"],
 "A Local Area Network covers a small area."),
("7.1", "easy", "A network that covers a whole city, such as a cable TV network, is a:", "جو نیٹ ورک پورے شہر پر محیط ہو، جیسے کیبل ٹی وی نیٹ ورک، وہ ہے:",
 ["MAN", "LAN", "PAN", "WAN only inside one room"], ["⟨MAN⟩", "⟨LAN⟩", "⟨PAN⟩", "صرف ایک کمرے کے اندر ⟨WAN⟩"],
 "A Metropolitan Area Network spans a city."),
("7.1", "easy", "The Internet is the largest example of a:", "انٹرنیٹ سب سے بڑی مثال ہے:",
 ["WAN", "LAN", "MAN", "PAN"], ["⟨WAN⟩ کی", "⟨LAN⟩ کی", "⟨MAN⟩ کی", "⟨PAN⟩ کی"],
 "The Internet connects networks worldwide."),
("7.2", "easy", "In a star topology, all computers are connected to a central:", "اسٹار ٹوپولوجی میں تمام کمپیوٹرز ایک مرکزی ... سے جڑے ہوتے ہیں:",
 ["hub or switch", "printer", "modem only", "backbone cable with terminators"], ["ہب یا سوئچ", "پرنٹر", "صرف موڈیم", "ٹرمینیٹرز والی بیک بون کیبل"],
 "Star networks centre on a hub/switch."),
("7.2", "medium", "In which topology does the failure of the main cable bring down the whole network?", "کس ٹوپولوجی میں مرکزی کیبل خراب ہونے سے پورا نیٹ ورک بند ہو جاتا ہے؟",
 ["Bus", "Star", "Mesh", "Tree with backup links"], ["بس", "اسٹار", "میش", "بیک اپ لنکس والی ٹری"],
 "All bus nodes share one backbone cable."),
("7.2", "medium", "The topology in which every computer is directly connected to every other computer is:", "جس ٹوپولوجی میں ہر کمپیوٹر براہِ راست ہر دوسرے کمپیوٹر سے جڑا ہو وہ ہے:",
 ["mesh", "ring", "bus", "star"], ["میش", "رنگ", "بس", "اسٹار"],
 "A full mesh links every pair of nodes."),
("7.3", "medium", "The device used to connect two different networks and choose the best path for data is a:", "دو مختلف نیٹ ورکس کو جوڑنے اور ڈیٹا کے لیے بہترین راستہ چننے والا آلہ ہے:",
 ["router", "hub", "repeater", "network interface card"], ["راؤٹر", "ہب", "ریپیٹر", "نیٹ ورک انٹرفیس کارڈ"],
 "Routers forward packets between networks using addresses."),
("7.3", "medium", "A hub sends the data it receives to:", "ہب موصول ہونے والا ڈیٹا کسے بھیجتا ہے؟",
 ["all connected computers", "only the destination computer", "only the server", "nobody"], ["تمام جڑے ہوئے کمپیوٹرز کو", "صرف منزل والے کمپیوٹر کو", "صرف سرور کو", "کسی کو نہیں"],
 "A hub broadcasts to every port; a switch sends to the right port."),
("7.4", "medium", "A network in which a single communication channel is shared by all machines is a:", "جس نیٹ ورک میں ایک ہی مواصلاتی چینل تمام مشینیں مشترکہ طور پر استعمال کریں وہ ہے:",
 ["broadcast network", "point-to-point network", "circuit network", "ring of servers"], ["براڈکاسٹ نیٹ ورک", "پوائنٹ ٹو پوائنٹ نیٹ ورک", "سرکٹ نیٹ ورک", "سرورز کا رنگ"],
 "In a broadcast network every machine receives every packet."),
("7.5", "easy", "The number of layers in the OSI reference model is:", "⟨OSI⟩ ریفرنس ماڈل میں لیئرز کی تعداد ہے:",
 ["7", "5", "4", "6"], ["⟨7⟩", "⟨5⟩", "⟨4⟩", "⟨6⟩"],
 "OSI has seven layers."),
("7.5", "medium", "The lowest layer of the OSI model, which deals with cables and signals, is the:", "⟨OSI⟩ ماڈل کی سب سے نچلی لیئر جو کیبلز اور سگنلز سے متعلق ہے:",
 ["physical layer", "data link layer", "network layer", "application layer"], ["فزیکل لیئر", "ڈیٹا لنک لیئر", "نیٹ ورک لیئر", "ایپلی کیشن لیئر"],
 "Layer 1 transmits raw bits."),
("7.5", "hard", "Routing of packets from source to destination is the job of the OSI:", "پیکٹس کو منبع سے منزل تک راستہ دینا ⟨OSI⟩ کی کس لیئر کا کام ہے؟",
 ["network layer", "session layer", "presentation layer", "physical layer"], ["نیٹ ورک لیئر", "سیشن لیئر", "پریزنٹیشن لیئر", "فزیکل لیئر"],
 "Layer 3 handles logical addressing and routing."),
], SHORT=[
("7.1", "easy", "Define computer network. Write any two advantages of networking.", "کمپیوٹر نیٹ ورک کی تعریف کیجیے۔ نیٹ ورکنگ کے کوئی سے دو فوائد لکھیے۔",
 "A computer network is a group of two or more computers and other devices connected through communication media so that they can share data and resources. Advantages: (i) resource sharing — printers, scanners, files and Internet connection can be shared; (ii) communication — users can exchange messages and files through e-mail and chat. Data can also be stored centrally and backed up easily."),
("7.1", "medium", "Differentiate between LAN and WAN.", "⟨LAN⟩ اور ⟨WAN⟩ میں فرق بیان کیجیے۔",
 "A LAN (Local Area Network) connects computers in a small area such as a room, building or campus; it is privately owned, has high data rates and few errors, and is cheap to set up. A WAN (Wide Area Network) connects computers across cities, countries or continents using telephone lines, microwave or satellite links; it has lower speed, more errors and high cost, and is often owned by many organisations. The Internet is a WAN."),
("7.1", "medium", "What is a MAN? Write its limitations.", "⟨MAN⟩ کیا ہے؟ اس کی حدود لکھیے۔",
 "A MAN (Metropolitan Area Network) is a network that covers a city or a large town, connecting several LANs, e.g. a cable TV network or the network of a bank's branches within a city. Limitations: (i) it is more costly and complex to set up and maintain than a LAN; (ii) it is slower and more prone to errors than a LAN; (iii) security is harder to manage because data travels over a larger area."),
("7.2", "easy", "What is network topology? Name any four topologies.", "نیٹ ورک ٹوپولوجی کیا ہے؟ کوئی سی چار ٹوپولوجیز کے نام لکھیے۔",
 "Network topology is the physical or logical arrangement (layout) of computers, cables and other devices in a network, i.e. how the nodes are connected to one another. Common topologies are bus, star, ring and mesh; tree (hierarchical) and hybrid topologies are combinations of these."),
("7.2", "medium", "Write two advantages and two disadvantages of star topology.", "اسٹار ٹوپولوجی کے دو فوائد اور دو نقصانات لکھیے۔",
 "Advantages: (i) if one computer or its cable fails, the rest of the network keeps working; (ii) it is easy to add or remove computers and to find faults. Disadvantages: (i) if the central hub/switch fails, the whole network stops; (ii) it needs more cable than a bus topology because each computer has its own cable to the centre."),
("7.3", "medium", "Differentiate between a hub and a switch.", "ہب اور سوئچ میں فرق بیان کیجیے۔",
 "Both connect computers in a star LAN. A hub is a simple device that receives data on one port and sends (broadcasts) it to all other ports, so all computers share the bandwidth and collisions are more frequent. A switch is an intelligent device that reads the destination (MAC) address of each frame and sends it only to the port of the destination computer, so it is faster, reduces traffic and is more secure."),
("7.3", "medium", "Differentiate between a bridge and a router.", "برج اور راؤٹر میں فرق بیان کیجیے۔",
 "A bridge connects two LAN segments of the same type and filters traffic using physical (MAC) addresses; it works at the data link layer and keeps local traffic within each segment. A router connects two or more different networks (e.g. a LAN to the Internet), uses logical (IP) addresses to forward packets and selects the best path for them; it works at the network layer. A gateway connects networks that use different protocols."),
("7.4", "hard", "Differentiate between broadcast and point-to-point networks.", "براڈکاسٹ اور پوائنٹ ٹو پوائنٹ نیٹ ورکس میں فرق بیان کیجیے۔",
 "In a broadcast network all machines share a single communication channel; a packet sent by any machine is received by all, and an address field tells which machine it is for — the others ignore it. Small, local networks (e.g. a bus LAN, wireless LAN) are usually broadcast. In a point-to-point network there are many separate connections between pairs of machines; a packet may pass through intermediate machines, and routing is needed to find a path. Large networks (WANs) are usually point-to-point."),
("7.5", "medium", "What is the OSI model? Name its seven layers.", "⟨OSI⟩ ماڈل کیا ہے؟ اس کی سات لیئرز کے نام لکھیے۔",
 "The OSI (Open Systems Interconnection) reference model, developed by the International Organization for Standardization (ISO), is a framework that divides network communication into seven layers, each with specific functions, so that equipment from different vendors can communicate. Layers from bottom to top: 1. Physical, 2. Data Link, 3. Network, 4. Transport, 5. Session, 6. Presentation, 7. Application."),
], LONG=[
("7.1", "medium", "What is a computer network? Classify networks by geographical scale and explain LAN, MAN and WAN with their limitations.", "کمپیوٹر نیٹ ورک کیا ہے؟ جغرافیائی پیمانے کے لحاظ سے نیٹ ورکس کی درجہ بندی کیجیے اور ⟨LAN⟩، ⟨MAN⟩ اور ⟨WAN⟩ کی ان کی حدود کے ساتھ وضاحت کیجیے۔",
 "A computer network is a collection of interconnected computers and devices that share data, resources (printers, files, Internet) and communicate with one another.\n"
 "Classification by scale:\n"
 "1. LAN (Local Area Network): covers a small area — a room, building or campus (up to a few kilometres). Uses cables (twisted pair, fibre) or Wi-Fi; high speed (e.g. 100 Mbps–1 Gbps or more), low error rate, privately owned and cheap. Example: a school computer lab. Limitations: limited distance; number of computers is limited; a server failure may affect all users; needs administration and security.\n"
 "2. MAN (Metropolitan Area Network): covers a city, connecting several LANs, e.g. cable TV networks, branches of a bank in Karachi, a university's campuses in one city. Uses fibre-optic cable or microwave links. Limitations: costly to install and maintain; more complex; slower and less secure than a LAN; may need a service provider's lines.\n"
 "3. WAN (Wide Area Network): covers a large geographical area — countries and continents, using telephone lines, fibre, microwave and satellites. Examples: the Internet, airline reservation systems, multinational company networks. Limitations: very costly; lower speed and higher error rate than LANs; complex to manage; data travels through public networks so security is a major concern; often depends on telecom companies.\n"
 "(A PAN — Personal Area Network — connects devices around one person, e.g. Bluetooth.)"),
("7.2", "medium", "What is network topology? Explain bus, star, ring and mesh topologies with diagrams, advantages and disadvantages.", "نیٹ ورک ٹوپولوجی کیا ہے؟ بس، اسٹار، رنگ اور میش ٹوپولوجیز کی خاکوں، فوائد اور نقصانات کے ساتھ وضاحت کیجیے۔",
 "Network topology is the layout or pattern in which computers (nodes) are connected in a network.\n"
 "1. Bus topology: all computers are connected to a single main cable (backbone) with terminators at both ends. Diagram: a straight line with computers hanging from it. Advantages: easy to install, needs the least cable, cheap. Disadvantages: a break in the backbone stops the whole network; performance falls as more computers are added; faults are hard to find.\n"
 "2. Star topology: every computer is connected by its own cable to a central hub or switch. Diagram: computers around a central box. Advantages: failure of one computer does not affect others; easy to add/remove computers and locate faults. Disadvantages: if the hub fails the network stops; more cable is needed.\n"
 "3. Ring topology: each computer is connected to exactly two neighbours forming a closed loop; data travels around the ring in one direction (often using a token). Diagram: computers on a circle. Advantages: equal access for all; no collisions; good performance under heavy load. Disadvantages: failure of one computer or link can break the ring; adding computers disturbs the network.\n"
 "4. Mesh topology: every computer is directly connected to every other computer (full mesh needs n(n−1)/2 links). Diagram: nodes with lines joining every pair. Advantages: very reliable — if one link fails data takes another path; no traffic problems; secure. Disadvantages: very costly and needs a lot of cabling; difficult to install and manage.\n"
 "(Tree topology connects star networks in a hierarchy; hybrid combines two or more topologies.)"),
("7.3", "medium", "Describe the network devices hub, switch, repeater, bridge, router and gateway. Which device is used to connect two networks?", "نیٹ ورک آلات ہب، سوئچ، ریپیٹر، برج، راؤٹر اور گیٹ وے بیان کیجیے۔ دو نیٹ ورکس کو جوڑنے کے لیے کون سا آلہ استعمال ہوتا ہے؟",
 "1. Network Interface Card (NIC): fitted in each computer to connect it to the network; has a unique MAC address.\n"
 "2. Hub: a central connecting device in a star LAN. It receives data on one port and broadcasts it to all other ports. Simple and cheap, but wastes bandwidth and causes collisions.\n"
 "3. Switch: like a hub but intelligent; it learns the MAC address of each connected computer and sends each frame only to the destination port. Faster, more secure and efficient.\n"
 "4. Repeater: regenerates and amplifies weak signals so that they can travel longer distances on a cable; works at the physical layer.\n"
 "5. Bridge: connects two LAN segments (of the same type), filters traffic by MAC address and passes only the frames meant for the other segment; reduces traffic; works at the data link layer.\n"
 "6. Router: connects two or more different networks (e.g. LANs into a WAN or a LAN to the Internet). It reads the logical (IP) address of each packet and uses a routing table to send it by the best path; works at the network layer.\n"
 "7. Gateway: connects networks that use different protocols or architectures and converts data from one protocol to the other; can work at all layers.\n"
 "To connect two networks: a bridge is used to connect two similar LANs, a router to connect two (different) networks and choose routes between them, and a gateway when the networks use different protocols. Modems connect computers/networks over telephone lines."),
("7.5", "hard", "Explain the OSI reference model and the functions of each of its seven layers. Also differentiate between broadcast and point-to-point networks.", "⟨OSI⟩ ریفرنس ماڈل اور اس کی ساتوں لیئرز کے افعال کی وضاحت کیجیے۔ نیز براڈکاسٹ اور پوائنٹ ٹو پوائنٹ نیٹ ورکس میں فرق بیان کیجیے۔",
 "The OSI (Open Systems Interconnection) reference model was developed by ISO to standardise network communication. It divides communication into seven layers; each layer provides services to the layer above and uses the services of the layer below.\n"
 "7. Application layer: provides network services directly to users and applications — e-mail, file transfer, web browsing (e.g. HTTP, FTP, SMTP).\n"
 "6. Presentation layer: translates data into a common format; handles encryption/decryption and compression.\n"
 "5. Session layer: establishes, manages and ends sessions (dialogues) between applications; adds checkpoints for recovery.\n"
 "4. Transport layer: provides reliable end-to-end delivery; divides messages into segments, numbers them, controls flow and errors, and reassembles them (e.g. TCP).\n"
 "3. Network layer: handles logical (IP) addressing and routing of packets from source to destination across networks; routers work here.\n"
 "2. Data link layer: groups bits into frames, adds physical (MAC) addresses, detects and corrects transmission errors on a single link; switches and bridges work here.\n"
 "1. Physical layer: transmits raw bits over the medium; defines cables, connectors, voltages and signals; hubs and repeaters work here.\n"
 "Broadcast vs point-to-point networks:\n"
 "• Broadcast: one shared channel; every packet is received by all machines, and the address field decides which machine processes it. Used in small/local networks (bus LAN, Wi-Fi). Can also send to all (broadcasting) or a group (multicasting).\n"
 "• Point-to-point: many links each connecting a pair of machines; packets may travel through intermediate nodes, so routing algorithms are needed. Used in large networks/WANs. Transmission with exactly one sender and one receiver is called unicasting."),
])

# ───────────────────────── Unit 8: Internet, E-mail and Computer Security ─────────────────────────
U[8] = dict(MCQ=[
("8.1", "easy", "The Internet is best described as a:", "انٹرنیٹ کی بہترین تعریف ہے:",
 ["worldwide network of interconnected computer networks", "single large computer in the USA", "type of word processor", "local network inside one office"], ["باہم جڑے ہوئے کمپیوٹر نیٹ ورکس کا عالمی نیٹ ورک", "امریکا میں رکھا ایک بڑا کمپیوٹر", "ورڈ پروسیسر کی ایک قسم", "ایک دفتر کے اندر مقامی نیٹ ورک"],
 "The Internet is a network of networks spread across the world."),
("8.1", "easy", "A program used to open and view web pages is called a:", "ویب صفحات کھولنے اور دیکھنے کے لیے استعمال ہونے والا پروگرام کہلاتا ہے:",
 ["web browser", "compiler", "spreadsheet", "device driver"], ["ویب براؤزر", "کمپائلر", "اسپریڈ شیٹ", "ڈیوائس ڈرائیور"],
 "Browsers such as Chrome and Firefox display web pages."),
("8.2", "easy", "HTML stands for:", "⟨HTML⟩ سے مراد ہے:",
 ["HyperText Markup Language", "High Transfer Machine Language", "HyperText Mailing Link", "Home Tool Markup Language"], ["⟨HyperText Markup Language⟩", "⟨High Transfer Machine Language⟩", "⟨HyperText Mailing Link⟩", "⟨Home Tool Markup Language⟩"],
 "HTML is the markup language used to build web pages."),
("8.2", "medium", "In HTML, tags are written inside:", "⟨HTML⟩ میں ٹیگز کس کے اندر لکھے جاتے ہیں؟",
 ["angle brackets < >", "square brackets [ ]", "curly braces { }", "double quotes \" \""], ["زاویائی بریکٹ ⟨< >⟩", "چوکور بریکٹ ⟨[ ]⟩", "مڑی ہوئی بریکٹ ⟨{ }⟩", "دہرے واوین ⟨\" \"⟩"],
 "Every HTML tag is enclosed in < and >, e.g. <body>."),
("8.2", "medium", "The HTML tag used to create a hyperlink is:", "ہائپر لنک بنانے کے لیے استعمال ہونے والا ⟨HTML⟩ ٹیگ ہے:",
 ["<a>", "<p>", "<br>", "<img>"], ["⟨<a>⟩", "⟨<p>⟩", "⟨<br>⟩", "⟨<img>⟩"],
 "The anchor tag <a href=\"...\"> makes a link."),
("8.3", "easy", "The protocol used to send e-mail from a client to a mail server is:", "ای میل کو کلائنٹ سے میل سرور کی طرف بھیجنے والا پروٹوکول ہے:",
 ["SMTP", "FTP", "HTTP", "Telnet"], ["⟨SMTP⟩", "⟨FTP⟩", "⟨HTTP⟩", "⟨Telnet⟩"],
 "SMTP (Simple Mail Transfer Protocol) sends and relays e-mail."),
("8.3", "medium", "The protocol that downloads e-mail from the mail server to the user's computer is:", "جو پروٹوکول ای میل کو میل سرور سے صارف کے کمپیوٹر پر ڈاؤن لوڈ کرتا ہے وہ ہے:",
 ["POP3", "SMTP", "FTP", "HTML"], ["⟨POP3⟩", "⟨SMTP⟩", "⟨FTP⟩", "⟨HTML⟩"],
 "POP3 (Post Office Protocol 3) retrieves mail from the server."),
("8.3", "easy", "Files are uploaded to and downloaded from a server on the Internet using:", "انٹرنیٹ پر سرور سے فائلیں اپ لوڈ اور ڈاؤن لوڈ کرنے کے لیے استعمال ہوتا ہے:",
 ["FTP", "SMTP", "POP3", "HTML"], ["⟨FTP⟩", "⟨SMTP⟩", "⟨POP3⟩", "⟨HTML⟩"],
 "FTP = File Transfer Protocol."),
("8.3", "medium", "The basic set of protocols on which the Internet works is:", "انٹرنیٹ جن بنیادی پروٹوکولز پر کام کرتا ہے وہ ہیں:",
 ["TCP/IP", "SMTP/POP", "HTML/XML", "OSI/ISO"], ["⟨TCP/IP⟩", "⟨SMTP/POP⟩", "⟨HTML/XML⟩", "⟨OSI/ISO⟩"],
 "TCP breaks data into packets and IP addresses and routes them."),
("8.3", "medium", "In the e-mail address ali@school.edu.pk, the part after the @ sign is the:", "ای میل ایڈریس ⟨ali@school.edu.pk⟩ میں ⟨@⟩ کے بعد والا حصہ کہلاتا ہے:",
 ["domain name", "user name", "password", "protocol"], ["ڈومین نیم", "یوزر نیم", "پاس ورڈ", "پروٹوکول"],
 "user@domain: the domain identifies the mail server's organisation."),
("8.4", "easy", "A computer virus is a:", "کمپیوٹر وائرس ایک:",
 ["program that damages data and spreads itself", "hardware fault", "kind of bacteria in the computer", "type of input device"], ["پروگرام ہے جو ڈیٹا کو نقصان پہنچاتا اور خود کو پھیلاتا ہے", "ہارڈ ویئر کی خرابی ہے", "کمپیوٹر میں بیکٹیریا کی ایک قسم ہے", "ان پٹ آلے کی ایک قسم ہے"],
 "A virus is malicious self-copying software."),
("8.4", "easy", "'Brain', one of the first viruses for PCs, was written in:", "پرسنل کمپیوٹرز کے اولین وائرسوں میں سے ایک ⟨Brain⟩ کہاں لکھا گیا؟",
 ["Pakistan", "the USA", "Japan", "Germany"], ["پاکستان", "امریکا", "جاپان", "جرمنی"],
 "Brain (1986) was created in Lahore."),
("8.4", "medium", "A virus that infects the boot record of a disk is called a:", "جو وائرس ڈسک کے بوٹ ریکارڈ کو متاثر کرے وہ کہلاتا ہے:",
 ["boot sector virus", "macro virus", "file virus", "logic bomb"], ["بوٹ سیکٹر وائرس", "میکرو وائرس", "فائل وائرس", "لاجک بم"],
 "Boot sector viruses load when the computer starts."),
("8.4", "medium", "A virus that is written in the macro language of programs such as MS Word is a:", "جو وائرس ⟨MS Word⟩ جیسے پروگرامز کی میکرو زبان میں لکھا جائے وہ ہے:",
 ["macro virus", "boot sector virus", "worm", "Trojan horse"], ["میکرو وائرس", "بوٹ سیکٹر وائرس", "ورم", "ٹروجن ہارس"],
 "Macro viruses infect documents and templates."),
("8.4", "medium", "A harmful program that looks useful but secretly does damage is a:", "جو نقصان دہ پروگرام بظاہر مفید لگے مگر خفیہ طور پر نقصان پہنچائے وہ ہے:",
 ["Trojan horse", "compiler", "device driver", "spreadsheet"], ["ٹروجن ہارس", "کمپائلر", "ڈیوائس ڈرائیور", "اسپریڈ شیٹ"],
 "Trojans disguise themselves as useful software."),
("8.4", "medium", "A program that copies itself across a network without attaching to other files is a:", "جو پروگرام دوسری فائلوں سے جڑے بغیر خود کو نیٹ ورک پر نقل کرتا جائے وہ ہے:",
 ["worm", "macro virus", "boot sector virus", "utility"], ["ورم", "میکرو وائرس", "بوٹ سیکٹر وائرس", "یوٹیلیٹی"],
 "Worms spread on their own through networks."),
("8.5", "easy", "Computer viruses commonly spread through:", "کمپیوٹر وائرس عموماً کس کے ذریعے پھیلتے ہیں؟",
 ["infected USB drives and e-mail attachments", "the monitor's power cable", "keyboard cleaning", "printing documents"], ["متاثرہ ⟨USB⟩ ڈرائیوز اور ای میل اٹیچمنٹس", "مانیٹر کی بجلی کی تار", "کی بورڈ کی صفائی", "دستاویزات کی پرنٹنگ"],
 "Infected removable media and attachments carry viruses."),
("8.5", "medium", "Which one of the following is a symptom of a virus infection?", "درج ذیل میں سے کون سی وائرس کے حملے کی علامت ہے؟",
 ["Files disappear and the computer becomes very slow", "The monitor is clean", "The printer has paper", "The keyboard has 104 keys"], ["فائلیں غائب ہونا اور کمپیوٹر کا بہت سست ہو جانا", "مانیٹر صاف ہونا", "پرنٹر میں کاغذ ہونا", "کی بورڈ میں ⟨104⟩ کیز ہونا"],
 "Lost files and slowness are typical signs."),
("8.6", "easy", "Which one of the following is an antivirus program?", "درج ذیل میں سے کون سا اینٹی وائرس پروگرام ہے؟",
 ["Kaspersky", "MS PowerPoint", "Linux", "Oracle"], ["⟨Kaspersky⟩", "⟨MS PowerPoint⟩", "⟨Linux⟩", "⟨Oracle⟩"],
 "Kaspersky is a well-known antivirus."),
("8.6", "medium", "Antivirus software must be updated regularly so that it can:", "اینٹی وائرس سافٹ ویئر کو باقاعدگی سے اپ ڈیٹ کرنا ضروری ہے تاکہ وہ:",
 ["detect newly created viruses", "print faster", "increase RAM", "speed up the monitor"], ["نئے بنائے گئے وائرس پکڑ سکے", "تیزی سے پرنٹ کر سکے", "⟨RAM⟩ بڑھا سکے", "مانیٹر کو تیز کر سکے"],
 "Updates add signatures of new viruses."),
("8.6", "medium", "Software or hardware that blocks unauthorised access to a network is called a:", "جو سافٹ ویئر یا ہارڈ ویئر نیٹ ورک تک غیر مجاز رسائی روکے وہ کہلاتا ہے:",
 ["firewall", "compiler", "router table", "bar code reader"], ["فائر وال", "کمپائلر", "راؤٹر ٹیبل", "بار کوڈ ریڈر"],
 "A firewall filters incoming and outgoing traffic."),
], SHORT=[
("8.1", "easy", "What is the Internet? Write any three of its uses.", "انٹرنیٹ کیا ہے؟ اس کے کوئی سے تین استعمال لکھیے۔",
 "The Internet is a worldwide network of millions of computer networks connected together, which communicate using the TCP/IP protocols. Uses: (i) communication through e-mail, chat and video calls; (ii) searching information on the World Wide Web for study and research; (iii) online shopping, banking and bill payment. It is also used for downloading software, e-learning and entertainment."),
("8.1", "medium", "Differentiate between the Internet and the World Wide Web.", "انٹرنیٹ اور ورلڈ وائیڈ ویب میں فرق بیان کیجیے۔",
 "The Internet is the global network itself — the hardware, cables, routers and computers connected using TCP/IP. The World Wide Web (WWW) is one service that runs on the Internet: a huge collection of linked web pages (hypertext documents) stored on web servers and viewed with a browser using HTTP. E-mail, FTP and chat are other Internet services, so the WWW is only a part of the Internet."),
("8.1", "medium", "What is a URL? Explain its parts with an example.", "⟨URL⟩ کیا ہے؟ ایک مثال کے ذریعے اس کے حصے واضح کیجیے۔",
 "A URL (Uniform Resource Locator) is the complete address of a resource (web page or file) on the Internet. Example: https://www.example.com/admissions/form.html\n"
 "(i) https — the protocol used to fetch the page; (ii) www.example.com — the domain name of the web server; (iii) /admissions/form.html — the path and file name of the page on that server."),
("8.2", "medium", "What is HTML? Write the basic structure of an HTML document.", "⟨HTML⟩ کیا ہے؟ ⟨HTML⟩ دستاویز کا بنیادی ڈھانچہ لکھیے۔",
 "HTML (HyperText Markup Language) is the language used to create web pages. It uses tags in angle brackets to mark headings, paragraphs, links and images, which the browser displays.\n"
 "<html>\n"
 "<head>\n"
 "<title>My Page</title>\n"
 "</head>\n"
 "<body>\n"
 "<h1>Welcome</h1>\n"
 "<p>This is my first web page.</p>\n"
 "</body>\n"
 "</html>\n"
 "The <head> holds the title; the <body> holds the visible content."),
("8.3", "medium", "Differentiate between SMTP and POP3.", "⟨SMTP⟩ اور ⟨POP3⟩ میں فرق بیان کیجیے۔",
 "SMTP (Simple Mail Transfer Protocol) is used to send e-mail: it carries the message from the sender's mail program to the mail server and from one mail server to another. POP3 (Post Office Protocol version 3) is used to receive e-mail: it downloads messages from the mail server to the user's computer, usually removing them from the server. SMTP 'pushes' mail; POP3 'pulls' it."),
("8.3", "medium", "What is a protocol? Write the full forms and uses of TCP/IP, HTTP and FTP.", "پروٹوکول کیا ہے؟ ⟨TCP/IP، HTTP⟩ اور ⟨FTP⟩ کے مکمل نام اور استعمال لکھیے۔",
 "A protocol is a set of rules that computers follow to communicate over a network.\n"
 "TCP/IP — Transmission Control Protocol / Internet Protocol: the basic protocols of the Internet; TCP divides data into packets and checks delivery, IP addresses and routes the packets.\n"
 "HTTP — HyperText Transfer Protocol: transfers web pages from web servers to browsers.\n"
 "FTP — File Transfer Protocol: uploads and downloads files between computers."),
("8.3", "easy", "What is e-mail? Write any three advantages of e-mail.", "ای میل کیا ہے؟ ای میل کے کوئی سے تین فوائد لکھیے۔",
 "E-mail (electronic mail) is a method of sending and receiving messages and files electronically over the Internet, using an e-mail address such as name@domain.com. Advantages: (i) it is very fast — a message reaches anywhere in the world within seconds; (ii) it is cheap, costing almost nothing per message; (iii) files such as documents and pictures can be attached, and the same message can be sent to many people at once."),
("8.4", "easy", "What is a computer virus? Write the names of any three viruses.", "کمپیوٹر وائرس کیا ہے؟ کوئی سے تین وائرسوں کے نام لکھیے۔",
 "A computer virus is a small malicious program that attaches itself to files or the boot area of a disk, copies itself to other files and computers, and damages or deletes data, slows down the computer or disturbs its working, usually without the user's knowledge. Examples: Brain, Michelangelo, Melissa (also ILOVEYOU and CIH/Chernobyl)."),
("8.4", "medium", "Differentiate between a virus and a worm.", "وائرس اور ورم میں فرق بیان کیجیے۔",
 "A virus attaches itself to a host file or boot sector and spreads only when the infected file is run or the infected disk is used, so it needs human action. A worm is a standalone program that does not need a host file; it copies itself automatically from computer to computer over networks (e.g. through e-mail or security holes), using up bandwidth and memory."),
("8.4", "medium", "Describe boot sector and file viruses.", "بوٹ سیکٹر وائرس اور فائل وائرس بیان کیجیے۔",
 "A boot sector virus infects the boot sector (boot record) of a hard disk or removable disk; it is loaded into memory every time the computer starts from that disk and then infects other disks, e.g. Brain, Michelangelo. A file (program) virus attaches itself to executable files such as .exe and .com; when the infected program is run, the virus becomes active and infects other programs."),
("8.5", "easy", "Write any three ways through which viruses spread.", "وائرس پھیلنے کے کوئی سے تین طریقے لکھیے۔",
 "(i) Using infected USB flash drives, CDs or other removable disks. (ii) Opening infected e-mail attachments or clicking harmful links. (iii) Downloading infected files, pirated software or games from the Internet. Viruses also spread across computer networks through shared files."),
("8.5", "medium", "Write any three symptoms of a virus-infected computer.", "وائرس سے متاثرہ کمپیوٹر کی کوئی سی تین علامات لکھیے۔",
 "(i) The computer becomes very slow, hangs or restarts by itself. (ii) Files or folders disappear, become corrupted or change in size. (iii) Strange messages, pictures or sounds appear on the screen. Other signs: programs fail to open, disk space decreases without reason, and the computer fails to boot."),
("8.6", "easy", "What is antivirus software? Give the names of three antivirus programs.", "اینٹی وائرس سافٹ ویئر کیا ہے؟ تین اینٹی وائرس پروگرامز کے نام لکھیے۔",
 "Antivirus software is a utility program that scans memory, disks and files to detect, quarantine and remove computer viruses and other malware, and protects the computer from new infections in real time. Examples: Norton Antivirus, McAfee, Kaspersky (also Avast, AVG, Microsoft Defender)."),
("8.6", "medium", "Write any three precautions to protect a computer from viruses.", "کمپیوٹر کو وائرسوں سے بچانے کی کوئی سی تین احتیاطی تدابیر لکھیے۔",
 "(i) Install a good antivirus program and keep it updated; scan USB drives before opening them. (ii) Do not open e-mail attachments or links from unknown senders, and do not download pirated software. (iii) Keep regular backups of important data. Also use a firewall, keep the operating system updated and use strong passwords."),
("8.6", "medium", "Why should antivirus software be updated regularly?", "اینٹی وائرس سافٹ ویئر کو باقاعدگی سے اپ ڈیٹ کیوں کرنا چاہیے؟",
 "Antivirus programs recognise viruses mainly by matching their 'signatures' (patterns of code) stored in a virus definition database. New viruses are created every day, and an old database does not contain their signatures, so the antivirus cannot detect them. Regular updates add the signatures of new viruses and improve the scanning engine, keeping protection up to date."),
], LONG=[
("8.1", "easy", "What is e-mail? Explain how an e-mail is sent and received, and describe the parts of an e-mail address and of an e-mail message.", "ای میل کیا ہے؟ وضاحت کیجیے کہ ای میل کیسے بھیجی اور وصول کی جاتی ہے، اور ای میل ایڈریس اور ای میل پیغام کے حصے بیان کیجیے۔",
 "E-mail (electronic mail) is the exchange of digital messages, with or without attached files, between users over the Internet.\n"
 "Sending and receiving: the sender writes a message in a mail program or webmail and clicks Send. Using SMTP, the message goes to the sender's mail server, which finds the recipient's mail server from the domain name and passes the message to it (again by SMTP). The message waits in the recipient's mailbox on that server. When the recipient opens the mail program, it downloads the message using POP3 (or reads it on the server with IMAP).\n"
 "Parts of an e-mail address (e.g. sana.khan@example.com): user name (sana.khan) identifies the mailbox; @ separates the two parts; domain name (example.com) identifies the mail server/organisation, where .com is the top-level domain.\n"
 "Parts of a message: To (recipient's address), Cc and Bcc (copies to others; Bcc addresses are hidden), Subject (a short title), Body (the actual message), Attachments (files sent with the message), and the From address and date added automatically.\n"
 "Advantages: fast, cheap, can reach many people at once, keeps a record. Disadvantages: spam, viruses in attachments, needs Internet access."),
("8.2", "medium", "What is HTML? Explain the structure of an HTML document and any six commonly used HTML tags with examples.", "⟨HTML⟩ کیا ہے؟ ⟨HTML⟩ دستاویز کا ڈھانچہ اور کوئی سے چھ عام استعمال ہونے والے ⟨HTML⟩ ٹیگز مثالوں کے ساتھ بیان کیجیے۔",
 "HTML (HyperText Markup Language) is the standard language for creating web pages. An HTML file is a plain text file (saved with .html or .htm) containing text marked up with tags. Tags are written in angle brackets; most come in pairs — an opening tag <p> and a closing tag </p>. The browser reads the tags and displays the page.\n"
 "Structure:\n"
 "<html>\n"
 "<head>\n"
 "<title>School Page</title>\n"
 "</head>\n"
 "<body>\n"
 "<h1>Our School</h1>\n"
 "<p>Welcome to our website.</p>\n"
 "</body>\n"
 "</html>\n"
 "<html> encloses the whole document; <head> contains information about the page such as the <title> shown on the browser tab; <body> contains everything displayed in the window.\n"
 "Common tags:\n"
 "1. <h1> to <h6>: headings, <h1> largest, e.g. <h1>Results</h1>.\n"
 "2. <p>: a paragraph, e.g. <p>Classes start at 8 am.</p>.\n"
 "3. <br>: a line break (no closing tag).\n"
 "4. <b> and <i>: bold and italic text, e.g. <b>Note</b>.\n"
 "5. <a href=\"...\">: a hyperlink, e.g. <a href=\"page2.html\">Next page</a>.\n"
 "6. <img src=\"...\">: displays a picture, e.g. <img src=\"logo.png\">.\n"
 "Others: <ul>/<ol> with <li> for lists, <table>, <tr> and <td> for tables."),
("8.3", "medium", "What is the Internet? Explain the common Internet protocols TCP/IP, HTTP, FTP, SMTP and POP3.", "انٹرنیٹ کیا ہے؟ عام انٹرنیٹ پروٹوکولز ⟨TCP/IP، HTTP، FTP، SMTP⟩ اور ⟨POP3⟩ کی وضاحت کیجیے۔",
 "The Internet is a global network of interconnected computer networks that exchange data using a common set of rules (protocols). It provides services such as the World Wide Web, e-mail, file transfer and chat. A protocol is a set of rules about how data is formatted, sent, received and checked.\n"
 "1. TCP/IP (Transmission Control Protocol / Internet Protocol): the basic protocol suite of the Internet. TCP breaks a message into small packets, numbers them, checks that all arrive without error and reassembles them in order at the destination, asking for lost packets again. IP gives every computer a unique IP address (e.g. 192.168.1.10) and routes each packet across networks to the correct address.\n"
 "2. HTTP (HyperText Transfer Protocol): used by web browsers and web servers to request and send web pages. When a URL is typed, the browser sends an HTTP request and the server replies with the page. HTTPS is its secure, encrypted form.\n"
 "3. FTP (File Transfer Protocol): used to upload and download files between a client and a server, e.g. putting a website's files on a web server.\n"
 "4. SMTP (Simple Mail Transfer Protocol): used to send e-mail from the sender's mail client to the mail server and between mail servers.\n"
 "5. POP3 (Post Office Protocol version 3): used by a mail client to download messages from the mail server to the user's computer. (IMAP is another protocol that keeps mail on the server and synchronises it across devices.)"),
("8.4", "medium", "What is a computer virus? Explain the different types of viruses and other malicious programs.", "کمپیوٹر وائرس کیا ہے؟ وائرسوں اور دیگر نقصان دہ پروگرامز کی مختلف اقسام کی وضاحت کیجیے۔",
 "A computer virus is a program written to harm computers. It attaches itself to files or disk areas, replicates (copies itself) to other files and computers, and may delete or corrupt data, slow down the system or display unwanted messages. The first PC virus 'Brain' was made in Pakistan in 1986.\n"
 "Types of viruses:\n"
 "1. Boot sector virus: infects the boot sector of disks and activates whenever the computer starts from the infected disk, e.g. Brain, Michelangelo.\n"
 "2. File (program) virus: attaches to executable files (.exe, .com); runs when the program is run and infects other programs, e.g. CIH (Chernobyl).\n"
 "3. Macro virus: written in the macro language of applications such as MS Word and Excel; spreads through documents, e.g. Melissa.\n"
 "4. Multipartite virus: infects both boot sectors and files.\n"
 "5. Polymorphic virus: changes its code each time it infects, so it is hard for antivirus to detect.\n"
 "6. Stealth virus: hides the changes it makes to files to avoid detection.\n"
 "Other malicious programs (malware):\n"
 "• Worm: a standalone program that spreads automatically through networks, e.g. ILOVEYOU spread by e-mail.\n"
 "• Trojan horse: looks like a useful program but secretly harms the computer or opens it to hackers; it does not replicate.\n"
 "• Logic/time bomb: hidden code that activates on a certain date or event.\n"
 "• Spyware: secretly collects user information."),
("8.5", "medium", "How do viruses spread? Describe the symptoms of a virus attack and the damage viruses can cause.", "وائرس کیسے پھیلتے ہیں؟ وائرس کے حملے کی علامات اور وائرسوں سے ہونے والے نقصانات بیان کیجیے۔",
 "Ways viruses spread:\n"
 "1. Infected removable media: USB flash drives, memory cards, CDs and external disks used on infected computers.\n"
 "2. E-mail attachments and links from unknown or fake senders.\n"
 "3. Downloading files, free or pirated software, games and music from untrusted websites.\n"
 "4. Computer networks: shared folders and files on a LAN or the Internet.\n"
 "5. Pirated (illegally copied) software and infected programs.\n"
 "Symptoms of a virus attack:\n"
 "• The computer runs slowly, hangs or restarts on its own.\n"
 "• Files and folders disappear, get corrupted or their size changes.\n"
 "• Unusual messages, images or sounds appear.\n"
 "• Programs do not open or behave strangely; the computer may fail to boot.\n"
 "• Free disk space or memory decreases without reason; unknown files appear.\n"
 "Damage caused:\n"
 "• Deletion or corruption of data and programs; formatting of disks.\n"
 "• Loss of time and money in recovery; reduced productivity.\n"
 "• Theft of passwords and personal or financial information.\n"
 "• Network slowdown and spreading to other computers."),
("8.6", "medium", "What is antivirus software? How does it work? Describe the measures to protect a computer system from viruses.", "اینٹی وائرس سافٹ ویئر کیا ہے؟ یہ کیسے کام کرتا ہے؟ کمپیوٹر سسٹم کو وائرسوں سے محفوظ رکھنے کی تدابیر بیان کیجیے۔",
 "Antivirus software is a utility program that detects, prevents and removes viruses and other malware. Examples: Norton Antivirus, McAfee, Kaspersky, Avast, AVG, ESET NOD32, Microsoft Defender.\n"
 "How it works:\n"
 "• Signature scanning: compares files with a database of known virus signatures (code patterns).\n"
 "• Heuristic/behaviour analysis: looks for suspicious behaviour to detect new or changed viruses.\n"
 "• Real-time protection: checks files as they are opened, downloaded or copied.\n"
 "• When a virus is found it can clean (repair) the file, quarantine it or delete it.\n"
 "• The virus definitions must be updated regularly to catch new viruses.\n"
 "Protective measures:\n"
 "1. Install reliable antivirus software and keep it updated; scan the system regularly.\n"
 "2. Scan USB drives and downloaded files before opening them.\n"
 "3. Do not open e-mail attachments or links from unknown senders.\n"
 "4. Use licensed software; avoid pirated software and untrusted websites.\n"
 "5. Keep the operating system and programs updated with security patches.\n"
 "6. Use a firewall to block unauthorised network access.\n"
 "7. Take regular backups of important data on separate media.\n"
 "8. Use strong passwords and limit user access rights."),
])
