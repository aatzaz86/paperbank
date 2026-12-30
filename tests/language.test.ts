// Language papers (English, Urdu): every paper is the full 2027 pattern, every task is filled from the right units.
import assert from "node:assert/strict";
import { getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateLangPaper, swapLang } from "../src/lib/lang";
import type { TaskSection } from "../src/lib/types";

for (const [subject, cls, board = "punjab"] of [["english", 6, "pctb"], ["urdu", 6, "pctb"], ["english", 7, "pctb"], ["urdu", 7, "pctb"], ["english", 8, "pctb"], ["urdu", 8, "pctb"], ["english", 9], ["english", 10], ["urdu", 9], ["urdu", 10], ["islamiat", 9], ["islamiat", 11], ["tarjuma", 9], ["tarjuma", 10], ["tarjuma", 11], ["tarjuma", 12], ["english", 11], ["english", 12], ["urdu", 11], ["urdu", 12], ["computer", 9, "federal"], ["physics", 9, "federal"], ["mathematics", 9, "federal"], ["chemistry", 9, "federal"], ["biology", 9, "federal"], ["english", 9, "federal"], ["urdu", 9, "federal"], ["islamiat", 9, "federal"], ["tarjuma", 9, "federal"], ["computer", 12, "federal"], ["physics", 12, "federal"], ["chemistry", 12, "federal"], ["biology", 12, "federal"], ["mathematics", 12, "federal"], ["pakstudies", 12, "federal"], ["tarjuma", 12, "federal"], ["english", 12, "federal"], ["computer", 11, "federal"], ["physics", 11, "federal"], ["mathematics", 11, "federal"], ["chemistry", 11, "federal"], ["biology", 11, "federal"], ["english", 11, "federal"], ["islamiat", 11, "federal"], ["tarjuma", 11, "federal"], ["urdu", 11, "federal"], ["urdu", 12, "federal"], ["computer", 10, "federal"], ["physics", 10, "federal"], ["chemistry", 10, "federal"], ["biology", 10, "federal"], ["mathematics", 10, "federal"], ["english", 10, "federal"], ["urdu", 10, "federal"], ["pakstudies", 10, "federal"], ["tarjuma", 10, "federal"], ["english", 9, "sindh"], ["urdu", 9, "sindh"], ["english", 10, "sindh"], ["urdu", 10, "sindh"], ["english", 11, "sindh"], ["urdu", 11, "sindh"], ["english", 12, "sindh"], ["urdu", 12, "sindh"], ["english", 9, "kpk"], ["urdu", 9, "kpk"], ["mutalea-quran", 9, "kpk"], ["english", 10, "kpk"], ["islamiat", 9, "balochistan"], ["urdu", 9, "balochistan"], ["english", 9, "balochistan"], ["islamiat", 10, "balochistan"], ["english", 10, "balochistan"], ["english", 11, "balochistan"], ["islamiat", 11, "balochistan"], ["urdu", 11, "balochistan"], ["english", 12, "balochistan"], ["urdu", 12, "balochistan"], ["english", 11, "kpk"], ["urdu", 11, "kpk"], ["islamiat", 11, "kpk"], ["english", 12, "kpk"], ["urdu", 12, "kpk"], ["urdu", 10, "balochistan"], ["urdu", 10, "kpk"], ["islamiat", 9, "kpk"], ["islamiat", 10, "kpk"], ["mutalea-quran", 10, "kpk"]] as [string, number, string?][]) {
  const pattern = getPattern(subject, cls, board)!;
  const cat = getCatalog(`${board}-${cls}-${subject}`)!;
  const removed = pattern.chapters.filter((c) => c.excluded).map((c) => c.no);
  for (const i of cat.items) assert.ok(i.ch !== null && !removed.includes(i.ch), `${i.id} from a removed unit`);
  const tasks = pattern.sections.filter((s) => s.type === "task") as TaskSection[];
  // "attempt any N of these questions" (BBISE Urdu 9): the questions left out are not in the total
  const tc = pattern.task_choice;
  const left = tc ? tasks.filter((t) => tc.of.includes(t.id)).map((t) => t.attempt * t.marks_each).sort((a, b) => a - b).slice(0, tc.of.length - tc.attempt).reduce((a, b) => a + b, 0) : 0;
  assert.equal(tasks.reduce((n, t) => n + t.attempt * t.marks_each, 0) - left, pattern.total);
  const live = pattern.chapters.filter((c) => !c.excluded).map((c) => c.no);
  const halves = [live.slice(0, 4), live.slice(4), [live[0]], [live[5]]].filter((u) => u.length && u.every((x) => x !== undefined));
  for (let seed = 1; seed <= 40; seed++) {
    for (const units of [undefined, ...halves]) {
      const p = generateLangPaper(pattern, cat, seed, { units });
      const where = `${subject} ${cls} seed ${seed} units ${units ?? "all"}`;
      // Federal: a test on a few units has only the questions those units have (never from other units)
      if (pattern.strict_units && units) {
        assert.ok(p.totalMarks <= pattern.total && p.totalMarks > 0, `${where}: ${p.totalMarks} marks`);
        for (const sl of p.sections.flatMap((x) => x.slots)) assert.ok(units.includes(cat.byId.get(sl.pick!)!.ch!), `${where}: ${sl.pick} outside the units`);
      } else assert.equal(p.totalMarks, pattern.total, where);
      assert.deepEqual(p.warnings, [], where);
      const ids = p.sections.flatMap((s) => s.slots.map((sl) => sl.pick));
      assert.ok(ids.every(Boolean), where);
      assert.equal(new Set(ids).size, ids.length, `${where}: a question repeats`);
      for (const s of p.sections) {
        const t = tasks.find((x) => x.id === s.id)!;
        for (const sl of s.slots) {
          const q = cat.byId.get(sl.pick!)!;
          assert.equal(q.kind, sl.kind, where);
          assert.equal(q.type, t.base, where);
          // the whole book: each group keeps to its own units, like the board pattern
          if (!units) assert.ok(t.pick.some((g) => g.kind === q.kind && g.units.includes(q.ch!)), `${where}: ${q.id} unit ${q.ch} not allowed in ${s.id}`);
        }
        if (subject === "urdu" && ["Q2a", "Q2b"].includes(s.id)) {
          const us = s.slots.map((sl) => cat.byId.get(sl.pick!)!.ch);
          if (!units) assert.equal(new Set(us).size, us.length, `${where}: two shers from one poem in ${s.id}`);
        }
        // the poem to summarise and the stanza come from different poems (BBISE English 9: Q3; others: Q4)
        if (subject === "english" && cls >= 9 && cls < 11 && board !== "kpk" && s.id === (board === "balochistan" && cls === 9 ? "Q3" : "Q4")) {
          const [a, b] = s.slots.map((sl) => cat.byId.get(sl.pick!)!);
          assert.notEqual(a.title, b.title, `${where}: summary and stanza from the same poem`);
        }
        if (s.alt) assert.ok(s.alt.slot.pick, where);
      }
      assert.equal(p.printLang, pattern.print_lang, where);
      // swapping keeps the kind and never repeats a question
      const si = Math.min(4, p.sections.length - 1);
      const key = p.sections[si].slots[0].key;
      const r = swapLang(p, cat, pattern, key, () => 0.3);
      assert.ok(r.swapped);
      const ids2 = r.paper.sections.flatMap((s) => s.slots.map((sl) => sl.pick));
      assert.equal(new Set(ids2).size, ids2.length);
      assert.equal(cat.byId.get(r.paper.sections[si].slots[0].pick!)!.kind, p.sections[si].slots[0].kind);
    }
  }
  console.log(`${subject} ${cls}: ${cat.items.length} items, papers and tests OK.`);
}

