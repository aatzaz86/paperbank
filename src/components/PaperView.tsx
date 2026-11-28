"use client";
// Renders a generated paper in the Punjab Board layout, plus an optional answer key.
import type { Paper, PaperSection, QItem, Slot } from "@/lib/types";
import { longOrder, optionOrder, slotOrder } from "@/lib/generator";
import { formatMinutes, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { PAPER_CSS } from "./paperStyles";

interface Props {
  paper: Paper;
  index: Map<string, QItem>;
  school: SchoolDetails;
  set: number;
  subjectLabel: string;
  showKey: boolean;
  onSwap?: (slotKey: string) => void;
  /** Optional on-screen label for a question (never printed), e.g. "Board 2025 · asked 3×". */
  tagFor?: (item: QItem) => string | null;
  /** Print "Paper A/B/C/D" in the heading (only when the teacher uses sets). */
  showSet?: boolean;
}

const LETTERS = "abcd";

function Missing({ slot }: { slot: Slot }) {
  const what = slot.type === "mcq" ? "MCQ" : slot.type === "short" ? "Short question" : `Part (${slot.part}) ${slot.kind ?? ""}`;
  return <span className="missing">Chapter {slot.ch} · {what}: not in the question bank yet</span>;
}

function SwapButton({ slot, onSwap }: { slot: Slot; onSwap?: (k: string) => void }) {
  if (!onSwap || !slot.pick) return null;
  return (
    <button type="button" className="swap no-print" onClick={() => onSwap(slot.key)} aria-label="Swap this question for another from the same chapter">
      Swap
    </button>
  );
}

export function PaperView({ paper, index, school, set, subjectLabel, showKey, onSwap, tagFor, showSet = true }: Props) {
  const get = (id: string | null) => (id ? index.get(id) : undefined);
  const tag = (item?: QItem) => {
    const t = item && tagFor ? tagFor(item) : null;
    return t ? <span className="qtag no-print">{t}</span> : null;
  };
  const objective = paper.sections.filter((s) => s.part === "objective");
  const shorts = paper.sections.filter((s) => s.part === "subjective" && s.type === "short");
  const longs = longOrder(paper.sections.filter((s) => s.type === "long"), set, paper.seed);
  const objMarks = objective.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const subjMarks = paper.totalMarks - objMarks;
  const longAttemptNote = [...new Set(longs.map((s) => s.instruction).filter(Boolean))]
    .map((t, i) => (i ? t.charAt(0).toLowerCase() + t.slice(1) : t))
    .join("; ");
  const longStartNo = objective.length + shorts.length + 1;
  const sname = SET_NAMES[set];

  const header = (partLabel?: string) => (
    <>
      <p className="p-school">{school.school.trim() || "Your School Name"}</p>
      {school.urduOn && school.schoolUrdu.trim() && <p className="p-ur" lang="ur" dir="rtl">{school.schoolUrdu}</p>}
      <p className="p-test">
        {[school.testName.trim(), subjectLabel, `Class ${paper.cls}th`, showSet ? `Paper ${sname}` : "", partLabel ?? ""].filter(Boolean).join(" · ")}
      </p>
      <div className="p-meta">
        <div><b>Class:</b> {paper.cls}th</div>
        <div><b>Subject:</b> {subjectLabel}</div>
        <div><b>Total marks:</b> {paper.totalMarks}</div>
        <div><b>Date:</b> {school.date || "__________"}</div>
      </div>
      <div className="p-fill">
        <div>Name: ______________________________</div>
        <div>Roll No: __________</div>
        <div>Section: ______</div>
      </div>
    </>
  );

  const mcqSection = (s: PaperSection) => (
    <section key={s.id}>
      <div className="p-q"><span>{s.id.replace("Q", "")}. {s.title}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol>
        {slotOrder(s, set, paper.seed).map((sl) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <div className="row">
                <div className="txt">
                  {q ? (
                    <>
                      {q.q} {tag(q)}
                      <div className="opts">
                        {optionOrder(q.id, set, paper.seed).map((o, k) => (
                          <span key={k}>({LETTERS[k]}) {q.o?.[o]}</span>
                        ))}
                      </div>
                    </>
                  ) : <Missing slot={sl} />}
                </div>
                <SwapButton slot={sl} onSwap={onSwap} />
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );

  const shortSection = (s: PaperSection) => (
    <section key={s.id}>
      <div className="p-q"><span>{s.id.replace("Q", "")}. {s.title}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol className="roman">
        {slotOrder(s, set, paper.seed).map((sl) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <div className="row">
                <div className="txt">{q ? <>{q.q} {tag(q)}</> : <Missing slot={sl} />}</div>
                <SwapButton slot={sl} onSwap={onSwap} />
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );

  const longSection = (s: PaperSection, i: number) => (
    <div className="long" key={s.id}>
      <div className="lhead">{longStartNo + i}.</div>
      {s.slots.map((sl) => {
        const q = get(sl.pick);
        return (
          <div className="lpart" key={sl.key}>
            <span>{s.slots.length > 1 ? `(${sl.part})` : ""}</span>
            <span>{q ? <>{q.q} {tag(q)}</> : <Missing slot={sl} />}</span>
            <span className="mk">({sl.marks})</span>
            <SwapButton slot={sl} onSwap={onSwap} />
          </div>
        );
      })}
    </div>
  );

  // ---- answer key (follows the printed order for this set)
  const key = (
    <div className="ans break">
      <p className="p-school">Answer key · Paper {sname}</p>
      <p className="p-test">{[school.testName.trim(), subjectLabel, `Class ${paper.cls}th`].filter(Boolean).join(" · ")}</p>
      {objective.map((s) => (
        <div key={s.id}>
          <div className="p-q"><span>{s.id.replace("Q", "")}. MCQs</span></div>
          <div className="ans-mcq">
            {slotOrder(s, set, paper.seed).map((sl, n) => {
              const q = get(sl.pick);
              return <span key={sl.key}>{n + 1}. {q && q.a !== undefined ? LETTERS[optionOrder(q.id, set, paper.seed).indexOf(q.a)] : "–"}</span>;
            })}
          </div>
        </div>
      ))}
      {shorts.map((s) => (
        <div key={s.id}>
          <div className="p-q"><span>{s.id.replace("Q", "")}. Short questions</span></div>
          <ol className="roman">
            {slotOrder(s, set, paper.seed).map((sl) => {
              const q = get(sl.pick);
              return <li key={sl.key}>{q?.ans ?? "Answer not in our bank yet (board question)."}</li>;
            })}
          </ol>
        </div>
      ))}
      {longs.length > 0 && <div className="p-q"><span>Long questions</span></div>}
      {longs.map((s, i) => (
        <div className="long" key={s.id}>
          <div className="lhead">{longStartNo + i}.</div>
          {s.slots.map((sl) => {
            const q = get(sl.pick);
            return (
              <div className="lpart" key={sl.key}>
                <span>({sl.part})</span><span>{q?.ans ?? "Answer not in our bank yet (board question)."}</span>
              </div>
            );
          })}
        </div>
      ))}
    </div>
  );

  return (
    <article className="paper" id="paper">
      <style dangerouslySetInnerHTML={{ __html: PAPER_CSS }} />
      {header()}
      {objective.length > 0 && (
        <>
          <div className="p-part">Part I: Objective<span>Time: {formatMinutes(paper.time.objective_min)} · Marks: {objMarks}</span></div>
          <p className="p-note">Encircle the correct option. Cutting or overwriting will not be accepted.</p>
          {objective.map(mcqSection)}
        </>
      )}
      {(shorts.length > 0 || longs.length > 0) && (
        <div className={objective.length ? "break" : undefined}>
          {objective.length > 0 && header("Subjective")}
          <div className="p-part">Part II: Subjective<span>Time: {formatMinutes(paper.time.subjective_min)} · Marks: {subjMarks}</span></div>
          {shorts.length > 0 && <div className="p-q"><span>Section I</span></div>}
          {shorts.map(shortSection)}
          {longs.length > 0 && (
            <>
              <div className="p-q"><span>Section II</span><span className="mk">{longAttemptNote}</span></div>
              {longs.map(longSection)}
            </>
          )}
        </div>
      )}
      {showKey && key}
    </article>
  );
}
