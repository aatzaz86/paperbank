# Class 10 Computer Science & Entrepreneurship (Punjab, PECTAA 2026-27 English medium; 2027 exam) - draft questions, units 1, 3, 4.
# Written from the textbook (image-only PDF read by OCR). Page = printed page number (= PDF page).
# ALP 2026-27 removals avoided: unit 1 process scheduling / FCFS (pp 7-9) and its exercise items (MCQ 6, short Q6, long Q5);
# unit 2 (System Recovery and Advanced Maintenance) completely. Units 3 and 4: nothing removed.
# Long questions: two parts of 4 marks each from the same unit (the board asks one 8-mark question per unit).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)

MCQ = [
 # ---- Unit 1: Operating Systems: Structure and Services (exercise MCQs first)
 M(1, "1.1", 16, "easy", "Which is NOT an example of an operating system?", ["Linux", "Windows", "Photoshop", "macOS"], 2, "Photoshop is application software."),
 M(1, "1.1", 16, "easy", "In multi-user environments, the OS ensures:", ["Equal access and data privacy", "All users share the same files", "Hardware is never used", "Internet speed is increased"], 0, "Separate accounts, privacy and fair sharing."),
 M(1, "1.1", 16, "easy", "In Windows, user accounts can be created via:", ["Task Manager", "Control Panel or Settings", "Disk Management", "BIOS settings"], 1, "Settings or Control Panel > User Accounts."),
 M(1, "1.2", 16, "easy", "The core part of the OS that interacts directly with hardware is the:", ["Shell", "Kernel", "Device Driver", "System Library"], 1, "Kernel."),
 M(1, "1.2", 16, "easy", "A graphical shell allows the user to:", ["Type commands only", "Click icons and use menus", "Interact only via code", "Access only the BIOS"], 1, "Like the Windows desktop."),
 M(1, "1.5", 16, "medium", "Threads in the same process:", ["Have separate memory spaces", "Share the same memory and resources", "Run on different OS", "Cannot run simultaneously"], 1, "Threads share the process's memory."),
 M(1, "1.6", 17, "medium", "Which system call is used to create a new process?", ["open", "read", "write", "fork"], 3, "fork duplicates a process."),
 M(1, "1.1", 2, "easy", "The OS works like a ______ for the computer, deciding which task runs first.", ["traffic controller", "librarian", "translator only", "guard"], 0, "Central system controller."),
 M(1, "1.1", 2, "easy", "When you press the letter A, the OS converts it into the binary code:", ["01000001", "10000001", "01100001", "11111111"], 0, "A = 01000001."),
 M(1, "1.1", 3, "easy", "Which is NOT an account type when adding a new user in Windows?", ["Standard", "Administrative", "Guest", "Kernel"], 3, "Standard, Administrative, Guest."),
 M(1, "1.2", 4, "easy", "The Command Prompt or Terminal is an example of a:", ["graphical shell", "command-line shell", "kernel", "device driver"], 1, "You type instructions."),
 M(1, "1.2", 4, "medium", "In a layered OS design, the layer that works directly with the CPU, RAM and storage is the:", ["upper layer", "middle layer", "lower layer", "user layer"], 2, "Lower layers work with hardware."),
 M(1, "1.2", 5, "medium", "Collections of ready-made instructions that programs use for common tasks are called:", ["device drivers", "system libraries", "shells", "kernels"], 1, "System libraries."),
 M(1, "1.2", 5, "easy", "Programs that let the OS communicate with printers and keyboards are:", ["system libraries", "device drivers", "applications", "threads"], 1, "Device drivers."),
 M(1, "1.3", 6, "easy", "A program that is running on a computer is called a:", ["file", "process", "folder", "driver"], 1, "Running programs are processes."),
 M(1, "1.3", 6, "easy", "The stages of the process life cycle are:", ["creation, execution, termination", "fetch, decode, execute", "open, read, write", "input, process, output"], 0, "Book's three stages."),
 M(1, "1.3", 7, "medium", "More than one process is active but the CPU processes them one by one in very fast cycles. This is:", ["multitasking", "concurrency", "multithreading", "virtual memory"], 1, "Concurrency (chef analogy)."),
 M(1, "1.4", 9, "easy", "RAM is also called:", ["secondary memory", "primary memory", "virtual memory", "cache"], 1, "Primary memory."),
 M(1, "1.4", 10, "medium", "When RAM is full, the OS uses part of the storage drive as:", ["cache", "virtual memory", "ROM", "registers"], 1, "Virtual memory."),
 M(1, "1.4", 10, "medium", "The first personal computer, IBM 5150 (1981), had only:", ["16 KB of RAM", "64 KB of RAM", "1 MB of RAM", "16 MB of RAM"], 0, "Book's Do You Know."),
 M(1, "1.5", 11, "easy", "The smallest unit of execution within a process is a:", ["program", "thread", "file", "kernel"], 1, "Thread."),
 M(1, "1.5", 11, "medium", "A word processor checks spelling while you keep typing. This benefit of multithreading is:", ["improved responsiveness", "less memory", "virtual memory", "file sharing"], 0, "Improved responsiveness."),
 M(1, "1.6", 12, "medium", "A request made by a program to the OS to perform a task it cannot do directly is a:", ["system call", "thread", "shell", "metadata"], 0, "System call."),
 M(1, "1.6", 12, "easy", "Which system call sends data to a file or output device?", ["open", "read", "write", "fork"], 2, "write."),
 M(1, "1.6", 12, "medium", "Windows uses nearly ______ system calls.", ["200", "500", "2,000", "20,000"], 2, "Book's Do You Know."),
 M(1, "1.7", 13, "easy", "Details about a file such as name, size and date of creation are called:", ["metadata", "folder", "file system", "kernel"], 0, "Metadata."),
 M(1, "1.7", 13, "easy", "A folder is also called a:", ["directory", "driver", "thread", "record"], 0, "Directory."),
 M(1, "1.7", 13, "medium", "The file system used by Windows is:", ["FAT32", "NTFS", "APFS", "EXT4"], 1, "NTFS; FAT32 USB, APFS macOS, EXT4 Linux."),
 M(1, "1.7", 13, "medium", "EXT4 is commonly used by:", ["Windows", "macOS", "Linux", "USB flash drives"], 2, "Linux."),
 M(1, "1.8", 14, "medium", "An OS used in air traffic control and heart-monitoring devices is a/an:", ["Real-Time OS", "Embedded OS", "Network OS", "Mobile OS"], 0, "Strict deadlines."),
 M(1, "1.8", 15, "medium", "The OS built into microwaves, washing machines and ATMs is a/an:", ["Network OS", "Embedded OS", "Mobile OS", "Real-Time OS"], 1, "Embedded OS."),
 M(1, "1.8", 15, "easy", "Symbian, used in early Nokia phones, was a:", ["network OS", "mobile OS", "real-time OS", "file system"], 1, "Mobile OS."),
 M(1, "1.8", 15, "medium", "Students in a lab save files to one server and print from one printer thanks to a:", ["Mobile OS", "Network OS", "Embedded OS", "Real-Time OS"], 1, "Network OS."),

 # ---- Unit 3: Introduction to Python Programming (exercise MCQs first)
 M(3, "3.1", 50, "easy", "Which of the following steps is NOT part of the basic programming process?", ["Write code", "Compile/Interpret", "Execute", "Ignore errors"], 3, "Errors must be fixed."),
 M(3, "3.1", 50, "easy", "What should you do when installing Python to run it from the command line more easily?", ["Uncheck \"Add Python to PATH\"", "Choose a different IDE", "Check \"Add Python to PATH\"", "Install only the IDE"], 2, "Add Python to PATH."),
 M(3, "3.3", 50, "medium", "What will be the output of: print(10 // 3)?", ["3.333", "3", "1", "4"], 1, "Floor division."),
 M(3, "3.2", 50, "medium", "What does the input() function return?", ["Integer", "Float", "String", "Boolean"], 2, "Input is text."),
 M(3, "3.3", 50, "medium", "Which operator has the highest precedence in Python?", ["Addition (+)", "Multiplication (*)", "Exponentiation (**)", "Parentheses ()"], 3, "Parentheses first."),
 M(3, "3.3", 50, "medium", "What is the result of 5 > 3 and 2 < 1?", ["True", "False", "Error", "None"], 1, "True and False = False."),
 M(3, "3.3", 50, "easy", "What does the += operator do?", ["Adds two numbers", "Compares values", "Adds and assigns", "Multiplies values"], 2, "Compound assignment."),
 M(3, "3.2", 50, "easy", "Which function converts a string to an integer?", ["str()", "int()", "float()", "input()"], 1, "int()."),
 M(3, "3.2", 51, "easy", "What is the output of: age = 25; print(\"Age:\", age)?", ["Age: 25", "25", "Age", "age"], 0, "Text then value."),
 M(3, "3.2", 51, "easy", "Which symbol is used for comments in Python?", ["//", "/*", "#", "--"], 2, "# starts a comment."),
 M(3, "3.1", 38, "easy", "Python is a:", ["low-level language", "high-level language", "machine language", "assembly language"], 1, "High-level, simple and readable."),
 M(3, "3.1", 40, "easy", "Which of these is NOT an IDE for Python?", ["PyCharm", "VS Code", "IDLE", "MS Paint"], 3, "Book lists PyCharm, VS Code, IDLE."),
 M(3, "3.1", 41, "medium", "A free cloud-based Jupyter notebook for Python with no installation is:", ["Google Colab", "PyCharm", "IDLE", "Notepad"], 0, "colab.research.google.com."),
 M(3, "3.2", 42, "easy", "Lines that are not executed by the Python interpreter are called:", ["variables", "comments", "operators", "functions"], 1, "Comments."),
 M(3, "3.2", 43, "medium", "Which is a valid variable name in Python?", ["2name", "my-name", "_name", "for"], 2, "Must start with a letter or underscore; no keywords."),
 M(3, "3.2", 43, "easy", "Variable names in Python are:", ["case-sensitive", "not case-sensitive", "always capital", "numbers only"], 0, "age and Age differ."),
 M(3, "3.2", 43, "easy", "price = 19.99 stores a value of type:", ["int", "float", "str", "bool"], 1, "Decimal number."),
 M(3, "3.2", 43, "easy", "is_student = True stores a value of type:", ["int", "str", "bool", "float"], 2, "Boolean."),
 M(3, "3.3", 45, "medium", "The output of print(10 % 3) is:", ["3", "1", "3.33", "0"], 1, "Remainder."),
 M(3, "3.3", 45, "medium", "The output of print(10 ** 3) is:", ["30", "13", "1000", "103"], 2, "Power."),
 M(3, "3.3", 46, "easy", "Which is a comparison operator?", ["=", "+=", "!=", "and"], 2, "Not equal to."),
 M(3, "3.3", 47, "easy", "The logical operators in Python are:", ["and, or, not", "+, -, *", "==, !=, >", "=, +=, -="], 0, "Three logical operators."),
 M(3, "3.3", 48, "medium", "The value of (3 + 2) * 4 is:", ["11", "14", "20", "24"], 2, "Parentheses first."),
 M(3, "3.3", 49, "medium", "Exponentiation (**) in Python is evaluated:", ["left to right", "right to left", "last of all", "randomly"], 1, "Right associative."),
 M(3, "3.3", 49, "hard", "The value of 3 + 2 * 5 in Python is:", ["25", "13", "10", "15"], 1, "Multiplication before addition."),
 M(3, "3.3", 46, "medium", "After a = 10 and b = 5, the statement a //= b makes a equal to:", ["2", "50", "5", "15"], 0, "10 // 5 = 2."),

 # ---- Unit 4: Control Structures in Python (exercise MCQs first)
 M(4, "4.2", 63, "easy", "What does the range() function do in Python?", ["Generates a list of numbers", "Creates a sequence of numbers", "Calculates the sum of numbers", "Prints a range of numbers"], 1, "A sequence of numbers."),
 M(4, "4.2", 63, "medium", "count = 0; for i in range(2): for j in range(3): count += 1; print(count) gives:", ["4", "5", "6", "7"], 2, "2 x 3 = 6."),
 M(4, "4.4", 63, "easy", "Which method is used to add an item at the end of the list in Python?", ["insert()", "append()", "add()", "extend()"], 1, "append()."),
 M(4, "4.1", 63, "easy", "What is the purpose of control structures in programming?", ["Only to make code longer", "To manage decision-making and repetition of tasks", "To create variables", "To import libraries"], 1, "Decision making and looping."),
 M(4, "4.1", 63, "easy", "Which statement is used to execute code when a condition is false?", ["if", "elif", "else", "while"], 2, "else block."),
 M(4, "4.2", 63, "medium", "How do you prevent print() from adding a newline?", ["Use end=\"\"", "Use newline=False", "Use break", "Use continue"], 0, "end parameter."),
 M(4, "4.3", 64, "easy", "Which library is used to generate random numbers?", ["datetime", "statistics", "random", "math"], 2, "random.randint()."),
 M(4, "4.4", 64, "easy", "What does list.append() do?", ["Removes the first item", "Adds an item to the end", "Sorts the list", "Reverses the list"], 1, "Adds at the end."),
 M(4, "4.5", 64, "medium", "Which debugging technique involves adding output statements?", ["Unit testing", "Print statements", "Error messages", "Integration testing"], 1, "Print statements."),
 M(4, "4.1", 52, "medium", "Incorrect indentation in Python causes:", ["a logical answer", "an IndentationError", "a faster program", "nothing"], 1, "Indentation is mandatory."),
 M(4, "4.1", 53, "easy", "An if statement inside another if statement is called a:", ["loop", "nested condition", "list", "module"], 1, "Nesting."),
 M(4, "4.2", 54, "easy", "A loop that runs as long as its condition is true is the:", ["for loop", "while loop", "range loop", "nested if"], 1, "while loop."),
 M(4, "4.2", 55, "easy", "for i in range(5): print(i) prints:", ["1 to 5", "0 to 4", "0 to 5", "1 to 4"], 1, "Stop value not included."),
 M(4, "4.2", 55, "medium", "range(start, stop, step) has how many parameters?", ["one", "two", "three", "four"], 2, "start, stop, step."),
 M(4, "4.2", 56, "medium", "print(\"Ayyan\", end=\"***\"); print(\"Naveed\") gives:", ["Ayyan Naveed", "Ayyan***Naveed", "Ayyan\\nNaveed", "***Naveed"], 1, "end replaces the newline."),
 M(4, "4.2", 56, "medium", "In nested loops, for each iteration of the outer loop the inner loop:", ["runs once", "runs completely", "is skipped", "stops the program"], 1, "Inner loop runs fully."),
 M(4, "4.3", 58, "medium", "statistics.mean([23, 45, 67, 89, 12, 44, 56]) gives:", ["48", "45", "56", "89"], 0, "Book example: 48."),
 M(4, "4.4", 59, "easy", "Lists in Python are created with:", ["( )", "{ }", "[ ]", "< >"], 2, "Square brackets."),
 M(4, "4.4", 59, "medium", "fruits = [\"Mango\", \"Apple\", \"Banana\"]; print(fruits[1]) prints:", ["Mango", "Apple", "Banana", "Error"], 1, "Index starts at 0."),
 M(4, "4.4", 60, "easy", "Which list method arranges items in ascending order?", ["reverse()", "sort()", "remove()", "append()"], 1, "sort()."),
 M(4, "4.4", 60, "medium", "students.remove(\"Sara\") removes:", ["all Saras", "the first Sara", "the last Sara", "the whole list"], 1, "First occurrence only."),
 M(4, "4.5", 61, "medium", "Testing individual parts of the code such as functions in isolation is:", ["integration testing", "unit testing", "regression testing", "functional testing"], 1, "Unit testing."),
 M(4, "4.5", 61, "medium", "Testing that new changes do not affect existing functionality is:", ["unit testing", "regression testing", "functional testing", "integration testing"], 1, "Regression testing."),
 M(4, "4.5", 62, "easy", "pdb in Python is a:", ["library for random numbers", "debugger", "list method", "loop"], 1, "Python Debugger."),
 M(4, "4.5", 62, "easy", "Finding and fixing errors in code is called:", ["testing", "debugging", "compiling", "looping"], 1, "Debugging."),
]

