import type { BoardPattern, McqOrShortSection, LongSection, TaskSection, EnglishTaskSection } from "@/lib/types";

/** Renders one subject's 2027 pairing scheme (marks, time, which chapters each question comes from)
 *  straight from the board pattern data — no hand-typed numbers. */
export function PairingScheme({ pattern }: { pattern: BoardPattern }) {
  const chName = (n: number) => pattern.chapters.find((c) => c.no === n)?.name ?? `Chapter ${n}`;
  const chList = (nos: number[]) => nos.map((n) => `${n}. ${chName(n)}`).join(" · ");

  const sections = pattern.sections;
  const mcq = sections.filter((s): s is McqOrShortSection => s.type === "mcq");
  const shorts = sections.filter((s): s is McqOrShortSection => s.type === "short");
  const longs = sections.filter((s): s is LongSection => s.type === "long");
  const tasks = sections.filter(
    (s): s is TaskSection | EnglishTaskSection => s.type === "task" || s.type === "english_task",
  );

  // Group long questions by their choice group ("attempt any 2 of Q5–Q7").
  const groups = pattern.choice_groups ?? {};
  const longInGroup = new Set<string>();
  Object.values(groups).forEach((g) => g.of.forEach((id) => longInGroup.add(id)));
  const loneLongs = longs.filter((l) => !longInGroup.has(l.id));

  return (
    <div className="pair">
      <p className="pair-facts">
        <b>{pattern.total} marks</b> · Objective {pattern.time.objective_min} min + Subjective{" "}
        {pattern.time.subjective_min} min
      </p>

      {mcq.map((s) => {
        const total = Object.values(s.from_chapters).reduce((a, b) => a + b, 0) || s.given;
        return (
          <div key={s.id} className="pair-block">
            <h4>Objective: {total} MCQs ({s.marks_each} mark each, attempt all)</h4>
            <table className="ptable">
              <thead>
                <tr><th>Chapter</th><th className="num">MCQs</th></tr>
              </thead>
              <tbody>
                {Object.entries(s.from_chapters)
                  .sort((a, b) => Number(a[0]) - Number(b[0]))
                  .map(([ch, n]) => (
                    <tr key={ch}><td>{ch}. {chName(Number(ch))}</td><td className="num">{n}</td></tr>
                  ))}
              </tbody>
            </table>
          </div>
        );
      })}

      {shorts.length > 0 && (
        <div className="pair-block">
          <h4>Short Questions</h4>
          <table className="ptable">
            <thead>
              <tr><th>Question</th><th className="num">Attempt</th><th>From chapters</th></tr>
            </thead>
            <tbody>
              {shorts.map((s, i) => (
                <tr key={s.id}>
                  <td>Q{i + 2}</td>
                  <td className="num">any {s.attempt} of {s.given} ({s.marks_each} each)</td>
                  <td>{chList(Object.keys(s.from_chapters).map(Number))}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {longs.length > 0 && (
        <div className="pair-block">
          <h4>Long Questions</h4>
          {Object.entries(groups).map(([name, g]) => {
            const members = longs.filter((l) => g.of.includes(l.id));
            if (!members.length) return null;
            return (
              <div key={name}>
                <p className="pair-note">Attempt any {g.attempt} of {g.of.join(", ")}.</p>
                <table className="ptable">
                  <thead>
                    <tr><th>Question</th><th>Part</th><th className="num">Marks</th><th>From chapters</th></tr>
                  </thead>
                  <tbody>
                    {members.map((l) =>
                      l.parts.map((p, j) => (
                        <tr key={l.id + p.label}>
                          {j === 0 && <td rowSpan={l.parts.length}>{l.id}</td>}
                          <td>({p.label})</td>
                          <td className="num">{p.marks}</td>
                          <td>{chList(p.chapters)}</td>
                        </tr>
                      )),
                    )}
                  </tbody>
                </table>
              </div>
            );
          })}
          {loneLongs.length > 0 && (
            <table className="ptable">
              <thead>
                <tr><th>Question</th><th>Part</th><th className="num">Marks</th><th>From chapters</th></tr>
              </thead>
              <tbody>
                {loneLongs.map((l) =>
                  l.parts.map((p, j) => (
                    <tr key={l.id + p.label}>
                      {j === 0 && <td rowSpan={l.parts.length}>{l.id}</td>}
                      <td>({p.label})</td>
                      <td className="num">{p.marks}</td>
                      <td>{chList(p.chapters)}</td>
                    </tr>
                  )),
                )}
              </tbody>
            </table>
          )}
        </div>
      )}

      {mcq.length === 0 && shorts.length === 0 && longs.length === 0 && tasks.length > 0 && (
        <div className="pair-block">
          <h4>Paper structure</h4>
          <table className="ptable">
            <thead>
              <tr><th>Part</th><th className="num">Attempt</th><th className="num">Marks</th></tr>
            </thead>
            <tbody>
              {tasks.map((t) => (
                <tr key={t.id}>
                  <td>{"title" in t ? t.title || t.label : t.task}</td>
                  <td className="num">any {t.attempt} of {t.given}</td>
                  <td className="num">{"marks_each" in t ? t.marks_each : t.marks}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="pair-note">This is a language or task paper. Open the generator for the full breakdown.</p>
        </div>
      )}

      {pattern.notes && <p className="pair-note">{pattern.notes}</p>}
    </div>
  );
}
