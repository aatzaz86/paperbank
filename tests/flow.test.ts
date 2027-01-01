// Checks for the topic → question → paper flow and the old papers. Run with: npm test
import { makeUrdu, urLongNote } from "../src/lib/paperLang";
import assert from "node:assert/strict";
import { allTopicKeys, bankWithBoard, boardPaperName, dropDuplicateMcqs, getCatalog, liveTopicKeys, mostRepeated, poolFor, topicKey, wholeChapterRemoved } from "../src/lib/catalog";
import { addLongPart, bookHalves, exercisePicks, longSameChapter, pickTest, testSetupFor, TEST_OPTIONS, TEST_SIZES, buildCustomPaper, DEFAULT_CUSTOM, oldPaperToPaper, remixOldPaper, removeLongPart, swapCustom } from "../src/lib/custom";
import { generateBoardPaper, rng } from "../src/lib/generator";
import { getPattern } from "../src/lib/bank";
import { toUrdu } from "../src/lib/urdu";

let total = 0;
for (const [subject, oneCh, oneSec, cls] of [["physics", 2, "2.12", 9], ["chemistry", 4, "4.7", 9], ["biology", 6, "6.2", 9], ["mathematics", 7, "7.2", 9], ["computer", 3, "3.4", 9], ["physics", 14, "14.4", 10], ["chemistry", 16, "16.7", 10], ["pakstudies", 3, "3.1", 10], ["mathematics", 7, "7.2", 10], ["biology", 3, "3.2", 10], ["computer", 4, "4.4", 10], ["physics", 5, "5.11", 11], ["mathematics", 6, "6.2", 11], ["biology", 8, "8.11", 11], ["chemistry", 9, "9.7", 11], ["computer", 4, "4.1.2", 11], ["physics", 18, "18.2", 12], ["mathematics", 3, "3.4", 12], ["chemistry", 22, "22.4", 12], ["biology", 19, "19.3.3", 12], ["computer", 4, "4.2", 12], ["pakstudies", 2, "2.4", 12]] as const) {
const cat = getCatalog(`punjab-${cls}-${subject}`)!;
assert.ok(cat, "catalog loads");
// Pakistan Studies: whole 10-mark long questions (no part (b)) and no typed board papers yet
const single = !cat.bank.long.some((q) => q.part === "b");
const hasBoard = cat.oldPapers.length > 0;

// every bank question and every current-syllabus board question sits in a live (not removed) topic
const live = new Set(Object.entries(cat.topics).flatMap(([c, ts]) => ts.filter((t) => !t.removed).map((t) => topicKey(Number(c), t.sec))));
for (const i of cat.items) {
  // (a book exercise item removed from the 2027 syllabus, st "rem", may sit in a removed topic)
  if ((i.source === "bank" && i.st !== "rem") || i.st === "cur") assert.ok(live.has(topicKey(i.ch!, i.sec!)), `${i.id} topic ${i.ch}|${i.sec} is live`);
  if (i.source === "board" && i.st === "rem") assert.ok(!live.has(topicKey(i.ch!, i.sec!)), `${i.id} marked removed but topic is live`);
}

// whole book pool: board questions merged by concept, no removed/old ones
const all = live;
assert.deepEqual([...liveTopicKeys(cat)].sort(), [...live].sort());
for (const t of ["mcq", "short", "long"] as const) {
  const pool = poolFor(cat, all, t);
  assert.ok(pool.length > 0);
  const keys = pool.filter((i) => i.source === "board").map((i) => i.key);
  assert.equal(new Set(keys).size, keys.length, `${t}: one entry per board concept`);
  assert.ok(pool.every((i) => i.source === "bank" || i.st === "cur"));
}

// a removed topic ticked by the teacher gives its past board questions (marked rem), never old-book ones
const remTopic = cat.items.find((i) => i.source === "board" && i.st === "rem");
if (hasBoard) {
  const remPool = poolFor(cat, new Set([topicKey(remTopic!.ch!, remTopic!.sec!)]), remTopic!.type);
  assert.ok(remPool.length > 0 && remPool.every((i) => i.st === "rem"));
}

// misprinted board MCQs (no correct option) are never offered for new papers
assert.ok(poolFor(cat, all, "mcq").every((i) => i.source === "bank" || i.a !== undefined));

// one topic only gives questions from that topic
const one = new Set([topicKey(oneCh, oneSec)]);
assert.ok(poolFor(cat, one, "long").length > 0);
assert.ok(poolFor(cat, one, "long").every((i) => i.ch === oneCh && i.sec === oneSec));

// most repeated is sorted and counts distinct papers
const rep = mostRepeated(cat, "short", true);
assert.ok(rep.length > 5 || !hasBoard);
for (let k = 1; k < rep.length; k++) assert.ok((rep[k - 1].asked ?? 0) >= (rep[k].asked ?? 0));
assert.ok(rep.every((i) => new Set(i.papers).size === i.asked));

// custom paper: totals and long-part pairing
const mcq = poolFor(cat, all, "mcq").slice(0, 12).map((i) => i.id);
const short = poolFor(cat, all, "short").slice(0, 16).map((i) => i.id);
const longPool = poolFor(cat, all, "long");
const as = longPool.filter((i) => i.part === "a").slice(0, 3).map((i) => i.id);
const bs = longPool.filter((i) => i.part === "b").slice(0, 3).map((i) => i.id);
// teacher builds long questions part by part: b's fill the questions that have only an a
let long = as.reduce((l, id) => addLongPart(l, id, "a"), [] as ReturnType<typeof addLongPart>);
long = bs.reduce((l, id) => addLongPart(l, id, "b"), long);
if (single) {
  assert.equal(bs.length, 0);
  assert.equal(longPool.length, cat.bank.long.length, "every long question is a whole part (a)");
  assert.equal(removeLongPart(long, as[0]).length, 2, "a removed question disappears");
} else {
  assert.deepEqual(long.map((p) => [p.a, p.b]), as.map((a, k) => [a, bs[k]]));
  // teacher's chosen (b) goes into the question they pointed at
  const chosenB = longPool.filter((i) => i.part === "b")[5].id;
  const moved = addLongPart(long.map((p, k) => (k === 1 ? { ...p, b: null } : p)), chosenB, "b", 1);
  assert.equal(moved[1].b, chosenB);
  assert.equal(removeLongPart(removeLongPart(long, as[0]), bs[0]).length, 2, "an empty question disappears");
}
const paper = buildCustomPaper(cat, { mcq, short, long }, DEFAULT_CUSTOM, 5, cls, subject);
assert.equal(paper.sections.filter((s) => s.type === "short").length, 2, "16 shorts print as two groups of 8");
const longMarks = paper.sections.filter((s) => s.type === "long").map((s) => s.marksEach);
assert.equal(paper.totalMarks, 12 + 2 * 5 * 2 + 2 * longMarks[0]);
// swap keeps type and part, never duplicates
const lslots = paper.sections.find((s) => s.type === "long")!.slots;
const ls = lslots[lslots.length - 1];
const { paper: p2, swapped } = swapCustom(paper, cat, all, ls.key, rng(1));
assert.ok(swapped);
const after = p2.sections.flatMap((s) => s.slots).find((s) => s.key === ls.key)!;
assert.equal(cat.byId.get(after.pick!)!.part, ls.part);
const ids = p2.sections.flatMap((s) => s.slots.map((x) => x.pick));
assert.equal(new Set(ids).size, ids.length);

// a question with only part (a) still prints
const onlyA = buildCustomPaper(cat, { mcq: [], short: [], long: [{ a: as[0], b: null }] }, DEFAULT_CUSTOM, 5, cls, subject);
assert.equal(onlyA.sections[0].slots.length, 1);

// board paper from past questions: same pattern, no gaps, past questions used
const pattern = getPattern(subject, cls)!;
const { bank: mb, boardScore } = bankWithBoard(cat);
for (const [w, min] of [[1, 15], [0.5, 5]] as const) {
  const bp = generateBoardPaper(pattern, mb, 11, { prefer: boardScore, weight: w });
  assert.equal(bp.totalMarks, pattern.total);
  assert.equal(bp.warnings.length, 0, bp.warnings.join("; "));
  const picks = bp.sections.flatMap((s) => s.slots.map((x) => x.pick!));
  assert.equal(new Set(picks).size, picks.length);
  const fromBoard = picks.filter((id) => boardScore.has(id)).length;
  assert.ok(fromBoard >= (hasBoard ? min : 0), `weight ${w}: ${fromBoard} board questions`);
  for (const id of picks) assert.ok(!boardScore.has(id) || cat.byId.get(id)!.st === "cur");
}

// remix: same layout, nothing out of syllabus, nothing from the original paper
for (const op of cat.oldPapers) {
  const base = oldPaperToPaper(op, cls, subject);
  const rx = remixOldPaper(cat, op, 3, cls, subject);
  // the remix is for the 2027 exam: it carries today's full marks (2022 smart-syllabus papers had fewer)
  assert.equal(rx.totalMarks, pattern.total, `${op.id} remix total`);
  // a long question printed whole (maths Q9 theorem) is remixed as parts (a) + (b)
  const whole = (s: (typeof base.sections)[number]) => s.type === "long" && s.slots.length === 1;
  const mcqNow = (pattern.sections.find((x) => x.type === "mcq") as { given: number }).given;
  assert.deepEqual(rx.sections.map((s) => s.slots.length), base.sections.map((s) => (whole(s) ? 2 : s.type === "mcq" ? Math.max(s.slots.length, mcqNow) : s.slots.length)));
  const oldConcepts = new Set(op.items.map((i) => `${i.type}|${i.key}`));
  const picks = rx.sections.flatMap((s) => s.slots.map((x) => x.pick));
  assert.ok(picks.every(Boolean), `${op.id} remix fills every place`);
  assert.equal(new Set(picks).size, picks.length);
  for (const id of picks) {
    const it = cat.byId.get(id!)!;
    assert.ok(it.source === "bank" || (it.st === "cur" && !oldConcepts.has(`${it.type}|${it.key}`)), `${op.id}: ${id}`);
  }
  rx.sections.filter((s) => s.type === "long").forEach((s, k) => {
    const b = base.sections.filter((x) => x.type === "long")[k];
    assert.deepEqual(s.slots.map((x) => x.part), whole(b) ? ["a", "b"] : b.slots.map((x) => x.part));
  });
}

// ready-made tests: every chapter alone, each half, the full book
{
  const chs = getPattern(subject, cls)!.chapters.filter((c) => !c.excluded).map((c) => c.no);
  const [h1, h2] = bookHalves(chs);
  const pat = getPattern(subject, cls)!;
  const lm = (cat.bank.long.find((q) => q.part === "a")?.marks ?? 0) + (cat.bank.long.find((q) => q.part === "b")?.marks ?? 0);
  const cases: [string, number[], keyof typeof TEST_SIZES][] = [
    ...chs.map((c) => [`ch${c}`, [c], "chapter"] as [string, number[], keyof typeof TEST_SIZES]),
    ["half1", h1, "half"], ["half2", h2, "half"], ["full", chs, "full"],
  ];
  for (const [name, list, scope] of cases)
    for (let seed = 1; seed <= 20; seed++) {
      const { size, opts } = testSetupFor(pat, scope);
      const same = longSameChapter(pat);
      const picks = pickTest(cat, list, size, seed, {}, same);
      const tp = buildCustomPaper(cat, picks, opts, seed, cls, subject);
      if (same && scope === "chapter") {
        // computer: a one-chapter test is the board layout; a small chapter gives what it has, all from that chapter
        const ids = tp.sections.flatMap((x) => x.slots.map((y) => y.pick!));
        for (const id of ids) assert.ok(list.includes(cat.byId.get(id)!.ch!), `${subject} ${name}: ${id} outside chapters`);
        assert.ok(tp.totalMarks <= pat.total && tp.totalMarks >= 30, `${subject} ${name} marks ${tp.totalMarks}`);
        continue;
      }
      // Pakistan Studies sets MCQs only from the book exercise: a chapter with fewer exercise MCQs gives what it has
      const mcqHave = cat.bank.mcq.filter((q) => list.includes(q.ch)).length;
      const mcqN = Math.min(size.mcq, mcqHave);
      const shortMarks = opts.shortGroups ? opts.shortGroups.reduce((n, g) => n + g.attempt * 2, 0) : Math.ceil(size.short / opts.shortGroupSize) * opts.shortAttemptPerGroup * 2;
      const marks = mcqN + shortMarks + Math.min(size.long, opts.longAttempt) * lm;
      assert.equal(tp.totalMarks, marks, `${subject} ${name} marks`);
      if (scope === "full") assert.equal(tp.totalMarks, pat.total, `${subject} full-book test has the board paper's total`);
      const ids = tp.sections.flatMap((x) => x.slots.map((y) => y.pick!));
      assert.equal(ids.length, mcqN + size.short + (single ? 1 : 2) * size.long, `${subject} ${name} full`);
      assert.equal(new Set(ids).size, ids.length);
      for (const id of ids) assert.ok(list.includes(cat.byId.get(id)!.ch!), `${subject} ${name}: ${id} outside chapters`);
      if (same) for (const p of picks.long) assert.equal(cat.byId.get(p.a!)!.ch, cat.byId.get(p.b!)!.ch, `${subject} ${name}: one long question from one chapter`);
      else if (list.length > 1 && !single) for (const p of picks.long) assert.notEqual(cat.byId.get(p.a!)!.ch, cat.byId.get(p.b!)!.ch);
      if (single) assert.ok(picks.long.every((p) => p.a && !p.b), "whole long questions");
      if (list.length > 2) assert.ok(new Set(picks.mcq.map((id) => cat.byId.get(id)!.ch)).size >= Math.min(list.length, 6), "spread over chapters");
    }
}
// a test may skip any type of question
const qLongMarks = (cat.bank.long.find((q) => q.part === "a")?.marks ?? 0) + (cat.bank.long.find((q) => q.part === "b")?.marks ?? 0);
for (const size of [{ mcq: 0, short: 8, long: 2 }, { mcq: 10, short: 0, long: 2 }, { mcq: 10, short: 8, long: 0 }, { mcq: 0, short: 0, long: 3 }, { mcq: 12, short: 0, long: 0 }]) {
  const tp = buildCustomPaper(cat, pickTest(cat, getPattern(subject, cls)!.chapters.filter((c) => !c.excluded).slice(0, 2).map((c) => c.no), size, 3), TEST_OPTIONS.half, 3, cls, subject);
  assert.equal(tp.sections.filter((x) => x.type === "mcq").reduce((n, x) => n + x.slots.length, 0), size.mcq);
  assert.equal(tp.sections.filter((x) => x.type === "short").reduce((n, x) => n + x.slots.length, 0), size.short);
  assert.equal(tp.sections.filter((x) => x.type === "long").length, size.long);
  assert.equal(tp.totalMarks, size.mcq + (size.short ? 10 : 0) + Math.min(size.long, 2) * qLongMarks, JSON.stringify(size));
}
total += cat.items.length;
// old papers rebuild to the printed total: science 60 marks (12 MCQs, 24+ short, 6 long parts);
// maths 75 marks (15 MCQs, 27 short, Q5-Q8 in two parts + Q9 whole), 2022 smart syllabus fewer;
// computer 2026 50 marks (10 MCQs, 18 short, Q5-Q7 whole 8-mark questions, attempt 2)
const maths = subject === "mathematics";
const computer = subject === "computer";
for (const op of cat.oldPapers) {
  const pp = oldPaperToPaper(op, cls, subject);
  const mcqs = pp.sections[0].slots.length;
  if (computer) {
    assert.equal(pp.totalMarks, 50, op.id);
    assert.equal(mcqs, 10);
  } else if (maths) {
    assert.equal(pp.totalMarks, mcqs + 36 + (op.year === 2022 ? 16 : 24), op.id);
    assert.ok(mcqs >= 13 && (op.year === 2022 || mcqs === 15), op.id);
  } else {
    assert.equal(pp.totalMarks, 60, op.id);
    assert.equal(mcqs, 12);
  }
  assert.ok(pp.sections.filter((s) => s.type === "short").reduce((n, s) => n + s.slots.length, 0) >= (computer ? 18 : 24));
  assert.equal(pp.sections.filter((s) => s.type === "long").reduce((n, s) => n + s.slots.length, 0), maths ? (op.year === 2026 ? 10 : 9) : computer ? 3 : 6, op.id);
  for (const s of pp.sections) for (const sl of s.slots) assert.ok(cat.byId.has(sl.pick!));
}
// every question and option has its Urdu, with formulas marked left-to-right in pairs (class 11 prints in English only for now)
const urOf = makeUrdu(cat.urdu);
if (cls < 11) for (const i of cat.items)
  for (const t of [i.q, ...(i.o ?? [])]) {
    const u = urOf(t);
    assert.ok(u, `${subject}: no Urdu for "${t}"`);
    assert.equal(u.split("⟨").length, u.split("⟩").length, `${subject}: unbalanced ⟨⟩ in "${u}"`);
  }
console.log(`  ${subject} ${cls}: ${cat.items.length} questions, ${cat.oldPapers.length} old papers`);
}

