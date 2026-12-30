import type { MetadataRoute } from "next";
import { SITE, seoBoards, seoClasses, allSeoSubjects, COMING_SOON_BOARDS } from "@/lib/seo";
import { pastPaperSubjects, guessPaperSubjects, allPastPaperPages } from "@/lib/seoPapers";
import { chapterEngineSubjects, seoChaptersFor } from "@/lib/seoChapters";
import { patternNeedsUpdate } from "@/lib/patternBasis";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  const entry = (path: string, priority: number, freq: MetadataRoute.Sitemap[number]["changeFrequency"]) => ({
    url: `${SITE.url}${path === "/" ? "" : path}`,
    lastModified: now,
    changeFrequency: freq,
    priority,
  });

  const urls: MetadataRoute.Sitemap = [
    entry("/", 1.0, "weekly"),
    entry("/generator", 0.9, "weekly"),
    entry("/online-test", 0.9, "weekly"),
    entry("/teacher-tools/timetable-maker", 0.8, "monthly"),
    entry("/teacher-tools/certificate-maker", 0.8, "monthly"),
    entry("/guess-papers", 0.8, "weekly"),
    entry("/about", 0.4, "monthly"),
    entry("/contact", 0.4, "monthly"),
    entry("/privacy-policy", 0.3, "yearly"),
    entry("/terms", 0.3, "yearly"),
    entry("/disclaimer", 0.3, "yearly"),
  ];

  for (const b of seoBoards()) {
    urls.push(entry(b.path, 0.8, "weekly"));
    if (b.id !== "pctb") urls.push(entry(`${b.path}/pairing-scheme`, 0.7, "monthly"));
    for (const c of seoClasses(b.id)) urls.push(entry(c.path, 0.7, "weekly"));
  }
  for (const s of allSeoSubjects()) {
    urls.push(entry(s.path, 0.8, "weekly"));
    // Pairing pages that don't match the board's own model paper yet are noindex, so keep them out of the sitemap.
    if (!s.key.startsWith("pctb-") && !patternNeedsUpdate(s.board, s.cls, s.subject)) urls.push(entry(`${s.path}/pairing-scheme`, 0.6, "monthly"));
  }
  for (const s of chapterEngineSubjects()) for (const c of seoChaptersFor(s)) urls.push(entry(c.path, 0.6, "monthly"));
  for (const s of pastPaperSubjects()) urls.push(entry(`${s.path}/past-papers`, 0.8, "weekly"));
  for (const p of allPastPaperPages()) urls.push(entry(p.path, 0.7, "monthly"));
  for (const s of guessPaperSubjects()) urls.push(entry(`${s.path}/guess-paper`, 0.8, "weekly"));
  for (const b of COMING_SOON_BOARDS) urls.push(entry(b.path, 0.5, "monthly"));

  return urls;
}
