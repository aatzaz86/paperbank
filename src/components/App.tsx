"use client";
// App flow: Class → Book → (Make your own paper: Topics → Questions → Paper) | Board paper 2027 | Old papers.
import { useMemo, useState } from "react";
import { getPattern, listSubjects, type SubjectEntry } from "@/lib/bank";
import { getCatalog, paperLabel } from "@/lib/catalog";
import { buildCustomPaper, DEFAULT_CUSTOM, oldPaperToPaper, swapCustom, type CustomOptions, type Picks } from "@/lib/custom";
import { generateBoardPaper, newSeed, swapSlot } from "@/lib/generator";
import type { Paper, QItem } from "@/lib/types";
import { TopicPicker } from "./TopicPicker";
import { QuestionPicker } from "./QuestionPicker";
import { PaperScreen } from "./PaperScreen";
import { OldPapers } from "./OldPapers";

type View = "home" | "topics" | "questions" | "custom" | "board" | "oldpapers" | "oldpaper";

const EMPTY: Picks = { mcq: [], short: [], long: [] };

function boardTag(i: QItem): string | null {
  if (i.source !== "board") return null;
  if (i.st === "old") return "Not in new book";
  if (i.st === "rem") return "Removed in 2027 syllabus";
  return (i.asked ?? 0) >= 2 ? `Asked ${i.asked}×` : null;
}

function pickTag(i: QItem): string | null {
  if (i.source !== "board") return null;
  return (i.asked ?? 0) >= 2 ? `Board · asked ${i.asked}×` : `Board ${paperLabel(i.papers![0])}`;
}

