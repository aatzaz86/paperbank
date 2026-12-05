"""Federal Board Computer Science 10 (SSC-II, NCP 2022-23), FBISE Assessment Framework domains A-H (2025 AF, Scheme of Studies 2009).
Units are the AF domains: 1 A Computer Systems, 2 B Computational Thinking and Algorithms, 3 C Programming Fundamentals,
4 D Data and Analysis, 5 E Applications of Computer Science, 6 F Impacts of Computing, 7 G Digital Literacy, 8 H Entrepreneurship.
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ (2 marks) / ERQ (5 marks): (slo, diff, q, ans). Code goes between ``` marks."""

U = {}

U[1] = dict(MCQ=[
("A-03", "easy", "Which of the following is an example of system software?", ["Windows operating system", "Microsoft Word", "Google Chrome", "Adobe Photoshop"], "The OS manages the hardware."),
("A-02", "easy", "Why does an operating system use process scheduling?", ["To run several processes efficiently", "To slow programs down", "To delete files", "To increase screen brightness"], "The CPU is shared between processes."),
("A-01", "medium", "The binary equivalent of the hexadecimal digit F is:", ["1111", "1010", "1110", "0111"], "F = 15 = 1111."),
("A-01", "easy", "How many bits are used in standard ASCII?", ["7", "8", "16", "32"], "Standard ASCII has 128 characters."),
("A-01", "easy", "Which encoding can represent characters of Urdu, Chinese and English together?", ["Unicode", "ASCII", "BCD", "Binary only"], "Unicode covers world scripts."),
("A-01", "medium", "The decimal number 25 in binary is:", ["11001", "10101", "11010", "10011"], "16 + 8 + 1."),
("A-01", "medium", "The octal number 17 is equal to decimal:", ["15", "17", "13", "8"], "1×8 + 7."),
("A-01", "easy", "The base of the hexadecimal number system is:", ["16", "8", "2", "10"], "Digits 0-9, A-F."),
("A-02", "easy", "Which part of the operating system decides which process gets the CPU next?", ["Scheduler", "Compiler", "Editor", "Linker"], "Process management."),
("A-02", "medium", "A situation in which two processes wait for each other's resources forever is called:", ["Deadlock", "Multitasking", "Paging", "Booting"], "Circular wait."),
("A-02", "easy", "Which operating system function keeps track of free and used RAM?", ["Memory management", "File management", "Device driver", "Spooling"], "Allocation of memory."),
("A-02", "medium", "An operating system that must respond within a fixed time, as in an aircraft control system, is:", ["Real-time OS", "Batch OS", "Single-user OS", "Time-sharing OS only"], "Strict deadlines."),
("A-03", "easy", "A program that translates a whole high-level program into machine code at once is a:", ["Compiler", "Interpreter", "Assembler", "Loader"], "Whole program."),
("A-03", "easy", "An IDE provides:", ["An editor, debugger and run tools in one place", "Only a web browser", "Only a spreadsheet", "Only antivirus"], "Integrated Development Environment."),
("A-03", "medium", "GitHub is an example of a:", ["Code repository", "Compiler", "Operating system", "Spreadsheet"], "Stores and shares code."),
("A-02", "medium", "Device drivers are needed so that:", ["The OS can communicate with hardware devices", "Programs run faster", "Files are compressed", "Viruses are removed"], "Interface to hardware."),
("A-01", "hard", "In 8-bit two's complement, the number -5 is written as:", ["11111011", "10000101", "11111010", "00000101"], "Invert 00000101 and add 1."),
], SRQ=[
("A-02", "easy", "Define deadlock with an example.", "Deadlock: two or more processes wait forever because each holds a resource the other needs. Example: process P1 holds the printer and waits for the scanner, while P2 holds the scanner and waits for the printer."),
("A-02", "medium", "A user notices slow performance when running many applications. Which system software functions could be responsible, and what can be done?", "Memory management (RAM full, heavy paging) and process scheduling (CPU shared by many processes). Close unused programs, end background tasks, add RAM or upgrade the OS."),
("A-01", "medium", "Convert (2F08)₁₆ to octal and binary.", "Binary: 0010 1111 0000 1000 = 10111100001000₂. Octal: group binary in threes: 010 111 100 001 000 = 27410₈."),
("A-03", "easy", "Differentiate between system and application software with examples.", "System software runs and manages the computer (Windows, device drivers, utilities). Application software does user tasks (MS Word, Chrome, Photoshop)."),
("A-02", "easy", "Write down any four applications of a real-time operating system.", "Air traffic control, medical monitoring machines, car airbag/anti-lock brake systems, industrial robots (also missile guidance, traffic signals)."),
("A-01", "easy", "Why is Unicode preferred over ASCII? Give two reasons.", "ASCII has only 128 (or 256) characters, mostly English; Unicode can represent over a million characters of all languages, including Urdu and emojis, so text is shared correctly worldwide."),
("A-01", "medium", "Convert (156)₁₀ into binary and hexadecimal.", "156 = 10011100₂ = 9C₁₆."),
("A-02", "easy", "What is the role of file management in an operating system?", "It creates, names, stores, organises (folders), reads, writes, deletes and protects files, and keeps track of where each file is stored on disk."),
("A-03", "easy", "Differentiate between a compiler and an interpreter.", "Compiler translates the whole program at once into machine code and lists all errors together; runs fast afterwards. Interpreter translates and runs one line at a time and stops at the first error."),
("A-03", "medium", "Write two advantages of using an online computing platform over an offline one.", "No installation needed and works on any device with a browser; work is saved in the cloud and can be shared and edited together (collaboration)."),
("A-01", "medium", "What is the two's complement of 00010110? Show working.", "Invert: 11101001; add 1: 11101010. So -22 is 11101010 in 8 bits."),
("A-02", "medium", "Differentiate between a batch operating system and a time-sharing operating system.", "Batch: jobs are collected and run one after another without user interaction. Time-sharing: CPU time is divided into small slices so many users/programs seem to run at the same time interactively."),
], ERQ=[
("A-02", "medium", "Write down the significance of an operating system. Also describe the following functions: (a) file management (b) memory management.", "Significance: interface between user and hardware; manages resources; runs programs. (a) File management: creating, naming, organising in folders, access rights, tracking disk location. (b) Memory management: allocating RAM to processes, freeing it, keeping track of used/free space, virtual memory/paging."),
("A-01", "medium", "(a) Convert (245)₁₀ to binary, octal and hexadecimal. (b) Explain how text is stored in a computer using ASCII and Unicode.", "(a) 11110101₂, 365₈, F5₁₆. (b) Each character is given a number code; ASCII uses 7 bits (A = 65); Unicode (UTF-8/16) gives codes to characters of all languages and stores them in 1-4 bytes."),
("A-03", "medium", "Describe any five software tools used in programming: translators, IDE, online platforms, offline platforms and code repositories.", "Translator: compiler/interpreter/assembler converts code to machine code. IDE: editor + debugger + run (VS Code). Online platform: browser-based coding (Replit, Colab). Offline platform: installed tools working without internet. Code repository: stores versions and shares code (GitHub)."),
])

