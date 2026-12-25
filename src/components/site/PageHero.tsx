import Link from "next/link";
import type { ReactNode } from "react";
import { SiteHeader } from "./SiteHeader";

type Crumb = { name: string; path: string };

/**
 * Shared centered hero band for all SEO pages (board, class, subject, past
 * papers, guess paper, pairing scheme). Keeps the H1, lede, breadcrumb and
 * optional call-to-action identical and centered on every page, so no page is
 * left-aligned or sized differently from the others.
 */
export function PageHero({
  crumbs,
  title,
  lede,
  children,
}: {
  crumbs: Crumb[];
  title: ReactNode;
  lede: ReactNode;
  children?: ReactNode;
}) {
  return (
    <>
      <SiteHeader variant="hero" />
      <section className="page-hero">
        <div className="hero-bg" aria-hidden="true">
          <div className="grid" />
          <div className="glow g1" />
          <div className="glow g2" />
        </div>
        <div className="wrap">
          <nav className="crumbs" aria-label="Breadcrumb">
            <ol>
              {crumbs.map((c, i) => (
                <li key={c.path}>
                  {i < crumbs.length - 1 ? <Link href={c.path}>{c.name}</Link> : <span>{c.name}</span>}
                </li>
              ))}
            </ol>
          </nav>
          <h1>{title}</h1>
          <p className="lede">{lede}</p>
          {children}
        </div>
      </section>
    </>
  );
}
