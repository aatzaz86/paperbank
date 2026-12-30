"use client";
import { useEffect } from "react";

/**
 * Progressive-enhancement interactions for the marketing pages (ported from the reference
 * main.js): scroll-reveal, count-up figures, cursor glow on cards, cycling chips/steps,
 * board-page class tabs, and the illustrative paper-generator demo on the home page.
 * Everything degrades gracefully: with JS off the CSS shows the final state.
 */
export function SiteScripts() {
  useEffect(() => {
    const root = document.documentElement;
    document.querySelectorAll(".pbsite.no-js").forEach((el) => el.classList.remove("no-js"));

    // Auto-open the print / Save-as-PDF dialog when arriving with ?print=1 (from a "Download PDF" link).
    if (/[?&]print=1\b/.test(window.location.search)) {
      document.querySelectorAll<HTMLDetailsElement>(".pbsite details").forEach((d) => (d.open = true));
      setTimeout(() => window.print(), 700);
    }
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const $ = <T extends Element = Element>(s: string, el: ParentNode = document) => el.querySelector<T>(s);
    const $$ = <T extends Element = Element>(s: string, el: ParentNode = document) => [...el.querySelectorAll<T>(s)];

    // ---- Paper generator demo (illustration; the real papers come from /generator) ----
    const gen = $<HTMLFormElement>("#gen");
    const subjectsEl = $("#subjects");
    if (gen && subjectsEl) {
      type List = [string, string][];
      const data: Record<string, Record<string, List>> = JSON.parse(subjectsEl.textContent || "{}");
      const names: Record<string, string> = { punjab: "Punjab Board", federal: "Federal Board", sindh: "Sindh Boards", kpk: "KPK Boards", balochistan: "Balochistan Board" };
      const paths: Record<string, string> = { punjab: "punjab-board", federal: "federal-board", sindh: "sindh-board", kpk: "kpk-board", balochistan: "balochistan-board" };
      const subj = $<HTMLSelectElement>("#subject");
      const sheet = $<HTMLElement>("#psheet");
      const val = (n: string) => ($<HTMLInputElement>(`input[name="${n}"]:checked`, gen) || { value: "" }).value;
      const fill = () => {
        if (!subj) return;
        const keep = subj.value;
        const list = (data[val("board")] || {})[val("cls")] || [];
        subj.innerHTML = list.length
          ? list.map(([s, n]) => `<option value="${s}">${n}</option>`).join("")
          : `<option value="">Not available for this class</option>`;
        if (list.some(([s]) => s === keep)) subj.value = keep;
      };
      const lines = (n: number, start: number) =>
        Array.from({ length: n }, (_, k) =>
          `<div class="ph-q" style="--i:${start + k}"><b>${start + k + 1}.</b><i style="max-width:${55 + ((start + k) * 37) % 45}%"></i></div>`
        ).join("");
      const render = () => {
        if (!subj || !sheet) return;
        const b = val("board"), c = val("cls"), m = val("medium");
        const sName = subj.options[subj.selectedIndex]?.text || "";
        const slug = subj.value;
        const boardEl = $("#phBoard"), metaEl = $("#phMeta"), linesEl = $("#phLines"), realEl = $<HTMLAnchorElement>("#openReal");
        if (boardEl) boardEl.textContent = `${names[b]} · Class ${c}`;
        if (metaEl) metaEl.textContent = `${sName} · ${m === "ur" ? "Urdu medium" : m === "both" ? "English & Urdu" : "English medium"}`;
        sheet.classList.toggle("rtl", m === "ur");
        if (linesEl)
          linesEl.innerHTML =
            `<p class="ph-sec">Objective</p>${lines(4, 0)}<p class="ph-sec">Short questions</p>${lines(3, 4)}<p class="ph-sec">Long questions</p>${lines(2, 7)}`;
        if (realEl) realEl.href = slug ? `/${paths[b]}/${c}th-class/${slug}` : `/${paths[b]}`;
      };
      const generate = () => {
        render();
        if (reduce || !sheet) return;
        sheet.classList.remove("busy", "done");
        void sheet.offsetWidth;
        sheet.classList.add("busy");
        setTimeout(() => { sheet.classList.remove("busy"); sheet.classList.add("done"); }, 650);
      };
      gen.addEventListener("change", (e) => {
        const name = (e.target as HTMLInputElement).name;
        if (name === "board" || name === "cls") fill();
        render();
      });
      gen.addEventListener("submit", (e) => { e.preventDefault(); generate(); });
      fill();
      render();
      sheet?.classList.add("done");
    }

    // ---- Count up figures when they come into view ----
    const countUp = (el: HTMLElement) => {
      const end = Number(el.dataset.count);
      const suffix = el.dataset.suffix || "";
      const fmt = (v: number) => v.toLocaleString("en-US") + suffix;
      if (!Number.isFinite(end) || end <= 0) return;
      if (reduce) { el.textContent = fmt(end); return; }
      const t0 = performance.now();
      const step = (t: number) => {
        // rAF can pass a time a little before t0, which gave negative figures (-6, -10 …)
        const k = Math.min(1, Math.max(0, (t - t0) / 1400));
        el.textContent = fmt(Math.round(end * (1 - Math.pow(1 - k, 3))));
        if (k < 1) requestAnimationFrame(step);
      };
      el.textContent = fmt(0);
      requestAnimationFrame(step);
    };

    // ---- Reveal on scroll, staggered within each group ----
    [".board-grid", ".bento", ".nums", ".plans", ".qa-list", ".subj", ".mini-boards"].forEach((sel) => {
      $$<HTMLElement>(`${sel} > .rv`).forEach((el, i) => el.style.setProperty("--d", `${Math.min(i, 6) * 0.07}s`));
    });
    const targets = $$<HTMLElement>(".rv, .sheet");
    const show = (el: HTMLElement) => {
      el.classList.add("in");
      const num = el.querySelector<HTMLElement>("[data-count]");
      if (num) countUp(num);
    };
    let io: IntersectionObserver | null = null;
    if (reduce || !("IntersectionObserver" in window)) targets.forEach(show);
    else {
      io = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) { show(en.target as HTMLElement); io?.unobserve(en.target); } });
      }, { threshold: 0.18, rootMargin: "0px 0px -40px 0px" });
      targets.forEach((t) => io!.observe(t));
    }

    // ---- Cursor-following glow on cards ----
    const glow = (e: PointerEvent) => {
      const card = e.currentTarget as HTMLElement;
      const r = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - r.left}px`);
      card.style.setProperty("--my", `${e.clientY - r.top}px`);
    };
    const cards = $$<HTMLElement>(".card, .board");
    cards.forEach((card) => card.addEventListener("pointermove", glow as EventListener));

    // ---- Cycle the medium chips and the how-it-works steps ----
    const timers: number[] = [];
    const cycle = (items: HTMLElement[], ms: number) => {
      if (!items.length || reduce) { items[0]?.classList.add("on"); return; }
      let i = 0;
      items[0].classList.add("on");
      const id = window.setInterval(() => {
        items[i].classList.remove("on");
        i = (i + 1) % items.length;
        items[i].classList.add("on");
      }, ms);
      timers.push(id);
    };
    cycle($$<HTMLElement>(".langs span"), 1600);
    cycle($$<HTMLElement>(".steps li"), 2400);

    // ---- Board page: highlight the class tab in view ----
    let io2: IntersectionObserver | null = null;
    const tabs = $$<HTMLAnchorElement>(".tabs a");
    if (tabs.length && "IntersectionObserver" in window) {
      io2 = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) tabs.forEach((t) => t.classList.toggle("on", t.hash === "#" + (en.target as HTMLElement).id));
        });
      }, { rootMargin: "-40% 0px -55% 0px" });
      $$<HTMLElement>(".class-block").forEach((s) => io2!.observe(s));
    }

    return () => {
      io?.disconnect();
      io2?.disconnect();
      timers.forEach((t) => clearInterval(t));
      cards.forEach((card) => card.removeEventListener("pointermove", glow as EventListener));
      void root;
    };
  }, []);

  return null;
}
