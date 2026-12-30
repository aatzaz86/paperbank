import Link from "next/link";
import { SiteHeader } from "./SiteHeader";
import { SiteFooter } from "./SiteFooter";
import { StickyCta } from "./StickyCta";
import { Breadcrumb } from "./Breadcrumb";
import { JsonLd } from "@/components/JsonLd";
import { breadcrumbLd, faqLd } from "@/lib/pageMeta";
import { seoBoards, type ComingSoonBoard as CSB } from "@/lib/seo";

const CLASSES = ["9th Class", "10th Class", "11th Class", "12th Class"];
const SUBJECTS = ["Physics", "Chemistry", "Biology", "Mathematics", "Computer Science", "English", "Urdu", "Pakistan Studies", "Islamiat"];

export function ComingSoonBoardPage({ board }: { board: CSB }) {
  const live = seoBoards();
  const faqs = [
    {
      q: `When will ${board.name} be available on PaperBank?`,
      // TODO(Mian): your call, left as it is: "official paper pattern".
      a: `${board.name} is coming soon. We are building the question banks and the official paper pattern for ${board.full}. In the meantime you can generate papers for ${live.map((b) => b.name).join(", ")}.`,
    },
    {
      q: `Which classes and subjects will ${board.name} cover?`,
      a: `We plan to cover ${CLASSES.join(", ")} across all major subjects (${SUBJECTS.join(", ")}), following the ${board.syllabus}.`,
    },
    {
      q: `Will ${board.name} papers follow the real board pattern?`,
      a: `Yes. Like every board on PaperBank, ${board.name} papers will follow the exact marks distribution and pairing scheme of the real examination.`,
    },
  ];
  const crumbs = [
    { name: "Home", path: "/" },
    { name: board.name, path: board.path },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <SiteHeader />
      <Breadcrumb items={crumbs} />
      <main className="doc doc-wide">
        <span className="hero-badge" style={{ color: "var(--gold)", background: "rgba(242,201,76,.12)", border: "1px solid rgba(242,201,76,.3)" }}>
          🚧 Coming Soon
        </span>
        <h1 style={{ marginTop: 14 }}>
          {board.name} Past Papers, Model Papers &amp; Online Tests (2027)
        </h1>
        <p className="lede">
          Board-pattern papers for {board.full} are on the way. We are building the question banks and the official paper
          pattern, based on the {board.syllabus}. Used across {board.covers}.
        </p>

        <div className="cta-box">
          <h3>Need a paper right now?</h3>
          <p>Punjab, Federal, Sindh, KPK and Balochistan boards are live today. Try the generator free.</p>
          <Link href="/generator" className="btn-primary btn-lg">
            Open Paper Generator →
          </Link>
        </div>

        <h2>What’s coming for {board.name}</h2>
        <p>We will cover every class and subject, each on the real board pattern:</p>
        <h3>Classes</h3>
        <div className="chips">
          {CLASSES.map((c) => (
            <span key={c} className="chip">
              {c}
            </span>
          ))}
        </div>
        <h3>Subjects</h3>
        <div className="chips">
          {SUBJECTS.map((s) => (
            <span key={s} className="chip">
              {s}
            </span>
          ))}
        </div>

        <h2>Available boards today</h2>
        <div className="subj-grid">
          {live.map((b) => (
            <Link key={b.id} href={b.path} className="subj-card">
              <span className="t">{b.name}</span>
              <span className="m">{b.subjectCount} subject papers</span>
              <span className="m">Open →</span>
            </Link>
          ))}
        </div>

        <h2>Frequently Asked Questions</h2>
        <div className="faq">
          {faqs.map((f) => (
            <details key={f.q}>
              <summary>{f.q}</summary>
              <div className="ans">{f.a}</div>
            </details>
          ))}
        </div>
      </main>
      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
    </div>
  );
}
