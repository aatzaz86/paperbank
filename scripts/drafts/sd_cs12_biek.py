# -*- coding: utf-8 -*-
"""Computer Science XII (HSSC-II) — Sindh boards, BIEK Karachi Model Paper 2026, Paper II Option I: Programming using
'C' (with DBMS / MS-Access), old STBB Computer Science XII book. Units follow the topics the BIEK 2026 model paper asks
(15 MCQ x 1; Section B any 10 of 15 short x 3; Section C any 3 of 5 long x 10). Written in our own words from standard
HSSC-II content; every item has English and Urdu (⟨ ⟩ = code, keywords, operators and English terms read left-to-right).
All C programs are standard C (no conio.h) and were compiled and run with gcc; expression values were checked in C.
MCQ:  (sec, diff, q, q_ur, [correct, w, w, w], [ur_correct, ur_w, ur_w, ur_w], why)
SHORT (3 marks): (sec, diff, q, q_ur, ans)
LONG (10 marks, whole question): (sec, diff, q, q_ur, ans)"""

UNITS = {
 1: "Database Fundamentals",
 2: "Microsoft Access",
 3: "Introduction to C",
 4: "Data Types, Variables and Operators",
 5: "Input and Output",
 6: "Decision Making",
 7: "Loops",
 8: "Functions",
}

SECS = {
 "1.1": "Data, information, file system and DBMS", "1.2": "Advantages and components of DBMS; DBA",
 "1.3": "Data models", "1.4": "Keys", "1.5": "Relationships",
 "2.1": "Access objects", "2.2": "Field data types and field properties", "2.3": "Creating tables",
 "2.4": "Queries", "2.5": "Forms and reports",
 "3.1": "History of C and programming basics", "3.2": "Compiler, linker, loader and IDE",
 "3.3": "Structure of a C program and main()", "3.4": "Preprocessor directives and comments", "3.5": "Errors",
 "4.1": "Identifiers, reserved words and constants", "4.2": "Data types and variables",
 "4.3": "Arithmetic, relational and logical operators", "4.4": "Assignment, increment/decrement and conditional operators",
 "4.5": "Precedence, C expressions and evaluation",
 "5.1": "printf and format specifiers", "5.2": "Escape sequences", "5.3": "scanf and the address operator",
 "5.4": "Character and string input/output",
 "6.1": "if and if-else", "6.2": "else-if ladder and nested if", "6.3": "switch statement", "6.4": "Conditional operator",
 "7.1": "for loop", "7.2": "while and do-while loops", "7.3": "Nested loops and patterns",
 "7.4": "break and continue", "7.5": "Loop programs: tables, factorial and sums",
 "8.1": "Built-in and user-defined functions", "8.2": "Prototype, definition and call",
 "8.3": "Arguments and return values", "8.4": "Local and global variables",
 "8.5": "Characteristics and advantages of functions",
}

U = {}

# ───────────────────────── Unit 1: Database Fundamentals ─────────────────────────
U[1] = dict(MCQ=[
("1.1", "easy", "A collection of logically related data stored in an organised way is called a:", "منطقی طور پر باہم متعلق ڈیٹا کا منظم ذخیرہ کہلاتا ہے:",
 ["database", "spreadsheet", "compiler", "protocol"], ["ڈیٹا بیس", "اسپریڈ شیٹ", "کمپائلر", "پروٹوکول"],
 "A database is an organised collection of related data."),
("1.1", "easy", "In a database table, a single row that holds all the data about one item is called a:", "ڈیٹا بیس ٹیبل میں ایک قطار جو کسی ایک چیز کا سارا ڈیٹا رکھتی ہے کہلاتی ہے:",
 ["record", "field", "key", "query"], ["ریکارڈ", "فیلڈ", "⟨key⟩", "⟨query⟩"],
 "A row is a record (tuple); a column is a field (attribute)."),
("1.1", "medium", "The same data stored in more than one file is called:", "ایک ہی ڈیٹا کا ایک سے زیادہ فائلوں میں محفوظ ہونا کہلاتا ہے:",
 ["data redundancy", "data integrity", "data security", "data independence"], ["ڈیٹا کی تکرار ⟨(redundancy)⟩", "ڈیٹا کی سالمیت ⟨(integrity)⟩", "ڈیٹا کا تحفظ", "ڈیٹا کی خود مختاری"],
 "Redundancy (duplication) is a main problem of file-based systems."),
("1.2", "easy", "The person responsible for the overall control and management of a database is the:", "ڈیٹا بیس کے مجموعی کنٹرول اور انتظام کا ذمہ دار شخص ہے:",
 ["database administrator", "end user", "data entry operator", "network technician"], ["ڈیٹا بیس ایڈمنسٹریٹر ⟨(DBA)⟩", "اینڈ یوزر", "ڈیٹا انٹری آپریٹر", "نیٹ ورک ٹیکنیشن"],
 "The DBA designs, secures, backs up and maintains the database."),
("1.2", "medium", "Which of the following is an advantage of a DBMS over a file system?", "درج ذیل میں سے کون سا فائل سسٹم کے مقابلے میں ⟨DBMS⟩ کا فائدہ ہے؟",
 ["reduced data redundancy", "more duplicate data", "no data sharing", "no security controls"], ["ڈیٹا کی تکرار میں کمی", "زیادہ دہرایا ہوا ڈیٹا", "ڈیٹا کی شراکت نہ ہونا", "تحفظ کا کوئی نظام نہ ہونا"],
 "A DBMS stores data centrally, so duplication is reduced."),
("1.3", "easy", "A data model in which data is stored in two-dimensional tables is the:", "وہ ڈیٹا ماڈل جس میں ڈیٹا دو جہتی ٹیبلز میں محفوظ ہوتا ہے:",
 ["relational model", "hierarchical model", "network model", "tree model"], ["ریلیشنل ماڈل", "ہائرارکیکل ماڈل", "نیٹ ورک ماڈل", "ٹری ماڈل"],
 "The relational model stores data in relations (tables)."),
("1.3", "medium", "In the hierarchical data model, records are arranged in a:", "ہائرارکیکل ڈیٹا ماڈل میں ریکارڈز کس صورت میں ترتیب دیے جاتے ہیں؟",
 ["tree (parent–child) structure", "single flat table", "random list", "circular ring only"], ["درخت نما (والد–اولاد) ڈھانچے میں", "ایک سادہ ٹیبل میں", "بے ترتیب فہرست میں", "صرف دائرہ نما حلقے میں"],
 "Each child has only one parent in a hierarchical model."),
("1.4", "easy", "A field that uniquely identifies each record in a table is the:", "جو فیلڈ ٹیبل کے ہر ریکارڈ کی منفرد شناخت کرے وہ ہے:",
 ["primary key", "foreign key", "composite field", "memo field"], ["⟨primary key⟩", "⟨foreign key⟩", "⟨composite field⟩", "⟨memo field⟩"],
 "A primary key has a unique, non-empty value for every record."),
("1.4", "medium", "A field in one table that refers to the primary key of another table is a:", "ایک ٹیبل کی وہ فیلڈ جو دوسرے ٹیبل کی ⟨primary key⟩ کا حوالہ دے:",
 ["foreign key", "candidate key", "super table", "index card"], ["⟨foreign key⟩", "⟨candidate key⟩", "⟨super table⟩", "⟨index card⟩"],
 "A foreign key links two tables."),
("1.4", "hard", "All fields that could serve as the primary key of a table are called:", "کسی ٹیبل کی وہ تمام فیلڈز جو ⟨primary key⟩ بن سکتی ہوں کہلاتی ہیں:",
 ["candidate keys", "foreign keys", "secondary fields", "lookup fields"], ["⟨candidate keys⟩", "⟨foreign keys⟩", "⟨secondary fields⟩", "⟨lookup fields⟩"],
 "One candidate key is chosen as primary; the rest are alternate keys."),
("1.5", "medium", "The relationship between 'Class teacher' and 'Students' of a class, where one teacher has many students, is:", "ایک کلاس ٹیچر اور اس کی کلاس کے طلبہ کا تعلق، جس میں ایک ٹیچر کے بہت سے طلبہ ہوں، ہے:",
 ["one-to-many", "one-to-one", "many-to-many", "none"], ["⟨one-to-many⟩", "⟨one-to-one⟩", "⟨many-to-many⟩", "کوئی نہیں"],
 "One record on one side matches many on the other side."),
("1.5", "medium", "Students and courses, where a student takes many courses and a course has many students, form a:", "طلبہ اور کورسز، جہاں ایک طالب علم کئی کورس لے اور ایک کورس میں کئی طلبہ ہوں، بناتے ہیں:",
 ["many-to-many relationship", "one-to-one relationship", "one-to-many relationship", "primary key"], ["⟨many-to-many⟩ تعلق", "⟨one-to-one⟩ تعلق", "⟨one-to-many⟩ تعلق", "⟨primary key⟩"],
 "Many-to-many is usually stored with a third (junction) table."),
], SHORT=[
("1.1", "easy", "Differentiate between data and information. Give an example.", "ڈیٹا اور معلومات میں فرق بیان کیجیے۔ ایک مثال دیجیے۔",
 "Data is a collection of raw, unprocessed facts and figures, e.g. the names of students and their marks in each subject. Information is data that has been processed and organised so that it is meaningful and useful for decisions, e.g. a result card showing each student's total, percentage and position. Data is the input of processing; information is its output."),
("1.1", "medium", "What are the drawbacks of the traditional file system that a DBMS overcomes?", "روایتی فائل سسٹم کی وہ خامیاں کیا ہیں جو ⟨DBMS⟩ دور کرتا ہے؟",
 "(i) Data redundancy — the same data is repeated in many files, wasting space. (ii) Data inconsistency — copies of the same data may not match after an update. (iii) Difficult data access and sharing — a new program must be written for each new report, and files of one department are not easily shared. (iv) Poor security and integrity controls. A DBMS stores data centrally and controls access, removing these problems."),
("1.2", "easy", "Write any three advantages of a DBMS.", "⟨DBMS⟩ کے کوئی سے تین فوائد لکھیے۔",
 "(i) Reduced redundancy and better consistency, because data is stored once in a central place. (ii) Data sharing — many users and programs can use the same data at the same time. (iii) Security — passwords and access rights allow only authorised users to see or change data. Other advantages: data integrity through validation rules, easy querying, and backup and recovery."),
("1.2", "medium", "Name and briefly describe the components of a DBMS environment.", "⟨DBMS⟩ ماحول کے اجزا کے نام لکھیے اور مختصر وضاحت کیجیے۔",
 "(i) Hardware — computers, storage devices and network on which the database runs. (ii) Software — the DBMS itself (e.g. MS Access, Oracle) with the operating system and application programs. (iii) Data — the actual data and the metadata (data about data) stored in the database. (iv) Users — the DBA, database designers, programmers and end users. (v) Procedures — the rules and instructions for using and running the database."),
("1.2", "medium", "Write any three responsibilities of a database administrator (DBA).", "ڈیٹا بیس ایڈمنسٹریٹر ⟨(DBA)⟩ کی کوئی سی تین ذمہ داریاں لکھیے۔",
 "(i) Designing the structure (schema) of the database and deciding how data is stored. (ii) Granting and controlling access rights so that only authorised users can read or change data (security). (iii) Taking regular backups and restoring the database after a failure. The DBA also monitors performance, installs DBMS upgrades and enforces data standards and integrity rules."),
("1.3", "medium", "What is a data model? Name its three main types.", "ڈیٹا ماڈل کیا ہے؟ اس کی تین بنیادی اقسام کے نام لکھیے۔",
 "A data model is a way of describing how data is organised and stored in a database and how the relationships among data are represented. Main types: (i) hierarchical model — data in a tree of parent and child records; (ii) network model — records linked as a graph, so a child can have many parents; (iii) relational model — data stored in tables (relations) linked through common fields."),
("1.4", "easy", "Differentiate between a primary key and a foreign key with an example.", "⟨primary key⟩ اور ⟨foreign key⟩ میں مثال کے ساتھ فرق بیان کیجیے۔",
 "A primary key is a field (or set of fields) that uniquely identifies each record of a table; it cannot be repeated or left empty, e.g. RollNo in the Students table. A foreign key is a field in one table that refers to the primary key of another table and is used to link the two tables; it can repeat, e.g. RollNo in the Marks table, which refers to Students.RollNo."),
("1.5", "medium", "What is a relationship in a database? Explain its types with examples.", "ڈیٹا بیس میں تعلق ⟨(relationship)⟩ کیا ہے؟ اس کی اقسام مثالوں سے واضح کیجیے۔",
 "A relationship is an association between records of two tables through common fields. (i) One-to-one: one record in table A matches only one record in table B, e.g. a student and that student's library card. (ii) One-to-many: one record in A matches many in B, e.g. one department has many employees. (iii) Many-to-many: many records in A match many in B, e.g. students and subjects; it is made with a third (junction) table."),
], LONG=[
("1.2", "medium", "What is a DBMS? Explain its advantages over the traditional file system and describe the components of a DBMS.", "⟨DBMS⟩ کیا ہے؟ روایتی فائل سسٹم کے مقابلے میں اس کے فوائد اور ⟨DBMS⟩ کے اجزا بیان کیجیے۔",
 "A Database Management System (DBMS) is a set of programs that is used to create, store, retrieve, update and manage data in a database, and to control who can use it. Examples: MS Access, Oracle, MySQL, SQL Server.\n"
 "Advantages over the file system:\n"
 "1. Reduced redundancy: data is stored once centrally instead of in many separate files.\n"
 "2. Consistency: since there is only one copy, an update is seen everywhere, so data does not conflict.\n"
 "3. Data sharing: many users and applications can use the same data at the same time.\n"
 "4. Data integrity: validation rules and constraints (e.g. marks between 0 and 100) keep data correct.\n"
 "5. Security: passwords and access rights restrict who may view or change data.\n"
 "6. Data independence: the way data is stored can change without changing application programs.\n"
 "7. Easy access: queries and reports give required information quickly without writing new programs.\n"
 "8. Backup and recovery: the DBMS provides tools to recover data after a failure.\n"
 "Components:\n"
 "1. Hardware: computers, disks and networks that hold and process the database.\n"
 "2. Software: the DBMS, the operating system and application programs.\n"
 "3. Data: the stored data and the data dictionary (metadata).\n"
 "4. Users: database administrator, designers, application programmers and end users.\n"
 "5. Procedures: documented rules for designing, using, backing up and running the database."),
("1.3", "medium", "What is a data model? Explain the hierarchical, network and relational data models with their advantages and disadvantages.", "ڈیٹا ماڈل کیا ہے؟ ہائرارکیکل، نیٹ ورک اور ریلیشنل ڈیٹا ماڈلز ان کے فوائد اور نقصانات کے ساتھ بیان کیجیے۔",
 "A data model is a collection of concepts used to describe the structure of a database — the data, the relationships among data and the rules on them.\n"
 "1. Hierarchical model: data is arranged in a tree structure. The top record is the root; each parent record can have many child records, but each child has only one parent (one-to-many). Example: a school → classes → students. Advantages: simple, fast for one-to-many data, data security through parent–child links. Disadvantages: many-to-many relationships cannot be shown directly; to reach a child we must go through its parent; changes in structure are difficult.\n"
 "2. Network model: an improvement in which records are linked as a graph, so a child (member) can have more than one parent (owner). Many-to-many relationships can be represented. Advantages: more flexible, faster access through links. Disadvantages: complex to design and maintain; programs depend on the structure.\n"
 "3. Relational model: proposed by E. F. Codd (1970). Data is stored in two-dimensional tables (relations) made of rows (records/tuples) and columns (fields/attributes). Tables are linked through common fields — primary and foreign keys. Example: Students(RollNo, Name, Class) and Marks(RollNo, Subject, Marks). Advantages: simple and easy to understand, flexible, any relationship can be made, powerful query languages such as SQL, data independence. Disadvantages: needs more processing power; very large databases may be slower.\n"
 "Most modern DBMSs, including MS Access, are relational."),
("1.4", "medium", "What is a key in a database? Explain primary key, candidate key, alternate key, composite key and foreign key with examples. Also explain types of relationships.", "ڈیٹا بیس میں ⟨key⟩ کیا ہے؟ ⟨primary key⟩، ⟨candidate key⟩، ⟨alternate key⟩، ⟨composite key⟩ اور ⟨foreign key⟩ کی مثالوں سے وضاحت کیجیے۔ تعلقات کی اقسام بھی بیان کیجیے۔",
 "A key is a field or a combination of fields used to identify records uniquely and to link tables.\n"
 "Consider Students(RollNo, CNIC, Name, Class) and Marks(RollNo, SubjectCode, Marks).\n"
 "1. Candidate key: any field (or minimal set of fields) that can uniquely identify each record. In Students, both RollNo and CNIC are candidate keys.\n"
 "2. Primary key: the candidate key chosen to identify records; it must be unique and cannot be empty (null). RollNo is the primary key of Students.\n"
 "3. Alternate key: a candidate key not chosen as primary key, e.g. CNIC.\n"
 "4. Composite key: a key made of two or more fields together. In Marks, RollNo alone repeats and SubjectCode alone repeats, but (RollNo, SubjectCode) together is unique.\n"
 "5. Foreign key: a field in one table that refers to the primary key of another table. RollNo in Marks is a foreign key referring to Students. It may repeat and keeps the two tables linked (referential integrity).\n"
 "Relationships:\n"
 "• One-to-one: each record in A relates to one record in B, e.g. Student – LibraryCard.\n"
 "• One-to-many: one record in A relates to many in B, e.g. one student has many records in Marks. This is the most common type.\n"
 "• Many-to-many: many records in A relate to many in B, e.g. Students and Subjects; it is made using a junction table (here Marks) holding the keys of both tables."),
])

