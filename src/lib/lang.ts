// Language papers (English): the paper is a list of tasks (verb forms, spellings, paragraphs, a letter ...),
// each filled with questions of one kind from given textbook units (unit 0 = the grammar book).
import type { BoardPattern, OldPaper, Paper, PaperSection, QItem, Slot, TaskSection } from "./types";
import type { Catalog } from "./catalog";
import { similar } from "./catalog";
import { rng, shuffle } from "./generator";

export const isTaskPattern = (p: BoardPattern) => p.sections.some((s) => s.type === "task");

/** Units of the book in the 2027 syllabus (unit 0, the grammar book, is always in). */
export function liveUnits(p: BoardPattern): number[] {
  return [0, ...p.chapters.filter((c) => !c.excluded).map((c) => c.no)];
}

/** Questions of one kind from the given units. */
function poolOf(cat: Catalog, base: "mcq" | "short", kind: string, units: number[]): QItem[] {
  return cat.items.filter((i) => i.type === base && i.kind === kind && i.ch !== null && units.includes(i.ch) && (!i.st || i.st === "cur"));
}

/**
 * Units a task may use in this paper: the pattern's units, kept to the teacher's chosen units when the
 * test covers only part of the book. Grammar-book tasks (unit 0) are never narrowed.
 */
function unitsFor(want: number[], only?: number[]): number[] {
  if (!only || want.every((u) => u === 0)) return want;
  const keep = want.filter((u) => only.includes(u));
  return keep.length ? keep : only.filter((u) => u !== 0);
}

export interface LangOptions {
  units?: number[]; // test on these units only (undefined = the whole book)
}

/** Marks of the questions a candidate may leave out when the paper says "attempt any N of these" across questions. */
export function choiceExtra(pattern: BoardPattern, sections: PaperSection[]): number {
  const c = pattern.task_choice;
  if (!c) return 0;
  const inGroup = sections.filter((s) => c.of.includes(s.id) && s.slots.length);
  const drop = Math.max(0, inGroup.length - c.attempt);
  return inGroup.map((s) => s.attempt * s.marksEach).sort((a, b) => a - b).slice(0, drop).reduce((a, b) => a + b, 0);
}

