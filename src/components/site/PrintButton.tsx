"use client";

/** Opens every accordion on the page, then the browser's print dialog
 *  (where the user can "Save as PDF"). Used on the pairing-scheme page. */
export function PrintButton({ label = "Download PDF", className = "btn btn-lg btn-ghost" }: { label?: string; className?: string }) {
  const onClick = () => {
    document.querySelectorAll<HTMLDetailsElement>(".pbsite details").forEach((d) => (d.open = true));
    setTimeout(() => window.print(), 60);
  };
  return (
    <button type="button" className={className} onClick={onClick}>
      {label}
    </button>
  );
}
