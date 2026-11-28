// Papers built from questions the teacher picked, and papers rebuilt from old board papers.
import type { Catalog } from "./catalog";
import { liveTopicKeys, poolFor, similar } from "./catalog";
import { rng } from "./generator";
import type { OldPaper, Paper, PaperSection, QItem, Slot } from "./types";

/** One long question as the teacher built it: a part (a) and a part (b), either may be empty. */
export interface LongPick {
  a: string | null;
  b: string | null;
}

export interface Picks {
  mcq: string[];
  short: string[];
  long: LongPick[];
}

export const longIds = (long: LongPick[]) => long.flatMap((p) => [p.a, p.b]).filter(Boolean) as string[];

/** Put one long part into the teacher's questions: fills the first question missing that part, else starts a new one. */
export function addLongPart(long: LongPick[], id: string, part: "a" | "b", into?: number): LongPick[] {
  const next = long.map((p) => ({ ...p }));
  const at = into !== undefined && into < next.length && !next[into][part] ? into : next.findIndex((p) => !p[part]);
  if (at >= 0) next[at][part] = id;
  else next.push(part === "a" ? { a: id, b: null } : { a: null, b: id });
  return next;
}

/** Take one long part out; a question left with no parts is removed. */
export function removeLongPart(long: LongPick[], id: string): LongPick[] {
  return long.map((p) => ({ a: p.a === id ? null : p.a, b: p.b === id ? null : p.b })).filter((p) => p.a || p.b);
}

export interface CustomOptions {
  shortGroupSize: number; // short questions per section, like the board's groups of 8
  shortAttemptPerGroup: number;
  longAttempt: number;
  objectiveMin: number;
  subjectiveMin: number;
}

export const DEFAULT_CUSTOM: CustomOptions = {
  shortGroupSize: 8,
  shortAttemptPerGroup: 5,
  longAttempt: 2,
  objectiveMin: 15,
  subjectiveMin: 105,
};

const chOf = (i?: QItem) => i?.ch ?? 0;


export function buildCustomPaper(cat: Catalog, picks: Picks, opts: CustomOptions, seed: number, cls: number, subject: string): Paper {
  const sections: PaperSection[] = [];
  let qn = 1;
  if (picks.mcq.length) {
    sections.push({
      id: `Q${qn++}`, part: "objective", type: "mcq", title: "Choose the correct option.", instruction: "",
      given: picks.mcq.length, attempt: picks.mcq.length, marksEach: 1,
      slots: picks.mcq.map((id, i) => ({ key: `M-${i}`, type: "mcq", ch: chOf(cat.byId.get(id)), marks: 1, pick: id })),
    });
  }
  const size = Math.max(1, opts.shortGroupSize);
  for (let g = 0; g < picks.short.length; g += size) {
    const ids = picks.short.slice(g, g + size);
    const attempt = Math.min(ids.length, Math.max(1, opts.shortAttemptPerGroup));
    sections.push({
      id: `Q${qn++}`, part: "subjective", type: "short", title: `Write short answers to any ${attempt} questions.`, instruction: "",
      given: ids.length, attempt, marksEach: 2,
      slots: ids.map((id, i) => ({ key: `S-${g + i}`, type: "short", ch: chOf(cat.byId.get(id)), marks: 2, pick: id })),
    });
  }
  const longs = picks.long.filter((p) => p.a || p.b);
  const longAttempt = Math.min(longs.length, Math.max(1, opts.longAttempt));
  longs.forEach((pair, i) => {
    const slots: Slot[] = (["a", "b"] as const).filter((part) => pair[part]).map((part) => {
      const id = pair[part]!;
      const it = cat.byId.get(id);
      return { key: `L-${i}-${part}`, type: "long", ch: chOf(it), part, marks: it?.marks ?? (part === "a" ? 4 : 5), pick: id };
    });
    sections.push({
      id: `Q${qn++}`, part: "subjective", type: "long", title: "", instruction: `Attempt any ${longAttempt} of ${longs.length}`,
      given: 1, attempt: 1, marksEach: slots.reduce((n, s) => n + s.marks, 0), slots,
    });
  });
  // total: MCQs + attempted shorts + attempted long questions (using the most common long-question marks)
  let total = 0;
  for (const s of sections) if (s.type !== "long") total += s.attempt * s.marksEach;
  const longMarks = sections.filter((s) => s.type === "long").map((s) => s.marksEach);
  if (longMarks.length) {
    const freq = new Map<number, number>();
    longMarks.forEach((m) => freq.set(m, (freq.get(m) ?? 0) + 1));
    const common = [...freq.entries()].sort((a, b) => b[1] - a[1] || b[0] - a[0])[0][0];
    total += longAttempt * common;
  }
  return {
    seed, mode: "chapter", subject, cls,
    chapters: [...new Set(sections.flatMap((s) => s.slots.map((x) => x.ch)).filter(Boolean))].sort((a, b) => a - b),
    sections, totalMarks: total,
    time: { objective_min: opts.objectiveMin, subjective_min: opts.subjectiveMin },
    warnings: [],
  };
}

