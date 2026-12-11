// Small helpers shared by every module. Dates are local-time "YYYY-MM-DD" strings,
// times are "HH:MM", minutes are minutes since midnight.
export const pad = n => String(n).padStart(2, '0');
export const dayKey = (d = new Date()) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
export const parseDay = k => { const [y, m, d] = k.split('-').map(Number); return new Date(y, m - 1, d, 12); };
export const addDays = (k, n) => { const d = parseDay(k); d.setDate(d.getDate() + n); return dayKey(d); };
export const daysBetween = (a, b) => Math.round((parseDay(b) - parseDay(a)) / 86400000);
export const dow = k => parseDay(k).getDay(); // 0 = Sunday
export const weekStart = (k = dayKey()) => addDays(k, -((dow(k) + 6) % 7)); // Monday
export const toMin = t => { if (!t) return 0; const [h, m] = String(t).split(':').map(Number); return h * 60 + (m || 0); };
export const fromMin = m => `${pad(Math.floor(Math.max(0, Math.min(1439, m)) / 60))}:${pad(Math.max(0, Math.min(1439, m)) % 60)}`;
export const minNow = () => { const d = new Date(); return d.getHours() * 60 + d.getMinutes(); };
export const isTime = t => /^\d{1,2}:\d{2}$/.test(t ?? '');
export const isDate = d => /^\d{4}-\d{2}-\d{2}$/.test(d ?? '');

const DAY_NAMES = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
const LONG_DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
export const dayName = (k, long = false) => (long ? LONG_DAYS : DAY_NAMES)[dow(k)];
export const shortDate = k => parseDay(k).toLocaleDateString('en-AU', { day: 'numeric', month: 'short' });
export const longDate = k => parseDay(k).toLocaleDateString('en-AU', { weekday: 'long', day: 'numeric', month: 'long' });
export function dayLabel(k) {
  const d = daysBetween(dayKey(), k);
  if (d === 0) return 'Today';
  if (d === 1) return 'Tomorrow';
  if (d === -1) return 'Yesterday';
  if (d > 1 && d < 7) return dayName(k, true);
  return `${dayName(k)} ${shortDate(k)}`;
}
export const time12 = t => {
  if (!isTime(t)) return '';
  const m = toMin(t), h = Math.floor(m / 60), mm = m % 60;
  return `${((h + 11) % 12) + 1}${mm ? `:${pad(mm)}` : ''}${h < 12 ? 'am' : 'pm'}`;
};
export const dur = m => (m >= 60 ? `${Math.floor(m / 60)}h${m % 60 ? ` ${m % 60}m` : ''}` : `${Math.round(m)}m`);

export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const uid = (p = 'x') => `${p}_${Date.now().toString(36)}${Math.random().toString(36).slice(2, 7)}`;
export const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
export const num = v => { const n = Number(String(v ?? '').replace(/[^\d.-]/g, '')); return Number.isFinite(n) ? n : 0; };
export const sum = a => a.reduce((t, x) => t + (Number(x) || 0), 0);
export const fmt = n => (n == null || !Number.isFinite(n) ? '–' : Math.round(n).toString());
export const fmt1 = n => (n == null || !Number.isFinite(n) ? '–' : (Math.round(n * 10) / 10).toString());
export const plural = (n, w, p = `${w}s`) => `${n} ${n === 1 ? w : p}`;
export const reduceMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
export const $ = (s, el = document) => el.querySelector(s);
export const $$ = (s, el = document) => [...el.querySelectorAll(s)];
