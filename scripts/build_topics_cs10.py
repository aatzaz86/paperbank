"""Topics of the Class 10 Computer Science & Entrepreneurship book (PECTAA 2026-27 edition), with ALP 2026-27 removals marked.
Page = printed page number (= PDF page)."""
import json
X = "removed"
T = {
 1: [("1.1","Introduction to operating system (central controller, user accounts)",2),("1.2","Architecture: kernel, shell, layers, libraries and drivers",3),
     ("1.3","Process management: life cycle, multitasking and concurrency",6),("1.3.3","Process scheduling (FCFS)",7,X),
     ("1.4","Memory: RAM and virtual memory",9),("1.5","Processes vs threads, multithreading",10),("1.6","System calls",12),
     ("1.7","File system structure and management",13),("1.8","Types of operating systems",14)],
 2: [("2.1","Introduction to post-troubleshooting",20,X),("2.2","Using built-in diagnostic tools",21,X),("2.3","System recovery options",25,X),
     ("2.4","BIOS/UEFI and boot process awareness",29,X),("2.5","Data recovery techniques",31,X),
     ("2.6","Best practices for preventive maintenance",33,X),("2.7","System documentation and logs",35,X)],
 3: [("3.1","Introduction to Python and setting up the environment",38),("3.2","Basic syntax: comments, variables, data types, input/output",41),
     ("3.3","Operators, expressions and precedence",44)],
 4: [("4.1","Decision making (if, if-else, nested)",52),("4.2","Loops (while, for, range, nested loops)",54),("4.3","Libraries in Python",58),
     ("4.4","Lists in Python",59),("4.5","Testing and debugging",61)],
 5: [("5.1","Introduction to data science and its applications",67),("5.2","Data Science Life Cycle (problem, collection, cleaning, analysis, interpretation, visualization)",67),
     ("5.3","Tools for visualization (spreadsheets, dashboards)",78,X),("5.4","Databases, DBMS and SQL",80)],
 6: [("6.1","AI, ML and their differences",85),("6.2","Supervised and unsupervised learning",86),
     ("6.3","Practical applications, bias, privacy and responsibility",88),("6.4","Data science algorithms (decision trees, K-Means)",91),
     ("6.4.1","Linear regression",91,X),("6.5","Evaluating model performance (confusion matrix, accuracy)",93)],
 7: [("7.1","Introduction to AI and its impact on jobs",98),("7.2","Data and AI (automatic collection, quality and quantity)",99),
     ("7.3","Real-world applications: NLP, robotics, speech, recommendations, self-driving vehicles",101),
     ("7.4","Benefits and challenges of AI applications",104),("7.5","Ethics, fairness and social impact of AI",105),("7.6","Responsibility of AI designers",106)],
 8: [("8.1","From basics to advanced entrepreneurship",112),("8.2","Problem-solving and adaptability (root cause, SWOT, resilience)",112),
     ("8.3","Ethical business practices and digital ethics, data privacy laws",114,X),("8.4","Legal framework: business registration and contracts",117,X),
     ("8.4.3","Intellectual property rights and trade secrets",120),("8.5","Strategic marketing: data-driven marketing, CRM, automation",122)],
}
out = {"book": "Computer Science & Entrepreneurship 10 (PECTAA 2026-27 edition)",
       "note": "Unit 2 (System Recovery and Advanced Maintenance) is removed completely for 2027. Some exercise questions in live units are also excluded.",
       "chapters": {str(c): [{"sec": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-computer.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