// Make your own paper: picks grouped into one task per kind, marks from the pattern
import { buildLangCustom } from "../src/lib/lang";
for (const [subject, cls, board = "punjab"] of [["english", 6, "pctb"], ["urdu", 6, "pctb"], ["english", 7, "pctb"], ["urdu", 7, "pctb"], ["english", 8, "pctb"], ["urdu", 8, "pctb"], ["english", 9], ["english", 10], ["urdu", 9], ["urdu", 10], ["islamiat", 9], ["islamiat", 11], ["tarjuma", 9], ["tarjuma", 10], ["tarjuma", 11], ["tarjuma", 12], ["english", 11], ["english", 12], ["urdu", 11], ["urdu", 12], ["computer", 9, "federal"], ["physics", 9, "federal"], ["mathematics", 9, "federal"], ["chemistry", 9, "federal"], ["biology", 9, "federal"], ["english", 9, "federal"], ["urdu", 9, "federal"], ["islamiat", 9, "federal"], ["tarjuma", 9, "federal"], ["computer", 12, "federal"], ["physics", 12, "federal"], ["chemistry", 12, "federal"], ["biology", 12, "federal"], ["mathematics", 12, "federal"], ["pakstudies", 12, "federal"], ["tarjuma", 12, "federal"], ["english", 12, "federal"], ["computer", 11, "federal"], ["physics", 11, "federal"], ["mathematics", 11, "federal"], ["chemistry", 11, "federal"], ["biology", 11, "federal"], ["english", 11, "federal"], ["islamiat", 11, "federal"], ["tarjuma", 11, "federal"], ["urdu", 11, "federal"], ["urdu", 12, "federal"], ["computer", 10, "federal"], ["physics", 10, "federal"], ["chemistry", 10, "federal"], ["biology", 10, "federal"], ["mathematics", 10, "federal"], ["english", 10, "federal"], ["urdu", 10, "federal"], ["pakstudies", 10, "federal"], ["tarjuma", 10, "federal"], ["english", 9, "sindh"], ["urdu", 9, "sindh"], ["english", 10, "sindh"], ["urdu", 10, "sindh"], ["english", 11, "sindh"], ["urdu", 11, "sindh"], ["english", 12, "sindh"], ["urdu", 12, "sindh"], ["english", 9, "kpk"], ["urdu", 9, "kpk"], ["mutalea-quran", 9, "kpk"], ["english", 10, "kpk"], ["islamiat", 9, "balochistan"], ["urdu", 9, "balochistan"], ["english", 9, "balochistan"], ["islamiat", 10, "balochistan"], ["english", 10, "balochistan"], ["english", 11, "balochistan"], ["islamiat", 11, "balochistan"], ["urdu", 11, "balochistan"], ["english", 12, "balochistan"], ["urdu", 12, "balochistan"], ["urdu", 10, "balochistan"], ["urdu", 10, "kpk"], ["islamiat", 9, "kpk"], ["islamiat", 10, "kpk"], ["mutalea-quran", 10, "kpk"]] as [string, number, string?][]) {
  const pattern = getPattern(subject, cls, board)!;
  const cat = getCatalog(`${board}-${cls}-${subject}`)!;
  const full = generateLangPaper(pattern, cat, 3);
  const ids = (t: string) => full.sections.filter((s) => s.type === t).flatMap((s) => s.slots.map((x) => x.pick!));
  const p = buildLangCustom(pattern, cat, { mcq: ids("mcq"), short: ids("short") }, 3);
  assert.equal(p.layout, "lang");
  assert.equal(p.sections.reduce((n, s) => n + s.slots.length, 0), ids("mcq").length + ids("short").length, subject);
  for (const s of p.sections) for (const sl of s.slots) assert.equal(cat.byId.get(sl.pick!)!.kind?.startsWith("shakhs") ? "shakhs" : cat.byId.get(sl.pick!)!.kind, sl.kind?.startsWith("shakhs") ? "shakhs" : sl.kind);
  assert.ok(Math.abs(p.totalMarks - pattern.total) <= 15, `${subject} custom ${p.totalMarks}`);
  // every topic of every live chapter has questions
  for (const c of pattern.chapters.filter((x) => !x.excluded))
    for (const t of cat.topics[c.no] ?? []) if (!t.removed) assert.ok(cat.items.some((i) => i.ch === c.no && i.sec === t.sec), `${subject} ch ${c.no} topic ${t.sec} empty`);
  console.log(`${subject} ${cls}: own paper ${p.totalMarks} marks in ${p.sections.length} questions.`);
}

