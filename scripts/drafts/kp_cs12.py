# -*- coding: utf-8 -*-
"""KP (KPTBB) Computer Science Class 12 — English only. Written by PaperBank in our own words from the KPTBB Computer Science 12.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
ERQs are whole 8-mark questions (part "a" only). Every code output was checked by compiling with g++."""

SECS = {
 "1.1": "Introduction to Operating System", "1.2": "Types of Operating System",
 "1.3": "Functions of Operating System", "1.4": "Process Management",
 "2.1": "Introduction to SDLC", "2.2": "Phases of SDLC", "2.3": "Personnel Involved in SDLC",
 "3.1": "Procedural and Object Oriented Programming", "3.2": "Features of Object Oriented Programming",
 "3.3": "Structure of a C++ Program", "3.4": "Data Types, Variables and Operators",
 "4.1": "Selection Statements", "4.2": "The switch Statement", "4.3": "Loops",
 "4.4": "Jump Statements and Nested Loops",
 "5.1": "One-Dimensional Arrays", "5.2": "Two-Dimensional Arrays", "5.3": "Strings", "5.4": "String Functions",
 "6.1": "Introduction and Types of Functions", "6.2": "Function Prototype, Definition and Call",
 "6.3": "Passing Arguments to Functions", "6.4": "Scope of Variables, Default Arguments and Overloading",
 "7.1": "Introduction to Pointers", "7.2": "Declaring and Using Pointers", "7.3": "Pointers and Arrays",
 "7.4": "Pointers and Functions",
 "8.1": "Classes and Objects", "8.2": "Access Specifiers and Member Functions",
 "8.3": "Constructors and Destructors", "8.4": "Inheritance and Polymorphism",
 "9.1": "Streams and Types of Files", "9.2": "Opening and Closing Files", "9.3": "Writing and Reading Text Files",
}

U = {}

# ---------------------------------------------------------------- 1 Operating System
U[1] = dict(MCQ=[
 ("1.1", "easy", "Which software acts as an interface between the user and the computer hardware?",
  ["Operating system", "Word processor", "Spreadsheet", "Web browser"],
  "The operating system manages the hardware and lets the user and other programs use it."),
 ("1.2", "easy", "An operating system that allows several users to work on one computer at the same time through terminals is called:",
  ["Multi-user operating system", "Single-user operating system", "Batch processing system", "Embedded operating system"],
  "A multi-user OS shares one computer among many users at the same time."),
 ("1.2", "medium", "Which type of operating system must respond within a fixed time limit, as in air-traffic control?",
  ["Real-time operating system", "Batch operating system", "Single-user operating system", "Network operating system"],
  "A real-time OS gives its response within a strict, guaranteed time."),
 ("1.4", "easy", "A program that is being executed is called a:",
  ["Process", "Directory", "Compiler", "Buffer"],
  "A process is a program in execution."),
 ("1.3", "medium", "Which function of the operating system decides which process gets the CPU and for how long?",
  ["Process scheduling", "File management", "Disk formatting", "Disk defragmentation"],
  "The scheduler, part of process management, allots CPU time to processes."),
 ("1.4", "hard", "A process that cannot continue until an input/output operation finishes is in which state?",
  ["Blocked (waiting)", "Ready", "Running", "New"],
  "A process waiting for an event such as I/O completion is in the blocked or waiting state."),
], SHORT=[
 ("1.1", "easy", "Define an operating system and give two examples.",
  "An operating system is system software that controls and manages the hardware of a computer and provides an interface "
  "between the user and the hardware. It also provides services to application programs. Examples are Microsoft Windows, Linux, "
  "macOS and Android."),
 ("1.2", "medium", "Differentiate between a batch processing operating system and a time-sharing operating system.",
  "In a batch processing system similar jobs are collected into batches and run one after another without user interaction, so the "
  "user gets results later. In a time-sharing system the CPU time is divided into small time slices that are given to many users in "
  "turn, so each user feels the computer is working only for them and gets a quick response. Batch systems suit large repetitive jobs "
  "such as payroll, while time-sharing suits interactive work."),
 ("1.1", "medium", "Differentiate between a command line interface (CLI) and a graphical user interface (GUI).",
  "In a CLI the user types commands at a prompt, e.g. in DOS or the Linux terminal; commands must be remembered and typed exactly. "
  "In a GUI the user works with windows, icons, menus and a pointer (mouse or touch), e.g. Windows or macOS. A GUI is easier for "
  "beginners, while a CLI uses fewer resources and is fast for expert users."),
 ("1.4", "medium", "What is a process? Name the main states of a process.",
  "A process is a program in execution, together with its current values, memory and resources. Its main states are: New (being "
  "created), Ready (waiting for the CPU), Running (instructions being executed), Blocked/Waiting (waiting for an event such as I/O) "
  "and Terminated (finished execution)."),
], LONG=[
 ("1.3", "medium", "a", "What is an operating system? Explain the main functions of an operating system.",
  "An operating system (OS) is system software that manages the computer's hardware and software resources and provides an interface "
  "between the user and the hardware.\nMain functions:\n1. Process management: creates and ends processes, schedules them on the CPU, "
  "and handles their synchronisation and communication.\n2. Memory management: keeps track of main memory, allocates memory to "
  "programs when they need it and frees it when they finish; may use virtual memory.\n3. File management: creates, deletes, names and "
  "organises files and folders, and controls access to them.\n4. Device (I/O) management: controls input/output devices through "
  "device drivers, buffering and spooling.\n5. Security and protection: user accounts, passwords and permissions protect data and "
  "resources from unauthorised use.\n6. User interface: provides a CLI or GUI through which the user gives commands.\n7. Error "
  "detection and resource accounting: detects hardware/software errors and keeps a record of resource use."),
 ("1.2", "medium", "a", "Explain the following types of operating systems with one example of each: (i) batch processing (ii) time-sharing (multi-user) (iii) real-time (iv) distributed.",
  "(i) Batch processing OS: jobs with similar needs are grouped into batches and executed one after another without user interaction; "
  "the user collects output later. Example: payroll or bill processing on early mainframes.\n(ii) Time-sharing (multi-user) OS: the CPU "
  "time is divided into small slices given to many users in turn, so many users at terminals can work at the same time with quick "
  "response. Example: UNIX on a server.\n(iii) Real-time OS: must process data and respond within a fixed, guaranteed time; a late "
  "answer counts as a failure. Hard real-time systems are used in air-traffic control, missile guidance and medical equipment; soft "
  "real-time in multimedia. Example: VxWorks, QNX.\n(iv) Distributed OS: manages a group of independent computers connected by a "
  "network so that they appear to the user as one system; resources and processing are shared and work continues if one computer "
  "fails. Example: systems used in cloud computing and banking networks."),
])

