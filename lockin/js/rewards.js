// The reward loop, built on what works in shipped products:
// - Pay out the moment you finish (Duolingo's lesson-complete screen, Fogg's "celebrate
//   straight after"): the reward island opens on every finish, not only when you visit Rewards.
// - Show the gap to the next reward (Starbucks' star bar; the goal-gradient effect: people
//   speed up as a reward gets close): the island and Today say "1 more for today's key".
// - Daily quests (Duolingo): two or three small, specific goals a day; clearing them all makes
//   the next chest rare or better.
// - A weekly goal (Apple Fitness' weekly rings): a key on 5 of 7 days pays a bonus key.
// - Streak freezes (Duolingo): every 7-day streak banks a freeze that covers one missed day,
//   so one bad day doesn't wipe weeks of work. Days off and "Can't study today" never break it.
// - Milestone badges (Apple Fitness awards, Steam achievements) with progress shown on locked ones.
// - Variable rewards with published odds and a pity timer (Hearthstone packs): an epic or
//   better is guaranteed within 8 chests.
// Keys still open the chest or spin the wheel, and both pay out from your own list.
import { db, save } from './store.js';
import { dayKey, addDays, uid, esc, reduceMotion, clamp, sum, dur, weekStart, daysBetween } from './util.js';
import { level, quota, streak, blockMins, rank, hoursFor, tasksOn, doneOn, doneDay, restDay, openAssessments, unitById } from './model.js';
import { Sfx, Hap, xpFloat } from './juice.js';
import { icon } from './ui.js';
import { island } from './island.js';

export const RARITY = {
  common: { label: 'Common', w: 55 },
  rare: { label: 'Rare', w: 28 },
  epic: { label: 'Epic', w: 13 },
  legendary: { label: 'Legendary', w: 4 },
};
const ORDER = ['common', 'rare', 'epic', 'legendary'];
export const PITY = 8;        // an epic or better by the 8th chest without one
export const WEEK_GOAL = 5;   // key days a week for the weekly bonus
export const MAX_FREEZE = 2;
const QUEST_XP = 15, ALL_QUESTS_XP = 40;
let lastDone = 0, combo = 0;

// ---------- the week ----------
export function weekKeys(d = dayKey()) {
  const ws = weekStart(d), we = addDays(ws, 6);
  return db.rewards.earnedDays.filter(k => k >= ws && k <= we);
}
export function weekDots(d = dayKey()) {
  const ws = weekStart(d), got = new Set(weekKeys(d));
  return Array.from({ length: 7 }, (_, i) => { const k = addDays(ws, i); return { date: k, got: got.has(k), today: k === d, past: k < d, rest: restDay(k) }; });
}

// ---------- finishing a task ----------
export function completeTask(task, anchor) {
  if (task.done) return;
  ensureQuests();
  const before = level(), qBefore = quota();
  const now = Date.now();
  combo = now - lastDone < 15 * 60 * 1000 ? combo + 1 : 0;
  lastDone = now;
  const a = task.assessId ? db.assessments.find(x => x.id === task.assessId) : null;
  const base = 10 + Math.round(blockMins(task) / 15) * 5 + (a ? Math.round((Number(a.weight) || 0) / 5) : 0);
  const mult = 1 + Math.min(combo, 4) * 0.25;
  const gain = Math.round(base * mult);
  task.done = true; task.doneAt = now; task.xp = gain;
  db.xp += gain;
  const q = quota();
  Sfx.thunk(q.done - 1);
  anchor && xpFloat(anchor, `+${gain} XP`);

  const out = { gain, mult, q, qBefore, keys: [], freeze: false, quests: [], allQuests: false, badges: [], level: null };
  if (q.met && !q.earned) {
    const today = dayKey(), wk = weekStart();
    db.rewards.earnedDays.push(today);
    db.rewards.keys++;
    let n = 1, week = null;
    out.keys.push('Today’s key');
    const s = streak();
    if (s > 0 && s % 7 === 0) {
      db.rewards.keys++; n++;
      out.keys.push(`${s}-day streak: bonus key`);
      if ((db.rewards.freezes || 0) < MAX_FREEZE) { db.rewards.freezes = (db.rewards.freezes || 0) + 1; out.freeze = true; }
    }
    if (weekKeys().length >= WEEK_GOAL && !db.rewards.weekPaid.includes(wk)) {
      db.rewards.keys++; n++; week = wk;
      db.rewards.weekPaid = [...db.rewards.weekPaid, wk].slice(-12);
      out.keys.push('Weekly goal: bonus key');
    }
    db.rewards.grant = { date: today, n, week };
  }
  const qr = checkQuests();
  out.quests = qr.newly; out.allQuests = qr.all;
  out.badges = checkBadges();
  save();
  const after = level();
  if (after.lv > before.lv) out.level = after.lv;
  showFinish(out);
  return out;
}

