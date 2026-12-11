// What the data means: results, GPA against the 4.0 goal, what a day holds, the streak.
import { db } from './store.js';
import { dayKey, addDays, daysBetween, dow, toMin, sum, clamp } from './util.js';

export const KINDS = { assignment: 'Assignment', exam: 'Exam', test: 'Test', quiz: 'Quiz', presentation: 'Presentation', report: 'Report', lab: 'Lab' };
export const SIT = new Set(['exam', 'test', 'quiz']); // things you sit: revision, not study
export const UNIT_COLORS = ['var(--u0)', 'var(--u1)', 'var(--u2)', 'var(--u3)', 'var(--u4)', 'var(--u5)'];

export const units = () => db.units.slice().sort((a, b) => a.code.localeCompare(b.code));
export const unitById = id => db.units.find(u => u.id === id) ?? { id: null, code: 'General', name: 'No unit', color: 5 };
export const unitColor = u => UNIT_COLORS[(Number(u?.color) || 0) % UNIT_COLORS.length];
export const assessments = () => db.assessments.slice().sort((a, b) => (a.due || '9999').localeCompare(b.due || '9999') || (a.dueTime || '').localeCompare(b.dueTime || ''));
export const openAssessments = (from = dayKey()) => assessments().filter(a => !a.done && a.due && a.due >= from);
export const overdue = () => assessments().filter(a => !a.done && a.due && a.due < dayKey());
export const isMarked = a => a.score != null && a.score !== '';

// ---------- grades ----------
export const bands = () => { const b = db.settings.gpa.bands; return [['HD', b.HD], ['D', b.D], ['C', b.C], ['P', b.P], ['N', 0]]; };
export const band = mark => bands().find(([, min]) => mark >= min)?.[0] ?? 'N';
const POINTS = { 4: { HD: 4, D: 3, C: 2, P: 1, N: 0 }, 7: { HD: 7, D: 6, C: 5, P: 4, N: 0 } };
export const gpaScale = () => Number(db.settings.gpa.scale) === 7 ? 7 : 4;
export const points = mark => POINTS[gpaScale()][band(mark)];
export const goal = () => Number(db.settings.gpa.goal) || gpaScale();

export function result(unitId) {
  const list = db.assessments.filter(a => a.unitId === unitId);
  const marked = list.filter(isMarked);
  const r2 = n => Math.round(n * 100) / 100;
  const weightDone = r2(sum(marked.map(a => a.weight)));
  const earned = sum(marked.map(a => (Number(a.weight) * Number(a.score)) / 100));
  const totalWeight = r2(sum(list.map(a => a.weight)));
  const average = weightDone ? (earned / weightDone) * 100 : null;
  const remaining = Math.max(0, 100 - weightDone);
  const projected = average != null ? earned + (remaining * average) / 100 : null;
  // What the weight still to come has to average for each band.
  const ladder = bands().filter(([, min]) => min > 0).map(([name, min]) => {
    const need = remaining > 0 ? ((min - earned) / remaining) * 100 : null;
    return { name, min, need, locked: earned >= min, gone: need != null && need > 100 };
  });
  return { list, marked, weightDone, earned, totalWeight, average, remaining, projected, ladder };
}

export function gpaSummary() {
  const rows = units().map(u => ({ u, r: result(u.id), cr: Number(u.credits) || 12.5 }));
  const rated = rows.filter(x => x.r.average != null);
  const cr = sum(rated.map(x => x.cr));
  const now = cr ? sum(rated.map(x => points(x.r.average) * x.cr)) / cr : null;
  const wam = cr ? sum(rated.map(x => x.r.average * x.cr)) / cr : null;
  const proj = cr ? sum(rated.map(x => points(x.r.projected) * x.cr)) / cr : null;
  const atRisk = rated.filter(x => band(x.r.projected) !== 'HD');
  return { rows, rated, now, wam, proj, atRisk, goal: goal(), scale: gpaScale() };
}

// ---------- the day ----------
const until = (s, end, fb) => { if (!end) return fb; const m = toMin(end); return m > s ? m : 1440; };

export const classesOn = date => db.classes.filter(c => Number(c.day) === dow(date));
export const shiftsOn = date => db.shifts.filter(s => (s.date ? s.date === date : s.day != null && Number(s.day) === dow(date)));
export const tasksOn = date => db.tasks.filter(t => t.date === date).sort((a, b) => (a.start || '99').localeCompare(b.start || '99'));
export const duesOn = date => db.assessments.filter(a => a.due === date && !a.done);

// Everything with a time on a day, sorted: what the timeline and the planner both read.
// Other busy times from your study rules, e.g. gym Mon/Wed 7–8pm. Days are 0 = Sunday.
export const busyBlocksOn = date => (db.settings.study.busy ?? []).filter(b => b.days?.includes(dow(date)));
export function agenda(date) {
  const items = [];
  classesOn(date).forEach(c => { const u = unitById(c.unitId); items.push({ kind: 'class', id: c.id, start: c.start, end: c.end, title: `${u.code} ${c.kind || 'Class'}`, sub: c.room || u.name, color: unitColor(u) }); });
  shiftsOn(date).forEach(s => items.push({ kind: 'shift', id: s.id, start: s.start, end: s.end, title: s.title || 'Work shift', sub: 'Work', color: 'var(--ink-3)' }));
  busyBlocksOn(date).forEach(b => items.push({ kind: 'busy', id: b.id, start: b.from, end: b.to, title: b.label || 'Busy', sub: 'Busy', color: 'var(--ink-3)' }));
  tasksOn(date).filter(t => t.start).forEach(t => { const u = unitById(t.unitId); items.push({ kind: 'study', id: t.id, start: t.start, end: t.end, title: t.title, sub: u.code, color: unitColor(u), done: t.done }); });
  duesOn(date).forEach(a => { const u = unitById(a.unitId); items.push({ kind: 'due', id: a.id, start: a.dueTime || null, end: null, title: `Due: ${a.title}`, sub: `${u.code}${a.weight ? ` · ${a.weight}%` : ''}`, color: unitColor(u) }); });
  return items.sort((a, b) => (a.start ?? '00:00').localeCompare(b.start ?? '00:00'));
}

