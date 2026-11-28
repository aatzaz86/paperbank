"use client";
// Step 4: pick MCQs, short and long questions from the chosen topics.
import { useMemo, useState } from "react";
import type { Catalog } from "@/lib/catalog";
import { paperLabel, poolFor } from "@/lib/catalog";
import type { Picks } from "@/lib/custom";
import { rng, shuffle } from "@/lib/generator";
import type { QItem, QuestionType } from "@/lib/types";

type Filter = "all" | "repeated" | "board" | "bank";

interface Props {
  catalog: Catalog;
  topicKeys: Set<string>;
  picks: Picks;
  onPicks: (p: Picks) => void;
  onBack: () => void;
  onMake: () => void;
}

const TABS: { type: QuestionType; label: string; unit: string }[] = [
  { type: "mcq", label: "MCQs", unit: "MCQs" },
  { type: "short", label: "Short", unit: "short questions" },
  { type: "long", label: "Long", unit: "long parts" },
];

const DEFAULT_ADD: Record<QuestionType, number> = { mcq: 12, short: 8, long: 3 };

/** Order for "add for me": most repeated board questions first, then the rest mixed across chapters. */
function autoOrder(pool: QItem[], seed: number): QItem[] {
  const rep = pool.filter((i) => (i.asked ?? 0) >= 2).sort((a, b) => (b.asked ?? 0) - (a.asked ?? 0));
  const rest = shuffle(pool.filter((i) => (i.asked ?? 0) < 2), rng(seed));
  const byCh = new Map<number, QItem[]>();
  rest.forEach((i) => byCh.set(i.ch ?? 0, [...(byCh.get(i.ch ?? 0) ?? []), i]));
  const mixed: QItem[] = [];
  while ([...byCh.values()].some((l) => l.length)) for (const l of byCh.values()) if (l.length) mixed.push(l.shift()!);
  return [...rep, ...mixed];
}

