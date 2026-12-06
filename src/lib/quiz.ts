// Builds an interactive MCQ quiz from a subject's question bank: pick N random MCQs
// (optionally from chosen chapters), shuffle the options, and keep the correct one.

import { getCatalog } from "./catalog";

export interface QuizQuestion {
  id: string;
  ch: number;
  q: string;
  options: string[];
  answer: number; // index of the correct option after shuffling
  why: string;
}

function shuffle<T>(a: T[]): T[] {
  const r = [...a];
  for (let i = r.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [r[i], r[j]] = [r[j], r[i]];
  }
  return r;
}

export function buildQuiz(key: string, chapters: number[] | null, count: number): QuizQuestion[] {
  const cat = getCatalog(key);
  if (!cat) return [];
  let pool = cat.items.filter(
    (i) => i.type === "mcq" && i.a !== undefined && Array.isArray(i.o) && i.o.length >= 2 && (i.st ?? "cur") === "cur",
  );
  if (chapters && chapters.length) pool = pool.filter((i) => i.ch !== null && chapters.includes(i.ch!));

  // One question per distinct stem (a board MCQ and a textbook MCQ can ask the same thing).
  const seen = new Set<string>();
  const unique = pool.filter((i) => {
    const k = i.q.trim().toLowerCase();
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });

  const chosen = shuffle(unique).slice(0, count);
  return chosen.map((i) => {
    const opts = i.o!.map((text, idx) => ({ text, correct: idx === i.a }));
    const sh = shuffle(opts);
    return {
      id: i.id,
      ch: i.ch ?? 0,
      q: i.q,
      options: sh.map((o) => o.text),
      answer: sh.findIndex((o) => o.correct),
      why: i.why ?? "",
    };
  });
}

/** How many MCQs are available for a subject (optionally per chapters). */
export function quizAvailable(key: string, chapters: number[] | null): number {
  const cat = getCatalog(key);
  if (!cat) return 0;
  const seen = new Set<string>();
  return cat.items.filter((i) => {
    if (i.type !== "mcq" || i.a === undefined || !Array.isArray(i.o) || i.o.length < 2 || (i.st ?? "cur") !== "cur") return false;
    if (chapters && chapters.length && !(i.ch !== null && chapters.includes(i.ch!))) return false;
    const k = i.q.trim().toLowerCase();
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  }).length;
}
