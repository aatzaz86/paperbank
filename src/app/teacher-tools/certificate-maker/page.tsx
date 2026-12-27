import type { Metadata } from "next";
import Link from "next/link";
import "../../site.css";
import "./certificate.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { SiteScripts } from "@/components/site/SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { CertificateMaker } from "@/components/tools/CertificateMaker";
import { pageMetadata, breadcrumbLd, faqLd } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "School Leaving & Character Certificate Maker — Free, English & Urdu",
  description:
    "Free school leaving certificate and character certificate maker for Pakistani schools. Add your school logo, fill in the student's details, choose English or Urdu, and print or save a professional certificate that fits on one page.",
  path: "/teacher-tools/certificate-maker",
  noBrand: true,
  keywords: [
    "school leaving certificate", "school leaving certificate format", "character certificate", "character certificate format",
    "school leaving certificate in Urdu", "character certificate in Urdu", "SLC format Pakistan", "school certificate maker",
    "leaving certificate maker", "free certificate maker for schools",
  ],
});

const FAQS = [
  { q: "Is the certificate maker free?", a: "Yes, it is completely free and needs no sign-up. Fill in the details, then print the certificate or save it as a PDF." },
  { q: "Can I make the certificate in Urdu?", a: "Yes. Choose Urdu as the language and the whole certificate is written in Urdu, right to left. Type the names in English and they appear in Urdu on the certificate automatically. If a name comes out wrong, press the “اردو ⌨” button next to that box and correct it with the on-screen Urdu keyboard." },
  { q: "Can I add my school's logo?", a: "Yes. Upload your logo and it appears at the top of the certificate. You can also show it faintly behind the text, like a watermark." },
  { q: "Will the certificate fit on one page?", a: "Yes. The certificate is laid out for one A4, Letter or Legal page. If the text is long, it is made a little smaller so that it still fits on one page." },
  { q: "Which certificates can I make?", a: "A School Leaving Certificate (with admission and leaving class and dates, date of birth in figures and words, and dues) and a Character Certificate (with years of study, conduct and activities)." },
  { q: "Can I add the student's photo?", a: "Yes, it is optional. Upload a photo and it appears in passport size beside the text; the certificate still fits on one page. Without a photo the layout stays as it is." },
  { q: "Is my students' data uploaded anywhere?", a: "No. Everything you type, your logo and the photo are saved only in your own browser on this device." },
];

export default function CertificateMakerPage() {
  const crumbs = [
    { name: "Home", path: "/" },
    { name: "Teacher Tools", path: "/teacher-tools/certificate-maker" },
    { name: "Certificate Maker", path: "/teacher-tools/certificate-maker" },
  ];
  return (
    <div className="pbsite no-js">
      {/* eslint-disable-next-line @next/next/no-page-custom-font */}
      <link
        rel="stylesheet"
        href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Noto+Nastaliq+Urdu:wght@400;700&display=swap"
      />
      <JsonLd data={[breadcrumbLd(crumbs), faqLd(FAQS)]} />
      <SiteHeader variant="hero" />

      <section className="page-hero no-print">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
        </div>
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb">
            <ol>
              {crumbs.slice(0, 2).map((c, i) => (
                <li key={i}>{i === 0 ? <Link href={c.path}>{c.name}</Link> : <span>{c.name}</span>}</li>
              ))}
            </ol>
          </nav>
          <h1>School Leaving &amp; Character Certificate Maker</h1>
          <p className="lede">
            Make a professional school leaving certificate or character certificate in a minute. Add your school logo, fill in
            the student&apos;s details in English or Urdu, and print it on one page or save it as a PDF. Free, no sign-up.
          </p>
        </div>
      </section>

      <main className="cm-main">
        <CertificateMaker />
      </main>

      <section className="doc no-print">
        <h2>Frequently Asked Questions</h2>
        <div className="faq">
          {FAQS.map((f) => (
            <details key={f.q}>
              <summary>{f.q}</summary>
              <div className="ans">{f.a}</div>
            </details>
          ))}
        </div>
      </section>

      <SiteFooter />
      <SiteScripts />
    </div>
  );
}