# ---------------------------------------------------------------- 2 SDLC
U[2] = dict(MCQ=[
 ("2.1", "easy", "SDLC stands for:",
  ["System Development Life Cycle", "Software Design Logic Code", "System Data Logic Control", "Structured Design Level Chart"],
  "SDLC is the System Development Life Cycle."),
 ("2.2", "medium", "In which phase is it decided whether the proposed system is technically, economically and operationally possible?",
  ["Feasibility study", "Testing", "Maintenance", "Coding"],
  "The feasibility study checks whether the new system can and should be built."),
 ("2.3", "easy", "The person who studies the existing system and works out the requirements of the new system is the:",
  ["System analyst", "Programmer", "Network administrator", "Data entry operator"],
  "The system analyst studies the problem and specifies what the new system must do."),
 ("2.2", "easy", "The design of a system is converted into program code in which phase?",
  ["Development (coding)", "Analysis", "Planning", "Feasibility study"],
  "Programmers write the code during the development or coding phase."),
 ("2.2", "hard", "Replacing the old system by the new one module by module, over a period of time, is called:",
  ["Phased conversion", "Direct conversion", "Parallel conversion", "Pilot conversion"],
  "In phased conversion the new system is introduced in stages, one part at a time."),
 ("2.2", "medium", "Correcting errors and adding improvements after the system is in use is done in the:",
  ["Maintenance phase", "Design phase", "Analysis phase", "Planning phase"],
  "Maintenance keeps the working system correct and up to date."),
], SHORT=[
 ("2.1", "easy", "What is SDLC? Why is it important?",
  "SDLC (System Development Life Cycle) is a step-by-step process used to plan, analyse, design, develop, test, deploy and maintain "
  "an information system. It is important because it divides a large project into manageable phases, makes planning, cost control and "
  "progress tracking easier, ensures user requirements are met and reduces the chance of failure."),
 ("2.2", "medium", "Briefly explain technical, economic and operational feasibility.",
  "Technical feasibility checks whether the required hardware, software and technical skills are available to build the system. "
  "Economic feasibility compares the cost of developing and running the system with its expected benefits (cost-benefit analysis). "
  "Operational feasibility checks whether the system will work in the organisation and whether users will accept and use it."),
 ("2.3", "medium", "Describe the role of a system analyst in system development.",
  "A system analyst studies the existing system and the problems in it, collects requirements from users through interviews, "
  "questionnaires and observation, and prepares the requirement specification. The analyst proposes solutions, helps in designing the "
  "new system and acts as a link between users, management and programmers throughout the project."),
 ("2.2", "medium", "Differentiate between unit testing and system testing.",
  "Unit testing checks each module or function of a program separately to make sure it works correctly on its own; it is usually done "
  "by the programmer. System testing checks the complete, integrated system as a whole against the requirement specification, "
  "including performance, security and how parts work together; it is done after integration, usually by testers."),
], LONG=[
 ("2.2", "medium", "a", "What is SDLC? Explain its phases in detail.",
  "SDLC (System Development Life Cycle) is a structured process for developing an information system from the first idea to its use "
  "and upkeep.\nPhases:\n1. Planning: define the problem, objectives, scope, schedule, budget and team.\n2. Feasibility study: check "
  "technical, economic, operational and schedule feasibility and decide whether to go ahead.\n3. Analysis (requirement gathering): "
  "study the existing system; collect user requirements by interviews, questionnaires, observation and document review; prepare the "
  "requirement specification.\n4. Design: plan how the system will work — input/output screens, database, file structures, algorithms, "
  "data flow diagrams and flowcharts.\n5. Development (coding): programmers write the program code according to the design.\n6. "
  "Testing: unit, integration, system and acceptance testing to find and remove errors.\n7. Deployment (implementation): install the "
  "system, convert data, train users and change over by direct, parallel, phased or pilot conversion.\n8. Maintenance: correct errors "
  "found during use, adapt the system to new needs and improve its performance."),
 ("2.3", "medium", "a", "Describe the personnel involved in SDLC and the responsibilities of each.",
  "1. Management / project sponsor: approves the project, provides the budget and takes final decisions.\n2. Project manager: plans the "
  "project, assigns tasks, manages time, cost and resources, and monitors progress.\n3. System analyst: studies the current system, "
  "gathers and documents requirements, proposes solutions and links users with technical staff.\n4. System designer: converts the "
  "requirements into a design — database, interfaces, modules and architecture.\n5. Programmer (developer): writes, documents and "
  "debugs the program code according to the design.\n6. Software tester (quality assurance): plans and performs tests, reports bugs and "
  "checks that the system meets requirements.\n7. Database administrator: designs and manages the database, its security and backups.\n"
  "8. End users: give requirements, take part in acceptance testing and use the final system.\n(Any six with correct roles earn full marks.)"),
])

