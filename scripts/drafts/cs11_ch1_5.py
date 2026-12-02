# Class 11 Computer Science & Entrepreneurship (Punjab, PECTAA 2025 English medium; 2027 exam) - draft questions, units 1-5.
# Written in our own words from the textbook. Page = printed page number (PDF page - 3).
# ALP 2026-27 (Notification 1239) removals avoided: 1.5 UML diagrams; 2.8 OOP, 2.9 exceptions and files, 2.10 testing and
# debugging in Python; 3.3.3 complexity classes (P, NP...); 5.3 statistical models, 5.4.1.5 boxplots.
# Deleted exercise questions are not used. The board asks one 8-mark question per unit; we keep it as parts (a) and (b)
# of 4 marks each from the same unit (like computer 9 and 10).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Unit 1: Introduction to Software Systems Development (1.5 removed)
 M(1, "1.1", 1, "easy", "The process of designing, coding, testing and maintaining software is called:", ["software development", "hardware design", "networking", "data entry"], 0, "Software development."),
 M(1, "1.2", 2, "easy", "The first stage of the Software Development Life Cycle is:", ["design", "requirement gathering", "testing", "deployment"], 1, "Find out what the software must do."),
 M(1, "1.2", 2, "easy", "Non-functional requirements are mainly concerned with:", ["system usability and performance", "business rules", "data input and validation", "core logic of the application"], 0, "How well the system works."),
 M(1, "1.2", 2, "easy", "'The user can log in with email and password' is a:", ["non-functional requirement", "functional requirement", "design pattern", "risk"], 1, "What the system does."),
 M(1, "1.2", 4, "easy", "Fixing bugs and updating software after release is done in the:", ["design phase", "coding phase", "maintenance phase", "requirement phase"], 2, "Last SDLC stage."),
 M(1, "1.2", 4, "medium", "Releasing the software for users to use is called:", ["testing", "deployment", "design", "maintenance"], 1, "Deployment stage."),
 M(1, "1.3", 5, "easy", "In the Waterfall model:", ["phases overlap freely", "each phase is completed before the next begins", "work is done in sprints", "testing is done first"], 1, "Linear and sequential."),
 M(1, "1.3", 5, "medium", "The Waterfall model is most suitable for projects with:", ["changing requirements", "clear and fixed requirements", "very large teams only", "no testing"], 1, "Changes are costly later."),
 M(1, "1.3", 7, "easy", "A software development model involving short cycles or sprints is:", ["Waterfall model", "Agile methodology", "Lean software development", "Spiral model"], 1, "Model paper/book MCQ."),
 M(1, "1.3", 7, "medium", "Two developers working at one workstation, one writing code and the other reviewing it, is called:", ["continuous integration", "test-driven development", "pair programming", "deployment"], 2, "Agile practice."),
 M(1, "1.3", 7, "medium", "Writing tests before writing the code is called:", ["pair programming", "test-driven development", "debugging", "integration testing"], 1, "TDD."),
 M(1, "1.3", 7, "medium", "Regularly merging code changes into a central repository to detect problems early is:", ["continuous integration", "pair programming", "maintenance", "waterfall"], 0, "Agile practice."),
 M(1, "1.4", 8, "easy", "A crucial aspect of comprehensive project planning is:", ["understanding the project scope and tasks", "deciding the colour scheme", "hiring a large team", "ignoring risks"], 0, "Book MCQ 5."),
 M(1, "1.4", 8, "medium", "Which factor does not influence the cost estimation of a software project?", ["scope of the project", "technology stack", "number of meetings held", "project duration"], 2, "Book MCQ 6."),
 M(1, "1.4", 9, "medium", "The first step in risk assessment and management is to:", ["develop mitigation strategies", "identify risks", "monitor and review", "deploy the software"], 1, "Identify, analyze, mitigate, monitor."),
 M(1, "1.6", 13, "easy", "The design pattern that makes sure only one object of a class is created is:", ["Factory", "Singleton", "Observer", "Strategy"], 1, "Model paper MCQ."),
 M(1, "1.6", 14, "medium", "The design pattern in which objects are created through a common method without specifying the exact class is:", ["Singleton", "Factory", "Observer", "Strategy"], 1, "Factory pattern."),
 M(1, "1.6", 14, "medium", "A pattern in which many objects are notified automatically when one object changes is:", ["Observer", "Strategy", "Singleton", "Factory"], 0, "E.g. news subscribers."),
 M(1, "1.6", 14, "medium", "A pattern that lets a program choose among different algorithms at run time is:", ["Factory", "Strategy", "Singleton", "Observer"], 1, "E.g. payment methods."),
 M(1, "1.7", 15, "easy", "Testing individual parts (functions or modules) of a program separately is:", ["unit testing", "system testing", "acceptance testing", "integration testing"], 0, "Smallest testable parts."),
 M(1, "1.7", 15, "medium", "Testing whether different modules work together correctly is:", ["unit testing", "integration testing", "acceptance testing", "debugging"], 1, "Combined modules."),
 M(1, "1.7", 16, "medium", "Testing done by the users to check if the software meets their needs is:", ["unit testing", "system testing", "acceptance testing", "integration testing"], 2, "Final testing."),
 M(1, "1.8", 16, "easy", "A program that converts source code into machine code is a:", ["debugger", "translator", "editor", "repository"], 1, "Compiler or interpreter."),
 M(1, "1.8", 17, "easy", "PyCharm is an example of a(n):", ["IDE", "source code repository", "online platform", "translator only"], 0, "Integrated development environment."),
 M(1, "1.8", 17, "easy", "GitHub is an example of a:", ["language editor", "source code repository", "debugger", "compiler"], 1, "Version control platform."),
 # ---- Unit 2: Python Programming (2.8-2.10 removed)
 M(2, "2.1", 20, "easy", "Python is a:", ["low-level language", "high-level, easy-to-learn language", "machine language", "assembly language"], 1, "Simple syntax."),
 M(2, "2.2", 22, "easy", "Which is a valid variable name in Python?", ["2total", "total_marks", "total-marks", "class"], 1, "Cannot start with digit, no hyphen, no keyword."),
 M(2, "2.2", 22, "easy", "The function used to take input from the user in Python is:", ["print()", "input()", "get()", "scan()"], 1, "input() returns a string."),
 M(2, "2.2", 23, "medium", "To read a whole number from the user, we write:", ["x = input()", "x = int(input())", "x = float(input())", "x = str(input())"], 1, "Convert string to int."),
 M(2, "2.2", 22, "easy", "The data type of 3.14 in Python is:", ["int", "float", "str", "bool"], 1, "Decimal number."),
 M(2, "2.2", 21, "easy", "A comment in Python starts with:", ["//", "#", "/*", "--"], 1, "Ignored by the interpreter."),
 M(2, "2.3", 23, "easy", "The operator used for exponentiation in Python is:", ["^", "**", "//", "%"], 1, "2 ** 3 = 8."),
 M(2, "2.3", 23, "medium", "The result of 17 // 5 in Python is:", ["3.4", "3", "2", "4"], 1, "Floor division."),
 M(2, "2.3", 23, "medium", "The result of 17 % 5 in Python is:", ["3", "2", "3.4", "5"], 1, "Remainder."),
 M(2, "2.3", 24, "easy", "The comparison operator for 'not equal to' is:", ["<>", "!=", "=!", "=="], 1, "!="),
 M(2, "2.3", 25, "medium", "The value of 2 + 3 * 4 ** 2 is:", ["50", "400", "196", "56"], 0, "** first, then *, then +: 2 + 48."),
 M(2, "2.3", 24, "medium", "The expression (5 > 3) and (2 > 4) gives:", ["True", "False", "None", "Error"], 1, "Both must be True for and."),
 M(2, "2.4", 26, "easy", "The keyword used for 'else if' in Python is:", ["elseif", "elif", "else if", "ifelse"], 1, "elif"),
 M(2, "2.4", 28, "easy", "A loop that repeats while a condition is True is a:", ["for loop", "while loop", "if statement", "function"], 1, "while"),
 M(2, "2.4", 28, "medium", "The statement used to exit a loop immediately is:", ["continue", "break", "pass", "exit"], 1, "break"),
 M(2, "2.5", 29, "easy", "A function in Python is defined with the keyword:", ["function", "def", "fun", "define"], 1, "def name():"),
 M(2, "2.5", 29, "medium", "A value sent back from a function to the caller uses:", ["print", "return", "yield only", "send"], 1, "return statement."),
 M(2, "2.5", 30, "easy", "A module is included in a program with the keyword:", ["include", "import", "using", "require"], 1, "import math"),
 M(2, "2.6", 31, "easy", "The function used to add an item at the end of a list is:", ["insert()", "append()", "remove()", "pop()"], 1, "append adds at the end."),
 M(2, "2.6", 33, "medium", "If L = [10, 20, 30, 40], then L[-1] is:", ["10", "40", "30", "error"], 1, "Negative index from the end."),
 M(2, "2.6", 33, "medium", "If L = [10, 20, 30, 40, 50], then L[1:3] is:", ["[10, 20, 30]", "[20, 30]", "[20, 30, 40]", "[10, 20]"], 1, "Stop index excluded."),
 M(2, "2.6", 33, "easy", "A tuple differs from a list because a tuple is:", ["mutable", "immutable", "unordered", "always empty"], 1, "Cannot be changed."),
 M(2, "2.7", 34, "medium", "Dividing a program into separate, reusable modules or functions is called:", ["modular programming", "debugging", "compiling", "looping"], 0, "Easier to maintain."),
 # ---- Unit 3: Algorithms and Problem Solving (3.3.3 removed)
 M(3, "3.1", 42, "easy", "A problem with clear inputs, outputs and steps is:", ["ill-defined", "well-defined", "unsolvable", "intractable"], 1, "E.g. sorting numbers."),
 M(3, "3.2", 43, "easy", "Producing possible solutions and checking each one until a correct one is found is the:", ["greedy method", "generate-and-test method", "divide and conquer", "backtracking only"], 1, "Trial and check."),
 M(3, "3.3", 44, "medium", "The Halting Problem is an example of a(n):", ["solvable problem", "unsolvable problem", "tractable problem", "sorting problem"], 1, "Proved by Alan Turing."),
 M(3, "3.3", 44, "medium", "A problem that can be solved in polynomial time is:", ["intractable", "tractable", "unsolvable", "ill-defined"], 1, "Efficiently solvable."),
 M(3, "3.3", 45, "medium", "The Travelling Salesman Problem is an example of a(n):", ["tractable problem", "intractable problem", "searching problem only", "unsolvable problem"], 1, "Routes grow factorially."),
 M(3, "3.4", 47, "easy", "Big O notation describes an algorithm's:", ["output", "growth of running time with input size", "programming language", "memory address"], 1, "Worst-case growth."),
 M(3, "3.4", 47, "medium", "The time complexity of linear search is:", ["O(1)", "O(log n)", "O(n)", "O(n²)"], 2, "Checks each item."),
 M(3, "3.4", 48, "medium", "The amount of memory an algorithm needs as input grows is its:", ["time complexity", "space complexity", "accuracy", "speed"], 1, "Space complexity."),
 M(3, "3.5", 48, "easy", "Breaking a problem into smaller sub-problems, solving them and combining the results is:", ["greedy", "divide and conquer", "backtracking", "brute force"], 1, "E.g. merge sort."),
 M(3, "3.5", 49, "medium", "An algorithm that picks the best option at each step hoping to get the best overall result is:", ["greedy algorithm", "dynamic programming", "backtracking", "linear search"], 0, "Locally optimal choices."),
 M(3, "3.5", 49, "medium", "Storing the results of sub-problems to avoid solving them again is used in:", ["greedy algorithms", "dynamic programming", "bubble sort", "linear search"], 1, "Memoization."),
 M(3, "3.5", 50, "medium", "Trying a path and going back when it fails is called:", ["backtracking", "divide and conquer", "hashing", "greedy method"], 0, "E.g. maze, Sudoku."),
 M(3, "3.6", 50, "medium", "The worst-case time complexity of bubble sort is:", ["O(n)", "O(n log n)", "O(n²)", "O(log n)"], 2, "Nested passes."),
 M(3, "3.6", 51, "medium", "Binary search works only on:", ["unsorted lists", "sorted lists", "linked lists only", "graphs"], 1, "Halves the search space."),
 M(3, "3.6", 51, "medium", "The time complexity of binary search is:", ["O(n)", "O(log n)", "O(n²)", "O(1)"], 1, "Halving."),
 M(3, "3.6", 53, "medium", "The time complexity of Depth First Search (DFS) in a graph is:", ["O(n log n)", "O(V)", "O(V + E)", "O(n)"], 2, "Model paper MCQ."),
 M(3, "3.6", 52, "medium", "Breadth-First Search (BFS) uses a:", ["stack", "queue", "tree only", "heap"], 1, "Level by level."),
 # ---- Unit 4: Computational Structures (whole unit live)
 M(4, "4.1.1", 56, "easy", "The purpose of the 'in' keyword used with a Python list is to:", ["add an item", "remove an item", "check if an item exists", "return the length"], 2, "Book MCQ 2."),
 M(4, "4.1.1", 57, "medium", "L.insert(1, 'x') places 'x' at:", ["the end of the list", "index 1", "index 0", "replaces index 1 and deletes it"], 1, "Other items shift right."),
 M(4, "4.1.1", 57, "easy", "Lists in Python can grow or shrink because they have:", ["fixed size", "dynamic size", "no index", "only numbers"], 1, "Dynamic size property."),
 M(4, "4.1.2", 58, "easy", "A stack follows the principle:", ["FIFO", "LIFO", "random access", "priority"], 1, "Last in, first out."),
 M(4, "4.1.2", 58, "easy", "An operation that removes an item from the top of the stack is:", ["push", "pop", "peek", "add"], 1, "Model paper MCQ."),
 M(4, "4.1.2", 58, "medium", "Seeing the top item of a stack without removing it is called:", ["push", "pop", "peek", "enqueue"], 2, "Peek/top."),
 M(4, "4.1.3", 59, "easy", "A queue follows the principle:", ["LIFO", "FIFO", "LILO only", "random"], 1, "First in, first out."),
 M(4, "4.1.3", 60, "easy", "The operation used to add an item to a queue is:", ["dequeue", "peek", "enqueue", "pop"], 2, "Book MCQ 4."),
 M(4, "4.1.3", 60, "medium", "A line of customers at a bank counter is an example of a:", ["stack", "queue", "tree", "graph"], 1, "First come, first served."),
 M(4, "4.1.4", 60, "easy", "The topmost node of a tree is called the:", ["leaf", "root", "child", "edge"], 1, "Has no parent."),
 M(4, "4.1.4", 61, "easy", "A node with no children is a:", ["root", "leaf", "parent", "branch"], 1, "Leaf node."),
 M(4, "4.1.4", 61, "medium", "The height of a tree is the:", ["number of edges from root to the deepest node", "number of nodes in the tree", "number of children of the root", "number of leaves"], 0, "Book MCQ 5."),
 M(4, "4.1.4", 62, "medium", "A folder structure of a computer file system is best represented by a:", ["queue", "tree", "stack", "list"], 1, "Hierarchical data."),
 M(4, "4.1.5", 62, "easy", "A graph is made of:", ["roots and leaves", "vertices (nodes) and edges", "rows and columns", "keys and values"], 1, "G = (V, E)."),
 M(4, "4.1.5", 63, "medium", "A graph data structure is most suitable for:", ["a to-do list", "a line of customers", "connections in a social network", "undo operations"], 2, "Book MCQ 6."),
 M(4, "4.1.5", 63, "medium", "In a directed graph, edges:", ["have no direction", "have a direction from one vertex to another", "always form a tree", "have no vertices"], 1, "One-way roads."),
 M(4, "4.1.5", 64, "medium", "A graph whose edges carry values such as distance or cost is a:", ["weighted graph", "tree", "directed graph only", "queue"], 0, "E.g. road maps."),
 M(4, "4.1.2", 59, "medium", "The 'undo' feature in a text editor uses a:", ["queue", "stack", "graph", "tree"], 1, "Last action undone first."),
 # ---- Unit 5: Data Analytics (5.3, boxplots removed)
 M(5, "5.1", 67, "easy", "The middle value of data arranged in order is the:", ["mean", "median", "mode", "range"], 1, "Median."),
 M(5, "5.1", 67, "easy", "The value that occurs most often in data is the:", ["mean", "median", "mode", "variance"], 2, "Mode."),
 M(5, "5.1", 67, "medium", "The mean of 4, 8, 6, 10 and 12 is:", ["6", "8", "10", "40"], 1, "40/5."),
 M(5, "5.1", 68, "medium", "The square of the standard deviation is known as:", ["mean", "variance", "median", "range"], 1, "Model paper MCQ."),
 M(5, "5.1", 68, "medium", "A small standard deviation shows that data values are:", ["widely spread", "close to the mean", "all zero", "skewed"], 1, "Low dispersion."),
 M(5, "5.1", 70, "easy", "The probability of getting a head on tossing a fair coin is:", ["0", "0.5", "1", "2"], 1, "1 of 2 outcomes."),
 M(5, "5.1", 70, "medium", "The probability of an impossible event is:", ["0", "0.5", "1", "−1"], 0, "Range 0 to 1."),
 M(5, "5.2", 71, "easy", "Asking people a set of questions to collect data is called a:", ["survey", "experiment", "observation", "visualization"], 0, "Questionnaires, online forms."),
 M(5, "5.2", 72, "medium", "Collecting data by watching and recording behaviour without interfering is:", ["survey", "observation", "experiment", "cleaning"], 1, "Observation."),
 M(5, "5.2", 73, "medium", "Removing duplicate and incorrect entries from data is called:", ["data transformation", "data cleaning", "data visualization", "data modeling"], 1, "Improves quality."),
 M(5, "5.2", 74, "medium", "Filling a missing value with the mean of the column is a way of:", ["handling missing data", "visualizing data", "collecting data", "deleting data"], 0, "Imputation."),
 M(5, "5.4", 76, "easy", "A line graph is most useful for:", ["comparing categories", "showing trends over time", "displaying proportions", "frequency of single values"], 1, "Model paper MCQ."),
 M(5, "5.4", 76, "easy", "Comparing quantities of different categories is best done with a:", ["bar chart", "scatter plot", "line graph", "histogram"], 0, "Bars for categories."),
 M(5, "5.4", 77, "medium", "A histogram shows the:", ["relationship between two variables", "frequency distribution of continuous data", "trend over time", "parts of a whole"], 1, "Bins of ranges."),
 M(5, "5.4", 78, "medium", "A scatter plot is used to show the:", ["relationship between two numeric variables", "categories", "time only", "percentages"], 0, "Correlation."),
 M(5, "5.5", 79, "easy", "A common tool for making charts from data in a spreadsheet is:", ["Excel / Google Sheets", "Notepad", "Paint", "Python IDLE only"], 0, "Insert chart."),
]

