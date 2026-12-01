// Urdu wording for the printed paper: headings, instructions and labels.
// Question text in Urdu comes from src/data/urdu/*.json (English text -> Urdu text).
// In Urdu text, ⟨ ⟩ marks a formula or English term that must read left-to-right.

export const UR_LETTERS = ["الف", "ب", "ج", "د"];

const UR_SUBJECT: Record<string, string> = {
  Physics: "طبیعیات",
  Chemistry: "کیمیا",
  Biology: "حیاتیات",
  Mathematics: "ریاضی",
  "Computer Science & Entrepreneurship": "کمپیوٹر سائنس اینڈ انٹرپرینیورشپ",
  English: "انگریزی",
  Urdu: "اردو",
  Islamiat: "اسلامیات (لازمی)",
  "Tarjuma-tul-Quran": "ترجمۃ القرآن المجید",
  "Pakistan Studies": "مطالعۂ پاکستان",
};
const UR_CLASS: Record<number, string> = { 9: "نہم", 10: "دہم", 11: "گیارہویں", 12: "بارہویں" };

export const urSubject = (label: string) => UR_SUBJECT[label] ?? label;
export const urClass = (cls: number) => `جماعت ${UR_CLASS[cls] ?? cls}`;

export function urMinutes(min: number): string {
  const h = Math.floor(min / 60), m = min % 60;
  if (!h) return `${m} منٹ`;
  if (!m) return `${h} گھنٹے`;
  return `${h} گھنٹے ${m} منٹ`;
}

export const UR = {
  class: "جماعت",
  subject: "مضمون",
  total: "کل نمبر",
  date: "تاریخ",
  name: "نام",
  roll: "رول نمبر",
  section: "سیکشن",
  objective: "معروضی حصہ",
  subjective: "انشائی حصہ",
  time: "وقت",
  marks: "نمبر",
  note: "درست جواب کے گرد دائرہ لگائیں۔ کاٹ کر یا دوبارہ لکھا گیا جواب قبول نہیں ہوگا۔",
  mcqTitle: "درست جواب کا انتخاب کریں۔",
  sectionI: "حصہ اول",
  sectionII: "حصہ دوم",
  paper: "پرچہ",
  set: ["الف", "ب", "ج", "د"],
};

export const urShortTitle = (n: number) => `کوئی سے ${n} سوالات کے مختصر جوابات لکھیں۔`;
export const urLongOneTitle = (n: number) => `درج ذیل میں سے کوئی سے ${n} سوالات کے تفصیلی جوابات دیں۔`;
export const longOneTitle = (n: number) => `Write detailed answers to any ${n} questions.`;
/** Number of long questions to attempt, read from an instruction such as "Attempt any 3 of 5". */
export const longAttemptOf = (note: string, fallback: number) => Number(/any (\d+)/.exec(note)?.[1] ?? fallback);

/** Urdu for the long-question rule, e.g. "Attempt any 2 of 3". */
export function urLongNote(en: string): string {
  const c = en.match(/^attempt any (\d+) questions?; question (\d+) is compulsory\.?$/i);
  if (c) return `کوئی سے ${c[1]} سوالات حل کریں؛ سوال نمبر ${c[2]} لازمی ہے`;
  return en
    .split("; ")
    .map((part) => {
      let m = part.match(/^attempt any (\d+) of questions (\d+)–(\d+)$/i);
      if (m) return `سوال ${m[2]} تا ${m[3]} میں سے کوئی سے ${m[1]} حل کریں`;
      m = part.match(/^attempt any (\d+) (?:of (\d+)|questions?)\.?$/i);
      if (m) return m[2] ? `${m[2]} میں سے کوئی سے ${m[1]} سوالات حل کریں` : `کوئی سے ${m[1]} سوالات حل کریں`;
      return part;
    })
    .join("؛ ");
}

/** True when a string has English words that need translating (numbers and formulas do not). */
export const needsUrdu = (s: string) => {
  const t = s.replace(/\b(sin|cos|tan|cot|sec|cosec|log|ln|antilog|mod|LCM|HCF|cm|mm|km|kg|mol|min)\b/g, "");
  return /[A-Za-z]{3,}/.test(t) || /\b(is|an|of|to|in|on|if|or|at|by|as|be|it)\b/.test(t);
};

/** Split Urdu text into plain parts and ⟨left-to-right⟩ parts. */
export function splitLtr(s: string): { t: string; ltr: boolean }[] {
  const out: { t: string; ltr: boolean }[] = [];
  const re = /⟨([^⟩]*)⟩/g;
  let last = 0;
  for (let m = re.exec(s); m; m = re.exec(s)) {
    if (m.index > last) out.push({ t: s.slice(last, m.index), ltr: false });
    out.push({ t: m[1], ltr: true });
    last = m.index + m[0].length;
  }
  if (last < s.length) out.push({ t: s.slice(last), ltr: false });
  return out;
}

/** Urdu for an English string, if we have it. Strings without English words read the same in Urdu. */
export function makeUrdu(dict: Record<string, string>) {
  return (en: string | undefined): string | undefined => {
    if (!en) return undefined;
    const u = dict[en];
    if (u) return u;
    return needsUrdu(en) ? undefined : `⟨${en}⟩`;
  };
}