# ---------------------------------------------------------------- 3 OOP using C++
U[3] = dict(MCQ=[
 ("3.2", "easy", "Which feature of OOP allows a new class to acquire the properties of an existing class?",
  ["Inheritance", "Encapsulation", "Abstraction", "Overloading"],
  "Inheritance lets a derived class reuse the members of a base class."),
 ("3.2", "easy", "Wrapping data and the functions that work on that data into a single unit is called:",
  ["Encapsulation", "Polymorphism", "Inheritance", "Recursion"],
  "Encapsulation binds data and functions together inside a class."),
 ("3.3", "easy", "Which header file must be included to use cout and cin?",
  ["iostream", "cmath", "cstring", "fstream"],
  "cin and cout are declared in the iostream header."),
 ("3.4", "medium", "Which of the following is a valid C++ variable name?",
  ["total_marks", "2ndValue", "float", "my-score"],
  "A name may contain letters, digits and underscores, must not start with a digit and must not be a keyword."),
 ("3.4", "medium", "What is the output?\n```\nint a = 17, b = 5;\ncout << a % b << \" \" << a / b;\n```",
  ["2 3", "3 2", "2 3.4", "3.4 2"],
  "17 % 5 gives the remainder 2 and integer division 17 / 5 gives 3."),
 ("3.4", "hard", "What is the output?\n```\ncout << 7 / 2 * 2.0;\n```",
  ["6", "7", "6.5", "8"],
  "7 / 2 is integer division giving 3, and 3 * 2.0 = 6.0, which cout prints as 6."),
], SHORT=[
 ("3.1", "medium", "Differentiate between procedural programming and object-oriented programming.",
  "In procedural programming (e.g. C) a program is divided into functions, and data usually moves freely between functions, often as "
  "global data; the focus is on procedures. In object-oriented programming (e.g. C++, Java) a program is divided into objects that "
  "combine data and functions; data is hidden inside classes. OOP supports encapsulation, inheritance and polymorphism, which give "
  "better security, reuse of code and easier maintenance of large programs."),
 ("3.2", "medium", "What is polymorphism? Give an example.",
  "Polymorphism means 'many forms': the same name or operator behaves differently in different situations. For example, a function "
  "area() can be overloaded to find the area of a circle area(double r) and of a rectangle area(double l, double w); the + operator adds "
  "numbers but joins strings. Overloading is compile-time polymorphism and virtual functions give run-time polymorphism."),
 ("3.3", "easy", "What are preprocessor directives? Explain the #include directive.",
  "Preprocessor directives are instructions that begin with # and are processed by the preprocessor before compilation; they do not "
  "end with a semicolon. The #include directive inserts the contents of a header file into the program, e.g. #include <iostream> makes "
  "cin and cout available, and #include <cmath> makes functions such as sqrt() and pow() available."),
 ("3.4", "easy", "What is a constant? How is a constant declared in C++?",
  "A constant is a named value that cannot be changed while the program runs. In C++ it is declared with the keyword const, e.g. "
  "const float PI = 3.14159; or with the #define directive, e.g. #define PI 3.14159. Any attempt to assign a new value to a const "
  "variable gives a compile-time error."),
], LONG=[
 ("3.2", "medium", "a",
  "(i) Explain the following features of object-oriented programming: class, object, inheritance and polymorphism.\n(ii) Write a C++ "
  "program that inputs the radius of a circle and displays its area and circumference.",
  "(i) Class: a user-defined type, a blueprint that describes the data members and member functions common to a group of objects, "
  "e.g. class Student.\nObject: an instance of a class that occupies memory and has its own values, e.g. Student s1;\nInheritance: a "
  "new (derived) class acquires the data and functions of an existing (base) class and can add its own, which allows reuse of code, "
  "e.g. class Car : public Vehicle.\nPolymorphism: one name, many forms — the same function name or operator works differently for "
  "different types, through function overloading, operator overloading or virtual functions.\n(ii)\n```\n#include <iostream>\n"
  "using namespace std;\n\nint main()\n{\n    const float PI = 3.14159;\n    float r, area, circum;\n    cout << \"Enter radius: \";\n"
  "    cin >> r;\n    area = PI * r * r;\n    circum = 2 * PI * r;\n    cout << \"Area = \" << area << endl;\n"
  "    cout << \"Circumference = \" << circum << endl;\n    return 0;\n}\n```"),
])

# ---------------------------------------------------------------- 4 Control Structures
U[4] = dict(MCQ=[
 ("4.2", "easy", "Which statement is most suitable for choosing one of many options based on the value of an integer expression?",
  ["switch", "for", "do-while", "continue"],
  "switch compares one expression with many case values."),
 ("4.3", "easy", "Which loop executes its body at least once even if the condition is false at the start?",
  ["do-while", "while", "for", "nested for"],
  "do-while tests its condition after the body has run."),
 ("4.3", "medium", "What is the output?\n```\nfor (int i = 1; i <= 10; i += 3)\n    cout << i << \" \";\n```",
  ["1 4 7 10", "1 4 7", "4 7 10", "1 3 6 9"],
  "i takes the values 1, 4, 7 and 10; at 13 the condition fails."),
 ("4.3", "medium", "How many times is Hi printed?\n```\nint i = 5;\nwhile (i > 0)\n{\n    cout << \"Hi\";\n    i -= 2;\n}\n```",
  ["3", "2", "5", "Infinite"],
  "The body runs for i = 5, 3 and 1; then i becomes -1 and the loop stops."),
 ("4.4", "easy", "Which statement skips the remaining statements of the current iteration and starts the next iteration of a loop?",
  ["continue", "break", "exit", "return"],
  "continue jumps to the next iteration; break leaves the loop."),
 ("4.2", "hard", "What is the output?\n```\nint n = 2;\nswitch (n)\n{\n    case 1: cout << \"A\";\n    case 2: cout << \"B\";\n"
  "    case 3: cout << \"C\"; break;\n    default: cout << \"D\";\n}\n```",
  ["BC", "B", "BCD", "ABC"],
  "Control enters at case 2 and falls through to case 3 because there is no break, then stops at break."),
], SHORT=[
 ("4.3", "easy", "Differentiate between the while loop and the do-while loop with syntax.",
  "The while loop tests its condition before each iteration, so its body may not run at all: while (condition) { statements; }. The "
  "do-while loop tests the condition after the body, so the body always runs at least once: do { statements; } while (condition); "
  "— note the semicolon after the do-while condition."),
 ("4.2", "medium", "What is the purpose of the break statement in a switch statement? What happens if it is omitted?",
  "break ends the switch statement after the statements of the matching case have been executed, and control moves to the statement "
  "after the switch. If break is omitted, control 'falls through' and the statements of all following cases (and default) are also "
  "executed until a break or the end of the switch is reached."),
 ("4.3", "medium", "Rewrite the following code using a for loop and write its output.\n```\nint i = 1;\nwhile (i <= 5)\n{\n"
  "    cout << i * i << \" \";\n    i++;\n}\n```",
  "```\nfor (int i = 1; i <= 5; i++)\n    cout << i * i << \" \";\n```\nOutput: 1 4 9 16 25"),
 ("4.4", "medium", "Write the output of the following code.\n```\nfor (int i = 1; i <= 4; i++)\n{\n    for (int j = 1; j <= i; j++)\n"
  "        cout << j;\n    cout << endl;\n}\n```",
  "The outer loop runs 4 times; in each row the inner loop prints 1 up to i.\nOutput:\n1\n12\n123\n1234"),
 ("4.1", "easy", "Write a C++ program that inputs an integer and displays whether it is even or odd.",
  "```\n#include <iostream>\nusing namespace std;\n\nint main()\n{\n    int n;\n    cout << \"Enter a number: \";\n    cin >> n;\n"
  "    if (n % 2 == 0)\n        cout << n << \" is even\";\n    else\n        cout << n << \" is odd\";\n    return 0;\n}\n```"),
], LONG=[
 ("4.1", "medium", "a",
  "(i) Explain the if-else-if statement with its syntax and a flowchart description.\n(ii) Write a C++ program that inputs the marks "
  "of a student (out of 100) and displays the grade: A+ for 80 and above, A for 70–79, B for 60–69, C for 50–59, D for 40–49 and F "
  "below 40.",
  "(i) The if-else-if (else-if ladder) statement is used to choose one of several blocks. Conditions are tested from the top; the "
  "block of the first true condition runs and the rest are skipped. If no condition is true, the final else block runs.\nSyntax:\n```\n"
  "if (condition1)\n    statement1;\nelse if (condition2)\n    statement2;\nelse\n    statementN;\n```\nIn a flowchart this is a chain "
  "of decision boxes: the 'false' arrow of each test leads to the next test, and every 'true' arrow leads to its own statement and then "
  "to the common exit.\n(ii)\n```\n#include <iostream>\nusing namespace std;\n\nint main()\n{\n    int marks;\n"
  "    cout << \"Enter marks: \";\n    cin >> marks;\n    if (marks < 0 || marks > 100)\n        cout << \"Invalid marks\";\n"
  "    else if (marks >= 80)\n        cout << \"Grade A+\";\n    else if (marks >= 70)\n        cout << \"Grade A\";\n"
  "    else if (marks >= 60)\n        cout << \"Grade B\";\n    else if (marks >= 50)\n        cout << \"Grade C\";\n"
  "    else if (marks >= 40)\n        cout << \"Grade D\";\n    else\n        cout << \"Grade F\";\n    return 0;\n}\n```"),
 ("4.4", "hard", "a",
  "(i) Differentiate between the break and continue statements with the help of examples.\n(ii) Write a C++ program that inputs a "
  "positive integer and displays its factorial using a for loop.",
  "(i) break ends the loop (or switch) immediately and control passes to the statement after the loop. continue skips the remaining "
  "statements of the current iteration and control goes to the next iteration (the condition / update of the loop).\nExample:\n```\n"
  "for (int i = 1; i <= 5; i++)\n{\n    if (i == 3) break;\n    cout << i << \" \";\n}\n```\nOutput: 1 2 (the loop stops at 3).\n```\n"
  "for (int i = 1; i <= 5; i++)\n{\n    if (i == 3) continue;\n    cout << i << \" \";\n}\n```\nOutput: 1 2 4 5 (only 3 is skipped).\n"
  "(ii)\n```\n#include <iostream>\nusing namespace std;\n\nint main()\n{\n    int n;\n    long long fact = 1;\n"
  "    cout << \"Enter a positive integer: \";\n    cin >> n;\n    for (int i = 1; i <= n; i++)\n        fact = fact * i;\n"
  "    cout << \"Factorial of \" << n << \" = \" << fact << endl;\n    return 0;\n}\n```\nFor example, input 5 gives 120."),
])

