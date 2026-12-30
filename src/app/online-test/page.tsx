import type { Metadata } from "next";
import Link from "next/link";
import "../site.css";
import "./quiz.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { QuizApp } from "@/components/quiz/QuizApp";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Online Test: Free MCQ Tests for Punjab, Federal, Sindh, KPK & Balochistan Boards",
  description:
    "Take free online MCQ tests for Punjab, Federal, Sindh, KPK and Balochistan boards, Class 9 to 12, every subject. Instant score, correct answers and explanations, chapter-wise or full-book, on the 2027 syllabus.",
  path: "/online-test",
  keywords: [
    "online test", "MCQ test", "9th class online test", "10th class MCQ test",
    "1st year online test", "2nd year MCQ test", "physics online test", "chemistry MCQ test",
    "biology online test", "math MCQ test", "Punjab board online test", "Federal board MCQ test",
    "Sindh board online test", "free quiz Pakistan", "chapter wise test",
  ],
});

const FAQS = [
  { q: "Are the online tests free?", a: "Yes. Every MCQ test is free. Pick a board, class and subject, answer the questions, and see your score with the correct answers at the end. No sign-up is needed to start." },
  { q: "Which boards and classes are covered?", a: "Online tests cover Punjab, Federal, Sindh, KPK and Balochistan boards for Class 9 to 12, across all major subjects, built on the official 2027 syllabus and the real paper pattern." },
  { q: "Can I take a chapter-wise test?", a: "Yes. Choose one or more chapters before starting for a focused chapter-wise test, or leave chapters empty to be tested on the whole book." },
  { q: "Do I get the correct answers and explanations?", a: "After you finish, every question shows the correct option, and where available, a short explanation, so a test doubles as revision." },
  { q: "Is there a timed mode?", a: "Yes. You can switch on a timed test (45 seconds per question) to practise under real exam pressure, or take an untimed test to learn at your own pace." },
  { q: "What is the Daily Challenge?", a: "The Daily Challenge is a 10-question mixed test that is the same for everyone on a given day, a quick way to keep your preparation sharp and beat your own best score." },
];

export default function OnlineTestPage() {
  const crumbs = [{ name: "Home", path: "/" }, { name: "Online Test", path: "/online-test" }];
  return (
    <div className="pbsite no-js">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(FAQS)]} />
      <SiteHeader variant="hero" />

      {/* Hero */}
      <section className="page-hero">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
        </div>
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb">
            <ol>
              {crumbs.map((c, i) => (
                <li key={c.path}>{i < crumbs.length - 1 ? <Link href={c.path}>{c.name}</Link> : <span>{c.name}</span>}</li>
              ))}
            </ol>
          </nav>
          <div className="ph-grid">
            <div>
              <h1>Free Online MCQ Tests for Punjab, Federal, Sindh, KPK &amp; Balochistan Boards (2027)</h1>
              <p className="lede">
                Practise multiple-choice questions for Class 9 to 12, chapter-wise or full-book. Answer at your own pace
                or against the clock, then get your score instantly with the correct answers and explanations.
              </p>
            </div>
            <dl className="facts">
              <div><dt>Boards</dt><dd><span className="nw">Punjab ·</span> <span className="nw">Federal ·</span> <span className="nw">Sindh ·</span> <span className="nw">KPK ·</span> <span className="nw">Balochistan</span></dd></div>
              <div><dt>Classes</dt><dd>9 – 12</dd></div>
              <div><dt>Result</dt><dd>Instant score</dd></div>
              <div><dt>Answers</dt><dd>With explanations</dd></div>
            </dl>
          </div>
        </div>
      </section>

      <QuizApp embedded />

      {/* SEO intro */}
      <section className="board-intro">
        <div className="wrap">
          <div className="intro-card">
            <p className="kicker">Why practise online</p>
            <h2>Turn every subject into an exam-ready MCQ test</h2>
            <div className="intro-body">
              <p>
                Objective marks are the easiest to secure, and the easiest to lose. Our online test builds a fresh set
                of MCQs from the same question bank used for board-pattern papers, so what you practise matches what you
                sit in the real examination. Choose a single chapter the day before a class test, or the whole book in
                the final week, and the test adapts to your selection.
              </p>
              <p>
                Each attempt is marked the moment you finish. You see which questions you got wrong, the correct option,
                and a short explanation where one is available, so a test is never just a score. It becomes a revision
                session. Switch on timed mode to rehearse the 45-seconds-a-question pace of the real objective paper, or
                take the Daily Challenge to keep your preparation sharp every day.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section className="answers">
        <div className="wrap ans-grid">
          <div>
            <p className="kicker">Answers</p>
            <h2>Online tests: frequently asked questions</h2>
          </div>
          <div className="faq">
            {FAQS.map((f) => (
              <details key={f.q}>
                <summary>{f.q}</summary>
                <div className="ans">{f.a}</div>
              </details>
            ))}
          </div>
        </div>
      </section>

      <SiteFooter />
      <SiteScripts />
    </div>
  );
}