# ───────────────────────── Unit 2: Microsoft Access ─────────────────────────
U[2] = dict(MCQ=[
("2.1", "easy", "MS Access is a:", "⟨MS Access⟩ ایک:",
 ["database management system", "word processor", "spreadsheet program", "operating system"], ["ڈیٹا بیس مینجمنٹ سسٹم ہے", "ورڈ پروسیسر ہے", "اسپریڈ شیٹ پروگرام ہے", "آپریٹنگ سسٹم ہے"],
 "Access is Microsoft's relational DBMS."),
("2.1", "easy", "In MS Access, the object that actually stores the data is the:", "⟨MS Access⟩ میں وہ ⟨object⟩ جو حقیقت میں ڈیٹا محفوظ کرتا ہے:",
 ["table", "report", "macro", "form"], ["⟨table⟩", "⟨report⟩", "⟨macro⟩", "⟨form⟩"],
 "All data is kept in tables; other objects use it."),
("2.1", "medium", "The Access object used to display data in a formatted way for printing is the:", "⟨Access⟩ کا وہ ⟨object⟩ جو ڈیٹا کو پرنٹ کرنے کے لیے ترتیب سے دکھاتا ہے:",
 ["report", "table", "query", "module"], ["⟨report⟩", "⟨table⟩", "⟨query⟩", "⟨module⟩"],
 "Reports present data for printing, with totals and grouping."),
("2.1", "medium", "An Access object that automates a series of actions without writing program code is a:", "⟨Access⟩ کا وہ ⟨object⟩ جو کوڈ لکھے بغیر کئی کاموں کو خودکار بناتا ہے:",
 ["macro", "module", "table", "report"], ["⟨macro⟩", "⟨module⟩", "⟨table⟩", "⟨report⟩"],
 "Macros are lists of actions; modules hold VBA code."),
("2.2", "easy", "The Access data type that automatically gives a unique, increasing number to each new record is:", "⟨Access⟩ کی وہ ⟨data type⟩ جو ہر نئے ریکارڈ کو خود بخود منفرد، بڑھتا ہوا نمبر دیتی ہے:",
 ["AutoNumber", "Number", "Currency", "Memo"], ["⟨AutoNumber⟩", "⟨Number⟩", "⟨Currency⟩", "⟨Memo⟩"],
 "AutoNumber is often used as a primary key."),
("2.2", "medium", "The maximum number of characters a Text (Short Text) field can hold in MS Access is:", "⟨MS Access⟩ میں ⟨Text (Short Text)⟩ فیلڈ زیادہ سے زیادہ کتنے حروف رکھ سکتی ہے؟",
 ["255", "50", "1024", "65,535"], ["⟨255⟩", "⟨50⟩", "⟨1024⟩", "⟨65,535⟩"],
 "Text fields hold up to 255 characters (default size 50 in older versions)."),
("2.2", "medium", "A field that stores only one of two values such as True/False is of data type:", "جو فیلڈ صرف دو قیمتوں میں سے ایک رکھے، جیسے ⟨True/False⟩، اس کی ⟨data type⟩ ہے:",
 ["Yes/No", "Text", "Hyperlink", "OLE Object"], ["⟨Yes/No⟩", "⟨Text⟩", "⟨Hyperlink⟩", "⟨OLE Object⟩"],
 "Yes/No holds Boolean values."),
("2.2", "medium", "A photograph of a student can be stored in an Access table using the data type:", "طالب علم کی تصویر ⟨Access⟩ ٹیبل میں کس ⟨data type⟩ سے محفوظ کی جا سکتی ہے؟",
 ["OLE Object", "Memo", "Currency", "Date/Time"], ["⟨OLE Object⟩", "⟨Memo⟩", "⟨Currency⟩", "⟨Date/Time⟩"],
 "OLE Object (or Attachment) stores pictures, sounds and documents."),
("2.3", "easy", "The view in which the fields and data types of a table are defined is:", "جس ⟨view⟩ میں ٹیبل کی فیلڈز اور ان کی ⟨data types⟩ متعین کی جاتی ہیں وہ ہے:",
 ["Design View", "Datasheet View", "Print Preview", "Form View"], ["⟨Design View⟩", "⟨Datasheet View⟩", "⟨Print Preview⟩", "⟨Form View⟩"],
 "Design View shows field names, types and properties."),
("2.4", "medium", "In an Access query, the criterion to show students with marks of at least 80 is written as:", "⟨Access⟩ کی ⟨query⟩ میں کم از کم ⟨80⟩ نمبر والے طلبہ دکھانے کی شرط یوں لکھی جاتی ہے:",
 [">=80", "<80", "=<80", "<>80"], ["⟨>=80⟩", "⟨<80⟩", "⟨=<80⟩", "⟨<>80⟩"],
 "'At least 80' means greater than or equal to 80."),
("2.4", "medium", "A query that shows a dialog box asking the user to type a value before it runs is a:", "جو ⟨query⟩ چلنے سے پہلے ایک ڈائیلاگ باکس میں صارف سے قیمت پوچھے وہ ہے:",
 ["parameter query", "select query only without criteria", "make-table report", "macro group"], ["⟨parameter query⟩", "شرط کے بغیر صرف ⟨select query⟩", "⟨make-table report⟩", "⟨macro group⟩"],
 "A parameter query asks for its criterion at run time, e.g. [Enter class]."),
("2.5", "easy", "The Access object used mainly for entering and viewing data one record at a time on screen is the:", "⟨Access⟩ کا وہ ⟨object⟩ جو زیادہ تر اسکرین پر ایک ایک ریکارڈ داخل کرنے اور دیکھنے کے لیے استعمال ہوتا ہے:",
 ["form", "report", "module", "macro"], ["⟨form⟩", "⟨report⟩", "⟨module⟩", "⟨macro⟩"],
 "Forms give a user-friendly screen for data entry."),
], SHORT=[
("2.1", "easy", "Name the main objects of an MS Access database and state the use of any three.", "⟨MS Access⟩ ڈیٹا بیس کے بنیادی ⟨objects⟩ کے نام لکھیے اور کسی تین کا استعمال بیان کیجیے۔",
 "Objects: tables, queries, forms, reports, macros and modules (older versions also had data access pages). Tables store the data in rows and columns. Queries select, sort, calculate or update data that meets given conditions. Forms provide screens for entering and viewing data. Reports print data in a formatted, grouped form; macros automate actions and modules hold VBA program code."),
("2.1", "medium", "What is a table in MS Access? Explain the terms field, record and field name.", "⟨MS Access⟩ میں ⟨table⟩ کیا ہے؟ ⟨field⟩، ⟨record⟩ اور ⟨field name⟩ کی وضاحت کیجیے۔",
 "A table is the basic object of an Access database in which data about one subject (e.g. students) is stored in rows and columns. A field is a column that holds one kind of data for every record, e.g. Name or Marks. A record is a row that holds all the fields about one item, e.g. all details of one student. A field name is the label given to a field (up to 64 characters), e.g. RollNo."),
("2.2", "medium", "Write any six data types of MS Access with the kind of data each stores.", "⟨MS Access⟩ کی کوئی سی چھ ⟨data types⟩ اور ہر ایک میں محفوظ ہونے والے ڈیٹا کی قسم لکھیے۔",
 "(i) Text (Short Text): letters, digits and symbols up to 255 characters, e.g. names. (ii) Memo (Long Text): long text such as remarks. (iii) Number: numeric values used in calculations, e.g. marks. (iv) Date/Time: dates and times. (v) Currency: money values, accurate to 4 decimal places. (vi) AutoNumber: a unique number given automatically to each record. Others: Yes/No, OLE Object, Hyperlink and Lookup Wizard."),
("2.2", "medium", "What are field properties? Explain Field Size, Default Value and Validation Rule.", "⟨field properties⟩ کیا ہیں؟ ⟨Field Size⟩، ⟨Default Value⟩ اور ⟨Validation Rule⟩ کی وضاحت کیجیے۔",
 "Field properties are settings in Design View that control how a field stores and displays data. Field Size sets the maximum length of a Text field (up to 255) or the type of number (Byte, Integer, Long Integer, Single, Double). Default Value is the value entered automatically in new records, e.g. 'Karachi' for City. Validation Rule is a condition the data must satisfy, e.g. Between 0 And 100 for Marks; the Validation Text is shown if the rule is broken."),
("2.3", "medium", "Write the steps to create a table in Design View and set its primary key.", "⟨Design View⟩ میں ٹیبل بنانے اور اس کی ⟨primary key⟩ مقرر کرنے کے مراحل لکھیے۔",
 "(1) Open the database; on the Create tab click Table Design (older versions: Tables → Create table in Design view). (2) Type each field name in the Field Name column and choose its Data Type; add a description if needed. (3) Set field properties such as Field Size. (4) Select the field that identifies each record (e.g. RollNo) and click Primary Key; a key symbol appears. (5) Save the table with a name, e.g. Students, and switch to Datasheet View to enter records."),
("2.4", "medium", "What is a query? Name any three types of queries in MS Access.", "⟨query⟩ کیا ہے؟ ⟨MS Access⟩ میں ⟨queries⟩ کی کوئی سی تین اقسام کے نام لکھیے۔",
 "A query is a database object that asks a question about the data in one or more tables and shows only the records and fields that meet given criteria; it can also sort data and do calculations. Types: (i) select query — retrieves and displays data; (ii) parameter query — asks the user for a value when it runs; (iii) action queries — update, delete, append or make-table queries that change data. Crosstab queries summarise data in rows and columns."),
("2.5", "easy", "Differentiate between a form and a report in MS Access.", "⟨MS Access⟩ میں ⟨form⟩ اور ⟨report⟩ میں فرق بیان کیجیے۔",
 "A form is used mainly on the screen to enter, view, edit and delete data, usually one record at a time, in a user-friendly layout with text boxes and buttons. A report is used to present data from tables or queries in a formatted way, mainly for printing; it can group and sort records and show totals and summaries, but data cannot be entered or edited through a report."),
], LONG=[
("2.2", "medium", "Explain the data types available in MS Access. Give the use and an example of each.", "⟨MS Access⟩ میں دستیاب ⟨data types⟩ کی وضاحت کیجیے۔ ہر ایک کا استعمال اور مثال دیجیے۔",
 "A data type decides what kind of values a field can hold, how much space it uses and which operations can be done on it.\n"
 "1. Text (Short Text): letters, digits and symbols up to 255 characters; used for names, addresses and phone numbers that are not used in calculations. Example: Name = 'Ahmed Ali'.\n"
 "2. Memo (Long Text): long text of more than 255 characters, up to 65,535 characters when typed; used for remarks or descriptions.\n"
 "3. Number: numeric values used in calculations; its Field Size can be Byte, Integer, Long Integer, Single or Double. Example: Marks = 78.\n"
 "4. Date/Time: dates and times from the years 100 to 9999, with formats such as Short Date. Example: DateOfBirth = 14/08/2008.\n"
 "5. Currency: money values, accurate to 15 digits before and 4 digits after the decimal point, without rounding errors. Example: Fee = Rs 2,500.\n"
 "6. AutoNumber: a unique sequential (or random) number given automatically when a record is added; cannot be edited; often used as a primary key. Example: StudentID = 1, 2, 3 …\n"
 "7. Yes/No: only one of two values — Yes/No, True/False or On/Off. Example: FeePaid = Yes.\n"
 "8. OLE Object: objects such as pictures, sound files, Word or Excel documents linked or embedded in the field. Example: a student's photograph.\n"
 "9. Hyperlink: a web or e-mail address or a path to a file, which opens when clicked. Example: www.example.com.\n"
 "10. Lookup Wizard: creates a field whose value is chosen from a list or from another table. Example: Class chosen from a list XI, XII.\n"
 "(Newer versions also have Attachment and Calculated data types.)"),
("2.1", "medium", "Describe the objects of an MS Access database: tables, queries, forms, reports, macros and modules.", "⟨MS Access⟩ ڈیٹا بیس کے ⟨objects⟩ بیان کیجیے: ⟨tables، queries، forms، reports، macros⟩ اور ⟨modules⟩۔",
 "An Access database is stored in one file (.mdb in older versions, .accdb in newer ones) that contains several kinds of objects:\n"
 "1. Tables: the basic objects that store all the data in rows (records) and columns (fields). Every other object gets its data from tables. A table has a Design View (to define fields, data types, properties and the primary key) and a Datasheet View (to enter and see data).\n"
 "2. Queries: used to ask questions about the data — to select particular fields and records that meet criteria, sort them, combine data from related tables and do calculations. Action queries can update, delete, append data or make new tables.\n"
 "3. Forms: screens for entering, viewing and editing data in a friendly layout, usually one record at a time, with text boxes, combo boxes and command buttons. They reduce errors in data entry.\n"
 "4. Reports: present data from tables or queries in a printed, formatted layout with headers, footers, grouping, sorting and totals, e.g. a class result sheet.\n"
 "5. Macros: lists of actions (such as OpenForm, PrintReport) that run automatically, e.g. when a button is clicked, without writing program code.\n"
 "6. Modules: collections of procedures written in Visual Basic for Applications (VBA) for tasks too complex for macros.\n"
 "(Access 2000–2003 also had data access pages for showing data on the web.)"),
("2.4", "hard", "What is a query? Explain the steps to create a select query in Design View that shows the names and marks of students who obtained more than 60 marks, sorted by marks. Also explain parameter and action queries.", "⟨query⟩ کیا ہے؟ ⟨Design View⟩ میں ایسی ⟨select query⟩ بنانے کے مراحل بیان کیجیے جو ⟨60⟩ سے زیادہ نمبر لینے والے طلبہ کے نام اور نمبر، نمبروں کی ترتیب سے دکھائے۔ ⟨parameter⟩ اور ⟨action queries⟩ کی بھی وضاحت کیجیے۔",
 "A query is an object that retrieves particular data from one or more tables according to given conditions (criteria). Its result looks like a table (a dynaset) and always shows the current data.\n"
 "Steps for the select query (table Students with fields RollNo, Name, Marks):\n"
 "1. On the Create tab click Query Design (older versions: Queries → Create query in Design view).\n"
 "2. In the Show Table box select Students, click Add, then Close. The field list appears in the upper part of the window.\n"
 "3. Double-click Name and Marks to place them in the design grid (QBE grid).\n"
 "4. In the Criteria row under Marks type >60.\n"
 "5. In the Sort row under Marks choose Descending (or Ascending).\n"
 "6. Click Run (!) to see the result in Datasheet View.\n"
 "7. Save the query, e.g. as qryAbove60.\n"
 "Other criteria examples: Between 50 And 80; \"Karachi\" for a text field; Like \"A*\" for names starting with A.\n"
 "Parameter query: instead of a fixed value, a prompt in square brackets is typed in the Criteria row, e.g. [Enter class:]. When the query runs, a dialog box asks the user for the value, so the same query can be used for different values.\n"
 "Action queries change data: Update query (changes values, e.g. add 5 marks), Delete query (removes records meeting criteria), Append query (adds records to another table) and Make-table query (creates a new table from the result). Crosstab queries summarise data in a grid."),
])

