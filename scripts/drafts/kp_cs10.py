# -*- coding: utf-8 -*-
"""KP (KPTBB) Computer Science 10 — English only. Written by PaperBank in our own words from the KPTBB Computer Science 10
(National Curriculum 2006).
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
ERQs are whole 8-mark questions, so every LONG item uses part "a". Every C program was compiled with gcc (-std=c89 -pedantic)
and run; truth tables and Boolean simplifications were checked with Python. In Unit 6, X' means NOT X (the complement of X)."""

SECS = {
 "1.1": "Problem Solving", "1.2": "Algorithm", "1.3": "Flowchart", "1.4": "Pseudo Code",
 "1.5": "Programming Languages", "1.6": "Language Translators",
 "2.1": "Structure of a C Program", "2.2": "C Programming Environment (IDE)", "2.3": "Programming Errors",
 "2.4": "Variables, Constants and Data Types", "2.5": "Operators in C", "2.6": "Operator Precedence and Expressions",
 "3.1": "Output Function printf()", "3.2": "Format Specifiers", "3.3": "Escape Sequences",
 "3.4": "Input Function scanf()", "3.5": "Character and String Input/Output Functions",
 "4.1": "Control Structures", "4.2": "The if Statement", "4.3": "if-else and else-if Statements",
 "4.4": "Nested if Statement", "4.5": "The switch Statement", "4.6": "Conditional Operator",
 "5.1": "Loop Structure", "5.2": "The for Loop", "5.3": "The while and do-while Loops",
 "5.4": "Comparison of Loops", "5.5": "Nested Loops", "5.6": "break and continue Statements",
 "6.1": "Binary Logic", "6.2": "Logic Gates", "6.3": "Truth Tables", "6.4": "Boolean Algebra Laws",
 "6.5": "De Morgan's Laws", "6.6": "Boolean Expressions from Truth Tables", "6.7": "Karnaugh Map",
 "7.1": "Internet and World Wide Web", "7.2": "Web Terminology", "7.3": "Informational and News Websites",
 "7.4": "HTML Basics and Document Structure", "7.5": "Text Formatting Tags", "7.6": "Images and Hyperlinks",
 "7.7": "Lists and Tables",
}

U = {}

# ---------------------------------------------------------------- 1 Programming Techniques
U[1] = dict(MCQ=[
 ("1.3", "easy", "Which flowchart symbol shows a process?",
  ["Rectangle", "Oval", "Diamond", "Parallelogram"],
  "A rectangle (process box) shows a calculation or any processing step."),
 ("1.3", "easy", "Which flowchart symbol is used to show a decision?",
  ["Diamond", "Rectangle", "Oval", "Parallelogram"],
  "A diamond holds a condition and has two exits, such as Yes and No."),
 ("1.3", "easy", "In a flowchart, the parallelogram symbol is used for:",
  ["Input or output", "Start or stop", "Decision", "Processing"],
  "Reading data and displaying results are shown in a parallelogram."),
 ("1.3", "medium", "In a flowchart, a small circle is used as a:",
  ["Connector", "Decision box", "Terminal", "Process box"],
  "A small circle joins two parts of a flowchart, for example when it continues elsewhere on the page."),
 ("1.2", "easy", "A finite sequence of clear, step-by-step instructions for solving a problem is called:",
  ["An algorithm", "A flowchart", "A compiler", "Hardware"],
  "An algorithm lists the steps of a solution in order; a flowchart is its pictorial form."),
 ("1.4", "medium", "Writing the logic of a program in simple English-like statements, without following the strict rules of any language, is called:",
  ["Pseudo code", "Machine code", "Object code", "Source code"],
  "Pseudo code is an informal description of an algorithm that is easy to convert into a program."),
 ("1.5", "easy", "The language whose instructions are written only in 0s and 1s is:",
  ["Machine language", "Assembly language", "High-level language", "C language"],
  "Machine language is binary code that the CPU executes directly."),
 ("1.5", "medium", "Assembly language uses short symbolic codes such as ADD and MOV, which are called:",
  ["Mnemonics", "Binary digits", "Pseudo codes", "Hyperlinks"],
  "A mnemonic is an easy-to-remember symbol for a machine instruction."),
 ("1.6", "medium", "Which translator converts an assembly language program into machine language?",
  ["Assembler", "Compiler", "Interpreter", "Linker"],
  "An assembler translates mnemonics into machine code."),
 ("1.6", "medium", "Which translator translates and executes a high-level program one statement at a time?",
  ["Interpreter", "Compiler", "Assembler", "Loader"],
  "An interpreter works line by line and stops at the first error."),
 ("1.5", "medium", "Which programming approach organises a program around objects that combine data and the functions that work on it?",
  ["Object-oriented programming", "Procedural programming", "Machine-level programming", "Assembly programming"],
  "In OOP, data and functions are packed together into objects created from classes."),
 ("1.1", "easy", "What is the first step in solving a problem with a computer?",
  ["Defining and understanding the problem", "Writing the program", "Testing the program", "Writing the documentation"],
  "A problem cannot be solved until it is clearly understood: what is given and what is required."),
], SHORT=[
 ("1.3", "easy", "Draw a flowchart to find the average of three numbers.",
  "The flowchart has these symbols, joined from top to bottom by arrows (flow lines):\n"
  "1. Oval: Start\n2. Parallelogram: Input A, B, C\n3. Rectangle: Sum = A + B + C\n4. Rectangle: Avg = Sum / 3\n"
  "5. Parallelogram: Print Avg\n6. Oval: Stop"),
 ("1.5", "medium", "Explain machine language and assembly language.",
  "Machine language is the lowest-level language. Its instructions are written in binary (0s and 1s) and are executed directly by the CPU, "
  "so it needs no translator and runs fast, but it is very hard to write, read and debug, and it is machine dependent.\n"
  "Assembly language uses mnemonics such as ADD, SUB and MOV in place of binary codes. It is easier than machine language but is still "
  "machine dependent, and an assembler is needed to translate it into machine code."),
 ("1.2", "easy", "What is an algorithm? Write an algorithm to find the area of a rectangle.",
  "An algorithm is a finite, ordered set of clear steps for solving a problem.\n"
  "Algorithm:\nStep 1: Start\nStep 2: Input length L and width W\nStep 3: Area = L × W\nStep 4: Print Area\nStep 5: Stop"),
 ("1.4", "medium", "What is pseudo code? Write pseudo code to check whether a number is even or odd.",
  "Pseudo code is a way of writing the logic of a program in simple English-like statements that do not follow the syntax of any "
  "programming language. It helps the programmer plan the program before coding.\n"
  "BEGIN\n  READ N\n  IF N MOD 2 = 0 THEN\n    PRINT \"Even\"\n  ELSE\n    PRINT \"Odd\"\n  END IF\nEND"),
 ("1.6", "medium", "Differentiate between a compiler and an interpreter.",
  "A compiler translates the whole high-level program into machine code in one go and produces an object/executable file; errors are "
  "listed after the whole program is checked, and the compiled program runs fast without the compiler.\n"
  "An interpreter translates and executes the program one statement at a time, stops at the first error and makes no object file, "
  "so the program must be translated every time it runs and executes more slowly. C uses a compiler; BASIC and Python commonly use interpreters."),
 ("1.5", "medium", "Differentiate between low-level and high-level languages.",
  "Low-level languages (machine and assembly language) are close to the hardware. They are machine dependent, hard to learn and "
  "debug, but programs run fast and use memory efficiently.\n"
  "High-level languages (C, Pascal, Java, Python) use English-like words and mathematical symbols. They are easy to learn, write and "
  "debug and are machine independent (portable), but a compiler or interpreter is needed to translate them into machine code."),
 ("1.1", "medium", "List the main steps of problem solving.",
  "1. Define and understand the problem (input and required output).\n2. Analyse the problem: find what data and processing are needed.\n"
  "3. Plan the solution: design an algorithm, flowchart or pseudo code; choose the best of the possible solutions.\n"
  "4. Write the program (coding) in a programming language.\n5. Test and debug the program to remove errors.\n"
  "6. Document the program for users and future programmers."),
 ("1.3", "easy", "What is a flowchart? Name four flowchart symbols and state the use of each.",
  "A flowchart is a diagram that shows the steps of an algorithm using standard symbols joined by arrows.\n"
  "Oval (terminal): start or stop. Parallelogram: input or output. Rectangle: processing or calculation. "
  "Diamond: decision (condition). Arrows (flow lines) show the direction of flow; a small circle is a connector."),
], LONG=[
 ("1.3", "medium", "a",
  "Define a flowchart. Explain the standard flowchart symbols. Draw a flowchart that inputs two numbers and prints the larger one.",
  "A flowchart is a pictorial representation of an algorithm in which standard symbols, connected by arrows, show the steps and their order.\n"
  "Symbols:\n- Oval (terminal): marks Start and Stop.\n- Parallelogram: input (read) or output (print).\n- Rectangle: processing, e.g. Sum = A + B.\n"
  "- Diamond: decision; it contains a condition and has two exits, Yes and No.\n- Arrows (flow lines): show the direction of flow.\n"
  "- Small circle (connector): joins parts of a flowchart.\n"
  "Flowchart for the larger of two numbers (described in words):\n"
  "1. Oval: Start\n2. Parallelogram: Input A, B\n3. Diamond: Is A > B?\n"
  "4. Yes branch: Parallelogram: Print \"A is larger\"\n5. No branch: Parallelogram: Print \"B is larger\"\n"
  "6. Both branches join and lead to Oval: Stop"),
 ("1.5", "medium", "a",
  "Define computer program, programmer, syntax and semantics. Also differentiate between procedural and object-oriented programming languages.",
  "Computer program: a set of instructions written in a programming language that tells the computer how to perform a task.\n"
  "Programmer: a person who designs, writes, tests and maintains computer programs.\n"
  "Syntax: the grammar rules of a programming language that tell how statements must be written, e.g. every C statement ends with a semicolon. "
  "Breaking these rules gives a syntax error.\n"
  "Semantics: the meaning of a statement, i.e. what it makes the computer do. A statement can be correct in syntax but wrong in meaning, "
  "which causes a logical error.\n"
  "Procedural languages (C, Pascal, FORTRAN) divide a program into procedures or functions that are executed step by step; data and "
  "functions are kept separate, and the focus is on the procedure.\n"
  "Object-oriented languages (C++, Java, Python) organise a program into objects that combine data and functions. They support classes, "
  "inheritance, encapsulation and polymorphism, which make code reusable and large programs easier to manage."),
 ("1.6", "medium", "a",
  "What is a language translator? Explain the working of an assembler, a compiler and an interpreter. Why do we need translators?",
  "A language translator is system software that converts a program written in assembly or a high-level language (source code) into "
  "machine language (object code).\n"
  "Need: the CPU understands only machine language, while programmers write in easier languages, so every such program must be translated before it can run.\n"
  "Assembler: translates assembly language mnemonics (ADD, MOV) into machine code; usually one mnemonic becomes one machine instruction.\n"
  "Compiler: translates the whole high-level program at once into an object/executable file. It reports all errors together after "
  "translation. Once compiled, the program runs quickly without the compiler. C and C++ use compilers.\n"
  "Interpreter: translates one statement, executes it, then moves to the next. It stops at the first error, makes no object file and "
  "must translate the program every time it runs, so execution is slower but finding errors is easier. BASIC and Python use interpreters."),
 ("1.2", "hard", "a",
  "Write an algorithm and describe a flowchart that inputs a number and prints whether it is positive, negative or zero. "
  "Also give two differences between an algorithm and a flowchart.",
  "Algorithm:\nStep 1: Start\nStep 2: Input N\nStep 3: If N > 0, print \"Positive\" and go to Step 6\n"
  "Step 4: If N < 0, print \"Negative\" and go to Step 6\nStep 5: Print \"Zero\"\nStep 6: Stop\n"
  "Flowchart (in words): Oval Start → Parallelogram Input N → Diamond \"N > 0?\". Yes → Parallelogram Print \"Positive\" → Stop. "
  "No → second Diamond \"N < 0?\". Yes → Print \"Negative\" → Stop. No → Print \"Zero\" → Oval Stop.\n"
  "Differences:\n1. An algorithm is written in numbered steps in plain language; a flowchart is a diagram made of standard symbols.\n"
  "2. An algorithm is easy to write and change; a flowchart takes more time to draw but shows the flow of logic more clearly.\n"
  "3. Large problems are easier to express as algorithms; flowcharts become big and complicated for large problems."),
 ("1.1", "medium", "a",
  "Explain the steps of problem solving in detail. Illustrate them with the problem of finding the area of a circle.",
  "1. Defining the problem: understand what is given and what is required. Example: the radius is given; the area is required.\n"
  "2. Analysing the problem: decide the input, the processing and the output. Input: radius r. Processing: Area = 3.14 × r × r. Output: Area.\n"
  "3. Planning the solution: think of possible solutions, select the best one and write it as an algorithm, flowchart or pseudo code. "
  "Algorithm: Start; input r; Area = 3.14 × r × r; print Area; stop.\n"
  "4. Coding: convert the algorithm into a program in a language such as C.\n"
  "5. Testing and debugging: run the program with known data (r = 2 should give 12.56) and correct any syntax or logical errors.\n"
  "6. Documentation: write comments in the program and a short user guide so that others can use and update it."),
])

