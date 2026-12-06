import Link from "next/link";
import type { Metadata } from "next";
import "./site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { JsonLd } from "@/components/JsonLd";
import { SITE, seoBoards, COMING_SOON_BOARDS } from "@/lib/seo";
import { pageMetadata, softwareAppLd, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Board-Pattern Papers & Online Tests",
  description: SITE.description,
  path: "/",
  keywords: [
    "board pattern papers",
    "model papers 2027",
    "guess papers",
    "online test",
    "past papers Pakistan",
    "Punjab board",
    "Federal board",
    "Sindh board",
    "9th class",
    "10th class",
    "paper generator",
  ],
});

const FEATURES = [
  { icon: "📝", title: "Exact Board Pattern", desc: "Every paper matches the real exam — same marks, sections, and pairing scheme from the official 2027 syllabus." },
  { icon: "🎲", title: "Unlimited Papers", desc: "Generate a fresh paper on every click. No two papers are ever the same." },
  { icon: "📚", title: "All Boards & Classes", desc: "Punjab, Federal and Sindh boards — Class 9 to 12, every subject, built on the latest syllabus." },
  { icon: "🖨️", title: "Print-Ready PDF & Word", desc: "Download clean, print-ready papers with proper Urdu fonts — ready for the classroom in seconds." },
  { icon: "🌙", title: "English, Urdu & Both", desc: "Generate papers in English medium, Urdu medium, or bilingual — whatever your students need." },
  { icon: "🎯", title: "Chapter-Wise Tests", desc: "Build full board papers, half-book tests, or chapter-wise class tests — one topic at a time." },
];

const STEPS = [
  { num: "1", title: "Choose Board, Class & Subject", desc: "Pick your board (Punjab, Federal, Sindh), class and subject from the menu." },
  { num: "2", title: "Generate Your Paper", desc: "Click generate — a fresh board-pattern paper appears instantly, following the exact marks scheme." },
  { num: "3", title: "Download & Print", desc: "Save it as a PDF or Word file, print it, or share it. Done in under a minute." },
];

const PRICING = [
  { name: "Free", price: "Rs 0", period: "", features: ["1 paper per day", "All boards & subjects", "PDF download", "Chapter-wise tests"], cta: "Start Free", highlight: false },
  { name: "Teacher", price: "Rs 299", period: "/month", features: ["Unlimited papers", "No watermark", "PDF & Word download", "Paper history", "Priority support"], cta: "Go Pro", highlight: true },
  { name: "School", price: "Rs 1,499", period: "/month", features: ["Everything in Teacher", "5 teacher accounts", "School branding on papers", "Bulk generation"], cta: "Contact Us", highlight: false },
];

const HOME_FAQS = [
  { q: "What is PaperBank?", a: "PaperBank is a free online tool that generates board-pattern exam papers, model papers and tests for Pakistani students and teachers. It covers Punjab, Federal and Sindh boards from Class 9 to 12, built on the official 2027 syllabus." },
  { q: "Are the papers based on the latest 2027 syllabus?", a: "Yes. Every paper follows the official syllabus — ALP / Smart Syllabus for Punjab, the FBISE Assessment Framework for Federal, and the Sindh Uniform Examination Syllabus. Topics removed from the current syllabus are clearly marked." },
  { q: "Is PaperBank free?", a: "You can generate your first paper free every day. For unlimited papers, no watermark, and Word downloads, upgrade to the Teacher or School plan." },
  { q: "Which boards and classes are supported?", a: "PaperBank currently supports Punjab Board, Federal Board (FBISE) and Sindh boards, for Class 9, 10, 11 and 12, across all major subjects. More boards are being added." },
  { q: "Can I download papers as PDF or Word?", a: "Yes. Every generated paper can be downloaded as a print-ready PDF or an editable Word file, with correct English and Urdu fonts." },
];

