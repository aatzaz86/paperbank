import Link from "next/link";
import { SITE, seoBoards, COMING_SOON_BOARDS } from "@/lib/seo";
import { BrandMark } from "./BrandMark";
import { FooterYear } from "./FooterYear";

export function SiteFooter() {
  const boards = seoBoards();
  return (
    <div className="pbsite">
    <footer className="foot">
      <div className="wrap foot-grid">
        <div className="foot-brand">
          <BrandMark />
          <p>Board-pattern exam papers, model papers and online tests for Pakistani students and teachers.</p>
        </div>
        <div>
          <h3>Boards</h3>
          <nav>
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
          </nav>
        </div>
        <div>
          <h3>Product</h3>
          <nav>
            <Link href="/generator">Paper Generator</Link>
            <Link href="/online-test">Student Online Test</Link>
            <Link href="/guess-papers">Guess Papers 2027</Link>
            <Link href="/teacher-tools/timetable-maker">Timetable Maker</Link>
            <Link href="/teacher-tools/certificate-maker">Certificate Maker</Link>
            <Link href="/punjab-board/pairing-scheme">Pairing Scheme 2027</Link>
            <Link href="/#pricing">Pricing</Link>
          </nav>
        </div>
        <div>
          <h3>Company</h3>
          <nav>
            <Link href="/about">About Us</Link>
            <Link href="/contact">Contact Us</Link>
            <Link href="/privacy-policy">Privacy Policy</Link>
            <Link href="/terms">Terms of Service</Link>
            <Link href="/disclaimer">Disclaimer</Link>
          </nav>
        </div>
        <div>
          <h3>Contact</h3>
          <nav>
            <a href={`mailto:${SITE.email}`}>{SITE.email}</a>
            <a href={SITE.whatsapp}>WhatsApp: {SITE.whatsappDisplay}</a>
          </nav>
        </div>
      </div>
      <div className="wrap foot-base">
        <p>© <FooterYear built={new Date().getFullYear()} /> PaperBank. Board-pattern papers for Punjab, Federal, Sindh, KPK &amp; Balochistan boards.</p>
        <p>Made for Pakistani classrooms.</p>
      </div>
    </footer>
    </div>
  );
}
