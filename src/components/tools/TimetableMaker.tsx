"use client";
// School Timetable Maker — build class timetables, a whole-school sheet and teacher-wise sheets.
// English / Urdu / Both. Per-period times, subject + teacher per cell, teacher period counts and
// clash highlighting. Everything is saved in the browser (localStorage); print or Save PDF.

import { useEffect, useMemo, useState } from "react";

type Lang = "en" | "ur" | "both";
type View = "class" | "school" | "teacher";
const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] as const;
type Day = (typeof DAYS)[number];

interface Period { id: string; start: string; end: string; isBreak: boolean }
interface Cell { subject: string; teacher: string }
interface Klass { id: string; name: string; incharge: string; cells: Record<string, Cell> }
type Paper = "A4" | "Legal" | "Letter";
interface State {
  school: string;
  session: string;
  lang: Lang;
  paper: Paper;
  days: Day[];
  periods: Period[];
  classes: Klass[];
  teachers: string[];
  activeClass: string;
  view: View;
}

// Common subjects for classes 6–12 (English + Urdu). Shown as a pick-list; teachers can also type a custom one.
const SUBJECTS: { en: string; ur: string }[] = [
  { en: "English", ur: "انگریزی" },
  { en: "Urdu", ur: "اردو" },
  { en: "Mathematics", ur: "ریاضی" },
  { en: "General Science", ur: "جنرل سائنس" },
  { en: "Physics", ur: "طبیعیات" },
  { en: "Chemistry", ur: "کیمیا" },
  { en: "Biology", ur: "حیاتیات" },
  { en: "Computer Science", ur: "کمپیوٹر سائنس" },
  { en: "Islamiat", ur: "اسلامیات" },
  { en: "Pakistan Studies", ur: "مطالعہ پاکستان" },
  { en: "Social Studies", ur: "مطالعہ معاشرت" },
  { en: "Tarjuma-tul-Quran", ur: "ترجمۃ القرآن" },
  { en: "Nazra Quran", ur: "ناظرہ قرآن" },
  { en: "Arabic", ur: "عربی" },
  { en: "History", ur: "تاریخ" },
  { en: "Geography", ur: "جغرافیہ" },
  { en: "Drawing / Art", ur: "ڈرائنگ" },
  { en: "Health & Physical Education", ur: "صحت و جسمانی تعلیم" },
  { en: "Agriculture", ur: "زراعت" },
  { en: "Sports", ur: "کھیل" },
  { en: "Daras-e-Quran", ur: "درسِ قرآن" },
  { en: "Home Economics", ur: "ہوم اکنامکس" },
  { en: "Library", ur: "لائبریری" },
];

const DAY_LABEL: Record<"en" | "ur", Record<Day, string>> = {
  en: { Mon: "Monday", Tue: "Tuesday", Wed: "Wednesday", Thu: "Thursday", Fri: "Friday", Sat: "Saturday", Sun: "Sunday" },
  ur: { Mon: "پیر", Tue: "منگل", Wed: "بدھ", Thu: "جمعرات", Fri: "جمعہ", Sat: "ہفتہ", Sun: "اتوار" },
};
const T = {
  period: { en: "Period", ur: "پیریڈ" },
  break: { en: "Break", ur: "وقفہ" },
  teacher: { en: "Teacher", ur: "استاد" },
  totalPeriods: { en: "Total periods", ur: "کل پیریڈ" },
  total: { en: "Total", ur: "کل" },
  weekly: { en: "Weekly total", ur: "ہفتہ وار کل" },
  classTeacher: { en: "Class teacher", ur: "انچارج" },
  principal: { en: "Principal", ur: "پرنسپل" },
  timetable: { en: "Timetable", ur: "ٹائم ٹیبل" },
  session: { en: "Session", ur: "سیشن" },
  class: { en: "Class", ur: "جماعت" },
} as const;