# ---------------------------------------------------------------- 5 Arrays and Strings
U[5] = dict(MCQ=[
 ("5.1", "easy", "The index of the first element of an array in C++ is:",
  ["0", "1", "-1", "Equal to the size of the array"],
  "C++ array indices start from 0."),
 ("5.2", "easy", "How many elements can be stored in the array int m[3][4];?",
  ["12", "7", "4", "3"],
  "A 3 × 4 array has 3 rows and 4 columns, i.e. 12 elements."),
 ("5.4", "easy", "Which function returns the length of a C-string?",
  ["strlen()", "strcat()", "strcpy()", "strcmp()"],
  "strlen() counts the characters before the null character."),
 ("5.3", "medium", "The array char name[10]; can hold a string of at most how many characters?",
  ["9", "10", "11", "8"],
  "One element is needed for the terminating null character '\\0'."),
 ("5.1", "medium", "What is the output?\n```\nint a[5] = {2, 4, 6, 8, 10};\nint s = 0;\nfor (int i = 0; i < 5; i += 2)\n    s += a[i];\ncout << s;\n```",
  ["18", "30", "12", "20"],
  "Elements at indices 0, 2 and 4 are added: 2 + 6 + 10 = 18."),
 ("5.4", "hard", "What value does strcmp(\"apple\", \"apple\") return?",
  ["0", "1", "-1", "5"],
  "strcmp() returns 0 when the two strings are identical."),
], SHORT=[
 ("5.1", "easy", "What is an array? How is a one-dimensional array declared and initialised in C++?",
  "An array is a collection of a fixed number of elements of the same data type stored in contiguous memory locations under one name; "
  "each element is accessed by its index. Declaration: data_type name[size]; e.g. int marks[5]; Initialisation: int marks[5] = {70, 85, "
  "60, 92, 78}; Here marks[0] is 70 and marks[4] is 78."),
 ("5.2", "medium", "Differentiate between a one-dimensional and a two-dimensional array.",
  "A one-dimensional array stores elements in a single row (a list) and uses one index, e.g. int a[5]; accessed as a[i]. A "
  "two-dimensional array stores elements in rows and columns (a table or matrix) and uses two indices, e.g. int b[3][4]; accessed as "
  "b[i][j], where i is the row and j the column. A 2-D array is usually processed with nested loops."),
 ("5.3", "medium", "What is the null character? Why is it important in C-strings?",
  "The null character '\\0' (ASCII value 0) marks the end of a string stored in a character array. Functions such as cout, strlen(), "
  "strcpy() and strcat() process characters until they reach '\\0', so without it they would not know where the string ends. "
  "Therefore the array must have one extra element for it, e.g. char s[6] = \"Hello\"; uses 6 bytes."),
 ("5.4", "medium", "Describe strcpy() and strcat() with one example each.",
  "Both are in the <cstring> header. strcpy(dest, src) copies the string src into dest, replacing its old contents: char a[20]; "
  "strcpy(a, \"Peshawar\"); now a holds \"Peshawar\". strcat(dest, src) appends src to the end of dest: char b[20] = \"Good\"; strcat(b, "
  "\" Day\"); now b holds \"Good Day\". In both cases dest must be large enough to hold the result."),
 ("5.3", "hard", "Write the output of the following code.\n```\nchar s[] = \"KHYBER\";\nfor (int i = 0; s[i] != '\\0'; i += 2)\n    cout << s[i];\n```",
  "The loop prints the characters at indices 0, 2 and 4: s[0] = 'K', s[2] = 'Y', s[4] = 'E'. At i = 6, s[6] is the null character, "
  "so the loop stops.\nOutput: KYE"),
], LONG=[
 ("5.1", "medium", "a",
  "(i) Explain the declaration, initialisation and accessing of elements of a one-dimensional array with examples.\n(ii) Write a C++ "
  "program that inputs 10 integers into an array and displays the largest number and the average of all the numbers.",
  "(i) Declaration: type name[size]; e.g. int a[10]; reserves 10 consecutive integers. Initialisation at declaration: int a[5] = {3, 8, "
  "1, 9, 4}; if fewer values are given, the rest become 0; if the size is omitted, int a[] = {1, 2, 3}; the compiler counts the values. "
  "Accessing: an element is used by its index from 0 to size−1, e.g. a[2] = 15; cout << a[0]; Loops are used to input or print all "
  "elements, e.g. for (int i = 0; i < 5; i++) cin >> a[i];\n(ii)\n```\n#include <iostream>\nusing namespace std;\n\nint main()\n{\n"
  "    int a[10], sum = 0;\n    for (int i = 0; i < 10; i++)\n    {\n        cout << \"Enter number \" << i + 1 << \": \";\n"
  "        cin >> a[i];\n        sum += a[i];\n    }\n    int large = a[0];\n    for (int i = 1; i < 10; i++)\n        if (a[i] > large)\n"
  "            large = a[i];\n    cout << \"Largest = \" << large << endl;\n    cout << \"Average = \" << sum / 10.0 << endl;\n    return 0;\n}\n```"),
 ("5.2", "hard", "a",
  "(i) Write a C++ program that inputs the elements of two 3 × 3 matrices and displays their sum.\n(ii) Explain any three string "
  "functions of the <cstring> header.",
  "(i)\n```\n#include <iostream>\nusing namespace std;\n\nint main()\n{\n    int a[3][3], b[3][3], c[3][3];\n"
  "    cout << \"Enter matrix A:\" << endl;\n    for (int i = 0; i < 3; i++)\n        for (int j = 0; j < 3; j++)\n            cin >> a[i][j];\n"
  "    cout << \"Enter matrix B:\" << endl;\n    for (int i = 0; i < 3; i++)\n        for (int j = 0; j < 3; j++)\n            cin >> b[i][j];\n"
  "    cout << \"Sum:\" << endl;\n    for (int i = 0; i < 3; i++)\n    {\n        for (int j = 0; j < 3; j++)\n        {\n"
  "            c[i][j] = a[i][j] + b[i][j];\n            cout << c[i][j] << \"\\t\";\n        }\n        cout << endl;\n    }\n"
  "    return 0;\n}\n```\n(ii) strlen(s): returns the number of characters in s, not counting '\\0'; strlen(\"Swat\") is 4.\n"
  "strcpy(d, s): copies string s into d; strcpy(d, \"Mardan\") makes d hold \"Mardan\".\nstrcat(d, s): joins s to the end of d; if d is "
  "\"Data\", strcat(d, \"base\") makes it \"Database\".\nstrcmp(s1, s2): compares two strings character by character and returns 0 if "
  "equal, a negative value if s1 comes first and a positive value if s1 comes after s2 in dictionary (ASCII) order.\n(Any three.)"),
])

