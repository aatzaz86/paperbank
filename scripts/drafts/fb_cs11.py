"""Federal Board Computer Science 11 (HSSC-I, NCP 2022-23), FBISE Assessment Framework domains A-H.
Units: 1 Computer Systems, 2 Computational Thinking and Algorithms, 3 Programming Fundamentals (Python), 4 Data and Analysis,
5 Applications of Computer Science, 6 Impacts of Computing, 7 Digital Literacy, 8 Entrepreneurship in the Digital Age.
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). Program code sits between ``` marks."""

U = {}

U[1] = dict(MCQ=[
("A-04", "easy", "Which method is used to block unauthorised access to a network?", ["Firewall", "Worm", "Virus", "Spyware"], "Filters traffic."),
("A-02", "medium", "Which task is an example of black-box testing?", ["Entering a username and password and checking whether login succeeds", "Reviewing source code for syntax errors", "Tracing variables with a debugger", "Timing an internal function"], "Tests behaviour, not code."),
("A-02", "medium", "A project's cost is greater than its expected benefits. This is a problem of:", ["Economic feasibility", "Operational feasibility", "Technical feasibility", "Legal feasibility"], "Cost-benefit."),
("A-01", "easy", "The output of a NAND gate is 0 only when:", ["All inputs are 1", "All inputs are 0", "Any input is 0", "Inputs are different"], "NOT of AND."),
("A-03", "medium", "In which topology does failure of the central device stop the whole network?", ["Star", "Mesh", "Ring with dual links", "Fully connected"], "Single hub."),
("A-01", "medium", "According to De Morgan's law, (A + B)' equals:", ["A' · B'", "A' + B'", "A · B", "A + B'"], "Complement of OR."),
("A-04", "medium", "Asymmetric encryption uses:", ["A public key and a private key", "One shared secret key", "No key", "Only a password"], "Key pair."),
("A-02", "easy", "In the waterfall model, the phases are:", ["Completed one after another in sequence", "Repeated in short sprints", "Done in random order", "Skipped when needed"], "Linear."),
], SRQ=[
("A-02", "medium", "A hospital wants to upgrade its patient software with little risk to daily work. Recommend an SDLC approach and justify it with two considerations.", "Agile (or incremental): changes delivered in small tested parts so the system keeps working; users (doctors, staff) give feedback each cycle; requirements may change. Waterfall could be justified only if requirements are fixed and well documented."),
("A-03", "medium", "Compare star and ring topologies on scalability, reliability and architecture.", "Scalability: star is easy to extend by adding a cable to the hub; ring needs the ring broken. Reliability: star fails if the hub fails but one cable fault affects one node; in a ring one break can stop the network. Architecture: star has a central hub/switch; ring connects each node to two neighbours in a closed loop."),
("A-01", "medium", "Draw the symbols of OR and NAND gates and write their truth tables.", "OR: output 1 if any input is 1 (00→0, 01→1, 10→1, 11→1). NAND: output 0 only when both inputs are 1 (00→1, 01→1, 10→1, 11→0)."),
("A-01", "hard", "Draw the logic circuit for F = A·B + B'·C.", "AND gate for A, B; NOT gate on B feeding an AND with C; both AND outputs into an OR gate giving F."),
("A-01", "easy", "Give three everyday applications of logic gates.", "Burglar alarms (AND/OR conditions); automatic street lights (light sensor with NOT); washing machine controls; calculators and computer processors; traffic signals."),
("A-02", "medium", "Classify as more suited to waterfall or agile: (a) building a bridge (b) a mobile app (c) a marketing campaign.", "(a) Waterfall: fixed, well-defined requirements. (b) Agile: frequent changes and user feedback. (c) Agile: needs quick adjustment to results."),
("A-04", "medium", "What is a cyber attack? Give two ways to protect a computer from malware.", "A deliberate attempt to damage, steal or gain unauthorised access to computer systems or data. Protection: install and update antivirus, keep OS updated, use a firewall, avoid unknown attachments and pirated software."),
("A-01", "medium", "Simplify A·B + A·B' using Boolean algebra.", "A·(B + B') = A·1 = A."),
], ERQ=[
("A-01", "hard", "Simplify F(A, B, C) = Σ(0, 1, 2, 4, 5, 6) using a Karnaugh map and draw the logic circuit of the simplified expression.", "Map cells 0,1,2,4,5,6 (0s at 3 and 7). Groups: B' (cells 0,1,4,5) and C' (cells 0,2,4,6). F = B' + C'. Circuit: two NOT gates on B and C feeding an OR gate (equivalently a NAND gate of B and C)."),
("A-04", "medium", "Define encryption. Compare symmetric and asymmetric encryption with respect to efficiency, security, implementation, key length and use for large data.", "Encryption converts plaintext into ciphertext so only authorised people can read it. Symmetric: one shared key, fast and efficient, key distribution is risky, shorter keys (e.g. AES 128-256 bit), good for large data. Asymmetric: public/private key pair, slower, easier secure key exchange and digital signatures, longer keys (e.g. RSA 2048 bit), used for small data or to exchange symmetric keys."),
])

