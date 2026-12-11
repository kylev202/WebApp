// Getting data in without typing it: Canvas (through your relay), Loop (same site,
// same device), the Claude feed (data/feed.json written by the routine), backups,
// and a calendar file out so your phone's own calendar does the reminding.
import { db, save, add, replaceAll } from './store.js';
import { dayKey, pad, uid, addDays, toMin } from './util.js';
import { open as openSealed } from './crypto.js';

// ---------- relay + Canvas ----------
export function cleanUrl(s) {
  let u = String(s ?? '').trim().replace(/\s+/g, '');
  if (u && !/^https?:\/\//i.test(u)) u = `https://${u}`;
  return u.replace(/^(https?:\/\/[^/]+).*$/i, '$1').toLowerCase();
}
async function relayFetch(path, headers = {}) {
  const r = db.settings.relay;
  if (!r.url || !r.token) throw new Error('Add your relay address and token first');
  let res;
  try { res = await fetch(`${cleanUrl(r.url)}${path}`, { headers: { Authorization: `Bearer ${r.token}`, ...headers } }); }
  catch { throw new Error('Can’t reach your relay. Check the address, then try again.'); }
  const text = await res.text().catch(() => '');
  let data = {};
  try { data = JSON.parse(text) ?? {}; } catch {}
  if (!res.ok) {
    const err = new Error(data.error ?? data.errors?.[0]?.message ?? (text.trim().slice(0, 120) || `Relay error ${res.status}`));
    err.status = res.status; throw err;
  }
  return data;
}
export async function testRelay() {
  const r = db.settings.relay;
  const pub = await fetch(cleanUrl(r.url)).then(x => x.json()).catch(() => null);
  if (!pub || pub.loop !== 'relay') return { ok: false, why: 'That address doesn’t answer like a Loop relay.' };
  try { await relayFetch('/ping'); } catch (e) { return { ok: false, why: e.status === 401 ? 'The relay is there but the token is wrong.' : e.message }; }
  return { ok: true, version: pub.version };
}
const canvasGet = async path => {
  const c = db.settings.canvas;
  for (let tries = 0; ; tries++) {
    try { return await relayFetch(`/canvas/${path}`, { 'X-Canvas-Domain': c.domain, 'X-Canvas-Token': c.token }); }
    catch (err) {
      if (err.status !== 403 || !/rate limit/i.test(err.message) || tries >= 3) throw err;
      await new Promise(r => setTimeout(r, 1500 * 2 ** tries));
    }
  }
};
const reEscape = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const kindOf = name => (/\bexam\b|final/i.test(name) ? 'exam' : /test|mid-?sem/i.test(name) ? 'test' : /quiz/i.test(name) ? 'quiz' : /present/i.test(name) ? 'presentation' : /report/i.test(name) ? 'report' : /\blab\b/i.test(name) ? 'lab' : 'assignment');

export async function syncCanvas(progress = () => {}) {
  const c = db.settings.canvas;
  if (!c.domain || !c.token) throw new Error('Add your Canvas address and token first');
  const list = await canvasGet('courses?enrollment_state=active&per_page=50');
  if (!Array.isArray(list)) throw new Error('Canvas didn’t send a course list');
  let added = 0, updated = 0; const skipped = [];
  for (const cc of list.filter(x => x.name && !x.access_restricted_by_date)) {
    progress(cc.name);
    const code = (String(cc.course_code ?? cc.name).toUpperCase().match(/[A-Z]{3,5}\d{3,5}[A-Z]?/) ?? [String(cc.course_code ?? '').slice(0, 10).toUpperCase()])[0];
    let unit = db.units.find(u => u.canvasId === cc.id) ?? db.units.find(u => u.code === code);
    const name = String(cc.name).replace(new RegExp(`^${reEscape(code)}\\s*[-:–]?\\s*`, 'i'), '').slice(0, 70) || code;
    if (!unit) unit = add('units', { code, name, credits: 12.5, color: db.units.length % 6, canvasId: cc.id, target: 'HD' }, 'u');
    else if (!unit.canvasId) unit.canvasId = cc.id;
    let groups;
    try { groups = await canvasGet(`courses/${cc.id}/assignment_groups?include[]=assignments&include[]=submission&per_page=50`); } catch { groups = null; }
    if (!Array.isArray(groups)) { skipped.push(code); continue; }
    for (const g of groups) {
      const each = g.assignments?.length ? Number(g.group_weight || 0) / g.assignments.length : 0;
      for (const a of g.assignments ?? []) {
        if (!a.due_at && a.submission?.score == null) continue;
        const due = a.due_at ? new Date(a.due_at) : null;
        const sub = a.submission ?? {};
        const fields = {
          unitId: unit.id, title: String(a.name).slice(0, 80), kind: kindOf(a.name),
          weight: Math.round(each * 10) / 10, due: due ? dayKey(due) : dayKey(), dueTime: due ? `${pad(due.getHours())}:${pad(due.getMinutes())}` : '',
          score: sub.score != null && a.points_possible ? Math.round((sub.score / a.points_possible) * 1000) / 10 : null,
          done: ['submitted', 'graded', 'pending_review'].includes(sub.workflow_state), canvasId: a.id, source: 'canvas',
        };
        const existing = db.assessments.find(x => x.canvasId === a.id);
        if (existing) { Object.assign(existing, { ...fields, hours: existing.hours, weight: existing.weightLocked ? existing.weight : fields.weight }); updated++; }
        else { db.assessments.push({ id: uid('a'), ...fields }); added++; }
      }
    }
  }
  db.settings.canvas.lastSync = Date.now();
  save();
  return { added, updated, skipped };
}

// ---------- Loop (same site, same device) ----------
export async function loopAvailable() {
  if (indexedDB.databases) { const all = await indexedDB.databases().catch(() => []); return all.some(d => d.name === 'loop'); }
  return true;
}
function readLoop() {
  return new Promise((resolve, reject) => {
    const req = indexedDB.open('loop');
    let fresh = false;
    req.onupgradeneeded = () => { fresh = true; req.transaction.abort(); };
    req.onerror = () => reject(new Error(fresh ? 'No Loop data on this device' : 'Couldn’t open Loop’s data'));
    req.onsuccess = () => {
      const d = req.result;
      if (!d.objectStoreNames.contains('entries')) { d.close(); return reject(new Error('No Loop data on this device')); }
      const tx = d.transaction(['entries', 'kv']);
      const out = { entries: [], kv: {} };
      tx.objectStore('entries').getAll().onsuccess = e => { out.entries = e.target.result; };
      const kv = tx.objectStore('kv');
      const keys = kv.getAllKeys(), vals = kv.getAll();
      tx.oncomplete = () => { keys.result.forEach((k, i) => { out.kv[k] = vals.result[i]; }); d.close(); resolve(out); };
      tx.onerror = () => reject(tx.error);
    };
  });
}
export async function importLoop() {
  const { entries, kv } = await readLoop();
  const of = t => entries.filter(e => e.type === t);
  const idMap = new Map();
  let units = 0, assess = 0, classes = 0, shifts = 0;
  for (const c of of('course')) {
    let u = db.units.find(x => x.code === c.code);
    if (!u) { u = add('units', { code: c.code, name: c.name || c.code, credits: Number(c.credits) > 6 ? Number(c.credits) : 12.5, color: db.units.length % 6, canvasId: c.canvasId ?? null, target: 'HD', loopId: c.id }, 'u'); units++; }
    idMap.set(c.id, u.id);
  }
  for (const a of of('assessment')) {
    const unitId = idMap.get(a.courseId); if (!unitId) continue;
    const exists = db.assessments.find(x => (a.canvasId && x.canvasId === a.canvasId) || x.loopId === a.id || (x.unitId === unitId && x.title === a.title));
    const fields = { unitId, title: a.title, kind: a.kind || 'assignment', weight: Number(a.weight) || 0, due: a.due, dueTime: a.dueTime || '', score: a.score ?? null, done: !!a.done, hours: a.hours || null, canvasId: a.canvasId ?? null, loopId: a.id, source: 'loop' };
    if (exists) Object.assign(exists, fields); else { db.assessments.push({ id: uid('a'), ...fields }); assess++; }
  }
  for (const c of of('class')) {
    const unitId = idMap.get(c.courseId); if (!unitId) continue;
    if (db.classes.some(x => x.loopId === c.id || (x.unitId === unitId && x.day === Number(c.day) && x.start === c.start))) continue;
    db.classes.push({ id: uid('c'), unitId, kind: c.kind || 'Class', day: Number(c.day), start: c.start, end: c.end, room: c.room || '', loopId: c.id }); classes++;
  }
  const jobs = kv.jobs?.length ? kv.jobs : [{ id: 'main', name: kv.job?.name || 'Work' }];
  const since = addDays(dayKey(), -7);
  for (const s of of('shift').filter(s => s.date >= since)) {
    if (db.shifts.some(x => x.loopId === s.id)) continue;
    const j = jobs.find(x => x.id === s.jobId) ?? jobs[0];
    db.shifts.push({ id: uid('s'), title: `${j.name} shift`, date: s.date, day: null, start: s.start, end: s.end, loopId: s.id }); shifts++;
  }
  if (kv.relay?.url && !db.settings.relay.url) db.settings.relay = { url: kv.relay.url, token: kv.relay.token || '' };
  if (kv.canvas?.domain && !db.settings.canvas.domain) db.settings.canvas = { ...db.settings.canvas, domain: kv.canvas.domain, token: kv.canvas.token || '' };
  if (kv.studyPrefs) db.settings.study = { ...db.settings.study, ...['from', 'to', 'session', 'perDay'].reduce((o, k) => (kv.studyPrefs[k] ? { ...o, [k]: kv.studyPrefs[k] } : o), {}) };
  save();
  return { units, assess, classes, shifts };
}

// ---------- Claude feed ----------
// The routine writes data/feed.json: plain (no marks), or sealed with a passphrase.
// Entries carry stable ids, so fetching again updates instead of duplicating, and
// anything you ticked off here stays ticked.
async function getJson(path) {
  const res = await fetch(`${path}?t=${Date.now()}`, { cache: 'no-store' });
  if (!res.ok) return null;
  return res.json().catch(() => null);
}
export async function fetchFeed({ quiet = false } = {}) {
  // One file: plain JSON, or a sealed box from tools/seal.mjs.
  let feed = await getJson('data/feed.json');
  if (feed?.lockin === 'sealed') {
    if (!db.settings.feedPass) { db.feed.error = 'The feed is sealed. Add the passphrase in Settings.'; save(); if (quiet) return null; throw new Error(db.feed.error); }
    feed = await openSealed(feed, db.settings.feedPass);
  }
  const notes = await getJson('notes/index.json');
  db.feed.notes = Array.isArray(notes?.notes) ? notes.notes : [];
  db.feed.lastFetch = Date.now();
  if (!feed || feed.example) { db.feed.error = null; save(); return { empty: true }; }
  const r = applyFeed(feed);
  db.feed.error = null;
  save();
  return r;
}

export function applyFeed(feed) {
  let n = { units: 0, assessments: 0, tasks: 0 };
  const unitByCode = code => db.units.find(u => u.code.toUpperCase() === String(code).toUpperCase());
  for (const fu of feed.units ?? []) {
    if (!fu.code) continue;
    let u = unitByCode(fu.code);
    if (!u) { u = add('units', { code: fu.code.toUpperCase(), name: fu.name || fu.code, credits: Number(fu.credits) || 12.5, color: db.units.length % 6, target: 'HD', canvasId: fu.canvasId ?? null }, 'u'); n.units++; }
    else { if (fu.name && u.name === u.code) u.name = fu.name; }
  }
  for (const fa of feed.assessments ?? []) {
    const u = unitByCode(fa.unit); if (!u || !fa.title) continue;
    const key = fa.id ? `f_${fa.id}` : null;
    let a = db.assessments.find(x => (key && x.feedId === key) || (fa.canvasId && x.canvasId === fa.canvasId) || (x.unitId === u.id && x.title.toLowerCase() === String(fa.title).toLowerCase()));
    const fields = { unitId: u.id, title: fa.title, kind: fa.kind || 'assignment', weight: Number(fa.weight) || 0, due: fa.due || null, dueTime: fa.dueTime || '', feedId: key, canvasId: fa.canvasId ?? null, hurdle: !!fa.hurdle, note: fa.note || '' };
    if (fa.score != null) fields.score = fa.score;
    if (fa.done != null) fields.done = !!fa.done;
    if (fa.hours) fields.hours = fa.hours;
    if (a) { const keep = { score: a.score, done: a.done }; Object.assign(a, fields); if (fa.score == null) a.score = keep.score; if (fa.done == null) a.done = keep.done; }
    else { db.assessments.push({ id: uid('a'), score: null, done: false, source: 'claude', ...fields }); n.assessments++; }
  }
  const seen = new Set();
  for (const ft of feed.tasks ?? []) {
    if (!ft.title || !ft.date) continue;
    const key = `c_${ft.id ?? `${ft.date}_${ft.title}`}`;
    seen.add(key);
    const u = ft.unit ? unitByCode(ft.unit) : null;
    const a = ft.assessment && u ? db.assessments.find(x => x.unitId === u.id && x.title.toLowerCase() === String(ft.assessment).toLowerCase()) : null;
    const fields = { title: ft.title, note: ft.note || '', unitId: u?.id ?? null, assessId: a?.id ?? null, date: ft.date, start: ft.start || null, end: ft.end || null, mins: Number(ft.mins) || (ft.start && ft.end ? toMin(ft.end) - toMin(ft.start) : 45), source: 'claude', feedId: key, link: ft.link || null };
    const t = db.tasks.find(x => x.feedId === key);
    if (t) { const done = t.done, doneAt = t.doneAt; Object.assign(t, fields); t.done = done; t.doneAt = doneAt; }
    else { db.tasks.push({ id: uid('t'), done: false, doneAt: null, ...fields }); n.tasks++; }
  }
  // Claude's tasks that vanished from the feed and aren't done yet were replanned: drop them.
  db.tasks = db.tasks.filter(t => !(t.source === 'claude' && !t.done && t.date >= dayKey() && !seen.has(t.feedId)));
  if (feed.week) db.feed.week = feed.week;
  db.feed.today = feed.today?.message ? { date: feed.today.date, message: String(feed.today.message) } : null;
  db.feed.generatedAt = feed.generatedAt ?? null;
  return n;
}

// ---------- backup ----------
export function exportJson() {
  const copy = JSON.parse(JSON.stringify(db));
  copy.settings.relay.token = ''; copy.settings.canvas.token = ''; copy.settings.feedPass = '';
  download(`lockin-backup-${dayKey()}.json`, JSON.stringify(copy, null, 2), 'application/json');
}
export async function importJson(file) {
  const data = JSON.parse(await file.text());
  if (!data || !Array.isArray(data.units)) throw new Error('That file isn’t a Lock in backup');
  const keep = { relay: db.settings.relay, canvas: db.settings.canvas, feedPass: db.settings.feedPass };
  replaceAll(data);
  Object.assign(db.settings, keep);
  save();
}

// ---------- calendar out (.ics with alarms) ----------
const icsDate = (d, t) => `${d.replaceAll('-', '')}T${(t || '09:00').replace(':', '')}00`;
const icsEsc = s => String(s ?? '').replace(/[\\;,]/g, m => `\\${m}`).replace(/\n/g, '\\n');
export function exportIcs() {
  const lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Lock in//Study//EN', 'CALSCALE:GREGORIAN', 'X-WR-CALNAME:Lock in'];
  const stamp = new Date().toISOString().replace(/[-:]/g, '').slice(0, 15) + 'Z';
  const unitCode = id => db.units.find(u => u.id === id)?.code ?? '';
  for (const a of db.assessments.filter(a => a.due && !a.done && a.due >= dayKey())) {
    lines.push('BEGIN:VEVENT', `UID:${a.id}@lockin`, `DTSTAMP:${stamp}`,
      a.dueTime ? `DTSTART:${icsDate(a.due, a.dueTime)}` : `DTSTART;VALUE=DATE:${a.due.replaceAll('-', '')}`,
      `SUMMARY:${icsEsc(`DUE ${unitCode(a.unitId)}: ${a.title}${a.weight ? ` (${a.weight}%)` : ''}`)}`,
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:-P3D', `DESCRIPTION:${icsEsc(`${a.title} due in 3 days`)}`, 'END:VALARM',
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:-P1D', `DESCRIPTION:${icsEsc(`${a.title} due tomorrow`)}`, 'END:VALARM', 'END:VEVENT');
  }
  for (const t of db.tasks.filter(t => t.start && t.end && !t.done && t.date >= dayKey())) {
    lines.push('BEGIN:VEVENT', `UID:${t.id}@lockin`, `DTSTAMP:${stamp}`, `DTSTART:${icsDate(t.date, t.start)}`, `DTEND:${icsDate(t.date, t.end)}`,
      `SUMMARY:${icsEsc(`Study · ${t.title}`)}`, 'BEGIN:VALARM', 'ACTION:DISPLAY', 'TRIGGER:-PT10M', `DESCRIPTION:${icsEsc(t.title)}`, 'END:VALARM', 'END:VEVENT');
  }
  lines.push('END:VCALENDAR');
  download(`lockin-${dayKey()}.ics`, lines.join('\r\n'), 'text/calendar');
}

function download(name, text, type) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([text], { type }));
  a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