U[2] = dict(MCQ=[
("B-01", "easy", "Binary search can only be applied when the list is:", ["Sorted", "Unsorted", "Very small", "Made of strings only"], "Condition."),
("B-01", "medium", "In the worst case, linear search on a list of n items makes:", ["n comparisons", "log₂n comparisons", "1 comparison", "n² comparisons"], "Checks every item."),
("B-01", "easy", "Which sorting algorithm repeatedly swaps adjacent elements that are in the wrong order?", ["Bubble sort", "Binary sort", "Selection search", "Merge search"], "Adjacent swaps."),
("B-01", "medium", "Binary search on 64 sorted items needs at most about:", ["6 comparisons", "64 comparisons", "32 comparisons", "1 comparison"], "log₂64 = 6."),
("B-01", "medium", "Selection sort works by:", ["Finding the smallest item and placing it at the front each pass", "Swapping only neighbours", "Splitting the list in half", "Searching randomly"], "Selection of minimum."),
("B-02", "easy", "Breaking a big program into smaller independent parts is called:", ["Modularity", "Compilation", "Encryption", "Debugging"], "Modules."),
("B-02", "medium", "Abstraction means:", ["Hiding unnecessary details and showing only essential features", "Writing all details", "Deleting code", "Copying code"], "Generalisation."),
("B-02", "medium", "A function that calculates the area of any rectangle from its length and width is an example of:", ["A generalised (abstract) solution", "Hard-coding", "A syntax error", "A loop"], "Works for all inputs."),
("B-01", "easy", "Which algorithm is most suitable for quickly finding a record in a large sorted database?", ["Binary search", "Linear search", "Bubble sort", "Random guessing"], "Halves the search space."),
("B-01", "medium", "After the first pass of bubble sort on [5, 1, 4, 2], the list becomes:", ["[1, 4, 2, 5]", "[1, 2, 4, 5]", "[5, 4, 2, 1]", "[1, 5, 2, 4]"], "Largest bubbles to the end."),
("B-02", "medium", "Which is a benefit of modular programs?", ["Modules can be tested and reused separately", "They always run slower", "They cannot be shared", "They need no testing"], "Reuse."),
], SRQ=[
("B-01", "easy", "List any two characteristics of an algorithm.", "Finiteness: it ends after a fixed number of steps. Definiteness: each step is clear and unambiguous (also input, output, effectiveness)."),
("B-02", "easy", "Why is it beneficial to break a program into smaller modules? Give two reasons.", "Each module is easier to write, test and debug; modules can be reused and different programmers can work on them at the same time."),
("B-01", "medium", "A company wants to retrieve customer data quickly from a large database. Which search algorithm is most suitable and how does it improve efficiency?", "Binary search on data sorted by customer ID; it compares with the middle and discards half each step, so a million records need only about 20 comparisons instead of a million."),
("B-01", "medium", "Differentiate between linear search and binary search.", "Linear: checks items one by one, works on unsorted data, up to n comparisons. Binary: needs sorted data, checks the middle and halves the range, about log₂n comparisons."),
("B-01", "medium", "Sort [7, 3, 9, 1] using bubble sort and show each pass.", "Pass 1: [3, 7, 1, 9]; pass 2: [3, 1, 7, 9]; pass 3: [1, 3, 7, 9]."),
("B-02", "medium", "What is abstraction? Give an example from daily life.", "Hiding details and showing only what is needed. Example: a driver uses steering, brake and accelerator without knowing how the engine works; a map shows roads but not every building."),
("B-01", "medium", "Show the steps of binary search to find 23 in [4, 8, 15, 23, 42, 57, 61].", "low = 0, high = 6, mid = 3 → list[3] = 23, found in one comparison at index 3."),
("B-02", "medium", "How does a generalised function make a solution reusable? Give an example.", "It uses parameters instead of fixed values, so one function works for many inputs. Example: average(list) works for marks of any class instead of writing new code each time."),
], ERQ=[
("B-01", "medium", "Identify the use of a searching algorithm. Compare linear search with binary search algorithm.", "Use: finding a value/record in a list. Linear: sequential, unsorted allowed, O(n), simple. Binary: sorted needed, divide and conquer, O(log n), faster for large data; e.g. 1000 items: up to 1000 vs about 10 comparisons."),
("B-01", "hard", "Write an algorithm for bubble sort and dry-run it on [6, 2, 8, 4, 1].", "Repeat n-1 passes: compare each adjacent pair and swap if left > right. Pass 1: [2, 6, 4, 1, 8]; pass 2: [2, 4, 1, 6, 8]; pass 3: [2, 1, 4, 6, 8]; pass 4: [1, 2, 4, 6, 8]."),
("B-02", "medium", "Explain abstraction and modularity. How do they help in developing a school result system? Give examples of modules.", "Abstraction hides details and keeps essentials; modularity splits work into modules. Modules: enter marks, calculate totals and grades, generate result cards, search a student; each tested separately, reused, team work easier."),
])

