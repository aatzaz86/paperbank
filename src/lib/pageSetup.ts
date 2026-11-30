// Page setup and paper language, chosen by the teacher and saved on this device.

export type PaperLang = "en" | "ur" | "both";
export type PageSize = "A4" | "Letter" | "Legal";
export type Margin = "narrow" | "normal" | "wide";
export type FontSize = "small" | "normal" | "large";

export interface PageSetup {
  lang: PaperLang;
  size: PageSize;
  margin: Margin;
  font: FontSize;
  /** Shrink the text of each part just enough that the objective and the subjective part each fit one page. */
  fit: boolean;
}

export const DEFAULT_SETUP: PageSetup = { lang: "en", size: "A4", margin: "normal", font: "normal", fit: true };

/** Paper sizes in millimetres (portrait). */
export const PAGE_MM: Record<PageSize, [number, number]> = { A4: [210, 297], Letter: [215.9, 279.4], Legal: [215.9, 355.6] };
export const MARGIN_MM: Record<Margin, number> = { narrow: 7, normal: 11, wide: 17 };
/** Base text size of the printed paper, in CSS px (1px = 1/96 inch). */
export const FONT_PX: Record<FontSize, number> = { small: 11.5, normal: 12.5, large: 14 };

export const LANG_LABEL: Record<PaperLang, string> = { en: "English", ur: "اردو", both: "Both" };
export const SIZE_LABEL: Record<PageSize, string> = { A4: "A4", Letter: "Letter", Legal: "Legal" };
export const MARGIN_LABEL: Record<Margin, string> = { narrow: "Narrow", normal: "Normal", wide: "Wide" };
export const FONT_LABEL: Record<FontSize, string> = { small: "Small", normal: "Normal", large: "Large" };

const KEY = "paperkit.pagesetup.v1";

export function loadSetup(): PageSetup {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) return { ...DEFAULT_SETUP, ...JSON.parse(raw) };
  } catch {
    /* storage not available */
  }
  return DEFAULT_SETUP;
}

export function saveSetup(s: PageSetup) {
  try {
    localStorage.setItem(KEY, JSON.stringify(s));
  } catch {
    /* storage not available */
  }
}

/** Printable width of the page in CSS px. */
export function contentWidthPx(s: PageSetup): number {
  return ((PAGE_MM[s.size][0] - 2 * MARGIN_MM[s.margin]) / 25.4) * 96;
}

/** Printable height of the page in CSS px. */
export function contentHeightPx(s: PageSetup): number {
  return ((PAGE_MM[s.size][1] - 2 * MARGIN_MM[s.margin]) / 25.4) * 96;
}

/** CSS for the browser's print: paper size, margins and text size. */
export function printCss(s: PageSetup): string {
  return `@media print{@page{size:${s.size === "A4" ? "A4" : s.size.toLowerCase()} portrait;margin:${MARGIN_MM[s.margin]}mm}.paper{--fs:${FONT_PX[s.font]}px}}`;
}
