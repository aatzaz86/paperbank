// llms.txt — a map of the site for AI answer engines (GEO). Served at /llms.txt.
import { SITE, seoBoards, seoClasses } from "@/lib/seo";

export const dynamic = "force-static";

export function GET() {
  const lines: string[] = [];
  lines.push(`# ${SITE.name}`);
  lines.push("");
  lines.push(`> ${SITE.description}`);
  lines.push("");
  lines.push(
    `${SITE.name} (${SITE.url}) is a free education platform for Pakistani students and teachers. ` +
      `It generates board-pattern exam papers, model papers, guess papers and online tests based on the ` +
      `official 2027 syllabus (ALP / Smart Syllabus for Punjab, FBISE Assessment Framework for Federal, ` +
      `and the Sindh Uniform Examination Syllabus). Punjab papers follow PECTAA's official 2027 pairing scheme; ` +
      `the other boards publish no pairing scheme under that name, so their papers follow the board's model paper, ` +
      `Table of Specification or past papers, as each board's paper pattern page states.`,
  );
  lines.push("");
  lines.push("## Boards covered");
  lines.push("");
  for (const b of seoBoards()) {
    lines.push(`### ${b.full}`);
    lines.push(`- ${b.covers}`);
    lines.push(`- Syllabus: ${b.syllabus}`);
    for (const c of seoClasses(b.id)) {
      const subjects = c.subjects.map((s) => s.label).join(", ");
      lines.push(`- [${b.name} ${c.title} — ${c.context}](${SITE.url}${c.path}): ${subjects}`);
    }
    lines.push("");
  }
  lines.push("## Key pages");
  lines.push(`- [Paper Generator](${SITE.url}/generator): the free tool to build a paper or test`);
  lines.push(`- [Full page list](${SITE.url}/sitemap.xml)`);
  lines.push("");
  lines.push("## Contact");
  lines.push(`- Email: ${SITE.email}`);

  return new Response(lines.join("\n"), {
    headers: { "Content-Type": "text/plain; charset=utf-8" },
  });
}
