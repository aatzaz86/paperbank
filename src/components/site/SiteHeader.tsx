"use client";
import Link from "next/link";
import { useState } from "react";
import { SITE } from "@/lib/seo";

export function SiteHeader() {
  const [open, setOpen] = useState(false);
  return (
    <nav className="nav">
      <div className="nav-inner">
        <Link href="/" className="brand" aria-label={`${SITE.name} home`}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src="/logo.png" alt={SITE.name} className="logo-img" width={128} height={39} />
          <span className="brand-tag">{SITE.headerTagline}</span>
        </Link>
        <div className={`nav-links ${open ? "open" : ""}`}>
          <Link href="/punjab-board">Punjab Board</Link>
          <Link href="/federal-board">Federal Board</Link>
          <Link href="/sindh-board">Sindh Board</Link>
          <Link href="/online-test">Online Test</Link>
          <Link href="/generator">Paper Generator</Link>
        </div>
        <div className="nav-actions">
          <Link href="/generator" className="btn-secondary">
            Log In
          </Link>
          <Link href="/generator" className="btn-primary">
            Create Paper →
          </Link>
        </div>
        <button className="hamburger" onClick={() => setOpen(!open)} aria-label="Menu">
          {open ? "✕" : "☰"}
        </button>
      </div>
    </nav>
  );
}
