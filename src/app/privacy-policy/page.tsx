import Link from "next/link";
import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Privacy Policy",
  description: `How ${SITE.name} handles your information. Covers cookies, Google Analytics and Google AdSense ads. We never sell your data.`,
  path: "/privacy-policy",
});

export default function PrivacyPage() {
  return (
    <DocPage title="Privacy Policy" path="/privacy-policy" updated="30 December 2026">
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
          <b>Usage data:</b> we use Google Analytics (through Google Tag Manager) to understand how the site is used, for
          example which pages are popular, which devices visitors use and roughly where they are. Google Analytics uses
          cookies and collects information such as your browser, device and pages visited. We look at this information in
          totals and do not use it to identify you personally.
        </li>
        <li>
          <b>Advertising data:</b> we show ads through Google AdSense. Google and its partners may collect information
          from your browser, such as cookies, device identifiers and the pages you visit, to show and measure ads. See{" "}
          <a className="inline" href="#advertising">Advertising</a> below.
        </li>
      </ul>

      <h2>How we use information</h2>
      <p>
        We use information to provide and improve PaperBank, to respond to your messages, and, once available, to
        operate accounts and process payments. We do not sell your personal information to anyone.
      </p>

      <h2>Service providers</h2>
      <p>
        We rely on trusted providers to run PaperBank, such as our hosting provider, Google Analytics for visitor statistics and Google AdSense for ads. When paid plans launch, payments
        will be handled by payment providers like JazzCash and EasyPaisa, who process transactions under their own
        privacy policies. We never store your full card or wallet credentials ourselves.
      </p>

      <h2>Cookies</h2>
      <p>
        Cookies are small text files that a website stores in your browser. {SITE.name} itself does not need cookies to
        generate papers. Cookies are set by the Google services we use: Google Analytics, to count visits and see how
        pages are used, and Google AdSense, to show ads. You can block or delete cookies in your browser settings. The
        paper generator keeps working without them.
      </p>

      <h2 id="advertising" style={{ scrollMarginTop: 130 }}>
        Advertising
      </h2>
      <p>
        {SITE.name} is free to use, and ads help pay for it. We use Google AdSense to show ads on our pages.
      </p>
      <ul>
        <li>
          Third-party vendors, including Google, use cookies to show ads based on your earlier visits to this website or
          to other websites.
        </li>
        <li>
          Google&apos;s use of advertising cookies lets Google and its partners show you ads based on your visits to{" "}
          {SITE.name} and other sites on the internet.
        </li>
        <li>
          You can turn off personalised advertising in{" "}
          <a className="inline" href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">
            Google Ad Settings
          </a>
          . You can also opt out of other vendors&apos; cookies for personalised advertising at{" "}
          <a className="inline" href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">
            aboutads.info
          </a>
          .
        </li>
        <li>
          If you turn off personalised ads, you may still see ads, but they will be based on things like the page you
          are reading rather than your browsing history.
        </li>
      </ul>
      <p>
        To learn more, read{" "}
        <a
          className="inline"
          href="https://policies.google.com/technologies/partner-sites"
          target="_blank"
          rel="noopener noreferrer"
        >
          how Google uses information from sites that use its services
        </a>{" "}
        and{" "}
        <a className="inline" href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">
          how Google uses cookies in advertising
        </a>
        . We do not control the cookies that Google and its partners set, and we do not see the information they collect
        for ads.
      </p>

      <h2>Children&apos;s privacy</h2>
      <p>
        PaperBank is an educational tool. You can browse and generate papers without creating an account or providing
        personal information. We do not knowingly collect personal data from children beyond what is described above.
      </p>

      <h2>Your choices</h2>
      <ul>
        <li>Clear locally stored test results and cookies through your browser settings at any time.</li>
        <li>
          Turn off personalised ads in{" "}
          <a className="inline" href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">
            Google Ad Settings
          </a>
          .
        </li>
        <li>
          Stop Google Analytics from collecting your visits with the{" "}
          <a className="inline" href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener noreferrer">
            Google Analytics opt-out browser add-on
          </a>
          .
        </li>
        <li>For any request about information you have shared with us, contact us and we will help.</li>
      </ul>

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
