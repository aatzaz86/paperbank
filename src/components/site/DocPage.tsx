import Link from "next/link";
import { SiteHeader } from "./SiteHeader";
import { SiteFooter } from "./SiteFooter";
import { StickyCta } from "./StickyCta";
import { SiteScripts } from "./SiteScripts";
import { JsonLd } from "@/components/JsonLd";
import { breadcrumbLd } from "@/lib/pageMeta";

/**
 * Content pages (About, Contact, legal) in the Awl & Edge style: a dark page-hero with
 * breadcrumb + title + optional lede, then the body in a light reading column.
 */
export function DocPage({
  title,
  path,
  updated,
  lede,
  children,
}: {
  title: string;
  path: string;
  updated?: string;
  lede?: string;
  children: React.ReactNode;
}) {
  const crumbs = [
    { name: "Home", path: "/" },
    { name: title, path },
  ];
  return (
    <div className="pbsite no-js">
      <JsonLd data={breadcrumbLd(crumbs)} />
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
                <li key={c.path}>{i < crumbs.length - 1 ? <Link href={c.path}>{c.name}</Link> : <span>{c.name}</span>}</li>
              ))}
            </ol>
          </nav>
          <h1>{title}</h1>
          {lede && <p className="lede">{lede}</p>}
          {updated && <p className="doc-updated">Last updated: {updated}</p>}
        </div>
      </section>

      <main className="doc">{children}</main>

      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
      <SiteScripts />
    </div>
  );
}
