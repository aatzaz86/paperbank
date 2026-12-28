"""Build KP Pakistan Studies 12 bank, topics and Urdu from scripts/drafts/kp_ps12.py.
Book: KPTBB Peshawar — Pakistan Studies 12, 11 chapters. Paper: BISE Peshawar HSSC pattern (50 marks): 10 MCQs +
any 6 of 8 short x4 + any 2 of 3 whole long questions x8. Bilingual bank. Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ps12 as d

UNITS = {1: "Genesis of the Islamic Republic of Pakistan", 2: "Initial Problems of Pakistan", 3: "Land of Pakistan",
         4: "Steps towards an Islamic Republic of Pakistan", 5: "Administrative Structure of Pakistan and Good Governance",
         6: "Culture of Pakistan", 7: "Languages of Pakistan", 8: "National Integration and Prosperity",
         9: "Economic Planning and Development in Pakistan", 10: "Foreign Policy of Pakistan", 11: "Problems of Pakistan"}
SECS = {
 "1.1": "Ideology of Pakistan", "1.2": "Two-Nation Theory", "1.3": "Struggle for Pakistan (1906-1940)",
 "1.4": "Establishment of Pakistan (1947)", "1.5": "Quaid-e-Azam's vision of Pakistan",
 "2.1": "Administrative and economic problems", "2.2": "Refugee problem", "2.3": "Division of assets",
 "2.4": "Canal water dispute", "2.5": "Radcliffe Award, princely states and Kashmir",
 "3.1": "Location and its importance", "3.2": "Physical features", "3.3": "Rivers and dams", "3.4": "Climate",
 "3.5": "Natural (mineral) resources",
 "4.1": "Objectives Resolution 1949", "4.2": "Constitution of 1956", "4.3": "Constitution of 1962",
 "4.4": "Constitution of 1973 and its Islamic provisions", "4.5": "Islamisation measures",
 "5.1": "Federal executive (President and Prime Minister)", "5.2": "Parliament (Majlis-e-Shoora)", "5.3": "Provincial government",
 "5.4": "Judiciary", "5.5": "Local government", "5.6": "Good governance", "5.7": "Rights and duties of citizens",
 "6.1": "Meaning and elements of culture", "6.2": "Features of Pakistani culture", "6.3": "Regional cultures",
 "6.4": "Heritage, arts, festivals and sports", "6.5": "Role of the Sufis",
 "7.1": "Urdu, the national language", "7.2": "Pashto", "7.3": "Punjabi, Sindhi and Balochi", "7.4": "Other regional languages",
 "8.1": "Meaning and importance of national integration", "8.2": "Factors of national integration",
 "8.3": "Hurdles to national integration", "8.4": "Measures for integration and prosperity",
 "9.1": "Economic planning and five-year plans", "9.2": "Agriculture", "9.3": "Industrial development", "9.4": "Trade and exports",
 "10.1": "Principles and objectives of foreign policy", "10.2": "Pakistan and the Muslim world", "10.3": "Pakistan and China",
 "10.4": "Pakistan and its neighbours", "10.5": "Pakistan and international organisations",
 "11.1": "Population growth", "11.2": "Illiteracy", "11.3": "Energy crisis", "11.4": "Terrorism and extremism",
 "11.5": "Corruption", "11.6": "Environmental pollution",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-12-pakstudies", "KP12PS",
          "Pakistan Studies 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Pakistan Studies 12, KPTBB Peshawar", long_marks=8)
