"""Federal Board Computer Science 12 (HSSC-II, NCP 2022-23), FBISE Assessment Framework domains A-H.
Units are the AF domains: 1 A Computer Systems, 2 B Computational Thinking and Algorithms, 3 C Programming Fundamentals,
4 D Data and Analysis, 5 E Applications of Computer Science, 6 F Impacts of Computing, 7 G Digital Literacy,
8 H Entrepreneurship in the Digital Age.
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). Code goes between ``` marks."""

D = {}

D[1] = dict(MCQ=[
("A-03", "easy", "Which is an example of a trade-off between usability and security?", ["Requiring long complex passwords that are harder to remember", "Using a larger monitor", "Installing more RAM", "Changing the wallpaper"], "Stronger security makes use harder."),
("A-02", "easy", "Which is the best way to improve the usability of a website?", ["Conduct usability testing and fix the problems found", "Add more animations", "Use smaller fonts", "Hide the menu"], "Test with real users."),
("A-02", "easy", "HCI stands for:", ["Human-Computer Interaction", "High Capacity Interface", "Human Coding Instruction", "Hardware Control Interface"], "Definition."),
("A-01", "easy", "Designing devices so that people with disabilities can use them is called:", ["Accessibility", "Scalability", "Portability", "Compatibility"], "Inclusive design."),
("A-01", "medium", "A screen reader mainly helps users who are:", ["Visually impaired", "Hearing impaired", "Colour blind only", "Left-handed"], "Reads text aloud."),
("A-03", "medium", "The zero-trust security model is based on the idea of:", ["Never trust, always verify", "Trust everyone inside the network", "Trust only administrators", "No passwords needed"], "Every request is verified."),
("A-02", "medium", "Which is a common usability problem in an app?", ["Confusing navigation", "Fast loading", "Clear labels", "Consistent layout"], "Users cannot find features."),
("A-01", "easy", "Captions on videos improve accessibility mainly for users who are:", ["Hearing impaired", "Visually impaired", "Elderly only", "Children only"], "Text for audio."),
("A-03", "medium", "Which measure increases security but may reduce convenience?", ["Two-factor authentication", "Auto-login on every device", "Saving passwords in plain text", "Disabling updates"], "Extra step for users."),
("A-02", "medium", "An environmental impact of HCI design choices is:", ["Energy-efficient interfaces such as dark mode on OLED screens", "Higher screen resolution only", "More pop-up ads", "Longer passwords"], "Design affects power use."),
("A-01", "easy", "Biometric login (fingerprint) is an example of improving:", ["Both usability and security", "Only storage", "Only display quality", "Network speed"], "Fast and secure."),
("A-03", "hard", "A company requires employees to use only company devices for work. The main benefit is:", ["Better control over security", "More flexibility for employees", "Lower security", "No need for passwords"], "Managed devices."),
], SRQ=[
("A-02", "easy", "Define usability testing and explain its role in improving user experience.", "Usability testing: observing real users perform tasks with a product to find problems. Role: finds confusing parts, measures time/errors and satisfaction, and guides design fixes so the product becomes easier and more pleasant to use."),
("A-02", "medium", "Give three reasons why Human-Computer Interaction is important in designing software.", "Makes systems easy to learn and use; reduces user errors and frustration; improves productivity and accessibility for diverse users (and increases user satisfaction and adoption)."),
("A-03", "medium", "A company restricts employees to working only on company devices. How can it balance security and flexibility?", "Use managed devices with VPN and strong authentication for security; allow secure remote access, cloud tools and approved apps for flexibility; set clear policies and train staff."),
("A-03", "medium", "List three factors to consider when implementing cybersecurity measures in an organisation.", "Cost and available budget; effect on efficiency and usability for staff; privacy and ethical/legal requirements (also the level of risk and type of data)."),
("A-03", "medium", "How can an organisation maintain a balance between usability and security?", "Use risk-based security (stronger controls for sensitive data); user-friendly methods like biometrics or single sign-on; regular user feedback and training."),
("A-01", "medium", "A visually impaired user struggles with a low-contrast website. Suggest three ways to improve its usability.", "Increase colour contrast; support screen readers with alt text and proper headings; allow text resizing and keyboard navigation."),
("A-01", "easy", "Differentiate between usability and accessibility.", "Usability: how easily, efficiently and pleasantly any user can use a system. Accessibility: whether people with disabilities can use it at all (screen readers, captions, keyboard access)."),
("A-03", "hard", "Explain the zero-trust security model with an example.", "No user or device is trusted by default, even inside the network; every access request is authenticated, authorised and checked. Example: an employee must verify identity and device health each time to open payroll data."),
("A-02", "medium", "Name three common usability problems and one method to improve each.", "Confusing navigation – clear menus and search; small or unreadable text – larger fonts and contrast; too many steps – simplify workflow and use defaults."),
("A-02", "medium", "Explain two social and two economic impacts of good HCI design.", "Social: more people (elderly, disabled) can use services; less frustration. Economic: higher productivity and sales; lower training and support costs."),
], ERQ=[
("A-02", "medium", "Explain Human-Computer Interaction (HCI) under: (a) usability (b) common problems (c) improvement methods (d) ethical and social impacts (e) economic and environmental impacts. Give examples.", "(a) Ease, efficiency, satisfaction. (b) Confusing navigation, clutter, poor feedback. (c) User testing, iterative design, consistency, accessibility guidelines. (d) Inclusion, privacy, avoiding addictive design. (e) Productivity and lower costs; energy-efficient design and less e-waste."),
("A-03", "hard", "(a) Explain the trade-off between usability and security with two examples. (b) Recommend cybersecurity measures for a small online shop, balancing cost, efficiency and privacy.", "(a) Complex passwords vs easy login; frequent re-authentication vs smooth use. (b) HTTPS, 2FA for admin, regular updates and backups, payment through trusted gateways, minimal data collection, staff training; cheap and privacy-friendly."),
("A-01", "medium", "Discuss usability, security and accessibility of a mobile banking app with suggestions to improve each.", "Usability: simple menus, quick transfers; security: biometrics, OTP, encryption, auto-logout; accessibility: screen-reader support, large text, Urdu language option."),
])

