// Writes an English school name in Urdu script. Common words in Pakistani school names come from a word list;
// short all-capital words (GHS, DHA) are spelled letter by letter; any other word is written by sound.
// The result is a starting point: the teacher can correct it, and we keep their version.

const WORDS: Record<string, string> = {
  // institution words
  government: "گورنمنٹ", govt: "گورنمنٹ", gov: "گورنمنٹ", high: "ہائی", higher: "ہائر", secondary: "سیکنڈری",
  school: "اسکول", schools: "اسکولز", college: "کالج", colleges: "کالجز", academy: "اکیڈمی", public: "پبلک",
  model: "ماڈل", boys: "بوائز", boy: "بوائز", girls: "گرلز", girl: "گرلز", elementary: "ایلیمنٹری", primary: "پرائمری",
  middle: "مڈل", grammar: "گرامر", foundation: "فاؤنڈیشن", system: "سسٹم", institute: "انسٹیٹیوٹ",
  international: "انٹرنیشنل", islamia: "اسلامیہ", islamic: "اسلامک", city: "سٹی", town: "ٹاؤن", cantt: "کینٹ",
  cant: "کینٹ", cantonment: "کنٹونمنٹ", campus: "کیمپس", branch: "برانچ", science: "سائنس", sciences: "سائنسز",
  education: "ایجوکیشن", educational: "ایجوکیشنل", educators: "ایجوکیٹرز", centre: "سینٹر", center: "سینٹر",
  the: "دی", of: "آف", and: "اینڈ", for: "فار", new: "نیو", modern: "ماڈرن", english: "انگلش", medium: "میڈیم",
  global: "گلوبل", smart: "اسمارٹ", star: "اسٹار", stars: "اسٹارز", future: "فیوچر", leaders: "لیڈرز",
  scholars: "اسکالرز", scholar: "اسکالر", beaconhouse: "بیکن ہاؤس", allied: "الائیڈ", junior: "جونیئر",
  senior: "سینئر", montessori: "مونٹیسوری", cadet: "کیڈٹ", army: "آرمی", air: "ایئر", force: "فورس", navy: "نیوی",
  police: "پولیس", fauji: "فوجی", wapda: "واپڈا", railway: "ریلوے", railways: "ریلویز", kids: "کڈز",
  children: "چلڈرن", little: "لٹل", angels: "اینجلز", bright: "برائٹ", way: "وے", vision: "ویژن", mission: "مشن",
  excellence: "ایکسیلینس", standard: "اسٹینڈرڈ", superior: "سپیریئر", central: "سینٹرل", national: "نیشنل",
  united: "یونائیٹڈ", royal: "رائل", oxford: "آکسفورڈ", cambridge: "کیمبرج", house: "ہاؤس", home: "ہوم",
  green: "گرین", white: "وائٹ", blue: "بلیو", red: "ریڈ", rose: "روز", light: "لائٹ", shining: "شائننگ",
  falcon: "فالکن", eagle: "ایگل", eagles: "ایگلز", crescent: "کریسنٹ", generation: "جنریشن", generations: "جنریشنز",
  learning: "لرننگ", learners: "لرنرز", knowledge: "نالج", wisdom: "وزڈم", dar: "دار", ul: "ال", al: "ال",
  arqam: "ارقم", pak: "پاک", trust: "ٹرسٹ", welfare: "ویلفیئر", community: "کمیونٹی", group: "گروپ", grace: "گریس",
  // places and areas
  punjab: "پنجاب", pakistan: "پاکستان", colony: "کالونی", garden: "گارڈن", gardens: "گارڈنز", road: "روڈ",
  street: "اسٹریٹ", block: "بلاک", sector: "سیکٹر", phase: "فیز", society: "سوسائٹی", park: "پارک", valley: "ویلی",
  hills: "ہلز", village: "ولیج", tehsil: "تحصیل", district: "ڈسٹرکٹ", distt: "ڈسٹرکٹ", chak: "چک", mouza: "موضع",
  township: "ٹاؤن شپ", defence: "ڈیفنس", bahria: "بحریہ", askari: "عسکری", gulberg: "گلبرگ", johar: "جوہر",
  samanabad: "سمن آباد", shadman: "شادمان", raiwind: "رائے ونڈ", lahore: "لاہور", karachi: "کراچی",
  islamabad: "اسلام آباد", rawalpindi: "راولپنڈی", pindi: "پنڈی", faisalabad: "فیصل آباد", multan: "ملتان",
  gujranwala: "گوجرانوالہ", sialkot: "سیالکوٹ", sargodha: "سرگودھا", bahawalpur: "بہاولپور", sahiwal: "ساہیوال",
  sheikhupura: "شیخوپورہ", gujrat: "گجرات", jhelum: "جہلم", kasur: "قصور", okara: "اوکاڑہ", rahim: "رحیم",
  yar: "یار", khan: "خان", dera: "ڈیرہ", ghazi: "غازی", ismail: "اسماعیل", mianwali: "میانوالی", chakwal: "چکوال",
  attock: "اٹک", hafizabad: "حافظ آباد", narowal: "نارووال", vehari: "وہاڑی", khanewal: "خانیوال", lodhran: "لودھراں",
  muzaffargarh: "مظفر گڑھ", layyah: "لیہ", bhakkar: "بھکر", jhang: "جھنگ", toba: "ٹوبہ", tek: "ٹیک", singh: "سنگھ",
  chiniot: "چنیوٹ", pakpattan: "پاکپتن", mandi: "منڈی", bahauddin: "بہاؤالدین", peshawar: "پشاور", quetta: "کوئٹہ",
  hyderabad: "حیدرآباد", sukkur: "سکھر", abbottabad: "ایبٹ آباد", mardan: "مردان", wazirabad: "وزیر آباد",
  kamoke: "کاموکی", daska: "ڈسکہ", sambrial: "سمبڑیال", pasrur: "پسرور", murree: "مری", taxila: "ٹیکسلا", wah: "واہ",
  rajanpur: "راجن پور", khushab: "خوشاب", nankana: "ننکانہ", sahib: "صاحب", burewala: "بورے والا", kharian: "کھاریاں",
  // names
  quaid: "قائد", azam: "اعظم", iqbal: "اقبال", allama: "علامہ", jinnah: "جناح", ali: "علی", muhammad: "محمد",
  mohammad: "محمد", muhammadi: "محمدی", ahmad: "احمد", ahmed: "احمد", hassan: "حسن", hasan: "حسن", hussain: "حسین",
  husain: "حسین", fatima: "فاطمہ", ayesha: "عائشہ", aisha: "عائشہ", khadija: "خدیجہ", zainab: "زینب", umar: "عمر",
  usman: "عثمان", abu: "ابو", bakar: "بکر", bakr: "بکر", sir: "سر", syed: "سید", sayed: "سید", shah: "شاہ",
  noor: "نور", nur: "نور", rehman: "رحمان", rahman: "رحمان", abdul: "عبدال", haq: "حق", fazal: "فضل", zia: "ضیاء",
  liaquat: "لیاقت", sadiq: "صادق", bilal: "بلال", hamza: "حمزہ", mustafa: "مصطفیٰ", madina: "مدینہ", makkah: "مکہ",
  no: "نمبر", number: "نمبر",
  huda: "ہدیٰ", iqra: "اقرا", faizan: "فیضان", gulshan: "گلشن", satellite: "سیٹلائٹ", hira: "حرا", jamia: "جامعہ",
  minhaj: "منہاج", quran: "قرآن", sunnah: "سنت", ravi: "راوی", indus: "انڈس", saint: "سینٹ", st: "سینٹ", mary: "میری",
  maryam: "مریم", joseph: "جوزف", convent: "کانوینٹ", dawn: "ڈان", apex: "ایپیکس", elite: "ایلیٹ", pioneer: "پائنیر",
  pioneers: "پائنیرز", paradise: "پیراڈائز", sunshine: "سن شائن", sun: "سن", moon: "مون", rising: "رائزنگ",
  talent: "ٹیلنٹ", genius: "جینیئس", creative: "کریئیٹو", bloom: "بلوم", field: "فیلڈ", fields: "فیلڈز",
  garrison: "گیریژن", lyceum: "لائسیم", hall: "ہال", tameer: "تعمیر", millat: "ملت", watan: "وطن", tariq: "طارق",
  zubair: "زبیر", khalid: "خالد", farooq: "فاروق", rashid: "راشد", nasir: "ناصر", shaheen: "شاہین", ittefaq: "اتفاق",
  hamdard: "ہمدرد", minar: "مینار", ideal: "آئیڈیل", concept: "کانسیپٹ", skills: "اسکلز", hamd: "حمد", rahmat: "رحمت",
  ummah: "امہ", furqan: "فرقان", hidayat: "ہدایت", taleem: "تعلیم", talimi: "تعلیمی", idara: "ادارہ", madrasa: "مدرسہ",
  danish: "دانش", daud: "داؤد", dawood: "داؤد", dua: "دعا", deen: "دین", din: "دین",
  e: "",
};

