// Lock in: router, navigation, one delegated event layer, the focus timer, reminders.
import { db, save, onChange, replaceAll, DEFAULTS, byId } from './store.js';
import { $, $$, esc, dayKey, toMin, minNow, time12, pad, reduceMotion, num, plural, dayLabel, addDays, uid } from './util.js';
import { overdue, openAssessments, hoursFor, unitById, level } from './model.js';
import { buildPlan } from './planner.js';
import { icon, toast, openSheet, closeSheet, openOverlay } from './ui.js';
import { bindHolds, roll, Sfx, Hap, spring, payoff } from './juice.js';
import { completeTask, undoTask, chestPrize, spendKey, spinWheel, wheelItems, prizeCard, applyFreezes, ensureQuests, markNoteRead } from './rewards.js';
import { unitSheet, assessSheet, classSheet, shiftSheet, taskSheet, setRerender } from './forms.js';
import { syncCanvas, testRelay, importLoop, loopAvailable, fetchFeed, exportJson, importJson, exportIcs } from './sync.js';
import { loadDemo, clearDemo } from './demo.js';
import { today } from './views/today.js';
import { plan, planState } from './views/plan.js';
import { due } from './views/due.js';
import { unitsView, unitDetail } from './views/units.js';
import { grades } from './views/grades.js';
import { notes, clearNoteCache } from './views/notes.js';
import { rewardsView } from './views/rewards.js';
import { settings } from './views/settings.js';

const NAV = [
  ['today', 'Today', 'today'],
  ['plan', 'Plan', 'calendar'],
  ['due', 'Deadlines', 'due'],
  ['units', 'Units', 'units'],
  ['grades', 'Grades', 'grades'],
  ['notes', 'Notes', 'notes'],
  ['rewards', 'Rewards', 'rewards'],
];
const MOBILE = ['today', 'plan', 'due', 'units', 'rewards'];

// ---------- theme ----------
const mq = matchMedia('(prefers-color-scheme: dark)');
function applyTheme() {
  const t = db.settings.theme === 'auto' ? (mq.matches ? 'dark' : 'light') : db.settings.theme;
  document.documentElement.classList.add('no-trans');
  document.documentElement.dataset.theme = t;
  $('meta[name="theme-color"]')?.setAttribute('content', t === 'dark' ? '#12110d' : '#f1eee6');
  requestAnimationFrame(() => requestAnimationFrame(() => document.documentElement.classList.remove('no-trans')));
}
mq.addEventListener?.('change', applyTheme);

// ---------- shell ----------
function shell() {
  const lateCount = overdue().length;
  const dueSoon = openAssessments().filter(a => a.due <= addDays(dayKey(), 3)).length + lateCount;
  document.body.innerHTML = `<a class="vh" href="#main">Skip to content</a>
  <div class="shell">
    <nav class="rail" aria-label="Main">
      <div class="brand"><span class="brand-mark"><i></i></span><span>Lock in</span></div>
      ${NAV.map(([r, l, ic]) => `<a class="nav-link" href="#/${r}" data-nav="${r}">${icon(ic)}<span>${l}</span>${r === 'due' && dueSoon ? `<b class="count">${dueSoon}</b>` : ''}</a>`).join('')}
      <div class="rail-foot">
        <a class="nav-link" href="#/settings" data-nav="settings">${icon('settings')}<span>Settings</span></a>
      </div>
    </nav>
    <main class="view" id="main" tabindex="-1"></main>
  </div>
  <nav class="tabbar" aria-label="Main"><span class="pill" aria-hidden="true"></span>
    ${MOBILE.map(r => { const [, l, ic] = NAV.find(n => n[0] === r); return `<a class="tab-btn" href="#/${r}" data-nav="${r}">${icon(ic)}<span>${l === 'Deadlines' ? 'Due' : l}</span>${r === 'due' && dueSoon ? `<b class="badge">${dueSoon}</b>` : ''}</a>`; }).join('')}
  </nav>`;
}

