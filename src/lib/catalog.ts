// Everything the app knows about one book: topics, textbook questions and board-paper questions,
// in one list of QItem so screens can filter and pick without caring where a question came from.
import topicsP9 from "@/data/topics-punjab-9-physics.json";
import topicsP6sci from "@/data/topics-pctb-6-science.json";
import topicsP6math from "@/data/topics-pctb-6-mathematics.json";
import topicsP6eng from "@/data/topics-pctb-6-english.json";
import topicsP6urd from "@/data/topics-pctb-6-urdu.json";
import topicsP7sci from "@/data/topics-pctb-7-science.json";
import topicsP7math from "@/data/topics-pctb-7-mathematics.json";
import topicsP7eng from "@/data/topics-pctb-7-english.json";
import topicsP7urd from "@/data/topics-pctb-7-urdu.json";
import topicsP8sci from "@/data/topics-pctb-8-science.json";
import topicsP8math from "@/data/topics-pctb-8-mathematics.json";
import topicsP8eng from "@/data/topics-pctb-8-english.json";
import topicsP8urd from "@/data/topics-pctb-8-urdu.json";
import urP8urd from "@/data/urdu/pctb-8-urdu.json";
import urP8eng from "@/data/urdu/pctb-8-english.json";
import urP8math from "@/data/urdu/pctb-8-mathematics.json";
import urP8sci from "@/data/urdu/pctb-8-science.json";
import urP7urd from "@/data/urdu/pctb-7-urdu.json";
import urP7eng from "@/data/urdu/pctb-7-english.json";
import urP7math from "@/data/urdu/pctb-7-mathematics.json";
import urP7sci from "@/data/urdu/pctb-7-science.json";
import urP6urd from "@/data/urdu/pctb-6-urdu.json";
import urP6eng from "@/data/urdu/pctb-6-english.json";
import urP6math from "@/data/urdu/pctb-6-mathematics.json";
import urP6sci from "@/data/urdu/pctb-6-science.json";
import oldP9 from "@/data/oldpapers-punjab-9-physics.json";
import topicsC9 from "@/data/topics-punjab-9-chemistry.json";
import oldC9 from "@/data/oldpapers-punjab-9-chemistry.json";
import topicsB9 from "@/data/topics-punjab-9-biology.json";
import oldB9 from "@/data/oldpapers-punjab-9-biology.json";
import topicsM9 from "@/data/topics-punjab-9-mathematics.json";
import oldM9 from "@/data/oldpapers-punjab-9-mathematics.json";
import topicsCS9 from "@/data/topics-punjab-9-computer.json";
import oldCS9 from "@/data/oldpapers-punjab-9-computer.json";
import topicsCST9 from "@/data/topics-punjab-9-computertech.json";
import urCST9 from "@/data/urdu/punjab-9-computertech.json";
import topicsP10 from "@/data/topics-punjab-10-physics.json";
import topicsP11 from "@/data/topics-punjab-11-physics.json";
import topicsP12 from "@/data/topics-punjab-12-physics.json";
import topicsM12 from "@/data/topics-punjab-12-mathematics.json";
import topicsC12 from "@/data/topics-punjab-12-chemistry.json";
import topicsB12 from "@/data/topics-punjab-12-biology.json";
import topicsCS12 from "@/data/topics-punjab-12-computer.json";
import topicsPS12 from "@/data/topics-punjab-12-pakstudies.json";
import urPS12 from "@/data/urdu/punjab-12-pakstudies.json";
import topicsM11 from "@/data/topics-punjab-11-mathematics.json";
import topicsB11 from "@/data/topics-punjab-11-biology.json";
import topicsC11 from "@/data/topics-punjab-11-chemistry.json";
import topicsCS11 from "@/data/topics-punjab-11-computer.json";
import topicsI11 from "@/data/topics-punjab-11-islamiat.json";
import topicsT11 from "@/data/topics-punjab-11-tarjuma.json";
import topicsT12 from "@/data/topics-punjab-12-tarjuma.json";
import topicsE11 from "@/data/topics-punjab-11-english.json";
import topicsE12 from "@/data/topics-punjab-12-english.json";
import topicsU12 from "@/data/topics-punjab-12-urdu.json";
import topicsU11 from "@/data/topics-punjab-11-urdu.json";
import oldP10 from "@/data/oldpapers-punjab-10-physics.json";
import urP9 from "@/data/urdu/punjab-9-physics.json";
import urC9 from "@/data/urdu/punjab-9-chemistry.json";
import urB9 from "@/data/urdu/punjab-9-biology.json";
import urM9 from "@/data/urdu/punjab-9-mathematics.json";
import urCS9 from "@/data/urdu/punjab-9-computer.json";
import urP10 from "@/data/urdu/punjab-10-physics.json";
import topicsC10 from "@/data/topics-punjab-10-chemistry.json";
import oldC10 from "@/data/oldpapers-punjab-10-chemistry.json";
import urC10 from "@/data/urdu/punjab-10-chemistry.json";
import topicsPS10 from "@/data/topics-punjab-10-pakstudies.json";
import oldPS10 from "@/data/oldpapers-punjab-10-pakstudies.json";
import urPS10 from "@/data/urdu/punjab-10-pakstudies.json";
import topicsM10 from "@/data/topics-punjab-10-mathematics.json";
import oldM10 from "@/data/oldpapers-punjab-10-mathematics.json";
import urM10 from "@/data/urdu/punjab-10-mathematics.json";
import topicsB10 from "@/data/topics-punjab-10-biology.json";
import oldB10 from "@/data/oldpapers-punjab-10-biology.json";
import urB10 from "@/data/urdu/punjab-10-biology.json";
import topicsCS10 from "@/data/topics-punjab-10-computer.json";
import urCS10 from "@/data/urdu/punjab-10-computer.json";
import topicsE9 from "@/data/topics-punjab-9-english.json";
import oldE9 from "@/data/oldpapers-punjab-9-english.json";
import topicsE10 from "@/data/topics-punjab-10-english.json";
import topicsU10 from "@/data/topics-punjab-10-urdu.json";
import topicsU9 from "@/data/topics-punjab-9-urdu.json";
import oldU9 from "@/data/oldpapers-punjab-9-urdu.json";
import topicsI9 from "@/data/topics-punjab-9-islamiat.json";
import oldI9 from "@/data/oldpapers-punjab-9-islamiat.json";
import topicsT9 from "@/data/topics-punjab-9-tarjuma.json";
import oldT9 from "@/data/oldpapers-punjab-9-tarjuma.json";
import topicsT10 from "@/data/topics-punjab-10-tarjuma.json";
import topicsF9C from "@/data/topics-federal-9-computer.json";
import topicsF9P from "@/data/topics-federal-9-physics.json";
import topicsF9M from "@/data/topics-federal-9-mathematics.json";
import topicsF9Ch from "@/data/topics-federal-9-chemistry.json";
import topicsF9B from "@/data/topics-federal-9-biology.json";
import topicsF9E from "@/data/topics-federal-9-english.json";
import topicsF9U from "@/data/topics-federal-9-urdu.json";
import topicsF9I from "@/data/topics-federal-9-islamiat.json";
import topicsF9Q from "@/data/topics-federal-9-tarjuma.json";
import topicsF12C from "@/data/topics-federal-12-computer.json";
import topicsF12P from "@/data/topics-federal-12-physics.json";
import topicsF12H from "@/data/topics-federal-12-chemistry.json";
import topicsF12B from "@/data/topics-federal-12-biology.json";
import topicsF12M from "@/data/topics-federal-12-mathematics.json";
import topicsF12S from "@/data/topics-federal-12-pakstudies.json";
import topicsF12Q from "@/data/topics-federal-12-tarjuma.json";
import topicsF12E from "@/data/topics-federal-12-english.json";
import topicsF11C from "@/data/topics-federal-11-computer.json";
import topicsF11P from "@/data/topics-federal-11-physics.json";
import topicsF11M from "@/data/topics-federal-11-mathematics.json";
import topicsF11H from "@/data/topics-federal-11-chemistry.json";
import topicsF11B from "@/data/topics-federal-11-biology.json";
import topicsF11E from "@/data/topics-federal-11-english.json";
import topicsF11I from "@/data/topics-federal-11-islamiat.json";
import topicsF11Q from "@/data/topics-federal-11-tarjuma.json";
import topicsF11U from "@/data/topics-federal-11-urdu.json";
import topicsF12U from "@/data/topics-federal-12-urdu.json";
import topicsF10C from "@/data/topics-federal-10-computer.json";
import topicsF10P from "@/data/topics-federal-10-physics.json";
import topicsF10H from "@/data/topics-federal-10-chemistry.json";
import topicsF10B from "@/data/topics-federal-10-biology.json";
import topicsF10M from "@/data/topics-federal-10-mathematics.json";
import topicsF10E from "@/data/topics-federal-10-english.json";
import topicsF10U from "@/data/topics-federal-10-urdu.json";
import topicsF10S from "@/data/topics-federal-10-pakstudies.json";
import topicsF10Q from "@/data/topics-federal-10-tarjuma.json";
import topicsSdPh9 from "@/data/topics-sindh-9-physics.json";
import topicsKpPh9 from "@/data/topics-kpk-9-physics.json";
import topicsKpPh10 from "@/data/topics-kpk-10-physics.json";
import topicsKpCh10 from "@/data/topics-kpk-10-chemistry.json";
import topicsKpBio10 from "@/data/topics-kpk-10-biology.json";
import topicsKpEng10 from "@/data/topics-kpk-10-english.json";
import topicsKpPs9 from "@/data/topics-kpk-9-pakstudies.json";
import topicsKpPs10 from "@/data/topics-kpk-10-pakstudies.json";
import topicsKpPh11 from "@/data/topics-kpk-11-physics.json";
import topicsKpCh11 from "@/data/topics-kpk-11-chemistry.json";
import topicsKpBio11 from "@/data/topics-kpk-11-biology.json";
import topicsKpM11 from "@/data/topics-kpk-11-mathematics.json";
import topicsKpCs11 from "@/data/topics-kpk-11-computer.json";
import topicsKpPh12 from "@/data/topics-kpk-12-physics.json";
import topicsKpCh12 from "@/data/topics-kpk-12-chemistry.json";
import topicsKpBio12 from "@/data/topics-kpk-12-biology.json";
import topicsKpM12 from "@/data/topics-kpk-12-mathematics.json";
import topicsKpCs12 from "@/data/topics-kpk-12-computer.json";
import topicsKpEn11 from "@/data/topics-kpk-11-english.json";
import topicsKpUr11 from "@/data/topics-kpk-11-urdu.json";
import topicsKpIsl11 from "@/data/topics-kpk-11-islamiat.json";
import topicsKpEn12 from "@/data/topics-kpk-12-english.json";
import topicsKpUr12 from "@/data/topics-kpk-12-urdu.json";
import topicsKpPs12 from "@/data/topics-kpk-12-pakstudies.json";
import urKpPs12 from "@/data/urdu/kpk-12-pakstudies.json";
import topicsKpCh9 from "@/data/topics-kpk-9-chemistry.json";
import topicsKpBio9 from "@/data/topics-kpk-9-biology.json";
import topicsKpMath9 from "@/data/topics-kpk-9-mathematics.json";
import topicsKpEn9 from "@/data/topics-kpk-9-english.json";
import topicsKpUr9 from "@/data/topics-kpk-9-urdu.json";
import topicsKpMq9 from "@/data/topics-kpk-9-mutalea-quran.json";
import topicsKpMath10 from "@/data/topics-kpk-10-mathematics.json";
import topicsKpCs9 from "@/data/topics-kpk-9-computer.json";
import topicsKpCs10 from "@/data/topics-kpk-10-computer.json";
import topicsKpUr10 from "@/data/topics-kpk-10-urdu.json";
import topicsKpIsl9 from "@/data/topics-kpk-9-islamiat.json";
import topicsKpIsl10 from "@/data/topics-kpk-10-islamiat.json";
import topicsKpMq10 from "@/data/topics-kpk-10-mutalea-quran.json";
import topicsBqPh9 from "@/data/topics-balochistan-9-physics.json";
import topicsBqMath9 from "@/data/topics-balochistan-9-mathematics.json";
import topicsBqChem9 from "@/data/topics-balochistan-9-chemistry.json";
import topicsBqBio9 from "@/data/topics-balochistan-9-biology.json";
import topicsBqCs9 from "@/data/topics-balochistan-9-computer.json";
import topicsBqIsl9 from "@/data/topics-balochistan-9-islamiat.json";
import topicsBqUrdu9 from "@/data/topics-balochistan-9-urdu.json";
import topicsBqPs9 from "@/data/topics-balochistan-9-pakstudies.json";
import topicsBqEng9 from "@/data/topics-balochistan-9-english.json";
import topicsBqChem10 from "@/data/topics-balochistan-10-chemistry.json";
import topicsBqPs10 from "@/data/topics-balochistan-10-pakstudies.json";
import topicsBqIsl10 from "@/data/topics-balochistan-10-islamiat.json";
import topicsBqEng10 from "@/data/topics-balochistan-10-english.json";
import topicsBqPhys10 from "@/data/topics-balochistan-10-physics.json";
import topicsBqBio10 from "@/data/topics-balochistan-10-biology.json";
import topicsBqMath10 from "@/data/topics-balochistan-10-mathematics.json";
import topicsBqCs10 from "@/data/topics-balochistan-10-computer.json";
import topicsBqUrdu10 from "@/data/topics-balochistan-10-urdu.json";
import topicsBqBio11 from "@/data/topics-balochistan-11-biology.json";
import topicsBqMath11 from "@/data/topics-balochistan-11-mathematics.json";
import topicsBqEng11 from "@/data/topics-balochistan-11-english.json";
import topicsBqIsl11 from "@/data/topics-balochistan-11-islamiat.json";
import topicsBqPhys11 from "@/data/topics-balochistan-11-physics.json";
import topicsBqUrdu11 from "@/data/topics-balochistan-11-urdu.json";
import topicsBqBio12 from "@/data/topics-balochistan-12-biology.json";
import topicsBqChem12 from "@/data/topics-balochistan-12-chemistry.json";
import topicsBqPhys12 from "@/data/topics-balochistan-12-physics.json";
import topicsBqEng12 from "@/data/topics-balochistan-12-english.json";
import topicsBqUrdu12 from "@/data/topics-balochistan-12-urdu.json";
import topicsBqChem11 from "@/data/topics-balochistan-11-chemistry.json";
import topicsBqCs11 from "@/data/topics-balochistan-11-computer.json";
import topicsBqMath12 from "@/data/topics-balochistan-12-mathematics.json";
import topicsBqCs12 from "@/data/topics-balochistan-12-computer.json";
import topicsBqPs12 from "@/data/topics-balochistan-12-pakstudies.json";
import urBqPs12 from "@/data/urdu/balochistan-12-pakstudies.json";
import topicsSdCh9 from "@/data/topics-sindh-9-chemistry.json";
import topicsSdBio9 from "@/data/topics-sindh-9-biology.json";
import topicsSdM9 from "@/data/topics-sindh-9-mathematics.json";
import topicsSdCs9 from "@/data/topics-sindh-9-computer.json";
import topicsSdEn9 from "@/data/topics-sindh-9-english.json";
import topicsSdUr9 from "@/data/topics-sindh-9-urdu.json";
import topicsSdIs9 from "@/data/topics-sindh-9-islamiat.json";
import topicsSdPh10 from "@/data/topics-sindh-10-physics.json";
import topicsSdCh10 from "@/data/topics-sindh-10-chemistry.json";
import topicsSdBio10 from "@/data/topics-sindh-10-biology.json";
import topicsSdM10 from "@/data/topics-sindh-10-mathematics.json";
import topicsSdCs10 from "@/data/topics-sindh-10-computer.json";
import topicsSdPs10 from "@/data/topics-sindh-10-pakstudies.json";
import topicsSdEn10 from "@/data/topics-sindh-10-english.json";
import topicsSdUr10 from "@/data/topics-sindh-10-urdu.json";
import topicsSdPh11 from "@/data/topics-sindh-11-physics.json";
import topicsSdCh11 from "@/data/topics-sindh-11-chemistry.json";
import topicsSdM11 from "@/data/topics-sindh-11-mathematics.json";
import topicsSdBio11 from "@/data/topics-sindh-11-biology.json";
import topicsSdCs11 from "@/data/topics-sindh-11-computer.json";
import topicsSdEn11 from "@/data/topics-sindh-11-english.json";
import topicsSdIs11 from "@/data/topics-sindh-11-islamiat.json";
import topicsSdUr11 from "@/data/topics-sindh-11-urdu.json";
import topicsSdPh12 from "@/data/topics-sindh-12-physics.json";
import topicsSdCh12 from "@/data/topics-sindh-12-chemistry.json";
import topicsSdBio12 from "@/data/topics-sindh-12-biology.json";
import topicsSdM12 from "@/data/topics-sindh-12-mathematics.json";
import topicsSdCs12 from "@/data/topics-sindh-12-computer.json";
import topicsSdEn12 from "@/data/topics-sindh-12-english.json";
import topicsSdUr12 from "@/data/topics-sindh-12-urdu.json";
import topicsSdPs12 from "@/data/topics-sindh-12-pakstudies.json";
import urSdPs12 from "@/data/urdu/sindh-12-pakstudies.json";
import urSdUr12 from "@/data/urdu/sindh-12-urdu.json";
import urSdEn12 from "@/data/urdu/sindh-12-english.json";
import urSdCs12 from "@/data/urdu/sindh-12-computer.json";
import urSdM12 from "@/data/urdu/sindh-12-mathematics.json";
import urSdBio12 from "@/data/urdu/sindh-12-biology.json";
import urSdCh12 from "@/data/urdu/sindh-12-chemistry.json";
import urSdPh12 from "@/data/urdu/sindh-12-physics.json";
import urSdUr11 from "@/data/urdu/sindh-11-urdu.json";
import urSdIs11 from "@/data/urdu/sindh-11-islamiat.json";
import urSdEn11 from "@/data/urdu/sindh-11-english.json";
import urSdCs11 from "@/data/urdu/sindh-11-computer.json";
import urSdBio11 from "@/data/urdu/sindh-11-biology.json";
import urSdM11 from "@/data/urdu/sindh-11-mathematics.json";
import urSdCh11 from "@/data/urdu/sindh-11-chemistry.json";
import urSdPh11 from "@/data/urdu/sindh-11-physics.json";
import urSdUr10 from "@/data/urdu/sindh-10-urdu.json";
import urSdEn10 from "@/data/urdu/sindh-10-english.json";
import urSdPs10 from "@/data/urdu/sindh-10-pakstudies.json";
import urSdCs10 from "@/data/urdu/sindh-10-computer.json";
import urSdM10 from "@/data/urdu/sindh-10-mathematics.json";
import urSdBio10 from "@/data/urdu/sindh-10-biology.json";
import urSdCh10 from "@/data/urdu/sindh-10-chemistry.json";
import urSdPh10 from "@/data/urdu/sindh-10-physics.json";
import urSdIs9 from "@/data/urdu/sindh-9-islamiat.json";
import urSdUr9 from "@/data/urdu/sindh-9-urdu.json";
import urSdEn9 from "@/data/urdu/sindh-9-english.json";
import urSdCs9 from "@/data/urdu/sindh-9-computer.json";
import urSdM9 from "@/data/urdu/sindh-9-mathematics.json";
import urSdBio9 from "@/data/urdu/sindh-9-biology.json";
import urSdCh9 from "@/data/urdu/sindh-9-chemistry.json";
import urSdPh9 from "@/data/urdu/sindh-9-physics.json";
import urKpPh9 from "@/data/urdu/kpk-9-physics.json";
import urKpPh10 from "@/data/urdu/kpk-10-physics.json";
import urKpCh10 from "@/data/urdu/kpk-10-chemistry.json";
import urKpBio10 from "@/data/urdu/kpk-10-biology.json";
import urKpPs9 from "@/data/urdu/kpk-9-pakstudies.json";
import urKpPs10 from "@/data/urdu/kpk-10-pakstudies.json";
import urKpCh9 from "@/data/urdu/kpk-9-chemistry.json";
import urKpBio9 from "@/data/urdu/kpk-9-biology.json";
import urKpMath9 from "@/data/urdu/kpk-9-mathematics.json";
import urKpEn9 from "@/data/urdu/kpk-9-english.json";
import urKpUr9 from "@/data/urdu/kpk-9-urdu.json";
import urKpMq9 from "@/data/urdu/kpk-9-mutalea-quran.json";
import urKpMath10 from "@/data/urdu/kpk-10-mathematics.json";
import urBqPh9 from "@/data/urdu/balochistan-9-physics.json";
import urBqMath9 from "@/data/urdu/balochistan-9-mathematics.json";
import urBqChem9 from "@/data/urdu/balochistan-9-chemistry.json";
import urBqBio9 from "@/data/urdu/balochistan-9-biology.json";
import urBqCs9 from "@/data/urdu/balochistan-9-computer.json";
import urBqPs9 from "@/data/urdu/balochistan-9-pakstudies.json";
import urBqChem10 from "@/data/urdu/balochistan-10-chemistry.json";
import urBqPs10 from "@/data/urdu/balochistan-10-pakstudies.json";
import urBqPhys10 from "@/data/urdu/balochistan-10-physics.json";
import urBqBio10 from "@/data/urdu/balochistan-10-biology.json";
import urBqMath10 from "@/data/urdu/balochistan-10-mathematics.json";
import { getBank, getFullBank } from "./bank";
import type { OldPaper, QItem, QuestionBank, QuestionType, Topic } from "./types";