# ---------------------------------------------------------------- 2 Programming in C
U[2] = dict(MCQ=[
 ("2.1", "easy", "Which type of file contains the declarations of predefined library functions?",
  ["Header file", "Source file", "Object file", "Executable file"],
  "Header files such as stdio.h are added with #include so that library functions can be used."),
 ("2.5", "easy", "In C, which operator gives the remainder of an integer division?",
  ["%", "/", "*", "&"],
  "% is the modulus operator; for example 17 % 5 gives 2."),
 ("2.1", "easy", "Every statement in a C program ends with a:",
  ["Semicolon", "Colon", "Comma", "Full stop"],
  "The semicolon (;) is the statement terminator in C."),
 ("2.1", "easy", "Execution of every C program starts from the function:",
  ["main()", "printf()", "start()", "include()"],
  "main() is the entry point of every C program."),
 ("2.2", "medium", "Which part of the C environment combines the object code of a program with library code to make an executable file?",
  ["Linker", "Loader", "Editor", "Debugger"],
  "The linker joins object files and library functions into one executable program."),
 ("2.2", "medium", "Which part of the C environment places the executable program in main memory for running?",
  ["Loader", "Linker", "Editor", "Compiler"],
  "The loader copies the executable file from disk into RAM so that the CPU can run it."),
 ("2.3", "medium", "An error caused by breaking the grammar rules of C, such as a missing semicolon, is called a:",
  ["Syntax error", "Logical error", "Run-time error", "Hardware error"],
  "Syntax errors are found by the compiler and must be removed before the program can run."),
 ("2.4", "medium", "Which of the following is a valid variable name in C?",
  ["total_marks", "2ndNum", "float", "roll no"],
  "A name may not start with a digit, contain a space or be a reserved word."),
 ("2.4", "medium", "How many bytes are used to store a char variable in C?",
  ["1", "2", "4", "8"],
  "A char holds one character (its ASCII code) in one byte."),
 ("2.5", "medium", "What is the value of x after these statements execute?  int x = 10;  x += 5;",
  ["15", "5", "10", "50"],
  "x += 5 means x = x + 5, so x becomes 15."),
 ("2.6", "hard", "What is the value of the C expression 2 + 3 * 4?",
  ["14", "20", "24", "9"],
  "Multiplication has higher precedence than addition: 3 * 4 = 12, then 2 + 12 = 14."),
 ("2.5", "hard", "If a and b are int variables with a = 7 and b = 2, what is the value of a / b?",
  ["3", "3.5", "4", "1"],
  "Dividing two integers gives an integer result; the fraction part is discarded."),
], SHORT=[
 ("2.1", "easy", "Write a C program to print the sum and product of 10 and 20.",
  "```\n#include <stdio.h>\n\nint main(void)\n{\n    int a = 10, b = 20;\n    printf(\"Sum = %d\\n\", a + b);\n"
  "    printf(\"Product = %d\\n\", a * b);\n    return 0;\n}\n```\nOutput:\nSum = 30\nProduct = 200"),
 ("2.5", "easy", "If A = 24 and B = 5 are int variables, find the values of A % B, A / B and A + B * 2.",
  "A % B = 24 % 5 = 4 (remainder of 24 ÷ 5).\nA / B = 24 / 5 = 4 (integer division drops the fraction).\n"
  "A + B * 2 = 24 + 10 = 34 (multiplication is done before addition)."),
 ("2.4", "medium", "Write the rules for naming variables (identifiers) in C.",
  "1. A name may contain letters (A–Z, a–z), digits (0–9) and the underscore (_).\n2. It must begin with a letter or an underscore, not a digit.\n"
  "3. No spaces or special symbols such as $, # or - are allowed.\n4. A reserved word such as int or while cannot be used as a name.\n"
  "5. C is case sensitive, so Total and total are different names.\n6. Names should be meaningful, e.g. marks, not m1x."),
 ("2.3", "medium", "Differentiate between a syntax error and a logical error.",
  "A syntax error occurs when a statement breaks the grammar rules of C, e.g. a missing semicolon or a misspelt keyword. The compiler detects "
  "it and the program does not run until it is corrected.\n"
  "A logical error is a mistake in the logic of the program, e.g. writing Avg = a + b / 2 instead of Avg = (a + b) / 2. The program "
  "compiles and runs but gives wrong results; the compiler cannot detect it, so the programmer must find it by testing."),
 ("2.1", "medium", "What are preprocessor directives? Explain the #include directive.",
  "Preprocessor directives are instructions to the preprocessor that are processed before the program is compiled. They start with "
  "the # sign and do not end with a semicolon.\n"
  "#include tells the preprocessor to insert the contents of a header file into the program. For example, #include <stdio.h> makes "
  "standard input/output functions such as printf() and scanf() available. #define is another directive, used to make a named constant."),
 ("2.4", "easy", "Differentiate between a variable and a constant.",
  "A variable is a named memory location whose value can change while the program runs, e.g. int marks; marks = 75;\n"
  "A constant is a value that cannot change during execution. It may be a literal such as 3.14, 'A' or \"Pakistan\", or a named constant "
  "made with const (const float PI = 3.14;) or #define (#define PI 3.14)."),
 ("2.5", "medium", "Explain the increment and decrement operators, with their prefix and postfix forms.",
  "++ adds 1 to a variable and -- subtracts 1 from it.\n"
  "Prefix form (++x, --x): the variable is changed first, then its new value is used.\n"
  "Postfix form (x++, x--): the current value is used first, then the variable is changed.\n"
  "Example: int x = 5, y; y = ++x; gives x = 6, y = 6. But int x = 5, y; y = x++; gives y = 5, x = 6."),
 ("2.4", "medium", "What are reserved words in C? Give examples.",
  "Reserved words (keywords) are words whose meaning is already fixed in the C language. They are written in lowercase and cannot be used "
  "as names of variables or functions. ANSI C has 32 keywords, for example int, float, char, double, if, else, switch, case, for, while, "
  "do, break, continue, return and void."),
], LONG=[
 ("2.2", "medium", "a",
  "What is an IDE? Describe the modules of the C programming environment.",
  "An IDE (Integrated Development Environment) is software that provides all the tools needed to write, translate, run and test a program "
  "in one place, usually through menus. Turbo C++, Code::Blocks and Dev-C++ are examples of IDEs for C.\n"
  "Modules of the C programming environment:\n"
  "1. Text editor: used to type and edit the source program, which is saved with the extension .c.\n"
  "2. Preprocessor: handles directives such as #include and #define before compilation.\n"
  "3. Compiler: checks the source program for syntax errors and translates it into machine code, producing an object file (.obj or .o).\n"
  "4. Linker: combines the object file with the code of library functions (e.g. printf) and produces an executable file (.exe).\n"
  "5. Loader: copies the executable program from disk into main memory so that it can run.\n"
  "6. Debugger: helps find and remove errors by running the program step by step and showing the values of variables."),
 ("2.1", "medium", "a",
  "Explain the structure of a C program with the help of an example.",
  "A C program has the following parts:\n"
  "1. Preprocessor directives: lines starting with #, such as #include <stdio.h>, that include header files or define constants.\n"
  "2. The main() function: every C program must have one main() function; execution starts here. int main(void) returns an integer to the operating system.\n"
  "3. Body of main(): enclosed in braces { }. It contains variable declarations and statements; each statement ends with a semicolon.\n"
  "4. Comments: notes for the reader written between /* and */; the compiler ignores them.\n"
  "Example:\n```\n/* Program to show the structure of C */\n#include <stdio.h>\n\nint main(void)\n{\n    int age = 15;\n"
  "    printf(\"My age is %d\\n\", age);\n    return 0;\n}\n```\n"
  "Here #include <stdio.h> is the preprocessor directive, int age = 15; is a declaration, printf(...) is an output statement and return 0; ends the program."),
 ("2.4", "medium", "a",
  "What is a data type? Explain the data types int, float, double and char with their memory size and range.",
  "A data type tells the compiler what kind of value a variable will hold, how much memory to reserve for it and which operations are allowed on it.\n"
  "1. int: stores whole numbers without a decimal point, e.g. 25 or -300. In Turbo C it takes 2 bytes with range -32768 to 32767; "
  "most modern compilers use 4 bytes with range -2147483648 to 2147483647. Format specifier %d.\n"
  "2. float: stores real numbers with a decimal point, e.g. 3.75. It takes 4 bytes, range about 3.4E-38 to 3.4E+38, with about 6 digits of precision. Specifier %f.\n"
  "3. double: stores real numbers with double precision. It takes 8 bytes, range about 1.7E-308 to 1.7E+308, with about 15 digits of precision. "
  "Specifier %lf in scanf and %f in printf.\n"
  "4. char: stores a single character written in single quotes, e.g. 'A'. It takes 1 byte; signed char ranges from -128 to 127. Specifier %c.\n"
  "Example declarations: int marks = 450; float percent = 81.8; double big = 12345.6789; char grade = 'A';"),
 ("2.5", "medium", "a",
  "What is an operator? Explain arithmetic, relational and logical operators in C with examples.",
  "An operator is a symbol that tells the computer to perform an operation on one or more values (operands).\n"
  "1. Arithmetic operators perform calculations: + addition, - subtraction, * multiplication, / division and % remainder (integers only). "
  "With a = 17 and b = 5: a + b = 22, a - b = 12, a * b = 85, a / b = 3, a % b = 2.\n"
  "2. Relational operators compare two values and give 1 (true) or 0 (false): < less than, > greater than, <= less than or equal, "
  ">= greater than or equal, == equal to, != not equal. With a = 17, b = 5: a > b gives 1, a == b gives 0, a != b gives 1.\n"
  "3. Logical operators combine conditions: && (AND) is true only if both conditions are true; || (OR) is true if at least one is true; "
  "! (NOT) reverses a condition. Example: (a > 10 && b > 10) gives 0, (a > 10 || b > 10) gives 1, !(a > b) gives 0."),
 ("2.6", "hard", "a",
  "What is meant by operator precedence? Give the order of precedence of C operators. If int a = 10, b = 4, c = 3; evaluate: "
  "(i) a + b * c (ii) (a + b) * c (iii) a % b + c (iv) a / b * c (v) a > b && b > c (vi) !(a < c) || b == 5",
  "Operator precedence is the order in which operators in an expression are evaluated. Operators of equal precedence are evaluated from "
  "left to right (for arithmetic operators), and parentheses ( ) can be used to change the order.\n"
  "Order (highest to lowest): ( ) → ! ++ -- (unary) → * / % → + - → < <= > >= → == != → && → || → = += -= *= /= %=\n"
  "(i) a + b * c = 10 + 12 = 22\n(ii) (a + b) * c = 14 * 3 = 42\n(iii) a % b + c = 2 + 3 = 5\n(iv) a / b * c = 2 * 3 = 6 (10 / 4 = 2 in integer division)\n"
  "(v) a > b && b > c = 1 && 1 = 1 (true)\n(vi) !(a < c) || b == 5 = !0 || 0 = 1 || 0 = 1 (true)"),
 ("2.1", "easy", "a",
  "Write a C program that stores the length 12 and width 8 of a rectangle in variables and prints its area and perimeter. Explain each line of the program.",
  "```\n#include <stdio.h>\n\nint main(void)\n{\n    int length = 12, width = 8;\n    int area, perimeter;\n\n"
  "    area = length * width;\n    perimeter = 2 * (length + width);\n    printf(\"Area = %d\\n\", area);\n"
  "    printf(\"Perimeter = %d\\n\", perimeter);\n    return 0;\n}\n```\n"
  "Output:\nArea = 96\nPerimeter = 40\n"
  "Explanation: #include <stdio.h> adds the header file needed for printf(). int main(void) is where execution begins. "
  "The first two lines in the body declare int variables; length and width are initialised. The next two assignment statements calculate "
  "the area (length × width) and perimeter (2 × (length + width)). printf() displays the results, %d is replaced by each integer value and \\n "
  "moves to the next line. return 0; ends main() and tells the operating system the program finished normally."),
 ("2.5", "medium", "a",
  "Differentiate between the = and == operators. Explain the compound assignment operators. If int x = 20; find the value of x after each "
  "of these statements is executed one after another: x += 5; x -= 3; x *= 2; x /= 4; x %= 3;",
  "= is the assignment operator; it stores the value on its right in the variable on its left, e.g. x = 5; makes x equal to 5.\n"
  "== is a relational operator; it compares two values and gives 1 if they are equal and 0 otherwise, e.g. if (x == 5).\n"
  "Using = in place of == in a condition is a common logical error.\n"
  "Compound assignment operators combine an arithmetic operation with assignment: x += y means x = x + y; x -= y means x = x - y; "
  "x *= y means x = x * y; x /= y means x = x / y; x %= y means x = x % y. They make statements shorter.\n"
  "Starting with x = 20:\nx += 5 → x = 25\nx -= 3 → x = 22\nx *= 2 → x = 44\nx /= 4 → x = 11 (integer division)\nx %= 3 → x = 2"),
])

