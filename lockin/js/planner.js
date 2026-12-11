// The study planner, ported from Loop's study planner (loops/js/study.js) and extended.
//
// Loop's idea: an assessment carries a date and a weight; the hours it costs come
// from the weight, and the hours are dropped into the gaps the days leave between
// classes, shifts and whatever is already planned, nearest deadline first, walking
// back from the due date. A shortfall is the useful answer, not a failure.
//
// What Lock in adds:
// - every free window gets a score (how long it is, whether it falls in your peak
//   hours, whether you're straight off a shift or already on campus after class),
//   so the planner fills the best windows first and Today can say "best time now";
// - one session per assessment per day on the first pass, so work spreads out
//   instead of piling up the night before; a second pass doubles up only if needed;
// - an assignment's last session ends before it's due (a buffer you choose, 1 day by default);
// - your rules: weekend hours, days off, other busy times, and "Can't study today".
import { db, save } from './store.js';
import { dayKey, addDays, toMin, fromMin, minNow, clamp, uid, daysBetween, dow } from './util.js';
import { busy, openAssessments, unitById, hoursFor, SIT, classesOn, shiftsOn, mergeIv } from './model.js';

const MIN_SESSION = 30;
const STEP = 15;

export function prefs() {
  const p = { from: '08:30', to: '22:30', wkndFrom: '', wkndTo: '', session: 90, perDay: 240, breakMin: 15, peak: 'morning', horizon: 21, daysOff: [], finishEarly: 1, busy: [], skip: [], ...db.settings.study };
  p.finishEarly = clamp(Number(p.finishEarly) || 0, 0, 3);
  p.session = clamp(Number(p.session) || 90, 30, 180);
  p.perDay = clamp(Number(p.perDay) || 240, 30, 720);
  p.breakMin = clamp(Number(p.breakMin) || 15, 0, 60);
  p.horizon = clamp(Number(p.horizon) || 21, 3, 42);
  if (toMin(p.to) - toMin(p.from) < 60) { p.from = '08:30'; p.to = '22:30'; }
  if (!p.wkndFrom || !p.wkndTo || toMin(p.wkndTo) - toMin(p.wkndFrom) < 60) { p.wkndFrom = ''; p.wkndTo = ''; }
  return p;
}

// Your study rules (the "My Setup" page from the Notion version): weekend hours,
// days off, and days you've called off ("Can't study today").
export const isWeekend = date => dow(date) === 0 || dow(date) === 6;
export function dayHours(date, p = prefs()) {
  return isWeekend(date) && p.wkndFrom ? [toMin(p.wkndFrom), toMin(p.wkndTo)] : [toMin(p.from), toMin(p.to)];
}
export const isDayOff = (date, p = prefs()) => p.daysOff.includes(dow(date)) || p.skip.includes(date);
export const isSkipped = date => (db.settings.study.skip ?? []).includes(date);

const isOurs = t => t.source === 'planner' && !t.done;

// Free runs of a day inside the study window. `extra` = time claimed in this pass.
export function freeGaps(date, { extra = [], skipOurs = false, min = MIN_SESSION } = {}) {
  const p = prefs();
  if (isDayOff(date, p)) return [];
  const [lo, hi] = dayHours(date, p);
  const floor = date === dayKey() ? Math.ceil((minNow() + 10) / STEP) * STEP : 0;
  let t = Math.max(lo, floor);
  const out = [];
  for (const [s, e] of mergeIv([...busy(date, { skipTasks: skipOurs ? isOurs : null }), ...extra])) {
    if (e <= t) continue;
    if (s >= hi) break;
    if (s - t >= min) out.push([t, s]);
    t = Math.max(t, e);
    if (t >= hi) return out;
  }
  if (hi - t >= min) out.push([t, hi]);
  return out;
}

// ---------- scoring a window ----------
// Energy by hour for each chronotype (0-1). Rough, but it beats treating 8am and 11pm alike.
const CURVES = {
  morning: h => (h < 7 ? 0.3 : h < 12 ? 1 : h < 14 ? 0.75 : h < 18 ? 0.7 : h < 21 ? 0.5 : 0.3),
  afternoon: h => (h < 9 ? 0.4 : h < 12 ? 0.75 : h < 18 ? 1 : h < 21 ? 0.7 : 0.4),
  evening: h => (h < 10 ? 0.4 : h < 14 ? 0.6 : h < 18 ? 0.75 : h < 23 ? 1 : 0.6),
  night: h => (h < 11 ? 0.3 : h < 16 ? 0.55 : h < 20 ? 0.8 : 1),
};
export function scoreWindow(date, [s, e]) {
  const p = prefs();
  const len = e - s;
  const curve = CURVES[p.peak] ?? CURVES.morning;
  const mid = (s + Math.min(e, s + p.session)) / 2 / 60;
  const energy = curve(Math.floor(mid));
  const lenScore = clamp(len / p.session, 0, 1);
  let bonus = 0, why = [];
  // Straight off a shift: tired. Straight after class: on campus, context is warm.
  const afterShift = shiftsOn(date).some(sh => { const end = toMin(sh.end); return s - end >= 0 && s - end < 75; });
  const afterClass = classesOn(date).some(c => { const end = toMin(c.end); return s - end >= 0 && s - end < 45; });
  if (afterShift) { bonus -= 0.18; why.push('right after a shift'); }
  if (afterClass) { bonus += 0.08; why.push('straight after class'); }
  if (energy >= 0.95) why.unshift('your peak hours');
  if (len >= p.session * 1.5) why.push('long, unbroken run');
  const score = clamp(Math.round((energy * 0.55 + lenScore * 0.45 + bonus) * 100), 1, 99);
  return { start: s, end: e, len, score, why };
}
export function bestWindows(date = dayKey()) {
  return freeGaps(date).map(g => scoreWindow(date, g)).sort((a, b) => b.score - a.score);
}