SHORT = [
 # ---- Unit 1 (SQ 5, 6 removed)
 S(1, "1.1", 1, "easy", "What is software development?", "The process of planning, designing, coding, testing, deploying and maintaining software to meet users' needs."),
 S(1, "1.2", 2, "easy", "Differentiate between functional and non-functional requirements.", "Functional requirements state what the system must do (login, add to cart, print report). Non-functional requirements state how well it must work (speed, security, usability, reliability)."),
 S(1, "1.2", 3, "medium", "Why is the testing phase important in SDLC? Give two reasons.", "It finds and fixes bugs before users get the software, and confirms that the software meets the requirements and works reliably, saving cost of later fixes."),
 S(1, "1.3", 7, "medium", "Illustrate continuous integration in Agile methodology and its importance.", "Developers merge their code changes into a shared repository several times a day, where automated builds and tests run; errors are found early and the software is always in working condition."),
 S(1, "1.4", 9, "medium", "Write the main steps of risk assessment and management.", "Identify risks, analyze their likelihood and impact, develop mitigation strategies, and monitor and review risks during the project."),
 S(1, "1.6", 14, "medium", "Describe the Factory pattern with an example.", "A factory method creates objects for the program without the program naming the exact class, e.g. a shape factory returns a Circle or Square object depending on the input; adding new types is easy."),
 S(1, "1.3", 6, "medium", "Write two benefits and two limitations of the Waterfall model.", "Benefits: simple and easy to understand; clear phases easy to manage. Limitations: inflexible, going back is costly; not suitable for complex projects with changing requirements."),
 S(1, "1.3", 7, "medium", "Describe the role of sprints in Agile.", "Sprints are short fixed periods (one to four weeks) in which a small working part of the software is built, reviewed with the customer and improved in the next sprint."),
 S(1, "1.6", 13, "easy", "What is a design pattern? Name four common design patterns.", "A reusable, tested solution to a common software design problem. Singleton, Factory, Observer and Strategy."),
 S(1, "1.6", 14, "medium", "Explain the Singleton pattern with an example.", "It ensures that a class has only one object and gives a global way to access it, e.g. a single database connection or printer spooler in an application."),
 S(1, "1.7", 15, "easy", "Differentiate between debugging and testing.", "Testing checks the software to find errors or failures; debugging locates the cause of an error in the code and fixes it."),
 S(1, "1.7", 15, "medium", "Differentiate between unit testing and integration testing.", "Unit testing checks single functions or modules separately; integration testing checks that combined modules work together correctly."),
 S(1, "1.8", 17, "easy", "What is an IDE? Give two examples.", "An Integrated Development Environment provides editor, compiler/interpreter, debugger and other tools in one place, e.g. PyCharm, Visual Studio."),
 S(1, "1.8", 17, "easy", "What are source code repositories? Give two examples.", "Platforms that store and manage code and track its changes (version control) so many developers can work together, e.g. GitHub, Bitbucket."),
 S(1, "1.4", 8, "medium", "Name four key factors in estimating the cost of a software project.", "Development team (size, expertise, rates), technology stack, project duration, risk management (contingency) and quality assurance."),
 S(1, "1.8", 17, "easy", "Differentiate between online and offline computing platforms.", "Online platforms are cloud-based and used through the internet (Repl.it, Gitpod); offline platforms are installed on the local computer (a local IDE)."),
 # ---- Unit 2 (SQ 5, 8 removed)
 S(2, "2.2", 21, "easy", "Explain the purpose of comments in Python code.", "Comments (starting with #) explain the code to readers and help in maintenance; the interpreter ignores them."),
 S(2, "2.2", 22, "easy", "Differentiate between integer and float data types with examples.", "int stores whole numbers without decimal point, e.g. age = 17; float stores numbers with a decimal point, e.g. price = 99.5."),
 S(2, "2.3", 25, "medium", "Define operator precedence with an example.", "The order in which operators are evaluated. In 2 + 3 * 4, multiplication is done first, so the result is 14 not 20."),
 S(2, "2.4", 27, "medium", "How does the short-hand if-else differ from the regular if-else?", "Short-hand puts the whole decision on one line: result = 'Pass' if marks >= 33 else 'Fail'; the regular form uses separate indented if and else blocks."),
 S(2, "2.5", 29, "medium", "Explain how default parameters work in Python functions.", "A parameter given a value in the definition is used when the caller does not pass it: def greet(name='Student'): greet() prints for 'Student', greet('Ali') uses 'Ali'."),
 S(2, "2.7", 34, "medium", "Why is modular programming useful in Python?", "Code is divided into small modules/functions that can be reused, tested and maintained separately; teams can work on different modules."),
 S(2, "2.4", 26, "easy", "Write the syntax of a simple if-else statement in Python.", "if condition:  statements (indented)  else:  statements (indented). Example: if x > 0: print('Positive') else: print('Not positive')."),
 S(2, "2.2", 22, "medium", "Write any four rules for naming variables in Python.", "Must start with a letter or underscore; can contain letters, digits and underscore only; cannot be a keyword; names are case-sensitive (Total and total differ)."),
 S(2, "2.3", 24, "easy", "Name the logical operators of Python with an example.", "and, or, not. Example: (age > 18) and (city == 'Lahore')."),
 S(2, "2.4", 28, "medium", "Differentiate between break and continue statements.", "break ends the loop at once; continue skips the rest of the current iteration and moves to the next one."),
 S(2, "2.6", 33, "medium", "What is slicing? Give an example.", "Taking a part of a list or string using [start:stop]; stop is excluded. nums = [1, 2, 3, 4, 5]; nums[1:4] gives [2, 3, 4]."),
 S(2, "2.6", 33, "easy", "Differentiate between a list and a tuple.", "A list uses [ ] and is mutable (items can change); a tuple uses ( ) and is immutable."),
 S(2, "2.5", 30, "easy", "How is a module imported in Python? Give an example.", "Using import: import math; print(math.sqrt(16)) gives 4.0. Or from math import pi."),
 S(2, "2.2", 23, "medium", "How are integer and float inputs taken in Python?", "input() returns a string, so it is converted: age = int(input('Age: ')); price = float(input('Price: '))."),
 # ---- Unit 3 (all SQ live)
 S(3, "3.1", 42, "easy", "Differentiate between well-defined and ill-defined problems.", "Well-defined problems have clear goals, inputs and steps (sorting marks). Ill-defined problems have unclear goals or many possible answers (designing the best city transport)."),
 S(3, "3.2", 43, "medium", "Outline the main steps of the generate-and-test method.", "Generate a possible solution, test whether it meets the requirements, accept it if it does or else generate the next candidate, and repeat until a solution is found."),
 S(3, "3.3", 44, "medium", "Compare tractable and intractable problems.", "Tractable problems are solved in polynomial time and stay manageable for large inputs (sorting). Intractable problems need exponential time and become impractical for large inputs (Travelling Salesman)."),
 S(3, "3.5", 49, "easy", "Summarize the key idea behind greedy algorithms.", "At every step choose the option that looks best at that moment, hoping it leads to the best overall solution, e.g. giving change with the largest coins first."),
 S(3, "3.5", 49, "medium", "Discuss the advantages of dynamic programming.", "It stores results of overlapping sub-problems so they are not solved again, greatly reducing time (Fibonacci), and gives optimal solutions."),
 S(3, "3.6", 52, "medium", "Compare BFS with DFS.", "BFS explores level by level using a queue and finds the shortest path in unweighted graphs; DFS goes deep along one path using a stack/recursion and uses less memory."),
 S(3, "3.1", 42, "medium", "Why is breaking down a problem into smaller components important?", "Smaller parts are easier to understand, solve, test and reuse; teams can work on parts in parallel."),
 S(3, "3.4", 47, "easy", "Identify key factors used to evaluate the performance of an algorithm.", "Time complexity (speed), space complexity (memory), correctness and scalability."),
 S(3, "3.3", 44, "medium", "Differentiate between solvable and unsolvable problems.", "A solvable problem has an algorithm that gives an answer in finite time (GCD by Euclid's algorithm). An unsolvable problem has no algorithm for all inputs (Halting Problem)."),
 S(3, "3.4", 47, "easy", "What is Big O notation?", "A notation that shows how the running time (or memory) of an algorithm grows with input size n, e.g. O(n), O(n²), O(log n)."),
 S(3, "3.6", 51, "medium", "Differentiate between linear search and binary search.", "Linear search checks items one by one, works on any list, O(n). Binary search halves a sorted list each time, O(log n)."),
 S(3, "3.6", 50, "medium", "How does selection sort work?", "It finds the smallest element in the unsorted part and swaps it with the first unsorted position, repeating until the list is sorted; O(n²)."),
 S(3, "3.5", 50, "easy", "What is backtracking? Give an example.", "Building a solution step by step and undoing (going back) when a step leads to a dead end, e.g. solving a maze or Sudoku."),
 # ---- Unit 4
 S(4, "4.1.1", 57, "medium", "Explain how the insert() function works in Python lists with an example.", "insert(index, item) places the item at the given index and shifts others right: L = [1, 2, 4]; L.insert(2, 3) gives [1, 2, 3, 4]."),
 S(4, "4.1.1", 57, "medium", "What issues arise when two variables reference the same list? Give an example.", "Both names point to one list, so a change through one appears in the other: a = [1, 2]; b = a; b.append(3) makes a = [1, 2, 3]. Use b = a.copy() to avoid this."),
 S(4, "4.1.2", 58, "easy", "Define a stack and explain the LIFO principle.", "A stack is a linear structure where items are added and removed from one end (top). Last In, First Out: the item added last is removed first, like a pile of plates."),
 S(4, "4.1.3", 60, "easy", "Differentiate between enqueue and dequeue operations of a queue.", "Enqueue adds an item at the rear of the queue; dequeue removes the item from the front."),
 S(4, "4.1.2", 58, "easy", "Name two basic operations performed on a stack.", "Push (add an item on top) and pop (remove the top item); also peek to see the top."),
 S(4, "4.1.4", 61, "medium", "Discuss the role of root node and leaf node in a tree.", "The root is the topmost node from which all others descend and the tree is accessed; leaf nodes have no children and form the ends of branches."),
 S(4, "4.1.5", 63, "medium", "Differentiate between directed and undirected graphs.", "In a directed graph edges have direction (A → B, like one-way roads or Twitter follows); in an undirected graph edges go both ways (A — B, like Facebook friends)."),
 S(4, "4.1.1", 57, "easy", "Write two properties of Python lists.", "Ordered (items have index), mutable (can change), dynamic size, can hold mixed data types and duplicates."),
 S(4, "4.1.4", 62, "easy", "Write two applications of trees.", "File systems (folders), organization charts, family trees, decision trees and searching (binary search trees)."),
 S(4, "4.1.3", 60, "easy", "Write two real-life applications of queues.", "Printer job queue, ticket counter lines, call centre waiting calls, CPU task scheduling."),
 S(4, "4.1.5", 62, "easy", "Define vertex and edge in a graph.", "A vertex (node) is a point representing an object; an edge is a link connecting two vertices."),
 S(4, "4.1.4", 61, "medium", "Define height and depth in a tree.", "Height of a tree is the number of edges from the root to the deepest leaf; depth of a node is the number of edges from the root to that node."),
 S(4, "4.1.2", 59, "medium", "Write two applications of a stack.", "Undo in editors, back button of a browser, function calls in programs, checking balanced brackets."),
 # ---- Unit 5 (SQ 1, 2 removed)
 S(5, "5.4", 76, "easy", "Briefly describe two types of data visualization.", "Bar chart: compares values of categories (marks of subjects). Line graph: shows trends over time (temperature over a week)."),
 S(5, "5.4", 76, "medium", "How does visualizing data help in understanding descriptive statistics?", "Charts show the centre, spread and pattern of data at a glance, revealing trends, outliers and comparisons that are hard to see in tables."),
 S(5, "5.1", 70, "easy", "Define probability with an example.", "The chance of an event happening, from 0 to 1: P = favourable outcomes / total outcomes. Getting 6 on a die: 1/6."),
 S(5, "5.1", 67, "medium", "Find the median of 40, 50, 60, 70, 80 and 90.", "Six values (even), so median = (60 + 70)/2 = 65."),
 S(5, "5.1", 67, "easy", "Define mean, median and mode.", "Mean: sum of values divided by their number. Median: middle value of ordered data. Mode: most frequent value."),
 S(5, "5.1", 68, "medium", "What is variance? How is it related to standard deviation?", "Variance is the average of squared differences from the mean; standard deviation is its square root and shows spread in the same units as the data."),
 S(5, "5.2", 71, "easy", "Name three methods of data collection.", "Surveys (questionnaires), observations and experiments."),
 S(5, "5.2", 73, "medium", "What is data cleaning? Why is it needed?", "Correcting or removing wrong, duplicate, incomplete or badly formatted data so that analysis gives accurate results."),
 S(5, "5.2", 73, "medium", "What is data transformation? Give an example.", "Changing data into a suitable format or scale for analysis, e.g. converting dates to one format or marks to percentages."),
 S(5, "5.2", 74, "medium", "How can missing data be handled?", "Remove rows with missing values, or fill them with mean/median/mode, or estimate them from other data."),
 S(5, "5.1", 67, "medium", "Find the mean and mode of 5, 7, 7, 9, 12.", "Mean = 40/5 = 8; mode = 7 (occurs twice)."),
 S(5, "5.4", 78, "easy", "What is a scatter plot used for?", "To show the relationship (correlation) between two numerical variables, e.g. study hours and marks."),
 S(5, "5.5", 79, "easy", "How can Excel or Google Sheets be used for visualization?", "Enter data in columns, select it and insert a chart (bar, line, pie); then add titles and labels and interpret it."),
 S(5, "5.1", 70, "medium", "A bag has 3 red and 5 blue balls. Find the probability of drawing a red ball.", "P(red) = 3/8 = 0.375."),
]

