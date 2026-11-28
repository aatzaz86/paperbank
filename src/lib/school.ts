// School details printed on every paper. Saved in the browser for now;
// once logins exist they will be saved to the teacher's account.

export interface SchoolDetails {
  school: string;
  schoolUrdu: string;
  teacher: string;
  testName: string;
  date: string;
}

export const DEFAULT_SCHOOL: SchoolDetails = {
  school: "Govt. High School Model Town, Lahore",
  schoolUrdu: "گورنمنٹ ہائی اسکول ماڈل ٹاؤن، لاہور",
  teacher: "Mr. Ahmed Raza",
  testName: "First Term Test",
  date: "",
};

const KEY = "paperkit.school.v1";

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
