// Where each board paper pattern on PaperBank comes from, so the pairing-scheme pages never present a
// layout as "official" when the board has not published one. Checked against the boards' own documents
// in Dec 2026 (see the table in the PR "Pairing scheme pages: say honestly what each board publishes").
//
//   official : the board published a scheme or Table of Specification that fixes how many questions come
//              from each chapter, and this pattern follows it.
//   model    : the board published a model paper / assessment framework; marks, sections and choices come
//              from it, but the board fixes no chapter-wise split, so the split is taken from that model
//              paper or is PaperBank's.
//   past     : no 2027 scheme or model paper from the board; the layout follows the board's own past
//              annual papers and the chapter split is PaperBank's estimate.
//   estimate : we could not find a board document for this paper; the layout is PaperBank's best estimate.
//
// `differs` is set when an official board document exists and this page does NOT match it yet. Those
// pages carry a warning and are kept out of search results (noindex) until they are rebuilt.

export type BasisKind = "official" | "model" | "past" | "estimate";

export interface PatternBasis {
  kind: BasisKind;
  /** One or two plain sentences for the page: what the board publishes and what is ours. */
  text: string;
  /** Set when the board's own document has a different layout from this page. */
  differs?: string;
}

export const BASIS_BADGE: Record<BasisKind, string> = {
  official: "Official board scheme",
  model: "Based on the board's model paper",
  past: "Based on past board papers",
  estimate: "Not confirmed by the board",
};

type Rule = { kind: BasisKind; text: string; differs?: string };

const PUNJAB: Rule = {
  kind: "official",
  text: "From PECTAA's official 2027 ALP (smart syllabus) notification, which gives the pairing scheme for this paper chapter by chapter.",
};

const FEDERAL: Rule = {
  kind: "model",
  text:
    "FBISE does not issue a separate pairing scheme. Marks, sections, choices and time here are from FBISE's official " +
    "Assessment Framework and Model Question Paper; the units each question comes from follow that model paper's " +
    "Table of Specification, which FBISE says is an example for the model paper, not a fixed rule.",
};

const KPK: Rule = {
  kind: "official",
  text:
    "KP boards don't use the name \"pairing scheme\", but with each model paper they publish a Table of Specification " +
    "that fixes how many questions come from each chapter. This page follows that table and model paper.",
};

const BAL_MODEL: Rule = {
  kind: "model",
  text:
    "BBISE Quetta does not publish a pairing scheme. Marks, sections and choices here are from BBISE's official model " +
    "paper for the new syllabus; the board gives no chapter-wise split, so the chapters for each question are PaperBank's.",
};
const BAL_PAST: Rule = {
  kind: "past",
  text:
    "BBISE Quetta has published no pairing scheme or model paper for this class. The layout follows BBISE's own past " +
    "annual papers for this subject; the chapter split is PaperBank's estimate.",
};
const BAL_ESTIMATE: Rule = {
  kind: "estimate",
  text:
    "BBISE Quetta has published no pairing scheme or model paper for this paper, and we have not yet checked it against " +
    "a past BBISE paper. The layout is PaperBank's best estimate, so check it with your school before relying on it.",
};
const BAL_DIFFERS = (what: string): Rule => ({
  kind: "estimate",
  text:
    "BBISE Quetta does not publish a pairing scheme. Its official model paper for the new syllabus has a different " +
    "layout from this page.",
  differs: what,
});

const SINDH_PAST: Rule = {
  kind: "past",
  text:
    "Sindh boards do not publish a pairing scheme, and the Karachi board's (BSEK) model papers for this session are " +
    "not out yet. Marks, sections and choices follow the Karachi board's 2026 annual paper; the chapter split is " +
    "PaperBank's estimate.",
};
const SINDH_ESTIMATE: Rule = {
  kind: "estimate",
  text:
    "Sindh boards do not publish a pairing scheme, and we could not find a Sindh board paper or model paper to " +
    "confirm this layout. It is PaperBank's best estimate, partly based on the syllabus of the Ziauddin University " +
    "board (ZUEB), which is a different board. Check it with your school before relying on it.",
};
const SINDH_HSSC_DIFFERS = (what: string): Rule => ({
  kind: "estimate",
  text:
    "Sindh boards do not publish a pairing scheme. The Karachi intermediate board (BIEK) has published a Model Paper " +
    "2026 for the new books, and it does not match this page.",
  differs: what,
});
const SINDH_HSSC_MODEL: Rule = {
  kind: "model",
  text:
    "Sindh boards do not publish a pairing scheme. Marks, sections and choices here match the Karachi intermediate " +
    "board's (BIEK) official Model Paper 2026; the board gives no chapter-wise split, so that part is PaperBank's.",
};