export function generateLangPaper(pattern: BoardPattern, cat: Catalog, seed: number, opts: LangOptions = {}): Paper {
  const rand = rng(seed);
  const used = new Set<string>();
  const taken: string[] = [];
  const live = liveUnits(pattern);
  const only = opts.units?.length ? opts.units.filter((u) => live.includes(u)) : undefined;
  const sections: PaperSection[] = [];
  const warnings: string[] = [];
  let mcqNo = 0;

  /** n questions of a kind spread over the units; tops up from the rest of the book when the units run short. */
  const pickN = (base: "mcq" | "short", kind: string, units: number[], n: number, avoid: (q: QItem) => boolean = () => false): QItem[] => {
    let loose = false;
    const fresh = (q: QItem) => !used.has(q.id) && !avoid(q) && (loose || !taken.some((t) => similar(t, q.q)));
    const out: QItem[] = [];
    const take = (pool: QItem[]) => {
      const byUnit = new Map<number, QItem[]>();
      for (const q of shuffle(pool.filter(fresh), rand)) byUnit.set(q.ch!, [...(byUnit.get(q.ch!) ?? []), q]);
      let order = shuffle([...byUnit.keys()], rand);
      while (out.length < n && order.length) {
        for (const u of order) {
          if (out.length >= n) break;
          const list = byUnit.get(u)!;
          const k = list.findIndex(fresh);
          if (k < 0) { list.length = 0; continue; }
          const q = list.splice(k, 1)[0];
          out.push(q);
          used.add(q.id);
          taken.push(q.q);
        }
        order = order.filter((u) => byUnit.get(u)!.length);
      }
    };
    take(poolOf(cat, base, kind, units));
    // Federal (strict units): a question that looks like one already in the paper is better than one from another unit
    if (out.length < n && pattern.strict_units) { loose = true; take(poolOf(cat, base, kind, units)); loose = false; }
    if (out.length < n) take(poolOf(cat, base, kind, only ?? live));
    if (out.length < n && only && !pattern.strict_units) take(poolOf(cat, base, kind, live));
    return out;
  };

  // Federal English: the stanza to paraphrase and the stanza with questions never come from the same poem
  const fPoems = new Set<string>();
  for (const sec of pattern.sections) {
    if (sec.type !== "task") continue;
    const t = sec as TaskSection;
    const slots: Slot[] = [];
    let poemTitle: string | undefined;
    for (const g of t.pick) {
      const units = unitsFor(g.units, only);
      // a poem's summary and the stanza to explain come from different poems
      const fp = ["fstanza", "fpoemq", "upoemq", "ughazq", "unazm", "ughazal"].includes(g.kind);
      const got = pickN(t.base, g.kind, units, g.n, (q) => (!!poemTitle && q.title === poemTitle) || (fp && !!q.title && fPoems.has(q.title)));
      if (g.kind === "poem" || g.kind === "stanza") poemTitle = got[0]?.title ?? poemTitle;
      if (fp) got.forEach((q) => q.title && fPoems.add(q.title));
      for (let i = 0; i < g.n; i++) {
        const q = got[i];
        // a test on chosen units only (Federal): a place with no question left in those units is dropped, the paper gets shorter
        if (!q && only && pattern.strict_units) continue;
        slots.push({ key: `${t.id}-${slots.length + 1}`, type: t.base, ch: q?.ch ?? units[0] ?? 0, kind: g.kind, units, marks: t.marks_each, pick: q?.id ?? null });
        if (!q) warnings.push(`${t.label} ${t.title}: not enough questions in the bank.`);
      }
    }
    let alt: PaperSection["alt"];
    if (t.alt) {
      const units = unitsFor(t.alt.units, only);
      const q = pickN(t.base, t.alt.kind, units, 1)[0];
      alt = { title: t.alt.title, slot: { key: `${t.id}-alt`, type: t.base, ch: q?.ch ?? 0, kind: t.alt.kind, units, marks: 0, pick: q?.id ?? null } };
    }
    if (!slots.length && only && pattern.strict_units) continue;
    sections.push({
      id: t.id, label: t.label, part: t.part, type: t.base, style: t.style, title: t.title, instruction: "",
      given: slots.length, attempt: Math.min(t.attempt, slots.length || t.attempt), marksEach: t.marks_each, slots,
      num0: t.base === "mcq" ? mcqNo : undefined, alt, head: t.head,
    });
    if (t.base === "mcq") mcqNo += slots.length;
  }
  const totalMarks = sections.reduce((n, s) => n + s.attempt * s.marksEach, 0) - choiceExtra(pattern, sections);
  return {
    seed, mode: only ? "chapter" : "board", subject: pattern.subject, cls: pattern.class,
    chapters: only ?? live.filter((u) => u > 0),
    sections, totalMarks, time: pattern.time, warnings: [...new Set(warnings)], layout: "lang",
    ...(pattern.print_lang ? { printLang: pattern.print_lang } : {}),
  };
}

/** Another unused question of the same kind, from the slot's units (or anywhere in the syllabus when those run out). */
export function swapLang(paper: Paper, cat: Catalog, pattern: BoardPattern, slotKey: string, rand: () => number = Math.random): { paper: Paper; swapped: boolean } {
  const used = new Set<string>();
  paper.sections.forEach((s) => { s.slots.forEach((sl) => sl.pick && used.add(sl.pick)); if (s.alt?.slot.pick) used.add(s.alt.slot.pick); });
  let swapped = false;
  // the poem summary and the stanza stay from different poems
  const sec = paper.sections.find((s) => s.slots.some((sl) => sl.key === slotKey));
  const otherTitles = new Set((sec?.slots ?? []).filter((sl) => sl.key !== slotKey && sl.pick).map((sl) => cat.byId.get(sl.pick!)?.title).filter(Boolean));
  const next = (sl: Slot): Slot => {
    if (sl.key !== slotKey || !sl.kind) return sl;
    const ok = (q: QItem) => !used.has(q.id) && !(q.title && otherTitles.has(q.title));
    let c = poolOf(cat, sl.type as "mcq" | "short", sl.kind, sl.units ?? []).filter(ok);
    if (!c.length) c = poolOf(cat, sl.type as "mcq" | "short", sl.kind, liveUnits(pattern)).filter(ok);
    if (!c.length) return sl;
    swapped = true;
    const q = c[Math.floor(rand() * c.length)];
    return { ...sl, pick: q.id, ch: q.ch ?? sl.ch };
  };
  const sections = paper.sections.map((s) => ({ ...s, slots: s.slots.map(next), alt: s.alt ? { ...s.alt, slot: next(s.alt.slot) } : undefined }));
  return { paper: { ...paper, sections }, swapped };
}

