"use client";
// Step 3: choose chapters and topics (or the whole book).
import { useState } from "react";
import type { Catalog } from "@/lib/catalog";
import { topicKey } from "@/lib/catalog";
import type { ChapterInfo } from "@/lib/types";

interface Props {
  catalog: Catalog;
  chapters: ChapterInfo[];
  selected: Set<string>;
  onChange: (next: Set<string>) => void;
  onNext: () => void;
}

export function TopicPicker({ catalog, chapters, selected, onChange, onNext }: Props) {
  const [open, setOpen] = useState<number | null>(null);
  const live = (ch: number) => (catalog.topics[ch] ?? []).filter((t) => !t.removed);
  const allKeys = chapters.flatMap((c) => live(c.no).map((t) => topicKey(c.no, t.sec)));
  const wholeBook = allKeys.length > 0 && allKeys.every((k) => selected.has(k));

  const setMany = (keys: string[], on: boolean) => {
    const next = new Set(selected);
    keys.forEach((k) => (on ? next.add(k) : next.delete(k)));
    onChange(next);
  };
  const countIn = (ch: number, sec: string) =>
    catalog.items.filter((i) => i.ch === ch && i.sec === sec && (i.source === "bank" || i.st === "cur")).length;

  return (
    <main className="step">
      <div className="stephead">
        <h2>Choose topics</h2>
        <p>Tick whole chapters, open a chapter to pick single topics, or take the whole book.</p>
      </div>
      <div className="toolbar">
        <button type="button" className={`btn${wholeBook ? " main" : ""}`} aria-pressed={wholeBook} onClick={() => setMany(allKeys, !wholeBook)}>
          {wholeBook ? "✓ Whole book selected" : "Select whole book"}
        </button>
        {selected.size > 0 && <button type="button" className="btn" onClick={() => onChange(new Set())}>Clear</button>}
        <span className="count">{selected.size} topic{selected.size === 1 ? "" : "s"} selected</span>
      </div>

      <ul className="chapters">
        {chapters.filter((c) => !c.excluded).map((c) => {
          const keys = live(c.no).map((t) => topicKey(c.no, t.sec));
          const on = keys.filter((k) => selected.has(k)).length;
          const all = on === keys.length && keys.length > 0;
          const isOpen = open === c.no;
          return (
            <li key={c.no} className={`chap${on ? " has" : ""}`}>
              <div className="chaprow">
                <label className="check big">
                  <input type="checkbox" checked={all} ref={(el) => { if (el) el.indeterminate = on > 0 && !all; }}
                    onChange={() => setMany(keys, !all)} />
                  <span><b>Chapter {c.no}.</b> {c.name}</span>
                </label>
                <button type="button" className="link" aria-expanded={isOpen} onClick={() => setOpen(isOpen ? null : c.no)}>
                  {isOpen ? "Hide topics" : `${keys.length} topics`}
                </button>
              </div>
              {isOpen && (
                <ul className="topics">
                  {(catalog.topics[c.no] ?? []).map((t) => {
                    const k = topicKey(c.no, t.sec);
                    if (t.removed)
                      return (
                        <li key={k} className="removed">
                          <span>{t.sec} {t.name}</span><em>Not in 2027 syllabus</em>
                        </li>
                      );
                    return (
                      <li key={k}>
                        <label className="check">
                          <input type="checkbox" checked={selected.has(k)} onChange={() => setMany([k], !selected.has(k))} />
                          <span>{t.sec} {t.name}</span>
                        </label>
                        <span className="n">{countIn(c.no, t.sec)} questions</span>
                      </li>
                    );
                  })}
                </ul>
              )}
            </li>
          );
        })}
      </ul>

      <div className="stickybar">
        <span>{selected.size ? `${selected.size} topics ready` : "Pick at least one topic"}</span>
        <button type="button" className="btn main" disabled={!selected.size} onClick={onNext}>Next: choose questions →</button>
      </div>
    </main>
  );
}
