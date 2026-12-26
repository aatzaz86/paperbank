import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { ShareWhatsApp } from "@/components/site/ShareWhatsApp";
import { boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo } from "@/lib/bank";
import { guessPaperSubjects, importantQuestions, seoSubjectByParts } from "@/lib/seoPapers";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return guessPaperSubjects().map((s) => ({ board: s.boardSlug, cls: s.classSlug, subject: s.subjectSlug }));
}

const LETTERS = ["A", "B", "C", "D", "E", "F"];
const bold = (t: string) =>
  t.replace(/```/g, "").split(/(\*\*[^*]+\*\*)/g).map((p, i) =>
    p.startsWith("**") && p.endsWith("**") ? <b key={i}>{p.slice(2, -2)}</b> : <span key={i}>{p}</span>,
  );

function resolve(board: string, cls: string, subject: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = seoSubjectByParts(id, n, subject);
  if (!sub) return null;
  const q = importantQuestions(sub.key);
  if (!q.mcq.length && !q.short.length && !q.long.length) return null;
  return { id, n, sub, q };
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
    description: `Most important & most repeated ${b.name} ${classTitle(r.n)} ${r.sub.label} questions from past board papers, the 2027 guess paper. Practise free on PaperBank.`,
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
  const { id, n, sub, q } = r;
  const b = boardInfo(id);
  const label = sub.label;
  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}&view=board&src=board`;

  const faqs = [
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
        lede={<>
          These are the most repeated {b.name} {classTitle(n)} {label} questions, taken from past board papers, the ones
          most worth preparing first. Study them below, then generate unlimited full guess papers and tests for free.
        </>}
      />

      <main className="doc">
        <div className="cta-box">
          <h3>Generate a full {label} guess paper</h3>
          <p>A complete paper built from the most repeated questions, fresh every time.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center", alignItems: "center" }}>
            <Link href={genHref} className="btn-primary btn-lg">
              Create {label} Guess Paper →
            </Link>
            <ShareWhatsApp text={`${classTitle(n)} ${label} guess paper (2027) — PaperBank`} label="Share on WhatsApp" />
          </div>
        </div>

        {q.mcq.length > 0 && (
          <>
            <h2>Most Important MCQs</h2>
            <ol className="iq-list">
              {q.mcq.map((it, i) => (
                <li key={i} className="iq">
                  <div className="iq-q">
                    {bold(it.q)}
                    {it.asked >= 2 && <span className="iq-badge">asked {it.asked}×</span>}
                  </div>
                  {it.options && (
                    <div className="iq-opts">
                      {it.options.map((o, oi) => (
                        <span key={oi} className={`iq-opt ${oi === it.answer ? "right" : ""}`}>
                          {LETTERS[oi]}. {o}
                        </span>
                      ))}
                    </div>
                  )}
                </li>
              ))}
            </ol>
          </>
        )}

        {q.short.length > 0 && (
          <>
            <h2>Most Important Short Questions</h2>
            <ol className="iq-list">
              {q.short.map((it, i) => (
                <li key={i} className="iq">
                  <div className="iq-q">
                    {bold(it.q)}
                    {it.asked >= 2 && <span className="iq-badge">asked {it.asked}×</span>}
                  </div>
                </li>
              ))}
            </ol>
          </>
        )}

        {q.long.length > 0 && (
          <>
            <h2>Most Important Long Questions</h2>
            <ol className="iq-list">
              {q.long.map((it, i) => (
                <li key={i} className="iq">
                  <div className="iq-q">
                    {bold(it.q)}
                    {it.asked >= 2 && <span className="iq-badge">asked {it.asked}×</span>}
                  </div>
                </li>
              ))}
            </ol>
          </>
        )}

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