U[2] = dict(MCQ=[
("B-02", "easy", "Removing unnecessary details to focus on the important parts of a problem is called:", ["Abstraction", "Decomposition", "Pattern recognition", "Debugging"], "Hide detail."),
("B-01", "medium", "Which is an example of an efficient algorithm?", ["Halving a sorted list repeatedly to find an item", "Checking each of 1000 items one by one", "Printing numbers 1 to 1000", "Repeating a task without change"], "Binary search."),
("B-02", "medium", "Binary search can be used only when the list is:", ["Sorted", "Unsorted", "Very small", "Made of strings"], "Precondition."),
("B-01", "easy", "In a flowchart, a decision is shown by a:", ["Diamond", "Rectangle", "Oval", "Parallelogram"], "Yes/No branch."),
("B-02", "medium", "Breaking a big problem into smaller parts is called:", ["Decomposition", "Abstraction", "Encryption", "Compilation"], "Divide."),
], SRQ=[
("B-01", "medium", "Write pseudocode to multiply all odd numbers from 1 to 30 and display the product.", "product ← 1; FOR i ← 1 TO 30 STEP 2: product ← product × i; END FOR; OUTPUT product."),
("B-02", "medium", "State whether linear or binary search is better, with a reason: (a) a sorted phone directory (b) an unsorted list of 10 names (c) a sorted list of 1 million roll numbers.", "(a) Binary: list is sorted, fast. (b) Linear: list is unsorted and small. (c) Binary: sorted and very large, takes about 20 comparisons."),
("B-01", "easy", "Differentiate between an algorithm and a flowchart.", "Algorithm: step-by-step written instructions to solve a problem. Flowchart: graphical representation of an algorithm using standard symbols."),
("B-02", "medium", "Explain abstraction and decomposition with one example each.", "Abstraction: hiding unnecessary details, e.g. a map shows roads but not every tree. Decomposition: breaking a problem into parts, e.g. making a school website split into pages, login, database."),
], ERQ=[
("B-02", "hard", "Sort the list [29, 10, 14, 37, 13, 5, 42, 8] in ascending order using bubble sort. Show the list after each pass.", "Pass 1: [10,14,29,13,5,37,8,42]; Pass 2: [10,14,13,5,29,8,37,42]; Pass 3: [10,13,5,14,8,29,37,42]; Pass 4: [10,5,13,8,14,29,37,42]; Pass 5: [5,10,8,13,14,29,37,42]; Pass 6: [5,8,10,13,14,29,37,42]; Pass 7: no swaps. Sorted: [5,8,10,13,14,29,37,42]."),
("B-02", "medium", "Describe the binary search algorithm. Trace it to find 23 in [2, 5, 8, 12, 16, 23, 38, 56, 72, 91].", "Compare middle element; if target smaller search left half, else right half; repeat until found or empty. low=0, high=9, mid=4 (16) < 23 → low=5; mid=7 (56) > 23 → high=6; mid=5 (23) found at index 5 in 3 comparisons."),
])

