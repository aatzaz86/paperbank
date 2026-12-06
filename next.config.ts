import type { NextConfig } from "next";

// For the Claude artifact preview, build as static files with relative paths.
// On Vercel we run Next.js natively.
// NOTE: www ↔ apex canonical redirect is handled in Vercel's Domain settings
// (set paperbank.pk as the primary domain). Doing it here too can cause a redirect loop.
const nextConfig: NextConfig = process.env.PREVIEW
  ? { output: "export", images: { unoptimized: true }, assetPrefix: process.env.PREVIEW_PREFIX ?? "./" }
  : {};

export default nextConfig;
