"""Topics of the Class 12 Pakistan Studies book (PECTAA "Mutalia-e-Pakistan 12", 2026, Urdu medium), with ALP 2026-27
(Notification 1258) removals marked. The book has no section numbers; these are our topic numbers. Page = printed page (PDF - 2)."""
import json
X = "removed"
T = {
 1: [("1.1","Islam: the ideological basis of Pakistan",1),("1.2","Two-nation theory, Allahabad address and Lahore Resolution",2),("1.3","Basic principles of Islam",3),
     ("1.4","Islamic welfare state, justice and distribution of wealth",5),("1.5","Islam and modernity (ijtihad)",6),("1.6","Pakistan as a modern Islamic state: Quaid-e-Azam and Iqbal",7),
     ("1.7","Peace, tolerance and co-existence in Islam",9)],
 2: [("2.1","Constitutional development (1956, 1962)",12),("2.2","Political development, elections and democracy",16),("2.3","Separation of East Pakistan",18),
     ("2.4","Constitution of 1973 and its Islamic provisions; Council of Islamic Ideology",20),("2.5","Rights in Islam",22),("2.6","Human rights: Magna Carta and UN Declaration 1948",24),
     ("2.7","Rights in the constitution of Pakistan; women and child labour",27),("2.8","Sustainable development goals and food security",30)],
 3: [("3.1","Constitutional and administrative system (whole chapter)",34,X)],
 4: [("4.1","Foreign policy: definition and principles",49),("4.2","Relations with China and neighbours; Kashmir; CPEC",50),("4.3","Relations with USA, Russia and the European Union",54),
     ("4.4","Muslim world, Middle East, Central Asia and OIC",52),("4.5","SAARC and international organizations (UN, IMF)",53)],
 5: [("5.1","Concept and aims of education",62),("5.2","Levels of education in Pakistan",63),("5.3","Professional, special, distance education and IT",64),
     ("5.4","Educational problems and their solutions",67),("5.5","Sports in Pakistan",69),("5.6","Tourism in Pakistan",72),("5.7","National cohesion and the welfare state",74)],
 6: [("6.1","Resources and economic development (whole chapter)",77,X)],
}
out = {"book": "Mutalia-e-Pakistan 12 (PECTAA 2026, Urdu medium)",
       "note": "Chapters 3 and 6 are excluded by the ALP 2026-27 notification (1258). The ALP numbers the foreign-affairs material as 'chapter 6'; it is the book's chapter 4.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-12-pakstudies.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics")