const RULES: Record<string, Record<string, Rule>> = {
  federal: {
    "10-urdu": {
      kind: "estimate",
      text:
        "FBISE does not issue a separate pairing scheme. The Urdu text of FBISE's SSC-II model paper could not be read, " +
        "so this layout follows FBISE's SSC-I Urdu model paper of the same framework. Check it with your school.",
    },
    "10-tarjuma": {
      kind: "estimate",
      text:
        "FBISE does not issue a separate pairing scheme. The Urdu text of FBISE's SSC-II model paper could not be read, " +
        "so this layout follows FBISE's SSC-I and HSSC Tarjuma-tul-Quran model papers. Check it with your school.",
    },
  },
  kpk: {
    "9-pakstudies": {
      kind: "estimate",
      text:
        "We could not find a KP board model paper or Table of Specification for Pakistan Studies 9. The layout is " +
        "PaperBank's estimate (the usual KP 50-mark paper). Check it with your school.",
    },
    "10-pakstudies": {
      kind: "estimate",
      text:
        "We could not find a KP board model paper or Table of Specification for Pakistan Studies 10. The layout is " +
        "PaperBank's estimate (the usual KP 50-mark paper). Check it with your school.",
    },
    "9-mutalea-quran": {
      kind: "estimate",
      text:
        "The KP boards' marks table for Mutalia-e-Quran 9 is only available as an unreadable image, so this layout is " +
        "PaperBank's estimate (the usual 50-mark paper). Check it with your school.",
    },
    "10-mutalea-quran": {
      kind: "model",
      text:
        "Marks and sections follow BISE Malakand's Mutalia-e-Quran Class 10 model paper (2024). The board gives no " +
        "chapter-wise split for it, so that part is PaperBank's.",
    },
    "9-english": {
      kind: "model",
      text:
        "Marks and sections follow the KP boards' English Grade 9 model paper. English is a language paper, so there " +
        "is no chapter-wise split.",
    },
    "10-english": {
      kind: "estimate",
      text:
        "We could not find a KP board model paper for English Grade 10. The layout is PaperBank's estimate, following " +
        "the Grade 9 model paper and the Grade 10 grammar syllabus. Check it with your school.",
    },
    "12-biology": {
      kind: "model",
      text:
        "Marks and sections follow BISE Peshawar's Biology Grade 12 model paper (2024). Its Table of Specification " +
        "could not be opened, so the chapter split is read from the model paper itself.",
    },
    "12-chemistry": {
      kind: "model",
      text:
        "Marks and sections follow BISE Peshawar's Chemistry Grade 12 model paper (2024). Its Table of Specification " +
        "could not be opened, so the chapter split is read from the model paper itself.",
    },
    "12-computer": {
      kind: "estimate",
      text:
        "KP boards have published no Class 12 Computer Science model paper. This page uses the Class 11 model paper's " +
        "layout spread over the Class 12 chapters, as PaperBank's estimate. Check it with your school.",
    },
  },
  sindh: {
    "9-physics": SINDH_PAST,
    "9-chemistry": SINDH_PAST,
    "9-biology": SINDH_PAST,
    "9-computer": SINDH_PAST,
    "10-computer": SINDH_PAST,
    "11-physics": SINDH_HSSC_DIFFERS(
      "BIEK's Physics Paper I gives 10 short questions (attempt 9) and 5 long questions of 8 marks (attempt 4), on a new book with different chapters.",
    ),
    "11-chemistry": SINDH_HSSC_DIFFERS(
      "BIEK's Chemistry Paper I gives 10 short questions (attempt 9) and 5 long questions of 8 marks (attempt 4).",
    ),
    "11-mathematics": SINDH_HSSC_DIFFERS(
      "BIEK's Mathematics Paper I has 10 short questions and 5 long questions of 8 marks, all compulsory, each with an internal choice.",
    ),
    "11-biology": SINDH_HSSC_DIFFERS("BIEK sets Biology as two separate papers, Botany and Zoology."),
    "11-computer": SINDH_HSSC_DIFFERS("BIEK's Computer Science Paper I is 75 marks (15 MCQs and a 60-mark written paper), not 85."),
    "11-english": SINDH_HSSC_MODEL,
    "11-islamiat": SINDH_HSSC_DIFFERS(
      "BIEK's Islamic Education paper splits Section B into Quran translation, hadith and short questions.",
    ),
    "12-physics": SINDH_HSSC_DIFFERS(
      "BIEK's Physics Paper II gives 13 short questions (attempt 9), and its new book moves electrostatics and current electricity to Class 11.",
    ),
    "12-chemistry": SINDH_HSSC_DIFFERS(
      "BIEK's Chemistry Paper II splits short questions into inorganic and organic, and gives 6 long questions of 8 marks (attempt 4).",
    ),
    "12-mathematics": SINDH_HSSC_DIFFERS(
      "BIEK's Mathematics Paper II gives 14 short questions (attempt 10) and 7 long questions of 8 marks (attempt 5), not 3 long questions of 20 marks.",
    ),
    "12-biology": SINDH_HSSC_DIFFERS("BIEK sets Biology as two separate papers, Botany and Zoology."),
    "12-computer": SINDH_HSSC_DIFFERS("BIEK's Computer Science Paper II is 75 marks (15 MCQs and a 60-mark written paper), not 85."),
    "12-english": SINDH_HSSC_DIFFERS(
      "BIEK's English Paper II Section B has any 6 of 10 questions plus any 4 of 5, not any 10 of 15.",
    ),
    "12-pakstudies": SINDH_HSSC_MODEL,
  },
  balochistan: {
    "9-physics": BAL_MODEL,
    "9-chemistry": BAL_MODEL,
    "9-biology": BAL_MODEL,
    "9-mathematics": BAL_MODEL,
    "9-computer": BAL_ESTIMATE,
    "9-pakstudies": BAL_ESTIMATE,
    "9-english": BAL_DIFFERS("BBISE's English 9 model paper has 15 MCQs, any 12 of 15 short questions of 3 marks and 4 long questions of 6 marks, each with a choice."),
    "9-urdu": BAL_DIFFERS("BBISE's Urdu 9 model paper has 15 MCQs, 12 short questions of 3 marks and any 4 of 5 long questions of 6 marks."),
    "9-islamiat": BAL_DIFFERS("BBISE's Islamiat 9 model paper has 19 MCQs, any 17 of 21 short questions of 3 marks and 5 long questions of 6 marks, each with a choice."),
    "10-physics": BAL_PAST,
    "10-chemistry": BAL_PAST,
    "10-biology": BAL_PAST,
    "10-mathematics": BAL_PAST,
    "10-computer": BAL_PAST,
    "10-urdu": BAL_PAST,
    "11-physics": BAL_MODEL,
    "11-chemistry": BAL_MODEL,
    "11-biology": BAL_MODEL,
    "11-computer": BAL_MODEL,
    "11-mathematics": BAL_DIFFERS("BBISE's Mathematics HSSC-I model paper has 19 MCQs, any 17 of 21 short questions of 3 marks and 5 long questions of 6 marks, each with a choice."),
    "11-english": BAL_DIFFERS("BBISE's English HSSC-I model paper has 19 MCQs, any 17 of 20 short questions of 3 marks and 5 long questions of 6 marks, each with a choice."),
    "11-urdu": BAL_DIFFERS("BBISE's Urdu HSSC-I model paper has 19 MCQs, any 17 of 22 short questions of 3 marks and 5 long questions of 6 marks, each with a choice."),
    "11-islamiat": BAL_DIFFERS("BBISE's Islamic Education HSSC-I model paper has 11 MCQs, any 8 of 12 short questions of 3 marks and 3 long questions of 5 marks, each with a choice."),
    "12-mathematics": BAL_PAST,
    "12-computer": BAL_PAST,
    "12-pakstudies": BAL_PAST,
  },
};