# ───────────────────────── Unit 3: Introduction to C ─────────────────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The C language was developed by:", "⟨C⟩ زبان کس نے تیار کی؟",
 ["Dennis Ritchie", "Charles Babbage", "Bjarne Stroustrup", "Blaise Pascal"], ["⟨Dennis Ritchie⟩", "⟨Charles Babbage⟩", "⟨Bjarne Stroustrup⟩", "⟨Blaise Pascal⟩"],
 "Dennis Ritchie created C at Bell Laboratories in the early 1970s."),
("3.1", "medium", "C was developed at Bell Laboratories mainly to write the operating system:", "⟨C⟩ کو ⟨Bell Laboratories⟩ میں بنیادی طور پر کون سا آپریٹنگ سسٹم لکھنے کے لیے تیار کیا گیا؟",
 ["UNIX", "MS-DOS", "Windows", "Linux"], ["⟨UNIX⟩", "⟨MS-DOS⟩", "⟨Windows⟩", "⟨Linux⟩"],
 "Most of UNIX was rewritten in C in 1973."),
("3.1", "medium", "C is directly derived from the language:", "⟨C⟩ براہِ راست کس زبان سے اخذ کی گئی؟",
 ["B", "Pascal", "FORTRAN", "COBOL"], ["⟨B⟩", "⟨Pascal⟩", "⟨FORTRAN⟩", "⟨COBOL⟩"],
 "BCPL led to B (Ken Thompson), which led to C."),
("3.1", "easy", "A person who writes computer programs is called a:", "کمپیوٹر پروگرام لکھنے والا شخص کہلاتا ہے:",
 ["programmer", "operator", "end user", "data entry clerk"], ["پروگرامر", "آپریٹر", "اینڈ یوزر", "ڈیٹا انٹری کلرک"],
 "A programmer designs, writes and tests programs."),
("3.2", "easy", "A program that translates a complete C source program into machine code is a:", "جو پروگرام مکمل ⟨C⟩ سورس پروگرام کو مشینی کوڈ میں ترجمہ کرے وہ ہے:",
 ["compiler", "linker", "loader", "editor"], ["کمپائلر", "لنکر", "لوڈر", "ایڈیٹر"],
 "The compiler converts source code into object code."),
("3.2", "medium", "The program that combines object code with library code to make an executable file is the:", "جو پروگرام آبجیکٹ کوڈ کو لائبریری کوڈ کے ساتھ ملا کر قابلِ عمل ⟨(executable)⟩ فائل بناتا ہے:",
 ["linker", "loader", "compiler", "preprocessor"], ["لنکر", "لوڈر", "کمپائلر", "پری پروسیسر"],
 "The linker resolves calls such as printf() to library code."),
("3.2", "medium", "The program that places an executable program into main memory for running is the:", "جو پروگرام قابلِ عمل پروگرام کو چلانے کے لیے مین میموری میں رکھتا ہے:",
 ["loader", "linker", "editor", "debugger"], ["لوڈر", "لنکر", "ایڈیٹر", "ڈی بگر"],
 "The loader copies the program into RAM and starts it."),
("3.3", "easy", "Execution of every C program begins from the function:", "ہر ⟨C⟩ پروگرام کا عمل کس ⟨function⟩ سے شروع ہوتا ہے؟",
 ["main()", "start()", "printf()", "begin()"], ["⟨main()⟩", "⟨start()⟩", "⟨printf()⟩", "⟨begin()⟩"],
 "main() is the entry point of a C program."),
("3.3", "easy", "Every C statement is terminated by a:", "⟨C⟩ کا ہر ⟨statement⟩ کس پر ختم ہوتا ہے؟",
 ["semicolon ;", "colon :", "full stop .", "comma ,"], ["سیمی کولن ⟨;⟩", "کولن ⟨:⟩", "فل اسٹاپ ⟨.⟩", "کوما ⟨,⟩"],
 "The semicolon is the statement terminator."),
("3.4", "easy", "Preprocessor directives in C begin with the symbol:", "⟨C⟩ میں ⟨preprocessor directives⟩ کس علامت سے شروع ہوتی ہیں؟",
 ["#", "$", "@", "&"], ["⟨#⟩", "⟨$⟩", "⟨@⟩", "⟨&⟩"],
 "Directives such as #include and #define start with #."),
("3.4", "medium", "The directive #define PI 3.14159 is used to:", "⟨#define PI 3.14159⟩ کس لیے استعمال ہوتی ہے؟",
 ["define a symbolic constant (macro)", "include a header file", "declare a float variable", "print the value of PI"], ["علامتی مستقل ⟨(macro)⟩ متعین کرنے کے لیے", "ہیڈر فائل شامل کرنے کے لیے", "⟨float⟩ متغیر ڈکلیئر کرنے کے لیے", "⟨PI⟩ کی قیمت پرنٹ کرنے کے لیے"],
 "The preprocessor replaces every PI with 3.14159 before compiling."),
("3.4", "medium", "A multi-line comment in C is written between:", "⟨C⟩ میں کئی سطروں کا ⟨comment⟩ کن کے درمیان لکھا جاتا ہے؟",
 ["/* and */", "<!-- and -->", "{ and }", "( and )"], ["⟨/*⟩ اور ⟨*/⟩", "⟨<!--⟩ اور ⟨-->⟩", "⟨{⟩ اور ⟨}⟩", "⟨(⟩ اور ⟨)⟩"],
 "Text between /* and */ is ignored by the compiler; // starts a one-line comment in C99."),
("3.5", "medium", "Missing a semicolon at the end of a statement causes a:", "کسی ⟨statement⟩ کے آخر میں سیمی کولن نہ لگانے سے پیدا ہوتی ہے:",
 ["syntax error", "logical error", "run-time error", "linker error only"], ["⟨syntax error⟩", "⟨logical error⟩", "⟨run-time error⟩", "صرف ⟨linker error⟩"],
 "Breaking the grammar rules of C is a syntax error found by the compiler."),
("3.5", "hard", "A program that compiles and runs but gives the wrong answer because the formula is wrong has a:", "جو پروگرام کمپائل ہو کر چل جائے مگر غلط فارمولے کی وجہ سے غلط جواب دے، اس میں ہوتی ہے:",
 ["logical error", "syntax error", "missing header error", "linker error"], ["⟨logical error⟩", "⟨syntax error⟩", "ہیڈر فائل نہ ہونے کی خرابی", "⟨linker error⟩"],
 "Logical errors are not detected by the compiler."),
], SHORT=[
("3.1", "easy", "Write a short note on the history of C.", "⟨C⟩ کی تاریخ پر مختصر نوٹ لکھیے۔",
 "C was developed by Dennis Ritchie at AT&T Bell Laboratories, USA, in 1972. It grew out of the language B (Ken Thompson), which itself came from BCPL (Martin Richards). C was used to rewrite the UNIX operating system. In 1978 Kernighan and Ritchie published 'The C Programming Language', and in 1989 ANSI standardised the language (ANSI C). C is a middle-level, structured, portable language."),
("3.1", "medium", "Write any four features (characteristics) of the C language.", "⟨C⟩ زبان کی کوئی سی چار خصوصیات لکھیے۔",
 "(i) Structured language — programs are divided into functions and use if, switch and loops. (ii) Middle-level — it has high-level statements and also low-level features such as pointers and bit operators, so it is used for system programming. (iii) Portable — a C program can be compiled and run on different computers with little or no change. (iv) Fast and efficient, with a small set of 32 keywords and a rich library of built-in functions."),
("3.2", "medium", "Differentiate between a compiler and an interpreter.", "کمپائلر اور انٹرپریٹر میں فرق بیان کیجیے۔",
 "A compiler translates the whole source program into machine code (object code) in one go and lists all the errors together; the executable file can then run many times without the compiler, so execution is fast. C uses a compiler. An interpreter translates and executes one statement at a time, stopping at the first error; no object file is produced, so the program must be translated each time it runs and execution is slower (e.g. BASIC)."),
("3.2", "medium", "Explain the steps of preparing and running a C program (editing, compiling, linking, loading).", "⟨C⟩ پروگرام تیار کرنے اور چلانے کے مراحل (ایڈیٹنگ، کمپائلنگ، لنکنگ، لوڈنگ) بیان کیجیے۔",
 "(1) Editing: the program is typed in an editor and saved as a source file, e.g. prog.c. (2) Preprocessing and compiling: the preprocessor handles #include and #define, then the compiler checks syntax and converts the source into an object file (prog.obj / prog.o). (3) Linking: the linker joins the object file with library functions (such as printf) to make an executable file (prog.exe). (4) Loading: the loader puts the executable into memory and the CPU executes it."),
("3.2", "easy", "What is an IDE? Write any two of its facilities.", "⟨IDE⟩ کیا ہے؟ اس کی کوئی سی دو سہولتیں لکھیے۔",
 "An IDE (Integrated Development Environment) is software that provides all the tools needed to develop a program in one window, e.g. Turbo C++, Code::Blocks or Dev-C++. Facilities: (i) an editor to type and save programs, with features such as colour highlighting; (ii) a compiler and linker run with one command or key (e.g. Ctrl+F9 in Turbo C); it also has a debugger to find errors and on-line help."),
("3.3", "medium", "Explain the basic structure of a C program with an example.", "⟨C⟩ پروگرام کا بنیادی ڈھانچہ ایک مثال کے ساتھ بیان کیجیے۔",
 "A C program has: (i) preprocessor directives such as #include <stdio.h>; (ii) global declarations (optional); (iii) the main() function, where execution starts; (iv) the body of main() between braces { }, containing declarations and statements, each ending with a semicolon; (v) other user-defined functions (optional).\n#include <stdio.h>\nint main(void)\n{\n    printf(\"Welcome to C\\n\");\n    return 0;\n}"),
("3.4", "medium", "What are #include and #define? Give an example of each.", "⟨#include⟩ اور ⟨#define⟩ کیا ہیں؟ ہر ایک کی مثال دیجیے۔",
 "Both are preprocessor directives, processed before compilation. #include inserts the contents of a header file into the program so that its library functions can be used, e.g. #include <stdio.h> for printf() and scanf(), or #include <math.h> for sqrt(). #define creates a symbolic constant or macro; the preprocessor replaces the name with its value everywhere, e.g. #define PI 3.14159 — note that no semicolon or equal sign is used."),
("3.4", "easy", "What are comments in C? Why are they used? Write the two ways of writing them.", "⟨C⟩ میں ⟨comments⟩ کیا ہیں؟ یہ کیوں استعمال ہوتے ہیں؟ انہیں لکھنے کے دو طریقے لکھیے۔",
 "Comments are explanatory notes written in a program for human readers; the compiler ignores them. They explain what the program or a statement does, making the program easier to understand, debug and modify later. Ways: (i) multi-line comment between /* and */, e.g. /* program to find area */; (ii) single-line comment starting with // (allowed in C99 and C++), e.g. // read the radius."),
("3.5", "medium", "Name and explain the three types of errors in C programs.", "⟨C⟩ پروگراموں میں خرابیوں کی تین اقسام کے نام لکھیے اور ان کی وضاحت کیجیے۔",
 "(i) Syntax errors: violation of the grammar rules of C, e.g. a missing semicolon or misspelled keyword (prinf); the compiler detects them and the program does not compile. (ii) Run-time errors: occur while the program is running, e.g. division by zero or opening a missing file; the program stops abnormally. (iii) Logical errors: the program runs but gives wrong results because of a wrong formula or logic, e.g. writing a + b / 2 for an average; they are found only by testing."),
], LONG=[
("3.3", "medium", "Explain the structure of a C program in detail. Write a program that displays your name, class and college on separate lines and explain each line of it.", "⟨C⟩ پروگرام کا ڈھانچہ تفصیل سے بیان کیجیے۔ ایک پروگرام لکھیے جو آپ کا نام، جماعت اور کالج الگ الگ سطروں پر دکھائے، اور اس کی ہر سطر کی وضاحت کیجیے۔",
 "A C program is made of the following parts:\n"
 "1. Documentation section (comments): describes the program, e.g. /* Program to display details */.\n"
 "2. Preprocessor directives: lines beginning with #, processed before compilation. #include adds header files (stdio.h for input/output functions); #define defines symbolic constants.\n"
 "3. Global declarations: variables or function prototypes declared outside all functions, usable by every function (optional).\n"
 "4. main() function: every C program must have exactly one main(); execution starts at its first statement. 'int main(void)' means main returns an integer to the operating system and takes no arguments.\n"
 "5. Body of main(): enclosed in braces { }. It contains variable declarations and executable statements; every statement ends with a semicolon. 'return 0;' ends main and reports successful completion.\n"
 "6. User-defined functions: other functions written by the programmer and called from main() (optional).\n"
 "Program:\n"
 "/* Display student details */\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    printf(\"Name: Sana Ahmed\\n\");\n"
 "    printf(\"Class: XII\\n\");\n"
 "    printf(\"College: Govt. Degree College\\n\");\n"
 "    return 0;\n"
 "}\n"
 "Explanation: the first line is a comment. #include <stdio.h> makes printf() available. int main(void) starts the main function and { opens its body. Each printf() prints the text inside double quotes; \\n moves the cursor to the next line, so the three items appear on separate lines. return 0; ends the program successfully and } closes main()."),
("3.2", "medium", "What is a compiler? Explain the role of the editor, preprocessor, compiler, linker and loader in creating and running a C program. Also explain the types of errors.", "کمپائلر کیا ہے؟ ⟨C⟩ پروگرام بنانے اور چلانے میں ایڈیٹر، پری پروسیسر، کمپائلر، لنکر اور لوڈر کا کردار بیان کیجیے۔ خرابیوں کی اقسام بھی بیان کیجیے۔",
 "A compiler is system software that translates a whole program written in a high-level language (source code) into machine language (object code) at once and reports the errors it finds.\n"
 "Steps in creating and running a C program:\n"
 "1. Editor: the programmer types the source program and saves it with the extension .c (e.g. area.c). IDEs such as Turbo C or Code::Blocks contain a built-in editor.\n"
 "2. Preprocessor: before compilation it carries out directives — copies header files named in #include and replaces symbolic constants made by #define; comments are removed.\n"
 "3. Compiler: checks each statement for syntax errors and lists them; if there are none it converts the program into an object file (.obj or .o) in machine language.\n"
 "4. Linker: the object file does not contain the code of library functions such as printf() and sqrt(). The linker joins the object file with these library routines (and other object files) and produces an executable file (.exe).\n"
 "5. Loader: when the program is run, the loader copies the executable file from disk into main memory and passes control to its first instruction, so the CPU executes it and the output appears.\n"
 "Types of errors:\n"
 "• Syntax errors: breaking the rules of the language (missing semicolon, undeclared variable, misspelt keyword); detected by the compiler.\n"
 "• Linker errors: e.g. a called function cannot be found in any library.\n"
 "• Run-time errors: occur during execution, e.g. division by zero; the program may stop abnormally.\n"
 "• Logical errors: wrong logic or formula, so wrong output; found only by testing with known data. Removing errors is called debugging."),
("3.1", "easy", "Write a detailed note on the history and features of the C language. Why is C called a middle-level language?", "⟨C⟩ زبان کی تاریخ اور خصوصیات پر تفصیلی نوٹ لکھیے۔ ⟨C⟩ کو ⟨middle-level⟩ زبان کیوں کہا جاتا ہے؟",
 "History: In 1967 Martin Richards developed BCPL. Ken Thompson used it to create the language B in 1970 for early UNIX. In 1972 Dennis Ritchie at AT&T Bell Laboratories developed C from B by adding data types and other features. In 1973 most of the UNIX operating system was rewritten in C. In 1978 Brian Kernighan and Dennis Ritchie published 'The C Programming Language' (K&R C). The American National Standards Institute approved a standard in 1989 (ANSI C / C89); later standards are C99 and C11. Languages such as C++, Java and C# are based on C's syntax.\n"
 "Features:\n"
 "1. Structured: a program is divided into functions; it uses sequence, selection and loops, making programs easy to read and debug.\n"
 "2. Portable: programs written on one computer can run on another with little change.\n"
 "3. Efficient and fast: compiled C code runs quickly and uses little memory.\n"
 "4. Small set of keywords (32 in ANSI C) and a rich standard library (stdio.h, math.h, string.h).\n"
 "5. Rich set of operators and data types.\n"
 "6. Pointers and dynamic memory allocation allow direct memory handling.\n"
 "7. Extensible: users can add their own functions to the library.\n"
 "8. Case-sensitive: 'sum' and 'Sum' are different names.\n"
 "Middle-level language: C combines features of high-level languages (English-like statements, functions, loops, portability) with features of low-level languages (pointers, bitwise operators, direct access to memory and hardware). Therefore it is used both for application programs and for system software such as operating systems, compilers and device drivers."),
])