export function App() {
  const subjects = listSubjects();
  const [cls, setCls] = useState<number | null>(null);
  const [book, setBook] = useState<SubjectEntry | null>(null);
  const [view, setView] = useState<View>("home");
  const [topics, setTopics] = useState<Set<string>>(new Set());
  const [picks, setPicks] = useState<Picks>(EMPTY);
  const [opts, setOpts] = useState<CustomOptions>(DEFAULT_CUSTOM);
  const [seed, setSeed] = useState(20261128);
  const [override, setOverride] = useState<{ base: Paper; paper: Paper } | null>(null);
  const [oldId, setOldId] = useState<string | null>(null);

  const catalog = useMemo(() => (book ? getCatalog(book.key) : null), [book]);
  const pattern = book ? getPattern(book.subject, book.cls) : null;

  const sortByChapter = (ids: string[]) =>
    [...ids].sort((a, b) => {
      const x = catalog!.byId.get(a)!, y = catalog!.byId.get(b)!;
      return (x.ch ?? 0) - (y.ch ?? 0) || (x.sec ?? "").localeCompare(y.sec ?? "", undefined, { numeric: true });
    });

  const basePaper = useMemo<Paper | null>(() => {
    if (!catalog || !book || !pattern) return null;
    if (view === "board") return generateBoardPaper(pattern, catalog.bank, seed);
    if (view === "custom")
      return buildCustomPaper(catalog, { mcq: sortByChapter(picks.mcq), short: sortByChapter(picks.short), long: sortByChapter(picks.long) }, opts, seed, book.cls, book.subject);
    if (view === "oldpaper" && oldId) {
      const op = catalog.oldPapers.find((p) => p.id === oldId);
      return op ? oldPaperToPaper(op, book.cls, book.subject) : null;
    }
    return null;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [catalog, book, pattern, view, seed, picks, opts, oldId]);
  const paper = override && override.base === basePaper ? override.paper : basePaper;

  const go = (v: View) => {
    setOverride(null);
    setView(v);
    window.scrollTo?.(0, 0);
  };
  const reset = () => { setBook(null); setView("home"); setTopics(new Set()); setPicks(EMPTY); setOverride(null); };

  // ---------- header with breadcrumbs
  const crumbs: { label: string; on?: () => void }[] = [{ label: "Classes", on: cls ? () => { setCls(null); reset(); } : undefined }];
  if (cls) crumbs.push({ label: `Class ${cls}`, on: book ? reset : undefined });
  if (book) crumbs.push({ label: book.label, on: view !== "home" ? () => go("home") : undefined });
  if (book && (view === "topics" || view === "questions" || view === "custom")) crumbs.push({ label: "Topics", on: view !== "topics" ? () => go("topics") : undefined });
  if (book && (view === "questions" || view === "custom")) crumbs.push({ label: "Questions", on: view !== "questions" ? () => go("questions") : undefined });
  if (view === "custom") crumbs.push({ label: "Paper" });
  if (view === "board") crumbs.push({ label: "Board paper 2027" });
  if (view === "oldpapers" || view === "oldpaper") crumbs.push({ label: "Old papers", on: view === "oldpaper" ? () => go("oldpapers") : undefined });
  if (view === "oldpaper" && oldId) crumbs.push({ label: paperLabel(oldId) });

  const header = (
    <header className={`top no-print${cls ? " small" : ""}`}>
      <h1>PaperKit</h1>
      {!cls && <p>Board-pattern test papers for Pakistani schools, in under a minute.</p>}
      {cls && (
        <nav aria-label="Steps" className="crumbs">
          {crumbs.map((c, i) => (
            <span key={i}>
              {i > 0 && <span className="sep">›</span>}
              {c.on ? <button type="button" onClick={c.on}>{c.label}</button> : <b>{c.label}</b>}
            </span>
          ))}
        </nav>
      )}
    </header>
  );

  // ---------- step 1: class
  if (!cls)
    return (
      <>
        {header}
        <main className="home">
          <h2 className="steptitle">Choose your class</h2>
          <div className="cards big">
            {[...new Set(subjects.map((s) => s.cls))].map((c) => (
              <button key={c} type="button" className="card" onClick={() => setCls(c)}>
                <span className="cname">Class {c}</span>
                <span className="cmeta">{subjects.filter((s) => s.cls === c).length} books · Punjab Board</span>
              </button>
            ))}
          </div>
          <p className="foot">Punjab Board (PECTAA) 2027 paper patterns · 2026-27 Smart Syllabus. Not affiliated with any board.</p>
        </main>
      </>
    );

  // ---------- step 2: book
  if (!book || !catalog || !pattern)
    return (
      <>
        {header}
        <main className="home">
          <h2 className="steptitle">Choose a book</h2>
          <div className="cards">
            {subjects.filter((s) => s.cls === cls).map((s) => (
              <button key={s.key} type="button" className={`card${s.available ? "" : " soon"}`} disabled={!s.available} onClick={() => { setBook(s); setView("home"); }}>
                <span className="cname">{s.label}</span>
                <span className="cmeta">{s.available ? `${s.questionCount} questions + old papers` : "Coming soon"}</span>
              </button>
            ))}
          </div>
        </main>
      </>
    );

  // ---------- book home
  if (view === "home") {
    const oldCount = catalog.oldPapers.length;
    return (
      <>
        {header}
        <main className="home">
          <h2 className="steptitle">{book.label} · Class {book.cls}</h2>
          <div className="cards big three">
            <button type="button" className="card" onClick={() => go("topics")}>
              <span className="cname">Make your own paper</span>
              <span className="cmeta">Choose topics or the whole book, then pick MCQs, short and long questions. See the most repeated ones.</span>
            </button>
            <button type="button" className="card" onClick={() => { setSeed(newSeed()); go("board"); }}>
              <span className="cname">Board paper 2027</span>
              <span className="cmeta">A full 60-mark paper in the exact 2027 Punjab pattern, ready in one tap.</span>
            </button>
            <button type="button" className="card" onClick={() => go("oldpapers")}>
              <span className="cname">Old papers</span>
              <span className="cmeta">{oldCount} board papers (2022–2025) and the most repeated questions.</span>
            </button>
          </div>
        </main>
      </>
    );
  }

  if (view === "topics")
    return (
      <>
        {header}
        <TopicPicker catalog={catalog} chapters={pattern.chapters} selected={topics} onChange={setTopics} onNext={() => go("questions")} />
      </>
    );

  if (view === "questions")
    return (
      <>
        {header}
        <QuestionPicker catalog={catalog} topicKeys={topics} picks={picks} onPicks={setPicks} onBack={() => go("topics")} onMake={() => { setSeed(newSeed()); go("custom"); }} />
      </>
    );

  if (view === "oldpapers")
    return (
      <>
        {header}
        <OldPapers catalog={catalog} onOpen={(id) => { setOldId(id); go("oldpaper"); }} />
      </>
    );

  if (!paper) return null;

  const num = (v: number, set: (n: number) => void, max: number, id: string, label: string) => (
    <label className="num" htmlFor={id}>
      <span>{label}</span>
      <input id={id} type="number" inputMode="numeric" min={1} max={max} value={v} onChange={(e) => set(Math.max(1, Math.min(max, Math.floor(Number(e.target.value) || 1))))} />
    </label>
  );

  if (view === "custom") {
    const longQs = paper.sections.filter((s) => s.type === "long").length;
    return (
      <>
        {header}
        <PaperScreen
          title="Your paper"
          subtitle={`${picks.mcq.length} MCQs · ${picks.short.length} short · ${picks.long.length} long parts from ${topics.size} topics`}
          paper={paper} catalog={catalog} subjectLabel={book.label}
          onBack={() => go("questions")} backLabel="Edit questions"
          onSwap={(k) => { const r = swapCustom(paper, catalog, topics, k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          tagFor={pickTag}
          extra={
            <fieldset>
              <legend>Paper rules</legend>
              <div className="grid2">
                {num(opts.shortAttemptPerGroup, (n) => setOpts({ ...opts, shortAttemptPerGroup: n }), 8, "sa", "Short: attempt per group of 8")}
                {num(opts.longAttempt, (n) => setOpts({ ...opts, longAttempt: n }), Math.max(1, longQs), "la", `Long: attempt any (of ${longQs})`)}
                {num(opts.objectiveMin, (n) => setOpts({ ...opts, objectiveMin: n }), 60, "om", "MCQ time (min)")}
                {num(opts.subjectiveMin, (n) => setOpts({ ...opts, subjectiveMin: n }), 240, "sm", "Written time (min)")}
              </div>
              <p className="hint">Short questions print in groups of 8, like the board paper. Long parts (a) and (b) are paired into questions.</p>
            </fieldset>
          }
          notes={<p className="draft">Textbook-based questions are drafts awaiting teacher review. Board-paper questions are tagged on screen (tags don’t print).</p>}
        />
      </>
    );
  }

  if (view === "board")
    return (
      <>
        {header}
        <PaperScreen
          title="Board paper 2027" subtitle="Punjab Board · exact 2027 pattern · 60 marks"
          paper={paper} catalog={catalog} subjectLabel={book.label} defaultTestName="Model Paper 2027"
          onBack={() => go("home")} backLabel={book.label}
          onNew={() => setSeed(newSeed())}
          onSwap={(k) => { const r = swapSlot(paper, catalog.bank, k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          notes={<p className="draft">Questions taken from the chapters the 2027 pairing scheme specifies. Textbook-based drafts, awaiting teacher review.</p>}
        />
      </>
    );

  // old paper view
  const op = catalog.oldPapers.find((p) => p.id === oldId)!;
  const outCount = op.items.filter((i) => i.st !== "cur").length;
  return (
    <>
      {header}
      <PaperScreen
        title={`Board paper ${paperLabel(op.id)}`} subtitle={`${op.board} · annual ${op.year} · old textbook`}
        paper={paper} catalog={catalog} subjectLabel={book.label} defaultTestName={`Board Paper ${op.year} (Group ${op.group})`}
        onBack={() => go("oldpapers")} backLabel="Old papers"
        tagFor={boardTag}
        notes={<p className="warn">{outCount} of {op.items.length} questions are not in the 2027 syllabus; they are tagged on screen (tags don’t print). Answers for board short and long questions are not in our bank yet.{op.note ? ` Note: ${op.note}` : ""}</p>}
      />
    </>
  );
}
