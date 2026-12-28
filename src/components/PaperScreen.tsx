"use client";
// Shared paper screen: settings on the left (school, set, answer key, extras), the live paper on the right.
import { useEffect, useMemo, useState, type ReactNode } from "react";
import type { Paper, QItem, Slot } from "@/lib/types";
import type { Catalog } from "@/lib/catalog";
import { loadSchool, saveSchool, SET_NAMES, type SchoolDetails } from "@/lib/school";
import { paperDocx, paperPdf, printBlocked, printPaper, saveFile } from "@/lib/exportFiles";
import {
  FONT_LABEL, LANG_LABEL, loadSetup, MARGIN_LABEL, printCss, saveSetup, SIZE_LABEL,
  type FontSize, type Margin, type PageSetup, type PageSize, type PaperLang,
} from "@/lib/pageSetup";
import { makeUrdu } from "@/lib/paperLang";
import { PaperView } from "./PaperView";
import { Distribution } from "./Distribution";
import { measureFit, NO_FIT, type Fit } from "@/lib/fit";
import { titleToUrdu, toUrdu } from "@/lib/urdu";

interface Props {
  title: string;
  subtitle: string;
  paper: Paper;
  catalog: Catalog;
  subjectLabel: string;
  onBack: () => void;
  backLabel: string;
  onSwap?: (slotKey: string) => boolean;
  /** Remove a question from the paper (custom paper only). */
  onRemove?: (slotKey: string) => void;
  /** Task papers: options for a slot (same kind), so the teacher can choose the exact letter/essay/etc. */
  choicesFor?: (slot: Slot) => QItem[];
  /** Task papers: put a chosen question into a slot. */
  onChoose?: (slotKey: string, qId: string) => void;
  onNew?: () => void;
  newLabel?: string;
  tagFor?: (item: QItem) => string | null;
  notes?: ReactNode;
  extra?: ReactNode;
  /** Extra buttons in the top bar, next to Print. */
  actions?: ReactNode;
  /** The subject's full marks (board paper); the bar says so when this paper has fewer. */
  fullMarks?: number;
}

