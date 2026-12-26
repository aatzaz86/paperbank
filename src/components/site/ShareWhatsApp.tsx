"use client";

/** Share the current page link on WhatsApp (uses the native share sheet on mobile). */
export function ShareWhatsApp({ text, label = "Share on WhatsApp", block = false }: { text?: string; label?: string; block?: boolean }) {
  const share = async () => {
    const url = typeof window !== "undefined" ? window.location.href : "";
    const msg = `${text ? text + "\n" : ""}${url}`;
    const nav = navigator as Navigator & { share?: (d: ShareData) => Promise<void> };
    if (nav.share) {
      try {
        await nav.share({ text: msg, url });
        return;
      } catch {
        /* user cancelled or not allowed — fall back to WhatsApp */
      }
    }
    window.open(`https://wa.me/?text=${encodeURIComponent(msg)}`, "_blank", "noopener");
  };
  return (
    <button type="button" className={`wa-btn${block ? " wa-block" : ""}`} onClick={share}>
      <span className="wa-ico" aria-hidden>✆</span> {label}
    </button>
  );
}
