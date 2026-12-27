// Helpers that build Next.js Metadata objects and JSON-LD graphs, so every page is unique,
// canonical and entity-rich without repeating boilerplate.

import type { Metadata } from "next";
import { SITE } from "./seo";

interface MetaInput {
  title: string; // page title WITHOUT the site suffix
  description: string;
  path: string; // "/punjab-board/9th-class/physics"
  keywords?: string[];
  noBrand?: boolean; // skip the " | PaperBank" suffix when the title is already long
}

/** Share image shown when a paperbank.pk link is posted on WhatsApp, Facebook or X (built by brand/make_og_image.py). */
export const OG_IMAGE = {
  url: "/og-image.png",
  width: 1200,
  height: 630,
  alt: "PaperBank: board-pattern papers, guess papers and online tests for the 2027 exams",
};

export function pageMetadata({ title, description, path, keywords, noBrand }: MetaInput): Metadata {
  const url = `${SITE.url}${path === "/" ? "" : path}`;
  // Keep titles short (≈60 chars) for search: home uses "PaperBank — <title>", others "<title> | PaperBank"
  // (brand suffix dropped when the page title is already long, e.g. board/class/subject pages).
  const fullTitle = path === "/" ? `${SITE.name} — ${title}` : noBrand ? title : `${title} | ${SITE.name}`;
  return {
    title: fullTitle,
    description,
    keywords,
    alternates: { canonical: url },
    openGraph: {
      title: fullTitle,
      description,
      url,
      siteName: SITE.name,
      locale: SITE.locale,
      type: "website",
      images: [OG_IMAGE],
    },
    twitter: {
      card: "summary_large_image",
      title: fullTitle,
      description,
      site: SITE.twitter,
      images: [OG_IMAGE.url],
    },
  };
}

// ---- JSON-LD builders ----

export function organizationLd() {
  return {
    "@context": "https://schema.org",
    "@type": "EducationalOrganization",
    "@id": `${SITE.url}/#organization`,
    name: SITE.name,
    url: SITE.url,
    description: SITE.description,
    email: SITE.email,
    areaServed: { "@type": "Country", name: "Pakistan" },
    sameAs: [] as string[],
  };
}

export function websiteLd() {
  return {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": `${SITE.url}/#website`,
    name: SITE.name,
    url: SITE.url,
    description: SITE.description,
    publisher: { "@id": `${SITE.url}/#organization` },
    inLanguage: "en",
    potentialAction: {
      "@type": "SearchAction",
      target: { "@type": "EntryPoint", urlTemplate: `${SITE.url}/search?q={search_term_string}` },
      "query-input": "required name=search_term_string",
    },
  };
}

export function softwareAppLd() {
  return {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    "@id": `${SITE.url}/#app`,
    name: `${SITE.name} Paper Generator`,
    url: `${SITE.url}/generator`,
    applicationCategory: "EducationalApplication",
    operatingSystem: "Any (web browser)",
    description:
      "Generate unlimited board-pattern exam papers, model papers and online tests for Pakistani boards.",
    offers: { "@type": "Offer", price: "0", priceCurrency: "PKR" },
    publisher: { "@id": `${SITE.url}/#organization` },
  };
}

export function breadcrumbLd(items: { name: string; path: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: items.map((it, i) => ({
      "@type": "ListItem",
      position: i + 1,
      name: it.name,
      item: `${SITE.url}${it.path === "/" ? "" : it.path}`,
    })),
  };
}

export function faqLd(faqs: { q: string; a: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: faqs.map((f) => ({
      "@type": "Question",
      name: f.q,
      acceptedAnswer: { "@type": "Answer", text: f.a },
    })),
  };
}

export function courseLd(opts: { name: string; description: string; path: string; subject: string }) {
  return {
    "@context": "https://schema.org",
    "@type": "Course",
    name: opts.name,
    description: opts.description,
    url: `${SITE.url}${opts.path}`,
    about: opts.subject,
    inLanguage: "en",
    provider: { "@id": `${SITE.url}/#organization` },
    isAccessibleForFree: true,
  };
}
