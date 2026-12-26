"use client";
// Step 3: choose chapters and topics (or the whole book).
import { useState } from "react";
import type { Catalog } from "@/lib/catalog";
import { NOT_2027, topicKey } from "@/lib/catalog";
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
  const skippedIn = (ch: number) => (catalog.topics[ch] ?? []).filter((t) => t.removed).length;
  // "Select whole book" and the per-chapter counts only cover chapters that are IN the 2027 syllabus.
  // ALP-skipped whole chapters are still shown and still pickable one by one, but ticking "whole book"
  // must NOT auto-select them (owner's rule: don't delete them, just label "Not in 2027").
  const allKeys = chapters.filter((c) => !c.excluded).flatMap((c) => live(c.no).map((t) => topicKey(c.no, t.sec)));
  const wholeBook = allKeys.length > 0 && allKeys.every((k) => selected.has(k));

  const setMany = (keys: string[], on: boolean) => {
    const next = new Set(selected);
    keys.forEach((k) => (on ? next.add(k) : next.delete(k)));
    onChange(next);
  };
  const countIn = (ch: number, sec: string) => {
    const keys = new Set<string>();
    let n = 0;
    for (const i of catalog.items) {
      if (i.ch !== ch || i.sec !== sec || i.st === "old") continue;
      if (i.source === "bank") n++;
      else keys.add(`${i.type}|${i.key}`); // a board question asked in several papers counts once
    }
    return n + keys.size;
  };
  const extra = [...selected].filter((k) => !allKeys.includes(k)).length;

  const renderChap = (c: { no: number; name: string }, alp = false) => {
    const keys = live(c.no).map((t) => topicKey(c.no, t.sec));
    const on = keys.filter((k) => selected.has(k)).length;
    const all = on === keys.length && keys.length > 0;
    const isOpen = open === c.no;
    return (
      <li key={c.no} className={`chap${on ? " has" : ""}${alp ? " alp" : ""}`}>
        <div className="chaprow">
          <label className="check big">
            <input type="checkbox" checked={all} ref={(el) => { if (el) el.indeterminate = on > 0 && !all; }}
              onChange={() => setMany(keys, !all)} />
            <span>{c.no > 0 && <b>Chapter {c.no}. </b>}<bdi>{c.name}</bdi>{alp && <em className="not27">{NOT_2027}</em>}</span>
          </label>
          <button type="button" className="link" aria-expanded={isOpen} onClick={() => setOpen(isOpen ? null : c.no)}>
            {isOpen ? "Hide topics" : `${keys.length} topics`}
            {!isOpen && skippedIn(c.no) > 0 && <small className="alpn"> · {skippedIn(c.no)} skipped by ALP</small>}
          </button>
        </div>
        {isOpen && (
          <ul className="topics">
            {(catalog.topics[c.no] ?? []).map((t) => {
              const k = topicKey(c.no, t.sec);
              return (
                <li key={k} className={t.removed ? "out" : undefined}>
                  <label className="check">
                    <input type="checkbox" checked={selected.has(k)} onChange={() => setMany([k], !selected.has(k))} />
                    <span>{t.label ?? t.sec} <bdi>{t.name}</bdi>{t.removed && <em className="not27">{NOT_2027}</em>}</span>
                  </label>
                  <span className="n">{countIn(c.no, t.sec)} question{countIn(c.no, t.sec) === 1 ? "" : "s"}</span>
                </li>
              );
            })}
          </ul>
        )}
      </li>
    );
  };

  return (
    <main className="step">
      <div className="stephead">
        <h2>Choose topics</h2>
        <p>Tick whole chapters, open a chapter to pick single topics, or take the whole book. Anything marked “{NOT_2027}” is skipped by the ALP 2026-27 smart syllabus — it is never deleted, and “Select whole book” leaves it out, but you can still tick it yourself whenever you want it in the paper.</p>
      </div>
      <div className="toolbar">
        <button type="button" className={`btn${wholeBook ? " main" : ""}`} aria-pressed={wholeBook} onClick={() => setMany(allKeys, !wholeBook)}>
          {wholeBook ? "✓ Whole book selected" : "Select whole book"}
        </button>
        {selected.size > 0 && <button type="button" className="btn" onClick={() => onChange(new Set())}>Clear</button>}
        <span className="count">{selected.size} topic{selected.size === 1 ? "" : "s"} selected{extra ? ` (${extra} not in 2027)` : ""}</span>
      </div>

      <ul className="chapters">
        {chapters.filter((c) => !c.excluded && c.no !== 0).map((c) => renderChap(c))}
        {chapters.filter((c) => c.excluded).map((c) => renderChap(c, true))}
      </ul>
      {chapters.some((c) => c.no === 0 && !c.excluded) && (
        <section className="gramsec">
          <h3>Grammar &amp; Composition</h3>
          <p className="gramhint">Separate from the textbook chapters. Tick the whole section, or open it to choose single parts (grammar, letters, essays, stories, dialogues, pairs of words, translation …).</p>
          <ul className="chapters">
            {chapters.filter((c) => c.no === 0 && !c.excluded).map((c) => renderChap(c))}
          </ul>
        </section>
      )}

      <div className="stickybar">
        <span>{selected.size ? `${selected.size} topics ready` : "Pick at least one topic"}</span>
        <button type="button" className="btn main" disabled={!selected.size} onClick={onNext}>Next: choose questions →</button>
      </div>
    </main>
  );
}