export function undoTask(task) {
  if (!task.done) return;
  db.xp = Math.max(0, db.xp - (task.xp || 0));
  task.done = false; task.doneAt = null; task.xp = 0;
  const today = dayKey(), r = db.rewards;
  if (r.earnedDays.includes(today) && !quota().met) {
    const g = r.grant?.date === today ? r.grant : { n: 1, week: null };
    r.earnedDays = r.earnedDays.filter(d => d !== today);
    r.keys = Math.max(0, r.keys - g.n);
    if (g.week) r.weekPaid = r.weekPaid.filter(w => w !== g.week);
    r.grant = null;
  }
  save();
}

// What the island says after a finish. Lead with the biggest news, then show the gap
// to the next reward, so the next step is obvious.
function showFinish(o) {
  const { q, qBefore } = o;
  const chips = [];
  o.keys.forEach(k => chips.push({ icon: 'key', text: k, tone: 'lime' }));
  if (o.freeze) chips.push({ icon: 'shield', text: 'Streak freeze banked' });
  o.quests.forEach(t => chips.push({ icon: 'target', text: `Quest: ${t}` }));
  if (o.allQuests) chips.push({ icon: 'spark', text: 'All quests cleared: next chest is rare or better', tone: 'lime' });
  o.badges.forEach(b => chips.push({ icon: 'trophy', text: `Badge: ${b.label}`, tone: 'lime' }));
  if (o.level) chips.push({ icon: 'bolt', text: `Level ${o.level}: ${rank(o.level)}`, tone: 'lime' });

  let progress;
  if (!q.met) {
    const left = q.want - q.done;
    progress = { from: qBefore.pct, to: q.pct, label: left === 1 ? 'Just 1 more for today’s key' : `${left} more for today’s key` };
  } else if (o.keys.length) {
    const n = weekKeys().length;
    progress = { from: clamp(((n - 1) / WEEK_GOAL) * 100, 0, 100), to: clamp((n / WEEK_GOAL) * 100, 0, 100), label: n >= WEEK_GOAL ? `Weekly goal done: ${n} key days this week` : `Weekly goal: ${n} of ${WEEK_GOAL} key days` };
  } else {
    const lv = level();
    progress = { from: Math.max(0, lv.pct - (o.gain / lv.need) * 100), to: lv.pct, label: `${lv.need - lv.into} XP to level ${lv.lv + 1}` };
  }
  const title = o.keys.length ? (o.keys.length > 1 ? `${o.keys.length} keys earned` : 'Key earned') : q.met ? 'Today’s list is clear' : 'Locked in';
  const extraXp = o.quests.length * QUEST_XP + (o.allQuests ? ALL_QUESTS_XP : 0) + sum(o.badges.map(b => TIER_XP[b.tier]));
  island({
    title,
    xp: `+${o.gain + extraXp} XP`,
    note: o.mult > 1 ? `Combo ×${o.mult}: finished within 15 min of the last one` : '',
    progress, chips,
    action: o.keys.length ? { label: 'Spend it', href: '#/rewards' } : null,
  });
  if (o.keys.length || o.level || o.badges.length) setTimeout(() => { Sfx.fanfare(); Hap.buzz([20, 50, 20, 50, 40]); }, 420);
}

