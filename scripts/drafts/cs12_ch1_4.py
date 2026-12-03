# Class 12 Computer Science & Entrepreneurship (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, units 1-4.
# Written in our own words following the textbook. Page = printed page number (PDF page - 4).
# ALP 2026-27 (Notification 1258) removals avoided: home network setup, Wi-Fi security and router configuration, network
# diagnostic tools and commands (1.9-1.12), 1.13 load balancing, usability and security trade-offs; 2.10 applying predicate logic
# to real-world problems, 2.11 logic-based reasoning and inference; polymorphism; GUI development with Tkinter (4.1);
# unit 5 (code testing and debugging) wholly. Deleted exercise questions are not used. The board asks one 8-mark question
# per unit; we keep it as parts (a) and (b) of 4 marks each from the same unit.

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans, kind="descriptive")

MCQ = [
 # ---- Unit 1: Computer Networks
 M(1, "1.7", 10, "easy", "Which protocol is mainly used to view web pages?", ["FTP", "DNS", "TCP", "HTTP"], 3, "HyperText Transfer Protocol."),
 M(1, "1.2", 5, "easy", "Which device converts digital signals for internet transmission over telephone/cable lines?", ["switch", "hub", "modem", "NIC"], 2, "Modulator–demodulator."),
 M(1, "1.1", 2, "easy", "A network covering a building or campus is a:", ["WAN", "LAN", "MAN", "PAN"], 1, "Local area network."),
 M(1, "1.1", 3, "easy", "The largest WAN in the world is the:", ["intranet", "Internet", "LAN", "Ethernet"], 1, "Public WAN."),
 M(1, "1.2", 6, "medium", "In which topology does failure of the central device stop the whole network?", ["bus", "ring", "star", "mesh"], 2, "All nodes connect to the hub/switch."),
 M(1, "1.2", 6, "medium", "In a bus topology, terminators are used at the ends of the cable to:", ["boost the signal", "absorb signals and stop reflection", "connect to the internet", "encrypt data"], 1, "Prevent signal bounce."),
 M(1, "1.6", 8, "easy", "The OSI model has how many layers?", ["4", "5", "7", "9"], 2, "Physical to application."),
 M(1, "1.6", 9, "medium", "Routing of packets between networks is done at the OSI:", ["data link layer", "network layer", "transport layer", "session layer"], 1, "Uses IP addresses."),
 M(1, "1.7", 10, "medium", "DNS is used to:", ["transfer files", "convert domain names into IP addresses", "send email", "encrypt web pages"], 1, "Phonebook of the internet."),
 M(1, "1.7", 11, "medium", "Network Address Translation (NAT) allows:", ["many private devices to share one public IP address", "faster cables", "file transfer", "name resolution"], 0, "Used in home routers."),
 M(1, "1.14", 15, "easy", "A system that filters incoming and outgoing network traffic by rules is a:", ["router", "firewall", "modem", "repeater"], 1, "Network security device."),
 M(1, "1.15", 16, "medium", "Keeping copies of data to restore it after loss is called:", ["encryption", "backup", "compression", "routing"], 1, "Data backup and recovery."),

 # ---- Unit 2: Computational Thinking and Algorithms (logic)
 M(2, "2.4", 23, "easy", "Which of the following is a compound proposition?", ["P", "Q", "P AND Q", "True"], 2, "Built with a connective."),
 M(2, "2.4", 23, "easy", "A proposition is a statement that is:", ["a question", "either true or false", "always true", "a command"], 1, "Has a truth value."),
 M(2, "2.5", 25, "easy", "The purpose of a truth table is to:", ["write programs", "store data", "evaluate logical expressions", "design algorithms"], 2, "All combinations of truth values."),
 M(2, "2.5", 24, "medium", "P ∧ Q is true only when:", ["P is true", "Q is true", "both P and Q are true", "either is true"], 2, "Conjunction."),
 M(2, "2.5", 24, "medium", "P → Q is false only when:", ["P true, Q true", "P true, Q false", "P false, Q true", "P false, Q false"], 1, "Implication."),
 M(2, "2.5", 25, "medium", "A truth table for 3 variables has how many rows?", ["3", "6", "8", "9"], 2, "2³."),
 M(2, "2.6", 26, "medium", "A proposition that is true for at least one combination of truth values is called:", ["unsatisfiable", "invalid", "satisfiable", "equivalent"], 2, "At least one model."),
 M(2, "2.6", 26, "medium", "A compound proposition that is always true is a:", ["contradiction", "tautology", "contingency", "predicate"], 1, "E.g. P ∨ ¬P."),
 M(2, "2.8", 27, "medium", "The symbol ∀ is called the:", ["existential quantifier", "universal quantifier", "negation", "biconditional"], 1, "'For all'."),
 M(2, "2.8", 28, "medium", "∃x Student(x) means:", ["all x are students", "there exists at least one x who is a student", "no x is a student", "x is not a student"], 1, "Existential quantifier."),
 M(2, "2.1", 21, "easy", "Breaking a complex problem into smaller parts is called:", ["abstraction", "decomposition", "pattern recognition", "debugging"], 1, "Part of computational thinking."),

 # ---- Unit 3: Object-Oriented Programming using Python
 M(3, "3.2", 33, "easy", "Which concept hides data inside a class?", ["inheritance", "polymorphism", "encapsulation", "abstraction"], 2, "Data hiding."),
 M(3, "3.2", 34, "easy", "Which keyword is used to define a class in Python?", ["def", "class", "function", "object"], 1, "class Name:"),
 M(3, "3.2", 34, "easy", "An object is a(n):", ["blueprint of a class", "instance of a class", "function", "module"], 1, "Created from a class."),
 M(3, "3.2", 34, "medium", "The constructor method in a Python class is:", ["__start__", "__init__", "__new__ only", "constructor()"], 1, "Runs when an object is created."),
 M(3, "3.2", 34, "medium", "In a method definition, the first parameter self refers to:", ["the class name", "the current object", "the parent class", "a global variable"], 1, "Instance itself."),
 M(3, "3.2", 35, "medium", "In Python, an attribute name starting with two underscores (e.g. __balance) is meant to be:", ["public", "private", "global", "static"], 1, "Name mangling for data hiding."),
 M(3, "3.2", 37, "medium", "The mechanism by which a class acquires properties of another class is:", ["encapsulation", "inheritance", "abstraction", "overloading"], 1, "Parent and child classes."),
 M(3, "3.2", 37, "medium", "class Dog(Animal): means that:", ["Animal inherits Dog", "Dog inherits Animal", "both are unrelated", "Dog is an object of Animal"], 1, "Parent in parentheses."),
 M(3, "3.2", 38, "medium", "Grandfather → Father → Son is an example of:", ["single inheritance", "multiple inheritance", "multilevel inheritance", "hierarchical inheritance"], 2, "Chain of inheritance."),
 M(3, "3.2", 38, "medium", "The function used to call a parent class method from a child class is:", ["parent()", "super()", "base()", "self()"], 1, "super().__init__()."),
 M(3, "3.1", 33, "easy", "OOP organizes a program around:", ["loops", "objects", "files", "functions only"], 1, "Data and behaviour together."),

 # ---- Unit 4: Databases (Tkinter part removed)
 M(4, "4.2", 53, "easy", "CRUD operations in a database stand for:", ["Create, Read, Update, Delete", "Create, Run, Update, Delete", "Create, Read, Update, Download", "Create, Read, Manage, Delete"], 0, "Basic data operations."),
 M(4, "4.2", 53, "easy", "A unique identifier for each record in a table is the:", ["primary key", "foreign key", "secondary key", "alternate key"], 0, "No duplicates or nulls."),
 M(4, "4.2", 53, "easy", "Data organized in rows and columns is called:", ["unstructured data", "structured data", "raw data", "random data"], 1, "Tables."),
 M(4, "4.2", 53, "medium", "A field in one table that refers to the primary key of another table is a:", ["primary key", "foreign key", "candidate key", "index"], 1, "Creates a relationship."),
 M(4, "4.2", 53, "easy", "In a relational database, a row of a table is called a:", ["field", "record", "attribute", "column"], 1, "Tuple."),
 M(4, "4.2", 53, "medium", "A real-world object such as Student or Book about which data is stored is an:", ["attribute", "entity", "record", "key"], 1, "Entity."),
 M(4, "4.2", 54, "medium", "Which Python module is used to work with SQLite databases?", ["sql", "sqlite3", "database", "pysql"], 1, "Built-in module."),
 M(4, "4.2", 55, "medium", "Which SQL command is used for the Read operation?", ["INSERT", "SELECT", "UPDATE", "DELETE"], 1, "Retrieves records."),
 M(4, "4.2", 55, "medium", "After INSERT/UPDATE in sqlite3, changes are saved using:", ["conn.save()", "conn.commit()", "cursor.close()", "conn.write()"], 1, "Commit the transaction."),
 M(4, "4.2", 54, "medium", "SQL stands for:", ["Structured Query Language", "Simple Query Language", "Sequential Query Logic", "System Query Language"], 0, "Database language."),
]

