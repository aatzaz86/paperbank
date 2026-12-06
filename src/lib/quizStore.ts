// Personal best scores + recent attempts, saved in the browser (localStorage).
// A global leaderboard needs a backend; this gives each student their own records now.

export interface Attempt {
  score: number;
  total: number;
  pct: number;
  seconds: number;
  date: number; // epoch ms
}
export interface RecentAttempt extends Attempt {
  key: string;
  label: string;
}

const BEST_KEY = "pb_best_v1";
const RECENT_KEY = "pb_recent_v1";
const RECENT_MAX = 12;

function read<T>(k: string, fallback: T): T {
  if (typeof window === "undefined") return fallback;
  try {
    const raw = localStorage.getItem(k);
    return raw ? (JSON.parse(raw) as T) : fallback;
  } catch {
    return fallback;
  }
}
function write(k: string, v: unknown) {
  if (typeof window === "undefined") return;
  try {
    localStorage.setItem(k, JSON.stringify(v));
  } catch {
    /* storage full or blocked — ignore */
  }
}

export function getBest(key: string): Attempt | null {
  return read<Record<string, Attempt>>(BEST_KEY, {})[key] ?? null;
}

export function getRecent(): RecentAttempt[] {
  return read<RecentAttempt[]>(RECENT_KEY, []);
}

/** Save an attempt; returns whether it beat the previous best for this subject. */
export function recordAttempt(key: string, label: string, a: Attempt): { isNewBest: boolean; best: Attempt } {
  const bests = read<Record<string, Attempt>>(BEST_KEY, {});
  const prev = bests[key];
  const isNewBest = !prev || a.pct > prev.pct || (a.pct === prev.pct && a.seconds < prev.seconds);
  const best = isNewBest ? a : prev;
  bests[key] = best;
  write(BEST_KEY, bests);

  const recent = read<RecentAttempt[]>(RECENT_KEY, []);
  recent.unshift({ ...a, key, label });
  write(RECENT_KEY, recent.slice(0, RECENT_MAX));

  return { isNewBest, best };
}

export function fmtClock(sec: number): string {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m}:${String(s).padStart(2, "0")}`;
}