SHORT = [
 # ---- Unit 1 (exercise questions first; short Q6 on FCFS is removed)
 S(1, "1.1", 17, "easy", "Why is the operating system referred to as the \"central controller\"?", "Like a traffic controller it decides which task runs first, how memory is used and which devices are active, so the computer works smoothly even with many tasks."),
 S(1, "1.1", 17, "easy", "How does the OS act as a translator between the user and hardware?", "Hardware understands only binary. When we click an icon or type, the OS changes these actions into instructions the hardware understands, e.g. key A becomes 01000001."),
 S(1, "1.1", 17, "easy", "Define one way to create a new user account in Windows.", "Open Settings or Control Panel > User Accounts > Add New User, then enter the username, password and account type (Standard, Administrative or Guest)."),
 S(1, "1.2", 17, "medium", "How is kernel different from shell?", "The kernel is the core of the OS that directly controls the CPU, memory and devices. The shell is the outer part that takes user commands (graphical or command line) and passes them to the kernel."),
 S(1, "1.2", 17, "easy", "Give one example of a system library and its purpose.", "A file-reading library: a photo app uses the OS library to open an image file, so it does not need its own method to read files."),
 S(1, "1.4", 17, "medium", "Why is virtual memory slower than RAM?", "Virtual memory is part of the storage drive (HDD/SSD). Drives have lower transfer speeds and higher access times than RAM, so using it reduces performance."),
 S(1, "1.6", 17, "easy", "Define a system call.", "A request made by a program to the OS to do a task it cannot do directly, such as reading or writing a file. It is a bridge between programs and the kernel."),
 S(1, "1.7", 17, "easy", "What is the role of a file system?", "It decides how and where files are stored on a storage device and remembers their location so they can be found later, keeping data organized and secure."),
 S(1, "1.3", 17, "easy", "Define multitasking in computer system.", "The OS lets one user keep more than one program open and usable at the same time and switch between them, e.g. music, a document and a browser."),
 S(1, "1.1", 3, "medium", "Write two responsibilities of an OS in a multi-user environment.", "It creates and manages separate user accounts; keeps each user's files private; shares resources fairly; protects shared resources from unauthorized access."),
 S(1, "1.3", 6, "medium", "Write the stages of the process life cycle.", "Creation (program loaded into memory and given resources), execution (process runs its tasks), termination (process closes and the OS frees its resources)."),
 S(1, "1.3", 7, "medium", "Differentiate between multitasking and concurrency.", "Multitasking: several programs are open and usable by one user at once. Concurrency: several processes are active but the CPU works on them one by one in very fast turns."),
 S(1, "1.5", 11, "easy", "Define thread.", "A thread is the smallest unit of execution within a process. Threads of a process share its memory and resources but run independently."),
 S(1, "1.5", 10, "medium", "Differentiate between a process and a thread.", "A process is an independent running program with its own memory and resources. A thread is a smaller unit inside a process that shares the process's memory."),
 S(1, "1.5", 11, "medium", "Write two benefits of multithreading.", "Enhanced performance (tasks run in parallel), improved responsiveness (typing while spell check runs), concurrent operations, efficient use of resources."),
 S(1, "1.7", 13, "easy", "What is metadata?", "Details about a file or folder such as its name, type, size, date of creation and last modification; it helps identify files without opening them."),
 S(1, "1.8", 14, "medium", "What is a real-time operating system? Give one use.", "An OS that must respond within a strict time limit (deadline). Used in air traffic control, heart monitors and industrial robots."),
 S(1, "1.8", 15, "medium", "What is an embedded operating system?", "A small, efficient OS built into one device to control only its functions, using little memory and power, e.g. in microwaves, washing machines, ATMs."),

 # ---- Unit 3 (exercise questions first)
 S(3, "3.2", 51, "easy", "Why are comments important in programming?", "Comments explain the code for programmers; they are not executed. They make code easier to read, understand and maintain."),
 S(3, "3.2", 51, "easy", "Discuss three basic data types in python.", "int stores whole numbers (age = 17); float stores decimals (price = 19.99); str stores text (name = \"Ali\"); bool stores True/False."),
 S(3, "3.2", 51, "easy", "Describe the difference between integer and float data types in Python.", "int stores whole numbers without decimals, e.g. 17. float stores numbers with a decimal point, e.g. 19.99."),
 S(3, "3.3", 51, "easy", "What are logical operators and name all three?", "Operators that combine conditions and return True or False: and, or, not."),
 S(3, "3.2", 51, "easy", "How do you get user input in Python?", "With input(): name = input(\"Enter your name: \"). It shows a message, waits for typing and returns the text; int() or float() convert it to a number."),
 S(3, "3.2", 51, "easy", "What is the purpose of print() statement in Python?", "print() displays information on the screen; it can take one or more values, e.g. print(\"Hello,\", name)."),
 S(3, "3.3", 51, "medium", "What is operator precedence? Give an example.", "The order in which operators are evaluated: parentheses, then **, then * / // %, then + -. Example: 3 + 2 * 5 = 13 but (3 + 2) * 5 = 25."),
 S(3, "3.2", 51, "easy", "Write any three main rules for naming variables in Python.", "Must start with a letter or underscore; may contain letters, digits and underscores; case-sensitive; reserved keywords like for, if cannot be used."),
 S(3, "3.1", 39, "medium", "Why is it important to set up Python Development Environment?", "It installs and configures Python, an IDE and libraries so that code can be written, run and debugged smoothly and efficiently."),
 S(3, "3.1", 39, "easy", "Why should you check \"Add Python to PATH\" during installation?", "It makes it easy to run Python from the command line from any folder."),
 S(3, "3.1", 41, "easy", "What is Google Colab?", "A free cloud-based Jupyter notebook with Python and libraries like NumPy, Pandas and Matplotlib already installed; no local installation is needed."),
 S(3, "3.2", 42, "easy", "What is a variable?", "A named storage location in memory that holds data; its value can change while the program runs, e.g. age = 71."),
 S(3, "3.3", 44, "easy", "What is an expression?", "A combination of operators and values that produces a result, e.g. a + b * 2."),
 S(3, "3.3", 45, "medium", "Differentiate between arithmetic and logical operations in Python.", "Arithmetic operators (+, -, *, /, //, %, **) do calculations and give numbers. Logical operators (and, or, not) combine conditions and give True or False."),
 S(3, "3.3", 45, "medium", "What is the difference between / and // in Python?", "/ is normal division with a decimal result (10 / 3 = 3.33...); // is floor division that drops the fraction (10 // 3 = 3)."),
 S(3, "3.3", 46, "easy", "Name four comparison operators.", ">, <, ==, !=, >=, <=. They compare two values and return True or False."),
 S(3, "3.3", 46, "medium", "What are compound assignment operators? Give two examples.", "Operators that combine arithmetic with assignment: a += b means a = a + b; a *= b means a = a * b; also -=, /=, //=, %=, **=."),

 # ---- Unit 4 (exercise questions first)
 S(4, "4.2", 64, "easy", "Explain the use of the range() function in for loop?", "range() generates a sequence of numbers that a for loop goes through, e.g. for i in range(5) runs for 0 to 4."),
 S(4, "4.4", 64, "medium", "What is the difference between the append and remove methods in Python lists?", "append(item) adds an item to the end of the list; remove(item) deletes the first occurrence of that item."),
 S(4, "4.5", 64, "easy", "Define debugging.", "Debugging is finding and fixing errors (bugs) in code by identifying the root cause and making the needed changes."),
 S(4, "4.2", 64, "easy", "What are the three parameters of the range() function?", "start (first number, default 0), stop (end, not included) and step (gap between numbers, default 1)."),
 S(4, "4.4", 64, "easy", "Name three list methods and their purposes.", "append() adds at the end; remove() deletes the first matching item; sort() arranges in ascending order; reverse() reverses the order."),
 S(4, "4.3", 64, "easy", "How do you import a library in Python?", "With the import keyword, e.g. import random, then use its functions: random.randint(1, 10)."),
 S(4, "4.5", 64, "medium", "What is unit testing and why is it important?", "Testing individual parts of code (functions, classes) separately, e.g. with the unittest module. It finds errors early and makes sure each part works correctly."),
 S(4, "4.4", 64, "easy", "How do you access the third element in a list?", "By index 2, because indexing starts at 0: fruits[2]."),
 S(4, "4.2", 64, "easy", "What is the purpose of the end parameter in print()?", "It sets what is printed at the end instead of a newline, so several outputs can appear on the same line, e.g. print(i, end=\" \")."),
 S(4, "4.4", 64, "easy", "How do you modify an existing item in a list?", "Assign a new value to its index: fruits[0] = \"Orange\"."),
 S(4, "4.1", 53, "medium", "How does the if statement differ from the if-else statement?", "if runs a block only when the condition is true. if-else runs one block when it is true and another block when it is false."),
 S(4, "4.1", 53, "medium", "What are nested conditions?", "Conditions checked inside another condition, e.g. if it is rainy, then check if the temperature is below 15."),
 S(4, "4.2", 54, "medium", "Compare a while loop and a for loop.", "A while loop runs as long as its condition is true (unknown number of times). A for loop repeats a specific number of times over a sequence like a list or range()."),
 S(4, "4.2", 56, "medium", "What are nested loops?", "A loop inside another loop; for each pass of the outer loop the inner loop runs completely, e.g. printing patterns or tables."),
 S(4, "4.4", 60, "medium", "What is the purpose of append operation in Python lists?", "append() adds a new item at the end of an existing list, e.g. students.append(\"Hina\")."),
 S(4, "4.3", 58, "easy", "Why do we use libraries in Python?", "Libraries are ready toolkits of functions; they save time because we do not write everything from scratch, e.g. random and statistics."),
 S(4, "4.5", 61, "medium", "Name any two types of testing.", "Unit testing, integration testing, functional testing, regression testing."),
 S(4, "4.5", 62, "medium", "Write two common debugging techniques.", "Adding print statements to check variable values; using debugging tools like pdb to step through code; reading error messages."),
]