SHORT = [
 # ---- Unit 1
 S(1, "1.2", 3, "easy", "What is network architecture?", "The design of a network: its layout (topology), devices, communication rules (protocols) and how data flows, e.g. client–server or peer-to-peer."),
 S(1, "1.1", 2, "easy", "Differentiate between LAN and WAN.", "LAN connects devices in a small area (home, school) at high speed and is privately owned; WAN covers large geographic areas (cities, countries) such as the Internet."),
 S(1, "1.2", 4, "medium", "Differentiate between client–server and peer-to-peer networks.", "Client–server: central server provides services/resources to clients (central control, better security). Peer-to-peer: every computer acts as both client and server and shares resources directly."),
 S(1, "1.2", 6, "medium", "A star network stops working completely when one device fails. Which device failed and why?", "The central hub/switch failed; in a star topology all nodes communicate only through the central device."),
 S(1, "1.2", 5, "easy", "Differentiate between a switch and a router.", "A switch connects devices within a LAN and forwards frames using MAC addresses; a router connects different networks and forwards packets using IP addresses."),
 S(1, "1.7", 10, "medium", "How does DNS function like a phonebook for the internet?", "Just as a phonebook converts a name into a number, DNS translates human-readable domain names (www.example.com) into numeric IP addresses that computers use."),
 S(1, "1.7", 10, "easy", "What is the difference between HTTP and HTTPS?", "HTTP transfers web pages in plain text; HTTPS encrypts the data using SSL/TLS, making communication secure."),
 S(1, "1.7", 11, "medium", "What is subnetting? Give one benefit.", "Dividing a large network into smaller sub-networks; it reduces traffic, improves performance and security."),
 S(1, "1.6", 9, "medium", "Name the layers of the TCP/IP model.", "Application, transport, internet and network access (link) layers."),
 S(1, "1.14", 15, "medium", "What is encryption? Why is it used?", "Converting data into an unreadable code using a key so that only authorized users can read it; protects data during transmission and storage."),
 S(1, "1.15", 16, "medium", "Why is data backup important? Name two backup methods.", "It allows recovery after hardware failure, malware or accidental deletion; full, incremental and differential backups (on external drives or the cloud)."),

 # ---- Unit 2
 S(2, "2.1", 21, "easy", "What is meant by computational thinking?", "A problem-solving approach using decomposition, pattern recognition, abstraction and algorithm design so that a computer can carry out the solution."),
 S(2, "2.4", 23, "easy", "What do you mean by a proposition? Give an example.", "A declarative statement that is either true or false, e.g. 'Lahore is in Punjab' (true)."),
 S(2, "2.4", 24, "easy", "What are truth values?", "The values true (T/1) or false (F/0) that a proposition can take."),
 S(2, "2.4", 24, "medium", "Name the basic logical connectives with their symbols.", "Negation (¬), conjunction AND (∧), disjunction OR (∨), implication (→) and biconditional (↔)."),
 S(2, "2.5", 25, "medium", "Construct the truth table of P → Q.", "P=T,Q=T: T; P=T,Q=F: F; P=F,Q=T: T; P=F,Q=F: T."),
 S(2, "2.6", 26, "medium", "Differentiate between satisfiable and unsatisfiable propositions.", "Satisfiable: true for at least one assignment of truth values. Unsatisfiable (contradiction): false for every assignment, e.g. P ∧ ¬P."),
 S(2, "2.6", 26, "medium", "When are two propositions logically equivalent? Give an example.", "When they have identical truth values in every row of the truth table, e.g. ¬(P ∧ Q) ≡ ¬P ∨ ¬Q (De Morgan)."),
 S(2, "2.8", 27, "medium", "Why is propositional logic insufficient for a statement like 'All students love coding'?", "Propositional logic treats the whole sentence as one unit and cannot express 'all' or refer to individuals; predicate logic with variables and quantifiers is needed: ∀x (Student(x) → LovesCoding(x))."),
 S(2, "2.8", 27, "medium", "Differentiate between propositional and predicate logic.", "Propositional logic works with whole statements that are true or false; predicate logic uses predicates, variables and quantifiers to express properties of objects and relations, e.g. Tall(Ali)."),
 S(2, "2.8", 28, "medium", "What are quantifiers? Name their types.", "Symbols that state how many objects satisfy a predicate: universal quantifier ∀ ('for all') and existential quantifier ∃ ('there exists')."),

 # ---- Unit 3
 S(3, "3.1", 33, "easy", "What is object-oriented programming?", "A programming paradigm that organizes software as objects combining data (attributes) and behaviour (methods), created from classes."),
 S(3, "3.2", 34, "easy", "What is the difference between a class and an object?", "A class is a blueprint/template defining attributes and methods; an object is an actual instance created from the class with its own data."),
 S(3, "3.2", 35, "medium", "What is encapsulation in OOP? Why is it important?", "Bundling data and the methods that operate on it into a class and restricting direct access (private attributes); it protects data from misuse and hides internal details."),
 S(3, "3.2", 35, "medium", "How does encapsulation help in keeping data secure and private?", "Attributes are made private (__balance) and accessed only through public methods (getters/setters) that can validate changes, so outside code cannot alter data directly."),
 S(3, "3.2", 34, "medium", "For a class Player in a video game, write a single line of code (inside __init__) to add a health attribute set to 100.", "self.health = 100"),
 S(3, "3.2", 34, "medium", "What is the role of the __init__ method?", "It is the constructor; it runs automatically when an object is created and initializes the object's attributes."),
 S(3, "3.2", 37, "medium", "What is inheritance? Give its advantage.", "A child class acquires attributes and methods of a parent class; it promotes code reuse and extends existing classes."),
 S(3, "3.2", 38, "medium", "Name the types of inheritance.", "Single, multiple, multilevel, hierarchical and hybrid inheritance."),
 S(3, "3.2", 38, "medium", "What is the use of super() in Python?", "It calls a method (often __init__) of the parent class from the child class, so parent initialization can be reused."),
 S(3, "3.2", 34, "medium", "Write a Python class Circle with an attribute radius and a method area().", "class Circle:\n    def __init__(self, r):\n        self.radius = r\n    def area(self):\n        return 3.14 * self.radius ** 2"),

 # ---- Unit 4 (databases)
 S(4, "4.2", 53, "easy", "What is a database?", "An organized collection of related data stored electronically so it can be easily accessed, managed and updated."),
 S(4, "4.2", 53, "easy", "Differentiate between entity and attribute.", "An entity is a real-world object about which data is stored (Student); an attribute is a property of the entity (name, roll number)."),
 S(4, "4.2", 53, "medium", "What do you mean by a relationship in a database?", "An association between entities/tables, e.g. a Student enrolls in a Course, implemented by linking a foreign key to a primary key."),
 S(4, "4.2", 53, "medium", "Differentiate between primary key and foreign key.", "Primary key uniquely identifies each record in its table and cannot be null; a foreign key is a field in another table that refers to that primary key, linking the tables."),
 S(4, "4.2", 53, "easy", "What is a relational database?", "A database that stores data in tables (rows and columns) related to each other through keys."),
 S(4, "4.2", 55, "easy", "What are CRUD operations in database management?", "Create (INSERT), Read (SELECT), Update (UPDATE) and Delete (DELETE) — the four basic operations on stored data."),
 S(4, "4.2", 54, "medium", "How do you connect Python to an SQLite database?", "import sqlite3; conn = sqlite3.connect('school.db'); cur = conn.cursor(); then execute SQL with cur.execute(...), save with conn.commit() and close with conn.close()."),
 S(4, "4.2", 55, "medium", "Write a Python statement to insert a record into a table students(name, age) using sqlite3.", "cur.execute(\"INSERT INTO students (name, age) VALUES (?, ?)\", (\"Ali\", 17)); conn.commit()"),
 S(4, "4.2", 55, "medium", "Write SQL to update the age of student 'Ali' to 18 and to delete students older than 20.", "UPDATE students SET age = 18 WHERE name = 'Ali'; DELETE FROM students WHERE age > 20;"),
 S(4, "4.2", 54, "medium", "What is a cursor in Python database programming?", "An object created from the connection that executes SQL commands and fetches results (fetchone, fetchall)."),
]