U[3] = dict(MCQ=[
("C-01", "easy", "The part of a website that the user sees and interacts with is the:", ["Front end", "Back end", "Database", "Server"], "Client side."),
("C-01", "easy", "Which language is mainly used to style a web page?", ["CSS", "SQL", "Python", "C++"], "Cascading Style Sheets."),
("C-02", "medium", "Which CSS property changes the space inside an element's border?", ["padding", "margin", "border-spacing", "float"], "Inner space."),
("C-03", "easy", "In JavaScript, an ordered collection of values written in square brackets is an:", ["Array (list)", "Object", "Function", "Loop"], "e.g. [1, 2, 3]."),
("C-03", "medium", "What is the output of: let a = [10, 20, 30]; console.log(a.length);", ["3", "2", "30", "10"], "Three elements."),
("C-03", "medium", "Which JavaScript method adds an item to the end of an array?", ["push()", "pop()", "shift()", "slice()"], "push appends."),
("C-04", "medium", "What does this code print? let s = 0; for (let x of [2, 4, 6]) { s += x; } console.log(s);", ["12", "6", "246", "0"], "2 + 4 + 6."),
("C-05", "easy", "A breakpoint in a debugger is used to:", ["Pause the program at a chosen line", "Delete a line", "Speed up the program", "Translate the code"], "Inspect state."),
("C-05", "medium", "A test that checks a single function on its own is called a:", ["Unit test", "System test", "Beta test", "Stress test"], "Smallest testable part."),
("C-02", "easy", "Which HTML tag creates a hyperlink?", ["<a>", "<link>", "<p>", "<img>"], "Anchor tag."),
("C-01", "medium", "Which task is done on the back end of a website?", ["Storing and retrieving data from the database", "Choosing font colours", "Arranging buttons", "Displaying images"], "Server side."),
("C-04", "medium", "What is the value of x after: let x = [5, 9, 2].indexOf(9);", ["1", "9", "2", "0"], "Zero-based index."),
("C-05", "medium", "A 'watch' in a debugger lets you:", ["Monitor the value of a variable as the program runs", "Stop the computer", "Format the code", "Add comments"], "Variable tracking."),
], SRQ=[
("C-01", "easy", "Differentiate between front-end and back-end development.", "Front end: what the user sees (HTML, CSS, JavaScript in the browser). Back end: server, database and logic that store and process data (e.g. Node.js, PHP, SQL)."),
("C-01", "medium", "Enlist a scenario in which all the functionality is handled by the front end only.", "A static portfolio page or a simple calculator/to-do list app that runs entirely in the browser with JavaScript and stores nothing on a server."),
("C-02", "easy", "What is the difference between margin and padding in CSS?", "Padding is space between the content and its border (inside); margin is space outside the border, between the element and its neighbours."),
("C-03", "medium", "Write JavaScript code to create an array of five marks and display the highest mark.", "```\nlet marks = [67, 82, 45, 90, 73];\nconsole.log(Math.max(...marks));\n```\nor a loop that keeps the largest value; output 90."),
("C-04", "medium", "Write a JavaScript function that returns the sum of all even numbers in an array.", "```\nfunction sumEven(a) {\n  let s = 0;\n  for (let x of a) if (x % 2 === 0) s += x;\n  return s;\n}\n```"),
("C-05", "medium", "Name two techniques for debugging JavaScript code and explain one.", "Breakpoints and watches (also console.log, unit tests). Breakpoint pauses execution at a line so the programmer can inspect variables and step through code."),
("C-02", "medium", "Write CSS to make all h1 headings blue, centred and 30px in size.", "```\nh1 { color: blue; text-align: center; font-size: 30px; }\n```"),
("C-03", "medium", "Explain push() and pop() of JavaScript arrays with an example.", "push adds at the end, pop removes and returns the last item. let a = [1, 2]; a.push(3) → [1, 2, 3]; a.pop() → returns 3, a = [1, 2]."),
("C-05", "medium", "What is a unit test? Why is it useful?", "A test that checks one function/unit with known inputs and expected outputs. It finds errors early and confirms code still works after changes."),
], ERQ=[
("C-04", "medium", "Write a JavaScript program that stores the names and marks of five students in arrays and displays the names of students who scored more than 80.", "```\nlet names = ['Ali', 'Sara', 'Hina', 'Omar', 'Zain'];\nlet marks = [85, 72, 91, 66, 88];\nfor (let i = 0; i < names.length; i++) {\n  if (marks[i] > 80) console.log(names[i]);\n}\n```\nOutput: Ali, Hina, Zain."),
("C-01", "medium", "Explain front-end and back-end development of a website. Describe the role of HTML, CSS, JavaScript and a database in an online shopping website.", "Front end: user interface in the browser; back end: server logic and database. HTML: structure (product pages); CSS: layout and colours; JavaScript: cart updates and validation; database: stores products, users and orders."),
("C-05", "medium", "Describe testing and debugging techniques in JavaScript: unit tests, breakpoints and watches. Give an example of finding a bug in a loop.", "Unit test checks a function's output; breakpoint pauses at a line; watch shows variable values. Example: a loop using i <= a.length reads undefined; stepping with a watch on i shows i equals length, fix to i < a.length."),
])