/** All the questions the teacher can choose from for one slot of a task paper: same kind, same unit(s) as the
 * slot (so a letter slot lists every letter, an essay slot every essay, from the Grammar & Composition book). */
export function langSlotChoices(cat: Catalog, paper: Paper, slotKey: string): QItem[] {
  for (const s of paper.sections) {
    const sl = s.slots.find((x) => x.key === slotKey) ?? (s.alt?.slot.key === slotKey ? s.alt.slot : undefined);
    if (sl && sl.kind) {
      // Offer a chooser for every written question (short-base): lesson questions, letters, essays, poem summaries,
      // passages, Urdu paragraphs, and also the grammar-book items (change the voice, translate sentences, pairs,
      // narration, etc.). MCQs keep Swap only. The modal (not an inline dropdown) means no row is squeezed.
      if (sl.type !== "short") return [];
      // leave out questions already used elsewhere in the paper, so choosing one can't create a duplicate
      const used = new Set<string>();
      paper.sections.forEach((x) => { x.slots.forEach((y) => y.pick && y.key !== slotKey && used.add(y.pick)); if (x.alt?.slot.pick && x.alt.slot.key !== slotKey) used.add(x.alt.slot.pick); });
      const got = poolOf(cat, "short", sl.kind, sl.units?.length ? sl.units : []).filter((q) => !used.has(q.id));
      return got.length ? got : (sl.pick ? [cat.byId.get(sl.pick)!].filter(Boolean) : []);
    }
  }
  return [];
}

/** Put a specific question the teacher chose into a slot of a task paper. */
export function chooseLang(paper: Paper, cat: Catalog, slotKey: string, qId: string): Paper {
  const set = (sl: Slot): Slot => (sl.key === slotKey ? { ...sl, pick: qId, ch: cat.byId.get(qId)?.ch ?? sl.ch } : sl);
  const sections = paper.sections.map((s) => ({ ...s, slots: s.slots.map(set), alt: s.alt ? { ...s.alt, slot: set(s.alt.slot) } : undefined }));
  return { ...paper, sections };
}

// ---------- Make your own paper (task subjects): the teacher's picks, grouped by kind of question

