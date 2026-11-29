"""Topics of the Class 9 Computer Science & Entrepreneurship book (PCTB revised 2026-27 edition), with ALP 2026-27 removals marked.
Page = printed page number (PDF page - 3)."""
import json
X = "removed"
T = {
 1: [("1.1","Theory of systems",2),("1.2","Software (system and application)",4),("1.3","Von Neumann architecture",5),
     ("1.4","Number systems and conversions",8,X),("1.5","Data representation in computing systems",12,X),("1.6","Binary arithmetic operations",14,X),
     ("1.7","Common text encoding schemes (ASCII, Unicode) and file storage",17)],
 2: [("2.1","Digital systems, analog and digital signals",26,X),("2.2","Boolean algebra and logic gates",27,X),
     ("2.3","Simplification of Boolean functions",34,X),("2.5","System troubleshooting",37,X)],
 3: [("3.1","Network as a system",48),("3.2","Data communication",49),("3.3","Networking devices",50),("3.4","Network topologies",53),
     ("3.5","Transmission modes",55),("3.6","The OSI networking model",57),("3.7","IPv4 and IPv6",59),("3.8","Network protocols (DNS, DHCP, TCP/IP)",60),
     ("3.9","Network security",61),("3.10","Network security methods",61),("3.11","Types of networks",61),("3.12","Real-world applications of networks",64)],
 4: [("4.1","Computational thinking (decomposition, patterns, abstraction, algorithms)",69),("4.2","Principles of computational thinking",72),
     ("4.3","Algorithm design: flowcharts and pseudocode",73),("4.4","Evaluating algorithms (time and space complexity)",79),
     ("4.5","Dry run and simulation",80),("4.6","LARP",83,X),("4.7","Error identification and debugging",85,X)],
 5: [("5.1","Web development",91),("5.2","Components of web development",92),("5.3","Getting started with HTML",94),
     ("5.4","HTML basic structure and tags",97),("5.5","Creating content with HTML (headings, links, images, lists, tables)",98),
     ("5.6","Styling with CSS",101,X),("5.7","Introduction to JavaScript",107,X)],
 6: [("6.1","Data",115),("6.2","Qualitative and quantitative data",115),("6.3","Organising data and data collection",116),
     ("6.4","Structured and unstructured data",119),("6.5","Data visualization",120),("6.6","Data pre-processing and analysis",120),
     ("6.7","Cloud storage and data backups",122),("6.8","Introduction to data science",123)],
 7: [("7.1","Artificial intelligence, applications and subfields",129),("7.2","AI algorithms (whitebox and blackbox)",131),
     ("7.3","Internet of Things (IoT)",132)],
 8: [("8.1","Secure computer usage",140),("8.2","Responsible computer usage and secure digital platforms",140),
     ("8.3","Best practices in online behaviour",142),("8.4","Intellectual property rights, piracy and social networking safety",142,X)],
 9: [("9.1","Entrepreneurship",149),("9.2","Entrepreneurship in the digital landscape",151),("9.3","Business idea generation",155),
     ("9.4","Developing business plans",156),("9.5","Ethical and sustainable entrepreneurship",157)],
}
out = {"book": "Computer Science & Entrepreneurship 9 (PCTB revised 2026-27 edition)",
       "note": "Unit 2 (System Design and Troubleshooting) is removed completely for 2027. Some exercise questions in live units are also excluded.",
       "chapters": {str(c): [{"sec": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-9-computer.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
