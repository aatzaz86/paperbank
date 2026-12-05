"""Build the Federal Board (FBISE) Pakistan Studies (HSSC, Grade XII paper) bank and topics from scripts/drafts/fb_ps12.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj (1), srq (3), erq (8)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_ps12 as d
from fb12_build import build

UNITS = {1: "Ideology and Establishment of Pakistan", 2: "Governments, Wars and Regional Conflicts", 3: "Location and Forests",
         4: "Climate Change and Natural Hazards", 5: "Minerals and Energy", 6: "Industry and Employment",
         7: "Livestock, Fisheries and CPEC", 8: "Communication and Telecommunication", 9: "National Cohesion and Minorities",
         10: "Welfare State and Tourism", 11: "Constitution and Citizens' Rights", 12: "Foreign Policy", 13: "International Organisations"}
LETTER = {1: "A", 2: "A", 3: "B", 4: "B", 5: "C", 6: "C", 7: "C", 8: "C", 9: "D", 10: "D", 11: "E", 12: "F", 13: "F"}
SLO = {
    "A1-01": "Ideology of Pakistan", "A1-02": "Two-Nation Theory", "A1-03": "Initial problems of Pakistan",
    "A1-04": "Overcoming the initial problems", "A1-05": "Quaid-e-Azam and Liaquat Ali Khan", "A1-06": "Governments 1958-2022",
    "A1-07": "Wars of 1948, 1965, 1971 and Kargil", "A1-08": "Soviet-Afghan war and War on Terror",
    "B1-01": "Location of Pakistan", "B1-02": "Geostrategic importance", "B2-01": "Types of forests", "B2-02": "Uses of forests",
    "B2-03": "Afforestation", "B2-04": "Deforestation", "B3-01": "Climate change", "B3-02": "Droughts", "B3-03": "Floods and NDMA",
    "B3-04": "Fossil fuels", "B3-05": "Water pollution",
    "C1-01": "Mineral resources", "C1-02": "Energy resources", "C1-03": "Non-renewable resources",
    "C2-01": "Industries of Pakistan", "C2-02": "Cottage, small and large-scale industry", "C2-03": "Unemployment",
    "C3-02": "Livestock", "C3-03": "Gwadar and CPEC", "C3-04": "Fisheries",
    "C4-01": "E-learning and industry", "C4-02": "Means of communication", "C4-03": "Telecommunication and education",
    "D1-01": "Threats to national cohesion", "D1-02": "Role of the individual in national cohesion", "D1-03": "Rights of minorities",
    "D1-04": "Minorities and the Quaid's vision", "D1-06": "Elements of national unity",
    "D2-01": "Welfare state", "D2-02": "Quaid's vision of a welfare state", "D2-03": "Tourism",
    "E1-01": "Features of the 1973 Constitution", "E1-02": "Constitutional amendments", "E1-03": "Federal structure",
    "E2-03": "Child labour and the right to education", "E2-04": "Food security and SDGs",
    "F1-01": "Foreign policy", "F1-02": "Relations with China, the Gulf and Turkey", "F1-03": "Kashmir issue",
    "F1-04": "Relations with the USA", "F2-01": "Pakistan and the UN", "F2-02": "Regional organisations", "F2-03": "IMF and Pakistan",
}

if __name__ == "__main__":
    build(d, "S", "pakstudies", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Pakistan Studies HSSC-II (NCP 2022-23); National Book Foundation Pakistan Studies",
          "Pakistan Studies (FBISE HSSC-II, NCP 2022-23), topics = Assessment Framework content areas", "PS")
