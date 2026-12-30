// Data access. Today the banks are JSON files bundled with the app;
// later these functions will read from the database (Supabase) instead,
// and the rest of the app will not need to change.
import patternsFile from "@/data/patterns.json";
import patternsFederal from "@/data/patterns-federal.json";
import patternsSindh from "@/data/patterns-sindh.json";
import patternsMiddle from "@/data/patterns-punjab-middle.json";
import patternsKpk from "@/data/patterns-kpk.json";
import patternsBalochistan from "@/data/patterns-balochistan.json";
import fedComputer9 from "@/data/banks/federal-9-computer.json";
import fedPhysics9 from "@/data/banks/federal-9-physics.json";
import fedMaths9 from "@/data/banks/federal-9-mathematics.json";
import fedChem9 from "@/data/banks/federal-9-chemistry.json";
import fedBio9 from "@/data/banks/federal-9-biology.json";
import fedEng9 from "@/data/banks/federal-9-english.json";
import fedUrdu9 from "@/data/banks/federal-9-urdu.json";
import fedIsl9 from "@/data/banks/federal-9-islamiat.json";
import fedTq9 from "@/data/banks/federal-9-tarjuma.json";
import fedCs12 from "@/data/banks/federal-12-computer.json";
import fedPh12 from "@/data/banks/federal-12-physics.json";
import fedCh12 from "@/data/banks/federal-12-chemistry.json";
import fedBio12 from "@/data/banks/federal-12-biology.json";
import fedM12 from "@/data/banks/federal-12-mathematics.json";
import fedPs12 from "@/data/banks/federal-12-pakstudies.json";
import fedTq12 from "@/data/banks/federal-12-tarjuma.json";
import fedEn12 from "@/data/banks/federal-12-english.json";
import fedCs11 from "@/data/banks/federal-11-computer.json";
import fedPh11 from "@/data/banks/federal-11-physics.json";
import fedM11 from "@/data/banks/federal-11-mathematics.json";
import fedCh11 from "@/data/banks/federal-11-chemistry.json";
import fedBio11 from "@/data/banks/federal-11-biology.json";
import fedEn11 from "@/data/banks/federal-11-english.json";
import fedIs11 from "@/data/banks/federal-11-islamiat.json";
import fedTq11 from "@/data/banks/federal-11-tarjuma.json";
import fedUr11 from "@/data/banks/federal-11-urdu.json";
import fedUr12 from "@/data/banks/federal-12-urdu.json";
import fedComputer10 from "@/data/banks/federal-10-computer.json";
import fedPhysics10 from "@/data/banks/federal-10-physics.json";
import fedChemistry10 from "@/data/banks/federal-10-chemistry.json";
import fedBiology10 from "@/data/banks/federal-10-biology.json";
import fedMathematics10 from "@/data/banks/federal-10-mathematics.json";
import fedEnglish10 from "@/data/banks/federal-10-english.json";
import fedUrdu10 from "@/data/banks/federal-10-urdu.json";
import fedPakstudies10 from "@/data/banks/federal-10-pakstudies.json";
import fedTarjuma10 from "@/data/banks/federal-10-tarjuma.json";
import sdPh9 from "@/data/banks/sindh-9-physics.json";
import kpPh9 from "@/data/banks/kpk-9-physics.json";
import kpPh10 from "@/data/banks/kpk-10-physics.json";
import kpCh10 from "@/data/banks/kpk-10-chemistry.json";
import kpBio10 from "@/data/banks/kpk-10-biology.json";
import kpEng10 from "@/data/banks/kpk-10-english.json";
import kpPs9 from "@/data/banks/kpk-9-pakstudies.json";
import kpPs10 from "@/data/banks/kpk-10-pakstudies.json";
import kpPh11 from "@/data/banks/kpk-11-physics.json";
import kpCh11 from "@/data/banks/kpk-11-chemistry.json";
import kpBio11 from "@/data/banks/kpk-11-biology.json";
import kpM11 from "@/data/banks/kpk-11-mathematics.json";
import kpCs11 from "@/data/banks/kpk-11-computer.json";
import kpPh12 from "@/data/banks/kpk-12-physics.json";
import kpCh12 from "@/data/banks/kpk-12-chemistry.json";
import kpBio12 from "@/data/banks/kpk-12-biology.json";
import kpM12 from "@/data/banks/kpk-12-mathematics.json";
import kpCs12 from "@/data/banks/kpk-12-computer.json";
import kpEn11 from "@/data/banks/kpk-11-english.json";
import kpUr11 from "@/data/banks/kpk-11-urdu.json";
import kpIsl11 from "@/data/banks/kpk-11-islamiat.json";
import kpEn12 from "@/data/banks/kpk-12-english.json";
import kpUr12 from "@/data/banks/kpk-12-urdu.json";
import kpPs12 from "@/data/banks/kpk-12-pakstudies.json";
import kpCh9 from "@/data/banks/kpk-9-chemistry.json";
import kpBio9 from "@/data/banks/kpk-9-biology.json";
import kpMath9 from "@/data/banks/kpk-9-mathematics.json";
import kpEng9 from "@/data/banks/kpk-9-english.json";
import kpUrd9 from "@/data/banks/kpk-9-urdu.json";
import kpMq9 from "@/data/banks/kpk-9-mutalea-quran.json";
import kpMath10 from "@/data/banks/kpk-10-mathematics.json";
import kpCs9 from "@/data/banks/kpk-9-computer.json";
import kpCs10 from "@/data/banks/kpk-10-computer.json";
import kpUrd10 from "@/data/banks/kpk-10-urdu.json";
import kpIsl9 from "@/data/banks/kpk-9-islamiat.json";
import kpIsl10 from "@/data/banks/kpk-10-islamiat.json";
import kpMq10 from "@/data/banks/kpk-10-mutalea-quran.json";
import bqPh9 from "@/data/banks/balochistan-9-physics.json";
import bqMath9 from "@/data/banks/balochistan-9-mathematics.json";
import bqChem9 from "@/data/banks/balochistan-9-chemistry.json";
import bqBio9 from "@/data/banks/balochistan-9-biology.json";
import bqCs9 from "@/data/banks/balochistan-9-computer.json";
import bqIsl9 from "@/data/banks/balochistan-9-islamiat.json";
import bqUrdu9 from "@/data/banks/balochistan-9-urdu.json";
import bqPs9 from "@/data/banks/balochistan-9-pakstudies.json";
import bqEng9 from "@/data/banks/balochistan-9-english.json";
import bqChem10 from "@/data/banks/balochistan-10-chemistry.json";
import bqPs10 from "@/data/banks/balochistan-10-pakstudies.json";
import bqIsl10 from "@/data/banks/balochistan-10-islamiat.json";
import bqEng10 from "@/data/banks/balochistan-10-english.json";
import bqPhys10 from "@/data/banks/balochistan-10-physics.json";
import bqBio10 from "@/data/banks/balochistan-10-biology.json";
import bqMath10 from "@/data/banks/balochistan-10-mathematics.json";
import bqCs10 from "@/data/banks/balochistan-10-computer.json";
import bqUrdu10 from "@/data/banks/balochistan-10-urdu.json";
import bqBio11 from "@/data/banks/balochistan-11-biology.json";
import bqMath11 from "@/data/banks/balochistan-11-mathematics.json";
import bqEng11 from "@/data/banks/balochistan-11-english.json";
import bqIsl11 from "@/data/banks/balochistan-11-islamiat.json";
import bqPhys11 from "@/data/banks/balochistan-11-physics.json";
import bqUrdu11 from "@/data/banks/balochistan-11-urdu.json";
import bqBio12 from "@/data/banks/balochistan-12-biology.json";
import bqChem12 from "@/data/banks/balochistan-12-chemistry.json";
import bqPhys12 from "@/data/banks/balochistan-12-physics.json";
import bqEng12 from "@/data/banks/balochistan-12-english.json";
import bqUrdu12 from "@/data/banks/balochistan-12-urdu.json";
import bqChem11 from "@/data/banks/balochistan-11-chemistry.json";
import bqCs11 from "@/data/banks/balochistan-11-computer.json";
import bqMath12 from "@/data/banks/balochistan-12-mathematics.json";
import bqCs12 from "@/data/banks/balochistan-12-computer.json";
import bqPs12 from "@/data/banks/balochistan-12-pakstudies.json";
import sdCh9 from "@/data/banks/sindh-9-chemistry.json";
import sdBio9 from "@/data/banks/sindh-9-biology.json";
import sdM9 from "@/data/banks/sindh-9-mathematics.json";
import sdCs9 from "@/data/banks/sindh-9-computer.json";
import sdEn9 from "@/data/banks/sindh-9-english.json";
import sdUr9 from "@/data/banks/sindh-9-urdu.json";
import sdIs9 from "@/data/banks/sindh-9-islamiat.json";
import sdPh10 from "@/data/banks/sindh-10-physics.json";
import sdCh10 from "@/data/banks/sindh-10-chemistry.json";
import sdBio10 from "@/data/banks/sindh-10-biology.json";
import sdM10 from "@/data/banks/sindh-10-mathematics.json";
import sdCs10 from "@/data/banks/sindh-10-computer.json";
import sdPs10 from "@/data/banks/sindh-10-pakstudies.json";
import sdEn10 from "@/data/banks/sindh-10-english.json";
import sdUr10 from "@/data/banks/sindh-10-urdu.json";
import sdPh11 from "@/data/banks/sindh-11-physics.json";
import sdCh11 from "@/data/banks/sindh-11-chemistry.json";
import sdM11 from "@/data/banks/sindh-11-mathematics.json";
import sdBio11 from "@/data/banks/sindh-11-biology.json";
import sdCs11 from "@/data/banks/sindh-11-computer.json";
import sdEn11 from "@/data/banks/sindh-11-english.json";
import sdIs11 from "@/data/banks/sindh-11-islamiat.json";
import sdUr11 from "@/data/banks/sindh-11-urdu.json";
import sdPh12 from "@/data/banks/sindh-12-physics.json";
import sdCh12 from "@/data/banks/sindh-12-chemistry.json";
import sdBio12 from "@/data/banks/sindh-12-biology.json";
import sdM12 from "@/data/banks/sindh-12-mathematics.json";
import sdCs12 from "@/data/banks/sindh-12-computer.json";
import sdEn12 from "@/data/banks/sindh-12-english.json";
import sdUr12 from "@/data/banks/sindh-12-urdu.json";
import sdPs12 from "@/data/banks/sindh-12-pakstudies.json";
import physics9 from "@/data/banks/punjab-9-physics.json";
import P6sci from "@/data/banks/pctb-6-science.json";
import P6math from "@/data/banks/pctb-6-mathematics.json";
import P6eng from "@/data/banks/pctb-6-english.json";
import P6urd from "@/data/banks/pctb-6-urdu.json";
import P7sci from "@/data/banks/pctb-7-science.json";
import P7math from "@/data/banks/pctb-7-mathematics.json";
import P7eng from "@/data/banks/pctb-7-english.json";
import P7urd from "@/data/banks/pctb-7-urdu.json";
import P8sci from "@/data/banks/pctb-8-science.json";
import P8math from "@/data/banks/pctb-8-mathematics.json";
import P8eng from "@/data/banks/pctb-8-english.json";
import P8urd from "@/data/banks/pctb-8-urdu.json";
import chemistry9 from "@/data/banks/punjab-9-chemistry.json";
import biology9 from "@/data/banks/punjab-9-biology.json";
import mathematics9 from "@/data/banks/punjab-9-mathematics.json";
import computer9 from "@/data/banks/punjab-9-computer.json";
import computertech9 from "@/data/banks/punjab-9-computertech.json";
import physics10 from "@/data/banks/punjab-10-physics.json";
import physics11 from "@/data/banks/punjab-11-physics.json";
import physics12 from "@/data/banks/punjab-12-physics.json";
import mathematics12 from "@/data/banks/punjab-12-mathematics.json";
import chemistry12 from "@/data/banks/punjab-12-chemistry.json";
import biology12 from "@/data/banks/punjab-12-biology.json";
import computer12 from "@/data/banks/punjab-12-computer.json";
import pakstudies12 from "@/data/banks/punjab-12-pakstudies.json";
import mathematics11 from "@/data/banks/punjab-11-mathematics.json";
import biology11 from "@/data/banks/punjab-11-biology.json";
import chemistry11 from "@/data/banks/punjab-11-chemistry.json";
import computer11 from "@/data/banks/punjab-11-computer.json";
import islamiat11 from "@/data/banks/punjab-11-islamiat.json";
import chemistry10 from "@/data/banks/punjab-10-chemistry.json";
import pakstudies10 from "@/data/banks/punjab-10-pakstudies.json";
import mathematics10 from "@/data/banks/punjab-10-mathematics.json";
import biology10 from "@/data/banks/punjab-10-biology.json";
import computer10 from "@/data/banks/punjab-10-computer.json";
import english9 from "@/data/banks/punjab-9-english.json";
import english10 from "@/data/banks/punjab-10-english.json";
import urdu10 from "@/data/banks/punjab-10-urdu.json";
import urdu9 from "@/data/banks/punjab-9-urdu.json";
import islamiat9 from "@/data/banks/punjab-9-islamiat.json";
import tarjuma9 from "@/data/banks/punjab-9-tarjuma.json";
import tarjuma10 from "@/data/banks/punjab-10-tarjuma.json";
import tarjuma11 from "@/data/banks/punjab-11-tarjuma.json";
import tarjuma12 from "@/data/banks/punjab-12-tarjuma.json";
import english11 from "@/data/banks/punjab-11-english.json";
import english12 from "@/data/banks/punjab-12-english.json";
import urdu12 from "@/data/banks/punjab-12-urdu.json";
import urdu11 from "@/data/banks/punjab-11-urdu.json";
import type { AnyQuestion, BoardPattern, QuestionBank, QuestionType } from "./types";