# ───────────────────────── Unit 4: Data Types, Variables and Operators ─────────────────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Which of the following is a valid identifier in C?", "درج ذیل میں سے کون سا ⟨C⟩ میں درست ⟨identifier⟩ ہے؟",
 ["total_marks", "2ndValue", "total marks", "float"], ["⟨total_marks⟩", "⟨2ndValue⟩", "⟨total marks⟩", "⟨float⟩"],
 "An identifier starts with a letter or underscore, has no spaces and is not a keyword."),
("4.1", "medium", "The number of keywords (reserved words) in ANSI C is:", "⟨ANSI C⟩ میں ⟨keywords (reserved words)⟩ کی تعداد ہے:",
 ["32", "24", "48", "64"], ["⟨32⟩", "⟨24⟩", "⟨48⟩", "⟨64⟩"],
 "ANSI C (C89) defines 32 keywords."),
("4.1", "easy", "Which of the following is a reserved word in C?", "درج ذیل میں سے کون سا ⟨C⟩ کا ⟨reserved word⟩ ہے؟",
 ["while", "main", "printf", "scanf"], ["⟨while⟩", "⟨main⟩", "⟨printf⟩", "⟨scanf⟩"],
 "while is a keyword; main, printf and scanf are function names."),
("4.2", "easy", "The data type used to store a single character in C is:", "⟨C⟩ میں ایک حرف محفوظ کرنے کے لیے استعمال ہونے والی ⟨data type⟩ ہے:",
 ["char", "int", "float", "double"], ["⟨char⟩", "⟨int⟩", "⟨float⟩", "⟨double⟩"],
 "char occupies one byte and holds one character."),
("4.2", "medium", "A variable that must hold the value 3.75 should be declared as:", "جس متغیر میں ⟨3.75⟩ کی قیمت رکھنی ہو اسے کس طرح ڈکلیئر کیا جائے؟",
 ["float", "int", "char", "unsigned int"], ["⟨float⟩", "⟨int⟩", "⟨char⟩", "⟨unsigned int⟩"],
 "Values with a fractional part need float or double."),
("4.3", "easy", "The % operator in C gives the:", "⟨C⟩ میں ⟨%⟩ آپریٹر دیتا ہے:",
 ["remainder of integer division", "percentage", "quotient", "square root"], ["عددی تقسیم کا باقی", "فیصد", "حاصلِ تقسیم", "جذر"],
 "% is the modulus (remainder) operator, used with integers."),
("4.3", "easy", "The value of the C expression 17 % 5 is:", "⟨C⟩ کے اظہار ⟨17 % 5⟩ کی قیمت ہے:",
 ["2", "3", "3.4", "12"], ["⟨2⟩", "⟨3⟩", "⟨3.4⟩", "⟨12⟩"],
 "17 = 5 × 3 + 2, so the remainder is 2."),
("4.3", "medium", "If a and b are int variables with a = 7 and b = 2, the value of a / b is:", "اگر ⟨a⟩ اور ⟨b⟩ ⟨int⟩ متغیر ہوں اور ⟨a = 7⟩، ⟨b = 2⟩ تو ⟨a / b⟩ کی قیمت ہے:",
 ["3", "3.5", "4", "1"], ["⟨3⟩", "⟨3.5⟩", "⟨4⟩", "⟨1⟩"],
 "Integer division drops the fractional part."),
("4.3", "medium", "The operator used to test whether two values are equal is:", "دو قیمتوں کے برابر ہونے کی جانچ کے لیے استعمال ہونے والا آپریٹر ہے:",
 ["==", "=", "!=", "=>"], ["⟨==⟩", "⟨=⟩", "⟨!=⟩", "⟨=>⟩"],
 "== compares; = assigns."),
("4.3", "medium", "The value of the expression (10 > 5) && (3 > 7) is:", "اظہار ⟨(10 > 5) && (3 > 7)⟩ کی قیمت ہے:",
 ["0", "1", "10", "7"], ["⟨0⟩", "⟨1⟩", "⟨10⟩", "⟨7⟩"],
 "&& is true only when both conditions are true; 3 > 7 is false."),
("4.4", "medium", "After int x = 5, y; y = x++; the values of y and x are:", "⟨int x = 5, y; y = x++;⟩ کے بعد ⟨y⟩ اور ⟨x⟩ کی قیمتیں ہیں:",
 ["y = 5, x = 6", "y = 6, x = 6", "y = 6, x = 5", "y = 5, x = 5"], ["⟨y = 5, x = 6⟩", "⟨y = 6, x = 6⟩", "⟨y = 6, x = 5⟩", "⟨y = 5, x = 5⟩"],
 "Post-increment uses the old value first, then increases x."),
("4.4", "medium", "After int a = 5, b; b = ++a; the value of b is:", "⟨int a = 5, b; b = ++a;⟩ کے بعد ⟨b⟩ کی قیمت ہے:",
 ["6", "5", "4", "7"], ["⟨6⟩", "⟨5⟩", "⟨4⟩", "⟨7⟩"],
 "Pre-increment increases a first, then uses the new value."),
("4.4", "easy", "The statement x += 5; is equivalent to:", "⟨x += 5;⟩ کس کے مساوی ہے؟",
 ["x = x + 5;", "x = 5;", "x == x + 5;", "x = x * 5;"], ["⟨x = x + 5;⟩", "⟨x = 5;⟩", "⟨x == x + 5;⟩", "⟨x = x * 5;⟩"],
 "+= is a compound assignment operator."),
("4.5", "medium", "Among the operators *, +, && and =, the one with the highest precedence is:", "⟨*⟩، ⟨+⟩، ⟨&&⟩ اور ⟨=⟩ میں سب سے زیادہ ترجیح ⟨(precedence)⟩ والا آپریٹر ہے:",
 ["*", "+", "&&", "="], ["⟨*⟩", "⟨+⟩", "⟨&&⟩", "⟨=⟩"],
 "Multiplicative operators bind tighter than additive, logical and assignment operators."),
("4.5", "medium", "The value of the C expression 5 + 3 * 2 - 8 / 4 is:", "⟨C⟩ کے اظہار ⟨5 + 3 * 2 - 8 / 4⟩ کی قیمت ہے:",
 ["9", "14", "2", "11"], ["⟨9⟩", "⟨14⟩", "⟨2⟩", "⟨11⟩"],
 "3 * 2 = 6 and 8 / 4 = 2 first, then 5 + 6 − 2 = 9."),
], SHORT=[
("4.1", "easy", "What is an identifier? Write the rules for naming identifiers in C.", "⟨identifier⟩ کیا ہے؟ ⟨C⟩ میں ⟨identifiers⟩ کے نام رکھنے کے اصول لکھیے۔",
 "An identifier is a name given by the programmer to a variable, constant, function or array. Rules: (i) it may contain letters, digits and the underscore (_) only; (ii) the first character must be a letter or an underscore, not a digit; (iii) no spaces or special symbols such as $, # or - are allowed; (iv) a keyword cannot be used as an identifier; (v) C is case-sensitive, so Total and total are different. Valid: marks, _sum, roll_no; invalid: 2nd, roll no, int."),
("4.1", "easy", "What are reserved words (keywords)? Give any six examples.", "⟨reserved words (keywords)⟩ کیا ہیں؟ کوئی سی چھ مثالیں دیجیے۔",
 "Reserved words are words whose meaning is already fixed in the C language; they are used only for their intended purpose and cannot be used as identifiers (names of variables or functions). They are written in lowercase. ANSI C has 32 keywords. Examples: int, float, char, if, else, for, while, do, switch, break, continue, return, void."),
("4.1", "medium", "What is a constant? Explain the types of constants in C with examples.", "⟨constant⟩ کیا ہے؟ ⟨C⟩ میں ⟨constants⟩ کی اقسام مثالوں سے واضح کیجیے۔",
 "A constant is a value that does not change during the execution of a program. Types: (i) integer constants — whole numbers, e.g. 25, -340; (ii) floating-point (real) constants — numbers with a decimal point or exponent, e.g. 3.14, 2.5e3; (iii) character constants — a single character in single quotes, e.g. 'A', '5'; (iv) string constants — characters in double quotes, e.g. \"Karachi\". Symbolic constants are named with #define or const, e.g. #define PI 3.14159."),
("4.3", "medium", "Explain the modulus operator (%) with examples. Write a C statement to check whether n is even.", "ماڈیولس آپریٹر ⟨(%)⟩ کی مثالوں سے وضاحت کیجیے۔ ⟨n⟩ کے جفت ہونے کی جانچ کا ⟨C statement⟩ لکھیے۔",
 "The modulus operator % gives the remainder after dividing one integer by another; both operands must be integers. Examples: 17 % 5 = 2, 20 % 4 = 0, 7 % 10 = 7. It is used to test divisibility, even/odd numbers and to separate digits (n % 10 gives the last digit).\nif (n % 2 == 0)\n    printf(\"Even\");\nelse\n    printf(\"Odd\");"),
("4.4", "medium", "Differentiate between pre-increment and post-increment operators with an example.", "⟨pre-increment⟩ اور ⟨post-increment⟩ آپریٹرز میں مثال کے ساتھ فرق بیان کیجیے۔",
 "Both ++x (pre-increment) and x++ (post-increment) add 1 to x. In pre-increment, x is increased first and then its new value is used in the expression. In post-increment, the current value of x is used first and then x is increased. Example: with x = 5, y = ++x; gives y = 6, x = 6; but with x = 5, y = x++; gives y = 5, x = 6. Similarly --x and x-- decrease by 1."),
("4.5", "hard", "Evaluate the following C expressions, where a = 10, b = 4 and c = 3 are int variables: (i) a + b * c (ii) a / b + a % b (iii) a - b / c * 2 (iv) (a > b) && (b < c) || !c", "درج ذیل ⟨C⟩ اظہارات کی قیمت معلوم کیجیے، جہاں ⟨a = 10⟩، ⟨b = 4⟩ اور ⟨c = 3⟩ ⟨int⟩ متغیرات ہیں: (i) ⟨a + b * c⟩ (ii) ⟨a / b + a % b⟩ (iii) ⟨a - b / c * 2⟩ (iv) ⟨(a > b) && (b < c) || !c⟩",
 "(i) b * c = 12 first, then 10 + 12 = 22.\n(ii) a / b = 10 / 4 = 2 (integer division), a % b = 2, so 2 + 2 = 4.\n(iii) b / c = 4 / 3 = 1, then 1 * 2 = 2, then 10 - 2 = 8.\n(iv) (10 > 4) is 1, (4 < 3) is 0, so 1 && 0 = 0; !c = !3 = 0; 0 || 0 = 0."),
("4.5", "medium", "Write the following formulas as C statements: (i) area = πr² (ii) s = ut + ½at² (iii) x = (−b + √(b² − 4ac)) / 2a (iv) F = (9/5)C + 32", "درج ذیل فارمولوں کو ⟨C statements⟩ کی صورت میں لکھیے: (i) ⟨area = πr²⟩ (ii) ⟨s = ut + ½at²⟩ (iii) ⟨x = (−b + √(b² − 4ac)) / 2a⟩ (iv) ⟨F = (9/5)C + 32⟩",
 "(i) area = 3.14159 * r * r;\n(ii) s = u * t + 0.5 * a * t * t;\n(iii) x = (-b + sqrt(b * b - 4 * a * c)) / (2 * a);   /* needs #include <math.h> */\n(iv) f = 9.0 / 5.0 * c + 32;   /* 9 / 5 would give 1 in integer division */"),
("4.5", "medium", "Write the following as C expressions: (i) simple interest = PRT/100 (ii) volume of a sphere = (4/3)πr³ (iii) y = mx + c (iv) average of three numbers a, b and c.", "درج ذیل کو ⟨C⟩ اظہارات کی صورت میں لکھیے: (i) سادہ منافع ⟨= PRT/100⟩ (ii) کرے کا حجم ⟨= (4/3)πr³⟩ (iii) ⟨y = mx + c⟩ (iv) تین اعداد ⟨a، b⟩ اور ⟨c⟩ کا اوسط۔",
 "(i) si = p * r * t / 100;\n(ii) v = 4.0 / 3.0 * 3.14159 * r * r * r;\n(iii) y = m * x + c;\n(iv) avg = (a + b + c) / 3.0;\nIn C every multiplication must be written with *, brackets are used to group terms, and 4.0 / 3.0 is used instead of 4 / 3 so that the fraction is not lost."),
("4.5", "medium", "What is meant by operator precedence and associativity? Write the precedence of arithmetic, relational, logical and assignment operators.", "آپریٹر کی ترجیح ⟨(precedence)⟩ اور ⟨associativity⟩ سے کیا مراد ہے؟ حسابی، ⟨relational⟩، منطقی اور ⟨assignment⟩ آپریٹرز کی ترجیح لکھیے۔",
 "Precedence decides which operator is evaluated first when an expression has more than one operator. Associativity decides the order when operators of equal precedence appear together (left to right for most, right to left for unary and assignment operators). Order from highest to lowest: ( ) brackets; unary ! ++ -- ; * / % ; + - ; < <= > >= ; == != ; && ; || ; ?: ; = += -= *= /=. Example: 2 + 3 * 4 = 14, but (2 + 3) * 4 = 20."),
], LONG=[
("4.3", "medium", "What is an operator? Explain the different types of operators in C with examples.", "آپریٹر کیا ہے؟ ⟨C⟩ میں آپریٹرز کی مختلف اقسام مثالوں سے واضح کیجیے۔",
 "An operator is a symbol that tells the computer to perform a particular operation on data (operands). In a + b, + is the operator and a and b are operands.\n"
 "1. Arithmetic operators: + (addition), - (subtraction), * (multiplication), / (division), % (remainder, integers only). With int a = 17, b = 5: a + b = 22, a - b = 12, a * b = 85, a / b = 3, a % b = 2.\n"
 "2. Relational operators: compare two values and give 1 (true) or 0 (false): < , <= , > , >= , == (equal to), != (not equal to). Example: 17 > 5 gives 1; 17 == 5 gives 0.\n"
 "3. Logical operators: combine conditions: && (AND — true if both are true), || (OR — true if at least one is true), ! (NOT — reverses). Example: (marks >= 33) && (attendance >= 75); !(x > 5).\n"
 "4. Assignment operators: = stores a value in a variable, e.g. sum = 0; compound forms +=, -=, *=, /=, %=: x += 5 means x = x + 5.\n"
 "5. Increment and decrement operators: ++ adds 1 and -- subtracts 1; prefix (++x) changes the value before use, postfix (x++) after use. With x = 5: y = x++ gives y = 5, x = 6; y = ++x gives y = 6, x = 6.\n"
 "6. Conditional (ternary) operator ?: : condition ? value1 : value2. Example: max = (a > b) ? a : b;\n"
 "7. Other operators: sizeof (gives size in bytes, e.g. sizeof(int)), the address operator & (as in scanf(\"%d\", &n)), the comma operator, and bitwise operators (&, |, ^, ~, <<, >>).\n"
 "Operators may also be classified by the number of operands as unary (++, --, !), binary (+, *, &&) and ternary (?:)."),
("4.2", "medium", "What is a data type? Explain the basic data types of C with their size and range. How are variables declared and initialised?", "⟨data type⟩ کیا ہے؟ ⟨C⟩ کی بنیادی ⟨data types⟩ ان کے سائز اور حد ⟨(range)⟩ کے ساتھ بیان کیجیے۔ متغیرات کیسے ڈکلیئر اور ⟨initialise⟩ کیے جاتے ہیں؟",
 "A data type tells the compiler what kind of value a variable will store, how much memory it needs and what operations can be done on it.\n"
 "Basic data types (sizes as in Turbo C on a 16-bit compiler; modern 32/64-bit compilers use 4 bytes for int):\n"
 "1. char: a single character such as 'A'; 1 byte; range −128 to 127 (unsigned char 0 to 255). Format specifier %c.\n"
 "2. int: whole numbers; 2 bytes, range −32,768 to 32,767 (4 bytes: about ±2.1 billion). Format specifier %d. Modifiers: short, long (4 bytes, %ld), unsigned (only positive values).\n"
 "3. float: real numbers with a decimal point; 4 bytes; about 3.4 × 10⁻³⁸ to 3.4 × 10³⁸ with about 6–7 digits of precision. Format specifier %f.\n"
 "4. double: real numbers with double precision; 8 bytes; about 1.7 × 10⁻³⁰⁸ to 1.7 × 10³⁰⁸ with about 15 digits. Format specifier %lf. (long double gives even more precision.)\n"
 "5. void: means 'no value'; used for functions that return nothing.\n"
 "Variable: a named memory location whose value can change while the program runs.\n"
 "Declaration: data_type variable_list; e.g. int rollNo, marks; float average; char grade;\n"
 "Initialisation: giving a value at the time of declaration, e.g. int count = 0; float pi = 3.14159f; char grade = 'A';\n"
 "A variable must be declared before it is used; declaration reserves memory according to its type."),
("4.5", "hard", "Explain operator precedence with a table. Evaluate step by step: (i) 2 * 3 % 4 + 10 / 3 - 1 (ii) 8 + 6 / 2 * 3 > 15 && 4 != 4 (iii) with int x = 4, the expression x++ * 2 + 3, giving the final value of x.", "جدول کی مدد سے آپریٹر کی ترجیح بیان کیجیے۔ مرحلہ وار قیمت معلوم کیجیے: (i) ⟨2 * 3 % 4 + 10 / 3 - 1⟩ (ii) ⟨8 + 6 / 2 * 3 > 15 && 4 != 4⟩ (iii) ⟨int x = 4⟩ کے ساتھ ⟨x++ * 2 + 3⟩، اور ⟨x⟩ کی آخری قیمت۔",
 "Precedence is the order in which operators in an expression are evaluated; associativity settles ties between operators of the same level.\n"
 "Table (highest to lowest):\n"
 "1. ( ) — brackets — left to right\n"
 "2. ! ++ -- unary - sizeof — right to left\n"
 "3. * / % — left to right\n"
 "4. + - — left to right\n"
 "5. < <= > >= — left to right\n"
 "6. == != — left to right\n"
 "7. && — left to right\n"
 "8. || — left to right\n"
 "9. ?: — right to left\n"
 "10. = += -= *= /= %= — right to left\n"
 "(i) 2 * 3 % 4 + 10 / 3 - 1: * and % are equal and go left to right: 2 * 3 = 6, 6 % 4 = 2; 10 / 3 = 3 (integer division). Then 2 + 3 = 5, 5 - 1 = 4. Answer 4.\n"
 "(ii) 8 + 6 / 2 * 3 > 15 && 4 != 4: 6 / 2 = 3, 3 * 3 = 9; 8 + 9 = 17; 17 > 15 gives 1; 4 != 4 gives 0; 1 && 0 = 0. Answer 0 (false).\n"
 "(iii) x++ * 2 + 3 with x = 4: the post-increment uses the old value 4, so 4 * 2 = 8, 8 + 3 = 11; afterwards x becomes 5. Answer 11, x = 5."),
])

