// Print, PDF and Word (.docx) files of the paper.
// PDF: the browser draws the paper (so Urdu letters join correctly), we cut it into pages between questions.
// Word: built from the paper itself, so teachers can edit it in MS Word.
import type { Paper, PaperSection, QItem } from "./types";
import { longOrder, matchColumn, optionOrder, slotOrder } from "./generator";
import { formatMinutes, SET_NAMES, titles, type SchoolDetails } from "./school";
import { contentHeightPx, contentWidthPx, FONT_PX, MARGIN_MM, PAGE_MM, type PageSetup, type PaperLang } from "./pageSetup";
import { longAttemptOf, longOneTitle, splitLtr, UR, UR_LETTERS, urClass, urLongNote, urLongOneTitle, urMinutes, urShortTitle, urSubject } from "./paperLang";

// ---------------------------------------------------------------- saving a file

interface DownloadsApi {
  save(req: { filename: string; data: string | Blob }): Promise<unknown>;
}

function claudeApi(): { use(name: string): Promise<DownloadsApi | null> } | null {
  const c = (window as unknown as { claude?: { use?: unknown } }).claude;
  return c && typeof c.use === "function" ? (c as { use(name: string): Promise<DownloadsApi | null> }) : null;
}

/** True inside the Claude preview, where the browser's print window is blocked. */
export const printBlocked = () => typeof window !== "undefined" && claudeApi() !== null;

/** Save a file to the teacher's device. Returns a short message for the screen. */
export async function saveFile(filename: string, data: Blob): Promise<string> {
  const claude = claudeApi();
  if (claude) {
    const dl = await claude.use("downloads");
    if (!dl) return "Saving files isn't available in this preview.";
    try {
      await dl.save({ filename, data });
      return `Saved ${filename}.`;
    } catch (e) {
      const code = (e as { code?: string })?.code;
      return code === "declined" ? "Download cancelled." : "Couldn't save the file here.";
    }
  }
  const url = URL.createObjectURL(data);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 4000);
  return `Saved ${filename}.`;
}

/** The browser's own print window, with the teacher's page setup. */
export function printPaper(): string {
  if (printBlocked()) return "Printing is blocked inside this preview. Use Save PDF, then print the PDF.";
  window.print();
  return "";
}

// ---------------------------------------------------------------- PDF

/** Draw the paper (#paper) into a PDF with the given page setup. */
export async function paperPdf(setup: PageSetup): Promise<Blob> {
  const [{ default: html2canvas }, { jsPDF }] = await Promise.all([import("html2canvas-pro"), import("jspdf")]);
  const src = document.getElementById("paper");
  if (!src) throw new Error("no paper");
  const widthPx = contentWidthPx(setup);
  const pageH = contentHeightPx(setup);

  // a copy of the paper at the printed width and text size, without teacher-only labels and buttons
  const holder = document.createElement("div");
  holder.style.cssText = `position:fixed;left:-20000px;top:0;width:${widthPx}px;background:#fff;z-index:-1`;
  const clone = src.cloneNode(true) as HTMLElement;
  clone.querySelectorAll(".no-print").forEach((n) => n.remove());
  clone.classList.add("pdfmode");
  clone.style.setProperty("--fs", `${FONT_PX[setup.font]}px`);
  clone.style.width = `${widthPx}px`;
  holder.appendChild(clone);
  document.body.appendChild(holder);
  try {
    await document.fonts.ready;
    const top = clone.getBoundingClientRect().top;
    const total = clone.scrollHeight;
    // safe places to start a new page: under a question, a part, a heading
    const cuts = new Set<number>();
    clone.querySelectorAll("li, .lpart, .long, .p-q, .p-part, .p-note, .p-fill, .p-meta, .p-test, .ans-mcq").forEach((el) => {
      cuts.add(Math.ceil(el.getBoundingClientRect().bottom - top) + 2);
    });
    const forced = [...clone.querySelectorAll(".break")].map((el) => Math.floor(el.getBoundingClientRect().top - top)).filter((y) => y > 0);
    const sorted = [...cuts].filter((y) => y < total).sort((a, b) => a - b);

    const scale = 2.4;
    const canvas = await html2canvas(clone, { scale, backgroundColor: "#ffffff", useCORS: true, logging: false, windowWidth: widthPx });

    const [pw, ph] = PAGE_MM[setup.size];
    const m = MARGIN_MM[setup.margin];
    const pdf = new jsPDF({ unit: "mm", format: [pw, ph], orientation: "portrait", compress: true });
    const mmPerPx = (pw - 2 * m) / widthPx;
    let start = 0;
    let first = true;
    while (start < total - 1) {
      const limit = start + pageH;
      const force = forced.find((y) => y > start + 20 && y <= limit);
      let end: number;
      if (force) end = force;
      else if (limit >= total) end = total;
      else {
        const fit = sorted.filter((y) => y > start + pageH * 0.4 && y <= limit);
        end = fit.length ? fit[fit.length - 1] : limit;
      }
      const slice = document.createElement("canvas");
      slice.width = canvas.width;
      slice.height = Math.max(1, Math.round((end - start) * scale));
      const ctx = slice.getContext("2d")!;
      ctx.fillStyle = "#fff";
      ctx.fillRect(0, 0, slice.width, slice.height);
      ctx.drawImage(canvas, 0, Math.round(start * scale), canvas.width, slice.height, 0, 0, canvas.width, slice.height);
      if (!first) pdf.addPage([pw, ph], "portrait");
      pdf.addImage(slice.toDataURL("image/jpeg", 0.9), "JPEG", m, m, pw - 2 * m, (end - start) * mmPerPx, undefined, "FAST");
      first = false;
      start = end;
    }
    return pdf.output("blob");
  } finally {
    holder.remove();
  }
}

