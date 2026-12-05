"""Extra MCQs for Federal Board Computer Science 11 under the 50% MCQ pattern (2026): more straight MCQs (MCQ) and
situation-based MCQs (MCQS) per AF domain. Imported by fb_cs11.py."""

MORE = {}
SCEN = {}

MORE[1] = [
("A-01", "easy", "The output of an XOR gate is 1 when:", ["The inputs are different", "Both inputs are 1", "Both inputs are 0", "Any input is 1"], "Exclusive OR."),
("A-01", "medium", "In Boolean algebra, A + A·B equals:", ["A", "B", "A·B", "1"], "Absorption law."),
("A-01", "easy", "A Karnaugh map for three variables has:", ["8 cells", "4 cells", "6 cells", "16 cells"], "2³."),
("A-02", "easy", "The first phase of the SDLC is usually:", ["Planning / requirement analysis", "Testing", "Maintenance", "Deployment"], "Start."),
("A-02", "medium", "Testing the internal logic and code paths of a program is called:", ["White-box testing", "Black-box testing", "Beta testing", "Acceptance testing"], "Code visible."),
("A-03", "medium", "In which topology is every device connected to every other device?", ["Mesh", "Bus", "Star", "Ring"], "Fully connected."),
("A-04", "easy", "Malware that demands payment to unlock files is:", ["Ransomware", "Adware", "Firewall", "Cookie"], "Ransom."),
]
SCEN[1] = [
("A-04", "medium", "Sara receives an email from 'her bank' asking her to click a link and confirm her password. This is most likely:", ["A phishing attack", "A software update", "Two-factor authentication", "Encryption"], "Fake request for credentials."),
("A-02", "medium", "A startup's customers keep changing their requirements every few weeks. Which development approach suits them best?", ["Agile", "Waterfall", "No testing", "Big-bang release only"], "Flexible iterations."),
("A-03", "medium", "A school lab connects 30 PCs to one switch. When one PC's cable breaks, only that PC loses connection. The topology is:", ["Star", "Bus", "Ring", "Mesh"], "Central switch."),
]

MORE[2] = [
("B-01", "easy", "A trace table is used to:", ["Track variable values step by step while running an algorithm", "Draw a flowchart", "Store a database", "Compile a program"], "Dry run."),
("B-02", "medium", "The maximum number of comparisons in a linear search of n items is:", ["n", "log₂ n", "n²", "1"], "Worst case."),
("B-02", "medium", "After the first pass of bubble sort on a list in ascending order:", ["The largest element is at the end", "The smallest element is at the start", "The list is fully sorted", "Nothing moves"], "Bubbles up."),
("B-01", "easy", "In a flowchart, input and output are shown by a:", ["Parallelogram", "Diamond", "Rectangle", "Circle"], "Symbol."),
]
SCEN[2] = [
("B-02", "medium", "A library has 100 000 books sorted by ID. To find one book by its ID as quickly as possible, the librarian's program should use:", ["Binary search", "Linear search", "Bubble sort", "Random guessing"], "Sorted + large."),
("B-02", "medium", "Ali splits his school-website project into login, timetable and results modules. He is using:", ["Decomposition", "Abstraction", "Encryption", "Sorting"], "Breaking into parts."),
("B-01", "medium", "A program should multiply only the odd numbers from 1 to 9. Which pseudocode step is correct?", ["FOR i ← 1 TO 9 STEP 2: product ← product × i", "FOR i ← 0 TO 9 STEP 2: product ← product × i", "FOR i ← 1 TO 9: product ← product + i", "product ← 0 then multiply"], "Odd numbers, start product at 1."),
("B-02", "medium", "A list [7, 3, 5] is sorted with bubble sort. After the first pass it becomes:", ["[3, 5, 7]", "[3, 7, 5]", "[7, 5, 3]", "[5, 3, 7]"], "7 moves to the end."),
("B-02", "medium", "A route-finding app shows only roads and junctions, not buildings or trees. This is an example of:", ["Abstraction", "Decomposition", "Debugging", "Iteration"], "Hide details."),
]