# ---------------------------------------------------------------- 3 Input and Output Handling
U[3] = dict(MCQ=[
 ("3.2", "easy", "Which format specifier is used to print a float value with printf()?",
  ["%f", "%d", "%c", "%s"],
  "%f is used for float values; %d is for int, %c for char and %s for strings."),
 ("3.2", "easy", "The format specifier %c is used for:",
  ["A single character", "An integer", "A string", "A real number"],
  "%c reads or prints one character."),
 ("3.3", "easy", "Which escape sequence moves the cursor to the beginning of the next line?",
  ["\\n", "\\t", "\\a", "\\\\"],
  "\\n is the newline escape sequence."),
 ("3.3", "medium", "The escape sequence \\t is used to:",
  ["Insert a horizontal tab", "Produce a beep", "Print a backslash", "Move to a new line"],
  "\\t moves the cursor to the next tab stop."),
 ("3.3", "medium", "Which escape sequence produces a beep (alert) sound?",
  ["\\a", "\\b", "\\n", "\\t"],
  "\\a stands for alert; \\b is backspace."),
 ("3.4", "easy", "Which function is used to read formatted input from the keyboard?",
  ["scanf()", "printf()", "puts()", "main()"],
  "scanf() reads values from the keyboard according to format specifiers."),
 ("3.4", "medium", "In the statement scanf(\"%d\", &n); the symbol & is the:",
  ["Address-of operator", "Logical AND operator", "Modulus operator", "Increment operator"],
  "&n gives the memory address of n, where scanf() stores the value read."),
 ("3.5", "medium", "Which function reads a single character from the keyboard without showing it on the screen and without waiting for the Enter key?",
  ["getch()", "getche()", "getchar()", "scanf()"],
  "getch() does not echo the character; getche() echoes it; getchar() waits for Enter."),
 ("3.5", "medium", "The functions getch() and getche() are declared in which header file?",
  ["conio.h", "stdio.h", "math.h", "string.h"],
  "They are console input functions provided in conio.h by compilers such as Turbo C."),
 ("3.1", "easy", "Which header file must be included to use printf() and scanf()?",
  ["stdio.h", "conio.h", "math.h", "string.h"],
  "stdio.h is the standard input/output header file."),
 ("3.2", "hard", "What is displayed by the statement printf(\"%.2f\", 3.14159); ?",
  ["3.14", "3.141590", "3.1", "3.15"],
  ".2 sets the precision to two digits after the decimal point, and the value is rounded to 3.14."),
 ("3.5", "medium", "Which function displays a string and then moves the cursor to the next line automatically?",
  ["puts()", "gets()", "getch()", "scanf()"],
  "puts() prints a string followed by a newline."),
], SHORT=[
 ("3.5", "medium", "Differentiate between getch(), getche() and getchar().",
  "All three read a single character from the keyboard.\n"
  "getch(): reads a character without displaying (echoing) it on the screen and does not wait for Enter. Declared in conio.h.\n"
  "getche(): reads a character, displays it on the screen and does not wait for Enter (the e stands for echo). Declared in conio.h.\n"
  "getchar(): reads a character, displays it, and the input is taken only after the Enter key is pressed. Declared in stdio.h.\n"
  "Example: ch = getch(); ch = getche(); ch = getchar();"),
 ("3.3", "medium", "What are escape sequences? Explain any four escape sequences.",
  "An escape sequence is a backslash (\\) followed by a character, used inside a string to give a special instruction or print a special "
  "character that cannot be typed directly. It is counted as a single character.\n"
  "\\n: new line; moves the cursor to the start of the next line.\n\\t: horizontal tab; moves the cursor to the next tab stop.\n"
  "\\a: alert; produces a beep sound.\n\\\\: prints a backslash.\n\\\": prints a double quote.\n\\b: backspace; moves the cursor one place back."),
 ("3.2", "medium", "What are format specifiers? Write the format specifiers used for int, float, double, char and string data.",
  "A format specifier is a code beginning with % that tells printf() or scanf() the type of value to be printed or read and its format.\n"
  "int: %d (or %i)\nfloat: %f (%e prints it in exponential form)\ndouble: %lf in scanf(), %f in printf()\nchar: %c\nstring: %s\n"
  "Example: printf(\"%d %f %c\", 10, 2.5, 'A');"),
 ("3.4", "easy", "Write a C program that inputs two integers from the user and prints their sum.",
  r'''```
#include <stdio.h>

int main(void)
{
    int a, b, sum;
    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);
    sum = a + b;
    printf("Sum = %d\n", sum);
    return 0;
}
```
Sample run: Enter two numbers: 7 9
Sum = 16'''),
 ("3.1", "medium", "Write the output of the following C statements:\n```\nprintf(\"KP\\tBoard\\n\");\nprintf(\"Class \\\"10\\\"\\n\");\nprintf(\"C:\\\\TC\\\\BIN\\n\");\n```",
  "KP      Board\nClass \"10\"\nC:\\TC\\BIN\n"
  "Explanation: \\t puts a tab between KP and Board, \\\" prints a double quote, \\\\ prints a single backslash and \\n moves to the next line."),
 ("3.4", "medium", "Explain the scanf() function with its syntax and an example.",
  "scanf() is a standard library function (stdio.h) used to read formatted input from the keyboard and store it in variables.\n"
  "Syntax: scanf(\"format string\", &var1, &var2, ...);\n"
  "The format string contains format specifiers such as %d, %f and %c, one for each variable. The & (address-of) operator gives the "
  "address of each variable where the value is stored.\n"
  "Example: int age; float height; scanf(\"%d %f\", &age, &height); reads an integer and a real number typed by the user."),
 ("3.2", "hard", "Explain field width and precision in printf() with examples. What do printf(\"%5d\", 42); and printf(\"%6.2f\", 25.5); display?",
  "Field width is a number written after % that gives the minimum number of columns for the value; if the value is shorter, spaces are "
  "added on the left (right alignment). Precision is written after a dot and gives the number of digits after the decimal point for real numbers.\n"
  "printf(\"%5d\", 42); prints 42 in 5 columns: three spaces followed by 42, i.e. \"   42\".\n"
  "printf(\"%6.2f\", 25.5); prints 25.50 (two decimal places, 5 characters) in 6 columns: one space then 25.50, i.e. \" 25.50\"."),
 ("3.5", "easy", "Differentiate between the gets() and puts() functions.",
  "gets() reads a whole string, including spaces, from the keyboard until Enter is pressed and stores it in a character array, e.g. gets(name);\n"
  "puts() displays a string on the screen and automatically moves the cursor to the next line, e.g. puts(name);\n"
  "So gets() is an input function and puts() is an output function; both are declared in stdio.h. (gets() is unsafe because it does not "
  "check the array size, so newer C standards replace it with fgets().)"),
], LONG=[
 ("3.4", "medium", "a",
  "Write a C program that inputs a temperature in Fahrenheit and converts it into Celsius. Use the formula C = (F - 32) × 5 / 9.",
  r'''```
#include <stdio.h>

int main(void)
{
    float f, c;
    printf("Enter temperature in Fahrenheit: ");
    scanf("%f", &f);
    c = (f - 32) * 5 / 9;
    printf("Temperature in Celsius = %.2f\n", c);
    return 0;
}
```
Sample run:
Enter temperature in Fahrenheit: 98.6
Temperature in Celsius = 37.00
Explanation: f and c are declared as float because temperatures can have fractions. scanf() reads F, the formula is applied with the
parentheses so that 32 is subtracted first, and printf() shows the answer to two decimal places using %.2f.'''),
 ("3.4", "medium", "a",
  "Write a C program that inputs the radius of a circle and prints its area and circumference. Use #define to make PI a constant.",
  r'''```
#include <stdio.h>
#define PI 3.14159

int main(void)
{
    float r, area, circum;
    printf("Enter radius: ");
    scanf("%f", &r);
    area = PI * r * r;
    circum = 2 * PI * r;
    printf("Area = %.2f\n", area);
    printf("Circumference = %.2f\n", circum);
    return 0;
}
```
Sample run:
Enter radius: 7
Area = 153.94
Circumference = 43.98
#define PI 3.14159 is a preprocessor directive that replaces the name PI by 3.14159 everywhere before compilation.'''),
 ("3.1", "medium", "a",
  "Explain the printf() function with its syntax. Describe how format specifiers and escape sequences are used in it, with examples.",
  r'''printf() is the standard output function declared in stdio.h. It displays text and the values of variables or expressions on the screen.
Syntax: printf("format string", var1, var2, ...);
The format string (control string) is written in double quotes. It may contain:
1. Ordinary text, which is printed as it is, e.g. printf("Welcome to C");
2. Format specifiers, which start with % and are replaced by the values of the variables listed after the string, in order:
%d int, %f float/double, %c char, %s string, %e exponential form. Field width and precision can be added, e.g. %8.2f.
3. Escape sequences, which start with \ and control the display: \n new line, \t tab, \a beep, \\ backslash, \" double quote.
Example:
```
#include <stdio.h>

int main(void)
{
    int roll = 12;
    float marks = 452.5;
    char grade = 'A';
    printf("Roll No:\t%d\n", roll);
    printf("Marks:\t%.1f\n", marks);
    printf("Grade:\t%c\n", grade);
    return 0;
}
```
Output (values separated by tabs):
Roll No:        12
Marks:  452.5
Grade:  A'''),
 ("3.4", "medium", "a",
  "Write a C program that inputs the marks of five subjects (each out of 100) and prints the total marks and the percentage.",
  r'''```
#include <stdio.h>

int main(void)
{
    int m1, m2, m3, m4, m5, total;
    float percent;
    printf("Enter marks of five subjects: ");
    scanf("%d %d %d %d %d", &m1, &m2, &m3, &m4, &m5);
    total = m1 + m2 + m3 + m4 + m5;
    percent = total * 100.0 / 500;
    printf("Total marks = %d\n", total);
    printf("Percentage = %.2f%%\n", percent);
    return 0;
}
```
Sample run:
Enter marks of five subjects: 85 78 90 66 72
Total marks = 391
Percentage = 78.20%
Note: 100.0 is used so that the division is done in real numbers; %% prints the % sign.'''),
 ("3.5", "medium", "a",
  "Explain the character input/output functions getch(), getche(), getchar() and the string functions gets() and puts(). "
  "Write a C program that reads a character and prints the character and its ASCII code.",
  r'''getch(): reads one character from the keyboard without showing it and without waiting for Enter (conio.h). Often used to pause the output screen.
getche(): reads one character, shows (echoes) it on the screen and does not wait for Enter (conio.h).
getchar(): reads one character, shows it and accepts it only after Enter is pressed (stdio.h).
gets(): reads a complete line of text, including spaces, into a character array until Enter is pressed (stdio.h); it is unsafe because it
does not check the size of the array, so fgets() is preferred in newer C.
puts(): displays a string and then moves the cursor to the next line (stdio.h).
Program:
```
#include <stdio.h>

int main(void)
{
    char ch;
    puts("Type a character and press Enter:");
    ch = getchar();
    printf("You typed %c\n", ch);
    printf("Its ASCII code is %d\n", ch);
    return 0;
}
```
Sample run: typing A gives
You typed A
Its ASCII code is 65'''),
 ("3.4", "hard", "a",
  "Write a C program that inputs a time in seconds and converts it into hours, minutes and seconds. For example, 3725 seconds is 1 hour, 2 minutes and 5 seconds.",
  r'''```
#include <stdio.h>

int main(void)
{
    long total;
    int h, m, s;
    printf("Enter time in seconds: ");
    scanf("%ld", &total);
    h = total / 3600;
    m = (total % 3600) / 60;
    s = total % 60;
    printf("%d hours, %d minutes, %d seconds\n", h, m, s);
    return 0;
}
```
Sample run:
Enter time in seconds: 3725
1 hours, 2 minutes, 5 seconds
Working: 3725 / 3600 = 1 hour; 3725 % 3600 = 125 and 125 / 60 = 2 minutes; 3725 % 60 = 5 seconds.'''),
 ("3.4", "medium", "a",
  "Write a C program that inputs two numbers and swaps (exchanges) their values without using a third variable. Show the values before and after swapping.",
  r'''```
#include <stdio.h>

int main(void)
{
    int a, b;
    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);
    printf("Before swapping: a = %d, b = %d\n", a, b);
    a = a + b;
    b = a - b;
    a = a - b;
    printf("After swapping: a = %d, b = %d\n", a, b);
    return 0;
}
```
Sample run:
Enter two numbers: 15 40
Before swapping: a = 15, b = 40
After swapping: a = 40, b = 15
Working: a = 15 + 40 = 55; b = 55 - 40 = 15; a = 55 - 15 = 40.'''),
])