// Old papers of task subjects: printed as set (full marks), remixed into the same tasks with 2027 questions
import { langOldPaper, langRemix } from "../src/lib/lang";
for (const subject of ["english", "urdu", "islamiat"] as const) {
  const pattern = getPattern(subject, 9)!;
  const cat = getCatalog(`punjab-9-${subject}`)!;
  assert.ok(cat.oldPapers.length >= 1, `${subject} old papers`);
  for (const op of cat.oldPapers) {
    const p = langOldPaper(pattern, op);
    assert.equal(p.totalMarks, pattern.total, `${subject} ${op.id} as printed`);
    assert.equal(p.sections.reduce((n, s) => n + s.slots.length + (s.alt ? 1 : 0), 0), op.items.length, `${subject} ${op.id} every item placed`);
    for (let seed = 1; seed <= 10; seed++) {
      const r = langRemix(pattern, cat, op, seed);
      assert.equal(r.totalMarks, pattern.total);
      const ids = r.sections.flatMap((s) => s.slots.map((x) => x.pick));
      assert.ok(ids.every(Boolean), `${subject} ${op.id} remix has empty places`);
      assert.equal(new Set(ids).size, ids.length);
      for (const s of r.sections) for (const x of s.slots) assert.equal(cat.byId.get(x.pick!)!.kind, x.kind);
    }
  }
  console.log(`${subject} 9: ${cat.oldPapers.length} old papers print at full marks and remix.`);
}
