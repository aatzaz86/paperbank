"use client";
// Ready-made tests: pick chapter-wise, half book or full book, then the app makes the test.
import type { ChapterInfo } from "@/lib/types";
import { bookHalves, TEST_SIZES, type TestScope, type TestSize, type TypeChapters } from "@/lib/custom";

interface Props {
  chapters: ChapterInfo[];
  scope: TestScope;
  onScope: (s: TestScope) => void;
  selected: number[];
  onSelected: (chs: number[]) => void;
  size: TestSize;
  onSize: (s: TestSize) => void;
  typeChs: TypeChapters; // chapters for each type of question; empty = all the test's chapters
  onTypeChs: (t: TypeChapters) => void;
  defaults: TestSize; // sizes for the current test type, used when a skipped type is switched back on
  shortRule: { group: number; attempt: number };
  shortGroups?: { given: number; attempt: number; marks?: number }[];
  strict?: boolean; // Federal: questions only from the chosen units // board-sized short sections (full-book test of Pakistan Studies)
  longMarks: number;
  longAttempt: number;
  /** Long blocks of different marks (Balochistan Class 10): marks come from each block. */
  longGroups?: { given: number; attempt: number; marks: number }[];
  onMake: () => void;
  /** Language paper (English): every test is a full paper of this many marks from the chosen units; no question-type choices. */
  lang?: number;
}

const PARTS: { key: keyof TestSize; label: string }[] = [
  { key: "mcq", label: "MCQs" },
  { key: "short", label: "Short questions" },
  { key: "long", label: "Long questions" },
];


