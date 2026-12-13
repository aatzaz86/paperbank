// Sindh boards: every paper carries full marks, every chapter test works, and every question has Urdu text.
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateBoardPaper } from "../src/lib/generator";
import { buildCustomPaper, pickTest, testSetupFor } from "../src/lib/custom";

const TOTAL: Record<string, number> = { "9-physics": 60, "9-chemistry": 60, "9-biology": 60, "9-mathematics": 75, "9-computer": 60, "9-islamiat": 75, "10-physics": 60, "10-chemistry": 60, "10-biology": 60, "10-mathematics": 75, "10-computer": 60, "10-pakstudies": 75, "11-physics": 85, "11-chemistry": 85, "11-mathematics": 100, "11-biology": 85, "11-computer": 85, "11-islamiat": 50, "12-physics": 85, "12-chemistry": 85, "12-biology": 85, "12-mathematics": 100, "12-computer": 85, "12-pakstudies": 50 };
for (const [key, want] of Object.entries(TOTAL)) {
  const [cls, subject] = [Number(key.split("-")[0]), key.split("-")[1]];
  const pattern = getPattern(subject, cls, "sindh")!;
  assert.ok(pattern, `sindh ${key} pattern`);
  assert.equal(pattern.total, want, `sindh ${key} pattern total`);
  const bank = getBank(`sindh-${key}`)!;
  for (const seed of [1, 2, 3, 4, 5]) assert.equal(generateBoardPaper(pattern, bank, seed).totalMarks, want, `sindh ${key} board paper seed ${seed}`);
  const cat = getCatalog(`sindh-${key}`)!;
  const { size, opts } = testSetupFor(pattern, "full");
  const full = buildCustomPaper(cat, pickTest(cat, pattern.chapters.map((c) => c.no), size, 5), opts, 5, cls, subject);
  assert.equal(full.totalMarks, want, `sindh ${key} full-book test`);
  for (const k of ["mcq", "short", "long"] as const)
    for (const q of bank[k]) {
      assert.ok(cat.urdu[q.q], `sindh ${key} Urdu missing: ${q.q}`);
      for (const o of (q as { o?: string[] }).o ?? []) assert.ok(cat.urdu[o] || !/[a-z]{3}/i.test(o), `sindh ${key} Urdu option missing: ${o}`);
    }
  console.log(`sindh ${key}: ${bank.mcq.length} MCQs, ${bank.short.length} short, ${bank.long.length} long; papers, tests and Urdu OK.`);
}
