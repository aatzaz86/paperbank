"use client";
import { useEffect, useRef, useState } from "react";
import type { QuizQuestion, QuizLang } from "@/lib/quiz";
import { splitLtr } from "@/lib/paperLang";
import { recordAttempt, fmtClock, type Attempt } from "@/lib/quizStore";
import { SITE } from "@/lib/seo";

const LETTERS = ["A", "B", "C", "D", "E", "F"];

/** Render question text: strip code fences and turn **word** into bold (English vocabulary items). */
function fmtText(t: string) {
  const clean = t.replace(/```/g, "");
  return clean.split(/(\*\*[^*]+\*\*)/g).map((p, i) =>
    p.startsWith("**") && p.endsWith("**") ? <b key={i}>{p.slice(2, -2)}</b> : <span key={i}>{p}</span>,
  );
}

/** Render Urdu text, keeping ⟨…⟩ segments (formulas, English names) left-to-right. */
function fmtUrdu(t: string) {
  return splitLtr(t.replace(/```/g, "")).map((p, i) =>
    p.ltr ? (
      <span key={i} dir="ltr" style={{ unicodeBidi: "isolate" }}>{p.t}</span>
    ) : (
      <span key={i}>{p.t}</span>
    ),
  );
}

/** Show a question/option in the chosen language: English, Urdu, or both stacked. */
function Bi({ en, ur, lang }: { en: string; ur?: string; lang: QuizLang }) {
  if (lang === "en" || !ur) return <>{fmtText(en)}</>;
  if (lang === "ur") return <span dir="rtl" lang="ur">{fmtUrdu(ur)}</span>;
  return (
    <>
      <span style={{ display: "block" }}>{fmtText(en)}</span>
      <span style={{ display: "block", direction: "rtl" }} lang="ur">{fmtUrdu(ur)}</span>
    </>
  );
}

