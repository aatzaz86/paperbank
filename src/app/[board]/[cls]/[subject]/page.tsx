import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { ExamDates } from "@/components/site/ExamDates";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { allSeoSubjects, boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo, boardLabel, getPattern } from "@/lib/bank";
import { paperOverview, fmtTime, subjectIntro, subjectFaqs } from "@/lib/seoContent";
import { pastPapersList, importantQuestions, guessBasis, paperMedium } from "@/lib/seoPapers";
import { seoChaptersFor } from "@/lib/seoChapters";
import { isTaskPattern } from "@/lib/lang";
import { pageMetadata, breadcrumbLd, faqLd, courseLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return allSeoSubjects().map((s) => ({ board: s.boardSlug, cls: s.classSlug, subject: s.subjectSlug }));
}

function resolve(board: string, cls: string, subject: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = allSeoSubjects().find((s) => s.board === id && s.cls === n && s.subject === subject);
  return sub ? { id, n, sub } : null;
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}): Promise<Metadata> {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) return {};
  const bname = boardLabel(r.id);
  const label = r.sub.label;
  return pageMetadata({
    title: `${bname} ${classTitle(r.n)} ${titleLabel(label)} Paper 2027`,
    description: `${bname} ${classTitle(r.n)} ${label} board-pattern papers, model papers & online tests for 2027, on the official syllabus, with free PDF download.`,
    path: r.sub.path,
    noBrand: true,
    keywords: [
      `${bname} ${classTitle(r.n)} ${label} past papers`,
      `${classTitle(r.n)} ${label} model paper 2027`,
      `${classTitle(r.n)} ${label} guess paper`,
      `${label} online test`,
      `${classTitle(r.n)} ${label} paper pattern`,
    ],
  });
}

