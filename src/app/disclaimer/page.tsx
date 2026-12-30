import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Disclaimer",
  description: `${SITE.name} is an independent educational tool and is not affiliated with any examination board. Always verify against official sources.`,
  path: "/disclaimer",
});

export default function DisclaimerPage() {
  return (
    <DocPage title="Disclaimer" path="/disclaimer" updated="30 December 2026">
      <p className="lede">
        {SITE.name} is an independent educational tool. Please read this disclaimer before relying on any content from
        the site.
      </p>

      <h2>Not affiliated with any board</h2>
      <p>
        PaperBank is not affiliated with, endorsed by, or connected to any examination board or textbook authority,
        including PECTAA / the Punjab boards, FBISE (Federal Board), the Sindh boards, the KPK boards, the Balochistan board (BBISE), PCTB, or any other board. All board and
        organisation names are used only to describe which syllabus and paper pattern a paper follows.
      </p>

      <h2>Accuracy of content</h2>
      <p>
        We work hard to make every paper follow the official 2027 syllabus and the correct marks scheme, and to write
        questions accurately from official textbooks. Even so, mistakes can happen. Papers, answers and syllabus details
        may contain errors and should be checked against the official textbook and the board&apos;s own notifications
        before use. If you spot a mistake, please{" "}
        <Link className="inline" href="/contact">tell us</Link> and we&apos;ll fix it.
      </p>

      <h2>No guarantee of results</h2>
      <p>
        PaperBank is a practice and preparation aid. We do not guarantee any particular examination result or that the
        questions generated will appear in a real board examination. &quot;Guess papers&quot; show the most repeated
        past questions and are for practice only. They are predictions, not leaks.
      </p>

      <h2>External links</h2>
      <p>
        Some pages may link to other websites (for example official board sites). We are not responsible for the content
        or policies of those external sites.
      </p>

      <h2>Advertisements</h2>
      <p>
        PaperBank shows ads served by Google AdSense. Ads are chosen by Google, not by us, and an ad on our site does not
        mean we recommend that product or service. Please check any offer yourself before you buy. Our{" "}
        <Link className="inline" href="/privacy-policy#advertising">Privacy Policy</Link> explains how ads use cookies
        and how to turn off personalised ads.
      </p>

      <h2>Contact</h2>
      <p>
        Questions about this disclaimer? Email{" "}
        <a className="inline" href={`mailto:${SITE.email}`}>
          {SITE.email}
        </a>{" "}
        or message us on WhatsApp at {SITE.whatsappDisplay}.
      </p>
    </DocPage>
  );
}
