"use client";
// School Certificate Maker — School Leaving Certificate and Character Certificate for Pakistani
// schools, in English or Urdu, with the school's logo, an on-screen Urdu keyboard, and a layout that
// always fits on one page (A4, Letter or Legal). Saved in the browser; nothing is uploaded.

import { useEffect, useLayoutEffect, useRef, useState } from "react";
import { toUrdu } from "@/lib/urdu";

type Kind = "leaving" | "character";
type Lang = "en" | "ur";
type Paper = "A4" | "Letter" | "Legal";
type Gender = "m" | "f";
type Conduct = "excellent" | "very good" | "good" | "satisfactory";
type Frame = "classic" | "gold" | "simple";
// Optional parts the teacher can switch on or off on the printed certificate.
type ShowKey = "rollNo" | "admissionNo" | "certNo" | "issueDate" | "dob" | "contact" | "teacher" | "seal";
const SHOW_ALL: Record<ShowKey, boolean> = { rollNo: true, admissionNo: true, certNo: true, issueDate: true, dob: true, contact: true, teacher: true, seal: true };

interface State {
  kind: Kind; lang: Lang; paper: Paper; frame: Frame;
  school: string; address: string; phone: string; emis: string; logo: string; watermark: boolean;
  certNo: string; issueDate: string;
  name: string; father: string; gender: Gender; admissionNo: string; rollNo: string; dob: string;
  show: Record<ShowKey, boolean>;
  classIn: string; dateIn: string; classOut: string; dateOut: string; reason: string; dues: boolean;
  fromYear: string; toYear: string; klass: string; activities: string;
  conduct: Conduct; remarks: string;
  principal: string; teacher: string;
}

const KEY = "pb-certificate-v1";
const today = () => {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
};
const DEFAULT_STATE = (): State => ({
  kind: "leaving", lang: "en", paper: "A4", frame: "classic",
  school: "", address: "", phone: "", emis: "", logo: "", watermark: true,
  certNo: "", issueDate: today(),
  name: "", father: "", gender: "m", admissionNo: "", rollNo: "", dob: "",
  show: { ...SHOW_ALL },
  classIn: "", dateIn: "", classOut: "", dateOut: "", reason: "", dues: true,
  fromYear: "", toYear: "", klass: "", activities: "",
  conduct: "good", remarks: "",
  principal: "", teacher: "",
});

const PAPER_MM: Record<Paper, [number, number]> = { A4: [210, 297], Letter: [215.9, 279.4], Legal: [215.9, 355.6] };
const MM = 96 / 25.4; // px per mm on screen

const CONDUCT: Record<Conduct, { en: string; ur: string }> = {
  excellent: { en: "excellent", ur: "بہترین" },
  "very good": { en: "very good", ur: "بہت اچھا" },
  good: { en: "good", ur: "اچھا" },
  satisfactory: { en: "satisfactory", ur: "تسلی بخش" },
};

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const MONTHS_UR = ["جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون", "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"];
const ONES = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"];
const TENS = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
const ORD: Record<string, string> = { One: "First", Two: "Second", Three: "Third", Five: "Fifth", Eight: "Eighth", Nine: "Ninth", Twelve: "Twelfth" };
const under100 = (n: number) => (n < 20 ? ONES[n] : TENS[Math.floor(n / 10)] + (n % 10 ? "-" + ONES[n % 10] : ""));
const ordinal = (n: number) => {
  const w = under100(n);
  const parts = w.split("-");
  const last = parts.pop() as string;
  const o = ORD[last] ?? (last.endsWith("y") ? last.slice(0, -1) + "ieth" : last + "th");
  return [...parts, o].join("-");
};
const yearWords = (y: number) => {
  if (y >= 2000 && y < 2100) return "Two Thousand" + (y % 100 ? " " + under100(y % 100) : "");
  return under100(Math.floor(y / 100)) + " " + (y % 100 ? under100(y % 100) : "Hundred");
};
const parseDate = (s: string) => {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  return m ? { y: +m[1], mo: +m[2], d: +m[3] } : null;
};
const fmtDate = (s: string, lang: Lang) => {
  const p = parseDate(s);
  if (!p) return "";
  return lang === "ur" ? `${p.d} ${MONTHS_UR[p.mo - 1]} ${p.y}` : `${p.d} ${MONTHS[p.mo - 1]} ${p.y}`;
};
const dateInWords = (s: string) => {
  const p = parseDate(s);
  return p ? `${ordinal(p.d)} ${MONTHS[p.mo - 1]}, ${yearWords(p.y)}` : "";
};