D[2] = dict(MCQ=[
("B-02", "easy", "What is the main advantage of binary search over linear search?", ["It halves the search space at each step", "It works on unsorted data", "It uses more memory", "It checks every element"], "O(log n)."),
("B-02", "medium", "The in-order traversal of the BST with root 50, children 30 and 70, and leaves 20, 40, 60, 80 is:", ["20, 30, 40, 50, 60, 70, 80", "50, 30, 20, 40, 70, 60, 80", "20, 40, 30, 60, 80, 70, 50", "50, 70, 30, 80, 60, 40, 20"], "Left, root, right gives sorted order."),
("B-02", "easy", "Binary search requires the data to be:", ["Sorted", "Unsorted", "In a tree", "In a stack"], "Condition."),
("B-02", "easy", "A stack works on the principle of:", ["Last In, First Out", "First In, First Out", "Random access", "Priority order"], "LIFO."),
("B-02", "easy", "A queue works on the principle of:", ["First In, First Out", "Last In, First Out", "Sorted order", "Random order"], "FIFO."),
("B-02", "medium", "In pre-order traversal of a binary tree, nodes are visited in the order:", ["Root, left, right", "Left, root, right", "Left, right, root", "Right, root, left"], "Definition."),
("B-02", "medium", "In post-order traversal, the root is visited:", ["Last", "First", "In the middle", "Twice"], "Left, right, root."),
("B-02", "medium", "The maximum number of comparisons binary search needs for 1024 sorted items is about:", ["10", "512", "1024", "100"], "log₂1024 = 10."),
("B-02", "easy", "The best data structure to store a company's hierarchy of employees is a:", ["Tree", "Queue", "Stack", "Single variable"], "Hierarchical data."),
("B-01", "medium", "When evaluating a computational solution, 'correctness' means:", ["It produces the right output for all valid inputs", "It runs fastest", "It has the fewest lines", "It uses colours"], "Criterion."),
("B-01", "medium", "Which criterion checks how much time and memory a solution uses?", ["Efficiency", "Clarity", "Correctness", "Usability"], "Resources."),
("B-02", "medium", "Which data structure is used for the 'undo' feature in editors?", ["Stack", "Queue", "Tree", "Graph"], "Last action undone first."),
], SRQ=[
("B-02", "easy", "How does binary search help in searching large datasets? Explain three key points.", "Works on sorted data; compares the target with the middle element and discards half each time; needs only about log₂n comparisons (e.g. 20 for a million items), so it is much faster than linear search."),
("B-02", "medium", "Perform an in-order traversal of the BST: root 50; 30 (left) with 20, 40; 70 (right) with 60, 80. List the visit sequence.", "20, 30, 40, 50, 60, 70, 80 (left subtree, root, right subtree)."),
("B-02", "medium", "Recommend a data structure for hierarchical employee data and explain how it is used.", "A tree: CEO as root, managers as children, staff as their children; parent-child links show reporting lines; traversal lists everyone under a manager."),
("B-02", "medium", "Give a real-world example of a tree data structure and explain it.", "File system: root folder contains sub-folders and files; each folder is a node with children; paths follow from root to leaf (also family tree, organisation chart, HTML DOM)."),
("B-02", "medium", "Which is the most efficient algorithm to find a keyword in a large sorted list? Explain how it works.", "Binary search: set low and high, check middle; if equal found, if smaller search left half, else right half; repeat until found or range empty."),
("B-01", "medium", "How can the effectiveness of a computational solution be assessed?", "Check correctness with test cases (including edge cases), efficiency (time and memory), and clarity/readability and maintainability of the code."),
("B-02", "easy", "Differentiate between stack and queue with one example each.", "Stack: LIFO, push/pop at one end (undo, browser back). Queue: FIFO, insert at rear and remove at front (printer jobs, ticket line)."),
("B-02", "medium", "Write the pre-order and post-order traversals of the BST: root 50; 30 with 20, 40; 70 with 60, 80.", "Pre-order: 50, 30, 20, 40, 70, 60, 80. Post-order: 20, 40, 30, 60, 80, 70, 50."),
("B-02", "hard", "Trace binary search for 23 in [3, 8, 12, 17, 23, 31, 42].", "low=0, high=6, mid=3 (17) < 23 → low=4; mid=5 (31) > 23 → high=4; mid=4 (23) found at index 4."),
("B-01", "medium", "Compare linear search and binary search on three points.", "Linear: any order, checks one by one, O(n). Binary: sorted only, halves each step, O(log n); binary faster for large data, linear simpler for small/unsorted lists."),
], ERQ=[
("B-02", "hard", "An organisation tree has CEO at the root, with departments HR, Finance and IT; IT has Security and Networks. (a) Use DFS and BFS to find the Security department. (b) Write the visit sequence of one method.", "(a) DFS goes deep along one branch first using a stack/recursion; BFS visits level by level using a queue. (b) BFS: CEO, HR, Finance, IT, Security (found). DFS: CEO, HR, Finance, IT, Security."),
("B-02", "medium", "(a) Explain stack, queue and tree with diagrams. (b) Give one application of each.", "(a) Stack LIFO with push/pop; queue FIFO with enqueue/dequeue; tree of nodes with root and children. (b) Undo feature; print queue; file system."),
])

