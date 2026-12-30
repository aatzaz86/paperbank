import type { Metadata, Viewport } from "next";
import Script from "next/script";
// Paper fonts are bundled with the app so printing and PDFs never depend on an outside font server.
// (only the character sets papers use: Latin, Greek for θ π Δ, Arabic script for Urdu)
// Noto Serif medium (500) is the paper text: darker than Times on black-and-white school printers
import "@fontsource/noto-serif/latin-500.css";
import "@fontsource/noto-serif/latin-700.css";
import "@fontsource/noto-serif/latin-ext-500.css";
import "@fontsource/noto-serif/greek-500.css";
import "@fontsource/noto-serif/greek-700.css";
import "@fontsource/tinos/latin-400.css";
import "@fontsource/tinos/latin-700.css";
import "@fontsource/tinos/latin-ext-400.css";
import "@fontsource/tinos/greek-400.css";
import "@fontsource/tinos/greek-700.css";
import "@fontsource/noto-nastaliq-urdu/arabic-400.css";
import "@fontsource/amiri/arabic-400.css";
import "@fontsource/noto-nastaliq-urdu/arabic-700.css";
import "@fontsource/noto-nastaliq-urdu/latin-400.css";
import "./globals.css";
import { SITE } from "@/lib/seo";
import { organizationLd, websiteLd, OG_IMAGE } from "@/lib/pageMeta";
import { JsonLd } from "@/components/JsonLd";

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  // Plain string (no template): each page sets its full title via pageMetadata (which adds the brand
  // itself), so we don't double up the " | PaperBank" suffix. Used as-is only for a page with no title.
  title: `${SITE.name} — Board Papers & Online Tests`,
  description: SITE.description,
  applicationName: SITE.name,
  authors: [{ name: SITE.name, url: SITE.url }],
  creator: SITE.name,
  publisher: SITE.name,
  robots: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1 },
  verification: { google: "81wBAIQKM5-LC1EoDhx0uGZ3p_4g9w-HdmgaY5t9KaY" },
  openGraph: {
    type: "website",
    siteName: SITE.name,
    locale: SITE.locale,
    url: SITE.url,
    title: `${SITE.name} — ${SITE.tagline}`,
    description: SITE.description,
    images: [OG_IMAGE],
  },
  twitter: { card: "summary_large_image", site: SITE.twitter, images: [OG_IMAGE.url] },
};

export const viewport: Viewport = { width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        {/* eslint-disable-next-line @next/next/no-page-custom-font */}
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;600;700&display=swap"
        />
        {/* Marketing pages use Geist + Geist Mono (Awl & Edge design); the app keeps Hanken Grotesk. */}
        {/* eslint-disable-next-line @next/next/no-page-custom-font */}
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700;800;900&family=Geist+Mono:wght@400;500&display=swap"
        />
        <JsonLd data={[organizationLd(), websiteLd()]} />
        {/* Google AdSense (publisher ca-pub-4873549326621281): site ownership code, on every page. No ad units yet. */}
        <script
          async
          src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4873549326621281"
          crossOrigin="anonymous"
        />
        {/* Google Tag Manager (container GTM-W6X9RCRT) — loads on every page automatically */}
        <Script id="gtm" strategy="afterInteractive">
          {`(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-W6X9RCRT');`}
        </Script>
        {/* Google Analytics 4 (GA4) — property "Paper Bank", measurement ID G-D394FL7J1H */}
        <Script src="https://www.googletagmanager.com/gtag/js?id=G-D394FL7J1H" strategy="afterInteractive" />
        <Script id="ga4" strategy="afterInteractive">
          {`window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}gtag('js', new Date());gtag('config', 'G-D394FL7J1H');`}
        </Script>
      </head>
      <body>
        {/* Google Tag Manager (noscript) — for browsers with JavaScript turned off */}
        <noscript>
          <iframe
            src="https://www.googletagmanager.com/ns.html?id=GTM-W6X9RCRT"
            height="0"
            width="0"
            style={{ display: "none", visibility: "hidden" }}
          />
        </noscript>
        {children}
      </body>
    </html>
  );
}