// Punjab 9 Physics: the book's end-of-chapter exercise sits in the bank (ex), with its label, ALP removals and board-paper mentions
{
  const cat = getCatalog("punjab-9-physics")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 300, "physics 9 exercise loaded");
  assert.ok(ex.every((i) => /^(MCQ|Short|CRQ|Comprehensive|Numerical) \d+\.\d+$/.test(i.exn ?? "")), "every exercise item has its book label");
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some exercise items are out of the 2027 syllabus");
  // removed items: never in the bank that papers and tests use, never in an auto pool of live topics, but listed in the picker
  const liveBankIds = new Set([...cat.bank.mcq, ...cat.bank.short, ...cat.bank.long].map((q) => q.id));
  assert.ok(rem.every((i) => !liveBankIds.has(i.id)), "removed exercise items stay out of catalog.bank");
  const lv = liveTopicKeys(cat);
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, lv, t).some((i) => i.st === "rem" && i.source === "bank"), `no removed exercise ${t} in auto pools`);
    assert.ok(poolFor(cat, lv, t, true).some((i) => i.st === "rem" && i.source === "bank"), `picker lists removed exercise ${t}`);
  }
  // board-paper mentions point at real papers of this subject
  const pids = new Set(cat.oldPapers.map((p) => p.id));
  const tagged = ex.filter((i) => i.bp?.length);
  assert.ok(tagged.length > 100, "exercise items matched with board papers");
  for (const i of tagged) for (const p of i.bp!) assert.ok(pids.has(p), `${i.id}: unknown board paper ${p}`);
  // the "Exercise" card picks exercise items only, all in the 2027 syllabus
  const picks = exercisePicks(cat, lv);
  const picked = [...picks.mcq, ...picks.short, ...picks.long.flatMap((p) => [p.a, p.b].filter(Boolean) as string[])];
  assert.ok(picked.length > 150, "exercise paper has questions");
  for (const id of picked) {
    const it = cat.byId.get(id)!;
    assert.ok(it.ex && it.st !== "rem", `${id} in the exercise picks is a 2027-syllabus exercise item`);
  }
  // when a board MCQ and the book's exercise MCQ ask the same thing, the exercise one is kept
  const allMcq = poolFor(cat, lv, "mcq", true);
  const mcqs = dropDuplicateMcqs(allMcq);
  assert.ok(mcqs.filter((i) => i.ex).length >= allMcq.filter((i) => i.ex).length - 3, "exercise MCQs survive the duplicate check");
  assert.equal(boardPaperName(cat, "2025-G1"), "2025 Gujranwala, Group I");
  assert.equal(boardPaperName(cat, "2026-DGK-G2"), "2026 DG Khan, Group II");
}

