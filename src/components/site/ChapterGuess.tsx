"use client";

import { useRef, useState } from "react";
import { elementToPdf } from "@/lib/exportFiles";

interface SQ { q: string; ans?: string }
interface MCQ { q: string; options?: string[]; answer?: number }

/** Download this chapter's guess/important questions as a PDF, and share it on WhatsApp. */
export function ChapterGuess({
  title,
  subtitle,
  topics,
  shortQs,
  mcqs,
  fileName,
}: {
  title: string;
  subtitle: string;
  topics: string[];
  shortQs: SQ[];
  mcqs: MCQ[];
  fileName: string;
}) {
  const ref = useRef<HTMLDivElement>(null);
  const [busy, setBusy] = useState<"" | "pdf" | "share">("");

  const makeBlob = async () => elementToPdf(ref.current as HTMLElement);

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

  const download = async () => {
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
      // On phones, share the actual PDF straight into WhatsApp.
      if (nav.canShare && nav.canShare({ files: [file] }) && nav.share) {
        await nav.share({ files: [file], title, text: `${title} — ${url}` });
        return;
      }
      // On desktop a file can't be attached to WhatsApp Web, so save the PDF and open WhatsApp with the link.
      saveBlob(blob);
      window.open(`https://wa.me/?text=${encodeURIComponent(`${title} — ${url}`)}`, "_blank", "noopener");
    } catch {
      window.open(`https://wa.me/?text=${encodeURIComponent(url)}`, "_blank", "noopener");
    } finally {
      setBusy("");
    }
  };

  return (
    <div className="guess-actions no-print">
      <button type="button" className="btn-primary" onClick={download} disabled={!!busy}>
        {busy === "pdf" ? "… PDF" : "⬇ Download Guess Questions PDF"}
      </button>
      <button type="button" className="wa-btn" onClick={share} disabled={!!busy}>
        <span className="wa-ico" aria-hidden>✆</span> {busy === "share" ? "… PDF" : "Share on WhatsApp"}
      </button>

      {/* Hidden printable guess paper (rendered into the PDF) */}
      <div style={{ position: "fixed", left: -20000, top: 0 }} aria-hidden>
        <div ref={ref} className="guess-pdf">
          <h1>{title}</h1>
          <p className="gp-sub">{subtitle}</p>
          {topics.length > 0 && (
            <p className="gp-topics"><b>Topics:</b> {topics.join("  •  ")}</p>
          )}
          {shortQs.length > 0 && (
            <>
              <h2>Important Short Questions</h2>
              <ol className="gp-list">
                {shortQs.map((q, i) => (
                  <li key={i}>
                    <p className="gp-q">{q.q}</p>
                    {q.ans && <p className="gp-a">{q.ans}</p>}
                  </li>
                ))}
              </ol>
            </>
          )}
          {mcqs.length > 0 && (
            <>
              <h2>Multiple Choice Questions</h2>
              <ol className="gp-list">
                {mcqs.map((q, i) => (
                  <li key={i}>
                    <p className="gp-q">{q.q}</p>
                    <ul className="gp-opts">
                      {q.options?.map((o, j) => (
                        <li key={j} className={j === q.answer ? "correct" : ""}>{String.fromCharCode(65 + j)}. {o}</li>
                      ))}
                    </ul>
                  </li>
                ))}
              </ol>
            </>
          )}
          <p className="gp-foot">PaperBank.pk — board-pattern papers &amp; free online tests for every Pakistani board. Make a full chapter paper in seconds.</p>
        </div>
      </div>
    </div>
  );
}
