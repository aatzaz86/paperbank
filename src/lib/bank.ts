// Data access. Today the banks are JSON files bundled with the app;
// later these functions will read from the database (Supabase) instead,
// and the rest of the app will not need to change.
import patternsFile from "@/data/patterns.json";
import physics9 from "@/data/banks/punjab-9-physics.json";
import chemistry9 from "@/data/banks/punjab-9-chemistry.json";
import biology9 from "@/data/banks/punjab-9-biology.json";
import mathematics9 from "@/data/banks/punjab-9-mathematics.json";
import computer9 from "@/data/banks/punjab-9-computer.json";
import physics10 from "@/data/banks/punjab-10-physics.json";
import physics11 from "@/data/banks/punjab-11-physics.json";
import physics12 from "@/data/banks/punjab-12-physics.json";
import mathematics12 from "@/data/banks/punjab-12-mathematics.json";
import chemistry12 from "@/data/banks/punjab-12-chemistry.json";
import biology12 from "@/data/banks/punjab-12-biology.json";
import computer12 from "@/data/banks/punjab-12-computer.json";
import pakstudies12 from "@/data/banks/punjab-12-pakstudies.json";
import mathematics11 from "@/data/banks/punjab-11-mathematics.json";
import biology11 from "@/data/banks/punjab-11-biology.json";
import chemistry11 from "@/data/banks/punjab-11-chemistry.json";
import computer11 from "@/data/banks/punjab-11-computer.json";
import islamiat11 from "@/data/banks/punjab-11-islamiat.json";
import chemistry10 from "@/data/banks/punjab-10-chemistry.json";
import pakstudies10 from "@/data/banks/punjab-10-pakstudies.json";
import mathematics10 from "@/data/banks/punjab-10-mathematics.json";
import biology10 from "@/data/banks/punjab-10-biology.json";
import computer10 from "@/data/banks/punjab-10-computer.json";
import english9 from "@/data/banks/punjab-9-english.json";
import english10 from "@/data/banks/punjab-10-english.json";
import urdu10 from "@/data/banks/punjab-10-urdu.json";
import urdu9 from "@/data/banks/punjab-9-urdu.json";
import islamiat9 from "@/data/banks/punjab-9-islamiat.json";
import tarjuma9 from "@/data/banks/punjab-9-tarjuma.json";
import tarjuma10 from "@/data/banks/punjab-10-tarjuma.json";
import tarjuma11 from "@/data/banks/punjab-11-tarjuma.json";
import tarjuma12 from "@/data/banks/punjab-12-tarjuma.json";
import english11 from "@/data/banks/punjab-11-english.json";
import english12 from "@/data/banks/punjab-12-english.json";
import urdu12 from "@/data/banks/punjab-12-urdu.json";
import urdu11 from "@/data/banks/punjab-11-urdu.json";
import type { AnyQuestion, BoardPattern, QuestionBank, QuestionType } from "./types";