# ---------------------------------------------------------------- 6 Functions
U[6] = dict(MCQ=[
 ("6.2", "easy", "A declaration that tells the compiler the name, return type and parameters of a function before it is used is called the:",
  ["Function prototype", "Function call", "Function body", "Return statement"],
  "The prototype declares the function's interface ahead of its use."),
 ("6.1", "easy", "Which return type is used for a function that does not return any value?",
  ["void", "int", "null", "empty"],
  "void means the function returns nothing."),
 ("6.3", "medium", "When arguments are passed by value, changes made to the parameters inside the function:",
  ["do not affect the original arguments", "change the original arguments", "cause a compile-time error", "are stored in a file"],
  "Pass by value gives the function copies, so the originals stay unchanged."),
 ("6.4", "easy", "A variable declared inside a function body is called a:",
  ["Local variable", "Global variable", "Static member", "Constant"],
  "It is local: visible only inside the function in which it is declared."),
 ("6.2", "medium", "What is the output?\n```\nint sq(int n)\n{\n    return n * n;\n}\nint main()\n{\n    cout << sq(3) + sq(2);\n    return 0;\n}\n```",
  ["13", "25", "10", "36"],
  "sq(3) = 9 and sq(2) = 4, so 9 + 4 = 13."),
 ("6.4", "hard", "What is the output?\n```\nint add(int a, int b = 10)\n{\n    return a + b;\n}\nint main()\n{\n"
  "    cout << add(5) << \" \" << add(5, 2);\n    return 0;\n}\n```",
  ["15 7", "5 7", "15 15", "7 15"],
  "add(5) uses the default b = 10 giving 15; add(5, 2) gives 7."),
], SHORT=[
 ("6.1", "easy", "Differentiate between built-in (library) functions and user-defined functions.",
  "Built-in functions are already written and stored in the C++ library; the programmer only includes the proper header and calls "
  "them, e.g. sqrt() and pow() from <cmath>, strlen() from <cstring>. User-defined functions are written by the programmer to perform a "
  "particular task of the program, e.g. a function sum() or isPrime(). The programmer must declare, define and call them."),
 ("6.2", "medium", "Explain the function prototype, function definition and function call with a short example.",
  "Prototype (declaration) tells the compiler the return type, name and parameter types, ending with a semicolon: int sum(int, int); "
  "Definition contains the header and the body that does the work: int sum(int a, int b) { return a + b; } Call executes the function "
  "by passing actual arguments: int s = sum(4, 6); here s becomes 10."),
 ("6.3", "medium", "Differentiate between passing arguments by value and by reference.",
  "In pass by value, copies of the actual arguments are given to the formal parameters, so changes inside the function do not affect "
  "the originals, e.g. void f(int x). In pass by reference, the parameter is an alias (another name) of the actual argument, declared "
  "with &, e.g. void f(int &x); changes made inside the function change the original variable. Pass by reference also avoids copying "
  "large data and lets a function give back more than one result."),
 ("6.4", "medium", "What is function overloading? Give an example.",
  "Function overloading means defining two or more functions with the same name but different parameter lists (different number or "
  "types of parameters). The compiler chooses the correct version from the arguments in the call. Example: int area(int side) { return "
  "side * side; } and int area(int l, int w) { return l * w; } — area(5) calls the first and area(4, 3) calls the second."),
 ("6.4", "hard", "Differentiate between local and global variables with an example.",
  "A local variable is declared inside a function or block; it can be used only there and exists only while that function runs. A "
  "global variable is declared outside all functions, usually at the top of the program; it can be used by every function and exists "
  "for the whole run. Example: int count = 0; (global) and inside main() int x = 5; (local to main). If a local variable has the same "
  "name as a global one, the local one hides it inside that block."),
], LONG=[
 ("6.3", "medium", "a",
  "(i) Explain passing arguments by value and by reference with the help of examples.\n(ii) Write a C++ program that uses a function "
  "swap() with reference parameters to exchange the values of two integers entered by the user.",
  "(i) Pass by value: the function receives copies of the arguments; changing them inside the function does not change the "
  "caller's variables.\n```\nvoid doubleIt(int x) { x = x * 2; }\n```\nIf n = 5 and doubleIt(n) is called, n is still 5.\nPass by reference: "
  "the parameter, declared with &, refers to the caller's own variable, so changes inside the function are made to the original.\n```\n"
  "void doubleIt(int &x) { x = x * 2; }\n```\nIf n = 5 and doubleIt(n) is called, n becomes 10. Reference is used to return more than one "
  "value and to avoid copying large objects.\n(ii)\n```\n#include <iostream>\nusing namespace std;\n\nvoid swap(int &a, int &b)\n{\n"
  "    int temp = a;\n    a = b;\n    b = temp;\n}\n\nint main()\n{\n    int x, y;\n    cout << \"Enter two numbers: \";\n    cin >> x >> y;\n"
  "    cout << \"Before swap: x = \" << x << \", y = \" << y << endl;\n    swap(x, y);\n"
  "    cout << \"After swap: x = \" << x << \", y = \" << y << endl;\n    return 0;\n}\n```"),
 ("6.2", "hard", "a",
  "(i) What is a user-defined function? Write its general syntax.\n(ii) Write a C++ program with a function isPrime() that returns true if "
  "its argument is a prime number, and use it to display all prime numbers from 1 to 50.",
  "(i) A user-defined function is a named block of code written by the programmer to do a specific task; it can be called many times, "
  "which avoids repetition, makes the program modular and easier to test. General syntax:\n```\nreturn_type function_name(parameter_list)\n"
  "{\n    statements;\n    return value;\n}\n```\nA prototype return_type function_name(parameter types); is written before main() if the "
  "function is defined after main().\n(ii)\n```\n#include <iostream>\nusing namespace std;\n\nbool isPrime(int n);\n\nint main()\n{\n"
  "    for (int i = 1; i <= 50; i++)\n        if (isPrime(i))\n            cout << i << \" \";\n    cout << endl;\n    return 0;\n}\n\n"
  "bool isPrime(int n)\n{\n    if (n < 2)\n        return false;\n    for (int d = 2; d * d <= n; d++)\n        if (n % d == 0)\n"
  "            return false;\n    return true;\n}\n```\nOutput: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47"),
])

