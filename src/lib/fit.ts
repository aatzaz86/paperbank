// "One page each": find the text size at which the objective part and the subjective part each fit on one printed page.
import { contentHeightPx, contentWidthPx, FONT_PX, type PageSetup } from "./pageSetup";

export interface Fit {
  obj: number; // text size factor for the objective part (1 = page setup size)
  subj: number;
  objFits: boolean; // false when even the smallest size needs a second page
  subjFits: boolean;
}

export const NO_FIT: Fit = { obj: 1, subj: 1, objFits: true, subjFits: true };
/** Smallest factor we allow, so the print stays easy to read: normal 12.5px text goes down to 10px (7.5 pt, Noto Serif). */
export const MIN_FIT = 0.8;

/** Measure a copy of #paper at the printed width and find the largest factor (≤ 1) at which each part fits one page. */
export async function measureFit(setup: PageSetup): Promise<Fit> {
  const src = document.getElementById("paper");
  if (!src) return NO_FIT;
  const holder = document.createElement("div");
  holder.style.cssText = `position:fixed;left:-20000px;top:0;width:${contentWidthPx(setup)}px;background:#fff;z-index:-1;visibility:hidden`;
  const clone = src.cloneNode(true) as HTMLElement;
  clone.removeAttribute("id");
  clone.querySelectorAll(".no-print, .ans").forEach((n) => n.remove());
  clone.classList.add("pdfmode");
  clone.style.setProperty("--fs", `${FONT_PX[setup.font]}px`);
  clone.style.width = `${contentWidthPx(setup)}px`;
  holder.appendChild(clone);
  document.body.appendChild(holder);
  try {
    // fonts load only when first used: load them before measuring, or the Urdu text measures too short
    await Promise.all([
      document.fonts.load('400 16px "Noto Nastaliq Urdu"', "اردو"),
      document.fonts.load('700 16px "Noto Nastaliq Urdu"', "اردو"),
      document.fonts.load('500 16px "Noto Serif"', "Aa"),
      document.fonts.load('700 16px "Noto Serif"', "Aa"),
      document.fonts.load("400 16px Tinos", "Aa"),
      document.fonts.load("700 16px Tinos", "Aa"),
    ]).catch(() => undefined);
    await document.fonts.ready;
    // keep a safety margin: the browser's print lays text out a little taller than this copy
    // (Nastaliq lines grow more in print, so Urdu papers keep a bigger margin)
    const pageH = contentHeightPx(setup) * (setup.lang === "en" ? 0.95 : 0.88);
    const solve = (sel: string, v: "--ko" | "--ks"): [number, boolean] => {
      const el = clone.querySelector(sel) as HTMLElement | null;
      if (!el) return [1, true];
      const h = (k: number) => {
        clone.style.setProperty(v, String(k));
        return el.getBoundingClientRect().height;
      };
      if (h(1) <= pageH) return [1, true];
      if (h(MIN_FIT) > pageH) return [MIN_FIT, false];
      let lo = MIN_FIT, hi = 1;
      for (let i = 0; i < 9; i++) {
        const mid = (lo + hi) / 2;
        if (h(mid) <= pageH) lo = mid;
        else hi = mid;
      }
      return [Math.floor(lo * 1000) / 1000, true];
    };
    const [obj, objFits] = solve(".pobj", "--ko");
    const [subj, subjFits] = solve(".psubj", "--ks");
    return { obj, subj, objFits, subjFits };
  } finally {
    holder.remove();
  }
}
