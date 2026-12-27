// Data for the Past Papers and Guess Paper (most-repeated / important questions) SEO pages.
// Everything comes from real board papers we already hold, so the pages stay accurate.

import { getCatalog, mostRepeated, paperLabel } from "./catalog";
import { allSeoSubjects, type SeoSubject } from "./seo";

export interface PastPaperRow {
  id: string;
  year: number;
  label: string; // "2024 Group I"
  count: number; // number of questions typed from it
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
export function guessPaperSubjects(): SeoSubject[] {
  return allSeoSubjects().filter((s) => {
    const cat = getCatalog(s.key);
    if (!cat) return false;
    return mostRepeated(cat, "mcq").length + mostRepeated(cat, "short").length + mostRepeated(cat, "long").length > 0;
  });
}

export function seoSubjectByParts(boardId: string, cls: number, subject: string): SeoSubject | null {
  return allSeoSubjects().find((s) => s.board === boardId && s.cls === cls && s.subject === subject) ?? null;
}

export function pastPapersList(key: string): PastPaperRow[] {
  const cat = getCatalog(key);
  if (!cat) return [];
  return [...cat.oldPapers]
    .map((p) => ({ id: p.id, year: p.year, label: paperLabel(p.id, p.board), count: p.items.length }))
    .sort((a, b) => b.year - a.year || a.label.localeCompare(b.label));
}

export function importantQuestions(key: string, limits = { mcq: 15, short: 15, long: 10 }) {
  const cat = getCatalog(key);
  if (!cat) return { mcq: [], short: [], long: [] };
  const ur = (t?: string) => (t ? cat.urdu[t] : undefined);
  const take = (type: "mcq" | "short" | "long", n: number): ImportantQ[] =>
    mostRepeated(cat, type)
      .slice(0, n)
      .map((i) => ({ q: i.q, qUr: ur(i.q), options: i.o, optionsUr: i.o?.map((o: string) => ur(o)), answer: i.a, asked: i.asked ?? 0, ch: i.ch }));
  return { mcq: take("mcq", limits.mcq), short: take("short", limits.short), long: take("long", limits.long) };
}
