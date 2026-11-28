"use client";
// Shared paper screen: settings on the left (school, set, answer key, extras), the live paper on the right.
import { useEffect, useState, type ReactNode } from "react";
import type { Paper, QItem } from "@/lib/types";
import type { Catalog } from "@/lib/catalog";
import { loadSchool, saveSchool, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { printOrSave } from "@/lib/exportPaper";
import { PaperView } from "./PaperView";
import { toUrdu } from "@/lib/urdu";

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
  newLabel?: string;
  tagFor?: (item: QItem) => string | null;
  notes?: ReactNode;
  extra?: ReactNode;
  /** Extra buttons in the top bar, next to Print. */
  actions?: ReactNode;
}

export function PaperScreen({ title, subtitle, paper, catalog, subjectLabel, onBack, backLabel, onSwap, onNew, newLabel = "New questions", tagFor, notes, extra, actions }: Props) {
  // This screen only appears after a click, never during the static build, so reading saved details here is safe.
  const [school, setSchool] = useState<SchoolDetails>(loadSchool);
  const [set, setSet] = useState(0);
  const [showKey, setShowKey] = useState(false);
  const [printView, setPrintView] = useState(false); // hide teacher-only labels and buttons, exactly as it prints
  const [toast, setToast] = useState("");
  const [busy, setBusy] = useState(false);

  useEffect(() => saveSchool(school), [school]);
  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 3000);
    return () => clearTimeout(t);
  }, [toast]);

  const setS = (k: "school" | "testName" | "date") => (e: React.ChangeEvent<HTMLInputElement>) => setSchool((s) => ({ ...s, [k]: e.target.value }));
  const urdu = school.urduAuto ? toUrdu(school.school) : school.schoolUrdu;
  const printed: SchoolDetails = { ...school, schoolUrdu: urdu };
  const swap = onSwap
    ? (key: string) => {
        if (!onSwap(key)) setToast("No other question from these topics is left to swap in.");
      }
    : undefined;

  const fileName = `${subjectLabel}-class${paper.cls}-${(school.testName.trim() || "paper").replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-set-${SET_NAMES[set].toLowerCase()}.html`;
  const print = async () => {
    setBusy(true);
    const msg = await printOrSave(fileName, [school.testName.trim(), subjectLabel, `Class ${paper.cls}`, `Paper ${SET_NAMES[set]}`].filter(Boolean).join(" · "));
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
          <legend>Paper heading</legend>
          <label htmlFor="school">School name (English)</label>
          <input id="school" type="text" placeholder="e.g. Govt. High School Model Town, Lahore" value={school.school} onChange={setS("school")} />
          <label className="check"><input type="checkbox" checked={school.urduOn} onChange={(e) => setSchool((s) => ({ ...s, urduOn: e.target.checked }))} /> <span>Also print the name in Urdu</span></label>
          {school.urduOn && (
            <>
              <label htmlFor="urdu" className="sr">School name in Urdu</label>
              <input id="urdu" type="text" dir="rtl" lang="ur" className="ur" placeholder="خود لکھا جائے گا" value={urdu}
                onChange={(e) => setSchool((s) => ({ ...s, urduAuto: false, schoolUrdu: e.target.value }))} />
              <p className="hint">
                {school.urduAuto ? "Written automatically from the English name. Tap it to correct the spelling." : "Your own Urdu spelling."}
                {!school.urduAuto && <> <button type="button" className="link" onClick={() => setSchool((s) => ({ ...s, urduAuto: true }))}>Write again from English</button></>}
              </p>
            </>
          )}
          <label htmlFor="test">Paper title</label>
          <input id="test" type="text" placeholder="e.g. First Term Test 2026" value={school.testName} onChange={setS("testName")} />
          <p className="hint">Printed under the school name, with the subject (<b>{subjectLabel}</b>) and class (<b>{paper.cls}th</b>) added for you.</p>
          <label htmlFor="date">Date</label>
          <input id="date" type="text" placeholder="e.g. 5 Dec 2026" value={school.date} onChange={setS("date")} />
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
            {actions}
            {onNew && <button type="button" className="btn" onClick={() => { onNew(); setToast("Done: new questions picked."); }}>{newLabel}</button>}
            <button type="button" className="btn main" onClick={print} disabled={busy}>{busy ? "Preparing…" : "Print / Save PDF"}</button>
          </div>
        </div>
        <div className="viewbar no-print">
          <div className="seg" role="group" aria-label="View">
            <button type="button" aria-pressed={!printView} onClick={() => setPrintView(false)}>Teacher view</button>
            <button type="button" aria-pressed={printView} onClick={() => setPrintView(true)}>Print view</button>
          </div>
          <span className="hint">{printView ? "Exactly what students get. No labels, no buttons." : "Yellow labels and Swap buttons are only for you. They never print."}</span>
        </div>
        {notes && !printView && <div className="notes no-print">{notes}</div>}
        <PaperView paper={paper} index={catalog.byId} school={printed} set={set} subjectLabel={subjectLabel} showKey={showKey}
          onSwap={printView ? undefined : swap} tagFor={printView ? undefined : tagFor} />
      </section>
      <div className={`toast${toast ? " on" : ""}`} role="status" aria-live="polite">{toast}</div>
    </main>
  );
}
