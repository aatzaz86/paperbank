// Shared types for question banks, board patterns and generated papers.

export type ReviewStatus = "draft" | "approved" | "needs_fix" | "rejected";
export type Difficulty = "easy" | "medium" | "hard";

interface BaseQuestion {
  id: string;
  ch: number; // chapter number
  sec: string; // textbook section, e.g. "1.5"
  page: number; // textbook page
  diff: Difficulty;
  q: string;
  status: ReviewStatus;
  // book exercise questions (subjects whose bank mixes exercise and other textbook questions, e.g. Punjab 9 Physics)
  ex?: boolean; // an actual end-of-chapter exercise question from the textbook
  exn?: string; // the book's own label, e.g. "CRQ 1.5"
  rem?: boolean; // removed from the 2027 syllabus (ALP); kept out of generated papers, shown as "Not in 2027"
  bp?: string[]; // ids of board papers that asked the same question, newest first
}

/** Language papers (English): which task a question belongs to, e.g. "verb", "spelling", "para", "letter". */
interface TaskFields {
  kind?: string;
  title?: string; // poem or play the item comes from
  qs?: string[]; // questions on a comprehension passage
}

export interface McqQuestion extends BaseQuestion, TaskFields {
  o: string[]; // four options
  a: number; // index of the correct option
  why: string;
}

export interface ShortQuestion extends BaseQuestion, TaskFields {
  ans: string;
}

export interface LongQuestion extends BaseQuestion {
  part: "a" | "b"; // (a) explain/describe, (b) numerical
  marks: number;
  kind: "descriptive" | "numerical";
  ans: string;
}

export interface QuestionBank {
  board: string;
  class: number;
  subject: string;
  textbook: string;
  mcq: McqQuestion[];
  short: ShortQuestion[];
  long: LongQuestion[];
}

export type QuestionType = "mcq" | "short" | "long";
export type AnyQuestion = McqQuestion | ShortQuestion | LongQuestion;

// ---- Board pattern (from src/data/patterns.json)

export interface ChapterInfo {
  no: number;
  name: string;
  excluded: boolean;
}

export interface McqOrShortSection {
  id: string;
  part: "objective" | "subjective";
  type: "mcq" | "short";
  marks_each: number;
  given: number;
  attempt: number;
  from_chapters: Record<string, number>;
  /** Only questions of this kind fill the section (Balochistan biology: "term" = define the term, 2 marks). */
  kind?: string;
  /** Printed heading when the board words it differently from "Write short answers to any N questions." */
  title?: string;
  title_ur?: string;
}

export interface LongPart {
  label: "a" | "b";
  chapters: number[];
  marks: number;
  /** Only long questions of this kind fill the part (Balochistan physics: descriptive 5-mark vs numerical 4-mark questions). */
  kind?: "descriptive" | "numerical";
}

export interface LongSection {
  id: string;
  part: "subjective";
  type: "long";
  group: string;
  parts: LongPart[];
  marks_each: number;
  rule?: string;
}

export interface EnglishTaskSection {
  id: string;
  part: "objective" | "subjective";
  type: "english_task";
  task: string;
  source: string;
  given: number;
  attempt: number;
  marks: number;
}

/** How a language-paper task prints. */
export type TaskStyle = "mcq" | "list" | "grid" | "paras" | "or" | "passage" | "rtl";

/** One task of a language paper (English): questions of one kind picked from given units (0 = grammar book). */
export interface TaskSection {
  id: string; // "Q1a", "Q2b" ...
  label: string; // printed number, e.g. "1. (a)" or "2. (b)"
  part: "objective" | "subjective";
  type: "task";
  base: "mcq" | "short";
  style: TaskStyle;
  title: string;
  marks_each: number;
  given: number;
  attempt: number;
  /** Where the questions come from: n questions of this kind from these units (0 = grammar book). */
  pick: { kind: string; units: number[]; n: number }[];
  /** Printed in place of the task for English-medium candidates (Q8: ten sentences on a topic). */
  alt?: { kind: string; units: number[]; title: string };
  head?: string; // heading printed before this task, e.g. "Section II"
}

export type PatternSection = McqOrShortSection | LongSection | EnglishTaskSection | TaskSection;

export interface BoardPattern {
  subject: string;
  /** Book name when the board calls it differently (Federal: "Computer Science"). */
  label?: string;
  class: number;
  total: number;
  time: { objective_min: number; subjective_min: number };
  source: string;
  chapters: ChapterInfo[];
  sections: PatternSection[];
  choice_groups?: Record<string, { attempt: number; of: string[] }>;
  notes?: string;
  /** Shown under the syllabus on the subject page when the chapter list does not come from the book itself. */
  syllabus_note?: string;
  /** Print all long questions as ONE question with parts (i), (ii)... (Pakistan Studies: Q5, attempt any 3 of 5). */
  long_as_one?: boolean;
  /** A test on chosen units never takes questions from other units; places it cannot fill are dropped (Federal Board). */
  strict_units?: boolean;
  /** Language paper written in Urdu: prints in Urdu, right to left. */
  print_lang?: "ur";
  /** Task paper: attempt only some of these questions (BBISE Urdu 9: any four of Q3-Q7); the rest are left out of the total. */
  task_choice?: { of: string[]; attempt: number };
}