const BANKS: Record<string, QuestionBank> = {
  "punjab-9-physics": physics9 as QuestionBank,
  "pctb-6-science": P6sci as unknown as QuestionBank,
  "pctb-6-mathematics": P6math as unknown as QuestionBank,
  "pctb-6-english": P6eng as unknown as QuestionBank,
  "pctb-6-urdu": P6urd as unknown as QuestionBank,
  "pctb-7-science": P7sci as unknown as QuestionBank,
  "pctb-7-mathematics": P7math as unknown as QuestionBank,
  "pctb-7-english": P7eng as unknown as QuestionBank,
  "pctb-7-urdu": P7urd as unknown as QuestionBank,
  "pctb-8-science": P8sci as unknown as QuestionBank,
  "pctb-8-mathematics": P8math as unknown as QuestionBank,
  "pctb-8-english": P8eng as unknown as QuestionBank,
  "pctb-8-urdu": P8urd as unknown as QuestionBank,
  "punjab-9-chemistry": chemistry9 as QuestionBank,
  "punjab-9-biology": biology9 as QuestionBank,
  "punjab-9-mathematics": mathematics9 as unknown as QuestionBank,
  "punjab-9-computer": computer9 as unknown as QuestionBank,
  "punjab-9-computertech": computertech9 as unknown as QuestionBank,
  "punjab-10-physics": physics10 as unknown as QuestionBank,
  "punjab-11-physics": physics11 as unknown as QuestionBank,
  "punjab-12-physics": physics12 as unknown as QuestionBank,
  "punjab-12-mathematics": mathematics12 as unknown as QuestionBank,
  "punjab-12-chemistry": chemistry12 as unknown as QuestionBank,
  "punjab-12-biology": biology12 as unknown as QuestionBank,
  "punjab-12-computer": computer12 as unknown as QuestionBank,
  "punjab-12-pakstudies": pakstudies12 as unknown as QuestionBank,
  "punjab-11-mathematics": mathematics11 as unknown as QuestionBank,
  "punjab-11-biology": biology11 as unknown as QuestionBank,
  "punjab-11-chemistry": chemistry11 as unknown as QuestionBank,
  "punjab-11-computer": computer11 as unknown as QuestionBank,
  "punjab-11-islamiat": islamiat11 as unknown as QuestionBank,
  "punjab-10-chemistry": chemistry10 as unknown as QuestionBank,
  "punjab-10-pakstudies": pakstudies10 as unknown as QuestionBank,
  "punjab-10-mathematics": mathematics10 as unknown as QuestionBank,
  "punjab-10-biology": biology10 as unknown as QuestionBank,
  "punjab-10-computer": computer10 as unknown as QuestionBank,
  "punjab-9-english": english9 as unknown as QuestionBank,
  "punjab-10-english": english10 as unknown as QuestionBank,
  "punjab-10-urdu": urdu10 as unknown as QuestionBank,
  "punjab-9-urdu": urdu9 as unknown as QuestionBank,
  "punjab-9-islamiat": islamiat9 as unknown as QuestionBank,
  "punjab-9-tarjuma": tarjuma9 as unknown as QuestionBank,
  "punjab-10-tarjuma": tarjuma10 as unknown as QuestionBank,
  "punjab-11-tarjuma": tarjuma11 as unknown as QuestionBank,
  "punjab-12-tarjuma": tarjuma12 as unknown as QuestionBank,
  "punjab-11-english": english11 as unknown as QuestionBank,
  "punjab-12-english": english12 as unknown as QuestionBank,
  "punjab-12-urdu": urdu12 as unknown as QuestionBank,
  "punjab-11-urdu": urdu11 as unknown as QuestionBank,
  "federal-9-computer": fedComputer9 as unknown as QuestionBank,
  "federal-9-physics": fedPhysics9 as unknown as QuestionBank,
  "federal-9-mathematics": fedMaths9 as unknown as QuestionBank,
  "federal-9-chemistry": fedChem9 as unknown as QuestionBank,
  "federal-9-biology": fedBio9 as unknown as QuestionBank,
  "federal-9-english": fedEng9 as unknown as QuestionBank,
  "federal-9-urdu": fedUrdu9 as unknown as QuestionBank,
  "federal-9-islamiat": fedIsl9 as unknown as QuestionBank,
  "federal-9-tarjuma": fedTq9 as unknown as QuestionBank,
  "federal-12-computer": fedCs12 as unknown as QuestionBank,
  "federal-12-physics": fedPh12 as unknown as QuestionBank,
  "federal-12-chemistry": fedCh12 as unknown as QuestionBank,
  "federal-12-biology": fedBio12 as unknown as QuestionBank,
  "federal-12-mathematics": fedM12 as unknown as QuestionBank,
  "federal-12-pakstudies": fedPs12 as unknown as QuestionBank,
  "federal-12-tarjuma": fedTq12 as unknown as QuestionBank,
  "federal-12-english": fedEn12 as unknown as QuestionBank,
  "federal-11-computer": fedCs11 as unknown as QuestionBank,
  "federal-11-physics": fedPh11 as unknown as QuestionBank,
  "federal-11-mathematics": fedM11 as unknown as QuestionBank,
  "federal-11-chemistry": fedCh11 as unknown as QuestionBank,
  "federal-11-biology": fedBio11 as unknown as QuestionBank,
  "federal-11-english": fedEn11 as unknown as QuestionBank,
  "federal-11-islamiat": fedIs11 as unknown as QuestionBank,
  "federal-11-tarjuma": fedTq11 as unknown as QuestionBank,
  "federal-11-urdu": fedUr11 as unknown as QuestionBank,
  "federal-12-urdu": fedUr12 as unknown as QuestionBank,
  "federal-10-computer": fedComputer10 as unknown as QuestionBank,
  "federal-10-physics": fedPhysics10 as unknown as QuestionBank,
  "federal-10-chemistry": fedChemistry10 as unknown as QuestionBank,
  "federal-10-biology": fedBiology10 as unknown as QuestionBank,
  "federal-10-mathematics": fedMathematics10 as unknown as QuestionBank,
  "federal-10-english": fedEnglish10 as unknown as QuestionBank,
  "federal-10-urdu": fedUrdu10 as unknown as QuestionBank,
  "federal-10-pakstudies": fedPakstudies10 as unknown as QuestionBank,
  "federal-10-tarjuma": fedTarjuma10 as unknown as QuestionBank,
  "sindh-9-physics": sdPh9 as unknown as QuestionBank,
  "kpk-9-physics": kpPh9 as unknown as QuestionBank,
  "kpk-10-physics": kpPh10 as unknown as QuestionBank,
  "kpk-10-chemistry": kpCh10 as unknown as QuestionBank,
  "kpk-10-biology": kpBio10 as unknown as QuestionBank,
  "kpk-10-english": kpEng10 as unknown as QuestionBank,
  "kpk-9-pakstudies": kpPs9 as unknown as QuestionBank,
  "kpk-10-pakstudies": kpPs10 as unknown as QuestionBank,
  "kpk-11-physics": kpPh11 as unknown as QuestionBank,
  "kpk-11-chemistry": kpCh11 as unknown as QuestionBank,
  "kpk-11-biology": kpBio11 as unknown as QuestionBank,
  "kpk-11-mathematics": kpM11 as unknown as QuestionBank,
  "kpk-11-computer": kpCs11 as unknown as QuestionBank,
  "kpk-12-physics": kpPh12 as unknown as QuestionBank,
  "kpk-12-chemistry": kpCh12 as unknown as QuestionBank,
  "kpk-12-biology": kpBio12 as unknown as QuestionBank,
  "kpk-12-mathematics": kpM12 as unknown as QuestionBank,
  "kpk-12-computer": kpCs12 as unknown as QuestionBank,
  "kpk-11-english": kpEn11 as unknown as QuestionBank,
  "kpk-11-urdu": kpUr11 as unknown as QuestionBank,
  "kpk-11-islamiat": kpIsl11 as unknown as QuestionBank,
  "kpk-12-english": kpEn12 as unknown as QuestionBank,
  "kpk-12-urdu": kpUr12 as unknown as QuestionBank,
  "kpk-12-pakstudies": kpPs12 as unknown as QuestionBank,
  "kpk-9-chemistry": kpCh9 as unknown as QuestionBank,
  "kpk-9-biology": kpBio9 as unknown as QuestionBank,
  "kpk-9-mathematics": kpMath9 as unknown as QuestionBank,
  "kpk-9-english": kpEng9 as unknown as QuestionBank,
  "kpk-9-urdu": kpUrd9 as unknown as QuestionBank,
  "kpk-9-mutalea-quran": kpMq9 as unknown as QuestionBank,
  "kpk-10-mathematics": kpMath10 as unknown as QuestionBank,
  "kpk-9-computer": kpCs9 as unknown as QuestionBank,
  "kpk-10-computer": kpCs10 as unknown as QuestionBank,
  "kpk-10-urdu": kpUrd10 as unknown as QuestionBank,
  "kpk-9-islamiat": kpIsl9 as unknown as QuestionBank,
  "kpk-10-islamiat": kpIsl10 as unknown as QuestionBank,
  "kpk-10-mutalea-quran": kpMq10 as unknown as QuestionBank,
  "balochistan-9-physics": bqPh9 as unknown as QuestionBank,
  "balochistan-9-mathematics": bqMath9 as unknown as QuestionBank,
  "balochistan-9-chemistry": bqChem9 as unknown as QuestionBank,
  "balochistan-9-biology": bqBio9 as unknown as QuestionBank,
  "balochistan-9-computer": bqCs9 as unknown as QuestionBank,
  "balochistan-9-islamiat": bqIsl9 as unknown as QuestionBank,
  "balochistan-9-urdu": bqUrdu9 as unknown as QuestionBank,
  "balochistan-9-pakstudies": bqPs9 as unknown as QuestionBank,
  "balochistan-9-english": bqEng9 as unknown as QuestionBank,
  "balochistan-10-chemistry": bqChem10 as unknown as QuestionBank,
  "balochistan-10-pakstudies": bqPs10 as unknown as QuestionBank,
  "balochistan-10-islamiat": bqIsl10 as unknown as QuestionBank,
  "balochistan-10-english": bqEng10 as unknown as QuestionBank,
  "balochistan-10-physics": bqPhys10 as unknown as QuestionBank,
  "balochistan-10-biology": bqBio10 as unknown as QuestionBank,
  "balochistan-10-mathematics": bqMath10 as unknown as QuestionBank,
  "balochistan-10-computer": bqCs10 as unknown as QuestionBank,
  "balochistan-10-urdu": bqUrdu10 as unknown as QuestionBank,
  "balochistan-11-biology": bqBio11 as unknown as QuestionBank,
  "balochistan-11-mathematics": bqMath11 as unknown as QuestionBank,
  "balochistan-11-english": bqEng11 as unknown as QuestionBank,
  "balochistan-11-islamiat": bqIsl11 as unknown as QuestionBank,
  "balochistan-11-physics": bqPhys11 as unknown as QuestionBank,
  "balochistan-11-urdu": bqUrdu11 as unknown as QuestionBank,
  "balochistan-12-biology": bqBio12 as unknown as QuestionBank,
  "balochistan-12-chemistry": bqChem12 as unknown as QuestionBank,
  "balochistan-12-physics": bqPhys12 as unknown as QuestionBank,
  "balochistan-12-english": bqEng12 as unknown as QuestionBank,
  "balochistan-12-urdu": bqUrdu12 as unknown as QuestionBank,
  "balochistan-11-chemistry": bqChem11 as unknown as QuestionBank,
  "balochistan-11-computer": bqCs11 as unknown as QuestionBank,
  "balochistan-12-mathematics": bqMath12 as unknown as QuestionBank,
  "balochistan-12-computer": bqCs12 as unknown as QuestionBank,
  "balochistan-12-pakstudies": bqPs12 as unknown as QuestionBank,
  "sindh-9-chemistry": sdCh9 as unknown as QuestionBank,
  "sindh-9-biology": sdBio9 as unknown as QuestionBank,
  "sindh-9-mathematics": sdM9 as unknown as QuestionBank,
  "sindh-9-computer": sdCs9 as unknown as QuestionBank,
  "sindh-9-english": sdEn9 as unknown as QuestionBank,
  "sindh-9-urdu": sdUr9 as unknown as QuestionBank,
  "sindh-9-islamiat": sdIs9 as unknown as QuestionBank,
  "sindh-10-physics": sdPh10 as unknown as QuestionBank,
  "sindh-10-chemistry": sdCh10 as unknown as QuestionBank,
  "sindh-10-biology": sdBio10 as unknown as QuestionBank,
  "sindh-10-mathematics": sdM10 as unknown as QuestionBank,
  "sindh-10-computer": sdCs10 as unknown as QuestionBank,
  "sindh-10-pakstudies": sdPs10 as unknown as QuestionBank,
  "sindh-10-english": sdEn10 as unknown as QuestionBank,
  "sindh-10-urdu": sdUr10 as unknown as QuestionBank,
  "sindh-11-physics": sdPh11 as unknown as QuestionBank,
  "sindh-11-chemistry": sdCh11 as unknown as QuestionBank,
  "sindh-11-mathematics": sdM11 as unknown as QuestionBank,
  "sindh-11-biology": sdBio11 as unknown as QuestionBank,
  "sindh-11-computer": sdCs11 as unknown as QuestionBank,
  "sindh-11-english": sdEn11 as unknown as QuestionBank,
  "sindh-11-islamiat": sdIs11 as unknown as QuestionBank,
  "sindh-11-urdu": sdUr11 as unknown as QuestionBank,
  "sindh-12-physics": sdPh12 as unknown as QuestionBank,
  "sindh-12-chemistry": sdCh12 as unknown as QuestionBank,
  "sindh-12-biology": sdBio12 as unknown as QuestionBank,
  "sindh-12-mathematics": sdM12 as unknown as QuestionBank,
  "sindh-12-computer": sdCs12 as unknown as QuestionBank,
  "sindh-12-english": sdEn12 as unknown as QuestionBank,
  "sindh-12-urdu": sdUr12 as unknown as QuestionBank,
  "sindh-12-pakstudies": sdPs12 as unknown as QuestionBank,
};