LONG_A = [
 # ---- Unit 1 (Q5)
 L(1, "1.6", 8, "medium", "What is the OSI model? Explain its layers and their functions.", "Open Systems Interconnection reference model with 7 layers. Physical: transmits raw bits over media. Data link: framing, MAC addressing, error detection (switches). Network: logical (IP) addressing and routing (routers). Transport: end-to-end delivery, segmentation, flow and error control (TCP/UDP). Session: sets up, manages and ends sessions. Presentation: translation, encryption, compression. Application: network services to users (HTTP, FTP, SMTP, DNS)."),
 L(1, "1.2", 6, "medium", "Explain network topologies with their advantages and disadvantages.", "Bus: single backbone with terminators — cheap, easy, but a cable fault stops all and collisions. Star: all nodes to a central switch — easy to manage and isolate faults, but central device failure stops network. Ring: each node connected to two others in a loop — orderly, but one break affects all. Mesh: many/all interconnections — reliable, redundant, but costly. Tree/hybrid combine these."),
 L(1, "1.7", 10, "medium", "Describe common network protocols and services: HTTP/HTTPS, FTP, SMTP/POP3, DNS and DHCP.", "HTTP transfers web pages (HTTPS encrypted with SSL/TLS). FTP transfers files between computers. SMTP sends email; POP3/IMAP retrieve it. DNS translates domain names to IP addresses. DHCP automatically assigns IP addresses and settings to devices. TCP provides reliable delivery, UDP fast connectionless delivery."),
]
LONG_B = [
 L(1, "1.2", 4, "medium", "Explain the basic network devices: hub, switch, router, modem, access point and NIC.", "NIC connects a computer to the network (MAC address). Hub broadcasts data to all ports. Switch forwards data only to the destination port using MAC addresses. Router joins different networks and chooses paths using IP addresses. Modem converts digital and analogue signals for internet connection. Wireless access point lets Wi-Fi devices join a wired network."),
 L(1, "1.14", 15, "medium", "Discuss network security threats and the measures used to protect a network, including data backup.", "Threats: malware, phishing, unauthorized access, eavesdropping, denial of service. Measures: firewalls, strong passwords and authentication, encryption, antivirus software, regular updates, access control. Backup and recovery: regular full/incremental backups to external drives or cloud, tested recovery plan to restore data after failure or attack."),
 L(1, "1.7", 11, "medium", "Explain IP addressing, subnetting and NAT.", "An IP address uniquely identifies a device on a network (IPv4 32-bit e.g. 192.168.1.10; IPv6 128-bit). Subnetting divides a network into smaller sub-networks using a subnet mask, reducing traffic and improving security. NAT in a router translates many private addresses into one public address, saving IPv4 addresses and hiding internal devices."),
]

