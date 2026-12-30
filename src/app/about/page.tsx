import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "About Us",
  description: `About ${SITE.name}, a free platform that generates board-pattern exam papers, model papers and online tests for Pakistani students and teachers.`,
  path: "/about",
});

export default function AboutPage() {
  return (
    <DocPage
      title="About PaperBank"
      path="/about"
      lede="PaperBank helps Pakistani teachers and students create board-pattern exam papers, model papers and online tests in seconds, all on the official 2027 syllabus."
    >
      <h2>What we do</h2>
      <p>
        Preparing a good exam paper takes hours. PaperBank does it in under a minute. Choose a board, class and subject,
        and the generator builds a complete paper on the board&apos;s pattern: the official 2027 pairing scheme for Punjab,
        and the board&apos;s model paper, Table of Specification or past papers elsewhere. Every paper can be printed, downloaded as a PDF or Word file, or solved online.
      </p>

      <h2>Which boards we cover</h2>
      <p>
        We currently support the Punjab Board, Federal Board (FBISE), the Sindh boards, the KPK boards and the Balochistan
        Board, from Class 9 to Class 12, plus PCTB books for Classes 6 to 8. Our questions are written from the official
        textbooks, and topics removed from the current syllabus are clearly marked.
      </p>

      <h2>Why teachers trust PaperBank</h2>
      <p>
        Accuracy comes first. Each paper matches the official pattern, numbers are checked, and nothing is copied from other
        websites. Whether you need a full board paper, a half-book test, a chapter-wise class test, or a quick practice
        quiz, PaperBank gives you a fresh, correct paper every time.
      </p>

      <div className="cta-box">
        <h3>Try it free</h3>
        <p>Create your first board-pattern paper in under a minute.</p>
        <Link href="/generator" className="btn-primary btn-lg">
          Open Paper Generator →
        </Link>
      </div>

      <h2>Get in touch</h2>
      <p>
        Questions, feedback or a board you&apos;d like us to add? Email us at{" "}
        <a className="inline" href={`mailto:${SITE.email}`}>
          {SITE.email}
        </a>{" "}
        or message us on{" "}
        <a className="inline" href={SITE.whatsapp}>
          WhatsApp ({SITE.whatsappDisplay})
        </a>
        . See our{" "}
        <Link className="inline" href="/contact">
          Contact page
        </Link>{" "}
        for more.
      </p>
    </DocPage>
  );
}
