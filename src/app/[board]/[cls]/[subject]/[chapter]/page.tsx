import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { ChapterGuess } from "@/components/site/ChapterGuess";
import { boardIdFromSlug, classFromSlug, classTitle, titleLabel, chapterNoFromSlug } from "@/lib/seo";
import { boardInfo, boardLabel } from "@/lib/bank";
import { chapterEngineSubjects, seoChaptersFor, chapterContent } from "@/lib/seoChapters";
import { allSeoSubjects } from "@/lib/seo";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return chapterEngineSubjects().flatMap((s) =>
    seoChaptersFor(s).map((c) => ({ board: s.boardSlug, cls: s.classSlug, subject: s.subjectSlug, chapter: c.slug })),
  );
}

function resolve(board: string, cls: string, subject: string, chapter: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = allSeoSubjects().find((s) => s.board === id && s.cls === n && s.subject === subject);
  if (!sub) return null;
  const no = chapterNoFromSlug(chapter);
  if (no == null) return null;
  const ch = seoChaptersFor(sub).find((c) => c.no === no);
  // Only the exact canonical slug renders — any other spelling 404s, so there is one URL per chapter.
  if (!ch || ch.slug !== chapter) return null;
  return { id, n, sub, ch };
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string; chapter: string }>;
}): Promise<Metadata> {
  const { board, cls, subject, chapter } = await params;
  const r = resolve(board, cls, subject, chapter);
  if (!r) return {};
  const bname = boardLabel(r.id);
  const label = titleLabel(r.sub.label);
  return pageMetadata({
    title: `${classTitle(r.n)} ${label} Chapter ${r.ch.no} ${r.ch.name} — Short Questions & Test`,
    description: `${bname} ${classTitle(r.n)} ${r.sub.label} Chapter ${r.ch.no} (${r.ch.name}): important short questions, MCQs and a free online test for the 2027 exam. Make a chapter paper on PaperBank.`,
    path: r.ch.path,
    noBrand: true,
    keywords: [
      `${classTitle(r.n)} ${r.sub.label} chapter ${r.ch.no} short questions`,
      `${r.ch.name} ${r.sub.label} ${classTitle(r.n)} MCQs`,
      `${classTitle(r.n)} ${r.sub.label} chapter ${r.ch.no} online test`,
      `${r.ch.name} important questions 2027`,
    ],
  });
}