D[3] = dict(MCQ=[
("C-01", "easy", "The primary benefit of object-oriented programming is:", ["Reusable and modular code", "Faster typing", "No need for testing", "Smaller hardware"], "Classes and objects."),
("C-01", "easy", "In Python, a class constructor is defined with:", ["__init__", "__main__", "constructor()", "init()"], "Special method."),
("C-01", "medium", "Which OOP concept lets a class reuse the attributes and methods of another class?", ["Inheritance", "Encapsulation", "Polymorphism", "Abstraction"], "Child class."),
("C-01", "medium", "In functional programming, functions ideally:", ["Avoid changing state (no side effects)", "Always print output", "Use global variables", "Change their inputs"], "Pure functions."),
("C-02", "easy", "Which Python structure stores data as key-value pairs?", ["Dictionary", "List", "Tuple", "String"], "dict."),
("C-02", "easy", "Which file mode opens a file for writing and erases existing content?", ["'w'", "'r'", "'a'", "'x+'"], "Write mode."),
("C-02", "medium", "A primary key in a database table:", ["Uniquely identifies each record", "Can repeat in many rows", "Stores passwords", "Is always text"], "Unique."),
("C-02", "medium", "The SQL clause used to sort results is:", ["ORDER BY", "WHERE", "GROUP", "SORT"], "Sorting."),
("C-02", "medium", "A table is in 3NF when it is in 2NF and has no:", ["Transitive dependencies", "Primary key", "Columns", "Rows"], "Non-key depends on non-key."),
("C-02", "easy", "What is the output of len([2, 4, 6, 8])?", ["4", "8", "20", "3"], "Four items."),
("C-01", "medium", "In class Car with self.brand, 'self' refers to:", ["The current object", "The class name", "A global variable", "The module"], "Instance."),
("C-02", "medium", "Which statement reads a whole text file into one string?", ["f.read()", "f.write()", "f.close()", "f.append()"], "read()."),
], SRQ=[
("C-02", "hard", "Convert the table STUDENT(RollNo, Name, CourseID, CourseName, Teacher) where CourseName and Teacher depend on CourseID, into 3NF.", "STUDENT(RollNo, Name, CourseID) and COURSE(CourseID, CourseName, Teacher); CourseID in STUDENT is a foreign key; removes the transitive dependency RollNo → CourseID → CourseName/Teacher."),
("C-02", "medium", "Table EMPLOYEE(ID, Name, Dept, Salary). Write SQL to (a) show names in the IT department (b) list all employees by salary in descending order.", "(a) SELECT Name FROM EMPLOYEE WHERE Dept = 'IT'; (b) SELECT * FROM EMPLOYEE ORDER BY Salary DESC;"),
("C-02", "medium", "Compare storing student records in a nested list and in a dictionary in Python.", "Nested list: [[1, 'Ali', 85], ...] accessed by index, must search by looping. Dictionary: {1: {'name': 'Ali', 'marks': 85}} accessed directly by key (roll number), clearer and faster lookup."),
("C-01", "medium", "Differentiate between object-oriented and functional programming paradigms.", "OOP organises code into classes and objects with state and methods (encapsulation, inheritance). Functional uses pure functions without side effects, treats functions as values (map, filter), avoids changing state."),
("C-01", "medium", "Write a Python class Student with attributes name and marks and a method show() that prints them.", "```\nclass Student:\n    def __init__(self, name, marks):\n        self.name = name\n        self.marks = marks\n    def show(self):\n        print(self.name, self.marks)\n```"),
("C-02", "medium", "Write Python code to write three lines to a file notes.txt and then read and print it.", "```\nwith open('notes.txt', 'w') as f:\n    f.write('Line 1\\nLine 2\\nLine 3\\n')\nwith open('notes.txt', 'r') as f:\n    print(f.read())\n```"),
("C-02", "easy", "Differentiate between primary key and foreign key with an example.", "Primary key uniquely identifies a record (RollNo in STUDENT). Foreign key is a field that refers to the primary key of another table (CourseID in STUDENT referring to COURSE)."),
("C-02", "medium", "What is the output?\n```\nd = {'a': 1, 'b': 2}\nd['c'] = 3\nprint(len(d), d['b'])\n```", "3 2"),
], ERQ=[
("C-01", "medium", "Design a Python OOP vehicle system: (a) a class Vehicle with attributes type, brand, model and mileage (b) a constructor and methods to update mileage and display details (c) create two vehicles, update their mileage and display them.", "```\nclass Vehicle:\n    def __init__(self, vtype, brand, model, mileage):\n        self.vtype = vtype\n        self.brand = brand\n        self.model = model\n        self.mileage = mileage\n    def update_mileage(self, km):\n        self.mileage += km\n    def display(self):\n        print(self.vtype, self.brand, self.model, self.mileage)\n\ncar = Vehicle('Car', 'Toyota', 'Corolla', 12000)\nbike = Vehicle('Bike', 'Honda', 'CD70', 5000)\ncar.update_mileage(300)\nbike.update_mileage(120)\ncar.display()\nbike.display()\n```"),
("C-02", "hard", "(a) Explain normalisation up to 3NF with an example. (b) Write Python code that connects to an SQLite database, creates a table STUDENT and inserts one record.", "(a) 1NF atomic values; 2NF no partial dependency; 3NF no transitive dependency – split tables. (b)\n```\nimport sqlite3\ncon = sqlite3.connect('school.db')\ncur = con.cursor()\ncur.execute('CREATE TABLE IF NOT EXISTS STUDENT(roll INTEGER PRIMARY KEY, name TEXT)')\ncur.execute('INSERT INTO STUDENT VALUES (1, \"Ali\")')\ncon.commit()\ncon.close()\n```"),
("C-02", "medium", "Write a Python program that reads a text file and counts how many times each letter occurs, storing the counts in a dictionary.", "```\ncounts = {}\nwith open('text.txt') as f:\n    for ch in f.read().lower():\n        if ch.isalpha():\n            counts[ch] = counts.get(ch, 0) + 1\nprint(counts)\n```"),
])