U[4] = dict(MCQ=[
("D-01", "easy", "Machine learning is a branch of:", ["Artificial Intelligence", "Networking", "Operating systems", "Word processing"], "Learning from data."),
("D-01", "medium", "Which is an example of machine learning in daily life?", ["Video recommendations on YouTube", "Typing in Notepad", "Turning on a fan", "Printing a page"], "Learns preferences."),
("D-02", "easy", "The mean of 2, 4, 6, 8 is:", ["5", "4", "6", "20"], "20 ÷ 4."),
("D-02", "medium", "The median of 3, 9, 4, 7, 5 is:", ["5", "4", "7", "9"], "Sorted: 3, 4, 5, 7, 9."),
("D-02", "medium", "The range of a data set measures its:", ["Spread", "Centre", "Shape", "Mode"], "Max - min."),
("D-02", "easy", "Which chart is best for showing how a value changes over time?", ["Line graph", "Pie chart", "Venn diagram", "Table only"], "Trend."),
("D-03", "medium", "The first stage of the data science life cycle is:", ["Understanding the problem", "Building the model", "Interpreting results", "Deploying"], "Define the question."),
("D-03", "medium", "Mean Squared Error (MSE) is used to measure:", ["How far predictions are from actual values", "The size of a file", "Internet speed", "Number of rows"], "Model error."),
("D-01", "medium", "Data science mainly involves:", ["Extracting knowledge and insights from data", "Repairing hardware", "Designing logos", "Typing documents"], "Definition."),
("D-02", "medium", "A data set whose values are spread more on the right side has a shape called:", ["Right (positively) skewed", "Symmetric", "Uniform", "Left skewed"], "Long right tail."),
("D-03", "hard", "For actual values [2, 4] and predicted values [3, 4], the MSE is:", ["0.5", "1", "2", "0.25"], "((1)² + 0²) ÷ 2."),
("D-01", "easy", "Identifying spam e-mails from examples of past spam is an example of:", ["Machine learning (classification)", "Word processing", "Data entry", "Formatting"], "Learns patterns."),
], SRQ=[
("D-02", "easy", "What is the role of data visualization in the data science process?", "It turns data into charts and graphs so patterns, trends and outliers are seen quickly, and results are explained clearly to decision makers."),
("D-03", "medium", "Calculate the Mean Squared Error for actual values [3, 5, 2, 8, 7] and predicted values [2.5, 5.3, 1.8, 7.5, 6.8].", "Errors: 0.5, -0.3, 0.2, 0.5, 0.2; squares: 0.25, 0.09, 0.04, 0.25, 0.04; sum = 0.67; MSE = 0.67 ÷ 5 = 0.134."),
("D-01", "easy", "How does fraud detection benefit from machine learning?", "ML learns normal spending patterns and flags unusual transactions in real time; it improves with new data and catches new fraud types faster than fixed rules."),
("D-01", "medium", "What factors should be considered while selecting a machine learning model for data analysis? Suggest any two.", "Type of problem and data (classification, regression; amount and quality of data); required accuracy versus speed and explainability of the model."),
("D-02", "medium", "How do differences in shape, centre and spread help in understanding a dataset?", "Centre (mean/median) shows typical value; spread (range, standard deviation) shows variation; shape (symmetric/skewed) shows how values are distributed, so two datasets can be compared fairly."),
("D-01", "easy", "Differentiate between Artificial Intelligence and Machine Learning.", "AI: machines doing tasks that need human intelligence. ML: a part of AI where systems learn patterns from data instead of being explicitly programmed."),
("D-03", "medium", "List the stages of the data science life cycle.", "Understand the business problem, collect data, clean and prepare data, explore/visualise, build the model, evaluate and interpret results (deploy and communicate)."),
("D-02", "medium", "Find the mean, median and range of 12, 7, 15, 7, 9.", "Mean = 50 ÷ 5 = 10; median: 7, 7, 9, 12, 15 → 9; range = 15 - 7 = 8."),
("D-02", "medium", "Which chart would you use to show the percentage share of each subject's study time? Why?", "Pie chart, because it shows parts of a whole as percentages clearly."),
], ERQ=[
("D-03", "medium", "Explain the stages of the data science life cycle with the example of predicting student results.", "Problem: predict who may fail; data: attendance, test marks; preparation: clean missing values; model: train ML model; evaluation: check error/accuracy (MSE); interpretation: help weak students early."),
("D-02", "medium", "The marks of 8 students are 45, 60, 72, 60, 85, 90, 55, 61. (a) Find the mean, median, mode and range. (b) Which graph would you use to present them and why?", "(a) Mean = 528 ÷ 8 = 66; median = (60 + 61) ÷ 2 = 60.5; mode = 60; range = 90 - 45 = 45. (b) Bar chart or histogram to compare marks / show distribution."),
("D-01", "medium", "Explain the scope of data science, artificial intelligence and machine learning with two applications of each.", "Data science: insights from data (sales analysis, weather trends). AI: human-like intelligence (chatbots, self-driving cars). ML: learning from data (spam filters, recommendations); all used in health, business, education."),
])