# ───────────────────────── Unit 5: Input and Output ─────────────────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The functions printf() and scanf() are declared in the header file:", "⟨printf()⟩ اور ⟨scanf()⟩ کس ہیڈر فائل میں ڈکلیئر ہیں؟",
 ["stdio.h", "math.h", "string.h", "conio.h"], ["⟨stdio.h⟩", "⟨math.h⟩", "⟨string.h⟩", "⟨conio.h⟩"],
 "stdio.h is the standard input/output header."),
("5.1", "easy", "The format specifier used to print an integer value is:", "عددِ صحیح کی قیمت پرنٹ کرنے کے لیے استعمال ہونے والا ⟨format specifier⟩ ہے:",
 ["%d", "%f", "%c", "%s"], ["⟨%d⟩", "⟨%f⟩", "⟨%c⟩", "⟨%s⟩"],
 "%d is for decimal integers."),
("5.1", "easy", "The format specifier used to print a string is:", "سٹرنگ پرنٹ کرنے کے لیے استعمال ہونے والا ⟨format specifier⟩ ہے:",
 ["%s", "%c", "%d", "%f"], ["⟨%s⟩", "⟨%c⟩", "⟨%d⟩", "⟨%f⟩"],
 "%s prints a sequence of characters."),
("5.1", "medium", "The output of printf(\"%.2f\", 3.14159); is:", "⟨printf(\"%.2f\", 3.14159);⟩ کا آؤٹ پٹ ہے:",
 ["3.14", "3.14159", "3.1", "3"], ["⟨3.14⟩", "⟨3.14159⟩", "⟨3.1⟩", "⟨3⟩"],
 "The .2 precision prints two digits after the decimal point."),
("5.3", "medium", "To read a double value with scanf(), the format specifier used is:", "⟨scanf()⟩ سے ⟨double⟩ قیمت پڑھنے کے لیے استعمال ہونے والا ⟨format specifier⟩ ہے:",
 ["%lf", "%f", "%d", "%ld"], ["⟨%lf⟩", "⟨%f⟩", "⟨%d⟩", "⟨%ld⟩"],
 "scanf needs %lf for double and %f for float."),
("5.2", "easy", "The escape sequence that moves the cursor to the beginning of the next line is:", "جو ⟨escape sequence⟩ کرسر کو اگلی سطر کے شروع میں لے جائے وہ ہے:",
 ["\\n", "\\t", "\\a", "\\b"], ["⟨\\n⟩", "⟨\\t⟩", "⟨\\a⟩", "⟨\\b⟩"],
 "\\n is the newline character."),
("5.2", "medium", "The escape sequence \\t is used to:", "⟨\\t⟩ ⟨escape sequence⟩ کس لیے استعمال ہوتی ہے؟",
 ["insert a horizontal tab", "produce a beep", "move back one character", "print a backslash"], ["افقی ⟨tab⟩ دینے کے لیے", "بیپ کی آواز کے لیے", "ایک حرف پیچھے جانے کے لیے", "بیک سلیش پرنٹ کرنے کے لیے"],
 "\\t moves the cursor to the next tab stop."),
("5.2", "medium", "The escape sequence that produces a beep (alert) sound is:", "بیپ ⟨(alert)⟩ کی آواز پیدا کرنے والی ⟨escape sequence⟩ ہے:",
 ["\\a", "\\b", "\\r", "\\f"], ["⟨\\a⟩", "⟨\\b⟩", "⟨\\r⟩", "⟨\\f⟩"],
 "\\a is the alert (bell) character."),
("5.3", "easy", "In scanf(\"%d\", &n); the symbol & is the:", "⟨scanf(\"%d\", &n);⟩ میں ⟨&⟩ علامت ہے:",
 ["address operator", "logical AND operator", "format specifier", "escape sequence"], ["⟨address operator⟩", "منطقی ⟨AND⟩ آپریٹر", "⟨format specifier⟩", "⟨escape sequence⟩"],
 "&n gives the memory address where scanf stores the input."),
("5.4", "medium", "The function that reads a single character from the keyboard and waits for the Enter key is:", "جو ⟨function⟩ کی بورڈ سے ایک حرف پڑھے اور ⟨Enter⟩ کا انتظار کرے وہ ہے:",
 ["getchar()", "getch()", "puts()", "putchar()"], ["⟨getchar()⟩", "⟨getch()⟩", "⟨puts()⟩", "⟨putchar()⟩"],
 "getchar() is buffered; getch() returns at once without Enter."),
("5.4", "medium", "The function that reads a character without displaying it on the screen (in Turbo C) is:", "جو ⟨function⟩ (⟨Turbo C⟩ میں) حرف کو اسکرین پر دکھائے بغیر پڑھتا ہے:",
 ["getch()", "getche()", "getchar()", "scanf()"], ["⟨getch()⟩", "⟨getche()⟩", "⟨getchar()⟩", "⟨scanf()⟩"],
 "getch() (conio.h) does not echo the key; getche() echoes it."),
("5.4", "easy", "The function puts() is used to:", "⟨puts()⟩ ⟨function⟩ کس لیے استعمال ہوتا ہے؟",
 ["display a string followed by a new line", "read a string", "read one character", "display one number"], ["سٹرنگ دکھا کر اگلی سطر پر جانے کے لیے", "سٹرنگ پڑھنے کے لیے", "ایک حرف پڑھنے کے لیے", "ایک عدد دکھانے کے لیے"],
 "puts() prints the string and adds a newline."),
], SHORT=[
("5.1", "easy", "What is printf()? Write its syntax with an example.", "⟨printf()⟩ کیا ہے؟ اس کا ⟨syntax⟩ مثال کے ساتھ لکھیے۔",
 "printf() is a standard output function (in stdio.h) used to display text and the values of variables on the screen in a required format.\nSyntax: printf(\"format string\", list of variables);\nThe format string contains text, escape sequences and format specifiers (%d, %f, %c, %s), one for each variable.\nExample: int age = 17; printf(\"Age = %d years\\n\", age); displays: Age = 17 years"),
("5.1", "easy", "What are format specifiers? Write the format specifiers for int, long, float, double, char and string.", "⟨format specifiers⟩ کیا ہیں؟ ⟨int، long، float، double، char⟩ اور ⟨string⟩ کے ⟨format specifiers⟩ لکھیے۔",
 "Format specifiers are codes beginning with % used in printf() and scanf() to tell the type and format of the value to be printed or read. int — %d (or %i); long — %ld; float — %f (%e for exponent form); double — %lf; char — %c; string — %s. Others: %u for unsigned, %o for octal, %x for hexadecimal. A width and precision can be added, e.g. %8.2f."),
("5.2", "easy", "What is an escape sequence? Write any five escape sequences with their use.", "⟨escape sequence⟩ کیا ہے؟ کوئی سی پانچ ⟨escape sequences⟩ اور ان کا استعمال لکھیے۔",
 "An escape sequence is a backslash (\\) followed by a character, used inside a string to give a special effect or to print a special character; it counts as one character. \\n — new line; \\t — horizontal tab; \\a — alert (beep); \\b — backspace; \\r — carriage return (start of the same line); \\\\ — prints a backslash; \\\" — prints a double quote; \\' — prints a single quote; \\0 — null character."),
("5.3", "medium", "Differentiate between scanf() and getchar().", "⟨scanf()⟩ اور ⟨getchar()⟩ میں فرق بیان کیجیے۔",
 "scanf() is a formatted input function: it can read values of any type (int, float, char, string) using format specifiers, and several values at once, e.g. scanf(\"%d %f\", &n, &x); it needs the address operator &. getchar() is an unformatted character input function: it takes no arguments and reads only one character from the keyboard, returning it, e.g. ch = getchar(); the character is accepted after Enter is pressed."),
("5.3", "medium", "What is the use of the & (address) operator in scanf()? What happens if it is omitted?", "⟨scanf()⟩ میں ⟨& (address)⟩ آپریٹر کا کیا استعمال ہے؟ اسے چھوڑ دیا جائے تو کیا ہوتا ہے؟",
 "The & operator gives the memory address of a variable. scanf() needs the address so that it can store the value typed by the user directly in that variable's memory location, e.g. scanf(\"%d\", &marks); stores the input at the address of marks. If & is omitted (scanf(\"%d\", marks);), scanf treats the variable's value as an address and writes to a wrong location, giving wrong results or a run-time crash. & is not used with string (char array) names, since an array name is already an address."),
("5.4", "medium", "Differentiate between getch(), getche() and getchar().", "⟨getch()، getche()⟩ اور ⟨getchar()⟩ میں فرق بیان کیجیے۔",
 "All three read one character from the keyboard. getchar() (stdio.h, standard C) shows the character on the screen and accepts it only after Enter is pressed. getch() (conio.h, Turbo C) reads the character as soon as the key is pressed, without Enter, and does not display it — often used to hold the output screen or to read passwords. getche() is like getch() but echoes (displays) the character on the screen."),
("5.3", "easy", "Write a C program that inputs the radius of a circle and displays its area and circumference.", "ایک ⟨C⟩ پروگرام لکھیے جو دائرے کا رداس ان پٹ لے کر اس کا رقبہ اور محیط دکھائے۔",
 "#include <stdio.h>\n#define PI 3.14159\nint main(void)\n{\n    float r, area, circum;\n    printf(\"Enter radius: \");\n    scanf(\"%f\", &r);\n    area = PI * r * r;\n    circum = 2 * PI * r;\n    printf(\"Area = %.2f\\n\", area);\n    printf(\"Circumference = %.2f\\n\", circum);\n    return 0;\n}"),
("5.1", "medium", "Write a C program that inputs two integers and displays their sum, difference, product, quotient and remainder.", "ایک ⟨C⟩ پروگرام لکھیے جو دو عددِ صحیح ان پٹ لے کر ان کا مجموعہ، فرق، حاصلِ ضرب، حاصلِ تقسیم اور باقی دکھائے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int a, b;\n    printf(\"Enter two integers: \");\n    scanf(\"%d %d\", &a, &b);\n    printf(\"Sum = %d\\n\", a + b);\n    printf(\"Difference = %d\\n\", a - b);\n    printf(\"Product = %d\\n\", a * b);\n    printf(\"Quotient = %d\\n\", a / b);   /* b must not be 0 */\n    printf(\"Remainder = %d\\n\", a % b);\n    return 0;\n}"),
], LONG=[
("5.1", "medium", "Explain the printf() and scanf() functions in detail with their syntax, format specifiers, field width and examples.", "⟨printf()⟩ اور ⟨scanf()⟩ ⟨functions⟩ کو ان کے ⟨syntax⟩، ⟨format specifiers⟩، ⟨field width⟩ اور مثالوں کے ساتھ تفصیل سے بیان کیجیے۔",
 "Both are formatted input/output functions declared in stdio.h.\n"
 "printf() — formatted output: displays text and values on the screen.\n"
 "Syntax: printf(\"control string\", arg1, arg2, ...);\n"
 "The control string contains ordinary text (printed as it is), escape sequences such as \\n and \\t, and format specifiers that are replaced by the values of the arguments in order.\n"
 "Format specifiers: %d or %i (int), %ld (long), %u (unsigned), %f (float/double in printf), %e (exponent form), %c (char), %s (string), %o (octal), %x (hexadecimal), %% (prints %).\n"
 "Field width and precision: %5d prints an integer in 5 columns, right-justified; %-5d left-justifies it; %8.2f prints a real number in 8 columns with 2 digits after the decimal point; %.3f gives 3 decimal places.\n"
 "Example: int roll = 7; float per = 82.456; printf(\"Roll %3d  Percentage %6.2f%%\\n\", roll, per); prints: Roll   7  Percentage  82.46%\n"
 "scanf() — formatted input: reads values typed on the keyboard and stores them in variables.\n"
 "Syntax: scanf(\"control string\", &var1, &var2, ...);\n"
 "The control string contains only format specifiers (%d, %f, %lf for double, %c, %s); each variable is preceded by the address operator & so that scanf knows where to store the value (except a string/array name). Values are separated by spaces, tabs or Enter.\n"
 "Example: int age; float height; scanf(\"%d %f\", &age, &height); if the user types 17 5.6 and presses Enter, age = 17 and height = 5.6.\n"
 "Differences: printf() sends output to the screen, scanf() takes input from the keyboard; printf uses variable names, scanf uses addresses; printf can print plain text, scanf's string should hold only specifiers."),
("5.4", "medium", "Describe the character and string input/output functions getchar(), putchar(), getch(), getche(), gets() and puts(). Write a program that reads a character and displays it with its ASCII code.", "⟨getchar()، putchar()، getch()، getche()، gets()⟩ اور ⟨puts()⟩ ⟨functions⟩ بیان کیجیے۔ ایک پروگرام لکھیے جو ایک حرف پڑھ کر اسے اس کے ⟨ASCII⟩ کوڈ کے ساتھ دکھائے۔",
 "These are unformatted input/output functions; they work on characters and strings without format specifiers.\n"
 "1. getchar(): (stdio.h) reads one character from the keyboard; the character is echoed and accepted after Enter. Example: ch = getchar();\n"
 "2. putchar(): (stdio.h) displays one character on the screen. Example: putchar(ch); putchar('\\n');\n"
 "3. getch(): (conio.h, Turbo C — not standard C) reads one character immediately, without Enter and without showing it. Often written at the end of a Turbo C program to hold the output screen.\n"
 "4. getche(): (conio.h) like getch() but echoes the character on the screen.\n"
 "5. gets(): reads a whole line of text, including spaces, into a character array until Enter is pressed, e.g. gets(name);. Unlike scanf(\"%s\"), it does not stop at a space. Because it cannot check the array size, it was removed in C11; fgets(name, sizeof name, stdin) is the safe replacement.\n"
 "6. puts(): displays a string and moves to the next line, e.g. puts(name);\n"
 "Program:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    char ch;\n"
 "    printf(\"Enter a character: \");\n"
 "    ch = getchar();\n"
 "    printf(\"You entered: \");\n"
 "    putchar(ch);\n"
 "    printf(\"\\nIts ASCII code is %d\\n\", ch);\n"
 "    return 0;\n"
 "}\n"
 "If the user types A, the output is: You entered: A and Its ASCII code is 65."),
("5.2", "easy", "What are escape sequences? Explain any eight with examples. Write a program that displays a small mark sheet in tabular form using escape sequences.", "⟨escape sequences⟩ کیا ہیں؟ کوئی سی آٹھ مثالوں کے ساتھ بیان کیجیے۔ ایک پروگرام لکھیے جو ⟨escape sequences⟩ کے ذریعے ایک چھوٹی مارک شیٹ جدول کی صورت میں دکھائے۔",
 "An escape sequence is a combination of a backslash (\\) and a character used inside a string or character constant. The backslash 'escapes' from the normal meaning of the character to give a special action or to print a character that cannot be typed directly. Each escape sequence is treated as a single character.\n"
 "1. \\n (new line): moves the cursor to the start of the next line. printf(\"Pakistan\\nZindabad\"); prints the two words on two lines.\n"
 "2. \\t (horizontal tab): moves the cursor to the next tab stop, used to make columns.\n"
 "3. \\a (alert): produces a beep sound.\n"
 "4. \\b (backspace): moves the cursor one position back.\n"
 "5. \\r (carriage return): moves the cursor to the beginning of the same line.\n"
 "6. \\\\ (backslash): prints a single \\, e.g. printf(\"C:\\\\TC\"); prints C:\\TC.\n"
 "7. \\\" (double quote): prints \" inside a string, e.g. printf(\"\\\"Hello\\\"\"); prints \"Hello\".\n"
 "8. \\' (single quote): used in a character constant, e.g. char q = '\\'';\n"
 "(\\0 is the null character that ends every string; \\f is form feed.)\n"
 "Program:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    printf(\"Subject\\tMarks\\n\");\n"
 "    printf(\"English\\t75\\n\");\n"
 "    printf(\"Physics\\t68\\n\");\n"
 "    printf(\"Maths\\t81\\n\");\n"
 "    printf(\"Total\\t224\\a\\n\");\n"
 "    return 0;\n"
 "}\n"
 "\\t places the marks in a second column, \\n starts each subject on a new line, and \\a beeps after the total is shown."),
])