D[4] = dict(MCQ=[
("D-03", "medium", "The significance level α in hypothesis testing is the probability of:", ["Rejecting a true null hypothesis", "Accepting a false null hypothesis", "Getting a large sample", "A correct model"], "Type I error."),
("D-01", "medium", "A confusion matrix shows TP = 90 and FP = 30. The precision is:", ["75%", "90%", "30%", "60%"], "90 / (90 + 30)."),
("D-01", "easy", "Splitting data into training and testing sets is done to:", ["Check how well the model works on new data", "Make the data bigger", "Remove all errors", "Speed up the computer"], "Evaluation."),
("D-01", "medium", "Creating new useful input variables from raw data is called:", ["Feature engineering", "Data deletion", "Hyperparameter tuning", "Visualization"], "Definition."),
("D-01", "medium", "A rule-based system differs from machine learning because it:", ["Follows rules written by humans", "Learns patterns from data", "Needs training data", "Improves automatically"], "Fixed rules."),
("D-01", "medium", "Settings such as learning rate that are chosen before training are called:", ["Hyperparameters", "Features", "Labels", "Weights"], "Tuned."),
("D-03", "medium", "If the p-value is smaller than the significance level (e.g. 0.05), we:", ["Reject the null hypothesis", "Accept the null hypothesis always", "Increase α", "Stop collecting data"], "Significant result."),
("D-02", "easy", "The mean of 4, 8, 6, 2 is:", ["5", "4", "6", "20"], "20/4."),
("D-02", "easy", "Which chart is best to show change over time?", ["Line chart", "Pie chart", "Scatter of categories", "Table only"], "Trend."),
("D-01", "hard", "Saying 'ice-cream sales cause drowning' from correlated data confuses:", ["Correlation with causation", "Mean with median", "Precision with recall", "Training with testing"], "Predictive vs causal."),
("D-02", "medium", "The middle value of sorted data is the:", ["Median", "Mean", "Mode", "Range"], "Definition."),
], SRQ=[
("D-01", "medium", "What is the purpose of a train-test split in machine learning?", "To train the model on one part of the data and evaluate it on unseen data, so we can check generalisation and avoid overfitting (e.g. 80% train, 20% test)."),
("D-01", "medium", "Define feature engineering and explain its importance.", "Selecting, transforming or creating input variables from raw data (e.g. age from date of birth). Good features improve model accuracy, reduce noise and training time."),
("D-01", "medium", "List the key steps in building a machine learning model.", "Collect and clean data; feature engineering; split into train/test; choose and train a model; evaluate with metrics; tune hyperparameters; deploy and monitor."),
("D-02", "medium", "Give three benefits of data visualization in decision-making.", "Shows trends and patterns quickly; highlights outliers and comparisons; communicates results clearly to non-experts for faster decisions."),
("D-01", "hard", "A model has TP = 80, FP = 20, FN = 10, TN = 90. Calculate accuracy and precision.", "Accuracy = (80 + 90) / 200 = 85%. Precision = 80 / (80 + 20) = 80%."),
("D-03", "medium", "Define null and alternative hypotheses with an example.", "H₀: no effect/difference (a new study method does not change marks). H₁: there is an effect (the new method increases marks)."),
("D-01", "medium", "Differentiate between predictive and causal reasoning.", "Predictive: uses patterns to forecast outcomes without proving why. Causal: establishes that one factor actually causes another, usually needing experiments."),
("D-02", "easy", "Find the mean, median and mode of 3, 5, 5, 7, 10.", "Mean 6; median 5; mode 5."),
], ERQ=[
("D-03", "medium", "A researcher studies whether a new study technique improves students' marks. (a) State the null and alternative hypotheses. (b) Explain the role of the p-value. (c) Suggest how to present the findings visually.", "(a) H₀: the technique has no effect on marks; H₁: it improves marks. (b) The p-value is the probability of results this extreme if H₀ is true; if p < 0.05, reject H₀. (c) A bar chart or box plot of marks before/after or for both groups."),
("D-01", "hard", "(a) Compare machine learning with rule-based algorithms. (b) Explain model evaluation metrics: accuracy, precision and recall. (c) What is hyperparameter tuning?", "(a) Rules are hand-written; ML learns patterns from data and adapts. (b) Accuracy = correct/total; precision = TP/(TP+FP); recall = TP/(TP+FN). (c) Trying different settings (learning rate, depth) to get the best validation performance."),
("D-02", "medium", "Explain data storytelling. Using sample monthly sales data, describe which chart you would use and what descriptive statistics you would report.", "Presenting data as a clear narrative with context, visuals and conclusions. Line chart for monthly trend; report mean, median, highest/lowest month and range; conclude with insights and actions."),
])