U[5] = dict(MCQ=[
("E-01", "easy", "IoT stands for:", ["Internet of Things", "Input Output Technology", "Internet of Transfer", "Integrated Office Tools"], "Connected devices."),
("E-01", "medium", "A smart thermostat that adjusts room temperature through the internet is an example of:", ["IoT", "Blockchain", "Spreadsheet", "Compiler"], "Connected sensor device."),
("E-01", "medium", "Blockchain stores records in:", ["Linked blocks that are hard to change", "A single editable file", "RAM only", "Paper registers"], "Chain of hashes."),
("E-01", "medium", "Which is a main feature of blockchain?", ["Decentralisation", "Single owner control", "Easy deletion of records", "No security"], "Distributed ledger."),
("E-02", "easy", "Converting spoken words into text is an AI application called:", ["Speech recognition", "Image editing", "Spreadsheet analysis", "File compression"], "Voice to text."),
("E-02", "medium", "NLP in AI stands for:", ["Natural Language Processing", "New Language Program", "Network Layer Protocol", "Natural Logic Path"], "Understanding human language."),
("E-02", "easy", "Robots that assemble cars in factories are an application of AI in:", ["Robotics", "Spreadsheets", "E-mail", "Word processing"], "Automation."),
("E-03", "medium", "A social concern about AI is:", ["Loss of some jobs due to automation", "Faster typing", "Larger screens", "Cheaper paper"], "Impact on employment."),
("E-03", "medium", "When an AI system treats people unfairly because of biased training data, it is called:", ["Algorithmic bias", "Encryption", "Compression", "Formatting"], "Unfair outcomes."),
("E-01", "medium", "Which component of an IoT system collects data from the environment?", ["Sensor", "Monitor", "Printer", "Keyboard"], "Input device of IoT."),
], SRQ=[
("E-01", "easy", "How does blockchain technology ensure security?", "Each block contains a hash of the previous block, so changing one block breaks the chain; copies are kept on many computers (decentralised) and new blocks need consensus."),
("E-01", "medium", "Name the basic components of an IoT system with one example.", "Sensors/devices, connectivity (Wi-Fi, mobile network), data processing (cloud) and user interface (app). Example: smart irrigation measuring soil moisture and turning on pumps."),
("E-02", "medium", "Give two applications of AI in natural language processing.", "Chatbots/virtual assistants that answer questions; machine translation (Urdu to English) (also spam filtering, sentiment analysis)."),
("E-03", "medium", "How can AI be used responsibly in law enforcement? Enlist two suggestions.", "Use unbiased and accurate data and audit systems regularly; keep human oversight and protect privacy with clear laws and transparency."),
("E-03", "medium", "Write two positive and two negative social implications of AI.", "Positive: better health diagnosis, saving time through automation. Negative: job loss in some sectors, privacy risks and bias."),
("E-01", "medium", "Give two uses of blockchain in Pakistan.", "Secure land records; transparent remittances/banking transactions (also supply chain tracking, digital certificates)."),
("E-02", "easy", "What is speech recognition? Give one use.", "AI that converts spoken words into text or commands; used in voice assistants and voice typing."),
], ERQ=[
("E-01", "medium", "Explain the Internet of Things (IoT) and blockchain. Give two applications of each.", "IoT: everyday devices with sensors connected to the internet sharing data (smart homes, smart agriculture). Blockchain: decentralised, tamper-proof ledger of blocks (cryptocurrency, land records/supply chain)."),
("E-02", "medium", "Describe the applications of AI in NLP, robotics, speech recognition and computer vision with examples.", "NLP: chatbots, translation; robotics: factory and surgical robots; speech recognition: voice assistants; computer vision: face unlock, medical image analysis, self-driving cars."),
("E-03", "medium", "Discuss the social implications of artificial intelligence on employment, privacy, education and fairness.", "Employment: automation replaces routine jobs but creates new ones; privacy: data collection and surveillance; education: personalised learning and cheating risk; fairness: biased data may lead to unfair decisions, needs regulation."),
])

