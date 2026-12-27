"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { SITE, boardSlug } from "@/lib/seo";
import { BOARDS } from "@/lib/bank";
import { BrandMark } from "./BrandMark";

/**
 * Top bar in the Awl & Edge style. Wrapped in `.pbsite` so its design-system styles apply even on
 * pages (the generator / online test) whose outer wrapper isn't `.pbsite` — this keeps the marketing
 * CSS from ever leaking into the paper-generator app itself.
 *
 * variant="hero":  fixed, transparent over a dark hero, turns solid on scroll (home, board pages).
 * variant="solid": sticky, always solid (doc/about/contact/coming-soon and the app pages).
 */
export function SiteHeader({ variant = "solid" }: { variant?: "hero" | "solid" }) {
  const [open, setOpen] = useState(false);
  const [boardsOpen, setBoardsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    if (variant !== "hero") return;
    const onScroll = () => setScrolled(window.scrollY > 12);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener("scroll", onScroll);
  }, [variant]);

  // Close the Boards dropdown on any click outside it, and on Escape.
  useEffect(() => {
    if (!boardsOpen) return;
    const onDown = (e: MouseEvent) => {
      if (!(e.target as HTMLElement).closest(".navdrop")) setBoardsOpen(false);
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setBoardsOpen(false);
    };
    document.addEventListener("click", onDown);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("click", onDown);
      document.removeEventListener("keydown", onKey);
    };
  }, [boardsOpen]);

  const cls = variant === "hero" ? `top${scrolled ? " scrolled" : ""}` : "top stick";

  return (
    <div className="pbsite">
      <header id="top" className={cls}>
        <div className="wrap bar">
          <Link href="/" className="brand" aria-label={`${SITE.name} home`}>
            <BrandMark />
          </Link>
          <nav id="nav" className={open ? "open" : ""} aria-label="Primary" onClick={() => setOpen(false)}>
            <div className={`navdrop${boardsOpen ? " open" : ""}`}>
              <button
                type="button"
                className="navdrop-btn"
                aria-expanded={boardsOpen}
                aria-haspopup="true"
                onClick={(e) => {
                  e.stopPropagation();
                  setBoardsOpen((v) => !v);
                }}
              >
                Boards <span className="caret" aria-hidden="true" />
              </button>
              <div className="navdrop-menu" onClick={() => setBoardsOpen(false)}>
                {BOARDS.map((b) => (
                  <Link key={b.id} href={`/${boardSlug(b.id)}`}>
                    {b.name}
                  </Link>
                ))}
              </div>
            </div>
            <Link href="/guess-papers">Guess Papers</Link>
            <Link href="/punjab-board/pairing-scheme">Pairing Scheme</Link>
            <Link href="/online-test">Online Test</Link>
            <Link href="/teacher-tools/timetable-maker">Timetable Maker</Link>
            <Link href="/teacher-tools/certificate-maker">Certificate Maker</Link>
            <Link href="/generator">Paper Generator</Link>
          </nav>
          <div className="bar-end">
            <Link href="/generator" className="login">
              Log In
            </Link>
            <Link href="/generator" className="btn btn-sm">
              Create Paper
            </Link>
            <button
              className="menu-btn"
              aria-expanded={open}
              aria-label="Menu"
              aria-controls="nav"
              onClick={() => setOpen((v) => !v)}
            >
              <i />
              <i />
            </button>
          </div>
        </div>
      </header>
    </div>
  );
}