// letter names, for short all-capital words such as GHS or DHA
const LETTERS: Record<string, string> = {
  a: "اے", b: "بی", c: "سی", d: "ڈی", e: "ای", f: "ایف", g: "جی", h: "ایچ", i: "آئی", j: "جے", k: "کے", l: "ایل", m: "ایم",
  n: "این", o: "او", p: "پی", q: "کیو", r: "آر", s: "ایس", t: "ٹی", u: "یو", v: "وی", w: "ڈبلیو", x: "ایکس", y: "وائی", z: "زیڈ",
};

const PAIRS: [string, string][] = [
  ["sh", "ش"], ["ch", "چ"], ["kh", "خ"], ["gh", "غ"], ["th", "تھ"], ["ph", "ف"], ["bh", "بھ"], ["dh", "دھ"], ["jh", "جھ"],
  ["ck", "ک"], ["qu", "کو"], ["ee", "ی"], ["oo", "و"], ["ou", "و"], ["aa", "ا"], ["ai", "ای"], ["ay", "ے"], ["ey", "ے"],
];
const ONE: Record<string, string> = {
  b: "ب", c: "ک", d: "د", // names not in the list are mostly Urdu/Arabic (Danish, Dua), so d is د
  f: "ف", g: "گ", h: "ہ", j: "ج", k: "ک", l: "ل", m: "م", n: "ن", p: "پ", q: "ق", r: "ر",
  s: "س", t: "ٹ", v: "و", w: "و", x: "کس", y: "ی", z: "ز",
};