// Punjab 9 Biology: the book's end-of-chapter exercise, same fields as physics (label, ALP removals, board-paper mentions)
{
  const cat = getCatalog("punjab-9-biology")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 280, "biology 9 exercise loaded");
  assert.ok(ex.every((i) => /^(MCQ|Short|Long|Inquisitive) \d+\.\d+$/.test(i.exn ?? "")), "every biology exercise item has its book label");
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some biology exercise items are out of the 2027 syllabus");
  assert.ok(ex.filter((i) => i.exn?.startsWith("Inquisitive")).every((i) => i.st === "rem"), "all inquisitive questions are removed for 2027");
  const liveBankIds = new Set([...cat.bank.mcq, ...cat.bank.short, ...cat.bank.long].map((q) => q.id));
  assert.ok(rem.every((i) => !liveBankIds.has(i.id)), "removed biology exercise items stay out of catalog.bank");
  const lv = liveTopicKeys(cat);
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, lv, t).some((i) => i.st === "rem" && i.ex), `no removed biology exercise ${t} in auto pools`);
    assert.ok(poolFor(cat, lv, t, true).some((i) => i.st === "rem" && i.ex), `picker lists removed biology exercise ${t}`);
  }
  const pids = new Set(cat.oldPapers.map((p) => p.id));
  const tagged = ex.filter((i) => i.bp?.length);
  assert.ok(tagged.length > 80, "biology exercise items matched with board papers");
  for (const i of tagged) for (const p of i.bp!) assert.ok(pids.has(p), `${i.id}: unknown board paper ${p}`);
  const picks = exercisePicks(cat, lv);
  const picked = [...picks.mcq, ...picks.short, ...picks.long.flatMap((p) => [p.a, p.b].filter(Boolean) as string[])];
  assert.ok(picked.length > 150, "biology exercise paper has questions");
  for (const id of picked) {
    const it = cat.byId.get(id)!;
    assert.ok(it.ex && it.st !== "rem", `${id} in the biology exercise picks is a 2027-syllabus exercise item`);
  }
  const allMcq = poolFor(cat, lv, "mcq", true);
  assert.ok(dropDuplicateMcqs(allMcq).filter((i) => i.ex).length >= allMcq.filter((i) => i.ex).length - 3, "biology exercise MCQs survive the duplicate check");
}