// ---------- streak freezes ----------
// Once a day: if the days since your last study day were missed (not days off), and you hold
// enough freezes to cover them, spend them so the streak survives.
export function applyFreezes() {
  const r = db.rewards, have = r.freezes || 0;
  if (!have) return;
  const days = new Set(db.tasks.filter(t => t.done).map(doneDay));
  const missed = [];
  let d = addDays(dayKey(), -1);
  while (!days.has(d) && !restDay(d) && missed.length <= have) { missed.push(d); d = addDays(d, -1); }
  if (!missed.length || missed.length > have) return;
  r.frozenDays = [...(r.frozenDays ?? []), ...missed].filter(k => k >= addDays(dayKey(), -400));
  const s = streak();
  if (s <= 0) { r.frozenDays = r.frozenDays.filter(k => !missed.includes(k)); return; }
  r.freezes = have - missed.length;
  save();
  setTimeout(() => island({ title: missed.length > 1 ? `${missed.length} streak freezes used` : 'Streak freeze used', xp: `${s} days`, note: `You missed ${missed.length > 1 ? 'a couple of days' : 'yesterday'}, so a freeze kept your ${s}-day streak alive. ${r.freezes ? `${r.freezes} left.` : 'Earn another with your next 7-day streak.'}`, chips: [{ icon: 'shield', text: 'Streak safe' }] }), 900);
}

// ---------- daily quests ----------
const hash = s => [...s].reduce((h, c) => (h * 31 + c.charCodeAt(0)) >>> 0, 7);
const round15 = m => Math.round(m / 15) * 15;
const QUESTS = {
  mins: { have: q => sum(doneOn(dayKey()).map(blockMins)) },
  noon: { have: () => doneOn(dayKey()).filter(t => t.doneAt && new Date(t.doneAt).getHours() < 12).length },
  focus: { have: () => doneOn(dayKey()).filter(t => t.focusAt && dayKey(new Date(t.focusAt)) === dayKey()).length },
  deadline: { have: q => doneOn(dayKey()).filter(t => t.assessId === q.ref).length },
  long: { have: q => doneOn(dayKey()).filter(t => blockMins(t) >= q.want).length ? q.want : 0 },
  notes: { have: () => (db.rewards.readOn === dayKey() ? 1 : 0) },
};