LONG_A = [
 # ---- Unit 1
 L(1, "1.2", 17, "medium", "Describe the architecture of an operating system, explaining kernel and shell with examples.", "Architecture = how OS parts are organized. Kernel: core part controlling CPU, memory and devices (reading a file from disk and showing it); like a car's engine. Shell: outer part taking user commands - graphical (Windows desktop) or command line (Command Prompt) - and passing them to the kernel; like a car's steering and dashboard."),
 L(1, "1.3", 17, "medium", "Explain the process lifecycle in detail with examples.", "Creation: program started (MS Word), OS loads it into memory and gives CPU time and memory. Execution: process runs its tasks. Termination: task finished/closed, OS frees resources. Example: Chrome - click icon (creation), loads pages and media (execution), close browser (termination)."),
 L(1, "1.4", 17, "medium", "Differentiate between RAM and virtual memory.", "RAM: primary memory, fast working area, temporary (erased when power off), e.g. Word document loaded into RAM. Virtual memory: part of HDD/SSD/NVMe used when RAM is full; lets more programs run but is slower because drives are slower; data of less active programs moved there."),
 L(1, "1.6", 17, "medium", "Describe system calls and their purpose. Give examples of at least three types.", "A system call is a request by a program to the OS for a task it cannot do itself; bridge to the kernel for safe hardware access (saving a file). Types: open (open music file), read (read text), write (save image), fork (new process, e.g. new browser tab)."),
 L(1, "1.1", 3, "medium", "Explain the role of the OS as the central system controller and in user-hardware interaction.", "Central controller: decides task order, memory use and active devices (traffic controller). User-hardware interaction: hardware understands only binary; OS converts clicks and keystrokes into hardware instructions (A = 01000001 shown on screen instantly)."),
]