# ───────────────────────── Unit 6: Decision Making ─────────────────────────
U[6] = dict(MCQ=[
("6.1", "easy", "In C, a condition is treated as false when its value is:", "⟨C⟩ میں کسی شرط کو غلط ⟨(false)⟩ کب سمجھا جاتا ہے؟",
 ["0", "1", "any negative number", "any non-zero number"], ["جب قیمت ⟨0⟩ ہو", "جب قیمت ⟨1⟩ ہو", "جب کوئی منفی عدد ہو", "جب کوئی غیر صفر عدد ہو"],
 "Zero is false; every non-zero value is true."),
("6.1", "easy", "The output of: int x = 5; if (x > 3) printf(\"A\"); else printf(\"B\"); is:", "⟨int x = 5; if (x > 3) printf(\"A\"); else printf(\"B\");⟩ کا آؤٹ پٹ ہے:",
 ["A", "B", "AB", "nothing"], ["⟨A⟩", "⟨B⟩", "⟨AB⟩", "کچھ نہیں"],
 "5 > 3 is true, so the if part runs."),
("6.1", "hard", "The output of: int x = 0; if (x = 5) printf(\"Yes\"); else printf(\"No\"); is:", "⟨int x = 0; if (x = 5) printf(\"Yes\"); else printf(\"No\");⟩ کا آؤٹ پٹ ہے:",
 ["Yes", "No", "YesNo", "a compile error"], ["⟨Yes⟩", "⟨No⟩", "⟨YesNo⟩", "⟨compile error⟩"],
 "x = 5 is an assignment whose value 5 is non-zero, i.e. true."),
("6.2", "medium", "When one of many conditions has to be selected in turn, the structure most suitable is the:", "جب بہت سی شرطوں میں سے باری باری ایک کا انتخاب کرنا ہو تو سب سے موزوں ڈھانچہ ہے:",
 ["else-if ladder", "simple if", "for loop", "do-while loop"], ["⟨else-if ladder⟩", "سادہ ⟨if⟩", "⟨for loop⟩", "⟨do-while loop⟩"],
 "if … else if … else tests conditions one after another."),
("6.2", "medium", "An if statement written inside another if statement is called:", "ایک ⟨if statement⟩ جو دوسرے ⟨if⟩ کے اندر لکھا جائے کہلاتا ہے:",
 ["nested if", "compound if", "switch", "loop"], ["⟨nested if⟩", "⟨compound if⟩", "⟨switch⟩", "⟨loop⟩"],
 "Nesting places one decision inside another."),
("6.3", "easy", "In a switch statement, the default label is executed when:", "⟨switch statement⟩ میں ⟨default⟩ کب انجام پاتا ہے؟",
 ["no case value matches", "the first case matches", "every case matches", "break is missing"], ["جب کوئی ⟨case⟩ مماثل نہ ہو", "جب پہلا ⟨case⟩ مماثل ہو", "جب ہر ⟨case⟩ مماثل ہو", "جب ⟨break⟩ نہ ہو"],
 "default handles all unmatched values."),
("6.3", "medium", "If break is omitted after a matching case in a switch statement:", "اگر ⟨switch⟩ میں مماثل ⟨case⟩ کے بعد ⟨break⟩ نہ لکھا جائے تو:",
 ["the statements of the following cases also execute", "a syntax error occurs", "the program stops", "only default executes"], ["اگلے ⟨cases⟩ کے بیانات بھی انجام پاتے ہیں", "⟨syntax error⟩ آتا ہے", "پروگرام رک جاتا ہے", "صرف ⟨default⟩ انجام پاتا ہے"],
 "Control 'falls through' to the next case until a break."),
("6.3", "medium", "The expression in a switch statement must be of type:", "⟨switch statement⟩ کا اظہار کس قسم کا ہونا چاہیے؟",
 ["int or char", "float", "double", "string"], ["⟨int⟩ یا ⟨char⟩", "⟨float⟩", "⟨double⟩", "⟨string⟩"],
 "switch works only with integral values; case labels are constants."),
("6.4", "easy", "The conditional (ternary) operator in C is:", "⟨C⟩ میں ⟨conditional (ternary)⟩ آپریٹر ہے:",
 ["? :", "&&", "::", "%"], ["⟨? :⟩", "⟨&&⟩", "⟨::⟩", "⟨%⟩"],
 "condition ? value1 : value2."),
("6.4", "medium", "The value of y after: int y = (7 > 3) ? 10 : 20; is:", "⟨int y = (7 > 3) ? 10 : 20;⟩ کے بعد ⟨y⟩ کی قیمت ہے:",
 ["10", "20", "7", "1"], ["⟨10⟩", "⟨20⟩", "⟨7⟩", "⟨1⟩"],
 "The condition is true, so the first value is chosen."),
], SHORT=[
("6.1", "easy", "Write the syntax of the if-else statement. Write a program that checks whether a number is even or odd.", "⟨if-else statement⟩ کا ⟨syntax⟩ لکھیے۔ ایک پروگرام لکھیے جو جانچے کہ عدد جفت ہے یا طاق۔",
 "Syntax:\nif (condition)\n    statement(s);\nelse\n    statement(s);\nProgram:\n#include <stdio.h>\nint main(void)\n{\n    int n;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &n);\n    if (n % 2 == 0)\n        printf(\"%d is even\\n\", n);\n    else\n        printf(\"%d is odd\\n\", n);\n    return 0;\n}"),
("6.1", "medium", "Write a program that inputs a year and tells whether it is a leap year.", "ایک پروگرام لکھیے جو سال ان پٹ لے کر بتائے کہ یہ لیپ کا سال ہے یا نہیں۔",
 "#include <stdio.h>\nint main(void)\n{\n    int year;\n    printf(\"Enter year: \");\n    scanf(\"%d\", &year);\n    if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0)\n        printf(\"%d is a leap year\\n\", year);\n    else\n        printf(\"%d is not a leap year\\n\", year);\n    return 0;\n}"),
("6.2", "medium", "Write a program that inputs a number and tells whether it is positive, negative or zero.", "ایک پروگرام لکھیے جو عدد ان پٹ لے کر بتائے کہ یہ مثبت، منفی یا صفر ہے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int n;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &n);\n    if (n > 0)\n        printf(\"Positive\\n\");\n    else if (n < 0)\n        printf(\"Negative\\n\");\n    else\n        printf(\"Zero\\n\");\n    return 0;\n}"),
("6.2", "hard", "Write a program that inputs a student's percentage and displays the grade: A1 for 80 and above, A for 70–79, B for 60–69, C for 50–59, D for 40–49 and F below 40.", "ایک پروگرام لکھیے جو طالب علم کا فیصد ان پٹ لے کر گریڈ دکھائے: ⟨80⟩ یا زیادہ پر ⟨A1⟩، ⟨70–79⟩ پر ⟨A⟩، ⟨60–69⟩ پر ⟨B⟩، ⟨50–59⟩ پر ⟨C⟩، ⟨40–49⟩ پر ⟨D⟩ اور ⟨40⟩ سے کم پر ⟨F⟩۔",
 "#include <stdio.h>\nint main(void)\n{\n    float per;\n    printf(\"Enter percentage: \");\n    scanf(\"%f\", &per);\n    if (per >= 80)\n        printf(\"Grade A1\\n\");\n    else if (per >= 70)\n        printf(\"Grade A\\n\");\n    else if (per >= 60)\n        printf(\"Grade B\\n\");\n    else if (per >= 50)\n        printf(\"Grade C\\n\");\n    else if (per >= 40)\n        printf(\"Grade D\\n\");\n    else\n        printf(\"Grade F\\n\");\n    return 0;\n}"),
("6.3", "medium", "Differentiate between the if-else-if ladder and the switch statement.", "⟨if-else-if ladder⟩ اور ⟨switch statement⟩ میں فرق بیان کیجیے۔",
 "(i) An else-if ladder can test any kind of condition, including ranges and relational or logical expressions (e.g. marks >= 60 && marks < 70); switch tests only equality of one expression with constant case values. (ii) else-if works with int, float, char and compound conditions; switch works only with int or char values. (iii) switch is neater and easier to read when there are many fixed choices (e.g. menu options); break is needed after each case in switch, but not in else-if."),
("6.4", "medium", "What is the conditional operator? Rewrite the following using it: if (a > b) max = a; else max = b;", "⟨conditional operator⟩ کیا ہے؟ درج ذیل کو اس کی مدد سے دوبارہ لکھیے: ⟨if (a > b) max = a; else max = b;⟩",
 "The conditional operator ?: is C's only ternary operator (it takes three operands). Syntax: condition ? expression1 : expression2; if the condition is true (non-zero) the value of expression1 is taken, otherwise the value of expression2. It is a short form of a simple if-else.\nmax = (a > b) ? a : b;"),
("6.2", "medium", "What is a nested if statement? Give an example.", "⟨nested if statement⟩ کیا ہے؟ ایک مثال دیجیے۔",
 "A nested if is an if or if-else statement written inside another if or else block. The inner condition is tested only when the outer condition is true (or false, if it is in the else part). It is used when one decision depends on another.\nif (marks >= 33)\n{\n    if (marks >= 80)\n        printf(\"Passed with A1\");\n    else\n        printf(\"Passed\");\n}\nelse\n    printf(\"Failed\");"),
], LONG=[
("6.3", "medium", "Explain the switch statement with its syntax and flowchart. Write a program that inputs two numbers and an operator (+, -, *, /) and performs the operation using switch.", "⟨switch statement⟩ کو اس کے ⟨syntax⟩ اور فلو چارٹ کے ساتھ بیان کیجیے۔ ایک پروگرام لکھیے جو دو اعداد اور ایک آپریٹر ⟨(+, -, *, /)⟩ ان پٹ لے کر ⟨switch⟩ کی مدد سے عمل انجام دے۔",
 "The switch statement is a multi-way selection statement. It compares the value of one expression (int or char) with a list of constant case values and executes the statements of the matching case. It is a neat replacement for a long else-if ladder when choices are fixed values.\n"
 "Syntax:\n"
 "switch (expression)\n"
 "{\n"
 "    case constant1:\n"
 "        statements;\n"
 "        break;\n"
 "    case constant2:\n"
 "        statements;\n"
 "        break;\n"
 "    default:\n"
 "        statements;\n"
 "}\n"
 "Working: the expression is evaluated; control jumps to the case whose constant equals its value; statements run until break, which sends control out of the switch. If no case matches, the default part runs (default is optional). Without break, control falls through into the next case. Case values must be unique constants.\n"
 "Flowchart: Start → evaluate expression → a chain of decision diamonds 'expression = constant1?', 'expression = constant2?' … . The Yes branch of each leads to a process box with that case's statements and then to the common exit; the No branch leads to the next diamond. After the last diamond, the No branch leads to the default statements and then to the exit → next statement after switch.\n"
 "Program:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    float a, b;\n"
 "    char op;\n"
 "    printf(\"Enter first number, operator, second number: \");\n"
 "    scanf(\"%f %c %f\", &a, &op, &b);\n"
 "    switch (op)\n"
 "    {\n"
 "        case '+':\n"
 "            printf(\"Result = %.2f\\n\", a + b);\n"
 "            break;\n"
 "        case '-':\n"
 "            printf(\"Result = %.2f\\n\", a - b);\n"
 "            break;\n"
 "        case '*':\n"
 "            printf(\"Result = %.2f\\n\", a * b);\n"
 "            break;\n"
 "        case '/':\n"
 "            if (b != 0)\n"
 "                printf(\"Result = %.2f\\n\", a / b);\n"
 "            else\n"
 "                printf(\"Division by zero is not allowed\\n\");\n"
 "            break;\n"
 "        default:\n"
 "            printf(\"Invalid operator\\n\");\n"
 "    }\n"
 "    return 0;\n"
 "}\n"
 "Sample run: input 12 * 3 gives Result = 36.00."),
("6.1", "medium", "Explain the if, if-else and else-if statements with their syntax, flowcharts and examples.", "⟨if، if-else⟩ اور ⟨else-if⟩ ⟨statements⟩ کو ان کے ⟨syntax⟩، فلو چارٹس اور مثالوں کے ساتھ بیان کیجیے۔",
 "Decision-making (selection) statements let a program choose which statements to execute depending on a condition. A condition is true if its value is non-zero and false if it is zero.\n"
 "1. if statement: executes a statement (or a block in braces) only when the condition is true; otherwise it is skipped.\n"
 "Syntax: if (condition) statement;\n"
 "Flowchart: a decision diamond with the condition; the True arrow goes to the statement box and then joins the next statement; the False arrow goes directly to the next statement.\n"
 "Example: if (marks >= 33) printf(\"Pass\");\n"
 "2. if-else statement: chooses between two alternatives — one block when the condition is true, the other when it is false.\n"
 "Syntax: if (condition) statement1; else statement2;\n"
 "Flowchart: a diamond with two branches, True → statement1, False → statement2; both join below.\n"
 "Example: if (n % 2 == 0) printf(\"Even\"); else printf(\"Odd\");\n"
 "3. else-if ladder: tests several conditions one after another; the block of the first true condition runs and the rest are skipped; the final else runs if none is true.\n"
 "Syntax:\n"
 "if (condition1) statement1;\n"
 "else if (condition2) statement2;\n"
 "else if (condition3) statement3;\n"
 "else statement4;\n"
 "Flowchart: a chain of diamonds; each True branch goes to its statement and then to the exit; each False branch goes to the next diamond; the last False branch goes to the final else statement.\n"
 "Example:\n"
 "if (temp > 35) printf(\"Hot\");\n"
 "else if (temp > 20) printf(\"Pleasant\");\n"
 "else printf(\"Cold\");\n"
 "Rules: the condition is written in brackets; use braces { } when more than one statement is controlled; no semicolon after if (condition) or else."),
("6.2", "hard", "What are nested if statements and the conditional operator? Write a program to find the largest of three numbers (a) using nested if-else and (b) using the conditional operator.", "⟨nested if statements⟩ اور ⟨conditional operator⟩ کیا ہیں؟ تین اعداد میں سب سے بڑا معلوم کرنے کا پروگرام لکھیے: (الف) ⟨nested if-else⟩ کی مدد سے اور (ب) ⟨conditional operator⟩ کی مدد سے۔",
 "Nested if: when an if or if-else statement is placed inside the if part or the else part of another if statement, it is called nested if. The inner condition is checked only after the outer condition has given a particular result. It is used when a decision depends on an earlier decision. An else always pairs with the nearest unmatched if; braces make the pairing clear.\n"
 "Conditional operator (?:): a ternary operator used as a short form of if-else that produces a value: condition ? expr1 : expr2. It can be nested, but too much nesting makes code hard to read.\n"
 "(a) Using nested if-else:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    int a, b, c;\n"
 "    printf(\"Enter three numbers: \");\n"
 "    scanf(\"%d %d %d\", &a, &b, &c);\n"
 "    if (a > b)\n"
 "    {\n"
 "        if (a > c)\n"
 "            printf(\"Largest = %d\\n\", a);\n"
 "        else\n"
 "            printf(\"Largest = %d\\n\", c);\n"
 "    }\n"
 "    else\n"
 "    {\n"
 "        if (b > c)\n"
 "            printf(\"Largest = %d\\n\", b);\n"
 "        else\n"
 "            printf(\"Largest = %d\\n\", c);\n"
 "    }\n"
 "    return 0;\n"
 "}\n"
 "(b) Using the conditional operator (same input statements), the decision part becomes one line:\n"
 "    big = (a > b) ? ((a > c) ? a : c) : ((b > c) ? b : c);\n"
 "    printf(\"Largest = %d\\n\", big);\n"
 "where big is declared as int. For input 12 45 30 both versions print Largest = 45."),
])