// Up to three a day, picked to fit today's plan, the same ones all day.
export function ensureQuests() {
  const today = dayKey(), r = db.rewards, list = tasksOn(today);
  if (r.quests?.date === today && r.quests.list.length) return restDay(today) ? { ...r.quests, list: [] } : r.quests;
  if (restDay(today) || !list.length) {
    if (r.quests?.date !== today) { r.quests = { date: today, list: [], bonus: false }; save(); }
    return r.quests;
  }
  const planned = sum(list.map(blockMins));
  const out = [{ id: 'mins', want: clamp(round15(planned * 0.6), 30, 240) }];
  out[0].label = `Study ${dur(out[0].want)} today`;
  const pool = [];
  if (new Date().getHours() < 11) pool.push({ id: 'noon', want: 1, label: 'Lock in a session before noon' });
  pool.push({ id: 'focus', want: 1, label: 'Finish a session in Focus mode' });
  const next = openAssessments().find(a => list.some(t => t.assessId === a.id && !t.done));
  if (next) pool.push({ id: 'deadline', want: 1, ref: next.id, label: `Do a session for ${unitById(next.unitId).code} ${next.title}` });
  const longest = Math.max(...list.map(blockMins));
  if (longest >= 60) pool.push({ id: 'long', want: longest, label: `Finish a ${dur(longest)} session` });
  if (db.feed.notes?.length) pool.push({ id: 'notes', want: 1, label: 'Read one of Claude’s notes' });
  const h = hash(today);
  pool.sort((x, y) => (hash(x.id + h) % 97) - (hash(y.id + h) % 97));
  out.push(...pool.slice(0, 2));
  r.quests = { date: today, list: out.map(x => ({ ...x, done: null })), bonus: false };
  save();
  return r.quests;
}
export const questProgress = q => { const have = QUESTS[q.id]?.have(q) ?? 0; return { have: Math.min(have, q.want), want: q.want, pct: clamp((have / q.want) * 100, 0, 100) }; };
export function checkQuests() {
  const qs = ensureQuests(), newly = [];
  for (const q of qs.list) {
    if (q.done) continue;
    if (questProgress(q).have >= q.want) { q.done = Date.now(); db.xp += QUEST_XP; newly.push(q.label); }
  }
  let all = false;
  if (qs.list.length && !qs.bonus && qs.list.every(q => q.done)) {
    qs.bonus = true; all = true;
    db.rewards.boost = true; db.xp += ALL_QUESTS_XP;
    db.rewards.questDays = (db.rewards.questDays || 0) + 1;
  }
  return { newly, all };
}
// Opening a Claude note counts for the "read a note" quest.
export function markNoteRead() {
  const today = dayKey();
  if (db.rewards.readOn === today) return;
  db.rewards.readOn = today;
  const r = checkQuests(), badges = r.newly.length ? checkBadges() : [];
  save();
  if (!r.newly.length) return;
  island({ title: 'Quest done', xp: `+${QUEST_XP + (r.all ? ALL_QUESTS_XP : 0)} XP`, chips: [...r.newly.map(t => ({ icon: 'target', text: t })), ...(r.all ? [{ icon: 'spark', text: 'All quests cleared: next chest is rare or better', tone: 'lime' }] : []), ...badges.map(b => ({ icon: 'trophy', text: `Badge: ${b.label}`, tone: 'lime' }))] });
}

// ---------- badges ----------
export const TIER = { 1: 'Bronze', 2: 'Silver', 3: 'Gold' };
export const TIER_XP = { 1: 30, 2: 60, 3: 120 };
export const BADGES = [
  { id: 'first', label: 'First lock-in', how: 'Finish your first session', tier: 1, m: 'sessions', goal: 1 },
  { id: 'early', label: 'Early bird', how: 'Finish a session before 9am', tier: 1, m: 'early', goal: 1 },
  { id: 's10', label: 'Ten down', how: 'Finish 10 sessions', tier: 1, m: 'sessions', goal: 10 },
  { id: 'h10', label: 'Ten hours deep', how: 'Study 10 hours', tier: 1, m: 'hours', goal: 10 },
  { id: 'st7', label: 'Week streak', how: 'Study 7 days in a row', tier: 2, m: 'streak', goal: 7 },
  { id: 'ahead', label: 'Ahead of time', how: 'Finish all the study for an assessment 2+ days before it’s due', tier: 2, m: 'ahead', goal: 1 },
  { id: 'quests', label: 'Quest runner', how: 'Clear all your daily quests on 5 days', tier: 2, m: 'questDays', goal: 5 },
  { id: 's50', label: 'Fifty sessions', how: 'Finish 50 sessions', tier: 2, m: 'sessions', goal: 50 },
  { id: 'h50', label: 'Fifty hours', how: 'Study 50 hours', tier: 2, m: 'hours', goal: 50 },
  { id: 'perfect', label: 'Perfect week', how: 'Earn the daily key all 7 days, Monday to Sunday', tier: 3, m: 'bestWeek', goal: 7 },
  { id: 'st30', label: 'Month streak', how: 'Study 30 days in a row', tier: 3, m: 'streak', goal: 30 },
  { id: 'h100', label: 'Hundred hours', how: 'Study 100 hours', tier: 3, m: 'hours', goal: 100 },
];
export function metrics() {
  const done = db.tasks.filter(t => t.done);
  const weeks = new Map();
  db.rewards.earnedDays.forEach(d => { const w = weekStart(d); weeks.set(w, (weeks.get(w) || 0) + 1); });
  const ahead = db.assessments.filter(a => {
    if (!a.due) return false;
    const mine = done.filter(t => t.assessId === a.id);
    if (!mine.length || hoursFor(a).left > 0) return false;
    const last = mine.map(doneDay).sort().at(-1);
    return daysBetween(last, a.due) >= 2;
  }).length;
  return {
    sessions: done.length,
    hours: Math.floor(sum(done.map(blockMins)) / 60),
    early: done.filter(t => t.doneAt && new Date(t.doneAt).getHours() < 9).length,
    streak: streak(),
    ahead,
    questDays: db.rewards.questDays || 0,
    bestWeek: Math.max(0, ...weeks.values()),
  };
}
export function checkBadges() {
  const m = metrics(), got = db.rewards.badges, out = [];
  for (const b of BADGES) {
    if (got[b.id] || m[b.m] < b.goal) continue;
    got[b.id] = Date.now(); db.xp += TIER_XP[b.tier]; out.push(b);
  }
  return out;
}