# ---------------------------------------------------------------- 4 Control Structure
U[4] = dict(MCQ=[
 ("4.1", "easy", "Which control structure executes statements one after another in the order in which they are written?",
  ["Sequence", "Selection", "Repetition", "Iteration"],
  "In a sequence structure each statement runs once, in order."),
 ("4.2", "easy", "Which statement is used in C to execute a statement only when a condition is true?",
  ["if", "for", "while", "printf"],
  "The if statement tests a condition and runs its body only if the condition is true."),
 ("4.5", "easy", "Which keyword is used inside a switch statement to transfer control out of the switch?",
  ["break", "case", "default", "switch"],
  "break ends the switch so that the following cases are not executed."),
 ("4.5", "medium", "In a switch statement, the statements that run when no case value matches are written under:",
  ["default", "else", "otherwise", "break"],
  "The optional default label handles every value not listed in the cases."),
 ("4.6", "medium", "The conditional (ternary) operator in C is written as:",
  ["?:", "&&", "==", "::"],
  "It has three operands: condition ? value1 : value2."),
 ("4.3", "medium", "In an if-else statement, the else block is executed when the condition is:",
  ["False", "True", "Greater than one", "A character"],
  "If the condition is true the if block runs; otherwise the else block runs."),
 ("4.5", "medium", "The expression tested by a switch statement must be of type:",
  ["int or char", "float", "double", "string"],
  "switch works only with integer-type values, which include characters; real numbers and strings are not allowed."),
 ("4.4", "medium", "An if statement written inside the body of another if statement is called a:",
  ["Nested if", "Switch statement", "Loop", "Compound operator"],
  "Placing one if inside another is called nesting."),
 ("4.6", "hard", "What is the value of max after these statements?  int a = 8, b = 12, max;  max = (a > b) ? a : b;",
  ["12", "8", "1", "0"],
  "a > b is false, so the value after the colon, b = 12, is assigned."),
 ("4.2", "hard", "What is printed by this code?  int x = 5;  if (x = 0) printf(\"A\"); else printf(\"B\");",
  ["B", "A", "AB", "Nothing"],
  "x = 0 is an assignment, not a comparison; its value is 0 (false), so the else part prints B."),
 ("4.5", "hard", "If the break statement is left out at the end of a matching case in a switch statement:",
  ["Execution falls through to the statements of the following cases", "The compiler gives a syntax error",
   "The program stops immediately", "Only the default case is executed"],
  "Without break, control continues into the next case until a break or the end of switch is reached."),
 ("4.3", "medium", "Which structure is most suitable for assigning grades from ranges of marks, such as 80 and above, 70 to 79 and so on?",
  ["else-if ladder", "Simple if", "do-while loop", "switch with float cases"],
  "Ranges are tested with relational conditions one after another in an else-if ladder; switch cannot test ranges."),
], SHORT=[
 ("4.5", "medium", "Explain the switch statement with its syntax and an example.",
  "The switch statement selects one of many blocks of statements according to the value of an integer or character expression.\n"
  "Syntax:\n```\nswitch (expression)\n{\n    case value1:\n        statements;\n        break;\n    case value2:\n        statements;\n"
  "        break;\n    default:\n        statements;\n}\n```\n"
  "The value of the expression is compared with each case value. The matching case is executed and break takes control out of the switch. "
  "If no case matches, default is executed.\n"
  "Example: switch (day) { case 1: printf(\"Monday\"); break; case 2: printf(\"Tuesday\"); break; default: printf(\"Other day\"); }"),
 ("4.3", "easy", "Write a C program that inputs a number and tells whether it is even or odd.",
  r'''```
#include <stdio.h>

int main(void)
{
    int n;
    printf("Enter a number: ");
    scanf("%d", &n);
    if (n % 2 == 0)
        printf("%d is even\n", n);
    else
        printf("%d is odd\n", n);
    return 0;
}
```
Sample run: Enter a number: 17
17 is odd'''),
 ("4.6", "medium", "What is the conditional operator? Write a statement that uses it to store the larger of two numbers a and b in big.",
  "The conditional (ternary) operator ?: is a short form of a simple if-else statement. It has three operands.\n"
  "Syntax: condition ? expression1 : expression2\n"
  "If the condition is true, the result is expression1; otherwise it is expression2.\n"
  "Statement: big = (a > b) ? a : b;\nFor a = 4 and b = 9, big becomes 9."),
 ("4.4", "medium", "What is a nested if statement? Give an example.",
  "When an if or if-else statement is written inside another if or else block, it is called a nested if. The inner condition is checked "
  "only when the outer condition allows control to reach it.\n"
  "Example:\n```\nif (marks >= 33)\n{\n    if (marks >= 80)\n        printf(\"Passed with A1 grade\");\n    else\n        printf(\"Passed\");\n}\n"
  "else\n    printf(\"Failed\");\n```"),
 ("4.2", "easy", "Differentiate between the if statement and the if-else statement.",
  "The if statement executes a statement or block only when the condition is true; when it is false nothing is done and control moves to "
  "the next statement. Example: if (marks >= 33) printf(\"Pass\");\n"
  "The if-else statement has two blocks: the if block runs when the condition is true and the else block runs when it is false, so one of "
  "the two always runs. Example: if (marks >= 33) printf(\"Pass\"); else printf(\"Fail\");"),
 ("4.3", "medium", "Write a C program that inputs a year and checks whether it is a leap year.",
  r'''A year is a leap year if it is divisible by 4 but not by 100, or if it is divisible by 400.
```
#include <stdio.h>

int main(void)
{
    int y;
    printf("Enter a year: ");
    scanf("%d", &y);
    if ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0)
        printf("%d is a leap year\n", y);
    else
        printf("%d is not a leap year\n", y);
    return 0;
}
```
Sample runs: 2024 is a leap year; 1900 is not a leap year; 2000 is a leap year.'''),
 ("4.5", "hard", "Differentiate between the switch statement and the else-if ladder.",
  "1. switch tests only equality of one integer or character expression with constant case values; else-if can test any condition, "
  "including ranges and logical expressions such as marks >= 80 && marks <= 100.\n"
  "2. switch cannot work with float values or strings; else-if can test conditions on any type.\n"
  "3. switch needs break to stop falling into the next case; else-if needs no break.\n"
  "4. When there are many fixed choices (menus, day numbers), switch is easier to read; else-if is better for ranges."),
 ("4.2", "medium", "Write the output of the following code:\n```\nint a = 10, b = 20;\nif (a > b)\n    printf(\"X\");\nif (a != b)\n    printf(\"Y\");\nelse\n    printf(\"Z\");\nif (b % a == 0)\n    printf(\"W\");\n```",
  "Output: YW\nThe first condition 10 > 20 is false, so X is not printed. 10 != 20 is true, so Y is printed and the else part is skipped. "
  "20 % 10 = 0, so the last condition is true and W is printed."),
], LONG=[
 ("4.3", "medium", "a",
  "Write a C program that inputs the marks of a student (out of 100) and prints the grade using an else-if ladder: 80 and above A1, 70–79 A, "
  "60–69 B, 50–59 C, 40–49 D, 33–39 E and below 33 Fail.",
  r'''```
#include <stdio.h>

int main(void)
{
    int marks;
    printf("Enter marks: ");
    scanf("%d", &marks);
    if (marks < 0 || marks > 100)
        printf("Invalid marks\n");
    else if (marks >= 80)
        printf("Grade A1\n");
    else if (marks >= 70)
        printf("Grade A\n");
    else if (marks >= 60)
        printf("Grade B\n");
    else if (marks >= 50)
        printf("Grade C\n");
    else if (marks >= 40)
        printf("Grade D\n");
    else if (marks >= 33)
        printf("Grade E\n");
    else
        printf("Fail\n");
    return 0;
}
```
Sample run: Enter marks: 67
Grade B
The conditions are tested from top to bottom; the first true condition prints its grade and the rest of the ladder is skipped.'''),
 ("4.5", "medium", "a",
  "Write a C program that works as a simple calculator. It inputs two numbers and an operator (+, -, *, /) and uses a switch statement to print the result.",
  r'''```
#include <stdio.h>

int main(void)
{
    float a, b;
    char op;
    printf("Enter first number, operator and second number: ");
    scanf("%f %c %f", &a, &op, &b);
    switch (op)
    {
        case '+':
            printf("Result = %.2f\n", a + b);
            break;
        case '-':
            printf("Result = %.2f\n", a - b);
            break;
        case '*':
            printf("Result = %.2f\n", a * b);
            break;
        case '/':
            if (b != 0)
                printf("Result = %.2f\n", a / b);
            else
                printf("Division by zero is not allowed\n");
            break;
        default:
            printf("Invalid operator\n");
    }
    return 0;
}
```
Sample run: Enter first number, operator and second number: 12 * 3
Result = 36.00'''),
 ("4.1", "medium", "a",
  "What are control structures? Explain sequence, selection and repetition structures. Describe the if and if-else statements with their syntax, "
  "the working of each in words (as a flowchart would show it) and an example.",
  "Control structures decide the order in which the statements of a program are executed.\n"
  "1. Sequence: statements run one after another in the order written.\n"
  "2. Selection (decision): a condition is tested and one of the paths is chosen, e.g. if, if-else, else-if, switch.\n"
  "3. Repetition (loop): a set of statements is repeated while a condition is true, e.g. for, while, do-while.\n"
  "if statement:\nSyntax: if (condition) { statements; }\n"
  "Working: the condition (a diamond in a flowchart) is tested. If it is true, the block is executed and control moves to the next statement; "
  "if it is false, the block is skipped.\nExample: if (age >= 18) printf(\"You can vote\");\n"
  "if-else statement:\nSyntax: if (condition) { statements-1; } else { statements-2; }\n"
  "Working: the condition is tested. The true path executes block 1, the false path executes block 2; both paths then join and the program continues. "
  "Exactly one of the two blocks runs.\nExample: if (n > 0) printf(\"Positive\"); else printf(\"Not positive\");"),
 ("4.4", "hard", "a",
  "Write a C program that inputs three numbers and finds the largest using nested if statements. Explain how it works.",
  r'''```
#include <stdio.h>

int main(void)
{
    int a, b, c, large;
    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);
    if (a > b)
    {
        if (a > c)
            large = a;
        else
            large = c;
    }
    else
    {
        if (b > c)
            large = b;
        else
            large = c;
    }
    printf("Largest = %d\n", large);
    return 0;
}
```
Sample run: Enter three numbers: 14 35 22
Largest = 35
Working: the outer if compares a and b. If a is bigger, the inner if compares a with c; otherwise the inner if in the else part compares b with c.
The bigger value of the inner comparison is the largest of the three.'''),
 ("4.3", "medium", "a",
  "Write a C program that inputs the coefficients a, b and c of a quadratic equation ax² + bx + c = 0 and, using the discriminant b² - 4ac, "
  "prints whether the roots are real and different, real and equal, or imaginary. Also print the real roots.",
  r'''```
#include <stdio.h>
#include <math.h>

int main(void)
{
    float a, b, c, d, r1, r2;
    printf("Enter a, b and c: ");
    scanf("%f %f %f", &a, &b, &c);
    d = b * b - 4 * a * c;
    if (d > 0)
    {
        r1 = (-b + sqrt(d)) / (2 * a);
        r2 = (-b - sqrt(d)) / (2 * a);
        printf("Roots are real and different: %.2f and %.2f\n", r1, r2);
    }
    else if (d == 0)
    {
        r1 = -b / (2 * a);
        printf("Roots are real and equal: %.2f\n", r1);
    }
    else
        printf("Roots are imaginary\n");
    return 0;
}
```
Sample runs:
1 -5 6 gives: Roots are real and different: 3.00 and 2.00
1 -4 4 gives: Roots are real and equal: 2.00
1 2 5 gives: Roots are imaginary
math.h is included for sqrt(); a is assumed to be non-zero.'''),
])

