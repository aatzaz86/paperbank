// Data for the Past Papers and Guess Paper (most-repeated / important questions) SEO pages.
// Everything comes from real board papers we already hold, so the pages stay accurate.

import { getCatalog, liveTopicKeys, mostRepeated, paperLabel, poolFor, type Catalog } from "./catalog";
import { getPattern } from "./bank";
import { isTaskPattern } from "./lang";
import { allSeoSubjects, type SeoSubject } from "./seo";
import type { BoardPattern, OldPaper, QItem } from "./types";

export interface PastPaperRow {
  id: string;
  year: number;
  label: string; // "2026 Lahore, Group I"
  count: number; // number of questions typed from it
  path?: string; // the paper's own page, when it has one
}

/** One past paper with a page of its own (/punjab-board/9th-class/physics/past-papers/2026-lahore-group-1). */
export interface PastPaperPage {
  sub: SeoSubject;
  paper: OldPaper;
  slug: string;
  label: string; // "2026 Lahore, Group I"
  city: string; // "Lahore" ("" when the board is not known)
  group: "I" | "II";
  path: string;
}

export interface ImportantQ {
  q: string;
  qUr?: string;
  options?: string[];
  optionsUr?: (string | undefined)[];
  answer?: number;
  asked: number;
  ch: number | null;
}

/** Subjects that have at least one real past paper. */
export function pastPaperSubjects(): SeoSubject[] {
  return allSeoSubjects().filter((s) => {
    const cat = getCatalog(s.key);
    return cat ? cat.oldPapers.length > 0 : false;
  });
}

/** Subjects that have most-repeated board questions (so a data-backed guess paper is possible). */
function hasRepeats(cat: Catalog): boolean {
  return mostRepeated(cat, "mcq").length + mostRepeated(cat, "short").length + mostRepeated(cat, "long").length > 0;
}

/**
 * New-book subjects with no past papers yet get a textbook guess paper instead: Punjab Class 10
 * chapter subjects (Biology, Maths, Pakistan Studies, Computer). Language papers are left out.
 */
function textbookGuessPattern(s: SeoSubject): BoardPattern | null {
  if (s.board !== "punjab" || s.cls !== 10 || !s.available) return null;
  const pattern = getPattern(s.subject, s.cls, s.board);
  return pattern && !isTaskPattern(pattern) ? pattern : null;
}

/** Subjects with a guess paper page: most-repeated board questions, or (new books) a textbook guess. */
export function guessPaperSubjects(): SeoSubject[] {
  return allSeoSubjects().filter((s) => {
    const cat = getCatalog(s.key);
    if (!cat) return false;
    return hasRepeats(cat) || (textbookGuessPattern(s) !== null && textbookImportant(cat, textbookGuessPattern(s)!).mcq.length > 0);
  });
}

/** How a subject's guess paper is built: "repeated" (past board papers) or "textbook" (new book, no past papers). */
export type GuessBasis = "repeated" | "textbook";

export function seoSubjectByParts(boardId: string, cls: number, subject: string): SeoSubject | null {
  return allSeoSubjects().find((s) => s.board === boardId && s.cls === cls && s.subject === subject) ?? null;
}

/**
 * Past papers that get a page of their own: chapter subjects (Physics, Chemistry, Biology, Maths, Computer).
 * Language papers (English, Urdu, Islamiat, Tarjuma) are printed as tasks and are left out.
 */