// ---------- building the plan ----------
// Work you hand in finishes "finish early" days before it's due (1 by default); tests and
// exams get revision up to the day before.
const HAND_IN = new Set(['assignment', 'report', 'presentation', 'lab']);
const lastUsableDay = a => (HAND_IN.has(a.kind) ? addDays(a.due, -prefs().finishEarly) : SIT.has(a.kind) && !a.dueTime ? addDays(a.due, -1) : a.due);

function windowEnd(a, d, p) {
  const [lo, hi] = dayHours(d, p);
  if (d === a.due && a.dueTime) return Math.max(lo, toMin(a.dueTime) - 60);
  return hi;
}

export function buildPlan({ write = true } = {}) {
  const p = prefs();
  const today = dayKey();
  // Replace the planner's own future, unfinished sessions. Anything you planned by hand, or Claude did, stays.
  const keep = db.tasks.filter(t => !(t.source === 'planner' && !t.done && t.date >= today));
  const removed = db.tasks.length - keep.length;
  const original = db.tasks;
  db.tasks = keep;

  const taken = new Map();
  const load = new Map();
  const dayLoad = d => {
    if (!load.has(d)) load.set(d, db.tasks.filter(t => t.date === d && t.start && t.assessId).reduce((n, t) => n + (toMin(t.end) - toMin(t.start)), 0));
    return load.get(d);
  };
  const sessions = [];
  const rows = [];

  const list = openAssessments(today).sort((x, y) => x.due.localeCompare(y.due) || Number(y.weight) - Number(x.weight));
  for (const a of list) {
    const h = hoursFor(a);
    let left = Math.floor((h.toPlan * 60) / STEP) * STEP;
    const row = { a, need: h.need, added: 0, short: 0 };
    rows.push(row);
    if (left < MIN_SESSION) continue;
    const last = lastUsableDay(a) < today ? today : lastUsableDay(a);
    const first = addDays(last, 1 - p.horizon) > today ? addDays(last, 1 - p.horizon) : today;
    const days = [];
    for (let d = last; d >= first; d = addDays(d, -1)) days.push(d);

    for (const perDayCap of [1, 3]) {
      for (const d of days) {
        if (left < MIN_SESSION) break;
        const mine = sessions.filter(s => s.assessId === a.id && s.date === d).length;
        if (mine >= perDayCap) continue;
        const room = p.perDay - dayLoad(d);
        if (room < MIN_SESSION) continue;
        const hi = windowEnd(a, d, p);
        const gaps = freeGaps(d, { extra: taken.get(d) ?? [] })
          .map(([s, e]) => [s, Math.min(e, hi)]).filter(([s, e]) => e - s >= MIN_SESSION)
          .map(g => scoreWindow(d, g)).sort((x, y) => y.score - x.score);
        let budget = Math.min(room, left, p.session * (perDayCap - mine));
        for (const g of gaps) {
          let s = g.start;
          while (budget >= MIN_SESSION && g.end - s >= MIN_SESSION && sessions.filter(x => x.assessId === a.id && x.date === d).length < perDayCap) {
            const mins = Math.floor(Math.min(p.session, budget, g.end - s) / STEP) * STEP;
            if (mins < MIN_SESSION) break;
            sessions.push(sessionOf(a, d, s, mins, g.score));
            if (!taken.has(d)) taken.set(d, []);
            taken.get(d).push([s, s + mins + p.breakMin]);
            load.set(d, dayLoad(d) + mins);
            budget -= mins; left -= mins; row.added += mins / 60;
            s += mins + p.breakMin;
          }
          if (budget < MIN_SESSION) break;
        }
      }
    }
    row.short = left / 60;
  }

  if (!write) { db.tasks = original; return { sessions, rows, removed: 0 }; }
  db.tasks.push(...sessions);
  save();
  return { sessions, rows, removed };
}

function sessionOf(a, date, start, mins, score) {
  const u = unitById(a.unitId);
  const verb = SIT.has(a.kind) ? 'Revise' : 'Work on';
  return {
    id: uid('t'), title: `${verb}: ${a.title}`.slice(0, 80), note: `${u.code} · window score ${score}`,
    unitId: a.unitId, assessId: a.id, date, start: fromMin(start), end: fromMin(start + mins), mins,
    done: false, doneAt: null, source: 'planner',
  };
}

// The one thing to do now: a session running now, the next one today, or the best free window.
export function nowNext() {
  const today = dayKey(), m = minNow();
  const todays = db.tasks.filter(t => t.date === today && !t.done).sort((a, b) => (a.start || '99').localeCompare(b.start || '99'));
  const running = todays.find(t => t.start && toMin(t.start) <= m && toMin(t.end) > m);
  if (running) return { type: 'running', task: running, mins: toMin(running.end) - m };
  const next = todays.find(t => t.start && toMin(t.start) > m);
  const missed = todays.find(t => t.start && toMin(t.end) <= m);
  const loose = todays.find(t => !t.start);
  if (next) return { type: 'next', task: next, mins: toMin(next.start) - m, missed };
  if (missed) return { type: 'missed', task: missed, mins: 0 };
  if (loose) return { type: 'loose', task: loose, mins: 0 };
  const best = bestWindows(today)[0];
  return best ? { type: 'window', window: best, mins: Math.max(0, best.start - m) } : { type: 'none' };
}

export const daysLeftInPlan = a => daysBetween(dayKey(), lastUsableDay(a));
