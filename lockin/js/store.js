// All data lives in one JSON object in localStorage on this device. One person's
// semester is small, so it is read once and written whole after each change.
import { uid } from './util.js';

const KEY = 'lockin:v1';
const listeners = new Set();

export const DEFAULTS = () => ({
  units: [],        // { id, code, name, credits, color, canvasId, target }
  assessments: [],  // { id, unitId, title, kind, weight, due, dueTime, score, done, hours, canvasId, source }
  classes: [],      // { id, unitId, kind, day (0-6), start, end, room }
  shifts: [],       // { id, title, date | null, day | null (weekly), start, end }
  tasks: [],        // { id, title, unitId, assessId, date, start, end, mins, done, doneAt, source, note }
  rewards: {
    pool: [
      { id: 'r1', label: '30 min of gaming', rarity: 'common' },
      { id: 'r2', label: 'An episode of your show', rarity: 'common' },
      { id: 'r3', label: 'Bubble tea run', rarity: 'rare' },
      { id: 'r4', label: 'Walk outside with music', rarity: 'common' },
      { id: 'r5', label: 'Order your favourite food', rarity: 'epic' },
      { id: 'r6', label: 'A guilt-free evening off', rarity: 'legendary' },
      { id: 'r7', label: '20 min nap', rarity: 'common' },
      { id: 'r8', label: 'Buy that small thing on your list', rarity: 'rare' },
    ],
    keys: 0,
    history: [],     // { id, label, rarity, how, at }
    earnedDays: [],  // days whose quota already paid out
    grant: null,     // { date, n, week } keys the last quota paid, so undo can take them back
    weekPaid: [],    // Mondays whose weekly goal already paid a key
    freezes: 0,      // streak freezes held (max 2)
    frozenDays: [],  // days a freeze covered
    quests: null,    // { date, list: [{ id, label, want, ref, done }], bonus }
    questDays: 0,    // days all three quests were cleared
    boost: false,    // next chest is rare or better
    pity: 0,         // chests opened since the last epic or legendary
    badges: {},      // id -> time earned
    readOn: null,    // last day a Claude note was opened
  },
  xp: 0,
  log: [],           // { date, mins, tasks } per day, for the streak
  feed: { lastFetch: 0, generatedAt: null, week: null, notes: [], error: null },
  settings: {
    name: '',
    theme: 'auto',
    sound: false,
    haptics: true,
    quota: 0,            // 0 = all of today's tasks (at least one)
    study: { from: '08:30', to: '22:30', wkndFrom: '', wkndTo: '', session: 90, perDay: 240, breakMin: 15, peak: 'morning', horizon: 21, daysOff: [], finishEarly: 1, busy: [], skip: [] },
    gpa: { scale: 4, bands: { HD: 80, D: 70, C: 60, P: 50 }, goal: 4 },
    relay: { url: '', token: '' },
    canvas: { domain: '', token: '', lastSync: 0 },
    feedPass: '',
    notify: false,
    reminded: {},
    onboarded: false,
    demo: false,
  },
});

function merge(base, saved) {
  if (!saved || typeof saved !== 'object' || Array.isArray(saved)) return saved ?? base;
  const out = { ...base };
  for (const [k, v] of Object.entries(saved)) {
    out[k] = base[k] && typeof base[k] === 'object' && !Array.isArray(base[k]) ? merge(base[k], v) : v;
  }
  return out;
}

function read() {
  try { return merge(DEFAULTS(), JSON.parse(localStorage.getItem(KEY) || 'null')); } catch { return DEFAULTS(); }
}

export const db = read();

let saveTimer = 0;
export function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => {
    try { localStorage.setItem(KEY, JSON.stringify(db)); } catch (e) { console.warn('save failed', e); }
  }, 60);
  listeners.forEach(fn => fn());
}
export const onChange = fn => listeners.add(fn);

// Persist straight away (before the page may close).
export function flush() { clearTimeout(saveTimer); try { localStorage.setItem(KEY, JSON.stringify(db)); } catch {} }
addEventListener('pagehide', flush);

export function replaceAll(next) {
  const fresh = merge(DEFAULTS(), next);
  for (const k of Object.keys(db)) delete db[k];
  Object.assign(db, fresh);
  save();
}

// Collections
export const add = (coll, obj, prefix = coll[0]) => { const e = { id: uid(prefix), ...obj }; db[coll].push(e); save(); return e; };
export const update = (coll, id, patch) => { const e = db[coll].find(x => x.id === id); if (e) { Object.assign(e, patch); save(); } return e; };
export const remove = (coll, id) => { const i = db[coll].findIndex(x => x.id === id); if (i < 0) return null; const [e] = db[coll].splice(i, 1); save(); return e; };
export const byId = (coll, id) => db[coll].find(x => x.id === id) ?? null;