/** Heading of a group of one kind of question in a paper the teacher builds; "choice" = attempt one of them. */
const KIND_TITLE: Record<string, { t: string; choice?: boolean }> = {
  // Federal Board Computer Science: straight and situation-based MCQs, short (SRQ) and extended (ERQ) response questions
  obj: { t: "Choose the correct option." }, obj_s: { t: "Read the situation and choose the correct option." },
  srq: { t: "Answer the following short response questions." }, erq: { t: "Answer the following extended response questions." },
  // Federal Board English (curriculum-based: unseen passage, unseen poetry, grammar)
  fmcq: { t: "Choose the correct option." }, fpassage: { t: "Read the following passage carefully and answer the questions given at the end." },
  fstanza: { t: "Paraphrase any ONE of the following stanzas.", choice: true }, fpoemq: { t: "Read the stanza and answer the questions given at the end.", choice: true },
  ftrans: { t: "Fill the blanks using appropriate transitional devices given in the bar." }, fsent: { t: "Do as directed in the brackets." },
  fiction: { t: "Answer the following question on the elements of fiction (90-120 words).", choice: true },
  edit: { t: "Rewrite the following paragraph after correcting the errors." },
  fprep: { t: "Fill in the blanks using the prepositions / prepositional phrases given in the bar." },
  fverb: { t: "Choose the correct form of the verb given in brackets." },
  wordform: { t: "Complete the paragraph by changing the words in brackets into the correct form." },
  drama: { t: "Answer the following question on drama / short story.", choice: true },
  fidiom: { t: "Choose the correct meaning of the following idioms." },
  fnarr: { t: "Change the narration of the following paragraph." },
  fmodal: { t: "Fill in the blanks with suitable modal auxiliaries." }, fadverb: { t: "Rewrite the sentences using suitable adverbs." },
  fconj: { t: "Fill in the blanks using suitable conjunctions from the bar." }, narrative: { t: "Write a narrative.", choice: true },
  report: { t: "Write a report.", choice: true },
  // Federal Board Tarjuma-tul-Quran
  tmcq: { t: "درست جواب کا انتخاب کیجیے۔" }, tsq: { t: "مختصر جوابات لکھیں۔" }, tlafz: { t: "قرآنی الفاظ کے معانی لکھیں۔" },
  tayat: { t: "آیات کا ترجمہ اور مختصر وضاحت لکھیں۔" }, terq: { t: "تفصیلی جواب لکھیں۔", choice: true },
  // Federal Board Islamiyat
  imcq: { t: "درست جواب کا انتخاب کیجیے۔" }, isrq: { t: "مختصر جوابات تحریر کیجیے۔" },
  ierq: { t: "تفصیلی جواب تحریر کیجیے۔", choice: true }, iquran: { t: "آیت / حدیث کا ترجمہ اور تشریح کیجیے۔", choice: true }, ihadith: { t: "حدیثِ مبارکہ پڑھ کر سوالات کے جوابات دیں۔" },
  // Federal Board Urdu (SLO-based: unseen prose and verses)
  umcq: { t: "درست جواب کا انتخاب کیجیے۔" }, upassage: { t: "درج ذیل عبارت کو غور سے پڑھیں اور سوالات کے جوابات لکھیں۔" },
  upoemq: { t: "درج ذیل اشعار کو غور سے پڑھیں اور سوالات کے جوابات لکھیے۔" }, ughazq: { t: "درج ذیل غزلیہ اشعار پڑھ کر سوالات کے جوابات لکھیے۔" },
  urapat: { t: "رپورٹ لکھیے۔", choice: true }, ugram: { t: "درج ذیل اجزا کے جوابات لکھیں۔" },
  // BBISE Quetta 9 and 11 (Dec 2026 model papers)
  lmcq: { t: "Choose the correct option." }, lsq: { t: "Answer the following questions briefly." }, gsq: { t: "Answer the following questions." },
  tourdu: { t: "Translate the sentences into Urdu.", choice: true }, toenglish: { t: "Translate the sentences into English.", choice: true },
  review: { t: "Write a critical review.", choice: true }, precis: { t: "Write a précis and suggest a title.", choice: true },
  rpara: { t: "Write a reflective paragraph.", choice: true }, femail: { t: "Write a formal email.", choice: true },
  // Sindh XII (BIEK 2026)
  pstatement: { t: "Write a personal statement.", choice: true },
  errcorr: { t: "Correct the errors in the paragraph and rewrite it.", choice: true },
  ukhulasa: { t: "عبارت کا خلاصہ لکھیے اور عنوان تجویز کیجیے۔", choice: true }, uistilah: { t: "درج ذیل ادبی اصطلاح کی وضاحت کیجیے۔", choice: true },
  khaka: { t: "خاکہ لکھیے۔", choice: true }, ulmcq: { t: "درست جواب کا انتخاب کیجیے۔" }, ulsq: { t: "درج ذیل سوالات کے مختصر جوابات لکھیے۔" },
  unasr: { t: "کسی ایک عبارت کی تشریح کریں۔", choice: true }, unazm: { t: "کسی ایک نظمیہ جز کی تشریح کریں۔", choice: true },
  ughazal: { t: "کسی ایک غزلیہ جز کی تشریح کیجیے۔", choice: true },
  umazmoon: { t: "مضمون تحریر کریں۔", choice: true }, email: { t: "ای میل لکھیے۔", choice: true },
  // English
  verb: { t: "Choose the correct form of verb." }, spelling: { t: "Choose the word with correct spelling." },
  meaning: { t: "Choose the correct meaning of the underlined word." }, grammar: { t: "Choose the correct option according to grammar." },
  qa: { t: "Answer the following questions." }, play: { t: "Answer the following questions from the play." },
  para: { t: "Translate the following paragraph(s) into Urdu, or rewrite them in simple English." },
  poem: { t: "Write the summary of the poem.", choice: true }, stanza: { t: "Paraphrase the following lines with reference to the context.", choice: true },
  rtc: { t: "Explain the following lines with reference to the context." }, punct: { t: "Punctuate the following lines." },
  cmcq: { t: "Choose the correct answer." }, application: { t: "Write an application.", choice: true },
  word: { t: "Use the following words / phrases / idioms in your sentences." },
  letter: { t: "Write a letter.", choice: true }, story: { t: "Write a story.", choice: true }, dialogue: { t: "Write a dialogue.", choice: true },
  cv: { t: "Write a covering letter along with your CV in response to the following advertisement." },
  passage: { t: "Read the following passage carefully and answer the questions given at the end." },
  urdu: { t: "Translate the following sentences into English." }, essay10: { t: "Write TEN sentences about:", choice: true },
  voice: { t: "Change the voice of the following." },
  narration: { t: "Change the following sentences into indirect form." }, pair: { t: "Use the following pairs of words in your own sentences." },
  essay: { t: "Write an essay.", choice: true }, paragraph: { t: "Write a paragraph.", choice: true },
  urdu_para: { t: "Translate the following paragraph into English." },
  opposite: { t: "Choose the correct antonym of the underlined word." }, prep: { t: "Choose the correct preposition for the blank." },
  correct: { t: "Choose the correct sentence." }, crit: { t: "Write a critical appreciation of the poem.", choice: true },
  idiom_e: { t: "Use the following idioms in sentences of your own." }, phrasal: { t: "Use the following phrasal verbs in sentences of your own." },
  // Urdu
  mcq_n: { t: "درست جواب کا انتخاب کیجیے۔" }, mcq_p: { t: "درست جواب کا انتخاب کیجیے۔" }, mcq_g: { t: "درست جواب کا انتخاب کیجیے۔" },
  gender: { t: "درست جواب کا انتخاب کیجیے۔" }, number: { t: "درست جواب کا انتخاب کیجیے۔" }, synonym: { t: "درست جواب کا انتخاب کیجیے۔" },
  antonym: { t: "درست جواب کا انتخاب کیجیے۔" }, idiom: { t: "درست جواب کا انتخاب کیجیے۔" },
  sher: { t: "درج ذیل اشعار کی تشریح کیجیے۔ نظم / غزل کا عنوان اور شاعر کا نام بھی لکھیے۔" },
  sq: { t: "درج ذیل سوالات کے مختصر جوابات تحریر کیجیے۔" },
  khulasa: { t: "سبق کا خلاصہ تحریر کیجیے۔", choice: true }, markazi: { t: "نظم کا مرکزی خیال تحریر کیجیے۔", choice: true },
  khulasa_nazm: { t: "نظم کا خلاصہ تحریر کیجیے۔", choice: true },
  app: { t: "درخواست لکھیے۔", choice: true }, khat: { t: "خط لکھیے۔", choice: true }, kahani: { t: "کہانی لکھیے۔", choice: true }, mukalma: { t: "مکالمہ لکھیے۔", choice: true },
  durusti: { t: "درج ذیل جملوں کی درستی کیجیے۔" }, misal: { t: "درج ذیل ضرب الامثال مکمل کیجیے۔" },
  zu_mani: { t: "درست جواب کا انتخاب کیجیے۔" }, talaffuz: { t: "درست جواب کا انتخاب کیجیے۔" }, tashbih: { t: "درست جواب کا انتخاب کیجیے۔" },
  sarf: { t: "درست جواب کا انتخاب کیجیے۔" },
  bayan: { t: "درست جواب کا انتخاب کیجیے۔" }, istilah: { t: "درست جواب کا انتخاب کیجیے۔" },
  sher_g: { t: "درج ذیل اشعار کی تشریح کیجیے۔ شاعر کا نام بھی لکھیے۔" },
  mutabqat: { t: "درست جواب کا انتخاب کیجیے۔" }, harf: { t: "درست جواب کا انتخاب کیجیے۔" },
  ramooz: { t: "درست جواب کا انتخاب کیجیے۔" }, imdadi: { t: "درست جواب کا انتخاب کیجیے۔" },
  aapbeeti: { t: "آپ بیتی تحریر کیجیے۔", choice: true },
  roodad: { t: "روداد لکھیے۔", choice: true }, roznamcha: { t: "روزنامچہ لکھیے۔", choice: true },
  darkhwast: { t: "درخواست لکھیے۔", choice: true }, raseed: { t: "رسید لکھیے۔", choice: true },
  talkhees: { t: "درج ذیل عبارت کی تلخیص کیجیے اور مناسب عنوان تجویز کیجیے۔" },
  mazmoon: { t: "درج ذیل عنوانات میں سے کسی ایک پر مضمون لکھیے۔", choice: true },
  tafheem: { t: "درج ذیل عبارت کو غور سے پڑھیے اور آخر میں دیے گئے سوالات کے مختصر جوابات تحریر کیجیے۔" },
  // Islamiat
  mcq: { t: "درست جواب کا انتخاب کیجیے۔" }, husna: { t: "درج ذیل اسمائے حسنیٰ کا ترجمہ کیجیے۔" },
  hadith: { t: "درج ذیل احادیثِ مبارکہ کا اردو ترجمہ کیجیے۔" },
  shakhs_a: { t: "درج ذیل شخصیات پر مختصر نوٹ لکھیں۔" }, shakhs_b: { t: "درج ذیل شخصیات پر مختصر نوٹ لکھیں۔" },
  shakhs_c: { t: "درج ذیل شخصیات پر مختصر نوٹ لکھیں۔" }, shakhs_d: { t: "درج ذیل شخصیات پر مختصر نوٹ لکھیں۔" },
  long: { t: "درج ذیل سوالات کے تفصیلی جواب دیجیے۔" },
  // Tarjuma-tul-Quran
  phrase: { t: "درج ذیل کا بامحاورہ ترجمہ لکھیے۔" }, ayat: { t: "درج ذیل آیات کا بامحاورہ ترجمہ لکھیے۔" },
  note: { t: "درج ذیل موضوع پر نوٹ لکھیں۔", choice: true },
};
const PERSON = new Set(["shakhs_a", "shakhs_b", "shakhs_c", "shakhs_d"]);

