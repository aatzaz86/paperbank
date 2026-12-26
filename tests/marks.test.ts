// Every paper we make for the 2027 exam must carry the subject's full marks.
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateBoardPaper } from "../src/lib/generator";
import { bookHalves, buildCustomPaper, longSameChapter, pickTest, remixOldPaper, testSetupFor } from "../src/lib/custom";

// Punjab board totals: science 60, maths/English/Urdu 75, Pak Studies/Islamiat 100, Tarjuma-tul-Quran and Computer 50
const TOTAL: Record<string, number> = { physics: 60, chemistry: 60, biology: 60, mathematics: 75, english: 75, urdu: 75, pakstudies: 100, islamiat: 100, tarjuma: 50, computer: 50, computertech: 40 };
// Class 11 (1st year): physics/chemistry/biology 85, maths/English/Urdu 100, computer 75, Islamiat and Tarjuma 50
const TOTAL11: Record<string, number> = { physics: 85, chemistry: 85, biology: 85, mathematics: 100, english: 100, urdu: 100, computer: 75, islamiat: 50, tarjuma: 50, pakstudies: 50 };
let n = 0;
for (const key of ["9-physics", "10-physics", "9-chemistry", "10-chemistry", "9-biology", "10-biology", "9-mathematics", "10-mathematics", "9-computer", "10-computer", "9-computertech", "10-pakstudies", "11-physics", "11-mathematics", "11-biology", "11-chemistry", "11-computer", "12-physics", "12-mathematics", "12-chemistry", "12-biology", "12-computer", "12-pakstudies"]) {
  const [cls, subject] = [Number(key.split("-")[0]), key.split("-")[1]];
  const want = cls >= 11 ? TOTAL11[subject] : TOTAL[subject];
  const pattern = getPattern(subject, cls)!;
  assert.equal(pattern.total, want, `${key} pattern total`);
  assert.equal(generateBoardPaper(pattern, getBank(`punjab-${key}`)!, 5).totalMarks, want, `${key} board paper`);
  const cat = getCatalog(`punjab-${key}`)!;
  const { size, opts } = testSetupFor(pattern, "full");
  const full = buildCustomPaper(cat, pickTest(cat, pattern.chapters.filter((c) => !c.excluded).map((c) => c.no), size, 5), opts, 5, cls, subject);
  assert.equal(full.totalMarks, want, `${key} full-book test`);
  // half book tests are full papers too (both halves)
  const live = pattern.chapters.filter((c) => !c.excluded).map((c) => c.no);
  for (const half of bookHalves(live)) {
    const h = testSetupFor(pattern, "half");
    const hp = buildCustomPaper(cat, pickTest(cat, half, h.size, 5), h.opts, 5, cls, subject);
    assert.equal(hp.totalMarks, want, `${key} half-book test ch ${half.join(",")}`);
  }
  for (const op of cat.oldPapers) assert.equal(remixOldPaper(cat, op, 5, cls, subject).totalMarks, want, `${key} remix of ${op.id}`);
  // chapters chosen for each type (only the first chapter for every type) still give the full marks
  const one = { mcq: [live[0]], short: [live[0]], long: [live[0]] };
  const fb = buildCustomPaper(cat, pickTest(cat, live, size, 5, one), opts, 5, cls, subject);
  assert.equal(fb.totalMarks, want, `${key} full-book test with chapters chosen per type`);
  n++;
}
for (const p of [getPattern("english", 9)!, getPattern("english", 10)!, getPattern("urdu", 9)!, getPattern("urdu", 10)!]) assert.equal(p.total, 75, `${p.subject} ${p.class} pattern total`);
assert.equal(getPattern("islamiat", 9)!.total, TOTAL.islamiat, "islamiat 9 pattern total");
assert.equal(getPattern("islamiat", 11)!.total, TOTAL11.islamiat, "islamiat 11 pattern total");
assert.equal(getPattern("tarjuma", 11)!.total, TOTAL11.tarjuma, "tarjuma 11 pattern total");
assert.equal(getPattern("tarjuma", 12)!.total, TOTAL11.tarjuma, "tarjuma 12 pattern total");
assert.equal(getPattern("english", 11)!.total, TOTAL11.english, "english 11 pattern total");
assert.equal(getPattern("english", 12)!.total, TOTAL11.english, "english 12 pattern total");
assert.equal(getPattern("urdu", 12)!.total, TOTAL11.urdu, "urdu 12 pattern total");
assert.equal(getPattern("urdu", 11)!.total, TOTAL11.urdu, "urdu 11 pattern total");
for (const c of [9, 10]) assert.equal(getPattern("tarjuma", c)!.total, TOTAL.tarjuma, `tarjuma ${c} pattern total`);
// Computer: every test is the board layout (10 MCQs, 3 groups of 6 short attempt 4, long 2 of 3), long (a) and (b) from one chapter
for (const cls of [9, 10]) {
  const pattern = getPattern("computer", cls)!;
  const cat = getCatalog(`punjab-${cls}-computer`)!;
  const live = pattern.chapters.filter((c) => !c.excluded).map((c) => c.no);
  assert.ok(longSameChapter(pattern));
  for (const [scope, chs] of [["full", live], ["half", bookHalves(live)[0]], ["chapter", [live[1], live[2]]]] as const) {
    const { size, opts } = testSetupFor(pattern, scope);
    const p = buildCustomPaper(cat, pickTest(cat, [...chs], size, 7, {}, true), opts, 7, cls, "computer");
    const where = `computer ${cls} ${scope} test`;
    assert.equal(p.totalMarks, 50, where);
    const secs = p.sections.filter((s) => s.type === "short");
    assert.deepEqual(secs.map((s) => [s.given, s.attempt]), [[6, 4], [6, 4], [6, 4]], where);
    assert.equal(p.sections.find((s) => s.type === "mcq")!.given, 10, where);
    for (const s of p.sections.filter((x) => x.type === "long")) {
      const chs2 = s.slots.map((sl) => cat.byId.get(sl.pick!)!.ch);
      assert.equal(new Set(chs2).size, 1, `${where}: ${s.id} parts from two chapters`);
    }
  }
}
console.log(`Marks checks passed (${n} subjects).`);
