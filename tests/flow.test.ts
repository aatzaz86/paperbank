// Checks for the topic → question → paper flow and the old papers. Run with: npm test
import assert from "node:assert/strict";
import { getCatalog, mostRepeated, poolFor, topicKey } from "../src/lib/catalog";
import { buildCustomPaper, DEFAULT_CUSTOM, oldPaperToPaper, pairLongParts, swapCustom } from "../src/lib/custom";
import { rng } from "../src/lib/generator";

const cat = getCatalog("punjab-9-physics")!;
assert.ok(cat, "catalog loads");

// every bank question and every current-syllabus board question sits in a live (not removed) topic
const live = new Set(Object.entries(cat.topics).flatMap(([c, ts]) => ts.filter((t) => !t.removed).map((t) => topicKey(Number(c), t.sec))));
for (const i of cat.items) {
  if (i.source === "bank" || i.st === "cur") assert.ok(live.has(topicKey(i.ch!, i.sec!)), `${i.id} topic ${i.ch}|${i.sec} is live`);
  if (i.source === "board" && i.st === "rem") assert.ok(!live.has(topicKey(i.ch!, i.sec!)), `${i.id} marked removed but topic is live`);
}

// whole book pool: board questions merged by concept, no removed/old ones
const all = live;
for (const t of ["mcq", "short", "long"] as const) {
  const pool = poolFor(cat, all, t);
  assert.ok(pool.length > 0);
  const keys = pool.filter((i) => i.source === "board").map((i) => i.key);
  assert.equal(new Set(keys).size, keys.length, `${t}: one entry per board concept`);
  assert.ok(pool.every((i) => i.source === "bank" || i.st === "cur"));
}

// one topic only gives questions from that topic
const one = new Set([topicKey(2, "2.12")]);
assert.ok(poolFor(cat, one, "long").every((i) => i.ch === 2 && i.sec === "2.12"));

// most repeated is sorted and counts distinct papers
const rep = mostRepeated(cat, "short", true);
assert.ok(rep.length > 5);
for (let k = 1; k < rep.length; k++) assert.ok((rep[k - 1].asked ?? 0) >= (rep[k].asked ?? 0));
assert.ok(rep.every((i) => new Set(i.papers).size === i.asked));

// custom paper: totals and long-part pairing
const mcq = poolFor(cat, all, "mcq").slice(0, 12).map((i) => i.id);
const short = poolFor(cat, all, "short").slice(0, 16).map((i) => i.id);
const longPool = poolFor(cat, all, "long");
const long = [...longPool.filter((i) => i.part === "a").slice(0, 3), ...longPool.filter((i) => i.part === "b").slice(0, 3)].map((i) => i.id);
assert.equal(pairLongParts(cat, long).length, 3);
const paper = buildCustomPaper(cat, { mcq, short, long }, DEFAULT_CUSTOM, 5, 9, "physics");
assert.equal(paper.sections.filter((s) => s.type === "short").length, 2, "16 shorts print as two groups of 8");
const longMarks = paper.sections.filter((s) => s.type === "long").map((s) => s.marksEach);
assert.equal(paper.totalMarks, 12 + 2 * 5 * 2 + 2 * longMarks[0]);
// swap keeps type and part, never duplicates
const ls = paper.sections.find((s) => s.type === "long")!.slots[1];
const { paper: p2, swapped } = swapCustom(paper, cat, all, ls.key, rng(1));
assert.ok(swapped);
const after = p2.sections.flatMap((s) => s.slots).find((s) => s.key === ls.key)!;
assert.equal(cat.byId.get(after.pick!)!.part, ls.part);
const ids = p2.sections.flatMap((s) => s.slots.map((x) => x.pick));
assert.equal(new Set(ids).size, ids.length);

// old papers rebuild to 60 marks with 12 MCQs, 24 short, 6 long parts
for (const op of cat.oldPapers) {
  const pp = oldPaperToPaper(op, 9, "physics");
  assert.equal(pp.totalMarks, 60, op.id);
  assert.equal(pp.sections[0].slots.length, 12);
  assert.equal(pp.sections.filter((s) => s.type === "short").reduce((n, s) => n + s.slots.length, 0), 24);
  assert.equal(pp.sections.filter((s) => s.type === "long").reduce((n, s) => n + s.slots.length, 0), 6);
  for (const s of pp.sections) for (const sl of s.slots) assert.ok(cat.byId.has(sl.pick!));
}
console.log(`Flow checks passed (${cat.items.length} questions, ${cat.oldPapers.length} old papers).`);