export interface SubjectEntry {
  key: string;
  board: string;
  cls: number;
  subject: string;
  label: string;
  available: boolean;
  questionCount: number;
}

const LABELS: Record<string, string> = {
  physics: "Physics",
  chemistry: "Chemistry",
  biology: "Biology",
  mathematics: "Mathematics",
  computer: "Computer Science & Entrepreneurship",
  computertech: "Computer Science & Entrepreneurship (Tech)",
  english: "English",
  urdu: "Urdu",
  islamiat: "Islamiat",
  tarjuma: "Tarjuma-tul-Quran",
  "mutalea-quran": "مطالعہ قرآن حکیم",
  pakstudies: "Pakistan Studies",
};

/** Exam boards. Each board has its own patterns file, books and syllabus. */
export interface BoardInfo {
  id: string;
  name: string; // "Punjab Board"
  full: string; // "Punjab Board (PECTAA)"
  covers: string; // where the board's papers are used
  paperName: string; // the full paper card: "Board paper 2027"
  syllabus: string; // what decides the syllabus: "ALP 2026-27 (smart syllabus)"
}

export const BOARDS: BoardInfo[] = [
  { id: "punjab", name: "Punjab Board", full: "Punjab boards (all nine BISEs)", covers: "All Punjab boards: Lahore, Rawalpindi, Gujranwala, Multan, Faisalabad and others", paperName: "Board Model Paper 2027", syllabus: "ALP 2026-27 (smart syllabus)" },
  { id: "federal", name: "Federal Board", full: "Federal Board (FBISE), Islamabad", covers: "Islamabad, Gilgit-Baltistan, cantonment and garrison schools, and FBISE schools abroad", paperName: "FBISE model paper", syllabus: "FBISE Assessment Framework (summative SLOs)" },
  { id: "sindh", name: "Sindh Board", full: "Sindh boards (Uniform Examination Syllabus)", covers: "All Sindh boards: Karachi, Hyderabad, Sukkur, Larkana, Mirpurkhas and Shaheed Benazirabad", paperName: "Board Model Paper 2027", syllabus: "Sindh Textbook Board books and the Karachi Board 2026 paper pattern" },
  { id: "kpk", name: "KPK Board", full: "Khyber Pakhtunkhwa boards (BISE)", covers: "All KP boards: Peshawar, Mardan, Abbottabad, Swat, Kohat, Bannu, D.I.Khan and Malakand", paperName: "Board Model Paper 2027", syllabus: "Khyber Pakhtunkhwa Textbook Board (KPTBB) books and the KP boards' SSC and HSSC paper pattern" },
  { id: "balochistan", name: "Balochistan Board", full: "Balochistan Board (BBISE), Quetta", covers: "Balochistan Board of Intermediate & Secondary Education (BBISE), Quetta and other BISE boards of Balochistan", paperName: "Board Model Paper 2027", syllabus: "Balochistan Textbook Board (BTBB) books and the BBISE Quetta paper pattern" },
  { id: "pctb", name: "Punjab Textbook Board (PCTB)", full: "Punjab Curriculum & Textbook Board (PCTB) — classes 6, 7, 8", covers: "Class 6-8 papers on PCTB books. Class 8 also has the PECTAA board pattern", paperName: "PCTB term paper", syllabus: "PCTB middle-school textbooks (Single National Curriculum)" },
];