LONG_A = [
 # ---- Unit 1 (LQ 2, 5 live)
 L(1, "1.3", 7, "medium", "You are managing a project to develop a simple mobile application. Describe how you would use Agile methodology.", "Make a product backlog of features with the client; plan short sprints (2 weeks) building a few features each (login, profile, notifications); daily stand-up meetings; continuous integration and test-driven development; demo working app to the client at end of each sprint and take feedback; adapt the plan for the next sprint; release improved versions frequently."),
 L(1, "1.2", 2, "medium", "Explain the stages of the Software Development Life Cycle.", "Requirement gathering (what users need, functional and non-functional), design (architecture, interface, database), coding/development, testing (find and fix bugs), deployment (install/release for users), maintenance (updates, fixes, improvements)."),
 L(1, "1.4", 8, "medium", "Explain project planning and management in software development.", "Comprehensive planning (scope, tasks, people), setting timelines, estimating costs (team, technology, duration, risks, QA), risk assessment (identify, analyze, mitigate, monitor), execution (development work with coordination), quality assurance (testing, code reviews, feedback)."),
 L(1, "1.8", 16, "medium", "Discuss the role of language editors, translators and debuggers in creating and maintaining software, with examples.", "Editors (Notepad++, VS Code) are used to write and edit code with syntax highlighting. Translators (compilers like GCC, interpreters like Python) convert code into machine code. Debuggers (pdb, built-in IDE debuggers) run code step by step, set breakpoints and inspect variables to find errors. Together they make development faster and more accurate."),
 L(1, "1.6", 13, "medium", "What are design patterns? Explain Singleton, Factory, Observer and Strategy patterns.", "Reusable solutions to common design problems. Singleton: only one object of a class (database connection). Factory: creates objects without naming exact class (shape factory). Observer: objects subscribe and are notified on change (news app notifications). Strategy: choose algorithm at run time (payment by card or cash)."),
]