# ───────────────────────── Unit 7: Loops ─────────────────────────
U[7] = dict(MCQ=[
("7.1", "easy", "The loop for (i = 1; i <= 5; i++) executes its body:", "⟨for (i = 1; i <= 5; i++)⟩ لوپ اپنی باڈی کتنی بار انجام دیتا ہے؟",
 ["5 times", "4 times", "6 times", "infinitely"], ["⟨5⟩ بار", "⟨4⟩ بار", "⟨6⟩ بار", "لامحدود بار"],
 "i takes the values 1, 2, 3, 4, 5."),
("7.1", "medium", "The output of: for (i = 0; i < 10; i += 2) printf(\"%d \", i); is:", "⟨for (i = 0; i < 10; i += 2) printf(\"%d \", i);⟩ کا آؤٹ پٹ ہے:",
 ["0 2 4 6 8", "0 2 4 6 8 10", "2 4 6 8 10", "1 3 5 7 9"], ["⟨0 2 4 6 8⟩", "⟨0 2 4 6 8 10⟩", "⟨2 4 6 8 10⟩", "⟨1 3 5 7 9⟩"],
 "The loop stops when i becomes 10."),
("7.1", "medium", "After: int s = 0, i; for (i = 1; i <= 4; i++) s += i; the value of s is:", "⟨int s = 0, i; for (i = 1; i <= 4; i++) s += i;⟩ کے بعد ⟨s⟩ کی قیمت ہے:",
 ["10", "4", "24", "9"], ["⟨10⟩", "⟨4⟩", "⟨24⟩", "⟨9⟩"],
 "s = 1 + 2 + 3 + 4 = 10."),
("7.1", "easy", "The statement for ( ; ; ) creates a/an:", "⟨for ( ; ; )⟩ بیان بناتا ہے:",
 ["infinite loop", "loop that runs once", "syntax error", "loop that never runs"], ["لامحدود لوپ", "ایک بار چلنے والا لوپ", "⟨syntax error⟩", "کبھی نہ چلنے والا لوپ"],
 "A missing condition is taken as always true."),
("7.2", "easy", "The loop that executes its body at least once even if the condition is false is the:", "جو لوپ شرط غلط ہونے پر بھی اپنی باڈی کم از کم ایک بار انجام دے وہ ہے:",
 ["do-while loop", "while loop", "for loop", "nested for loop"], ["⟨do-while loop⟩", "⟨while loop⟩", "⟨for loop⟩", "⟨nested for loop⟩"],
 "do-while tests the condition after the body (exit-controlled)."),
("7.2", "medium", "How many times does the body of: int i = 10; while (i < 5) i++; execute?", "⟨int i = 10; while (i < 5) i++;⟩ کی باڈی کتنی بار انجام پاتی ہے؟",
 ["0", "1", "5", "10"], ["⟨0⟩", "⟨1⟩", "⟨5⟩", "⟨10⟩"],
 "The condition is false at the start, so a while loop does not run."),
("7.2", "medium", "Which loop must end with a semicolon after its condition?", "کس لوپ کی شرط کے بعد سیمی کولن لگانا لازمی ہے؟",
 ["do-while", "while", "for", "nested for"], ["⟨do-while⟩", "⟨while⟩", "⟨for⟩", "⟨nested for⟩"],
 "Syntax: do { … } while (condition);"),
("7.3", "medium", "If an outer loop runs 3 times and the inner loop runs 4 times for each outer pass, the inner body executes:", "اگر بیرونی لوپ ⟨3⟩ بار اور ہر بار اندرونی لوپ ⟨4⟩ بار چلے تو اندرونی باڈی کتنی بار انجام پائے گی؟",
 ["12 times", "7 times", "4 times", "3 times"], ["⟨12⟩ بار", "⟨7⟩ بار", "⟨4⟩ بار", "⟨3⟩ بار"],
 "3 × 4 = 12."),
("7.4", "easy", "The statement that immediately terminates a loop is:", "جو بیان لوپ کو فوراً ختم کر دیتا ہے وہ ہے:",
 ["break", "continue", "goto start", "default"], ["⟨break⟩", "⟨continue⟩", "⟨goto start⟩", "⟨default⟩"],
 "break transfers control to the statement after the loop."),
("7.4", "medium", "The continue statement in a loop:", "لوپ میں ⟨continue statement⟩:",
 ["skips the remaining statements of the current pass and starts the next pass", "ends the loop", "ends the program", "repeats the same pass forever"], ["موجودہ چکر کے باقی بیانات چھوڑ کر اگلا چکر شروع کرتا ہے", "لوپ ختم کر دیتا ہے", "پروگرام ختم کر دیتا ہے", "اسی چکر کو ہمیشہ دہراتا ہے"],
 "continue jumps to the next iteration."),
("7.4", "hard", "The output of: for (i = 1; i <= 5; i++) { if (i == 3) continue; printf(\"%d\", i); } is:", "⟨for (i = 1; i <= 5; i++) { if (i == 3) continue; printf(\"%d\", i); }⟩ کا آؤٹ پٹ ہے:",
 ["1245", "12", "12345", "345"], ["⟨1245⟩", "⟨12⟩", "⟨12345⟩", "⟨345⟩"],
 "Only 3 is skipped; break would have given 12."),
], SHORT=[
("7.1", "easy", "Write a program that inputs a number and prints its multiplication table up to 10 using a for loop.", "ایک پروگرام لکھیے جو ایک عدد ان پٹ لے کر ⟨for loop⟩ کی مدد سے اس کا پہاڑا ⟨10⟩ تک پرنٹ کرے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int n, i;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &n);\n    for (i = 1; i <= 10; i++)\n        printf(\"%d x %d = %d\\n\", n, i, n * i);\n    return 0;\n}"),
("7.4", "medium", "Differentiate between break and continue statements with examples.", "⟨break⟩ اور ⟨continue statements⟩ میں مثالوں کے ساتھ فرق بیان کیجیے۔",
 "break terminates the loop (or switch) immediately and control goes to the first statement after the loop. continue skips the remaining statements of the current iteration and control goes to the next iteration (condition test or increment). Example: for (i = 1; i <= 5; i++) { if (i == 3) break; printf(\"%d \", i); } prints 1 2, while the same loop with continue prints 1 2 4 5."),
("7.2", "medium", "Differentiate between while and do-while loops.", "⟨while⟩ اور ⟨do-while loops⟩ میں فرق بیان کیجیے۔",
 "(i) while is an entry-controlled (pre-test) loop: the condition is tested before the body, so the body may not execute at all. do-while is an exit-controlled (post-test) loop: the body executes first and the condition is tested afterwards, so it runs at least once. (ii) Syntax: while (condition) { body } has no semicolon after the condition; do { body } while (condition); ends with a semicolon. (iii) do-while suits menus and input checking, where the body must run once."),
("7.5", "easy", "Write a program to find the factorial of a number using a loop.", "لوپ کی مدد سے کسی عدد کا فیکٹوریل معلوم کرنے کا پروگرام لکھیے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int n, i;\n    long fact = 1;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &n);\n    for (i = 1; i <= n; i++)\n        fact = fact * i;\n    printf(\"Factorial of %d = %ld\\n\", n, fact);\n    return 0;\n}\nFor n = 5 the output is Factorial of 5 = 120."),
("7.5", "medium", "Write a program using a while loop to find the sum of the first n natural numbers.", "⟨while loop⟩ کی مدد سے پہلے ⟨n⟩ قدرتی اعداد کا مجموعہ معلوم کرنے کا پروگرام لکھیے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int n, i = 1, sum = 0;\n    printf(\"Enter n: \");\n    scanf(\"%d\", &n);\n    while (i <= n)\n    {\n        sum = sum + i;\n        i++;\n    }\n    printf(\"Sum = %d\\n\", sum);\n    return 0;\n}\nFor n = 10 the output is Sum = 55."),
("7.3", "medium", "Write a program using nested loops to print the following pattern:\n*\n**\n***\n****", "نیسٹڈ لوپس ⟨(nested loops)⟩ کی مدد سے درج ذیل نمونہ پرنٹ کرنے کا پروگرام لکھیے:\n⟨*⟩\n⟨**⟩\n⟨***⟩\n⟨****⟩",
 "#include <stdio.h>\nint main(void)\n{\n    int i, j;\n    for (i = 1; i <= 4; i++)\n    {\n        for (j = 1; j <= i; j++)\n            printf(\"*\");\n        printf(\"\\n\");\n    }\n    return 0;\n}\nThe outer loop controls the rows; the inner loop prints i stars in row i."),
("7.3", "medium", "Write a program using nested loops to print the following pattern:\n1 2 3 4\n1 2 3\n1 2\n1", "نیسٹڈ لوپس کی مدد سے درج ذیل نمونہ پرنٹ کرنے کا پروگرام لکھیے:\n⟨1 2 3 4⟩\n⟨1 2 3⟩\n⟨1 2⟩\n⟨1⟩",
 "#include <stdio.h>\nint main(void)\n{\n    int i, j;\n    for (i = 4; i >= 1; i--)\n    {\n        for (j = 1; j <= i; j++)\n            printf(\"%d \", j);\n        printf(\"\\n\");\n    }\n    return 0;\n}\nThe outer loop counts down the length of each row; the inner loop prints 1 to i."),
("7.5", "medium", "Write a program that prints all even numbers from 2 to 50 and their sum.", "ایک پروگرام لکھیے جو ⟨2⟩ سے ⟨50⟩ تک تمام جفت اعداد اور ان کا مجموعہ پرنٹ کرے۔",
 "#include <stdio.h>\nint main(void)\n{\n    int i, sum = 0;\n    for (i = 2; i <= 50; i += 2)\n    {\n        printf(\"%d \", i);\n        sum += i;\n    }\n    printf(\"\\nSum = %d\\n\", sum);\n    return 0;\n}\nThe sum printed is 650."),
], LONG=[
("7.1", "medium", "What is a loop? Explain the for, while and do-while loops with their syntax, flowcharts and examples.", "لوپ کیا ہے؟ ⟨for، while⟩ اور ⟨do-while loops⟩ کو ان کے ⟨syntax⟩، فلو چارٹس اور مثالوں کے ساتھ بیان کیجیے۔",
 "A loop (iteration or repetition structure) executes a statement or a block of statements repeatedly as long as a condition remains true. It saves writing the same statements many times.\n"
 "1. for loop: used when the number of repetitions is known in advance.\n"
 "Syntax: for (initialisation; condition; increment/decrement) { body }\n"
 "Working: initialisation runs once; the condition is tested; if true the body runs, then the increment is done and the condition is tested again; the loop ends when the condition becomes false.\n"
 "Flowchart: initialise → diamond (condition?) — True → body → increment → back to diamond; False → exit.\n"
 "Example: for (i = 1; i <= 5; i++) printf(\"%d \", i); prints 1 2 3 4 5.\n"
 "2. while loop: an entry-controlled loop, used when the number of repetitions is not known in advance.\n"
 "Syntax: initialisation; while (condition) { body; update; }\n"
 "Flowchart: diamond (condition?) — True → body (including update) → back to diamond; False → exit. If the condition is false at the start, the body never runs.\n"
 "Example: i = 1; while (i <= 5) { printf(\"%d \", i); i++; }\n"
 "3. do-while loop: an exit-controlled loop; the body runs first and then the condition is tested, so it always runs at least once.\n"
 "Syntax: do { body; update; } while (condition);\n"
 "Flowchart: body → diamond (condition?) — True → back to body; False → exit.\n"
 "Example: i = 1; do { printf(\"%d \", i); i++; } while (i <= 5);\n"
 "All three examples print 1 2 3 4 5. A loop variable that is never changed makes an infinite loop; break and continue can alter the normal flow of any loop."),
("7.3", "hard", "What are nested loops? Explain with an example. Write programs to print the following patterns:\n(a)\n1\n1 2\n1 2 3\n1 2 3 4\n(b)\n* * * *\n* * *\n* *\n*", "نیسٹڈ لوپس کیا ہیں؟ ایک مثال سے وضاحت کیجیے۔ درج ذیل نمونے پرنٹ کرنے کے پروگرام لکھیے:\n(الف)\n⟨1⟩\n⟨1 2⟩\n⟨1 2 3⟩\n⟨1 2 3 4⟩\n(ب)\n⟨* * * *⟩\n⟨* * *⟩\n⟨* *⟩\n⟨*⟩",
 "A nested loop is a loop placed inside the body of another loop. For each single pass of the outer loop, the inner loop runs completely. If the outer loop runs m times and the inner loop n times, the inner body runs m × n times. Nested loops are used for tables, patterns and two-dimensional data: usually the outer loop controls the rows and the inner loop the columns.\n"
 "Example: for (i = 1; i <= 3; i++) for (j = 1; j <= 2; j++) printf(\"%d%d \", i, j); prints 11 12 21 22 31 32 (six passes of the inner body).\n"
 "(a) Program:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    int i, j;\n"
 "    for (i = 1; i <= 4; i++)\n"
 "    {\n"
 "        for (j = 1; j <= i; j++)\n"
 "            printf(\"%d \", j);\n"
 "        printf(\"\\n\");\n"
 "    }\n"
 "    return 0;\n"
 "}\n"
 "Row i prints the numbers 1 to i.\n"
 "(b) Program:\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    int i, j;\n"
 "    for (i = 4; i >= 1; i--)\n"
 "    {\n"
 "        for (j = 1; j <= i; j++)\n"
 "            printf(\"* \");\n"
 "        printf(\"\\n\");\n"
 "    }\n"
 "    return 0;\n"
 "}\n"
 "The outer loop counts down from 4 to 1, so each row has one star less than the previous row; printf(\"\\n\") after the inner loop moves to the next row."),
("7.4", "medium", "Explain the break and continue statements with examples. Write a program that inputs a number and checks whether it is prime, using break.", "⟨break⟩ اور ⟨continue statements⟩ کی مثالوں کے ساتھ وضاحت کیجیے۔ ایک پروگرام لکھیے جو عدد ان پٹ لے کر ⟨break⟩ کی مدد سے جانچے کہ یہ مفرد ⟨(prime)⟩ ہے یا نہیں۔",
 "break: when executed inside a loop (for, while, do-while) or a switch, it ends that loop or switch at once, and control passes to the statement just after it. It is used to leave a loop early when the required result is found. In nested loops it ends only the innermost loop.\n"
 "Example: for (i = 1; i <= 10; i++) { if (i == 5) break; printf(\"%d \", i); } prints 1 2 3 4.\n"
 "continue: used only in loops; it skips the remaining statements of the current pass. In a for loop control goes to the increment part, in while and do-while to the condition test.\n"
 "Example: for (i = 1; i <= 10; i++) { if (i % 2 == 0) continue; printf(\"%d \", i); } prints the odd numbers 1 3 5 7 9.\n"
 "Program (prime check):\n"
 "#include <stdio.h>\n"
 "int main(void)\n"
 "{\n"
 "    int n, i, prime = 1;\n"
 "    printf(\"Enter a number: \");\n"
 "    scanf(\"%d\", &n);\n"
 "    if (n < 2)\n"
 "        prime = 0;\n"
 "    for (i = 2; i <= n / 2; i++)\n"
 "    {\n"
 "        if (n % i == 0)\n"
 "        {\n"
 "            prime = 0;\n"
 "            break;\n"
 "        }\n"
 "    }\n"
 "    if (prime)\n"
 "        printf(\"%d is a prime number\\n\", n);\n"
 "    else\n"
 "        printf(\"%d is not a prime number\\n\", n);\n"
 "    return 0;\n"
 "}\n"
 "As soon as a divisor is found, break stops the loop because further checking is unnecessary. For 17 the output is '17 is a prime number'; for 21 it is '21 is not a prime number'."),
])