D[5] = dict(MCQ=[
("E-02", "medium", "Which action is most likely to improve a neural network's performance?", ["Training with more relevant, quality data", "Removing all training data", "Using random labels", "Reducing data to one example"], "Data quality."),
("E-02", "easy", "Deep learning uses:", ["Neural networks with many layers", "Only if-else rules", "Spreadsheets only", "Single decision trees"], "Many hidden layers."),
("E-01", "easy", "IoT stands for:", ["Internet of Things", "Input of Technology", "Internal Operating Tool", "Integrated Online Text"], "Definition."),
("E-01", "medium", "Blockchain is useful for land records mainly because it is:", ["Tamper-resistant and transparent", "Very cheap paper", "Always offline", "Easy to delete"], "Immutable ledger."),
("E-01", "easy", "Storing files on remote servers accessed through the internet is:", ["Cloud computing", "Local backup", "Edge printing", "Batch processing"], "Definition."),
("E-04", "medium", "A conflict between data sharing and privacy arises when:", ["Health data helps research but could reveal personal details", "A user turns off the computer", "A file is compressed", "A printer is shared"], "Trade-off."),
("E-03", "medium", "Businesses need data protection policies mainly to:", ["Prevent breaches and unauthorized access", "Increase advertising", "Slow down staff", "Avoid backups"], "Protect stakeholders."),
("E-02", "medium", "Automatically finding edges and shapes in images is part of:", ["Feature extraction", "Data entry", "Normalization", "Sorting"], "CNN layers."),
("E-01", "medium", "Soil moisture sensors that switch on irrigation automatically are an application of:", ["IoT in agriculture", "Blockchain", "Spreadsheets", "Word processing"], "Smart farming."),
], SRQ=[
("E-01", "medium", "How can cloud computing improve accessibility and performance for an online university?", "Students access lectures and resources from anywhere on any device; servers scale up during exams; data is backed up and updated centrally; lower cost of hardware."),
("E-02", "medium", "Define deep learning and traditional machine learning.", "Traditional ML: algorithms learn from features chosen by humans (decision trees, regression). Deep learning: multi-layer neural networks that learn features automatically from raw data (images, speech)."),
("E-04", "medium", "Identify three challenges in balancing data security and privacy.", "Sharing data for useful services vs keeping it private; strong security can reduce convenience; laws differ across countries; users may not understand consent."),
("E-03", "medium", "Why should organisations assess policies that protect stakeholders' interests? Give an example.", "To protect customers, employees and partners from misuse of data and unfair practices; e.g. a bank's privacy policy that limits sharing of customer data."),
("E-02", "medium", "Give three applications of neural networks.", "Face recognition; speech assistants; medical image diagnosis; language translation; self-driving cars."),
], ERQ=[
("E-01", "medium", "(a) Give three reasons why IoT is important for smart cities or agriculture in Pakistan. (b) Suggest two ways blockchain can improve security in Pakistan.", "(a) Smart traffic and street lights save energy; sensors monitor water and soil for efficient irrigation; real-time pollution and flood monitoring. (b) Tamper-proof land records; transparent supply chain or vote/identity records."),
("E-02", "hard", "Explain neural networks: structure (input, hidden, output layers), how they learn, and two applications. Why do they need large data?", "Neurons in layers connected by weights; forward pass computes output, error back-propagated to adjust weights; applications: image recognition, speech; many parameters need lots of data to learn without overfitting."),
("E-04", "medium", "Discuss the conflict between data sharing and privacy, and suggest policy compromises.", "Sharing helps research, health and services but risks misuse and identity theft; compromises: anonymisation, consent, minimum data, access control, data protection laws."),
])

