"use client";

import { useState, type ReactNode } from "react";
import type { ImportantQ } from "@/lib/seoPapers";
import { splitLtr } from "@/lib/paperLang";

const LETTERS = ["A", "B", "C", "D", "E", "F"];

type Lang = "en" | "ur" | "both";

function renderEn(t: string): ReactNode {
  return t.replace(/```/g, "").split(/(\*\*[^*]+\*\*)/g).map((p, i) =>
    p.startsWith("**") && p.endsWith("**") ? <b key={i}>{p.slice(2, -2)}</b> : <span key={i}>{p}</span>,
  );
}

function renderUr(t: string): ReactNode {
  const clean = t.replace(/```/g, "").replace(/\*\*/g, "");
  return (
    <span dir="rtl" className="iq-ur">
      {splitLtr(clean).map((p, i) => (p.ltr ? <span key={i} dir="ltr" className="iq-ltr">{p.t}</span> : <span key={i}>{p.t}</span>))}
    </span>
  );
}

function Q({ it, lang }: { it: ImportantQ; lang: Lang }) {
  const showEn = lang === "en" || lang === "both" || !it.qUr;
  const showUr = (lang === "ur" || lang === "both") && !!it.qUr;
  return (
    <li className="iq">
      <div className="iq-q">
        {showEn && <div className="iq-qen">{renderEn(it.q)}{it.asked >= 2 && <span className="iq-badge">asked {it.asked}×</span>}</div>}
        {showUr && <div className="iq-qur">{renderUr(it.qUr as string)}{!showEn && it.asked >= 2 && <span className="iq-badge">asked {it.asked}×</span>}</div>}
      </div>
      {it.options && (
        <div className="iq-opts">
          {it.options.map((o, oi) => {
            const our = it.optionsUr?.[oi];
            return (
              <span key={oi} className={`iq-opt ${oi === it.answer ? "right" : ""}`}>
                {LETTERS[oi]}. {showUr && our ? renderUr(our) : o}
              </span>
            );
          })}
        </div>
      )}
    </li>
  );
}

export function GuessQuestions({ mcq, short, long }: { mcq: ImportantQ[]; short: ImportantQ[]; long: ImportantQ[] }) {
  const hasUrdu = [...mcq, ...short, ...long].some((i) => i.qUr);
  const [lang, setLang] = useState<Lang>("en");

  const section = (title: string, list: ImportantQ[]) =>
    list.length > 0 ? (
      <>
        <h2>{title}</h2>
        <ol className="iq-list">{list.map((it, i) => <Q key={i} it={it} lang={lang} />)}</ol>
      </>
    ) : null;

  return (
    <div>
      {hasUrdu && (
        <div className="iq-langbar no-print">
          <span className="iq-langlbl">Language:</span>
          <div className="iq-langbtns">
            {([["en", "English"], ["ur", "اردو"], ["both", "Both"]] as [Lang, string][]).map(([v, t]) => (
              <button key={v} type="button" className={`iq-langbtn ${lang === v ? "on" : ""}`} onClick={() => setLang(v)}>{t}</button>
            ))}
          </div>
        </div>
      )}
      {section("Most Important MCQs", mcq)}
      {section("Most Important Short Questions", short)}
      {section("Most Important Long Questions", long)}
    </div>
  );
}
