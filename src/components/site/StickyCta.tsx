import Link from "next/link";

/** A floating gold CTA that stays visible on every public page, so "Create Paper" is always one tap away. */
export function StickyCta({ href = "/generator", label = "Create Paper" }: { href?: string; label?: string }) {
  return (
    <Link href={href} className="sticky-cta" aria-label={label}>
      <span className="sticky-cta-ic">📄</span>
      {label} →
    </Link>
  );
}