export function pastPaperPagesFor(sub: SeoSubject): PastPaperPage[] {
  const cat = getCatalog(sub.key);
  if (!cat || !cat.oldPapers.length) return [];
  const pattern = getPattern(sub.subject, sub.cls, sub.board);
  if (!pattern || isTaskPattern(pattern)) return [];
  const seen = new Set<string>();
  const out: PastPaperPage[] = [];
  for (const paper of cat.oldPapers) {
    const label = paperLabel(paper.id, paper.board);
    const m = /^\d{4} (?:(.+), )?Group (I|II)$/.exec(label);
    const city = m?.[1] ?? "";
    const group = (m?.[2] ?? (paper.group === "I" ? "I" : "II")) as "I" | "II";
    const base = `${paper.year}${city ? `-${city.toLowerCase().replace(/[^a-z]+/g, "-")}` : ""}-group-${group === "I" ? 1 : 2}`;
    let slug = base;
    for (let k = 2; seen.has(slug); k++) slug = `${base}-${k}`;
    seen.add(slug);
    out.push({ sub, paper, slug, label, city, group, path: `${sub.path}/past-papers/${slug}` });
  }
  return out.sort((a, b) => b.paper.year - a.paper.year || a.label.localeCompare(b.label));
}

export function allPastPaperPages(): PastPaperPage[] {
  return pastPaperSubjects().flatMap((s) => pastPaperPagesFor(s));
}

export function pastPapersList(key: string): PastPaperRow[] {
  const cat = getCatalog(key);
  if (!cat) return [];
  const sub = allSeoSubjects().find((s) => s.key === key);
  const pages = new Map((sub ? pastPaperPagesFor(sub) : []).map((pg) => [pg.paper.id, pg.path]));
  return [...cat.oldPapers]
    .map((p) => ({ id: p.id, year: p.year, label: paperLabel(p.id, p.board), count: p.items.length, path: pages.get(p.id) }))
    .sort((a, b) => b.year - a.year || a.label.localeCompare(b.label));
}

/**
 * Paper languages a subject offers, as the generator shows them: "all" = English, Urdu or both (every question
 * has Urdu text, like the board's own bilingual papers); "ur" = a paper the board sets in Urdu; "en" = English
 * only (no Urdu text for the subject, e.g. Class 11-12 science, whose board model papers are in English).
 */
export function paperMedium(key: string, pattern?: BoardPattern | null): "all" | "en" | "ur" {
  if (pattern?.print_lang === "ur") return "ur";
  return Object.keys(getCatalog(key)?.urdu ?? {}).length ? "all" : "en";
}

/**
 * How a board's papers come, for its board page: "in English, Urdu or both", "in English", or split by class.
 * A class counts as bilingual when at least half of its chapter subjects have Urdu text (a lone Urdu-medium
 * Pakistan Studies in an English-medium class makes it "English for most subjects").
 */
export function boardMediumText(boardId: string): string {
  const subs = allSeoSubjects().filter((s) => s.board === boardId && s.available);
  const classes = [...new Set(subs.map((s) => s.cls))].sort((a, z) => a - z);
  const list = (cs: number[]) => (cs.length > 1 ? `${cs.slice(0, -1).join(", ")} and ${cs[cs.length - 1]}` : `${cs[0]}`);
  const bi: number[] = [], en: number[] = [], mostlyEn: number[] = [];
  const chap = subs.filter((s) => {
    const p = getPattern(s.subject, s.cls, s.board);
    return p && !isTaskPattern(p);
  });
  for (const c of classes) {
    const inClass = chap.filter((s) => s.cls === c);
    const withUr = inClass.filter((s) => paperMedium(s.key) === "all").length;
    if (inClass.length && withUr * 2 >= inClass.length) bi.push(c);
    else if (withUr) mostlyEn.push(c);
    else en.push(c);
  }
  if (!bi.length) return mostlyEn.length ? "in English for most subjects" : "in English";
  if (bi.length === classes.length) return "in English, Urdu or both";
  const rest = [...en, ...mostlyEn].sort((a, z) => a - z);
  return `in English, Urdu or both for Class ${list(bi)}, and in English for ${mostlyEn.length ? "most " : ""}Class ${list(rest)} subjects`;
}

/** Urdu text of a question or option, when the subject has it. */
export function urduOf(key: string, text?: string): string | undefined {
  if (!text) return undefined;
  return getCatalog(key)?.urdu[text];
}

/**
 * Textbook guess questions for a new book with no past papers: questions on the 2027 syllabus only,
 * spread over chapters as the 2027 pairing scheme spreads the paper (a chapter the paper asks more from
 * gets more questions), in book order, which puts each chapter's exercise questions first.
 */
