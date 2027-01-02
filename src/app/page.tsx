import Link from "next/link";
import type { Metadata } from "next";
import "./site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { StickyCta } from "@/components/site/StickyCta";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { SITE, seoBoards, seoClasses, allSeoSubjects, COMING_SOON_BOARDS, titleLabel } from "@/lib/seo";
import { pageMetadata, softwareAppLd, faqLd } from "@/lib/pageMeta";
import { totalQuestions } from "@/lib/bank";

export const metadata: Metadata = pageMetadata({
  title: "Board Papers & Online Tests",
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
  { icon: "📝", title: "Exact Board Pattern", desc: "Every paper matches the real exam's marks and sections, and Punjab papers follow the official 2027 pairing scheme." },
  { icon: "🎲", title: "Unlimited Papers", desc: "Generate a fresh paper on every click. No two papers are ever the same." },
  { icon: "🖨️", title: "Print-Ready PDF & Word", desc: "Download clean, print-ready papers with proper Urdu fonts, ready for the classroom in seconds." },
  { icon: "🎯", title: "Chapter-Wise Tests", desc: "Build full board papers, half-book tests or short chapter-wise class tests, one topic at a time." },
];

const STEPS = [
  { title: "Choose Board, Class & Subject", desc: "Pick your board, class and subject from the menu: Punjab, Federal, Sindh, KPK, Balochistan or PCTB textbooks." },
  { title: "Generate Your Paper", desc: "Click generate, and a fresh board-pattern paper appears instantly, following the exact marks scheme." },
  { title: "Download & Print", desc: "Save it as a PDF or Word file, print it or share it. Done in under a minute." },
];

const PRICING = [
  { name: "Free", price: "Rs 0", period: "", features: ["2 papers per day", "All boards & subjects", "PDF & Word download", "Chapter-wise tests"], cta: "Start Free", href: "/generator", highlight: false },
  { name: "Teacher", price: "Rs 299", period: "/month", features: ["Unlimited papers", "No watermark", "PDF & Word download", "Paper history", "Priority support"], cta: "Go Pro", href: "/generator", highlight: true },
  { name: "School", price: "Rs 1,499", period: "/month", features: ["Everything in Teacher", "5 teacher accounts", "School branding on papers", "Bulk generation"], cta: "Contact Us", href: "/contact", highlight: false },
];

const HOME_FAQS = [
  { q: "What is PaperBank?", a: "PaperBank is an online tool that generates board-pattern exam papers, model papers and tests for Pakistani students and teachers. It covers Punjab, Federal, Sindh, KPK and Balochistan boards from Class 9 to 12, along with PCTB middle-school textbooks, all on the current 2027 course. You can start free." },
  { q: "Are the papers based on the latest 2027 syllabus?", a: "Yes. Every paper follows the official syllabus for its board: the ALP / Smart Syllabus for Punjab, the FBISE Assessment Framework for Federal, the Sindh Uniform Examination Syllabus, and the KP and Balochistan textbook board books with each board's paper pattern. Topics that have been removed are clearly marked." },
  { q: "Is PaperBank free?", a: "Yes, you can generate two papers free every day, as PDF or Word files. For unlimited papers and no watermark, upgrade to the Teacher or School plan." },
  { q: "Which boards and classes are supported?", a: "PaperBank currently supports Punjab Board, Federal Board (FBISE), Sindh boards, KPK boards, Balochistan Board and PCTB textbooks, for Class 6 to 12 across all major subjects. More boards are being added." },
  { q: "Can I download papers as PDF or Word?", a: "Yes. Every generated paper can be downloaded as a print-ready PDF or an editable Word file, with correct English and Urdu fonts." },
];

/** Board → class → [subjectSlug, label] for the illustrative generator demo (real catalog data). */
function demoSubjects(): Record<string, Record<string, [string, string][]>> {
  const out: Record<string, Record<string, [string, string][]>> = {};
  for (const id of ["punjab", "federal", "sindh", "kpk", "balochistan"]) {
    const classes = seoClasses(id);
    if (!classes.length) continue;
    out[id] = {};
    for (const c of classes) {
      out[id][String(c.cls)] = c.subjects.filter((s) => s.available).map((s) => [s.subject, titleLabel(s.label)]);
    }
  }
  return out;
}

export default function HomePage() {
  const boards = seoBoards();
  const available = allSeoSubjects().filter((s) => s.available);
  const classCount = new Set(available.map((s) => s.cls)).size;
  const subjectPaperCount = available.length;
  // Rounded down to the hundred, so the figure never overstates the bank ("29,800+").
  const questionCount = Math.floor(totalQuestions() / 100) * 100;
  const demo = demoSubjects();
  const demoBoards = Object.keys(demo);

  return (
    <div className="pbsite no-js">
      <JsonLd data={[softwareAppLd(), faqLd(HOME_FAQS)]} />
      <a href="#main" className="skip">Skip to content</a>
      <SiteHeader variant="hero" />

      {/* Hero + illustrative generator */}
      <section className="hero" id="main">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
          <div className="glow g3" />
        </div>
        <div className="wrap hero-inner">
          <span className="pill in-1">
            <span className="dot" /> Built for Pakistani Students &amp; Teachers
          </span>
          <h1 className="in-2">
            Board-Pattern Papers, <span className="hl">Generated in Seconds</span>
          </h1>
          <p className="lede in-3">
            Create exam papers, model papers and online tests for Punjab, Federal, Sindh, KPK and Balochistan boards.
            Every class and every subject, on the current 2027 syllabus. Free to start.
          </p>
          <p className="lede-ur in-3" dir="rtl" lang="ur">
            پاکستان کے ہر بورڈ اور ہر کلاس کے لیے بورڈ پیٹرن پرچے اور آن لائن ٹیسٹ
          </p>
          <div className="cta-row in-4">
            <Link href="/generator" className="btn btn-lg">Create a Paper, Free</Link>
            <Link href="#how" className="btn btn-lg btn-ghost">How it works</Link>
          </div>
          <ul className="ticks in-4">
            <li>2 free papers every day</li>
            <li>Print-ready PDF &amp; Word</li>
            <li>English, Urdu &amp; Both</li>
          </ul>

          <div className="stage in-5">
            <div className="app">
              <div className="app-bar">
                <i /><i /><i />
                <span>paperbank.pk/generator</span>
              </div>
              <div className="app-body">
                <form className="gen" id="gen">
                  <h2>Generate a paper</h2>
                  <fieldset className="field">
                    <legend>Board</legend>
                    <div className="seg-row">
                      {demoBoards.map((id, i) => (
                        <span key={id}>
                          <input type="radio" name="board" id={`b-${id}`} value={id} defaultChecked={i === 0} />
                          <label htmlFor={`b-${id}`}>{{ punjab: "Punjab", federal: "Federal", sindh: "Sindh", kpk: "KPK", balochistan: "Balochistan" }[id] ?? id}</label>
                        </span>
                      ))}
                    </div>
                  </fieldset>
                  <fieldset className="field">
                    <legend>Class</legend>
                    <div className="seg-row">
                      {["9", "10", "11", "12"].map((c, i) => (
                        <span key={c}>
                          <input type="radio" name="cls" id={`c-${c}`} value={c} defaultChecked={i === 0} />
                          <label htmlFor={`c-${c}`}>Class {c}</label>
                        </span>
                      ))}
                    </div>
                  </fieldset>
                  <div className="field">
                    <label htmlFor="subject">Subject</label>
                    <select id="subject" name="subject" />
                  </div>
                  <fieldset className="field">
                    <legend>Medium</legend>
                    <div className="seg-row">
                      <span><input type="radio" name="medium" id="m-en" value="en" defaultChecked /><label htmlFor="m-en">English</label></span>
                      <span><input type="radio" name="medium" id="m-ur" value="ur" /><label htmlFor="m-ur">Urdu</label></span>
                      <span><input type="radio" name="medium" id="m-both" value="both" /><label htmlFor="m-both">Both</label></span>
                    </div>
                  </fieldset>
                  <Link href="/generator" className="btn">Generate paper →</Link>
                  <p className="gen-note">
                    A live preview. <Link href="/generator" id="openReal">Make the real paper →</Link>
                  </p>
                </form>

                <div className="sheet-wrap">
                  <div className="float f1">Marks scheme <b>matched</b></div>
                  <div className="float f2"><b>PDF</b> + <b>Word</b></div>
                  <div className="psheet done" id="psheet" aria-hidden="true">
                    <div className="scan" />
                    <div className="ph-top">
                      <p className="ph-board" id="phBoard">Punjab Board · Class 9</p>
                      <p className="ph-meta" id="phMeta">Subject · English medium</p>
                    </div>
                    <div className="ph-lines" id="phLines" />
                    <span className="stamp">PaperBank · Illustration</span>
                  </div>
                  <div className="mini-row">
                    <div className="mini">
                      <p className="mini-k">Download</p>
                      <div className="files"><span className="pdf">PDF</span><span className="doc">DOCX</span></div>
                    </div>
                    <div className="mini">
                      <p className="mini-k">Language</p>
                      <div className="langs"><span>English</span><span>اردو</span><span>Both</span></div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Ticker */}
      <div className="ticker" aria-hidden="true">
        <div className="track">
          {[0, 1].map((n) => (
            <ul key={n}>
              <li>Punjab Board</li><li>Federal Board (FBISE)</li><li>Sindh Boards</li><li>KPK Boards</li><li>Balochistan Board</li><li>PCTB Textbooks</li>
              <li>Class 6–12</li><li>English · Urdu · Both</li><li>PDF &amp; Word</li><li>2027 Syllabus</li>
            </ul>
          ))}
        </div>
      </div>

      {/* Boards */}
      <section className="boards" id="boards">
        <div className="wrap">
          <div className="head-c">
            <p className="kicker">Choose your board</p>
            <h2>Every major Pakistani board, on the exact 2027 pattern</h2>
            <p>Pick a board to see every class and subject we cover.</p>
          </div>
          <ul className="board-grid">
            {boards.map((b) => (
              <li key={b.id} className="rv">
                <Link href={b.path} className="board">
                  <span className="bookico" aria-hidden="true"><span className="pages" /><span className="cover"><svg className="cap" viewBox="0 0 36 32" fill="none" aria-hidden="true"><path d="M18 5 L34 12 L18 19 L2 12 Z" fill="#0B1410" /><path d="M8 15.2 V21 C8 23.2 12.5 25 18 25 C23.5 25 28 23.2 28 21 V15.2 L18 19.6 Z" fill="#0B1410" opacity="0.5" /><path d="M34 12 V20" stroke="#0B1410" strokeWidth="1.6" strokeLinecap="round" /><circle cx="34" cy="21.6" r="1.9" fill="#0B1410" /></svg></span></span>
                  <h3>{b.name}</h3>
                  <span className="cls">Class {b.classes.join(", ")}</span>
                  <p className="count">{b.subjectCount} subject papers</p>
                  <span className="go">Explore {b.name}</span>
                </Link>
              </li>
            ))}
            {COMING_SOON_BOARDS.map((b) => (
              <li key={b.id} className="rv">
                <Link href={b.path} className="board soon">
                  <span className="bookico" aria-hidden="true"><span className="pages" /><span className="cover"><svg className="cap" viewBox="0 0 36 32" fill="none" aria-hidden="true"><path d="M18 5 L34 12 L18 19 L2 12 Z" fill="#0B1410" /><path d="M8 15.2 V21 C8 23.2 12.5 25 18 25 C23.5 25 28 23.2 28 21 V15.2 L18 19.6 Z" fill="#0B1410" opacity="0.5" /><path d="M34 12 V20" stroke="#0B1410" strokeWidth="1.6" strokeLinecap="round" /><circle cx="34" cy="21.6" r="1.9" fill="#0B1410" /></svg></span></span>
                  <h3>{b.name} <span className="badge">SOON</span></h3>
                  <span className="cls">Class 9, 10, 11, 12</span>
                  <p className="count">Coming soon</p>
                  <span className="go">Learn more</span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* Features (bento) */}
      <section className="features">
        <div className="wrap">
          <div className="head-c">
            <p className="kicker">Why PaperBank</p>
            {/* TODO(Mian): your call, left as it is: "Built by teachers, for teachers" */}
            <h2>Built by teachers, for teachers</h2>
          </div>
          <div className="bento">
            {FEATURES.map((f) => (
              <div key={f.title} className="card rv">
                <div className="feat-ic" aria-hidden="true">{f.icon}</div>
                <h3>{f.title}</h3>
                <p>{f.desc}</p>
              </div>
            ))}
            <div className="card rv">
              <div className="feat-ic" aria-hidden="true">📚</div>
              <h3>All Boards &amp; Classes</h3>
              <p>Punjab, Federal, Sindh, KPK, Balochistan and PCTB. Every subject, on the latest syllabus.</p>
              <ul className="marks">
                <li>Full board paper</li>
                <li>Half-book test</li>
                <li>Chapter-wise test</li>
              </ul>
            </div>
            <div className="card rv">
              <div className="feat-ic" aria-hidden="true">🌙</div>
              <h3>English, Urdu &amp; Both</h3>
              <p>Generate in any medium, with correct Urdu fonts and right-to-left layout where it belongs.</p>
              <div className="swap">
                <span className="u1">Question</span>
                <span className="arrow">→</span>
                <span className="u2">سوال</span>
              </div>
            </div>
            <div className="card c-cta c-wide rv">
              <div>
                <h3>Your first 2 papers are free</h3>
                <p>No sign-up required to try. Make a real board-pattern paper right now.</p>
              </div>
              <div className="cta-row" style={{ justifyContent: "flex-start", margin: 0 }}>
                <Link href="/generator" className="btn">Create a Paper, Free</Link>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Numbers */}
      <section className="numbers">
        <div className="wrap nums">
          {/* The real figure is in the HTML (what Google and no-JS visitors read); the script only animates it. */}
          <div className="rv"><b data-count={questionCount} data-suffix="+">{questionCount.toLocaleString("en-US")}+</b><span>Questions in the bank</span></div>
          <div className="rv"><b data-count={classCount}>{classCount}</b><span>Classes (6–12)</span></div>
          <div className="rv"><b data-count={subjectPaperCount}>{subjectPaperCount}</b><span>Subject papers</span></div>
          <div className="rv"><b><em>2</em></b><span>Free papers a day</span></div>
        </div>
      </section>

      {/* How it works */}
      <section className="how" id="how">
        <div className="wrap how-grid">
          <div>
            <p className="kicker">How it works</p>
            <h2>A ready paper in under a minute</h2>
            <ol className="steps">
              {STEPS.map((s) => (
                <li key={s.title}>
                  <h3>{s.title}</h3>
                  <p>{s.desc}</p>
                </li>
              ))}
            </ol>
            <Link href="/generator" className="btn">Open the generator</Link>
          </div>
          <figure className="sheet rv">
            <div className="ph-top">
              <p className="ph-board">Board-Pattern Paper</p>
              <p className="ph-meta">Objective · Short · Long, marks matched</p>
            </div>
            <div className="ph-lines">
              <p className="ph-sec">Objective</p>
              {[0, 1, 2, 3].map((i) => (
                <div key={`o${i}`} className="ph-q" style={{ "--i": i } as React.CSSProperties}><b>{i + 1}.</b><i style={{ maxWidth: `${60 + (i * 11) % 30}%` }} /></div>
              ))}
              <p className="ph-sec">Short questions</p>
              {[4, 5, 6].map((i) => (
                <div key={`s${i}`} className="ph-q" style={{ "--i": i } as React.CSSProperties}><b>{i + 1}.</b><i style={{ maxWidth: `${55 + (i * 13) % 35}%` }} /></div>
              ))}
              <p className="ph-sec">Long questions</p>
              {[7, 8].map((i) => (
                <div key={`l${i}`} className="ph-q" style={{ "--i": i } as React.CSSProperties}><b>{i + 1}.</b><i style={{ maxWidth: `${70 + (i * 7) % 25}%` }} /></div>
              ))}
            </div>
            {/* TODO(Mian): your call, left as it is: "Every section carries the official marks and attempt rules" */}
            <figcaption>Every section carries the official marks and attempt rules.</figcaption>
          </figure>
        </div>
      </section>

      {/* Pricing */}
      <section className="pricing" id="pricing">
        <div className="wrap">
          <div className="head-c">
            <p className="kicker">Pricing</p>
            <h2>Start free, upgrade when you need more</h2>
          </div>
          <div className="plans">
            {PRICING.map((p) => (
              <div key={p.name} className={`plan rv${p.highlight ? " pop" : ""}`}>
                {p.highlight && <span className="ribbon">Most Popular</span>}
                <h3>{p.name}</h3>
                <p className="price">{p.price}<small>{p.period}</small></p>
                <ul>
                  {p.features.map((f) => <li key={f}>{f}</li>)}
                </ul>
                <Link href={p.href} className={`btn${p.highlight ? "" : " btn-line"}`}>{p.cta}</Link>
              </div>
            ))}
          </div>
          <p className="plan-note">Prices in PKR. Teacher and School plans are billed monthly and can be cancelled anytime.</p>
        </div>
      </section>

      {/* FAQ */}
      <section className="answers" id="faq">
        <div className="wrap ans-grid">
          <div>
            <p className="kicker">Answers</p>
            <h2>Frequently asked questions</h2>
            <p className="sub">Everything you need to know before your first paper.</p>
          </div>
          <div className="faq">
            {HOME_FAQS.map((f) => (
              <details key={f.q}>
                <summary>{f.q}</summary>
                <div className="ans">{f.a}</div>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* Closing band + contact */}
      <section className="closer">
        <div className="closer-bg" aria-hidden="true"><div className="grid" /></div>
        <div className="wrap closer-grid">
          <div>
            <h2>Ready to save hours every week?</h2>
            <p>Join Pakistani teachers who create board papers in seconds, not hours. Your first 2 papers are free, with no sign-up needed.</p>
            <div className="cta-row" style={{ justifyContent: "flex-start", margin: 0 }}>
              <Link href="/generator" className="btn btn-lg">Create a Paper, Free</Link>
            </div>
          </div>
          <div className="talk-card">
            <h3>Talk to us</h3>
            <a className="row" href={SITE.whatsapp}>
              <span className="ic" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="22" height="22" fill="#0B1410"><path d="M6.6 10.8c1.4 2.8 3.8 5.2 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.4.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.4c.6 0 1 .4 1 1 0 1.2.2 2.5.6 3.6.1.4 0 .8-.3 1l-2.1 2.2z" /></svg>
              </span>
              <span>WhatsApp<span>{SITE.whatsappDisplay}</span></span>
            </a>
            <a className="row" href={`mailto:${SITE.email}`}>
              <span className="ic" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#0B1410" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3.5 7.5l8.5 5.5 8.5-5.5" /></svg>
              </span>
              <span>Email<span>{SITE.email}</span></span>
            </a>
          </div>
        </div>
      </section>

      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />

      <script id="subjects" type="application/json" dangerouslySetInnerHTML={{ __html: JSON.stringify(demo) }} />
      <SiteScripts />
    </div>
  );
}