/** Short name of a kind of question, for the question picker. */
export function kindLabel(pattern: BoardPattern, kind?: string): string | undefined {
  if (!kind) return undefined;
  const t = KIND_TITLE[kind]?.t;
  const sec = pattern.sections.find((s) => s.type === "task" && (s as TaskSection).pick.some((g) => g.kind === kind)) as TaskSection | undefined;
  return sec ? `${sec.label.replace(/\s+/g, " ").trim()} ${(sec.title || t || "").slice(0, 60)}` : t;
}

const UR_DIGITS = "۰۱۲۳۴۵۶۷۸۹";
const urNum = (n: number) => String(n).replace(/\d/g, (d) => UR_DIGITS[Number(d)]);

/** A paper of the teacher's picks: one task per kind of question, in the order the board pattern uses them. */
/** Tarjuma-tul-Quran: kinds the board asks as long questions (5 marks or more: ayat and notes in Punjab, ERQs in Federal).
 * The picker shows them under their own Long tab; they stay short-base items in the bank and the paper. */
export function longKinds(pattern: BoardPattern): Set<string> {
  if (pattern.subject !== "tarjuma") return new Set();
  const tasks = pattern.sections.filter((s) => s.type === "task") as TaskSection[];
  return new Set(tasks.filter((t) => t.base === "short" && t.marks_each >= 5).flatMap((t) => t.pick.map((g) => g.kind)));
}

