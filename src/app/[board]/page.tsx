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
import { boardMediumText } from "@/lib/seoPapers";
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
    description: `${b.name} board-pattern papers, model papers and online tests for every class and subject, on the 2027 syllabus. Free to start on PaperBank.`,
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
  const classList = classes.map((c) => c.cls).join(", ");
  const subjectNames = [...new Set(classes.flatMap((c) => c.subjects.filter((s) => s.available).map((s) => s.label)))];
  const subjList = subjectNames.slice(0, 8).join(", ");
  const intro = boardIntro(id, classList, subjList);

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
                {b.syllabus} and {id === "punjab" ? "follows the exact marks distribution of the real examination." : "follows the board's paper pattern; the Paper Pattern page says which parts come from the board."}
              </p>
              <div className="cta-row">
                <Link href="/generator" className="btn btn-lg">Create a Paper, Free</Link>
                {id !== "pctb" && (
                  <Link href={`/${board}/pairing-scheme`} className="btn btn-lg btn-ghost">{id === "punjab" ? "Pairing Scheme 2027" : "Paper Pattern 2027"}</Link>
                )}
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

      {/* SEO intro — which boards this covers */}
      <section className="board-intro">
        <div className="wrap">
          <div className="intro-card">
            <p className="kicker">Coverage</p>
            <h2>{intro.h2}</h2>
            <div className="intro-body">
              {intro.paras.map((p, i) => (
                <p key={i}>{p}</p>
              ))}
            </div>
            {intro.boards.length > 0 && (
              <div className="intro-boards">
                <span className="intro-boards-label">Boards covered</span>
                <ul className="chips" aria-label="Boards covered">
                  {intro.boards.map((name) => (
                    <li key={name} className="chip">{name}</li>
                  ))}
                </ul>
              </div>
            )}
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
            <h2>{b.name}: frequently asked questions</h2>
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

/** Entity-rich, SEO-friendly intro per board: which boards it covers + what PaperBank offers. */
function boardIntro(
  id: string,
  classList: string,
  subjList: string,
): { h2: string; paras: string[]; boards: string[] } {
  const medium = boardMediumText(id);
  const common = (what: string) =>
    `Generate model papers, guess papers, chapter-wise tests and online tests for Class ${classList} in ${subjList} and more. ${what} ${id === "punjab" ? "Every paper follows the exact marks distribution and pairing scheme of the real examination" : "Every paper follows the board's paper pattern"} and downloads as a print-ready PDF or Word file, ${medium}.`;

  if (id === "punjab")
    return {
      h2: "Which Punjab boards does this cover?",
      boards: ["Lahore", "Gujranwala", "Faisalabad", "Multan", "Rawalpindi", "Sargodha", "Sahiwal", "Dera Ghazi Khan", "Bahawalpur"],
      paras: [
        "PaperBank covers every Punjab board (BISE) in one place: the Lahore Board, Gujranwala Board, Faisalabad Board, Multan Board, Rawalpindi Board, Sargodha Board, Sahiwal Board, Dera Ghazi Khan Board and Bahawalpur Board. Because all Punjab boards use the same Punjab Curriculum & Textbook Board (PCTB) textbooks and the 2027 ALP (Smart Syllabus), a single board-pattern paper works for every district.",
        common("Past papers from 2022 to 2026 are included for the main subjects, and you can remix any old paper into a fresh 2027-pattern paper."),
      ],
    };
  if (id === "federal")
    return {
      h2: "Who is the Federal Board (FBISE) for?",
      boards: ["Islamabad (ICT)", "Cantonment & garrison schools", "Model colleges", "Overseas Pakistani schools"],
      paras: [
        "PaperBank covers the Federal Board of Intermediate and Secondary Education (FBISE), Islamabad: the examination board for federal government schools, cantonment and garrison schools across Pakistan, model colleges, and many overseas Pakistani schools.",
        "Papers follow the FBISE Assessment Framework and the National Book Foundation (NBF) curriculum, including the 50% MCQ model paper with SRQ and ERQ sections. " + common(""),
      ],
    };
  if (id === "sindh")
    return {
      h2: "Which Sindh boards does this cover?",
      boards: ["Karachi (BSEK)", "Hyderabad", "Sukkur", "Larkana", "Mirpurkhas", "Shaheed Benazirabad"],
      paras: [
        "PaperBank covers the Sindh boards: the Karachi Board (BSEK), Hyderabad Board, Sukkur Board, Larkana Board, Mirpurkhas Board and Shaheed Benazirabad (Nawabshah) Board. All Sindh boards set Class IX–X papers on one Sindh Uniform Examination Syllabus, so a single board-pattern paper fits every Sindh district, in English or Urdu medium.",
        common("Papers match the Karachi Board 2026 pattern used across the province."),
      ],
    };
  if (id === "pctb")
    return {
      h2: "About PCTB middle-school papers",
      boards: ["Class 6", "Class 7", "Class 8"],
      paras: [
        "PaperBank covers Punjab Curriculum & Textbook Board (PCTB) middle-school textbooks for Class 6, 7 and 8. There is no board examination or official pairing scheme at this level, so these are standard school term papers built directly on the PCTB books.",
        `Generate term papers, chapter-wise tests and online tests for Class ${classList} in ${subjList} and more. Each paper uses a consistent term-paper structure and downloads as a print-ready PDF or Word file, ${medium}.`,
      ],
    };
  return { h2: `About ${classList}`, boards: [], paras: [common("")] };
}