U[6] = dict(MCQ=[
("F-01", "easy", "Phishing is an attempt to:", ["Trick users into giving personal information", "Speed up the internet", "Repair a computer", "Back up files"], "Fake messages."),
("F-01", "easy", "A strong password should contain:", ["Letters, numbers and symbols", "Only your name", "Only numbers", "Your date of birth"], "Hard to guess."),
("F-01", "medium", "E-mail filtering mainly protects users from:", ["Spam and malicious messages", "Low battery", "Slow typing", "Screen glare"], "Blocks harmful mail."),
("F-02", "easy", "Sending hurtful messages to someone repeatedly online is called:", ["Cyberbullying", "Blogging", "Streaming", "Coding"], "Online harassment."),
("F-02", "medium", "The best first step for a student facing cyberbullying is to:", ["Not reply, save evidence and tell a trusted adult", "Reply angrily", "Share the messages publicly", "Delete the account immediately without telling anyone"], "Safe response."),
("F-03", "easy", "The gap between people who have access to computers and the internet and those who do not is called:", ["Digital divide", "Digital literacy", "Cyber crime", "Bandwidth"], "Unequal access."),
("F-03", "medium", "Which step can reduce the digital divide in rural areas?", ["Providing affordable internet and computer labs", "Increasing device prices", "Blocking websites", "Removing schools"], "Access."),
("F-01", "medium", "Spending too much time online so that studies and sleep suffer is a sign of:", ["Internet addiction", "Digital literacy", "Cloud computing", "Encryption"], "Unhealthy use."),
("F-01", "medium", "Network monitoring helps to:", ["Detect unusual traffic and cyber threats", "Change wallpapers", "Print faster", "Increase screen size"], "Security."),
], SRQ=[
("F-01", "easy", "What is phishing, and how does it affect users?", "Phishing: fake e-mails, messages or websites pretending to be trusted to steal passwords or bank details. Users may lose money, accounts or personal data."),
("F-01", "medium", "How does network monitoring help prevent cyber threats? Give two justifications.", "It detects unusual traffic or intrusions early so action can be taken; it logs activity to find weak points and attackers."),
("F-01", "easy", "Why is e-mail filtering important in protecting users? Give two reasons.", "It blocks spam and phishing e-mails before users open them; it stops malware attachments, saving time and data."),
("F-02", "easy", "What are two ways students can responsibly use social media when sharing information?", "Verify information before sharing and do not spread rumours; protect privacy by not sharing personal details and respecting others."),
("F-02", "medium", "Suggest two strategies to prevent cyberbullying.", "Use privacy settings and block/report bullies; awareness sessions in schools and clear rules with support from teachers/parents."),
("F-03", "medium", "Explain two impacts of the digital divide on students.", "Students without internet cannot access online lessons and information; they lag in digital skills, reducing future job opportunities."),
("F-01", "medium", "Give two signs of internet addiction and two ways to avoid it.", "Signs: neglecting studies/sleep, feeling restless offline. Avoid: set screen-time limits, take part in physical and family activities."),
], ERQ=[
("F-01", "medium", "Explain safe and responsible use of the internet. Describe five practices to protect information and data security.", "Use strong passwords and 2FA; do not click unknown links (phishing); update software and use antivirus; avoid sharing personal data; back up data and use secure (HTTPS) websites; limit screen time to avoid addiction."),
("F-02", "medium", "What is cyberbullying? Describe its effects and the strategies to prevent it.", "Harassing someone online through messages, posts or fake profiles. Effects: stress, depression, poor studies. Prevention: do not respond, save evidence, block/report, tell adults, awareness and laws (PECA 2016)."),
("F-03", "medium", "Analyse the impacts of the digital divide on access to critical information. Suggest ways to reduce it in Pakistan.", "Impacts: unequal education, health and government services information, fewer jobs, rural-urban gap. Ways: cheap internet, community IT centres, school computer labs, digital skills training, Urdu content."),
])

