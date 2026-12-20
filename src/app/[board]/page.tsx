import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { seoBoards, seoClasses, boardIdFromSlug, COMING_SOON_BOARDS } from "@/lib/seo";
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
    title: `${b.name} Past Papers & Model Papers 2027`,
    description: `${b.name} board-pattern papers, model papers & online tests — every class and subject, on the 2027 syllabus. Free to start on PaperBank.`,
    path: `/${board}`,
    noBrand: true,
    keywords: [`${b.name} past papers`, `${b.name} model papers`, `${b.name} guess papers 2027`, `${b.name} online test`],
  });
}

export default async function BoardPage({ params }: { params: Promise<{ board: string }> }) {
  const { board } = await params;
  const id = boardIdFromSlug(board);
  if (!id) notFound();
  const b = boardInfo(id);
  const classes = seoClasses(id);
  const subjectPaperCount = classes.reduce((n, c) => n + c.subjects.filter((s) => s.available).length, 0);
  const otherLive = seoBoards().filter((x) => x.id !== id);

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
    <div className="pbsite no-js">
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(faqs)]} />
      <SiteHeader variant="hero" />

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
              <h1>{b.name} Past Papers, Model Papers &amp; Online Tests (2027)</h1>
              <p className="lede">
                Generate board-pattern papers, model papers and chapter-wise tests for {b.full}. Every paper is built on the{" "}
                {b.syllabus} and follows the exact marks distribution of the real examination.
              </p>
              <div className="cta-row">
                <Link href="/generator" className="btn btn-lg">Create a Paper, Free</Link>
                <Link href={`/${board}/pairing-scheme`} className="btn btn-lg btn-ghost">Pairing Scheme 2027</Link>
              </div>
            </div>
            <dl className="facts">
              <div><dt>Classes</dt><dd>{classes.map((c) => c.cls).join(", ")}</dd></div>
              <div><dt>Subject papers</dt><dd>{subjectPaperCount}+</dd></div>
              <div><dt>Syllabus</dt><dd>2027</dd></div>
              <div><dt>Download</dt><dd>PDF &amp; Word</dd></div>
            </dl>
          </div>
        </div>
      </section>

      {/* Sticky class tabs */}
      <div className="tabs">
        <div className="wrap">
          <ul>
            {classes.map((c) => (
              <li key={c.cls}><a href={`#cls-${c.cls}`}>{c.title}</a></li>
            ))}
          </ul>
        </div>
      </div>

      <main className="classes">
        <div className="wrap">
          {classes.map((c) => (
            <section key={c.cls} id={`cls-${c.cls}`} className="class-block">
              <div className="class-head">
                <h2>
                  <Link href={c.path} style={{ color: "inherit", textDecoration: "none" }}>{b.name} {c.title}</Link>
                </h2>
                <p>{c.context} · {c.subjects.filter((s) => s.available).length} subjects</p>
              </div>
              <ul className="subj">
                {c.subjects.map((s) => (
                  <li key={s.key}>
                    <Link href={s.path} className={s.available ? "" : "soon"}>
                      {s.label}
                      <span>{s.available ? "Generate paper →" : "Coming soon"}</span>
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          ))}
        </div>
      </main>

      {/* Other boards */}
      <section className="others">
        <div className="wrap">
          <div className="sec-head">
            <h2>Other boards &amp; tools</h2>
            <Link href="/generator" className="link-arrow">Open the generator</Link>
          </div>
          <ul className="mini-boards">
            {otherLive.map((x) => (
              <li key={x.id}>
                <Link href={x.path}>{x.name}<span>{x.subjectCount}+ subject papers</span></Link>
              </li>
            ))}
            {COMING_SOON_BOARDS.map((x) => (
              <li key={x.id}>
                <Link href={x.path}>{x.name}<span>Coming soon</span></Link>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* CTA band */}
      <section className="band">
        <div className="wrap band-in">
          <div>
            <h2>Create a {b.name} paper now</h2>
            <p>Pick a class and subject above, or open the generator directly.</p>
          </div>
          <Link href="/generator" className="btn btn-lg">Open Paper Generator</Link>
        </div>
      </section>

      {/* FAQ */}
      <section className="answers">
        <div className="wrap ans-grid">
          <div>
            <p className="kicker">Answers</p>
            <h2>{b.name} — frequently asked questions</h2>
          </div>
          <div className="faq">
            {faqs.map((f) => (
              <details key={f.q}>
                <summary>{f.q}</summary>
                <div className="ans">{f.a}</div>
              </details>
            ))}
          </div>
        </div>
      </section>

      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
      <SiteScripts />
    </div>
  );
}
