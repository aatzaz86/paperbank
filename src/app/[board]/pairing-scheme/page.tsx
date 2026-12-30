import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { SiteScripts } from "@/components/site/SiteScripts";
import { PairingScheme } from "@/components/site/PairingScheme";
import { PrintButton } from "@/components/site/PrintButton";
import { PatternBasisNote, basisTag } from "@/components/site/PatternBasisNote";
import { patternBasis, BOARD_SCHEME_SUMMARY } from "@/lib/patternBasis";
import { JsonLd } from "@/components/JsonLd";
import { seoBoards, boardIdFromSlug, allSeoSubjects } from "@/lib/seo";
import { boardInfo, getPattern } from "@/lib/bank";
import { pageMetadata, breadcrumbLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  // Class 6–8 (PCTB) has no board exam / official pairing scheme, so skip it.
  return seoBoards().filter((b) => b.id !== "pctb").map((b) => ({ board: b.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ board: string }> }): Promise<Metadata> {
  const { board } = await params;
  const id = boardIdFromSlug(board);
  if (!id) return {};
  const b = boardInfo(id);
  const official = id === "punjab";
  return pageMetadata({
    title: official
      ? `${b.name} Pairing Scheme 2027 (Paper Pattern, All Classes)`
      : `${b.name} Paper Pattern 2027 (Pairing Scheme Guide, All Classes)`,
    description: official
      ? `Complete ${b.name} pairing scheme / paper pattern for 2027: marks, time and which chapters each question comes from, for every class and subject. Free on PaperBank.`
      : `${b.name} paper pattern 2027 for every class and subject: marks, time and sections, and for each one whether it comes from the board's model paper, its past papers or is PaperBank's estimate.`,
    path: `/${board}/pairing-scheme`,
    noBrand: true,
    keywords: [`${b.name} pairing scheme 2027`, `${b.name} paper pattern`, `${b.name} paper scheme`, "pairing scheme 9th 10th 11th 12th"],
  });
}

export default async function PairingSchemePage({ params }: { params: Promise<{ board: string }> }) {
  const { board } = await params;
  const id = boardIdFromSlug(board);
  if (!id || id === "pctb") notFound();
  const b = boardInfo(id);

  // Build classes → subjects (with pattern) for this board, from the real pattern data.
  const subs = allSeoSubjects().filter((s) => s.path.startsWith(`/${board}/`));
  const classes = [...new Set(subs.map((s) => s.cls))].sort((a, b) => a - b);
  const byClass = classes.map((cls) => ({
    cls,
    subjects: subs
      .filter((s) => s.cls === cls)
      .map((s) => ({ label: s.label, path: s.path, pattern: getPattern(s.subject, s.cls, id), basis: patternBasis(id, s.cls, s.subject) }))
      .filter((s): s is { label: string; path: string; pattern: NonNullable<ReturnType<typeof getPattern>>; basis: ReturnType<typeof patternBasis> } => Boolean(s.pattern)),
  }));

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
    { name: "Pairing Scheme", path: `/${board}/pairing-scheme` },
  ];

  return (
    <div className="pbsite no-js">
      <JsonLd data={breadcrumbLd(crumbs)} />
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
          <h1>{b.name} {id === "punjab" ? "Pairing Scheme 2027" : "Paper Pattern 2027"}</h1>
          <p className="lede">
            {id === "punjab"
              ? `The official pairing scheme for every class and subject: total marks, time, and exactly which chapters each question comes from. Tap a subject to open its scheme. Based on the ${b.syllabus}.`
              : `The 2027 paper pattern for every class and subject: total marks, time and sections. Tap a subject to open it; each one says what comes from the board and what is PaperBank's.`}
          </p>
          {BOARD_SCHEME_SUMMARY[id] && <p className="lede pair-board-note">{BOARD_SCHEME_SUMMARY[id]}</p>}
          <div className="cta-row">
            <Link href="/generator" className="btn btn-lg">Make a paper on this pattern</Link>
            <PrintButton label="Download PDF" />
          </div>
        </div>
      </section>

      <div className="tabs">
        <div className="wrap">
          <ul>
            {byClass.map((c) => (
              <li key={c.cls}><a href={`#cls-${c.cls}`}>Class {c.cls}</a></li>
            ))}
          </ul>
        </div>
      </div>

      <main className="classes">
        <div className="wrap">
          {byClass.map((c) => (
            <section key={c.cls} id={`cls-${c.cls}`} className="class-block">
              <div className="class-head">
                <h2>{b.name} Class {c.cls}: {id === "punjab" ? "Pairing Scheme" : "Paper Pattern"}</h2>
                <p>{c.subjects.length} subjects</p>
              </div>
              <div className="faq">
                {c.subjects.map((s) => (
                  <details key={s.label}>
                    <summary>
                      {s.label} <span className="pair-sum">· {s.pattern.total} marks</span>
                      {id !== "punjab" && <span className={`pair-tag pair-tag-${s.basis.differs ? "differs" : s.basis.kind}`}>{basisTag(s.basis)}</span>}
                    </summary>
                    <div className="ans">
                      {id !== "punjab" && <PatternBasisNote basis={s.basis} compact />}
                      <PairingScheme pattern={s.pattern} />
                      <p className="pair-dl">
                        <Link className="btn btn-sm" href={`${s.path}/pairing-scheme?print=1`} rel="nofollow">
                          Download {s.label} PDF ↓
                        </Link>
                      </p>
                    </div>
                  </details>
                ))}
              </div>
            </section>
          ))}
        </div>
      </main>

      <section className="band">
        <div className="wrap band-in">
          <div>
            <h2>Build a paper on this pattern</h2>
            <p>PaperBank generates a full model paper on this pattern automatically.</p>
          </div>
          <Link href="/generator" className="btn btn-lg">Open Paper Generator</Link>
        </div>
      </section>

      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
      <SiteScripts />
    </div>
  );
}
