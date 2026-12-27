import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { ExamDates } from "@/components/site/ExamDates";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo, boardLabel } from "@/lib/bank";
import { allPastPaperPages, pastPaperPagesFor, seoSubjectByParts, urduOf } from "@/lib/seoPapers";
import { pageMetadata, breadcrumbLd } from "@/lib/pageMeta";
import type { OldPaperItem } from "@/lib/types";
import { splitLtr } from "@/lib/paperLang";

export const dynamicParams = false;

export function generateStaticParams() {
  return allPastPaperPages().map((p) => ({
    board: p.sub.boardSlug,
    cls: p.sub.classSlug,
    subject: p.sub.subjectSlug,
    paper: p.slug,
  }));
}

function resolve(board: string, cls: string, subject: string, paper: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return null;
  const sub = seoSubjectByParts(id, n, subject);
  if (!sub) return null;
  const pages = pastPaperPagesFor(sub);
  const page = pages.find((p) => p.slug === paper);
  if (!page) return null;
  return { id, n, sub, page, pages };
}

/** "2.i" → "2 (i)", "5a" → "5 (a)", "1" → "1". */
function qno(no: string): string {
  const m = /^(\d+)\.?([a-z]+|[ivx]+)?$/i.exec(no.trim());
  return m && m[2] ? `${m[1]} (${m[2]})` : no;
}

/** "Lahore Board" for a known city, otherwise the board's own name ("Punjab Board"). */
function paperBoardName(city: string, fallback: string) {
  return city ? `${city} Board` : fallback;
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string; paper: string }>;
}): Promise<Metadata> {
  const { board, cls, subject, paper } = await params;
  const r = resolve(board, cls, subject, paper);
  if (!r) return {};
  const { n, sub, page } = r;
  const b = boardInfo(r.id);
  const bn = paperBoardName(page.city, b.name);
  const items = page.paper.items;
  const count = (t: string) => items.filter((i) => i.type === t).length;
  return pageMetadata({
    title: `${bn} ${classTitle(n)} ${titleLabel(sub.label)} Past Paper ${page.paper.year} (Group ${page.group})`,
    description: `${bn} ${classTitle(n)} ${sub.label} ${page.paper.year} Group ${page.group} annual paper in full: ${count("mcq")} MCQs with answers, ${count("short")} short and ${count("long")} long questions. Remix it for the 2027 syllabus free on PaperBank.`,
    path: page.path,
    noBrand: true,
    keywords: [
      `${bn} ${classTitle(n)} ${sub.label} past paper ${page.paper.year}`,
      `${classTitle(n)} ${sub.label} past paper ${page.paper.year} group ${page.group === "I" ? 1 : 2}`,
      `${page.city || b.name} board ${classTitle(n)} ${sub.label} paper ${page.paper.year}`,
    ],
  });
}