D[6] = dict(MCQ=[
("F-01", "easy", "Which security method best protects sensitive online transactions?", ["Biometric authentication", "Sharing passwords", "Public Wi-Fi", "Disabling antivirus"], "Strong identity check."),
("F-01", "easy", "A fake email that tricks users into giving passwords is:", ["Phishing", "Spam filter", "Firewall", "Encryption"], "Social engineering."),
("F-01", "medium", "Malware that locks files and demands payment is:", ["Ransomware", "Spyware", "Adware", "Firewall"], "Ransom."),
("F-01", "medium", "A DDoS attack aims to:", ["Make a service unavailable by flooding it with traffic", "Steal passwords by email", "Encrypt files", "Install updates"], "Distributed denial of service."),
("F-01", "medium", "In a Caesar cipher with shift 3, the letter A becomes:", ["D", "C", "B", "Z"], "Shift by 3."),
("F-02", "medium", "Secure websites use which protocol to encrypt data in transit?", ["HTTPS", "HTTP", "FTP", "SMTP"], "TLS."),
("F-01", "easy", "Two-factor authentication requires:", ["Two different types of proof of identity", "Two passwords of the same type", "Two computers", "Two email addresses"], "Something you know + have/are."),
("F-02", "medium", "Software that secretly monitors user activity is:", ["Spyware", "Firmware", "Freeware", "Shareware"], "Definition."),
], SRQ=[
("F-01", "easy", "Define phishing and explain how to protect against it.", "Fraudulent messages that pretend to be trusted sources to steal data. Protection: check sender and links, never share passwords/OTP, use 2FA and spam filters, report suspicious emails."),
("F-01", "medium", "Explain the purpose of cryptography and describe two common ciphers.", "Cryptography protects confidentiality and integrity by converting plaintext into ciphertext. Caesar cipher shifts letters by a fixed number; Vigenère uses a keyword to shift letters by different amounts (also substitution ciphers)."),
("F-02", "medium", "How can sharing sensitive information online lead to identity theft? Give an example.", "Criminals collect personal details (CNIC, date of birth, address, OTP) from posts or fake forms and use them to open accounts or take loans; e.g. sharing a CNIC photo on social media used to get a SIM."),
("F-02", "medium", "Explain three methods of secure data transmission.", "HTTPS/TLS encryption; VPN tunnels; end-to-end encrypted messaging; digital signatures for integrity."),
("F-01", "medium", "Encrypt 'CAB' with a Caesar cipher of shift 2 and explain decryption.", "CAB → ECD. Decryption shifts each letter back by 2."),
("F-03", "medium", "Explain three ways collaboration improves the design of applications for diverse users.", "Different perspectives reveal needs of disabled, elderly and rural users; co-design with users tests real problems; teams combine skills (design, coding, language) for inclusive solutions."),
("F-03", "medium", "Suggest three strategies to provide equal access to information for all.", "Affordable internet and devices in rural areas; content in local languages; accessible design for disabled users; public libraries and digital literacy training."),
], ERQ=[
("F-01", "medium", "(a) Why are security methods important in the digital world? (b) Explain the roles of two-factor authentication, biometric verification and cryptography.", "(a) Protect data, money and privacy from cyber attacks and fraud. (b) 2FA adds a second factor like an OTP; biometrics verify unique traits (fingerprint, face); cryptography encrypts data so only authorised people can read it."),
("F-01", "medium", "Describe five types of cyber attacks with prevention measures.", "Phishing (awareness, filters), ransomware (backups, updates), spyware (antivirus), viruses (do not open unknown files), DDoS (traffic filtering, CDN)."),
])

