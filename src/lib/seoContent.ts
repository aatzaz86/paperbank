// Turns a board paper pattern into human-readable SEO content: a marks overview, an intro,
// and FAQ entries. All numbers come straight from the official pattern, so pages stay accurate.

import type { BoardPattern, McqOrShortSection } from "./types";
import { boardInfo, getPattern } from "./bank";
import { classTitle, classContextFlat } from "./seo";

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
  // short blocks with their own marks (Balochistan Class 10 chemistry: 5 blanks at 1 mark, then any 10 of 12 at 3 marks)
  const shortSecs = p.sections.filter((s) => s.type === "short") as McqOrShortSection[];
  if (shortGiven && new Set(shortSecs.map((s) => s.marks_each)).size > 1) {
    const labelOf = (k?: string) => (k === "blank" ? "Fill in the Blanks" : k === "term" ? "Define the Terms" : k === "symbol" ? "Meanings of Symbols" : k === "tf" ? "True / False" : k === "match" ? "Match the Columns" : "Short Questions");
    for (const s of shortSecs)
      rows.push({
        label: labelOf(s.kind),
        detail: s.attempt === s.given ? `${s.given} questions, ${s.marks_each} mark${s.marks_each === 1 ? "" : "s"} each` : `Attempt any ${s.attempt} of ${s.given}, ${s.marks_each} marks each`,
        marks: s.attempt * s.marks_each,
      });
  } else if (shortGiven) {
    rows.push({
      label: "Short Questions",
      detail: `Attempt any ${shortAttempt} of ${shortGiven}`,
      marks: shortMarks,
    });
  }
  // blocks of long questions with their own marks (Balochistan Class 10 physics: any 3 at 5 marks, any 3 numericals at 4)
  const longSecs = p.sections.filter((s) => s.type === "long");
  const groups = Object.values(p.choice_groups ?? {});
  const mixedLong = groups.length > 1 && new Set(longSecs.map((s) => s.marks_each)).size > 1;
  if (mixedLong) {
    for (const g of groups) {
      const secs = longSecs.filter((s) => g.of.includes(s.id));
      if (!secs.length) continue;
      rows.push({ label: "Long Questions", detail: `Attempt any ${g.attempt} of ${secs.length}, ${secs[0].marks_each} marks each`, marks: g.attempt * secs[0].marks_each });
    }
  } else if (longCount && groups.length > 1 && groups.every((g) => g.attempt === 1 && g.of.length === 2)) {
    // every long question is one of two choices (Balochistan Class 11 computer, Class 10 biology)
    rows.push({
      label: "Long Questions",
      detail: `${groups.length} questions, one of two choices in each, ${perLong} marks each`,
      marks: perLong * longAttempt,
    });
  } else if (longCount) {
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
    `Generate unlimited board-pattern papers, model papers and chapter-wise tests for ${classTitle(cls)} ${label} ` +
    `(${classContextFlat(cls)}), all set to the ${b.syllabus}. ` +
    (boardId === "punjab"
      ? `Each paper carries the full ${ov.totalMarks} marks and uses the same marks distribution and ` +
        `pairing scheme as the real ${b.name} exam, ready to download, print or solve online.`
      : `Each paper carries the full ${ov.totalMarks} marks and follows the ${b.name} paper pattern, ` +
        `ready to download, print or solve online.`)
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
        (boardId === "punjab"
          ? `, and follows the official ${b.syllabus}. PaperBank generates papers that match this exact pattern.`
          : `, built on the ${b.syllabus}. PaperBank generates papers on this pattern; its Paper Pattern page says which parts come from the board.`)
      : `PaperBank generates ${label} papers that follow the ${boardId === "punjab" ? "official " : ""}${b.syllabus} for ${b.name} ${classTitle(cls)}.`,
  });

  faqs.push({
    q: `How can I generate a ${b.name} ${classTitle(cls)} ${label} model paper for free?`,
    a: `Open the PaperBank generator, choose ${b.name}, ${classTitle(cls)} and ${label}, then click generate. ` +
      `You can make two papers free every day, download them as PDF or Word files, or print them directly.`,
  });

  faqs.push({
    q: `Are these ${label} papers based on the latest 2027 syllabus?`,
    // TODO(Mian): your call, left as it is: "Topics that have been removed are clearly marked".
    a: `Yes. Every ${label} paper follows the ${b.syllabus}. Topics that have been removed are ` +
      `clearly marked, so your papers only cover what is examinable.`,
  });

  faqs.push({
    q: `Can I make chapter-wise tests for ${label}?`,
    a: `Yes. Besides full board papers, PaperBank lets you create chapter-wise and half-book tests for ${label}, ` +
      `so you can prepare one topic at a time.`,
  });

  return faqs;
}
