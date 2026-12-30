import Link from "next/link";
import type { Metadata } from "next";
import "./site.css";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { SiteScripts } from "@/components/site/SiteScripts";

// Shown for any address the site does not have (the static build writes it as 404.html).
export const metadata: Metadata = {
  title: "Page not found | PaperBank",
  robots: { index: false, follow: true },
};

export default function NotFound() {
  return (
    <div className="pbsite no-js">
      <SiteHeader variant="hero" />

      <section className="page-hero">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
        </div>
        <div className="wrap">
          <h1>Page not found</h1>
          <p className="lede">The page you were looking for isn&apos;t here.</p>
          <div className="cta-row">
            <Link href="/" className="btn btn-lg">Go to the homepage</Link>
            <Link href="/generator" className="btn btn-lg btn-ghost">Open the Paper Generator</Link>
          </div>
        </div>
      </section>

      <SiteFooter />
      <SiteScripts />
    </div>
  );
}