D[7] = dict(MCQ=[
("G-01", "easy", "A key step in advanced online searching is using:", ["Boolean operators such as AND, OR, NOT", "Only one word", "Capital letters", "Random websites"], "Refine search."),
("G-01", "easy", "Digital tools help communicate research findings mainly by:", ["Presenting data visually and clearly", "Hiding results", "Making text longer", "Deleting sources"], "Clarity."),
("G-01", "medium", "Putting a phrase in quotation marks in a search engine:", ["Searches the exact phrase", "Excludes the phrase", "Searches images only", "Translates it"], "Exact match."),
("G-01", "medium", "Which is the best sign that a website is credible?", ["Known author, references and recent date", "Many pop-up ads", "No author", "Spelling mistakes"], "Evaluate sources."),
("G-01", "medium", "The search operator site:edu.pk limits results to:", ["Pakistani educational websites", "Images", "News only", "Videos"], "Domain filter."),
], SRQ=[
("G-01", "medium", "Choose a digital tool to present research conclusions and justify your choice.", "Slides (PowerPoint/Google Slides) or an infographic tool: combines charts, images and short text, easy to share and present to an audience."),
("G-01", "medium", "How do digital tools help communicate research findings? Give one example.", "They turn data into charts, dashboards and presentations that are clear, interactive and easy to share; e.g. a Google Sheets chart embedded in a report."),
("G-01", "medium", "Explain three advanced search techniques.", "Boolean operators (AND, OR, NOT); exact phrases in quotes; filters such as site:, filetype: and date range."),
("G-01", "medium", "Give two ways to evaluate the credibility of an online source.", "Check the author's expertise and the organisation; check references, date and whether other reliable sources agree (CRAAP test)."),
], ERQ=[
("G-01", "medium", "(a) Explain two ways to evaluate the credibility of online sources. (b) Discuss the significance of two digital presentation platforms. (c) Why is verifying information important?", "(a) Author and publisher authority; accuracy with references and cross-checking. (b) Slides for structured talks; data dashboards/infographics for visual summaries. (c) Prevents spreading misinformation and wrong decisions."),
("G-01", "medium", "Plan a research project on 'Air pollution in Lahore': search strategy, tools to analyse data, and the artifact you would create to answer the research question.", "Search with keywords and operators (\"air quality\" Lahore site:gov.pk, filetype:pdf); use spreadsheets to analyse AQI data; create a report or infographic with charts and conclusions."),
])