const lbl = (k: keyof typeof T, lang: Lang) => (lang === "both" ? `${T[k].en} / ${T[k].ur}` : T[k][lang === "ur" ? "ur" : "en"]);
const dayLbl = (d: Day, lang: Lang) => (lang === "both" ? `${DAY_LABEL.en[d]} / ${DAY_LABEL.ur[d]}` : DAY_LABEL[lang === "ur" ? "ur" : "en"][d]);
const fmt = (t: string) => {
  if (!t) return "";
  const [h, m] = t.split(":").map(Number);
  const ap = h < 12 ? "AM" : "PM";
  const hh = h % 12 || 12;
  return `${hh}:${String(m).padStart(2, "0")} ${ap}`;
};
const uid = () => Math.random().toString(36).slice(2, 9);
const periodLabel = (periods: Period[], p: Period, lang: Lang) => {
  if (p.isBreak) return lbl("break", lang);
  const n = periods.filter((x) => !x.isBreak).indexOf(p) + 1;
  return `${lbl("period", lang)} ${n}`;
};
const cellKey = (d: Day, pid: string) => `${d}|${pid}`;

function genTimes(count: number, start: string, mins: number, breakAfter: number, breakMins: number): Period[] {
  const out: Period[] = [];
  let [h, m] = (start || "08:00").split(":").map(Number);
  const add = (n: number) => { m += n; h += Math.floor(m / 60); m %= 60; };
  const hhmm = () => `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;
  for (let i = 1; i <= count; i++) {
    const s = hhmm(); add(mins); out.push({ id: uid(), start: s, end: hhmm(), isBreak: false });
    if (breakAfter && i === breakAfter && breakMins) { const bs = hhmm(); add(breakMins); out.push({ id: uid(), start: bs, end: hhmm(), isBreak: true }); }
  }
  return out;
}

const DEFAULT_STATE = (): State => {
  const periods = genTimes(8, "08:00", 40, 4, 30);
  return {
    school: "", session: "2026-27", lang: "en", paper: "A4",
    days: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    periods,
    classes: [{ id: uid(), name: "Class 9-A", incharge: "", cells: {} }],
    teachers: [],
    activeClass: "", view: "class",
  };
};

const KEY = "pb_timetable_v1";

export function TimetableMaker() {
  const [st, setSt] = useState<State>(DEFAULT_STATE);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) { const s = JSON.parse(raw) as State; if (s.periods?.length && s.classes?.length) setSt({ ...DEFAULT_STATE(), ...s }); }
    } catch { /* ignore */ }
    setLoaded(true);
  }, []);
  useEffect(() => { if (loaded) try { localStorage.setItem(KEY, JSON.stringify(st)); } catch { /* ignore */ } }, [st, loaded]);

  const active = st.classes.find((c) => c.id === st.activeClass) ?? st.classes[0];
  const setActive = (patch: Partial<Klass>) =>
    setSt((s) => ({ ...s, classes: s.classes.map((c) => (c.id === active.id ? { ...c, ...patch } : c)) }));
  const setCell = (d: Day, pid: string, patch: Partial<Cell>) => {
    const cur: Cell = active.cells[cellKey(d, pid)] ?? { subject: "", teacher: "" };
    setActive({ cells: { ...active.cells, [cellKey(d, pid)]: { ...cur, ...patch } } });
  };

  const teachPeriods = st.periods.filter((p) => !p.isBreak);

  // Pick-lists (datalists): subjects = preset 6–12 list + any custom typed; teachers = all names typed so far.
  const subjectOptions = useMemo(() => {
    const s = new Set<string>();
    SUBJECTS.forEach((x) => { s.add(x.en); s.add(x.ur); });
    for (const c of st.classes) for (const k in c.cells) { const v = c.cells[k].subject?.trim(); if (v) s.add(v); }
    return [...s];
  }, [st.classes]);
  const teacherOptions = useMemo(() => {
    const s = new Set<string>();
    (st.teachers ?? []).forEach((t) => { if (t.trim()) s.add(t.trim()); });
    for (const c of st.classes) for (const k in c.cells) { const v = c.cells[k].teacher?.trim(); if (v) s.add(v); }
    return [...s].sort();
  }, [st.classes, st.teachers]);
  const [newTeacher, setNewTeacher] = useState("");
  const addTeacher = () => {
    const t = newTeacher.trim();
    if (t && !(st.teachers ?? []).some((x) => x.toLowerCase() === t.toLowerCase())) setSt((s) => ({ ...s, teachers: [...(s.teachers ?? []), t] }));
    setNewTeacher("");
  };

  // Clash set: same teacher in two places in the same day+period.
  const clashes = useMemo(() => {
    const seen: Record<string, number> = {};
    for (const c of st.classes) for (const d of st.days) for (const p of teachPeriods) {
      const t = c.cells[cellKey(d, p.id)]?.teacher?.trim();
      if (t) { const k = `${d}|${p.id}|${t.toLowerCase()}`; seen[k] = (seen[k] ?? 0) + 1; }
    }
    return new Set(Object.entries(seen).filter(([, n]) => n > 1).map(([k]) => k));
  }, [st.classes, st.days, teachPeriods]);
  const isClash = (d: Day, pid: string, teacher?: string) =>
    Boolean(teacher?.trim()) && clashes.has(`${d}|${pid}|${teacher!.trim().toLowerCase()}`);

  // Teacher-wise data.
  const teachers = useMemo(() => {
    const map = new Map<string, { name: string; count: number; grid: Record<string, { className: string; subject: string }[]> }>();
    for (const c of st.classes) for (const d of st.days) for (const p of teachPeriods) {
      const cell = c.cells[cellKey(d, p.id)];
      const t = cell?.teacher?.trim();
      if (!t) continue;
      const key = t.toLowerCase();
      if (!map.has(key)) map.set(key, { name: t, count: 0, grid: {} });
      const rec = map.get(key)!;
      rec.count++;
      (rec.grid[cellKey(d, p.id)] ??= []).push({ className: c.name, subject: cell!.subject });
    }
    return [...map.values()].sort((a, b) => a.name.localeCompare(b.name));
  }, [st.classes, st.days, teachPeriods]);

  // Conflicts: a teacher placed in two classes at the same day + period.
  const clashList = useMemo(() => {
    const out: { teacher: string; day: Day; period: string; classes: string[] }[] = [];
    for (const t of teachers) for (const key in t.grid) {
      const items = t.grid[key];
      if (items.length > 1) {
        const [d, pid] = key.split("|");
        const p = st.periods.find((x) => x.id === pid);
        out.push({ teacher: t.name, day: d as Day, period: p ? periodLabel(st.periods, p, st.lang) : "", classes: items.map((i) => i.className) });
      }
    }
    return out;
  }, [teachers, st.periods, st.lang]);

  const rtl = st.lang === "ur";

  // ---------- printable grid for one class ----------
  const ClassGrid = ({ c, editable }: { c: Klass; editable: boolean }) => (
    <table className="tt-grid">
      <thead>
        <tr>
          <th className="tt-corner">{lbl("period", st.lang)}</th>
          {st.periods.map((p) => (
            <th key={p.id} className={p.isBreak ? "tt-break" : ""}>
              <div className="tt-pname">{periodLabel(st.periods, p, st.lang)}</div>
              <div className="tt-ptime">{fmt(p.start)}–{fmt(p.end)}</div>
            </th>
          ))}
        </tr>
      </thead>
      <tbody>
        {st.days.map((d, ri) => (
          <tr key={d}>
            <th className="tt-day">{dayLbl(d, st.lang)}</th>
            {st.periods.map((p) => {
              if (p.isBreak) return ri === 0 ? <td key={p.id} rowSpan={st.days.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
              const cell = c.cells[cellKey(d, p.id)] ?? { subject: "", teacher: "" };
              const clash = isClash(d, p.id, cell.teacher);
              if (editable) return (
                <td key={p.id} className={clash ? "tt-clash" : ""}>
                  <input className="tt-sub" list="tt-subjects" value={cell.subject} placeholder="Subject ▾" onChange={(e) => setCell(d, p.id, { subject: e.target.value })} />
                  <input className="tt-tea" list="tt-teachers" value={cell.teacher} placeholder={`${lbl("teacher", st.lang)} ▾`} onChange={(e) => setCell(d, p.id, { teacher: e.target.value })} />
                </td>
              );
              return (
                <td key={p.id} className={clash ? "tt-clash" : ""}>
                  {cell.subject && <div className="tt-sub-r">{cell.subject}</div>}
                  {cell.teacher && <div className="tt-tea-r">{cell.teacher}</div>}
                </td>
              );
            })}
          </tr>
        ))}
      </tbody>
    </table>
  );

  // Copy the first selected day's row to every other day (fast fill for a same-every-day school).
  const copyWeek = () => {
    const d0 = st.days[0];
    const cells = { ...active.cells };
    for (const p of st.periods) {
      const src = active.cells[cellKey(d0, p.id)];
      for (const d of st.days) if (d !== d0) { if (src) cells[cellKey(d, p.id)] = { ...src }; else delete cells[cellKey(d, p.id)]; }
    }
    setActive({ cells });
  };

  // Compile a class+period across the week into day-range groups:
  // e.g. "Computer (1-3)" + "Sports (4-5)" when the days differ; no range label when it is the same all week.
  const compileCell = (c: Klass, pid: string) => {
    const groups: { subject: string; teacher: string; start: number; end: number }[] = [];
    st.days.forEach((d, i) => {
      const cell = c.cells[cellKey(d, pid)] ?? { subject: "", teacher: "" };
      const prev = groups[groups.length - 1];
      if (prev && prev.subject === cell.subject && prev.teacher === cell.teacher) prev.end = i + 1;
      else groups.push({ subject: cell.subject, teacher: cell.teacher, start: i + 1, end: i + 1 });
    });
    return groups.filter((g) => g.subject.trim() || g.teacher.trim());
  };
  const rangeLabel = (g: { start: number; end: number }) =>
    g.start === 1 && g.end === st.days.length ? "" : g.start === g.end ? `${g.start}` : `${g.start}-${g.end}`;

  // ---------- whole-school sheet: rows = classes, columns = periods ----------
  const WholeSchoolGrid = () => (
    <table className="tt-grid tt-ws">
      <thead>
        <tr>
          <th className="tt-corner">{lbl("class", st.lang)}</th>
          {st.periods.map((p) => (
            <th key={p.id} className={p.isBreak ? "tt-break" : ""}>
              <div className="tt-pname">{periodLabel(st.periods, p, st.lang)}</div>
              <div className="tt-ptime">{fmt(p.start)}–{fmt(p.end)}</div>
            </th>
          ))}
        </tr>
      </thead>
      <tbody>
        {st.classes.map((c, ri) => (
          <tr key={c.id}>
            <th className="tt-day">{c.name}</th>
            {st.periods.map((p) => {
              if (p.isBreak) return ri === 0 ? <td key={p.id} rowSpan={st.classes.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
              const groups = compileCell(c, p.id);
              return (
                <td key={p.id}>
                  {groups.map((g, i) => {
                    const r = rangeLabel(g);
                    const clash = isClash(st.days[g.start - 1], p.id, g.teacher);
                    return (
                      <div key={i} className={`tt-grp ${clash ? "tt-clash" : ""}`}>
                        {g.subject && <div className="tt-sub-r">{g.subject}{r && <span className="tt-range"> ({r})</span>}</div>}
                        {g.teacher && <div className="tt-tea-r">{g.teacher}</div>}
                      </div>
                    );
                  })}
                </td>
              );
            })}
          </tr>
        ))}
      </tbody>
    </table>
  );

  const SheetHead = ({ sub }: { sub?: string }) => (
    <div className="tt-sheethead">
      <h2>{st.school || "School Name"}</h2>
      <p>{st.session && `${lbl("session", st.lang)}: ${st.session}`}{sub ? ` — ${sub}` : ""}</p>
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
      {/* ---------------- Controls (not printed) ---------------- */}
      <div className="tt-controls no-print">
        <div className="tt-row">
          <label className="tt-field"><span>School name</span>
            <input value={st.school} onChange={(e) => setSt((s) => ({ ...s, school: e.target.value }))} placeholder="e.g. The City School" />
          </label>
          <label className="tt-field tt-sm"><span>Session</span>
            <input value={st.session} onChange={(e) => setSt((s) => ({ ...s, session: e.target.value }))} />
          </label>
          <label className="tt-field tt-sm"><span>Language</span>
            <select value={st.lang} onChange={(e) => setSt((s) => ({ ...s, lang: e.target.value as Lang }))}>
              <option value="en">English</option>
              <option value="ur">اردو</option>
              <option value="both">Both / دونوں</option>
            </select>
          </label>
          <label className="tt-field tt-sm"><span>Paper size</span>
            <select value={st.paper} onChange={(e) => setSt((s) => ({ ...s, paper: e.target.value as Paper }))}>
              <option value="A4">A4</option>
              <option value="Legal">Legal</option>
              <option value="Letter">Letter</option>
            </select>
          </label>
          <button type="button" className="tt-btn tt-print-btn" onClick={() => window.print()}>🖨️ Print / Save PDF</button>
        </div>

        <div className="tt-row">
          <div className="tt-field"><span>School days</span>
            <div className="tt-days">
              {DAYS.map((d) => (
                <button key={d} type="button" className={`tt-daybtn ${st.days.includes(d) ? "on" : ""}`}
                  onClick={() => setSt((s) => ({ ...s, days: s.days.includes(d) ? s.days.filter((x) => x !== d) : DAYS.filter((x) => s.days.includes(x) || x === d) }))}>
                  {DAY_LABEL.en[d].slice(0, 3)}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Periods editor */}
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
            <button type="button" className="tt-btn sm ghost" onClick={() => setSt((s) => ({ ...s, periods: genTimes(8, "08:00", 40, 4, 30) }))}>Auto 8 periods (40 min, break after 4)</button>
          </div>
        </div>

        {/* Classes */}
        <div className="tt-field">
          <span>Classes</span>
          <div className="tt-classes">
            {st.classes.map((c) => (
              <button key={c.id} type="button" className={`tt-classbtn ${c.id === active.id ? "on" : ""}`} onClick={() => setSt((s) => ({ ...s, activeClass: c.id, view: "class" }))}>
                {c.name || "Class"}
              </button>
            ))}
            <button type="button" className="tt-btn sm" onClick={() => { const id = uid(); setSt((s) => ({ ...s, classes: [...s.classes, { id, name: `Class ${s.classes.length + 1}`, incharge: "", cells: {} }], activeClass: id, view: "class" })); }}>+ Add class</button>
          </div>
          <div className="tt-row tt-mini">
            <label className="tt-field"><span>Class name</span>
              <input value={active.name} onChange={(e) => setActive({ name: e.target.value })} />
            </label>
            <label className="tt-field"><span>Class teacher (incharge)</span>
              <input value={active.incharge} onChange={(e) => setActive({ incharge: e.target.value })} />
            </label>
            {st.days.length > 1 && (
              <button type="button" className="tt-btn sm ghost" title="Copy the first day's row to every day" onClick={copyWeek}>⧉ Copy {DAY_LABEL.en[st.days[0]].slice(0, 3)} → all days</button>
            )}
            {st.classes.length > 1 && (
              <button type="button" className="tt-btn sm ghost" onClick={() => setSt((s) => { const classes = s.classes.filter((c) => c.id !== active.id); return { ...s, classes, activeClass: classes[0].id }; })}>Delete this class</button>
            )}
          </div>
        </div>

        {/* Teachers — no preset list; the school adds its own names (English or Urdu). */}
        <div className="tt-field">
          <span>Teachers (add your own, English or Urdu)</span>
          <div className="tt-row tt-mini">
            <input value={newTeacher} placeholder="Teacher name / استاد کا نام" onChange={(e) => setNewTeacher(e.target.value)}
              onKeyDown={(e) => { if (e.key === "Enter") { e.preventDefault(); addTeacher(); } }} style={{ flex: "1 1 220px", padding: "9px 11px", border: "1px solid #cfd6d2", borderRadius: 9 }} />
            <button type="button" className="tt-btn sm" onClick={addTeacher}>+ Add teacher</button>
          </div>
          {(st.teachers ?? []).length > 0 && (
            <div className="tt-classes" style={{ marginTop: 8 }}>
              {st.teachers.map((t) => (
                <span key={t} className="tt-classbtn" style={{ cursor: "default" }}>
                  {t}
                  <button type="button" className="tt-x" style={{ marginLeft: 6 }} onClick={() => setSt((s) => ({ ...s, teachers: s.teachers.filter((x) => x !== t) }))}>✕</button>
                </span>
              ))}
            </div>
          )}
          <p className="tt-hint" style={{ margin: "6px 0 0" }}>These names appear in the teacher dropdown in every box. You can also just type a name in a box.</p>
        </div>

        <div className="tt-views">
          {(["class", "school", "teacher"] as View[]).map((v) => (
            <button key={v} type="button" className={`tt-viewbtn ${st.view === v ? "on" : ""}`} onClick={() => setSt((s) => ({ ...s, view: v }))}>
              {v === "class" ? "Class view" : v === "school" ? "Whole school" : "Teacher-wise"}
            </button>
          ))}
        </div>
        <p className="tt-hint">
          In each box, pick a <b>subject</b> and a <b>teacher</b> from the list, or just type a new one — it is added to the list for next time.
          Subjects for classes 6–12 are built in, in English and Urdu. Leave a box empty for a free period.
        </p>
      </div>

      {clashList.length > 0 && (
        <div className="tt-clashbar no-print">
          <b>⚠ {clashList.length} clash{clashList.length > 1 ? "es" : ""} — a teacher is in two classes at the same time:</b>
          <ul>
            {clashList.map((c, i) => (
              <li key={i}>{c.teacher} — {dayLbl(c.day, st.lang)}, {c.period}: {c.classes.join(" & ")}</li>
            ))}
          </ul>
        </div>
      )}

      {/* ---------------- Printable preview ---------------- */}
      <div className={`tt-preview ${rtl ? "rtl" : ""}`} dir={rtl ? "rtl" : "ltr"}>
        {st.view === "class" && (
          <section className="tt-sheet">
            <SheetHead sub={`${active.name}${active.incharge ? "" : ""} — ${lbl("timetable", st.lang)}`} />
            <ClassGrid c={active} editable />
            <SheetFoot c={active} />
          </section>
        )}

        {st.view === "school" && (
          <section className="tt-sheet">
            <SheetHead sub={lbl("timetable", st.lang)} />
            <p className="tt-wsnote no-print">
              Rows are classes, columns are periods. Each box is filled from the <b>Class view</b>. When a class has a
              different subject on different days, both show with the day numbers, e.g. “Computer (1-3), Sports (4-5)”.
            </p>
            <WholeSchoolGrid />
            <SheetFoot />
          </section>
        )}

        {st.view === "teacher" && (
          teachers.length === 0 ? (
            <p className="tt-empty">Type teacher names in the class timetable to see each teacher&apos;s schedule here.</p>
          ) : teachers.map((t) => (
            <section className="tt-sheet" key={t.name}>
              <SheetHead sub={`${lbl("teacher", st.lang)}: ${t.name} — ${lbl("totalPeriods", st.lang)}: ${t.count}`} />
              <table className="tt-grid">
                <thead>
                  <tr>
                    <th className="tt-corner">{lbl("period", st.lang)}</th>
                    {st.periods.map((p) => (
                      <th key={p.id} className={p.isBreak ? "tt-break" : ""}>
                        <div className="tt-pname">{periodLabel(st.periods, p, st.lang)}</div>
                        <div className="tt-ptime">{fmt(p.start)}–{fmt(p.end)}</div>
                      </th>
                    ))}
                    <th className="tt-total">{lbl("total", st.lang)}</th>
                  </tr>
                </thead>
                <tbody>
                  {st.days.map((d, ri) => (
                    <tr key={d}>
                      <th className="tt-day">{dayLbl(d, st.lang)}</th>
                      {st.periods.map((p) => {
                        if (p.isBreak) return ri === 0 ? <td key={p.id} rowSpan={st.days.length} className="tt-break tt-breakcell">{lbl("break", st.lang)}</td> : null;
                        const items = t.grid[cellKey(d, p.id)] ?? [];
                        const clash = items.length > 1;
                        return (
                          <td key={p.id} className={clash ? "tt-clash" : ""}>
                            {items.map((it, i) => (
                              <div key={i}><div className="tt-sub-r">{it.className}</div>{it.subject && <div className="tt-tea-r">{it.subject}</div>}</div>
                            ))}
                          </td>
                        );
                      })}
                      <td className="tt-total">{teachPeriods.filter((p) => (t.grid[cellKey(d, p.id)] ?? []).length > 0).length}</td>
                    </tr>
                  ))}
                </tbody>
                <tfoot>
                  <tr>
                    <th className="tt-day">{lbl("weekly", st.lang)}</th>
                    <td colSpan={st.periods.length} />
                    <td className="tt-total">{t.count}</td>
                  </tr>
                </tfoot>
              </table>
              <SheetFoot />
            </section>
          ))
        )}
      </div>
    </div>
  );
}
