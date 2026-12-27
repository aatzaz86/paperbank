import { examDatesFor, EXAM_DATES_CHECKED } from "@/lib/examDates";

/** Small box with the 2027 annual exam dates for a board (and class), each with its source. */
export function ExamDates({ board, boardName, cls }: { board: string; boardName: string; cls?: number }) {
  const dates = examDatesFor(board, cls);
  if (!dates.length) return null;
  const sources = [...new Map(dates.map((d) => [d.source.url, d.source])).values()];
  return (
    <aside className="exam-dates" aria-label={`${boardName} 2027 exam dates`}>
      <h2>{boardName}: 2027 annual exam dates</h2>
      <ul>
        {dates.map((d, i) => (
          <li key={d.label} className={i === 0 && cls != null ? "own" : ""}>
            <span className="ed-what">{d.label}</span>
            <span className="ed-when">
              starts <b>{d.date}</b>
              {d.note && <span className="ed-note"> ({d.note})</span>}
            </span>
          </li>
        ))}
      </ul>
      <p className="ed-src">
        Checked on {EXAM_DATES_CHECKED}. Source:{" "}
        {sources.map((s, i) => (
          <span key={s.url}>
            {i > 0 && ", "}
            <a href={s.url} target="_blank" rel="nofollow noopener noreferrer">{s.name}</a>
          </span>
        ))}
        . The board&apos;s own date sheet is final.
      </p>
    </aside>
  );
}