export function TestSetup({ chapters, scope, onScope, selected, onSelected, size, onSize, typeChs, onTypeChs, defaults, shortRule, shortGroups, longMarks, longAttempt, longGroups, onMake, lang, strict }: Props) {
  const shortMarks = (n: number) =>
    shortGroups && n === shortGroups.reduce((k, g) => k + g.given, 0)
      ? shortGroups.reduce((k, g) => k + g.attempt * (g.marks ?? 2), 0)
      : Math.ceil(n / shortRule.group) * shortRule.attempt * 2;
  const longPart = (s: TestScope, z: TestSize) =>
    longGroups?.length && s !== "chapter" && z.long === longGroups.reduce((k, g) => k + g.given, 0)
      ? longGroups.reduce((k, g) => k + g.attempt * g.marks, 0)
      : Math.min(z.long, s === scope || s !== "chapter" ? longAttempt : 1) * longMarks;
  const marks = (s: TestScope, z: TestSize = s === scope ? size : TEST_SIZES[s]) => z.mcq + shortMarks(z.short) + longPart(s, z);
  const live = chapters.filter((c) => !c.excluded);
  const nos = live.map((c) => c.no);
  const [first, second] = bookHalves(nos);
  const range = (l: number[]) => (l.length ? `Ch ${l[0]}–${l[l.length - 1]}` : "");
  const toggle = (no: number) => onSelected(selected.includes(no) ? selected.filter((x) => x !== no) : [...selected, no].sort((a, b) => a - b));
  const halfPicked = selected.join() === first.join() ? 0 : selected.join() === second.join() ? 1 : -1;
  const anyPart = lang ? true : size.mcq + size.short + size.long > 0;
  const inTest = scope === "full" ? nos : selected;
  const ready = (scope === "full" || selected.length > 0) && anyPart;
  const togglePart = (k: keyof TestSize) => onSize({ ...size, [k]: size[k] > 0 ? 0 : defaults[k] });

  const cards: { id: TestScope; title: string; text: string }[] = [
    { id: "chapter", title: "Chapter-wise test", text: "One or more chapters · a short class test" },
    { id: "half", title: "Half book test", text: `${range(first)} or ${range(second)}` },
    { id: "full", title: "Full book test", text: `All ${live.length} chapters · like the board paper` },
  ];

  return (
    <main className="step">
      <div className="stephead">
        <h2>Make a test</h2>
        <p>Choose what the test covers. Questions are spread evenly over the chapters, with textbook and past board questions mixed. You can change the number of questions and swap any question on the next screen.</p>
      </div>

      <div className="cards three" role="radiogroup" aria-label="Test type">
        {cards.map((c) => (
          <button key={c.id} type="button" role="radio" aria-checked={scope === c.id} className={`card pick${scope === c.id ? " on" : ""}`}
            onClick={() => { onScope(c.id); onSelected(c.id === "half" ? first : c.id === "full" ? nos : []); }}>
            <span className="cname">{c.title}</span>
            <span className="cmeta">{c.text}</span>
          </button>
        ))}
      </div>

      {scope === "chapter" && (
        <section className="testpick">
          <h3>Which {lang ? "units" : "chapters"}?</h3>
          <ul className="chapters">
            {live.filter((c) => c.no !== 0).map((c) => (
              <li key={c.no} className={`chap${selected.includes(c.no) ? " has" : ""}`}>
                <div className="chaprow">
                  <label className="check big">
                    <input type="checkbox" checked={selected.includes(c.no)} onChange={() => toggle(c.no)} />
                    <span><b>{lang ? "Unit" : "Chapter"} {c.no}.</b> {c.name}</span>
                  </label>
                </div>
              </li>
            ))}
          </ul>
          {live.some((c) => c.no === 0) && (
            <div className="gramsec">
              <h4>Grammar &amp; Composition</h4>
              <p className="gramhint">Add grammar and composition (letters, essays, stories, dialogues, pairs of words, translation) to the test \u2014 separate from the lessons.</p>
              <ul className="chapters">
                {live.filter((c) => c.no === 0).map((c) => (
                  <li key={c.no} className={`chap${selected.includes(c.no) ? " has" : ""}`}>
                    <div className="chaprow">
                      <label className="check big">
                        <input type="checkbox" checked={selected.includes(c.no)} onChange={() => toggle(c.no)} />
                        <span><bdi>{c.name}</bdi></span>
                      </label>
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </section>
      )}

      {scope === "half" && (
        <section className="testpick">
          <h3>Which half?</h3>
          <div className="seg" role="group" aria-label="Which half">
            <button type="button" aria-pressed={halfPicked === 0} onClick={() => onSelected(first)}>First half · {range(first)}</button>
            <button type="button" aria-pressed={halfPicked === 1} onClick={() => onSelected(second)}>Second half · {range(second)}</button>
          </div>
          <p className="hint">{live.filter((c) => selected.includes(c.no)).map((c) => `${c.no}. ${c.name}`).join(" · ")}</p>
        </section>
      )}

      {scope === "full" && <p className="hint testpick">All chapters in the syllabus: {live.map((c) => c.no).join(", ")}.{chapters.some((c) => c.excluded) && ` Skipped by ALP 2026-27: chapter ${chapters.filter((c) => c.excluded).map((c) => c.no).join(", ")}.`}</p>}

      {lang ? <p className="hint testpick">{strict ? `Every test follows the full ${lang}-mark board pattern, with questions only from the chosen units. A test on one or two units is shorter when they do not have enough questions.` : `Every test is a full ${lang}-mark paper in the 2027 pattern. Questions on the textbook come from the chosen units; grammar and composition tasks (letters, stories and the like) come from the grammar book.`}</p> : <section className="testpick">
        <h3>What should the test have?</h3>
        <div className="chips" role="group" aria-label="Question types">
          {PARTS.map((p) => (
            <button key={p.key} type="button" aria-pressed={size[p.key] > 0} onClick={() => togglePart(p.key)}>
              {size[p.key] > 0 ? "✓ " : ""}{p.label}
            </button>
          ))}
        </div>
        <p className="hint">{anyPart ? `Tap to skip a type. About ${marks(scope, size)} marks.` : "Choose at least one type of question."}</p>
      </section>}

      {!lang && inTest.length > 1 && anyPart && (
        <section className="testpick">
          <h3>Which chapters for each type? <small>(optional)</small></h3>
          {PARTS.filter((p) => size[p.key] > 0).map((p) => {
            const own = (typeChs[p.key] ?? []).filter((c) => inTest.includes(c));
            const setOwn = (l: number[]) => onTypeChs({ ...typeChs, [p.key]: l });
            return (
              <div className="typech" key={p.key}>
                <span className="tl">{p.label} from</span>
                <div className="chips" role="group" aria-label={`${p.label} from chapters`}>
                  <button type="button" aria-pressed={own.length === 0} onClick={() => setOwn([])}>All {scope === "full" ? "chapters" : "chosen"}</button>
                  {inTest.map((c) => (
                    <button key={c} type="button" aria-pressed={own.includes(c)}
                      onClick={() => setOwn(own.includes(c) ? own.filter((x) => x !== c) : [...own, c].sort((a, b) => a - b))}>Ch {c}</button>
                  ))}
                </div>
              </div>
            );
          })}
          <p className="hint">For example: MCQs from chapters 1–3, short questions from chapter 5, long questions from chapter 8. “All” spreads them over every chapter of the test. If the chosen chapters have too few questions, the test gets fewer (Pakistan Studies short and long questions come only from each chapter’s exercise).</p>
        </section>
      )}

      <div className="stickybar">
        <span>{!anyPart ? "Choose at least one type of question" : scope === "full" ? "Full book" : selected.length ? `${selected.length} chapter${selected.length === 1 ? "" : "s"}: ${selected.join(", ")}` : "Pick at least one chapter"}</span>
        <button type="button" className="btn main" disabled={!ready} onClick={onMake}>Make test →</button>
      </div>
    </main>
  );
}
