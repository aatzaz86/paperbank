"use client";
import Link from "next/link";
import { useEffect, useState } from "react";

/** Floating gold "Create Paper" button that slides in once the hero scrolls out of view. */
export function StickyCta({ href = "/generator", label = "Create Paper" }: { href?: string; label?: string }) {
  const [show, setShow] = useState(false);

  useEffect(() => {
    const hero = document.querySelector<HTMLElement>(".hero, .page-hero");
    const threshold = hero ? hero.offsetHeight - 120 : 400;
    const onScroll = () => setShow(window.scrollY > threshold);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <div className="pbsite">
      <Link href={href} className={`btn fab${show ? " show" : ""}`} aria-label={label}>
        {label} →
      </Link>
    </div>
  );
}