U[7] = dict(MCQ=[
("G-01", "easy", "Which tool is best for presenting key ideas to an audience with slides?", ["Presentation software", "Spreadsheet", "Compiler", "Antivirus"], "Slides."),
("G-01", "medium", "How can graphics effectively convey event details?", ["Clear fonts, relevant images and key information", "Many colours and tiny text", "Long paragraphs only", "No title"], "Clarity."),
("G-02", "medium", "Which is the most reliable source for research?", ["A government or university website", "An anonymous social media post", "A random forum comment", "A pop-up advertisement"], "Credibility."),
("G-01", "easy", "An infographic combines:", ["Images, charts and short text", "Only long text", "Only numbers", "Only audio"], "Visual information."),
("G-02", "medium", "Checking the author, date and purpose of a website helps to:", ["Evaluate its credibility", "Increase its speed", "Change its colour", "Download it"], "Source evaluation."),
("G-01", "medium", "A blog post meant for young students should use:", ["Simple language and visuals", "Technical jargon", "No headings", "Tiny fonts"], "Audience."),
], SRQ=[
("G-01", "easy", "How can graphics effectively convey event details? Give two points.", "Use clear readable fonts with the key details (date, time, venue) highlighted; use relevant images and colours that attract attention without clutter."),
("G-02", "medium", "How does choosing the right research method impact decision-making? Give an example.", "The right method gives accurate, relevant data, so decisions are reliable. Example: a survey of students' choices helps a school plan which clubs to start."),
("G-02", "easy", "List two ways to evaluate the credibility of online information.", "Check the author's expertise and the website's purpose; compare with other trusted sources and check the date."),
("G-01", "medium", "Name two digital tools for communicating ideas and one use of each.", "Presentation software (PowerPoint) for class talks; Canva/infographic tools for posters (also blogs, video editors)."),
], ERQ=[
("G-01", "medium", "Discuss any five components of digital literacy with one example of each.", "Finding information (search engines); evaluating information (checking sources); creating content (making a presentation); communicating (e-mail, video calls); online safety and ethics (strong passwords, respecting copyright)."),
("G-01", "medium", "Your school is holding a science fair. Explain how you would use digital tools to plan and publicise it for students, parents and teachers.", "Poster/infographic in Canva with date, venue, highlights; slides for assembly; social media page and e-mail invitations; online registration form (Google Forms); short video; choose language and design to suit each audience."),
])

