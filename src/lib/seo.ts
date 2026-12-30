// Central SEO config and the slug <-> data mapping for every programmatic page.
// Internal data uses board ids (punjab/federal/sindh), class numbers (9..12) and subject
// keys (physics...). SEO URLs use keyword-rich slugs Pakistani students actually search.

import { listSubjects, boardInfo, BOARDS } from "./bank";

export const SITE = {
  name: "PaperBank",
  domain: "paperbank.pk",
  url: "https://paperbank.pk",
  tagline: "Board-Pattern Papers & Online Tests for Pakistani Students",
  description:
    "Board-pattern exam papers, model papers and online tests for Punjab, Federal, Sindh, KPK and Balochistan boards. Every class and subject, on the 2027 syllabus. Free to start.",
  locale: "en_PK",
  twitter: "@paperbankpk",
  email: "hello@paperbank.pk",
  whatsapp: "https://wa.me/923009669317",
  whatsappDisplay: "0300 9669317",
} as const;

// ---- Coming-soon boards (structure + SEO presence before the question banks are built) ----
export interface ComingSoonBoard {
  id: string;
  name: string;
  full: string;
  covers: string;
  syllabus: string;
  slug: string;
  path: string;
}

export const COMING_SOON_BOARDS: ComingSoonBoard[] = [];

export const comingSoonBoard = (slug: string) => COMING_SOON_BOARDS.find((b) => b.slug === slug) ?? null;

// ---- Board slugs ----
const BOARD_SLUG: Record<string, string> = {
  punjab: "punjab-board",
  federal: "federal-board",
  sindh: "sindh-board",
  kpk: "kpk-board",
  balochistan: "balochistan-board",
  pctb: "pctb-textbooks",
};
const BOARD_ID = Object.fromEntries(Object.entries(BOARD_SLUG).map(([id, s]) => [s, id]));

export const boardSlug = (id: string) => BOARD_SLUG[id] ?? id;
export const boardIdFromSlug = (slug: string): string | null => BOARD_ID[slug] ?? null;

// ---- Class slugs ----
export const classSlug = (cls: number) => `${cls}th-class`;
export const classFromSlug = (slug: string): number | null => {
  const m = slug.match(/^(\d{1,2})th-class$/);
  return m ? Number(m[1]) : null;
};

/** "9th Class", with exam-system context Pakistani users know. */
export function classTitle(cls: number): string {
  return `${cls}th Class`;
}
export function classContext(cls: number): string {
  return (
    { 6: "Middle (PCTB)", 7: "Middle (PCTB)", 8: "Middle (PCTB)", 9: "SSC Part 1 (Matric)", 10: "SSC Part 2 (Matric)", 11: "1st Year (HSSC / Inter)", 12: "2nd Year (HSSC / Inter)" }[
      cls
    ] ?? ""
  );
}

/** The same context for use inside brackets: "SSC Part 2, Matric" (no brackets inside brackets). */
export function classContextFlat(cls: number): string {
  return classContext(cls).replace(" (", ", ").replace(/\)$/, "");
}

// ---- Subject slugs (subject keys are already clean) ----
export const subjectSlug = (subject: string) => subject;

// ---- Chapter slugs (keyword-rich, deterministic) ----
// e.g. chapterSlug(9, "Nature of Science") -> "chapter-9-nature-of-science".
// The page re-derives this from the chapter number + name and 404s if it does not match the URL,
// so each chapter has exactly ONE canonical URL (no duplicate-content URLs).
export const chapterSlug = (no: number, name: string) =>
  `chapter-${no}-${name.toLowerCase().replace(/&/g, " and ").replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 60).replace(/-+$/g, "")}`;
export const chapterNoFromSlug = (slug: string): number | null => {
  const m = slug.match(/^chapter-(\d{1,2})(?:-|$)/);
  return m ? Number(m[1]) : null;
};

// Short subject labels for page <title>s (the full label can be very long).
const TITLE_LABEL: Record<string, string> = {
  "Computer Science & Entrepreneurship": "Computer Science",
};
export const titleLabel = (label: string) => TITLE_LABEL[label] ?? label;

// ---- Page listing for sitemap / static params ----
export interface SeoSubject {
  board: string; // id
  boardName: string;
  boardSlug: string;
  cls: number;
  classSlug: string;
  subject: string; // key
  subjectSlug: string;
  label: string; // "Physics"
  key: string; // "punjab-9-physics"
  available: boolean;
  questionCount: number;
  path: string; // "/punjab-board/9th-class/physics"
}

/** Every board × class × subject that has a paper pattern. */
export function allSeoSubjects(): SeoSubject[] {
  return listSubjects().map((s) => {
    const bs = boardSlug(s.board);
    const cs = classSlug(s.cls);
    return {
      board: s.board,
      boardName: boardInfo(s.board).name,
      boardSlug: bs,
      cls: s.cls,
      classSlug: cs,
      subject: s.subject,
      subjectSlug: subjectSlug(s.subject),
      label: s.label,
      key: s.key,
      available: s.available,
      questionCount: s.questionCount,
      path: `/${bs}/${cs}/${s.subject}`,
    };
  });
}

/** Distinct boards that have at least one subject. */
export function seoBoards() {
  const subs = allSeoSubjects();
  return BOARDS.filter((b) => subs.some((s) => s.board === b.id)).map((b) => ({
    ...b,
    slug: boardSlug(b.id),
    path: `/${boardSlug(b.id)}`,
    classes: [...new Set(subs.filter((s) => s.board === b.id).map((s) => s.cls))].sort((a, z) => a - z),
    subjectCount: subs.filter((s) => s.board === b.id).length,
  }));
}

/** Classes available for one board. */
export function seoClasses(boardId: string) {
  const subs = allSeoSubjects().filter((s) => s.board === boardId);
  const classes = [...new Set(subs.map((s) => s.cls))].sort((a, z) => a - z);
  return classes.map((cls) => ({
    cls,
    slug: classSlug(cls),
    title: classTitle(cls),
    context: classContext(cls),
    path: `/${boardSlug(boardId)}/${classSlug(cls)}`,
    subjects: subs.filter((s) => s.cls === cls),
  }));
}
