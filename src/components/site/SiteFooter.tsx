import Link from "next/link";
import { SITE, seoBoards, COMING_SOON_BOARDS } from "@/lib/seo";

export function SiteFooter() {
  const boards = seoBoards();
  return (
    <footer className="footer">
      <div className="footer-inner">
        <div className="footer-brand">
          <span className="logo-icon">📄</span> PaperBank
          <p>Board-pattern exam papers, model papers and online tests for Pakistani students and teachers.</p>
        </div>
        <div className="footer-links">
          <h4>Boards</h4>
          {boards.map((b) => (
            <Link key={b.id} href={b.path}>
              {b.name}
            </Link>
          ))}
          {COMING_SOON_BOARDS.map((b) => (
            <Link key={b.id} href={b.path}>
              {b.name} (soon)
            </Link>
          ))}
        </div>
        <div className="footer-links">
          <h4>Product</h4>
          <Link href="/generator">Paper Generator</Link>
          <Link href="/online-test">Student Online Test</Link>
          <Link href="/#pricing">Pricing</Link>
        </div>
        <div className="footer-links">
          <h4>Company</h4>
          <Link href="/about">About Us</Link>
          <Link href="/contact">Contact Us</Link>
          <Link href="/privacy-policy">Privacy Policy</Link>
          <Link href="/terms">Terms of Service</Link>
          <Link href="/disclaimer">Disclaimer</Link>
        </div>
        <div className="footer-links">
          <h4>Contact</h4>
          <a href={`mailto:${SITE.email}`}>{SITE.email}</a>
          <a href={SITE.whatsapp}>WhatsApp: {SITE.whatsappDisplay}</a>
        </div>
      </div>
      <div className="footer-bottom">
        © {new Date().getFullYear()} PaperBank. Board-pattern papers for Punjab, Federal &amp; Sindh boards.
      </div>
    </footer>
  );
}