U[8] = dict(MCQ=[
("H-01", "easy", "A person who starts a new business and takes its risks is called an:", ["Entrepreneur", "Employee", "Customer", "Auditor"], "Definition."),
("H-01", "medium", "A business plan mainly describes:", ["The idea, market, costs and expected income of a business", "Only the logo", "Only the owner's name", "Holiday plans"], "Plan."),
("H-01", "medium", "Revenue minus expenses equals:", ["Profit", "Loss always", "Capital", "Tax"], "Basic finance."),
("H-01", "medium", "If revenue of Rs. 100,000 grows by 50% in a year, next year's revenue is:", ["Rs. 150,000", "Rs. 50,000", "Rs. 105,000", "Rs. 200,000"], "100,000 × 1.5."),
("H-01", "easy", "SaaS stands for:", ["Software as a Service", "System and Software", "Secure App Storage", "Server and Settings"], "Cloud software model."),
], SRQ=[
("H-01", "easy", "Define entrepreneurship. Give one example of a digital business.", "Starting and running a new business by taking risks to earn profit; e.g. an online tutoring app or an e-commerce store."),
("H-01", "medium", "A startup's revenue is Rs. 2 million and grows 50% per year. Calculate its revenue after two years.", "Year 1: 2 × 1.5 = 3 million; year 2: 3 × 1.5 = 4.5 million rupees."),
("H-01", "medium", "List four parts of a business plan.", "Business idea/summary, market and customers, marketing plan, financial plan (costs, pricing, projected revenue)."),
], ERQ=[
("H-01", "medium", "TechNova, a SaaS startup, expects revenue to grow 50% and expenses 30% per year. (a) Suggest three strategies to maintain revenue growth if customer acquisition slows. (b) What risks arise if expenses grow faster than 30%?", "(a) Upsell premium features, improve retention/customer support, enter new markets or partnerships. (b) Profit shrinks, cash shortages, may need loans or cost cuts, investors lose confidence."),
("H-01", "medium", "Prepare a simple business plan for a mobile app that delivers home-cooked food. Include idea, customers, marketing, costs and income.", "Idea: connect home cooks with office workers; customers: offices, students; marketing: social media, discounts; costs: app development, delivery riders, ads; income: commission per order and delivery fee; projected profit after a year."),
])