export default function HomePage() {
  const boards = seoBoards();
  return (
    <div className="site">
      <JsonLd data={[softwareAppLd(), faqLd(HOME_FAQS)]} />
      <SiteHeader />

      <section className="hero">
        <div className="hero-inner">
          <div className="hero-badge">🇵🇰 Built for Pakistani Students &amp; Teachers</div>
          <h1>
            Board-Pattern Papers,<br />
            <span className="hero-highlight">Generated in Seconds</span>
          </h1>
          <p className="hero-sub">
            Create exam papers, model papers and online tests for Punjab, Federal and Sindh boards —
            every class and subject, built on the official 2027 syllabus. Free to start.
          </p>
          <div className="hero-cta">
            <Link href="/generator" className="btn-primary btn-lg">
              Create a Paper — Free →
            </Link>
            <Link href="#how" className="btn-ghost">
              How it works
            </Link>
          </div>
          <p className="hero-note">
            ✓ First paper free &nbsp; ✓ Print-ready PDF &amp; Word &nbsp; ✓ English, Urdu &amp; Both
          </p>
        </div>
      </section>

      {/* Boards */}
      <section className="section" id="boards">
        <h2 className="section-title">Choose Your Board</h2>
        <p className="section-sub">Every major Pakistani board, with the exact 2027 paper pattern</p>
        <div className="board-grid">
          {boards.map((b) => (
            <Link key={b.id} href={b.path} className="board-card" style={{ textDecoration: "none" }}>
              <h3>{b.name}</h3>
              <div className="cmeta">Class {b.classes.join(", ")}</div>
              <div className="cmeta">{b.subjectCount}+ subject papers</div>
              <div style={{ marginTop: 12 }}>
                <span className="btn-secondary btn-sm" style={{ color: "var(--green)", borderColor: "var(--green)" }}>
                  Explore {b.name} →
                </span>
              </div>
            </Link>
          ))}
          {COMING_SOON_BOARDS.map((b) => (
            <Link key={b.id} href={b.path} className="board-card" style={{ textDecoration: "none", opacity: 0.85 }}>
              <h3>
                {b.name} <span style={{ fontSize: 12, color: "var(--gold)", fontWeight: 700 }}>SOON</span>
              </h3>
              <div className="cmeta">Class 9, 10, 11, 12</div>
              <div className="cmeta">Coming soon</div>
              <div style={{ marginTop: 12 }}>
                <span className="btn-secondary btn-sm" style={{ color: "var(--muted)", borderColor: "var(--line)" }}>
                  Learn more →
                </span>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="section-alt">
        <div className="section-alt-inner">
          <h2 className="section-title">Why PaperBank?</h2>
          <p className="section-sub">Built by teachers, for teachers</p>
          <div className="feature-grid">
            {FEATURES.map((f) => (
              <div key={f.title} className="feature-card">
                <div className="feature-icon">{f.icon}</div>
                <h3>{f.title}</h3>
                <p>{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How it works */}
      <section className="section" id="how">
        <h2 className="section-title">How It Works</h2>
        <p className="section-sub">Three steps — a ready paper in under a minute</p>
        <div className="steps">
          {STEPS.map((s) => (
            <div key={s.num} className="step">
              <div className="step-num">{s.num}</div>
              <h3>{s.title}</h3>
              <p>{s.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Pricing */}
      <section className="section-alt" id="pricing">
        <div className="section-alt-inner">
          <h2 className="section-title">Simple Pricing</h2>
          <p className="section-sub">Start free, upgrade when you need more</p>
          <div className="pricing-grid">
            {PRICING.map((p) => (
              <div key={p.name} className={`price-card ${p.highlight ? "highlight" : ""}`}>
                {p.highlight && <div className="price-badge">Most Popular</div>}
                <h3>{p.name}</h3>
                <div className="price">
                  {p.price}
                  <span className="price-period">{p.period}</span>
                </div>
                <ul>
                  {p.features.map((f) => (
                    <li key={f}>{f}</li>
                  ))}
                </ul>
                <Link href="/generator" className={p.highlight ? "btn-primary btn-block" : "btn-secondary btn-block"} style={p.highlight ? {} : { color: "var(--ink)", borderColor: "var(--line)" }}>
                  {p.cta}
                </Link>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* FAQ */}
      <section className="section" id="faq">
        <h2 className="section-title">Frequently Asked Questions</h2>
        <p className="section-sub">Everything you need to know</p>
        <div className="faq" style={{ maxWidth: 760, margin: "0 auto" }}>
          {HOME_FAQS.map((f) => (
            <details key={f.q}>
              <summary>{f.q}</summary>
              <div className="ans">{f.a}</div>
            </details>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="cta-band">
        <h2>Ready to Save Hours Every Week?</h2>
        <p>Join Pakistani teachers who create board papers in seconds, not hours.</p>
        <Link href="/generator" className="btn-primary btn-lg">
          Create a Paper — Free →
        </Link>
      </section>

      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
    </div>
  );
}
