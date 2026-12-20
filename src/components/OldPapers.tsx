"use client";
// Old board papers: browse by year, and see the most repeated questions.
import { useState } from "react";
import type { Catalog } from "@/lib/catalog";
import { mostRepeated, NOT_2027, paperLabel, yearsLabel } from "@/lib/catalog";
import type { QuestionType } from "@/lib/types";

interface Props {
  catalog: Catalog;
  bookLabel: string;
  onOpen: (paperId: string) => void;
  onRemix: (paperId: string) => void;
  onMakePaper?: () => void;
}

const TYPES: { type: QuestionType; label: string }[] = [
  { type: "mcq", label: "MCQs" },
  { type: "short", label: "Short questions" },
  { type: "long", label: "Long questions" },
];

export function OldPapers({ catalog, bookLabel, onOpen, onRemix, onMakePaper }: Props) {
  const [tab, setTab] = useState<"papers" | "repeated">("papers");
  const [type, setType] = useState<QuestionType>("short");
  const [all, setAll] = useState(false);
  const years = [...new Set(catalog.oldPapers.map((p) => p.year))];
  const boards = new Set(catalog.oldPapers.map((p) => p.board)).size;
  const rep = mostRepeated(catalog, type, all);

  return (
    <main className="step">
      <div className="stephead">
        <h2>Old board papers</h2>
        <p>
          Annual papers {yearsLabel(catalog.oldPapers).replace("–", " to ")} ({[...new Set(catalog.oldPapers.map((p) => p.board.replace("BISE ", "")))].join(" and ")} {boards === 1 ? "board" : "boards"}).{" "}
          {years.length === 1
            ? `The ${bookLabel} book changed completely in 2025-26, so only the papers set on the new book are here. Topics removed for 2027 are marked “${NOT_2027}”.`
            : `They follow the old ${bookLabel} book, so questions outside the 2027 syllabus are marked “${NOT_2027}”.`}{" "}
          Open a paper to print it as it was, or remix it into a new paper with the same pattern.
        </p>
      </div>
      <div className="tabs" role="tablist">
        <button type="button" role="tab" aria-selected={tab === "papers"} onClick={() => setTab("papers")}>Papers by year</button>
        <button type="button" role="tab" aria-selected={tab === "repeated"} onClick={() => setTab("repeated")}>Most repeated questions</button>
      </div>

      {tab === "papers" ? (
        <div className="years">
          {years.map((y) => (
            <section key={y}>
              <h3>{y}</h3>
              <div className="cards">
                {catalog.oldPapers.filter((p) => p.year === y).map((p) => {
                  const cur = p.items.filter((i) => i.st === "cur").length;
                  return (
                    <div key={p.id} className="card two">
                      <span className="cname">{p.group === "I" ? "Group I" : "Group II"}</span>
                      <span className="cmeta">{p.board} · {p.items.length} questions · {cur} in 2027 syllabus</span>
                      <span className="cbtns">
                        <button type="button" className="btn" onClick={() => onOpen(p.id)}>Open paper</button>
                        <button type="button" className="btn" onClick={() => onRemix(p.id)}>Remix</button>
                      </span>
                    </div>
                  );
                })}
              </div>
            </section>
          ))}
        </div>
      ) : (
        <>
          {onMakePaper && (
            <div
              style={{
                display: "flex", alignItems: "center", justifyContent: "space-between", gap: "16px",
                flexWrap: "wrap", margin: "0 0 18px", padding: "16px 18px",
                border: "1px solid var(--line)", borderRadius: "14px", background: "var(--panel, #fff)",
              }}
            >
              <span style={{ fontSize: "15px", lineHeight: 1.4 }}>
                <b>Make a paper from the most repeated questions</b>
                <br />
                <span style={{ color: "var(--muted)" }}>
                  Auto-builds a full board-pattern paper using past board questions, most repeated first — like a guess paper. You can then swap any question or download it.
                </span>
              </span>
              <button
                type="button"
                onClick={onMakePaper}
                style={{
                  background: "#F2C94C", color: "#0B1410", border: 0, fontWeight: 700,
                  padding: "14px 26px", borderRadius: "999px", fontSize: "16px", cursor: "pointer",
                  boxShadow: "0 8px 22px -8px rgba(242,201,76,.75)", whiteSpace: "nowrap",
                }}
              >
                Make paper →
              </button>
            </div>
          )}
          <div className="toolbar">
            <div className="chips" role="group" aria-label="Question type">
              {TYPES.filter((t) => catalog.items.some((i) => i.source === "board" && i.type === t.type)).map((t) => (
                <button key={t.type} type="button" aria-pressed={type === t.type} onClick={() => setType(t.type)}>{t.label}</button>
              ))}
            </div>
            <label className="check"><input type="checkbox" checked={all} onChange={(e) => setAll(e.target.checked)} /> <span>Include old-syllabus questions</span></label>
          </div>
          {rep.length === 0 ? (
            <p className="empty">No repeated questions of this type yet.</p>
          ) : (
            <ol className="replist">
              {rep.map((i) => (
                <li key={i.id}>
                  <span className="times">{i.asked}×</span>
                  <span className="qbody">
                    <span className="qtext" dir="auto">{i.q || i.o?.join(" / ")}</span>
                    <span className="qmeta">
                      {i.ch != null && (i.ch > 0 || catalog.topics[0]) ? <span>{i.ch ? `Ch ${i.ch} · ` : ""}{(() => { const t = catalog.topics[i.ch!]?.find((x) => x.sec === i.sec); return `${t?.label ?? i.sec} ${t?.name ?? ""}`; })()}</span> : <span>Old book only</span>}
                      {i.st !== "cur" && <span className="not27">{NOT_2027}</span>}
                      <span>{i.papers!.map(paperLabel).join(", ")}</span>
                    </span>
                  </span>
                </li>
              ))}
            </ol>
          )}
          <p className="hint">Repeats are counted by topic: the same question asked with slightly different wording counts once per paper. The text shown is from the latest paper.</p>
        </>
      )}
    </main>
  );
}
