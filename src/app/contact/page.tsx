import type { Metadata } from "next";
import "../site.css";
import { DocPage } from "@/components/site/DocPage";
import { SITE } from "@/lib/seo";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Contact Us",
  description: `Contact ${SITE.name} by email or WhatsApp for support, feedback, or to request a new board or subject.`,
  path: "/contact",
});

export default function ContactPage() {
  return (
    <DocPage
      title="Contact Us"
      path="/contact"
      lede="We'd love to hear from you — whether it's a question, feedback, a bug, or a board or subject you want us to add."
    >
      <div className="contact-cards">
        <a className="contact-card" href={SITE.whatsapp}>
          <span className="contact-ic">💬</span>
          <span className="contact-t">WhatsApp</span>
          <span className="contact-v">{SITE.whatsappDisplay}</span>
          <span className="contact-go">Message us →</span>
        </a>
        <a className="contact-card" href={`mailto:${SITE.email}`}>
          <span className="contact-ic">✉️</span>
          <span className="contact-t">Email</span>
          <span className="contact-v">{SITE.email}</span>
          <span className="contact-go">Send email →</span>
        </a>
      </div>

      <h2>What we can help with</h2>
      <p>
        Support with generating or downloading papers, questions about a board&apos;s pattern or syllabus, reporting a
        mistake in a paper, partnership and school enquiries, and requests to add a new board, class or subject. We usually
        reply within one working day.
      </p>

      <h2>For schools and academies</h2>
      <p>
        If you run a school or academy and want bulk paper generation, branded papers, or multiple teacher accounts, message
        us on WhatsApp at {SITE.whatsappDisplay} and we&apos;ll set you up.
      </p>
    </DocPage>
  );
}