# ---------------------------------------------------------------- 7 Pointers
U[7] = dict(MCQ=[
 ("7.1", "easy", "A pointer is a variable that stores:",
  ["The memory address of another variable", "A constant value only", "The name of a variable", "A string of characters"],
  "A pointer holds an address in memory."),
 ("7.1", "easy", "Which operator gives the memory address of a variable?",
  ["&", "*", "#", "%"],
  "The address-of operator & returns a variable's address."),
 ("7.2", "medium", "If int x = 25; int *p = &x; then the value of *p is:",
  ["25", "The address of x", "The address of p", "0"],
  "*p dereferences p and gives the value stored in x."),
 ("7.2", "medium", "Which is the correct declaration of a pointer to a float?",
  ["float *ptr;", "float ptr*;", "*float ptr;", "pointer float ptr;"],
  "A pointer is declared by writing * before its name: type *name;"),
 ("7.3", "medium", "What is the output?\n```\nint a[] = {10, 20, 30, 40};\nint *p = a;\np += 2;\ncout << *p;\n```",
  ["30", "20", "40", "12"],
  "p first points to a[0]; after p += 2 it points to a[2], which is 30."),
 ("7.3", "hard", "An int pointer p holds the address 1000. If an int takes 4 bytes, what address does p + 1 hold?",
  ["1004", "1001", "1002", "1008"],
  "Pointer arithmetic moves by the size of the pointed type: 1000 + 1 × 4 = 1004."),
], SHORT=[
 ("7.1", "easy", "What is a pointer? How is a pointer declared and initialised?",
  "A pointer is a variable that holds the memory address of another variable. It is declared with * before its name: int *p; and "
  "initialised with the address of a variable of the same type using &: int x = 10; int *p = &x; Now p points to x and *p gives 10. A "
  "pointer that points nowhere should be set to nullptr (or NULL)."),
 ("7.2", "medium", "Differentiate between the & and * operators used with pointers.",
  "& is the address-of operator: placed before a variable, it gives the variable's memory address, e.g. p = &x;. * is the "
  "dereference (indirection) operator: placed before a pointer, it gives or changes the value stored at the address held by the "
  "pointer, e.g. cout << *p; or *p = 20;. In a declaration such as int *p; the * only shows that p is a pointer."),
 ("7.2", "hard", "Write the output of the following code with reasons.\n```\nint x = 5;\nint *p = &x;\n*p = *p + 3;\nx = x * 2;\ncout << x << \" \" << *p;\n```",
  "p points to x. *p = *p + 3 changes x to 8. x = x * 2 makes x 16. Since *p is the same memory as x, it is also 16.\nOutput: 16 16"),
 ("7.3", "medium", "Explain the relationship between arrays and pointers.",
  "The name of an array acts as a constant pointer to its first element, so for int a[5]; a is the same as &a[0]. If int *p = a; then "
  "*(p + i) is the same as a[i], and p++ moves to the next element because pointer arithmetic adds the size of the element type. Thus "
  "array elements can be accessed either with indices or with pointers; however, the array name itself cannot be changed (a++ is not "
  "allowed)."),
], LONG=[
 ("7.4", "medium", "a",
  "(i) Explain the declaration, initialisation and dereferencing of pointers with an example.\n(ii) Write a C++ program that swaps two "
  "numbers entered by the user using a function whose parameters are pointers.",
  "(i) Declaration: type *name; e.g. int *p; declares p as a pointer to int.\nInitialisation: a pointer is given the address of a variable "
  "of the same type with &: int n = 50; p = &n; (or int *p = &n;). A pointer not yet in use is set to nullptr.\nDereferencing: *p gives "
  "the value at the stored address; cout << *p; prints 50 and *p = 70; changes n to 70.\n(ii)\n```\n#include <iostream>\n"
  "using namespace std;\n\nvoid swapNum(int *a, int *b)\n{\n    int temp = *a;\n    *a = *b;\n    *b = temp;\n}\n\nint main()\n{\n"
  "    int x, y;\n    cout << \"Enter two numbers: \";\n    cin >> x >> y;\n    swapNum(&x, &y);\n"
  "    cout << \"After swap: x = \" << x << \", y = \" << y << endl;\n    return 0;\n}\n```\nThe addresses of x and y are passed, so the "
  "function changes the original variables."),
 ("7.3", "hard", "a",
  "(i) What is pointer arithmetic? Explain with an example.\n(ii) Write a C++ program that uses a pointer to display the elements of an "
  "integer array of five elements and their sum.",
  "(i) Pointer arithmetic means adding an integer to or subtracting an integer from a pointer, or incrementing/decrementing it (p++, "
  "p--, p + n, p - n), and subtracting two pointers to the same array. When n is added, the address moves by n × (size of the pointed "
  "type), so the pointer moves to the nth next element. Example: int a[3] = {5, 10, 15}; int *p = a; p++; now p points to a[1] and *p is "
  "10; if a starts at address 2000 and int is 4 bytes, p now holds 2004.\n(ii)\n```\n#include <iostream>\nusing namespace std;\n\n"
  "int main()\n{\n    int a[5] = {12, 7, 25, 3, 18};\n    int *p = a;\n    int sum = 0;\n    for (int i = 0; i < 5; i++)\n    {\n"
  "        cout << *(p + i) << \" \";\n        sum += *(p + i);\n    }\n    cout << endl << \"Sum = \" << sum << endl;\n    return 0;\n}\n```\n"
  "Output:\n12 7 25 3 18\nSum = 65"),
])

