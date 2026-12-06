// Builds an interactive MCQ quiz from a subject's question bank: pick N random MCQs
// (optionally from chosen chapters), shuffle the options, and keep the correct one.

import { getCatalog } from "./catalog";
import { listSubjects } from "./bank";
import type { Difficulty } from "./types";

export interface QuizQuestion {
  id: string;
  ch: number;
  q: string;
  options: string[];
  answer: number; // index of the correct option after shuffling
  why: string;
}

function shuffle<T>(a: T[], rand: () => number = Math.random): T[] {
  const r = [...a];
  for (let i = r.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [r[i], r[j]] = [r[j], r[i]];
  }
  return r;
}

/** Deterministic RNG so the Daily Challenge is identical for everyone on a given day. */
function mulberry32(seed: number): () => number {
  return () => {
    seed |= 0;
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function todayKey(d = new Date()): string {
  return `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, "0")}-${String(d.getUTCDate()).padStart(2, "0")}`;
}
function dateSeed(d = new Date()): number {
  const s = todayKey(d);
  let h = 2166136261;
  for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619);
  return h >>> 0;
}

export function buildQuiz(
  key: string,
  chapters: number[] | null,
  count: number,
  difficulty?: Difficulty | null,
): QuizQuestion[] {
  const cat = getCatalog(key);
  if (!cat) return [];
  let pool = cat.items.filter(
    (i) => i.type === "mcq" && i.a !== undefined && Array.isArray(i.o) && i.o.length >= 2 && (i.st ?? "cur") === "cur",
  );
  if (chapters && chapters.length) pool = pool.filter((i) => i.ch !== null && chapters.includes(i.ch!));
  if (difficulty) pool = pool.filter((i) => i.diff === difficulty);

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

/** How many MCQs are available for a subject (optionally per chapters / difficulty). */
export function quizAvailable(key: string, chapters: number[] | null, difficulty?: Difficulty | null): number {
  const cat = getCatalog(key);
  if (!cat) return 0;
  const seen = new Set<string>();
  return cat.items.filter((i) => {
    if (i.type !== "mcq" || i.a === undefined || !Array.isArray(i.o) || i.o.length < 2 || (i.st ?? "cur") !== "cur") return false;
    if (chapters && chapters.length && !(i.ch !== null && chapters.includes(i.ch!))) return false;
    if (difficulty && i.diff !== difficulty) return false;
    const k = i.q.trim().toLowerCase();
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  }).length;
}

/**
 * A fixed daily quiz, identical for everyone on a given (UTC) day: a seeded pick of a few
 * subjects, a couple of MCQs from each, with seeded option order.
 */
export function buildDailyChallenge(count = 10): QuizQuestion[] {
  const rand = mulberry32(dateSeed());
  const keys = listSubjects().filter((s) => s.available && s.questionCount > 10).map((s) => s.key);
  if (!keys.length) return [];
  const pickSubjects = shuffle(keys, rand).slice(0, Math.min(5, keys.length));
  const perSubject = Math.ceil(count / pickSubjects.length);

  const out: QuizQuestion[] = [];
  for (const key of pickSubjects) {
    const cat = getCatalog(key);
    if (!cat) continue;
    const seen = new Set<string>();
    const pool = cat.items.filter((i) => {
      if (i.type !== "mcq" || i.a === undefined || !Array.isArray(i.o) || i.o.length < 2 || (i.st ?? "cur") !== "cur") return false;
      const k = i.q.trim().toLowerCase();
      if (seen.has(k)) return false;
      seen.add(k);
      return true;
    });
    for (const i of shuffle(pool, rand).slice(0, perSubject)) {
      const opts = i.o!.map((text, idx) => ({ text, correct: idx === i.a }));
      const sh = shuffle(opts, rand);
      out.push({ id: i.id, ch: i.ch ?? 0, q: i.q, options: sh.map((o) => o.text), answer: sh.findIndex((o) => o.correct), why: i.why ?? "" });
    }
  }
  return shuffle(out, rand).slice(0, count);
}