export default async function ChapterPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string; chapter: string }>;
}) {
  const { board, cls, subject, chapter } = await params;
  const r = resolve(board, cls, subject, chapter);
  if (!r) notFound();
  const { id, n, sub, ch } = r;
  const b = boardInfo(id);
  const bname = boardLabel(id);
  const label = sub.label;
  const { topics, shortQs, mcqs } = chapterContent(sub, ch.no);

  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}&view=test&src=chapter`;
  const testHref = `/online-test?board=${id}&cls=${n}&subject=${subject}`;

  const guessTopics = topics.map((t) => `${t.label ?? t.sec} ${t.name}`.trim());
  const guessTitle = `${classTitle(n)} ${label} — Chapter ${ch.no}: ${ch.name}`;
  const guessSub = `${bname} · Important short questions & MCQs · ${b.syllabus}`;
  const guessFile = `${classTitle(n)}-${label}-Ch${ch.no}-Guess-Questions.pdf`.replace(/[^\w.-]+/g, "-");

  const crumbs = [
    { name: "Home", path: "/" },
    { name: bname, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: sub.path },
    { name: `Chapter ${ch.no}`, path: ch.path },
  ];

  const faqs = [
    {
      q: `What are the most important questions in ${label} Chapter ${ch.no} (${ch.name})?`,
      a: `The important short questions and MCQs from ${ch.name} are listed on this page. You can also generate a full chapter test on PaperBank, with a fresh set of questions every time, for the ${b.syllabus}.`,
    },
    {
      q: `How can I take an online test of ${classTitle(n)} ${label} Chapter ${ch.no}?`,
      a: `Open the online test, choose ${bname}, ${classTitle(n)} and ${label}, and pick Chapter ${ch.no} (${ch.name}) to attempt a free MCQ test with an instant score.`,
    },
    {
      q: `Is this chapter in the 2027 syllabus?`,
      a: ch.excluded
        ? `${ch.name} is not part of the 2027 smart-syllabus paper, but you can still practise it here and include it in your own paper if you wish.`
        : `Yes. ${ch.name} is part of the ${classTitle(n)} ${label} syllabus for the 2027 board exam.`,
    },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>{classTitle(n)} {label} — Chapter {ch.no}: {ch.name}</>}
        lede={`Important short questions, MCQs and a free online test for ${bname} ${classTitle(n)} ${label} Chapter ${ch.no} (${ch.name}), on the 2027 syllabus. Make a full chapter paper in seconds.`}
      />

      <main className="doc">
        <div className="cta-box">
          <h3>Make a {ch.name} chapter paper or test</h3>
          <p>A fresh chapter test, on the exact board pattern, every time. 2 free papers every day.</p>
          <div style={{ display: "flex", gap: 12, flexWrap: "wrap", justifyContent: "center" }}>
            <Link href={genHref} className="btn-primary btn-lg">Create Chapter Paper →</Link>
            <Link href={testHref} className="btn-secondary btn-lg" style={{ color: "#fff", borderColor: "rgba(255,255,255,.35)" }}>
              Take Online Test →
            </Link>
          </div>
        </div>

        {topics.length > 0 && (
          <>
            <h2>Topics in {ch.name}</h2>
            <p>Chapter {ch.no} of {classTitle(n)} {label} ({bname}) covers these topics:</p>
            <div className="chips">
              {topics.map((t) => (
                <span key={t.sec} className="chip">{t.label ?? t.sec} {t.name}</span>
              ))}
            </div>
          </>
        )}

        {shortQs.length > 0 && (
          <>
            <h2>{label} Chapter {ch.no} Short Questions</h2>
            <p>Important short questions from {ch.name}, with brief answers to revise quickly. Practise many more in the generator.</p>
            <ol className="qa-list">
              {shortQs.map((q, i) => (
                <li key={i}>
                  <p className="qa-q">{q.q}</p>
                  {q.ans && <p className="qa-a">{q.ans}</p>}
                </li>
              ))}
            </ol>
          </>
        )}

        {mcqs.length > 0 && (
          <>
            <h2>{label} Chapter {ch.no} MCQs</h2>
            <p>Sample multiple-choice questions from {ch.name}, with the correct answer under each. Take the full online test for your score.</p>
            <ol className="mcq-list">
              {mcqs.map((q, i) => (
                <li key={i}>
                  <p className="qa-q">{q.q}</p>
                  <ul className="mcq-opts">
                    {q.options?.map((o, j) => (
                      <li key={j} className={j === q.answer ? "correct" : ""}>
                        {String.fromCharCode(65 + j)}. {o}
                      </li>
                    ))}
                  </ul>
                  {typeof q.answer === "number" && q.options?.[q.answer] && (
                    <p className="qa-a mcq-ans">
                      Answer: {String.fromCharCode(65 + q.answer)}. {q.options[q.answer]}
                    </p>
                  )}
                </li>
              ))}
            </ol>
          </>
        )}

        {(shortQs.length > 0 || mcqs.length > 0) && (
          <div className="guess-box">
            <h2 style={{ marginTop: 0 }}>Download {ch.name} guess questions</h2>
            <p>Save the important short questions and MCQs of this chapter as a PDF, or send it to your class on WhatsApp — free.</p>
            <ChapterGuess
              title={guessTitle}
              subtitle={guessSub}
              topics={guessTopics}
              shortQs={shortQs}
              mcqs={mcqs}
              fileName={guessFile}
            />
          </div>
        )}

        <div className="cta-box">
          <h3>Practise the whole chapter free</h3>
          <p>Generate unlimited {ch.name} papers and tests, download as PDF or Word.</p>
          <Link href={genHref} className="btn-primary btn-lg">Create Chapter Paper →</Link>
        </div>

        <p className="pair-note">
          Back to <Link className="inline" href={sub.path}>{bname} {classTitle(n)} {label}</Link>.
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
      <StickyCta href={genHref} label={`${label} Ch ${ch.no} Paper`} />
    </div>
  );
}