function Question({ item, subKey }: { item: OldPaperItem; subKey: string }) {
  const ur = urduOf(subKey, item.q);
  return (
    <>
      <p className="qa-q">
        <span className="pp-no">{qno(item.no)}</span> {item.q.replace(/```/g, "").replace(/\*\*/g, "")}
        {item.marks ? <span className="pp-marks"> ({item.marks} marks)</span> : null}
      </p>
      {ur && (
        <p className="pp-ur" dir="rtl" lang="ur">
          {splitLtr(ur.replace(/\*\*/g, "")).map((part, k) => (part.ltr ? <span key={k} dir="ltr">{part.t}</span> : <span key={k}>{part.t}</span>))}
        </p>
      )}
      <p className="pp-meta">
        {(item.asked ?? 0) >= 2 && <span className="pp-tag">Asked in {item.asked} board papers</span>}
        {item.st === "rem" && <span className="pp-tag pp-off">Not in 2027 syllabus</span>}
        {item.st === "old" && <span className="pp-tag pp-off">Old textbook only</span>}
      </p>
    </>
  );
}

export default async function PastPaperPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string; paper: string }>;
}) {
  const { board, cls, subject, paper } = await params;
  const r = resolve(board, cls, subject, paper);
  if (!r) notFound();
  const { id, n, sub, page, pages } = r;
  const b = boardInfo(id);
  const label = sub.label;
  const bn = paperBoardName(page.city, b.name);
  const p = page.paper;
  const mcqs = p.items.filter((i) => i.type === "mcq");
  const shorts = p.items.filter((i) => i.type === "short");
  const longs = p.items.filter((i) => i.type === "long");
  const offSyllabus = p.items.filter((i) => i.st !== "cur").length;
  const book = p.year >= 2026 ? "the new (2025-26) textbook" : "the old textbook";
  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}&view=oldpapers`;
  const title = `${bn} ${classTitle(n)} ${label} Past Paper ${p.year} (Group ${page.group})`;

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: sub.path },
    { name: "Past Papers", path: `${sub.path}/past-papers` },
    { name: `${p.year} ${page.city ? `${page.city} ` : ""}Group ${page.group}`, path: page.path },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>{title}</>}
        lede={<>
          The {p.board || b.name} {classTitle(n)} {label} annual paper of {p.year}, Group {page.group}, typed in full from the
          printed paper: {mcqs.length} MCQs with answers, {shorts.length} short and {longs.length} long questions. It was set
          from {book}.
        </>}
      />

      <main className="doc">
        <ExamDates board={id} boardName={boardLabel(id)} cls={n} />
        <div className="cta-box">
          <h3>Remix this paper for 2027</h3>
          <p>Same layout and chapters, fresh questions from the 2027 syllabus. Print it or save it as PDF or Word.</p>
          <Link href={genHref} className="btn-primary btn-lg">Remix or Print This Paper →</Link>
        </div>

        {offSyllabus > 0 && (
          <p className="pair-note">
            {offSyllabus} of the {p.items.length} questions are on topics that are not in the 2027 syllabus; they are marked below.
          </p>
        )}

        {mcqs.length > 0 && (
          <>
            <h2>Objective: {mcqs.length} MCQs</h2>
            <ol className="mcq-list pp-list">
              {mcqs.map((i) => (
                <li key={i.id}>
                  <Question item={i} subKey={sub.key} />
                  <ul className="mcq-opts">
                    {i.o?.map((o, j) => (
                      <li key={j} className={j === i.a ? "correct" : ""}>{String.fromCharCode(65 + j)}. {o}</li>
                    ))}
                  </ul>
                  <p className="qa-a mcq-ans">
                    {typeof i.a === "number" && i.o?.[i.a]
                      ? <>Answer: {String.fromCharCode(65 + i.a)}. {i.o[i.a]}</>
                      : <>Answer not clear on the printed paper.</>}
                  </p>
                </li>
              ))}
            </ol>
          </>
        )}

        {shorts.length > 0 && (
          <>
            <h2>Short questions ({shorts.length})</h2>
            <ol className="qa-list pp-list">
              {shorts.map((i) => (
                <li key={i.id}><Question item={i} subKey={sub.key} /></li>
              ))}
            </ol>
          </>
        )}

        {longs.length > 0 && (
          <>
            <h2>Long questions ({longs.length} parts)</h2>
            <ol className="qa-list pp-list">
              {longs.map((i) => (
                <li key={i.id}><Question item={i} subKey={sub.key} /></li>
              ))}
            </ol>
          </>
        )}

        <div className="cta-box">
          <h3>Practise more {label} papers</h3>
          <p>Make a full board paper, a chapter test or a guess paper of the most repeated questions, free.</p>
          <Link href={genHref} className="btn-primary btn-lg">Open the Paper Generator →</Link>
        </div>

        {pages.length > 1 && (
          <>
            <h2>Other {classTitle(n)} {label} past papers</h2>
            <div className="chips">
              {pages.filter((o) => o.slug !== page.slug).map((o) => (
                <Link key={o.slug} href={o.path} className="chip">{o.label}</Link>
              ))}
            </div>
          </>
        )}

        <p className="pair-note">
          Back to all <Link className="inline" href={`${sub.path}/past-papers`}>{b.name} {classTitle(n)} {label} past papers</Link>.
        </p>
      </main>

      <SiteFooter />
      <StickyCta href={genHref} label={`Remix ${p.year} paper`} />
    </div>
  );
}