const DEFAULTS: Record<string, Rule> = {
  punjab: PUNJAB,
  federal: FEDERAL,
  kpk: KPK,
  sindh: SINDH_ESTIMATE,
  balochistan: BAL_ESTIMATE,
};

export function patternBasis(board: string, cls: number, subject: string): PatternBasis {
  if (board === "punjab" && subject === "tarjuma") {
    return {
      kind: "official",
      text:
        "PECTAA issued no 2027 ALP for Tarjuma-tul-Quran, so this follows the board's 2026 pairing scheme and the " +
        "textbook's model paper.",
    };
  }
  return RULES[board]?.[`${cls}-${subject}`] ?? DEFAULTS[board] ?? { kind: "estimate", text: "" };
}

/** True when the board itself has published a chapter-wise scheme for this paper. */
export function isOfficialScheme(board: string, cls: number, subject: string): boolean {
  return patternBasis(board, cls, subject).kind === "official";
}

/** Pages kept out of search until they match the board's own document. */
export function patternNeedsUpdate(board: string, cls: number, subject: string): boolean {
  return Boolean(patternBasis(board, cls, subject).differs);
}

/** What each board publishes, for the top of its all-subjects pairing scheme page. */
export const BOARD_SCHEME_SUMMARY: Record<string, string> = {
  punjab:
    "PECTAA publishes an official pairing scheme for every subject with its 2027 ALP (smart syllabus) notifications. " +
    "Every scheme on this page follows those notifications.",
  federal:
    "FBISE does not publish a pairing scheme. It publishes an Assessment Framework and a model paper for each subject, " +
    "which fix the marks, sections and choices. The units shown for each question follow the model paper's Table of " +
    "Specification, which FBISE gives as an example, not a fixed rule.",
  sindh:
    "Sindh boards do not publish a pairing scheme, and the Karachi matric board's model papers for this session are " +
    "not out yet. Class 9 and 10 layouts follow the Karachi board's 2026 annual papers where we could check them; the " +
    "rest are PaperBank's estimates. For Class 11 and 12 the Karachi intermediate board's Model Paper 2026 follows new " +
    "books, and most pages below do not match it yet, so they are marked.",
  kpk:
    "KP boards don't call it a pairing scheme, but they publish a Table of Specification with each model paper that " +
    "fixes how many questions come from each chapter. Most schemes below follow those tables; the few we could not " +
    "find a board document for are marked.",
  balochistan:
    "BBISE Quetta does not publish a pairing scheme. It has published model papers for Class 9 and Class 11 (new " +
    "syllabus) only, which fix the marks and sections but not the chapters. Class 10 and 12 layouts follow BBISE's " +
    "past papers where we could check them. Each subject below says which of these it is, and pages that don't match " +
    "the board's model paper yet are marked.",
};
