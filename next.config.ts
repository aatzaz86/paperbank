import type { NextConfig } from "next";

// For the Claude artifact preview, build as static files with relative paths.
// On Vercel we run Next.js natively and add a www → apex redirect so there is one
// canonical host (https://paperbank.pk) and no duplicate-content / canonical mismatch.
const nextConfig: NextConfig = process.env.PREVIEW
  ? { output: "export", images: { unoptimized: true }, assetPrefix: process.env.PREVIEW_PREFIX ?? "./" }
  : {
      async redirects() {
        return [
          {
            source: "/:path*",
            has: [{ type: "host", value: "www.paperbank.pk" }],
            destination: "https://paperbank.pk/:path*",
            permanent: true,
          },
        ];
      },
    };

export default nextConfig;
