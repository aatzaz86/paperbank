"use client";
// Ready-made tests: pick chapter-wise, half book or full book, then the app makes the test.
import type { ChapterInfo } from "@/lib/types";
import { bookHalves, TEST_SIZES, type TestScope } from "@/lib/custom";

interface Props {
  chapters: ChapterInfo[];
  scope: TestScope;
  onScope: (s: TestScope) => void;
  selected: number[];
  onSelected: (chs: number[]) => void;
  onMake: () => void;
}

const marks = (s: TestScope) => {
  const z = TEST_SIZES[s];
  return z.mcq + Math.ceil(z.short / 8) * 10 + (s === "chapter" ? 1 : 2) * 9;
};

export function TestSetup({ chapters, scope, onScope, selected, onSelected, onMake }: Props) {
  const live = chapters.filter((c) => !c.excluded);
  const nos = live.map((c) => c.no);
  const [first, second] = bookHalves(nos);
  const range = (l: number[]) => (l.length ? `Ch ${l[0]}–${l[l.length - 1]}` : "");
  const toggle = (no: number) => onSelected(selected.includes(no) ? selected.filter((x) => x !== no) : [...selected, no].sort((a, b) => a - b));
  const halfPicked = selected.join() === first.join() ? 0 : selected.join() === second.join() ? 1 : -1;
  const ready = scope === "full" || selected.length > 0;

  const cards: { id: TestScope; title: string; text: string }[] = [
    { id: "chapter", title: "Chapter-wise test", text: `One or more chapters · about ${marks("chapter")} marks` },
    { id: "half", title: "Half book test", text: `${range(first)} or ${range(second)} · about ${marks("half")} marks` },
    { id: "full", title: "Full book test", text: `All ${live.length} chapters · ${marks("full")} marks, like the board paper` },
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

      <div className="stickybar">
        <span>{scope === "full" ? "Full book" : selected.length ? `${selected.length} chapter${selected.length === 1 ? "" : "s"}: ${selected.join(", ")}` : "Pick at least one chapter"}</span>
        <button type="button" className="btn main" disabled={!ready} onClick={onMake}>Make test →</button>
      </div>
    </main>
  );
}