LONG_B = [
 # ---- Unit 1
 L(1, "1.2", 4, "medium", "Explain the layered design of an operating system with an example.", "Lower layer works with hardware (CPU, RAM, storage); middle layer manages resources for programs; upper layer runs applications and the user interface. Each layer depends on the one below; easy to manage, repair and improve. School example: support staff, administration, teachers and students."),
 L(1, "1.5", 17, "medium", "Explain how multithreading improves performance.", "Multithreading divides a process into threads that run independently but share memory. Benefits: enhanced performance (parallel work), improved responsiveness (typing while spell check), concurrent operations (games, video editing), efficient use of resources. Browser example: one thread loads page, one plays video, one downloads."),
 L(1, "1.8", 14, "medium", "Explain the types of operating systems.", "RTOS: strict deadlines, air traffic control, heart monitors. Embedded OS: small, in one device (microwave, ATM). Network OS: shares files/printers among networked computers (school lab, offices). Mobile OS: touch, battery saving, apps (Android, iOS)."),
 L(1, "1.7", 13, "medium", "Explain files, folders, metadata and file systems.", "File: collection of related data (text, image, audio). Folder/directory: container organizing files. Metadata: name, type, size, dates. File system: how OS stores and finds files - FAT32 (USB), NTFS (Windows), APFS/HFS+ (macOS), EXT4 (Linux); librarian example."),
 L(1, "1.2", 5, "easy", "What are system libraries and device drivers? Explain with examples.", "System libraries: ready-made instructions for common tasks (photo app uses library to open an image). Device drivers: programs letting the OS talk to hardware such as printers, keyboards, graphics cards."),
]

