# -*- coding: utf-8 -*-
"""Balochistan Computer Science 10 (BBISE SSC-II, current course) — English only, like the BBISE paper.
The BTBB book itself could not be found online (Dec 2026), so the seven topic groups follow what the BBISE
2022-2024 annual papers actually ask: problem solving, C programming, input/output, selection, loops,
logic gates and the World Wide Web. Questions written by PaperBank in our own words.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT / SYM / LONG: (sec, diff, q, ans).
SYM = the 1-mark "meaning of the symbol / escape sequence" items of Q1(b)."""

U = {}

# ───────── 1: Problem Solving ─────────
U[1] = dict(MCQ=[
 ("1.3", "easy", "What is represented by an oval in a flowchart?", ["Start/Stop", "Processing", "Decision", "Input/Output"], "An oval (terminal) marks the start or end of a flowchart."),
 ("1.3", "easy", "Which symbol is used for processing in a flowchart?", ["Rectangle", "Parallelogram", "Diamond", "Oval"], "A rectangle shows a processing step such as a calculation."),
 ("1.3", "easy", "What is represented by a parallelogram in a flowchart?", ["Input/Output", "Processing", "Start/Stop", "Decision"], "A parallelogram shows reading input or printing output."),
 ("1.3", "medium", "Which flowchart symbol is used to take a decision?", ["Diamond", "Rectangle", "Oval", "Small circle"], "A diamond has one entry and two exits (yes / no)."),
 ("1.3", "medium", "What is represented by a small circle in a flowchart?", ["Connector", "Processing", "Start/Stop", "Decision"], "A small circle joins parts of a flowchart, e.g. across pages."),
 ("1.2", "easy", "A step-by-step procedure to solve a problem is called:", ["Algorithm", "Flowchart", "Program", "Compiler"], "An algorithm is a finite list of steps that solves a problem."),
 ("1.1", "medium", "The first step of problem solving is to:", ["Define the problem", "Write the program", "Test the program", "Draw the flowchart"], "A problem must be understood and defined before it can be solved."),
 ("1.2", "medium", "The pictorial (graphical) form of an algorithm is called a:", ["Flowchart", "Pseudocode", "Program", "Table"], "A flowchart shows an algorithm with standard symbols."),
], SHORT=[
 ("1.3", "easy", "What is a flowchart?", "A flowchart is a diagram that shows the steps of an algorithm in order using standard symbols (oval, parallelogram, rectangle, diamond) joined by arrows."),
 ("1.2", "easy", "Define an algorithm.", "An algorithm is a finite, step-by-step set of clear instructions for solving a problem; each step is precise and the steps end after a finite time."),
 ("1.1", "medium", "Name the steps involved in problem solving.", "Define the problem, analyse it, plan the solution (choose and design a method, e.g. an algorithm), carry out (implement) the solution, and review / test the result."),
 ("1.3", "medium", "Name any four flowchart symbols and their use.", "Oval: start / stop; parallelogram: input / output; rectangle: processing; diamond: decision. (Arrows show the flow; a small circle is a connector.)"),
 ("1.2", "medium", "Write any two characteristics of a good algorithm.", "It must be precise and unambiguous (each step is clear), and it must be finite (it ends after a limited number of steps); it should also take input and give the required output."),
 ("1.3", "medium", "Give any two advantages of a flowchart.", "A flowchart shows the logic of a solution clearly so it is easy to understand and explain, and it helps in finding errors and in writing the program."),
], LONG=[
 ("1.1", "medium", "Describe the steps involved in problem solving.", "1. Define the problem: understand exactly what is required. 2. Analyse the problem: identify the input, the required output and the processing needed. 3. Plan the solution: think of possible ways, choose the best one and design it as an algorithm or flowchart. 4. Carry out the solution: follow the plan / write the program. 5. Review (evaluate) the solution: test it with sample data, check that it gives correct results and improve it if needed."),
 ("1.2", "medium", "Write an algorithm to calculate the area of a rectangle for a given length and breadth.", "Step 1: Start. Step 2: Input length L. Step 3: Input breadth B. Step 4: Area = L × B. Step 5: Print Area. Step 6: Stop."),
 ("1.2", "medium", "Write an algorithm to find whether a given number is even or odd.", "Step 1: Start. Step 2: Input N. Step 3: If N mod 2 = 0 then print \"Even\", else print \"Odd\". Step 4: Stop."),
 ("1.3", "hard", "Draw a flowchart to find the larger of two numbers. Also explain the symbols used.", "Oval (Start) → parallelogram (Input A, B) → diamond (Is A > B?) — Yes: parallelogram (Print A); No: parallelogram (Print B) → oval (Stop). Symbols: oval = start / stop, parallelogram = input / output, diamond = decision with yes / no exits, arrows = direction of flow."),
 ("1.2", "medium", "What is an algorithm? Write an algorithm to find the sum and average of three numbers.", "An algorithm is a finite step-by-step procedure to solve a problem. Step 1: Start. Step 2: Input A, B, C. Step 3: Sum = A + B + C. Step 4: Avg = Sum / 3. Step 5: Print Sum, Avg. Step 6: Stop."),
])

