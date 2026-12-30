"use client";
// School Timetable Maker — you fill the WHOLE-SCHOOL grid (classes × periods); the class-wise and
// teacher-wise sheets build themselves from it. Each box can hold more than one entry with a day
// range (e.g. Computer for days 1-3, Sports for 4-5). English / Urdu / Both. Saved in the browser.

import { useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { toUrdu } from "@/lib/urdu";

// Shared on-screen Urdu keyboard (for phones without an Urdu keyboard).
const UR_LETTERS = "ا آ ب پ ت ٹ ث ج چ ح خ د ڈ ذ ر ڑ ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن ں و ہ ھ ء ی ے ئ ؤ".split(" ");
const applyUrKey = (cur: string, ch: string) => (ch === "⌫" ? cur.slice(0, -1) : ch === "␣" ? cur + " " : ch === "✕" ? "" : cur + ch);
function UrduKbd({ tip, disabled, onKey }: { tip: ReactNode; disabled?: boolean; onKey: (ch: string) => void }) {
  const press = (ch: string) => (e: React.MouseEvent) => { e.preventDefault(); onKey(ch); };
  return (
    <div className="tt-urkbd">
      <div className="tt-urkbd-tip">{tip}</div>
      <div className="tt-urkbd-keys">
        {UR_LETTERS.map((k) => <button type="button" key={k} className="tt-urk" disabled={disabled} onMouseDown={press(k)}>{k}</button>)}
        <button type="button" className="tt-urk wide" disabled={disabled} onMouseDown={press("␣")}>space</button>
        <button type="button" className="tt-urk wide" disabled={disabled} onMouseDown={press("⌫")}>⌫</button>
        <button type="button" className="tt-urk wide" disabled={disabled} onMouseDown={press("✕")}>clear</button>
      </div>
    </div>
  );
}

type Lang = "en" | "ur" | "both";
type View = "school" | "class" | "teacher";
type Paper = "A4" | "Legal" | "Letter";
const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] as const;
type Day = (typeof DAYS)[number];

interface Period { id: string; start: string; end: string; isBreak: boolean }
interface Entry { subject: string; teacher: string; days: string }   // days = range text over selected days, e.g. "1-5", "1-3,5"
interface Klass { id: string; name: string; incharge: string; periods: Record<string, Entry[]> }
interface State {
  school: string; session: string; lang: Lang; paper: Paper; schoolUr: boolean; schoolUrText?: string; teacherUr: boolean;
  days: Day[]; periods: Period[]; classes: Klass[]; teachers: string[];
  tUr?: Record<string, string>;
  activeClass: string; view: View;
}

const SUBJECTS: { en: string; ur: string }[] = [
  { en: "English", ur: "انگریزی" }, { en: "Urdu", ur: "اردو" }, { en: "Mathematics", ur: "ریاضی" },
  { en: "General Science", ur: "جنرل سائنس" }, { en: "Physics", ur: "طبیعیات" }, { en: "Chemistry", ur: "کیمیا" },
  { en: "Biology", ur: "حیاتیات" }, { en: "Computer Science", ur: "کمپیوٹر سائنس" }, { en: "Islamiat", ur: "اسلامیات" },
  { en: "Pakistan Studies", ur: "مطالعہ پاکستان" }, { en: "Social Studies", ur: "مطالعہ معاشرت" },
  { en: "Tarjuma-tul-Quran", ur: "ترجمۃ القرآن" }, { en: "Nazra Quran", ur: "ناظرہ قرآن" }, { en: "Arabic", ur: "عربی" },
  { en: "History", ur: "تاریخ" }, { en: "Geography", ur: "جغرافیہ" }, { en: "Drawing / Art", ur: "ڈرائنگ" },
  { en: "Health & Physical Education", ur: "صحت و جسمانی تعلیم" }, { en: "Agriculture", ur: "زراعت" },
  { en: "Sports", ur: "کھیل" }, { en: "Daras-e-Quran", ur: "درسِ قرآن" }, { en: "Home Economics", ur: "ہوم اکنامکس" },
  { en: "Library", ur: "لائبریری" },
];

// Proper Urdu for known subjects (so "Computer" → کمپیوٹر, not a phonetic guess). Keys are lowercase.
const SUBJECT_UR: Record<string, string> = (() => {
  const m: Record<string, string> = {};
  for (const s of SUBJECTS) m[s.en.toLowerCase()] = s.ur;
  Object.assign(m, {
    computer: "کمپیوٹر", "computer science": "کمپیوٹر سائنس", "comp": "کمپیوٹر",
    math: "ریاضی", maths: "ریاضی", mathematics: "ریاضی",
    eng: "انگریزی", english: "انگریزی", urdu: "اردو",
    bio: "حیاتیات", biology: "حیاتیات", chem: "کیمیا", chemistry: "کیمیا",
    phy: "طبیعیات", physics: "طبیعیات", science: "سائنس", "g. science": "جنرل سائنس", "gen science": "جنرل سائنس",
    islamiat: "اسلامیات", islamiyat: "اسلامیات", isl: "اسلامیات", "islamic studies": "اسلامیات",
    "pak studies": "مطالعہ پاکستان", "pakstudies": "مطالعہ پاکستان", "pak study": "مطالعہ پاکستان",
    "tarjuma": "ترجمۃ القرآن", "nazra": "ناظرہ قرآن", quran: "قرآن", "daras": "درسِ قرآن",
    sports: "کھیل", "p.e": "صحت و جسمانی تعلیم", pe: "صحت و جسمانی تعلیم", drawing: "ڈرائنگ", art: "ڈرائنگ",
    agriculture: "زراعت", agri: "زراعت", arabic: "عربی", history: "تاریخ", geography: "جغرافیہ",
    "social studies": "مطالعہ معاشرت", library: "لائبریری",
  });
  return m;
})();