LONG_B = [
 L(1, "1.7", 15, "medium", "Explain the types of software testing.", "Unit testing (individual functions), integration testing (modules working together), system testing (complete system against requirements), acceptance testing (by users before release). Testing finds errors early and ensures quality."),
 L(1, "1.3", 5, "medium", "Compare the Waterfall model and Agile methodology.", "Waterfall: linear phases one after another, requirements fixed at start, documentation heavy, changes costly, suitable for small clear projects. Agile: iterative sprints, flexible to changes, regular customer feedback, continuous integration, suitable for evolving projects but harder to predict and scale."),
 L(1, "1.8", 17, "medium", "Explain IDEs, online/offline computing platforms and source code repositories.", "IDE: one interface with editor, compiler, debugger, version control (PyCharm, Visual Studio). Online platforms: run code in the cloud through browser (Repl.it, Gitpod); offline: local installations. Repositories: store code and track versions, allow teamwork without conflicts (GitHub, Bitbucket)."),
 L(1, "1.2", 2, "medium", "Differentiate between functional and non-functional requirements with examples.", "Functional: what the system should do - user registration, search products, generate bills. Non-functional: quality attributes - response time under 2 seconds, security of passwords, easy interface, 99% availability, scalability."),
 L(1, "1.4", 9, "medium", "Evaluate the main steps of risk assessment and management and their importance.", "Identify risks (technical, operational, external), analyze likelihood and impact, develop mitigation (buffers, backups, extra testing), monitor and review continuously. It avoids delays, cost overruns and failure."),
]