# ───────── 2: Programming in C ─────────
U[2] = dict(MCQ=[
 ("2.3", "easy", "What defines the rules of valid statements in programming?", ["Syntax", "Semantics", "Compiler", "Interpreter"], "Syntax is the set of grammar rules of a programming language."),
 ("2.3", "medium", "The meaning of a valid statement in a program is called its:", ["Semantics", "Syntax", "Comment", "Header"], "Semantics is what a correct statement means / does."),
 ("2.5", "easy", "Which character terminates a C statement?", ["Semicolon", "Colon", "Period", "Comma"], "Every C statement ends with ;"),
 ("2.4", "medium", "How many bytes are set aside by the compiler for a variable of type float?", ["4", "2", "3", "5"], "A float occupies 4 bytes."),
 ("2.4", "medium", "Which of the following is a valid variable name in C?", ["total_marks", "2total", "total marks", "float"], "A name may contain letters, digits and _, must not start with a digit, contain spaces or be a keyword."),
 ("2.1", "easy", "A set of instructions given to a computer to solve a problem is called a:", ["Program", "Flowchart", "Algorithm", "Truth table"], "A computer program is a sequence of instructions in a programming language."),
 ("2.1", "medium", "Which of the following is a high-level language?", ["Java", "Machine language", "Assembly language", "Binary code"], "Java, C and Visual Basic are high-level (English-like) languages."),
 ("2.2", "medium", "Which software translates a whole C program into machine code at once?", ["Compiler", "Interpreter", "Assembler", "Linker"], "A compiler translates the whole source program before it runs."),
 ("2.5", "medium", "Which header file is needed for printf() and scanf()?", ["stdio.h", "math.h", "conio.h", "string.h"], "stdio.h declares the standard input / output functions."),
 ("2.4", "medium", "Which data type is used to store a single character in C?", ["char", "int", "float", "double"], "char stores one character."),
], SHORT=[
 ("2.1", "easy", "Define the computer.", "A computer is an electronic machine that takes data as input, processes it according to a set of instructions (program) and gives results as output; it can also store data and instructions."),
 ("2.1", "easy", "Define computer program.", "A computer program is a set of instructions written in a programming language that tells the computer how to perform a task or solve a problem."),
 ("2.3", "medium", "Differentiate between syntax and semantics.", "Syntax is the set of rules for writing statements correctly in a language (grammar); semantics is the meaning of a correct statement — what it does. A statement can be syntactically right but give a wrong (semantic) result."),
 ("2.5", "easy", "Why are comments used in programs?", "Comments explain the code to the reader (purpose of statements, author, date). The compiler ignores them; in C they are written as /* ... */ or // ..."),
 ("2.4", "medium", "What is a variable? Give an example.", "A variable is a named memory location whose value can change while the program runs, e.g. int marks; declares a variable marks of type int."),
 ("2.4", "medium", "What is a constant? Name its types.", "A constant is a value that does not change during program execution. Types: numeric constants (integer and real / floating-point) and character constants (single character and string)."),
 ("2.2", "medium", "What is an IDE?", "An Integrated Development Environment is software that provides all tools to write, edit, compile, link, run and debug a program in one place, e.g. Turbo C++ / Code::Blocks for C."),
 ("2.1", "medium", "Differentiate between a compiler and an interpreter.", "A compiler translates the whole program into machine code at once and then reports errors; an interpreter translates and executes one statement at a time and stops at the first error."),
 ("2.4", "medium", "Name the basic data types of C.", "int (whole numbers), float (real numbers), double (larger / more precise real numbers) and char (single characters)."),
 ("2.1", "medium", "What is a high-level language? Give two examples.", "A high-level language is close to human (English-like) language and is independent of the machine, so it is easy to learn and use; e.g. C, Java, Visual Basic, Python."),
], LONG=[
 ("2.2", "medium", "What is the C language IDE? Explain its modules in detail.", "The IDE of C (e.g. Turbo C) is a single environment with all tools to develop a program. Its main modules: Text editor — used to type and edit the source program and save it as a .c file. Compiler — translates the source program into object code and reports syntax errors. Linker — joins the object code with library functions to make an executable (.exe) file. Loader — loads the executable into memory for execution. Debugger — helps to find and remove logical / run-time errors by running the program step by step and watching variables."),
 ("2.4", "medium", "What are the rules for specifying a variable name in C language?", "1. A name may contain letters (A-Z, a-z), digits (0-9) and the underscore _. 2. It must begin with a letter or an underscore, not a digit. 3. Blank spaces are not allowed. 4. Special characters such as #, $, %, @ are not allowed. 5. A reserved word (keyword) such as int, float, if cannot be used. 6. C is case-sensitive: Marks and marks are different. 7. The name should be meaningful, and only the first 31 characters are significant. Examples: valid — total_marks, avg1; invalid — 1avg, total marks, float."),
 ("2.1", "medium", "What is a high-level language? Describe Visual Basic and Java high-level languages.", "A high-level language uses English-like words and mathematical symbols, is machine-independent and must be translated (compiled / interpreted) into machine code. Visual Basic: developed by Microsoft; an event-driven, visual programming language used to build Windows applications by drawing forms and controls and writing code for events. Java: developed by Sun Microsystems (James Gosling); an object-oriented, platform-independent language — its compiled bytecode runs on any machine with the Java Virtual Machine; used for web, mobile (Android) and desktop applications."),
 ("2.4", "medium", "What are data types? Describe the basic data types of C with examples.", "A data type tells the compiler the kind of value a variable can hold and how much memory it needs. int: whole numbers, e.g. int age = 15; float: real numbers with a decimal point, 4 bytes, e.g. float avg = 72.5; double: real numbers with greater range and precision, e.g. double d = 3.14159265; char: a single character, 1 byte, e.g. char grade = 'A';"),
 ("2.5", "medium", "Describe the structure of a C program with an example.", "A C program has: 1. Preprocessor directives, e.g. #include <stdio.h> to include header files. 2. The main() function, where execution starts. 3. The body of main between { and }, containing declarations and statements, each ending with ;. Example:\n```\n#include <stdio.h>\nvoid main()\n{\n    printf(\"Hello\");\n}\n```"),
])