export function boardInfo(id: string): BoardInfo {
  return BOARDS.find((b) => b.id === id) ?? BOARDS[0];
}

/** Middle classes (6-8) have no examination board; they live under their own
 * "pctb" board (Punjab Curriculum & Textbook Board) with school term papers. */
export function isMiddle(cls: number): boolean {
  return cls >= 6 && cls <= 8;
}
/** The pctb board carries its own honest name and paper label, so these just
 * read the board; kept as helpers so callers stay class-aware if that changes. */
export function boardLabel(id: string): string {
  return boardInfo(id).name;
}
export function paperLabel(id: string): string {
  return boardInfo(id).paperName;
}

const PATTERNS: Record<string, BoardPattern[]> = {
  punjab: (patternsFile as { patterns: BoardPattern[] }).patterns,
  federal: (patternsFederal as unknown as { patterns: BoardPattern[] }).patterns,
  sindh: (patternsSindh as unknown as { patterns: BoardPattern[] }).patterns,
  pctb: (patternsMiddle as unknown as { patterns: BoardPattern[] }).patterns,
  kpk: (patternsKpk as unknown as { patterns: BoardPattern[] }).patterns,
  balochistan: (patternsBalochistan as unknown as { patterns: BoardPattern[] }).patterns,
};

export function listSubjects(): SubjectEntry[] {
  return Object.entries(PATTERNS).flatMap(([board, patterns]) =>
    patterns.map((p) => {
      const key = `${board}-${p.class}-${p.subject}`;
      const bank = getBank(key);
      return {
        key,
        board,
        cls: p.class,
        subject: p.subject,
        label: p.label ?? LABELS[p.subject] ?? p.subject,
        available: Boolean(bank),
        questionCount: bank ? bank.mcq.length + bank.short.length + bank.long.length : 0,
      };
    }),
  );
}