export function buildLangCustom(pattern: BoardPattern, cat: Catalog, picks: { mcq: string[]; short: string[] }, seed: number): Paper {
  const ur = pattern.print_lang === "ur";
  const tasks = pattern.sections.filter((s) => s.type === "task") as TaskSection[];
  const order = new Map<string, number>();
  tasks.forEach((t, i) => t.pick.forEach((g) => { if (!order.has(g.kind)) order.set(g.kind, i); }));
  const info = (kind: string, ch?: number | null) =>
    // a kind asked in several choice questions (Federal ERQs) goes to the question whose units hold the item
    (ch != null ? tasks.find((t) => t.style === "or" && t.pick.some((g) => g.kind === kind && g.units.includes(ch))) : undefined) ??
    tasks.find((t) => t.pick.some((g) => g.kind === kind));
  const group = (base: "mcq" | "short", ids: string[]) => {
    const by = new Map<string, QItem[]>();
    for (const id of ids) {
      const q = cat.byId.get(id);
      if (!q) continue;
      // kinds the board offers as choices of one question (letter OR story OR dialogue) stay together
      const kd = PERSON.has(q.kind ?? "") ? "shakhs_a" : q.kind ?? base;
      const ts = info(kd, q.ch);
      const k = ts && (ts.style === "or" || ts.style === "passage") && ts.pick.length > 1 ? `@${ts.id}` : kd;
      by.set(k, [...(by.get(k) ?? []), q]);
    }
    const rank = (k: string) => (k.startsWith("@") ? tasks.findIndex((t) => t.id === k.slice(1)) : order.get(k) ?? 99);
    return [...by.entries()].sort((a, b) => rank(a[0]) - rank(b[0]));
  };
  const sections: PaperSection[] = [];
  let n = 1, mcqNo = 0;
  for (const [base, ids] of [["mcq", picks.mcq], ["short", picks.short]] as const) {
    for (const [key, qs] of group(base, ids)) {
      const kinds = [...new Set(qs.map((q) => q.kind ?? base))];
      const kind = kinds[0];
      const t = key.startsWith("@") ? tasks.find((x) => x.id === key.slice(1)) : info(kind);
      const kt = kinds.length > 1 ? { t: ur ? "درج ذیل میں سے لکھیے۔" : "Attempt the following.", choice: true } : KIND_TITLE[kind] ?? { t: t?.title ?? "" };
      const choice = !!kt.choice && qs.length > 1;
      const style = base === "mcq" ? "mcq" : t?.style === "or" || t?.style === "passage" ? (choice ? "or" : "list") : (t?.style ?? "list");
      const marksEach = t?.marks_each ?? (base === "mcq" ? 1 : 2);
      // attempt as many as the board's share for this question (English Q2: 3 of 5), at least one
      const attempt = choice ? 1 : t && t.attempt < t.given ? Math.max(1, Math.min(qs.length, Math.round((qs.length * t.attempt) / t.given))) : qs.length;
      const label = base === "mcq" && sections.some((s) => s.type === "mcq") ? "" : ur ? `سوال نمبر ${urNum(n++)}:` : `${n++}.`;
      const title = choice ? (ur ? `${kt.t} (کوئی ایک)\u200F` : `${kt.t} (Any ONE)`)
        : attempt < qs.length ? (ur ? `${kt.t} (کوئی سے ${urNum(attempt)})\u200F` : `${kt.t} (Attempt any ${attempt})`) : kt.t;
      sections.push({
        id: `C${sections.length + 1}`, label, part: base === "mcq" ? "objective" : "subjective", type: base, style, title, instruction: "",
        given: qs.length, attempt, marksEach,
        slots: qs.map((q, i) => ({ key: `C${sections.length + 1}-${i + 1}`, type: base, ch: q.ch ?? 0, kind: q.kind, units: [q.ch ?? 0], marks: marksEach, pick: q.id })),
        num0: base === "mcq" ? mcqNo : undefined,
      });
      if (base === "mcq") mcqNo += qs.length;
    }
  }
  return {
    seed, mode: "chapter", subject: pattern.subject, cls: pattern.class, chapters: [...new Set(sections.flatMap((s) => s.slots.map((x) => x.ch)))].sort((a, b) => a - b),
    sections, totalMarks: sections.reduce((k, s) => k + s.attempt * s.marksEach, 0), time: pattern.time, warnings: [], layout: "lang",
    ...(pattern.print_lang ? { printLang: pattern.print_lang } : {}),
  };
}

