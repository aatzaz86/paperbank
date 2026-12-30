import { BASIS_BADGE, type PatternBasis } from "@/lib/patternBasis";

/** Says where a board pattern comes from (official scheme, model paper, past papers or our estimate),
 *  so a page never presents PaperBank's own layout as the board's official pairing scheme. */
export function PatternBasisNote({ basis, compact = false }: { basis: PatternBasis; compact?: boolean }) {
  return (
    <div className={`pair-basis pair-basis-${basis.kind}${basis.differs ? " pair-basis-differs" : ""}${compact ? " compact" : ""}`}>
      <p className="pair-basis-badge">{basis.differs ? "Being updated: does not match the board's model paper" : BASIS_BADGE[basis.kind]}</p>
      <p>{basis.text}</p>
      {basis.differs && <p><b>What the board&apos;s paper has instead:</b> {basis.differs}</p>}
    </div>
  );
}

/** Short tag for lists (board page summaries). */
export function basisTag(basis: PatternBasis): string {
  if (basis.differs) return "being updated";
  return { official: "official", model: "board model paper", past: "past papers", estimate: "not confirmed" }[basis.kind];
}