// ---------- picking a prize ----------
const pool = () => db.rewards.pool.filter(p => p.label?.trim());
// The lowest rarity the next chest can give: rare with a quest boost or a 7-day streak,
// epic when the pity timer runs out.
export function chestFloor() {
  if ((db.rewards.pity || 0) >= PITY - 1) return 'epic';
  if (db.rewards.boost || streak() >= 7) return 'rare';
  return 'common';
}
function rollRarity() {
  const f = ORDER.indexOf(chestFloor());
  const entries = Object.entries(RARITY).filter(([k]) => ORDER.indexOf(k) >= f);
  const total = entries.reduce((t, [, r]) => t + r.w, 0);
  let x = Math.random() * total;
  for (const [k, r] of entries) { x -= r.w; if (x <= 0) return k; }
  return entries[0][0];
}
export function chestPrize() {
  const items = pool();
  if (!items.length) return null;
  const i0 = ORDER.indexOf(rollRarity());
  // If the list has nothing of that rarity, go to the nearest rarity above, then below.
  for (const want of [...ORDER.slice(i0), ...ORDER.slice(0, i0).reverse()]) {
    const of = items.filter(p => (p.rarity || 'common') === want);
    if (of.length) return of[Math.floor(Math.random() * of.length)];
  }
  return items[Math.floor(Math.random() * items.length)];
}
export function spendKey(prize, how) {
  if (db.rewards.keys <= 0 || !prize) return false;
  db.rewards.keys--;
  if (how === 'chest') {
    db.rewards.boost = false;
    db.rewards.pity = ['epic', 'legendary'].includes(prize.rarity) ? 0 : (db.rewards.pity || 0) + 1;
  }
  db.rewards.history.unshift({ id: uid('h'), label: prize.label, rarity: prize.rarity || 'common', how, at: Date.now() });
  db.rewards.history = db.rewards.history.slice(0, 60);
  save();
  return true;
}