LONG_A += [
 # ---- Unit 2 is Q5 (LQ 1(b, d), 2-6 live)
 L(2, "2.4", 28, "medium", "Write a Python program using a while loop that prints all odd numbers between 1 and 100. Also count and print the total number of odd numbers.", "n = 1; count = 0; while n <= 100: (if n % 2 != 0: print(n); count += 1); n += 1; then print('Total odd numbers:', count). Output: 1, 3, 5, ... 99 and Total odd numbers: 50."),
 L(2, "2.4", 27, "medium", "Write a Python program that takes a number as input and checks whether it is positive, negative or zero using if-elif-else.", "num = float(input('Enter a number: ')); if num > 0: print('Positive') elif num < 0: print('Negative') else: print('Zero')."),
 L(2, "2.2", 21, "medium", "Explain the concept of variables in Python with naming rules and examples.", "A variable is a name that stores a value in memory; created by assignment (marks = 85); type is decided automatically (dynamic typing): int, float, str, bool. Rules: start with letter or _, only letters/digits/_, no keywords, case-sensitive. Values can change: marks = 90."),
 L(2, "2.3", 23, "medium", "Explain arithmetic, comparison, assignment and logical operators in Python with examples.", "Arithmetic: + - * / // % ** (7 // 2 = 3, 2 ** 3 = 8). Comparison: == != > < >= <= give True/False. Assignment: = += -= *= (x += 5). Logical: and, or, not ((a > 0) and (b > 0))."),
 L(2, "2.5", 29, "medium", "Explain how functions are defined and called in Python. Describe parameters, return values and default parameters.", "def area(length, width=1): return length * width. Called as area(5, 3) → 15 or area(5) → 5 (default width). Parameters receive values; return sends result back; functions avoid repetition and organize code."),
 L(2, "2.6", 31, "medium", "Explain creating, accessing and modifying lists in Python with list methods.", "fruits = ['apple', 'mango']; fruits[0] → 'apple'; fruits[1] = 'banana' changes item; append('grape'), insert(1, 'kiwi'), remove('apple'), pop(), sort(), len(fruits); operations + (join) and * (repeat), in (membership)."),
]