/** Write one unknown word by sound. Rough, but readable; the teacher can fix it. */
function bySound(word: string): string {
  const w = word.toLowerCase().replace(/(.)\1+/g, "$1"); // double letters sound single
  let out = "";
  for (let i = 0; i < w.length; ) {
    const first = i === 0;
    const last2 = i >= w.length - 1;
    const pair = PAIRS.find(([en]) => w.startsWith(en, i));
    if (pair) {
      out += first && /^[aeiou]/.test(pair[0]) ? (pair[0] === "aa" ? "آ" : "ا" + pair[1].replace(/^ا/, "")) : pair[1];
      i += pair[0].length;
      continue;
    }
    const c = w[i];
    if ("aeiou".includes(c)) {
      if (first) out += c === "o" ? "او" : c === "a" ? "ا" : c === "u" ? "ا" : "ا";
      else if (last2) out += c === "a" ? "ہ" : c === "i" || c === "y" ? "ی" : c === "o" || c === "u" ? "و" : ""; // final e is silent
      else out += c === "a" ? "ا" : c === "i" || c === "e" ? "ی" : c === "o" ? "و" : ""; // short u is not written
      i++;
      continue;
    }
    if (c === "c" && "eiy".includes(w[i + 1] ?? "")) out += "س";
    else if (c === "y" && last2) out += "ی";
    else out += ONE[c] ?? c;
    i++;
  }
  return out;
}

