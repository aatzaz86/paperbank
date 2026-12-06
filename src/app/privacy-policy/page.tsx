import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Privacy Policy",
  description: `How ${SITE.name} handles your information. We keep data collection to a minimum and never sell your data.`,
  path: "/privacy-policy",
});

export default function PrivacyPage() {
  return (
    <DocPage title="Privacy Policy" path="/privacy-policy" updated="6 December 2026">
      <p className="lede">
        Your privacy matters to us. This policy explains what information {SITE.name} collects, how we use it, and the
        choices you have.
      </p>

      <h2>Information we collect</h2>
      <ul>
        <li>
          <b>Information you give us:</b> if you email us or message us on WhatsApp, we receive your message and contact
          details. When accounts and paid plans launch, we will collect the details you provide to sign up (such as your
          name, email or phone number).
        </li>
        <li>
          <b>Saved on your device:</b> your online-test scores and recent results are stored locally in your own
          browser, not on our servers. You can clear them any time by clearing your browser storage.
        </li>
        <li>
          <b>Usage data:</b> we may collect anonymous, aggregated information about how pages are used (for example which
          pages are popular) to improve the service. This does not identify you personally.
        </li>
      </ul>

      <h2>How we use information</h2>
      <p>
        We use information to provide and improve PaperBank, to respond to your messages, and — once available — to
        operate accounts and process payments. We do not sell your personal information to anyone.
      </p>

      <h2>Service providers</h2>
      <p>
        We rely on trusted providers to run PaperBank, such as our hosting provider. When paid plans launch, payments
        will be handled by payment providers like JazzCash and EasyPaisa, who process transactions under their own
        privacy policies. We never store your full card or wallet credentials ourselves.
      </p>

      <h2>Children&apos;s privacy</h2>
      <p>
        PaperBank is an educational tool. You can browse and generate papers without creating an account or providing
        personal information. We do not knowingly collect personal data from children beyond what is described above.
      </p>

      <h2>Your choices</h2>
      <p>
        You can clear locally stored test results through your browser at any time. For any request about information you
        have shared with us, contact us and we will help.
      </p>

      <h2>Changes to this policy</h2>
      <p>We may update this policy from time to time. The &quot;last updated&quot; date above shows the latest version.</p>

      <h2>Contact</h2>
      <p>
        Questions about privacy? Email{" "}
        <a className="inline" href={`mailto:${SITE.email}`}>
          {SITE.email}
        </a>{" "}
        or see our <Link className="inline" href="/contact">Contact page</Link>.
      </p>
    </DocPage>
  );
}
