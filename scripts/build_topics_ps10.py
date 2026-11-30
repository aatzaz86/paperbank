"""Topics of the Class 10 Pakistan Studies book (PCTB Mutalia-e-Pakistan 10, Urdu medium 2025-26).
The book has no section numbers: sec codes are ours. Page = printed page number.
ALP 2026-27 (PECTAA 1266) deletes chapter 4 (Geography of Pakistan, pp 62-83) and chapter 7
(Population, Society and Cultural Diversity, pp 108-133) completely; no topic of the other chapters is removed."""
import json
X = "removed"
T = {
 1: [("1.1","Meaning of ideology",1),("1.2","Ideology of Pakistan",2),("1.3","Sources and background of the ideology",2),
     ("1.4","Islamic values in the ideology",3),("1.5","Deprivation of Muslims under British rule",4),("1.6","Basic components of Islamic ideology",4),
     ("1.7","Ideology in the sayings of Allama Iqbal and Quaid-e-Azam",7),("1.8","Muslim reformers of the subcontinent",9),("1.9","Two-Nation Theory",9)],
 2: [("2.1","Background of the Pakistan Movement",12),("2.2","Colonialism and British rule",12),("2.3","Sir Syed Ahmad Khan and the Aligarh Movement",13),
     ("2.4","Events of 1906-1920",15),("2.5","Events of 1920-1939",16),("2.6","Events of 1940-1947",19),("2.7","Quaid-e-Azam Muhammad Ali Jinnah",22),
     ("2.8","Mohtarma Fatima Jinnah",23),("2.9","Dewan Bahadur S.P. Singha",24)],
 3: [("3.1","Initial problems of Pakistan",26),("3.2","Quaid-e-Azam as first Governor General",29),("3.3","Liaquat Ali Khan as first Prime Minister",30),
     ("3.4","Ayub Khan's era 1958-69",30),("3.5","Yahya Khan, LFO and elections of 1970",32),("3.6","Separation of East Pakistan",33),
     ("3.7","Zulfiqar Ali Bhutto's era 1971-77",35),("3.8","General Zia-ul-Haq's era 1977-88",37),("3.9","Benazir Bhutto's governments",38),
     ("3.10","Nawaz Sharif's governments and nuclear tests",40),("3.11","General Pervez Musharraf's era 1999-2008",47),
     ("3.12","Gillani, Imran Khan and Shahbaz Sharif governments",48),("3.13","Pakistan-India wars and Operation Bunyan-um-Marsoos",51),
     ("3.14","Impacts of international wars on Pakistan",54),("3.15","Objectives Resolution 1949",55),("3.16","Constitutions of 1956, 1962 and 1973",56),
     ("3.17","Rule of law and law and order",58)],
 4: [("4.0","Geography of Pakistan (whole chapter)",62,X)],
 5: [("5.1","Foreign policy of Pakistan",84),("5.2","Geo-political importance of Pakistan",86),("5.3","Relations with India",86),
     ("5.4","Relations with Iran",87),("5.5","Relations with Afghanistan",88),("5.6","Relations with China and CPEC",89),
     ("5.7","United Nations and its organs",90),("5.8","United Nations and Pakistan",92),("5.9","SAARC",93),("5.10","OIC and ECO",93),
     ("5.11","Britain and the Commonwealth",94),("5.12","UN and the Kashmir, Afghanistan and Palestine issues",95)],
 6: [("6.1","Importance of agriculture",98),("6.2","Problems of agriculture",99),("6.3","Modernisation of agriculture",100),
     ("6.4","Major crops: production and distribution",100),("6.5","Livestock",101),("6.6","Fish farming and the fishing industry",102),
     ("6.7","Telecommunications",104),("6.8","Problems of tourism, transport and infrastructure",106)],
 7: [("7.0","Population, Society and Cultural Diversity (whole chapter)",108,X)],
 8: [("8.1","Women's rights in Islam",134),("8.2","Women in the Pakistan Movement",136),("8.3","Women in national development since 1947",137),
     ("8.4","Violence against women: definition",138),("8.5","Impacts of violence and common ideas",139),("8.6","Government steps to protect women",139)],
}
out = {"book": "Mutalia-e-Pakistan 10 (PCTB, Urdu medium)",
       "note": "Chapters 4 and 7 are deleted by the ALP 2026-27 notification (1266). Short and long questions come only from the book's exercises.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-pakstudies.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