LONG_A += [
 # ---- Unit 2 (no long slot; for chapter tests)
 L(2, "2.5", 24, "medium", "Explain the logical connectives with truth tables and construct the truth table of (P ∧ Q) → ¬R.", "¬P negation, P ∧ Q true when both true, P ∨ Q true when at least one true, P → Q false only for T→F, P ↔ Q true when both same. For (P ∧ Q) → ¬R: false only when P = T, Q = T, R = T; true in the other 7 rows."),
 L(2, "2.8", 27, "medium", "Explain predicate logic, predicates, variables and quantifiers with examples.", "Predicate logic extends propositional logic to talk about objects. A predicate expresses a property or relation, e.g. Student(x), Loves(x, y). Variables stand for objects. Universal quantifier ∀x P(x): P is true for every x ('All students study'). Existential ∃x P(x): at least one x ('Some students play cricket'). E.g. ∀x (Student(x) → Studies(x))."),
]
LONG_B += [
 L(2, "2.6", 26, "medium", "Explain tautology, contradiction, contingency, satisfiability and logical equivalence using truth tables.", "Tautology: always true (P ∨ ¬P). Contradiction/unsatisfiable: always false (P ∧ ¬P). Contingency: sometimes true, sometimes false (P → Q). Satisfiable: true in at least one row. Two formulas are equivalent if their truth-table columns are identical, e.g. P → Q ≡ ¬P ∨ Q, and De Morgan's laws."),
 L(2, "2.1", 21, "medium", "What is computational thinking? Explain its four components with an everyday example.", "A problem-solving method: decomposition (break problem into parts), pattern recognition (find similarities), abstraction (ignore unnecessary details), algorithm design (step-by-step solution). E.g. planning a school trip: divide tasks, reuse previous plans, focus on key needs, make an ordered schedule."),
]

