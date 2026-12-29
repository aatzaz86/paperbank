// KP boards, Class 11 and 12 (HSSC), plus SSC Mathematics 10 and Computer Science 9 and 10: every board paper and full-book test carries the full marks of the BISE Peshawar
// model paper, every board paper is filled (no empty slot), each long question's parts keep the pattern's marks,
// and a chapter test works for every chapter that has questions.
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateBoardPaper } from "../src/lib/generator";
import { buildCustomPaper, pickTest, testSetupFor } from "../src/lib/custom";

const TOTAL: Record<string, number> = {
  "11-physics": 85, "11-chemistry": 85, "11-biology": 85, "11-mathematics": 100, "11-computer": 75,
  "12-physics": 85, "12-chemistry": 85, "12-biology": 85, "12-mathematics": 100, "12-computer": 75, "12-pakstudies": 50,
  "10-mathematics": 75, "9-computer": 55, "10-computer": 55,
};
for (const [key, want] of Object.entries(TOTAL)) {
  const [cls, subject] = [Number(key.split("-")[0]), key.split("-")[1]];
  const pattern = getPattern(subject, cls, "kpk")!;
  assert.ok(pattern, `kpk ${key} pattern`);
  assert.equal(pattern.total, want, `kpk ${key} pattern total`);
  const bank = getBank(`kpk-${key}`)!;
  assert.ok(bank, `kpk ${key} bank`);
  for (const seed of [1, 2, 3, 4, 5, 6, 7, 8]) {
    const paper = generateBoardPaper(pattern, bank, seed);
    assert.equal(paper.totalMarks, want, `kpk ${key} board paper seed ${seed}`);
    for (const s of paper.sections) for (const slot of s.slots) assert.ok(slot.pick, `kpk ${key} seed ${seed}: empty slot ${slot.key}`);
    assert.equal(paper.warnings.length, 0, `kpk ${key} seed ${seed} warnings: ${paper.warnings.join("; ")}`);
  }
  const cat = getCatalog(`kpk-${key}`)!;
  const chapters = pattern.chapters.filter((c) => !c.excluded).map((c) => c.no);
  const { size, opts } = testSetupFor(pattern, "full");
  for (const seed of [3, 5, 9]) {
    const full = buildCustomPaper(cat, pickTest(cat, chapters, size, seed), opts, seed, cls, subject);
    assert.equal(full.totalMarks, want, `kpk ${key} full-book test seed ${seed}`);
  }
  const withQ = chapters.filter((c) => bank.mcq.some((q) => q.ch === c));
  for (const ch of withQ) {
    const t = testSetupFor(pattern, "chapter");
    const p = buildCustomPaper(cat, pickTest(cat, [ch], t.size, 7), t.opts, 7, cls, subject);
    assert.ok(p.totalMarks > 0, `kpk ${key} chapter ${ch} test`);
  }
  // marks of each long part stay the same through the bank (catalog uses one value per part)
  for (const part of ["a", "b"]) assert.ok(new Set(bank.long.filter((q) => q.part === part).map((q) => q.marks)).size <= 1, `kpk ${key} part ${part} marks`);
  if (subject === "pakstudies" || key === "10-mathematics") {
    for (const k of ["mcq", "short", "long"] as const)
      for (const q of bank[k]) {
        assert.ok(cat.urdu[q.q], `kpk ${key} Urdu missing: ${q.q}`);
        for (const o of (q as { o?: string[] }).o ?? []) assert.ok(cat.urdu[o] || !/[a-z]{3}/i.test(o), `kpk ${key} Urdu option missing: ${o}`);
      }
  } else assert.deepEqual(cat.urdu, {}, `kpk ${key} is English only`);
  console.log(`kpk ${key}: ${bank.mcq.length} MCQs, ${bank.short.length} short, ${bank.long.length} long parts; papers and tests OK.`);
}
