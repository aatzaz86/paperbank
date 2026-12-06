import type { Metadata } from "next";
import "../site.css";
import { App } from "@/components/App";
import { SiteHeader } from "@/components/site/SiteHeader";
import { SiteFooter } from "@/components/site/SiteFooter";
import { pageMetadata } from "@/lib/pageMeta";

export const metadata: Metadata = pageMetadata({
  title: "Paper Generator — Create Board-Pattern Papers & Tests",
  description:
    "Generate board-pattern exam papers, model papers and chapter-wise tests for Punjab, Federal and Sindh boards. Free to start, download as PDF or Word.",
  path: "/generator",
});

export default function GeneratorPage() {
  return (
    <div className="site">
      <SiteHeader />
      <App />
      <SiteFooter />
    </div>
  );
}
