import Link from "next/link";
import type { Metadata } from "next";
import { notFound } from "next/navigation";
import "../../../../site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { SiteScripts } from "@/components/site/SiteScripts";
import { PairingScheme } from "@/components/site/PairingScheme";
import { PrintButton } from "@/components/site/PrintButton";
import { PatternBasisNote } from "@/components/site/PatternBasisNote";
import { patternBasis } from "@/lib/patternBasis";
import { JsonLd } from "@/components/JsonLd";
import { allSeoSubjects, boardIdFromSlug, classFromSlug, classTitle, titleLabel } from "@/lib/seo";
import { boardInfo, getPattern } from "@/lib/bank";
import { pageMetadata, breadcrumbLd } from "@/lib/pageMeta";

export const dynamicParams = false;

export function generateStaticParams() {
  // Class 6–8 (PCTB) has no official pairing scheme, so skip those subjects.
  return allSeoSubjects()
    .filter((s) => !s.key.startsWith("pctb-"))
    .map((s) => {
      const [, board, cls, subject] = s.path.split("/");
      return { board, cls, subject };
    });
}

function resolve(board: string, cls: string, subject: string) {
  const id = boardIdFromSlug(board);
  const n = classFromSlug(cls);
  if (!id || !n || id === "pctb") return null;
  const pattern = getPattern(subject, n, id);
  if (!pattern) return null;
  const label = titleLabel(pattern.label ?? subject);
  const basis = patternBasis(id, n, subject);
  return { id, n, subject, pattern, label, basis };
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
  const official = r.basis.kind === "official";
  const meta = pageMetadata({
    title: official
      ? `${b.name} ${classTitle(r.n)} ${r.label} Pairing Scheme 2027 (Paper Pattern)`
      : `${b.name} ${classTitle(r.n)} ${r.label} Paper Pattern 2027 (Pairing Scheme Guide)`,
    description: official
      ? `${b.name} ${classTitle(r.n)} ${r.label} pairing scheme / paper pattern 2027 from the board's official scheme: total marks, time and which chapters each question comes from. Download PDF free on PaperBank.`
      : `${b.name} ${classTitle(r.n)} ${r.label} paper pattern 2027: total marks, time and sections, and where the board's own paper comes from. The board publishes no official pairing scheme for it; we say what is the board's and what is ours.`,
    path: `/${board}/${cls}/${subject}/pairing-scheme`,
    noBrand: true,
    keywords: [
      `${b.name} ${classTitle(r.n)} ${r.label} pairing scheme 2027`,
      `${classTitle(r.n)} ${r.label} paper pattern`,
      `${r.label} paper scheme ${classTitle(r.n)}`,
    ],
  });
  // A page that does not match the board's own model paper yet stays out of search until it is rebuilt.
  return r.basis.differs ? { ...meta, robots: { index: false, follow: true } } : meta;
}

export default async function SubjectPairingPage({
  params,
}: {
  params: Promise<{ board: string; cls: string; subject: string }>;
}) {
  const { board, cls, subject } = await params;
  const r = resolve(board, cls, subject);
  if (!r) notFound();
  const { id, n, pattern, label, basis } = r;
  const official = basis.kind === "official";
  const b = boardInfo(id);
  const genHref = `/generator?board=${id}&cls=${n}&subject=${subject}&view=board&src=board`;

  const crumbs = [
    { name: "Home", path: "/" },
    { name: b.name, path: `/${board}` },
    { name: classTitle(n), path: `/${board}/${cls}` },
    { name: label, path: `/${board}/${cls}/${subject}` },
    { name: "Pairing Scheme", path: `/${board}/${cls}/${subject}/pairing-scheme` },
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
          <h1>{b.name} {classTitle(n)} {label}: {official ? "Pairing Scheme 2027" : "Paper Pattern 2027"}</h1>
          <p className="lede">
            {official
              ? `The official pairing scheme for ${label}: total marks, time, and exactly which chapters each question comes from. Based on the ${b.syllabus}.`
              : `The 2027 paper pattern for ${label}: total marks, time and sections. The board publishes no official chapter-wise pairing scheme for it, so the box below says what comes from the board and what is PaperBank's.`}
          </p>
          <div className="cta-row">
            <Link href={genHref} className="btn btn-lg">Make a {label} paper</Link>
            <PrintButton label="Download PDF" />
          </div>
        </div>
      </section>

      <main className="doc doc-wide">
        <PatternBasisNote basis={basis} />
        <div className="pair-block pair-single">
          <PairingScheme pattern={pattern} />
        </div>

        <div className="cta-box">
          <h3>Generate a full {label} paper on this pattern</h3>
          <p>PaperBank builds a complete model paper that follows this exact scheme, fresh every time.</p>
          <Link href={genHref} className="btn-primary btn-lg">Create {label} Paper →</Link>
        </div>

        <p className="pair-note">
          See the full{" "}
          <Link className="inline" href={`/${board}/pairing-scheme`}>{b.name} {official ? "pairing scheme" : "paper patterns"} (all subjects)</Link>.
        </p>
      </main>

      <SiteFooter />
      <StickyCta href={genHref} label={`${label} Paper`} />
      <SiteScripts />
    </div>
  );
}
