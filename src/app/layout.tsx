import type { Metadata, Viewport } from "next";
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

export const metadata: Metadata = {
  title: "PaperKit",
  description: "Board-pattern test papers for Pakistani schools",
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
      </head>
      <body>{children}</body>
    </html>
  );
}
