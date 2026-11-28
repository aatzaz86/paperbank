"use client";
// Renders a generated paper in the Punjab Board layout, plus an optional answer key.
import type { Paper, PaperSection, QItem, Slot } from "@/lib/types";
import { longOrder, optionOrder, slotOrder } from "@/lib/generator";
import { formatMinutes, roman, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { PAPER_CSS } from "./paperStyles";
import type { PaperLang } from "@/lib/pageSetup";
import { splitLtr, UR, UR_LETTERS, urClass, urLongNote, urMinutes, urShortTitle, urSubject } from "@/lib/paperLang";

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
  /** Language of the printed paper. */
  lang?: PaperLang;
  /** Urdu for an English question or option text (undefined when not translated yet). */
  ur?: (en: string | undefined) => string | undefined;
  /** Teacher view: mark questions whose Urdu is not ready (never printed). */
  teacher?: boolean;
}

/** Urdu text, with ⟨formulas⟩ kept left-to-right. */
export function Ur({ s, block }: { s: string; block?: boolean }) {
  const parts = splitLtr(s).map((p, i) => (p.ltr ? <bdi key={i} dir="ltr" className="m">{p.t}</bdi> : <span key={i}>{p.t}</span>));
  return block ? <div className="ur" lang="ur" dir="rtl">{parts}</div> : <span className="ur" lang="ur" dir="rtl">{parts}</span>;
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

export function PaperView({ paper, index, school, set, subjectLabel, showKey, onSwap, tagFor, showSet = true, lang = "en", ur = () => undefined, teacher = false }: Props) {
  const get = (id: string | null) => (id ? index.get(id) : undefined);
  const isUr = lang === "ur", isBoth = lang === "both";
  /** A heading or label in the paper's language; "both" puts English and Urdu side by side. */
  const dual = (en: string, u: string, pre = "") =>
    isUr ? <>{pre}<Ur s={u} /></> : isBoth ? <span className="dual"><span>{pre}{en}</span><Ur s={u} /></span> : pre + en;
  const notReady = teacher && lang !== "en" ? <span className="qtag no-print">Urdu not ready</span> : null;
  /** Question or option text in the paper's language. */
  const text = (en: string | undefined, opt = false) => {
    if (!en) return null;
    if (lang === "en") return en;
    const u = ur(en);
    if (isUr) return u ? <Ur s={u} /> : <><bdi dir="ltr">{en}</bdi>{!opt && notReady}</>;
    // both: English first, Urdu under it (skipped when the text has no words, e.g. a formula)
    return <>{en}{u && !/^⟨[^⟩]*⟩$/.test(u) ? <Ur s={u} block /> : !u && !opt ? notReady : null}</>;
  };
  const letter = (k: number) => (isUr ? UR_LETTERS[k] : LETTERS[k]);
  const partLabel = (p?: string) => (isUr ? (p === "b" ? "ب" : "الف") : p);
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

  const urSet = UR.set[set];
  const lbl = (en: string, u: string) => (isUr ? <Ur s={u} /> : isBoth ? <>{en} / <Ur s={u} /></> : en);
  const header = (part?: "Subjective") => (
    <>
      <p className="p-school">{school.school.trim() || "Your School Name"}</p>
      {school.urduOn && school.schoolUrdu.trim() && <p className="p-ur" lang="ur" dir="rtl">{school.schoolUrdu}</p>}
      <p className="p-test">
        {isUr
          ? [school.testName.trim(), urSubject(subjectLabel), urClass(paper.cls), showSet ? `${UR.paper} ${urSet}` : "", part ? UR.subjective : ""].filter(Boolean).join(" · ")
          : [school.testName.trim(), subjectLabel, `Class ${paper.cls}th`, showSet ? `Paper ${sname}` : "", part ?? ""].filter(Boolean).join(" · ")}
      </p>
      <div className="p-meta">
        <div><b>{lbl("Class", UR.class)}:</b> {isUr ? urClass(paper.cls).replace(`${UR.class} `, "") : `${paper.cls}th`}</div>
        <div><b>{lbl("Subject", UR.subject)}:</b> {isUr ? urSubject(subjectLabel) : subjectLabel}</div>
        <div><b>{lbl("Total marks", UR.total)}:</b> {paper.totalMarks}</div>
        <div><b>{lbl("Date", UR.date)}:</b> {school.date || "__________"}</div>
      </div>
      <div className="p-fill">
        <div>{lbl("Name", UR.name)}: ______________________________</div>
        <div>{lbl("Roll No", UR.roll)}: __________</div>
        <div>{lbl("Section", UR.section)}: ______</div>
      </div>
    </>
  );

  const mcqSection = (s: PaperSection) => (
    <section key={s.id}>
      <div className="p-q"><span>{dual(s.title, UR.mcqTitle, `${s.id.replace("Q", "")}. `)}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol>
        {slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <span className="qn"><bdi dir="ltr">{n + 1}.</bdi></span>
              <div className="row">
                <div className="txt">
                  {q ? (
                    <>
                      {text(q.q)} {tag(q)}
                      <div className="opts">
                        {optionOrder(q.id, set, paper.seed).map((o, k) => (
                          <span key={k}>({letter(k)}) {text(q.o?.[o], true)}</span>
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
      <div className="p-q"><span>{dual(s.title, urShortTitle(s.attempt), `${s.id.replace("Q", "")}. `)}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol className="roman">
        {slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span>
              <div className="row">
                <div className="txt">{q ? <>{text(q.q)} {tag(q)}</> : <Missing slot={sl} />}</div>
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
      <div className="lhead"><bdi dir="ltr">{longStartNo + i}.</bdi></div>
      {s.slots.map((sl) => {
        const q = get(sl.pick);
        return (
          <div className="lpart" key={sl.key}>
            <span>{s.slots.length > 1 ? `(${partLabel(sl.part)})` : ""}</span>
            <span>{q ? <>{text(q.q)} {tag(q)}</> : <Missing slot={sl} />}</span>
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
              return <span key={sl.key}>{n + 1}. {q && q.a !== undefined ? letter(optionOrder(q.id, set, paper.seed).indexOf(q.a)) : "–"}</span>;
            })}
          </div>
        </div>
      ))}
      {shorts.map((s) => (
        <div key={s.id}>
          <div className="p-q"><span>{s.id.replace("Q", "")}. Short questions</span></div>
          <ol className="roman">
            {slotOrder(s, set, paper.seed).map((sl, n) => {
              const q = get(sl.pick);
              return <li key={sl.key}><span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span><bdi dir="ltr">{q?.ans ?? "Answer not in our bank yet (board question)."}</bdi></li>;
            })}
          </ol>
        </div>
      ))}
      {longs.length > 0 && <div className="p-q"><span>Long questions</span></div>}
      {longs.map((s, i) => (
        <div className="long" key={s.id}>
          <div className="lhead"><bdi dir="ltr">{longStartNo + i}.</bdi></div>
          {s.slots.map((sl) => {
            const q = get(sl.pick);
            return (
              <div className="lpart" key={sl.key}>
                <span>({partLabel(sl.part)})</span><span><bdi dir="ltr">{q?.ans ?? "Answer not in our bank yet (board question)."}</bdi></span>
              </div>
            );
          })}
        </div>
      ))}
    </div>
  );

  return (
    <article className={`paper lang-${lang}`} id="paper" dir={isUr ? "rtl" : "ltr"} lang={isUr ? "ur" : "en"}>
      <style dangerouslySetInnerHTML={{ __html: PAPER_CSS }} />
      {header()}
      {objective.length > 0 && (
        <>
          <div className="p-part">
            {dual("Part I: Objective", UR.objective)}
            <span>{isUr ? `${UR.time}: ${urMinutes(paper.time.objective_min)} · ${UR.marks}: ${objMarks}` : `Time: ${formatMinutes(paper.time.objective_min)} · Marks: ${objMarks}`}</span>
          </div>
          <p className="p-note">{dual("Encircle the correct option. Cutting or overwriting will not be accepted.", UR.note)}</p>
          {objective.map(mcqSection)}
        </>
      )}
      {(shorts.length > 0 || longs.length > 0) && (
        <div className={objective.length ? "break" : undefined}>
          {objective.length > 0 && header("Subjective")}
          <div className="p-part">
            {dual("Part II: Subjective", UR.subjective)}
            <span>{isUr ? `${UR.time}: ${urMinutes(paper.time.subjective_min)} · ${UR.marks}: ${subjMarks}` : `Time: ${formatMinutes(paper.time.subjective_min)} · Marks: ${subjMarks}`}</span>
          </div>
          {shorts.length > 0 && <div className="p-q"><span>{dual("Section I", UR.sectionI)}</span></div>}
          {shorts.map(shortSection)}
          {longs.length > 0 && (
            <>
              <div className="p-q"><span>{dual("Section II", UR.sectionII)}</span><span className="mk">{isUr ? <Ur s={urLongNote(longAttemptNote)} /> : longAttemptNote}</span></div>
              {isBoth && <div className="p-q sub"><span /><Ur s={urLongNote(longAttemptNote)} /></div>}
              {longs.map(longSection)}
            </>
          )}
        </div>
      )}
      {showKey && key}
    </article>
  );
}
