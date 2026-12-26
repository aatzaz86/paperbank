// Data for the chapter-wise SEO pages (e.g. /punjab-board/9th-class/physics/chapter-9-nature-of-science).
// Only chapter-engine subjects (numbered chapters with mcq/short/long questions) get chapter pages;
// task subjects (English, Urdu, Islamiat, Tarjuma) use lessons and are handled separately.

import { getBank, getPattern } from "./bank";
import { getCatalog } from "./catalog";
import type { Topic } from "./types";
import { isTaskPattern } from "./lang";
import { allSeoSubjects, type SeoSubject, chapterSlug } from "./seo";

export interface SeoChapter {
  no: number;
  name: string;
  slug: string;
  path: string;
  mcqCount: number;
  shortCount: number;
  longCount: number;
  excluded: boolean;
}

export interface ChapterQ {
  q: string;
  ans?: string;
  options?: string[];
  answer?: number;
}

/** Subjects whose paper uses the chapter engine (so chapter pages make sense). */
export function chapterEngineSubjects(): SeoSubject[] {
  return allSeoSubjects().filter((s) => {
    if (!s.available) return false;
    const pattern = getPattern(s.subject, s.cls, s.board);
    return Boolean(pattern) && !isTaskPattern(pattern!);
  });
}

/** Chapters of one subject that have questions (so the page is never thin). */
export function seoChaptersFor(s: SeoSubject): SeoChapter[] {
  const bank = getBank(s.key);
  const pattern = getPattern(s.subject, s.cls, s.board);
  if (!bank || !pattern) return [];
  return pattern.chapters
    .filter((c) => c.no > 0)
    .map((c) => {
      const mcqCount = bank.mcq.filter((q) => q.ch === c.no).length;
      const shortCount = bank.short.filter((q) => q.ch === c.no).length;
      const longCount = bank.long.filter((q) => q.ch === c.no).length;
      return {
        no: c.no,
        name: c.name,
        slug: chapterSlug(c.no, c.name),
        path: `${s.path}/${chapterSlug(c.no, c.name)}`,
        mcqCount,
        shortCount,
        longCount,
        excluded: Boolean(c.excluded),
      };
    })
    .filter((c) => c.mcqCount + c.shortCount > 0);
}

/** Topics (sections) and sample questions for one chapter page. */
export function chapterContent(s: SeoSubject, no: number, limits = { short: 12, mcq: 8 }) {
  const bank = getBank(s.key);
  const cat = getCatalog(s.key);
  const topics: Topic[] = (cat?.topics?.[no] ?? []).filter((t) => !t.removed);
  const shortQs: ChapterQ[] = bank
    ? bank.short.filter((q) => q.ch === no).slice(0, limits.short).map((q) => ({ q: q.q, ans: q.ans }))
    : [];
  const mcqs: ChapterQ[] = bank
    ? bank.mcq
        .filter((q) => q.ch === no && Array.isArray(q.o) && typeof q.a === "number")
        .slice(0, limits.mcq)
        .map((q) => ({ q: q.q, options: q.o, answer: q.a }))
    : [];
  return { topics, shortQs, mcqs };
}