# ───────── 3: Input / Output Handling ─────────
U[3] = dict(MCQ=[
 ("3.4", "easy", "Which of the following is an arithmetic operator?", ["%", "<=", "&&", "+="], "% (remainder) is an arithmetic operator."),
 ("3.4", "easy", "Which of the following is an increment operator?", ["++", "+", "+=", "=+"], "++ increases a variable by 1."),
 ("3.1", "medium", "Which format specifier is used to print an integer?", ["%d", "%f", "%c", "%s"], "%d is for int."),
 ("3.2", "medium", "Which function is used to get input from the keyboard in C?", ["scanf()", "printf()", "main()", "clrscr()"], "scanf() reads formatted input."),
 ("3.3", "medium", "Which escape sequence moves the cursor to a new line?", ["\\n", "\\t", "\\a", "\\b"], "\\n is newline."),
 ("3.4", "medium", "The value of 17 % 5 is:", ["2", "3", "3.4", "5"], "17 = 5 × 3 + 2, so the remainder is 2."),
 ("3.4", "medium", "Which of the following is a relational operator?", ["<=", "&&", "%", "++"], "<= compares two values."),
 ("3.4", "medium", "Which is the logical AND operator in C?", ["&&", "||", "!", "&"], "&& is logical AND."),
], SHORT=[
 ("3.1", "easy", "What is the purpose of printf() function? Explain with an example.", "printf() displays text and values on the screen in a given format, e.g. printf(\"Sum = %d\", sum); prints Sum = followed by the value of sum."),
 ("3.2", "medium", "Differentiate between printf() and scanf() functions.", "printf() is an output function that displays data on the screen; scanf() is an input function that reads data from the keyboard into variables (using & before variable names), e.g. scanf(\"%d\", &n);"),
 ("3.3", "medium", "Why is an escape sequence used? Explain with examples.", "An escape sequence is a backslash followed by a character used inside printf() to give special output that cannot be typed directly, e.g. \\n (new line), \\t (tab), \\a (beep)."),
 ("3.1", "medium", "What is a format specifier? Give two examples.", "A format specifier tells printf() / scanf() the type of data to print or read; it begins with %, e.g. %d for int, %f for float, %c for char."),
 ("3.4", "medium", "What is the difference between = and == operators?", "= is the assignment operator; it stores a value in a variable (a = 5). == is a relational operator; it compares two values and gives true or false (a == 5)."),
 ("3.4", "medium", "What are arithmetic operators? Name them.", "Operators that perform calculations: + addition, - subtraction, * multiplication, / division and % remainder (modulus)."),
], SYM=[
 ("3.3", "easy", "\\a", "Alert (bell / beep)."),
 ("3.3", "easy", "\\b", "Backspace: moves the cursor one place back."),
 ("3.3", "easy", "\\n", "New line: moves the cursor to the start of the next line."),
 ("3.3", "easy", "\\r", "Carriage return: moves the cursor to the start of the same line."),
 ("3.3", "easy", "\\t", "Horizontal tab: moves the cursor to the next tab stop."),
 ("3.3", "easy", "\\\\", "Prints a backslash \\."),
 ("3.3", "easy", "\\\"", "Prints a double quotation mark."),
 ("3.3", "easy", "\\'", "Prints a single quotation mark."),
 ("3.3", "medium", "~", "Tilde: bitwise NOT (complement) operator."),
 ("3.3", "medium", "!", "Logical NOT operator."),
 ("3.3", "medium", "#", "Hash: starts a preprocessor directive, e.g. #include."),
 ("3.3", "medium", "%", "Modulus (remainder) operator; also starts a format specifier such as %d."),
 ("3.3", "medium", "&", "Address-of operator (used in scanf); also bitwise AND."),
 ("3.3", "medium", ";", "Semicolon: terminates a statement."),
], LONG=[
 ("3.1", "medium", "Write a program that reads three numbers and prints their sum, product and average.", "```\n#include <stdio.h>\nvoid main()\n{\n    float a, b, c, sum, product, avg;\n    printf(\"Enter three numbers: \");\n    scanf(\"%f %f %f\", &a, &b, &c);\n    sum = a + b + c;\n    product = a * b * c;\n    avg = sum / 3;\n    printf(\"Sum = %f\\n\", sum);\n    printf(\"Product = %f\\n\", product);\n    printf(\"Average = %f\", avg);\n}\n```"),
 ("3.4", "medium", "What are operators? Explain arithmetic, relational and logical operators of C with examples.", "Operators are symbols that perform operations on data. Arithmetic: + - * / % do calculations, e.g. 7 % 2 = 1. Relational: < > <= >= == != compare two values and give true (1) or false (0), e.g. a > b. Logical: && (AND), || (OR), ! (NOT) combine or reverse conditions, e.g. (a > 0 && b > 0) is true only if both are true."),
 ("3.3", "medium", "What are escape sequences? Explain any five with examples.", "An escape sequence is a backslash \\ followed by a character, used in printf() for special output. \\n — new line: printf(\"A\\nB\"); prints A and B on separate lines. \\t — tab. \\a — alert / beep. \\b — backspace. \\r — carriage return to the start of the line. \\\\ — prints a backslash. \\\" — prints a double quote."),
 ("3.1", "medium", "Write a program that reads the radius of a circle and prints its area.", "```\n#include <stdio.h>\nvoid main()\n{\n    float r, area;\n    printf(\"Enter radius: \");\n    scanf(\"%f\", &r);\n    area = 3.14 * r * r;\n    printf(\"Area = %f\", area);\n}\n```"),
])