U[3] = dict(MCQ=[
("C-02", "easy", "Which symbol starts a single-line comment in Python?", ["#", "//", "/*", ">>"], "Comment."),
("C-05", "medium", "What is printed by:\n```for i in range(5):\n    print(i, end=' ')```", ["0 1 2 3 4", "1 2 3 4 5", "0 1 2 3 4 5", "An error"], "range(5) is 0-4."),
("C-02", "medium", "What is the value of 2 + 3 * 4 ** 2 in Python?", ["50", "400", "196", "14"], "4**2=16, ×3=48, +2."),
("C-06", "easy", "A variable defined inside a function is called a:", ["Local variable", "Global variable", "Constant", "Parameter list"], "Scope."),
("C-05", "medium", "Which statement immediately exits a loop?", ["break", "continue", "pass", "return False"], "Ends loop."),
("C-02", "easy", "type(3.5) in Python returns:", ["<class 'float'>", "<class 'int'>", "<class 'str'>", "<class 'double'>"], "Decimal number."),
("C-04", "medium", "Which statement imports the turtle library?", ["import turtle", "include turtle", "using turtle", "#import turtle"], "Python import."),
], SRQ=[
("C-07", "medium", "Correct the errors:\n```print(\"Age: \" + 20)\nmarks = [10, 20, 30]\nprint(marks[3])\nprint(5 / 0)```", "Use str(20) or a comma: print(\"Age: \" + str(20)); valid indexes are 0-2, so print(marks[2]); division by zero is not allowed, use a non-zero divisor (or handle with try/except)."),
("C-06", "medium", "Compare local and global variables with an example.", "Local: created inside a function, usable only there, destroyed after the function ends. Global: created outside functions, usable throughout the program. Example: x = 5 (global); def f(): y = 2 (local); print(x + y) works inside f but y is not available outside."),
("C-02", "medium", "Predict the output:\n```print(type([1, 2]))\nprint(type(\"Hi\"))\nprint(type(4.0))```", "<class 'list'>\n<class 'str'>\n<class 'float'>"),
("C-02", "medium", "Evaluate using Python precedence and show steps: 10 - 4 / 2 + 3 * 2 ** 2", "2**2 = 4; 3*4 = 12; 4/2 = 2.0; 10 - 2.0 = 8.0; 8.0 + 12 = 20.0."),
("C-02", "medium", "Write a Python program that inputs a letter and prints whether it is a vowel or a consonant.", "ch = input(\"Enter a letter: \").lower()\nif ch in \"aeiou\":\n    print(\"Vowel\")\nelse:\n    print(\"Consonant\")"),
("C-05", "medium", "Complete the loop so that it prints each subject and stops when it reaches \"Physics\":\n```subjects = [\"Urdu\", \"English\", \"Physics\", \"Chemistry\"]\nfor s in subjects:\n    ____\n    print(s)```", "if s == \"Physics\":\n        break\n(prints Urdu and English)"),
("C-06", "medium", "Write a function find_max(a, b) that returns the larger of two numbers.", "def find_max(a, b):\n    if a > b:\n        return a\n    return b\nprint(find_max(4, 9))"),
("C-01", "easy", "Give three reasons why programming is an important skill today.", "Automates tasks; solves problems logically; creates apps and websites; career opportunities; supports data analysis and research."),
("C-04", "medium", "What is a third-party library? Name two Python libraries and their uses.", "Code written by others that can be installed and imported to add features. NumPy: numerical arrays; Pandas: data analysis; Matplotlib: graphs; Turtle (standard): drawing."),
], ERQ=[
("C-06", "medium", "Write a Python program using functions to calculate the area of a circle and of a rectangle. Take input from the user and display both areas.", "import math\ndef circle_area(r):\n    return math.pi * r * r\ndef rect_area(l, w):\n    return l * w\nr = float(input(\"Radius: \"))\nl = float(input(\"Length: \"))\nw = float(input(\"Width: \"))\nprint(\"Circle:\", circle_area(r))\nprint(\"Rectangle:\", rect_area(l, w))"),
("C-05", "medium", "Write a Python program that uses a while loop to count the even and odd numbers in the list [12, 7, 9, 20, 33, 18, 5].", "nums = [12, 7, 9, 20, 33, 18, 5]\ni = 0; even = 0; odd = 0\nwhile i < len(nums):\n    if nums[i] % 2 == 0:\n        even += 1\n    else:\n        odd += 1\n    i += 1\nprint(\"Even:\", even, \"Odd:\", odd)   # Even: 3 Odd: 4"),
])

