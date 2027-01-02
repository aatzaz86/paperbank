import type { Metadata } from "next";
import Link from "next/link";
import "../site.css";
import { App } from "@/components/App";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Paper Generator: Create Board-Pattern Papers Free (2027)",
  description:
    "Free online paper generator for Punjab, Federal, Sindh, KPK and Balochistan boards. Create board-pattern exam papers, model papers and chapter-wise tests for Class 6 to 12, then download as PDF or Word, all on the 2027 syllabus.",
  path: "/generator",
  keywords: [
    "paper generator", "online paper generator", "test paper maker", "board paper generator",
    "model paper 2027", "9th class paper", "10th class paper", "1st year paper", "2nd year paper",
    "guess paper generator", "past papers", "pairing scheme 2027", "Punjab board papers",
    "Federal board papers", "Sindh board papers", "KPK board papers", "Balochistan board papers", "PCTB papers", "make exam paper online", "free paper maker Pakistan",
  ],
});

const FAQS = [
  { q: "Is the paper generator free?", a: "Yes. You can build a full board-pattern paper for any board, class and subject and preview it for free. Two papers a day are free to download as PDF or Word." },
  { q: "Which boards, classes and subjects are supported?", a: "Punjab, Federal, Sindh, KPK and Balochistan boards plus PCTB middle school, covering Class 6 to 12 across all major subjects, each following the official 2027 syllabus and the real marks distribution." },
  { q: "Can I make my own paper and a chapter test?", a: "Yes. Choose whole-book, selected chapters or specific topics, and the generator builds a board-pattern paper, a model paper, or a chapter-wise or half-book test with the correct marks." },
  { q: "Where do the questions come from?", a: "Questions are written in our own words from the official textbooks, and old board questions are typed from the printed past papers. Nothing is copied from other websites." },
  { q: "Can I download the paper as PDF or Word?", a: "Yes. Every paper can be saved as a PDF or an editable Word file, with your school name and paper details, ready to print or edit." },
  { q: "Does it follow the 2027 pairing scheme?", a: "For Punjab, yes: papers follow PECTAA's official 2027 pairing scheme, so each question comes from the chapters the board assigns it to. Federal, Sindh, KPK and Balochistan boards don't publish a pairing scheme under that name, so papers follow the board's model paper, its Table of Specification or its past papers, and each board's Paper Pattern page says which." },
];

export default function GeneratorPage() {
  const crumbs = [{ name: "Home", path: "/" }, { name: "Paper Generator", path: "/generator" }];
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
              <h1>Paper Generator: Create Board-Pattern Papers, Free (2027)</h1>
              <p className="lede">
                Build an exam paper, a model paper, or a chapter-wise test for Punjab, Federal, Sindh, KPK and Balochistan boards and PCTB Class 6-8 in
                seconds. Pick a class and subject below, choose whole-book or specific chapters, and download as PDF or
                Word. Every paper follows the exact 2027 pattern.
              </p>
            </div>
            <dl className="facts">
              <div><dt>Boards</dt><dd><span className="nw">Punjab ·</span> <span className="nw">Federal ·</span> <span className="nw">Sindh ·</span> <span className="nw">KPK ·</span> <span className="nw">Balochistan ·</span> <span className="nw">PCTB</span></dd></div>
              <div><dt>Classes</dt><dd>6 – 12</dd></div>
              <div><dt>Download</dt><dd>PDF &amp; Word</dd></div>
              <div><dt>Exam year</dt><dd>2027</dd></div>
            </dl>
          </div>
        </div>
      </section>

      <App />

      {/* SEO intro */}
      <section className="board-intro">
        <div className="wrap">
          <div className="intro-card">
            <p className="kicker">What you can build</p>
            <h2>One generator for board papers, model papers and tests</h2>
            <div className="intro-body">
              <p>
                The generator turns the official 2027 syllabus into a finished paper. Choose a board, class and subject,
                then decide how wide to go: the whole book for an annual paper, a few chapters for a monthly test, or a
                single topic for a quick class quiz. The engine follows the real marks distribution, with the right number of
                MCQs, short questions and long questions, and the attempt rules and pairing scheme of the actual exam.
              </p>
              <p>
                Every paper is yours to finish. Add your school name and paper title, shuffle to a fresh set, switch the
                language between English, Urdu or both where the board sets the paper in Urdu too, and download a clean PDF or an editable Word file that is ready
                to print. Questions are written in our own words from the textbooks, while old board questions are typed
                from the printed past papers, so the paper on your desk matches the one in the examination hall. Prefer
                to practise instead? Take the same questions as a{" "}
                <Link href="/online-test" className="ilink">free online test</Link>.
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
            <h2>Paper generator: frequently asked questions</h2>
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