# ---------------------------------------------------------------- 8 Objects and Classes
U[8] = dict(MCQ=[
 ("8.1", "easy", "An instance of a class is called a(n):",
  ["Object", "Member", "Header", "Keyword"],
  "An object is a variable of a class type."),
 ("8.2", "medium", "By default, the members of a class in C++ are:",
  ["private", "public", "protected", "static"],
  "Class members are private unless an access specifier says otherwise."),
 ("8.3", "easy", "A constructor has the same name as its:",
  ["Class", "Object", "Header file", "main() function"],
  "A constructor is named after its class and has no return type."),
 ("8.3", "easy", "Which symbol is written before the name of a destructor?",
  ["~", "!", "#", "&"],
  "A destructor is written as ~ClassName()."),
 ("8.4", "medium", "In the declaration class B : public A, class A is called the:",
  ["Base class", "Derived class", "Friend class", "Member class"],
  "B is derived from A, so A is the base (parent) class."),
 ("8.2", "hard", "Members declared as protected in a class can be accessed by:",
  ["Member functions of the class and of its derived classes", "Any function in the program", "Only the main() function",
   "Only objects of unrelated classes"],
  "protected members are hidden from outside code but available to derived classes."),
], SHORT=[
 ("8.1", "easy", "Differentiate between a class and an object.",
  "A class is a user-defined type or blueprint that defines data members and member functions; it is only a description and takes no "
  "memory for data by itself, e.g. class Car. An object is an instance of a class created from that blueprint; it occupies memory and "
  "has its own values of the data members, e.g. Car c1, c2;. Many objects can be made from one class."),
 ("8.2", "medium", "What are access specifiers? Explain private and public.",
  "Access specifiers control which parts of a program can use the members of a class; C++ has private, public and protected. private "
  "members can be used only by the member functions (and friends) of the same class, which hides the data (default in a class). public "
  "members can be used from anywhere in the program through an object, e.g. obj.show(); usually the data is kept private and the "
  "functions that work on it public."),
 ("8.3", "medium", "Differentiate between a constructor and a destructor.",
  "A constructor is a special member function with the same name as the class that runs automatically when an object is created; it "
  "initialises the object, has no return type, can take parameters and can be overloaded. A destructor has the class name preceded by ~, "
  "runs automatically when the object is destroyed (goes out of scope), releases resources, takes no parameters, has no return type and "
  "cannot be overloaded — a class has only one destructor."),
 ("8.4", "medium", "What is inheritance? Name its types.",
  "Inheritance is the process by which a new class (derived/child class) acquires the data members and member functions of an existing "
  "class (base/parent class) and can add its own members, which promotes reuse of code. Types: single (one base, one derived), multiple "
  "(one derived from two or more bases), multilevel (A → B → C), hierarchical (many derived from one base) and hybrid (a combination)."),
], LONG=[
 ("8.3", "medium", "a",
  "(i) What are constructors and destructors? Write their characteristics.\n(ii) Write a C++ program that defines a class Rectangle with "
  "private data members length and width, a parameterised constructor and a member function area(). Create an object and display its area.",
  "(i) A constructor is a special member function that is called automatically when an object is created and is used to initialise it. "
  "Characteristics: same name as the class; no return type, not even void; normally declared public; can have parameters (default, "
  "parameterised, copy constructors) and can be overloaded.\nA destructor is a special member function called automatically when an "
  "object is destroyed, to free resources. Characteristics: same name as the class preceded by ~; no return type and no parameters; "
  "cannot be overloaded, so only one per class; called in reverse order of creation.\n(ii)\n```\n#include <iostream>\n"
  "using namespace std;\n\nclass Rectangle\n{\nprivate:\n    float length, width;\npublic:\n    Rectangle(float l, float w)\n    {\n"
  "        length = l;\n        width = w;\n    }\n    float area()\n    {\n        return length * width;\n    }\n};\n\nint main()\n{\n"
  "    Rectangle r(8.5, 4);\n    cout << \"Area = \" << r.area() << endl;\n    return 0;\n}\n```\nOutput: Area = 34"),
 ("8.4", "hard", "a",
  "(i) What is inheritance? Explain single and multilevel inheritance.\n(ii) Write a C++ program in which a class Person (name, age) is "
  "the base class and a class Student (roll number) is derived from it publicly. Input and display the data of one student.",
  "(i) Inheritance lets a derived class acquire the members of a base class and add new ones, so existing code is reused and a "
  "hierarchy of classes is formed. Single inheritance: one derived class from one base class, e.g. class Student : public Person. "
  "Multilevel inheritance: a class is derived from a class that is itself derived, e.g. Person → Student → GraduateStudent; the last "
  "class gets the members of both classes above it.\n(ii)\n```\n#include <iostream>\n#include <string>\nusing namespace std;\n\n"
  "class Person\n{\nprotected:\n    string name;\n    int age;\npublic:\n    void getPerson()\n    {\n        cout << \"Enter name: \";\n"
  "        getline(cin, name);\n        cout << \"Enter age: \";\n        cin >> age;\n    }\n    void showPerson()\n    {\n"
  "        cout << \"Name: \" << name << endl << \"Age: \" << age << endl;\n    }\n};\n\nclass Student : public Person\n{\nprivate:\n"
  "    int roll;\npublic:\n    void getStudent()\n    {\n        getPerson();\n        cout << \"Enter roll number: \";\n"
  "        cin >> roll;\n    }\n    void showStudent()\n    {\n        showPerson();\n        cout << \"Roll No: \" << roll << endl;\n"
  "    }\n};\n\nint main()\n{\n    Student s;\n    s.getStudent();\n    s.showStudent();\n    return 0;\n}\n```"),
])

