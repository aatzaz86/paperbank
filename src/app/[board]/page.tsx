import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { Breadcrumb } from "@/components/site/Breadcrumb";
import { JsonLd } from "@/components/JsonLd";
import { seoBoards, seoClasses, boardIdFromSlug } from "@/lib/seo";
import { boardInfo } from "@/lib/bank";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  return seoBoards().map((b) => ({ board: b.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ board: string }> }): Promise<Metadata> {
  const { board } = await params;
  const id = boardIdFromSlug(board);
  if (!id) return {};
  const b = boardInfo(id);
  return pageMetadata({
    title: `${b.name} Past Papers, Model Papers & Online Tests 2027`,
    description: `Generate ${b.name} board-pattern papers, model papers and online tests for every class and subject, built on the ${b.syllabus}. Free to start on PaperBank.`,
    path: `/${board}`,
    keywords: [`${b.name} past papers`, `${b.name} model papers`, `${b.name} guess papers 2027`, `${b.name} online test`],
  });
}

export default async function BoardPage({ params }: { params: Promise<{ board: string }> }) {
  const { board } = await params;
  const id = boardIdFromSlug(board);
  if (!id) notFound();
  const b = boardInfo(id);
  const classes = seoClasses(id);

  const faqs = [
    {
      q: `What is the ${b.name}?`,
      a: `${b.full}. Its papers are used in: ${b.covers}. The syllabus follows the ${b.syllabus}.`,
    },
    {
      q: `How do I generate a ${b.name} model paper for 2027?`,
      a: `Choose your class and subject on PaperBank, then click generate. You get a full board-pattern paper that matches the official marks scheme, ready to download as PDF or Word.`,
    },
    {
      q: `Which classes does ${b.name} cover on PaperBank?`,
      a: `PaperBank currently covers ${classes.map((c) => c.title).join(", ")} for ${b.name}, across all major subjects.`,
    },
  ];

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
  ];

  return (
    <div className="site">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <SiteHeader />
      <Breadcrumb items={crumbs} />

      <main className="doc doc-wide">
        <h1>{b.name} Past Papers, Model Papers &amp; Online Tests (2027)</h1>
        <p className="lede">
          Generate board-pattern papers, model papers and chapter-wise tests for {b.full}. Every paper is built on the{" "}
          {b.syllabus} and follows the exact marks distribution of the real examination. Used across {b.covers}.
        </p>

        {classes.map((c) => (
          <section key={c.cls}>
            <h2>
              <Link href={c.path} className="inline" style={{ textDecoration: "none" }}>
                {b.name} {c.title}
              </Link>{" "}
              <span style={{ fontWeight: 400, color: "var(--muted)", fontSize: 16 }}>— {c.context}</span>
            </h2>
            <div className="subj-grid">
              {c.subjects.map((s) => (
                <Link key={s.key} href={s.path} className={`subj-card ${s.available ? "" : "soon"}`}>
                  <span className="t">{s.label}</span>
                  <span className="m">
                    {b.name} {c.title}
                  </span>
                  <span className="m">{s.available ? "Generate paper →" : "Coming soon"}</span>
                </Link>
              ))}
            </div>
          </section>
        ))}

        <div className="cta-box">
          <h3>Create a {b.name} paper now</h3>
          <p>Pick a class and subject above, or open the generator directly.</p>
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
