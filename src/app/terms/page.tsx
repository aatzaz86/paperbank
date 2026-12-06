import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Terms of Service",
  description: `The terms for using ${SITE.name} — a free platform for generating board-pattern papers and tests.`,
  path: "/terms",
});

export default function TermsPage() {
  return (
    <DocPage title="Terms of Service" path="/terms" updated="6 December 2026">
      <p className="lede">
        By using {SITE.name} ({SITE.domain}), you agree to these terms. Please read them carefully.
      </p>

      <h2>Using PaperBank</h2>
      <p>
        PaperBank provides tools to generate exam papers, model papers and online tests for educational use. You may use
        the papers you create for teaching, study and assessment. You agree not to misuse the service, disrupt it, or
        attempt to access it in unauthorised ways.
      </p>

      <h2>Accounts and plans</h2>
      <p>
        Some features are free and others may require a paid plan once accounts launch. If you create an account, you
        are responsible for keeping your login details secure and for activity under your account. Pricing, free limits
        and plan features may change; any changes will be shown on the site.
      </p>

      <h2>About the papers and content</h2>
      <p>
        PaperBank is a study and teaching aid. While every paper is built to follow the official syllabus and board
        pattern, you remain responsible for reviewing the content before use. Papers are not official board papers and
        are not a substitute for the board&apos;s own notifications. See our{" "}
        <Link className="inline" href="/disclaimer">Disclaimer</Link> for details.
      </p>

      <h2>Intellectual property</h2>
      <p>
        The PaperBank name, website, design and software belong to PaperBank. Questions are written from official
        textbooks for educational use. You may print and share the papers you generate for teaching and study, but you
        may not resell or redistribute the PaperBank platform itself.
      </p>

      <h2>Payments</h2>
      <p>
        When paid plans are available, payments may be processed through providers such as JazzCash and EasyPaisa.
        Billing terms, including any refund policy, will be shown clearly at the time of purchase.
      </p>

      <h2>Limitation of liability</h2>
      <p>
        PaperBank is provided &quot;as is&quot;. To the extent permitted by law, we are not liable for any loss arising
        from the use of the service or from errors in generated content. Always verify important information against
        official board sources.
      </p>

      <h2>Changes to these terms</h2>
      <p>We may update these terms from time to time. Continued use of PaperBank means you accept the updated terms.</p>

      <h2>Contact</h2>
      <p>
        Questions about these terms? Email{" "}
        <a className="inline" href={`mailto:${SITE.email}`}>
          {SITE.email}
        </a>
        .
      </p>
    </DocPage>
  );
}