/** The bank without questions removed from the 2027 syllabus (rem): what papers, tests and counts use. */
const liveBank = (b: QuestionBank): QuestionBank =>
  b.mcq.some((q) => q.rem) || b.short.some((q) => q.rem) || b.long.some((q) => q.rem)
    ? { ...b, mcq: b.mcq.filter((q) => !q.rem), short: b.short.filter((q) => !q.rem), long: b.long.filter((q) => !q.rem) }
    : b;
const LIVE = new Map<string, QuestionBank>();

export function getBank(key: string): QuestionBank | null {
  const b = BANKS[key];
  if (!b) return null;
  if (!LIVE.has(key)) LIVE.set(key, liveBank(b));
  return LIVE.get(key)!;
}

/** The whole bank, including questions removed from the 2027 syllabus (only the question picker shows those). */
export function getFullBank(key: string): QuestionBank | null {
  return BANKS[key] ?? null;
}

/** Every question in every bank (MCQs, short questions and long-question parts), for the home-page figures. */
export function totalQuestions(): number {
  return Object.keys(BANKS).reduce((n, k) => { const b = getBank(k)!; return n + b.mcq.length + b.short.length + b.long.length; }, 0);
}

export function getPattern(subject: string, cls: number, board = "punjab"): BoardPattern | null {
  return (PATTERNS[board] ?? []).find((p) => p.subject === subject && p.class === cls) ?? null;
}

/** Index every question by id for quick lookup. */
export function indexBank(bank: QuestionBank): Map<string, { type: QuestionType; q: AnyQuestion }> {
  const m = new Map<string, { type: QuestionType; q: AnyQuestion }>();
  bank.mcq.forEach((q) => m.set(q.id, { type: "mcq", q }));
  bank.short.forEach((q) => m.set(q.id, { type: "short", q }));
  bank.long.forEach((q) => m.set(q.id, { type: "long", q }));
  return m;
}

/** Chapters that have at least one question of any type. */
export function chaptersInBank(bank: QuestionBank): number[] {
  const s = new Set<number>();
  [...bank.mcq, ...bank.short, ...bank.long].forEach((q) => s.add(q.ch));
  return [...s].sort((a, b) => a - b);
}