# ───────── 4: Control Structures ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "For which purpose is the if structure used in programming?", ["Selection", "Repetition", "Sequence", "Input of data"], "if selects which statements to run."),
 ("4.2", "medium", "In an if-else statement, the else part runs when the condition is:", ["False", "True", "Zero or true", "Missing"], "else runs only when the condition is false."),
 ("4.3", "medium", "Which keyword is used to leave a switch statement?", ["break", "exit", "stop", "end"], "break ends the switch."),
 ("4.1", "medium", "A condition in an if statement is written using:", ["Relational / logical operators", "Escape sequences", "Format specifiers", "Comments"], "Conditions compare values with relational and logical operators."),
], SHORT=[
 ("4.2", "medium", "Differentiate between if and if-else selection structures.", "if runs a block only when its condition is true and does nothing otherwise; if-else runs one block when the condition is true and another block (else) when it is false."),
 ("4.1", "easy", "What is a control structure? Name its types.", "A control structure decides the order in which statements run. Types: sequence, selection (if, if-else, switch) and repetition / loop (for, while, do-while)."),
 ("4.3", "medium", "What is the use of a switch statement?", "switch selects one of many blocks by comparing a variable with case values; break ends each case and default runs when no case matches."),
 ("4.2", "medium", "What is a nested if statement?", "An if statement placed inside another if (or else) block; the inner condition is tested only when the outer condition is true."),
], LONG=[
 ("4.2", "medium", "Explain the if-else structure with its syntax and an example program.", "Syntax:\n```\nif (condition)\n    statement(s) 1;\nelse\n    statement(s) 2;\n```\nIf the condition is true, block 1 runs; otherwise block 2 runs. Example:\n```\n#include <stdio.h>\nvoid main()\n{\n    int n;\n    scanf(\"%d\", &n);\n    if (n % 2 == 0)\n        printf(\"Even\");\n    else\n        printf(\"Odd\");\n}\n```"),
 ("4.2", "medium", "Write a program that reads marks and prints \"Pass\" if marks are 33 or more, otherwise \"Fail\".", "```\n#include <stdio.h>\nvoid main()\n{\n    int marks;\n    printf(\"Enter marks: \");\n    scanf(\"%d\", &marks);\n    if (marks >= 33)\n        printf(\"Pass\");\n    else\n        printf(\"Fail\");\n}\n```"),
 ("4.3", "hard", "Explain the switch statement with its syntax and an example.", "switch compares an expression with several constant case values and runs the matching case; break leaves the switch; default runs if no case matches.\n```\nswitch (day)\n{\n    case 1: printf(\"Monday\"); break;\n    case 2: printf(\"Tuesday\"); break;\n    default: printf(\"Other day\");\n}\n```"),
])

