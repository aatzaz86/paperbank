"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { SITE } from "@/lib/seo";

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
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    if (variant !== "hero") return;
    const onScroll = () => setScrolled(window.scrollY > 12);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener("scroll", onScroll);
  }, [variant]);

  const cls = variant === "hero" ? `top${scrolled ? " scrolled" : ""}` : "top stick";

  return (
    <div className="pbsite">
      <header id="top" className={cls}>
        <div className="wrap bar">
          <Link href="/" className="brand" aria-label={`${SITE.name} home`}>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/logo.png" alt={`${SITE.name} — Smart Exam Paper Generator`} className="logo-img" width={150} height={40} />
          </Link>
          <nav id="nav" className={open ? "open" : ""} aria-label="Primary" onClick={() => setOpen(false)}>
            <Link href="/punjab-board">Punjab Board</Link>
            <Link href="/federal-board">Federal Board</Link>
            <Link href="/sindh-board">Sindh Board</Link>
            <Link href="/online-test">Student Online Test</Link>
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
