"use client";
// School Certificate Maker — School Leaving Certificate and Character Certificate for Pakistani
// schools, in English or Urdu, with the school's logo, an on-screen Urdu keyboard, and a layout that
// always fits on one page (A4, Letter or Legal). Saved in the browser; nothing is uploaded.

import { useEffect, useLayoutEffect, useRef, useState, type ReactNode } from "react";
import { toUrdu } from "@/lib/urdu";

type Kind = "leaving" | "character";
type Lang = "en" | "ur";
type Paper = "A4" | "Letter" | "Legal";
type Gender = "m" | "f";
type Conduct = "excellent" | "very good" | "good" | "satisfactory";
type Frame = "classic" | "gold" | "simple";
// Optional parts the teacher can switch on or off on the printed certificate.
type ShowKey = "rollNo" | "admissionNo" | "certNo" | "issueDate" | "dob" | "contact" | "teacher" | "seal" | "photo";
const SHOW_ALL: Record<ShowKey, boolean> = { rollNo: true, admissionNo: true, certNo: true, issueDate: true, dob: true, contact: true, teacher: true, seal: true, photo: true };

interface State {
  kind: Kind; lang: Lang; paper: Paper; frame: Frame;
  school: string; address: string; phone: string; emis: string; logo: string; watermark: boolean; photo: string;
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
  school: "", address: "", phone: "", emis: "", logo: "", watermark: true, photo: "",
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

// Common Pakistani names and school words, so the automatic Urdu is spelt the usual way
// (the general converter writes by sound). Keys are lowercase, without dots.
const NAME_UR: Record<string, string> = {
  ali: "علی", raza: "رضا", hassan: "حسن", hasan: "حسن", hussain: "حسین", husain: "حسین", ahmed: "احمد", ahmad: "احمد",
  muhammad: "محمد", mohammad: "محمد", muhammed: "محمد", mohd: "محمد", umar: "عمر", omar: "عمر", usman: "عثمان", bilal: "بلال",
  hamza: "حمزہ", abdullah: "عبداللہ", rehman: "رحمان", rahman: "رحمان", khan: "خان", iqbal: "اقبال", akram: "اکرم",
  aslam: "اسلم", asif: "آصف", arif: "عارف", tariq: "طارق", mahmood: "محمود", mehmood: "محمود", mahmud: "محمود",
  shahid: "شاہد", zahid: "زاہد", javed: "جاوید", javaid: "جاوید", imran: "عمران", kamran: "کامران", nasir: "ناصر",
  yasir: "یاسر", saeed: "سعید", rashid: "رشید", majid: "ماجد", khalid: "خالد", waqas: "وقاص", faisal: "فیصل",
  adeel: "عدیل", nadeem: "ندیم", naveed: "نوید", asad: "اسد", saad: "سعد", haider: "حیدر", abbas: "عباس",
  irfan: "عرفان", rizwan: "رضوان", sajid: "ساجد", shoaib: "شعیب", zubair: "زبیر", junaid: "جنید", farhan: "فرحان",
  hamid: "حامد", ayesha: "عائشہ", aisha: "عائشہ", fatima: "فاطمہ", zainab: "زینب", maryam: "مریم", mariam: "مریم",
  khadija: "خدیجہ", amna: "آمنہ", sana: "ثنا", hira: "حرا", iqra: "اقرا", nasreen: "نسرین", parveen: "پروین",
  perveen: "پروین", shazia: "شازیہ", rubina: "روبینہ", asma: "اسماء", sadia: "سعدیہ", bushra: "بشریٰ", saima: "صائمہ",
  uzma: "عظمیٰ", nadia: "نادیہ", bibi: "بی بی", begum: "بیگم", akhtar: "اختر", butt: "بٹ", malik: "ملک",
  chaudhry: "چوہدری", chaudhary: "چوہدری", rana: "رانا", sheikh: "شیخ", shaikh: "شیخ", qureshi: "قریشی",
  siddiqui: "صدیقی", mian: "میاں", latif: "لطیف", aziz: "عزیز", noor: "نور", nawaz: "نواز", sharif: "شریف",
  ghulam: "غلام", rasool: "رسول", rasul: "رسول", mustafa: "مصطفیٰ", ibrahim: "ابراہیم", ismail: "اسماعیل",
  yousaf: "یوسف", yousuf: "یوسف", yusuf: "یوسف", zeeshan: "ذیشان", danish: "دانش", talha: "طلحہ", huzaifa: "حذیفہ",
  mr: "جناب", mrs: "محترمہ", ms: "محترمہ", miss: "مس", dr: "ڈاکٹر", prof: "پروفیسر", sir: "سر", madam: "میڈم",
  govt: "گورنمنٹ", government: "گورنمنٹ", school: "سکول", high: "ہائی", girls: "گرلز", boys: "بوائز", public: "پبلک",
  model: "ماڈل", elementary: "ایلیمنٹری", primary: "پرائمری", secondary: "سیکنڈری", higher: "ہائر", college: "کالج",
  academy: "اکیڈمی", islamia: "اسلامیہ", grammar: "گرامر", town: "ٹاؤن", city: "سٹی", colony: "کالونی",
  district: "ضلع", tehsil: "تحصیل", village: "گاؤں", chak: "چک", no: "نمبر",
};
const hasUrdu = (v: string) => /[\u0600-\u06FF]/.test(v);
// English → Urdu letters for names and places (text already in Urdu stays as it is).
const autoUr = (v: string) => {
  if (!v.trim() || hasUrdu(v)) return v;
  return v.split(/(\s+|,)/).map((tok) => {
    if (!tok.trim()) return tok;
    if (tok === ",") return "،";
    const key = tok.replace(/\./g, "").toLowerCase();
    return NAME_UR[key] ?? toUrdu(tok);
  }).join("").replace(/\s+/g, " ").replace(/ ،/g, "،").trim();
};
const CLASS_UR = ["", "اول", "دوم", "سوم", "چہارم", "پنجم", "ششم", "ہفتم", "ہشتم", "نہم", "دہم", "یازدہم", "دوازدہم"];
// "10th" → دہم, "Nursery" → نرسری; anything else goes through autoUr.
const classUr = (v: string) => {
  const t = v.trim();
  const m = /^(\d{1,2})(st|nd|rd|th)?$/i.exec(t);
  if (m && CLASS_UR[+m[1]]) return CLASS_UR[+m[1]];
  const named: Record<string, string> = { nursery: "نرسری", prep: "پریپ", kg: "کے جی", "k.g": "کے جی", playgroup: "پلے گروپ", ece: "ای سی ای" };
  return named[t.toLowerCase()] ?? autoUr(t);
};

// Activities and reasons: common phrases in proper Urdu (a word-by-word sound copy reads wrong).
const PHRASE_UR: Record<string, string> = {
  "quran recitation": "قراءت", "recitation of quran": "قراءت", "qirat": "قراءت", "qiraat": "قراءت", "tilawat": "تلاوت",
  "naat": "نعت خوانی", "naat khawani": "نعت خوانی", "naat khwani": "نعت خوانی", "hamd": "حمد", "azan": "اذان",
  "debate": "تقریری مقابلوں", "debates": "تقریری مقابلوں", "debating": "تقریری مقابلوں", "speech": "تقریر",
  "speech competition": "تقریری مقابلے", "speech competitions": "تقریری مقابلوں", "declamation": "تقریری مقابلوں",
  "quiz": "کوئز مقابلوں", "quiz competition": "کوئز مقابلے", "quiz competitions": "کوئز مقابلوں",
  "essay writing": "مضمون نویسی", "essay": "مضمون نویسی", "poetry": "شاعری", "bait bazi": "بیت بازی", "drama": "ڈرامے",
  "sports": "کھیلوں", "games": "کھیلوں", "sports day": "کھیلوں کے دن", "athletics": "ایتھلیٹکس", "race": "دوڑ",
  "cricket": "کرکٹ", "football": "فٹ بال", "hockey": "ہاکی", "badminton": "بیڈمنٹن", "volleyball": "والی بال",
  "table tennis": "ٹیبل ٹینس", "tennis": "ٹینس", "chess": "شطرنج", "kabaddi": "کبڈی", "swimming": "تیراکی",
  "scouting": "اسکاؤٹنگ", "scouts": "اسکاؤٹنگ", "girl guides": "گرل گائیڈز", "guides": "گرل گائیڈز",
  "science fair": "سائنس میلے", "science exhibition": "سائنس نمائش", "exhibition": "نمائش", "art": "آرٹ",
  "drawing": "ڈرائنگ", "painting": "مصوری", "calligraphy": "خطاطی", "computer": "کمپیوٹر", "tree plantation": "شجرکاری",
  "plantation": "شجرکاری", "cleanliness drive": "صفائی مہم", "blood donation": "خون کے عطیات", "annual function": "سالانہ تقریب",
  "prize distribution": "تقسیمِ انعامات", "milad": "میلاد", "independence day": "یومِ آزادی", "pakistan day": "یومِ پاکستان",
  "co-curricular activities": "ہم نصابی سرگرمیوں", "extra curricular activities": "ہم نصابی سرگرمیوں", "class monitor": "کلاس مانیٹر",
  "prefect": "پریفیکٹ", "head boy": "ہیڈ بوائے", "head girl": "ہیڈ گرل", "competitions": "مقابلوں", "competition": "مقابلے",
  // reasons for leaving
  "passed the matric exam": "میٹرک کا امتحان پاس کر لیا", "passed matric": "میٹرک پاس کر لیا", "matric passed": "میٹرک پاس کر لیا",
  "passed the middle exam": "مڈل کا امتحان پاس کر لیا", "passed middle": "مڈل پاس کر لیا", "passed the primary exam": "پرائمری کا امتحان پاس کر لیا",
  "completed school": "سکول کی تعلیم مکمل کر لی", "school completed": "سکول کی تعلیم مکمل کر لی", "transfer of father": "والد کا تبادلہ",
  "father's transfer": "والد کا تبادلہ", "fathers transfer": "والد کا تبادلہ", "father transfer": "والد کا تبادلہ",
  "shifted to another city": "دوسرے شہر منتقلی", "shifting": "رہائش کی منتقلی", "change of residence": "رہائش کی تبدیلی",
  "on parents request": "والدین کی درخواست پر", "on parents' request": "والدین کی درخواست پر", "parents request": "والدین کی درخواست پر",
  "admission in another school": "دوسرے سکول میں داخلہ", "higher studies": "اعلیٰ تعلیم", "for higher studies": "اعلیٰ تعلیم کے لیے",
};
// "cricket, debates and naat" → "کرکٹ، تقریری مقابلوں اور نعت خوانی". Unknown words fall back to autoUr.
const phraseUr = (v: string) => {
  const t = v.trim();
  if (!t || hasUrdu(t)) return t;
  const low = t.toLowerCase().replace(/\s+/g, " ").replace(/[.]+$/, "");
  if (PHRASE_UR[low]) return PHRASE_UR[low];
  const items = low.split(/\s*(?:,|&|\band\b)\s*/).filter(Boolean);
  const one = (it: string) => {
    if (PHRASE_UR[it]) return PHRASE_UR[it];
    const words = it.split(" ");
    const out: string[] = [];
    for (let i = 0; i < words.length; i++) {
      const two = words[i + 1] ? `${words[i]} ${words[i + 1]}` : "";
      if (two && PHRASE_UR[two]) { out.push(PHRASE_UR[two]); i++; continue; }
      out.push(PHRASE_UR[words[i]] ?? autoUr(words[i]));
    }
    return out.join(" ");
  };
  const ur = items.map(one);
  return ur.length > 1 ? `${ur.slice(0, -1).join("، ")} اور ${ur[ur.length - 1]}` : ur[0] ?? "";
};
// Fields that are shown in Urdu automatically in Urdu mode, and how each is turned into Urdu.
const NAMEISH: string[] = ["school", "address", "name", "father", "teacher", "principal", "classIn", "classOut", "klass", "activities", "reason"];
const toUrFor = (k: string, v: string) =>
  k === "classIn" || k === "classOut" || k === "klass" ? classUr(v) : k === "activities" || k === "reason" ? phraseUr(v) : autoUr(v);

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
  const schoolH1 = useRef<HTMLHeadingElement>(null);
  const titleEl = useRef<HTMLSpanElement>(null);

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
    // Keep the school name on one line: make it smaller until it fits the width.
    const h = schoolH1.current;
    if (h) {
      h.style.fontSize = "";
      const base = parseFloat(getComputedStyle(h).fontSize);
      for (let k = 1; k > 0.45 && h.scrollWidth > h.clientWidth + 1; k -= 0.03) h.style.fontSize = `${base * k}px`;
    }
    // Same for the certificate's name (the heading in the coloured band).
    const t = titleEl.current;
    if (t) {
      t.style.fontSize = "";
      const base = parseFloat(getComputedStyle(t).fontSize);
      for (let k = 1; k > 0.6 && t.scrollWidth > t.clientWidth + 1; k -= 0.02) t.style.fontSize = `${base * k}px`;
    }
    setFit(f);
  }, [st, wmm, hmm, fontTick]);

  const onImage = (key: "logo" | "photo", max: number, file?: File) => {
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {
      const img = new Image();
      img.onload = () => {
        // Keep the saved picture small so it fits in the browser's storage.
        const k = Math.min(1, max / Math.max(img.width, img.height));
        const c = document.createElement("canvas");
        c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
        c.getContext("2d")?.drawImage(img, 0, 0, c.width, c.height);
        set(key, key === "photo" ? c.toDataURL("image/jpeg", 0.88) : c.toDataURL("image/png"));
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
  // Display value: in Urdu mode names, places and classes are shown in Urdu automatically.
  const dName = (v: string) => (ur ? autoUr(v.trim()) : v.trim());
  const dClass = (v: string) => (ur ? classUr(v) : v.trim());
  // A filled-in value with a dotted line under it (an empty one shows just the dotted line).
  const V = (v: string, w = 30): ReactNode => {
    const t = v.trim();
    if (!t) return <span className="cm-v cm-blank" style={{ minWidth: `calc(${w}mm * var(--fit))` }} />;
    // Each word gets its own dotted line (and so does each space), so a value that wraps onto the
    // next line keeps the dotted line under its words only, in the PDF as well as on screen.
    const words = t.split(/\s+/);
    return (
      <bdi className={`cm-vv ${hasUrdu(t) && !ur ? "cm-urv" : ""}`}>
        {words.map((wd, i) => (
          <span key={i}>{i > 0 && <span className="cm-v cm-sp"> </span>}<span className="cm-v">{wd}</span></span>
        ))}
      </bdi>
    );
  };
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
  const idsEn: ReactNode = (adm || roll) ? <>{adm && <>Admission No. {V(adm)}</>}{adm && roll && ", "}{roll && <>Roll No. {V(roll)}</>}</> : null;
  const idsUr: ReactNode = (adm || roll) ? <>{adm && <>داخلہ نمبر {V(adm)}</>}{adm && roll && "، "}{roll && <>رول نمبر {V(roll)}</>}</> : null;
  const showDob = st.show.dob;
  const name = V(dName(st.name)), father = V(dName(st.father));
  const reason = ur ? phraseUr(st.reason) : st.reason.trim(), acts = ur ? phraseUr(st.activities) : st.activities.trim(), remarks = st.remarks.trim();
  const him = st.gender === "m" ? "him" : "her", heL = st.gender === "m" ? "he" : "she";

  let paras: ReactNode[] = [];
  if (st.kind === "leaving") {
    if (!ur) {
      paras = [
        <>This is to certify that {name}, {sonOf} {father}, was a bonafide student of this school{idsEn && <> vide {idsEn}</>}.</>,
        <>{he} was admitted to Class {V(dClass(st.classIn), 14)} on {V(fmtDate(st.dateIn, "en"), 28)} and left the school from Class {V(dClass(st.classOut), 14)} on {V(fmtDate(st.dateOut, "en"), 28)}.</>,
        ...(showDob ? [<>{his} date of birth according to the school record is {st.dob ? <>{V(fmtDate(st.dob, "en"))} ({V(dateInWords(st.dob))})</> : V("", 40)}.</>] : []),
        <>{st.dues && <>{he} has paid all school dues. </>}{his} conduct and character during the stay at the school remained {V(c.en)}.{reason && <> Reason for leaving: {V(reason)}.</>}</>,
        remarks ? <>{remarks}</> : <>We wish {him} every success in life.</>,
      ];
    } else {
      paras = [
        <>تصدیق کی جاتی ہے کہ {name} {walad} {father} اس سکول کے باقاعدہ {student} {rahe}{idsUr && <>، {idsUr}</>}۔</>,
        <>ان کا داخلہ بتاریخ {V(fmtDate(st.dateIn, "ur"), 28)} جماعت {V(dClass(st.classIn), 14)} میں ہوا اور انہوں نے بتاریخ {V(fmtDate(st.dateOut, "ur"), 28)} جماعت {V(dClass(st.classOut), 14)} سے سکول چھوڑا۔</>,
        ...(showDob ? [<>سکول ریکارڈ کے مطابق ان کی تاریخ پیدائش {V(st.dob ? fmtDate(st.dob, "ur") : "", 40)} ہے۔</>] : []),
        <>{st.dues && "تمام واجبات ادا کر دیے گئے ہیں۔ "}سکول میں قیام کے دوران ان کا چال چلن {V(c.ur)} رہا۔{reason && <> سکول چھوڑنے کی وجہ: {V(reason)}۔</>}</>,
        remarks ? <>{remarks}</> : <>ہم ان کی آئندہ زندگی میں کامیابی کے لیے دعاگو ہیں۔</>,
      ];
    }
  } else {
    const years = st.fromYear || st.toYear;
    if (!ur) {
      paras = [
        <>This is to certify that {name}, {sonOf} {father}, has been a student of this school{years && <> from {V(st.fromYear, 14)} to {V(st.toYear, 14)}</>}{st.klass.trim() && <> and studied in Class {V(dClass(st.klass))}</>}{idsEn && <> ({idsEn})</>}.</>,
        <>During this period {heL} bore a {V(c.en)} moral character and was regular and punctual in studies.{acts && <> {he} also took part in {V(acts)}.</>}</>,
        <>To the best of my knowledge, {heL} has not taken part in any activity against the state or the discipline of the school.</>,
        remarks ? <>{remarks}</> : <>I wish {him} every success in life.</>,
      ];
    } else {
      paras = [
        <>تصدیق کی جاتی ہے کہ {name} {walad} {father}{years && <> سال {V(st.fromYear, 14)} تا {V(st.toYear, 14)}</>} اس سکول میں زیرِ تعلیم {rahe}{st.klass.trim() && <> اور جماعت {V(dClass(st.klass))} میں تعلیم حاصل کی</>}{idsUr && <> ({idsUr})</>}۔</>,
        <>اس عرصے میں ان کا اخلاق و کردار {V(c.ur)} رہا اور وہ تعلیم میں باقاعدہ اور وقت کے پابند {rahe}۔{acts && <> انہوں نے {V(acts)} میں بھی حصہ لیا۔</>}</>,
        <>میری معلومات کے مطابق انہوں نے کبھی ریاست یا سکول کے نظم و ضبط کے خلاف کسی سرگرمی میں حصہ نہیں لیا۔</>,
        remarks ? <>{remarks}</> : <>میں ان کی آئندہ زندگی میں کامیابی کے لیے دعاگو ہوں۔</>,
      ];
    }
  }

  const L = (en: string, u: string) => (ur ? u : en);
  const hasUr = (v: string) => /[\u0600-\u06FF]/.test(v);
  // Open the Urdu keyboard for one box (it shows right under that box's row).
  const openKbd = (k: TextKey) => (e: React.MouseEvent) => {
    e.preventDefault();
    if (kbd && focusKey === k) { setKbd(false); return; }
    // In Urdu mode, put the automatic Urdu in the box first, so the keyboard only has to correct it.
    if (ur && NAMEISH.includes(k)) setSt((s) => ({ ...s, [k]: toUrFor(k, String(s[k] ?? "")) }));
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
          dir={hasUr(v) || (ur && !v) ? "rtl" : "ltr"}
          lang={hasUr(v) ? "ur" : "en"}
          className={hasUr(v) ? "cm-ur-in" : ""}
          onFocus={() => setFocusKey(k)}
          onChange={(e) => set(k, e.target.value)}
        />
        {ur && NAMEISH.includes(k) && v.trim() && !hasUr(v) && (
          <small className="cm-auto">Certificate par: <bdi dir="rtl">{toUrFor(k, v)}</bdi> · ghalat ho to “اردو ⌨” se theek karein</small>
        )}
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
            <input type="file" accept="image/*" onChange={(e) => onImage("logo", 360, e.target.files?.[0])} />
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
          <div className={`cm-field cm-logo ${st.show.photo ? "" : "cm-off"}`}>
            <span className="cm-lbl"><label htmlFor="cm-in-photo">Student photo (optional)</label>{st.photo && showBox("photo")}</span>
            <input id="cm-in-photo" type="file" accept="image/*" onChange={(e) => onImage("photo", 420, e.target.files?.[0])} />
          </div>
          {st.photo && (
            <div className="cm-logoctl">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={st.photo} alt="Student" className="cm-photo-thumb" />
              <button type="button" className="cm-btn ghost sm" onClick={() => set("photo", "")}>Remove photo</button>
            </div>
          )}
        </div>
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
          <button type="button" className="cm-btn ghost" onMouseDown={openKbd(focusKey ?? "name")}>{kbd ? "Hide" : "Show"} اردو کی بورڈ</button>
          <button type="button" className="cm-btn gold" onClick={savePdf} disabled={busy}>{busy ? "Making PDF…" : "Save PDF"}</button>
          <button type="button" className="cm-btn" onClick={() => window.print()}>Print</button>
          <button type="button" className="cm-btn ghost sm" onClick={() => { if (confirmClear()) setSt({ ...DEFAULT_STATE(), show: st.show, school: st.school, address: st.address, phone: st.phone, emis: st.emis, logo: st.logo, principal: st.principal, lang: st.lang, paper: st.paper, frame: st.frame, kind: st.kind }); }}>New student</button>
          <button type="button" className="cm-btn ghost sm" onClick={() => { if (confirmClearAll()) { try { localStorage.removeItem(KEY); } catch { /* ignore */ } setSt({ ...DEFAULT_STATE(), kind: st.kind }); } }}>New / Clear all</button>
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
                    {(() => { const sn = dName(st.school) || L("Your School Name", "سکول کا نام"); return <h1 ref={schoolH1} className={hasUr(sn) ? "cm-ur-name" : ""}><bdi>{sn}</bdi></h1>; })()}
                    {st.address.trim() && (() => { const ad = dName(st.address); return <p className={hasUr(ad) && !ur ? "cm-urv" : ""}><bdi>{ad}</bdi></p>; })()}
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
                  {st.show.certNo && <span>{L("Certificate No.", "سرٹیفکیٹ نمبر")}: {V(st.certNo, 22)}</span>}
                  {st.show.issueDate && <span className="cm-date">{L("Date", "تاریخ")}: {V(fmtDate(st.issueDate, st.lang), 26)}</span>}
                </div>
                <h2 className="cm-title"><span ref={titleEl}>{title}</span></h2>
                <div className={`cm-text ${st.photo && st.show.photo ? "has-photo" : ""}`}>
                  {st.photo && st.show.photo && (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img className="cm-photo" src={st.photo} alt="" />
                  )}
                  {paras.map((p, i) => <p key={i}>{p}</p>)}
                </div>
                <footer className="cm-sign">
                  {st.show.teacher ? <div><span className="cm-line" />{L("Class Teacher", "کلاس ٹیچر")}{st.teacher.trim() && <small className={hasUr(dName(st.teacher)) && !ur ? "cm-urv" : ""}><bdi>{dName(st.teacher)}</bdi></small>}</div> : <div />}
                  {st.show.seal ? <div className="cm-seal">{L("School Seal", "مہر")}</div> : null}
                  <div><span className="cm-line" />{L("Principal / Head", "پرنسپل / ہیڈ")}{st.principal.trim() && <small className={hasUr(dName(st.principal)) && !ur ? "cm-urv" : ""}><bdi>{dName(st.principal)}</bdi></small>}</div>
                </footer>
              </div>
            </div>
          </div>
        </div>
      </div>
      <p className="cm-saved no-print">Your entries are saved in this browser only. Nothing is uploaded. On a shared computer, press <b>New / Clear all</b> when you finish.</p>
    </div>
  );
}

// Shared school computers: wipe everything saved in this browser, school details and logo too.
function confirmClearAll(): boolean {
  try { return window.confirm("Clear everything, including the school details and logo? Everything saved in this browser for certificates will be removed, so the next person starts fresh."); } catch { return true; }
}
function confirmClear(): boolean {
  try { return window.confirm("Clear the student details for a new certificate? School details and logo stay."); } catch { return true; }
}