// Punjab 10 Biology: the book's end-of-chapter exercise (no board papers on the new book yet)
{
  const cat = getCatalog("punjab-10-biology")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 200, "biology 10 exercise loaded");
  assert.ok(ex.every((i) => /^(MCQ|Short|Long|Inquisitive) \d+\.\d+(\([iv]+\))?$/.test(i.exn ?? "")), "every biology 10 exercise item has its book label");
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some biology 10 exercise items are out of the 2027 syllabus");
  assert.ok(ex.filter((i) => i.exn?.startsWith("Inquisitive")).every((i) => i.st === "rem"), "all biology 10 inquisitive questions are removed for 2027");
}

// Punjab 9 Chemistry: the book's end-of-chapter exercise, same fields as physics and biology
{
  const cat = getCatalog("punjab-9-chemistry")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 300, "chemistry 9 exercise loaded");
  assert.ok(ex.every((i) => /^(MCQ|Short|CRQ|Descriptive|Investigative) \d+\.\d+$/.test(i.exn ?? "")), "every chemistry exercise item has its book label");
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some chemistry exercise items are out of the 2027 syllabus");
  const liveBankIds = new Set([...cat.bank.mcq, ...cat.bank.short, ...cat.bank.long].map((q) => q.id));
  assert.ok(rem.every((i) => !liveBankIds.has(i.id)), "removed chemistry exercise items stay out of catalog.bank");
  const lv = liveTopicKeys(cat);
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, lv, t).some((i) => i.st === "rem" && i.ex), `no removed chemistry exercise ${t} in auto pools`);
    assert.ok(poolFor(cat, lv, t, true).some((i) => i.st === "rem" && i.ex), `picker lists removed chemistry exercise ${t}`);
  }
  const pids = new Set(cat.oldPapers.map((p) => p.id));
  const tagged = ex.filter((i) => i.bp?.length);
  assert.ok(tagged.length > 80, "chemistry exercise items matched with board papers");
  for (const i of tagged) for (const p of i.bp!) assert.ok(pids.has(p), `${i.id}: unknown board paper ${p}`);
  const picks = exercisePicks(cat, lv);
  const picked = [...picks.mcq, ...picks.short, ...picks.long.flatMap((p) => [p.a, p.b].filter(Boolean) as string[])];
  assert.ok(picked.length > 120, "chemistry exercise paper has questions");
  for (const id of picked) {
    const it = cat.byId.get(id)!;
    assert.ok(it.ex && it.st !== "rem", `${id} in the chemistry exercise picks is a 2027-syllabus exercise item`);
  }
  const allMcq = poolFor(cat, lv, "mcq", true);
  assert.ok(dropDuplicateMcqs(allMcq).filter((i) => i.ex).length >= allMcq.filter((i) => i.ex).length - 3, "chemistry exercise MCQs survive the duplicate check");
}