# ---------------------------------------------------------------- 5 Loop Structure
U[5] = dict(MCQ=[
 ("5.1", "easy", "A control structure that executes a set of statements repeatedly is called a:",
  ["Loop", "Selection", "Header file", "Format specifier"],
  "Loops (for, while, do-while) repeat statements while a condition is true."),
 ("5.4", "medium", "Which loop executes its body at least once even if the condition is false at the start?",
  ["do-while", "for", "while", "None of them"],
  "do-while tests its condition after the body, so the body runs at least once."),
 ("5.2", "easy", "Which loop is most suitable when the number of repetitions is known in advance?",
  ["for loop", "while loop", "do-while loop", "switch statement"],
  "The for loop keeps initialisation, condition and increment together in one line, which suits counter-controlled repetition."),
 ("5.3", "medium", "A semicolon must be written after the condition of which loop?",
  ["do-while", "while", "for", "nested for"],
  "The do-while loop ends with while (condition); including a semicolon."),
 ("5.6", "medium", "Which statement skips the remaining statements of the current iteration and starts the next iteration of the loop?",
  ["continue", "break", "default", "return"],
  "continue jumps to the next iteration; break leaves the loop."),
 ("5.6", "easy", "Which statement ends a loop immediately, even if the loop condition is still true?",
  ["break", "continue", "default", "case"],
  "break transfers control to the first statement after the loop."),
 ("5.2", "medium", "How many times does the body of the loop  for (i = 1; i <= 10; i++)  execute?",
  ["10", "9", "11", "Infinite"],
  "i takes the values 1 to 10, which is ten times."),
 ("5.2", "hard", "What is printed by:  for (i = 1; i <= 10; i += 3) printf(\"%d \", i);",
  ["1 4 7 10", "1 3 5 7 9", "1 4 7", "3 6 9"],
  "i starts at 1 and increases by 3: 1, 4, 7, 10; the next value 13 fails the condition."),
 ("5.3", "hard", "What is printed by:  int n = 5;  while (n > 0) { printf(\"%d\", n); n -= 2; }",
  ["531", "5310", "54321", "53"],
  "n takes the values 5, 3 and 1; it then becomes -1 and the loop stops."),
 ("5.5", "medium", "A loop written inside the body of another loop is called a:",
  ["Nested loop", "Infinite loop", "Sentinel", "Counter"],
  "In a nested loop the inner loop completes all its iterations for every iteration of the outer loop."),
 ("5.5", "hard", "How many stars are printed by:  for (i = 1; i <= 3; i++) for (j = 1; j <= 4; j++) printf(\"*\");",
  ["12", "7", "4", "3"],
  "The inner loop prints 4 stars for each of the 3 outer iterations: 3 × 4 = 12."),
 ("5.1", "medium", "A loop whose condition never becomes false is called:",
  ["An infinite loop", "A nested loop", "A counter loop", "A do-while loop"],
  "An infinite loop never ends unless break or some other jump is used."),
], SHORT=[
 ("5.2", "easy", "What is a for loop? Write its syntax with an example.",
  "The for loop repeats a statement or block a fixed number of times. Initialisation, condition and increment/decrement are written together in one line.\n"
  "Syntax: for (initialisation; condition; increment/decrement) { statements; }\n"
  "Working: the initialisation runs once; then the condition is tested; if it is true the body runs, then the increment is done and the "
  "condition is tested again. The loop ends when the condition becomes false.\n"
  "Example: for (i = 1; i <= 5; i++) printf(\"%d \", i); prints 1 2 3 4 5"),
 ("5.3", "medium", "Differentiate between the while and do-while loops.",
  "1. while tests the condition before executing the body (entry-controlled); do-while tests it after executing the body (exit-controlled).\n"
  "2. The body of a while loop may not run at all if the condition is false at the start; the body of do-while always runs at least once.\n"
  "3. Syntax: while (condition) { body } has no semicolon after the condition; do { body } while (condition); needs a semicolon.\n"
  "Example: int i = 10; while (i < 5) printf(\"A\"); prints nothing, but do { printf(\"A\"); } while (i < 5); prints A once."),
 ("5.6", "medium", "Differentiate between the break and continue statements with examples.",
  "break ends the loop (or switch) immediately and control moves to the statement after the loop.\n"
  "continue skips the remaining statements of the current iteration and starts the next iteration.\n"
  "Example: for (i = 1; i <= 5; i++) { if (i == 3) break; printf(\"%d \", i); } prints 1 2\n"
  "for (i = 1; i <= 5; i++) { if (i == 3) continue; printf(\"%d \", i); } prints 1 2 4 5"),
 ("5.2", "medium", "Write a C program that inputs a number and prints its multiplication table up to 10.",
  r'''```
#include <stdio.h>

int main(void)
{
    int n, i;
    printf("Enter a number: ");
    scanf("%d", &n);
    for (i = 1; i <= 10; i++)
        printf("%d x %d = %d\n", n, i, n * i);
    return 0;
}
```
For n = 7 the output starts 7 x 1 = 7, 7 x 2 = 14 and ends 7 x 10 = 70.'''),
 ("5.2", "medium", "Write a C program to find the sum of the first 100 natural numbers using a for loop.",
  r'''```
#include <stdio.h>

int main(void)
{
    int i, sum = 0;
    for (i = 1; i <= 100; i++)
        sum = sum + i;
    printf("Sum = %d\n", sum);
    return 0;
}
```
Output: Sum = 5050'''),
 ("5.5", "medium", "What is a nested loop? Write the output of this code:\n```\nfor (i = 1; i <= 4; i++)\n{\n    for (j = 1; j <= i; j++)\n        printf(\"%d\", j);\n    printf(\"\\n\");\n}\n```",
  "A nested loop is a loop placed inside the body of another loop. For each iteration of the outer loop, the inner loop runs completely.\n"
  "Output:\n1\n12\n123\n1234\n"
  "The outer loop controls the rows (i = 1 to 4) and the inner loop prints the numbers 1 to i in each row."),
 ("5.3", "medium", "Rewrite the following for loop as a while loop:  for (i = 10; i >= 1; i--) printf(\"%d \", i);",
  "```\ni = 10;\nwhile (i >= 1)\n{\n    printf(\"%d \", i);\n    i--;\n}\n```\n"
  "Both loops print 10 9 8 7 6 5 4 3 2 1. The initialisation is written before the while loop and the decrement is written as the last statement of its body."),
 ("5.3", "hard", "Find the output of the following code and state how many times the loop body executes:\n```\nint i = 1, s = 0;\ndo\n{\n    s = s + i;\n    i = i + 2;\n} while (i < 10);\nprintf(\"%d %d\", s, i);\n```",
  "The body runs for i = 1, 3, 5, 7 and 9, i.e. 5 times.\ns = 1 + 3 + 5 + 7 + 9 = 25 and after the last iteration i = 11, which makes the condition false.\nOutput: 25 11"),
], LONG=[
 ("5.2", "medium", "a",
  "Write a C program to find the factorial of a number entered by the user. Explain the working of the loop.",
  r'''The factorial of n is n! = 1 × 2 × 3 × ... × n, and 0! = 1.
```
#include <stdio.h>

int main(void)
{
    int n, i;
    long fact = 1;
    printf("Enter a number: ");
    scanf("%d", &n);
    if (n < 0)
        printf("Factorial of a negative number does not exist\n");
    else
    {
        for (i = 1; i <= n; i++)
            fact = fact * i;
        printf("Factorial of %d = %ld\n", n, fact);
    }
    return 0;
}
```
Sample run: Enter a number: 5
Factorial of 5 = 120
Working: fact starts at 1. For i = 1 to 5 it becomes 1, 2, 6, 24 and 120. long is used because factorials grow very quickly;
a 4-byte long can hold factorials up to 12!.'''),
 ("5.4", "medium", "a",
  "Differentiate between the for, while and do-while loops. Give the syntax of each and write a program fragment that prints 1 to 5 with each loop.",
  "for loop: initialisation, condition and increment are written together; it is used when the number of repetitions is known. "
  "Syntax: for (init; condition; increment) { body }\n"
  "while loop: only the condition is written in the loop heading; initialisation comes before it and the update is written in the body. "
  "It checks the condition first (entry-controlled), so the body may run zero times. Used when repetition depends on a condition. "
  "Syntax: while (condition) { body }\n"
  "do-while loop: the body is written first and the condition is tested at the end (exit-controlled), so the body runs at least once. "
  "A semicolon follows the condition. Syntax: do { body } while (condition);\n"
  "Fragments (each prints 1 2 3 4 5):\n```\nfor (i = 1; i <= 5; i++)\n    printf(\"%d \", i);\n\n"
  "i = 1;\nwhile (i <= 5)\n{\n    printf(\"%d \", i);\n    i++;\n}\n\n"
  "i = 1;\ndo\n{\n    printf(\"%d \", i);\n    i++;\n} while (i <= 5);\n```"),
 ("5.2", "medium", "a",
  "Write a C program that inputs 10 numbers and counts how many of them are even and how many are odd.",
  r'''```
#include <stdio.h>

int main(void)
{
    int i, n, even = 0, odd = 0;
    printf("Enter 10 numbers:\n");
    for (i = 1; i <= 10; i++)
    {
        scanf("%d", &n);
        if (n % 2 == 0)
            even++;
        else
            odd++;
    }
    printf("Even numbers = %d\n", even);
    printf("Odd numbers = %d\n", odd);
    return 0;
}
```
Sample run: for the input 3 8 12 7 5 10 21 4 9 6 the output is
Even numbers = 5
Odd numbers = 5'''),
 ("5.2", "hard", "a",
  "Write a C program that inputs a positive integer n and finds the sum of the series 1 + 1/2 + 1/3 + ... + 1/n.",
  r'''```
#include <stdio.h>

int main(void)
{
    int n, i;
    float sum = 0;
    printf("Enter n: ");
    scanf("%d", &n);
    for (i = 1; i <= n; i++)
        sum = sum + 1.0 / i;
    printf("Sum of the series = %.4f\n", sum);
    return 0;
}
```
Sample run: Enter n: 5
Sum of the series = 2.2833
Note: 1.0 / i is used instead of 1 / i, because 1 / i with two integers gives 0 for every i greater than 1.'''),
 ("5.5", "medium", "a",
  "What is a nested loop? Write a C program that uses nested loops to print the following pattern of 5 rows: row 1 has one star, row 2 has two stars, and so on up to five stars in row 5.",
  r'''A nested loop is a loop inside the body of another loop. For every single iteration of the outer loop, the inner loop runs all of its iterations.
In a pattern, the outer loop usually controls the rows and the inner loop controls the columns (stars in each row).
```
#include <stdio.h>

int main(void)
{
    int i, j;
    for (i = 1; i <= 5; i++)
    {
        for (j = 1; j <= i; j++)
            printf("*");
        printf("\n");
    }
    return 0;
}
```
Output:
*
**
***
****
*****
In row i the inner loop runs i times, so 1 + 2 + 3 + 4 + 5 = 15 stars are printed in all.'''),
 ("5.3", "medium", "a",
  "Write a C program that keeps reading numbers until the user enters 0, and then prints how many numbers were entered and their sum. Use a while loop and explain why it suits this problem.",
  r'''```
#include <stdio.h>

int main(void)
{
    int n, count = 0, sum = 0;
    printf("Enter numbers (0 to stop): ");
    scanf("%d", &n);
    while (n != 0)
    {
        sum = sum + n;
        count++;
        scanf("%d", &n);
    }
    printf("Numbers entered = %d\n", count);
    printf("Sum = %d\n", sum);
    return 0;
}
```
Sample run: Enter numbers (0 to stop): 4 9 15 2 0
Numbers entered = 4
Sum = 30
The while loop suits this problem because the number of repetitions is not known in advance; the loop continues as long as the
condition n != 0 is true. 0 works as a sentinel (end marker) value and is not added.'''),
 ("5.6", "hard", "a",
  "Explain the break and continue statements. Write a C program that inputs a number and checks whether it is prime, using break to stop the loop as soon as a factor is found.",
  r'''break: ends the loop immediately and control passes to the statement after the loop.
continue: skips the rest of the current iteration and moves to the next iteration of the loop.
A prime number is greater than 1 and has no factors other than 1 and itself.
```
#include <stdio.h>

int main(void)
{
    int n, i, prime = 1;
    printf("Enter a number: ");
    scanf("%d", &n);
    if (n < 2)
        prime = 0;
    for (i = 2; i * i <= n; i++)
    {
        if (n % i == 0)
        {
            prime = 0;
            break;
        }
    }
    if (prime)
        printf("%d is a prime number\n", n);
    else
        printf("%d is not a prime number\n", n);
    return 0;
}
```
Sample runs: 29 is a prime number; 91 is not a prime number (91 = 7 x 13, so the loop breaks at i = 7).
Checking divisors only while i * i <= n is enough, because a factor larger than the square root has a partner smaller than it.'''),
])

