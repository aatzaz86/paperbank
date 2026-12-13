# -*- coding: utf-8 -*-
"""Sindh boards Computer Science XII (HSSC-II) — Sindh revised curriculum (National Curriculum 2022-23), units 8-14,
continuing the Sindh XI book. Unit numbering to be verified against the ZUEB Grade XII Computer Science syllabus 2025.
Written in our own words; every item carries English and Urdu (⟨ ⟩ reads LTR; code goes between ``` marks).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 8: Object-Oriented Programming ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "In object-oriented programming, a blueprint from which objects are created is called a:", "آبجیکٹ اورینٹڈ پروگرامنگ میں جس خاکے سے آبجیکٹ بنائے جاتے ہیں وہ کہلاتا ہے:",
 ["class", "object", "function", "variable"], ["کلاس", "آبجیکٹ", "فنکشن", "ویری ایبل"],
 "A class is the template; objects are its instances."),
("8.2", "easy", "Wrapping data and the methods that act on it into a single unit is called:", "ڈیٹا اور اس پر عمل کرنے والے میتھڈز کو ایک اکائی میں سمیٹنا کہلاتا ہے:",
 ["encapsulation", "inheritance", "polymorphism", "compilation"], ["انکیپسولیشن", "وراثت (انہیریٹنس)", "پولیمورفزم", "کمپائلیشن"],
 "Encapsulation binds data and methods together."),
("8.3", "medium", "The feature by which a class acquires the properties of another class is called:", "جس خصوصیت سے ایک کلاس دوسری کلاس کی خصوصیات حاصل کرے وہ کہلاتی ہے:",
 ["inheritance", "encapsulation", "abstraction", "iteration"], ["وراثت (انہیریٹنس)", "انکیپسولیشن", "ایبسٹریکشن", "اٹریشن"],
 "Inheritance lets a child class reuse a parent class."),
("8.4", "medium", "The ability of the same method name to behave differently for different objects is called:", "ایک ہی میتھڈ نام کا مختلف آبجیکٹس کے لیے مختلف عمل کرنا کہلاتا ہے:",
 ["polymorphism", "encapsulation", "inheritance", "recursion"], ["پولیمورفزم", "انکیپسولیشن", "وراثت", "ری کرشن"],
 "Polymorphism = 'many forms' of the same method."),
], SHORT=[
("8.1", "easy", "Differentiate between a class and an object.", "کلاس اور آبجیکٹ میں فرق کیجیے۔",
 "A class is a blueprint or template that defines the data (attributes) and methods (functions) common to a kind of thing; it does not itself occupy memory for data. An object is a specific instance created from a class, with its own values for the attributes. For example, 'Car' is a class, while a particular red car is an object of that class."),
("8.2", "medium", "What is encapsulation? Why is it useful?", "انکیپسولیشن کیا ہے؟ یہ کیوں مفید ہے؟",
 "Encapsulation is the OOP principle of wrapping the data (attributes) and the methods that operate on it into a single unit (a class), and controlling access to the data through methods. It is useful because it hides the internal details (data hiding), protects the data from accidental change, and makes programs easier to maintain and reuse."),
("8.3", "medium", "What is inheritance? Give an example.", "وراثت (انہیریٹنس) کیا ہے؟ ایک مثال دیجیے۔",
 "Inheritance is the OOP feature by which a new class (the child or derived class) takes on the attributes and methods of an existing class (the parent or base class) and can add or change features of its own. It promotes code reuse. For example, a class 'Vehicle' may have attributes like speed, and classes 'Car' and 'Bus' inherit from it and add their own features."),
], LONGA=[
("8.1", "medium", "What is object-oriented programming? Explain the terms class, object, attribute and method.", "آبجیکٹ اورینٹڈ پروگرامنگ کیا ہے؟ کلاس، آبجیکٹ، ایٹریبیوٹ اور میتھڈ کی وضاحت کیجیے۔",
 "Object-oriented programming (OOP) is a style of programming that organises a program around objects — self-contained units that combine data and the operations on that data — rather than around separate functions and data. Its central ideas are: A class is a blueprint or template that describes what data and behaviour a kind of object will have; for example, a class 'Student'. An object is a particular instance created from a class, with its own data values; for example, a specific student. An attribute (or property/field) is a data item stored in an object, such as the student's name or roll number. A method is a function defined in a class that describes the behaviour of its objects, such as a method to display the student's details. In OOP we first define classes with their attributes and methods, then create objects from them and call their methods. OOP makes large programs easier to design, understand, reuse and maintain, and it supports the four pillars: encapsulation, inheritance, polymorphism and abstraction."),
], LONGB=[
("8.3", "medium", "Explain the four pillars of object-oriented programming (encapsulation, inheritance, polymorphism and abstraction).", "آبجیکٹ اورینٹڈ پروگرامنگ کے چار ستون (انکیپسولیشن، وراثت، پولیمورفزم اور ایبسٹریکشن) بیان کیجیے۔",
 "Object-oriented programming rests on four main principles. (1) Encapsulation is the wrapping of data and the methods that act on it into a single class, and hiding the internal data from outside access (data hiding), so it can be changed only through the class's own methods; this protects the data and makes code easier to maintain. (2) Inheritance is the ability of a derived (child) class to acquire the attributes and methods of a base (parent) class and to add its own, which allows code reuse and a natural hierarchy (e.g. 'Car' inherits from 'Vehicle'). (3) Polymorphism, meaning 'many forms', is the ability of the same method name or operator to behave differently depending on the object or data it is used with, for example a 'draw' method behaving differently for a circle and a square (achieved through overriding or overloading). (4) Abstraction is showing only the essential features of an object and hiding the complex implementation details, so the user works with a simple interface. Together these principles make object-oriented programs modular, reusable, secure and easy to extend."),
])

# ───────────── Unit 9: Data Structures and Algorithms ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "A collection of elements of the same type stored at contiguous memory locations is called a/an:", "ایک ہی قسم کے عناصر کا مجموعہ جو ملحقہ میموری مقامات پر محفوظ ہو کہلاتا ہے:",
 ["array", "function", "class", "loop"], ["ارے", "فنکشن", "کلاس", "لوپ"],
 "An array stores same-type elements in contiguous memory."),
("9.2", "easy", "A data structure that works on the Last-In-First-Out (LIFO) principle is a:", "جو ڈیٹا اسٹرکچر لاسٹ اِن فرسٹ آؤٹ (⟨LIFO⟩) اصول پر کام کرے وہ ہے:",
 ["stack", "queue", "array", "tree"], ["اسٹیک", "کیو (قطار)", "ارے", "ٹری"],
 "A stack is LIFO; a queue is FIFO."),
("9.2", "medium", "A data structure that works on the First-In-First-Out (FIFO) principle is a:", "جو ڈیٹا اسٹرکچر فرسٹ اِن فرسٹ آؤٹ (⟨FIFO⟩) اصول پر کام کرے وہ ہے:",
 ["queue", "stack", "array", "graph"], ["کیو (قطار)", "اسٹیک", "ارے", "گراف"],
 "A queue serves elements in the order they arrive (FIFO)."),
("9.3", "medium", "Binary search can be applied only to a list that is:", "بائنری سرچ صرف اس فہرست پر لاگو ہو سکتی ہے جو:",
 ["sorted", "unsorted", "empty", "circular"], ["ترتیب شدہ (sorted)", "غیر ترتیب شدہ", "خالی", "دائروی"],
 "Binary search needs a sorted list."),
], SHORT=[
("9.2", "easy", "Differentiate between a stack and a queue.", "اسٹیک اور کیو میں فرق کیجیے۔",
 "A stack is a data structure that works on the Last-In-First-Out (LIFO) principle: the element added last is removed first, using push and pop operations at one end (the top). A queue works on the First-In-First-Out (FIFO) principle: the element added first is removed first, with insertion at the rear and removal from the front."),
("9.3", "medium", "Differentiate between linear search and binary search.", "لینئر سرچ اور بائنری سرچ میں فرق کیجیے۔",
 "Linear (sequential) search checks each element of a list one by one from the start until the item is found or the list ends; it works on any list but is slow for large lists. Binary search repeatedly divides a sorted list in half, comparing the middle element with the target, and so finds the item much faster; but it works only on a list that is already sorted."),
("9.4", "medium", "Name any two sorting algorithms and state what sorting means.", "کوئی دو سورٹنگ الگورتھمز کے نام لکھیے اور بتائیے کہ سورٹنگ کیا ہے۔",
 "Sorting means arranging the elements of a list in a particular order, usually ascending or descending. Two common sorting algorithms are bubble sort (which repeatedly swaps adjacent out-of-order elements) and selection sort (which repeatedly selects the smallest remaining element and places it in position); others include insertion sort and quick sort."),
], LONGA=[
("9.2", "medium", "What are stacks and queues? Describe their operations and give one use of each.", "اسٹیک اور کیو کیا ہیں؟ ان کے آپریشنز بیان کیجیے اور ہر ایک کا ایک استعمال لکھیے۔",
 "Stacks and queues are linear data structures that store elements in a particular order. A stack follows the Last-In-First-Out (LIFO) rule: elements are added and removed only from one end called the top. Its main operations are push (add an element to the top), pop (remove the top element) and peek/top (look at the top element). Stacks are used for the 'undo' feature in software, for evaluating expressions, and to keep track of function calls (the call stack). A queue follows the First-In-First-Out (FIFO) rule: elements are added at the rear (enqueue) and removed from the front (dequeue). Queues are used wherever things must be served in the order they arrive, such as print jobs waiting for a printer, tasks in a CPU scheduler, or customers in a service line. Both are built using arrays or linked lists, and choosing the right structure makes programs more efficient."),
], LONGB=[
("9.4", "medium", "Explain the bubble sort algorithm with an example, and write its steps.", "بَبل سورٹ الگورتھم مثال کے ساتھ بیان کیجیے اور اس کے مراحل لکھیے۔",
 "Bubble sort is a simple sorting algorithm that arranges a list in order by repeatedly comparing each pair of adjacent elements and swapping them if they are in the wrong order; after each full pass the largest remaining element 'bubbles' to its correct place at the end. Its steps are: (1) start from the first element and compare it with the next; (2) if they are in the wrong order, swap them; (3) move to the next pair and repeat to the end of the list (one pass); (4) repeat the passes, each time ignoring the already-sorted elements at the end, until no swaps are needed. For example, to sort 5, 1, 4, 2 in ascending order: first pass gives 1, 4, 2, 5 (5 moves to the end); second pass gives 1, 2, 4, 5; a final pass makes no swaps, so the list 1, 2, 4, 5 is sorted. Bubble sort is easy to understand but slow for large lists, as it may make many comparisons and swaps."),
])

# ───────────── Unit 10: Database Systems and SQL ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "An organised collection of related data is called a:", "متعلقہ ڈیٹا کا منظم مجموعہ کہلاتا ہے:",
 ["database", "program", "network", "compiler"], ["ڈیٹابیس", "پروگرام", "نیٹ ورک", "کمپائلر"],
 "A database is an organised collection of related data."),
("10.2", "easy", "A column that uniquely identifies each record in a table is called the:", "جو کالم کسی ٹیبل میں ہر ریکارڈ کی منفرد شناخت کرے وہ کہلاتا ہے:",
 ["primary key", "foreign key", "field", "query"], ["پرائمری کی", "فارن کی", "فیلڈ", "کوئری"],
 "A primary key uniquely identifies each row."),
("10.3", "easy", "The SQL command used to retrieve data from a table is:", "ٹیبل سے ڈیٹا حاصل کرنے کے لیے ⟨SQL⟩ کمانڈ ہے:",
 ["SELECT", "DELETE", "DROP", "UPDATE"], ["⟨SELECT⟩", "⟨DELETE⟩", "⟨DROP⟩", "⟨UPDATE⟩"],
 "SELECT retrieves data; others modify it."),
("10.3", "medium", "The SQL command used to add a new record to a table is:", "ٹیبل میں نیا ریکارڈ شامل کرنے کے لیے ⟨SQL⟩ کمانڈ ہے:",
 ["INSERT", "SELECT", "CREATE", "ALTER"], ["⟨INSERT⟩", "⟨SELECT⟩", "⟨CREATE⟩", "⟨ALTER⟩"],
 "INSERT adds a new record (row)."),
], SHORT=[
("10.2", "easy", "Differentiate between a primary key and a foreign key.", "پرائمری کی اور فارن کی میں فرق کیجیے۔",
 "A primary key is a field (or set of fields) that uniquely identifies each record in a table; it cannot be empty or repeated. A foreign key is a field in one table that refers to the primary key of another table, creating a link (relationship) between the two tables. The primary key enforces uniqueness; the foreign key maintains referential integrity between tables."),
("10.1", "medium", "What is a DBMS? Write two advantages.", "⟨DBMS⟩ کیا ہے؟ دو فوائد لکھیے۔",
 "A DBMS (Database Management System) is software that lets users create, store, organise, retrieve and manage data in a database (examples: MySQL, Oracle, SQLite). Its advantages include: it reduces data duplication and keeps data consistent; it allows fast searching and retrieval through queries; it provides security and controlled access; and it allows many users to share the same data safely."),
("10.3", "medium", "Write an SQL statement to select all records from a table named Students.", "⟨Students⟩ نامی ٹیبل سے تمام ریکارڈز منتخب کرنے کے لیے ⟨SQL⟩ بیان لکھیے۔",
 "```\nSELECT * FROM Students;\n```\nThe asterisk (*) means 'all columns', so this statement retrieves every column of every record in the Students table. To select only some columns, their names are written in place of *, e.g. SELECT name, marks FROM Students;."),
], LONGA=[
("10.3", "medium", "Describe the basic SQL commands (SELECT, INSERT, UPDATE, DELETE) with an example of each.", "بنیادی ⟨SQL⟩ کمانڈز (⟨SELECT، INSERT، UPDATE، DELETE⟩) کو ہر ایک کی مثال کے ساتھ بیان کیجیے۔",
 "SQL (Structured Query Language) is the standard language for working with data in a relational database. Its basic data-manipulation commands are: (1) SELECT, used to retrieve data from one or more tables, e.g. SELECT name, marks FROM Students WHERE marks > 50; which returns the names and marks of students scoring above 50. (2) INSERT, used to add a new record, e.g. INSERT INTO Students (name, marks) VALUES ('Ali', 80);. (3) UPDATE, used to change existing records, e.g. UPDATE Students SET marks = 85 WHERE name = 'Ali';. (4) DELETE, used to remove records, e.g. DELETE FROM Students WHERE marks < 33;. A WHERE clause is used with SELECT, UPDATE and DELETE to pick the particular rows to act on; without it, UPDATE and DELETE affect all rows. These four commands let users read and change the data in a database."),
], LONGB=[
("10.1", "medium", "Explain the relational database model: tables, records, fields, keys and relationships.", "ریلیشنل ڈیٹابیس ماڈل بیان کیجیے: ٹیبلز، ریکارڈز، فیلڈز، کیز اور تعلقات۔",
 "In the relational database model, data is stored in the form of tables (also called relations). Each table represents one kind of entity, for example Students or Courses. A table is made of rows and columns: each row is a record (or tuple) that holds all the data about one item (one student), and each column is a field (or attribute) that holds one kind of information (such as name, roll number or marks). To keep data organised and linked, keys are used: a primary key is a field whose value is unique for each record and identifies it (such as roll number); a foreign key is a field in one table that refers to the primary key of another table. By matching a foreign key in one table to the primary key of another, relationships are formed between tables — for example, a Marks table can link to a Students table through the student's roll number. This model reduces duplication, keeps data consistent (referential integrity) and allows powerful queries that combine data from several related tables. It is the basis of most modern database systems."),
])

# ───────────── Unit 11: Web Development ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "The language used to give the structure and content of a web page is:", "ویب پیج کی ساخت اور مواد دینے کے لیے استعمال ہونے والی زبان ہے:",
 ["HTML", "SQL", "Python", "C++"], ["⟨HTML⟩", "⟨SQL⟩", "پائتھون", "⟨C++⟩"],
 "HTML structures the content of a web page."),
("11.2", "easy", "The language used to style the appearance of a web page (colours, layout) is:", "ویب پیج کی ظاہری شکل (رنگ، ترتیب) دینے کے لیے استعمال ہونے والی زبان ہے:",
 ["CSS", "HTML", "SQL", "FTP"], ["⟨CSS⟩", "⟨HTML⟩", "⟨SQL⟩", "⟨FTP⟩"],
 "CSS controls the presentation/styling."),
("11.1", "medium", "In HTML, the tag used to create a hyperlink is:", "⟨HTML⟩ میں ہائپر لنک بنانے کے لیے استعمال ہونے والا ٹیگ ہے:",
 ["<a>", "<p>", "<img>", "<h1>"], ["⟨<a>⟩", "⟨<p>⟩", "⟨<img>⟩", "⟨<h1>⟩"],
 "<a href=...> creates a hyperlink."),
("11.3", "medium", "Code that runs on the user's browser (such as JavaScript) is called:", "جو کوڈ صارف کے براؤزر پر چلے (مثلاً جاوا اسکرپٹ) وہ کہلاتا ہے:",
 ["client-side", "server-side", "database", "offline"], ["کلائنٹ سائیڈ", "سرور سائیڈ", "ڈیٹابیس", "آف لائن"],
 "Client-side code runs in the browser; server-side on the server."),
], SHORT=[
("11.2", "easy", "Differentiate between HTML and CSS.", "⟨HTML⟩ اور ⟨CSS⟩ میں فرق کیجیے۔",
 "HTML (HyperText Markup Language) is used to create the structure and content of a web page — its headings, paragraphs, images, links and tables. CSS (Cascading Style Sheets) is used to control the presentation or style of the page — the colours, fonts, spacing and layout. In short, HTML provides the content and CSS makes it look attractive."),
("11.1", "medium", "Write the basic structure (tags) of an HTML document.", "⟨HTML⟩ دستاویز کی بنیادی ساخت (ٹیگز) لکھیے۔",
 "```\n<!DOCTYPE html>\n<html>\n <head>\n  <title>Page Title</title>\n </head>\n <body>\n  <h1>Heading</h1>\n  <p>A paragraph.</p>\n </body>\n</html>\n```\nThe <html> element contains the whole page; <head> holds information such as the title, and <body> holds the visible content."),
("11.3", "medium", "Differentiate between client-side and server-side processing.", "کلائنٹ سائیڈ اور سرور سائیڈ پروسیسنگ میں فرق کیجیے۔",
 "Client-side processing happens in the user's own browser, using languages like HTML, CSS and JavaScript; it makes pages interactive quickly without contacting the server. Server-side processing happens on the web server, using languages like PHP or Python; it handles tasks such as accessing databases, checking logins and generating pages, then sends the result to the browser."),
], LONGA=[
("11.1", "medium", "What is HTML? Describe its basic structure and any four common tags.", "⟨HTML⟩ کیا ہے؟ اس کی بنیادی ساخت اور کوئی چار عام ٹیگز بیان کیجیے۔",
 "HTML (HyperText Markup Language) is the standard language used to create web pages; it uses 'tags' to mark up the content and tell the browser how to structure it. An HTML document has a basic structure: it begins with <!DOCTYPE html>, then an <html> element that contains two parts — a <head> section (which holds information about the page such as its <title>) and a <body> section (which holds the visible content shown in the browser). Tags usually come in pairs, an opening tag and a closing tag (e.g. <p> ... </p>). Four common tags are: <h1> to <h6> for headings of different sizes; <p> for a paragraph of text; <a href='...'> for a hyperlink to another page; and <img src='...'> to insert an image. Other useful tags include <ul>/<li> for lists and <table> for tables. By combining these tags, a developer builds the structure and content of a web page, which can then be styled with CSS and made interactive with JavaScript."),
], LONGB=[
("11.3", "medium", "Explain how a website works: the roles of the browser, web server, HTML/CSS and databases.", "ویب سائٹ کیسے کام کرتی ہے، بیان کیجیے: براؤزر، ویب سرور، ⟨HTML/CSS⟩ اور ڈیٹابیس کے کردار۔",
 "A website works through the cooperation of several parts. The web browser (such as Chrome) is the client program on the user's device; when the user types an address or clicks a link, the browser sends a request over the Internet to a web server. The web server is a powerful computer that stores the website's files and programs; it receives the request, does any needed processing, and sends back the web page. The page's content and structure are written in HTML, and its appearance (colours, fonts, layout) is controlled by CSS; the browser reads these and displays the page, and JavaScript running in the browser makes it interactive (client-side). For dynamic sites — such as online shops or result systems — the server runs server-side programs that fetch or store information in a database (using SQL), then build the page from that data before sending it. Thus the browser requests and displays, the server processes and responds, HTML/CSS present the content, and the database stores the information, all working together to deliver a website."),
])

# ───────────── Unit 12: Computer Networks and Data Communication ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "A network that covers a small area such as a single building is a:", "ایک چھوٹے علاقے مثلاً ایک عمارت پر محیط نیٹ ورک ہے:",
 ["LAN", "WAN", "MAN", "PAN"], ["⟨LAN⟩", "⟨WAN⟩", "⟨MAN⟩", "⟨PAN⟩"],
 "LAN = Local Area Network (small area)."),
("12.2", "easy", "The set of rules that govern communication over a network is called a:", "نیٹ ورک پر رابطے کو کنٹرول کرنے والے قواعد کا مجموعہ کہلاتا ہے:",
 ["protocol", "topology", "bandwidth", "packet"], ["پروٹوکول", "ٹوپولوجی", "بینڈوڈتھ", "پیکٹ"],
 "A protocol is a set of communication rules."),
("12.2", "medium", "How many layers are there in the OSI model?", "⟨OSI⟩ ماڈل میں کتنی لیئرز ہوتی ہیں؟",
 ["7", "5", "4", "3"], ["⟨7⟩", "⟨5⟩", "⟨4⟩", "⟨3⟩"],
 "The OSI reference model has seven layers."),
("12.3", "medium", "A unique numerical address assigned to each device on a network is its:", "نیٹ ورک پر ہر آلے کو دیا گیا منفرد عددی پتہ ہے:",
 ["IP address", "URL", "protocol", "hostname"], ["⟨IP⟩ ایڈریس", "⟨URL⟩", "پروٹوکول", "ہوسٹ نام"],
 "An IP address identifies a device on a network."),
], SHORT=[
("12.1", "easy", "Differentiate between LAN and WAN.", "⟨LAN⟩ اور ⟨WAN⟩ میں فرق کیجیے۔",
 "A LAN (Local Area Network) covers a small area such as a room, building or campus, is usually privately owned, and has high speed and low cost. A WAN (Wide Area Network) covers a large geographical area such as a country or the whole world (the Internet is the largest WAN), often uses public/leased communication lines, and is generally slower and costlier than a LAN."),
("12.2", "medium", "What is a protocol? Name any two common network protocols.", "پروٹوکول کیا ہے؟ کوئی دو عام نیٹ ورک پروٹوکولز کے نام لکھیے۔",
 "A protocol is a set of agreed rules that control how data is formatted, transmitted and received over a network, so that different devices can communicate correctly. Two common protocols are TCP/IP (the basic protocol suite of the Internet) and HTTP/HTTPS (used by web browsers); others include FTP (file transfer) and SMTP (email)."),
("12.4", "medium", "Write any three ways to keep a computer network secure.", "کمپیوٹر نیٹ ورک کو محفوظ رکھنے کے کوئی تین طریقے لکھیے۔",
 "A network can be kept secure by using strong passwords and user authentication; installing a firewall to control incoming and outgoing traffic; using antivirus software and keeping systems updated; encrypting data so it cannot be read if intercepted; and limiting user access rights. Regular backups and educating users also improve security."),
], LONGA=[
("12.1", "medium", "What is a computer network? Describe its types (LAN, MAN, WAN) and benefits.", "کمپیوٹر نیٹ ورک کیا ہے؟ اس کی اقسام (⟨LAN، MAN، WAN⟩) اور فوائد بیان کیجیے۔",
 "A computer network is a group of two or more computers and other devices connected together so that they can share data, resources and communication. Networks are classified by the area they cover: a LAN (Local Area Network) connects devices in a small area such as a home, office or school, with high speed and private ownership; a MAN (Metropolitan Area Network) covers a city or large campus, linking several LANs; and a WAN (Wide Area Network) covers a very large area such as a country or the whole world, the Internet being the largest WAN, usually using public communication links. A PAN (Personal Area Network) covers a very small range, such as Bluetooth devices. The benefits of networks are many: they allow the sharing of files and data, of hardware such as printers, and of an Internet connection; they make fast communication possible through email, messaging and video calls; they allow central storage, backup and security of data; and they let many users work together. Networks are therefore the backbone of modern computing and communication."),
], LONGB=[
("12.2", "medium", "Describe the OSI model and explain the purpose of its layers in brief.", "⟨OSI⟩ ماڈل بیان کیجیے اور مختصراً اس کی لیئرز کا مقصد سمجھائیے۔",
 "The OSI (Open Systems Interconnection) model is a reference framework that describes how data is communicated over a network in seven layers, each with a specific job, so that products from different makers can work together. From the top down the layers are: (1) the Application layer, which provides services to the user's programs (e.g. web browsing, email); (2) the Presentation layer, which translates, encrypts and compresses data into a common form; (3) the Session layer, which starts, manages and ends communication sessions; (4) the Transport layer, which breaks data into segments and ensures reliable, in-order delivery (e.g. TCP); (5) the Network layer, which handles logical addressing (IP addresses) and routing of packets between networks; (6) the Data Link layer, which organises bits into frames and handles error detection and physical addressing (MAC); and (7) the Physical layer, which transmits the raw bits as electrical, light or radio signals over the medium. As data is sent, it passes down the layers of the sender (each adding its own information) and up the layers of the receiver. The OSI model makes network communication organised, standard and easier to understand and troubleshoot."),
])

# ───────────── Unit 13: Artificial Intelligence and Machine Learning ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "The branch of computer science that makes machines perform tasks needing human intelligence is:", "کمپیوٹر سائنس کی وہ شاخ جو مشینوں سے انسانی ذہانت والے کام کرواتی ہے:",
 ["artificial intelligence", "networking", "web development", "data entry"], ["مصنوعی ذہانت (⟨AI⟩)", "نیٹ ورکنگ", "ویب ڈیولپمنٹ", "ڈیٹا انٹری"],
 "AI makes machines do tasks that need human-like intelligence."),
("13.2", "easy", "A field of AI in which computers learn from data without being explicitly programmed is:", "⟨AI⟩ کا وہ شعبہ جس میں کمپیوٹر واضح پروگرامنگ کے بغیر ڈیٹا سے سیکھتے ہیں:",
 ["machine learning", "word processing", "spreadsheet", "compiling"], ["مشین لرننگ", "ورڈ پروسیسنگ", "اسپریڈ شیٹ", "کمپائلنگ"],
 "Machine learning lets computers learn patterns from data."),
("13.3", "medium", "A computing system inspired by the human brain, made of connected nodes, is a:", "انسانی دماغ سے متاثر، جڑے نوڈز پر مشتمل کمپیوٹنگ نظام ہے:",
 ["neural network", "spreadsheet", "database", "web server"], ["نیورل نیٹ ورک", "اسپریڈ شیٹ", "ڈیٹابیس", "ویب سرور"],
 "A neural network mimics neurons of the brain."),
("13.4", "medium", "A virtual assistant such as Siri or Google Assistant is an application of:", "سری یا گوگل اسسٹنٹ جیسا ورچوئل اسسٹنٹ کس کا اطلاق ہے؟",
 ["artificial intelligence", "word processing", "networking only", "printing"], ["مصنوعی ذہانت", "ورڈ پروسیسنگ", "صرف نیٹ ورکنگ", "پرنٹنگ"],
 "Virtual assistants use AI (speech recognition, NLP)."),
], SHORT=[
("13.1", "easy", "What is artificial intelligence? Give two examples of its use.", "مصنوعی ذہانت (⟨AI⟩) کیا ہے؟ اس کے دو استعمال کی مثالیں دیجیے۔",
 "Artificial intelligence (AI) is the branch of computer science that develops machines and programs able to perform tasks that normally require human intelligence, such as understanding language, recognising images, making decisions and learning. Examples of its use include virtual assistants (Siri, Google Assistant), self-driving cars, face and voice recognition, medical diagnosis, and recommendation systems on websites."),
("13.2", "medium", "What is machine learning? How does it differ from traditional programming?", "مشین لرننگ کیا ہے؟ یہ روایتی پروگرامنگ سے کیسے مختلف ہے؟",
 "Machine learning is a field of AI in which a computer learns to perform a task by finding patterns in data, rather than being given step-by-step instructions. In traditional programming the programmer writes exact rules and the computer follows them; in machine learning the computer is given examples (data) and it builds its own model to make predictions or decisions, improving as it gets more data."),
("13.4", "medium", "Write two benefits and one concern about the use of AI.", "⟨AI⟩ کے استعمال کے دو فائدے اور ایک تشویش لکھیے۔",
 "Benefits of AI: it can do work faster and more accurately than humans, work without tiring, handle huge amounts of data, and help in medicine, education, transport and industry. A concern is that AI may replace human jobs, can be misused (deepfakes, surveillance), may be biased if trained on biased data, and raises questions of privacy and responsibility; so it must be used ethically."),
], LONGA=[
("13.2", "medium", "What is machine learning? Describe its main types and give applications.", "مشین لرننگ کیا ہے؟ اس کی بڑی اقسام بیان کیجیے اور استعمالات لکھیے۔",
 "Machine learning (ML) is a branch of artificial intelligence in which computers learn from data and improve their performance at a task without being explicitly programmed with fixed rules. The system is trained on examples, builds a model, and then uses that model to make predictions or decisions on new data. There are three main types: (1) Supervised learning, where the computer is trained on labelled data (inputs with known correct outputs), as in predicting house prices or recognising spam email; (2) Unsupervised learning, where the computer finds patterns or groups in unlabelled data on its own, as in grouping customers by behaviour (clustering); and (3) Reinforcement learning, where the computer learns by trial and error through rewards and penalties, as in game-playing programs and robotics. Applications of machine learning are wide: image and speech recognition, language translation, medical diagnosis, recommendation systems on shopping and video sites, fraud detection, and self-driving cars. Machine learning is powerful because it improves with more data, but it needs good, unbiased data to work fairly."),
], LONGB=[
("13.1", "medium", "Discuss the applications and the ethical concerns of artificial intelligence.", "مصنوعی ذہانت کے استعمالات اور اخلاقی خدشات پر بحث کیجیے۔",
 "Artificial intelligence is now used in almost every field. In medicine it helps diagnose diseases and analyse scans; in transport it powers self-driving cars and traffic control; in daily life it runs virtual assistants, face and voice recognition, and recommendation systems on shopping and video sites; in business and finance it detects fraud and analyses data; in education it provides personalised learning; and in industry it controls robots and automates tasks. These applications bring speed, accuracy, round-the-clock working and the ability to handle huge amounts of data. However, AI also raises serious ethical concerns. It may take over human jobs, causing unemployment. If it is trained on biased data, its decisions can be unfair or discriminatory. It can threaten privacy through mass surveillance and the collection of personal data, and it can be misused to create deepfakes and spread misinformation. There are also questions of responsibility when an AI system makes a harmful decision, and of safety as AI becomes more powerful. Therefore AI should be developed and used responsibly, with fairness, transparency, human oversight and proper laws, so that its benefits are gained while its harms are controlled."),
])

# ───────────── Unit 14: Software Engineering and Project Management ─────────────
U[14] = dict(MCQ=[
("14.1", "easy", "The step-by-step process of developing software is called the:", "سافٹ ویئر بنانے کے مرحلہ وار عمل کو کہتے ہیں:",
 ["software development life cycle", "operating system", "compiler", "algorithm"], ["سافٹ ویئر ڈیولپمنٹ لائف سائیکل (⟨SDLC⟩)", "آپریٹنگ سسٹم", "کمپائلر", "الگورتھم"],
 "The SDLC is the staged process of building software."),
("14.2", "easy", "The first stage of the software development life cycle is usually:", "سافٹ ویئر ڈیولپمنٹ لائف سائیکل کا پہلا مرحلہ عموماً ہوتا ہے:",
 ["requirements analysis", "coding", "testing", "maintenance"], ["ضروریات کا تجزیہ", "کوڈنگ", "ٹیسٹنگ", "دیکھ بھال"],
 "It begins with gathering and analysing requirements."),
("14.3", "medium", "Checking a program to find and fix errors before release is called:", "پروگرام کو جاری کرنے سے پہلے غلطیاں ڈھونڈ کر دور کرنا کہلاتا ہے:",
 ["testing", "designing", "planning", "marketing"], ["ٹیسٹنگ", "ڈیزائننگ", "منصوبہ بندی", "مارکیٹنگ"],
 "Testing finds and removes errors (bugs)."),
("14.4", "medium", "Dividing a project into tasks, assigning them and tracking progress is called:", "کسی پروجیکٹ کو کاموں میں بانٹنا، تفویض کرنا اور پیش رفت پر نظر رکھنا کہلاتا ہے:",
 ["project management", "compiling", "debugging", "encryption"], ["پروجیکٹ مینجمنٹ", "کمپائلنگ", "ڈی بگنگ", "اینکرپشن"],
 "Project management plans, organises and tracks the work."),
], SHORT=[
("14.1", "easy", "What is the software development life cycle (SDLC)?", "سافٹ ویئر ڈیولپمنٹ لائف سائیکل (⟨SDLC⟩) کیا ہے؟",
 "The software development life cycle (SDLC) is the organised, step-by-step process followed to develop software, from the first idea to its final use and upkeep. Its typical stages are requirement analysis, design, coding (implementation), testing, deployment and maintenance. Following the SDLC helps produce reliable software on time and within budget."),
("14.3", "medium", "Why is testing important in software development?", "سافٹ ویئر ڈیولپمنٹ میں ٹیسٹنگ کیوں اہم ہے؟",
 "Testing is important because it finds and removes errors (bugs) before the software is given to users, checks that the software meets its requirements and works correctly in all cases, and ensures it is reliable, safe and of good quality. Finding faults early through testing saves time and money and prevents failures and loss of trust later."),
("14.4", "medium", "Write any two tasks of a project manager.", "پروجیکٹ مینیجر کے کوئی دو کام لکھیے۔",
 "A project manager plans the project by setting goals, schedules and budgets; divides the work into tasks and assigns them to team members; tracks progress and keeps the project on time and within budget; manages risks and resources; and communicates with the team and the client. In short, they organise, lead and monitor the project to a successful finish."),
], LONGA=[
("14.1", "medium", "Describe the main stages of the software development life cycle (SDLC).", "سافٹ ویئر ڈیولپمنٹ لائف سائیکل (⟨SDLC⟩) کے بنیادی مراحل بیان کیجیے۔",
 "The software development life cycle (SDLC) is the structured process used to build quality software step by step. Its main stages are: (1) Requirement analysis — the developers meet the client and users to find out exactly what the software must do, and record these requirements. (2) Design — the overall plan of the software is made, including its structure, the user interface, the data and the algorithms. (3) Implementation (coding) — the programmers write the actual program code in a suitable language according to the design. (4) Testing — the software is checked with different data and situations to find and remove errors and to make sure it meets the requirements. (5) Deployment — the finished, tested software is installed and given to the users. (6) Maintenance — after release, the software is kept working by fixing any new faults, making improvements and updating it as needs change. Following these stages in order (or in repeating cycles, as in modern agile methods) helps deliver reliable software on time and makes it easier to manage and maintain."),
], LONGB=[
("14.4", "medium", "What is project management in software development? Describe its main activities and importance.", "سافٹ ویئر ڈیولپمنٹ میں پروجیکٹ مینجمنٹ کیا ہے؟ اس کی بنیادی سرگرمیاں اور اہمیت بیان کیجیے۔",
 "Project management in software development is the planning, organising and controlling of all the work needed to complete a software project successfully, on time and within budget. Its main activities are: planning — setting clear goals, deciding the schedule (often with charts), estimating the cost and resources needed; organising — dividing the work into tasks and assigning them to team members according to their skills; leading — guiding and motivating the team and keeping good communication with the team and the client; monitoring and control — tracking progress against the plan, checking quality, and taking action if the project falls behind; and risk management — foreseeing problems and preparing for them. Its importance is great: good project management ensures that the software is completed on time and within budget, that resources and people are used efficiently, that quality is maintained, that risks are reduced, and that the client's needs are met. Without proper project management, software projects often become late, over budget, or fail, so it is a key part of professional software development."),
])
