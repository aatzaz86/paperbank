import { SiteHeader } from "./SiteHeader";
import { SiteFooter } from "./SiteFooter";
import { StickyCta } from "./StickyCta";
import { Breadcrumb } from "./Breadcrumb";
import { JsonLd } from "@/components/JsonLd";
import { breadcrumbLd } from "@/lib/pageMeta";

/** Simple header/breadcrumb/footer wrapper for static content pages (About, legal, etc.). */
export function DocPage({
  title,
  path,
  updated,
  children,
}: {
  title: string;
  path: string;
  updated?: string;
  children: React.ReactNode;
}) {
  const crumbs = [
    { name: "Home", path: "/" },
    { name: title, path },
  ];
  return (
    <div className="pbsite">
      <JsonLd data={breadcrumbLd(crumbs)} />
      <SiteHeader />
      <Breadcrumb items={crumbs} />
      <main className="doc">
        <h1>{title}</h1>
        {updated && <p className="doc-updated">Last updated: {updated}</p>}
        {children}
      </main>
      <SiteFooter />
      <StickyCta href="/generator" label="Create Paper" />
    </div>
  );
}
