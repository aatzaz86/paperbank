import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { ExamDates } from "@/components/site/ExamDates";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo, boardLabel } from "@/lib/bank";
import { guessPaperSubjects, pastPaperSubjects, pastPapersList, seoSubjectByParts } from "@/lib/seoPapers";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return pastPaperSubjects().map((s) => ({ board: s.boardSlug, cls: s.classSlug, subject: s.subjectSlug }));
}

function resolve(board: string, cls: string, subject: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = seoSubjectByParts(id, n, subject);
  if (!sub) return null;
  const papers = pastPapersList(sub.key);
  if (!papers.length) return null;
  return { id, n, sub, papers };
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}): Promise<Metadata> {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) return {};
  const b = boardInfo(r.id);
  const yrs = r.papers.map((p) => p.year);
  const range = `${Math.min(...yrs)}–${Math.max(...yrs)}`;
  return pageMetadata({
    title: `${b.name} ${classTitle(r.n)} ${titleLabel(r.sub.label)} Past Papers`,
    description: `${b.name} ${classTitle(r.n)} ${r.sub.label} past papers (${range}). Practise real board papers or remix them for the 2027 syllabus. Free on PaperBank.`,
    path: `${r.sub.path}/past-papers`,
    noBrand: true,
    keywords: [
      `${b.name} ${classTitle(r.n)} ${r.sub.label} past papers`,
      `${classTitle(r.n)} ${r.sub.label} past papers`,
      `${r.sub.label} past papers ${range}`,
      `${b.name} ${r.sub.label} old papers`,
    ],
  });
}

export default async function PastPapersPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}) {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) notFound();
  const { id, n, sub, papers } = r;
  const b = boardInfo(id);
  const label = sub.label;
  const hasGuess = guessPaperSubjects().some((s) => s.key === sub.key);
  const yrs = papers.map((p) => p.year);
  const range = `${Math.min(...yrs)}–${Math.max(...yrs)}`;
  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}&view=oldpapers`;

  const faqs = [
    {
      q: `Which ${b.name} ${classTitle(n)} ${label} past papers are available?`,
      a: `PaperBank has ${papers.length} real board papers (${range}): ${papers.map((p) => p.label).join(", ")}. You can print any of them as they were, or remix them into a fresh paper on the 2027 syllabus.`,
    },
    {
      q: `Can I solve these past papers online?`,
      a: `Yes. Open any past paper in the generator and either print it to solve on paper, or remix it to get the same layout with new, current-syllabus questions.`,
    },
    {
      q: `Are the past papers updated for the 2027 syllabus?`,
      a: `The original papers are shown as they were set. When you remix a paper, questions on topics removed from the 2027 syllabus are replaced, so your practice paper matches the current course.`,
    },
  ];

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: sub.path },
    { name: "Past Papers", path: `${sub.path}/past-papers` },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>{b.name} {classTitle(n)} {label} Past Papers ({range})</>}
        lede={<>
          Practise real {b.name} {classTitle(n)} {label} board papers from {range}. Print any paper as it was, or remix
          it into a fresh paper that follows the current 2027 syllabus, with a new set of questions each time.
        </>}
      />

      <main className="doc">
        <ExamDates board={id} boardName={boardLabel(id)} cls={n} />
        <div className="cta-box">
          <h3>Solve or remix a past paper</h3>
          <p>Open the past papers in the generator: print as-is or remix for 2027.</p>
          <Link href={genHref} className="btn-primary btn-lg">
            Open {label} Past Papers →
          </Link>
        </div>

        <h2>
          Available {label} Past Papers ({range})
        </h2>
        <table className="ptable">
          <thead>
            <tr>
              <th>Paper</th>
              <th>Year</th>
              <th style={{ textAlign: "right" }}>Questions</th>
            </tr>
          </thead>
          <tbody>
            {papers.map((p) => (
              <tr key={p.id}>
                <td>{p.path ? <Link href={p.path} className="inline">{p.label}</Link> : p.label}</td>
                <td style={{ color: "var(--muted)" }}>{p.year}</td>
                <td className="num">{p.count}</td>
              </tr>
            ))}
          </tbody>
        </table>

        <h2>What you can do with these papers</h2>
        <p>Open any paper above to read it in full, with the MCQ answers.</p>
        <p>
          Every past paper can be printed exactly as the board set it, which is perfect for timed practice. You can also{" "}
          <b>remix</b> any paper: PaperBank keeps the same structure and chapters but swaps in fresh questions from the
          2027 syllabus, so students never run out of practice.
          {hasGuess && (
            <>
              {" "}You can also generate a brand-new{" "}
              <Link href={`/${board}/${cls}/${subject}/guess-paper`} className="inline">
                guess paper of the most important questions
              </Link>
              .
            </>
          )}
        </p>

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
      <StickyCta href={genHref} label={`${label} Past Papers`} />
    </div>
  );
}