MORE[3] = [
("C-02", "easy", "Which is a valid variable name in Python?", ["total_marks", "2marks", "total-marks", "class"], "Letters, digits, underscore; not a keyword."),
("C-02", "medium", "The value of 17 // 5 in Python is:", ["3", "3.4", "2", "4"], "Floor division."),
("C-02", "medium", "The value of 17 % 5 in Python is:", ["2", "3", "3.4", "5"], "Remainder."),
("C-02", "easy", "Which function reads input from the user as a string?", ["input()", "print()", "read()", "scan()"], "Built-in."),
("C-02", "medium", "int(\"25\") + 5 gives:", ["30", "\"255\"", "An error", "25"], "Converted to integer."),
("C-05", "medium", "What is len([4, 7, 9, 2])?", ["4", "3", "22", "9"], "Number of items."),
("C-05", "medium", "If marks = [10, 20, 30], then marks[-1] is:", ["30", "10", "20", "An error"], "Last item."),
("C-05", "easy", "Which method adds an item to the end of a list?", ["append()", "add()", "insert_end()", "push()"], "list.append."),
("C-05", "medium", "How many times does this loop run?\n```for i in range(2, 10, 3):\n    print(i)```", ["3", "8", "4", "2"], "2, 5, 8."),
("C-06", "easy", "A function is defined in Python with the keyword:", ["def", "function", "func", "define"], "Syntax."),
("C-06", "medium", "Values passed to a function when it is called are called:", ["Arguments", "Parameters", "Keywords", "Returns"], "Call-time values."),
("C-07", "medium", "An error that occurs while the program is running, such as division by zero, is a:", ["Runtime error", "Syntax error", "Logical error", "Compile warning"], "During execution."),
("C-07", "medium", "A program runs but gives the wrong answer. This is a:", ["Logical error", "Syntax error", "Runtime error", "Hardware error"], "Wrong logic."),
("C-04", "easy", "In turtle graphics, which command moves the turtle forward by 100 units?", ["forward(100)", "move(100)", "go(100)", "step(100)"], "turtle.forward."),
]
SCEN[3] = [
("C-02", "medium", "A student writes print(\"Total: \" + 50) and gets an error. The best fix is:", ["print(\"Total: \" + str(50))", "print(\"Total: \" - 50)", "print(Total + 50)", "print(\"Total: \" * 50)"], "Convert number to string."),
("C-05", "medium", "A teacher stores marks in a list and wants the average. Which expression gives it?", ["sum(marks) / len(marks)", "max(marks) / 2", "len(marks) / sum(marks)", "marks / len(marks)"], "Sum over count."),
("C-06", "medium", "Hina writes a function area(l, w) and calls area(5, 3). Here 5 and 3 are:", ["Arguments", "Parameters", "Local variables", "Global constants"], "Values in the call."),
("C-05", "medium", "A shop program must keep asking for prices until the user types 0. Which loop is most suitable?", ["while loop", "for loop over a fixed range", "No loop", "if statement only"], "Unknown number of repetitions."),
("C-07", "medium", "A program to find the average divides by len(marks), but crashes when the list is empty. The error type is:", ["Runtime error (ZeroDivisionError)", "Syntax error", "Logical error only", "Indentation error"], "Division by zero."),
]

MORE[4] = [
("D-03", "easy", "The value that occurs most often in a data set is the:", ["Mode", "Mean", "Median", "Range"], "Definition."),
("D-01", "medium", "In y = 3x + 2, the slope is:", ["3", "2", "5", "x"], "Coefficient of x."),
("D-02", "medium", "A group that does not receive the treatment in an experiment is the:", ["Control group", "Sample error", "Treatment group", "Outlier"], "Comparison."),
]
SCEN[4] = [
("D-01", "medium", "A taxi charges Rs 100 to start and Rs 50 per km. The fare for 6 km is:", ["Rs 400", "Rs 300", "Rs 600", "Rs 350"], "100 + 50 × 6."),
("D-03", "medium", "A teacher wants to show the share of students in each house (Red, Blue, Green, Yellow) of the school. The best chart is:", ["Pie chart", "Scatter plot", "Line graph", "Histogram"], "Parts of a whole."),
("D-02", "medium", "A survey finds that students who sleep more get higher marks. The researcher should conclude that:", ["Sleep and marks are correlated, but causation is not proved", "Sleep definitely causes higher marks", "Marks cause sleep", "There is no relationship"], "Correlation ≠ causation."),
]

