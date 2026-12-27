import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { PageHero } from "@/components/site/PageHero";
import { SiteFooter } from "@/components/site/SiteFooter";
import { JsonLd } from "@/components/JsonLd";
import { classTitle } from "@/lib/seo";
import { boardLabel } from "@/lib/bank";
import { guessPaperSubjects } from "@/lib/seoPapers";
import { pageMetadata, breadcrumbLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Guess Papers 2027 — Most Important Questions by Subject",
  description:
    "Guess papers for every subject we cover: the most important and most repeated questions from past board papers, for the 2027 exam. Free on PaperBank.",
  path: "/guess-papers",
  keywords: ["guess paper 2027", "important questions", "most repeated questions", "guess paper pakistan"],
});

export default function GuessPapersHub() {
  const subs = guessPaperSubjects();

  // group by board id, then class number
  const byBoard = new Map<string, Map<number, typeof subs>>();
  for (const s of subs) {
    if (!byBoard.has(s.board)) byBoard.set(s.board, new Map());
    const cls = byBoard.get(s.board)!;
    if (!cls.has(s.cls)) cls.set(s.cls, []);
    cls.get(s.cls)!.push(s);
  }

  const crumbs = [
    { name: "Home", path: "/" },
    { name: "Guess Papers", path: "/guess-papers" },
  ];

  return (
    <div className="pbsite">
      <JsonLd data={[breadcrumbLd(crumbs)]} />
      <PageHero
        crumbs={crumbs}
        title={<>Guess Papers 2027 — Most Important Questions</>}
        lede="The most important and most repeated questions from past board papers, subject by subject. For new books with no past papers yet, the questions come from the textbook by the 2027 pairing scheme. Pick your subject to see its guess paper, in English or Urdu, and make a full paper free."
      />
      <main className="doc">
        {[...byBoard.entries()].map(([board, classes]) => (
          <section key={board}>
            <h2>{boardLabel(board)}</h2>
            {[...classes.entries()].sort((a, b) => a[0] - b[0]).map(([cls, list]) => (
              <div key={cls} style={{ margin: "0 0 18px" }}>
                <h3 style={{ margin: "14px 0 8px" }}>{classTitle(cls)}</h3>
                <div className="subj-grid">
                  {list.map((s) => (
                    <Link key={s.key} href={`${s.path}/guess-paper`} className="subj-card">
                      <span className="t">{s.label} Guess Paper</span>
                      <span className="d">Most important {s.label} questions · 2027</span>
                    </Link>
                  ))}
                </div>
              </div>
            ))}
          </section>
        ))}

        <div className="cta-box">
          <h3>Make a full guess paper</h3>
          <p>Build a complete paper from the most repeated questions, fresh every time — free.</p>
          <Link href="/generator" className="btn-primary btn-lg">Open Paper Generator →</Link>
        </div>
      </main>
      <SiteFooter />
    </div>
  );
}
