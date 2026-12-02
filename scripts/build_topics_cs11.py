"""Topics of the Class 11 Computer Science & Entrepreneurship book (PECTAA 2025, English medium), with ALP 2026-27
(Notification 1239) removals marked. Page = printed page number (PDF page - 3)."""
import json
X = "removed"
T = {
 1: [("1.1","Software development",1),("1.2","Software Development Life Cycle (requirements to maintenance)",2),("1.3","Software development methodologies (Waterfall, Agile)",5),
     ("1.4","Project planning and management",8),("1.5","Graphical representation of software systems (UML)",9,X),("1.6","Design patterns",13),
     ("1.7","Software debugging and testing",15),("1.8","Software development tools",16)],
 2: [("2.1","Introduction to Python programming",20),("2.2","Basic syntax: variables, data types, input/output",21),("2.3","Operators and expressions",23),
     ("2.4","Control structures (decisions and loops)",26),("2.5","Functions, modules and libraries",28),("2.6","Built-in data structures (lists, tuples, slicing)",31),
     ("2.7","Modular programming",34),("2.8","Object-oriented programming",35,X),("2.9","Advanced concepts (exceptions, files)",36,X),("2.10","Testing and debugging in Python",38,X)],
 3: [("3.1","Understanding computational problems",41),("3.2","Algorithms for problem solving (generate-and-test)",43),("3.3","Problem solvability and complexity",44),
     ("3.3R","Complexity classes (P, NP, NP-hard, NP-complete)",45,X),("3.4","Algorithm analysis (time and space complexity)",47),("3.5","Algorithm design techniques",48),
     ("3.6","Common algorithms (sorting, searching, BFS, DFS)",50)],
 4: [("4.1.1","Lists",56),("4.1.2","Stacks",58),("4.1.3","Queues",59),("4.1.4","Trees",60),("4.1.5","Graphs",62)],
 5: [("5.1","Basic statistical concepts (central tendency, dispersion, probability)",67),("5.2","Data collection and preparation",71),
     ("5.3","Building statistical models",74,X),("5.4","Data visualization (boxplots removed)",79),("5.5","Tools for data visualization",82)],
 6: [("6.1","Emerging technologies",87),("6.2","Cloud computing (concepts, services, deployment models)",88),("6.3","Applications and implications of cloud computing",90),
     ("6.4","Blockchain technology",92,X),("6.5","Applications of blockchain",95,X),("6.6","Future trends (edge computing, serverless)",97)],
 7: [("7.1","Terms of use",101),("7.2","Privacy and security threats",104),("7.3","The digital divide",106,X),("7.4","Computing's impact on individuals and society",108),
     ("7.5","Digital citizenship and ethical considerations",110)],
 8: [("8.1","Online research and digital literacy",115),("8.2","Utilizing digital resources",117),("8.3","Research ethics",118),("8.4","Intellectual property",119)],
 9: [("9.1","Design thinking and business solutions",126),("9.2","Creating a business plan",127),("9.3","Collecting market insights and pitching",129),
     ("9.4","Marketing and sales strategies",132),("9.5","Financial concepts for business",133,X),("9.6","Communication and storytelling",135),
     ("9.7","Collaboration and iteration",136),("9.8","Innovation and creativity",137)],
}
out = {"book": "Computer Science & Entrepreneurship 11 (PECTAA 2025, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1239); some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("RK"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-11-computer.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