LONG_A += [
 # ---- Unit 3 (Q6)
 L(3, "3.2", 38, "medium", "Write a Python program to demonstrate multilevel inheritance using Grandfather, Father and Son classes.", "class Grandfather:\n    def __init__(self, gname): self.gname = gname\n    def show_g(self): print('Grandfather:', self.gname)\nclass Father(Grandfather):\n    def __init__(self, gname, fname):\n        super().__init__(gname); self.fname = fname\n    def show_f(self): print('Father:', self.fname)\nclass Son(Father):\n    def __init__(self, gname, fname, sname):\n        super().__init__(gname, fname); self.sname = sname\n    def show_s(self): print('Son:', self.sname)\ns = Son('Akram', 'Aslam', 'Ali'); s.show_g(); s.show_f(); s.show_s()\nSon inherits from Father, which inherits from Grandfather."),
 L(3, "3.2", 35, "medium", "Explain encapsulation with a Python program of a BankAccount class having a private balance.", "class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner; self.__balance = balance\n    def deposit(self, amt):\n        if amt > 0: self.__balance += amt\n    def withdraw(self, amt):\n        if 0 < amt <= self.__balance: self.__balance -= amt\n    def get_balance(self): return self.__balance\nThe balance is private (__balance) and can be changed only through methods that validate input, protecting data."),
 L(3, "3.2", 33, "medium", "Explain the core concepts of OOP: class, object, attributes, methods, encapsulation and inheritance.", "Class: blueprint (class Car:). Object: instance (c = Car()). Attributes: data (self.color). Methods: functions inside the class (def drive(self)). Encapsulation: bundling and hiding data with controlled access. Inheritance: child class reuses parent features (class ElectricCar(Car)). These make code modular, reusable and easy to maintain."),
]
LONG_B += [
 L(3, "3.2", 37, "medium", "What is inheritance? Explain single and hierarchical inheritance with Python examples.", "Inheritance lets a class acquire attributes and methods of another. Single: class Animal: def speak(self): print('sound'); class Dog(Animal): pass — Dog().speak(). Hierarchical: several children of one parent: class Cat(Animal) and class Dog(Animal) both reuse speak(). Benefits: reuse, extension, less duplication."),
 L(3, "3.2", 34, "medium", "Write a Python class Student with attributes name and marks, a constructor, and methods to display data and return the grade (A if marks ≥ 80, B if ≥ 60, else C). Create two objects.", "class Student:\n    def __init__(self, name, marks):\n        self.name = name; self.marks = marks\n    def display(self): print(self.name, self.marks)\n    def grade(self):\n        if self.marks >= 80: return 'A'\n        elif self.marks >= 60: return 'B'\n        return 'C'\ns1 = Student('Sara', 85); s2 = Student('Usman', 62)\ns1.display(); print(s1.grade(), s2.grade())  # A B"),
 L(3, "3.1", 33, "medium", "Compare procedural programming and object-oriented programming.", "Procedural: program is a sequence of functions acting on shared data; data less protected; harder to maintain for large programs. OOP: program built from objects combining data and methods; encapsulation protects data; inheritance gives reuse; models real-world entities; easier to scale and maintain."),
]

