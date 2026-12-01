// Language papers (English): the paper is a list of tasks (verb forms, spellings, paragraphs, a letter ...),
// each filled with questions of one kind from given textbook units (unit 0 = the grammar book).
import type { BoardPattern, Paper, PaperSection, QItem, Slot, TaskSection } from "./types";
import type { Catalog } from "./catalog";
import { similar } from "./catalog";
import { rng, shuffle } from "./generator";

export const isTaskPattern = (p: BoardPattern) => p.sections.some((s) => s.type === "task");

/** Units of the book in the 2027 syllabus (unit 0, the grammar book, is always in). */
export function liveUnits(p: BoardPattern): number[] {
  return [0, ...p.chapters.filter((c) => !c.excluded).map((c) => c.no)];
}

/** Questions of one kind from the given units. */
function poolOf(cat: Catalog, base: "mcq" | "short", kind: string, units: number[]): QItem[] {
  return cat.items.filter((i) => i.type === base && i.kind === kind && i.ch !== null && units.includes(i.ch));
}

/**
 * Units a task may use in this paper: the pattern's units, kept to the teacher's chosen units when the
 * test covers only part of the book. Grammar-book tasks (unit 0) are never narrowed.
 */
function unitsFor(want: number[], only?: number[]): number[] {
  if (!only || want.every((u) => u === 0)) return want;
  const keep = want.filter((u) => only.includes(u));
  return keep.length ? keep : only.filter((u) => u !== 0);
}

export interface LangOptions {
  units?: number[]; // test on these units only (undefined = the whole book)
}

export function generateLangPaper(pattern: BoardPattern, cat: Catalog, seed: number, opts: LangOptions = {}): Paper {
  const rand = rng(seed);
  const used = new Set<string>();
  const taken: string[] = [];
  const live = liveUnits(pattern);
  const only = opts.units?.length ? opts.units.filter((u) => live.includes(u)) : undefined;
  const sections: PaperSection[] = [];
  const warnings: string[] = [];
  let mcqNo = 0;

  /** n questions of a kind spread over the units; tops up from the rest of the book when the units run short. */
  const pickN = (base: "mcq" | "short", kind: string, units: number[], n: number, avoid: (q: QItem) => boolean = () => false): QItem[] => {
    const fresh = (q: QItem) => !used.has(q.id) && !avoid(q) && !taken.some((t) => similar(t, q.q));
    const out: QItem[] = [];
    const take = (pool: QItem[]) => {
      const byUnit = new Map<number, QItem[]>();
      for (const q of shuffle(pool.filter(fresh), rand)) byUnit.set(q.ch!, [...(byUnit.get(q.ch!) ?? []), q]);
      let order = shuffle([...byUnit.keys()], rand);
      while (out.length < n && order.length) {
        for (const u of order) {
          if (out.length >= n) break;
          const list = byUnit.get(u)!;
          const k = list.findIndex(fresh);
          if (k < 0) { list.length = 0; continue; }
          const q = list.splice(k, 1)[0];
          out.push(q);
          used.add(q.id);
          taken.push(q.q);
        }
        order = order.filter((u) => byUnit.get(u)!.length);
      }
    };
    take(poolOf(cat, base, kind, units));
    if (out.length < n) take(poolOf(cat, base, kind, only ?? live));
    if (out.length < n && only) take(poolOf(cat, base, kind, live));
    return out;
  };

  for (const sec of pattern.sections) {
    if (sec.type !== "task") continue;
    const t = sec as TaskSection;
    const slots: Slot[] = [];
    let poemTitle: string | undefined;
    for (const g of t.pick) {
      const units = unitsFor(g.units, only);
      // a poem's summary and the stanza to explain come from different poems
      const got = pickN(t.base, g.kind, units, g.n, (q) => !!poemTitle && q.title === poemTitle);
      if (g.kind === "poem" || g.kind === "stanza") poemTitle = got[0]?.title ?? poemTitle;
      for (let i = 0; i < g.n; i++) {
        const q = got[i];
        slots.push({ key: `${t.id}-${slots.length + 1}`, type: t.base, ch: q?.ch ?? units[0] ?? 0, kind: g.kind, units, marks: t.marks_each, pick: q?.id ?? null });
        if (!q) warnings.push(`${t.label} ${t.title}: not enough questions in the bank.`);
      }
    }
    let alt: PaperSection["alt"];
    if (t.alt) {
      const units = unitsFor(t.alt.units, only);
      const q = pickN(t.base, t.alt.kind, units, 1)[0];
      alt = { title: t.alt.title, slot: { key: `${t.id}-alt`, type: t.base, ch: q?.ch ?? 0, kind: t.alt.kind, units, marks: 0, pick: q?.id ?? null } };
    }
    sections.push({
      id: t.id, label: t.label, part: t.part, type: t.base, style: t.style, title: t.title, instruction: "",
      given: slots.length, attempt: Math.min(t.attempt, slots.length || t.attempt), marksEach: t.marks_each, slots,
      num0: t.base === "mcq" ? mcqNo : undefined, alt, head: t.head,
    });
    if (t.base === "mcq") mcqNo += slots.length;
  }
  const totalMarks = sections.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  return {
    seed, mode: only ? "chapter" : "board", subject: pattern.subject, cls: pattern.class,
    chapters: only ?? live.filter((u) => u > 0),
    sections, totalMarks, time: pattern.time, warnings: [...new Set(warnings)], layout: "lang",
    ...(pattern.print_lang ? { printLang: pattern.print_lang } : {}),
  };
}

/** Another unused question of the same kind, from the slot's units (or anywhere in the syllabus when those run out). */
export function swapLang(paper: Paper, cat: Catalog, pattern: BoardPattern, slotKey: string, rand: () => number = Math.random): { paper: Paper; swapped: boolean } {
  const used = new Set<string>();
  paper.sections.forEach((s) => { s.slots.forEach((sl) => sl.pick && used.add(sl.pick)); if (s.alt?.slot.pick) used.add(s.alt.slot.pick); });
  let swapped = false;
  // the poem summary and the stanza stay from different poems
  const sec = paper.sections.find((s) => s.slots.some((sl) => sl.key === slotKey));
  const otherTitles = new Set((sec?.slots ?? []).filter((sl) => sl.key !== slotKey && sl.pick).map((sl) => cat.byId.get(sl.pick!)?.title).filter(Boolean));
  const next = (sl: Slot): Slot => {
    if (sl.key !== slotKey || !sl.kind) return sl;
    const ok = (q: QItem) => !used.has(q.id) && !(q.title && otherTitles.has(q.title));
    let c = poolOf(cat, sl.type as "mcq" | "short", sl.kind, sl.units ?? []).filter(ok);
    if (!c.length) c = poolOf(cat, sl.type as "mcq" | "short", sl.kind, liveUnits(pattern)).filter(ok);
    if (!c.length) return sl;
    swapped = true;
    const q = c[Math.floor(rand() * c.length)];
    return { ...sl, pick: q.id, ch: q.ch ?? sl.ch };
  };
  const sections = paper.sections.map((s) => ({ ...s, slots: s.slots.map(next), alt: s.alt ? { ...s.alt, slot: next(s.alt.slot) } : undefined }));
  return { paper: { ...paper, sections }, swapped };
}