export default async function SubjectPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}) {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) notFound();
  const { id, n, sub } = r;
  const b = boardInfo(id);
  const bname = boardLabel(id);
  const label = sub.label;
  const pattern = getPattern(subject, n, id);
  const ov = pattern ? paperOverview(pattern) : null;
  const chapters = pattern?.chapters ?? [];
  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}`;
  const testHref = `/online-test?board=${id}&cls=${n}&subject=${subject}`;
  // Chapter-wise SEO pages (chapter-engine subjects only). Link each chapter chip to its page.
  const chapterPages = pattern && !isTaskPattern(pattern) ? seoChaptersFor(sub) : [];
  const chapterPath = new Map(chapterPages.map((c) => [c.no, c.path]));
  const medium = paperMedium(sub.key, pattern);
  const hasPastPapers = pastPapersList(sub.key).length > 0;
  const iq = importantQuestions(sub.key);
  const hasGuess = iq.mcq.length + iq.short.length + iq.long.length > 0;

  const faqs = subjectFaqs(id, n, subject, label);

  const crumbs = [
    { name: "Home", path: "/" },
    { name: bname, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: sub.path },
  ];

  const ld: object[] = [
    breadcrumbLd(crumbs),
    faqLd(faqs),
    courseLd({
      name: `${bname} ${classTitle(n)} ${label}`,
      description: `Board-pattern papers, model papers and tests for ${bname} ${classTitle(n)} ${label}, following the ${b.syllabus}.`,
      path: sub.path,
      subject: label,
    }),
  ];

  return (
    <div className="pbsite">
      <JsonLd data={ld} />
      <PageHero
        crumbs={crumbs}
        title={<>{bname} {classTitle(n)} {label}: Model Paper &amp; Online Test (2027)</>}
        lede={subjectIntro(id, n, label, ov ?? { totalMarks: 0, timeMin: 0, mcqCount: 0, chapterCount: chapters.length, rows: [], isChapterPaper: false })}
      />

      <main className="doc">

        <ExamDates board={id} boardName={boardLabel(id)} cls={n} />
        <div className="cta-box">
          <h3>
            Generate a {label} paper now
          </h3>
          <p>Full board pattern, fresh questions every time. 2 free papers every day.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center" }}>
            <Link href={genHref} className="btn-primary btn-lg">
              Create {label} Paper →
            </Link>
            <Link href={testHref} className="btn-secondary btn-lg" style={{ color: "#fff", borderColor: "rgba(255,255,255,.35)" }}>
              Take Online Test →
            </Link>
          </div>
        </div>

        {ov && (
          <>
            <div className="stats">
              <div className="stat">
                <div className="n">{ov.totalMarks}</div>
                <div className="l">Total marks</div>
              </div>
              <div className="stat">
                <div className="n">{fmtTime(ov.timeMin)}</div>
                <div className="l">Time allowed</div>
              </div>
              {ov.mcqCount > 0 && (
                <div className="stat">
                  <div className="n">{ov.mcqCount}</div>
                  <div className="l">MCQs</div>
                </div>
              )}
              <div className="stat">
                <div className="n">{ov.chapterCount}</div>
                <div className="l">Chapters in syllabus</div>
              </div>
            </div>

            {ov.rows.length > 0 && (
              <>
                <h2>
                  {bname} {classTitle(n)} {label} Paper Pattern 2027
                </h2>
                <p>
                  The {label} paper is of {ov.totalMarks} marks, to be solved in {fmtTime(ov.timeMin)}. It{" "}
                  {b.id === "punjab" ? "follows the official" : "is built on the"} {b.syllabus}:
                </p>
                <table className="ptable">
                  <thead>
                    <tr>
                      <th>Section</th>
                      <th>Questions</th>
                      <th style={{ textAlign: "right" }}>Marks</th>
                    </tr>
                  </thead>
                  <tbody>
                    {ov.rows.map((row) => (
                      <tr key={row.label}>
                        <td>{row.label}</td>
                        <td style={{ color: "var(--muted)" }}>{row.detail}</td>
                        <td className="num">{row.marks}</td>
                      </tr>
                    ))}
                    <tr className="total">
                      <td>Total</td>
                      <td></td>
                      <td className="num">{ov.totalMarks}</td>
                    </tr>
                  </tbody>
                </table>
              </>
            )}
          </>
        )}

        {chapters.length > 0 && (
          <>
            <h2>
              {label} Syllabus for {classTitle(n)} ({bname})
            </h2>
            <p>
              {/* TODO(Mian): your call, left as it is: "Chapters removed from the 2027 syllabus are marked and excluded by default." */}
              Papers are generated from the following chapters. Chapters removed from the 2027 syllabus are marked and
              excluded by default.
            </p>
            {pattern?.syllabus_note && <p className="pair-note">{pattern.syllabus_note}</p>}
            <div className="chips">
              {chapters.map((c) => {
                const href = chapterPath.get(c.no);
                const text = `${c.no}. ${c.name}`;
                return href ? (
                  <Link key={c.no} href={href} className={`chip chip-link ${c.excluded ? "excluded" : ""}`}>
                    {text}
                  </Link>
                ) : (
                  <span key={c.no} className={`chip ${c.excluded ? "excluded" : ""}`}>
                    {text}
                  </span>
                );
              })}
            </div>
            {chapterPages.length > 0 && (
              <p className="pair-note">Tap a chapter for its important short questions, MCQs and a free chapter test.</p>
            )}
          </>
        )}

        <h2>What you can create</h2>
        <p>
          With PaperBank you can build a full {label} board paper, a half-book test, or a chapter-wise class test,{" "}
          {medium === "all"
            ? "in English medium, Urdu medium, or both."
            : medium === "ur"
              ? "printed in Urdu, as the board sets it."
              : "in English."}{" "}
          Every paper can be downloaded as a print-ready PDF or an editable Word file, and the answer key is generated
          alongside.
        </p>

        {(hasPastPapers || hasGuess) && (
          <>
            <h2>More for {label}</h2>
            <div className="subj-grid">
              {hasPastPapers && (
                <Link href={`${sub.path}/past-papers`} className="subj-card">
                  <span className="t">Past Papers</span>
                  <span className="m">Real board papers to solve or remix</span>
                  <span className="m">Open →</span>
                </Link>
              )}
              {hasGuess && (
                <Link href={`${sub.path}/guess-paper`} className="subj-card">
                  <span className="t">Guess Paper</span>
                  <span className="m">{guessBasis(sub.key) === "textbook" ? "Most important questions from the textbook" : "Most important & most repeated questions"}</span>
                  <span className="m">Open →</span>
                </Link>
              )}
              <Link href={testHref} className="subj-card">
                <span className="t">Student Online Test</span>
                <span className="m">Free MCQ test with instant score</span>
                <span className="m">Open →</span>
              </Link>
            </div>
          </>
        )}

        <div className="cta-box">
          <h3>Ready to start?</h3>
          <p>
            Create your {bname} {classTitle(n)} {label} paper in seconds.
          </p>
          <Link href={genHref} className="btn-primary btn-lg">
            Create {label} Paper, Free →
          </Link>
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
      <StickyCta href={genHref} label={`Create ${label} Paper`} />
    </div>
  );
}
