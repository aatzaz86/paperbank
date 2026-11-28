import type { NextConfig } from "next";

// Static export: the whole app is plain files, so it can be hosted anywhere
// (Vercel, or the Claude preview). Change this when we add a server or database.
const nextConfig: NextConfig = {
  output: "export",
  images: { unoptimized: true },
  // PREVIEW=1 builds with relative file paths, for hosting inside a sub-folder (the Claude preview).
  ...(process.env.PREVIEW ? { assetPrefix: process.env.PREVIEW_PREFIX ?? "./" } : {}),
};

export default nextConfig;