LONG_B += [
 L(2, "2.3", 25, "medium", "Evaluate the Python expressions: (a) (30 + 3 * 2 ** 3) / (4 * 3 - 6) - 5  (b) 45 / (2 ** 2 + 3 * 4) + 8 * (7 - 3).", "(a) 2 ** 3 = 8; 3 * 8 = 24; 30 + 24 = 54; 4 * 3 - 6 = 6; 54 / 6 = 9.0; 9.0 − 5 = 4.0. (b) 2 ** 2 = 4; 3 * 4 = 12; 4 + 12 = 16; 45 / 16 = 2.8125; 8 * 4 = 32; total 34.8125."),
 L(2, "2.3", 25, "medium", "Translate into Python: (a) 5x(3 + 2y) / (6 − 2z) (b) 7 + 2x² and explain operator precedence.", "(a) 5 * x * (3 + 2 * y) / (6 - 2 * z) (b) 7 + 2 * x ** 2. Precedence: ( ) first, then **, then * / // %, then + -; same level left to right (except **)."),
 L(2, "2.4", 28, "medium", "Explain for and while loops with examples.", "for repeats over a sequence: for i in [1, 2, 3]: print(i); while repeats while a condition is True: i = 1; while i <= 5: print(i); i += 1. break stops loop, continue skips to next round."),
 L(2, "2.4", 26, "medium", "Explain decision making in Python using if, if-else, if-elif-else and short-hand if-else.", "if x > 0: print('positive'); if-else gives two choices; if-elif-else checks many conditions (grades A, B, C); short-hand: print('Pass') if marks >= 33 else print('Fail'). Indentation marks blocks."),
 L(2, "2.6", 33, "medium", "Explain indexing and slicing with positive and negative indices.", "Index starts at 0: s = [10, 20, 30, 40, 50]; s[0] = 10, s[-1] = 50 (from end). Slicing [start:stop:step]: s[1:4] = [20, 30, 40]; s[:2] = [10, 20]; s[-3:] = [30, 40, 50]; s[::2] = [10, 30, 50]."),
 L(2, "2.7", 34, "medium", "What is modular programming? Explain how modules and packages are used in Python.", "Dividing a program into independent modules (files of functions); import math, from random import randint; packages are folders of modules with __init__.py; benefits: reuse, easy testing, teamwork, maintenance."),
 # ---- Unit 3 is Q6 (LQ 2-5 live)
 L(3, "3.4", 47, "medium", "Discuss the difference between time complexity and space complexity. How do they impact the choice of an algorithm?", "Time complexity: how running time grows with input (O(n), O(n²)). Space complexity: how much memory grows. Choice depends on the limit: large data needs low time complexity (binary search O(log n) over linear O(n)); memory-limited devices need low space; often a trade-off (dynamic programming uses more memory for speed)."),
 L(3, "3.6", 51, "medium", "Discuss the characteristics of search problems and compare linear search and binary search.", "Search: find a target in a collection; input data and key, output position or not found. Linear: checks each element in turn, works on unsorted data, O(n). Binary: sorted data, compare with middle and discard half, O(log n) - much faster for large lists (1,000,000 items: about 20 steps)."),
 L(3, "3.6", 50, "medium", "Explain the process and time complexity of bubble sort. Compare it with selection sort.", "Bubble sort compares adjacent pairs and swaps if out of order; largest bubbles to the end each pass; n−1 passes; O(n²) (best O(n) if already sorted with a flag). Selection sort finds the minimum and swaps it into place; also O(n²) but fewer swaps (n−1)."),
 L(3, "3.5", 48, "medium", "Explain the algorithm design techniques: divide and conquer, greedy, dynamic programming and backtracking.", "Divide and conquer: split, solve, combine (merge sort, binary search). Greedy: best local choice (coin change). Dynamic programming: store sub-problem results (Fibonacci). Backtracking: try and undo on failure (maze, N-Queens)."),
]

