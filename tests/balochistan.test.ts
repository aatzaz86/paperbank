// Balochistan Class 10 (BBISE SSC-II, current 2006-curriculum course): physics and biology papers are 63 marks,
// mathematics 75, computer 56 (English only), and Class 11 computer, physics, biology and chemistry 80 (BBISE HSSC-I model papers, English only), with blocks of different marks (2024 annual papers). Every board paper and full-book test carries
// those marks, every place is filled with a question of the right kind, and a chapter test works for each chapter.
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateBoardPaper, swapSlot } from "../src/lib/generator";
import { buildCustomPaper, pickTest, testSetupFor } from "../src/lib/custom";

const TOTAL: Record<string, number> = { "10-physics": 63, "10-biology": 63, "10-mathematics": 75, "10-chemistry": 63, "10-computer": 56, "11-computer": 80, "11-physics": 80, "11-biology": 80, "11-chemistry": 80, "12-mathematics": 100, "12-computer": 75, "12-pakstudies": 50 };
for (const [key, want] of Object.entries(TOTAL)) {
  const [cls, subject] = [Number(key.split("-")[0]), key.split("-")[1]];
  const pattern = getPattern(subject, cls, "balochistan")!;
  assert.ok(pattern, `balochistan ${key} pattern`);
  assert.equal(pattern.total, want, `balochistan ${key} pattern total`);
  const bank = getBank(`balochistan-${key}`)!;
  const cat = getCatalog(`balochistan-${key}`)!;
  assert.ok(bank && cat, `balochistan ${key} bank and catalog`);
  for (const seed of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) {
    const paper = generateBoardPaper(pattern, bank, seed);
    assert.equal(paper.totalMarks, want, `balochistan ${key} board paper seed ${seed}`);
    const ids = paper.sections.flatMap((s) => s.slots.map((x) => x.pick));
    assert.equal(new Set(ids).size, ids.length, `balochistan ${key} seed ${seed}: a question twice`);
    for (const s of paper.sections)
      for (const slot of s.slots) {
        assert.ok(slot.pick, `balochistan ${key} seed ${seed}: empty slot ${slot.key}`);
        if (slot.only) {
          const q = [...bank.short, ...bank.long].find((x) => x.id === slot.pick) as { kind?: string };
          assert.equal(q.kind, slot.only, `balochistan ${key} seed ${seed}: ${slot.key} wrong kind`);
        }
      }
    assert.equal(paper.warnings.length, 0, `balochistan ${key} seed ${seed} warnings: ${paper.warnings.join("; ")}`);
    // swapping keeps the kind of question
    const kinded = paper.sections.flatMap((s) => s.slots).find((x) => x.only);
    if (kinded) {
      const r = swapSlot(paper, bank, kinded.key, () => 0.5);
      const after = r.paper.sections.flatMap((s) => s.slots).find((x) => x.key === kinded.key)!;
      const q = [...bank.short, ...bank.long].find((x) => x.id === after.pick) as { kind?: string };
      assert.equal(q.kind, kinded.only, `balochistan ${key}: swap changed the kind`);
    }
  }
  // a test keeps each kind of short question in its own block (chemistry: 1-mark blanks never sit among 3-mark questions)
  const kindsOk = (t: { sections: { type: string; marksEach: number; slots: { pick: string | null; only?: string }[] }[] }, what: string) => {
    for (const s of t.sections.filter((x) => x.type === "short"))
      for (const sl of s.slots) {
        const q = bank.short.find((x) => x.id === sl.pick) as { kind?: string } | undefined;
        if (q?.kind) assert.equal(q.kind, sl.only, `balochistan ${key} ${what}: a "${q.kind}" question in a ${s.marksEach}-mark block`);
      }
  };
  const chapters = pattern.chapters.filter((c) => !c.excluded).map((c) => c.no);
  for (const scope of ["full", "half"] as const) {
    const { size, opts } = testSetupFor(pattern, scope);
    for (const seed of [3, 5, 9]) {
      const t = buildCustomPaper(cat, pickTest(cat, chapters, size, seed, {}, false, opts), opts, seed, cls, subject);
      if (scope === "full") assert.equal(t.totalMarks, want, `balochistan ${key} full-book test seed ${seed}`);
      else assert.ok(t.totalMarks > 0, `balochistan ${key} half-book test`);
      const ids = t.sections.flatMap((s) => s.slots.map((x) => x.pick));
      assert.equal(new Set(ids).size, ids.length, `balochistan ${key} ${scope} test seed ${seed}: a question twice`);
      kindsOk(t, `${scope} test seed ${seed}`);
    }
  }
  for (const ch of chapters.filter((c) => bank.mcq.some((q) => q.ch === c))) {
    const t = testSetupFor(pattern, "chapter");
    const p = buildCustomPaper(cat, pickTest(cat, [ch], t.size, 7, {}, false, t.opts), t.opts, 7, cls, subject);
    assert.ok(p.totalMarks > 0, `balochistan ${key} chapter ${ch} test`);
    kindsOk(p, `chapter ${ch} test`);
  }
  // bilingual where the board paper is (computer prints in English only)
  if (subject === "computer" || cls === 11 || key === "12-mathematics") assert.deepEqual(cat.urdu, {}, `balochistan ${key} is English only`);
  else for (const k of ["mcq", "short", "long"] as const)
    for (const q of bank[k]) {
      assert.ok(cat.urdu[q.q], `balochistan ${key} Urdu missing: ${q.q}`);
      for (const o of (q as { o?: string[] }).o ?? []) assert.ok(cat.urdu[o], `balochistan ${key} Urdu option missing: ${o}`);
    }
  console.log(`balochistan ${key}: ${bank.mcq.length} MCQs, ${bank.short.length} short, ${bank.long.length} long; papers and tests OK.`);
}
