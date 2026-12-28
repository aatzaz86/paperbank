"use client";
// "How this paper is divided": objective / short / long questions, marks and the chapters each question comes from,
// shown above the paper (never printed) so a teacher can check it against the board pairing scheme.
import type { Paper, PaperSection, QItem } from "@/lib/types";

const chList = (chs: number[]) => {
  const n = new Map<number, number>();
  for (const c of chs) n.set(c, (n.get(c) ?? 0) + 1);
  return [...n.entries()].sort((a, b) => a[0] - b[0]).map(([c, k]) => (c === 0 ? `grammar/composition${k > 1 ? ` ×${k}` : ""}` : `ch ${c}${k > 1 ? ` ×${k}` : ""}`)).join(", ");
};

export function Distribution({ paper, index, unitWord = "Chapter" }: { paper: Paper; index: Map<string, QItem>; unitWord?: string }) {
  const chOf = (s: PaperSection) => s.slots.map((sl) => (sl.pick ? index.get(sl.pick)?.ch ?? sl.ch : sl.ch) ?? 0);
  const obj = paper.sections.filter((s) => s.part === "objective");
  const subj = paper.sections.filter((s) => s.part === "subjective");
  const longs = subj.filter((s) => s.type === "long");
  const others = subj.filter((s) => s.type !== "long");
  const objMarks = obj.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const otherMarks = others.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const longEach = longs[0]?.marksEach ?? 0;
  // long blocks with their own marks (Balochistan Class 10 physics: any 3 at 5 marks, then any 3 numericals at 4)
  const blocks = [...new Set(longs.map((s) => `${s.instruction}|${s.marksEach}`))].map((k) => {
    const secs = longs.filter((s) => `${s.instruction}|${s.marksEach}` === k);
    const n = Number(/any (\d+)/i.exec(secs[0].instruction)?.[1] ?? 0);
    return { secs, each: secs[0].marksEach, attempt: n };
  });
  const mixed = new Set(longs.map((s) => s.marksEach)).size > 1 && blocks.every((b) => b.attempt > 0);
  const longAttempt = mixed ? blocks.reduce((n, b) => n + b.attempt, 0) : longEach ? Math.round((paper.totalMarks - objMarks - otherMarks) / longEach) : 0;
  const longMarks = mixed ? blocks.reduce((n, b) => n + b.attempt * b.each, 0) : longAttempt * longEach;
  const shortMarks = others.filter((s) => s.type === "short").reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const lang = paper.layout === "lang";
  const name = (s: PaperSection) => (lang ? s.label ?? s.id : s.id);
  const kind = (s: PaperSection) => lang ? (s.title || "").replace(/[:.]$/, "").slice(0, 70) || (s.type === "mcq" ? "MCQs" : s.slots[0]?.kind === "srq" ? "Short response question (choice of 2)" : s.slots[0]?.kind === "erq" ? "Extended response question (choice of 2)" : "Task") : s.type === "mcq" ? "MCQs" : s.type === "short" ? "Short questions" : "Long question";
  const row = (s: PaperSection) => (
    <tr key={s.id}>
      <td>{name(s)}</td>
      <td>{kind(s)}</td>
      <td>{s.given === s.attempt ? `${s.given}` : `${s.attempt} of ${s.given}`}</td>
      <td>{s.marksEach}</td>
      <td>{s.attempt * s.marksEach}</td>
      <td>{chList(chOf(s))}</td>
    </tr>
  );
  return (
    <details className="dist no-print" open>
      <summary>
        <b>Paper plan: {paper.totalMarks} marks</b>
        {" — "}Objective {objMarks}
        {lang ? <> · Subjective {paper.totalMarks - objMarks}</> : <> · Short {shortMarks}{longs.length ? <> · Long {longMarks} ({mixed ? blocks.map((b) => `${b.attempt} of ${b.secs.length} × ${b.each}`).join(" + ") : `${longAttempt} of ${longs.length} × ${longEach}`})</> : null}</>}
        {" · "}Time {paper.time.objective_min} + {paper.time.subjective_min} min
      </summary>
      <table>
        <thead><tr><th>Q</th><th>Type</th><th>Attempt</th><th>Marks each</th><th>Marks</th><th>{unitWord}s the questions come from</th></tr></thead>
        <tbody>
          {obj.map(row)}
          {others.map(row)}
          {mixed && blocks.map((b) => (
            <tr key={b.secs[0].id}>
              <td>{b.secs.map((s) => s.id).join(", ")}</td>
              <td>Long questions</td>
              <td>{b.attempt} of {b.secs.length}</td>
              <td>{b.each}</td>
              <td>{b.attempt * b.each}</td>
              <td>{b.secs.map((s) => `${s.id}: ${chList(chOf(s)).replace(/ ×\d+/g, "")}`).join(" · ")}</td>
            </tr>
          ))}
          {!mixed && longs.length > 0 && (
            <tr>
              <td>{longs.map((s) => s.id).join(", ")}</td>
              <td>Long questions</td>
              <td>{longAttempt} of {longs.length}</td>
              <td>{longEach}</td>
              <td>{longMarks}</td>
              <td>{longs.map((s) => `${s.id}: ${chList(chOf(s)).replace(/ ×\d+/g, "")}`).join(" · ")}</td>
            </tr>
          )}
        </tbody>
      </table>
    </details>
  );
}
