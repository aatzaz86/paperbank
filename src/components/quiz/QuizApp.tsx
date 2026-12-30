"use client";
import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { BOARDS, boardInfo, getPattern, listSubjects } from "@/lib/bank";
import { buildQuiz, quizAvailable, buildDailyChallenge, todayKey, quizHasUrdu, type QuizQuestion, type QuizLang } from "@/lib/quiz";
import { getBest, getRecent, fmtClock } from "@/lib/quizStore";
import type { Difficulty } from "@/lib/types";
import { Quiz } from "./Quiz";

const COUNTS = [10, 20, 30];
const SEC_PER_Q = 45; // timed mode: 45 seconds per question
const DIFFS: { id: Difficulty | null; label: string }[] = [
  { id: null, label: "All" },
  { id: "easy", label: "Easy" },
  { id: "medium", label: "Medium" },
  { id: "hard", label: "Hard" },
];
const LANGS: { id: QuizLang; label: string }[] = [
  { id: "en", label: "English" },
  { id: "ur", label: "اردو" },
  { id: "both", label: "Both" },
];

export function QuizApp({ embedded = false }: { embedded?: boolean }) {
  const all = useMemo(() => listSubjects().filter((s) => s.available), []);
  const [board, setBoard] = useState<string | null>(null);
  const [cls, setCls] = useState<number | null>(null);
  const [subject, setSubject] = useState<string | null>(null);
  const [chapters, setChapters] = useState<number[]>([]);
  const [count, setCount] = useState(15);
  const [timed, setTimed] = useState(false);
  const [difficulty, setDifficulty] = useState<Difficulty | null>(null);
  const [lang, setLang] = useState<QuizLang>("en");
  const [quiz, setQuiz] = useState<QuizQuestion[] | null>(null);
  const [run, setRun] = useState(0); // bumps on every new test so <Quiz> remounts with fresh state
  const [quizMeta, setQuizMeta] = useState<{ title: string; key: string }>({ title: "", key: "" });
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
  const hasUrdu = key ? quizHasUrdu(key) : false;
  const pattern = entry ? getPattern(subject!, cls!, board!) : null;
  const liveChapters = (pattern?.chapters ?? []).filter((c) => !c.excluded);
  const available = key && entry ? quizAvailable(key, chapters.length ? chapters : null, difficulty) : 0;
  const maxCount = Math.min(available, 50);
  const realCount = Math.min(count, maxCount);

  const classesOf = (b: string) => [...new Set(all.filter((s) => s.board === b).map((s) => s.cls))].sort((a, z) => a - z);
  const subjectsOf = (b: string, c: number) => all.filter((s) => s.board === b && s.cls === c);

  function start() {
    if (!key) return;
    const bi = boardInfo(board!);
    const qz = buildQuiz(key, chapters.length ? chapters : null, realCount, difficulty);
    if (qz.length) {
      setQuizMeta({ title: `${bi.name} ${cls}th Class ${entry?.label ?? ""} — Online Test`, key });
      setQuiz(qz);
      setRun((r) => r + 1);
    }
  }

  function startDaily() {
    const qz = buildDailyChallenge(10);
    if (qz.length) {
      setQuizMeta({ title: "Daily Challenge", key: `daily-${todayKey()}` });
      setQuiz(qz);
      setRun((r) => r + 1);
    }
  }

  if (quiz) {
    return (
      <div className="quiz-wrap">
        <Quiz
          key={run}
          questions={quiz}
          title={quizMeta.title}
          subjectKey={quizMeta.key}
          timedTotal={timed && !quizMeta.key.startsWith("daily-") ? quiz.length * SEC_PER_Q : undefined}
          lang={lang}
          onRestart={() => setQuiz(null)}
          onRetryWrong={(qs) => {
            if (qs.length) {
              setQuiz([...qs]);
              setRun((r) => r + 1);
            }
          }}
        />
      </div>
    );
  }

  const dailyBest = mounted ? getBest(`daily-${todayKey()}`) : null;

  const best = mounted && key ? getBest(key) : null;
  const recent = mounted ? getRecent() : [];

  return (
    <div className="quiz-wrap">
      <div className="quiz-setup">
        {embedded ? (
          <h2 className="quiz-setup-h2">Build your test</h2>
        ) : (
          <>
            <h1>Student Online Test</h1>
            <p className="quiz-intro">
              Free MCQ tests for Punjab, Federal, Sindh, KPK and Balochistan boards. Pick your subject, answer the questions, and get your
              score instantly with the correct answers and explanations.
            </p>
          </>
        )}

        {/* Daily Challenge */}
        <button className="quiz-daily" onClick={startDaily}>
          <div className="quiz-daily-ic">🔥</div>
          <div className="quiz-daily-txt">
            <strong>Daily Challenge</strong>
            <span>
              10 mixed questions · same for everyone today
              {dailyBest ? ` · your best ${dailyBest.score}/${dailyBest.total}` : ""}
            </span>
          </div>
          <span className="quiz-daily-go">Play →</span>
        </button>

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
            <label>Chapters (optional, leave empty for whole book)</label>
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

        {/* Difficulty */}
        {key && (
          <div className="quiz-field">
            <label>Difficulty</label>
            <div className="quiz-chips">
              {DIFFS.map((d) => (
                <button
                  key={d.label}
                  className={`quiz-chip ${difficulty === d.id ? "on" : ""}`}
                  onClick={() => setDifficulty(d.id)}
                >
                  {d.label}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Language */}
        {key && hasUrdu && (
          <div className="quiz-field">
            <label>Language</label>
            <div className="quiz-chips">
              {LANGS.map((l) => (
                <button
                  key={l.id}
                  className={`quiz-chip ${lang === l.id ? "on" : ""}`}
                  onClick={() => setLang(l.id)}
                >
                  {l.label}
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