/** Turn any on-page element into a multi-page A4 PDF (image-based, so all fonts/symbols render). */
export async function elementToPdf(
  el: HTMLElement,
  { widthPx = 760, size = "A4", margin = 12 }: { widthPx?: number; size?: "A4" | "Letter" | "Legal"; margin?: number } = {},
): Promise<Blob> {
  const [{ default: html2canvas }, { jsPDF }] = await Promise.all([import("html2canvas-pro"), import("jspdf")]);
  const holder = document.createElement("div");
  holder.className = "pbsite"; // so .pbsite-scoped styles apply to the cloned content
  holder.style.cssText = `position:fixed;left:-20000px;top:0;width:${widthPx}px;background:#fff;z-index:-1`;
  const clone = el.cloneNode(true) as HTMLElement;
  clone.style.width = `${widthPx}px`;
  holder.appendChild(clone);
  document.body.appendChild(holder);
  try {
    await document.fonts.ready;
    const top = clone.getBoundingClientRect().top;
    const total = clone.scrollHeight;
    const cuts = new Set<number>();
    clone.querySelectorAll("li, h1, h2, h3, p").forEach((e) => cuts.add(Math.ceil(e.getBoundingClientRect().bottom - top) + 4));
    const SIZES: Record<string, [number, number]> = { A4: [210, 297], Letter: [216, 279], Legal: [216, 356] };
    const [pw, ph] = SIZES[size] ?? SIZES.A4;
    const m = margin;
    const mmPerPx = (pw - 2 * m) / widthPx;
    const pageH = Math.floor((ph - 2 * m) / mmPerPx);
    const scale = 2.2;
    const canvas = await html2canvas(clone, { scale, backgroundColor: "#ffffff", useCORS: true, logging: false, windowWidth: widthPx });
    const pdf = new jsPDF({ unit: "mm", format: [pw, ph], orientation: "portrait", compress: true });
    const sorted = [...cuts].filter((y) => y < total).sort((a, b) => a - b);
    let start = 0;
    let first = true;
    while (start < total - 1) {
      const limit = start + pageH;
      let end: number;
      if (limit >= total) end = total;
      else {
        const fit = sorted.filter((y) => y > start + pageH * 0.4 && y <= limit);
        end = fit.length ? fit[fit.length - 1] : limit;
      }
      const slice = document.createElement("canvas");
      slice.width = canvas.width;
      slice.height = Math.max(1, Math.round((end - start) * scale));
      const ctx = slice.getContext("2d")!;
      ctx.fillStyle = "#fff";
      ctx.fillRect(0, 0, slice.width, slice.height);
      ctx.drawImage(canvas, 0, Math.round(start * scale), canvas.width, slice.height, 0, 0, canvas.width, slice.height);
      if (!first) pdf.addPage([pw, ph], "portrait");
      pdf.addImage(slice.toDataURL("image/jpeg", 0.9), "JPEG", m, m, pw - 2 * m, (end - start) * mmPerPx, undefined, "FAST");
      first = false;
      start = end;
    }
    return pdf.output("blob");
  } finally {
    holder.remove();
  }
}