# ---------------------------------------------------------------- 9 File Handling
U[9] = dict(MCQ=[
 ("9.1", "easy", "Which header file is needed for file handling in C++?",
  ["fstream", "cmath", "cstring", "iomanip"],
  "fstream declares ifstream, ofstream and fstream."),
 ("9.2", "easy", "Which class is used to create a file and write data to it?",
  ["ofstream", "ifstream", "istream", "string"],
  "ofstream (output file stream) writes data to files."),
 ("9.2", "medium", "Which file mode adds new data at the end of an existing file?",
  ["ios::app", "ios::in", "ios::trunc", "ios::binary"],
  "ios::app (append) writes every output at the end of the file."),
 ("9.1", "easy", "A file that stores data as readable characters arranged in lines is called a:",
  ["Text file", "Binary file", "Executable file", "Object file"],
  "A text file holds characters that can be read in any text editor."),
 ("9.3", "medium", "Which function returns true when the end of a file has been reached while reading?",
  ["eof()", "close()", "open()", "put()"],
  "eof() reports the end-of-file condition."),
 ("9.2", "hard", "If an existing file is opened with ofstream in the ios::out mode, what happens to its old contents?",
  ["They are erased", "New data is added after them", "An error occurs", "The file opens as read-only"],
  "ios::out alone truncates an existing file to zero length."),
], SHORT=[
 ("9.1", "easy", "What is a stream? Name the stream classes used for file handling in C++.",
  "A stream is a flow (sequence) of bytes between a program and a device or file; data flows into the program through an input stream "
  "and out through an output stream. The file stream classes, declared in <fstream>, are ifstream (for reading from files), ofstream "
  "(for writing to files) and fstream (for both reading and writing)."),
 ("9.1", "medium", "Differentiate between a text file and a binary file.",
  "A text file stores data as a sequence of readable characters arranged in lines ending with a newline; it can be opened in any text "
  "editor, and numbers are stored as digits, e.g. 1234 as four characters. A binary file stores data in the same binary form as in "
  "memory, so it is not readable in a text editor; it is usually smaller and faster to read and write, and is opened with ios::binary."),
 ("9.2", "medium", "Explain the open() and close() functions with an example. Why should a file be closed?",
  "open() connects a file stream object to a file on disk in a given mode, e.g. ofstream out; out.open(\"marks.txt\", ios::app);. "
  "close() breaks this connection: out.close();. A file should be closed so that data still in the buffer is written to the disk, the "
  "file is released for other programs and system resources are freed."),
 ("9.2", "hard", "What are file opening modes? Explain any three.",
  "File modes tell how a file is to be opened; they are given as the second argument of open() or of the constructor and can be "
  "combined with |. ios::in opens a file for reading; ios::out opens it for writing and erases old contents (creates it if it does not "
  "exist); ios::app opens for writing and adds data at the end; ios::ate moves to the end on opening; ios::trunc erases the contents; "
  "ios::binary opens in binary mode."),
], LONG=[
 ("9.3", "medium", "a",
  "(i) Write the steps needed to write data to a file in C++.\n(ii) Write a C++ program that inputs the names of five students from the "
  "user and writes them, one per line, into a file named students.txt.",
  "(i) Steps: 1. Include the <fstream> header. 2. Create an ofstream (or fstream) object. 3. Open the file with open() or the "
  "constructor, giving the file name and mode (ios::out or ios::app). 4. Check that the file opened, with is_open() or if (!out). 5. "
  "Write data with the insertion operator << (or put()). 6. Close the file with close().\n(ii)\n```\n#include <iostream>\n#include <fstream>\n"
  "#include <string>\nusing namespace std;\n\nint main()\n{\n    ofstream out(\"students.txt\");\n    if (!out)\n    {\n"
  "        cout << \"File could not be opened\" << endl;\n        return 1;\n    }\n    string name;\n    for (int i = 1; i <= 5; i++)\n"
  "    {\n        cout << \"Enter name of student \" << i << \": \";\n        getline(cin, name);\n        out << name << endl;\n    }\n"
  "    out.close();\n    cout << \"Names saved in students.txt\" << endl;\n    return 0;\n}\n```"),
 ("9.3", "hard", "a",
  "(i) Explain the use of the is_open(), getline() and eof() functions in file handling.\n(ii) Write a C++ program that reads a text file "
  "data.txt line by line, displays each line on the screen and finally displays the number of lines in the file.",
  "(i) is_open() returns true if the stream object is connected to an open file; it is used to check that opening succeeded, e.g. if "
  "(!in.is_open()). getline(in, str) reads a complete line, including spaces, from the stream in into the string str and removes the "
  "newline; it returns the stream, which becomes false when no more lines can be read. eof() returns true after a read has reached the "
  "end of the file, so it is used to detect the end of input.\n(ii)\n```\n#include <iostream>\n#include <fstream>\n#include <string>\n"
  "using namespace std;\n\nint main()\n{\n    ifstream in(\"data.txt\");\n    if (!in.is_open())\n    {\n"
  "        cout << \"Cannot open data.txt\" << endl;\n        return 1;\n    }\n    string line;\n    int count = 0;\n"
  "    while (getline(in, line))\n    {\n        cout << line << endl;\n        count++;\n    }\n    in.close();\n"
  "    cout << \"Number of lines = \" << count << endl;\n    return 0;\n}\n```"),
])