D[8] = dict(MCQ=[
("H-01", "medium", "The riskiest assumption in refining an MVP should be:", ["Tested first because it is most critical to success", "Ignored", "Tested last", "Hidden from users"], "Validate early."),
("H-01", "easy", "MVP stands for:", ["Minimum Viable Product", "Maximum Value Plan", "Most Valuable Player", "Minimum Visual Prototype"], "Definition."),
("H-01", "medium", "A beachhead market is:", ["A small focused market to enter first", "The whole world market", "A market for beach products only", "A government market"], "Initial target."),
("H-01", "medium", "The main difference between an MVP and a prototype is that an MVP:", ["Is a working product tested with real customers", "Is only a drawing", "Is never shown to users", "Has every feature"], "Real market test."),
], SRQ=[
("H-01", "medium", "Differentiate between an MVP and a prototype.", "Prototype: early model to explore design, often not functional, tested internally. MVP: simplest working version with core features released to real users to test market demand."),
("H-01", "medium", "What is the riskiest assumption? Why should it be tested first?", "The belief that, if wrong, would make the business fail (e.g. customers will pay). Testing it first saves time and money and guides changes early."),
("H-01", "medium", "What is a beachhead market? Give an example.", "A small, specific group of customers a startup targets first to gain a foothold; e.g. a tutoring app first launched for O-level students in Islamabad."),
], ERQ=[
("H-01", "medium", "Explain the concept of a Minimum Viable Product (MVP) and its role in validating a business idea, with an example.", "MVP: simplest version with core features to test with real users. Role: tests demand and the riskiest assumption cheaply, collects feedback, guides improvement (build–measure–learn). Example: a food-delivery startup first takes orders through a WhatsApp number before building an app."),
("H-01", "medium", "Design an MVP for a mobile app that connects farmers with buyers: list core features, the riskiest assumption, the beachhead market and how you would test it.", "Features: list produce, price, contact buyer; riskiest assumption: farmers will use a phone app to sell; beachhead: vegetable farmers near one city; test with a simple WhatsApp/web form for a month and measure sales and feedback."),
])