# ---------------------------------------------------------------- 6 Computer Logic and Gates
U[6] = dict(MCQ=[
 ("6.2", "easy", "Which logic gate gives an output of 1 only when all of its inputs are 1?",
  ["AND", "OR", "NAND", "XOR"],
  "The AND gate is true only if every input is true."),
 ("6.2", "easy", "The NOT gate is also called:",
  ["An inverter", "An adder", "A multiplexer", "A decoder"],
  "A NOT gate inverts its single input: 0 becomes 1 and 1 becomes 0."),
 ("6.2", "medium", "Which gate gives an output of 0 only when all of its inputs are 1?",
  ["NAND", "NOR", "AND", "XNOR"],
  "NAND is AND followed by NOT, so its output is 0 only for all-1 inputs."),
 ("6.2", "medium", "Which two-input gate gives an output of 1 only when its inputs are different?",
  ["XOR", "XNOR", "AND", "NOR"],
  "Exclusive OR is 1 for inputs 01 and 10."),
 ("6.2", "medium", "NAND and NOR gates are called universal gates because:",
  ["Any other gate can be made using only one of these types", "They are used in every computer",
   "They can have unlimited inputs", "They work without electric power"],
  "AND, OR and NOT, and therefore every circuit, can be built from NAND gates alone or NOR gates alone."),
 ("6.7", "easy", "A Karnaugh map for n variables has how many cells?",
  ["2ⁿ", "n²", "2n", "n"],
  "Each cell stands for one input combination, and n variables have 2ⁿ combinations."),
 ("6.7", "medium", "How many cells are there in a Karnaugh map of three variables?",
  ["8", "4", "6", "16"],
  "2³ = 8 cells."),
 ("6.4", "medium", "According to the laws of Boolean algebra, A + 1 is equal to:",
  ["1", "A", "0", "A'"],
  "OR with 1 always gives 1 (null or dominance law)."),
 ("6.4", "medium", "Using ' for NOT, the Boolean expression A · A' is equal to:",
  ["0", "1", "A", "A'"],
  "A variable ANDed with its complement is always 0 (complement law)."),
 ("6.5", "hard", "Using ' for NOT, De Morgan's law states that (A + B)' is equal to:",
  ["A' · B'", "A' + B'", "A · B", "(A · B)'"],
  "The complement of a sum equals the product of the complements."),
 ("6.1", "easy", "In binary logic, a variable can have only two values, which are:",
  ["True and false (1 and 0)", "0 to 9", "A to F", "Positive and negative"],
  "Binary logic works with two states, 1 (true/on) and 0 (false/off)."),
 ("6.3", "medium", "How many rows of input combinations are there in the truth table of a 3-input logic circuit?",
  ["8", "3", "6", "9"],
  "Number of rows = 2ⁿ = 2³ = 8."),
], SHORT=[
 ("6.3", "easy", "Write four properties of a truth table.",
  "1. It lists all possible combinations of the input values; for n inputs there are 2ⁿ rows.\n"
  "2. Each input and the output has its own column, and the entries are only 0 and 1.\n"
  "3. The input combinations are usually written in binary counting order, from 00...0 to 11...1.\n"
  "4. Each row shows the output for that particular combination of inputs, so the table completely describes the logic gate or expression.\n"
  "5. Two expressions are equal if their truth tables give the same output in every row."),
 ("6.2", "medium", "Describe the symbol of a NAND gate and give its Boolean expression and truth table.",
  "Symbol: an AND-gate shape (flat input side and a curved, D-shaped output side) with a small circle (bubble) at the output, showing inversion.\n"
  "Expression: X = (A · B)'\nTruth table (A B → X):\n0 0 → 1\n0 1 → 1\n1 0 → 1\n1 1 → 0\n"
  "The output is 0 only when both inputs are 1."),
 ("6.2", "medium", "Differentiate between XOR and XNOR gates with the help of their truth tables.",
  "XOR (exclusive OR) gives 1 when its inputs are different; X = A ⊕ B = A'B + AB'.\n"
  "XNOR (exclusive NOR) is the complement of XOR; it gives 1 when its inputs are the same; X = (A ⊕ B)' = A'B' + AB.\n"
  "A B | XOR | XNOR\n0 0 |  0  |  1\n0 1 |  1  |  0\n1 0 |  1  |  0\n1 1 |  0  |  1\n"
  "The XNOR symbol is the XOR symbol with a bubble at the output."),
 ("6.5", "medium", "State De Morgan's laws and prove the first law with a truth table.",
  "First law: (A + B)' = A' · B' (the complement of a sum is the product of the complements).\n"
  "Second law: (A · B)' = A' + B' (the complement of a product is the sum of the complements).\n"
  "Proof of the first law:\nA B | A+B | (A+B)' | A' | B' | A'·B'\n0 0 |  0  |   1    | 1  | 1  |  1\n0 1 |  1  |   0    | 1  | 0  |  0\n"
  "1 0 |  1  |   0    | 0  | 1  |  0\n1 1 |  1  |   0    | 0  | 0  |  0\n"
  "The columns (A + B)' and A' · B' are the same in every row, so the law is proved."),
 ("6.4", "medium", "Using the laws of Boolean algebra, show that A + A · B = A and A · (A + B) = A.",
  "A + A·B = A·1 + A·B (identity law, A = A·1)\n= A·(1 + B) (distributive law)\n= A·1 (since 1 + B = 1)\n= A\n"
  "A·(A + B) = A·A + A·B (distributive law)\n= A + A·B (since A·A = A)\n= A (result proved above)\n"
  "These results are called the absorption laws."),
 ("6.6", "medium", "A truth table of two inputs A and B gives output F = 1 only for the input combinations A = 0, B = 1 and A = 1, B = 0. "
  "Write the Boolean expression for F in sum-of-products form and name the gate it represents.",
  "For each row where F = 1, write a product (minterm), complementing a variable that is 0:\n"
  "A = 0, B = 1 → A'B\nA = 1, B = 0 → AB'\nF = A'B + AB'\nThis is the expression of the XOR (exclusive OR) gate, F = A ⊕ B."),
 ("6.3", "medium", "Construct the truth table of the Boolean expression F = A · B + C'.",
  "A B C | A·B | C' | F\n0 0 0 |  0  | 1  | 1\n0 0 1 |  0  | 0  | 0\n0 1 0 |  0  | 1  | 1\n0 1 1 |  0  | 0  | 0\n"
  "1 0 0 |  0  | 1  | 1\n1 0 1 |  0  | 0  | 0\n1 1 0 |  1  | 1  | 1\n1 1 1 |  1  | 0  | 1\n"
  "F is 1 whenever C = 0, and also when A = B = C = 1."),
 ("6.1", "easy", "What is binary logic? Why is it used in digital computers?",
  "Binary logic deals with variables that have only two values, 1 and 0 (true and false), and with logical operations such as AND, OR "
  "and NOT on these values. It was developed by George Boole and is called Boolean algebra.\n"
  "It is used in computers because their electronic circuits have two stable states, such as on and off or high and low voltage, which "
  "represent 1 and 0. All data and every operation inside a computer are carried out by logic circuits built from gates using binary logic."),
], LONG=[
 ("6.2", "medium", "a",
  "What is a logic gate? Explain the AND, OR and NOT gates with their symbols, Boolean expressions and truth tables.",
  "A logic gate is an electronic circuit that performs a logical operation on one or more binary inputs and produces a single binary output. "
  "Gates are the basic building blocks of digital circuits.\n"
  "1. AND gate: output is 1 only when all inputs are 1. Expression X = A · B. Symbol: a D shape with a flat input side and a curved output side.\n"
  "A B → X: 0 0 → 0; 0 1 → 0; 1 0 → 0; 1 1 → 1\n"
  "2. OR gate: output is 1 when at least one input is 1. Expression X = A + B. Symbol: a curved, shield-like shape with a concave input side and a pointed output.\n"
  "A B → X: 0 0 → 0; 0 1 → 1; 1 0 → 1; 1 1 → 1\n"
  "3. NOT gate (inverter): has one input and gives its opposite. Expression X = A'. Symbol: a triangle with a small circle (bubble) at the output.\n"
  "A → X: 0 → 1; 1 → 0"),
 ("6.2", "medium", "a",
  "Explain the NAND, NOR and XOR gates with their expressions and truth tables. Why are NAND and NOR called universal gates? "
  "Show how a NOT gate and an AND gate can be made using only NAND gates.",
  "NAND gate: AND followed by NOT; X = (A · B)'. Output is 0 only when all inputs are 1.\n"
  "NOR gate: OR followed by NOT; X = (A + B)'. Output is 1 only when all inputs are 0.\n"
  "XOR gate: X = A ⊕ B = A'B + AB'. Output is 1 when the inputs are different.\n"
  "A B | NAND | NOR | XOR\n0 0 |  1   |  1  |  0\n0 1 |  1   |  0  |  1\n1 0 |  1   |  0  |  1\n1 1 |  0   |  0  |  0\n"
  "Universal gates: NAND and NOR are called universal because the basic gates AND, OR and NOT, and therefore any logic circuit, can be built "
  "using only NAND gates or only NOR gates. This makes manufacturing chips simpler and cheaper.\n"
  "NOT from NAND: join both inputs of a NAND gate to A; X = (A · A)' = A'.\n"
  "AND from NAND: pass A and B through one NAND gate to get (A · B)', then feed this into a second NAND gate used as a NOT gate; "
  "X = ((A · B)')' = A · B."),
 ("6.7", "hard", "a",
  "What is a Karnaugh map? Simplify the three-variable function F(A, B, C) = Σm(0, 2, 4, 5, 6) using a K-map, describing the map and the groups.",
  "A Karnaugh map (K-map) is a grid of 2ⁿ cells, one for each input combination, used to simplify Boolean expressions. Adjacent cells differ "
  "in only one variable (the columns are in Gray code order 00, 01, 11, 10), so neighbouring 1s can be grouped in pairs, quads or eights "
  "to remove variables. The left and right edges are also adjacent.\n"
  "Map (rows A = 0, 1; columns BC = 00, 01, 11, 10):\n"
  "A = 0: m0 = 1, m1 = 0, m3 = 0, m2 = 1\nA = 1: m4 = 1, m5 = 1, m7 = 0, m6 = 1\n"
  "Groups:\n1. Quad of m0, m2, m4, m6 (the first and last columns, joined by wrapping round the edges). A and B change; C = 0 throughout → C'.\n"
  "2. Pair of m4, m5 (row A = 1, columns 00 and 01). A = 1, B = 0 throughout; C changes → A · B'.\n"
  "Simplified expression: F = C' + A · B'\n"
  "Check: the expression is 1 for 000, 010, 100, 101 and 110, exactly the minterms 0, 2, 4, 5, 6."),
 ("6.4", "medium", "a",
  "State the main laws of Boolean algebra. Use them to simplify F = A · B + A · B' + A' · B.",
  "Using ' for NOT:\nIdentity laws: A + 0 = A; A · 1 = A\nNull (dominance) laws: A + 1 = 1; A · 0 = 0\n"
  "Idempotent laws: A + A = A; A · A = A\nComplement laws: A + A' = 1; A · A' = 0\nInvolution (double complement): (A')' = A\n"
  "Commutative laws: A + B = B + A; A · B = B · A\nAssociative laws: A + (B + C) = (A + B) + C; A · (B · C) = (A · B) · C\n"
  "Distributive laws: A · (B + C) = A·B + A·C; A + B·C = (A + B)·(A + C)\nAbsorption laws: A + A·B = A; A·(A + B) = A\n"
  "Simplification:\nF = A·B + A·B' + A'·B\n= A·(B + B') + A'·B (distributive law)\n= A·1 + A'·B (complement law)\n= A + A'·B (identity law)\n"
  "= (A + A')·(A + B) (distributive law)\n= 1·(A + B)\n= A + B\nSo the expression is equivalent to a single OR gate."),
 ("6.6", "medium", "a",
  "A three-input circuit gives output F = 1 when at least two of its inputs A, B and C are 1 (input combinations 011, 101, 110 and 111), and 0 otherwise. "
  "Make its truth table, write the sum-of-products expression, and simplify it using a K-map.",
  "Truth table (A B C → F): 000 → 0; 001 → 0; 010 → 0; 011 → 1; 100 → 0; 101 → 1; 110 → 1; 111 → 1\n"
  "Sum of products (one minterm for each 1 output):\nF = A'BC + AB'C + ABC' + ABC\n"
  "K-map (rows A = 0, 1; columns BC = 00, 01, 11, 10):\nA = 0: 0 0 1 0\nA = 1: 0 1 1 1\n"
  "Groups (each is a pair that shares the 1 in cell ABC = 111):\n1. m3 and m7 (column BC = 11): B·C\n2. m5 and m7 (row A = 1, columns 01 and 11): A·C\n"
  "3. m7 and m6 (row A = 1, columns 11 and 10): A·B\n"
  "Simplified expression: F = A·B + B·C + A·C\nThis is called a majority circuit; it needs three 2-input AND gates and one 3-input OR gate."),
])