// ---------- old board papers of task subjects

/** An old paper printed as it was set, in the task layout of its pattern. */
export function langOldPaper(pattern: BoardPattern, op: OldPaper): Paper {
  const tasks = pattern.sections.filter((s) => s.type === "task") as TaskSection[];
  const sections: PaperSection[] = [];
  let mcqNo = 0;
  for (const t of tasks) {
    const its = op.items.filter((i) => i.task === t.id);
    if (!its.length) continue;
    const slots: Slot[] = its.map((i) => ({ key: i.id, type: t.base, ch: i.ch ?? 0, kind: i.kind, units: t.pick.flatMap((g) => (g.kind === i.kind ? g.units : [])), marks: t.marks_each, pick: i.id }));
    const altIt = op.items.find((i) => i.task === `${t.id}alt`);
    sections.push({
      id: t.id, label: t.label, part: t.part, type: t.base, style: t.style, title: t.title, instruction: "",
      given: slots.length, attempt: Math.min(t.attempt, slots.length), marksEach: t.marks_each, slots,
      num0: t.base === "mcq" ? mcqNo : undefined, head: t.head,
      alt: t.alt && altIt ? { title: t.alt.title, slot: { key: altIt.id, type: t.base, ch: 0, kind: altIt.kind, units: t.alt.units, marks: 0, pick: altIt.id } } : undefined,
    });
    if (t.base === "mcq") mcqNo += slots.length;
  }
  return {
    seed: 1, mode: "board", subject: pattern.subject, cls: pattern.class, chapters: [], sections,
    totalMarks: sections.reduce((n, s) => n + s.attempt * s.marksEach, 0), time: pattern.time, warnings: [], layout: "lang",
    ...(pattern.print_lang ? { printLang: pattern.print_lang } : {}),
  };
}