# ───────── 5: Loop Structures ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "Which of the following is also called a counter loop?", ["for", "while", "do-while", "if-else"], "A for loop runs a fixed number of times using a counter."),
 ("5.3", "medium", "Which loop runs its body at least once?", ["do-while", "for", "while", "None of these"], "do-while checks its condition after the body."),
 ("5.1", "medium", "How many times will this loop run? for (i = 1; i <= 5; i++)", ["5", "4", "6", "Infinite"], "i takes the values 1, 2, 3, 4, 5."),
 ("5.2", "medium", "A loop whose condition never becomes false is called:", ["Infinite loop", "Counter loop", "Nested loop", "Sequence"], "It never stops."),
], SHORT=[
 ("5.1", "easy", "What is a loop? Name the loop structures of C.", "A loop repeats a set of statements while a condition is true. C has for, while and do-while loops."),
 ("5.2", "medium", "Differentiate between while and do-while loops.", "while checks the condition before the body, so the body may not run at all; do-while checks it after the body, so the body runs at least once."),
 ("5.4", "medium", "What is a nested loop?", "A loop inside the body of another loop; the inner loop completes all its turns for every turn of the outer loop."),
 ("5.1", "medium", "Write the syntax of the for loop.", "for (initialization; condition; increment / decrement) { statements; }"),
], LONG=[
 ("5.1", "medium", "What is a looping structure? Explain the for loop with examples.", "A looping structure repeats statements while a condition is true. The for loop is used when the number of repetitions is known. Syntax: for (initialization; condition; increment) { body }. Initialization runs once, the condition is checked before every turn, the body runs while it is true, and then the increment runs. Example:\n```\nfor (i = 1; i <= 10; i++)\n    printf(\"%d\\n\", i);\n```\nprints 1 to 10."),
 ("5.2", "medium", "Explain while and do-while loops with syntax and examples.", "while (condition) { body } — the condition is checked first; the body repeats while it is true.\n```\ni = 1;\nwhile (i <= 5) { printf(\"%d\", i); i++; }\n```\ndo { body } while (condition); — the body runs first and the condition is checked after it, so it runs at least once.\n```\ni = 1;\ndo { printf(\"%d\", i); i++; } while (i <= 5);\n```"),
 ("5.1", "medium", "Write a program to print the table of a number entered by the user (up to 10).", "```\n#include <stdio.h>\nvoid main()\n{\n    int n, i;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &n);\n    for (i = 1; i <= 10; i++)\n        printf(\"%d x %d = %d\\n\", n, i, n * i);\n}\n```"),
 ("5.1", "medium", "Write a program to find the sum of the first 100 natural numbers using a loop.", "```\n#include <stdio.h>\nvoid main()\n{\n    int i, sum = 0;\n    for (i = 1; i <= 100; i++)\n        sum = sum + i;\n    printf(\"Sum = %d\", sum);\n}\n```\nOutput: Sum = 5050"),
])