// ---------------------------------------------------------------- Word (.docx)

export interface DocxInput {
  paper: Paper;
  index: Map<string, QItem>;
  school: SchoolDetails;
  set: number;
  subjectLabel: string;
  showKey: boolean;
  /** Language of the answer key (defaults to the paper language). */
  keyLang?: PaperLang;
  showSet: boolean;
  setup: PageSetup;
  ur: (en: string | undefined) => string | undefined;
}

const LETTERS = "abcd";
const LRE = "‪", PDF_ = "‬";

export async function paperDocx(inp: DocxInput): Promise<Blob> {
  const d = await import("docx");
  const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, AlignmentType, BorderStyle, PageBreak } = d;
  const { paper, index, school, set, subjectLabel, setup, ur } = inp;
  const lang = setup.lang;
  const isUr = lang === "ur", isBoth = lang === "both";
  // answer key language (set separately from the paper; falls back to the paper language)
  const kLang = inp.keyLang ?? lang;
  const kUr = kLang === "ur", kBoth = kLang === "both";
  const kLet = (n: number) => (kUr ? UR_LETTERS[n] : kBoth ? `${LETTERS[n]}/${UR_LETTERS[n]}` : LETTERS[n]);
  const pt = FONT_PX[setup.font] * 0.75; // px -> pt
  const hp = (k = 1) => Math.round(pt * k * 2); // half-points
  const EN_FONT = "Cambria", UR_FONT = "Jameel Noori Nastaleeq";
  const none = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
  const noBorders = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };

  const enRun = (t: string, o: { bold?: boolean; size?: number; italics?: boolean } = {}) =>
    new TextRun({ text: t, bold: o.bold, italics: o.italics, size: o.size ?? hp(), font: EN_FONT });
  const urRuns = (t: string, o: { bold?: boolean; size?: number } = {}) =>
    splitLtr(t).map((p) =>
      new TextRun({
        text: p.ltr ? `${LRE}${p.t}${PDF_}` : p.t,
        bold: o.bold,
        size: o.size ?? hp(1.1),
        sizeComplexScript: o.size ?? hp(1.1),
        rightToLeft: !p.ltr,
        font: p.ltr ? EN_FONT : { ascii: EN_FONT, hAnsi: EN_FONT, cs: UR_FONT },
      }),
    );
  // answer-key heading / value runs in the chosen key language
  const kHeadRuns = (en: string, u: string, o: { bold?: boolean; size?: number } = {}) =>
    kUr ? urRuns(u, o) : kBoth ? [enRun(`${en} / `, o), ...urRuns(u, o)] : [enRun(en, o)];
  const kValRuns = (t: string, o: { bold?: boolean; size?: number } = {}) => (kUr ? urRuns(t, o) : [enRun(t, o)]);
  const P = (children: InstanceType<typeof TextRun>[], o: { align?: "center" | "left" | "right" | "both"; rtl?: boolean; after?: number; before?: number; indent?: number; pageBreak?: boolean } = {}) =>
    new Paragraph({
      children: o.pageBreak ? [new PageBreak(), ...children] : children,
      bidirectional: o.rtl,
      alignment: o.align === "center" ? AlignmentType.CENTER : o.align === "right" ? AlignmentType.RIGHT : o.align === "left" ? AlignmentType.LEFT : undefined,
      spacing: { after: o.after ?? 60, before: o.before ?? 0 },
      indent: o.indent ? { start: o.indent } : undefined,
    });
  /** A question line (English, Urdu, or English then Urdu). */
  const qParas = (prefix: string, en: string, o: { indent?: number; bold?: boolean } = {}) => {
    const u = ur(en);
    if (isUr) return [P(u ? [...urRuns(prefix), ...urRuns(u, o)] : [enRun(prefix + en, o)], { rtl: !!u, align: u ? "right" : undefined, indent: o.indent })];
    const out = [P([enRun(prefix + en, o)], { indent: o.indent, after: isBoth ? 0 : 60 })];
    if (isBoth && u && !/^⟨[^⟩]*⟩$/.test(u)) out.push(P(urRuns(u, o), { rtl: true, align: "right" }));
    return out;
  };
  const heading = (en: string, u: string, right?: string) => {
    if (isUr) return [P([...urRuns(u, { bold: true }), ...(right ? urRuns(`   ${right}`, { bold: true }) : [])], { rtl: true, align: "right", before: 120 })];
    const runs = [enRun(en, { bold: true }), ...(right ? [enRun(`   ${right}`, { bold: true })] : [])];
    const out = P(runs, { before: 120, after: isBoth ? 0 : 60 });
    return isBoth ? [out, P(urRuns(u, { bold: true }), { rtl: true, align: "right" })] : [out];
  };
  const cellP = (children: InstanceType<typeof TextRun>[], rtl = false) =>
    new TableCell({ children: [new Paragraph({ children, bidirectional: rtl, alignment: rtl ? AlignmentType.RIGHT : undefined })], borders: noBorders });

  const sname = SET_NAMES[set];
  const objective = paper.sections.filter((s) => s.part === "objective");
  const shorts = paper.sections.filter((s) => s.part === "subjective" && s.type === "short");
  const longs = longOrder(paper.sections.filter((s) => s.type === "long"), set, paper.seed);
  const objMarks = objective.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const subjMarks = paper.totalMarks - objMarks;
  const longNote = [...new Set(longs.map((s) => s.instruction).filter(Boolean))].map((t, i) => (i ? t.charAt(0).toLowerCase() + t.slice(1) : t)).join("; ");
  const longStartNo = objective.length + shorts.length + 1;
  /** A label such as "Class:" in the paper's language; the colon stays outside the Urdu run so it sits correctly. */
  const lblRuns = (en: string, u: string, bold = false) => [
    ...(isUr ? urRuns(u, { bold, size: hp() }) : isBoth ? [enRun(`${en} / `, { bold }), ...urRuns(u, { bold, size: hp() })] : [enRun(en, { bold })]),
    // the left-to-right mark keeps ": 9th" after the Urdu word instead of being pulled into it
    enRun(lang === "en" ? ": " : "\u200E: ", { bold }),
  ];

  const header = (part?: boolean) => {
    const out: (InstanceType<typeof Paragraph> | InstanceType<typeof Table>)[] = [];
    out.push(P([enRun(school.school.trim() || "Your School Name", { bold: true, size: hp(1.5) })], { align: "center", after: 0, pageBreak: part }));
    if (school.urduOn && school.schoolUrdu.trim()) out.push(P(urRuns(school.schoolUrdu, { size: hp(1.3) }), { align: "center", rtl: true, after: 0 }));
    const [tEn, tUr] = titles(school);
    if (isUr && tEn) out.push(P([enRun(tEn, { size: hp(1.1) })], { align: "center", after: 0 }));
    const line = isUr
      ? [tUr, urSubject(subjectLabel), urClass(paper.cls), inp.showSet ? `${UR.paper} ${UR.set[set]}` : "", part ? UR.subjective : ""].filter(Boolean).join(" · ")
      : [tEn, subjectLabel, `Class ${paper.cls}th`, inp.showSet ? `Paper ${sname}` : "", part ? "Subjective" : ""].filter(Boolean).join(" · ");
    out.push(P(isUr ? urRuns(line, { size: hp(1.1) }) : [enRun(line, { size: hp(1.1) })], { align: "center", rtl: isUr, after: !isUr && tUr ? 0 : 120 }));
    if (!isUr && tUr) out.push(P(urRuns(tUr, { size: hp(1.1) }), { align: "center", rtl: true, after: 120 }));
    const meta: [string, string, string][] = [
      ["Class", UR.class, isUr ? urClass(paper.cls).replace(`${UR.class} `, "") : `${paper.cls}th`],
      ["Subject", UR.subject, isUr ? urSubject(subjectLabel) : subjectLabel],
      ["Total marks", UR.total, String(paper.totalMarks)],
      ["Date", UR.date, school.date || "__________"],
    ];
    const line2: [string, string, string][] = [["Name", UR.name, "____________________"], ["Roll No", UR.roll, "________"], ["Section", UR.section, "______"]];
    out.push(
      new Table({
        width: { size: 100, type: WidthType.PERCENTAGE },
        visuallyRightToLeft: isUr,
        borders: { ...noBorders, top: { style: BorderStyle.SINGLE, size: 12, color: "111111" }, bottom: { style: BorderStyle.SINGLE, size: 6, color: "111111" } },
        rows: [
          new TableRow({ children: meta.map(([en, u, v]) => cellP([...lblRuns(en, u, true), ...(isUr && /[\u0600-\u06FF]/.test(v) ? urRuns(v, { size: hp() }) : [enRun(v)])], isUr)) }),
        ],
      }),
    );
    out.push(new Table({ width: { size: 100, type: WidthType.PERCENTAGE }, visuallyRightToLeft: isUr, borders: noBorders, rows: [new TableRow({ children: line2.map(([en, u, v]) => cellP([...lblRuns(en, u), enRun(v)], isUr)) })] }));
    return out;
  };

  const body: (InstanceType<typeof Paragraph> | InstanceType<typeof Table>)[] = [...header()];
  const marksOf = (s: PaperSection) => `(${s.attempt} × ${s.marksEach} = ${s.attempt * s.marksEach})`;

  // language paper: tasks, printed in the paper's own language (English, or Urdu right to left for the Urdu paper)
  if (paper.layout === "lang") {
    const rn = (n: number) => ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"][n] ?? String(n + 1);
    // program code (between ``` marks) goes on its own lines in a monospace font
    const plain = (t: string) => t.replace(/\*\*/g, "").replace(/```/g, "\u0001");
    const codeRuns = (t: string) => {
      const out: InstanceType<typeof TextRun>[] = [];
      t.split("\u0001").forEach((part, i) => {
        if (i % 2 === 0) { if (part.trim()) out.push(new TextRun({ text: part, size: hp(), font: EN_FONT, break: i ? 1 : 0 })); return; }
        part.split("\n").forEach((line) => out.push(new TextRun({ text: line, size: hp() - 2, font: "Courier New", break: 1 })));
      });
      return out;
    };
    /** Runs in the paper's language. */
    const R = (t: string, o: { bold?: boolean; italics?: boolean; size?: number } = {}) => (isUr ? urRuns(t, { bold: o.bold, size: o.size }) : t.includes("\u0001") ? codeRuns(t) : [enRun(t, o)]);
    /** A paragraph in the paper's language (Urdu: right to left). */
    const LP = (t: string, o: { bold?: boolean; italics?: boolean; align?: "center" | "both"; indent?: number; before?: number; after?: number; pageBreak?: boolean } = {}) =>
      P(R(t, o), { rtl: isUr, align: o.align ?? (isUr ? "right" : undefined), indent: o.indent, before: o.before, after: o.after, pageBreak: o.pageBreak });
    const H = (t: string, right: string) => heading(t, t, right);
    const letters = isUr ? UR_LETTERS : LETTERS;
    const mk = (s: PaperSection) => (s.style === "or" || s.style === "passage" || (s.attempt === 1 && s.slots.length <= 1) ? `(${s.attempt * s.marksEach})` : `(${s.marksEach} × ${s.attempt} = ${s.attempt * s.marksEach})`);
    body.push(...H(isUr ? UR.objective : "Part I: Objective", isUr ? `${UR.time}: ${urMinutes(paper.time.objective_min)} · ${UR.marks}: ${objMarks}` : `Time: ${formatMinutes(paper.time.objective_min)} · Marks: ${objMarks}`));
    body.push(isUr ? P(urRuns(UR.note, { size: hp(0.9) }), { rtl: true, align: "right" }) : P([enRun("Encircle the correct option. Cutting or overwriting will not be accepted.", { italics: true, size: hp(0.9) })]));
    for (const s of objective) {
      if (s.head) body.push(LP(s.head, { bold: true, align: "center", before: 120 }));
      body.push(...H(`${s.label} ${s.title}`, `(${s.attempt * s.marksEach})`));
      slotOrder(s, set, paper.seed).forEach((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        if (!q) return;
        if (q.q) body.push(LP(`${(s.num0 ?? 0) + n + 1}. ${plain(q.q)}`, { indent: 280 }));
        const order = optionOrder(q.id, set, paper.seed);
        const cells = order.map((o, k) => cellP(R(`${q.q ? "" : k === 0 ? `${(s.num0 ?? 0) + n + 1}. ` : ""}(${letters[k]}) ${q.o?.[o] ?? ""}`), isUr));
        body.push(new Table({ width: { size: 100, type: WidthType.PERCENTAGE }, visuallyRightToLeft: isUr, borders: noBorders, indent: { size: 400, type: WidthType.DXA }, rows: [new TableRow({ children: cells })] }));
      });
    }
    body.push(...header(true));
    body.push(...H(isUr ? UR.subjective : "Part II: Subjective", isUr ? `${UR.time}: ${urMinutes(paper.time.subjective_min)} · ${UR.marks}: ${subjMarks}` : `Time: ${formatMinutes(paper.time.subjective_min)} · Marks: ${subjMarks}`));
    for (const s of shorts) {
      if (s.head) body.push(LP(s.head, { bold: true, align: "center", before: 120 }));
      body.push(...H(`${s.label} ${s.title}`, mk(s)));
      slotOrder(s, set, paper.seed).forEach((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        if (!q) return;
        const lines = (t: string) => t.split("\n").forEach((line) => body.push(LP(line, { align: "center", after: 0 })));
        if (s.style === "or" || s.style === "passage") {
          if (n > 0) body.push(LP(isUr ? "(یا)" : "(OR)", { bold: true, align: "center" }));
          if (q.kind === "stanza") {
            body.push(P([enRun("Paraphrase the following lines into simple English with reference to the context:", { bold: true })]));
            lines(q.q);
          } else if (["fstanza", "fpoemq", "upoemq", "ughazq", "unazm", "ughazal"].includes(q.kind ?? "")) lines(q.q);
          else q.q.split("\n").filter((x) => x.trim()).forEach((para) => body.push(LP(plain(para), { align: s.style === "passage" && !isUr ? "both" : undefined })));
          if (q.qs) {
            body.push(P([enRun("Questions:", { bold: true })]));
            q.qs.forEach((x, k) => body.push(P([enRun(`(${rn(k)}) ${x}`)], { indent: 280 })));
          }
        } else if (s.style === "paras") body.push(P([enRun(`(${"abcdefgh"[n]}) ${q.q}`)], { indent: 280, align: "both" }));
        else if (s.style === "rtl") body.push(P(urRuns(`(${rn(n)}) ${q.q}`), { rtl: true, align: "right" }));
        else if (["ftrans", "fprep", "wordform", "edit", "fnarr", "fmodal", "fadverb", "fconj"].includes(q.kind ?? "")) q.q.split("\n").forEach((line) => body.push(LP(plain(line), { indent: 280, align: "both" })));
        else if (q.kind === "sher" || q.kind === "rtc") { body.push(LP(`(${rn(n)})`, { indent: 280, after: 0 })); lines(q.q); }
        else body.push(LP(`(${rn(n)}) ${plain(q.q)}`, { indent: 280 }));
      });
      if (s.alt) {
        const q = s.alt.slot.pick ? index.get(s.alt.slot.pick) : undefined;
        body.push(P([enRun("Alternate question for Foreign / English-medium candidates", { bold: true })], { align: "center", before: 80 }));
        if (q) body.push(P([enRun(`${s.label} ${s.alt.title} \u201c${q.q}\u201d`, { bold: true })]));
      }
    }
    if (inp.showKey) {
      body.push(P([enRun(`Answer key · Paper ${sname}`, { bold: true, size: hp(1.3) })], { align: "center", pageBreak: true }));
      for (const s of objective) {
        const keys = slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = sl.pick ? index.get(sl.pick) : undefined;
          return `${(s.num0 ?? 0) + n + 1}. ${q && q.a !== undefined ? letters[optionOrder(q.id, set, paper.seed).indexOf(q.a)] : "–"}`;
        });
        body.push(P(R(`${s.label} ${keys.join("   ")}`), { rtl: isUr, align: isUr ? "right" : undefined }));
      }
      for (const s of shorts) {
        body.push(LP(`${s.label} ${s.title}`, { bold: true, before: 100 }));
        slotOrder(s, set, paper.seed).forEach((sl, n) => {
          const q = sl.pick ? index.get(sl.pick) : undefined;
          body.push(LP(`(${rn(n)}) ${plain(q?.ans ?? "")}`, { indent: 280 }));
        });
      }
    }
  } else {
  if (objective.length) {
    body.push(...heading("Part I: Objective", UR.objective, isUr ? `${UR.time}: ${urMinutes(paper.time.objective_min)} · ${UR.marks}: ${objMarks}` : `Time: ${formatMinutes(paper.time.objective_min)} · Marks: ${objMarks}`));
    body.push(...(isUr ? [P(urRuns(UR.note, { size: hp(0.9) }), { rtl: true, align: "right" })] : [P([enRun("Encircle the correct option. Cutting or overwriting will not be accepted.", { italics: true, size: hp(0.9) })])]));
    for (const s of objective) {
      body.push(...heading(`${s.id.replace("Q", "")}. ${s.title}`, `${s.id.replace("Q", "")}. ${UR.mcqTitle}`, marksOf(s)));
      slotOrder(s, set, paper.seed).forEach((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        if (!q) return;
        body.push(...qParas(`${n + 1}. `, q.q, { indent: 280 }));
        const order = optionOrder(q.id, set, paper.seed);
        const optCell = (o: number, k: number) => {
          const en = q.o?.[o] ?? "";
          const u = ur(en);
          const letter = isUr ? UR_LETTERS[k] : LETTERS[k];
          if (isUr && u) return cellP(urRuns(`(${letter}) ${u}`, { size: hp() }), true);
          const runs = [enRun(`(${letter}) ${en}`)];
          if (isBoth && u && !/^⟨[^⟩]*⟩$/.test(u)) return new TableCell({ borders: noBorders, children: [new Paragraph({ children: runs }), new Paragraph({ children: urRuns(u, { size: hp() }), bidirectional: true, alignment: AlignmentType.LEFT })] });
          return cellP(runs);
        };
        body.push(new Table({ width: { size: 100, type: WidthType.PERCENTAGE }, visuallyRightToLeft: isUr, borders: noBorders, indent: { size: 400, type: WidthType.DXA }, rows: [new TableRow({ children: order.map(optCell) })] }));
      });
    }
  }

  const romanNo = (n: number) => ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv", "xvi"][n] ?? String(n + 1);
  if (shorts.length || longs.length) {
    if (objective.length) body.push(...header(true));
    body.push(...heading(objective.length ? "Part II: Subjective" : "Subjective", UR.subjective, isUr ? `${UR.time}: ${urMinutes(paper.time.subjective_min)} · ${UR.marks}: ${subjMarks}` : `Time: ${formatMinutes(paper.time.subjective_min)} · Marks: ${subjMarks}`));
    if (shorts.length) body.push(...heading("Section I", UR.sectionI));
    for (const s of shorts) {
      body.push(...heading(`${s.id.replace("Q", "")}. ${s.title}`, `${s.id.replace("Q", "")}. ${s.titleUr ?? urShortTitle(s.attempt)}`, marksOf(s)));
      slotOrder(s, set, paper.seed).forEach((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        if (q) body.push(...qParas(`(${romanNo(n)}) `, q.q, { indent: 280 }));
      });
      const col = matchColumn(s, set, paper.seed, (id) => index.get(id));
      if (col) {
        if (!isUr) body.push(P([enRun("Column B: ", { bold: true }), enRun(col.join(" · "))], { indent: 280, after: isBoth ? 0 : 60 }));
        if (isUr || isBoth) body.push(P([...urRuns("کالم (ب): ", { bold: true }), ...urRuns(col.map((a) => ur(a) ?? a).join(" · "))], { rtl: true, align: "right", indent: isUr ? 280 : undefined }));
      }
    }
    if (longs.length && paper.longAsOne) {
      // one question with parts (i), (ii)... (Pakistan Studies board pattern)
      const n = longAttemptOf(longNote, longs.length);
      const m = longs[0].marksEach;
      body.push(...heading("Section II", UR.sectionII));
      body.push(...heading(`${longStartNo}. ${longOneTitle(n)}`, `${longStartNo}. ${urLongOneTitle(n)}`, `(${n} × ${m} = ${n * m})`));
      longs.forEach((s, k) => {
        const q = s.slots[0]?.pick ? index.get(s.slots[0].pick) : undefined;
        if (q) body.push(...qParas(`(${romanNo(k)}) `, q.q, { indent: 280 }));
      });
    } else if (longs.length) {
      body.push(...heading("Section II", UR.sectionII, isUr ? urLongNote(longNote) : longNote));
      if (isBoth) body.push(P(urRuns(urLongNote(longNote)), { rtl: true, align: "right" }));
      longs.forEach((s, i) => {
        body.push(P([enRun(`${longStartNo + i}.`, { bold: true })], { before: 100, rtl: isUr }));
        for (const sl of s.slots) {
          const q = sl.pick ? index.get(sl.pick) : undefined;
          if (!q) continue;
          const lab = s.slots.length > 1 ? `(${isUr ? (sl.part === "b" ? "ب" : "الف") : sl.part}) ` : "";
          body.push(...qParas(lab, `${q.q}`, { indent: 280 }));
          body.push(P([enRun(`(${sl.marks} marks)`, { italics: true, size: hp(0.85) })], { align: isUr ? "left" : "right", after: 40 }));
        }
      });
    }
  }

  if (inp.showKey) {
    body.push(P(kHeadRuns("Answer key", "جوابی کلید", { bold: true, size: hp(1.3) }).concat(enRun(` · Paper ${sname}`, { bold: true, size: hp(1.3) })), { align: "center", pageBreak: true, rtl: kUr }));
    for (const s of objective) {
      const keys = slotOrder(s, set, paper.seed).map((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        return `${n + 1}. ${q && q.a !== undefined ? kLet(optionOrder(q.id, set, paper.seed).indexOf(q.a)) : "–"}`;
      });
      body.push(P([...kHeadRuns("MCQs", "معروضی سوالات", { bold: true }), enRun(": ", { bold: true }), ...kValRuns(keys.join("   "))], { rtl: kUr, align: kUr ? "right" : undefined }));
    }
    for (const s of shorts) {
      body.push(P([enRun(`${s.id.replace("Q", "")}. `, { bold: true }), ...kHeadRuns("Short questions", "مختصر سوالات", { bold: true })], { before: 100, rtl: kUr, align: kUr ? "right" : undefined }));
      slotOrder(s, set, paper.seed).forEach((sl, n) => {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        body.push(P([enRun(`(${romanNo(n)}) ${q?.ans ?? "Answer not in our bank yet (board question)."}`)], { indent: 280 }));
      });
    }
    longs.forEach((s, i) => {
      for (const sl of s.slots) {
        const q = sl.pick ? index.get(sl.pick) : undefined;
        body.push(P([enRun(`${longStartNo + i}(${sl.part}) ${q?.ans ?? "Answer not in our bank yet (board question)."}`)], { indent: 280 }));
      }
    });
  }

  }

  const [pw, ph] = PAGE_MM[setup.size];
  const tw = (mm: number) => Math.round((mm / 25.4) * 1440);
  const doc = new Document({
    creator: "PaperKit",
    title: [titles(school)[0] || titles(school)[1], subjectLabel, `Class ${paper.cls}`].filter(Boolean).join(" · "),
    styles: { default: { document: { run: { font: EN_FONT, size: hp() } } } },
    sections: [{ properties: { page: { size: { width: tw(pw), height: tw(ph) }, margin: { top: tw(MARGIN_MM[setup.margin]), bottom: tw(MARGIN_MM[setup.margin]), left: tw(MARGIN_MM[setup.margin]), right: tw(MARGIN_MM[setup.margin]) } } }, children: body }],
  });
  return Packer.toBlob(doc);
}