// Punjab 9 Mathematics: the Review Exercise at the end of each chapter, same fields as the science subjects
{
  const cat = getCatalog("punjab-9-mathematics")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 200, "maths 9 exercise loaded");
  assert.ok(ex.every((i) => /^Review \d+ Q\d+(\(([ivx]+|[a-c])\)){0,2}$/.test(i.exn ?? "")), "every maths exercise item has its book label");
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some maths exercise items are out of the 2027 syllabus");
  const liveBankIds = new Set([...cat.bank.mcq, ...cat.bank.short, ...cat.bank.long].map((q) => q.id));
  assert.ok(rem.every((i) => !liveBankIds.has(i.id)), "removed maths exercise items stay out of catalog.bank");
  const lv = liveTopicKeys(cat);
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, lv, t).some((i) => i.st === "rem" && i.ex), `no removed maths exercise ${t} in auto pools`);
    assert.ok(poolFor(cat, lv, t, true).some((i) => i.st === "rem" && i.ex), `picker lists removed maths exercise ${t}`);
  }
  const pids = new Set(cat.oldPapers.map((p) => p.id));
  const tagged = ex.filter((i) => i.bp?.length);
  assert.ok(tagged.length > 80, "maths exercise items matched with board papers");
  for (const i of tagged) for (const p of i.bp!) assert.ok(pids.has(p), `${i.id}: unknown board paper ${p}`);
  const picks = exercisePicks(cat, lv);
  const picked = [...picks.mcq, ...picks.short, ...picks.long.flatMap((p) => [p.a, p.b].filter(Boolean) as string[])];
  assert.ok(picked.length > 150, "maths exercise paper has questions");
  for (const id of picked) {
    const it = cat.byId.get(id)!;
    assert.ok(it.ex && it.st !== "rem", `${id} in the maths exercise picks is a 2027-syllabus exercise item`);
  }
  const allMcq = poolFor(cat, lv, "mcq", true);
  assert.ok(dropDuplicateMcqs(allMcq).filter((i) => i.ex).length >= allMcq.filter((i) => i.ex).length - 3, "maths exercise MCQs survive the duplicate check");
}