# ---------------------------------------------------------------- 7 World Wide Web and HTML
U[7] = dict(MCQ=[
 ("7.2", "easy", "URL stands for:",
  ["Uniform Resource Locator", "Universal Resource Link", "Uniform Reference Locator", "Universal Routing Language"],
  "A URL is the unique address of a resource on the web."),
 ("7.4", "easy", "HTML stands for:",
  ["HyperText Markup Language", "High Text Machine Language", "HyperText Making Language", "Hyperlink Transfer Markup Language"],
  "HTML is the markup language used to create web pages."),
 ("7.2", "easy", "A program used to open and view web pages is called a:",
  ["Web browser", "Web server", "Search engine", "Compiler"],
  "Chrome, Firefox and Edge are web browsers."),
 ("7.6", "medium", "Which HTML tag is used to create a hyperlink?",
  ["<a>", "<p>", "<img>", "<hr>"],
  "The anchor tag <a> with the href attribute makes a link."),
 ("7.5", "medium", "Which HTML tag inserts a line break?",
  ["<br>", "<hr>", "<p>", "<b>"],
  "<br> moves the following text to the next line; <hr> draws a horizontal line."),
 ("7.5", "medium", "Which HTML tag displays the largest heading?",
  ["<h1>", "<h6>", "<head>", "<title>"],
  "Headings run from <h1> (largest) to <h6> (smallest)."),
 ("7.6", "medium", "Which attribute of the <img> tag gives the name or path of the image file?",
  ["src", "href", "alt", "border"],
  "src (source) tells the browser where the picture is stored."),
 ("7.7", "medium", "Which HTML tag creates a numbered (ordered) list?",
  ["<ol>", "<ul>", "<li>", "<dl>"],
  "<ol> numbers its items; <ul> shows bullets; <li> is each list item."),
 ("7.7", "medium", "In an HTML table, an ordinary data cell is created with the tag:",
  ["<td>", "<tr>", "<table>", "<caption>"],
  "<tr> makes a row and <td> makes a data cell inside the row."),
 ("7.4", "medium", "The text written between <title> and </title> is displayed:",
  ["In the title bar or tab of the browser", "As the main heading of the page", "At the bottom of the page", "As a hyperlink"],
  "The title is part of the head section and appears in the browser tab."),
 ("7.3", "easy", "Websites that publish daily news and current affairs, such as those of newspapers and TV channels, are called:",
  ["News websites", "Search engines", "Web browsers", "Web servers"],
  "News websites provide up-to-date news, articles and videos."),
 ("7.2", "medium", "A website that finds web pages containing the keywords typed by the user is a:",
  ["Search engine", "Web server", "Web browser", "Hyperlink"],
  "Google and Bing are search engines."),
], SHORT=[
 ("7.1", "easy", "What is the internet? Differentiate between a web page, a web browser and a web server.",
  "The internet is a worldwide network of interconnected computer networks that exchange data using common protocols (TCP/IP).\n"
  "Web page: a single document on the web, written in HTML, that can contain text, images and links.\n"
  "Web browser: a program on the user's computer that requests web pages and displays them, e.g. Google Chrome, Mozilla Firefox, Microsoft Edge.\n"
  "Web server: a computer (with server software) that stores websites and sends the requested web pages to browsers over the internet."),
 ("7.4", "medium", "Write the basic structure of an HTML document and explain its parts.",
  r'''```
<html>
<head>
<title>My First Page</title>
</head>
<body>
Contents of the page
</body>
</html>
```
<html> ... </html>: encloses the whole document.
<head> ... </head>: contains information about the page, such as the title, which is not shown in the page itself.
<title> ... </title>: text shown in the browser's title bar or tab.
<body> ... </body>: contains everything displayed in the browser window: text, images, lists, tables and links.'''),
 ("7.2", "medium", "What is a URL? Explain its parts with an example.",
  "A URL (Uniform Resource Locator) is the complete address of a web page or file on the internet.\n"
  "Example: https://www.example.com/news/index.html\n"
  "https: the protocol, i.e. the rules used to transfer the page (HTTP or secure HTTPS).\n"
  "www.example.com: the domain name of the web server; .com is the top-level domain.\n"
  "/news/index.html: the path, i.e. the folder (news) and the file name (index.html) on the server."),
 ("7.6", "medium", "Write HTML code to display an image and to create a hyperlink to a website.",
  r'''Image:
<img src="flower.jpg" alt="A red flower" width="300" height="200">
src gives the image file, alt gives text shown if the image cannot be displayed, and width and height set its size in pixels.
Hyperlink:
<a href="https://www.example.com">Visit our website</a>
href gives the address of the linked page, and the text between <a> and </a> is shown underlined; clicking it opens that page.'''),
 ("7.7", "medium", "Differentiate between ordered and unordered lists in HTML with examples.",
  r'''An ordered list shows its items with numbers or letters and is made with <ol>; an unordered list shows its items with bullets and is made with <ul>.
Each item in both lists is written with <li>.
Ordered list:
```
<ol>
<li>Physics</li>
<li>Chemistry</li>
</ol>
```
displays 1. Physics 2. Chemistry
Unordered list:
```
<ul>
<li>Physics</li>
<li>Chemistry</li>
</ul>
```
displays the items with bullet marks. The type attribute can change the style, e.g. <ol type="A"> or <ul type="square">.'''),
 ("7.2", "easy", "What is a search engine? Name two search engines and explain how one is used.",
  "A search engine is a website that helps users find information on the World Wide Web. It keeps an index of millions of web pages and "
  "shows a list of links to pages that match the keywords typed by the user.\n"
  "Examples: Google, Bing, Yahoo.\n"
  "Use: open the search engine in a browser, type keywords (e.g. \"BISE Peshawar date sheet\") in the search box and press Enter; then click a link in the results to open that page."),
 ("7.4", "medium", "What is an HTML tag? Differentiate between container tags and empty tags. What is an attribute?",
  "A tag is an HTML command written inside angle brackets, such as <p>, that tells the browser how to display content.\n"
  "Container (paired) tags have an opening and a closing tag and enclose content, e.g. <b>Bold</b>, <p> ... </p>.\n"
  "Empty (single) tags have no closing tag and enclose no content, e.g. <br>, <hr>, <img>.\n"
  "An attribute gives extra information about a tag and is written inside the opening tag as name=\"value\", "
  "e.g. <img src=\"logo.png\" width=\"100\"> or <a href=\"page2.html\">."),
 ("7.3", "easy", "What are informational and news websites? Give examples.",
  "Informational websites provide facts and knowledge on different topics, such as education, health, science or government services, "
  "e.g. online encyclopedias like Wikipedia, educational and board websites, and government portals.\n"
  "News websites publish current news, articles, pictures and videos that are updated many times a day, e.g. the websites of newspapers "
  "and TV channels such as Dawn, The News and BBC News. They let users read the latest news at any time and often keep archives of older news."),
], LONG=[
 ("7.1", "medium", "a",
  "Explain the internet and the World Wide Web. Define the following: web page, website, web browser, web server, URL and hyperlink.",
  "Internet: a global network of millions of computers and networks connected together, which communicate using the TCP/IP protocols. "
  "It provides services such as the web, e-mail, file transfer, chatting and video calls.\n"
  "World Wide Web (WWW): a service of the internet consisting of a huge collection of linked documents (web pages) stored on web servers "
  "around the world and accessed through browsers using HTTP. It was developed by Tim Berners-Lee in 1989. The internet is the network; "
  "the WWW is one service that runs on it.\n"
  "Web page: a single document on the WWW, written in HTML, containing text, images, audio, video and links.\n"
  "Website: a collection of related web pages under one domain name, e.g. a school's site; its first page is the home page.\n"
  "Web browser: a program used to request and display web pages, e.g. Chrome, Firefox, Edge.\n"
  "Web server: a computer that stores websites and sends web pages to browsers when they request them.\n"
  "URL: the unique address of a web page, e.g. https://www.example.com/index.html.\n"
  "Hyperlink: a text or image on a web page that, when clicked, opens another page or another part of the same page; link text is usually underlined and blue."),
 ("7.7", "medium", "a",
  "Explain the HTML tags used to create a table. Write HTML code for a table with a border, having the column headings Name, Class and Marks and the records of three students.",
  r'''<table> ... </table>: creates the table; the border attribute draws lines around the cells.
<tr> ... </tr>: creates a table row.
<th> ... </th>: creates a heading cell (bold and centred).
<td> ... </td>: creates a data cell.
<caption>: gives a title to the table.
```
<html>
<head>
<title>Result</title>
</head>
<body>
<table border="1">
<caption>Class 10 Result</caption>
<tr>
<th>Name</th>
<th>Class</th>
<th>Marks</th>
</tr>
<tr>
<td>Ahmad</td>
<td>10</td>
<td>945</td>
</tr>
<tr>
<td>Ayesha</td>
<td>10</td>
<td>1012</td>
</tr>
<tr>
<td>Bilal</td>
<td>10</td>
<td>880</td>
</tr>
</table>
</body>
</html>
```
The browser shows a table with a border, a caption, one heading row and three data rows.'''),
 ("7.5", "medium", "a",
  "Explain the following HTML formatting tags with examples: <h1> to <h6>, <p>, <br>, <hr>, <b>, <i> and <u>. Write a short web page that uses them.",
  r'''<h1> to <h6>: headings; <h1> is the largest and <h6> the smallest.
<p>: makes a paragraph; the browser leaves a blank line before and after it.
<br>: line break; starts a new line without a blank line (empty tag).
<hr>: draws a horizontal line (rule) across the page (empty tag).
<b>: makes text bold. <i>: makes text italic. <u>: underlines text.
```
<html>
<head>
<title>Formatting</title>
</head>
<body>
<h1>Khyber Pakhtunkhwa</h1>
<h3>Famous Places</h3>
<hr>
<p>Swat is called the <b>Switzerland of the East</b>.</p>
<p><i>Peshawar</i> is one of the oldest cities.<br>
The <u>Khyber Pass</u> is near Peshawar.</p>
</body>
</html>
```'''),
 ("7.4", "hard", "a",
  "Write a complete HTML document for a page titled \"My School\". It should have a main heading, a paragraph about the school, an image of the school "
  "(file school.jpg), an ordered list of three subjects and a link to the website https://www.example.com. Explain the main tags you use.",
  r'''```
<html>
<head>
<title>My School</title>
</head>
<body>
<h1>Government High School</h1>
<p>Our school was founded in 1975. It has science labs, a computer lab and a big playground.</p>
<img src="school.jpg" alt="Picture of the school" width="400" height="250">
<h2>Subjects</h2>
<ol>
<li>Computer Science</li>
<li>Physics</li>
<li>Mathematics</li>
</ol>
<p>For more information <a href="https://www.example.com">click here</a>.</p>
</body>
</html>
```
Explanation:
<html> encloses the document; <head> holds the <title>, which appears in the browser tab.
<body> contains the visible content. <h1> and <h2> make headings, and <p> makes paragraphs.
<img> displays the picture; src names the file, alt gives replacement text, and width and height set the size.
<ol> with <li> makes a numbered list of subjects.
<a href="..."> creates a hyperlink; the text "click here" opens the given website when clicked.'''),
 ("7.6", "medium", "a",
  "What is a hyperlink? Explain the anchor tag and its href attribute. How can you make (i) a link to another website, (ii) a link to another page of the same website, "
  "(iii) an e-mail link and (iv) an image that works as a link? Give HTML code for each.",
  r'''A hyperlink is text or an image on a web page that opens another web page, file or part of a page when it is clicked. Text links are
usually shown underlined and in blue.
The anchor tag <a> ... </a> creates a hyperlink. Its href (hypertext reference) attribute holds the address of the destination; the
content between the opening and closing tags is what the user clicks. The target="_blank" attribute opens the link in a new tab.
(i) Link to another website (absolute URL):
<a href="https://www.example.com">Visit Example</a>
(ii) Link to another page of the same website (relative address):
<a href="contact.html">Contact Us</a>
(iii) E-mail link (opens the e-mail program):
<a href="mailto:info@example.com">Send us an e-mail</a>
(iv) Image as a link (an <img> tag placed inside <a>):
<a href="gallery.html"><img src="photo.jpg" alt="Open gallery" width="150"></a>'''),
])