export function PaperScreen({ title, subtitle, paper, catalog, subjectLabel, onBack, backLabel, onSwap, onRemove, choicesFor, onChoose, onNew, newLabel = "New questions", tagFor, notes, extra, actions, fullMarks }: Props) {
  // This screen only appears after a click, never during the static build, so reading saved details here is safe.
  const [school, setSchool] = useState<SchoolDetails>(loadSchool);
  const [set, setSet] = useState(0);
  const [showKey, setShowKey] = useState(false);
  const [keyLang, setKeyLang] = useState<PaperLang | null>(null); // null = follow the paper language
  const [printView, setPrintView] = useState(false); // hide teacher-only labels and buttons, exactly as it prints
  const [toast, setToast] = useState("");
  const [busy, setBusy] = useState<"" | "pdf" | "docx">("");
  const [stored, setSetup] = useState<PageSetup>(loadSetup);
  // language papers print in their own language only (English, or Urdu for the Urdu paper)
  // a subject with no Urdu text prints in English only (Class 11-12 science and Federal Board papers are English, as the boards set them)
  const noUrdu = !Object.keys(catalog.urdu ?? {}).length;
  const fixedLang = paper.layout === "lang" ? paper.printLang ?? "en" : noUrdu ? "en" : undefined;
  const setup = useMemo<PageSetup>(() => (fixedLang && stored.lang !== fixedLang ? { ...stored, lang: fixedLang } : stored), [stored, fixedLang]);
  const [fit, setFit] = useState<Fit>(NO_FIT);
  const [chooseSlot, setChooseSlot] = useState<Slot | null>(null); // which slot the "Choose a question" modal is open for

  useEffect(() => saveSchool(school), [school]);
  useEffect(() => saveSetup(stored), [stored]);
  // one page for the objective part and one for the subjective part: measure after every change
  useEffect(() => {
    let live = true;
    const t = setTimeout(async () => {
      const f = setup.fit ? await measureFit(setup) : NO_FIT;
      if (live) setFit((old) => (old.obj === f.obj && old.subj === f.subj && old.objFits === f.objFits && old.subjFits === f.subjFits ? old : f));
    }, 200);
    return () => { live = false; clearTimeout(t); };
  }, [paper, setup, set, showKey, school, printView]);
  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 3000);
    return () => clearTimeout(t);
  }, [toast]);

  const setS = (k: "school" | "testName" | "date") => (e: React.ChangeEvent<HTMLInputElement>) => setSchool((s) => ({ ...s, [k]: e.target.value }));
  const urdu = school.urduAuto ? toUrdu(school.school) : school.schoolUrdu;
  const titleUr = school.testUrAuto ? titleToUrdu(school.testName) : school.testNameUrdu;
  const printed: SchoolDetails = { ...school, schoolUrdu: urdu, testNameUrdu: titleUr };
  const swap = onSwap
    ? (key: string) => {
        if (!onSwap(key)) setToast("No other question from these topics is left to swap in.");
      }
    : undefined;

  const ur = makeUrdu(catalog.urdu);
  const baseName = `${subjectLabel}-class${paper.cls}-${(school.testName.trim() || "paper").replace(/[^a-z0-9]+/gi, "-").toLowerCase()}-set-${SET_NAMES[set].toLowerCase()}${fixedLang || setup.lang === "en" ? "" : `-${setup.lang === "ur" ? "urdu" : "english-urdu"}`}`;
  const print = () => {
    const msg = printPaper();
    if (msg) setToast(msg);
  };
  const save = async (kind: "pdf" | "docx") => {
    setBusy(kind);
    try {
      const blob = kind === "pdf"
        ? await paperPdf(setup)
        : await paperDocx({ paper, index: catalog.byId, school: printed, set, subjectLabel, showKey, keyLang: keyLang ?? setup.lang, showSet: true, setup, ur });
      setToast(await saveFile(`${baseName}.${kind}`, blob));
    } catch {
      setToast(`Couldn't make the ${kind === "pdf" ? "PDF" : "Word file"}. Please try again.`);
    } finally {
      setBusy("");
    }
  };
  const pick = <K extends keyof PageSetup>(k: K, v: PageSetup[K]) => setSetup((s) => ({ ...s, [k]: v }));
  // how much of this paper is ready in Urdu (for the teacher)
  const texts = paper.sections.flatMap((s) => s.slots.map((sl) => (sl.pick ? catalog.byId.get(sl.pick)?.q : undefined))).filter((t): t is string => !!t);
  const urReady = texts.filter((t) => ur(t)).length;

  return (
    <main className="builder">
      <form className="panel no-print" onSubmit={(e) => e.preventDefault()} autoComplete="off">
        <button type="button" className="link" onClick={onBack}>← {backLabel}</button>
        <h2>{title}</h2>
        <p className="sub">{subtitle}</p>
        {extra}
        {paper.layout !== "lang" && !noUrdu && <fieldset>
          <legend>Paper language</legend>
          <div className="seg three" role="group" aria-label="Paper language">
            {(Object.keys(LANG_LABEL) as PaperLang[]).map((l) => (
              <button key={l} type="button" aria-pressed={setup.lang === l} onClick={() => pick("lang", l)} className={l === "ur" ? "ur-btn" : undefined}>{LANG_LABEL[l]}</button>
            ))}
          </div>
          <p className="hint">
            {setup.lang === "en" ? "Questions in English." : setup.lang === "ur" ? "Whole paper in Urdu (Urdu medium)." : "Each question in English with Urdu under it, like the board paper."}
            {setup.lang !== "en" && <> Urdu ready for <b>{urReady} of {texts.length}</b> questions{urReady < texts.length ? "; the rest print in English for now." : "."}</>}
          </p>
        </fieldset>}
        {paper.layout !== "lang" && noUrdu && <fieldset>
          <legend>Paper language</legend>
          <p className="hint">English only. The board&apos;s own model paper for this subject is in English, so there is no Urdu version.</p>
        </fieldset>}
        <fieldset>
          <legend>School name &amp; paper heading</legend>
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
          <label htmlFor="test">Paper title (English)</label>
          <input id="test" type="text" placeholder="e.g. December Test 2026" value={school.testName} onChange={setS("testName")} />
          <label className="check"><input type="checkbox" checked={school.testEnOn} onChange={(e) => setSchool((s) => ({ ...s, testEnOn: e.target.checked }))} /> <span>Print the title in English</span></label>
          <label htmlFor="testur">Paper title (Urdu)</label>
          <input id="testur" type="text" dir="rtl" lang="ur" className="ur" placeholder="خود لکھا جائے گا" value={titleUr}
            onChange={(e) => setSchool((s) => ({ ...s, testUrAuto: false, testNameUrdu: e.target.value }))} />
          <label className="check"><input type="checkbox" checked={school.testUrOn} onChange={(e) => setSchool((s) => ({ ...s, testUrOn: e.target.checked }))} /> <span>Print the title in Urdu</span></label>
          <p className="hint">
            {school.testUrAuto ? "Urdu title written from the English one; tap it to correct." : "Your own Urdu title."}
            {!school.testUrAuto && <> <button type="button" className="link" onClick={() => setSchool((s) => ({ ...s, testUrAuto: true }))}>Write again from English</button></>}
            {" "}Untick either one to leave it out. The subject (<b>{subjectLabel}</b>) and class (<b>{paper.cls}th</b>) are added for you.
          </p>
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
          {showKey && paper.layout !== "lang" && !noUrdu && <div className="keylang">
            <span className="flabel">Answer key language</span>
            <div className="seg three" role="group" aria-label="Answer key language">
              {(Object.keys(LANG_LABEL) as PaperLang[]).map((l) => (
                <button key={l} type="button" aria-pressed={(keyLang ?? setup.lang) === l} onClick={() => setKeyLang(l)} className={l === "ur" ? "ur-btn" : undefined}>{LANG_LABEL[l]}</button>
              ))}
            </div>
            <p className="hint">Changes the MCQ answer letters (A B C D or الف ب ج د) and the key headings. Short and long model answers stay in the language we have them.</p>
          </div>}
        </fieldset>
        <fieldset>
          <legend>Page setup: paper size &amp; margins</legend>
          <span className="flabel">Paper size</span>
          <div className="seg three" role="group" aria-label="Paper size">
            {(Object.keys(SIZE_LABEL) as PageSize[]).map((v) => <button key={v} type="button" aria-pressed={setup.size === v} onClick={() => pick("size", v)}>{SIZE_LABEL[v]}</button>)}
          </div>
          <span className="flabel">Margins</span>
          <div className="seg three" role="group" aria-label="Margins">
            {(Object.keys(MARGIN_LABEL) as Margin[]).map((v) => <button key={v} type="button" aria-pressed={setup.margin === v} onClick={() => pick("margin", v)}>{MARGIN_LABEL[v]}</button>)}
          </div>
          <span className="flabel">Text size</span>
          <div className="seg three" role="group" aria-label="Text size">
            {(Object.keys(FONT_LABEL) as FontSize[]).map((v) => <button key={v} type="button" aria-pressed={setup.font === v} onClick={() => pick("font", v)}>{FONT_LABEL[v]}</button>)}
          </div>
          <label className="check"><input type="checkbox" checked={setup.fit} onChange={(e) => setSetup((s) => ({ ...s, fit: e.target.checked }))} /> <span>Objective on one page, subjective on one page</span></label>
          {setup.fit && (
            <p className="hint">
              {fit.obj === 1 && fit.subj === 1 ? "Both parts fit at the chosen text size." : `Text made smaller to fit: objective ${Math.round(fit.obj * 100)}%, subjective ${Math.round(fit.subj * 100)}%.`}
              {(!fit.objFits || !fit.subjFits) && <b> The {!fit.objFits ? "objective" : "subjective"} part still needs a second page; try narrow margins or fewer questions.</b>}
            </p>
          )}
          <p className="hint">Used for Print and PDF (Word keeps the chosen size). Saved on this device.</p>
        </fieldset>
      </form>

      <section className="desk" aria-label="Paper preview">
        <div className="bar no-print">
          <div className="total">{paper.totalMarks} marks{fullMarks && paper.totalMarks !== fullMarks ? <em className="short-of"> (full paper: {fullMarks})</em> : null}<span> · Paper {SET_NAMES[set]}</span></div>
          <div className="actions">
            {actions}
            {onNew && <button type="button" className="btn" onClick={() => { onNew(); setToast("Done: new questions picked."); }}>{newLabel}</button>}
            <button type="button" className="btn" onClick={() => save("docx")} disabled={!!busy}>{busy === "docx" ? "Making Word…" : "Save Word"}</button>
            <button type="button" className="btn" onClick={() => save("pdf")} disabled={!!busy}>{busy === "pdf" ? "Making PDF…" : "Save PDF"}</button>
            <button type="button" className="btn main" onClick={print} disabled={!!busy} title={printBlocked() ? "Printing is blocked in this preview; use Save PDF" : undefined}>Print</button>
          </div>
        </div>
        <div className="viewbar no-print">
          <div className="seg" role="group" aria-label="View">
            <button type="button" aria-pressed={!printView} onClick={() => setPrintView(false)}>Teacher view</button>
            <button type="button" aria-pressed={printView} onClick={() => setPrintView(true)}>Print view</button>
          </div>
          <span className="hint">{printView ? "Exactly what students get. No labels, no buttons." : "Yellow labels and Swap buttons are only for you. They never print."}</span>
        </div>
        <Distribution paper={paper} index={catalog.byId} unitWord={paper.layout === "lang" ? "Unit" : "Chapter"} />
        {notes && !printView && <div className="notes no-print">{notes}</div>}
        <style dangerouslySetInnerHTML={{ __html: printCss(setup) }} />
        <PaperView paper={paper} index={catalog.byId} school={printed} set={set} subjectLabel={subjectLabel} showKey={showKey}
          onSwap={printView ? undefined : swap} onRemove={printView ? undefined : onRemove} choicesFor={printView ? undefined : choicesFor} onChooseOpen={printView ? undefined : (sl) => setChooseSlot(sl)} tagFor={printView ? undefined : tagFor} lang={setup.lang} keyLang={keyLang ?? setup.lang} ur={ur} teacher={!printView}
          fit={setup.fit ? { obj: fit.obj, subj: fit.subj } : undefined} />
      </section>
      <div className={`toast${toast ? " on" : ""}`} role="status" aria-live="polite">{toast}</div>
      {chooseSlot && choicesFor && onChoose && (() => {
        const items = choicesFor(chooseSlot);
        const groups = new Map<number, QItem[]>();
        for (const q of items) { const k = q.ch ?? -1; groups.set(k, [...(groups.get(k) ?? []), q]); }
        const ordered = [...groups.entries()].sort((a, b) => a[0] - b[0]);
        const word = paper.layout === "lang" ? "Lesson" : "Chapter";
        const unitLabel = (ch: number) => (ch < 0 ? "Other" : ch === 0 ? "Grammar & Composition" : `${word} ${ch}`);
        const rtl = setup.lang === "ur";
        return (
          <div className="cmodal no-print" role="dialog" aria-modal="true" onClick={() => setChooseSlot(null)}>
            <div className="cmodal-box" onClick={(e) => e.stopPropagation()}>
              <div className="cmodal-head">
                <h3>Choose a question</h3>
                <button type="button" className="cmodal-x" onClick={() => setChooseSlot(null)} aria-label="Close">✕</button>
              </div>
              <p className="cmodal-hint">Grouped by lesson. Click the one you want for this question.</p>
              <div className="cmodal-list">
                {ordered.map(([ch, qs]) => (
                  <div key={ch} className="cmodal-grp">
                    <h4>{unitLabel(ch)} <span className="cmodal-n">{qs.length}</span></h4>
                    {qs.map((q) => (
                      <button key={q.id} type="button" className={`cmodal-opt${q.id === chooseSlot.pick ? " on" : ""}`}
                        onClick={() => { onChoose(chooseSlot.key, q.id); setChooseSlot(null); }}>
                        {rtl ? <bdi dir="rtl">{q.q}</bdi> : q.q}
                      </button>
                    ))}
                  </div>
                ))}
              </div>
            </div>
          </div>
        );
      })()}
    </main>
  );
}