export function QuestionPicker({ catalog, topicKeys, picks, onPicks, onBack, onMake }: Props) {
  const [tab, setTab] = useState<QuestionType>("mcq");
  const [filter, setFilter] = useState<Filter>("all");
  const [search, setSearch] = useState("");
  const [add, setAdd] = useState(DEFAULT_ADD);
  const [seed, setSeed] = useState(7);

  const pools = useMemo(
    () => ({ mcq: poolFor(catalog, topicKeys, "mcq"), short: poolFor(catalog, topicKeys, "short"), long: poolFor(catalog, topicKeys, "long") }),
    [catalog, topicKeys],
  );
  const pool = pools[tab];
  const chosen = new Set(picks[tab]);

  const shown = pool
    .filter((i) => filter === "all" || (filter === "repeated" ? (i.asked ?? 0) >= 2 : i.source === filter))
    .filter((i) => !search.trim() || i.q.toLowerCase().includes(search.trim().toLowerCase()))
    .sort((a, b) => (filter === "repeated" ? (b.asked ?? 0) - (a.asked ?? 0) : 0) || (a.ch ?? 0) - (b.ch ?? 0) || (a.sec ?? "").localeCompare(b.sec ?? "", undefined, { numeric: true }));

  const toggle = (id: string) =>
    onPicks({ ...picks, [tab]: chosen.has(id) ? picks[tab].filter((x) => x !== id) : [...picks[tab], id] });

  const addForMe = () => {
    const free = autoOrder(pool.filter((i) => !chosen.has(i.id)), seed);
    setSeed((s) => s + 1);
    let extra: string[];
    if (tab === "long") {
      const as = free.filter((i) => i.part !== "b").slice(0, add.long).map((i) => i.id);
      const bs = free.filter((i) => i.part === "b").slice(0, add.long).map((i) => i.id);
      extra = [...as, ...bs];
    } else extra = free.slice(0, add[tab]).map((i) => i.id);
    onPicks({ ...picks, [tab]: [...picks[tab], ...extra] });
  };

  const repeatedCount = pool.filter((i) => (i.asked ?? 0) >= 2).length;
  const total = picks.mcq.length + picks.short.length + picks.long.length;

  return (
    <main className="step">
      <div className="stephead">
        <button type="button" className="link" onClick={onBack}>← Change topics</button>
        <h2>Choose questions</h2>
        <p>{topicKeys.size} topics · {pools.mcq.length} MCQs, {pools.short.length} short and {pools.long.length} long parts available</p>
      </div>

      <div className="tabs" role="tablist">
        {TABS.map((t) => (
          <button key={t.type} type="button" role="tab" aria-selected={tab === t.type} onClick={() => setTab(t.type)}>
            {t.label} <span className="pill">{picks[t.type].length}</span>
          </button>
        ))}
      </div>

      <div className="toolbar">
        <div className="chips" role="group" aria-label="Filter">
          {([["all", "All"], ["repeated", `Most repeated (${repeatedCount})`], ["board", "Board papers"], ["bank", "Textbook-based"]] as [Filter, string][]).map(([f, l]) => (
            <button key={f} type="button" aria-pressed={filter === f} onClick={() => setFilter(f)}>{l}</button>
          ))}
        </div>
        <input type="search" className="search" placeholder="Search questions" value={search} onChange={(e) => setSearch(e.target.value)} aria-label="Search questions" />
      </div>

      <div className="addrow">
        <span>Add</span>
        <input type="number" min={1} max={40} value={add[tab]} aria-label="How many to add"
          onChange={(e) => setAdd({ ...add, [tab]: Math.max(1, Math.min(40, Math.floor(Number(e.target.value) || 1))) })} />
        <span>{tab === "long" ? "long questions (a + b)" : TABS.find((t) => t.type === tab)!.unit} for me</span>
        <button type="button" className="btn" onClick={addForMe}>Add</button>
        <span className="hint">Most repeated board questions come first.</span>
        {picks[tab].length > 0 && <button type="button" className="link" onClick={() => onPicks({ ...picks, [tab]: [] })}>Clear {TABS.find((t) => t.type === tab)!.label.toLowerCase()}</button>}
      </div>

      {shown.length === 0 ? (
        <p className="empty">No questions match. Try another filter or add more topics.</p>
      ) : (
        <ul className="qlist">
          {shown.map((i) => (
            <li key={i.id} className={chosen.has(i.id) ? "on" : ""}>
              <label>
                <input type="checkbox" checked={chosen.has(i.id)} onChange={() => toggle(i.id)} />
                <span className="qbody">
                  <span className="qtext">{i.type === "long" && <b>({i.part}) </b>}{i.q}</span>
                  {i.type === "mcq" && i.o && <span className="qopts">{i.o.map((o, k) => <span key={k} className={k === i.a ? "right" : ""}>({"abcd"[k]}) {o}</span>)}</span>}
                  <span className="qmeta">
                    <span>Ch {i.ch} · {i.sec} {catalog.topics[i.ch ?? 0]?.find((t) => t.sec === i.sec)?.name}</span>
                    {i.type === "long" && <span>{i.marks} marks</span>}
                    {(i.asked ?? 0) >= 2 && <span className="hot">Asked {i.asked}× in board papers ({i.papers!.map(paperLabel).join(", ")})</span>}
                    {i.source === "board" && (i.asked ?? 0) < 2 && <span className="board">Board paper {paperLabel(i.papers![0])}</span>}
                    {i.source === "bank" && <span className="bankt">Textbook p. {i.page}</span>}
                  </span>
                </span>
              </label>
            </li>
          ))}
        </ul>
      )}

      <div className="stickybar">
        <span>{picks.mcq.length} MCQs · {picks.short.length} short · {picks.long.length} long parts</span>
        <button type="button" className="btn main" disabled={!total} onClick={onMake}>Make paper →</button>
      </div>
    </main>
  );
}