# ───────────────────────── Unit 8: Functions ─────────────────────────
U[8] = dict(MCQ=[
("8.1", "easy", "A function that is already defined in the C library, such as sqrt(), is called a:", "جو ⟨function⟩ پہلے سے ⟨C⟩ لائبریری میں موجود ہو، جیسے ⟨sqrt()⟩، کہلاتا ہے:",
 ["built-in (library) function", "user-defined function", "recursive function", "main function"], ["⟨built-in (library) function⟩", "⟨user-defined function⟩", "⟨recursive function⟩", "⟨main function⟩"],
 "Library functions come ready-made with the compiler."),
("8.1", "easy", "The functions sqrt() and pow() are declared in the header file:", "⟨sqrt()⟩ اور ⟨pow()⟩ کس ہیڈر فائل میں ڈکلیئر ہیں؟",
 ["math.h", "stdio.h", "string.h", "ctype.h"], ["⟨math.h⟩", "⟨stdio.h⟩", "⟨string.h⟩", "⟨ctype.h⟩"],
 "Mathematical functions are in math.h."),
("8.2", "medium", "A function prototype tells the compiler the function's:", "⟨function prototype⟩ کمپائلر کو ⟨function⟩ کے بارے میں کیا بتاتا ہے؟",
 ["name, return type and parameter types", "complete body", "output on the screen", "memory address only"], ["نام، ⟨return type⟩ اور ⟨parameters⟩ کی اقسام", "مکمل باڈی", "اسکرین پر آؤٹ پٹ", "صرف میموری ایڈریس"],
 "e.g. int max(int, int); — it ends with a semicolon."),
("8.2", "medium", "Which of the following is a correct function prototype?", "درج ذیل میں سے کون سا درست ⟨function prototype⟩ ہے؟",
 ["int sum(int a, int b);", "int sum(int a, int b)", "sum int(a, b);", "int sum(a int, b int);"], ["⟨int sum(int a, int b);⟩", "⟨int sum(int a, int b)⟩", "⟨sum int(a, b);⟩", "⟨int sum(a int, b int);⟩"],
 "A prototype is the function header followed by a semicolon."),
("8.3", "easy", "The keyword used to send a value back from a function to the calling function is:", "⟨function⟩ سے ⟨calling function⟩ کو قیمت واپس بھیجنے کے لیے استعمال ہونے والا ⟨keyword⟩ ہے:",
 ["return", "break", "exit", "continue"], ["⟨return⟩", "⟨break⟩", "⟨exit⟩", "⟨continue⟩"],
 "return ends the function and passes back its value."),
("8.3", "easy", "The return type of a function that does not return any value is:", "جو ⟨function⟩ کوئی قیمت واپس نہ کرے اس کی ⟨return type⟩ ہوتی ہے:",
 ["void", "int", "float", "char"], ["⟨void⟩", "⟨int⟩", "⟨float⟩", "⟨char⟩"],
 "void means 'no value'."),
("8.3", "medium", "The values written in the brackets of a function call are called:", "⟨function call⟩ کی بریکٹ میں لکھی گئی قیمتیں کہلاتی ہیں:",
 ["actual arguments", "formal parameters", "local variables", "prototypes"], ["⟨actual arguments⟩", "⟨formal parameters⟩", "⟨local variables⟩", "⟨prototypes⟩"],
 "Formal parameters are in the definition; actual arguments are in the call."),
("8.3", "medium", "If int sq(int x) { return x * x; } then the value of sq(4) + 1 is:", "اگر ⟨int sq(int x) { return x * x; }⟩ ہو تو ⟨sq(4) + 1⟩ کی قیمت ہے:",
 ["17", "16", "9", "25"], ["⟨17⟩", "⟨16⟩", "⟨9⟩", "⟨25⟩"],
 "sq(4) returns 16, and 16 + 1 = 17."),
("8.3", "hard", "Using the return statement, a C function can return at most:", "⟨return statement⟩ کے ذریعے ⟨C⟩ کا ⟨function⟩ زیادہ سے زیادہ کتنی قیمتیں واپس کر سکتا ہے؟",
 ["one value", "two values", "ten values", "any number of values"], ["ایک قیمت", "دو قیمتیں", "دس قیمتیں", "جتنی چاہے قیمتیں"],
 "return passes back a single value (several values need pointers, arrays or structures)."),
("8.4", "easy", "A variable declared inside a function is called a:", "⟨function⟩ کے اندر ڈکلیئر کیا گیا متغیر کہلاتا ہے:",
 ["local variable", "global variable", "external constant", "formal function"], ["⟨local variable⟩", "⟨global variable⟩", "⟨external constant⟩", "⟨formal function⟩"],
 "A local variable is known only inside its own function or block."),
("8.4", "medium", "A variable declared outside all functions, usable by every function of the program, is a:", "تمام ⟨functions⟩ سے باہر ڈکلیئر کیا گیا متغیر، جسے پروگرام کا ہر ⟨function⟩ استعمال کر سکے، کہلاتا ہے:",
 ["global variable", "local variable", "parameter", "register"], ["⟨global variable⟩", "⟨local variable⟩", "⟨parameter⟩", "⟨register⟩"],
 "Global variables exist for the whole run of the program."),
("8.5", "medium", "Dividing a large program into functions is mainly an example of:", "بڑے پروگرام کو ⟨functions⟩ میں تقسیم کرنا بنیادی طور پر کس کی مثال ہے؟",
 ["modular (structured) programming", "machine-language programming", "data redundancy", "data communication"], ["⟨modular (structured) programming⟩", "مشینی زبان کی پروگرامنگ", "ڈیٹا کی تکرار", "ڈیٹا کمیونیکیشن"],
 "Each module (function) does one task."),
], SHORT=[
("8.1", "easy", "Differentiate between built-in and user-defined functions with examples.", "⟨built-in⟩ اور ⟨user-defined functions⟩ میں مثالوں کے ساتھ فرق بیان کیجیے۔",
 "Built-in (library) functions are pre-written functions supplied with the C compiler in header files; the programmer only includes the header and calls them, e.g. printf() and scanf() (stdio.h), sqrt() and pow() (math.h), strlen() (string.h). User-defined functions are written by the programmer to perform a particular task of the program, e.g. a function area() that calculates the area of a circle or max() that finds the larger of two numbers; they need a prototype, definition and call."),
("8.2", "medium", "What is a function prototype? Why is it needed? Give an example.", "⟨function prototype⟩ کیا ہے؟ اس کی ضرورت کیوں ہے؟ ایک مثال دیجیے۔",
 "A function prototype (declaration) is a statement that tells the compiler the name of a function, its return type and the number and types of its parameters, before the function is used. It ends with a semicolon and is usually written before main(). It lets the compiler check that each call passes the correct number and type of arguments and uses the returned value properly. Example: float area(float r); or int max(int a, int b);"),
("8.3", "medium", "Write a function that receives two numbers and returns the greater one. Call it from main().", "ایک ⟨function⟩ لکھیے جو دو اعداد وصول کر کے بڑا عدد واپس کرے۔ اسے ⟨main()⟩ سے ⟨call⟩ کیجیے۔",
 "#include <stdio.h>\nint greater(int a, int b);\nint main(void)\n{\n    int x, y;\n    printf(\"Enter two numbers: \");\n    scanf(\"%d %d\", &x, &y);\n    printf(\"Greater = %d\\n\", greater(x, y));\n    return 0;\n}\nint greater(int a, int b)\n{\n    if (a > b)\n        return a;\n    else\n        return b;\n}"),
("8.4", "medium", "Differentiate between local and global variables.", "⟨local⟩ اور ⟨global variables⟩ میں فرق بیان کیجیے۔",
 "A local variable is declared inside a function (or block); it can be used only within that function, is created when the function is called and destroyed when it returns, and contains garbage unless initialised. A global variable is declared outside all functions, usually at the top of the program; it can be used by every function after its declaration, exists for the whole run of the program and is automatically initialised to zero. If both have the same name, the local one hides the global one inside that function."),
("8.5", "easy", "Write any four advantages of using functions.", "⟨functions⟩ استعمال کرنے کے کوئی سے چار فوائد لکھیے۔",
 "(i) Reusability: a function is written once and can be called many times, even in other programs. (ii) Less code: repeated statements are not written again and again. (iii) Easier to understand and debug: a large program is divided into small modules, each doing one task, so errors are located and fixed easily. (iv) Teamwork and easier modification: different programmers can write different functions, and a change in one function does not affect the others."),
("8.3", "medium", "Differentiate between formal parameters and actual arguments with an example.", "⟨formal parameters⟩ اور ⟨actual arguments⟩ میں مثال کے ساتھ فرق بیان کیجیے۔",
 "Formal parameters are the variables written in the header of the function definition; they receive values when the function is called and are local to the function. Actual arguments are the values or variables written in the function call; their values are copied into the formal parameters (call by value). Example: in int add(int a, int b) { return a + b; }, a and b are formal parameters; in the call s = add(x, 5); x and 5 are actual arguments."),
("8.3", "medium", "Write a function that receives an integer and returns its factorial. Use it in main().", "ایک ⟨function⟩ لکھیے جو عددِ صحیح وصول کر کے اس کا فیکٹوریل واپس کرے۔ اسے ⟨main()⟩ میں استعمال کیجیے۔",
 "#include <stdio.h>\nlong factorial(int n);\nint main(void)\n{\n    int num;\n    printf(\"Enter a number: \");\n    scanf(\"%d\", &num);\n    printf(\"Factorial = %ld\\n\", factorial(num));\n    return 0;\n}\nlong factorial(int n)\n{\n    long f = 1;\n    int i;\n    for (i = 2; i <= n; i++)\n        f = f * i;\n    return f;\n}"),
], LONG=[
("8.5", "medium", "What is a function? Explain the characteristics and advantages of functions in C.", "⟨function⟩ کیا ہے؟ ⟨C⟩ میں ⟨functions⟩ کی خصوصیات اور فوائد بیان کیجیے۔",
 "A function is a named, self-contained block of statements that performs a specific task. It can receive data (arguments), process it and return a result. Every C program has at least one function, main(); other functions are built-in (library) or user-defined.\n"
 "Characteristics of functions:\n"
 "1. Each function has a unique name, by which it is called, e.g. area(), max().\n"
 "2. A function performs one well-defined task.\n"
 "3. A function is independent: it has its own local variables, and its statements are executed only when it is called.\n"
 "4. A function may take zero or more inputs (parameters) and may return one value with the return statement; the type of that value is the return type (void if nothing is returned).\n"
 "5. A function can be called any number of times from main() or from other functions; after it finishes, control returns to the statement after the call.\n"
 "6. A user-defined function has three parts: prototype (declaration), definition (header and body) and call.\n"
 "7. Arguments are normally passed by value: the function works on copies, so the caller's variables are not changed.\n"
 "8. A function can call itself (recursion).\n"
 "Advantages:\n"
 "1. Modularity: a large program is divided into small, manageable modules.\n"
 "2. Reusability: once written and tested, a function can be used again in the same or other programs.\n"
 "3. Less code and less memory: repeated code is written only once.\n"
 "4. Easy debugging and testing: each function can be tested separately and errors are easy to locate.\n"
 "5. Easy maintenance: a change is made in one place only.\n"
 "6. Better readability: meaningful function names make the program easy to understand.\n"
 "7. Teamwork: different programmers can develop different functions at the same time."),
("8.2", "medium", "Explain the function prototype, function definition, function call, arguments and return statement with the help of a program that calculates the area of a circle using a function.", "⟨function prototype⟩، ⟨function definition⟩، ⟨function call⟩، ⟨arguments⟩ اور ⟨return statement⟩ کی وضاحت ایسے پروگرام کی مدد سے کیجیے جو ⟨function⟩ کے ذریعے دائرے کا رقبہ معلوم کرے۔",
 "Program:\n"
 "#include <stdio.h>\n"
 "float area(float r);                /* function prototype */\n"
 "int main(void)\n"
 "{\n"
 "    float radius, a;\n"
 "    printf(\"Enter radius: \");\n"
 "    scanf(\"%f\", &radius);\n"
 "    a = area(radius);               /* function call */\n"
 "    printf(\"Area = %.2f\\n\", a);\n"
 "    return 0;\n"
 "}\n"
 "float area(float r)                 /* function definition */\n"
 "{\n"
 "    float result;\n"
 "    result = 3.14159 * r * r;\n"
 "    return result;                  /* return statement */\n"
 "}\n"
 "1. Function prototype: float area(float r); declares the function before use — its return type (float), name (area) and parameter type (float). It ends with a semicolon. It lets the compiler check every call.\n"
 "2. Function definition: the actual code of the function. Its header float area(float r) repeats the return type, name and formal parameters (without a semicolon), followed by the body in braces containing local variables (result) and statements.\n"
 "3. Function call: a = area(radius); transfers control to the function. The value of radius is copied into r. After the function finishes, control returns to main() and the returned value is stored in a.\n"
 "4. Arguments/parameters: radius is the actual argument (in the call); r is the formal parameter (in the definition). The number, order and types of actual arguments must match the formal parameters. Here they are passed by value.\n"
 "5. return statement: return result; ends the function and sends one value back to the caller. Its type should match the return type. A void function needs no value (it may use return; alone).\n"
 "Sample run: input 7 gives Area = 153.94."),
("8.4", "hard", "What are local and global variables? Explain their scope and lifetime with a program. Also explain what happens when a local variable has the same name as a global variable.", "⟨local⟩ اور ⟨global variables⟩ کیا ہیں؟ ایک پروگرام کی مدد سے ان کے ⟨scope⟩ اور ⟨lifetime⟩ کی وضاحت کیجیے۔ یہ بھی بتائیے کہ جب ⟨local variable⟩ کا نام ⟨global variable⟩ جیسا ہو تو کیا ہوتا ہے۔",
 "Scope is the part of the program in which a variable can be used; lifetime is the time for which it exists in memory.\n"
 "Local variables: declared inside a function or a block. Scope: only that function/block; other functions cannot use them. Lifetime: created each time the function is called and destroyed when it returns, so their values are not kept between calls (unless declared static). They are not initialised automatically. Parameters are also local.\n"
 "Global variables: declared outside all functions, usually before main(). Scope: every function written after the declaration. Lifetime: the whole execution of the program. They are initialised to 0 automatically. They are useful for data shared by many functions but should be used carefully because any function can change them.\n"
 "Program:\n"
 "#include <stdio.h>\n"
 "int count = 0;                      /* global variable */\n"
 "int total = 100;                    /* global variable */\n"
 "void show(void)\n"
 "{\n"
 "    int total = 5;                  /* local variable hides the global total */\n"
 "    count++;\n"
 "    printf(\"In show: count = %d, total = %d\\n\", count, total);\n"
 "}\n"
 "int main(void)\n"
 "{\n"
 "    int x = 10;                     /* local to main */\n"
 "    show();\n"
 "    show();\n"
 "    printf(\"In main: count = %d, total = %d, x = %d\\n\", count, total, x);\n"
 "    return 0;\n"
 "}\n"
 "Output:\n"
 "In show: count = 1, total = 5\n"
 "In show: count = 2, total = 5\n"
 "In main: count = 2, total = 100, x = 10\n"
 "Explanation: count is global, so both functions use the same variable and its value increases with each call. x is local to main() and cannot be used in show(). Inside show() the local total (5) has the same name as the global total; within show() the local variable hides (takes priority over) the global one, while main() still sees the global total = 100."),
])