const DAY_LABEL: Record<"en" | "ur", Record<Day, string>> = {
  en: { Mon: "Monday", Tue: "Tuesday", Wed: "Wednesday", Thu: "Thursday", Fri: "Friday", Sat: "Saturday", Sun: "Sunday" },
  ur: { Mon: "پیر", Tue: "منگل", Wed: "بدھ", Thu: "جمعرات", Fri: "جمعہ", Sat: "ہفتہ", Sun: "اتوار" },
};
const T = {
  period: { en: "Period", ur: "پیریڈ" }, break: { en: "Break", ur: "وقفہ" }, teacher: { en: "Teacher", ur: "استاد" },
  totalPeriods: { en: "Total periods", ur: "کل پیریڈ" }, total: { en: "Total", ur: "کل" },
  classTeacher: { en: "Class incharge", ur: "انچارج" }, principal: { en: "Principal", ur: "پرنسپل" },
  timetable: { en: "Timetable", ur: "ٹائم ٹیبل" }, session: { en: "Session", ur: "سیشن" }, class: { en: "Class", ur: "جماعت" },
} as const;
// Whether school / teacher names print in Urdu: always on an Urdu paper, never on an English paper,
// and on a Both paper only when its "in Urdu" box is ticked.
const urOn = (s: Pick<State, "lang" | "schoolUr" | "teacherUr">, k: "schoolUr" | "teacherUr") =>
  s.lang === "ur" || (s.lang === "both" && !!s[k]);
const lbl = (k: keyof typeof T, lang: Lang) => (lang === "both" ? `${T[k].en} / ${T[k].ur}` : T[k][lang === "ur" ? "ur" : "en"]);
const dayLbl = (d: Day, lang: Lang) => (lang === "both" ? `${DAY_LABEL.en[d]} / ${DAY_LABEL.ur[d]}` : DAY_LABEL[lang === "ur" ? "ur" : "en"][d]);
const fmt = (t: string) => { if (!t) return ""; const [h, m] = t.split(":").map(Number); const ap = h < 12 ? "AM" : "PM"; return `${h % 12 || 12}:${String(m).padStart(2, "0")} ${ap}`; };
// Time range with full AM/PM, e.g. "8:00–8:40 AM" or "11:50 AM – 12:30 PM".
const fmtRange = (s: string, e: string) => {
  if (!s || !e) return "";
  const pr = (t: string) => { const [h, m] = t.split(":").map(Number); return { hm: `${h % 12 || 12}:${String(m).padStart(2, "0")}`, ap: h < 12 ? "AM" : "PM" }; };
  const a = pr(s), b = pr(e);
  return a.ap === b.ap ? `${a.hm}–${b.hm} ${b.ap}` : `${a.hm} ${a.ap} – ${b.hm} ${b.ap}`;
};
const uid = () => Math.random().toString(36).slice(2, 9);
const periodLabel = (periods: Period[], p: Period, lang: Lang) =>
  p.isBreak ? lbl("break", lang) : `${lbl("period", lang)} ${periods.filter((x) => !x.isBreak).indexOf(p) + 1}`;

function dayRangeStr(days: number[]) {
  const s = [...new Set(days)].sort((a, b) => a - b);
  if (!s.length) return "";
  const parts: string[] = []; let a = s[0], prev = s[0];
  for (let i = 1; i <= s.length; i++) {
    if (i < s.length && s[i] === prev + 1) { prev = s[i]; continue; }
    parts.push(a === prev ? `${a}` : `${a}-${prev}`); a = s[i]; prev = s[i];
  }
  return parts.join(",");
}
function parseRange(str: string, n: number) {
  const out = new Set<number>();
  // Phone keypads often have no "-", so "1.5", "1 5", "1–5" and "1 to 5" also mean days 1 to 5.
  // Parts can be split with "," "/" or ";".
  for (const part of str.split(/[,/;،]/)) {
    const m = part.trim().match(/^(\d+)\s*(?:-|–|—|\.|_|~|:|to|\s)\s*(\d+)$/i);
    if (m) { let x = +m[1], y = +m[2]; if (x > y) [x, y] = [y, x]; for (let i = x; i <= y; i++) if (i >= 1 && i <= n) out.add(i); }
    else { const v = Number(part.trim()); if (Number.isInteger(v) && v >= 1 && v <= n) out.add(v); }
  }
  return [...out].sort((a, b) => a - b);
}

