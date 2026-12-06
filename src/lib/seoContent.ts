// Turns a board paper pattern into human-readable SEO content: a marks overview, an intro,
// and FAQ entries. All numbers come straight from the official pattern, so pages stay accurate.

import type { BoardPattern } from "./types";
import { boardInfo, getPattern } from "./bank";
import { classTitle, classContext } from "./seo";

export interface PaperOverview {
  totalMarks: number;
  timeMin: number;
  mcqCount: number;
  chapterCount: number;
  rows: { label: string; detail: string; marks: number }[];
  isChapterPaper: boolean;
}

const isChapterType = (t: string) => t === "mcq" || t === "short" || t === "long";

export function paperOverview(p: BoardPattern): PaperOverview {
  const timeMin = p.time.objective_min + p.time.subjective_min;
  const chapterCount = p.chapters.filter((c) => !c.excluded).length;
  const isChapterPaper = p.sections.every((s) => isChapterType(s.type));

  let mcqCount = 0;
  let shortGiven = 0,
    shortAttempt = 0,
    shortMarks = 0;
  let longCount = 0,
    longMarks = 0;
  const mcqMarksEach: number[] = [];

  for (const s of p.sections) {
    if (s.type === "mcq") {
      mcqCount += s.given;
      mcqMarksEach.push(s.marks_each);
    } else if (s.type === "short") {
      shortGiven += s.given;
      shortAttempt += s.attempt;
      shortMarks += s.attempt * s.marks_each;
    } else if (s.type === "long") {
      longCount += 1;
      longMarks += s.parts.reduce((n, pt) => n + pt.marks, 0);
    }
  }

  // Long attempt: from the choice groups when present, else attempt every question.
  let longAttempt = longCount;
  if (p.choice_groups) {
    longAttempt = Object.values(p.choice_groups).reduce((n, g) => n + g.attempt, 0);
  }
  const perLong = longCount ? Math.round(longMarks / longCount) : 0;

  const rows: PaperOverview["rows"] = [];
  const mcqEach = mcqMarksEach[0] ?? 1;
  if (mcqCount) {
    rows.push({
      label: "Multiple Choice Questions (MCQs)",
      detail: `${mcqCount} MCQs, ${mcqEach} mark each`,
      marks: Math.round(mcqCount * mcqEach),
    });
  }
  if (shortGiven) {
    rows.push({
      label: "Short Questions",
      detail: `Attempt any ${shortAttempt} of ${shortGiven}`,
      marks: shortMarks,
    });
  }
  if (longCount) {
    rows.push({
      label: "Long Questions",
      detail: `Attempt any ${longAttempt} of ${longCount}, ${perLong} marks each`,
      marks: perLong * longAttempt,
    });
  }

  return { totalMarks: p.total, timeMin, mcqCount, chapterCount, rows, isChapterPaper };
}

/** "1 hr 30 min" from minutes. */
export function fmtTime(min: number): string {
  const h = Math.floor(min / 60);
  const m = min % 60;
  if (h && m) return `${h} hr ${m} min`;
  if (h) return `${h} hr`;
  return `${m} min`;
}

export function subjectIntro(boardId: string, cls: number, label: string, ov: PaperOverview): string {
  const b = boardInfo(boardId);
  return (
    `Prepare for your ${b.name} ${classTitle(cls)} ${label} examination with PaperBank. ` +
    `Generate unlimited board-pattern papers, model papers and chapter-wise tests for ${label} ` +
    `(${classContext(cls)}), built on the official ${b.syllabus}. ` +
    `Each paper carries the full ${ov.totalMarks} marks and follows the exact marks distribution and ` +
    `pairing scheme of the real ${b.name} examination — ready to download, print or solve online.`
  );
}

export function subjectFaqs(
  boardId: string,
  cls: number,
  subjectKey: string,
  label: string,
): { q: string; a: string }[] {
  const b = boardInfo(boardId);
  const p = getPattern(subjectKey, cls, boardId);
  const ov = p ? paperOverview(p) : null;
  const faqs: { q: string; a: string }[] = [];

  faqs.push({
    q: `What is the paper pattern for ${b.name} ${classTitle(cls)} ${label} in 2027?`,
    a: ov
      ? `The ${b.name} ${classTitle(cls)} ${label} paper is of ${ov.totalMarks} marks` +
        (ov.mcqCount ? `, including ${ov.mcqCount} MCQs` : "") +
        `, and follows the official ${b.syllabus}. PaperBank generates papers that match this exact pattern.`
      : `PaperBank generates ${label} papers that follow the official ${b.syllabus} for ${b.name} ${classTitle(cls)}.`,
  });

  faqs.push({
    q: `How can I generate a ${b.name} ${classTitle(cls)} ${label} model paper for free?`,
    a: `Open the PaperBank generator, choose ${b.name}, ${classTitle(cls)} and ${label}, then click generate. ` +
      `Your first paper is free, and you can download it as a PDF or print it directly.`,
  });

  faqs.push({
    q: `Are these ${label} papers based on the latest 2027 syllabus?`,
    a: `Yes. Every ${label} paper is built on the ${b.syllabus}. Topics removed from the current syllabus are ` +
      `clearly marked, so your papers only cover what is examinable.`,
  });

  faqs.push({
    q: `Can I make chapter-wise tests for ${label}?`,
    a: `Yes. Besides full board papers, PaperBank lets you create chapter-wise and half-book tests for ${label}, ` +
      `so you can prepare one topic at a time.`,
  });

  return faqs;
}