const BANKS: Record<string, QuestionBank> = {
  "punjab-9-physics": physics9 as QuestionBank,
  "punjab-9-chemistry": chemistry9 as QuestionBank,
  "punjab-9-biology": biology9 as QuestionBank,
  "punjab-9-mathematics": mathematics9 as unknown as QuestionBank,
  "punjab-9-computer": computer9 as unknown as QuestionBank,
  "punjab-10-physics": physics10 as unknown as QuestionBank,
  "punjab-11-physics": physics11 as unknown as QuestionBank,
  "punjab-12-physics": physics12 as unknown as QuestionBank,
  "punjab-12-mathematics": mathematics12 as unknown as QuestionBank,
  "punjab-12-chemistry": chemistry12 as unknown as QuestionBank,
  "punjab-12-biology": biology12 as unknown as QuestionBank,
  "punjab-12-computer": computer12 as unknown as QuestionBank,
  "punjab-12-pakstudies": pakstudies12 as unknown as QuestionBank,
  "punjab-11-mathematics": mathematics11 as unknown as QuestionBank,
  "punjab-11-biology": biology11 as unknown as QuestionBank,
  "punjab-11-chemistry": chemistry11 as unknown as QuestionBank,
  "punjab-11-computer": computer11 as unknown as QuestionBank,
  "punjab-11-islamiat": islamiat11 as unknown as QuestionBank,
  "punjab-10-chemistry": chemistry10 as unknown as QuestionBank,
  "punjab-10-pakstudies": pakstudies10 as unknown as QuestionBank,
  "punjab-10-mathematics": mathematics10 as unknown as QuestionBank,
  "punjab-10-biology": biology10 as unknown as QuestionBank,
  "punjab-10-computer": computer10 as unknown as QuestionBank,
  "punjab-9-english": english9 as unknown as QuestionBank,
  "punjab-10-english": english10 as unknown as QuestionBank,
  "punjab-10-urdu": urdu10 as unknown as QuestionBank,
  "punjab-9-urdu": urdu9 as unknown as QuestionBank,
  "punjab-9-islamiat": islamiat9 as unknown as QuestionBank,
  "punjab-9-tarjuma": tarjuma9 as unknown as QuestionBank,
  "punjab-10-tarjuma": tarjuma10 as unknown as QuestionBank,
  "punjab-11-tarjuma": tarjuma11 as unknown as QuestionBank,
  "punjab-12-tarjuma": tarjuma12 as unknown as QuestionBank,
  "punjab-11-english": english11 as unknown as QuestionBank,
  "punjab-12-english": english12 as unknown as QuestionBank,
  "punjab-12-urdu": urdu12 as unknown as QuestionBank,
  "punjab-11-urdu": urdu11 as unknown as QuestionBank,
};

export interface SubjectEntry {
  key: string;
  board: string;
  cls: number;
  subject: string;
  label: string;
  available: boolean;
  questionCount: number;
}

const LABELS: Record<string, string> = {
  physics: "Physics",
  chemistry: "Chemistry",
  biology: "Biology",
  mathematics: "Mathematics",
  computer: "Computer Science & Entrepreneurship",
  english: "English",
  urdu: "Urdu",
  islamiat: "Islamiat",
  tarjuma: "Tarjuma-tul-Quran",
  pakstudies: "Pakistan Studies",
};

export function listSubjects(): SubjectEntry[] {
  const patterns = (patternsFile as { patterns: BoardPattern[] }).patterns;
  return patterns.map((p) => {
    const key = `punjab-${p.class}-${p.subject}`;
    const bank = BANKS[key];
    return {
      key,
      board: "punjab",
      cls: p.class,
      subject: p.subject,
      label: LABELS[p.subject] ?? p.subject,
      available: Boolean(bank),
      questionCount: bank ? bank.mcq.length + bank.short.length + bank.long.length : 0,
    };
  });
}

export function getBank(key: string): QuestionBank | null {
  return BANKS[key] ?? null;
}

export function getPattern(subject: string, cls: number): BoardPattern | null {
  const patterns = (patternsFile as { patterns: BoardPattern[] }).patterns;
  return patterns.find((p) => p.subject === subject && p.class === cls) ?? null;
}

/** Index every question by id for quick lookup. */
export function indexBank(bank: QuestionBank): Map<string, { type: QuestionType; q: AnyQuestion }> {
  const m = new Map<string, { type: QuestionType; q: AnyQuestion }>();
  bank.mcq.forEach((q) => m.set(q.id, { type: "mcq", q }));
  bank.short.forEach((q) => m.set(q.id, { type: "short", q }));
  bank.long.forEach((q) => m.set(q.id, { type: "long", q }));
  return m;
}

/** Chapters that have at least one question of any type. */
export function chaptersInBank(bank: QuestionBank): number[] {
  const s = new Set<number>();
  [...bank.mcq, ...bank.short, ...bank.long].forEach((q) => s.add(q.ch));
  return [...s].sort((a, b) => a - b);
}
