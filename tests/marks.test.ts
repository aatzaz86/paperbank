// Every paper we make for the 2027 exam must carry the subject's full marks.
import assert from "node:assert/strict";
import { getBank, getPattern } from "../src/lib/bank";
import { getCatalog } from "../src/lib/catalog";
import { generateBoardPaper } from "../src/lib/generator";
import { bookHalves, buildCustomPaper, pickTest, remixOldPaper, testSetupFor } from "../src/lib/custom";

// Punjab board totals: science 60, maths/English/Urdu 75, Pak Studies/Islamiat 100, Tarjuma-tul-Quran and Computer 50
const TOTAL: Record<string, number> = { physics: 60, chemistry: 60, biology: 60, mathematics: 75, english: 75, urdu: 75, pakstudies: 100, islamiat: 100, tarjuma: 50, computer: 50 };
let n = 0;
for (const key of ["9-physics", "10-physics", "9-chemistry", "10-chemistry", "9-biology", "10-biology", "9-mathematics", "10-mathematics", "9-computer", "10-computer", "10-pakstudies"]) {
  const [cls, subject] = [Number(key.split("-")[0]), key.split("-")[1]];
  const want = TOTAL[subject];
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
for (const c of [9, 10]) assert.equal(getPattern("tarjuma", c)!.total, TOTAL.tarjuma, `tarjuma ${c} pattern total`);
console.log(`Marks checks passed (${n} subjects).`);