U[4] = dict(MCQ=[
("D-03", "easy", "The main purpose of a histogram is to show:", ["The distribution of one numeric variable", "The relationship between two variables", "Only the mean and SD", "Comparison of categories only"], "Frequency distribution."),
("D-02", "medium", "Which is a statistic (not a parameter)?", ["Average salary of a sample of 50 employees", "Average age of all students in a country", "True proportion of all voters", "Average income of all citizens"], "From a sample."),
("D-01", "medium", "Predicting a house price from its area is an example of:", ["Linear regression", "Clustering", "Classification", "Association"], "Numeric prediction."),
("D-02", "medium", "Ice cream sales and drowning cases both rise in summer. This shows:", ["Correlation, not causation", "Ice cream causes drowning", "No relationship", "Causation proved"], "Common cause: heat."),
("D-03", "easy", "The middle value of ordered data is the:", ["Median", "Mean", "Mode", "Range"], "Definition."),
], SRQ=[
("D-01", "easy", "Define slope and intercept of a line with a daily-life example.", "In y = mx + c, slope m is the change in y per unit change in x; intercept c is y when x = 0. Example: taxi fare = 50 × km + 100: slope 50 Rs per km, intercept 100 Rs starting charge."),
("D-01", "medium", "Differentiate supervised and unsupervised learning with an example.", "Supervised: learns from labelled data, e.g. spam/not-spam emails. Unsupervised: finds patterns in unlabelled data, e.g. grouping customers by buying habits (clustering)."),
("D-02", "medium", "Explain correlation versus causation with an example.", "Correlation: two variables change together. Causation: one directly causes the other. Shoe size and reading skill are correlated in children because both increase with age, but big feet do not cause better reading."),
("D-03", "medium", "Find the mean, median and range of: 12, 15, 11, 18, 14.", "Mean = 70/5 = 14; ordered 11, 12, 14, 15, 18 so median = 14; range = 18 - 11 = 7."),
], ERQ=[
("D-02", "medium", "Describe data collection methods. Compare surveys and interviews in terms of strength, weakness, reliability, cost and validity.", "Methods: surveys/questionnaires, interviews, observation, experiments, existing records. Surveys: reach many people quickly (strength), shallow answers (weakness), reliable if standardised, low cost, validity depends on honest answers. Interviews: deep detailed answers (strength), time-consuming and small samples (weakness), less consistent, higher cost, high validity for opinions."),
])

U[5] = dict(MCQ=[
("E-02", "easy", "The branch of AI that helps computers understand human language is:", ["Natural language processing", "Computer vision", "Robotics", "Cloud storage"], "NLP."),
("E-01", "medium", "Providing software over the internet on a subscription basis is called:", ["SaaS", "IaaS", "PaaS", "LAN"], "Software as a Service."),
("E-01", "medium", "A blockchain is best described as a:", ["Distributed, tamper-resistant digital ledger", "Single central database", "Type of virus", "Programming language"], "Shared ledger."),
], SRQ=[
("E-01", "easy", "Briefly explain three models of cloud computing.", "IaaS: rent virtual servers and storage (e.g. AWS EC2); PaaS: platform to develop and run apps without managing servers (e.g. Google App Engine); SaaS: ready software used online (e.g. Gmail, Google Docs)."),
("E-02", "easy", "Give three positive impacts of artificial intelligence.", "Faster and more accurate medical diagnosis; personalised learning; automation of repetitive tasks; better traffic and weather prediction; virtual assistants."),
("E-01", "medium", "What is the Internet of Things? Give two examples.", "A network of everyday devices with sensors connected to the internet that collect and share data; smart meters, smart home thermostats, fitness bands, smart irrigation."),
], ERQ=[
("E-01", "medium", "Explain the importance of blockchain and two technologies that make it work.", "Importance: secure, transparent, tamper-resistant records without a central authority; used in banking, land records, supply chains. Technologies: cryptographic hashing links blocks so changes are detected; distributed consensus (proof of work/stake) lets nodes agree; also digital signatures and peer-to-peer networks."),
("E-02", "medium", "Who are the stakeholders of an AI system? Explain four points to consider while designing a fair AI application.", "Stakeholders: users, developers, businesses, government/regulators, affected public. Design points: unbiased and representative training data; transparency and explainability; privacy and security of data; accountability and human oversight; accessibility."),
])

