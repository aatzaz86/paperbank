"use client";
import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { BOARDS, boardInfo, getPattern, listSubjects } from "@/lib/bank";
import { buildQuiz, quizAvailable, type QuizQuestion } from "@/lib/quiz";
import { getBest, getRecent, fmtClock } from "@/lib/quizStore";
import { Quiz } from "./Quiz";

const COUNTS = [10, 20, 30];
const SEC_PER_Q = 45; // timed mode: 45 seconds per question

export function QuizApp() {
  const all = useMemo(() => listSubjects().filter((s) => s.available), []);
  const [board, setBoard] = useState<string | null>(null);
  const [cls, setCls] = useState<number | null>(null);
  const [subject, setSubject] = useState<string | null>(null);
  const [chapters, setChapters] = useState<number[]>([]);
  const [count, setCount] = useState(15);
  const [timed, setTimed] = useState(false);
  const [quiz, setQuiz] = useState<QuizQuestion[] | null>(null);
  const [mounted, setMounted] = useState(false);

  // eslint-disable-next-line react-hooks/set-state-in-effect
  useEffect(() => setMounted(true), []);

  // Deep link: /online-test?board=punjab&cls=9&subject=physics
  useEffect(() => {
    if (typeof window === "undefined") return;
    const q = new URLSearchParams(window.location.search);
    const qb = q.get("board"), qc = q.get("cls"), qs = q.get("subject");
    /* eslint-disable react-hooks/set-state-in-effect */
    if (qb && BOARDS.some((b) => b.id === qb)) setBoard(qb);
    if (qc) setCls(Number(qc));
    if (qs) setSubject(qs);
    /* eslint-enable react-hooks/set-state-in-effect */
  }, []);

  const key = board && cls && subject ? `${board}-${cls}-${subject}` : null;
  const entry = key ? all.find((s) => s.key === key) : null;
  const pattern = entry ? getPattern(subject!, cls!, board!) : null;
  const liveChapters = (pattern?.chapters ?? []).filter((c) => !c.excluded);
  const available = key && entry ? quizAvailable(key, chapters.length ? chapters : null) : 0;
  const maxCount = Math.min(available, 50);
  const realCount = Math.min(count, maxCount);

  const classesOf = (b: string) => [...new Set(all.filter((s) => s.board === b).map((s) => s.cls))].sort((a, z) => a - z);
  const subjectsOf = (b: string, c: number) => all.filter((s) => s.board === b && s.cls === c);

  function start() {
    if (!key) return;
    const qz = buildQuiz(key, chapters.length ? chapters : null, realCount);
    if (qz.length) setQuiz(qz);
  }

  if (quiz) {
    const bi = boardInfo(board!);
    return (
      <div className="quiz-wrap">
        <Quiz
          questions={quiz}
          title={`${bi.name} ${cls}th Class ${entry?.label ?? ""} — Online Test`}
          subjectKey={key!}
          timedTotal={timed ? quiz.length * SEC_PER_Q : undefined}
          onRestart={() => setQuiz(null)}
        />
      </div>
    );
  }

  const best = mounted && key ? getBest(key) : null;
  const recent = mounted ? getRecent() : [];

  return (
    <div className="quiz-wrap">
      <div className="quiz-setup">
        <h1>Online Test</h1>
        <p className="quiz-intro">
          Free MCQ practice tests for Punjab, Federal and Sindh boards. Pick your subject, answer the questions, and get
          your score instantly with the correct answers.
        </p>

        {/* Board */}
        <div className="quiz-field">
          <label>Board</label>
          <div className="quiz-chips">
            {BOARDS.filter((b) => all.some((s) => s.board === b.id)).map((b) => (
              <button
                key={b.id}
                className={`quiz-chip ${board === b.id ? "on" : ""}`}
                onClick={() => {
                  setBoard(b.id);
                  setCls(null);
                  setSubject(null);
                  setChapters([]);
                }}
              >
                {b.name}
              </button>
            ))}
          </div>
        </div>

        {/* Class */}
        {board && (
          <div className="quiz-field">
            <label>Class</label>
            <div className="quiz-chips">
              {classesOf(board).map((c) => (
                <button
                  key={c}
                  className={`quiz-chip ${cls === c ? "on" : ""}`}
                  onClick={() => {
                    setCls(c);
                    setSubject(null);
                    setChapters([]);
                  }}
                >
                  {c}th Class
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Subject */}
        {board && cls && (
          <div className="quiz-field">
            <label>Subject</label>
            <div className="quiz-chips">
              {subjectsOf(board, cls).map((s) => (
                <button
                  key={s.key}
                  className={`quiz-chip ${subject === s.subject ? "on" : ""}`}
                  onClick={() => {
                    setSubject(s.subject);
                    setChapters([]);
                  }}
                >
                  {s.label}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Chapters (optional) */}
        {key && liveChapters.length > 0 && (
          <div className="quiz-field">
            <label>Chapters (optional — leave empty for whole book)</label>
            <div className="quiz-chips">
              {liveChapters.map((c) => (
                <button
                  key={c.no}
                  className={`quiz-chip sm ${chapters.includes(c.no) ? "on" : ""}`}
                  onClick={() =>
                    setChapters((cs) => (cs.includes(c.no) ? cs.filter((x) => x !== c.no) : [...cs, c.no]))
                  }
                >
                  {c.no}. {c.name}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Count + start */}
        {key && (
          <div className="quiz-field">
            <label>Number of questions</label>
            <div className="quiz-chips">
              {COUNTS.filter((n) => n <= maxCount).map((n) => (
                <button key={n} className={`quiz-chip ${count === n ? "on" : ""}`} onClick={() => setCount(n)}>
                  {n}
                </button>
              ))}
              {maxCount > 0 && (
                <button className={`quiz-chip ${count >= maxCount ? "on" : ""}`} onClick={() => setCount(maxCount)}>
                  All ({maxCount})
                </button>
              )}
            </div>
            <p className="quiz-avail">{available} questions available</p>
          </div>
        )}

        {/* Timed mode */}
        {key && (
          <div className="quiz-field">
            <label>Mode</label>
            <div className="quiz-chips">
              <button className={`quiz-chip ${!timed ? "on" : ""}`} onClick={() => setTimed(false)}>
                Practice (no timer)
              </button>
              <button className={`quiz-chip ${timed ? "on" : ""}`} onClick={() => setTimed(true)}>
                ⏱ Timed ({SEC_PER_Q}s / question)
              </button>
            </div>
          </div>
        )}

        {key && best && (
          <p className="quiz-best-badge">
            🏆 Your best for this subject: <b>{best.score}/{best.total}</b> ({best.pct}%)
          </p>
        )}

        {key && (
          <button className="quiz-btn primary lg" onClick={start} disabled={realCount < 1}>
            Start {timed ? "Timed " : ""}Test ({realCount} questions) →
          </button>
        )}

        {/* Personal leaderboard */}
        {recent.length > 0 && (
          <div className="quiz-recent">
            <h2>Your recent tests</h2>
            <div className="quiz-recent-list">
              {recent.map((r, i) => (
                <div key={i} className="quiz-recent-row">
                  <span className="quiz-recent-label">{r.label.replace(" — Online Test", "")}</span>
                  <span className="quiz-recent-score">
                    {r.score}/{r.total} · {r.pct}% · {fmtClock(r.seconds)}
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}

        {!key && (
          <p className="quiz-hint">
            Looking for a full paper instead?{" "}
            <Link href="/generator" className="quiz-link">
              Use the Paper Generator →
            </Link>
          </p>
        )}
      </div>
    </div>
  );
}
