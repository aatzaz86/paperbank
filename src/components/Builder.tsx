"use client";
// The paper builder: settings on the left, the live paper on the right.
import { useEffect, useMemo, useState } from "react";
import { chaptersInBank, getBank, getPattern, indexBank } from "@/lib/bank";
import { generateBoardPaper, generateChapterTest, newSeed, swapSlot } from "@/lib/generator";
import type { ChapterTestOptions } from "@/lib/types";
import { loadSchool, saveSchool, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { printOrSave } from "@/lib/exportPaper";
import { PaperView } from "./PaperView";

interface Props {
  bankKey: string;
  subject: string;
  cls: number;
  label: string;
  onBack: () => void;
}

const DEFAULT_TEST: Omit<ChapterTestOptions, "chapters"> = {
  mcq: 12, shortGiven: 12, shortAttempt: 8, longGiven: 3, longAttempt: 2, objectiveMin: 15, subjectiveMin: 75,
};

function NumberField({ id, label, value, min = 0, max = 60, onChange }: { id: string; label: string; value: number; min?: number; max?: number; onChange: (n: number) => void }) {
  return (
    <label className="num" htmlFor={id}>
      <span>{label}</span>
      <input id={id} type="number" inputMode="numeric" min={min} max={max} value={value}
        onChange={(e) => onChange(Math.max(min, Math.min(max, Math.floor(Number(e.target.value) || 0))))} />
    </label>
  );
}

export function Builder({ bankKey, subject, cls, label, onBack }: Props) {
  const bank = getBank(bankKey)!;
  const pattern = getPattern(subject, cls)!;
  const index = useMemo(() => indexBank(bank), [bank]);
  const ready = useMemo(() => chaptersInBank(bank), [bank]);
  const bankComplete = pattern.chapters.filter((c) => !c.excluded).every((c) => ready.includes(c.no));

  const [mode, setMode] = useState<"board" | "chapter">(bankComplete ? "board" : "chapter");
  const [chapters, setChapters] = useState<number[]>(ready);
  const [opts, setOpts] = useState(DEFAULT_TEST);
  const [seed, setSeed] = useState(20261128);
  const [set, setSet] = useState(0);
  const [showKey, setShowKey] = useState(false);
  // The builder only appears after a click, never during the static build, so reading saved details here is safe.
  const [school, setSchool] = useState<SchoolDetails>(loadSchool);
  const [toast, setToast] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => saveSchool(school), [school]);
  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 3000);
    return () => clearTimeout(t);
  }, [toast]);

  const generated = useMemo(
    () => (mode === "board" ? generateBoardPaper(pattern, bank, seed) : generateChapterTest(pattern, bank, { ...opts, chapters }, seed)),
    [mode, pattern, bank, seed, opts, chapters],
  );
  // swaps sit on top of the generated paper; they are dropped when the settings change
  const [swapped, setSwapped] = useState<{ base: typeof generated; paper: typeof generated } | null>(null);
  const paper = swapped && swapped.base === generated ? swapped.paper : generated;

  const onSwap = (slotKey: string) => {
    const r = swapSlot(paper, bank, slotKey);
    if (!r.swapped) setToast("No other question from this chapter is left in the bank.");
    else setSwapped({ base: generated, paper: r.paper });
  };

  const toggleChapter = (no: number) =>
    setChapters((cur) => (cur.includes(no) ? (cur.length > 1 ? cur.filter((c) => c !== no) : cur) : [...cur, no].sort((a, b) => a - b)));

  const upd = (k: keyof typeof opts) => (n: number) => setOpts((o) => ({ ...o, [k]: n }));
  const setS = (k: keyof SchoolDetails) => (e: React.ChangeEvent<HTMLInputElement>) => setSchool((s) => ({ ...s, [k]: e.target.value }));

  const missingChapters = pattern.chapters.filter((c) => !c.excluded && !ready.includes(c.no)).map((c) => c.no);
  const fileName = `${label}-class${cls}-${(school.testName || "paper").replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-set-${SET_NAMES[set].toLowerCase()}.html`;

  const print = async () => {
    setBusy(true);
    const msg = await printOrSave(fileName, `${school.testName} · ${label} · Class ${cls} · Paper ${SET_NAMES[set]}`);
    setBusy(false);
    if (msg) setToast(msg);
  };

  return (
    <main className="builder">
      <form className="panel no-print" onSubmit={(e) => e.preventDefault()} autoComplete="off">
        <button type="button" className="link" onClick={onBack}>← All subjects</button>
        <h2>{label} · Class {cls}</h2>
        <p className="sub">Punjab Board · 2027 pattern · {bank.mcq.length + bank.short.length + bank.long.length} questions in bank</p>

        <fieldset>
          <legend>Paper type</legend>
          <div className="seg" role="group" aria-label="Paper type">
            <button type="button" aria-pressed={mode === "chapter"} onClick={() => setMode("chapter")}>Chapter test</button>
            <button type="button" aria-pressed={mode === "board"} onClick={() => setMode("board")}>Full board paper</button>
          </div>
          {mode === "board" ? (
            <p className="hint">Exact 2027 Punjab pattern: 12 MCQs, three short-question sections and three long questions, with questions taken from the chapters the board specifies.</p>
          ) : (
            <p className="hint">Pick the chapters you have taught. The paper keeps the board layout.</p>
          )}
        </fieldset>

        {mode === "chapter" && (
          <>
            <fieldset>
              <legend>Chapters</legend>
              {pattern.chapters.filter((c) => !c.excluded).map((c) => {
                const has = ready.includes(c.no);
                return (
                  <label key={c.no} className={`check${has ? "" : " off"}`}>
                    <input type="checkbox" checked={has && chapters.includes(c.no)} disabled={!has} onChange={() => toggleChapter(c.no)} />
                    <span>{c.no}. {c.name}{!has && <em> (coming soon)</em>}</span>
                  </label>
                );
              })}
            </fieldset>
            <fieldset>
              <legend>Pattern</legend>
              <div className="grid3">
                <NumberField id="mcq" label="MCQs" value={opts.mcq} max={40} onChange={upd("mcq")} />
                <NumberField id="sg" label="Short: given" value={opts.shortGiven} max={30} onChange={upd("shortGiven")} />
                <NumberField id="sa" label="Short: attempt" value={opts.shortAttempt} max={opts.shortGiven} onChange={upd("shortAttempt")} />
                <NumberField id="lg" label="Long: given" value={opts.longGiven} max={6} onChange={upd("longGiven")} />
                <NumberField id="la" label="Long: attempt" value={opts.longAttempt} max={opts.longGiven} onChange={upd("longAttempt")} />
                <NumberField id="om" label="MCQ time (min)" value={opts.objectiveMin} max={60} onChange={upd("objectiveMin")} />
                <NumberField id="sm" label="Written time (min)" value={opts.subjectiveMin} max={240} onChange={upd("subjectiveMin")} />
              </div>
              <p className="hint">MCQ 1 mark · short 2 marks · long (a) 4 + (b) 5 marks, as in the board paper.</p>
            </fieldset>
          </>
        )}

        <fieldset>
          <legend>School details</legend>
          <label htmlFor="school">School name</label>
          <input id="school" type="text" value={school.school} onChange={setS("school")} />
          <label htmlFor="urdu">School name in Urdu (optional)</label>
          <input id="urdu" type="text" dir="rtl" className="ur" value={school.schoolUrdu} onChange={setS("schoolUrdu")} />
          <div className="grid2">
            <div><label htmlFor="test">Test name</label><input id="test" type="text" value={school.testName} onChange={setS("testName")} /></div>
            <div><label htmlFor="date">Date</label><input id="date" type="text" placeholder="e.g. 5 Dec 2026" value={school.date} onChange={setS("date")} /></div>
          </div>
        </fieldset>

        <fieldset>
          <legend>Paper set</legend>
          <div className="seg four" role="group" aria-label="Paper set">
            {SET_NAMES.map((n, i) => (
              <button key={n} type="button" aria-pressed={set === i} onClick={() => setSet(i)}>{n}</button>
            ))}
          </div>
          <p className="hint">Each set has the same questions in a different order, with MCQ options mixed, so students side by side cannot copy.</p>
          <label className="check"><input type="checkbox" checked={showKey} onChange={(e) => setShowKey(e.target.checked)} /> <span>Add answer key (prints on a separate page)</span></label>
        </fieldset>
      </form>

      <section className="desk" aria-label="Paper preview">
        <div className="bar no-print">
          <div className="total">{paper.totalMarks} marks<span> · Paper {SET_NAMES[set]}</span></div>
          <div className="actions">
            <button type="button" className="btn" onClick={() => { setSeed(newSeed()); setToast("New questions picked."); }}>New questions</button>
            <button type="button" className="btn main" onClick={print} disabled={busy}>{busy ? "Preparing…" : "Print / Save PDF"}</button>
          </div>
        </div>
        <div className="notes no-print">
          <p className="draft">Draft questions: written from the 2026-27 textbook and awaiting teacher review.</p>
          {mode === "board" && missingChapters.length > 0 && (
            <p className="warn">Chapters {missingChapters.join(", ")} have no questions yet, so their places on this paper show as empty boxes. Use <b>Chapter test</b> for a complete paper today.</p>
          )}
          {mode === "chapter" && paper.warnings.length > 0 && (
            <ul className="warn">{paper.warnings.map((w) => <li key={w}>{w}</li>)}</ul>
          )}
        </div>
        <PaperView paper={paper} index={index} school={school} set={set} subjectLabel={label} showKey={showKey} onSwap={onSwap} />
      </section>
      <div className={`toast${toast ? " on" : ""}`} role="status" aria-live="polite">{toast}</div>
    </main>
  );
}