# ───────── 6: Computer Logic and Gates ─────────
U[6] = dict(MCQ=[
 ("6.2", "easy", "Which operation is represented by the \"+\" sign in Boolean algebra?", ["OR", "AND", "NOT", "NAND"], "A + B means A OR B."),
 ("6.2", "easy", "Which operation is represented by the \".\" (dot) sign in Boolean algebra?", ["AND", "OR", "NOT", "XOR"], "A.B means A AND B."),
 ("6.2", "medium", "The output of an AND gate is 1 when:", ["All inputs are 1", "Any input is 1", "All inputs are 0", "Any input is 0"], "AND gives 1 only if every input is 1."),
 ("6.2", "medium", "Which gate has only one input?", ["NOT", "AND", "OR", "NAND"], "NOT (inverter) has one input."),
 ("6.3", "medium", "A truth table of a 2-input gate has how many rows?", ["4", "2", "3", "8"], "2 inputs give 2² = 4 combinations."),
], SHORT=[
 ("6.3", "easy", "Define truth table.", "A truth table lists all possible combinations of the inputs of a logic circuit / expression with the output for each combination."),
 ("6.2", "easy", "What is a logic gate?", "A logic gate is an electronic circuit that takes one or more binary inputs (0 / 1) and gives one binary output according to a logical rule, e.g. AND, OR, NOT."),
 ("6.2", "medium", "Draw the truth table of the OR gate.", "A B | A+B: 0 0 | 0; 0 1 | 1; 1 0 | 1; 1 1 | 1."),
 ("6.2", "medium", "What is a NOT gate?", "A NOT gate (inverter) has one input and gives the opposite output: input 0 gives 1, input 1 gives 0 (A')."),
 ("6.1", "medium", "What is Boolean algebra?", "The algebra of logic in which variables have only two values, 0 (false) and 1 (true), and the operations are AND, OR and NOT."),
], LONG=[
 ("6.2", "medium", "What are logic gates? Explain AND, OR and NOT gates with their symbols and truth tables.", "Logic gates are circuits that perform logical operations on binary inputs. AND (A.B): output 1 only when all inputs are 1 — 00→0, 01→0, 10→0, 11→1; symbol: D-shaped. OR (A+B): output 1 when any input is 1 — 00→0, 01→1, 10→1, 11→1; symbol: curved shield shape. NOT (A'): one input, output is the opposite — 0→1, 1→0; symbol: triangle with a small circle."),
 ("6.2", "hard", "Explain NAND and NOR gates with truth tables.", "NAND = NOT of AND: output 0 only when all inputs are 1 — 00→1, 01→1, 10→1, 11→0. NOR = NOT of OR: output 1 only when all inputs are 0 — 00→1, 01→0, 10→0, 11→0. Their symbols are the AND / OR symbols with a small circle at the output. They are called universal gates because any circuit can be built from them alone."),
])

