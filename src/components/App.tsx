"use client";
// App flow: Board → Class → Book → (Make your own paper: Topics → Questions → Paper) | Board paper 2027 | Old papers.
import { useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { BOARDS, boardInfo, boardLabel as boardNameFor, paperLabel as paperNameFor, getPattern, listSubjects, type SubjectEntry } from "@/lib/bank";
import { bankWithBoard, getCatalog, hasExercise, isExerciseSubject, liveTopicKeys, NOT_2027, paperLabel, yearsLabel } from "@/lib/catalog";
import { buildCustomPaper, chooseCustom, customSlotChoices, DEFAULT_CUSTOM, exercisePicks, longSameChapter, oldPaperToPaper, optionsFor, pickTest, remixOldPaper, swapCustom, testSetupFor, TEST_OPTIONS, TEST_SIZES, topicsOfChapters, type CustomOptions, type Picks, type TestScope, type TestSize, type TypeChapters } from "@/lib/custom";
import { generateBoardPaper, newSeed, swapSlot } from "@/lib/generator";
import { NumberBox } from "./NumberBox";
import { patternBasis } from "@/lib/patternBasis";
import type { BoardPattern, ChapterInfo, Paper, QItem, Slot } from "@/lib/types";
import type { Catalog } from "@/lib/catalog";
import { buildLangCustom, chooseLang, generateLangPaper, isTaskPattern, kindLabel, langOldPaper, langSlotChoices, longKinds, langRemix, swapLang } from "@/lib/lang";
import { TopicPicker } from "./TopicPicker";
import { QuestionPicker } from "./QuestionPicker";
import { PaperScreen } from "./PaperScreen";
import { OldPapers } from "./OldPapers";
import { TestSetup } from "./TestSetup";

type View = "home" | "topics" | "questions" | "custom" | "board" | "oldpapers" | "oldpaper" | "remix" | "tests" | "test";
type BoardSource = "bank" | "mix" | "board";

const SOURCES: { id: BoardSource; label: string; hint: string }[] = [
  { id: "bank", label: "Textbook", hint: "Questions written from the 2026-27 textbook." },
  { id: "mix", label: "Mix", hint: "About half textbook questions, half past board questions." },
  { id: "board", label: "Board", hint: "Past board questions wherever possible, most repeated first. Like a guess paper." },
];

const EMPTY: Picks = { mcq: [], short: [], long: [] };

function boardTag(i: QItem): string | null {
  if (i.source !== "board") return null;
  if (i.st === "old" || i.st === "rem") return NOT_2027;
  return (i.asked ?? 0) >= 2 ? `Asked ${i.asked}×` : null;
}

function pickTag(i: QItem): string | null {
  if (i.source !== "board") return null;
  if (i.st === "rem") return NOT_2027;
  return (i.asked ?? 0) >= 2 ? `Board · asked ${i.asked}×` : `Board ${paperLabel(i.papers![0])}`;
}

/** "15 MCQs, 27 short and 5 long questions" — what a full paper of the subject has. */
function fullPaperText(p: BoardPattern): string {
  const n = (t: string) => p.sections.filter((x) => x.type === t).reduce((k, x) => k + ("given" in x ? (x as { given: number }).given : 0), 0);
  return `${n("mcq")} MCQs, ${n("short")} short and ${p.sections.filter((x) => x.type === "long").length} long questions`;
}

/** Chapter list for the task-subject pickers: the "Grammar & Composition" unit (unit 0) shown exactly once
 * (no duplicate) with a friendly name, kept separate from the textbook lessons. Chapter subjects are unaffected. */
function taskChapters(pattern: BoardPattern, catalog: Catalog): ChapterInfo[] {
  if (isTaskPattern(pattern) && catalog.topics[0]?.length)
    return [{ no: 0, name: pattern.print_lang === "ur" ? "اردو قواعد و انشا" : "English Grammar and Composition", excluded: false },
            ...pattern.chapters.filter((c) => c.no !== 0)];
  return pattern.chapters;
}

export function App() {
  const allSubjects = listSubjects();
  const [board, setBoard] = useState<string | null>(null);
  const subjects = allSubjects.filter((s) => s.board === board);
  const bi = boardInfo(board ?? "punjab");
  const [cls, setCls] = useState<number | null>(null);
  const [book, setBook] = useState<SubjectEntry | null>(null);
  const [view, setView] = useState<View>("home");
  const [topics, setTopics] = useState<Set<string>>(new Set());
  const [exerciseMode, setExerciseMode] = useState(false); // "Exercise" card: pre-select the book's exercise questions
  const [picks, setPicks] = useState<Picks>(EMPTY);
  const [opts, setOpts] = useState<CustomOptions>(DEFAULT_CUSTOM);
  const [seed, setSeed] = useState(20261128);
  const [override, setOverride] = useState<{ base: Paper; paper: Paper } | null>(null);
  const [oldId, setOldId] = useState<string | null>(null);
  const [boardSrc, setBoardSrc] = useState<BoardSource>("bank");
  const [testScope, setTestScope] = useState<TestScope>("chapter");
  const [testChs, setTestChs] = useState<number[]>([]);
  const [typeChs, setTypeChs] = useState<TypeChapters>({}); // test: chapters for each type of question
  const [testSize, setTestSize] = useState<TestSize>(TEST_SIZES.chapter);
  const [testOpts, setTestOpts] = useState<CustomOptions>(TEST_OPTIONS.chapter);

  // Deep link from the SEO pages: /generator?board=punjab&cls=9&subject=physics preselects the book.
  useEffect(() => {
    if (typeof window === "undefined") return;
    const q = new URLSearchParams(window.location.search);
    const qb = q.get("board"), qc = q.get("cls"), qs = q.get("subject");
    if (!qb && !qc && !qs) return;
    const match = allSubjects.find((s) => s.board === qb && String(s.cls) === qc && s.subject === qs);
    const qview = q.get("view"); // "oldpapers" | "board"
    const qsrc = q.get("src"); // "board" = guess paper
    /* eslint-disable react-hooks/set-state-in-effect */
    if (match) {
      setBoard(match.board);
      setCls(match.cls);
      setBook(match);
      if (qview === "oldpapers") setView("oldpapers");
      else if (qview === "board") {
        setView("board");
        if (qsrc === "board" || qsrc === "mix") setBoardSrc(qsrc);
      }
    } else if (qb && BOARDS.some((b) => b.id === qb)) {
      setBoard(qb);
      if (qc) setCls(Number(qc));
    }
    /* eslint-enable react-hooks/set-state-in-effect */
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const catalog = useMemo(() => (book ? getCatalog(book.key) : null), [book]);
  const pattern = book ? getPattern(book.subject, book.cls, book.board) : null;
  const merged = useMemo(() => (catalog ? bankWithBoard(catalog) : null), [catalog]);
  const boardBank = boardSrc === "bank" || !merged ? catalog?.bank : merged.bank;

  const sortByChapter = (ids: string[]) =>
    [...ids].sort((a, b) => {
      const x = catalog!.byId.get(a)!, y = catalog!.byId.get(b)!;
      return (x.ch ?? 0) - (y.ch ?? 0) || (x.sec ?? "").localeCompare(y.sec ?? "", undefined, { numeric: true });
    });

  const basePaper = useMemo<Paper | null>(() => {
    if (!catalog || !book || !pattern) return null;
    if (isTaskPattern(pattern) && (view === "board" || view === "test"))
      return generateLangPaper(pattern, catalog, seed, view === "test" && testScope !== "full" ? { units: testChs } : {});
    if (view === "board")
      return generateBoardPaper(pattern, boardBank!, seed, boardSrc === "bank" || !merged ? undefined : { prefer: merged.boardScore, weight: boardSrc === "mix" ? 0.5 : 1 });
    if (view === "custom" && isTaskPattern(pattern))
      return buildLangCustom(pattern, catalog, { mcq: sortByChapter(picks.mcq), short: sortByChapter(picks.short) }, seed);
    if (view === "custom")
      return buildCustomPaper(catalog, { mcq: sortByChapter(picks.mcq), short: sortByChapter(picks.short), long: picks.long }, opts, seed, book.cls, book.subject);
    if (view === "test") return buildCustomPaper(catalog, pickTest(catalog, testChs, testSize, seed, typeChs, longSameChapter(pattern), testOpts), testOpts, seed, book.cls, book.subject);
    if ((view === "oldpaper" || view === "remix") && oldId) {
      const op = catalog.oldPapers.find((p) => p.id === oldId);
      if (!op) return null;
      if (isTaskPattern(pattern)) return view === "remix" ? langRemix(pattern, catalog, op, seed) : langOldPaper(pattern, op);
      return view === "remix" ? remixOldPaper(catalog, op, seed, book.cls, book.subject) : oldPaperToPaper(op, book.cls, book.subject);
    }
    return null;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [catalog, book, pattern, view, seed, picks, opts, oldId, boardSrc, testChs, testSize, testOpts, typeChs]);
  const paper = override && override.base === basePaper ? override.paper : basePaper;
  // Task papers: let the teacher choose the exact question for a slot (every letter/essay/story from the
  // Grammar & Composition book, every MCQ, etc.), building the paper in the board's own structure.
  const langChoices = (sl: Slot): QItem[] => {
    if (!paper || !catalog) return [];
    return paper.layout === "lang" ? langSlotChoices(catalog, paper, sl.key) : customSlotChoices(catalog, paper, sl.key);
  };
  const langChoose = (k: string, id: string) => {
    if (!paper || !catalog || !basePaper) return;
    const np = paper.layout === "lang" ? chooseLang(paper, catalog, k, id) : chooseCustom(paper, catalog, k, id);
    setOverride({ base: basePaper, paper: np });
  };
  // Task papers: show where each question is from (on screen only), so a mixed paper is easy to read and it is
  // clear nothing comes from an ALP-skipped lesson (those are never picked).
  const taskTag = (i: QItem): string | null => {
    const where = i.ch == null ? "" : i.ch === 0 ? "Grammar & Composition" : `Lesson ${i.ch}`;
    const src = pickTag(i);
    return [where, src].filter(Boolean).join(" · ") || null;
  };

  // On every step/view change, bring the top of the paper tool into view AFTER the new screen has
  // rendered (so a shorter screen can't leave the marketing hero filling the viewport). Running this in
  // an effect, not inside the click handler, fixes the jump where the page landed on the hero and the
  // user had to scroll down again.
  const firstView = useRef(true);
  useEffect(() => {
    if (firstView.current) { firstView.current = false; return; }
    if (typeof document === "undefined") return;
    // Scroll the paper-tool header to the top ONLY once it is actually in the DOM. The old code
    // used a single rAF and fell back to scrollTo(0,0) when #pk-top was missing — but on a paper
    // view the component briefly returns null while `paper` computes, so #pk-top was absent on that
    // first frame and the fallback jumped the page up to the marketing hero. We now retry across a
    // couple of frames and a short timeout, and never fall back to the top of the page.
    let done = false;
    const scroll = () => {
      if (done) return;
      const el = document.getElementById("pk-top");
      if (!el) return;
      done = true;
      el.scrollIntoView({ block: "start" });
    };
    requestAnimationFrame(() => requestAnimationFrame(scroll));
    const t1 = setTimeout(scroll, 120);
    const t2 = setTimeout(scroll, 300);
    return () => { clearTimeout(t1); clearTimeout(t2); };
  }, [view]);

  const go = (v: View) => {
    setOverride(null);
    setView(v);
  };
  const reset = () => { setBook(null); setView("home"); setTopics(new Set()); setPicks(EMPTY); setOverride(null); setExerciseMode(false); };

  // ---------- header with breadcrumbs
  const crumbs: { label: string; on?: () => void }[] = [{ label: "Boards", on: board ? () => { setBoard(null); setCls(null); reset(); } : undefined }];
  if (board) crumbs.push({ label: bi.name, on: cls ? () => { setCls(null); reset(); } : undefined });
  if (cls) crumbs.push({ label: `Class ${cls}`, on: book ? reset : undefined });
  if (book) crumbs.push({ label: book.label, on: view !== "home" ? () => go("home") : undefined });
  if (book && (view === "topics" || view === "questions" || view === "custom")) crumbs.push({ label: "Topics", on: view !== "topics" ? () => go("topics") : undefined });
  if (book && (view === "questions" || view === "custom")) crumbs.push({ label: "Questions", on: view !== "questions" ? () => go("questions") : undefined });
  if (view === "custom") crumbs.push({ label: "Paper" });
  if (view === "board") crumbs.push({ label: book ? paperNameFor(book.board) : bi.paperName });
  if (view === "tests" || view === "test") crumbs.push({ label: "Tests", on: view === "test" ? () => go("tests") : undefined });
  if (view === "test") crumbs.push({ label: testScope === "chapter" ? "Chapter test" : testScope === "half" ? "Half book" : "Full book" });
  if (view === "oldpapers" || view === "oldpaper" || view === "remix") crumbs.push({ label: "Old papers", on: view !== "oldpapers" ? () => go("oldpapers") : undefined });
  if ((view === "oldpaper" || view === "remix") && oldId) crumbs.push({ label: paperLabel(oldId), on: view === "remix" ? () => go("oldpaper") : undefined });
  if (view === "remix") crumbs.push({ label: "Remix" });

  const header = (
    <header className={`top no-print small`} id="pk-top">
      <nav aria-label="Steps" className="crumbs">
        <span>
          <Link href="/" className="crumb-home">
            Home
          </Link>
        </span>
        {crumbs.map((c, i) => (
          <span key={i}>
            <span className="sep">›</span>
            {c.on ? <button type="button" onClick={c.on}>{c.label}</button> : <b>{c.label}</b>}
          </span>
        ))}
      </nav>
    </header>
  );

  // ---------- step 0: board
  if (!board)
    return (
      <>
        {header}
        <main className="home">
          <h2 className="steptitle">Choose your board</h2>
          <div className="cards big">
            {BOARDS.map((b) => {
              const n = allSubjects.filter((s) => s.board === b.id && s.available).length;
              return (
                <button key={b.id} type="button" className="card" onClick={() => setBoard(b.id)}>
                  <span className="cname">{b.name}</span>
                  <span className="cmeta">{b.covers} · {n} book{n === 1 ? "" : "s"} ready</span>
                </button>
              );
            })}
          </div>
          <p className="board-note"><span className="bn-i" aria-hidden="true">i</span><span>Each board has its own books, paper pattern and syllabus. Not affiliated with any board.</span></p>
        </main>
      </>
    );

  // ---------- step 1: class
  if (!cls)
    return (
      <>
        {header}
        <main className="home">
          <h2 className="steptitle">Choose your class</h2>
          <div className="cards big">
            {(board === "pctb" ? [6, 7, 8] : [9, 10, 11, 12]).map((c) => {
              const n = subjects.filter((s) => s.cls === c && s.available).length;
              return (
                <button key={c} type="button" className={`card${n ? "" : " soon"}`} disabled={!n} onClick={() => setCls(c)}>
                  <span className="cname">Class {c}</span>
                  <span className="cmeta">{n ? `${n} book${n === 1 ? "" : "s"} · ${bi.name}` : "Coming soon"}</span>
                </button>
              );
            })}
          </div>
          <p className="board-note"><span className="bn-i" aria-hidden="true">i</span><span>{bi.full} · {bi.syllabus}. Not affiliated with any board.</span></p>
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
              <button key={s.key} type="button" className={`card${s.available ? "" : " soon"}`} disabled={!s.available} onClick={() => { setBook(s); setView("home"); const pt = getPattern(s.subject, s.cls, s.board); if (pt) setOpts(optionsFor(pt, DEFAULT_CUSTOM)); }}>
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
          {(() => {
            const skipCh = pattern?.chapters.filter((c) => c.excluded) ?? [];
            const skipTopics = Object.entries(catalog.topics).filter(([c]) => !skipCh.some((x) => x.no === Number(c))).reduce((n, [, ts]) => n + ts.filter((t) => t.removed).length, 0);
            if (book.board !== "punjab") return pattern.notes ? <p className="alpnote"><b>{bi.syllabus}:</b> {pattern.notes}</p> : null;
            if (!skipCh.length && !skipTopics) return null;
            return (
              <p className="alpnote">
                <b>ALP 2026-27 (smart syllabus):</b>{" "}
                {skipCh.length > 0 && <>skipped chapter{skipCh.length > 1 ? "s" : ""} {skipCh.map((c) => `${c.no} (${c.name})`).join(", ")}{skipTopics ? "; " : "."}</>}
                {skipTopics > 0 && <>{skipTopics} topic{skipTopics > 1 ? "s" : ""} skipped inside other chapters (marked “{NOT_2027}” in Make your own paper).</>}
                {" "}Papers and tests never use them.
              </p>
            );
          })()}
          <div className="cards big three">
            <button type="button" className="card" onClick={() => { const t = testSetupFor(pattern, "chapter"); setTestScope("chapter"); setTestChs([]); setTypeChs({}); setTestSize(t.size); setTestOpts(t.opts); go("tests"); }}>
              <span className="cname">Make a test</span>
              <span className="cmeta">Chapter-wise, half book or full book. The test is ready in one tap; change or swap anything.</span>
            </button>
            <button type="button" className="card" onClick={() => { setExerciseMode(false); if (isTaskPattern(pattern)) { setSeed(newSeed()); go("board"); } else go("topics"); }}>
              <span className="cname">Make your own paper</span>
              <span className="cmeta">{isTaskPattern(pattern) ? "The full paper in the board's own pattern — then on each question tap “Choose” to pick the exact letter, story, poem summary, essay or question you want. No need to know the chapters." : "Choose topics or the whole book, then pick MCQs, short and long questions. See the most repeated ones."}</span>
            </button>
            {hasExercise(catalog) && (
              <button type="button" className="card" onClick={() => { const all = liveTopicKeys(catalog); setExerciseMode(true); setTopics(all); setPicks(exercisePicks(catalog, all)); go("questions"); }}>
                <span className="cname">Exercise</span>
                <span className="cmeta">{isExerciseSubject(book.key) ? "Every exercise question from the book, ready-selected." : "Every end-of-chapter exercise question in the 2027 syllabus, ready-selected, with a note on the ones that came in board papers."} Filter by chapter or trim on the next screen, then print.</span>
              </button>
            )}
            <button type="button" className="card" onClick={() => { setSeed(newSeed()); go("board"); }}>
              <span className="cname">{paperNameFor(book.board)}</span>
              <span className="cmeta">{book.board === "pctb" ? `A full ${pattern?.total ?? 60}-mark PCTB term paper in the standard school pattern, ready in one tap.` : book.board === "punjab" ? `A full ${pattern?.total ?? 60}-mark paper in the exact 2027 Punjab pattern, ready in one tap.` : `A full ${pattern?.total ?? 60}-mark paper in the ${bi.name} pattern (${pattern.source?.split(",")[0] ?? bi.name}), ready in one tap.`}</span>
            </button>
            {oldCount > 0 && (
              <button type="button" className="card" onClick={() => go("oldpapers")}>
                <span className="cname">Old papers</span>
                <span className="cmeta">{oldCount} board papers ({yearsLabel(catalog.oldPapers)}), the most repeated questions, and remix any paper into a new one.</span>
              </button>
            )}
          </div>
        </main>
      </>
    );
  }

  if (view === "topics")
    return (
      <>
        {header}
        <TopicPicker catalog={catalog} chapters={taskChapters(pattern, catalog)} selected={topics} onChange={setTopics} onNext={() => { if (exerciseMode) setPicks(exercisePicks(catalog, topics)); go("questions"); }} />
      </>
    );

  if (view === "questions")
    return (
      <>
        {header}
        <QuestionPicker catalog={catalog} topicKeys={topics} kindLabel={isTaskPattern(pattern) ? (k) => kindLabel(pattern, k) : undefined} longKinds={isTaskPattern(pattern) ? longKinds(pattern) : undefined} picks={picks} onPicks={setPicks} onBack={() => go("topics")} onMake={() => { setSeed(newSeed()); go("custom"); }} />
      </>
    );

  if (view === "tests")
    return (
      <>
        {header}
        <TestSetup chapters={taskChapters(pattern, catalog)} scope={testScope} selected={testChs} onSelected={setTestChs} typeChs={typeChs} onTypeChs={setTypeChs}
          size={testSize} onSize={setTestSize} defaults={testSetupFor(pattern, testScope).size} shortRule={{ group: testOpts.shortGroupSize, attempt: testOpts.shortAttemptPerGroup }} shortGroups={testOpts.shortGroups} longMarks={catalog.bank.long.filter((q) => q.part === "a")[0]?.marks + (catalog.bank.long.filter((q) => q.part === "b")[0]?.marks ?? 0) || 9} longAttempt={testOpts.longAttempt} longGroups={testOpts.longGroups}
          onScope={(sc) => { const t = testSetupFor(pattern, sc); setTestScope(sc); setTypeChs({}); setTestSize((z) => ({ mcq: z.mcq ? t.size.mcq : 0, short: z.short ? t.size.short : 0, long: z.long ? t.size.long : 0 })); setTestOpts(t.opts); }}
          lang={isTaskPattern(pattern) ? pattern.total : undefined} strict={pattern.strict_units}
          onMake={() => { setSeed(newSeed()); go("test"); }} />
      </>
    );

  if (view === "oldpapers")
    return (
      <>
        {header}
        <OldPapers catalog={catalog} bookLabel={book.label} onOpen={(id) => { setOldId(id); go("oldpaper"); }} onRemix={(id) => { setOldId(id); setSeed(newSeed()); go("remix"); }} onMakePaper={() => { setBoardSrc("board"); setSeed(newSeed()); go("board"); }} />
      </>
    );

  if (!paper) return null;

  const num = (v: number, set: (n: number) => void, max: number, id: string, label: string, min = 1) => (
    <div className="numrow">
      <label htmlFor={id}>{label}</label>
      <NumberBox id={id} value={Math.min(v, max)} min={min} max={max} label={label} onChange={set} />
    </div>
  );

  if (view === "custom") {
    const longQs = paper.sections.filter((s) => s.type === "long").length;
    return (
      <>
        {header}
        <PaperScreen
          title="Your paper"
          subtitle={(() => { const lk = isTaskPattern(pattern) ? longKinds(pattern) : new Set<string>(); const nl = picks.short.filter((id) => lk.has(catalog.byId.get(id)?.kind ?? "")).length; return `${picks.mcq.length} MCQs · ${picks.short.length - nl} short · ${picks.long.length + nl} long questions from ${topics.size} topics`; })()}
          paper={paper} catalog={catalog} subjectLabel={book.label}
          onBack={() => go("questions")} backLabel="Edit questions"
          onSwap={(k) => { const r = paper.layout === "lang" ? swapLang(paper, catalog, pattern, k) : swapCustom(paper, catalog, topics, k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          choicesFor={langChoices} onChoose={langChoose}
          onRemove={(k) => {
            const id = paper.sections.flatMap((s) => s.slots).find((sl) => sl.key === k)?.pick;
            if (!id) return;
            setOverride(null);
            setPicks((p) => ({
              mcq: p.mcq.filter((x) => x !== id),
              short: p.short.filter((x) => x !== id),
              long: p.long.filter((lp) => lp.a !== id && lp.b !== id),
            }));
          }}
          tagFor={isTaskPattern(pattern) ? taskTag : pickTag}
          extra={paper.layout === "lang" ? undefined :
            <fieldset>
              <legend>Paper rules</legend>
              {num(opts.shortAttemptPerGroup, (n) => setOpts({ ...opts, shortAttemptPerGroup: n }), opts.shortGroupSize, "sa", `Short: attempt how many of each ${opts.shortGroupSize}`)}
              {num(opts.longAttempt, (n) => setOpts({ ...opts, longAttempt: n }), Math.max(1, longQs), "la", `Long: attempt how many of ${longQs}`)}
              {num(opts.objectiveMin, (n) => setOpts({ ...opts, objectiveMin: n }), 60, "om", "MCQ time (minutes)")}
              {num(opts.subjectiveMin, (n) => setOpts({ ...opts, subjectiveMin: n }), 240, "sm", "Written part time (minutes)")}
              <p className="hint">Short questions print in groups of {opts.shortGroupSize}, like the board paper. Long questions keep the parts (a) and (b) you chose.</p>
            </fieldset>
          }
          fullMarks={pattern.total}
          notes={<>
            {paper.totalMarks !== pattern.total && <p className="warn">This paper is {paper.totalMarks} marks. A full {book.label} paper is {pattern.total} marks{paper.layout === "lang" ? "" : ` (${fullPaperText(pattern)})`}; add questions on the previous screen to reach it.</p>}
            {paper.layout === "lang" && <p className="hint">Each kind of question you picked prints as one question with its own marks; letters, stories, summaries and notes print as choices (attempt any one).</p>}
            <p className="draft">Textbook-based questions are drafts awaiting teacher review. Board-paper questions are tagged on screen (tags don’t print).</p>
          </>}
        />
      </>
    );
  }

  if (view === "test") {
    const longQs = paper.sections.filter((x) => x.type === "long").length;
    const what = testScope === "full" ? "Full book" : testScope === "half" ? `Half book · chapters ${testChs[0]}–${testChs[testChs.length - 1]}` : `Chapter${testChs.length > 1 ? "s" : ""} ${testChs.join(", ")}`;
    return (
      <>
        {header}
        <PaperScreen
          title={testScope === "chapter" ? "Chapter test" : testScope === "half" ? "Half book test" : "Full book test"} subtitle={what}
          paper={paper} catalog={catalog} subjectLabel={book.label}
          onBack={() => go("tests")} backLabel="Change test"
          onNew={() => setSeed(newSeed())}
          onSwap={(k) => { const r = paper.layout === "lang" ? swapLang(paper, catalog, pattern, k) : swapCustom(paper, catalog, topicsOfChapters(catalog, testChs), k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          choicesFor={langChoices} onChoose={langChoose}
          tagFor={isTaskPattern(pattern) ? taskTag : pickTag}
          extra={paper.layout === "lang" ? undefined :
            <fieldset>
              <legend>Test size and rules</legend>
              {num(testSize.mcq, (n) => setTestSize({ ...testSize, mcq: n }), 40, "tm", "MCQs (0 = skip)", 0)}
              {num(testSize.short, (n) => setTestSize({ ...testSize, short: n }), 40, "ts", "Short questions (0 = skip)", 0)}
              {num(testSize.long, (n) => setTestSize({ ...testSize, long: n }), 8, "tl", "Long questions (0 = skip)", 0)}
              {testSize.short > 0 && num(testOpts.shortAttemptPerGroup, (n) => setTestOpts({ ...testOpts, shortAttemptPerGroup: n }), testOpts.shortGroupSize, "tsa", `Short: attempt how many of each ${testOpts.shortGroupSize}`)}
              {longQs > 0 && num(testOpts.longAttempt, (n) => setTestOpts({ ...testOpts, longAttempt: n }), longQs, "tla", `Long: attempt how many of ${longQs}`)}
              {testSize.mcq > 0 && num(testOpts.objectiveMin, (n) => setTestOpts({ ...testOpts, objectiveMin: n }), 60, "tom", "MCQ time (minutes)")}
              {testSize.short + testSize.long > 0 && num(testOpts.subjectiveMin, (n) => setTestOpts({ ...testOpts, subjectiveMin: n }), 240, "tsm", "Written part time (minutes)")}
              {testSize.mcq + testSize.short + testSize.long === 0 && <p className="hint">Add at least one type of question.</p>}
            </fieldset>
          }
          fullMarks={testScope === "chapter" ? undefined : pattern.total}
          notes={<>
            {paper.totalMarks < pattern.total && (testScope === "chapter"
              ? <p className="hint">A chapter test is a short class test ({paper.totalMarks} marks). For a full {pattern.total}-mark paper choose “Half book test” or “Full book test”.</p>
              : <p className="warn">This test is {paper.totalMarks} marks, not the full {pattern.total}: the chosen chapters{Object.values(typeChs).some((l) => l?.length) ? " (for each type of question)" : ""} do not have enough questions. Choose more chapters to fill it.</p>)}
            <p className="draft">{pattern.strict_units ? `All questions come from the chosen units only, in the ${bi.name} pattern; when those units run out of a kind of question the test is shorter. Questions are drafts awaiting teacher review.` : paper.layout === "lang" ? `Textbook tasks come from the chosen units; ${paper.printLang === "ur" ? "grammar, applications, letters, stories, dialogues, corrections and proverbs" : "grammar, letters, stories, comprehension, translation and voice"} come from the grammar book. Questions are drafts awaiting teacher review.` : "Questions are spread over the chosen chapters, mixing textbook questions (drafts awaiting teacher review) and past board questions (tagged on screen; tags don’t print)."}</p>
          </>}
        />
      </>
    );
  }

  if (view === "board")
    return (
      <>
        {header}
        <PaperScreen
          title={paperNameFor(book.board)} subtitle={book.board === "pctb" ? `Punjab Curriculum & Textbook Board (PCTB) · term paper · ${pattern?.total ?? 60} marks` : book.board === "punjab" ? `Punjab Board · exact 2027 pattern · ${pattern?.total ?? 60} marks` : `${bi.name} · ${pattern.source.split(",")[0]} · ${pattern?.total ?? 60} marks`}
          paper={paper} catalog={catalog} subjectLabel={book.label}
          onBack={() => go("home")} backLabel={book.label}
          onNew={() => setSeed(newSeed())}
          onSwap={(k) => { const r = paper.layout === "lang" ? swapLang(paper, catalog, pattern, k) : swapSlot(paper, boardBank!, k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          choicesFor={langChoices} onChoose={langChoose}
          tagFor={isTaskPattern(pattern) ? taskTag : pickTag}
          extra={
            catalog.oldPapers.length === 0 ? undefined : <fieldset>
              <legend>Questions from</legend>
              <div className="seg three" role="group" aria-label="Questions from">
                {SOURCES.map((o) => (
                  <button key={o.id} type="button" aria-pressed={boardSrc === o.id} onClick={() => { setBoardSrc(o.id); setSeed(newSeed()); }}>{o.label}</button>
                ))}
              </div>
              <p className="hint">{SOURCES.find((o) => o.id === boardSrc)!.hint} Same 2027 pattern and chapters either way.</p>
            </fieldset>
          }
          notes={
            <>
              {book.board === "federal" ? <p className="draft">MCQs from each unit as in the {bi.name} model paper&apos;s Table of Specifications; each question of Sections B and C gives a choice from two different units. Questions are drafts awaiting teacher review.</p> : book.board !== "punjab" ? <p className="draft">{patternBasis(book.board, book.cls, book.subject).text}{patternBasis(book.board, book.cls, book.subject).differs ? ` The board's own model paper differs: ${patternBasis(book.board, book.cls, book.subject).differs}` : ""} Questions are drafts awaiting teacher review.</p> : <p className="draft">Questions taken from the chapters the 2027 pairing scheme specifies. Textbook-based questions are drafts awaiting teacher review; past board questions are tagged on screen (tags don’t print).</p>}
              {!isTaskPattern(pattern) && <details className="pairing">
                <summary>{patternBasis(book.board, book.cls, book.subject).kind === "official" ? "2027 pairing scheme: which chapters each question comes from" : "Which chapters each question comes from (PaperBank's split, not a board pairing scheme)"}</summary>
                <ul>
                  {pattern.sections.filter((sec) => !(pattern.long_as_one && sec.type === "long")).map((sec) => {
                    const from = "from_chapters" in sec && sec.from_chapters
                      ? Object.entries(sec.from_chapters).map(([c, n]) => `ch ${c} (${n})`).join(", ")
                      : "parts" in sec && sec.parts ? sec.parts.map((pt) => (sec.parts!.length > 1 ? `(${pt.label}) ` : "") + `ch ${pt.chapters.join(" or ")}`).join(", ") : "";
                    const what = sec.type === "mcq" ? "MCQs" : sec.type === "short" ? "short questions" : sec.type === "long" ? "long question" : "";
                    return from ? <li key={sec.id}><b>{sec.id}</b> {what}: {from}</li> : null;
                  })}
                  {pattern.long_as_one && (() => {
                    const ls = pattern.sections.filter((x) => x.type === "long");
                    const n = pattern.sections.length - ls.length + 1;
                    return <li><b>Q{n}</b> long question, one part from each: {ls.map((x, k) => `(${["i", "ii", "iii", "iv", "v", "vi"][k]}) ch ${"parts" in x && x.parts ? x.parts[0].chapters.join(" or ") : ""}`).join(", ")}</li>;
                  })()}
                </ul>
              </details>}
            </>
          }
        />
      </>
    );

  const op = catalog.oldPapers.find((p) => p.id === oldId)!;

  if (view === "remix")
    return (
      <>
        {header}
        <PaperScreen
          title="Remixed paper" subtitle={`Same pattern as board paper ${paperLabel(op.id, op.board)}, with new questions from the 2027 syllabus`}
          paper={paper} catalog={catalog} subjectLabel={book.label}
          onBack={() => go("oldpaper")} backLabel={`Board paper ${paperLabel(op.id, op.board)}`}
          onNew={() => setSeed(newSeed())} newLabel="Remix again"
          onSwap={(k) => { const r = paper.layout === "lang" ? swapLang(paper, catalog, pattern, k) : swapCustom(paper, catalog, liveTopicKeys(catalog), k); if (r.swapped) setOverride({ base: basePaper!, paper: r.paper }); return r.swapped; }}
          choicesFor={langChoices} onChoose={langChoose}
          tagFor={isTaskPattern(pattern) ? taskTag : pickTag}
          notes={<p className="draft">Each question was swapped for another one from the same chapter and topic. Questions that are not in the 2027 syllabus were replaced with ones that are.{paper.warnings.length ? ` ${paper.warnings.join(" ")}` : ""}</p>}
        />
      </>
    );

  // old paper view
  const outCount = op.items.filter((i) => i.st !== "cur").length;
  return (
    <>
      {header}
      <PaperScreen
        title={`Board paper ${paperLabel(op.id, op.board)}`} subtitle={`${op.board} · annual ${op.year} · ${op.year >= 2026 ? "2025-26 textbook" : "old textbook"}`}
        paper={paper} catalog={catalog} subjectLabel={book.label}
        onBack={() => go("oldpapers")} backLabel="Old papers"
        tagFor={boardTag}
        actions={<button type="button" className="btn" onClick={() => { setSeed(newSeed()); go("remix"); }}>Remix into a new paper</button>}
        notes={<p className="warn">{outCount ? `${outCount} of ${op.items.length} questions are not in the 2027 syllabus; they are tagged on screen (tags don’t print). ` : "Every question of this paper is in the 2027 syllabus. "}Answers for board short and long questions are not in our bank yet.{op.note ? ` Note: ${op.note}` : ""}</p>}
      />
    </>
  );
}