export function toUrdu(english: string): string {
  return english
    .replace(/&/g, " and ")
    .split(/(\s+|,|-|\/|\(|\))/)
    .map((tok) => {
      if (!tok || /^\s+$/.test(tok)) return tok;
      if (tok === ",") return "،";
      if (tok === "-" || tok === "/" || tok === "(" || tok === ")") return tok === "-" ? " " : tok;
      const clean = tok.replace(/\./g, "");
      if (!clean) return "";
      if (/^\d+$/.test(clean)) return clean;
      const low = clean.toLowerCase();
      if (low in WORDS) return WORDS[low];
      if (/^[A-Z]{2,5}$/.test(clean) || /^([A-Z]\.){2,}$/.test(tok)) return [...low].map((ch) => LETTERS[ch] ?? ch).join(" ");
      // number + letters like "No1" or "2nd"
      const m = clean.match(/^(\d+)(st|nd|rd|th)$/i);
      if (m) return m[1];
      return bySound(clean);
    })
    .join("")
    .replace(/\s+/g, " ")
    .replace(/ ،/g, "،")
    .trim();
}

// ---- paper titles ("December Test 2026", "First Term Examination") in Urdu: exam words are translated, digits stay
const TITLE_PHRASES: [RegExp, string][] = [
  [/\bsend[- ]?up\b/gi, "سینڈ اپ"], [/\bpre[- ]?board\b/gi, "پری بورڈ"], [/\bmid[- ]?term\b/gi, "وسط مدتی"],
  [/\bfirst term\b/gi, "پہلی سہ ماہی"], [/\bsecond term\b/gi, "دوسری سہ ماہی"], [/\bthird term\b/gi, "تیسری سہ ماہی"],
  [/\bfinal term\b/gi, "آخری سہ ماہی"], [/\bhalf[- ]?yearly\b/gi, "ششماہی"], [/\bfull[- ]?book\b/gi, "مکمل کتاب"],
  [/\bhalf[- ]?book\b/gi, "نصف کتاب"], [/\bmonthly\b/gi, "ماہانہ"], [/\bweekly\b/gi, "ہفتہ وار"], [/\bannual\b/gi, "سالانہ"],
];
const TITLE_WORDS: Record<string, string> = {
  test: "ٹیسٹ", tests: "ٹیسٹ", exam: "امتحان", examination: "امتحان", examinations: "امتحانات", paper: "پرچہ", quiz: "کوئز",
  term: "سہ ماہی", class: "جماعت", chapter: "باب", chapters: "ابواب", unit: "یونٹ", revision: "دہرائی", practice: "مشقی",
  model: "ماڈل", assessment: "جائزہ", final: "حتمی", first: "پہلا", second: "دوسرا", third: "تیسرا", fourth: "چوتھا",
  january: "جنوری", february: "فروری", march: "مارچ", april: "اپریل", may: "مئی", june: "جون", july: "جولائی",
  august: "اگست", september: "ستمبر", october: "اکتوبر", november: "نومبر", december: "دسمبر",
  and: "اور", of: "", for: "برائے", the: "", session: "سیشن", board: "بورڈ", summer: "گرما", winter: "سرما",
};
const UR_DIGITS_T = "۰۱۲۳۴۵۶۷۸۹";

/** A paper title in Urdu: exam words translated, other words written by sound, digits in Urdu. The teacher can edit it. */
export function titleToUrdu(english: string): string {
  let s = english.trim();
  const keep: string[] = [];
  for (const [re, ur] of TITLE_PHRASES) s = s.replace(re, () => { keep.push(ur); return ` @${keep.length - 1}@ `; });
  return s
    .split(/(\s+|-|\/|,)/)
    .map((tok) => {
      if (!tok || /^\s+$/.test(tok)) return tok;
      const k = tok.match(/^@(\d+)@$/);
      if (k) return keep[Number(k[1])];
      if (/^\d+$/.test(tok)) return tok.replace(/\d/g, (d) => UR_DIGITS_T[Number(d)]);
      const w = TITLE_WORDS[tok.toLowerCase()];
      if (w !== undefined) return w;
      return toUrdu(tok);
    })
    .join("")
    .replace(/\s+/g, " ")
    .trim();
}
