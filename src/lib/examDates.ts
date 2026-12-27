// 2027 annual exam dates shown on board, class and subject pages (the "exam dates" box).
// Only dates we have a source for are listed; boards or classes with no entry show no box.
// Update `checked` and the entries whenever a board publishes its date sheet.

export interface ExamDate {
  cls: number;
  label: string; // "Class 10 (Matric Part II)"
  date: string; // as it should read on the page
  note?: string; // "proposed", "tentative" ...
  source: { name: string; url: string };
}

export const EXAM_DATES_CHECKED = "27 December 2026";

const PUNJAB: ExamDate[] = [
  {
    cls: 10,
    label: "Class 10 (Matric Part II)",
    date: "16 March 2027",
    source: { name: "TechJuice, PBCC notification", url: "https://techjuice.pk/punjab-announces-matric-exam-starting-date-for-2027" },
  },
  {
    cls: 9,
    label: "Class 9 (Matric Part I)",
    date: "5 April 2027",
    note: "proposed",
    source: { name: "Eduvision", url: "https://www.eduvision.edu.pk/edu_news/punjab-announces-matric-and-intermediate-exam-schedule-for-2027-news-4622" },
  },
  {
    cls: 12,
    label: "Class 12 (Inter Part II)",
    date: "May 2027",
    note: "proposed, exact day not announced",
    source: { name: "Eduvision", url: "https://www.eduvision.edu.pk/edu_news/punjab-announces-matric-and-intermediate-exam-schedule-for-2027-news-4622" },
  },
];

const FEDERAL: ExamDate[] = [
  {
    cls: 10,
    label: "SSC annual exams (Class 9 and 10)",
    date: "18 March 2027",
    note: "tentative",
    source: { name: "Result.pk, FBISE admission schedule", url: "https://www.result.pk/educom/fbise-ssc-2027-admission-schedule-out-exams-mar-18-65174.htm" },
  },
];

const BY_BOARD: Record<string, ExamDate[]> = { punjab: PUNJAB, federal: FEDERAL };

/** The board's dates, with the given class's own date first (FBISE SSC covers classes 9 and 10). */
export function examDatesFor(board: string, cls?: number): ExamDate[] {
  const all = BY_BOARD[board] ?? [];
  if (cls == null) return all;
  const own = (d: ExamDate) => d.cls === cls || (board === "federal" && d.cls === 10 && cls === 9);
  const mine = all.filter(own);
  if (!mine.length) return [];
  return [...mine, ...all.filter((d) => !own(d))];
}