/** Remix an old paper: same tasks, same unit in each place, every question replaced by another of the same kind (2027 syllabus). */
export function langRemix(pattern: BoardPattern, cat: Catalog, op: OldPaper, seed: number): Paper {
  const base = langOldPaper(pattern, op);
  const rand = rng(seed);
  const live = liveUnits(pattern);
  const used = new Set<string>(op.items.map((i) => i.id));
  const taken: string[] = [];
  const pick = (sl: Slot): Slot => {
    const old = cat.byId.get(sl.pick ?? "");
    const fresh = (q: QItem) => !used.has(q.id) && !taken.some((t) => similar(t, q.q)) && !(old && similar(old.q, q.q));
    const tries = [[sl.ch], sl.units?.length ? sl.units : [], live].map((u) => u.filter((x) => live.includes(x)));
    for (const units of tries) {
      const pool = shuffle(poolOf(cat, sl.type as "mcq" | "short", sl.kind ?? "", units).filter(fresh), rand);
      if (pool.length) {
        used.add(pool[0].id);
        taken.push(pool[0].q);
        return { ...sl, key: `R-${sl.key}`, ch: pool[0].ch ?? sl.ch, units: units, pick: pool[0].id };
      }
    }
    return { ...sl, key: `R-${sl.key}`, units: live };
  };
  const sections = base.sections.map((s) => ({ ...s, slots: s.slots.map(pick), alt: s.alt ? { ...s.alt, slot: pick(s.alt.slot) } : undefined }));
  const warnings = sections.some((s) => s.slots.some((x) => x.pick && cat.byId.get(x.pick)?.source === "board" && op.items.some((i) => i.id === x.pick))) ? ["Some places kept the old question: nothing else of that kind in the bank."] : [];
  return { ...base, seed, sections, totalMarks: sections.reduce((n, s) => n + s.attempt * s.marksEach, 0), warnings };
}