U[6] = dict(MCQ=[
("F-02", "medium", "An environmental concern of large data centres is:", ["Higher carbon emissions from electricity use", "Less e-waste", "Lower water use", "More paper waste"], "Energy-hungry."),
("F-01", "medium", "Which behaviour shows digital responsibility?", ["Cross-checking facts before sharing", "Sharing unverified stories", "Using copyrighted images freely", "Clicking every promotion"], "Verify first."),
("F-02", "easy", "The gap between people who have access to digital technology and those who do not is the:", ["Digital divide", "Firewall", "Bandwidth", "Cloud"], "Access gap."),
], SRQ=[
("F-02", "easy", "Define assistive technology and give two uses.", "Technology that helps people with disabilities perform tasks; screen readers for blind users, speech-to-text for people who cannot type, hearing aids, eye-tracking devices."),
("F-02", "medium", "Explain the impact of the digital divide on connectivity and give two strategies to bridge it.", "People without internet or devices miss education, jobs and services, widening inequality. Strategies: low-cost internet and community Wi-Fi in rural areas; subsidised devices and digital literacy training."),
("F-01", "medium", "How can you check whether online information is reliable? Give three ways.", "Check the author and source credibility; compare with other trusted sources; check the date; look for evidence and references; watch for bias."),
], ERQ=[
("F-01", "medium", "Define a reliable source of information and explain four such sources.", "A source that is accurate, up to date, evidence-based and from a qualified author or institution. Examples: peer-reviewed journals; official government and statistics websites; reputable news organisations with editorial checks; textbooks and encyclopaedias by experts; university websites."),
])

U[7] = dict(MCQ=[
("G-01", "easy", "Which is an example of good digital citizenship?", ["Communicating respectfully online", "Sharing others' private data", "Plagiarising content", "Ignoring copyright"], "Respect."),
("G-01", "medium", "To learn the needs of school principals in detail, the best method is:", ["Interview", "Simulation", "Prototyping", "Random guessing"], "In-depth answers."),
("G-01", "medium", "A search for an exact phrase uses:", ["Quotation marks", "Brackets", "Hash sign", "Asterisk only"], "\"exact phrase\"."),
], SRQ=[
("G-01", "easy", "Give three advantages of infographics.", "Present complex data simply and visually; easy to remember; attractive and shareable; save reading time."),
("G-01", "easy", "Give three everyday applications of simulation.", "Flight simulators for pilot training; weather forecasting models; traffic planning; medical training on virtual patients; video games."),
("G-01", "medium", "Explain three advanced search techniques.", "Quotes for exact phrases; minus sign to exclude words; site: to search within a website; filetype: to find PDFs; OR to include alternatives."),
], ERQ=[])

U[8] = dict(MCQ=[
("H-01", "medium", "Digital entrepreneurship mainly involves:", ["Using digital technology to create innovative businesses", "Only traditional business models", "Manual processes only", "Avoiding online channels"], "Digital innovation."),
("H-01", "easy", "Which digital tool is most useful for quick market research?", ["Social media polls and analytics", "Fax machine", "Typewriter", "Landline phone only"], "Reach customers."),
("H-01", "medium", "A simple early model of a product used to test an idea is a:", ["Prototype", "Patent", "Invoice", "License"], "Test before building."),
], SRQ=[
("H-01", "easy", "Give three reasons why prototyping is important.", "Tests ideas early with users; finds problems before costly development; helps explain the idea to investors; allows quick improvements."),
("H-01", "easy", "List three tools used to build a prototype.", "Figma, Canva or Adobe XD for app/web mock-ups; paper sketches; Arduino or 3D printing for physical products; no-code website builders."),
("H-01", "medium", "Describe the design-test-iterate cycle for a business idea.", "Design a simple prototype; test it with real users and collect feedback; improve (iterate) and test again until the product meets user needs."),
], ERQ=[])

# 50% MCQ pattern (2026): extra straight and situation-based MCQs
from fb_cs11_more import MORE, SCEN
for _u in U:
    U[_u]["MCQ"] = U[_u]["MCQ"] + MORE.get(_u, [])
    U[_u]["MCQS"] = SCEN.get(_u, [])
