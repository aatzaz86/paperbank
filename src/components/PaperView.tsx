"use client";
// Renders a generated paper in the Punjab Board layout, plus an optional answer key.
import type { CSSProperties } from "react";
import type { Paper, PaperSection, QItem, Slot } from "@/lib/types";
import { longOrder, matchColumn, optionOrder, slotOrder } from "@/lib/generator";
import { formatMinutes, roman, SET_NAMES, titles, type SchoolDetails } from "@/lib/school";
import { PAPER_CSS } from "./paperStyles";
import type { PaperLang } from "@/lib/pageSetup";
import { longAttemptOf, longOneTitle, splitLtr, UR, UR_LETTERS, urClass, urLongNote, urLongOneTitle, urMinutes, urShortTitle, urSubject } from "@/lib/paperLang";

interface Props {
  paper: Paper;
  index: Map<string, QItem>;
  school: SchoolDetails;
  set: number;
  subjectLabel: string;
  showKey: boolean;
  onSwap?: (slotKey: string) => void;
  onRemove?: (slotKey: string) => void;
  /** Task papers: the list of questions the teacher may choose from for a slot (same kind/unit). */
  choicesFor?: (slot: Slot) => QItem[];
  /** Task papers: open the chooser modal for a slot. */
  onChooseOpen?: (slot: Slot) => void;
  /** Optional on-screen label for a question (never printed), e.g. "Board 2025 · asked 3×". */
  tagFor?: (item: QItem) => string | null;
  /** Print "Paper A/B/C/D" in the heading (only when the teacher uses sets). */
  showSet?: boolean;
  /** Language of the printed paper. */
  lang?: PaperLang;
  /** Language of the answer key (defaults to the paper language). */
  keyLang?: PaperLang;
  /** Urdu for an English question or option text (undefined when not translated yet). */
  ur?: (en: string | undefined) => string | undefined;
  /** Teacher view: mark questions whose Urdu is not ready (never printed). */
  teacher?: boolean;
  /** Text size of the objective / subjective part for print and PDF (1 = page setup size), so each part fits one page. */
  fit?: { obj: number; subj: number };
}

/** Urdu text, with ⟨formulas⟩ kept left-to-right. */
export function Ur({ s, block }: { s: string; block?: boolean }) {
  const parts = splitLtr(s).map((p, i) => (p.ltr ? <bdi key={i} dir="ltr" className="m">{p.t}</bdi> : <span key={i}>{p.t}</span>));
  return block ? <div className="ur" lang="ur" dir="rtl">{parts}</div> : <span className="ur" lang="ur" dir="rtl">{parts}</span>;
}

const LETTERS = "abcd";

function Missing({ slot }: { slot: Slot }) {
  const what = slot.type === "mcq" ? "MCQ" : slot.type === "short" ? "Short question" : `Part (${slot.part}) ${slot.kind ?? ""}`;
  return <span className="missing">Chapter {slot.ch} · {what}: not in the question bank yet</span>;
}

function SwapButton({ slot, onSwap, onRemove, choicesFor, onChooseOpen }: { slot: Slot; onSwap?: (k: string) => void; onRemove?: (k: string) => void; choicesFor?: (slot: Slot) => QItem[]; onChooseOpen?: (slot: Slot) => void }) {
  if (!slot.pick || (!onSwap && !onRemove && !onChooseOpen)) return null;
  const choices = onChooseOpen && choicesFor ? choicesFor(slot) : [];
  return (
    <>
      {onChooseOpen && choices.length > 1 && (
        <button type="button" className="swap choose no-print" onClick={() => onChooseOpen(slot)} title="Choose a question, by lesson">
          Choose
        </button>
      )}
      {onSwap && (
        <button type="button" className="swap no-print" onClick={() => onSwap(slot.key)} aria-label="Swap this question for another from the same chapter">
          Swap
        </button>
      )}
      {onRemove && (
        <button type="button" className="swap rm no-print" onClick={() => onRemove(slot.key)} aria-label="Remove this question from the paper" title="Remove this question">
          ✕
        </button>
      )}
    </>
  );
}