// Busy intervals for the planner. Planned study counts: a plan is a promise.
export function busy(date, { skipTasks = null } = {}) {
  const iv = [];
  classesOn(date).forEach(c => { const s = toMin(c.start); iv.push([s, until(s, c.end, s + 60)]); });
  shiftsOn(date).forEach(sh => { const s = toMin(sh.start); const e = until(s, sh.end, s + 240); iv.push([Math.max(0, s - 30), Math.min(1440, e + 30)]); }); // travel either side
  busyBlocksOn(date).forEach(b => { const s = toMin(b.from); iv.push([s, until(s, b.to, s + 60)]); });
  db.tasks.filter(t => t.date === date && t.start && !(skipTasks && skipTasks(t))).forEach(t => { const s = toMin(t.start); iv.push([s, until(s, t.end, s + (t.mins || 60))]); });
  return mergeIv(iv);
}
export const mergeIv = iv => iv.filter(([s, e]) => e > s).sort((a, b) => a[0] - b[0]).reduce((out, [s, e]) => {
  const last = out.at(-1);
  if (last && s <= last[1]) last[1] = Math.max(last[1], e); else out.push([s, e]);
  return out;
}, []);

// ---------- progress, XP, streak ----------
export const blockMins = t => (t.start && t.end ? Math.max(0, toMin(t.end) - toMin(t.start)) : Number(t.mins) || 30);
export function hoursFor(a) {
  const mine = db.tasks.filter(t => t.assessId === a.id);
  const done = sum(mine.filter(t => t.done).map(blockMins)) / 60;
  const planned = sum(mine.filter(t => !t.done && t.date >= dayKey()).map(blockMins)) / 60;
  const need = needHours(a);
  return { need, done, planned, left: Math.max(0, need - done), toPlan: Math.max(0, need - done - planned), pct: need ? clamp(done / need * 100, 0, 100) : 0, plannedPct: need ? clamp(planned / need * 100, 0, 100) : 0 };
}
// Hours per weight point: a 40% exam is roughly twice the work of a 20% one. Overridable per assessment.
const PER_POINT = { exam: 0.6, test: 0.45, quiz: 0.3, assignment: 0.5, report: 0.55, presentation: 0.45, lab: 0.35 };
const FLAT = { exam: 12, test: 6, quiz: 2, assignment: 8, report: 8, presentation: 6, lab: 3 };
export function needHours(a) {
  if (Number(a.hours) > 0) return clamp(Number(a.hours), 0.5, 200);
  const w = Number(a.weight);
  // Aiming for HD needs more than the average student's hours.
  const est = (w > 0 ? w * (PER_POINT[a.kind] ?? 0.5) : FLAT[a.kind] ?? 6) * 1.15;
  return clamp(Math.round(est * 2) / 2, 1, 60);
}

export const LEVEL_XP = lv => 120 + (lv - 1) * 60; // xp needed to go from lv to lv+1
export function level(xp = db.xp) {
  let lv = 1, left = xp;
  while (left >= LEVEL_XP(lv)) { left -= LEVEL_XP(lv); lv++; }
  return { lv, into: left, need: LEVEL_XP(lv), pct: (left / LEVEL_XP(lv)) * 100 };
}
export const RANKS = ['Fresher', 'Note taker', 'Library regular', 'Grinder', 'Locked in', 'Deep worker', 'HD hunter', 'Dean’s list', 'Academic weapon'];
export const rank = lv => RANKS[Math.min(RANKS.length - 1, Math.floor((lv - 1) / 2))];

export const doneDay = t => (t.doneAt ? dayKey(new Date(t.doneAt)) : t.date);
export const doneOn = date => db.tasks.filter(t => t.done && doneDay(t) === date);
// Days that neither add to nor break a streak: your days off, "Can't study today",
// and days a streak freeze covered.
export const restDay = date => {
  const st = db.settings.study;
  return (st.daysOff ?? []).includes(dow(date)) || (st.skip ?? []).includes(date) || (db.rewards.frozenDays ?? []).includes(date);
};
export function streak() {
  const days = new Set(db.tasks.filter(t => t.done).map(doneDay));
  let n = 0, d = dayKey();
  if (!days.has(d)) d = addDays(d, -1); // today still counts until midnight
  for (let i = 0; i < 1500; i++) {
    if (days.has(d)) n++;
    else if (!restDay(d)) break;
    d = addDays(d, -1);
  }
  return n;
}

// Today's quota: all of today's tasks by default, at least one.
export function quota(date = dayKey()) {
  const list = tasksOn(date);
  const done = doneOn(date).length;
  const want = Number(db.settings.quota) > 0 ? Number(db.settings.quota) : Math.max(1, list.length);
  return { done, want, pct: clamp(done / want * 100, 0, 100), met: done >= want, earned: db.rewards.earnedDays.includes(date) };
}

export const countdownDays = a => daysBetween(dayKey(), a.due);
