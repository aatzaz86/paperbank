"use client";
// Ready-made tests: pick chapter-wise, half book or full book, then the app makes the test.
import type { ChapterInfo } from "@/lib/types";
import { bookHalves, TEST_SIZES, type TestScope, type TestSize } from "@/lib/custom";

interface Props {
  chapters: ChapterInfo[];
  scope: TestScope;
  onScope: (s: TestScope) => void;
  selected: number[];
  onSelected: (chs: number[]) => void;
  size: TestSize;
  onSize: (s: TestSize) => void;
  defaults: TestSize; // sizes for the current test type, used when a skipped type is switched back on
  shortRule: { group: number; attempt: number };
  shortGroups?: { given: number; attempt: number }[]; // board-sized short sections (full-book test of Pakistan Studies)
  longMarks: number;
  longAttempt: number;
  onMake: () => void;
}

const PARTS: { key: keyof TestSize; label: string }[] = [
  { key: "mcq", label: "MCQs" },
  { key: "short", label: "Short questions" },
  { key: "long", label: "Long questions" },
];


export function TestSetup({ chapters, scope, onScope, selected, onSelected, size, onSize, defaults, shortRule, shortGroups, longMarks, longAttempt, onMake }: Props) {
  const shortMarks = (n: number) =>
    shortGroups && n === shortGroups.reduce((k, g) => k + g.given, 0)
      ? shortGroups.reduce((k, g) => k + g.attempt * 2, 0)
      : Math.ceil(n / shortRule.group) * shortRule.attempt * 2;
  const marks = (s: TestScope, z: TestSize = s === scope ? size : TEST_SIZES[s]) =>
    z.mcq + shortMarks(z.short) + Math.min(z.long, s === "chapter" ? 1 : longAttempt) * longMarks;
  const live = chapters.filter((c) => !c.excluded);
  const nos = live.map((c) => c.no);
  const [first, second] = bookHalves(nos);
  const range = (l: number[]) => (l.length ? `Ch ${l[0]}–${l[l.length - 1]}` : "");
  const toggle = (no: number) => onSelected(selected.includes(no) ? selected.filter((x) => x !== no) : [...selected, no].sort((a, b) => a - b));
  const halfPicked = selected.join() === first.join() ? 0 : selected.join() === second.join() ? 1 : -1;
  const anyPart = size.mcq + size.short + size.long > 0;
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
          <h3>Which chapters?</h3>
          <ul className="chapters">
            {live.map((c) => (
              <li key={c.no} className={`chap${selected.includes(c.no) ? " has" : ""}`}>
                <div className="chaprow">
                  <label className="check big">
                    <input type="checkbox" checked={selected.includes(c.no)} onChange={() => toggle(c.no)} />
                    <span><b>Chapter {c.no}.</b> {c.name}</span>
                  </label>
                </div>
              </li>
            ))}
          </ul>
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

      {scope === "full" && <p className="hint testpick">All chapters in the 2027 syllabus: {live.map((c) => c.no).join(", ")}.</p>}

      <section className="testpick">
        <h3>What should the test have?</h3>
        <div className="chips" role="group" aria-label="Question types">
          {PARTS.map((p) => (
            <button key={p.key} type="button" aria-pressed={size[p.key] > 0} onClick={() => togglePart(p.key)}>
              {size[p.key] > 0 ? "✓ " : ""}{p.label}
            </button>
          ))}
        </div>
        <p className="hint">{anyPart ? `Tap to skip a type. About ${marks(scope, size)} marks.` : "Choose at least one type of question."}</p>
      </section>

      <div className="stickybar">
        <span>{!anyPart ? "Choose at least one type of question" : scope === "full" ? "Full book" : selected.length ? `${selected.length} chapter${selected.length === 1 ? "" : "s"}: ${selected.join(", ")}` : "Pick at least one chapter"}</span>
        <button type="button" className="btn main" disabled={!ready} onClick={onMake}>Make test →</button>
      </div>
    </main>
  );
}
