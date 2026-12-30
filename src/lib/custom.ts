// Papers built from questions the teacher picked, and papers rebuilt from old board papers.
import type { Catalog } from "./catalog";
import { isExerciseSubject, liveTopicKeys, poolFor, similar, dropDuplicateMcqs } from "./catalog";
import { rng, shuffle } from "./generator";
import { getPattern } from "./bank";
import type { BoardPattern, LongSection, McqOrShortSection, OldPaper, Paper, PaperSection, QItem, QuestionType, Slot } from "./types";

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
  /** Board short sections of different sizes (Pakistan Studies: 12/8, 12/8, 13/9); used first, then shortGroupSize. */
  shortGroups?: { given: number; attempt: number; marks?: number; kind?: string; title?: string; titleUr?: string }[];
  /** Board long-question blocks of different marks (Balochistan Class 10 physics: any 3 of 5 at 5 marks, any 3 of 4 numericals at 4). */
  longGroups?: { given: number; attempt: number; marks: number; kind?: string; chapters?: number[] }[];
  /** Marks of one MCQ when not 1 (Sindh Biology XI-XII: half a mark each, as in the BIEK Botany and Zoology papers). */
  mcqMarks?: number;
  /** Marks of one short question (Punjab 2; Sindh 3). */
  shortMarks?: number;
  /** Only short questions of this kind fill plain short groups (Balochistan Class 10: "short", not "term" or "blank"). */
  shortKind?: string;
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


/**
 * All of the chosen chapters' exercise questions, pre-selected — used by the "Exercise" option. In an
 * exercise-only subject (Pakistan Studies) that is the whole bank; elsewhere it is the questions marked ex
 * (the book's end-of-chapter exercise), leaving out board questions and any exercise item removed from the
 * 2027 syllabus. The teacher can then trim it.
 */
export function exercisePicks(cat: Catalog, topicKeys: Set<string>): Picks {
  const only = isExerciseSubject(cat.key) ? () => true : (i: QItem) => !!i.ex && i.st !== "rem";
  const pool = (t: QuestionType) => poolFor(cat, topicKeys, t).filter(only);
  const mcq = dropDuplicateMcqs(pool("mcq")).map((i) => i.id);
  const short = pool("short").map((i) => i.id);
  const longPool = pool("long");
  const as = longPool.filter((i) => i.part === "a");
  const bs = longPool.filter((i) => i.part === "b");
  const usedB = new Set<string>();
  const long: LongPick[] = as.map((a) => {
    const b = bs.find((x) => x.ch === a.ch && !usedB.has(x.id)) ?? bs.find((x) => !usedB.has(x.id));
    if (b) usedB.add(b.id);
    return { a: a.id, b: b?.id ?? null };
  });
  for (const b of bs) if (!usedB.has(b.id)) long.push({ a: null, b: b.id });
  return { mcq, short, long };
}