// On-screen Urdu keyboard (for phones and computers without an Urdu keyboard).
const UR_LETTERS = "ا آ ب پ ت ٹ ث ج چ ح خ د ڈ ذ ر ڑ ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن ں و ہ ھ ء ی ے ئ ؤ ۔ ،".split(" ");

// Text fields that the Urdu keyboard can type into.
type TextKey = "school" | "address" | "name" | "father" | "classIn" | "classOut" | "reason" | "klass" | "activities" | "remarks" | "principal" | "teacher";

export function CertificateMaker({ initial }: { initial?: Partial<State> } = {}) {
  const [st, setSt] = useState<State>(() => ({ ...DEFAULT_STATE(), ...initial, show: { ...SHOW_ALL, ...(initial?.show ?? {}) } }));
  const [loaded, setLoaded] = useState(false);
  const [focusKey, setFocusKey] = useState<TextKey | null>(null);
  const [kbd, setKbd] = useState(false);
  const [busy, setBusy] = useState(false);
  const [scale, setScale] = useState(1);
  const [fit, setFit] = useState(1);
  const [fontTick, setFontTick] = useState(0);
  const holder = useRef<HTMLDivElement>(null);
  const sheet = useRef<HTMLDivElement>(null);
  const body = useRef<HTMLDivElement>(null);

  useEffect(() => {
    try {
      const raw = localStorage.getItem(KEY);
      // eslint-disable-next-line react-hooks/set-state-in-effect
      if (raw) { const saved = JSON.parse(raw) as Partial<State>; setSt({ ...DEFAULT_STATE(), ...saved, show: { ...SHOW_ALL, ...(saved.show ?? {}) } }); }
    } catch { /* ignore */ }
    setLoaded(true);
  }, []);
  useEffect(() => { if (loaded) try { localStorage.setItem(KEY, JSON.stringify(st)); } catch { /* ignore */ } }, [st, loaded]);

  // Fit again once the web fonts have loaded (they change the text size).
  useEffect(() => { document.fonts?.ready.then(() => setFontTick((t) => t + 1)).catch(() => {}); }, []);

  const set = <K extends keyof State>(k: K, v: State[K]) => setSt((s) => ({ ...s, [k]: v }));
  const ur = st.lang === "ur";
  const [wmm, hmm] = PAPER_MM[st.paper];

  // Scale the true-size sheet down to the width available on screen.
  useLayoutEffect(() => {
    const el = holder.current;
    if (!el) return;
    const ro = new ResizeObserver(() => setScale(Math.min(1, el.clientWidth / (wmm * MM))));
    ro.observe(el);
    return () => ro.disconnect();
  }, [wmm]);

  // Shrink the text until the whole certificate fits on one page.
  useLayoutEffect(() => {
    const el = body.current;
    if (!el) return;
    let f = 1;
    el.style.setProperty("--fit", "1");
    for (let i = 0; i < 30 && el.scrollHeight > el.clientHeight + 1 && f > 0.6; i++) {
      f -= 0.02;
      el.style.setProperty("--fit", String(f));
    }
    setFit(f);
  }, [st, wmm, hmm, fontTick]);

  const onLogo = (file?: File) => {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        // Keep the saved logo small (max 360 px) so it fits in the browser's storage.
        const k = Math.min(1, 360 / Math.max(img.width, img.height));
        const c = document.createElement("canvas");
        c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
        c.getContext("2d")?.drawImage(img, 0, 0, c.width, c.height);
        set("logo", c.toDataURL("image/png"));
      };
      img.src = String(reader.result);
    };
    reader.readAsDataURL(file);
  };

  const typeUr = (ch: string) => {
    if (!focusKey) return;
    setSt((s) => {
      const cur = String(s[focusKey] ?? "");
      const next = ch === "⌫" ? cur.slice(0, -1) : ch === "␣" ? cur + " " : ch === "✕" ? "" : cur + ch;
      return { ...s, [focusKey]: next };
    });
  };

  // Write the English names in Urdu letters (only fields that are not already in Urdu).
  const namesToUrdu = () => {
    const tr = (v: string) => (v && !/[\u0600-\u06FF]/.test(v) ? toUrdu(v) : v);
    setSt((s) => ({ ...s, school: tr(s.school), name: tr(s.name), father: tr(s.father), principal: tr(s.principal), teacher: tr(s.teacher) }));
  };

  const savePdf = async () => {
    const el = sheet.current;
    if (!el) return;
    setBusy(true);
    try {
      const jsMod = await import("jspdf");
      const JsPDF = (jsMod as { jsPDF?: typeof import("jspdf").jsPDF; default?: typeof import("jspdf").jsPDF }).jsPDF ?? (jsMod as { default: typeof import("jspdf").jsPDF }).default;
      const h2c = (await import("html2canvas-pro")).default;
      await document.fonts?.ready;
      // The on-screen preview is shrunk with a CSS scale. html2canvas places each word using the
      // shrunk positions but draws it at full size, so the words pile on top of each other. Capture
      // a copy of the page with the scale removed, in a window wide enough for the full-size sheet.
      const widthPx = Math.ceil(el.offsetWidth);
      const canvas = await h2c(el, {
        scale: 2.5,
        backgroundColor: "#ffffff",
        windowWidth: Math.max(window.innerWidth, widthPx + 40),
        onclone: (doc) => {
          const sc = doc.querySelector<HTMLElement>(".cm-scale");
          if (sc) sc.style.transform = "none";
          const holder = doc.querySelector<HTMLElement>(".cm-holder");
          if (holder) { holder.style.height = "auto"; holder.style.overflow = "visible"; holder.style.position = "static"; }
        },
      });
      const pdf = new JsPDF({ orientation: "portrait", unit: "mm", format: [wmm, hmm] });
      pdf.addImage(canvas.toDataURL("image/jpeg", 0.95), "JPEG", 0, 0, wmm, hmm);
      const who = (st.name || "student").trim().replace(/[^\w\u0600-\u06FF ]+/g, "");
      pdf.save(`${st.kind === "leaving" ? "School leaving certificate" : "Character certificate"} - ${who}.pdf`);
    } catch { window.print(); } finally { setBusy(false); }
  };

  // ---- certificate wording ----
  const c = CONDUCT[st.conduct];
  const blank = (v: string, w = 6) => (v.trim() ? v.trim() : "_".repeat(w * 2));
  const he = st.gender === "m" ? "He" : "She";
  const his = st.gender === "m" ? "His" : "Her";
  const sonOf = st.gender === "m" ? "son of" : "daughter of";
  const walad = st.gender === "m" ? "ولد" : "دختر";
  const student = st.gender === "m" ? "طالب علم" : "طالبہ";
  const rahe = st.gender === "m" ? "رہے" : "رہیں";

  const title = st.kind === "leaving"
    ? (ur ? "سکول چھوڑنے کا سرٹیفکیٹ" : "School Leaving Certificate")
    : (ur ? "کردار کا سرٹیفکیٹ" : "Character Certificate");

  // Admission No. / Roll No., only the ones switched on and filled in.
  const adm = st.show.admissionNo ? st.admissionNo.trim() : "";
  const roll = st.show.rollNo ? st.rollNo.trim() : "";
  const idsEn = [adm && `Admission No. ${adm}`, roll && `Roll No. ${roll}`].filter(Boolean).join(", ");
  const idsUr = [adm && `داخلہ نمبر ${adm}`, roll && `رول نمبر ${roll}`].filter(Boolean).join("، ");
  const showDob = st.show.dob;

  let paras: string[] = [];
  if (st.kind === "leaving") {
    if (!ur) {
      paras = [
        `This is to certify that ${blank(st.name)}, ${sonOf} ${blank(st.father)}, was a bonafide student of this school${idsEn ? ` vide ${idsEn}` : ""}.`,
        `${he} was admitted to Class ${blank(st.classIn, 3)} on ${blank(fmtDate(st.dateIn, "en"), 5)} and left the school from Class ${blank(st.classOut, 3)} on ${blank(fmtDate(st.dateOut, "en"), 5)}.`,
        ...(showDob ? [st.dob ? `${his} date of birth according to the school record is ${fmtDate(st.dob, "en")} (${dateInWords(st.dob)}).` : `${his} date of birth according to the school record is ${blank("", 8)}.`] : []),
        `${st.dues ? `${he} has paid all school dues. ` : ""}${his} conduct and character during the stay at the school remained ${c.en}.${st.reason.trim() ? ` Reason for leaving: ${st.reason.trim()}.` : ""}`,
        st.remarks.trim() ? st.remarks.trim() : `We wish ${st.gender === "m" ? "him" : "her"} every success in life.`,
      ];
    } else {
      paras = [
        `تصدیق کی جاتی ہے کہ ${blank(st.name)} ${walad} ${blank(st.father)} اس سکول کے باقاعدہ ${student} ${rahe}${idsUr ? `، ${idsUr}` : ""}۔`,
        `ان کا داخلہ بتاریخ ${blank(fmtDate(st.dateIn, "ur"), 5)} جماعت ${blank(st.classIn, 3)} میں ہوا اور انہوں نے بتاریخ ${blank(fmtDate(st.dateOut, "ur"), 5)} جماعت ${blank(st.classOut, 3)} سے سکول چھوڑا۔`,
        ...(showDob ? [`سکول ریکارڈ کے مطابق ان کی تاریخ پیدائش ${st.dob ? fmtDate(st.dob, "ur") : blank("", 8)} ہے۔`] : []),
        `${st.dues ? "تمام واجبات ادا کر دیے گئے ہیں۔ " : ""}سکول میں قیام کے دوران ان کا چال چلن ${c.ur} رہا۔${st.reason.trim() ? ` سکول چھوڑنے کی وجہ: ${st.reason.trim()}۔` : ""}`,
        st.remarks.trim() ? st.remarks.trim() : "ہم ان کی آئندہ زندگی میں کامیابی کے لیے دعاگو ہیں۔",
      ];
    }
  } else {
    const years = st.fromYear || st.toYear;
    if (!ur) {
      paras = [
        `This is to certify that ${blank(st.name)}, ${sonOf} ${blank(st.father)}, has been a student of this school${years ? ` from ${blank(st.fromYear, 2)} to ${blank(st.toYear, 2)}` : ""}${st.klass.trim() ? ` and studied in Class ${st.klass.trim()}` : ""}${idsEn ? ` (${idsEn})` : ""}.`,
        `During this period ${st.gender === "m" ? "he" : "she"} bore a ${c.en} moral character and was regular and punctual in studies.${st.activities.trim() ? ` ${he} also took part in ${st.activities.trim()}.` : ""}`,
        `To the best of my knowledge, ${st.gender === "m" ? "he" : "she"} has not taken part in any activity against the state or the discipline of the school.`,
        st.remarks.trim() ? st.remarks.trim() : `I wish ${st.gender === "m" ? "him" : "her"} every success in life.`,
      ];
    } else {
      paras = [
        `تصدیق کی جاتی ہے کہ ${blank(st.name)} ${walad} ${blank(st.father)}${years ? ` سال ${blank(st.fromYear, 2)} تا ${blank(st.toYear, 2)}` : ""} اس سکول میں زیرِ تعلیم ${rahe}${st.klass.trim() ? ` اور جماعت ${st.klass.trim()} میں تعلیم حاصل کی` : ""}${idsUr ? ` (${idsUr})` : ""}۔`,
        `اس عرصے میں ان کا اخلاق و کردار ${c.ur} رہا اور وہ تعلیم میں باقاعدہ اور وقت کے پابند ${rahe}۔${st.activities.trim() ? ` انہوں نے ${st.activities.trim()} میں بھی حصہ لیا۔` : ""}`,
        "میری معلومات کے مطابق انہوں نے کبھی ریاست یا سکول کے نظم و ضبط کے خلاف کسی سرگرمی میں حصہ نہیں لیا۔",
        st.remarks.trim() ? st.remarks.trim() : "میں ان کی آئندہ زندگی میں کامیابی کے لیے دعاگو ہوں۔",
      ];
    }
  }

  const L = (en: string, u: string) => (ur ? u : en);
  const hasUr = (v: string) => /[\u0600-\u06FF]/.test(v);
  // Open the Urdu keyboard for one box (it shows right under that box's row).
  const openKbd = (k: TextKey) => (e: React.MouseEvent) => {
    e.preventDefault();
    if (kbd && focusKey === k) { setKbd(false); return; }
    setFocusKey(k); setKbd(true);
    document.getElementById(`cm-in-${k}`)?.focus();
  };
  const field = (k: TextKey, label: string, ph?: string) => {
    const v = String(st[k] ?? "");
    return (
      <div className="cm-field">
        <span className="cm-lbl">
          <label htmlFor={`cm-in-${k}`}>{label}</label>
          <button type="button" className={`cm-kbtn ${kbd && focusKey === k ? "on" : ""}`} title="Urdu keyboard" onMouseDown={openKbd(k)}>اردو ⌨</button>
        </span>
        <input
          id={`cm-in-${k}`}
          value={v}
          placeholder={ph}
          dir={ur || hasUr(v) ? "rtl" : "auto"}
          lang={ur ? "ur" : "en"}
          className={ur || hasUr(v) ? "cm-ur-in" : ""}
          onFocus={() => setFocusKey(k)}
          onChange={(e) => set(k, e.target.value)}
        />
      </div>
    );
  };
  // On/off switch for an optional part of the certificate.
  const showBox = (k: ShowKey, label = "Show") => (
    <label className="cm-show" title="Show this on the certificate">
      <input type="checkbox" checked={st.show[k]} onChange={(e) => setSt((s) => ({ ...s, show: { ...s.show, [k]: e.target.checked } }))} /> {label}
    </label>
  );
  const optField = (k: "rollNo" | "admissionNo" | "certNo", label: string) => (
    <div className={`cm-field cm-sm ${st.show[k] ? "" : "cm-off"}`}>
      <span className="cm-lbl"><label htmlFor={`cm-in-${k}`}>{label}</label>{showBox(k)}</span>
      <input id={`cm-in-${k}`} value={st[k]} disabled={!st.show[k]} onChange={(e) => set(k, e.target.value)} />
    </div>
  );
  // The Urdu keyboard, drawn under the row whose box is being typed in.
  const kbdUnder = (keys: TextKey[]) => (kbd && focusKey && keys.includes(focusKey) ? (
    <div className="cm-urkbd">
      <div className="cm-urkbd-tip">Urdu keyboard: typing in the box you clicked. <button type="button" className="cm-kclose" onMouseDown={(e) => { e.preventDefault(); setKbd(false); }}>Close</button></div>
      <div className="cm-urkbd-keys">
        {UR_LETTERS.map((ch) => <button type="button" key={ch} className="cm-urk" onMouseDown={(e) => { e.preventDefault(); typeUr(ch); }}>{ch}</button>)}
        <button type="button" className="cm-urk wide" onMouseDown={(e) => { e.preventDefault(); typeUr("␣"); }}>space</button>
        <button type="button" className="cm-urk wide" onMouseDown={(e) => { e.preventDefault(); typeUr("⌫"); }}>⌫</button>
        <button type="button" className="cm-urk wide" onMouseDown={(e) => { e.preventDefault(); typeUr("✕"); }}>clear</button>
      </div>
    </div>
  ) : null);
  const dateField = (k: "dob" | "dateIn" | "dateOut" | "issueDate", label: string) => {
    const opt = k === "dob" || k === "issueDate";
    const on = !opt || st.show[k as ShowKey];
    return (
      <div className={`cm-field cm-sm ${on ? "" : "cm-off"}`}>
        <span className="cm-lbl"><label htmlFor={`cm-in-${k}`}>{label}</label>{opt && showBox(k as ShowKey)}</span>
        <input id={`cm-in-${k}`} type="date" value={st[k]} disabled={!on} onChange={(e) => set(k, e.target.value)} />
      </div>
    );
  };

  return (
    <div className="cmk">
      <style>{`@page { size: ${st.paper} portrait; margin: 0; }`}</style>

      <div className="cm-controls no-print">
        <div className="cm-tabs">
          <button type="button" className={st.kind === "leaving" ? "on" : ""} onClick={() => set("kind", "leaving")}>School Leaving Certificate</button>
          <button type="button" className={st.kind === "character" ? "on" : ""} onClick={() => set("kind", "character")}>Character Certificate</button>
        </div>

        <div className="cm-row">
          <label className="cm-field cm-sm"><span>Language</span>
            <select value={st.lang} onChange={(e) => set("lang", e.target.value as Lang)}>
              <option value="en">English</option><option value="ur">اردو (Urdu)</option>
            </select>
          </label>
          <label className="cm-field cm-sm"><span>Paper size</span>
            <select value={st.paper} onChange={(e) => set("paper", e.target.value as Paper)}>
              <option>A4</option><option>Letter</option><option>Legal</option>
            </select>
          </label>
          <label className="cm-field cm-sm"><span>Border</span>
            <select value={st.frame} onChange={(e) => set("frame", e.target.value as Frame)}>
              <option value="classic">Classic green</option><option value="gold">Gold</option><option value="simple">Simple black</option>
            </select>
          </label>
        </div>

        <h3>School</h3>
        <div className="cm-row">
          {field("school", L("School name", "سکول کا نام"), "Govt. High School ...")}
          {field("address", L("Address", "پتہ"), "City, District")}
        </div>
        {kbdUnder(["school", "address"])}
        <div className="cm-row">
          <div className={`cm-field cm-sm ${st.show.contact ? "" : "cm-off"}`}><span className="cm-lbl"><label htmlFor="cm-in-phone">Phone</label>{showBox("contact")}</span><input id="cm-in-phone" value={st.phone} disabled={!st.show.contact} onChange={(e) => set("phone", e.target.value)} /></div>
          <div className={`cm-field cm-sm ${st.show.contact ? "" : "cm-off"}`}><span className="cm-lbl"><label htmlFor="cm-in-emis">EMIS / Reg. No.</label></span><input id="cm-in-emis" value={st.emis} disabled={!st.show.contact} onChange={(e) => set("emis", e.target.value)} /></div>
          <label className="cm-field cm-logo"><span>School logo</span>
            <input type="file" accept="image/*" onChange={(e) => onLogo(e.target.files?.[0])} />
          </label>
          {st.logo && (
            <div className="cm-logoctl">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={st.logo} alt="Logo" />
              <label className="cm-chk"><input type="checkbox" checked={st.watermark} onChange={(e) => set("watermark", e.target.checked)} /> Faint logo behind text</label>
              <button type="button" className="cm-btn ghost sm" onClick={() => set("logo", "")}>Remove logo</button>
            </div>
          )}
        </div>

        <h3>Student</h3>
        <div className="cm-row">
          {field("name", L("Student name", "طالب علم کا نام"))}
          {field("father", L("Father's name", "والد کا نام"))}
          <label className="cm-field cm-sm"><span>Boy / Girl</span>
            <select value={st.gender} onChange={(e) => set("gender", e.target.value as Gender)}>
              <option value="m">Boy</option><option value="f">Girl</option>
            </select>
          </label>
        </div>
        {kbdUnder(["name", "father"])}
        <div className="cm-row">
          {optField("rollNo", "Roll No.")}
          {optField("admissionNo", "Admission No.")}
          {optField("certNo", "Certificate No.")}
          {st.kind === "leaving" && dateField("dob", "Date of birth")}
          {dateField("issueDate", "Date of issue")}
        </div>

        {st.kind === "leaving" ? (
          <>
            <div className="cm-row">
              {field("classIn", L("Admitted in class", "داخلے کی جماعت"), "1st")}
              {dateField("dateIn", "Date of admission")}
              {field("classOut", L("Left from class", "جماعت جس سے چھوڑا"), "10th")}
              {dateField("dateOut", "Date of leaving")}
            </div>
            {kbdUnder(["classIn", "classOut"])}
            <div className="cm-row">
              {field("reason", L("Reason for leaving (optional)", "سکول چھوڑنے کی وجہ (اختیاری)"), "Passed the Matric exam")}
              <label className="cm-chk"><input type="checkbox" checked={st.dues} onChange={(e) => set("dues", e.target.checked)} /> All dues paid</label>
            </div>
            {kbdUnder(["reason"])}
          </>
        ) : (
          <>
          <div className="cm-row">
            <label className="cm-field cm-sm"><span>From year</span><input inputMode="numeric" value={st.fromYear} onChange={(e) => set("fromYear", e.target.value)} placeholder="2021" /></label>
            <label className="cm-field cm-sm"><span>To year</span><input inputMode="numeric" value={st.toYear} onChange={(e) => set("toYear", e.target.value)} placeholder="2026" /></label>
            {field("klass", L("Class", "جماعت"), "10th")}
            {field("activities", L("Activities (optional)", "سرگرمیاں (اختیاری)"), "debates and sports")}
          </div>
          {kbdUnder(["klass", "activities"])}
          </>
        )}

        <div className="cm-row">
          <label className="cm-field cm-sm"><span>Conduct</span>
            <select value={st.conduct} onChange={(e) => set("conduct", e.target.value as Conduct)}>
              {(Object.keys(CONDUCT) as Conduct[]).map((k) => <option key={k} value={k}>{CONDUCT[k].en} / {CONDUCT[k].ur}</option>)}
            </select>
          </label>
          {field("remarks", L("Last line (optional, replaces the good wishes)", "آخری سطر (اختیاری)"))}
        </div>
        {kbdUnder(["remarks"])}

        <h3>Signatures</h3>
        <div className="cm-row">
          {field("teacher", L("Class teacher name (optional)", "کلاس ٹیچر کا نام (اختیاری)"))}
          {field("principal", L("Principal / Head name", "پرنسپل / ہیڈ کا نام"))}
        </div>
        <div className="cm-row cm-shows">
          <span>On the certificate:</span>
          {showBox("teacher", "Class teacher signature")}
          {showBox("seal", "School seal circle")}
        </div>
        {kbdUnder(["teacher", "principal"])}

        <div className="cm-actions">
          {ur && <button type="button" className="cm-btn ghost" onClick={namesToUrdu}>Write names in Urdu</button>}
          <button type="button" className="cm-btn ghost" onMouseDown={openKbd(focusKey ?? "name")}>{kbd ? "Hide" : "Show"} اردو کی بورڈ</button>
          <button type="button" className="cm-btn gold" onClick={savePdf} disabled={busy}>{busy ? "Making PDF…" : "Save PDF"}</button>
          <button type="button" className="cm-btn" onClick={() => window.print()}>Print</button>
          <button type="button" className="cm-btn ghost sm" onClick={() => { if (confirmClear()) setSt({ ...DEFAULT_STATE(), show: st.show, school: st.school, address: st.address, phone: st.phone, emis: st.emis, logo: st.logo, principal: st.principal, lang: st.lang, paper: st.paper, frame: st.frame, kind: st.kind }); }}>New student</button>
        </div>
        {fit < 0.75 && <p className="cm-note">The text is long, so it has been made smaller to fit on one page. Shorter remarks will print larger.</p>}
      </div>

      <div className="cm-holder" ref={holder} style={{ height: hmm * MM * scale }}>
        <div className="cm-scale" style={{ transform: `scale(${scale})`, width: `${wmm}mm`, height: `${hmm}mm` }}>
          <div ref={sheet} className={`cm-sheet frame-${st.frame} ${ur ? "rtl" : ""}`} style={{ width: `${wmm}mm`, height: `${hmm}mm` }} dir={ur ? "rtl" : "ltr"}>
            <div className="cm-border">
              {st.logo && st.watermark && (
                // eslint-disable-next-line @next/next/no-img-element
                <img className="cm-wm" src={st.logo} alt="" aria-hidden="true" />
              )}
              <div className="cm-body" ref={body}>
                <header className={`cm-head ${st.logo ? "has-logo" : ""}`}>
                  {st.logo && (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img className="cm-logo" src={st.logo} alt="" />
                  )}
                  <div className="cm-school">
                    <h1>{st.school.trim() || L("Your School Name", "سکول کا نام")}</h1>
                    {st.address.trim() && <p>{st.address.trim()}</p>}
                    {st.show.contact && (st.phone.trim() || st.emis.trim()) && (
                      <p className="cm-small">
                        {st.phone.trim() && <>{L("Phone", "فون")}: <bdi>{st.phone.trim()}</bdi></>}
                        {st.phone.trim() && st.emis.trim() && " · "}
                        {st.emis.trim() && <>{L("EMIS / Reg. No.", "ای ایم آئی ایس / رجسٹریشن نمبر")}: <bdi>{st.emis.trim()}</bdi></>}
                      </p>
                    )}
                  </div>
                  {st.logo && <span className="cm-logo-pad" aria-hidden="true" />}
                </header>
                <div className="cm-meta">
                  {st.show.certNo && <span>{L("Certificate No.", "سرٹیفکیٹ نمبر")}: <bdi>{st.certNo.trim() || "______"}</bdi></span>}
                  {st.show.issueDate && <span className="cm-date">{L("Date", "تاریخ")}: <bdi>{fmtDate(st.issueDate, st.lang) || "______"}</bdi></span>}
                </div>
                <h2 className="cm-title"><span>{title}</span></h2>
                <div className="cm-text">
                  {paras.map((p, i) => <p key={i}>{p}</p>)}
                </div>
                <footer className="cm-sign">
                  {st.show.teacher ? <div><span className="cm-line" />{L("Class Teacher", "کلاس ٹیچر")}{st.teacher.trim() && <small>{st.teacher.trim()}</small>}</div> : <div />}
                  {st.show.seal ? <div className="cm-seal">{L("School Seal", "مہر")}</div> : null}
                  <div><span className="cm-line" />{L("Principal / Head", "پرنسپل / ہیڈ")}{st.principal.trim() && <small>{st.principal.trim()}</small>}</div>
                </footer>
              </div>
            </div>
          </div>
        </div>
      </div>
      <p className="cm-saved no-print">Your entries are saved in this browser only. Nothing is uploaded.</p>
    </div>
  );
}

function confirmClear(): boolean {
  try { return window.confirm("Clear the student details for a new certificate? School details and logo stay."); } catch { return true; }
}