const pill = (() => {
  let sp = null;
  return () => {
    const bar = $('.tabbar'), el = $('.pill', bar), cur = $('.tab-btn[aria-current="page"]', bar);
    if (!bar || !cur || getComputedStyle(bar).display === 'none') { if (el) el.style.opacity = cur ? 1 : 0; return; }
    el.style.opacity = 1;
    const br = bar.getBoundingClientRect(), r = cur.getBoundingClientRect();
    el.style.width = `${r.width}px`;
    sp ??= spring((x, v) => { const s = Math.min(0.3, Math.abs(v) / 2600); el.style.transform = `translateX(${x}px) scale(${1 + s}, ${1 - 0.4 * s})`; }, { k: 420, c: 26 });
    sp.set(r.left - br.left);
  };
})();
addEventListener('resize', () => pill());

// ---------- routing ----------
const route = () => { const parts = (location.hash.replace(/^#\/?/, '') || 'today').split('/'); return { name: parts[0], arg: parts.slice(1).join('/') ? decodeURIComponent(parts.slice(1).join('/')) : null }; };
let lastRoute = '';
export function render({ keepScroll = true } = {}) {
  const { name, arg } = route();
  const views = { today, plan, due, units: () => (arg ? unitDetail(arg) : unitsView()), grades, notes: () => notes(arg), rewards: rewardsView, settings };
  const view = views[name] ?? today;
  const main = $('#main');
  const key = `${name}/${arg ?? ''}`;
  const changed = key !== lastRoute;
  const y = scrollY;
  main.innerHTML = view();
  if (name === 'units' && !arg) main.querySelector('.topbar .hud')?.insertAdjacentHTML('afterbegin', `<a class="btn sm ghost" href="#/grades">${icon('grades')} Grades</a><a class="btn sm ghost" href="#/notes">${icon('notes')} Notes</a>`);
  if (matchMedia('(max-width: 860px)').matches && name !== 'settings') main.querySelector('.topbar .hud')?.insertAdjacentHTML('beforeend', `<a class="icon-btn" href="#/settings" aria-label="Settings">${icon('settings')}</a>`);
  $$('[data-nav]').forEach(a => { const on = a.dataset.nav === name || (name === 'units' && a.dataset.nav === 'units'); on ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'); });
  document.title = `${({ today: 'Today', plan: 'Plan', due: 'Deadlines', units: 'Units', grades: 'Grades', notes: 'Notes', rewards: 'Rewards', settings: 'Settings' })[name] ?? 'Today'} · Lock in`;
  bindHolds(main, { onComplete, onUndo, onHint: () => toast('Hold the circle to lock it in') });
  if (name === 'notes' && db.feed.notes?.length) markNoteRead();
  pill();
  if (changed) {
    lastRoute = key;
    scrollTo(0, 0);
    if (!reduceMotion()) main.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 240, easing: 'cubic-bezier(.23,1,.32,1)' });
  } else if (keepScroll) scrollTo(0, y);
}
setRerender(() => render());
addEventListener('hashchange', () => { closeSheet(true); busy = false; render(); });

function refreshHud() {
  const lv = level();
  $$('[data-roll="keys"], [data-roll="keys2"]').forEach(el => roll(el, db.rewards.keys));
  $$('[data-roll="lv"]').forEach(el => roll(el, lv.lv));
}

// ---------- task completion ----------
function onComplete(id, el) {
  const t = byId('tasks', id);
  if (!t) return;
  completeTask(t, el);
  refreshHud();
  // Let the payoff play before the list re-sorts.
  setTimeout(() => render(), 900);
}
function onUndo(id) {
  const t = byId('tasks', id);
  if (!t) return;
  undoTask(t);
  toast('Marked not done');
  render();
}

// ---------- focus timer ----------
function focus(id) {
  const t = byId('tasks', id);
  if (!t) return;
  const u = unitById(t.unitId);
  const total = (t.start && t.end ? Math.max(15, toMin(t.end) - Math.max(toMin(t.start), Math.min(minNow(), toMin(t.end) - 15))) : t.mins || 45) * 60;
  let left = total, paused = false, timer = 0;
  t.focusAt = Date.now(); save();
  Sfx.prime(); Sfx.note(523); Sfx.note(784); Hap.buzz(10);
  const o = openOverlay(`<div class="focus-panel" role="timer" aria-live="off">
    <span class="label" style="justify-self:center">Focus · ${esc(u.code)}</span>
    <div class="clock" data-clock>00:00</div>
    <div class="what">${esc(t.title)}</div>
    <div class="track"><i data-bar style="width:0%"></i></div>
    <div class="row-btns"><button class="btn lime" data-f="done">${icon('check')} I’m done</button><button class="btn ghost" data-f="pause">${icon('pause')} Pause</button><button class="btn ghost" data-f="quit">Stop</button></div>
    <p class="muted">Phone face down. One tab. You’ve got this.</p></div>`, d => {
    const clock = $('[data-clock]', d), bar = $('[data-bar]', d);
    const paint = () => { const s = Math.abs(left); clock.textContent = `${left < 0 ? '+' : ''}${pad(Math.floor(s / 60))}:${pad(s % 60)}`; bar.style.width = `${Math.min(100, ((total - left) / total) * 100)}%`; };
    timer = setInterval(() => { if (paused) return; left--; if (left === 0) { Sfx.fanfare(); Hap.buzz([30, 60, 30]); toast('Time. Hold on Today to lock it in, or press I’m done'); } paint(); }, 1000);
    paint();
    d.addEventListener('click', e => {
      const b = e.target.closest('[data-f]'); if (!b) return;
      if (b.dataset.f === 'pause') { paused = !paused; b.innerHTML = paused ? `${icon('play')} Resume` : `${icon('pause')} Pause`; Sfx.tick(); return; }
      clearInterval(timer); o.close();
      if (b.dataset.f === 'done') {
        if (!t.done) {
          const anchor = document.querySelector(`[data-hold="${t.id}"]`) ?? document.querySelector('.topbar');
          completeTask(t, anchor);
          if (anchor?.classList.contains('check')) { anchor.classList.add('on'); payoff(anchor); }
        }
        setTimeout(() => render(), 700);
      }
    });
  });
}

// ---------- rewards: chest and wheel ----------
let busy = false;
function openChest() {
  if (busy || db.rewards.keys <= 0) return;
  const prize = chestPrize();
  if (!prize) { toast('Add something to your rewards list first'); return; }
  busy = true;
  const chest = $('.chest'), box = $('[data-prize="chest"]');
  Sfx.prime();
  const snd = Sfx.swell();
  const steps = reduceMotion() ? [] : [0, 1, 2, 3];
  let i = 0;
  const shake = () => {
    if (i >= steps.length) return open();
    snd.to((i + 1) / 4); Hap.buzz(6 + i * 4);
    chest.animate([{ transform: 'rotate(0)' }, { transform: `rotate(${i % 2 ? 6 + i * 2 : -6 - i * 2}deg) scale(${1 + i * 0.03})` }, { transform: 'rotate(0)' }], { duration: 180, easing: 'cubic-bezier(.3,.7,.3,1)' });
    i++; setTimeout(shake, 260 - i * 30);
  };
  const open = () => {
    snd.stop(false);
    spendKey(prize, 'chest');
    chest.classList.add('open');
    const glow = $('.glow', chest);
    const color = { common: '#cfc9b8', rare: '#7fa8dc', epic: '#b07fd0', legendary: 'var(--accent)' }[prize.rarity || 'common'];
    if (!reduceMotion()) glow.animate([{ opacity: 0, transform: 'scale(1)', background: color }, { opacity: 1, transform: 'scale(26)', background: color, offset: 0.4 }, { opacity: 0, transform: 'scale(40)', background: color }], { duration: 900, easing: 'ease-out' });
    prize.rarity === 'legendary' || prize.rarity === 'epic' ? Sfx.fanfare() : Sfx.thunk(2);
    Hap.buzz([20, 40, 60]);
    setTimeout(() => { box.className = `prize show rar-${prize.rarity || 'common'}`; box.innerHTML = prizeCard(prize, 'chest'); box.querySelector('button')?.focus(); refreshHud(); }, reduceMotion() ? 0 : 380);
  };
  shake();
}
function spin() {
  if (busy || db.rewards.keys <= 0) return;
  const items = wheelItems();
  if (items.length < 2) return;
  busy = true;
  Sfx.prime();
  const wrap = $('[data-wheel]');
  $$('[data-act="spin"]').forEach(b => { b.disabled = true; });
  spinWheel(wrap, items, prize => {
    spendKey(prize, 'wheel');
    prize.rarity === 'legendary' || prize.rarity === 'epic' ? Sfx.fanfare() : Sfx.thunk(4);
    Hap.buzz([20, 40, 60]);
    const box = $('[data-prize="wheel"]');
    box.className = `prize show rar-${prize.rarity || 'common'}`; box.innerHTML = prizeCard(prize, 'wheel'); box.querySelector('button')?.focus();
    refreshHud();
  });
}

// ---------- actions ----------
async function runPlan() {
  const r = buildPlan();
  planState.lastRun = r;
  const short = r.rows.filter(x => x.short >= 0.5).length;
  Sfx.note(659);
  toast(`${plural(r.sessions.length, 'session')} booked${short ? `, ${short} deadline${short > 1 ? 's' : ''} short of hours` : ''}`, { action: route().name === 'plan' ? null : 'See plan', onAction: () => { location.hash = '#/plan'; } });
  render();
}
// Your study rules changed: rebuild quietly so the calendar matches straight away.
function replan(msg) {
  const r = buildPlan();
  planState.lastRun = r;
  toast(msg ? `${msg}. Plan rebuilt` : `Plan rebuilt: ${plural(r.sessions.length, 'session')} booked`);
  render();
}
// "Can't study today": today becomes a day off and its planner sessions move to other days.
function skipToday() {
  const st = db.settings.study, d = dayKey();
  st.skip = (st.skip ?? []).filter(k => k >= addDays(d, -30));
  const on = !st.skip.includes(d);
  if (on) st.skip.push(d); else st.skip = st.skip.filter(k => k !== d);
  const fixed = db.tasks.filter(t => t.date === d && !t.done && t.source !== 'planner').length;
  save();
  const r = buildPlan();
  planState.lastRun = r;
  Sfx.note(on ? 523 : 659);
  if (on) toast(`Today's off. Study moved to other days${fixed ? `; ${plural(fixed, 'task')} you or Claude set stay on today` : ''}`, { action: 'Undo', onAction: skipToday });
  else toast('Back on. Today is planned again');
  render();
}
async function doLoop(btn) {
  try {
    if (!(await loopAvailable())) throw new Error('No Loop data on this device. Open Loop here once, or use Canvas.');
    const r = await importLoop();
    db.settings.onboarded = true; save();
    toast(`From Loop: ${plural(r.units, 'unit')}, ${plural(r.assess, 'assessment')}, ${plural(r.classes, 'class', 'classes')}, ${plural(r.shifts, 'shift')}`);
    if (openAssessments().length) runPlan(); else render();
  } catch (e) {
    toast(e.message);
    const s = $('[data-loop-status]'); if (s) s.textContent = e.message;
  }
}
async function doFeed({ quiet = false } = {}) {
  try {
    const r = await fetchFeed({ quiet });
    clearNoteCache();
    if (!quiet) toast(!r || r.empty ? (db.feed.notes.length ? `${plural(db.feed.notes.length, 'note')} found. No tasks in the feed yet` : 'No feed from Claude yet. Set up the routine first') : `From Claude: ${plural(r.tasks, 'new task')}, ${plural(r.assessments, 'new assessment')}`);
    render();
  } catch (e) { if (!quiet) toast(e.message); }
}

const ACTS = {
  plan: runPlan,
  'skip-today': skipToday,
  'wknd-same': () => { db.settings.study.wkndFrom = ''; db.settings.study.wkndTo = ''; save(); replan('Weekends use your weekday hours again'); },
  'add-task': b => taskSheet(null, { start: b.dataset.start, end: b.dataset.end }),
  'add-assess': b => assessSheet(null, { unitId: b.dataset.unit }),
  'add-unit': () => unitSheet(),
  'add-class': () => classSheet(),
  'add-shift': () => shiftSheet(),
  focus: b => focus(b.dataset.id),
  loop: doLoop,
  feed: () => doFeed(),
  demo: () => { loadDemo(); buildPlan(); toast('Demo semester loaded. Hold a circle to finish a task'); render(); },
  'clear-demo': () => { clearDemo(); toast('Demo cleared'); render(); },
  chest: openChest,
  spin,
  claim: () => { busy = false; toast('Enjoy it. Back to it after'); render(); },
  ics: () => { exportIcs(); toast('Calendar file downloaded. Open it to add your deadlines and sessions with alerts'); },
  export: () => exportJson(),
  'test-relay': async () => {
    const f = $('[data-form="canvas"]'); saveCanvasForm(f);
    const msg = $('[data-canvas-msg]'); msg.textContent = 'Testing…';
    const r = await testRelay();
    msg.textContent = r.ok ? `Relay connected (version ${r.version}).` : r.why;
  },
  reset: b => {
    if (!b.dataset.sure) { b.dataset.sure = '1'; b.innerHTML = `${icon('trash')} Tap again to erase everything`; return; }
    replaceAll(DEFAULTS()); toast('Everything erased'); location.hash = '#/today'; render();
  },
};

function saveCanvasForm(f) {
  const d = Object.fromEntries(new FormData(f));
  db.settings.relay = { url: d.relayUrl.trim(), token: d.relayToken.trim() };
  db.settings.canvas = { ...db.settings.canvas, domain: d.domain.trim().replace(/^https?:\/\//, '').replace(/\/.*$/, ''), token: d.token.trim() };
  save();
}

document.addEventListener('click', e => {
  const t = e.target;
  const act = t.closest('[data-act]');
  if (act && !(act.tagName === 'INPUT' && act.type === 'file')) { e.preventDefault(); ACTS[act.dataset.act]?.(act); return; }
  const ed = t.closest('[data-edit-task],[data-edit-assess],[data-edit-class],[data-edit-shift],[data-edit-unit]');
  if (ed) {
    const d = ed.dataset;
    if (d.editTask) taskSheet(d.editTask); else if (d.editAssess) assessSheet(d.editAssess); else if (d.editClass) classSheet(d.editClass); else if (d.editShift) shiftSheet(d.editShift); else unitSheet(d.editUnit);
    return;
  }
  const win = t.closest('[data-window]');
  if (win) { const [date, start, end] = win.dataset.window.split('|'); taskSheet(null, { date, start, end }); return; }
  const wk = t.closest('[data-week]');
  if (wk) { planState.week = wk.dataset.week === '0' ? 0 : planState.week + Number(wk.dataset.week); render(); return; }
  const day = t.closest('[data-day]');
  if (day) { planState.day = day.dataset.day; render(); return; }
  const pref = t.closest('[data-pref] button');
  if (pref) {
    const k = pref.parentElement.dataset.pref; db.settings.study[k] = k === 'peak' ? pref.dataset.v : Number(pref.dataset.v); save(); Sfx.tick();
    if (k === 'finishEarly') replan(); else render();
    return;
  }
  const off = t.closest('[data-dayoff]');
  if (off) {
    const n = Number(off.dataset.dayoff), st = db.settings.study;
    st.daysOff = (st.daysOff ?? []).includes(n) ? st.daysOff.filter(x => x !== n) : [...(st.daysOff ?? []), n];
    if (st.daysOff.length > 6) { st.daysOff = st.daysOff.filter(x => x !== n); toast('Keep at least one day to study'); return; }
    save(); Sfx.tick(); replan(); return;
  }
  const goto = t.closest('[data-goto]');
  if (goto) { document.getElementById(goto.dataset.goto)?.scrollIntoView({ behavior: reduceMotion() ? 'auto' : 'smooth' }); return; }
  const delBusy = t.closest('[data-del-busy]');
  if (delBusy) { db.settings.study.busy = (db.settings.study.busy ?? []).filter(b => b.id !== delBusy.dataset.delBusy); save(); replan('Busy time removed'); return; }
  const set = t.closest('[data-setting] button');
  if (set) {
    const k = set.parentElement.dataset.setting, v = set.dataset.v;
    if (k === 'theme') { db.settings.theme = v; applyTheme(); }
    else if (k === 'quota') db.settings.quota = Number(v);
    else if (k === 'scale') { db.settings.gpa.scale = Number(v); db.settings.gpa.goal = Number(v); }
    save(); Sfx.tick(); render(); return;
  }
  const tg = t.closest('[data-toggle]');
  if (tg) {
    const k = tg.dataset.toggle, v = tg.getAttribute('aria-checked') !== 'true';
    if (k === 'notify' && v && 'Notification' in window && Notification.permission !== 'granted') {
      Notification.requestPermission().then(p => { db.settings.notify = p === 'granted'; save(); render(); if (p !== 'granted') toast('Notifications are blocked for this site in your browser settings'); });
      return;
    }
    db.settings[k] = v; save();
    tg.setAttribute('aria-checked', v);
    if (k === 'sound' && v) { Sfx.prime(); Sfx.note(659); }
    if (k === 'haptics' && v) Hap.buzz(12);
    return;
  }
  const del = t.closest('[data-del-reward]');
  if (del) { db.rewards.pool = db.rewards.pool.filter(p => p.id !== del.dataset.delReward); save(); render(); return; }
});

document.addEventListener('change', e => {
  const t = e.target;
  if (t.matches('[data-set]')) {
    const path = t.dataset.set.split('.');
    let o = db.settings; for (const k of path.slice(0, -1)) o = o[k];
    const last = path.at(-1);
    o[last] = ['goal', 'HD', 'D', 'C', 'P'].includes(last) ? num(t.value) : t.value;
    save(); toast('Saved');
    if (t.dataset.set === 'feedPass') doFeed();
  }
  if (t.matches('[data-mark]')) {
    const a = byId('assessments', t.dataset.mark);
    const v = t.value.trim();
    if (v !== '' && (num(v) < 0 || num(v) > 100)) { t.setAttribute('aria-invalid', 'true'); toast('Marks are percentages, 0 to 100'); return; }
    a.score = v === '' ? null : num(v);
    if (a.score != null) a.done = true;
    save(); render();
  }
  if (t.matches('[data-pref-time]')) {
    const st = db.settings.study, k = t.dataset.prefTime;
    st[k] = t.value;
    // Weekend hours need both ends: fill the other from the weekday hours.
    if (k === 'wkndFrom' && !st.wkndTo) st.wkndTo = st.to || '22:30';
    if (k === 'wkndTo' && !st.wkndFrom) st.wkndFrom = st.from || '08:30';
    save();
    if (k.startsWith('wknd')) replan('Weekend hours saved'); else render();
  }
  if (t.matches('[data-act="import"]') && t.files?.[0]) importJson(t.files[0]).then(() => { toast('Backup restored'); render(); }).catch(err => toast(err.message));
});

document.addEventListener('submit', async e => {
  const f = e.target;
  if (f.matches('[data-add-reward]')) {
    e.preventDefault();
    const d = Object.fromEntries(new FormData(f));
    if (!d.label.trim()) { f.elements.label.focus(); return; }
    db.rewards.pool.push({ id: `r${Date.now().toString(36)}`, label: d.label.trim().slice(0, 60), rarity: d.rarity });
    save(); Sfx.tick(); render();
    $('[data-add-reward] input')?.focus();
  }
  if (f.matches('[data-form="busy"]')) {
    e.preventDefault();
    const fd = new FormData(f), days = fd.getAll('d').map(Number);
    const from = fd.get('from'), to = fd.get('to'), msg = f.querySelector('[data-busy-msg]');
    if (!days.length) { msg.textContent = 'Pick at least one day.'; return; }
    if (!from || !to || toMin(to) <= toMin(from)) { msg.textContent = 'Set an end time after the start time.'; return; }
    const st = db.settings.study;
    st.busy = [...(st.busy ?? []), { id: uid('b'), label: String(fd.get('label') || '').trim().slice(0, 40) || 'Busy', days, from, to }];
    save(); Sfx.tick(); replan('Busy time added');
    return;
  }
  if (f.matches('[data-form="canvas"]')) {
    e.preventDefault();
    saveCanvasForm(f);
    const msg = $('[data-canvas-msg]');
    const btn = f.querySelector('[type="submit"]'); btn.disabled = true; btn.innerHTML = `${icon('refresh')} Syncing…`;
    try {
      const r = await syncCanvas(name => { msg.textContent = `Reading ${name}…`; });
      toast(`Canvas: ${r.added} new, ${r.updated} updated${r.skipped.length ? `, skipped ${r.skipped.join(', ')}` : ''}`);
      if (openAssessments().length) runPlan(); else render();
    } catch (err) { msg.textContent = err.message; btn.disabled = false; btn.innerHTML = `${icon('refresh')} Save and sync`; }
  }
});

// ---------- reminders (while open) ----------
function remind() {
  if (!db.settings.notify || !('Notification' in window) || Notification.permission !== 'granted') return;
  const today = dayKey(), m = minNow(), sent = db.settings.reminded;
  const send = (key, title, body) => { if (sent[key]) return; sent[key] = Date.now(); try { new Notification(title, { body, icon: 'icons/icon-192.png', tag: key }); } catch {} };
  db.tasks.filter(t => t.date === today && t.start && !t.done).forEach(t => { const d = toMin(t.start) - m; if (d >= 0 && d <= 10) send(`s:${t.id}`, `In ${d} min: ${t.title}`, `${time12(t.start)}–${time12(t.end)} · ${unitById(t.unitId).code}`); });
  openAssessments().filter(a => a.due <= addDays(today, 2)).forEach(a => send(`d:${a.id}:${today}`, `Due ${dayLabel(a.due).toLowerCase()}: ${a.title}`, `${unitById(a.unitId).code}${a.weight ? ` · ${a.weight}% of the unit` : ''} · ${Math.round(hoursFor(a).left * 10) / 10}h of study left`));
  // Forget reminders older than a week.
  for (const [k, ts] of Object.entries(sent)) if (Date.now() - ts > 7 * 86400000) delete sent[k];
  save();
}

// ---------- start ----------
function dailyStart() {
  const today = dayKey();
  if (db.settings.lastOpen === today) return;
  db.settings.lastOpen = today; save();
  // Re-plan once a day so missed sessions roll forward and new deadlines get their hours.
  const gaps = openAssessments().some(a => hoursFor(a).toPlan >= 0.5);
  if (gaps) { const r = buildPlan(); planState.lastRun = r; if (r.sessions.length) setTimeout(() => toast(`Plan refreshed: ${plural(r.sessions.length, 'session')} booked`), 800); }
  applyFreezes();
  ensureQuests();
}

applyTheme();
shell();
dailyStart();
render();
doFeed({ quiet: true });
setInterval(() => { remind(); if (route().name === 'today' && !document.querySelector('dialog[open]') && !document.activeElement?.matches('input,select,textarea')) render(); }, 60000);
remind();
document.addEventListener('visibilitychange', () => { if (!document.hidden) { dailyStart(); render(); } });
if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js').catch(() => {});
onChange(() => { /* saved */ });