LONG_A += [
 L(3, "3.3", 44, "medium", "Discuss the nature of optimization problems and give real-world examples.", "Optimization problems find the best solution (minimum or maximum) among many possible ones under constraints. Examples: shortest route in Google Maps, timetable scheduling, minimum cost delivery routes (TSP), maximum profit from limited resources, best packing of a bag (knapsack)."),
 L(3, "3.6", 52, "medium", "Explain Breadth-First Search and Depth-First Search graph algorithms.", "BFS: start at a vertex, visit all neighbours first, then their neighbours, using a queue; finds shortest path in unweighted graphs; O(V + E). DFS: go as deep as possible along a path then backtrack, using a stack/recursion; used in maze solving and cycle detection; O(V + E)."),
 L(3, "3.1", 41, "medium", "Explain computational problems and how they are classified. Differentiate well-defined and ill-defined problems.", "A computational problem can be solved by a step-by-step algorithm. Types: search, sorting, optimization and decision problems. Well-defined: clear inputs, outputs, goal (find largest number). Ill-defined: unclear goal or many answers (make the best website); must be refined first."),
 L(3, "3.3", 44, "medium", "Explain solvable vs unsolvable and tractable vs intractable problems with examples.", "Solvable: algorithm gives answer in finite time (GCD). Unsolvable: no general algorithm (Halting Problem, Turing). Tractable: polynomial time, practical (sorting O(n log n)). Intractable: exponential time, impractical for large input (Travelling Salesman)."),
 L(3, "3.2", 43, "medium", "Explain the generate-and-test method with an example.", "Generate candidate solutions systematically, test each against the goal, stop when one passes. Example: finding a 3-digit lock code by trying 000 to 999; or finding two numbers that sum to 10. Simple but slow for large search spaces."),
 # ---- Unit 4 is Q7
 L(4, "4.1.1", 56, "medium", "Discuss the dynamic size property of lists in Python. How does it make lists flexible?", "Python lists can grow or shrink at run time; no size is fixed in advance. append(), insert(), extend() add; remove(), pop(), del delete. Memory is managed automatically. So lists can store unknown amounts of data, e.g. adding students as they enrol."),
 L(4, "4.1.2", 58, "medium", "Explain the operations on a stack with a real-life example and Python code.", "Stack = LIFO. Push: add on top; pop: remove top; peek: view top; isEmpty. Example: pile of plates, undo. Code: stack = []; stack.append(10); stack.append(20); stack.pop() → 20; stack[-1] → 10."),
 L(4, "4.1.3", 59, "medium", "Write a simple program to implement a queue (insertion and deletion).", "queue = []; queue.append('A'); queue.append('B'); queue.append('C')  # enqueue at rear; first = queue.pop(0)  # dequeue from front → 'A'; print(queue) → ['B', 'C']. FIFO order."),
 L(4, "4.1.4", 60, "medium", "Define a tree and explain its properties.", "Non-linear hierarchical structure of nodes connected by edges. Properties: one root; each node except root has exactly one parent; leaves have no children; no cycles; n nodes have n − 1 edges; height = edges from root to deepest leaf; subtrees."),
 L(4, "4.1.5", 62, "medium", "What is a graph? Explain the differences between directed and undirected graphs.", "A graph G = (V, E) is a set of vertices connected by edges. Directed: edges have direction (A → B), e.g. web links, Twitter follows. Undirected: edges both ways, e.g. Facebook friends, road between cities. Also weighted/unweighted, cyclic/acyclic."),
]