function genTimes(count: number, start: string, mins: number, breakAfter: number, breakMins: number): Period[] {
  const out: Period[] = []; let [h, m] = (start || "08:00").split(":").map(Number);
  const add = (n: number) => { m += n; h += Math.floor(m / 60); m %= 60; };
  const hhmm = () => `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;
  for (let i = 1; i <= count; i++) {
    const s = hhmm(); add(mins); out.push({ id: uid(), start: s, end: hhmm(), isBreak: false });
    if (breakAfter && i === breakAfter && breakMins) { const bs = hhmm(); add(breakMins); out.push({ id: uid(), start: bs, end: hhmm(), isBreak: true }); }
  }
  return out;
}

const DEFAULT_STATE = (): State => {
  const id = uid();
  return {
    school: "", session: "2026-27", lang: "en", paper: "A4", schoolUr: false, schoolUrText: "", teacherUr: false,
    days: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    periods: genTimes(8, "08:00", 40, 4, 30),
    classes: [{ id, name: "6th", incharge: "", periods: {} }],
    teachers: [], tUr: {}, activeClass: id, view: "school",
  };
};

const KEY = "pb_timetable_v2";

export function TimetableMaker() {
  const [st, setSt] = useState<State>(DEFAULT_STATE);
  const [loaded, setLoaded] = useState(false);
  useEffect(() => {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) {
        const s = JSON.parse(raw) as State;
        // Migrate older drafts where a cell's days were stored as a number array.
        for (const c of s.classes ?? []) for (const pid in c.periods ?? {}) for (const e of c.periods[pid])
          if (Array.isArray((e as { days: unknown }).days)) (e as { days: string }).days = dayRangeStr((e as unknown as { days: number[] }).days);
        if (s.periods?.length && s.classes?.length) {
          if (!s.classes.some((c) => c.id === s.activeClass)) s.activeClass = s.classes[0].id;
          setSt({ ...DEFAULT_STATE(), ...s });
        }
      }
    } catch { /* ignore */ }
    setLoaded(true);
  }, []);
  useEffect(() => { if (loaded) try { localStorage.setItem(KEY, JSON.stringify(st)); } catch { /* ignore */ } }, [st, loaded]);

  const N = st.days.length;
  // Transliterate English text to Urdu (leave text that is already Urdu/Arabic as-is).
  const toUr = (s: string) => (s && !/[\u0600-\u06FF]/.test(s) ? toUrdu(s) : s);
  // Class names: Urdu when the paper language is Urdu (phonetic).
  const dsp = (s: string) => (s && st.lang === "ur" ? toUr(s) : s);
  // Subjects: proper Urdu from the known list, else phonetic — when the paper is in Urdu.
  const dspSub = (s: string) => (s && st.lang === "ur" ? (SUBJECT_UR[s.trim().toLowerCase()] ?? toUr(s)) : s);
  // The paper language decides what prints. English: everything exactly as typed. Urdu: school and
  // teacher names in Urdu too. Both: the two "in Urdu" ticks choose (the only place they show).
  const schoolUrOn = urOn(st, "schoolUr");
  const teacherUrOn = urOn(st, "teacherUr");
  // Teacher names: Urdu when the paper is in Urdu, or "show in Urdu" is ticked on a Both paper.
  const teaUr = (s: string) => (st.tUr && st.tUr[s] ? st.tUr[s] : toUr(s));
  const dspT = (s: string) => (s && teacherUrOn ? teaUr(s) : s);
  const active = st.classes.find((c) => c.id === st.activeClass) ?? st.classes[0];
  const setActive = (patch: Partial<Klass>) => setSt((s) => ({ ...s, classes: s.classes.map((c) => (c.id === active.id ? { ...c, ...patch } : c)) }));
  const entriesOf = (c: Klass, pid: string) => c.periods[pid] ?? [];
  // Day indices for an entry; if the days box is blank or invalid, treat it as the whole week so the
  // entry still appears in the class-wise and teacher-wise sheets.
  const entryDays = (e: Entry) => { const d = parseRange(e.days, N); return d.length ? d : Array.from({ length: N }, (_, i) => i + 1); };

  const setEntry = (classId: string, pid: string, idx: number, patch: Partial<Entry>) =>
    setSt((s) => ({ ...s, classes: s.classes.map((c) => c.id !== classId ? c : { ...c, periods: { ...c.periods, [pid]: (c.periods[pid] ?? []).map((e, i) => i === idx ? { ...e, ...patch } : e) } }) }));
  const addEntry = (classId: string, pid: string) =>
    setSt((s) => ({ ...s, classes: s.classes.map((c) => c.id !== classId ? c : { ...c, periods: { ...c.periods, [pid]: [...(c.periods[pid] ?? []), { subject: "", teacher: "", days: `1-${s.days.length}` }] } }) }));
  const removeEntry = (classId: string, pid: string, idx: number) =>
    setSt((s) => ({ ...s, classes: s.classes.map((c) => c.id !== classId ? c : { ...c, periods: { ...c.periods, [pid]: (c.periods[pid] ?? []).filter((_, i) => i !== idx) } }) }));

  const teachPeriods = st.periods.filter((p) => !p.isBreak);
  const subjectOptions = useMemo(() => {
    const s = new Set<string>(); SUBJECTS.forEach((x) => { s.add(x.en); s.add(x.ur); });
    for (const c of st.classes) for (const pid in c.periods) for (const e of c.periods[pid]) if (e.subject.trim()) s.add(e.subject.trim());
    return [...s];
  }, [st.classes]);
  const teacherOptions = useMemo(() => {
    const s = new Set<string>(); (st.teachers ?? []).forEach((t) => { if (t.trim()) s.add(t.trim()); });
    for (const c of st.classes) for (const pid in c.periods) for (const e of c.periods[pid]) if (e.teacher.trim()) s.add(e.teacher.trim());
    return [...s].sort();
  }, [st.classes, st.teachers]);
  const [newTeacher, setNewTeacher] = useState("");
  const [focusTea, setFocusTea] = useState<string | null>(null);
  const [showUrKbd, setShowUrKbd] = useState(false);
  const [showUrKbdS, setShowUrKbdS] = useState(false);
  const curSchoolUr = () => (st.schoolUrText !== undefined && st.schoolUrText !== "" ? st.schoolUrText : toUr(st.school));
  const typeSchoolUr = (ch: string) => setSt((s) => ({ ...s, schoolUrText: applyUrKey(s.schoolUrText !== undefined && s.schoolUrText !== "" ? s.schoolUrText : toUr(s.school), ch) }));
  const curTeaUr = (t: string) => (st.tUr && st.tUr[t] !== undefined ? st.tUr[t] : toUr(t));
  const typeUr = (ch: string) => {
    if (!focusTea) return;
    setSt((s) => {
      const cur = s.tUr && s.tUr[focusTea] !== undefined ? s.tUr[focusTea] : toUr(focusTea);
      const nv = ch === "⌫" ? cur.slice(0, -1) : ch === "␣" ? cur + " " : ch === "✕" ? "" : cur + ch;
      return { ...s, tUr: { ...(s.tUr ?? {}), [focusTea]: nv } };
    });
  };
  // A teacher typed straight into a timetable box joins the teachers list (so it can get an Urdu name).
  const registerTeacher = (name: string) => {
    const t = name.trim();
    if (!t || (st.teachers ?? []).some((x) => x.toLowerCase() === t.toLowerCase())) return;
    setSt((s) => {
      if ((s.teachers ?? []).some((x) => x.toLowerCase() === t.toLowerCase())) return s;
      const tUr = { ...(s.tUr ?? {}) };
      if (urOn(s, "teacherUr") && !/[\u0600-\u06FF]/.test(t)) tUr[t] = toUr(t);
      return { ...s, teachers: [...(s.teachers ?? []), t], tUr };
    });
  };
  const addTeacher = () => {
    const t = newTeacher.trim();
    if (t && !(st.teachers ?? []).some((x) => x.toLowerCase() === t.toLowerCase())) {
      setSt((s) => {
        const tUr = { ...(s.tUr ?? {}) };
        if (urOn(s, "teacherUr") && !/[\u0600-\u06FF]/.test(t)) tUr[t] = toUr(t);
        return { ...s, teachers: [...(s.teachers ?? []), t], tUr };
      });
    }
    setNewTeacher("");
  };

  // Shared school computers: wipe everything saved in this browser and start a fresh timetable.
  const clearAll = () => {
    let ok = true;
    try { ok = window.confirm("Clear this whole timetable? The school name, classes, teachers and periods saved in this browser will be removed, so the next person starts fresh."); } catch { /* no dialog: clear */ }
    if (!ok) return;
    try { localStorage.removeItem(KEY); } catch { /* ignore */ }
    setNewTeacher(""); setFocusTea(null); setShowUrKbd(false); setShowUrKbdS(false);
    setSt(DEFAULT_STATE());
  };

  // Save the current view as a black-and-white PDF (download), matching the chosen paper size.
  const [pdfBusy, setPdfBusy] = useState(false);
  const savePdf = async () => {
    setPdfBusy(true);
    const wrap = document.querySelector<HTMLElement>(".tt-preview");
    const sheets = wrap ? Array.from(wrap.querySelectorAll<HTMLElement>(".tt-sheet")) : [];
    try {
      if (!wrap || !sheets.length) return;
      const jsMod = await import("jspdf");
      const JsPDF = (jsMod as { jsPDF?: typeof import("jspdf").jsPDF; default?: typeof import("jspdf").jsPDF }).jsPDF ?? (jsMod as { default: typeof import("jspdf").jsPDF }).default;
      const h2c = (await import("html2canvas-pro")).default;
      const format = st.paper.toLowerCase();
      const pdf = new JsPDF({ orientation: "landscape", unit: "pt", format });
      const pw = pdf.internal.pageSize.getWidth(), ph = pdf.internal.pageSize.getHeight(), M = 16;
      for (let i = 0; i < sheets.length; i++) {
        // Put the black-and-white class ON the sheet being captured (html2canvas clones only this
        // element, so rules keyed to a parent would be lost).
        // On a phone the table is wider than the screen and the sheet only as wide as the screen, so
        // widen the sheet to the table's full width while capturing; otherwise the PDF cuts off periods.
        const fullW = Math.ceil(Math.max(sheets[i].scrollWidth, sheets[i].getBoundingClientRect().width));
        sheets[i].style.width = `${fullW}px`;
        sheets[i].classList.add("tt-bw");
        await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
        const canvas = await h2c(sheets[i], { scale: 2, backgroundColor: "#ffffff", windowWidth: Math.max(window.innerWidth, fullW + 40) });
        sheets[i].classList.remove("tt-bw");
        sheets[i].style.width = "";
        const img = canvas.toDataURL("image/jpeg", 0.92);
        let w = pw - M * 2, h = (canvas.height * w) / canvas.width;
        if (h > ph - M * 2) { h = ph - M * 2; w = (canvas.width * h) / canvas.height; }
        if (i > 0) pdf.addPage(format, "landscape");
        pdf.addImage(img, "JPEG", (pw - w) / 2, M, w, h);
      }
      pdf.save(`${(st.school || "Timetable").trim()} timetable.pdf`);
    } catch (err) { console.error("PDF failed, opening print instead:", err); window.print(); } finally { sheets.forEach((s) => { s.classList.remove("tt-bw"); s.style.width = ""; }); setPdfBusy(false); }
  };

  // ---- Flatten every slot (one per class × period × teaching-day) for teacher view + clash detection ----
  const slots = useMemo(() => {
    const out: { className: string; pid: string; dayIdx: number; subject: string; teacher: string }[] = [];
    for (const c of st.classes) for (const p of teachPeriods) for (const e of entriesOf(c, p.id))
      for (const di of entryDays(e)) if (e.teacher.trim() || e.subject.trim())
        out.push({ className: c.name, pid: p.id, dayIdx: di, subject: e.subject.trim(), teacher: e.teacher.trim() });
    return out;
  }, [st.classes, teachPeriods, N]);

  const clashKeys = useMemo(() => {
    const seen: Record<string, number> = {};
    for (const s of slots) if (s.teacher) { const k = `${s.dayIdx}|${s.pid}|${s.teacher.toLowerCase()}`; seen[k] = (seen[k] ?? 0) + 1; }
    return new Set(Object.entries(seen).filter(([, n]) => n > 1).map(([k]) => k));
  }, [slots]);
  const isClash = (dayIdx: number, pid: string, teacher: string) => Boolean(teacher.trim()) && clashKeys.has(`${dayIdx}|${pid}|${teacher.trim().toLowerCase()}`);

  const teachers = useMemo(() => {
    const map = new Map<string, { name: string; count: number; grid: Record<string, { className: string; subject: string }[]> }>();
    for (const s of slots) if (s.teacher) {
      const key = s.teacher.toLowerCase();
      if (!map.has(key)) map.set(key, { name: s.teacher, count: 0, grid: {} });
      const rec = map.get(key)!; rec.count++;
      (rec.grid[`${s.dayIdx}|${s.pid}`] ??= []).push({ className: s.className, subject: s.subject });
    }
    return [...map.values()].sort((a, b) => a.name.localeCompare(b.name));
  }, [slots]);

  const clashList = useMemo(() => {
    const m = new Map<string, { teacher: string; period: string; classes: string[]; days: number[] }>();
    for (const s of slots) if (s.teacher && clashKeys.has(`${s.dayIdx}|${s.pid}|${s.teacher.toLowerCase()}`)) {
      // collect the classes clashing at this day+period for this teacher
      const peers = slots.filter((x) => x.dayIdx === s.dayIdx && x.pid === s.pid && x.teacher.toLowerCase() === s.teacher.toLowerCase());
      const classes = [...new Set(peers.map((x) => x.className))].sort();
      const p = st.periods.find((x) => x.id === s.pid);
      const gk = `${s.teacher}|${s.pid}|${classes.join("&")}`;
      if (!m.has(gk)) m.set(gk, { teacher: s.teacher, period: p ? periodLabel(st.periods, p, st.lang) : "", classes, days: [] });
      if (!m.get(gk)!.days.includes(s.dayIdx)) m.get(gk)!.days.push(s.dayIdx);
    }
    return [...m.values()];
  }, [slots, clashKeys, st.periods, st.lang]);

  // Pop-up warning the moment a teacher clash appears.
  const [toast, setToast] = useState("");
  const prevClash = useRef(0);
  useEffect(() => {
    if (!loaded) return;
    if (clashList.length > prevClash.current && clashList.length > 0) {
      const c = clashList[0];
      setToast(`⚠ ${c.teacher} is already booked at this time in ${c.classes.join(" & ")}. Please change it.`);
    }
    prevClash.current = clashList.length;
  }, [clashList, loaded]);
  useEffect(() => { if (!toast) return; const t = setTimeout(() => setToast(""), 6000); return () => clearTimeout(t); }, [toast]);

  const rtl = st.lang === "ur";

  const PeriodHead = () => (
    <tr>
      <th className="tt-corner">{st.view === "school" ? lbl("class", st.lang) : lbl("period", st.lang)}</th>
      {st.periods.map((p) => (
        <th key={p.id} className={p.isBreak ? "tt-break" : ""}>
          <div className="tt-pname">{periodLabel(st.periods, p, st.lang)}</div>
          <div className="tt-ptime">{fmtRange(p.start, p.end)}</div>
        </th>
      ))}
      {st.view === "teacher" && <th className="tt-total">{lbl("total", st.lang)}</th>}
    </tr>
  );

  const SheetHead = ({ sub }: { sub?: string }) => (
    <div className="tt-sheethead">
      <h2 className={st.school && schoolUrOn ? "tt-urtext" : undefined}>{st.school ? (schoolUrOn ? (st.schoolUrText || toUr(st.school)) : st.school) : "School Name"}</h2>
      <p>{sub ? sub : ""}{st.session ? `${sub ? " · " : ""}${lbl("session", st.lang)}: ${st.session}` : ""}</p>
    </div>
  );
  const SheetFoot = ({ c }: { c?: Klass }) => (
    <div className="tt-sheetfoot">
      <div className="tt-sign">
        {c && <span>{lbl("classTeacher", st.lang)}: {c.incharge || "____________"}</span>}
        <span>{lbl("principal", st.lang)}: ____________</span>
      </div>
      <div className="tt-brand">Made free on PaperBank · paperbank.pk</div>
    </div>
  );

  return (
    <div className="ttm">
      <style>{`@page { size: ${st.paper} landscape; margin: 8mm; }`}</style>
      <datalist id="tt-subjects">{subjectOptions.map((s) => <option key={s} value={s} />)}</datalist>
      <datalist id="tt-teachers">{teacherOptions.map((t) => <option key={t} value={t} />)}</datalist>
      {toast && (
        <div className="tt-toast no-print" role="alert">
          <span>{toast}</span>
          <button type="button" onClick={() => setToast("")}>✕</button>
        </div>
      )}

      {/* ---------------- Controls ---------------- */}
      <div className="tt-controls no-print">
        <div className="tt-row">
          <label className="tt-field"><span>School name</span>
            <input value={st.school} onChange={(e) => setSt((s) => ({ ...s, school: e.target.value }))} placeholder="e.g. GHS Dharowali" />
          </label>
          {st.lang === "both" && <label className="tt-chk tt-urchk"><input type="checkbox" checked={st.schoolUr} onChange={(e) => setSt((s) => ({ ...s, schoolUr: e.target.checked }))} /> School name in Urdu</label>}
          {schoolUrOn && (
            <div className="tt-schoolur" style={{ flexBasis: "100%" }}>
              <label className="tt-field"><span>School name in Urdu (apni marzi se theek karein)</span>
                <input dir="rtl" className="tt-schoolur-in" placeholder="اسکول کا نام (اردو)" value={curSchoolUr()}
                  onChange={(e) => setSt((s) => ({ ...s, schoolUrText: e.target.value }))} />
              </label>
              <button type="button" className="tt-btn sm" style={{ marginTop: 6 }} onClick={() => setShowUrKbdS((v) => !v)}>⌨ {showUrKbdS ? "اردو کی بورڈ بند کریں" : "اردو کی بورڈ"}</button>
              {showUrKbdS && <UrduKbd tip="School ka naam Urdu mein likhein / theek karein" onKey={typeSchoolUr} />}
            </div>
          )}
          <label className="tt-field tt-sm"><span>Session</span>
            <input value={st.session} onChange={(e) => setSt((s) => ({ ...s, session: e.target.value }))} />
          </label>
          <label className="tt-field tt-sm"><span>Language</span>
            <select value={st.lang} onChange={(e) => setSt((s) => ({ ...s, lang: e.target.value as Lang }))}>
              <option value="en">English</option><option value="ur">اردو</option><option value="both">Both / دونوں</option>
            </select>
          </label>
          <label className="tt-field tt-sm"><span>Paper size</span>
            <select value={st.paper} onChange={(e) => setSt((s) => ({ ...s, paper: e.target.value as Paper }))}>
              <option value="A4">A4</option><option value="Legal">Legal</option><option value="Letter">Letter</option>
            </select>
          </label>
        </div>

        <div className="tt-row">
          <div className="tt-field"><span>School days (numbered 1, 2, 3 … in the timetable)</span>
            <div className="tt-days">
              {DAYS.map((d, i) => (
                <button key={d} type="button" className={`tt-daybtn ${st.days.includes(d) ? "on" : ""}`}
                  onClick={() => setSt((s) => ({ ...s, days: s.days.includes(d) ? s.days.filter((x) => x !== d) : DAYS.filter((x) => s.days.includes(x) || x === d) }))}>
                  {st.days.includes(d) ? `${st.days.indexOf(d) + 1}. ` : ""}{DAY_LABEL.en[d].slice(0, 3)}
                </button>
              ))}
            </div>
          </div>
        </div>

        <div className="tt-field">
          <span>Periods &amp; times</span>
          <div className="tt-periods">
            {st.periods.map((p, i) => (
              <div key={p.id} className={`tt-perrow ${p.isBreak ? "brk" : ""}`}>
                <b>{p.isBreak ? lbl("break", "en") : `P${st.periods.slice(0, i + 1).filter((x) => !x.isBreak).length}`}</b>
                <input type="time" value={p.start} onChange={(e) => setSt((s) => ({ ...s, periods: s.periods.map((x) => x.id === p.id ? { ...x, start: e.target.value } : x) }))} />
                <span>–</span>
                <input type="time" value={p.end} onChange={(e) => setSt((s) => ({ ...s, periods: s.periods.map((x) => x.id === p.id ? { ...x, end: e.target.value } : x) }))} />
                <label className="tt-chk"><input type="checkbox" checked={p.isBreak} onChange={(e) => setSt((s) => ({ ...s, periods: s.periods.map((x) => x.id === p.id ? { ...x, isBreak: e.target.checked } : x) }))} /> Break</label>
                <button type="button" className="tt-x" onClick={() => setSt((s) => ({ ...s, periods: s.periods.filter((x) => x.id !== p.id) }))}>✕</button>
              </div>
            ))}
          </div>
          <div className="tt-row tt-mini">
            <button type="button" className="tt-btn sm" onClick={() => setSt((s) => ({ ...s, periods: [...s.periods, { id: uid(), start: "", end: "", isBreak: false }] }))}>+ Add period</button>
            <button type="button" className="tt-btn sm ghost" onClick={() => setSt((s) => ({ ...s, periods: genTimes(8, "08:00", 40, 4, 30) }))}>Auto 8 periods (break after 4)</button>
          </div>
        </div>

        <div className="tt-field">
          <span>Classes (one row each in the whole-school sheet)</span>
          <div className="tt-classes">
            {st.classes.map((c) => (
              <span key={c.id} className="tt-classbtn" style={{ cursor: "default" }}>
                <input className="tt-classname" value={c.name} onChange={(e) => setSt((s) => ({ ...s, classes: s.classes.map((x) => x.id === c.id ? { ...x, name: e.target.value } : x) }))} />
                {st.classes.length > 1 && <button type="button" className="tt-x" onClick={() => setSt((s) => { const classes = s.classes.filter((x) => x.id !== c.id); return { ...s, classes, activeClass: classes[0].id }; })}>✕</button>}
              </span>
            ))}
            <button type="button" className="tt-btn sm tt-addclass" onClick={() => setSt((s) => { const id = uid(); return { ...s, classes: [...s.classes, { id, name: `Class ${s.classes.length + 1}`, incharge: "", periods: {} }] }; })}>+ Add class</button>
          </div>
        </div>

        <div className="tt-field">
          <span>Teachers (add your own, English or Urdu)
            {st.lang === "both" && <label className="tt-chk tt-urchk2"><input type="checkbox" checked={st.teacherUr} onChange={(e) => setSt((s) => ({ ...s, teacherUr: e.target.checked }))} /> show in Urdu</label>}
          </span>
          <div className="tt-row tt-mini">
            <input value={newTeacher} placeholder="Teacher name / استاد کا نام" onChange={(e) => setNewTeacher(e.target.value)}
              onKeyDown={(e) => { if (e.key === "Enter") { e.preventDefault(); addTeacher(); } }} style={{ flex: "1 1 220px", padding: "9px 11px", border: "1px solid #cfd6d2", borderRadius: 9 }} />
            <button type="button" className="tt-btn sm" onClick={addTeacher}>+ Add teacher</button>
          </div>
          {teacherUrOn && (st.teachers ?? []).length > 0 && (
            <p className="tt-tnote">Urdu theek karein — naam par click kar ke khud likh/badal sakte hain. Phone mein Urdu keyboard na ho to neeche “اردو کی بورڈ” kھول lein.</p>
          )}
          {(st.teachers ?? []).length > 0 && (
            <div className="tt-tlist" style={{ marginTop: 8 }}>
              {st.teachers.map((t) => (
                <span key={t} className={`tt-tchip ${focusTea === t ? "on" : ""}`}>
                  <span className="tt-tchip-en">{t}</span>
                  {teacherUrOn && (
                    <input className="tt-tchip-ur" dir="rtl" placeholder="اردو نام"
                      value={curTeaUr(t)}
                      onFocus={() => setFocusTea(t)}
                      onChange={(ev) => setSt((s) => ({ ...s, tUr: { ...(s.tUr ?? {}), [t]: ev.target.value } }))} />
                  )}
                  <button type="button" className="tt-x" onClick={() => setSt((s) => { const m = { ...(s.tUr ?? {}) }; delete m[t]; return { ...s, teachers: s.teachers.filter((x) => x !== t), tUr: m }; })}>✕</button>
                </span>
              ))}
            </div>
          )}
          {teacherUrOn && (st.teachers ?? []).length > 0 && (
            <div className="tt-urkbd-wrap">
              <button type="button" className="tt-btn sm" onClick={() => setShowUrKbd((v) => !v)}>⌨ {showUrKbd ? "اردو کی بورڈ بند کریں" : "اردو کی بورڈ"}</button>
              {showUrKbd && (
                <UrduKbd
                  disabled={!focusTea}
                  tip={focusTea ? <>Likh rahe hain: <b dir="rtl">{focusTea}</b></> : "Pehle oopar kisi ustad ke Urdu khaane par click karein"}
                  onKey={typeUr}
                />
              )}
            </div>
          )}
        </div>

        <div className="tt-views">
          {(["school", "class", "teacher"] as View[]).map((v) => (
            <button key={v} type="button" className={`tt-viewbtn ${st.view === v ? "on" : ""}`} onClick={() => setSt((s) => ({ ...s, view: v }))}>
              {v === "school" ? "① Whole school (fill here)" : v === "class" ? "② Class-wise (auto)" : "③ Teacher-wise (auto)"}
            </button>
          ))}
        </div>
        <p className="tt-hint">
          Fill the <b>Whole school</b> grid: in each box pick a subject &amp; teacher. For a split, use <b>+ split</b> and set the day range
          (e.g. <b>1-3</b> for the first three days). The <b>Class-wise</b> and <b>Teacher-wise</b> sheets build themselves.
        </p>
      </div>

      {clashList.length > 0 && (
        <div className="tt-clashbar no-print">
          <b>⚠ {clashList.length} clash{clashList.length > 1 ? "es" : ""} — a teacher is in two classes at the same time:</b>
          <ul>{clashList.map((c, i) => (<li key={i}>{c.teacher} — {lbl("period", st.lang)} (day {dayRangeStr(c.days)}): {c.classes.join(" & ")}</li>))}</ul>
        </div>
      )}

      {/* ---------------- Preview ---------------- */}
      <div className="tt-actions no-print">
        <button type="button" className="tt-btn tt-print-btn" onClick={savePdf} disabled={pdfBusy}>{pdfBusy ? "… PDF" : "📄 Save PDF"}</button>
        <button type="button" className="tt-btn tt-print-btn" onClick={() => window.print()}>🖨️ Print</button>
        <button type="button" className="tt-btn ghost tt-clear-btn" onClick={clearAll}>🗑️ New / Clear</button>
      </div>
      <p className="tt-savednote no-print">Your timetable is saved in this browser only. On a shared computer, press <b>New / Clear</b> when you finish.</p>
      <p className="tt-scrollhint no-print">↔ Swipe the table sideways to see all periods (or turn your phone sideways).</p>
      <div className={`tt-preview tt-lang-${st.lang} ${rtl ? "rtl" : ""}`} dir={rtl ? "rtl" : "ltr"}>
        {/* ① WHOLE SCHOOL — editable: rows = classes, cols = periods */}
        {st.view === "school" && (
          <section className="tt-sheet">
            <SheetHead sub={lbl("timetable", st.lang)} />
            <table className="tt-grid tt-ws">
              <thead><PeriodHead /></thead>
              <tbody>
                {st.classes.map((c, ri) => (
                  <tr key={c.id}>
                    <th className="tt-day">{dsp(c.name)}</th>
                    {st.periods.map((p) => {
                      if (p.isBreak) return ri === 0 ? <td key={p.id} rowSpan={st.classes.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
                      const entries = entriesOf(c, p.id);
                      return (
                        <td key={p.id} className="tt-wscell">
                          {entries.map((e, i) => (
                            <div key={i} className={`tt-entry ${isClash(entryDays(e)[0] ?? 1, p.id, e.teacher) ? "tt-clash" : ""}`}>
                              <span className="tt-edit">
                                <input className="tt-sub" list="tt-subjects" value={e.subject} placeholder="Subject ▾" onChange={(ev) => setEntry(c.id, p.id, i, { subject: ev.target.value })} />
                                <input className="tt-tea" list="tt-teachers" value={e.teacher} placeholder={`${lbl("teacher", st.lang)} ▾`}
                                  autoComplete="off" autoCapitalize="words" enterKeyHint="done"
                                  onChange={(ev) => setEntry(c.id, p.id, i, { teacher: ev.target.value })}
                                  onBlur={(ev) => registerTeacher(ev.target.value)} />
                                <span className="tt-entryfoot">
                                  <span className="tt-dlabel">days</span>
                                  <input className="tt-dayrange" value={e.days} placeholder={`1-${N}`} inputMode="decimal" autoComplete="off" autoCorrect="off" spellCheck={false}
                                    title="Which days? Type e.g. 1-5 (or 1.5) for days 1 to 5, 1-3 for the first three days, or 1-3,5"
                                    onChange={(ev) => setEntry(c.id, p.id, i, { days: ev.target.value })}
                                    onBlur={(ev) => { const d = parseRange(ev.target.value, N); if (d.length) setEntry(c.id, p.id, i, { days: dayRangeStr(d) }); }} />
                                  {entries.length > 1 && <button type="button" className="tt-x" onClick={() => removeEntry(c.id, p.id, i)}>✕</button>}
                                </span>
                              </span>
                              <span className="tt-read">
                                {e.subject && <div className="tt-sub-r">{dspSub(e.subject)}</div>}
                                {e.teacher && <div className="tt-tea-r">{dspT(e.teacher)}</div>}
                                <div className="tt-range">{dayRangeStr(entryDays(e))}</div>
                              </span>
                            </div>
                          ))}
                          <button type="button" className="tt-addentry no-print" onClick={() => addEntry(c.id, p.id)}>{entries.length ? "+ split" : "+ add"}</button>
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
            <SheetFoot />
          </section>
        )}

        {/* ② CLASS-WISE — auto: one class, days × periods */}
        {st.view === "class" && (
          <section className="tt-sheet">
            <div className="tt-classtabs no-print">
              {st.classes.map((c) => (
                <button key={c.id} type="button" className={`tt-classbtn ${c.id === active.id ? "on" : ""}`} onClick={() => setSt((s) => ({ ...s, activeClass: c.id }))}>{c.name}</button>
              ))}
              <label className="tt-field" style={{ flex: "1 1 200px" }}><span>Class teacher (incharge)</span>
                <input value={active.incharge} onChange={(e) => setActive({ incharge: e.target.value })} />
              </label>
            </div>
            <SheetHead sub={`${active.name} — ${lbl("timetable", st.lang)}`} />
            <table className="tt-grid">
              <thead><PeriodHead /></thead>
              <tbody>
                {st.days.map((d, di) => (
                  <tr key={d}>
                    <th className="tt-day">{dayLbl(d, st.lang)}</th>
                    {st.periods.map((p) => {
                      if (p.isBreak) return di === 0 ? <td key={p.id} rowSpan={st.days.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
                      const e = entriesOf(active, p.id).find((x) => entryDays(x).includes(di + 1));
                      const clash = e ? isClash(di + 1, p.id, e.teacher) : false;
                      return (
                        <td key={p.id} className={clash ? "tt-clash" : ""}>
                          {e?.subject && <div className="tt-sub-r">{dspSub(e.subject)}</div>}
                          {e?.teacher && <div className="tt-tea-r">{dspT(e.teacher)}</div>}
                        </td>
                      );
                    })}
                  </tr>
                ))}
              </tbody>
            </table>
            <SheetFoot c={active} />
          </section>
        )}

        {/* ③ TEACHER-WISE — auto, compact, many per page */}
        {st.view === "teacher" && (
          <section className="tt-sheet">
            <SheetHead sub={lbl("teacher", st.lang)} />
            {teachers.length === 0 ? (
              <p className="tt-empty">Add teachers in the whole-school grid to see each teacher&apos;s schedule here.</p>
            ) : (
              <div className="tt-tcards">
                {teachers.map((t) => (
                  <div className="tt-tcard" key={t.name}>
                    <div className="tt-tcardhead"><b>{dspT(t.name)}</b><span>{lbl("totalPeriods", st.lang)}: {t.count}</span></div>
                    <table className="tt-grid tt-mini">
                      <thead>
                        <tr>
                          <th className="tt-corner">{lbl("period", st.lang)}</th>
                          {st.periods.map((p) => (
                            <th key={p.id} className={p.isBreak ? "tt-break" : ""}>
                              <div className="tt-pname">{p.isBreak ? lbl("break", st.lang) : `P${teachPeriods.indexOf(p) + 1}`}</div>
                              <div className="tt-ptime">{fmtRange(p.start, p.end)}</div>
                            </th>
                          ))}
                          <th className="tt-total">{lbl("total", st.lang)}</th>
                        </tr>
                      </thead>
                      <tbody>
                        {st.days.map((d, di) => (
                          <tr key={d}>
                            <th className="tt-day">{st.lang === "ur" ? DAY_LABEL.ur[d] : DAY_LABEL.en[d].slice(0, 3)}</th>
                            {st.periods.map((p) => {
                              if (p.isBreak) return di === 0 ? <td key={p.id} rowSpan={st.days.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
                              const items = t.grid[`${di + 1}|${p.id}`] ?? [];
                              return (
                                <td key={p.id} className={items.length > 1 ? "tt-clash" : ""}>
                                  {items.map((it, i) => <div key={i} className="tt-sub-r">{dsp(it.className)}{it.subject ? ` · ${dspSub(it.subject)}` : ""}</div>)}
                                </td>
                              );
                            })}
                            <td className="tt-total">{teachPeriods.filter((p) => (t.grid[`${di + 1}|${p.id}`] ?? []).length > 0).length}</td>
                          </tr>
                        ))}
                      </tbody>
                      <tfoot>
                        <tr>
                          <th className="tt-day tt-total">{lbl("total", st.lang)}</th>
                          {st.periods.map((p) => p.isBreak
                            ? <td key={p.id} className="tt-break" />
                            : <td key={p.id} className="tt-total">{st.days.filter((_, di) => (t.grid[`${di + 1}|${p.id}`] ?? []).length > 0).length}</td>)}
                          <td className="tt-total tt-grand">{t.count}</td>
                        </tr>
                      </tfoot>
                    </table>
                  </div>
                ))}
              </div>
            )}
            <SheetFoot />
          </section>
        )}
      </div>
    </div>
  );
}