export function buildCustomPaper(cat: Catalog, picks: Picks, opts: CustomOptions, seed: number, cls: number, subject: string): Paper {
  const sections: PaperSection[] = [];
  let qn = 1;
  if (picks.mcq.length) {
    sections.push({
      id: `Q${qn++}`, part: "objective", type: "mcq", title: "Choose the correct option.", instruction: "",
      given: picks.mcq.length, attempt: picks.mcq.length, marksEach: opts.mcqMarks ?? 1,
      slots: picks.mcq.map((id, i) => ({ key: `M-${i}`, type: "mcq", ch: chOf(cat.byId.get(id)), marks: opts.mcqMarks ?? 1, pick: id })),
    });
  }
  const size = Math.max(1, opts.shortGroupSize);
  for (let g = 0, k = 0; g < picks.short.length; k++) {
    const grp = opts.shortGroups?.[k];
    const ids = picks.short.slice(g, g + Math.max(1, grp?.given ?? size));
    const attempt = Math.min(ids.length, Math.max(1, grp?.attempt ?? opts.shortAttemptPerGroup));
    const marks = grp?.marks ?? opts.shortMarks ?? 2;
    sections.push({
      id: `Q${qn++}`, part: "subjective", type: "short", title: grp?.title ?? `Write short answers to any ${attempt} questions.`, instruction: "",
      ...(grp?.titleUr ? { titleUr: grp.titleUr } : {}),
      given: ids.length, attempt, marksEach: marks,
      slots: ids.map((id, i) => ({ key: `S-${g + i}`, type: "short", ch: chOf(cat.byId.get(id)), marks, pick: id, ...((grp?.kind ?? opts.shortKind) ? { only: grp?.kind ?? opts.shortKind } : {}) })),
    });
    g += ids.length;
  }
  const longs = picks.long.filter((p) => p.a || p.b);
  if (opts.longGroups?.length) {
    // board blocks of whole long questions with their own marks (any 3 of 5 at 5 marks, then any 3 of 4 at 4 marks)
    let total = 0;
    for (const s of sections) total += s.attempt * s.marksEach;
    let k = 0;
    const named = opts.longGroups.length > 1;
    for (const g of opts.longGroups) {
      const mine = longs.slice(k, k + g.given);
      k += mine.length;
      if (!mine.length) continue;
      const attempt = Math.min(mine.length, Math.max(1, g.attempt));
      const first = qn;
      const ins = named && mine.length > 1 ? `Attempt any ${attempt} of questions ${first}–${first + mine.length - 1}` : `Attempt any ${attempt} of ${mine.length}`;
      for (const [i, pair] of mine.entries()) {
        const id = (pair.a ?? pair.b)!;
        const it = cat.byId.get(id);
        sections.push({
          id: `Q${qn++}`, part: "subjective", type: "long", title: "", instruction: ins, given: 1, attempt: 1, marksEach: g.marks,
          slots: [{ key: `L-${k - mine.length + i}-a`, type: "long", ch: chOf(it), part: "a", marks: g.marks, pick: id, ...(g.kind ? { only: g.kind } : {}) }],
        });
      }
      total += attempt * g.marks;
    }
    return {
      seed, mode: "chapter", subject, cls,
      chapters: [...new Set(sections.flatMap((s) => s.slots.map((x) => x.ch)).filter(Boolean))].sort((a, b) => a - b),
      sections, totalMarks: total,
      time: { objective_min: opts.objectiveMin, subjective_min: opts.subjectiveMin },
      warnings: [],
    };
  }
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
    // whole long questions (no part (b) in the book's bank) print as one question with parts (i), (ii)...
    longAsOne: (cat.bank.long.length > 0 && !cat.bank.long.some((q) => q.part === "b")) || undefined,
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
      const pool = poolFor(cat, topicKeys, sl.type).filter((i) => !used.has(i.id) && (sl.type !== "long" || i.part === sl.part) && (!sl.only || i.kind === sl.only));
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

/** The questions the teacher can choose from for a chapter-subject slot: every live question of the same
 * chapter, type and part, so they can pick the exact MCQ / short / long question for that place. */
export function customSlotChoices(cat: Catalog, paper: Paper, slotKey: string): QItem[] {
  // leave out questions already used elsewhere in the paper, so choosing one can't create a duplicate
  const used = new Set<string>();
  paper.sections.forEach((s) => s.slots.forEach((y) => y.pick && y.key !== slotKey && used.add(y.pick)));
  for (const s of paper.sections) {
    const sl = s.slots.find((x) => x.key === slotKey);
    if (sl && sl.pick) {
      const pool = poolFor(cat, liveTopicKeys(cat), sl.type).filter((i) => i.ch === sl.ch && (sl.type !== "long" || i.part === sl.part) && (!sl.only || i.kind === sl.only) && !used.has(i.id));
      return pool.length ? pool : [cat.byId.get(sl.pick)!].filter(Boolean);
    }
  }
  return [];
}

/** Put a specific chosen question into a chapter-subject slot. */
export function chooseCustom(paper: Paper, cat: Catalog, slotKey: string, qId: string): Paper {
  const q = cat.byId.get(qId);
  const set = (sl: Slot): Slot => (sl.key === slotKey ? { ...sl, pick: qId, ch: q?.ch ?? sl.ch, marks: sl.type === "long" ? q?.marks ?? sl.marks : sl.marks } : sl);
  return { ...paper, sections: paper.sections.map((s) => ({ ...s, slots: s.slots.map(set) })) };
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
  // usually any 5 of 8 short questions at 2 marks; some years differ (physics 2022: any 4 for 10 marks)
  const attemptShort = op.shortAttempt ?? 5;
  const shortMarks = op.shortMarks ?? 2;
  for (const qn of ["2", "3", "4"]) {
    const items = op.items.filter((i) => i.type === "short" && i.no.startsWith(`${qn}.`));
    if (!items.length) continue;
    sections.push({
      id: `Q${qn}`, part: "subjective", type: "short", title: `Write short answers to any ${attemptShort} questions.`, instruction: "",
      given: items.length, attempt: attemptShort, marksEach: shortMarks,
      slots: items.map((i) => ({ key: i.id, type: "short", ch: i.ch ?? 0, marks: shortMarks, pick: i.id })),
    });
  }
  for (const qn of ["5", "6", "7", "8", "9"]) {
    const parts = op.items.filter((i) => i.type === "long" && i.no.replace(/[ab]$/, "") === qn);
    if (!parts.length) continue;
    sections.push({
      id: `Q${qn}`, part: "subjective", type: "long", title: "", instruction: op.longNote ?? "Attempt any 2 of 3",
      given: 1, attempt: 1, marksEach: parts.reduce((n, p) => n + (p.marks ?? 0), 0),
      slots: parts.map((p) => ({ key: p.id, type: "long", ch: p.ch ?? 0, part: p.no.endsWith("b") ? "b" : "a", marks: p.marks ?? 0, pick: p.id })),
    });
  }
  const short = sections.filter((s) => s.type === "short").reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const long9 = sections.filter((s) => s.type === "long")[0]?.marksEach ?? 9;
  return {
    seed: 1, mode: "board", subject, cls, chapters: [], sections,
    totalMarks: mcq.length + short + (op.longAttempt ?? 2) * long9,
    time: { objective_min: 15, subjective_min: 105 }, warnings: [],
  };
}

/**
 * Remix an old board paper: same layout, same chapter in each place, but every question is replaced
 * by a different one from the 2027 syllabus (our textbook questions or other board questions).
 * Places whose old question is not in the new book get a question from another chapter of the paper.
 */
export function remixOldPaper(cat: Catalog, op: OldPaper, seed: number, cls: number, subject: string): Paper {
  // the remix is a paper for the 2027 exam, so it follows today's rules even when the old paper did not
  // (2022 smart-syllabus papers asked fewer long questions; a scan may have unreadable MCQs)
  const pattern = getPattern(subject, cls);
  const nowLong = Object.values(pattern?.choice_groups ?? {}).reduce((n, g) => n + g.attempt, 0);
  const like = cat.oldPapers.find((o) => o.longAttempt === nowLong && o.longNote);
  const rules = nowLong && (op.longAttempt ?? 2) !== nowLong ? { ...op, longAttempt: nowLong, longNote: like?.longNote ?? `Attempt any ${nowLong} questions.` } : op;
  const base = oldPaperToPaper(rules, cls, subject);
  const mcqNow = (pattern?.sections.find((x) => x.type === "mcq") as McqOrShortSection | undefined)?.given ?? 0;
  const q1 = base.sections.find((x) => x.type === "mcq");
  if (q1 && q1.slots.length < mcqNow) {
    const extra = mcqNow - q1.slots.length;
    q1.slots = [...q1.slots, ...Array.from({ length: extra }, (_, k): Slot => ({ key: `Q1-x${k + 1}`, type: "mcq", ch: 0, marks: 1, pick: null }))];
    q1.given = q1.attempt = q1.slots.length;
    base.totalMarks += extra;
  }
  const rand = rng(seed);
  const live = liveTopicKeys(cat);
  const oldKeys = new Set(op.items.map((i) => `${i.type}|${i.key}`));
  const used = new Set<string>();
  const chapters = [...new Set(op.items.filter((i) => i.st === "cur" && i.ch).map((i) => i.ch as number))];
  const pools = { mcq: poolFor(cat, live, "mcq"), short: poolFor(cat, live, "short"), long: poolFor(cat, live, "long") };
  const missing: string[] = [];
  // a long question printed as one whole question (a maths theorem, a computer 8-mark question) becomes parts (a) and (b)
  // of half the marks each; both parts keep the old question as their guide, so both come from its chapter
  const hasB = pools.long.some((i) => i.part === "b"); // whole-question subjects (Pakistan Studies) are not split
  const split = base.sections.map((s) =>
    s.type === "long" && s.slots.length === 1 && hasB
      ? { ...s, slots: (["a", "b"] as const).map((part) => ({ ...s.slots[0], key: `${s.slots[0].key}${part}`, part, marks: s.marksEach / 2, pick: s.slots[0].pick })) }
      : s,
  );
  const sections = split.map((s) => ({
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

// ---------- ready-made tests: chapter-wise, half book, full book

export type TestScope = "chapter" | "half" | "full";

export interface TestSize {
  mcq: number;
  short: number;
  long: number; // long questions, each with a part (a) and a part (b)
}

/** Default sizes (science): chapter test ≈ 27 marks; half book and full book = the full 60 marks like the board paper. */
export const TEST_SIZES: Record<TestScope, TestSize> = {
  chapter: { mcq: 8, short: 8, long: 2 },
  half: { mcq: 12, short: 24, long: 3 },
  full: { mcq: 12, short: 24, long: 3 },
};

export const TEST_OPTIONS: Record<TestScope, CustomOptions> = {
  chapter: { shortGroupSize: 8, shortAttemptPerGroup: 5, longAttempt: 1, objectiveMin: 10, subjectiveMin: 50 },
  half: { shortGroupSize: 8, shortAttemptPerGroup: 5, longAttempt: 2, objectiveMin: 15, subjectiveMin: 105 },
  full: { shortGroupSize: 8, shortAttemptPerGroup: 5, longAttempt: 2, objectiveMin: 15, subjectiveMin: 105 },
};

/** The two halves of a book: the first half gets the extra chapter when the count is odd. */
export function bookHalves(chapters: number[]): [number[], number[]] {
  const cut = Math.ceil(chapters.length / 2);
  return [chapters.slice(0, cut), chapters.slice(cut)];
}

/** 2027-syllabus topics of the given chapters. */
export function topicsOfChapters(cat: Catalog, chapters: number[]): Set<string> {
  const live = liveTopicKeys(cat);
  return new Set([...live].filter((k) => chapters.includes(Number(k.split("|")[0]))));
}

/**
 * Pick questions for a test, spread evenly over the chapters (round robin in a shuffled order),
 * mixing textbook and board questions and skipping near-duplicates. Long questions get (a) and (b)
 * from different chapters when the test has more than one chapter.
 */
/** Chapters chosen for one type of question (MCQs from ch 1–3, short from ch 5–6 ...); empty or missing = all the test's chapters. */
export type TypeChapters = Partial<Record<"mcq" | "short" | "long", number[]>>;

/** Long questions whose parts (a) and (b) come from one chapter (computer: one 8-mark question per unit). */
export const longSameChapter = (pattern?: BoardPattern) =>
  !!pattern?.sections.some((s) => s.type === "long" && /same chapter/.test((s as { rule?: string }).rule ?? ""));

export function pickTest(cat: Catalog, chapters: number[], size: TestSize, seed: number, byType: TypeChapters = {}, sameChapter = false, opts?: CustomOptions): Picks {
  const rand = rng(seed);
  const chaptersFor = (t: keyof TypeChapters) => {
    const own = (byType[t] ?? []).filter((c) => chapters.includes(c));
    return own.length ? own : chapters;
  };
  const topicsFor = (t: keyof TypeChapters) => topicsOfChapters(cat, chaptersFor(t));
  const taken: string[] = [];
  const takenC = new Set<string>();
  const conceptOf = (i: QItem) => i.key ?? i.sec ?? "";
  const spread = (pool: QItem[], n: number): QItem[] => {
    const byCh = new Map<number, QItem[]>();
    for (const i of shuffle(pool, rand)) byCh.set(i.ch ?? 0, [...(byCh.get(i.ch ?? 0) ?? []), i]);
    const out: QItem[] = [];
    let order = shuffle([...byCh.keys()], rand);
    while (out.length < n && order.length) {
      for (const ch of order) {
        if (out.length >= n) break;
        const list = byCh.get(ch)!;
        // prefer a question that repeats neither the wording nor the concept (board key, else textbook section)
        const k = list.findIndex((i) => !taken.some((t) => similar(t, i.q)) && !(conceptOf(i) && takenC.has(conceptOf(i))));
        const pick = k >= 0 ? list.splice(k, 1)[0] : list.shift();
        if (pick) { out.push(pick); taken.push(pick.q); if (conceptOf(pick)) takenC.add(conceptOf(pick)); }
      }
      order = order.filter((ch) => byCh.get(ch)!.length);
    }
    return out;
  };
  // questions come from the chapters chosen for each type; when those run short, the rest come from the
  // test's other chapters so the test keeps its full marks
  const all = topicsOfChapters(cat, chapters);
  const fill = (t: keyof TypeChapters, kind: "mcq" | "short" | "long", n: number, keep: (i: QItem) => boolean = () => true): QItem[] => {
    const got = spread(poolFor(cat, topicsFor(t), kind).filter(keep), n);
    if (got.length >= n) return got;
    const ids = new Set(got.map((i) => i.id));
    return [...got, ...spread(poolFor(cat, all, kind).filter((i) => keep(i) && !ids.has(i.id)), n - got.length)];
  };
  const mcq = fill("mcq", "mcq", size.mcq).map((i) => i.id);
  // plain short groups take only the paper's main kind of short question (no 1-mark blanks or 2-mark terms)
  const plainShort = (i: QItem) => !opts?.shortKind || i.kind === opts.shortKind;
  const byCh = (ids: string[]) => [...ids].sort((x, y) => (cat.byId.get(x)!.ch ?? 0) - (cat.byId.get(y)!.ch ?? 0));
  // board blocks with their own kind of question (biology: define 4 terms, then 10 short questions; physics: 5-mark
  // descriptive and 4-mark numerical long questions): each block is filled on its own and keeps its place
  const grouped = !!opts && (!!opts.longGroups?.length || !!opts.shortGroups?.some((g) => g.kind));
  if (grouped) {
    const chosen = new Set<string>();
    const take = (l: QItem[]) => { l.forEach((i) => chosen.add(i.id)); return l; };
    const shortIds = !size.short ? [] : opts!.shortGroups?.length
      ? opts!.shortGroups.flatMap((g) => byCh(take(fill("short", "short", g.given, (i) => !chosen.has(i.id) && (!g.kind || i.kind === g.kind))).map((i) => i.id)))
      : byCh(fill("short", "short", size.short, plainShort).map((i) => i.id));
    const longPicks: LongPick[] = !size.long ? [] : opts!.longGroups?.length
      ? opts!.longGroups.flatMap((g) => byCh(take(fill("long", "long", g.given, (i) => !chosen.has(i.id) && i.part === "a" && (!g.kind || i.kind === g.kind) && (!g.chapters || g.chapters.includes(i.ch ?? 0)))).map((i) => i.id)).map((id) => ({ a: id, b: null })))
      : fill("long", "long", size.long, (i) => i.part === "a").map((i) => ({ a: i.id, b: null }));
    return { mcq: byCh(mcq), short: shortIds, long: longPicks };
  }
  const short = fill("short", "short", size.short, plainShort).map((i) => i.id);
  const longPool = poolFor(cat, all, "long");
  const as = fill("long", "long", size.long, (i) => i.part === "a");
  const bs = fill("long", "long", size.long, (i) => i.part === "b");
  if (sameChapter) {
    // one question from one chapter: each (a) gets a (b) of its own chapter (any unused one when the chapter has none left)
    const used = new Set(as.map((a) => a.id));
    const long: LongPick[] = as.map((a) => {
      const b = longPool.find((x) => x.part === "b" && x.ch === a.ch && !used.has(x.id)) ?? longPool.find((x) => x.part === "b" && !used.has(x.id));
      if (b) used.add(b.id);
      return { a: a.id, b: b?.id ?? null };
    });
    const byChapter = (ids: string[]) => [...ids].sort((x, y) => (cat.byId.get(x)!.ch ?? 0) - (cat.byId.get(y)!.ch ?? 0));
    return { mcq: byChapter(mcq), short: byChapter(short), long };
  }
  // pair each (a) with a (b) from another chapter where possible
  const long: LongPick[] = as.map((a) => {
    const k = bs.findIndex((b) => b.ch !== a.ch);
    const b = k >= 0 ? bs.splice(k, 1)[0] : bs.shift();
    return { a: a.id, b: b?.id ?? null };
  });
  for (const b of bs) long.push({ a: null, b: b.id });
  // fix any question whose (a) and (b) ended up from the same chapter by swapping (b) parts between questions
  const chOf = (id: string | null) => (id ? cat.byId.get(id)?.ch ?? null : null);
  for (let i = 0; i < long.length; i++) {
    if (!long[i].a || !long[i].b || chOf(long[i].a) !== chOf(long[i].b)) continue;
    const j = long.findIndex((p, k) => k !== i && p.b && chOf(p.b) !== chOf(long[i].a) && chOf(long[i].b) !== chOf(p.a));
    if (j >= 0) [long[i].b, long[j].b] = [long[j].b, long[i].b];
    else {
      // take an unused (b) from another chapter
      const used = new Set(long.flatMap((p) => [p.a, p.b]));
      const spare = longPool.find((x) => x.part === "b" && !used.has(x.id) && x.ch !== chOf(long[i].a));
      if (spare) long[i].b = spare.id;
    }
  }
  const byChapter = (ids: string[]) => [...ids].sort((x, y) => (cat.byId.get(x)!.ch ?? 0) - (cat.byId.get(y)!.ch ?? 0));
  return { mcq: byChapter(mcq), short: byChapter(short), long };
}

// ---------- per-subject rules taken from the board pattern (e.g. maths: short questions in groups of 9, attempt 6)


/** The paper's main short-question block (Balochistan Class 10 biology also has a small "define these terms" block,
 * chemistry a "fill in the blanks" block). */
const mainShort = (pattern: BoardPattern) =>
  (pattern.sections.find((x) => x.type === "short" && [undefined, "short"].includes((x as McqOrShortSection).kind)) ?? pattern.sections.find((x) => x.type === "short")) as McqOrShortSection | undefined;

export function shortRuleOf(pattern: BoardPattern): { group: number; attempt: number } {
  const s = mainShort(pattern);
  return s ? { group: s.given, attempt: s.attempt } : { group: 8, attempt: 5 };
}

/** Paper rules for a subject: short-question groups follow the board pattern. */
export function optionsFor(pattern: BoardPattern, base: CustomOptions): CustomOptions {
  const r = shortRuleOf(pattern);
  const sm = mainShort(pattern)?.marks_each;
  const kind = mainShort(pattern)?.kind;
  const mm = (pattern.sections.find((x) => x.type === "mcq") as McqOrShortSection | undefined)?.marks_each;
  return { ...base, shortGroupSize: r.group, shortAttemptPerGroup: r.attempt, ...(sm && sm !== 2 ? { shortMarks: sm } : {}), ...(kind ? { shortKind: kind } : {}), ...(mm && mm !== 1 ? { mcqMarks: mm } : {}) };
}

/** Ready-made test sizes for a subject. The full-book test matches the board paper's counts. */
export function testSetupFor(pattern: BoardPattern, scope: TestScope): { size: TestSize; opts: CustomOptions } {
  const r = shortRuleOf(pattern);
  const mcqGiven = (pattern.sections.find((x) => x.type === "mcq") as McqOrShortSection | undefined)?.given ?? 12;
  // a paper of MCQs and short questions only (Sindh mathematics 9: 25 MCQs + 10 of 12 five-mark questions) has no long questions in its tests
  const noLong = pattern.sections.every((x) => x.type === "mcq" || x.type === "short");
  const longs = noLong ? 0 : pattern.sections.filter((x) => x.type === "long").length || 3;
  const longAttempt = noLong ? 0 : Object.values(pattern.choice_groups ?? {}).reduce((n, g) => n + g.attempt, 0) || 2;
  const shorts = pattern.sections.filter((x) => x.type === "short") as McqOrShortSection[];
  // the full-book test copies the board's short sections when they differ in size (Pakistan Studies 12/8, 12/8, 13/9)
  // (or when there are not three short sections, e.g. Pakistan Studies 12: two groups of 9/6)
  const uneven = shorts.length !== 3 || shorts.some((x) => x.given !== r.group || x.attempt !== r.attempt);
  const size: TestSize =
    scope === "chapter" ? { mcq: 8, short: r.group, long: noLong ? 0 : 2 } :
    // half book and full book are both full papers (the subject's full marks), like the board paper
    { mcq: mcqGiven, short: uneven ? shorts.reduce((n, x) => n + x.given, 0) : 3 * r.group, long: longs };
  const opts = optionsFor(pattern, { ...TEST_OPTIONS[scope], longAttempt: scope === "chapter" && !noLong ? TEST_OPTIONS.chapter.longAttempt : longAttempt });
  if (uneven && scope !== "chapter") opts.shortGroups = shorts.map((x) => ({ given: x.given, attempt: x.attempt, marks: x.marks_each, ...(x.kind ? { kind: x.kind } : {}), ...(x.title ? { title: x.title } : {}), ...(x.title_ur ? { titleUr: x.title_ur } : {}) }));
  // long blocks of different marks or kinds: a half- or full-book test keeps them as the board has them
  const longSecs = pattern.sections.filter((x) => x.type === "long") as LongSection[];
  const mixed = new Set(longSecs.map((x) => `${x.marks_each}|${x.parts[0]?.kind ?? ""}`)).size > 1;
  if (mixed && scope !== "chapter") {
    opts.longGroups = Object.values(pattern.choice_groups ?? {}).map((g) => {
      const secs = longSecs.filter((x) => g.of.includes(x.id));
      return { given: secs.length, attempt: g.attempt, marks: secs[0].marks_each, ...(secs[0].parts[0]?.kind ? { kind: secs[0].parts[0].kind } : {}), chapters: [...new Set(secs.flatMap((x) => x.parts.flatMap((p) => p.chapters)))] };
    });
    size.long = opts.longGroups.reduce((n, g) => n + g.given, 0);
  }
  // computer: every test is laid out like the board paper (10 MCQs, three groups of 6 short attempt 4, long 2 of 3 = 50 marks)
  if (longSameChapter(pattern) && scope === "chapter") {
    Object.assign(size, { mcq: mcqGiven, short: 3 * r.group, long: longs });
    Object.assign(opts, { longAttempt, objectiveMin: pattern.time?.objective_min ?? opts.objectiveMin, subjectiveMin: pattern.time?.subjective_min ?? opts.subjectiveMin });
  }
  // smaller tests of such a subject use plain groups of 8 (attempt 5): one chapter may have only 10 exercise questions
  if (uneven && scope === "chapter") {
    size.short = 8;
    Object.assign(opts, { shortGroupSize: 8, shortAttemptPerGroup: 5 });
  }
  return { size, opts };
}
