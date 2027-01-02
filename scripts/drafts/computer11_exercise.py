# -*- coding: utf-8 -*-
"""Class 11 Computer Science & Entrepreneurship (Punjab) - the book's END-OF-UNIT EXERCISE, units 1-4.
See computer11_exercise_helpers.py. Exercise pages (printed): unit 1 p. 18-19, unit 2 p. 39-40, unit 3 p. 54-55, unit 4 p. 65-66.
Left out: Long 2.1(a) (the expression is printed wrongly, "... /(9 7, 4)"); Long 2.2-2.3 (the book numbers the stem "Translate
the following mathematical expressions to Python syntax" as Q2 and its parts as Q3, and the exponents and fraction lines of
both expressions cannot be read in the print; the bank already has a translation question of this kind); MCQ 3.5 (asks for a
"search algorithm" but lists four sorting algorithms, and Merge Sort and Quick Sort are both efficient for large data; the
key says Quick Sort).
Book key errors: MCQ 2.6 key d (range() creates a sequence of numbers, b)."""
exec(open("scripts/drafts/computer11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Unit 1: Introduction to Software Development (exercise p. 18-19)
 M(1, 1, 18, "1.2", "Primary purpose of the Software Development Life Cycle (SDLC) is to:",
   ["design websites", "deliver high-quality software within time and cost estimates", "manage database systems", "create hardware components"], 1,
   "The SDLC is a step-by-step plan for building good software on time and within budget."),
 M(1, 2, 18, "1.2", "A type of requirement specifying system performance:",
   ["Functional Requirements", "Non-Functional Requirements", "Technical Requirements", "Operational Requirements"], 1,
   "Non-functional requirements describe how well the system works, such as speed and performance."),
 M(1, 3, 18, "1.2", "Role of a framework in the context of SDLC is to:",
   ["write code from scratch", "provide a structured foundation with predefined components and architectures", "manage hardware", "perform manual testing"], 1,
   "A framework gives ready-made components and a structure, so developers do not start from zero."),
 M(1, 4, 18, "1.3", "Software development model involving short cycles or sprints:",
   ["Waterfall Model", "Agile Methodology", "Lean Software Development", "Scrum"], 1,
   "Agile builds software in short cycles called sprints (Scrum is one way of doing Agile)."),
 X("MCQ", 1, 5, "1.4", "A crucial aspect of comprehensive project planning is:"),
 M(1, 6, 18, "1.4", "Factor that does not influence cost estimation of a software project:",
   ["Scope of the project", "Technology stack", "Number of meetings held", "Operational costs"], 2,
   "Scope, technology and running costs change the cost; the number of meetings does not."),
 M(1, 7, 18, "1.5", "The purpose of Use Case Diagrams is to:",
   ["document the system's architecture", "identify and document the system's functional requirements", "illustrate the database schema", "define the system's user interface design"], 1,
   "A use case diagram shows what users (actors) can do with the system, i.e. its functional requirements."),
 X("Short", 1, 1, "1.2", "Differentiate between functional and non-functional requirements."),
 X("Short", 1, 2, "1.2", "Why is the testing phase important in SDLC? Give two reasons."),
 X("Short", 1, 3, "1.3", "Illustrate continuous integration in Agile methodology and its importance."),
 X("Short", 1, 4, "1.4", "Write the main steps of risk assessment and management."),
 S(1, 5, 19, "1.5", "Explain the purpose of a Use Case Diagram in software development.",
   "A use case diagram shows the actors (users or other systems) and the use cases (tasks) they perform with the system. It "
   "captures the functional requirements in a simple picture, so clients and developers agree on what the system must do."),
 S(1, 6, 19, "1.5", "Compare and contrast a Sequence Diagram with an Activity Diagram, highlighting the key differences.",
   "Both are UML behaviour diagrams. A sequence diagram shows how objects interact by sending messages to each other in time "
   "order (lifelines and arrows). An activity diagram shows the flow of steps, decisions and parallel actions in a process, "
   "like a flowchart, without focusing on which object sends which message.", "medium"),
 X("Short", 1, 7, "1.6", "Describe the Factory pattern with an example."),
 L(1, 1, 19, "1.5", "Design a flowchart for a user registration process in a software application. Outline its key steps.",
   "Flowchart (in words): Start → Display registration form → Input name, email, password → Decision: all fields filled and valid? "
   "(No → show error message → back to form) → Decision: email already registered? (Yes → show 'account exists' → back to form) → "
   "Save user data in the database → Send confirmation email → Display 'Registration successful' → Stop.\n"
   "Key steps: (1) show the form, (2) take input, (3) validate the data, (4) check for duplicate accounts, (5) store the record, "
   "(6) confirm to the user. Symbols: oval for Start/Stop, parallelogram for input/output, rectangle for processes, diamond for decisions."),
 X("Long", 1, 2, "1.3", "You are managing a project to develop a simple mobile application. Describe how you would use Agile methodology."),
 L(1, 3, 19, "1.5", "Consider an online banking system. Create a Use Case Diagram to show the interactions between customers, bank staff, and the system.",
   "Actors: Customer, Bank Staff (and the Bank System boundary).\n"
   "Use cases of Customer: Log in, View balance, Transfer funds, Pay bills, View statement, Change password.\n"
   "Use cases of Bank Staff: Log in, Open/close account, Approve loans, Manage customer records, Generate reports.\n"
   "Diagram (in words): a rectangle labelled 'Online Banking System' contains ovals for each use case; the Customer stick figure is on the "
   "left and the Bank Staff stick figure on the right, each joined by lines to its use cases. 'Transfer funds' and 'Pay bills' "
   "<<include>> 'Verify OTP'; both actors share 'Log in'."),
 L(1, 4, 19, "1.5", "You are developing a food delivery application. Create a Sequence Diagram to show the process of placing an order, from the customer selecting items to the delivery of the order.",
   "Lifelines (left to right): Customer, App, Restaurant, Payment Gateway, Delivery Rider.\n"
   "Messages in order: 1. Customer → App: select items and place order. 2. App → Payment Gateway: process payment. 3. Payment Gateway → App: "
   "payment confirmed. 4. App → Restaurant: send order. 5. Restaurant → App: order accepted / food ready. 6. App → Delivery Rider: assign "
   "delivery. 7. Rider → Restaurant: pick up food. 8. Rider → Customer: deliver order. 9. App → Customer: order delivered notification.\n"
   "Each arrow is drawn top to bottom in time order; return messages are dashed arrows."),
 X("Long", 1, 5, "1.8", "Discuss the role of language editors, translators and debuggers in creating and maintaining software, with examples."),

 # ---- Unit 2: Python Programming (exercise p. 39-40)
 M(2, 1, 39, "2.1", "An action needed during Python installation to run from the command line easily:",
   ["Uncheck \"Add Python to PATH\"", "Choose a different IDE", "Check \"Add Python to PATH\"", "Install only the IDE"], 2,
   "Adding Python to PATH lets you type 'python' in any command window."),
 M(2, 2, 39, "2.2", "A valid variable name in Python is:",
   ["variable1", "1variable", "variable-name", "variable name"], 0,
   "A name may not start with a digit or contain hyphens or spaces."),
 M(2, 3, 39, "2.2", "Output of the following piece of code is:\nage = 25\nprint(\" Age : \", age)",
   ["Age: 25", "25", "Age", "age"], 0,
   "print() shows the text followed by the value of age: ' Age :  25'."),
 M(2, 4, 39, "2.3", "The operator used for exponentiation in Python is:",
   ["*", "**", "//", "/"], 1, "2 ** 3 gives 8."),
 M(2, 5, 39, "2.4", "A loop used to iterate over a collection such as lists is:",
   ["while", "for", "do-while", "repeat"], 1, "for item in my_list: visits each item."),
 M(2, 6, 39, "2.4", "A range( ) function used to generate a sequence of numbers:",
   ["Generates a list of numbers", "Creates a sequence of numbers", "Calculates the sum of numbers", "Prints a range of numbers"], 1,
   "range() creates a sequence of numbers (the book's key says d, which is wrong)."),
 M(2, 7, 39, "2.5", "A keyword used to define a function in Python:",
   ["define", "function", "def", "func"], 2, "def name(): defines a function."),
 M(2, 8, 39, "2.4", "The Output of the following code is:\ntemperature, humidity, wind_speed = 25, 60, 15\n"
   "print(\"Hot and humid\" if temperature > 30 and humidity > 50 else \"Warm and breezy\" if temperature == 25 and wind_speed > 10 "
   "else \"Cool and dry\" if temperature < 20 and humidity < 30 else \"Moderate\")",
   ["Hot", "Warm", "Cool", "Nothing"], 1,
   "temperature is not above 30, but it equals 25 and wind_speed 15 > 10, so 'Warm and breezy' is printed.", "medium"),
 M(2, 9, 39, "2.6", "The operation used to combine two lists in Python:",
   ["combine()", "concat()", "+", "merge()"], 2, "[1, 2] + [3] gives [1, 2, 3]."),
 X("Short", 2, 1, "2.2", "Explain the purpose of comments in Python code."),
 X("Short", 2, 2, "2.2", "Differentiate between integer and float data types with examples."),
 X("Short", 2, 3, "2.3", "Define operator precedence with an example."),
 X("Short", 2, 4, "2.4", "How does the short-hand if-else differ from the regular if-else?"),
 S(2, 5, 40, "2.4", "Explain the use of the range() function in a for loop.",
   "range() produces a sequence of numbers that the for loop goes through one by one. range(stop), range(start, stop) and "
   "range(start, stop, step) are used, e.g. for i in range(1, 6): print(i) prints 1 to 5 (the stop value is not included)."),
 X("Short", 2, 6, "2.5", "Explain how default parameters work in Python functions."),
 X("Short", 2, 7, "2.7", "Why is modular programming useful in Python?"),
 S(2, 8, 40, "2.8", "Explain the difference between a class and an object in Python.",
   "A class is a blueprint that defines attributes and methods, e.g. class Car:. An object is a real instance created from the "
   "class, e.g. my_car = Car(); many objects can be made from one class, each with its own data."),
 L(2, 1, 40, "2.3", "Evaluate the following Python expressions.\n(b) (25 + 3 * 4 ** 2 - 6) / (2 ** 3 + 1) - 7\n(d) 45 / (2 ** 2 + 3 * 4) + 8 * (7 - 3)",
   "(b) ** first: 4 ** 2 = 16 and 2 ** 3 = 8. Then 3 * 16 = 48, so (25 + 48 - 6) / (8 + 1) - 7 = 67 / 9 - 7 = 7.444... - 7 = 0.444... "
   "(Python prints 0.44444444444444464).\n"
   "(d) Brackets: 2 ** 2 + 3 * 4 = 4 + 12 = 16 and 7 - 3 = 4. Then 45 / 16 = 2.8125 and 8 * 4 = 32, so 2.8125 + 32 = 34.8125.\n"
   "Order used: brackets, **, then * / // %, then + -, left to right; / always gives a float.", sub="(b, d)"),
 L(2, 1, 40, "2.3", "Evaluate the following Python expression: (12 + 6 * (5 - 2)) ** 2 / ((4 ** 2 - 7) + 10)",
   "Inner brackets: 5 - 2 = 3, 6 * 3 = 18, 12 + 18 = 30; 4 ** 2 = 16, 16 - 7 = 9, 9 + 10 = 19.\n"
   "Then 30 ** 2 = 900 and 900 / 19 = 47.36842105263158.\n"
   "Brackets first, then exponent, then division.", sub="(c)"),
 X("Long", 2, 4, "2.2", "Explain the concept of variables in Python with naming rules and examples."),
 X("Long", 2, 5, "2.4", "Write a Python program that takes a number as input and checks whether it is positive, negative or zero using if-elif-else."),
 X("Long", 2, 6, "2.4", "Write a Python program using a while loop that prints all odd numbers between 1 and 100. Also count and print the total number of odd numbers."),

 # ---- Unit 3: Algorithms and Problem Solving (exercise p. 54-55)
 M(3, 1, 54, "3.1", "The characteristic of a well-defined problem is:",
   ["Ambiguous goals and unclear requirements", "Vague processes and inputs", "Clear goals, inputs, processes, and outputs", "Undefined solutions"], 2,
   "A well-defined problem states exactly what goes in, what must be done and what comes out."),
 M(3, 2, 54, "3.3R", "Complexity class representing problems solvable efficiently by a deterministic algorithm:",
   ["NP", "NP-hard", "NP-complete", "P"], 3, "P = problems solvable in polynomial time by a deterministic algorithm."),
 M(3, 3, 54, "3.3", "The statement that applies to unsolvable problems:",
   ["They can be solved in polynomial time", "They cannot be solved by any algorithm", "They are always in NP class", "They require exponential time to solve"], 1,
   "An unsolvable problem (e.g. the Halting Problem) has no algorithm that always gives the answer."),
 M(3, 4, 54, "3.3R", "The meaning of NP in computational complexity is:",
   ["Non-deterministic Polynomial time", "Negative Polynomial time", "Non-trivial Polynomial time", "Numerical Polynomial time"], 0,
   "NP problems have answers that can be checked in polynomial time."),
 M(3, 6, 54, "3.5", "A scenario where Dynamic Programming proves most useful:",
   ["Problems without overlapping subproblems", "Problems solved by making local choices", "Problems with overlapping subproblems and optimal substructure", "Problems divided into independent subproblems"], 2,
   "DP stores answers of repeated subproblems and builds the best answer from them."),
 M(3, 7, 54, "3.6", "An algorithm that sorts data by stepping through the list and swapping adjacent elements if needed is:",
   ["Selection Sort", "Quick Sort", "Bubble Sort", "Merge Sort"], 2, "Bubble sort compares and swaps neighbouring elements."),
 X("MCQ", 3, 8, "3.6", "The time complexity of Depth First Search (DFS) in a graph is:"),
 M(3, 9, 55, "3.4", "Best description of time complexity:",
   ["Amount of memory an algorithm needs", "Time taken as a function of input size", "Efficiency as input size grows", "Upper bound of space requirements"], 1,
   "Time complexity tells how the running time grows with the input size n."),
 M(3, 10, 55, "3.6", "An algorithm with a time complexity of O(n log n):",
   ["Bubble Sort", "Binary Search", "Merge Sort", "Insertion Sort"], 2,
   "Merge sort is O(n log n); bubble and insertion sort are O(n²), binary search O(log n)."),
 X("Short", 3, 1, "3.1", "Differentiate between well-defined and ill-defined problems."),
 X("Short", 3, 2, "3.2", "Outline the main steps of the generate-and-test method."),
 X("Short", 3, 3, "3.3", "Compare tractable and intractable problems."),
 X("Short", 3, 4, "3.5", "Summarize the key idea behind greedy algorithms."),
 X("Short", 3, 5, "3.5", "Discuss the advantages of dynamic programming."),
 X("Short", 3, 6, "3.6", "Compare BFS with DFS."),
 X("Short", 3, 7, "3.1", "Why is breaking down a problem into smaller components important?"),
 X("Short", 3, 8, "3.4", "Identify key factors used to evaluate the performance of an algorithm."),
 L(3, 1, 55, "3.3", "Provide a detailed explanation of why the Halting Problem is considered unsolvable and its implications in computer science.",
   "The Halting Problem asks: given any program P and input I, can an algorithm H always decide whether P stops (halts) or runs forever?\n"
   "Alan Turing (1936) proved no such H can exist. Proof idea: suppose H exists. Build a program D that takes a program X, asks H whether X "
   "halts on itself, and then does the opposite (loops forever if H says 'halts', stops if H says 'loops'). Now run D on itself: if D halts, it "
   "must loop; if it loops, it must halt - a contradiction. So H cannot exist.\n"
   "Implications: (1) some problems can never be solved by any computer, however fast; (2) no tool can perfectly detect every infinite loop or "
   "bug in all programs; (3) it marks the limits of computation and led to the study of undecidable problems (e.g. perfect virus detection, "
   "full program verification are impossible in general), so software tools use approximations and testing instead."),
 X("Long", 3, 2, "3.6", "Discuss the characteristics of search problems and compare linear search and binary search."),
 X("Long", 3, 3, "3.3", "Discuss the nature of optimization problems and give real-world examples."),
 X("Long", 3, 4, "3.6", "Explain the process and time complexity of bubble sort. Compare it with selection sort."),
 X("Long", 3, 5, "3.4", "Discuss the difference between time complexity and space complexity. How do they impact the choice of an algorithm?"),

 # ---- Unit 4: Computational Structures (exercise p. 65-66)
 M(4, 1, 65, "4.1.1", "The function used to add an item at the end of a list in Python:",
   ["insert( )", "append( )", "remove( )", "pop( )"], 1, "list.append(x) adds x at the end."),
 X("MCQ", 4, 2, "4.1.1", "The purpose of the 'in' keyword used with a Python list is to:"),
 X("MCQ", 4, 3, "4.1.2", "An operation that removes an item from the top of the stack is:"),
 M(4, 4, 65, "4.1.3", "The operation used to add an item to a queue:",
   ["Dequeue", "Peek", "Enqueue", "Remove"], 2, "Enqueue adds at the rear; dequeue removes from the front."),
 M(4, 5, 65, "4.1.4", "True statement about the height of a tree:",
   ["Number of edges from the root to the deepest node", "Number of nodes from the root to the deepest node", "Number of children of the root node", "Always equal to the number of nodes in the tree"], 0,
   "Height counts the edges on the longest path from the root down to a leaf."),
 M(4, 6, 65, "4.1.5", "A scenario where a graph data structure is most suitable:",
   ["Managing a to-do list", "Modeling a line of customers in a store", "Representing connections in a social network", "All of the above"], 2,
   "People are vertices and friendships are edges; a to-do list is a list and a line is a queue."),
 X("Short", 4, 1, "4.1.1", "Explain how the insert() function works in Python lists with an example."),
 X("Short", 4, 2, "4.1.1", "What issues arise when two variables reference the same list? Give an example."),
 X("Short", 4, 3, "4.1.2", "Define a stack and explain the LIFO principle."),
 X("Short", 4, 4, "4.1.3", "Differentiate between enqueue and dequeue operations of a queue."),
 X("Short", 4, 5, "4.1.2", "Name two basic operations performed on a stack."),
 S(4, 6, 66, "4.1.3", "What is difference between enqueue ( ) and dequeue ( ).",
   "enqueue() adds a new element at the rear (end) of a queue, e.g. q.append(5). dequeue() removes and returns the element at the "
   "front, e.g. q.pop(0) or q.popleft(). Together they keep the FIFO order."),
 X("Long", 4, 1, "4.1.1", "Discuss the dynamic size property of lists in Python. How does it make lists flexible?"),
 X("Long", 4, 2, "4.1.2", "Explain the operations on a stack with a real-life example and Python code."),
 X("Long", 4, 3, "4.1.3", "Write a simple program to implement a queue (insertion and deletion)."),
 X("Long", 4, 4, "4.1.4", "Define a tree and explain its properties."),
 X("Long", 4, 5, "4.1.5", "What is a graph? Explain the differences between directed and undirected graphs."),
]

globals().update(split(ITEMS))
