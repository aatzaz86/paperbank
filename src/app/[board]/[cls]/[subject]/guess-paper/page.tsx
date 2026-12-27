import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { ExamDates } from "@/components/site/ExamDates";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { GuessQuestions } from "@/components/site/GuessQuestions";
import { boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo, boardLabel } from "@/lib/bank";
import { guessBasis, guessPaperSubjects, importantQuestions, seoSubjectByParts } from "@/lib/seoPapers";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return guessPaperSubjects().map((s) => ({ board: s.boardSlug, cls: s.classSlug, subject: s.subjectSlug }));
}

function resolve(board: string, cls: string, subject: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = seoSubjectByParts(id, n, subject);
  if (!sub) return null;
  const q = importantQuestions(sub.key);
  if (!q.mcq.length && !q.short.length && !q.long.length) return null;
  // "textbook" = new book with no past board papers yet: questions picked from the textbook by the 2027 pairing scheme
  const textbook = guessBasis(sub.key) === "textbook";
  return { id, n, sub, q, textbook };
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
  return pageMetadata({
    title: `${b.name} ${classTitle(r.n)} ${titleLabel(r.sub.label)} Guess Paper 2027`,
    description: r.textbook
      ? `${b.name} ${classTitle(r.n)} ${r.sub.label} guess paper 2027: important MCQs, short and long questions from the new textbook, chapter by chapter as the 2027 pairing scheme asks. Free on PaperBank.`
      : `Most important & most repeated ${b.name} ${classTitle(r.n)} ${r.sub.label} questions from past board papers, the 2027 guess paper. Practise free on PaperBank.`,
    path: `${r.sub.path}/guess-paper`,
    noBrand: true,
    keywords: [
      `${b.name} ${classTitle(r.n)} ${r.sub.label} guess paper 2027`,
      `${classTitle(r.n)} ${r.sub.label} important questions`,
      `${r.sub.label} most repeated questions`,
      `${classTitle(r.n)} ${r.sub.label} guess paper`,
    ],
  });
}

export default async function GuessPaperPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}) {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) notFound();
  const { id, n, sub, q, textbook } = r;
  const b = boardInfo(id);
  const label = sub.label;
  const genHref = textbook
    ? `/generator?board=${id}&cls=${n}&subject=${subject}&view=board`
    : `/generator?board=${id}&cls=${n}&subject=${subject}&view=board&src=board`;

  const faqs = textbook ? [
    {
      q: `What is a ${label} guess paper?`,
      a: `A guess paper lists the questions most worth preparing first. ${classTitle(n)} ${label} is a new book, so there are no past board papers from it yet; these questions come from the textbook itself.`,
    },
    {
      q: `How are these important questions chosen?`,
      a: `Only topics in the 2027 syllabus are used. Each chapter gets questions in the same share as the 2027 pairing scheme gives it in the board paper, and the long questions follow the chapters each long question is set from. Within a chapter the textbook exercise questions come first.`,
    },
    {
      q: `Can I generate a full ${label} guess paper?`,
      a: `Yes. The generator builds a complete ${b.name} ${classTitle(n)} ${label} paper on the 2027 pattern, with a fresh set of questions every time.`,
    },
  ] : [
    {
      q: `What is a ${label} guess paper?`,
      a: `A guess paper lists the questions most likely to appear, based on how often they were asked in past board papers. These are the most important ${b.name} ${classTitle(n)} ${label} questions to prepare first.`,
    },
    {
      q: `How are these important questions chosen?`,
      a: `Each question here was asked in two or more past ${b.name} board papers. The more papers a question appeared in, the higher it is listed (shown as "asked N×").`,
    },
    {
      q: `Can I generate a full ${label} guess paper?`,
      a: `Yes. Use the generator with the "Board" question source to build a complete paper made mostly of the most repeated questions, giving a fresh guess paper every time.`,
    },
  ];

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: sub.path },
    { name: "Guess Paper", path: `${sub.path}/guess-paper` },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>{b.name} {classTitle(n)} {label} Guess Paper 2027: Most Important Questions</>}
        lede={textbook ? <>
          {classTitle(n)} {label} is a new book, so these important questions come from the textbook, chapter by chapter in
          the same share as the 2027 pairing scheme. Study them below, then generate unlimited full papers and tests for free.
        </> : <>
          These are the most repeated {b.name} {classTitle(n)} {label} questions, taken from past board papers, the ones
          most worth preparing first. Study them below, then generate unlimited full guess papers and tests for free.
        </>}
      />

      <main className="doc">
        <ExamDates board={id} boardName={boardLabel(id)} cls={n} />
        <div className="cta-box">
          <h3>Generate a full {label} guess paper</h3>
          <p>{textbook ? "A complete paper on the 2027 pattern, fresh every time." : "A complete paper built from the most repeated questions, fresh every time."}</p>
          <Link href={genHref} className="btn-primary btn-lg">
            Create {label} Guess Paper →
          </Link>
        </div>

        <GuessQuestions
          mcq={q.mcq}
          short={q.short}
          long={q.long}
          title={`${b.name} ${classTitle(n)} ${label} Guess Paper 2027`}
          fileName={`${classTitle(n)}-${label}-Guess-Paper-2027.pdf`.replace(/[^\w.-]+/g, "-")}
          shareText={`${classTitle(n)} ${label} guess paper (2027) — PaperBank`}
        />

        <div className="cta-box">
          <h3>Practise these questions</h3>
          <p>Generate a full {label} guess paper, or take a quick online test.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center" }}>
            <Link href={genHref} className="btn-primary btn-lg">
              Create Guess Paper →
            </Link>
            <Link
              href={`/online-test?board=${id}&cls=${n}&subject=${subject}`}
              className="btn-secondary btn-lg"
              style={{ color: "#fff", borderColor: "rgba(255,255,255,.35)" }}
            >
              Take Online Test →
            </Link>
          </div>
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
      <StickyCta href={genHref} label={`${label} Guess Paper`} />
    </div>
  );
}
