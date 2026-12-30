import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../site.css";
import { PageHero } from "@/components/site/PageHero";
import { ExamDates } from "@/components/site/ExamDates";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { seoBoards, seoClasses, boardIdFromSlug, classFromSlug, classTitle, classContextFlat } from "@/lib/seo";
import { boardInfo, boardLabel } from "@/lib/bank";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  const out: { board: string; cls: string }[] = [];
  for (const b of seoBoards()) for (const c of seoClasses(b.id)) out.push({ board: b.slug, cls: c.slug });
  return out;
}

export async function generateMetadata({ params }: { params: Promise<{ board: string; cls: string }> }): Promise<Metadata> {
  const { board, cls } = await params;
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) return {};
  const bname = boardLabel(id);
  return pageMetadata({
    // PCTB Class 6-7 have no board exam, so there are no past papers to promise there.
    title: `${bname} ${classTitle(n)} ${id === "pctb" && n < 8 ? "Term Papers" : "Past Papers"} 2027`,
    description: `${bname} ${classTitle(n)} board-pattern papers, model papers & online tests for all subjects (${classContextFlat(n)}), on the 2027 syllabus. Free.`,
    path: `/${board}/${cls}`,
    noBrand: true,
    keywords: [`${bname} ${classTitle(n)} ${id === "pctb" && n < 8 ? "term papers" : "past papers"}`, `${classTitle(n)} model papers`, `${classTitle(n)} guess papers 2027`],
  });
}

export default async function ClassPage({ params }: { params: Promise<{ board: string; cls: string }> }) {
  const { board, cls } = await params;
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n) notFound();
  const b = boardInfo(id);
  const bname = boardLabel(id);
  const klass = seoClasses(id).find((c) => c.cls === n);
  if (!klass) notFound();

  const faqs = [
    {
      q: `What subjects are available for ${bname} ${classTitle(n)}?`,
      a: `PaperBank offers ${klass.subjects.map((s) => s.label).join(", ")} for ${bname} ${classTitle(n)} (${classContextFlat(n)}).`,
    },
    {
      q: `How do I make a ${bname} ${classTitle(n)} model paper?`,
      a: `Choose a subject below, then click generate. You get a full ${classTitle(n)} board-pattern paper matching the official 2027 marks scheme, ready to download or print.`,
    },
    {
      q: `Are ${classTitle(n)} papers based on the 2027 syllabus?`,
      a: `Yes. Every paper follows the ${b.syllabus}. Topics removed from the current syllabus are marked, so papers only cover examinable content.`,
    },
  ];

  const crumbs = [
    { name: "Home", path: "/" },
    { name: bname, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>{bname} {classTitle(n)} {id === "pctb" && n < 8 ? "Term Papers" : "Past Papers"} &amp; Model Papers (2027)</>}
        lede={<>
          Generate board-pattern papers, model papers and chapter-wise tests for {bname} {classTitle(n)} (
          {classContextFlat(n)}). Every paper is built on the {b.syllabus}
          {/* TODO(Mian): your call, left as it is: "follows the exact marks distribution of the real examination" */}
          {b.id === "punjab" ? ", and follows the exact marks distribution of the real examination." : b.syllabus.includes("paper pattern") ? "." : ", and follows the board's paper pattern."}
        </>}
      />

      <main className="doc doc-wide">

        <ExamDates board={id} boardName={boardLabel(id)} cls={n} />
        <h2>Choose a subject</h2>
        <div className="subj-grid">
          {klass.subjects.map((s) => (
            <Link key={s.key} href={s.path} className={`subj-card ${s.available ? "" : "soon"}`}>
              <span className="t">{s.label}</span>
              <span className="m">
                {bname} {classTitle(n)}
              </span>
              <span className="m">{s.available ? "Generate paper →" : "Coming soon"}</span>
            </Link>
          ))}
        </div>

        <div className="cta-box">
          <h3>
            Create a {bname} {classTitle(n)} paper
          </h3>
          <p>Pick a subject above, or open the generator directly.</p>
          <Link href="/generator" className="btn-primary">
            Open Paper Generator →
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
      <StickyCta href="/generator" label="Create Paper" />
    </div>
  );
}
