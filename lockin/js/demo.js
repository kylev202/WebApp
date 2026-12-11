// A sample semester, so every screen can be tried before real data arrives.
// Clearly labelled in the app and removable in Settings.
import { db, save } from './store.js';
import { dayKey, addDays, uid, weekStart } from './util.js';

export function loadDemo() {
  const t = dayKey();
  const U = [
    ['COS30049', 'Computing Technology Innovation Project', 0],
    ['SWE30003', 'Software Architectures and Design', 2],
    ['COS30019', 'Introduction to Artificial Intelligence', 3],
    ['TNE30019', 'Unix for Telecommunications', 1],
  ].map(([code, name, color]) => ({ id: uid('u'), code, name, credits: 12.5, color, target: 'HD', canvasId: null, demo: true }));
  const [a, b, c, d] = U;
  const A = (u, title, kind, weight, due, extra = {}) => ({ id: uid('a'), unitId: u.id, title, kind, weight, due, dueTime: extra.dueTime ?? '23:59', score: extra.score ?? null, done: extra.done ?? false, hours: null, source: 'demo', demo: true });
  const assess = [
    A(a, 'Project proposal', 'report', 10, addDays(t, -20), { done: true, score: 86 }),
    A(a, 'Sprint 1 demo', 'presentation', 15, addDays(t, -6), { done: true, score: 78 }),
    A(a, 'Sprint 2 report', 'report', 25, addDays(t, 9)),
    A(a, 'Final presentation', 'presentation', 50, addDays(t, 27)),
    A(b, 'Quiz 1', 'quiz', 5, addDays(t, -13), { done: true, score: 90 }),
    A(b, 'Design assignment 1', 'assignment', 20, addDays(t, -3), { done: true, score: 82 }),
    A(b, 'Quiz 2', 'quiz', 5, addDays(t, 2), { dueTime: '17:00' }),
    A(b, 'Design assignment 2', 'assignment', 30, addDays(t, 16)),
    A(b, 'Final exam', 'exam', 40, addDays(t, 33), { dueTime: '09:00' }),
    A(c, 'Assignment 1: search', 'assignment', 20, addDays(t, -9), { done: true, score: 74 }),
    A(c, 'Mid-semester test', 'test', 20, addDays(t, 5), { dueTime: '14:30' }),
    A(c, 'Assignment 2: inference engine', 'assignment', 25, addDays(t, 19)),
    A(c, 'Final exam', 'exam', 35, addDays(t, 31), { dueTime: '13:00' }),
    A(d, 'Lab portfolio', 'lab', 30, addDays(t, 12)),
    A(d, 'Shell scripting test', 'test', 30, addDays(t, 7), { dueTime: '10:30' }),
    A(d, 'Final exam', 'exam', 40, addDays(t, 29), { dueTime: '09:00' }),
  ];
  const C = (u, kind, day, start, end, room) => ({ id: uid('c'), unitId: u.id, kind, day, start, end, room, demo: true });
  const classes = [
    C(a, 'Workshop', 1, '10:30', '12:30', 'ATC620'), C(b, 'Lecture', 1, '14:30', '16:30', 'AMDC301'),
    C(c, 'Lecture', 2, '09:30', '11:30', 'EN102'), C(d, 'Lab', 2, '13:30', '15:30', 'BA603'),
    C(b, 'Tutorial', 3, '11:30', '13:30', 'TD224'), C(c, 'Tutorial', 4, '10:30', '12:30', 'ATC325'),
    C(d, 'Lecture', 4, '15:30', '16:30', 'AGSE206'),
  ];
  const ws = weekStart(t);
  const shifts = [
    { id: uid('s'), title: 'Café shift', date: null, day: 5, start: '17:00', end: '22:00', demo: true },
    { id: uid('s'), title: 'Café shift', date: null, day: 6, start: '09:00', end: '15:00', demo: true },
    { id: uid('s'), title: 'Café shift', date: addDays(ws, 2), day: null, start: '18:00', end: '22:00', demo: true },
  ];
  const tasks = [
    { id: uid('t'), title: 'Read week 7 lecture notes and make flashcards', unitId: c.id, assessId: null, date: t, start: null, end: null, mins: 45, done: false, doneAt: null, source: 'claude', note: 'Claude’s note: search heuristics come up in the test', demo: true },
    { id: uid('t'), title: 'Two past shell-scripting questions', unitId: d.id, assessId: null, date: t, start: null, end: null, mins: 40, done: false, doneAt: null, source: 'claude', demo: true },
  ];
  db.units.push(...U); db.assessments.push(...assess); db.classes.push(...classes); db.shifts.push(...shifts); db.tasks.push(...tasks);
  db.feed.week = {
    start: ws,
    message: 'Big week: the AI mid-sem test and the Unix scripting test land within two days of each other. Revision for both is booked in your best morning windows; Sprint 2 writing starts Thursday so it isn’t a weekend rush.',
    focus: [
      { title: 'COS30019 mid-sem test', why: 'Search, heuristics and CSPs. Practise by hand, not by re-reading.' },
      { title: 'TNE30019 shell test', why: 'Do the lab 6 and 7 exercises without notes.' },
      { title: 'COS30049 Sprint 2 report', why: 'Outline it this week; 25% of the unit.' },
    ],
  };
  db.feed.today = { date: t, message: 'Morning: two short revision blocks today, AI search heuristics then shell scripting past questions. Nearest deadline is the SWE30003 quiz in 2 days, so skim the week 5 notes tonight.' };
  db.feed.generatedAt = new Date().toISOString();
  db.settings.demo = true;
  db.settings.onboarded = true;
  db.rewards.keys = Math.max(db.rewards.keys, 1);
  db.xp = Math.max(db.xp, 340);
  save();
}

export function clearDemo() {
  db.units = db.units.filter(x => !x.demo);
  const unitIds = new Set(db.units.map(u => u.id));
  db.assessments = db.assessments.filter(x => !x.demo && unitIds.has(x.unitId));
  db.classes = db.classes.filter(x => !x.demo);
  db.shifts = db.shifts.filter(x => !x.demo);
  db.tasks = db.tasks.filter(x => !x.demo && (!x.unitId || unitIds.has(x.unitId)));
  db.feed.week = null; db.feed.today = null; db.feed.generatedAt = null;
  db.settings.demo = false;
  save();
}