interface Sources {
  topics: Record<string, Topic[]>;
  oldPapers: OldPaper[];
  urdu: Record<string, string>; // English question/option text -> Urdu
}

const SOURCES: Record<string, Sources> = {
  "punjab-9-physics": {
    topics: (topicsP9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldP9 as { papers: OldPaper[] }).papers,
    urdu: urP9 as Record<string, string>,
  },
  "pctb-6-science": {
    topics: (topicsP6sci as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP6sci as Record<string, string>,
  },
  "pctb-6-mathematics": {
    topics: (topicsP6math as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP6math as Record<string, string>,
  },
  "pctb-6-english": {
    topics: (topicsP6eng as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP6eng as Record<string, string>,
  },
  "pctb-6-urdu": {
    topics: (topicsP6urd as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP6urd as Record<string, string>,
  },
  "pctb-7-science": {
    topics: (topicsP7sci as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP7sci as Record<string, string>,
  },
  "pctb-7-mathematics": {
    topics: (topicsP7math as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP7math as Record<string, string>,
  },
  "pctb-7-english": {
    topics: (topicsP7eng as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP7eng as Record<string, string>,
  },
  "pctb-7-urdu": {
    topics: (topicsP7urd as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP7urd as Record<string, string>,
  },
  "pctb-8-science": {
    topics: (topicsP8sci as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP8sci as Record<string, string>,
  },
  "pctb-8-mathematics": {
    topics: (topicsP8math as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP8math as Record<string, string>,
  },
  "pctb-8-english": {
    topics: (topicsP8eng as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP8eng as Record<string, string>,
  },
  "pctb-8-urdu": {
    topics: (topicsP8urd as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urP8urd as Record<string, string>,
  },
  "punjab-9-chemistry": {
    topics: (topicsC9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldC9 as unknown as { papers: OldPaper[] }).papers,
    urdu: urC9 as Record<string, string>,
  },
  "punjab-9-biology": {
    topics: (topicsB9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldB9 as unknown as { papers: OldPaper[] }).papers,
    urdu: urB9 as Record<string, string>,
  },
  "punjab-9-mathematics": {
    topics: (topicsM9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldM9 as unknown as { papers: OldPaper[] }).papers,
    urdu: urM9 as Record<string, string>,
  },
  "punjab-9-computer": {
    topics: (topicsCS9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldCS9 as unknown as { papers: OldPaper[] }).papers,
    urdu: urCS9 as Record<string, string>,
  },
  "punjab-9-computertech": {
    topics: (topicsCST9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urCST9 as Record<string, string>,
  },
  "punjab-10-physics": {
    topics: (topicsP10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldP10 as unknown as { papers: OldPaper[] }).papers,
    urdu: urP10 as Record<string, string>,
  },
  "punjab-10-chemistry": {
    topics: (topicsC10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldC10 as unknown as { papers: OldPaper[] }).papers,
    urdu: urC10 as Record<string, string>,
  },
  "punjab-10-pakstudies": {
    topics: (topicsPS10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldPS10 as unknown as { papers: OldPaper[] }).papers,
    urdu: urPS10 as Record<string, string>,
  },
  "punjab-10-mathematics": {
    topics: (topicsM10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldM10 as unknown as { papers: OldPaper[] }).papers,
    urdu: urM10 as Record<string, string>,
  },
  "punjab-10-biology": {
    topics: (topicsB10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldB10 as unknown as { papers: OldPaper[] }).papers,
    urdu: urB10 as Record<string, string>,
  },
  // new book in 2026-27: no board papers yet
  "punjab-10-computer": {
    topics: (topicsCS10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urCS10 as Record<string, string>,
  },
  // English papers print in English only, so they need no Urdu
  "punjab-9-english": {
    topics: (topicsE9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldE9 as unknown as { papers: OldPaper[] }).papers,
    urdu: {},
  },
  // the Urdu paper is written in Urdu: it prints right to left, with no translation table
  "punjab-9-urdu": {
    topics: (topicsU9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldU9 as unknown as { papers: OldPaper[] }).papers,
    urdu: {},
  },
  // Islamiat is written in Urdu too (task paper, printed right to left)
  "punjab-9-islamiat": {
    topics: (topicsI9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldI9 as unknown as { papers: OldPaper[] }).papers,
    urdu: {},
  },
  "punjab-9-tarjuma": {
    topics: (topicsT9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: (oldT9 as unknown as { papers: OldPaper[] }).papers,
    urdu: {},
  },
  // new book in 2026-27: no board papers yet
  "punjab-10-english": {
    topics: (topicsE10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Class 12 (2nd year): new PECTAA book 2026, English medium; chapters 13-21
  "punjab-12-physics": {
    topics: (topicsP12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-12-mathematics": {
    topics: (topicsM12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-12-chemistry": {
    topics: (topicsC12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-12-biology": {
    topics: (topicsB12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-12-computer": {
    topics: (topicsCS12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Pakistan Studies 12: Urdu medium book, prints in Urdu or English
  "punjab-12-pakstudies": {
    topics: (topicsPS12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urPS12 as Record<string, string>,
  },
  // Class 11 (1st year): new PECTAA book 2025, English medium; old papers not collected yet
  "punjab-11-physics": {
    topics: (topicsP11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-11-mathematics": {
    topics: (topicsM11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-11-biology": {
    topics: (topicsB11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-11-chemistry": {
    topics: (topicsC11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-11-computer": {
    topics: (topicsCS11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Islamiat 11: task paper printed in Urdu, like Islamiat 9
  "punjab-11-islamiat": {
    topics: (topicsI11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Urdu 11: task paper printed in Urdu (ALP 1239 model paper)
  "punjab-11-urdu": {
    topics: (topicsU11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Urdu 12: task paper printed in Urdu (ALP 1258 model paper); no old papers collected yet
  "punjab-12-urdu": {
    topics: (topicsU12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // English 12: task paper (ALP 1258 model paper); no old papers collected yet
  "federal-12-computer": {
    topics: (topicsF12C as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-physics": {
    topics: (topicsF12P as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-chemistry": {
    topics: (topicsF12H as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-biology": {
    topics: (topicsF12B as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-mathematics": {
    topics: (topicsF12M as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-pakstudies": {
    topics: (topicsF12S as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-tarjuma": {
    topics: (topicsF12Q as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-english": {
    topics: (topicsF12E as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-computer": {
    topics: (topicsF11C as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-physics": {
    topics: (topicsF11P as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-mathematics": {
    topics: (topicsF11M as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-chemistry": {
    topics: (topicsF11H as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-biology": {
    topics: (topicsF11B as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-english": {
    topics: (topicsF11E as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-islamiat": {
    topics: (topicsF11I as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-tarjuma": {
    topics: (topicsF11Q as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-11-urdu": {
    topics: (topicsF11U as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-12-urdu": {
    topics: (topicsF12U as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-computer": {
    topics: (topicsF10C as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-physics": {
    topics: (topicsF10P as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-chemistry": {
    topics: (topicsF10H as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-biology": {
    topics: (topicsF10B as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-mathematics": {
    topics: (topicsF10M as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-english": {
    topics: (topicsF10E as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-urdu": {
    topics: (topicsF10U as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-pakstudies": {
    topics: (topicsF10S as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-10-tarjuma": {
    topics: (topicsF10Q as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "sindh-9-physics": {
    topics: (topicsSdPh9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPh9 as Record<string, string>,
  },
  "kpk-9-physics": {
    topics: (topicsKpPh9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpPh9 as Record<string, string>,
  },
  "kpk-10-physics": {
    topics: (topicsKpPh10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpPh10 as Record<string, string>,
  },
  "kpk-10-chemistry": {
    topics: (topicsKpCh10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpCh10 as Record<string, string>,
  },
  "kpk-10-biology": {
    topics: (topicsKpBio10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpBio10 as Record<string, string>,
  },
  "kpk-10-english": {
    topics: (topicsKpEng10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-9-pakstudies": {
    topics: (topicsKpPs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpPs9 as Record<string, string>,
  },
  "kpk-10-pakstudies": {
    topics: (topicsKpPs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpPs10 as Record<string, string>,
  },
  "kpk-11-physics": {
    topics: (topicsKpPh11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-chemistry": {
    topics: (topicsKpCh11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-biology": {
    topics: (topicsKpBio11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-mathematics": {
    topics: (topicsKpM11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-computer": {
    topics: (topicsKpCs11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-physics": {
    topics: (topicsKpPh12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-chemistry": {
    topics: (topicsKpCh12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-biology": {
    topics: (topicsKpBio12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-mathematics": {
    topics: (topicsKpM12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-computer": {
    topics: (topicsKpCs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-english": {
    topics: (topicsKpEn11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-urdu": {
    topics: (topicsKpUr11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-11-islamiat": {
    topics: (topicsKpIsl11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-english": {
    topics: (topicsKpEn12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-urdu": {
    topics: (topicsKpUr12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-12-pakstudies": {
    topics: (topicsKpPs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpPs12 as Record<string, string>,
  },
  "kpk-9-chemistry": {
    topics: (topicsKpCh9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpCh9 as Record<string, string>,
  },
  "kpk-9-biology": {
    topics: (topicsKpBio9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpBio9 as Record<string, string>,
  },
  "kpk-9-mathematics": {
    topics: (topicsKpMath9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpMath9 as Record<string, string>,
  },
  "kpk-9-english": {
    topics: (topicsKpEn9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpEn9 as Record<string, string>,
  },
  "kpk-9-urdu": {
    topics: (topicsKpUr9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpUr9 as Record<string, string>,
  },
  "kpk-9-mutalea-quran": {
    topics: (topicsKpMq9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpMq9 as Record<string, string>,
  },
  "kpk-10-mathematics": {
    topics: (topicsKpMath10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urKpMath10 as Record<string, string>,
  },
  "kpk-9-computer": {
    topics: (topicsKpCs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-10-computer": {
    topics: (topicsKpCs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-10-urdu": {
    topics: (topicsKpUr10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-9-islamiat": {
    topics: (topicsKpIsl9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-10-islamiat": {
    topics: (topicsKpIsl10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "kpk-10-mutalea-quran": {
    topics: (topicsKpMq10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-9-physics": {
    topics: (topicsBqPh9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqPh9 as Record<string, string>,
  },
  "balochistan-9-mathematics": {
    topics: (topicsBqMath9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqMath9 as Record<string, string>,
  },
  "balochistan-9-chemistry": {
    topics: (topicsBqChem9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqChem9 as Record<string, string>,
  },
  "balochistan-9-biology": {
    topics: (topicsBqBio9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqBio9 as Record<string, string>,
  },
  "balochistan-9-computer": {
    topics: (topicsBqCs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqCs9 as Record<string, string>,
  },
  "balochistan-9-islamiat": {
    topics: (topicsBqIsl9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-9-urdu": {
    topics: (topicsBqUrdu9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-9-pakstudies": {
    topics: (topicsBqPs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqPs9 as Record<string, string>,
  },
  "balochistan-9-english": {
    topics: (topicsBqEng9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-10-chemistry": {
    topics: (topicsBqChem10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqChem10 as Record<string, string>,
  },
  "balochistan-10-pakstudies": {
    topics: (topicsBqPs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqPs10 as Record<string, string>,
  },
  "balochistan-10-islamiat": {
    topics: (topicsBqIsl10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-10-english": {
    topics: (topicsBqEng10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-10-physics": {
    topics: (topicsBqPhys10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqPhys10 as Record<string, string>,
  },
  "balochistan-10-biology": {
    topics: (topicsBqBio10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqBio10 as Record<string, string>,
  },
  "balochistan-10-mathematics": {
    topics: (topicsBqMath10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqMath10 as Record<string, string>,
  },
  "balochistan-10-computer": {
    topics: (topicsBqCs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-10-urdu": {
    topics: (topicsBqUrdu10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-biology": {
    topics: (topicsBqBio11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-mathematics": {
    topics: (topicsBqMath11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-english": {
    topics: (topicsBqEng11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-islamiat": {
    topics: (topicsBqIsl11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-physics": {
    topics: (topicsBqPhys11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-urdu": {
    topics: (topicsBqUrdu11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-biology": {
    topics: (topicsBqBio12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-chemistry": {
    topics: (topicsBqChem12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-physics": {
    topics: (topicsBqPhys12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-english": {
    topics: (topicsBqEng12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-urdu": {
    topics: (topicsBqUrdu12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-11-computer": {
    topics: (topicsBqCs11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-mathematics": {
    topics: (topicsBqMath12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-computer": {
    topics: (topicsBqCs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "balochistan-12-pakstudies": {
    topics: (topicsBqPs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urBqPs12 as Record<string, string>,
  },
  "balochistan-11-chemistry": {
    topics: (topicsBqChem11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "sindh-9-chemistry": {
    topics: (topicsSdCh9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCh9 as Record<string, string>,
  },
  "sindh-9-biology": {
    topics: (topicsSdBio9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdBio9 as Record<string, string>,
  },
  "sindh-9-mathematics": {
    topics: (topicsSdM9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdM9 as Record<string, string>,
  },
  "sindh-9-computer": {
    topics: (topicsSdCs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCs9 as Record<string, string>,
  },
  "sindh-9-english": {
    topics: (topicsSdEn9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdEn9 as Record<string, string>,
  },
  "sindh-9-urdu": {
    topics: (topicsSdUr9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdUr9 as Record<string, string>,
  },
  "sindh-9-islamiat": {
    topics: (topicsSdIs9 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdIs9 as Record<string, string>,
  },
  "sindh-10-physics": {
    topics: (topicsSdPh10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPh10 as Record<string, string>,
  },
  "sindh-10-chemistry": {
    topics: (topicsSdCh10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCh10 as Record<string, string>,
  },
  "sindh-10-biology": {
    topics: (topicsSdBio10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdBio10 as Record<string, string>,
  },
  "sindh-10-mathematics": {
    topics: (topicsSdM10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdM10 as Record<string, string>,
  },
  "sindh-10-computer": {
    topics: (topicsSdCs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCs10 as Record<string, string>,
  },
  "sindh-10-pakstudies": {
    topics: (topicsSdPs10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPs10 as Record<string, string>,
  },
  "sindh-10-english": {
    topics: (topicsSdEn10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdEn10 as Record<string, string>,
  },
  "sindh-10-urdu": {
    topics: (topicsSdUr10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdUr10 as Record<string, string>,
  },
  "sindh-11-physics": {
    topics: (topicsSdPh11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPh11 as Record<string, string>,
  },
  "sindh-11-chemistry": {
    topics: (topicsSdCh11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCh11 as Record<string, string>,
  },
  "sindh-11-mathematics": {
    topics: (topicsSdM11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdM11 as Record<string, string>,
  },
  "sindh-11-biology": {
    topics: (topicsSdBio11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdBio11 as Record<string, string>,
  },
  "sindh-11-computer": {
    topics: (topicsSdCs11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCs11 as Record<string, string>,
  },
  "sindh-11-english": {
    topics: (topicsSdEn11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdEn11 as Record<string, string>,
  },
  "sindh-11-islamiat": {
    topics: (topicsSdIs11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdIs11 as Record<string, string>,
  },
  "sindh-11-urdu": {
    topics: (topicsSdUr11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdUr11 as Record<string, string>,
  },
  "sindh-12-physics": {
    topics: (topicsSdPh12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPh12 as Record<string, string>,
  },
  "sindh-12-chemistry": {
    topics: (topicsSdCh12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCh12 as Record<string, string>,
  },
  "sindh-12-biology": {
    topics: (topicsSdBio12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdBio12 as Record<string, string>,
  },
  "sindh-12-mathematics": {
    topics: (topicsSdM12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdM12 as Record<string, string>,
  },
  "sindh-12-computer": {
    topics: (topicsSdCs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdCs12 as Record<string, string>,
  },
  "sindh-12-english": {
    topics: (topicsSdEn12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdEn12 as Record<string, string>,
  },
  "sindh-12-urdu": {
    topics: (topicsSdUr12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdUr12 as Record<string, string>,
  },
  "sindh-12-pakstudies": {
    topics: (topicsSdPs12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: urSdPs12 as Record<string, string>,
  },
  "federal-9-tarjuma": {
    topics: (topicsF9Q as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-islamiat": {
    topics: (topicsF9I as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-urdu": {
    topics: (topicsF9U as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-english": {
    topics: (topicsF9E as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-biology": {
    topics: (topicsF9B as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-chemistry": {
    topics: (topicsF9Ch as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-mathematics": {
    topics: (topicsF9M as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-physics": {
    topics: (topicsF9P as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "federal-9-computer": {
    topics: (topicsF9C as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-12-english": {
    topics: (topicsE12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // English 11: task paper (ALP 1239 model paper); no old papers collected yet
  "punjab-11-english": {
    topics: (topicsE11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Tarjuma-tul-Quran 12: task paper printed in Urdu (17 surahs); no old papers collected yet
  "punjab-12-tarjuma": {
    topics: (topicsT12 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // Tarjuma-tul-Quran 11: task paper printed in Urdu; no old papers collected yet
  "punjab-11-tarjuma": {
    topics: (topicsT11 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  "punjab-10-urdu": {
    topics: (topicsU10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
  // no old papers collected yet
  "punjab-10-tarjuma": {
    topics: (topicsT10 as { chapters: Record<string, Topic[]> }).chapters,
    oldPapers: [],
    urdu: {},
  },
};

export interface Catalog {
  key: string;
  bank: QuestionBank;
  topics: Record<number, Topic[]>;
  oldPapers: OldPaper[];
  urdu: Record<string, string>;
  items: QItem[]; // bank questions + every board question
  byId: Map<string, QItem>;
}

/** "2026" or "2022–2025": the years the old papers cover. */
export function yearsLabel(papers: OldPaper[]): string {
  const ys = papers.map((p) => p.year);
  if (!ys.length) return "";
  const lo = Math.min(...ys), hi = Math.max(...ys);
  return lo === hi ? `${lo}` : `${lo}–${hi}`;
}

/** Board codes used in old-paper ids ("2026-LHR-G1", "2026L-G1") → the board's city name. */
const PAPER_BOARDS: Record<string, string> = {
  L: "Lahore", LHR: "Lahore",
  G: "Gujranwala", GUJ: "Gujranwala",
  F: "Faisalabad", FSD: "Faisalabad",
  M: "Multan", MUL: "Multan",
  SW: "Sahiwal", SWL: "Sahiwal", SAH: "Sahiwal",
  SG: "Sargodha", SGD: "Sargodha",
  RWP: "Rawalpindi",
  DGK: "DG Khan",
  BWP: "Bahawalpur",
};

/**
 * "2026 Lahore, Group I". Ids come as "2025-G1", "2026-LHR-G1" or "2026L-G1"; when the id carries no
 * board code, the paper's own board ("BISE Lahore") can be passed in.
 */
export function paperLabel(pid: string, board?: string): string {
  const m = /^(\d{4})([A-Z]*)-(?:([A-Z]+)-)?G([12])/.exec(pid);
  if (!m) return pid;
  const [, year, codeA, codeB, g] = m;
  const code = codeA || codeB || "";
  const city = PAPER_BOARDS[code] ?? (board ? board.replace(/^BISE\s+/i, "").replace("Dera Ghazi Khan", "DG Khan") : "");
  const group = g === "1" ? "Group I" : "Group II";
  return city ? `${year} ${city}, ${group}` : `${year} ${group}`;
}

export function getCatalog(key: string): Catalog | null {
  const bank = getBank(key);
  const full = getFullBank(key);
  const src = SOURCES[key];
  if (!bank || !full || !src) return null;
  const items: QItem[] = [];
  // questions removed from the 2027 syllabus stay in the picker, marked "Not in 2027" (st "rem"); catalog.bank leaves them out
  const st = (q: { rem?: boolean }) => (q.rem ? { st: "rem" as const } : {});
  for (const q of full.mcq) items.push({ ...q, type: "mcq", source: "bank", ...st(q) });
  for (const q of full.short) items.push({ ...q, type: "short", source: "bank", marks: 2, ...st(q) });
  for (const q of full.long) items.push({ ...q, type: "long", source: "bank", ...st(q) });
  // board long parts take the current marks for their part (old papers sometimes gave (a) 4 + (b) 5);
  // the old paper itself still prints its own marks (see oldPaperToPaper)
  const partMarks: Record<string, number> = {};
  for (const q of bank.long) partMarks[q.part] ??= q.marks;
  // a subject with whole long questions only (Pakistan Studies) has no part (b): old long questions are part (a) too
  const single = bank.long.length > 0 && !bank.long.some((q) => q.part === "b");
  const partOf = (p?: string) => (single || p === "a" ? "a" : "b");
  for (const p of src.oldPapers)
    for (const it of p.items)
      items.push({
        id: it.id,
        type: it.type,
        source: "board",
        ch: it.ch,
        sec: it.sec,
        q: it.q,
        o: it.o,
        a: it.a,
        st: it.st,
        key: it.key,
        asked: it.asked,
        papers: it.papers,
        marks: it.type === "short" ? 2 : it.type === "long" ? partMarks[partOf(it.part)] ?? it.marks : it.marks,
        part: it.type === "long" ? partOf(it.part) : undefined,
        kind: it.kind,
        title: it.title,
        qs: it.qs,
      });
  const topics: Record<number, Topic[]> = {};
  for (const [c, t] of Object.entries(src.topics)) topics[Number(c)] = t;
  return { key, bank, topics, oldPapers: src.oldPapers, urdu: src.urdu, items, byId: new Map(items.map((i) => [i.id, i])) };
}

// Subjects whose whole bank is the book's end-of-chapter exercise (so an "Exercise" paper is just
// all of these questions). Pakistan Studies papers are set only from the book exercise.
const EXERCISE_SUBJECTS = new Set(["punjab-10-pakstudies", "punjab-12-pakstudies", "sindh-10-pakstudies"]);
export const isExerciseSubject = (key: string) => EXERCISE_SUBJECTS.has(key);
/** The subject's bank includes the book's end-of-chapter exercise (whole bank, or marked ex alongside other textbook questions). */
export const hasExercise = (cat: Catalog) => isExerciseSubject(cat.key) || cat.items.some((i) => i.ex);

export const topicKey = (ch: number, sec: string) => `${ch}|${sec}`;

/** Label shown next to anything outside the 2027 syllabus. */
export const NOT_2027 = "Not in 2027";

/** Label for a question from a unit that the ALP 2026-27 removes in full (e.g. Computer 9 unit 2). */
export const NOT_ALP_2027 = "Not in ALP 2027";

/** Every topic of the book, removed ones included. */
export function allTopicKeys(cat: Catalog): Set<string> {
  const out = new Set<string>();
  for (const [ch, list] of Object.entries(cat.topics)) for (const t of list) out.add(topicKey(Number(ch), t.sec));
  return out;
}

/** The ALP 2026-27 removes every topic of this chapter. */
export const wholeChapterRemoved = (cat: Catalog, ch: number | null) => {
  const list = cat.topics[ch ?? 0];
  return !!list?.length && list.every((t) => t.removed);
};

/** Every topic that is in the 2027 syllabus. */
export function liveTopicKeys(cat: Catalog): Set<string> {
  const out = new Set<string>();
  for (const [ch, list] of Object.entries(cat.topics)) for (const t of list) if (!t.removed) out.add(topicKey(Number(ch), t.sec));
  return out;
}

/**
 * Questions available for the chosen topics, for one question type.
 * Board questions are merged by concept: one entry per concept (the most recent wording),
 * carrying how many papers asked it. Board questions on topics removed from the syllabus appear
 * only when the teacher picked that topic; questions from the old book only are never offered.
 * A textbook question removed from the 2027 syllabus (an exercise item the ALP leaves out) is offered
 * only with withRemoved (the question picker, where it is marked "Not in 2027") or when its own topic
 * is a removed topic that the teacher picked.
 */
export function poolFor(cat: Catalog, topicKeys: Set<string>, type: QuestionType, withRemoved = false): QItem[] {
  const inTopics = (i: QItem) => i.ch !== null && i.sec !== null && topicKeys.has(topicKey(i.ch, i.sec));
  const removedTopic = (i: QItem) => !!cat.topics[i.ch ?? 0]?.find((t) => t.sec === i.sec)?.removed;
  const bank = cat.items.filter((i) => i.source === "bank" && i.type === type && inTopics(i) && (i.st !== "rem" || withRemoved || removedTopic(i)));
  const seen = new Set<string>();
  const board: QItem[] = [];
  // old papers are stored newest first, so the first one seen for a concept is the latest wording
  for (const i of cat.items) {
    if (i.source !== "board" || i.type !== type || i.st === "old" || !inTopics(i)) continue;
    if (i.type === "mcq" && i.a === undefined) continue; // misprinted MCQ with no correct option: never reuse it
    const k = `${i.type}|${i.key}`;
    if (seen.has(k)) continue;
    seen.add(k);
    board.push(i);
  }
  return [...board, ...bank];
}

/**
 * Drop MCQs that repeat a concept already in the list (a board MCQ and a textbook MCQ often ask
 * the same thing in slightly different words). Used for the "Make your own paper" MCQ picker so a
 * teacher doesn't see — or pick — the same question twice. Short/long wording is too terse to
 * compare this way, so they are returned unchanged.
 */
const SUP_DIGITS: Record<string, string> = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9" };
/** The numbers in a text, sorted, so "log 100" and "log 1000" (or "x² − 9" and "−x² + 5") never read as one question. */
const numbersIn = (t: string) => (t.replace(/[⁰-⁹₀-₉¹²³]/g, (c) => SUP_DIGITS[c] ?? c).replace(/(\d),(\d)/g, "$1$2").match(/\d+(\.\d+)?/g) ?? []).sort().join(" ");
const answerText = (i: QItem) => (i.o && i.a !== undefined ? i.o[i.a] ?? "" : "");
const sameAnswer = (x: QItem, y: QItem) => {
  const a = answerText(x), b = answerText(y);
  if (!a || !b) return true;
  if (words(a).size && words(b).size) return similar(a, b);
  return a.replace(/\s+/g, "").toLowerCase() === b.replace(/\s+/g, "").toLowerCase();
};
/** Two MCQs ask the same thing: most key words shared, the same numbers and, when the question has no numbers, the same answer. */
const sameMcq = (x: QItem, y: QItem) =>
  similar(x.q, y.q) && numbersIn(x.q) === numbersIn(y.q) && (numbersIn(x.q) !== "" || sameAnswer(x, y));

export function dropDuplicateMcqs(items: QItem[]): QItem[] {
  const kept: QItem[] = [];
  for (const i of items) {
    const at = i.type === "mcq" ? kept.findIndex((k) => k.ch === i.ch && sameMcq(k, i)) : -1;
    if (at < 0) kept.push(i);
    else if (i.ex && !kept[at].ex) kept[at] = i; // the book's own exercise MCQ wins (it carries its board-paper mention)
  }
  return kept;
}

/** "2026 Lahore, Group I" for a board paper id of this subject (2022–2025 ids carry no board, so it comes from the paper). */
export function boardPaperName(cat: Catalog, pid: string): string {
  return paperLabel(pid, cat.oldPapers.find((p) => p.id === pid)?.board);
}

/** Concepts asked in more than one board paper, most repeated first. */
export function mostRepeated(cat: Catalog, type: QuestionType, includeOutOfSyllabus = false): QItem[] {
  const seen = new Set<string>();
  const out: QItem[] = [];
  for (const i of cat.items) {
    if (i.source !== "board" || i.type !== type || (i.asked ?? 0) < 2) continue;
    if (!includeOutOfSyllabus && i.st !== "cur") continue;
    if (seen.has(i.key!)) continue;
    seen.add(i.key!);
    out.push(i);
  }
  return out.sort((a, b) => (b.asked ?? 0) - (a.asked ?? 0) || (a.ch ?? 99) - (b.ch ?? 99));
}

export function countBy(cat: Catalog, type: QuestionType) {
  return cat.items.filter((i) => i.type === type && (i.source === "bank" ? i.st !== "rem" : i.st === "cur")).length;
}

/**
 * The textbook bank plus past board questions (2027 syllabus only, one per concept), in the bank's shape,
 * so the board-paper engine can use both. Returns the bank and a score for each board question
 * (how many papers asked it) so the engine can prefer them.
 */
export function bankWithBoard(cat: Catalog): { bank: QuestionBank; boardScore: Map<string, number> } {
  const live = liveTopicKeys(cat);
  const boardScore = new Map<string, number>();
  const extra = (type: QuestionType) =>
    poolFor(cat, live, type).filter((i) => i.source === "board").map((i) => {
      boardScore.set(i.id, i.asked ?? 1);
      return { id: i.id, ch: i.ch!, sec: i.sec!, page: 0, diff: "medium" as const, q: i.q, status: "approved" as const };
    });
  const mcq = extra("mcq").map((q) => ({ ...q, o: cat.byId.get(q.id)!.o ?? [], a: cat.byId.get(q.id)!.a!, why: "" }));
  const short = extra("short").map((q) => ({ ...q, ans: "" }));
  const long = extra("long").map((q) => {
    const it = cat.byId.get(q.id)!;
    const part = it.part === "a" ? "a" : "b";
    return { ...q, part, marks: it.marks ?? (part === "a" ? 4 : 5), kind: part === "a" ? "descriptive" : "numerical", ans: "" } as const;
  });
  return {
    bank: { ...cat.bank, mcq: [...cat.bank.mcq, ...mcq], short: [...cat.bank.short, ...short], long: [...cat.bank.long, ...long] },
    boardScore,
  };
}

// ---------- near-duplicate check (a textbook question and a board question can ask the same thing)

const STOP = new Set("what which when where with that this from into have does their there about would could should these those being been were they them then than your will each also only same many much more most some such very upon".split(" "));
const WORDS = new Map<string, Set<string>>();
const words = (t: string) => {
  let w = WORDS.get(t);
  if (!w) WORDS.set(t, (w = wordSet(t)));
  return w;
};
const wordSet = (t: string) => new Set(t.toLowerCase().replace(/[^a-z0-9 ]+/g, " ").split(/\s+/).filter((w) => w.length >= 4 && !STOP.has(w)).map((w) => w.replace(/s$/, "")));

/** True when two questions share most of their key words, e.g. two wordings of the same question. */
export function similar(a: string, b: string): boolean {
  const x = words(a), y = words(b);
  const small = Math.min(x.size, y.size);
  if (!small) return false;
  let both = 0;
  for (const w of x) if (y.has(w)) both++;
  return small < 3 ? both === small && x.size === y.size : both / small >= 0.7;
}