// ---------- the wheel (SVG) ----------
export function wheelItems() { return pool().slice(0, 10); }
export function wheelSvg(items) {
  const n = Math.max(items.length, 2), R = 100, cx = 100, cy = 100;
  const fills = ['var(--ink)', 'var(--surface)', 'var(--surface-3)', 'var(--surface)'];
  const inks = ['var(--accent)', 'var(--ink)', 'var(--ink)', 'var(--ink)'];
  let out = '';
  items.forEach((it, i) => {
    const a0 = (i / n) * Math.PI * 2 - Math.PI / 2, a1 = ((i + 1) / n) * Math.PI * 2 - Math.PI / 2;
    const x0 = cx + R * Math.cos(a0), y0 = cy + R * Math.sin(a0), x1 = cx + R * Math.cos(a1), y1 = cy + R * Math.sin(a1);
    const big = a1 - a0 > Math.PI ? 1 : 0;
    const legendary = it.rarity === 'legendary';
    const f = legendary ? 'var(--accent)' : fills[i % fills.length], ink = legendary ? 'var(--accent-ink)' : inks[i % inks.length];
    out += `<path d="M${cx},${cy} L${x0.toFixed(2)},${y0.toFixed(2)} A${R},${R} 0 ${big} 1 ${x1.toFixed(2)},${y1.toFixed(2)} Z" fill="${f}" stroke="var(--line-2)" stroke-width=".6"/>`;
    const mid = (a0 + a1) / 2, deg = (mid * 180) / Math.PI + (Math.cos(mid) < -0.01 ? 180 : 0);
    const label = it.label.length > 18 ? `${it.label.slice(0, 17)}…` : it.label;
    out += `<text x="${cx + 58 * Math.cos(mid)}" y="${cy + 58 * Math.sin(mid)}" transform="rotate(${deg} ${cx + 58 * Math.cos(mid)} ${cy + 58 * Math.sin(mid)})" text-anchor="middle" dominant-baseline="middle" font-size="${n > 8 ? 6.2 : 7}" font-weight="700" fill="${ink}" font-family="var(--font)">${esc(label)}</text>`;
  });
  return `<svg class="wheel" viewBox="0 0 200 200" role="img" aria-label="Reward wheel with ${items.length} activities"><g class="spin">${out}</g><circle cx="100" cy="100" r="99" fill="none" stroke="var(--ink)" stroke-width="2"/></svg>`;
}

export function spinWheel(box, items, onDone) {
  const g = box.querySelector('.spin');
  const n = items.length;
  const pick = Math.floor(Math.random() * n);
  // Pointer is at the top; segment i is centred at (i + .5)/n of a turn from the top.
  const turns = reduceMotion() ? 0 : 5 + Math.floor(Math.random() * 2);
  const end = turns * 360 + (360 - ((pick + 0.5) / n) * 360) + (Math.random() - 0.5) * (300 / n);
  const dur = reduceMotion() ? 10 : 4200;
  g.style.transformOrigin = '100px 100px';
  const anim = g.animate([{ transform: 'rotate(0deg)' }, { transform: `rotate(${end}deg)` }], { duration: dur, easing: 'cubic-bezier(.12,.75,.12,1)', fill: 'forwards' });
  // Ticks as segments pass the pointer, slowing with the wheel.
  let lastSeg = -1;
  const t0 = performance.now();
  const tick = () => {
    const p = clamp((performance.now() - t0) / dur, 0, 1);
    const ang = Number(getComputedStyle(g).transform === 'none' ? 0 : angleOf(getComputedStyle(g).transform));
    const seg = Math.floor(((ang % 360) + 360) % 360 / (360 / n));
    if (seg !== lastSeg) { lastSeg = seg; Sfx.whir(1 - p); Hap.buzz(3); }
    if (p < 1) requestAnimationFrame(tick);
  };
  if (!reduceMotion()) requestAnimationFrame(tick);
  anim.onfinish = () => onDone(items[pick]);
}
function angleOf(m) {
  const v = m.match(/matrix\(([^)]+)\)/)?.[1].split(',').map(Number);
  return v ? (Math.atan2(v[1], v[0]) * 180) / Math.PI : 0;
}

export const prizeCard = (p, how) => `<span class="rar rar-${p.rarity || 'common'}">${RARITY[p.rarity || 'common'].label}</span>
  <h3>${esc(p.label)}</h3><p class="muted">${how === 'wheel' ? 'The wheel has spoken.' : 'Straight out of the chest.'} Go enjoy it, you earned it.</p>
  <div class="sheet-actions" style="margin-top:14px"><button class="btn lime block" data-act="claim">${icon('check')} Claim it</button></div>`;
