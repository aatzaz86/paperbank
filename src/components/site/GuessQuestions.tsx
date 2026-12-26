"use client";

import { useRef, useState, type ReactNode } from "react";
import type { ImportantQ } from "@/lib/seoPapers";
import { splitLtr } from "@/lib/paperLang";
import { elementToPdf } from "@/lib/exportFiles";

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

export function GuessQuestions({
  mcq,
  short,
  long,
  title,
  fileName,
  shareText,
}: {
  mcq: ImportantQ[];
  short: ImportantQ[];
  long: ImportantQ[];
  title: string;
  fileName: string;
  shareText: string;
}) {
  const hasUrdu = [...mcq, ...short, ...long].some((i) => i.qUr);
  const [lang, setLang] = useState<Lang>("en");
  const [busy, setBusy] = useState<"" | "pdf" | "share">("");
  const ref = useRef<HTMLDivElement>(null);

  const makeBlob = async () => {
    const wrap = document.createElement("div");
    wrap.className = "guess-pdf";
    const h = document.createElement("h1");
    h.textContent = title;
    wrap.appendChild(h);
    wrap.appendChild(ref.current!.cloneNode(true));
    return elementToPdf(wrap);
  };

  const saveBlob = (blob: Blob) => {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = fileName;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
  };

  const savePdf = async () => {
    if (busy || !ref.current) return;
    setBusy("pdf");
    try {
      saveBlob(await makeBlob());
    } catch {
      window.print();
    } finally {
      setBusy("");
    }
  };

  const share = async () => {
    if (busy || !ref.current) return;
    setBusy("share");
    const url = typeof window !== "undefined" ? window.location.href : "";
    try {
      const blob = await makeBlob();
      const file = new File([blob], fileName, { type: "application/pdf" });
      const nav = navigator as Navigator & { canShare?: (d: ShareData) => boolean; share?: (d: ShareData) => Promise<void> };
      if (nav.canShare && nav.canShare({ files: [file] }) && nav.share) {
        await nav.share({ files: [file], title, text: `${shareText} — ${url}` });
        return;
      }
      saveBlob(blob);
      window.open(`https://wa.me/?text=${encodeURIComponent(`${shareText} — ${url}`)}`, "_blank", "noopener");
    } catch {
      window.open(`https://wa.me/?text=${encodeURIComponent(`${shareText} — ${url}`)}`, "_blank", "noopener");
    } finally {
      setBusy("");
    }
  };

  const section = (title: string, list: ImportantQ[]) =>
    list.length > 0 ? (
      <>
        <h2>{title}</h2>
        <ol className="iq-list">{list.map((it, i) => <Q key={i} it={it} lang={lang} />)}</ol>
      </>
    ) : null;

  return (
    <div>
      <div className="iq-actions no-print">
        <button type="button" className="btn-primary" onClick={savePdf} disabled={!!busy}>{busy === "pdf" ? "… PDF" : "⬇ Save PDF"}</button>
        <button type="button" className="btn-secondary iq-print" onClick={() => window.print()}>🖨️ Print</button>
        <button type="button" className="wa-btn" onClick={share} disabled={!!busy}><span className="wa-ico" aria-hidden>✆</span> {busy === "share" ? "… PDF" : "Share on WhatsApp"}</button>
      </div>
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
      <div ref={ref}>
        {section("Most Important MCQs", mcq)}
        {section("Most Important Short Questions", short)}
        {section("Most Important Long Questions", long)}
      </div>
    </div>
  );
}
