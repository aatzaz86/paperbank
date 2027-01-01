"use client";
// Step 4: pick MCQs, short and long questions from the chosen topics.
// Long questions are built by the teacher: each question gets a part (a) and a part (b) of their choice.
// Subjects whose long questions are whole questions (Pakistan Studies: one 10-mark question) have no parts.
import { useEffect, useMemo, useState } from "react";
import type { Catalog } from "@/lib/catalog";
import { NOT_2027, NOT_ALP_2027, allTopicKeys, boardPaperName, paperLabel, poolFor, dropDuplicateMcqs, wholeChapterRemoved } from "@/lib/catalog";
import { addLongPart, longIds, removeLongPart, type LongPick, type Picks } from "@/lib/custom";
import { rng, shuffle } from "@/lib/generator";
import type { QItem, QuestionType } from "@/lib/types";
import { NumberBox } from "./NumberBox";

type Filter = "all" | "repeated" | "board" | "bank" | "exercise" | "selected";
type Part = "a" | "b";

interface Props {
  catalog: Catalog;
  topicKeys: Set<string>;
  picks: Picks;
  onPicks: (p: Picks) => void;
  onBack: () => void;
  onMake: () => void;
  /** Task subjects (English, Urdu, Islamiat, Tarjuma): which paper question a kind of question belongs to. */
  kindLabel?: (kind?: string) => string | undefined;
  /** Task subjects whose long questions are short-base kinds (Tarjuma): these kinds get the Long tab. */
  longKinds?: Set<string>;
  /** Filter the list opens on: the Exercise card opens on "Exercise only" (nothing ticked). */
  startFilter?: "all" | "exercise";
  /** Opened from the Exercise card: also list the exercise questions of removed topics and units, marked "Not in ALP 2027". */
  allExercise?: boolean;
}