// ---- Generated paper

/** One place on the paper that holds one question. */
export interface Slot {
  key: string; // stable id, e.g. "Q1-3" or "Q5-a"
  type: QuestionType;
  ch: number; // chapter this slot must come from
  part?: "a" | "b";
  kind?: string; // long: "descriptive" | "numerical"; language task: the task kind
  /** Only questions of this kind may fill the slot (set from the pattern's kind). */
  only?: string;
  units?: number[]; // language task: the units this slot may come from
  marks: number;
  pick: string | null; // question id, or null when the bank has none left
}

export interface PaperSection {
  id: string; // "Q1", "Q2" ...
  part: "objective" | "subjective";
  type: QuestionType;
  title: string;
  /** Urdu heading when the section has its own title (else the usual Urdu short-question heading). */
  titleUr?: string;
  instruction: string;
  given: number;
  attempt: number;
  marksEach: number;
  slots: Slot[]; // for long sections: the (a) and (b) parts of one question
  // language papers only
  label?: string; // printed number, e.g. "1. (a)"
  style?: TaskStyle;
  num0?: number; // MCQ numbering starts after this many (Q1 (a)-(d) count 1-19)
  alt?: { title: string; slot: Slot }; // English-medium alternative task
  head?: string; // heading printed before this task, e.g. "Section II"
}

export interface Paper {
  seed: number;
  mode: "board" | "chapter";
  subject: string;
  cls: number;
  chapters: number[];
  sections: PaperSection[];
  totalMarks: number;
  time: { objective_min: number; subjective_min: number };
  warnings: string[];
  /** Long questions print as one question with parts (i), (ii)... (see BoardPattern.long_as_one). */
  longAsOne?: boolean;
  /** Language paper (English): sections are tasks, printed in English only. */
  layout?: "lang";
  /** The language a language paper prints in (Urdu paper: "ur"); English otherwise. */
  printLang?: "ur";
}

export interface ChapterTestOptions {
  chapters: number[];
  mcq: number;
  shortGiven: number;
  shortAttempt: number;
  longGiven: number;
  longAttempt: number;
  objectiveMin: number;
  subjectiveMin: number;
}

// ---- Unified question item used by the question picker and the paper view.
// Covers both our textbook-based bank ("bank") and questions typed from board papers ("board").

export type SyllabusStatus = "cur" | "rem" | "old";

export interface QItem {
  id: string;
  type: QuestionType;
  source: "bank" | "board";
  ch: number | null; // null = not in the current book
  sec: string | null;
  q: string;
  o?: string[];
  a?: number;
  ans?: string;
  why?: string;
  part?: "a" | "b";
  marks?: number;
  kind?: string;
  title?: string;
  qs?: string[];
  diff?: string;
  page?: number;
  ex?: boolean; // true = this is an actual end-of-chapter exercise question from the textbook
  exn?: string; // exercise label in the book, e.g. "Short 2.3"
  bp?: string[]; // exercise question: board papers that asked the same question, newest first
  // board-paper fields
  st?: SyllabusStatus;
  key?: string; // concept label used to count repeats
  asked?: number; // how many board papers asked this concept (same question type)
  papers?: string[]; // e.g. ["2025-G1", "2023-G2"]
}

export interface OldPaperItem {
  id: string;
  type: QuestionType;
  no: string;
  q: string;
  ch: number | null;
  sec: string | null;
  st: SyllabusStatus;
  key: string;
  asked: number;
  papers: string[];
  o?: string[];
  a?: number;
  marks?: number;
  part?: string;
  // task subjects (English, Urdu ...): the pattern question it answers ("Q2a"; "Q8alt" = the English-medium alternative) and its kind
  task?: string;
  kind?: string;
  title?: string;
  qs?: string[];
}

export interface OldPaper {
  id: string;
  year: number;
  group: string;
  board: string;
  note: string;
  items: OldPaperItem[];
  shortAttempt?: number; // short questions to attempt per group (default 5)
  shortMarks?: number; // marks per short question (default 2)
  longAttempt?: number; // long questions to attempt (default 2)
  longNote?: string; // instruction printed with the long questions (default "Attempt any 2 of 3")
}

export interface Topic {
  sec: string; // unique id within the chapter, e.g. "2.3" or "2.3R" (the removed part of 2.3)
  label?: string; // section number to show, when it differs from sec
  name: string;
  page?: number;
  removed: boolean;
}
