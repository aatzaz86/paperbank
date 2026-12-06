import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // For the Claude artifact preview, build as static files with relative paths.
  // On Vercel these are ignored: Vercel runs Next.js natively.
  ...(process.env.PREVIEW
    ? { output: "export" as const, images: { unoptimized: true }, assetPrefix: process.env.PREVIEW_PREFIX ?? "./" }
    : {}),
};

export default nextConfig;