LONG_A += [
 # ---- Unit 4 (no long slot; for chapter tests)
 L(4, "4.2", 55, "medium", "Explain CRUD operations with SQL commands and Python sqlite3 code.", "Create: cur.execute(\"INSERT INTO students VALUES (?, ?)\", ('Ali', 17)). Read: cur.execute('SELECT * FROM students'); rows = cur.fetchall(). Update: cur.execute(\"UPDATE students SET age = 18 WHERE name = 'Ali'\"). Delete: cur.execute(\"DELETE FROM students WHERE name = 'Ali'\"). conn.commit() saves changes; conn.close() ends the connection."),
 L(4, "4.2", 53, "medium", "Explain the structure of a relational database: tables, records, fields, primary key, foreign key and relationships.", "Data is stored in tables; each row is a record and each column a field (attribute). A primary key (StudentID) uniquely identifies each record. A foreign key (StudentID in Enrolment table) refers to the primary key of another table, creating a relationship (one-to-one, one-to-many, many-to-many). This avoids duplication and keeps data consistent."),
]
LONG_B += [
 L(4, "4.2", 54, "medium", "Write a Python program that creates an SQLite database school.db with a table students(id, name, age), inserts two records and displays all records.", "import sqlite3\nconn = sqlite3.connect('school.db')\ncur = conn.cursor()\ncur.execute('CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)')\ncur.execute(\"INSERT INTO students (name, age) VALUES ('Ali', 17)\")\ncur.execute(\"INSERT INTO students (name, age) VALUES ('Sara', 16)\")\nconn.commit()\nfor row in cur.execute('SELECT * FROM students'): print(row)\nconn.close()"),
 L(4, "4.2", 53, "medium", "What is a database? Explain entities, attributes and relationships with an example of a school database.", "A database is an organized collection of related data. Entities: Student, Teacher, Course. Attributes: Student(RollNo, Name, Class), Course(CourseID, Title). Relationships: a Student enrolls in many Courses; a Teacher teaches a Course (one-to-many), implemented with keys."),
]
