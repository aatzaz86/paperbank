// School details printed on every paper. Saved in the browser for now;
// once logins exist they will be saved to the teacher's account.

export interface SchoolDetails {
  school: string; // in English, as the teacher types it
  urduOn: boolean; // also print the name in Urdu under the English name
  urduAuto: boolean; // Urdu is written automatically from the English name (until the teacher edits it)
  schoolUrdu: string; // the teacher's own Urdu spelling, used when urduAuto is false
  testName: string; // the teacher's title for this paper, e.g. "First Term Test 2026"
  testEnOn: boolean; // print the title in English
  testUrOn: boolean; // print the title in Urdu too
  testUrAuto: boolean; // the Urdu title is written from the English one (until the teacher edits it)
  testNameUrdu: string; // the teacher's own Urdu title, used when testUrAuto is false
  date: string;
}

export const DEFAULT_SCHOOL: SchoolDetails = {
  school: "",
  urduOn: true,
  urduAuto: true,
  schoolUrdu: "",
  testName: "",
  testEnOn: true,
  testUrOn: true,
  testUrAuto: true,
  testNameUrdu: "",
  date: "",
};

const KEY = "paperkit.school.v2";

export function loadSchool(): SchoolDetails {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) return { ...DEFAULT_SCHOOL, ...JSON.parse(raw) };
  } catch {
    /* storage not available */
  }
  return DEFAULT_SCHOOL;
}

export function saveSchool(s: SchoolDetails) {
  try {
    localStorage.setItem(KEY, JSON.stringify(s));
  } catch {
    /* storage not available */
  }
}

// ---- small formatting helpers

export function roman(n: number): string {
  const map: [number, string][] = [[10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]];
  let out = "";
  for (const [v, s] of map) while (n >= v) { out += s; n -= v; }
  return out;
}

export function formatMinutes(min: number): string {
  const h = Math.floor(min / 60), m = min % 60;
  if (!h) return `${m} minutes`;
  if (!m) return `${h} hour${h > 1 ? "s" : ""}`;
  return `${h} hour${h > 1 ? "s" : ""} ${m} minutes`;
}

export const SET_NAMES = ["A", "B", "C", "D"];

/** The paper title as printed: [English, Urdu]; either is "" when switched off or empty. */
export function titles(s: SchoolDetails): [string, string] {
  return [s.testEnOn ? s.testName.trim() : "", s.testUrOn ? s.testNameUrdu.trim() : ""];
}