LONG_B += [
 L(4, "4.1.2", 59, "medium", "Compare stack and queue with operations and applications.", "Stack: LIFO, push/pop at top, used in undo, browser back, function calls. Queue: FIFO, enqueue at rear and dequeue at front, used in printer jobs, ticket lines, CPU scheduling."),
 L(4, "4.1.1", 57, "medium", "Explain list operations in Python with examples.", "Creation L = [3, 1, 2]; access L[0]; change L[1] = 5; append, insert, remove, pop; len(L); sort(); L + [4]; L * 2; 'x' in L; slicing L[0:2]."),
 L(4, "4.1.4", 62, "medium", "Explain the applications of trees.", "File systems (folders and sub-folders), organization charts, family trees, HTML DOM, decision trees in AI, binary search trees for fast searching, routing in networks."),
 L(4, "4.1.5", 63, "medium", "Explain the characteristics, properties and types of graphs.", "Characteristics: vertices and edges, can model networks. Properties: degree of vertex, path, cycle, connectivity. Types: directed, undirected, weighted, unweighted, cyclic, acyclic. Applications: maps, social networks, internet."),
 L(4, "4.1.3", 60, "medium", "Explain queue operations with real-life examples.", "Enqueue (add at rear), dequeue (remove from front), peek/front, isEmpty. Examples: students at canteen counter, print queue, call-centre waiting calls - first come first served."),
 # ---- Unit 5 is Q8 (LQ 3, 4, 5 live)
 L(5, "5.4", 76, "medium", "Discuss the types of data visualizations and their uses.", "Bar chart: compare categories (sales of products). Line graph: trends over time (monthly temperature). Histogram: distribution of continuous data (marks ranges). Scatter plot: relationship between two variables (study hours vs marks). Pie chart: parts of a whole."),
 L(5, "5.2", 71, "medium", "Explain the data collection methods.", "Surveys: questionnaires/online forms to many people (student opinions). Observations: watching and recording behaviour (traffic count). Experiments: changing one factor and measuring effect under control (fertilizer on plant growth). Choice depends on purpose, cost and accuracy."),
 L(5, "5.1", 67, "medium", "Discuss measures of central tendency with examples.", "Mean = sum/number (marks 40, 50, 60 → 50). Median = middle of ordered data (even count: average of two middle values). Mode = most frequent (shoe sizes). Mean is affected by extreme values; median is better for skewed data such as incomes."),
 L(5, "5.1", 68, "medium", "Explain measures of dispersion. Find the variance and standard deviation of 2, 4, 4, 4, 5, 5, 7, 9.", "Dispersion shows spread: range, variance, standard deviation. Mean = 40/8 = 5. Squared deviations: 9, 1, 1, 1, 0, 0, 4, 16 = 32. Variance = 32/8 = 4. SD = √4 = 2."),
 L(5, "5.2", 72, "medium", "Explain data preparation: data cleaning, transformation and handling missing data.", "Cleaning: remove duplicates, correct errors and inconsistent formats. Transformation: normalize/scale, change formats, encode categories, create new columns. Missing data: delete records, or fill with mean/median/mode, or estimate. Good preparation gives reliable analysis."),
]

LONG_A += [
 L(5, "5.1", 70, "medium", "Explain probability with examples. A die is thrown once; find the probability of getting an even number and a number greater than 4.", "Probability = favourable outcomes / total outcomes, between 0 (impossible) and 1 (certain); used in weather forecasts, games, risk. Die: even {2, 4, 6} → 3/6 = 0.5; greater than 4 {5, 6} → 2/6 = 1/3."),
 L(5, "5.5", 79, "medium", "Explain how to create and interpret visualizations using Excel or Google Sheets.", "Enter data in rows/columns; select range; Insert → Chart; choose bar/line/pie/scatter; add title, axis labels, legend; format colours. Interpret: look for highest/lowest values, trends, patterns and outliers and draw conclusions."),
 L(5, "5.4", 77, "medium", "Differentiate between bar chart and histogram, and between line graph and scatter plot.", "Bar chart: separate bars for categories with gaps; histogram: joined bars for ranges of continuous data. Line graph: points joined to show change over time; scatter plot: separate points showing relation of two variables."),
 L(5, "5.1", 67, "medium", "Find the mean, median and mode of 12, 15, 11, 15, 20, 17, 15, 9.", "Sum = 114, mean = 114/8 = 14.25. Ordered: 9, 11, 12, 15, 15, 15, 17, 20; median = (15 + 15)/2 = 15; mode = 15."),
 L(5, "5.2", 71, "medium", "Compare surveys, observations and experiments as data collection methods.", "Surveys: fast, many people, cheap online; may get biased answers. Observations: real behaviour, no questions; time-consuming, observer bias. Experiments: show cause and effect under control; costly and need careful design."),
]
