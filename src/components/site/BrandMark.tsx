/**
 * Brand wordmark for the dark header/footer: a gold graduation-cap mark + "PaperBank" in white
 * with a gold ".pk". Crisp on the night-green bar (the full-colour PNG logo is kept for the favicon
 * and anywhere a light background is used).
 */
export function BrandMark({ className = "" }: { className?: string }) {
  return (
    <span className={`brandmark ${className}`.trim()}>
      <svg className="brand-ic" viewBox="0 0 36 32" fill="none" aria-hidden="true">
        <path d="M18 5 L34 12 L18 19 L2 12 Z" fill="#F2C94C" />
        <path d="M8 15.2 V21 C8 23.2 12.5 25 18 25 C23.5 25 28 23.2 28 21 V15.2 L18 19.6 Z" fill="#F2C94C" opacity="0.5" />
        <path d="M34 12 V20" stroke="#F2C94C" strokeWidth="1.6" strokeLinecap="round" />
        <circle cx="34" cy="21.6" r="1.9" fill="#F2C94C" />
      </svg>
      <span className="brand-tx">
        PaperBank<span className="brand-dot">.pk</span>
      </span>
    </span>
  );
}
