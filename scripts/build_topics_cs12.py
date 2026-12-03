"""Topics of the Class 12 Computer Science & Entrepreneurship book (PECTAA 2026, English medium), with ALP 2026-27
(Notification 1258) removals marked. Page = printed page number (PDF page - 4). The book is a scan; sub-headings were read by OCR."""
import json
X = "removed"
T = {
 1: [("1.1","Introduction to computer networks (LAN, WAN, Internet)",2),("1.2","Network architecture, devices and topologies",3),("1.6","Network models and layers (OSI, TCP/IP)",8),
     ("1.7","Network protocols and services; IP addressing, subnetting, NAT",10),("1.9","Home network setup, Wi-Fi security, router configuration, diagnostic tools",12,X),
     ("1.13","Network load balancing",15,X),("1.14","Network security",15),("1.14U","Usability and security trade-offs",16,X),("1.15","Data backup and recovery",16)],
 2: [("2.1","Computational thinking",21),("2.3","Logic as a knowledge representation framework",22),("2.4","Propositional logic and connectives",23),("2.5","Truth tables",24),
     ("2.6","Satisfiability, tautology and equivalence",26),("2.8","Predicate logic and quantifiers",27),("2.10","Applying predicate logic to real-world problems",28,X),
     ("2.11","Logic-based reasoning and inference",29,X)],
 3: [("3.1","Object-oriented programming using Python",33),("3.2","Core concepts: classes, objects, encapsulation, inheritance",33),("3.2P","Polymorphism",39,X)],
 4: [("4.1","GUI development with Tkinter",45,X),("4.2","Databases with Python: entities, keys, SQLite, CRUD",53)],
 5: [("5.1","Code testing and debugging (whole unit)",60,X)],
 6: [("6.1","Introduction to data science",72),("6.2","Understanding data",73),("6.3","Overview of machine learning",74),("6.4","Types of machine learning",75),
     ("6.5","Applications of machine learning",76),("6.6","Building a machine learning model",77),("6.7","Model evaluation and performance metrics",81),
     ("6.8","Validation and model improvement",82,X),("6.9","Predictive modeling and causality",83,X),("6.10","Machine learning tools and platforms",84,X)],
 7: [("7.1","Introduction to hypothesis testing",89),("7.3","Concepts in hypothesis testing",91),("7.4","Performing hypothesis tests",93),
     ("7.5","Data visualization for hypothesis testing",96,X),("7.6","Ethical issues in data science",97),("7.7","Communicating results and conclusions",98)],
 8: [("8.1","Understanding emerging technologies (AI, IoT, cloud, blockchain)",103),("8.2","Cultural and ethical implications of AI systems",108,X),
     ("8.3","Designing applications for Pakistan using emerging technologies",111),("8.4","Policies, regulations and responsible innovation",113)],
 9: [("9.1","Safe and responsible digital practices",119),("9.2","Cybersecurity awareness and threat management",121),("9.3","Digital collaboration and equity in computing",124,X),
     ("9.4","Entrepreneurship in the digital age",128),("9.5","Ethical, legal and environmental impacts of computing",131,X)],
}
out = {"book": "Computer Science and Entrepreneurship 12 (PECTAA 2026, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1258); unit 5 is wholly excluded; listed exercise questions are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("UP"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-12-computer.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics")
