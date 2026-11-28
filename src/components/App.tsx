"use client";
// App shell: choose a class and subject, then build a paper.
import { useState } from "react";
import { listSubjects, type SubjectEntry } from "@/lib/bank";
import { Builder } from "./Builder";

export function App() {
  const subjects = listSubjects();
  const [chosen, setChosen] = useState<SubjectEntry | null>(null);

  if (chosen)
    return (
      <>
        <Header small />
        <Builder bankKey={chosen.key} subject={chosen.subject} cls={chosen.cls} label={chosen.label} onBack={() => setChosen(null)} />
      </>
    );

  const classes = [...new Set(subjects.map((s) => s.cls))];
  return (
    <>
      <Header />
      <main className="home">
        {classes.map((cls) => (
          <section key={cls} className="classblock">
            <h2>Class {cls}</h2>
            <div className="cards">
              {subjects.filter((s) => s.cls === cls).map((s) => (
                <button key={s.key} type="button" className={`card${s.available ? "" : " soon"}`} disabled={!s.available} onClick={() => setChosen(s)}>
                  <span className="cname">{s.label}</span>
                  <span className="cmeta">{s.available ? `${s.questionCount} questions · make a paper` : "Coming soon"}</span>
                </button>
              ))}
            </div>
          </section>
        ))}
        <p className="foot">Punjab Board (PECTAA) 2027 paper patterns · questions follow the 2026-27 Smart Syllabus. Not affiliated with any board.</p>
      </main>
    </>
  );
}

function Header({ small = false }: { small?: boolean }) {
  return (
    <header className={`top no-print${small ? " small" : ""}`}>
      <h1>PaperKit</h1>
      {!small && <p>Board-pattern test papers for Pakistani schools, in under a minute.</p>}
    </header>
  );
}