# ───────── 7: World Wide Web ─────────
U[7] = dict(MCQ=[
 ("7.3", "easy", "Which language is used for creating web pages?", ["HTML", "C language", "URL", "Web browser"], "HTML (HyperText Markup Language) builds web pages."),
 ("7.1", "easy", "Which software is used to view web pages?", ["Web browser", "Compiler", "Word processor", "Spreadsheet"], "A browser such as Chrome shows web pages."),
 ("7.1", "medium", "The address of a web page on the internet is called:", ["URL", "HTML", "HTTP", "ISP"], "URL = Uniform Resource Locator."),
 ("7.3", "medium", "HTML tags are written between:", ["< and >", "( and )", "{ and }", "[ and ]"], "e.g. <html>, <body>."),
 ("7.2", "medium", "A computer that stores websites and sends web pages to users is a:", ["Web server", "Web browser", "Search engine", "Modem"], "A web server hosts and delivers web pages."),
], SHORT=[
 ("7.2", "easy", "Differentiate between website and web server.", "A website is a collection of related web pages under one domain name (e.g. a school's site); a web server is the computer / software that stores websites and sends their pages to users' browsers on request."),
 ("7.3", "easy", "Describe HTML.", "HTML (HyperText Markup Language) is the language used to create web pages; it uses tags such as <html>, <head>, <body>, <p> to arrange text, images and links, and a browser displays the result."),
 ("7.1", "medium", "What is the World Wide Web (WWW)?", "The WWW is a system of interlinked web pages stored on servers around the world and accessed over the internet using a browser and hyperlinks."),
 ("7.1", "medium", "What is a URL? Give an example.", "A URL (Uniform Resource Locator) is the unique address of a web page or file on the internet, e.g. https://www.example.com/index.html."),
 ("7.1", "medium", "What is a web browser? Name two.", "A web browser is software used to find, open and display web pages, e.g. Google Chrome, Mozilla Firefox, Microsoft Edge."),
], LONG=[
 ("7.4", "medium", "Describe any four types of websites.", "1. Educational websites: provide learning material, courses and results (e.g. a board or university site). 2. News websites: give the latest news and articles (e.g. a newspaper's site). 3. E-commerce (business) websites: sell products and services online with shopping carts and payment. 4. Social networking websites: let people connect and share messages, photos and videos. Others: entertainment, search engine, government and personal / blog websites."),
 ("7.3", "medium", "What is HTML? Write the basic structure of an HTML document.", "HTML is the markup language for web pages; tags tell the browser how to show content.\n```\n<html>\n  <head>\n    <title>My Page</title>\n  </head>\n  <body>\n    <h1>Welcome</h1>\n    <p>This is my first web page.</p>\n  </body>\n</html>\n```\n<html> encloses the document, <head> holds the title, <body> holds the visible content."),
 ("7.1", "medium", "What is the internet? Explain the WWW, web browser and search engine.", "The internet is a worldwide network of computer networks. WWW: the collection of linked web pages on web servers, reached with hyperlinks. Web browser: software (e.g. Chrome) that requests and displays web pages. Search engine: a website (e.g. Google) that finds web pages matching the words we type."),
])