/** Swap one picked question for another unused one of the same type (and long part) from the chosen topics, preferring the same chapter. */
export function swapCustom(paper: Paper, cat: Catalog, topicKeys: Set<string>, slotKey: string, rand: () => number = Math.random): { paper: Paper; swapped: boolean } {
  const used = new Set(paper.sections.flatMap((s) => s.slots.map((x) => x.pick)).filter(Boolean) as string[]);
  let swapped = false;
  const sections = paper.sections.map((s) => ({
    ...s,
    slots: s.slots.map((sl) => {
      if (sl.key !== slotKey) return sl;
      const pool = poolFor(cat, topicKeys, sl.type).filter((i) => !used.has(i.id) && (sl.type !== "long" || i.part === sl.part));
      const same = pool.filter((i) => i.ch === sl.ch);
      const from = same.length ? same : pool;
      if (!from.length) return sl;
      swapped = true;
      const pick = from[Math.floor(rand() * from.length)];
      return { ...sl, pick: pick.id, ch: pick.ch ?? sl.ch, marks: sl.type === "long" ? pick.marks ?? sl.marks : sl.marks };
    }),
  }));
  return { paper: { ...paper, sections }, swapped };
}

/** Rebuild an old board paper in our paper layout. */
export function oldPaperToPaper(op: OldPaper, cls: number, subject: string): Paper {
  const mcq = op.items.filter((i) => i.type === "mcq");
  const sections: PaperSection[] = [];
  sections.push({
    id: "Q1", part: "objective", type: "mcq", title: "Choose the correct option.", instruction: "",
    given: mcq.length, attempt: mcq.length, marksEach: 1,
    slots: mcq.map((i) => ({ key: i.id, type: "mcq", ch: i.ch ?? 0, marks: 1, pick: i.id })),
  });
  // 2022 (smart syllabus year): any 4 of 8 short questions for 10 marks, i.e. 2.5 marks each
  const attemptShort = op.year === 2022 ? 4 : 5;
  const shortMarks = op.year === 2022 ? 2.5 : 2;
  for (const qn of ["2", "3", "4"]) {
    const items = op.items.filter((i) => i.type === "short" && i.no.startsWith(`${qn}.`));
    if (!items.length) continue;
    sections.push({
      id: `Q${qn}`, part: "subjective", type: "short", title: `Write short answers to any ${attemptShort} questions.`, instruction: "",
      given: items.length, attempt: attemptShort, marksEach: shortMarks,
      slots: items.map((i) => ({ key: i.id, type: "short", ch: i.ch ?? 0, marks: shortMarks, pick: i.id })),
    });
  }
  for (const qn of ["5", "6", "7"]) {
    const parts = op.items.filter((i) => i.type === "long" && i.no.startsWith(qn));
    if (!parts.length) continue;
    sections.push({
      id: `Q${qn}`, part: "subjective", type: "long", title: "", instruction: "Attempt any 2 of 3",
      given: 1, attempt: 1, marksEach: parts.reduce((n, p) => n + (p.marks ?? 0), 0),
      slots: parts.map((p) => ({ key: p.id, type: "long", ch: p.ch ?? 0, part: p.no.endsWith("a") ? "a" : "b", marks: p.marks ?? 0, pick: p.id })),
    });
  }
  const short = sections.filter((s) => s.type === "short").reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const long9 = sections.filter((s) => s.type === "long")[0]?.marksEach ?? 9;
  return {
    seed: 1, mode: "board", subject, cls, chapters: [], sections,
    totalMarks: mcq.length + short + 2 * long9,
    time: { objective_min: 15, subjective_min: 105 }, warnings: [],
  };
}

/**
 * Remix an old board paper: same layout, same chapter in each place, but every question is replaced
 * by a different one from the 2027 syllabus (our textbook questions or other board questions).
 * Places whose old question is not in the new book get a question from another chapter of the paper.
 */
export function remixOldPaper(cat: Catalog, op: OldPaper, seed: number, cls: number, subject: string): Paper {
  const base = oldPaperToPaper(op, cls, subject);
  const rand = rng(seed);
  const live = liveTopicKeys(cat);
  const oldKeys = new Set(op.items.map((i) => `${i.type}|${i.key}`));
  const used = new Set<string>();
  const chapters = [...new Set(op.items.filter((i) => i.st === "cur" && i.ch).map((i) => i.ch as number))];
  const pools = { mcq: poolFor(cat, live, "mcq"), short: poolFor(cat, live, "short"), long: poolFor(cat, live, "long") };
  const missing: string[] = [];
  const sections = base.sections.map((s) => ({
    ...s,
    slots: s.slots.map((sl) => {
      const old = sl.pick ? cat.byId.get(sl.pick) : undefined;
      const fresh = pools[sl.type].filter(
        (i) => !used.has(i.id) && !(i.source === "board" && oldKeys.has(`${i.type}|${i.key}`)) && (sl.type !== "long" || i.part === sl.part),
      );
      const inSyllabus = old?.st === "cur" && old.ch;
      const tiers = inSyllabus
        ? [fresh.filter((i) => i.ch === old!.ch && i.sec === old!.sec), fresh.filter((i) => i.ch === old!.ch), fresh]
        : [fresh.filter((i) => i.ch !== null && chapters.includes(i.ch)), fresh];
      const pickedText = [...used].map((id) => cat.byId.get(id)!.q);
      const notAlike = (l: QItem[]) => l.filter((i) => !pickedText.some((t) => similar(t, i.q)));
      const from = tiers.map(notAlike).find((t) => t.length) ?? tiers.find((t) => t.length) ?? [];
      if (!from.length) {
        missing.push(sl.key);
        return { ...sl, pick: null };
      }
      const pick = from[Math.floor(rand() * from.length)];
      used.add(pick.id);
      return { ...sl, pick: pick.id, ch: pick.ch ?? sl.ch, marks: sl.marks };
    }),
  }));
  return { ...base, seed, mode: "chapter", sections, chapters: chapters.sort((a, b) => a - b), warnings: missing.length ? [`${missing.length} places could not be filled.`] : [] };
}
