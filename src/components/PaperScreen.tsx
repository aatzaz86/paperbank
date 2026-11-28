"use client";
// Shared paper screen: settings on the left (school, set, answer key, extras), the live paper on the right.
import { useEffect, useState, type ReactNode } from "react";
import type { Paper, QItem } from "@/lib/types";
import type { Catalog } from "@/lib/catalog";
import { loadSchool, saveSchool, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { printOrSave } from "@/lib/exportPaper";
import { PaperView } from "./PaperView";

interface Props {
  title: string;
  subtitle: string;
  paper: Paper;
  catalog: Catalog;
  subjectLabel: string;
  onBack: () => void;
  backLabel: string;
  onSwap?: (slotKey: string) => boolean;
  onNew?: () => void;
  tagFor?: (item: QItem) => string | null;
  notes?: ReactNode;
  extra?: ReactNode;
  defaultTestName?: string;
}

export function PaperScreen({ title, subtitle, paper, catalog, subjectLabel, onBack, backLabel, onSwap, onNew, tagFor, notes, extra, defaultTestName }: Props) {
  // This screen only appears after a click, never during the static build, so reading saved details here is safe.
  const [school, setSchool] = useState<SchoolDetails>(() => {
    const s = loadSchool();
    return defaultTestName ? { ...s, testName: defaultTestName } : s;
  });
  const [set, setSet] = useState(0);
  const [showKey, setShowKey] = useState(false);
  const [toast, setToast] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => saveSchool(school), [school]);
  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 3000);
    return () => clearTimeout(t);
  }, [toast]);

  const setS = (k: keyof SchoolDetails) => (e: React.ChangeEvent<HTMLInputElement>) => setSchool((s) => ({ ...s, [k]: e.target.value }));
  const swap = onSwap
    ? (key: string) => {
        if (!onSwap(key)) setToast("No other question from these topics is left to swap in.");
      }
    : undefined;

  const fileName = `${subjectLabel}-class${paper.cls}-${(school.testName || "paper").replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-set-${SET_NAMES[set].toLowerCase()}.html`;
  const print = async () => {
    setBusy(true);
    const msg = await printOrSave(fileName, `${school.testName} · ${subjectLabel} · Class ${paper.cls} · Paper ${SET_NAMES[set]}`);
    setBusy(false);
    if (msg) setToast(msg);
  };

  return (
    <main className="builder">
      <form className="panel no-print" onSubmit={(e) => e.preventDefault()} autoComplete="off">
        <button type="button" className="link" onClick={onBack}>← {backLabel}</button>
        <h2>{title}</h2>
        <p className="sub">{subtitle}</p>
        {extra}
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
          <p className="hint">Same questions in a different order, with MCQ options mixed, so students sitting together cannot copy.</p>
          <label className="check"><input type="checkbox" checked={showKey} onChange={(e) => setShowKey(e.target.checked)} /> <span>Add answer key (separate page)</span></label>
        </fieldset>
      </form>

      <section className="desk" aria-label="Paper preview">
        <div className="bar no-print">
          <div className="total">{paper.totalMarks} marks<span> · Paper {SET_NAMES[set]}</span></div>
          <div className="actions">
            {onNew && <button type="button" className="btn" onClick={() => { onNew(); setToast("New questions picked."); }}>New questions</button>}
            <button type="button" className="btn main" onClick={print} disabled={busy}>{busy ? "Preparing…" : "Print / Save PDF"}</button>
          </div>
        </div>
        {notes && <div className="notes no-print">{notes}</div>}
        <PaperView paper={paper} index={catalog.byId} school={school} set={set} subjectLabel={subjectLabel} showKey={showKey} onSwap={swap} tagFor={tagFor} />
      </section>
      <div className={`toast${toast ? " on" : ""}`} role="status" aria-live="polite">{toast}</div>
    </main>
  );
}
