// Print the paper, or save it as a file when printing is not allowed
// (for example inside the Claude preview, where window.print is blocked).

const FONTS =
  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tinos:wght@400;700&family=Noto+Nastaliq+Urdu:wght@400;700&display=swap">';

/** A standalone HTML file of the paper that opens and prints in any browser. */
export function paperHtml(title: string): string {
  const el = document.getElementById("paper");
  if (!el) return "";
  const clone = el.cloneNode(true) as HTMLElement;
  clone.querySelectorAll(".no-print").forEach((n) => n.remove());
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${escapeHtml(title)}</title>${FONTS}<style>body{margin:0;background:#fff}</style></head><body>${clone.outerHTML}</body></html>`;
}

function escapeHtml(s: string) {
  return s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);
}

interface DownloadsApi {
  save(req: { filename: string; data: string }): Promise<unknown>;
}

function inClaudePreview(): boolean {
  return typeof window !== "undefined" && typeof (window as unknown as { claude?: { use?: unknown } }).claude?.use === "function";
}

/** Returns a short message for the user describing what happened. */
export async function printOrSave(filename: string, title: string): Promise<string> {
  if (!inClaudePreview()) {
    window.print();
    return "";
  }
  const claude = (window as unknown as { claude: { use(name: string): Promise<DownloadsApi | null> } }).claude;
  const dl = await claude.use("downloads");
  if (!dl) return "Printing isn't available in this preview.";
  try {
    await dl.save({ filename, data: paperHtml(title) });
    return "Saved. Open the file and press Ctrl+P to print or save as PDF.";
  } catch (e) {
    const code = (e as { code?: string })?.code;
    return code === "declined" ? "Download cancelled." : "Couldn't save the file here.";
  }
}