export function Quiz({
  questions,
  title,
  subjectKey,
  timedTotal,
  lang = "en",
  onRestart,
  onRetryWrong,
}: {
  questions: QuizQuestion[];
  title: string;
  subjectKey: string;
  timedTotal?: number; // seconds; if set, the test is a countdown and auto-submits at 0
  lang?: QuizLang;
  onRestart: () => void;
  onRetryWrong?: (qs: QuizQuestion[]) => void;
}) {
  const [idx, setIdx] = useState(0);
  const [picked, setPicked] = useState<(number | null)[]>(() => questions.map(() => null));
  const [done, setDone] = useState(false);
  const [elapsed, setElapsed] = useState(0);
  const [final, setFinal] = useState<{ seconds: number; isNewBest: boolean; best: Attempt } | null>(null);
  const [copied, setCopied] = useState(false);
  const startRef = useRef(0);

  // Start the clock when the test mounts (Date.now() must not run during render).
  useEffect(() => {
    startRef.current = Date.now();
  }, []);

  const q = questions[idx];
  const chosen = picked[idx];
  const answered = chosen !== null;
  const score = picked.reduce<number>((n, p, i) => (p === questions[i].answer ? n + 1 : n), 0);

  // Tick the clock until the test is finished.
  useEffect(() => {
    if (done) return;
    const t = setInterval(() => setElapsed(Math.floor((Date.now() - startRef.current) / 1000)), 1000);
    return () => clearInterval(t);
  }, [done]);

  // Timed mode: finish automatically when the clock runs out.
  useEffect(() => {
    // eslint-disable-next-line react-hooks/set-state-in-effect
    if (timedTotal && !done && elapsed >= timedTotal) setDone(true);
  }, [elapsed, timedTotal, done]);

  // Record the attempt once, when the test finishes.
  useEffect(() => {
    if (!done || final) return;
    const seconds = Math.min(Math.floor((Date.now() - startRef.current) / 1000), timedTotal ?? 1e9);
    const pct = Math.round((score / questions.length) * 100);
    const res = recordAttempt(subjectKey, title, { score, total: questions.length, pct, seconds, date: Date.now() });
    setFinal({ seconds, ...res });
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [done]);

  function choose(oi: number) {
    if (answered) return;
    setPicked((p) => p.map((v, i) => (i === idx ? oi : v)));
  }
  function next() {
    if (idx + 1 < questions.length) setIdx(idx + 1);
    else setDone(true);
  }
  async function share() {
    const pct = Math.round((score / questions.length) * 100);
    const text = `I scored ${score}/${questions.length} (${pct}%) on ${title} 📄`;
    const url = `${SITE.url}/online-test`;
    try {
      if (typeof navigator !== "undefined" && navigator.share) {
        await navigator.share({ title: `${SITE.name} Online Test`, text, url });
        return;
      }
    } catch {
      /* user cancelled share */
      return;
    }
    try {
      await navigator.clipboard.writeText(`${text} ${url}`);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      /* ignore */
    }
  }

  const remaining = timedTotal ? Math.max(0, timedTotal - elapsed) : null;

  if (done) {
    const pct = Math.round((score / questions.length) * 100);
    const msg = pct >= 80 ? "Excellent!" : pct >= 50 ? "Good effort!" : "Keep practising!";
    return (
      <div className="quiz-result">
        <div className="quiz-score-ring" style={{ ["--pct" as string]: `${pct}` }}>
          <div className="quiz-score-num">
            {score}
            <span>/{questions.length}</span>
          </div>
        </div>
        <h2>{msg}</h2>
        <p className="quiz-pct">
          You scored {pct}% {final && <>· Time {fmtClock(final.seconds)}</>}
        </p>
        {final?.isNewBest && <div className="quiz-newbest">🏆 New personal best!</div>}
        {final && !final.isNewBest && (
          <p className="quiz-best-line">Your best: {final.best.score}/{final.best.total} ({final.best.pct}%)</p>
        )}

        <div className="quiz-result-actions">
          <button className="quiz-btn primary" onClick={onRestart}>
            Try another test →
          </button>
          {onRetryWrong && score < questions.length && (
            <button
              className="quiz-btn"
              onClick={() => onRetryWrong(questions.filter((_, i) => picked[i] !== questions[i].answer))}
            >
              Retry wrong ({questions.length - score})
            </button>
          )}
          <button className="quiz-btn" onClick={share}>
            {copied ? "Link copied ✓" : "Share score"}
          </button>
        </div>

        <div className="quiz-review">
          {questions.map((qq, i) => {
            const p = picked[i];
            const ok = p === qq.answer;
            return (
              <div key={qq.id} className={`quiz-rev ${ok ? "ok" : "no"}`}>
                <div className="quiz-rev-q">
                  <span className="quiz-rev-ic">{ok ? "✓" : "✗"}</span>
                  <span>
                    {i + 1}. <Bi en={qq.q} ur={qq.q_ur} lang={lang} />
                  </span>
                </div>
                <div className="quiz-rev-a">
                  Correct: <b><Bi en={qq.options[qq.answer]} ur={qq.options_ur?.[qq.answer]} lang={lang} /></b>
                  {p !== null && !ok && (
                    <>
                      {" "}
                      · You chose: <span className="wrong"><Bi en={qq.options[p]} ur={qq.options_ur?.[p]} lang={lang} /></span>
                    </>
                  )}
                  {p === null && <> · Not answered</>}
                </div>
                {qq.why && <div className="quiz-rev-why">{qq.why}</div>}
              </div>
            );
          })}
        </div>
        <button className="quiz-btn primary" onClick={onRestart}>
          Try another test →
        </button>
      </div>
    );
  }

  return (
    <div className="quiz-run">
      <div className="quiz-top">
        <span className="quiz-count">
          Question {idx + 1} of {questions.length}
        </span>
        <span className={`quiz-timer ${remaining !== null && remaining <= 10 ? "low" : ""}`}>
          ⏱ {fmtClock(remaining !== null ? remaining : elapsed)}
        </span>
        <span className="quiz-live">Score: {score}</span>
      </div>
      <div className="quiz-bar">
        <div className="quiz-bar-fill" style={{ width: `${((idx + (answered ? 1 : 0)) / questions.length) * 100}%` }} />
      </div>

      <h2 className="quiz-q" dir="auto">
        <Bi en={q.q} ur={q.q_ur} lang={lang} />
      </h2>

      <div className="quiz-opts">
        {q.options.map((o, oi) => {
          let cls = "quiz-opt";
          if (answered) {
            if (oi === q.answer) cls += " correct";
            else if (oi === chosen) cls += " wrong";
            else cls += " dim";
          }
          return (
            <button key={oi} className={cls} onClick={() => choose(oi)} disabled={answered} dir="auto">
              <span className="quiz-opt-l">{LETTERS[oi]}</span>
              <span className="quiz-opt-t"><Bi en={o} ur={q.options_ur?.[oi]} lang={lang} /></span>
              {answered && oi === q.answer && <span className="quiz-opt-mk">✓</span>}
              {answered && oi === chosen && oi !== q.answer && <span className="quiz-opt-mk">✗</span>}
            </button>
          );
        })}
      </div>

      {answered && (
        <div className="quiz-why">
          <div className="quiz-why-ans"><b>Correct answer:</b> {LETTERS[q.answer]}. <Bi en={q.options[q.answer]} ur={q.options_ur?.[q.answer]} lang={lang} /></div>
          {q.why && <div className="quiz-why-txt"><b>Why:</b> {q.why}</div>}
        </div>
      )}

      <div className="quiz-actions">
        <span className="quiz-title-sm">{title}</span>
        <button className="quiz-btn primary" onClick={next} disabled={!answered}>
          {idx + 1 < questions.length ? "Next →" : "See result →"}
        </button>
      </div>
    </div>
  );
}