const TABS: { type: QuestionType; label: string; unit: string }[] = [
  { type: "mcq", label: "MCQs", unit: "MCQs" },
  { type: "short", label: "Short", unit: "short questions" },
  { type: "long", label: "Long", unit: "long questions" },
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

const short = (t: string, n = 90) => (t.length > n ? `${t.slice(0, n - 1)}…` : t);

export function QuestionPicker({ catalog, topicKeys, picks, onPicks, onBack, onMake, kindLabel, longKinds, startFilter, allExercise }: Props) {
  // virtual Long tab: long kinds of a task subject are stored with the short picks
  const virt = !!longKinds && longKinds.size > 0;
  const isVLong = (i?: QItem) => virt && !!i && i.type === "short" && longKinds!.has(i.kind ?? "");
  // where a tab's picks are kept (never called for the real Long tab)
  const store = (t: QuestionType): "mcq" | "short" => (t === "mcq" ? "mcq" : "short");
  const inTab = (t: QuestionType) => (id: string) => !virt || t === "mcq" || (t === "long") === isVLong(catalog.byId.get(id));
  // On the Exercise card, open on the first tab that has exercise questions (Maths 11's book exercises have no MCQs)
  const [tab, setTab] = useState<QuestionType>(() =>
    startFilter === "exercise" && !catalog.items.some((i) => i.ex && i.type === "mcq") && catalog.items.some((i) => i.ex && i.type === "short") ? "short" : "mcq");
  const [part, setPart] = useState<Part>("a");
  const [target, setTarget] = useState<number | null>(null); // long question waiting for a part
  const [filter, setFilter] = useState<Filter>(() => (startFilter === "exercise" && catalog.items.some((i) => i.ex) ? "exercise" : "all"));
  const [search, setSearch] = useState("");
  const [add, setAdd] = useState(DEFAULT_ADD);
  const [seed, setSeed] = useState(7);
  const [toast, setToast] = useState("");
  // chapters for each type of question (e.g. MCQs from ch 1–3, short from ch 5); empty = every chosen chapter
  const [chF, setChF] = useState<Record<QuestionType, number[]>>({ mcq: [], short: [], long: [] });

  useEffect(() => {
    if (!toast) return;
    const t = setTimeout(() => setToast(""), 3200);
    return () => clearTimeout(t);
  }, [toast]);

  const allPools = useMemo(
    () => {
      // withRemoved: exercise items left out of the 2027 syllabus are still listed, marked "Not in 2027"
      // from the Exercise card, the exercise questions of removed topics (a whole removed unit too) are listed as well
      const full = (t: QuestionType) => {
        const l = poolFor(catalog, topicKeys, t, true);
        if (!allExercise) return l;
        const have = new Set(l.map((i) => i.id));
        return [...l, ...poolFor(catalog, allTopicKeys(catalog), t, true).filter((i) => i.ex && !have.has(i.id))];
      };
      const sh = full("short");
      const mcq = dropDuplicateMcqs(full("mcq"));
      if (!virt) return { mcq, short: sh, long: full("long") };
      return { mcq, short: sh.filter((i) => !isVLong(i)), long: sh.filter((i) => isVLong(i)) };
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [catalog, topicKeys, longKinds, allExercise],
  );
  const chaptersOf = (t: QuestionType) => [...new Set(allPools[t].map((i) => i.ch ?? 0))].sort((a, b) => a - b);
  const inCh = (t: QuestionType) => (i: QItem) => !chF[t].length || chF[t].includes(i.ch ?? 0);
  const pools = { mcq: allPools.mcq.filter(inCh("mcq")), short: allPools.short.filter(inCh("short")), long: allPools.long.filter(inCh("long")) };
  // whole long questions only (no part (b) anywhere in this subject)
  const single = useMemo(() => !catalog.items.some((i) => i.type === "long" && i.part === "b"), [catalog]);
  const PARTS: Part[] = single ? ["a"] : ["a", "b"];
  const pool = tab === "long" && !virt ? pools.long.filter((i) => i.part === part) : pools[tab];
  const chosenIds = tab === "long" && !virt ? longIds(picks.long) : picks[store(tab)].filter(inTab(tab));
  const chosen = new Set(chosenIds);
  const count = (t: QuestionType) => (t === "long" && !virt ? picks.long.length : picks[store(t)].filter(inTab(t)).length);

  const shown = pool
    .filter((i) => {
      if (filter === "all") return true;
      if (filter === "selected") return chosen.has(i.id);
      if (filter === "repeated") return (i.asked ?? 0) >= 2;
      if (filter === "exercise") return !!i.ex;
      return i.source === filter;
    })
    .filter((i) => !search.trim() || i.q.toLowerCase().includes(search.trim().toLowerCase()))
    .sort((a, b) => (filter === "repeated" ? (b.asked ?? 0) - (a.asked ?? 0) : 0) || (a.ch ?? 0) - (b.ch ?? 0) || (a.sec ?? "").localeCompare(b.sec ?? "", undefined, { numeric: true }));

  const setLong = (long: LongPick[]) => onPicks({ ...picks, long });

  const toggle = (i: QItem) => {
    if (tab !== "long" || virt) {
      const k = store(tab);
      onPicks({ ...picks, [k]: chosen.has(i.id) ? picks[k].filter((x) => x !== i.id) : [...picks[k], i.id] });
      return;
    }
    if (chosen.has(i.id)) {
      setLong(removeLongPart(picks.long, i.id));
      return;
    }
    const next = addLongPart(picks.long, i.id, part, target ?? undefined);
    const at = next.findIndex((p) => p[part] === i.id);
    setLong(next);
    setTarget(null);
    setToast(single ? `Added as long question ${at + 1}.` : `Added as part (${part}) of long question ${at + 1}.`);
  };

  // with "Exercise only" on, "Add for me" adds exercise questions of the 2027 syllabus only
  const addPool = (l: QItem[]) => (filter === "exercise" ? l.filter((i) => i.ex && i.st !== "rem") : l);

  const addForMe = () => {
    setSeed((s) => s + 1);
    const n = add[tab];
    if (tab !== "long" || virt) {
      const k = store(tab);
      const extra = autoOrder(addPool(pools[tab]).filter((i) => !chosen.has(i.id)), seed).slice(0, n).map((i) => i.id);
      if (!extra.length) return setToast(`All ${TABS.find((t) => t.type === tab)!.unit} from these topics are already in your paper.`);
      onPicks({ ...picks, [k]: [...picks[k], ...extra] });
      setFilter("selected");
      const what = extra.length === 1 ? (tab === "mcq" ? "MCQ" : tab === "long" ? "long question" : "short question") : TABS.find((t) => t.type === tab)!.unit;
      return setToast(`Added ${extra.length} ${what}${extra.length < n ? " (that is all that was left)" : ""}.`);
    }
    // long: complete questions missing a part first, then make new ones; (b) from a different chapter than (a) when possible
    const usedNow = new Set(longIds(picks.long));
    const freeA = autoOrder(addPool(pools.long).filter((i) => i.part === "a" && !usedNow.has(i.id)), seed);
    const freeB = autoOrder(addPool(pools.long).filter((i) => i.part === "b" && !usedNow.has(i.id)), seed + 1);
    const takeB = (avoidCh: number | null) => {
      const k = freeB.findIndex((i) => i.ch !== avoidCh);
      return k >= 0 ? freeB.splice(k, 1)[0] : freeB.shift();
    };
    const long = picks.long.map((p) => ({ ...p }));
    for (const p of long) {
      if (!p.a && freeA.length) p.a = freeA.shift()!.id;
      if (!p.b && freeB.length) p.b = takeB(p.a ? catalog.byId.get(p.a)?.ch ?? null : null)?.id ?? null;
    }
    let made = 0;
    while (made < n && (freeA.length || freeB.length)) {
      const a = freeA.shift();
      const b = takeB(a?.ch ?? null);
      long.push({ a: a?.id ?? null, b: b?.id ?? null });
      made++;
    }
    if (!made && long.every((p, k) => p.a === picks.long[k].a && p.b === picks.long[k].b))
      return setToast(single ? "All long questions from these topics are already in your paper." : "All long question parts from these topics are already in your paper.");
    setLong(long);
    setToast(`Added ${made} long question${made === 1 ? "" : "s"}. ${single ? "Change any of them below." : "Change any part below."}`);
  };

  const repeatedCount = pool.filter((i) => (i.asked ?? 0) >= 2).length;
  const hasExercise = catalog.items.some((i) => i.ex);
  const total = picks.mcq.length + picks.short.length + picks.long.length;
  const realLong = tab === "long" && !virt;
  const unit = TABS.find((t) => t.type === tab)!;
  const chooseFor = (k: number, p: Part) => {
    setTarget(k);
    setPart(p);
    setFilter("all");
    setToast(single ? `Now tick a question below for long question ${k + 1}.` : `Now tick a part (${p}) below for long question ${k + 1}.`);
  };

  // an exercise question that a board paper also asked: "Came in board paper 2026 Lahore, Group I" (first three, then a count)
  const pastPapers = (ids: string[]) => {
    const names = ids.slice(0, 3).map((p) => boardPaperName(catalog, p));
    const more = ids.length - names.length;
    return `Came in board paper${ids.length > 1 ? "s" : ""} ${names.join(", ")}${more > 0 ? ` and ${more} more` : ""}`;
  };

  const meta = (i: QItem) => (
    <span className="qmeta">
      {kindLabel && <span className="kind">{kindLabel(i.kind)}</span>}
      <span>Ch {i.ch} · {(() => { const t = catalog.topics[i.ch ?? 0]?.find((x) => x.sec === i.sec); return `${t?.label ?? i.sec} ${t?.name ?? ""}`; })()}</span>
      {i.type === "long" && <span>{i.marks} marks</span>}
      {i.st === "rem" && <span className="not27">{i.ex && wholeChapterRemoved(catalog, i.ch) ? NOT_ALP_2027 : NOT_2027}</span>}
      {(i.asked ?? 0) >= 2 && <span className="hot">Asked {i.asked}× in board papers ({i.papers!.map((p) => paperLabel(p)).join(", ")})</span>}
      {i.source === "board" && (i.asked ?? 0) < 2 && <span className="bpaper">Board paper {paperLabel(i.papers![0])}</span>}
      {i.source === "bank" && !i.ex && <span className="bankt">Textbook p. {i.page}</span>}
      {i.ex && <span className="hot">Exercise{i.exn ? ` ${i.exn}` : ""} · textbook p. {i.page}</span>}
      {i.ex && !!i.bp?.length && <span className="bpaper">{pastPapers(i.bp)}</span>}
    </span>
  );

  return (
    <main className="step">
      <div className="stephead">
        <button type="button" className="link" onClick={onBack}>← Change topics</button>
        <h2>Choose questions</h2>
        <p>{topicKeys.size} topics · {pools.mcq.length} MCQs, {pools.short.length} short and {pools.long.length} long {single || virt ? "questions" : "parts"} available</p>
      </div>

      <div className="tabs" role="tablist">
        {TABS.filter((t) => t.type !== "long" || (virt ? catalog.items.some((i) => isVLong(i)) : catalog.items.some((i) => i.type === "long"))).map((t) => (
          <button key={t.type} type="button" role="tab" aria-selected={tab === t.type} onClick={() => { setTab(t.type); setTarget(null); if (filter === "selected") setFilter("all"); }}>
            {t.label} <span className="pill">{count(t.type)}</span>
          </button>
        ))}
      </div>

      {realLong && (
        <section className="longbuild" aria-label="Your long questions">
          <h3>Your long questions <span>({picks.long.length})</span></h3>
          {picks.long.length === 0 ? (
            <p className="hint">{single ? "Tick long questions below, or press “Add” and change any you don’t like." : "Tick a part (a) and a part (b) below, or press “Add” and change any part you don’t like."}</p>
          ) : (
            <ol>
              {picks.long.map((p, k) => (
                <li key={k} className={target === k ? "on" : ""}>
                  {PARTS.map((pt) => {
                    const it = p[pt] ? catalog.byId.get(p[pt]!) : undefined;
                    return (
                      <div key={pt} className={`lp${target === k && part === pt ? " wait" : ""}`}>
                        {!single && <b>({pt})</b>}
                        {it ? (
                          <>
                            <span className="lt">{short(it.q)} <small>Ch {it.ch} · {it.marks} marks</small>{it.st === "rem" && <em className="not27">{NOT_2027}</em>}</span>
                            <button type="button" className="link" onClick={() => { setLong(picks.long.map((q, j) => (j === k ? { ...q, [pt]: null } : q))); chooseFor(k, pt); }}>Change</button>
                            <button type="button" className="x" aria-label={single ? `Remove question ${k + 1}` : `Remove part (${pt}) of question ${k + 1}`} onClick={() => setLong(removeLongPart(picks.long, it.id))}>×</button>
                          </>
                        ) : (
                          <button type="button" className="link" onClick={() => chooseFor(k, pt)}>
                            {single ? (target === k ? "Choosing… tick one below" : "+ Choose a question") : target === k && part === pt ? `Choosing part (${pt})… tick one below` : `+ Choose part (${pt})`}
                          </button>
                        )}
                      </div>
                    );
                  })}
                </li>
              ))}
            </ol>
          )}
        </section>
      )}

      <div className="toolbar">
        {realLong && !single && (
          <div className="seg" role="group" aria-label="Which part">
            {(["a", "b"] as const).map((p) => (
              <button key={p} type="button" aria-pressed={part === p} onClick={() => setPart(p)}>
                Part ({p}) <small>{p === "a" ? "theory" : "numerical / theory"}</small>
              </button>
            ))}
          </div>
        )}
        <div className="chips" role="group" aria-label="Filter">
          {([["all", "All"], ["repeated", `Most repeated (${repeatedCount})`], ["board", "Board papers"], ["bank", "Textbook-based"], ["exercise", "Exercise only"], ["selected", `Selected (${pool.filter((i) => chosen.has(i.id)).length})`]] as [Filter, string][])
            .filter(([f]) => (catalog.oldPapers.length > 0 || (f !== "repeated" && f !== "board")) && (f !== "exercise" || hasExercise))
            .map(([f, l]) => (
            <button key={f} type="button" aria-pressed={filter === f} onClick={() => setFilter(f)}>{l}</button>
          ))}
        </div>
        <input type="search" className="search" placeholder="Search questions" value={search} onChange={(e) => setSearch(e.target.value)} aria-label="Search questions" />
      </div>

      {chaptersOf(tab).length > 1 && (
        <div className="typech">
          <span className="tl">{unit.label} from</span>
          <div className="chips" role="group" aria-label={`${unit.label} from chapters`}>
            <button type="button" aria-pressed={chF[tab].length === 0} onClick={() => setChF({ ...chF, [tab]: [] })}>All chapters</button>
            {chaptersOf(tab).map((c) => (
              <button key={c} type="button" aria-pressed={chF[tab].includes(c)}
                onClick={() => setChF({ ...chF, [tab]: chF[tab].includes(c) ? chF[tab].filter((x) => x !== c) : [...chF[tab], c].sort((a, b) => a - b) })}>Ch {c}</button>
            ))}
          </div>
        </div>
      )}

      <div className="addrow">
        <span>Add</span>
        <NumberBox value={add[tab]} min={1} max={40} label={`How many ${unit.unit} to add`} onChange={(n) => setAdd({ ...add, [tab]: n })} />
        <span>{realLong ? (single ? "long questions" : "long questions (a + b)") : unit.unit} for me</span>
        <button type="button" className="btn go" onClick={addForMe}>+ Add</button>
        {catalog.oldPapers.length > 0 && <span className="hint">Most repeated board questions come first.</span>}
        {count(tab) > 0 && <button type="button" className="btn clr" onClick={() => { onPicks(realLong ? { ...picks, long: [] } : { ...picks, [store(tab)]: virt && tab !== "mcq" ? picks.short.filter((id) => !inTab(tab)(id)) : [] }); setTarget(null); }}>Clear {unit.label.toLowerCase()}</button>}
      </div>

      {shown.length === 0 ? (
        <p className="empty">{filter === "selected" ? "Nothing selected here yet." : "No questions match. Try another filter or add more topics."}</p>
      ) : (
        <ul className="qlist">
          {shown.map((i) => (
            <li key={i.id} className={chosen.has(i.id) ? "on" : ""}>
              <label>
                <input type="checkbox" checked={chosen.has(i.id)} onChange={() => toggle(i)} />
                <span className="qbody">
                  <span className="qtext" dir="auto">{i.type === "long" && !single && <b>({i.part}) </b>}{i.q.replace(/```/g, " ")}</span>
                  {i.type === "mcq" && i.o && <span className="qopts" dir="auto">{i.o.map((o, k) => <span key={k} className={k === i.a ? "right" : ""}>({"abcd"[k]}) {o}</span>)}</span>}
                  {meta(i)}
                </span>
              </label>
            </li>
          ))}
        </ul>
      )}

      <div className="stickybar">
        <span>{picks.mcq.length} MCQs · {count("short")} short · {count("long")} long</span>
        <button type="button" className="btn main" disabled={!total} onClick={onMake}>Make paper →</button>
      </div>
      <div className={`toast${toast ? " on" : ""}`} role="status" aria-live="polite">{toast}</div>
    </main>
  );
}