export function PaperView({ paper, index, school, set, subjectLabel, showKey, onSwap, onRemove, choicesFor, onChooseOpen, tagFor, showSet = true, lang = "en", keyLang, ur = () => undefined, teacher = false, fit }: Props) {
  const get = (id: string | null) => (id ? index.get(id) : undefined);
  const isUr = lang === "ur", isBoth = lang === "both";
  /** A heading or label in the paper's language; "both" puts English and Urdu side by side. */
  const dual = (en: string, u: string, pre = "") =>
    isUr ? <>{pre}<Ur s={u} /></> : isBoth ? <span className="dual"><span>{pre}{en}</span><Ur s={u} /></span> : pre + en;
  const notReady = teacher && lang !== "en" ? <span className="qtag no-print">Urdu not ready</span> : null;
  /** Question or option text in the paper's language. */
  const text = (en: string | undefined, opt = false) => {
    if (!en) return null;
    if (lang === "en") return en;
    const u = ur(en);
    if (isUr) return u ? <Ur s={u} /> : <><bdi dir="ltr">{en}</bdi>{!opt && notReady}</>;
    // both: options keep English with Urdu under it; questions put English on the left and Urdu on the right of the
    // same line, as on the board's bilingual papers (the Urdu is skipped when the text has no words, e.g. a formula)
    const hasUr = !!u && !/^⟨[^⟩]*⟩$/.test(u);
    if (opt) return <>{en}{hasUr ? <Ur s={u!} block /> : null}</>;
    return hasUr ? <span className="bi"><span className="en">{en}</span><Ur s={u!} /></span> : <>{en}{!u && notReady}</>;
  };
  const letter = (k: number) => (isUr ? UR_LETTERS[k] : LETTERS[k]);
  const partLabel = (p?: string) => (isUr ? (p === "b" ? "ب" : "الف") : p);
  const tag = (item?: QItem) => {
    const t = item && tagFor ? tagFor(item) : null;
    return t ? <span className="qtag no-print">{t}</span> : null;
  };
  // a short question fits in half the width (two per row, like the board paper) when its printed text is short
  const wide = (q?: QItem) => {
    if (!q) return true;
    // up to about two lines in half the width; "both" stacks English and Urdu, so only very short ones pair up
    const u = lang !== "en" ? ur(q.q) : undefined;
    if (isUr) return (u ?? q.q).length > 70;
    if (lang === "both") return true; // English and Urdu share the row
    return q.q.length > 80;
  };
  const objective = paper.sections.filter((s) => s.part === "objective");
  const shorts = paper.sections.filter((s) => s.part === "subjective" && s.type === "short");
  const longs = longOrder(paper.sections.filter((s) => s.type === "long"), set, paper.seed);
  const objMarks = objective.reduce((n, s) => n + s.attempt * s.marksEach, 0);
  const subjMarks = paper.totalMarks - objMarks;
  const longAttemptNote = [...new Set(longs.map((s) => s.instruction).filter(Boolean))]
    .map((t, i) => (i ? t.charAt(0).toLowerCase() + t.slice(1) : t))
    .join("; ");
  const longStartNo = objective.length + shorts.length + 1;
  const sname = SET_NAMES[set];

  const urSet = UR.set[set];
  const [tEn, tUr] = titles(school);
  const lbl = (en: string, u: string) => (isUr ? <Ur s={u} /> : isBoth ? <>{en} / <Ur s={u} /></> : en);
  const header = (part?: "Subjective") => (
    <>
      <p className="p-school">{school.school.trim() || "Your School Name"}</p>
      {school.urduOn && school.schoolUrdu.trim() && <p className="p-ur" lang="ur" dir="rtl">{school.schoolUrdu}</p>}
      {isUr && tEn && <p className="p-test">{tEn}</p>}
      <p className="p-test">
        {isUr
          ? [tUr, urSubject(subjectLabel), urClass(paper.cls), showSet ? `${UR.paper} ${urSet}` : "", part ? UR.subjective : ""].filter(Boolean).join(" · ")
          : [tEn, subjectLabel, `Class ${paper.cls}th`, showSet ? `Paper ${sname}` : "", part ?? ""].filter(Boolean).join(" · ")}
      </p>
      {!isUr && tUr && <p className="p-test" lang="ur" dir="rtl">{tUr}</p>}
      <div className="p-meta">
        <div><b>{lbl("Class", UR.class)}:</b> {isUr ? urClass(paper.cls).replace(`${UR.class} `, "") : `${paper.cls}th`}</div>
        <div><b>{lbl("Subject", UR.subject)}:</b> {isUr ? urSubject(subjectLabel) : subjectLabel}</div>
        <div><b>{lbl("Total marks", UR.total)}:</b> {paper.totalMarks}</div>
        <div><b>{lbl("Date", UR.date)}:</b> {school.date || "__________"}</div>
      </div>
      <div className="p-fill">
        <div>{lbl("Name", UR.name)}: ______________________________</div>
        <div>{lbl("Roll No", UR.roll)}: __________</div>
        <div>{lbl("Section", UR.section)}: ______</div>
      </div>
    </>
  );

  const mcqSection = (s: PaperSection) => (
    <section key={s.id}>
      <div className="p-q"><span>{dual(s.title, UR.mcqTitle, `${s.id.replace("Q", "")}. `)}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol>
        {slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <span className="qn"><bdi dir="ltr">{n + 1}.</bdi></span>
              <div className="row">
                <div className="txt">
                  {q ? (
                    <>
                      {text(q.q)} {tag(q)}
                      <div className="opts">
                        {optionOrder(q.id, set, paper.seed).map((o, k) => (
                          <span key={k}>({letter(k)}) {text(q.o?.[o], true)}</span>
                        ))}
                      </div>
                    </>
                  ) : <Missing slot={sl} />}
                </div>
                <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );

  const shortSection = (s: PaperSection) => (
    <section key={s.id}>
      <div className="p-q"><span>{dual(s.title, s.titleUr ?? urShortTitle(s.attempt), `${s.id.replace("Q", "")}. `)}</span><span className="mk">({s.attempt} × {s.marksEach} = {s.attempt * s.marksEach})</span></div>
      <ol className="roman cols2">
        {slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key} className={wide(q) ? "wide" : undefined}>
              <span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span>
              <div className="row">
                <div className="txt">{q ? <>{text(q.q)} {tag(q)}</> : <Missing slot={sl} />}</div>
                <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
              </div>
            </li>
          );
        })}
      </ol>
      {(() => {
        const col = matchColumn(s, set, paper.seed, (id) => index.get(id));
        return col ? (
          <p className="p-colb">
            {isUr ? <Ur s={`کالم (ب): ${col.map((a) => ur(a) ?? a).join(" · ")}`} /> : <><b>Column B:</b> {col.join(" · ")}</>}
            {isBoth && <Ur s={`کالم (ب): ${col.map((a) => ur(a) ?? a).join(" · ")}`} block />}
          </p>
        ) : null;
      })()}
    </section>
  );

  const longSection = (s: PaperSection, i: number) => (
    <div className="long" key={s.id}>
      <div className="lhead">
        <bdi dir="ltr">{longStartNo + i}.</bdi>
        {s.slots.length > 1 && <span className="mk"><bdi dir="ltr">({s.slots.map((sl) => sl.marks).join(" + ")} = {s.slots.reduce((n, sl) => n + sl.marks, 0)})</bdi></span>}
      </div>
      {s.slots.map((sl) => {
        const q = get(sl.pick);
        return (
          <div className="lpart" key={sl.key}>
            <span>{s.slots.length > 1 ? `(${partLabel(sl.part)})` : ""}</span>
            <span>{q ? <>{text(q.q)} {tag(q)}</> : <Missing slot={sl} />}</span>
            <span className="mk">({sl.marks})</span>
            <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
          </div>
        );
      })}
    </div>
  );

  // all long questions as ONE question with parts (i), (ii)... (Pakistan Studies board pattern)
  const longOneN = longAttemptOf(longAttemptNote, longs.length);
  const longOne = (
    <section>
      <div className="p-q">
        <span>{dual(longOneTitle(longOneN), urLongOneTitle(longOneN), `${longStartNo}. `)}</span>
        <span className="mk">({longOneN} × {longs[0]?.marksEach ?? 0} = {longOneN * (longs[0]?.marksEach ?? 0)})</span>
      </div>
      <ol className="roman">
        {longs.map((s, n) => {
          const sl = s.slots[0];
          const q = get(sl?.pick);
          return (
            <li key={s.id}>
              <span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span>
              <div className="row">
                <div className="txt">{q ? <>{text(q.q)} {tag(q)}</> : sl ? <Missing slot={sl} /> : null}</div>
                {sl && <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />}
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );

  // ---- language papers (English): tasks
  const isLang = paper.layout === "lang";
  /** **word** in a question prints bold and underlined (the word to explain). */
  const boldU = (t: string) => t.split(/(\*\*[^*]+\*\*)/).map((p, i) => (p.startsWith("**") ? <b key={i}><u>{p.slice(2, -2)}</u></b> : <span key={i}>{p}</span>));
  // program code inside a question is written between ``` marks and prints in a monospace box
  const marked = (t: string) => (t.includes("```") ? t.split("```").map((p, i) => (i % 2 ? <pre key={i} className="code" dir="ltr">{p}</pre> : <span key={i}>{boldU(p)}</span>)) : boldU(t));
  const taskMarks = (s: PaperSection) => (s.style === "or" || s.style === "passage" || s.attempt === 1 && s.slots.length <= 1 ? `(${s.attempt * s.marksEach})` : `(${s.marksEach} × ${s.attempt} = ${s.attempt * s.marksEach})`);
  const taskHead = (s: PaperSection) => (
    <>
      {s.head && <div className="p-q center"><span>{s.head}</span></div>}
      <div className="p-q"><span>{s.label} {s.title}</span><span className="mk"><bdi dir="ltr">{taskMarks(s)}</bdi></span></div>
    </>
  );
  const langMcq = (s: PaperSection) => (
    <section key={s.id}>
      {s.head && <div className="p-q center"><span>{s.head}</span></div>}
      <div className="p-q"><span>{s.label} {s.title}</span><span className="mk"><bdi dir="ltr">({s.attempt * s.marksEach})</bdi></span></div>
      <ol>
        {slotOrder(s, set, paper.seed).map((sl, n) => {
          const q = get(sl.pick);
          return (
            <li key={sl.key}>
              <span className="qn">{(s.num0 ?? 0) + n + 1}.</span>
              <div className="row">
                <div className="txt">
                  {q ? (
                    <>
                      {q.q && <>{marked(q.q)} {tag(q)}</>}
                      <div className="opts">
                        {optionOrder(q.id, set, paper.seed).map((o, k) => <span key={k}>({letter(k)}) {q.o?.[o]}</span>)}
                      </div>
                    </>
                  ) : <Missing slot={sl} />}
                </div>
                <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );
  /** Quranic / hadith Arabic (words carrying harakat) prints in a naskh font; Urdu stays nastaliq. */
  const arabic = (t: string) => {
    const parts: { ar: boolean; s: string }[] = [];
    for (const w of t.split(/(\s+)/)) {
      const ar = /\s/.test(w) ? parts.at(-1)?.ar ?? false : /[\u064B-\u0652\u0670\uFD3E\uFD3F]/.test(w) && !/[\u06C1\u06CC\u06D2\u0679\u0688\u0691\u06BA\u06BE]/.test(w);
      if (parts.length && parts[parts.length - 1].ar === ar) parts[parts.length - 1].s += w; else parts.push({ ar, s: w });
    }
    return parts.map((p, i) => (p.ar ? <span key={i} className="arb" lang="ar">{p.s}</span> : <span key={i}>{p.s}</span>));
  };
  const itemText = (q: QItem) =>
    q.kind === "stanza" ? (
      <>
        <b>Paraphrase the following lines into simple English with reference to the context:</b>
        <div className="stanza">{q.q}</div>
      </>
    ) : q.kind === "rtc" || q.kind === "fstanza" || q.kind === "fpoemq" ? <div className="stanza">{q.q}</div>
      : q.kind === "ftrans" || q.kind === "fpassage" || q.kind === "fprep" || q.kind === "wordform" || q.kind === "edit" || q.kind === "fnarr" || q.kind === "fmodal" || q.kind === "fadverb" || q.kind === "fconj" ? <div className="block">{q.q}</div>
      : q.kind === "sher" || q.kind === "sher_g" || q.kind === "upoemq" || q.kind === "ughazq" || q.kind === "unazm" || q.kind === "ughazal" ? <div className="stanza sher">{q.q}</div>
      : q.kind === "upassage" || q.kind === "unasr" ? <div className="block">{q.q}</div>
      : q.kind === "ayat" || q.kind === "word" ? <span className="arb" lang="ar">{q.q}</span>
      : q.kind === "phrase" || q.kind === "hadith" || q.kind === "ihadith" || q.kind === "iquran" || q.kind === "tayat" || q.kind === "tlafz" ? <>{arabic(q.q)}</>
      : q.kind === "urdu" ? <Ur s={q.q} /> : q.kind === "urdu_para" ? <Ur s={q.q} block /> : <>{marked(q.q)}</>;
  const langTask = (s: PaperSection) => {
    const order = slotOrder(s, set, paper.seed);
    const altQ = s.alt ? get(s.alt.slot.pick) : undefined;
    let body;
    if (s.style === "or" || s.style === "passage") {
      body = order.map((sl, n) => {
        const q = get(sl.pick);
        return (
          <div key={sl.key}>
            {n > 0 && <p className="or">{isUr ? "(یا)" : "(OR)"}</p>}
            <div className="row">
              <div className="txt">
                {q ? <>{itemText(q)} {tag(q)}</> : <Missing slot={sl} />}
                {q?.qs && (
                  <>
                    <p><b>{isUr ? "سوالات:" : "Questions:"}</b></p>
                    <ol className="roman">{q.qs.map((x, k) => <li key={k}><span className="qn">({roman(k + 1)})</span><div className="txt">{x}</div></li>)}</ol>
                  </>
                )}
              </div>
              <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
            </div>
          </div>
        );
      });
    } else if (s.style === "paras") {
      body = order.map((sl, n) => {
        const q = get(sl.pick);
        return (
          <div className="lpart" key={sl.key}>
            <span>({"abcdefgh"[n]})</span>
            <span>{q ? <>{q.q} {tag(q)}</> : <Missing slot={sl} />}</span>
            <span />
            <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
          </div>
        );
      });
    } else {
      const cls = s.style === "grid" ? "roman grid4" : s.style === "rtl" ? "roman cols2 rtl" : "roman cols2";
      body = (
        <ol className={cls} dir={s.style === "rtl" ? "rtl" : undefined}>
          {order.map((sl, n) => {
            const q = get(sl.pick);
            return (
              <li key={sl.key} className={s.style === "list" && q?.kind !== "sher" && wide(q) ? "wide" : undefined}>
                <span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span>
                <div className="row">
                  <div className="txt">{q ? <>{itemText(q)} {tag(q)}</> : <Missing slot={sl} />}</div>
                  <SwapButton slot={sl} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
                </div>
              </li>
            );
          })}
        </ol>
      );
    }
    return (
      <section key={s.id}>
        {taskHead(s)}
        {body}
        {s.alt && (
          <div className="alt">
            <p className="center"><u><b>Alternate question for Foreign / English-medium candidates</b></u></p>
            <div className="row">
              <div className="txt"><b>{s.label} {s.alt.title}</b> {altQ ? <>“{altQ.q}” {tag(altQ)}</> : <Missing slot={s.alt.slot} />}</div>
              <SwapButton slot={s.alt.slot} onSwap={onSwap} onRemove={onRemove} choicesFor={choicesFor} onChooseOpen={onChooseOpen} />
            </div>
          </div>
        )}
      </section>
    );
  };

  // ---- answer key (follows the printed order for this set); its language is set separately
  const kLang = keyLang ?? lang;
  const kUr = kLang === "ur", kBoth = kLang === "both";
  const kLet = (n: number) => (kUr ? UR_LETTERS[n] : kBoth ? `${LETTERS[n]}/${UR_LETTERS[n]}` : LETTERS[n]);
  const kHead = (en: string, u: string) => (kUr ? <Ur s={u} /> : kBoth ? <>{en} / <Ur s={u} /></> : <>{en}</>);
  const key = (
    <div className="ans break">
      <p className="p-school">{kHead("Answer key", "جوابی کلید")} · Paper {sname}</p>
      <p className="p-test">{[tEn || tUr, subjectLabel, `Class ${paper.cls}th`].filter(Boolean).join(" · ")}</p>
      {objective.map((s) => (
        <div key={s.id}>
          <div className="p-q"><span>{s.label ? `${s.label} ${s.title}` : <>{`${s.id.replace("Q", "")}. `}{kHead("MCQs", "معروضی سوالات")}</>}</span></div>
          <div className="ans-mcq">
            {slotOrder(s, set, paper.seed).map((sl, n) => {
              const q = get(sl.pick);
              return <span key={sl.key}>{(s.num0 ?? 0) + n + 1}. {q && q.a !== undefined ? kLet(optionOrder(q.id, set, paper.seed).indexOf(q.a)) : "–"}</span>;
            })}
          </div>
        </div>
      ))}
      {shorts.map((s) => (
        <div key={s.id}>
          <div className="p-q"><span>{s.label ? `${s.label} ${s.title}` : <>{`${s.id.replace("Q", "")}. `}{kHead("Short questions", "مختصر سوالات")}</>}</span></div>
          <ol className="roman">
            {slotOrder(s, set, paper.seed).map((sl, n) => {
              const q = get(sl.pick);
              return <li key={sl.key}><span className="qn"><bdi dir="ltr">({roman(n + 1)})</bdi></span><bdi dir={isUr && isLang ? "rtl" : "ltr"}>{q?.ans ?? "Answer not in our bank yet (board question)."}</bdi></li>;
            })}
          </ol>
        </div>
      ))}
      {longs.length > 0 && <div className="p-q"><span>{kHead("Long questions", "تفصیلی سوالات")}</span></div>}
      {longs.map((s, i) => (
        <div className="long" key={s.id}>
          <div className="lhead"><bdi dir="ltr">{paper.longAsOne ? `${longStartNo}(${roman(i + 1)})` : `${longStartNo + i}.`}</bdi></div>
          {s.slots.map((sl) => {
            const q = get(sl.pick);
            return (
              <div className="lpart" key={sl.key}>
                <span>{paper.longAsOne ? "" : `(${partLabel(sl.part)})`}</span><span><bdi dir="ltr">{q?.ans ?? "Answer not in our bank yet (board question)."}</bdi></span>
              </div>
            );
          })}
        </div>
      ))}
    </div>
  );

  return (
    <article className={`paper lang-${lang}`} id="paper" dir={isUr ? "rtl" : "ltr"} lang={isUr ? "ur" : "en"}
      style={fit ? ({ "--ko": fit.obj, "--ks": fit.subj } as CSSProperties) : undefined}>
      <style dangerouslySetInnerHTML={{ __html: PAPER_CSS }} />
      {objective.length > 0 && (
        <div className="pobj">
          {header()}
          <div className="p-part">
            {dual("Part I: Objective", UR.objective)}
            <span>{isUr ? `${UR.time}: ${urMinutes(paper.time.objective_min)} · ${UR.marks}: ${objMarks}` : `Time: ${formatMinutes(paper.time.objective_min)} · Marks: ${objMarks}`}</span>
          </div>
          <p className="p-note">{isLang ? (isUr ? <Ur s={UR.note} /> : "Encircle the correct option. Cutting or overwriting will not be accepted.") : dual("Encircle the correct option. Cutting or overwriting will not be accepted.", UR.note)}</p>
          {objective.map(isLang ? langMcq : mcqSection)}
        </div>
      )}
      {(shorts.length > 0 || longs.length > 0) && (
        <div className={objective.length ? "break psubj" : "psubj"}>
          {objective.length > 0 ? header("Subjective") : header()}
          <div className="p-part">
            {dual(objective.length ? "Part II: Subjective" : "Subjective", UR.subjective)}
            <span>{isUr ? `${UR.time}: ${urMinutes(paper.time.subjective_min)} · ${UR.marks}: ${subjMarks}` : `Time: ${formatMinutes(paper.time.subjective_min)} · Marks: ${subjMarks}`}</span>
          </div>
          {isLang ? shorts.map(langTask) : (
            <>
              {shorts.length > 0 && <div className="p-q"><span>{dual("Section I", UR.sectionI)}</span></div>}
              {shorts.map(shortSection)}
            </>
          )}
          {longs.length > 0 && (
            <>
              {paper.longAsOne ? (
                <>
                  <div className="p-q"><span>{dual("Section II", UR.sectionII)}</span></div>
                  {longOne}
                </>
              ) : (
                <>
                  <div className="p-q"><span>{dual("Section II", UR.sectionII)}</span><span className={longAttemptNote.length > 45 ? "mk wrap" : "mk"}>{isUr ? <Ur s={urLongNote(longAttemptNote)} /> : longAttemptNote}</span></div>
                  {isBoth && <div className="p-q sub"><span /><Ur s={urLongNote(longAttemptNote)} /></div>}
                  {longs.map(longSection)}
                </>
              )}
            </>
          )}
        </div>
      )}
      {showKey && key}
    </article>
  );
}