// Punjab 9 Computer Science: the exercise at the end of each unit (unit 2 is deleted for 2027 but listed, marked), same fields as the sciences
{
  const cat = getCatalog("punjab-9-computer")!;
  const ex = cat.items.filter((i) => i.ex);
  assert.ok(ex.length > 150, "computer 9 exercise loaded");
  assert.ok(ex.every((i) => /^(MCQ|Short|Long) \d+\.\d+$/.test(i.exn ?? "")), "every computer exercise item has its book label");
  const u2 = ex.filter((i) => i.ch === 2);
  assert.ok(u2.length === 25 && u2.every((i) => i.st === "rem"), "unit 2 exercise (deleted for 2027) is all marked removed");
  assert.ok(wholeChapterRemoved(cat, 2) && !wholeChapterRemoved(cat, 1), "unit 2 reads as a whole removed unit");
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, liveTopicKeys(cat), t, true).some((i) => i.ch === 2), `unit 2 ${t} not in the live-topic picker pool`);
    assert.ok(poolFor(cat, allTopicKeys(cat), t, true).some((i) => i.ch === 2 && i.ex), `unit 2 ${t} listed with every topic (Exercise card)`);
  }
  const rem = ex.filter((i) => i.st === "rem");
  assert.ok(rem.length > 0 && rem.length < ex.length, "some computer exercise items are out of the 2027 syllabus");
  const liveBankIds = new Set([...cat.bank.mcq, ...cat.bank.short, ...cat.bank.long].map((q) => q.id));
  assert.ok(rem.every((i) => !liveBankIds.has(i.id)), "removed computer exercise items stay out of catalog.bank");
  const lv = liveTopicKeys(cat);
  for (const t of ["mcq", "short", "long"] as const) {
    assert.ok(!poolFor(cat, lv, t).some((i) => i.st === "rem" && i.ex), `no removed computer exercise ${t} in auto pools`);
    assert.ok(poolFor(cat, lv, t, true).some((i) => i.st === "rem" && i.ex), `picker lists removed computer exercise ${t}`);
  }
  const pids = new Set(cat.oldPapers.map((p) => p.id));
  const tagged = ex.filter((i) => i.bp?.length);
  assert.ok(tagged.length >= 8, "computer exercise items matched with the 2026 board papers");
  for (const i of tagged) for (const p of i.bp!) assert.ok(pids.has(p), `${i.id}: unknown board paper ${p}`);
  const picks = exercisePicks(cat, lv);
  const picked = [...picks.mcq, ...picks.short, ...picks.long.flatMap((p) => [p.a, p.b].filter(Boolean) as string[])];
  assert.ok(picked.length > 100, "computer exercise paper has questions");
  for (const id of picked) {
    const it = cat.byId.get(id)!;
    assert.ok(it.ex && it.st !== "rem", `${id} in the computer exercise picks is a 2027-syllabus exercise item`);
  }
  const allMcq = poolFor(cat, lv, "mcq", true);
  assert.ok(dropDuplicateMcqs(allMcq).filter((i) => i.ex).length >= allMcq.filter((i) => i.ex).length - 3, "computer exercise MCQs survive the duplicate check");
}

// Urdu school name
assert.equal(toUrdu("Govt. High School Model Town, Lahore"), "گورنمنٹ ہائی اسکول ماڈل ٹاؤن، لاہور");
assert.equal(toUrdu("GGHS No. 2 Gujranwala"), "جی جی ایچ ایس نمبر 2 گوجرانوالہ");
assert.equal(toUrdu(""), "");

// Urdu instructions for long questions
assert.equal(urLongNote("Attempt any 3 questions; question 9 is compulsory."), "کوئی سے 3 سوالات حل کریں؛ سوال نمبر 9 لازمی ہے");
assert.equal(urLongNote("Attempt any 2 questions."), "کوئی سے 2 سوالات حل کریں");
assert.equal(urLongNote("Attempt any 2 of 3"), "3 میں سے کوئی سے 2 سوالات حل کریں");
assert.equal(urLongNote("Attempt any 2 of questions 5–7; attempt any 1 of questions 8–9"), "سوال 5 تا 7 میں سے کوئی سے 2 حل کریں؛ سوال 8 تا 9 میں سے کوئی سے 1 حل کریں");
console.log(`Flow checks passed (${total} questions in all).`);
