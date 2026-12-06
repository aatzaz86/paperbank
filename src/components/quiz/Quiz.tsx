"use client";
import { useState } from "react";
import type { QuizQuestion } from "@/lib/quiz";

const LETTERS = ["A", "B", "C", "D", "E", "F"];

export function Quiz({ questions, title, onRestart }: { questions: QuizQuestion[]; title: string; onRestart: () => void }) {
  const [idx, setIdx] = useState(0);
  const [picked, setPicked] = useState<(number | null)[]>(() => questions.map(() => null));
  const [done, setDone] = useState(false);

  const q = questions[idx];
  const chosen = picked[idx];
  const answered = chosen !== null;
  const score = picked.reduce<number>((n, p, i) => (p === questions[i].answer ? n + 1 : n), 0);

  function choose(oi: number) {
    if (answered) return;
    setPicked((p) => p.map((v, i) => (i === idx ? oi : v)));
  }
  function next() {
    if (idx + 1 < questions.length) setIdx(idx + 1);
    else setDone(true);
  }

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
        <p className="quiz-pct">You scored {pct}%</p>
        <div className="quiz-review">
          {questions.map((qq, i) => {
            const p = picked[i];
            const ok = p === qq.answer;
            return (
              <div key={qq.id} className={`quiz-rev ${ok ? "ok" : "no"}`}>
                <div className="quiz-rev-q">
                  <span className="quiz-rev-ic">{ok ? "✓" : "✗"}</span>
                  <span>
                    {i + 1}. {qq.q.replace(/```/g, "")}
                  </span>
                </div>
                <div className="quiz-rev-a">
                  Correct: <b>{qq.options[qq.answer]}</b>
                  {p !== null && !ok && (
                    <>
                      {" "}
                      · You chose: <span className="wrong">{qq.options[p]}</span>
                    </>
                  )}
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
        <span className="quiz-live">Score: {score}</span>
      </div>
      <div className="quiz-bar">
        <div className="quiz-bar-fill" style={{ width: `${((idx + (answered ? 1 : 0)) / questions.length) * 100}%` }} />
      </div>

      <h2 className="quiz-q" dir="auto">
        {q.q.replace(/```/g, "")}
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
              <span className="quiz-opt-t">{o}</span>
              {answered && oi === q.answer && <span className="quiz-opt-mk">✓</span>}
              {answered && oi === chosen && oi !== q.answer && <span className="quiz-opt-mk">✗</span>}
            </button>
          );
        })}
      </div>

      {answered && q.why && (
        <div className="quiz-why">
          <b>Why:</b> {q.why}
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