MORE[5] = [
("E-01", "medium", "Renting virtual servers and storage over the internet is:", ["IaaS", "SaaS", "PaaS", "LAN"], "Infrastructure."),
("E-01", "easy", "A smart meter that sends electricity usage to the company is an example of:", ["Internet of Things", "Blockchain", "Spreadsheet", "Compiler"], "Connected device."),
("E-01", "medium", "Each block in a blockchain is linked to the previous block by its:", ["Hash", "Password", "IP address", "File name"], "Chain of hashes."),
("E-02", "easy", "The AI field that enables computers to interpret images is:", ["Computer vision", "Natural language processing", "Cloud computing", "Networking"], "Vision."),
("E-02", "medium", "Bias in an AI system most often comes from:", ["Unrepresentative training data", "Fast processors", "Large screens", "Good documentation"], "Data bias."),
("E-01", "medium", "Google Docs used through a web browser is an example of:", ["SaaS", "IaaS", "PaaS", "Firmware"], "Software as a service."),
]
SCEN[5] = [
("E-02", "medium", "A bank uses a chatbot that answers customers' typed questions in Urdu and English. The main AI technology used is:", ["Natural language processing", "Computer vision", "Blockchain", "Robotics"], "Language."),
("E-01", "medium", "A farmer's soil-moisture sensors switch on pumps automatically and report to his phone. This system is an example of:", ["IoT", "SaaS", "Blockchain", "Virtual reality"], "Connected sensors."),
("E-01", "medium", "A company wants a tamper-proof record of each step a mango shipment takes from farm to shop. The best technology is:", ["Blockchain", "Spreadsheet on one PC", "Email", "Paper register"], "Shared ledger."),
]

MORE[6] = [
("F-02", "easy", "A screen reader is an example of:", ["Assistive technology", "Malware", "Cloud storage", "Encryption"], "Helps the visually impaired."),
]
SCEN[6] = [
("F-01", "medium", "A viral post claims a cure for diabetes but gives no source. Before sharing it, Bilal should:", ["Check trusted health sources", "Share it quickly", "Add more claims", "Forward to all groups"], "Verify."),
("F-02", "medium", "A village school has no internet while city schools take online classes. This illustrates:", ["The digital divide", "Cloud computing", "Assistive technology", "Encryption"], "Access gap."),
("F-02", "medium", "A student who cannot use her hands writes assignments using speech-to-text software. This is an example of:", ["Assistive technology", "Phishing", "Data mining", "Cyberbullying"], "Accessibility."),
("F-01", "medium", "A news website shows only stories that match a reader's past clicks. This can create:", ["A filter bubble with one-sided information", "Better encryption", "Faster internet", "Assistive technology"], "Algorithmic bias."),
("F-02", "medium", "A company runs a huge data centre on coal power. The main environmental concern is:", ["High carbon emissions", "Less e-waste", "Lower electricity bills", "More paper use"], "Energy source."),
]

MORE[7] = [
("G-01", "medium", "To search only within the website fbise.edu.pk, you type:", ["site:fbise.edu.pk", "\"fbise.edu.pk\"", "-fbise.edu.pk", "link fbise"], "site: operator."),
("G-01", "easy", "A visual that combines charts, icons and short text to explain data is a(n):", ["Infographic", "Spreadsheet", "Database", "Algorithm"], "Visual summary."),
]
SCEN[7] = [
("G-01", "medium", "Amna wants opinions of 500 students about the canteen quickly. The best data collection method is:", ["Online survey", "One-to-one interviews with all", "Laboratory experiment", "Observation for a year"], "Many people, quick."),
("G-01", "medium", "Usman searches for climate change reports but wants only PDF files. He should add:", ["filetype:pdf", "site:pdf", "\"pdf\" only", "-pdf"], "Filter by type."),
("G-01", "medium", "A student copies a paragraph from a website into her assignment without credit. This is:", ["Plagiarism", "Citation", "Paraphrasing", "Research"], "Using others' work."),
("G-01", "medium", "Results of a class survey on favourite sports must be shared on the notice board in an attractive way. The best option is:", ["An infographic", "A long paragraph", "Raw spreadsheet printout", "Source code"], "Visual communication."),
("G-01", "medium", "A pilot trains on a computer model of an aircraft before flying a real one. This is an example of:", ["Simulation", "Prototyping a business", "Encryption", "Data mining"], "Model of reality."),
]

MORE[8] = [
("H-01", "medium", "Getting feedback from real users on an early version of a product is called:", ["User testing", "Encryption", "Compilation", "Deployment"], "Validate."),
]
SCEN[8] = [
("H-01", "medium", "Zara designs clickable screens of her food-delivery app in Figma before writing code. She is making a:", ["Prototype", "Final release", "Database", "Firewall"], "Early model."),
("H-01", "medium", "After users complain that an app's checkout is confusing, the team changes the design and tests again. This step is:", ["Iteration", "Abstraction", "Encryption", "Sorting"], "Design-test-iterate."),
("H-01", "medium", "A student wants to know whether people would buy her handmade bags online. The cheapest first step is to:", ["Run a social media poll", "Open a factory", "Buy an expensive website", "Print 10 000 flyers"], "Market research."),
]
