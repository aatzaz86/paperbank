// The paper engine: turns a board pattern (or chapter-test settings) into a paper,
// picking questions from the bank. Every choice uses a seeded random generator,
// so the same seed always gives the same paper.
import type {
  BoardPattern,
  ChapterTestOptions,
  LongSection,
  McqOrShortSection,
  Paper,
  PaperSection,
  QuestionBank,
  QuestionType,
  Slot,
} from "./types";
import { similar } from "./catalog";

// ---------- seeded random numbers

export function rng(seed: number): () => number {
  let a = seed >>> 0 || 1;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function shuffle<T>(items: T[], rand: () => number): T[] {
  const a = items.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

export function newSeed(): number {
  return Math.floor(Math.random() * 2_000_000_000) + 1;
}

// ---------- candidates

/** Questions that may fill a slot: right type, chapter and part, not rejected, not already used. */
export function candidates(bank: QuestionBank, slot: Slot, used: Set<string>): string[] {
  const ok = (q: { id: string; ch: number; status: string; kind?: string }) =>
    q.ch === slot.ch && q.status !== "rejected" && !used.has(q.id) && (!slot.only || q.kind === slot.only);
  if (slot.type === "mcq") return bank.mcq.filter(ok).map((q) => q.id);
  if (slot.type === "short") return bank.short.filter(ok).map((q) => q.id);
  return bank.long.filter((q) => ok(q) && (!slot.part || q.part === slot.part)).map((q) => q.id);
}

function countFor(bank: QuestionBank, type: QuestionType, ch: number, part?: "a" | "b", only?: string): number {
  const kindOk = (q: { kind?: string }) => !only || q.kind === only;
  if (type === "mcq") return bank.mcq.filter((q) => q.ch === ch && q.status !== "rejected").length;
  if (type === "short") return bank.short.filter((q) => q.ch === ch && q.status !== "rejected" && kindOk(q)).length;
  return bank.long.filter((q) => q.ch === ch && q.status !== "rejected" && (!part || q.part === part) && kindOk(q)).length;
}

/**
 * Where questions should come from. `prefer` scores questions to favour (e.g. past board questions,
 * scored by how often they were asked); `weight` is the chance (0–1) of taking a favoured one when available.
 */
export interface Preference {
  prefer: Map<string, number>;
  weight: number;
}

function choose(c: string[], rand: () => number, pref?: Preference): string | null {
  if (!c.length) return null;
  if (pref && pref.weight > 0) {
    const fav = c.filter((id) => pref.prefer.has(id));
    if (fav.length && rand() < pref.weight) {
      // more often asked → more likely picked
      const total = fav.reduce((n, id) => n + pref.prefer.get(id)! ** 2, 0);
      let r = rand() * total;
      for (const id of fav) if ((r -= pref.prefer.get(id)! ** 2) <= 0) return id;
      return fav[fav.length - 1];
    }
    if (pref.weight < 1) {
      const rest = c.filter((id) => !pref.prefer.has(id));
      if (rest.length) return rest[Math.floor(rand() * rest.length)];
    }
  }
  return c[Math.floor(rand() * c.length)];
}

const TEXT = new WeakMap<QuestionBank, Map<string, string>>();
const CONCEPT = new WeakMap<QuestionBank, Map<string, string>>();

/** Leave out questions that ask nearly the same thing (by wording) or cover the same concept
 *  (same board key, else same textbook section) as one already in the paper, when anything else is left. */
function unlike(bank: QuestionBank, c: string[], used: Set<string>): string[] {
  if (!used.size) return c;
  let text = TEXT.get(bank);
  if (!text) {
    text = new Map([...bank.mcq, ...bank.short, ...bank.long].map((q) => [q.id, q.q]));
    TEXT.set(bank, text);
  }
  let concept = CONCEPT.get(bank);
  if (!concept) {
    concept = new Map([...bank.mcq, ...bank.short, ...bank.long].map((q) => [q.id, q.sec ?? ""]));
    CONCEPT.set(bank, concept);
  }
  const taken = [...used].map((id) => text!.get(id) ?? "");
  const takenC = new Set([...used].map((id) => concept!.get(id)).filter(Boolean));
  const ok = c.filter((id) => {
    const cc = concept!.get(id) ?? "";
    return !taken.some((t) => similar(t, text!.get(id) ?? "")) && !(cc && takenC.has(cc));
  });
  return ok.length ? ok : c;
}

function fill(bank: QuestionBank, slots: Slot[], used: Set<string>, rand: () => number, pref?: Preference) {
  for (const s of slots) {
    s.pick = choose(unlike(bank, candidates(bank, s, used), used), rand, pref);
    if (s.pick) used.add(s.pick);
  }
}

function kindFor(part: "a" | "b"): "descriptive" | "numerical" {
  return part === "a" ? "descriptive" : "numerical";
}

const SHORT_TITLE = "Write short answers to any";

// ---------- board paper (exact board pattern)

export function generateBoardPaper(pattern: BoardPattern, bank: QuestionBank, seed: number, pref?: Preference): Paper {
  const rand = rng(seed);
  const used = new Set<string>();
  const sections: PaperSection[] = [];
  const warnings: string[] = [];

  for (const sec of pattern.sections) {
    if (sec.type === "english_task") {
      warnings.push(`${sec.id}: English tasks are not supported yet.`);
      continue;
    }
    if (sec.type === "mcq" || sec.type === "short") {
      const s = sec as McqOrShortSection;
      const slots: Slot[] = [];
      Object.entries(s.from_chapters).forEach(([ch, n]) => {
        for (let i = 0; i < n; i++)
          slots.push({ key: `${s.id}-${slots.length + 1}`, type: s.type, ch: Number(ch), marks: s.marks_each, pick: null, ...(s.kind ? { only: s.kind } : {}) });
      });
      fill(bank, slots, used, rand, pref);
      sections.push({
        id: s.id,
        part: s.part,
        type: s.type,
        title: s.title ?? (s.type === "mcq" ? "Choose the correct option." : `${SHORT_TITLE} ${s.attempt} questions.`),
        ...(s.title_ur ? { titleUr: s.title_ur } : {}),
        instruction: "",
        given: s.given,
        attempt: s.attempt,
        marksEach: s.marks_each,
        slots,
      });
      continue;
    }
    // long question made of parts (a) and (b)
    const s = sec as LongSection;
    const distinct = /different chapters/.test(s.rule ?? "");
    // computer: one 8-mark question from one chapter, so part (b) stays in part (a)'s chapter when it can
    const same = /same chapter/.test(s.rule ?? "");
    const slots: Slot[] = [];
    const taken: number[] = [];
    for (const p of s.parts) {
      let allowed = p.chapters.filter((c) => !(distinct && taken.includes(c)));
      if (same && taken.length) {
        const keep = allowed.filter((c) => c === taken[0] && countFor(bank, "long", c, p.label) > 0);
        if (keep.length) allowed = keep;
      }
      if (!allowed.length) allowed = p.chapters;
      const withQuestions = allowed.filter((c) => countFor(bank, "long", c, p.label, p.kind) > 0);
      const pool = withQuestions.length ? withQuestions : allowed;
      const ch = pool[Math.floor(rand() * pool.length)];
      taken.push(ch);
      slots.push({ key: `${s.id}-${p.label}`, type: "long", ch, part: p.label, kind: p.kind ?? kindFor(p.label), marks: p.marks, pick: null, ...(p.kind ? { only: p.kind } : {}) });
    }
    fill(bank, slots, used, rand, pref);
    sections.push({
      id: s.id,
      part: "subjective",
      type: "long",
      title: "",
      instruction: s.group,
      given: 1,
      attempt: 1,
      marksEach: s.marks_each,
      slots,
    });
  }

  // total marks: objective + short attempts + long choice groups
  let total = 0;
  for (const sec of sections) if (sec.type !== "long") total += sec.attempt * sec.marksEach;
  for (const g of Object.values(pattern.choice_groups ?? {})) {
    const first = sections.find((s) => s.id === g.of[0]);
    if (first) total += g.attempt * first.marksEach;
  }
  // long sections carry their group's attempt rule in "instruction"; store attempt counts for display
  // with more than one group (maths: any 2 of Q5-Q7 and any 1 of Q8-Q9) each rule names its questions
  const groups = Object.entries(pattern.choice_groups ?? {});
  for (const [name, g] of groups) {
    const range = groups.length > 1 ? ` of questions ${g.of[0].replace("Q", "")}–${g.of[g.of.length - 1].replace("Q", "")}` : ` of ${g.of.length}`;
    sections.filter((s) => s.instruction === name).forEach((s) => (s.instruction = `Attempt any ${g.attempt}${range}`));
  }

  warnings.push(...missingWarnings(sections));
  return {
    seed,
    mode: "board",
    subject: pattern.subject,
    cls: pattern.class,
    chapters: pattern.chapters.filter((c) => !c.excluded).map((c) => c.no),
    sections,
    totalMarks: total,
    time: pattern.time,
    warnings,
    longAsOne: pattern.long_as_one || undefined,
  };
}

// ---------- chapter test (teacher chooses chapters and counts)

/** Spread n slots across chapters, giving more to chapters that have more questions. */
function spread(n: number, chapters: number[], bank: QuestionBank, type: QuestionType, rand: () => number, part?: "a" | "b"): number[] {
  const left = new Map(chapters.map((c) => [c, countFor(bank, type, c, part)]));
  const out: number[] = [];
  let order = shuffle(chapters, rand);
  let i = 0;
  while (out.length < n) {
    const withLeft = order.filter((c) => (left.get(c) ?? 0) > 0);
    if (!withLeft.length) {
      // bank exhausted: keep cycling so the paper shows empty slots
      out.push(order[i++ % order.length]);
      continue;
    }
    const c = withLeft[i++ % withLeft.length];
    left.set(c, (left.get(c) ?? 0) - 1);
    out.push(c);
    if (i % withLeft.length === 0) order = shuffle(chapters, rand);
  }
  return out.sort((a, b) => a - b);
}

export function generateChapterTest(pattern: BoardPattern, bank: QuestionBank, opts: ChapterTestOptions, seed: number): Paper {
  const rand = rng(seed);
  const used = new Set<string>();
  const chapters = [...opts.chapters].sort((a, b) => a - b);
  const sections: PaperSection[] = [];

  if (opts.mcq > 0) {
    const slots = spread(opts.mcq, chapters, bank, "mcq", rand).map<Slot>((ch, i) => ({ key: `Q1-${i + 1}`, type: "mcq", ch, marks: 1, pick: null }));
    fill(bank, slots, used, rand);
    sections.push({ id: "Q1", part: "objective", type: "mcq", title: "Choose the correct option.", instruction: "", given: opts.mcq, attempt: opts.mcq, marksEach: 1, slots });
  }
  let qn = sections.length + 1;
  if (opts.shortGiven > 0) {
    const attempt = Math.min(opts.shortAttempt, opts.shortGiven);
    const slots = spread(opts.shortGiven, chapters, bank, "short", rand).map<Slot>((ch, i) => ({ key: `Q${qn}-${i + 1}`, type: "short", ch, marks: 2, pick: null }));
    fill(bank, slots, used, rand);
    sections.push({ id: `Q${qn}`, part: "subjective", type: "short", title: `${SHORT_TITLE} ${attempt} questions.`, instruction: "", given: opts.shortGiven, attempt, marksEach: 2, slots });
    qn++;
  }
  const longAttempt = Math.min(opts.longAttempt, opts.longGiven);
  const aChapters = spread(opts.longGiven, chapters, bank, "long", rand, "a");
  const bChapters = spread(opts.longGiven, chapters, bank, "long", rand, "b");
  // prefer a different chapter for part (b) than part (a) when more than one chapter is chosen
  if (chapters.length > 1) {
    for (let i = 0; i < opts.longGiven; i++) {
      if (bChapters[i] !== aChapters[i]) continue;
      const j = bChapters.findIndex((c, k) => k !== i && c !== aChapters[i] && bChapters[i] !== aChapters[k]);
      if (j > -1) [bChapters[i], bChapters[j]] = [bChapters[j], bChapters[i]];
      else {
        const other = chapters.find((c) => c !== aChapters[i] && countFor(bank, "long", c, "b") > 0);
        if (other !== undefined) bChapters[i] = other;
      }
    }
  }
  for (let i = 0; i < opts.longGiven; i++) {
    const a = aChapters[i];
    const b = bChapters[i];
    const slots: Slot[] = [
      { key: `Q${qn}-a`, type: "long", ch: a, part: "a", kind: "descriptive", marks: 4, pick: null },
      { key: `Q${qn}-b`, type: "long", ch: b, part: "b", kind: "numerical", marks: 5, pick: null },
    ];
    fill(bank, slots, used, rand);
    sections.push({ id: `Q${qn}`, part: "subjective", type: "long", title: "", instruction: `Attempt any ${longAttempt} of ${opts.longGiven}`, given: 1, attempt: 1, marksEach: 9, slots });
    qn++;
  }
  const total = opts.mcq + Math.min(opts.shortAttempt, opts.shortGiven) * 2 + longAttempt * 9;
  return {
    seed,
    mode: "chapter",
    subject: pattern.subject,
    cls: pattern.class,
    chapters,
    sections,
    totalMarks: total,
    time: { objective_min: opts.objectiveMin, subjective_min: opts.subjectiveMin },
    warnings: missingWarnings(sections),
  };
}

function missingWarnings(sections: PaperSection[]): string[] {
  const missing = new Map<string, number>();
  for (const s of sections)
    for (const sl of s.slots)
      if (!sl.pick) {
        const k = `${sl.type === "mcq" ? "MCQ" : sl.type === "short" ? "short question" : `long question part (${sl.part})`} from Chapter ${sl.ch}`;
        missing.set(k, (missing.get(k) ?? 0) + 1);
      }
  return [...missing.entries()].map(([k, n]) => `Not enough questions in the bank: ${n} × ${k}.`);
}

// ---------- swapping one question

/** Replace the question in one slot with another unused question from the same chapter and type. */
export function swapSlot(paper: Paper, bank: QuestionBank, slotKey: string, rand: () => number = Math.random): { paper: Paper; swapped: boolean } {
  const used = new Set<string>();
  paper.sections.forEach((s) => s.slots.forEach((sl) => sl.pick && used.add(sl.pick)));
  let swapped = false;
  const sections = paper.sections.map((s) => ({
    ...s,
    slots: s.slots.map((sl) => {
      if (sl.key !== slotKey) return sl;
      const c = candidates(bank, sl, used);
      if (!c.length) return sl;
      swapped = true;
      return { ...sl, pick: c[Math.floor(rand() * c.length)] };
    }),
  }));
  return { paper: { ...paper, sections, warnings: missingWarnings(sections) }, swapped };
}

// ---------- paper sets (A, B, C, D)

/** Order in which a section's slots are printed for a set. Set A keeps the original order. */
export function slotOrder(section: PaperSection, set: number, seed: number): Slot[] {
  if (set === 0 || section.type === "long") return section.slots;
  return shuffle(section.slots, rng(seed + set * 7919 + section.id.charCodeAt(1) * 31));
}

/** Column B of a "match the columns" block (Pakistan Studies 12): the picked items' answers in a shuffled order, so the
 * printed list does not give the pairs away; null when the section is not a match block. */
export function matchColumn(section: PaperSection, set: number, seed: number, get: (id: string) => { kind?: string; ans?: string } | undefined): string[] | null {
  const qs = section.slots.map((sl) => (sl.pick ? get(sl.pick) : undefined));
  if (!qs.length || qs.some((q) => !q || q.kind !== "match")) return null;
  const inOrder = slotOrder(section, set, seed).map((sl) => get(sl.pick!)!.ans ?? "");
  const out = shuffle(inOrder, rng(seed + set * 7907 + 101));
  // never print Column B in the same order as Column A
  return out.length > 1 && out.every((a, i) => a === inOrder[i]) ? [...out.slice(1), out[0]] : out;
}

/** Order in which long questions are printed for a set (they swap places with each other). */
export function longOrder(sections: PaperSection[], set: number, seed: number): PaperSection[] {
  if (set === 0) return sections;
  // shuffle only inside each choice group (same instruction), so "any 1 of questions 8–9" stays true
  const r = rng(seed + set * 104729);
  const out: PaperSection[] = [];
  for (const ins of [...new Set(sections.map((s) => s.instruction))]) {
    const group = sections.filter((s) => s.instruction === ins);
    // "question 9 is compulsory" names a question number, so that group keeps its order
    out.push(...(/compulsory/i.test(ins) ? group : shuffle(group, r)));
  }
  return out;
}

/** Option order of an MCQ for a set. Set A keeps a, b, c, d. */
export function optionOrder(questionId: string, set: number, seed: number): number[] {
  if (set === 0) return [0, 1, 2, 3];
  let h = seed + set * 15485863;
  for (const ch of questionId) h = (Math.imul(h, 31) + ch.charCodeAt(0)) | 0;
  return shuffle([0, 1, 2, 3], rng(h));
}
