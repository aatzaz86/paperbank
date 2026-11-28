// Run with: npm test
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { generateBoardPaper, generateChapterTest, swapSlot, slotOrder, optionOrder, rng } from "../src/lib/generator";

const bank = getBank("punjab-9-physics")!;
const pattern = getPattern("physics", 9)!;
let checks = 0;

for (let seed = 1; seed <= 500; seed++) {
  const p = generateBoardPaper(pattern, bank, seed);
  assert.equal(p.totalMarks, 60);
  const picks = p.sections.flatMap((s) => s.slots.map((x) => x.pick)).filter(Boolean);
  assert.equal(new Set(picks).size, picks.length, "no question repeats");
  // MCQ and short slots follow the pattern's chapter counts
  for (const sec of pattern.sections) {
    if (sec.type !== "mcq" && sec.type !== "short") continue;
    const got = p.sections.find((s) => s.id === sec.id)!;
    for (const [ch, n] of Object.entries(sec.from_chapters))
      assert.equal(got.slots.filter((s) => s.ch === Number(ch)).length, n, `${sec.id} ch${ch}`);
  }
  // long questions: (a) and (b) from different chapters of the same block
  for (const s of p.sections.filter((x) => x.type === "long")) {
    const [a, b] = s.slots;
    assert.notEqual(a.ch, b.ch, `${s.id} parts from different chapters`);
    const block = ({ Q5: [1, 2, 3], Q6: [4, 5, 6], Q7: [7, 8, 9] } as Record<string, number[]>)[s.id];
    assert.ok(block.includes(a.ch) && block.includes(b.ch));
    for (const sl of s.slots) if (sl.pick) assert.ok(sl.pick.includes(`-L${sl.part!.toUpperCase()}`), "part kind matches");
  }
  // every picked question really belongs to its slot's chapter
  for (const s of p.sections) for (const sl of s.slots) if (sl.pick) assert.ok(sl.pick.startsWith(`P9-C${sl.ch}-`));
  checks++;
}
// same seed -> same paper
assert.deepEqual(generateBoardPaper(pattern, bank, 42), generateBoardPaper(pattern, bank, 42));

// chapter test on chapters 1-3 should be complete (no empty slots)
for (let seed = 1; seed <= 500; seed++) {
  const p = generateChapterTest(pattern, bank, { chapters: [1, 2, 3], mcq: 12, shortGiven: 12, shortAttempt: 8, longGiven: 3, longAttempt: 2, objectiveMin: 15, subjectiveMin: 75 }, seed);
  assert.equal(p.warnings.length, 0, `seed ${seed}: ${p.warnings.join("; ")}`);
  assert.equal(p.totalMarks, 12 + 16 + 18);
  const picks = p.sections.flatMap((s) => s.slots.map((x) => x.pick));
  assert.equal(new Set(picks).size, picks.length);
  for (const s of p.sections.filter((x) => x.type === "long")) assert.notEqual(s.slots[0].ch, s.slots[1].ch);
  checks++;
}
// single chapter test works too
const one = generateChapterTest(pattern, bank, { chapters: [2], mcq: 10, shortGiven: 8, shortAttempt: 5, longGiven: 2, longAttempt: 1, objectiveMin: 10, subjectiveMin: 50 }, 7);
assert.equal(one.warnings.length, 0, one.warnings.join("; "));

// swap keeps chapter and type, never repeats
const p0 = generateBoardPaper(pattern, bank, 9);
const key = p0.sections[1].slots[0].key;
const { paper: p1, swapped } = swapSlot(p0, bank, key, rng(3));
assert.ok(swapped);
const before = p0.sections[1].slots[0], after = p1.sections[1].slots[0];
assert.notEqual(before.pick, after.pick);
assert.equal(after.ch, before.ch);
const picks1 = p1.sections.flatMap((s) => s.slots.map((x) => x.pick)).filter(Boolean);
assert.equal(new Set(picks1).size, picks1.length);

// sets: set B reorders but keeps the same questions; options are a permutation
const sec = p0.sections[0];
const b = slotOrder(sec, 1, p0.seed);
assert.deepEqual(b.map((x) => x.key).sort(), sec.slots.map((x) => x.key).sort());
assert.deepEqual([...optionOrder("P9-C1-M01", 1, 5)].sort(), [0, 1, 2, 3]);

// board paper with only chapters 1-3 in the bank: chapters 4-9 show as missing
const full = generateBoardPaper(pattern, bank, 1);
console.log("Board paper warnings (expected until chapters 4-9 are added):", full.warnings.length);
console.log(`All engine checks passed (${checks} papers generated).`);