# Units 3 and 4 long parts
LONG_A += [
 L(3, "3.2", 51, "medium", "What are the basic data types in Python? Explain integers, floats, strings and Booleans with examples.", "int: whole numbers (age = 17); float: decimals (price = 19.99); str: text in quotes (name = \"Ali\"); bool: True or False (is_student = True)."),
 L(3, "3.3", 51, "medium", "What are arithmetic operators in Python? Give examples of each.", "+ (10 + 3 = 13), - , * (10 * 3 = 30), / (10 / 3 = 3.33), // floor division (10 // 3 = 3), % modulus (10 % 3 = 1), ** power (10 ** 3 = 1000); used for calculations such as totals and averages."),
 L(3, "3.2", 51, "medium", "Explain the input() and print() functions with examples.", "input() shows a prompt and returns typed text: name = input(\"Enter your name: \"); int()/float() convert numbers. print() shows output: print(\"Hello, \" + name + \"!\")."),
 L(3, "3.1", 39, "medium", "Write the steps to set up a Python development environment.", "Download from python.org; run the installer and check Add Python to PATH; install an IDE (PyCharm, VS Code, IDLE); configure the interpreter; test with print(\"Hello, Python!\"). Online option: Google Colab."),
 L(3, "3.2", 51, "easy", "Write a program in Python that takes a name from the user and displays a greeting message.", "name = input(\"Enter your name: \")\nprint(\"Hello, \" + name + \"! Welcome.\")"),
]
LONG_B += [
 L(3, "3.3", 51, "medium", "Explain how comparison and logical operators work together in conditional statements. Give an example.", "Comparison operators (>, <, ==, !=, >=, <=) give True/False; logical operators (and, or, not) combine them. Example: if marks >= 33 and attendance >= 75: print(\"Pass\")."),
 L(3, "3.2", 51, "easy", "Write a program in Python that takes two numbers from the user and displays their sum.", "a = int(input(\"First number: \"))\nb = int(input(\"Second number: \"))\nprint(\"Sum =\", a + b)"),
 L(3, "3.2", 51, "medium", "Write a program in Python that takes five numbers from the user and displays their average.", "total = 0\nfor i in range(5):\n    total += float(input(\"Enter a number: \"))\nprint(\"Average =\", total / 5)"),
 L(3, "3.3", 51, "hard", "Solve: (i) 8 + 3 * 4 - 2 ** 2 (ii) 20 % 7 * 3 + 10 // 3 (iii) 2 * 3 ** 2 % 4 + 10 - 6 / 2", "(i) 8 + 12 - 4 = 16 (ii) 6 * 3 + 3 = 21 (iii) 2 * 9 = 18, 18 % 4 = 2, 2 + 10 - 3.0 = 9.0"),
 L(3, "3.3", 48, "medium", "Explain operator precedence in Python with an example.", "Order: parentheses, exponentiation, * / // %, + -. Example 4 * 3 + 10 / 2 - 11 % 3 = 12 + 5.0 - 2 = 15.0; (3 + 2) * 4 = 20."),
]
LONG_A += [
 L(4, "4.1", 64, "medium", "Explain the different types of decision-making statements in Python with an example of each.", "if (temperature > 30: print hot day); if-else (hot or not hot); nested if (rainy and below 15: raincoat, else umbrella, else enjoy). Indentation defines the blocks."),
 L(4, "4.2", 64, "medium", "Compare while loops and for loops with examples.", "while: repeats while a condition is true (number = 1; while number < 10: print and add 1). for: repeats over a sequence a known number of times (for friend in friends; for i in range(5)). Use while when the count is unknown."),
 L(4, "4.4", 64, "medium", "Describe how to work with Python lists, including creation and modification, with code examples.", "Create: fruits = [\"Mango\", \"Apple\", \"Banana\"]; access fruits[1]; modify fruits[0] = \"Orange\"; append(\"Pineapple\"); remove(\"Sara\"); sort(); reverse()."),
 L(4, "4.5", 65, "medium", "Explain the importance of testing and debugging in programming. Discuss different debugging techniques.", "Testing checks code with various inputs (unit, integration, functional, regression) before real use. Debugging finds and fixes bugs: print statements, debugging tools like pdb, reading error messages."),
 L(4, "4.2", 65, "easy", "Write a Python program using a loop that prints all the odd numbers between 1 and 20.", "for i in range(1, 20, 2):\n    print(i, end=\" \")\n# 1 3 5 7 9 11 13 15 17 19"),
 L(4, "4.2", 65, "medium", "Write a code to print stars in a rectangular pattern using nested loops with three rows and five columns.", "for i in range(3):\n    for j in range(5):\n        print(\"*\", end=\" \")\n    print()"),
]
LONG_B += [
 L(4, "4.3", 65, "medium", "How do Python libraries enhance programming efficiency? Give an example.", "Libraries are pre-built toolkits, so we do not reinvent the wheel; they save time and effort. Example: import random; number = random.randint(1, 10); import statistics; statistics.mean(data)."),
 L(4, "4.3", 65, "medium", "Write a Python program that generates a list of 5 random numbers between 1 and 20 and prints their mean.", "import random, statistics\nnums = [random.randint(1, 20) for i in range(5)]\nprint(nums)\nprint(\"Mean =\", statistics.mean(nums))"),
 L(4, "4.4", 65, "medium", "Write a program: create a list [\"Biryani\", \"Nihari\", \"Karahi\", \"Seekh Kebab\"], add \"Qorma\", change \"Karahi\" to \"Chicken Karahi\" and remove \"Nihari\".", "dishes = [\"Biryani\", \"Nihari\", \"Karahi\", \"Seekh Kebab\"]\ndishes.append(\"Qorma\")\ndishes[2] = \"Chicken Karahi\"\ndishes.remove(\"Nihari\")\nprint(dishes)"),
 L(4, "4.2", 65, "hard", "Write the output: for i in range(2, 4): for j in range(1, 11): print(f\"{i} x {j} = {i*j}\", end=\" \"); print()", "Two lines: the tables of 2 (2 x 1 = 2 ... 2 x 10 = 20) and of 3 (3 x 1 = 3 ... 3 x 10 = 30)."),
 L(4, "4.2", 55, "medium", "Explain the range() function and the end parameter of print() with examples.", "range(stop), range(start, stop), range(start, stop, step): for i in range(5) prints 0-4. end changes the line ending: for i in range(1, 6): print(i, end=\" \") prints 1 2 3 4 5 on one line."),
 L(4, "4.2", 56, "medium", "What are nested loops? Write a program to print a right-angled triangle of stars.", "A loop inside another loop. n = 5\nfor i in range(1, n + 1):\n    for j in range(i):\n        print(\"*\", end=\" \")\n    print()"),
]