function textbookImportant(cat: Catalog, pattern: BoardPattern, limits = { mcq: 15, short: 15 }) {
  const live = liveTopicKeys(cat);
  const ur = (t?: string) => (t ? cat.urdu[t] : undefined);
  const toQ = (i: QItem): ImportantQ => ({ q: i.q, qUr: ur(i.q), options: i.o, optionsUr: i.o?.map((o) => ur(o)), answer: i.a, asked: 0, ch: i.ch });
  const pools = {
    mcq: poolFor(cat, live, "mcq").filter((i) => i.source === "bank" && Array.isArray(i.o) && typeof i.a === "number"),
    short: poolFor(cat, live, "short").filter((i) => i.source === "bank"),
    long: poolFor(cat, live, "long").filter((i) => i.source === "bank"),
  };
  const excluded = new Set(pattern.chapters.filter((c) => c.excluded).map((c) => c.no));

  // MCQs and short questions: share out the limit by the chapter counts in the pattern.
  const spread = (type: "mcq" | "short", limit: number): ImportantQ[] => {
    const weight = new Map<number, number>();
    for (const sec of pattern.sections) {
      if (sec.type !== type || !("from_chapters" in sec)) continue;
      for (const [ch, n] of Object.entries(sec.from_chapters)) {
        if (!excluded.has(Number(ch))) weight.set(Number(ch), (weight.get(Number(ch)) ?? 0) + Number(n));
      }
    }
    const total = [...weight.values()].reduce((a, b) => a + b, 0);
    if (!total) return [];
    const out: ImportantQ[] = [];
    for (const [ch, w] of [...weight.entries()].sort((a, b) => a[0] - b[0])) {
      const n = Math.max(1, Math.round((w / total) * limit));
      out.push(...pools[type].filter((i) => i.ch === ch).slice(0, n).map(toQ));
    }
    return out;
  };

  // Long questions: one for each part of each long question in the pattern, from that part's chapters.
  const used = new Set<string>();
  const long: ImportantQ[] = [];
  for (const sec of pattern.sections) {
    if (sec.type !== "long" || !("parts" in sec)) continue;
    for (const part of sec.parts) {
      for (const ch of part.chapters) {
        if (excluded.has(ch)) continue;
        const hit = pools.long.find((i) => i.ch === ch && (i.part ?? "a") === part.label && !used.has(i.id));
        if (hit) { used.add(hit.id); long.push(toQ(hit)); }
      }
    }
  }
  return { mcq: spread("mcq", limits.mcq), short: spread("short", limits.short), long };
}

export function guessBasis(key: string): GuessBasis | null {
  const cat = getCatalog(key);
  if (!cat) return null;
  if (hasRepeats(cat)) return "repeated";
  const sub = allSeoSubjects().find((s) => s.key === key);
  return sub && textbookGuessPattern(sub) ? "textbook" : null;
}

export function importantQuestions(key: string, limits = { mcq: 15, short: 15, long: 10 }) {
  const cat = getCatalog(key);
  if (!cat) return { mcq: [], short: [], long: [] };
  if (!hasRepeats(cat)) {
    const sub = allSeoSubjects().find((s) => s.key === key);
    const pattern = sub ? textbookGuessPattern(sub) : null;
    if (pattern) return textbookImportant(cat, pattern, { mcq: limits.mcq, short: limits.short });
  }
  const ur = (t?: string) => (t ? cat.urdu[t] : undefined);
  const take = (type: "mcq" | "short" | "long", n: number): ImportantQ[] =>
    mostRepeated(cat, type)
      .slice(0, n)
      .map((i) => ({ q: i.q, qUr: ur(i.q), options: i.o, optionsUr: i.o?.map((o: string) => ur(o)), answer: i.a, asked: i.asked ?? 0, ch: i.ch }));
  return { mcq: take("mcq", limits.mcq), short: take("short", limits.short), long: take("long", limits.long) };
}
