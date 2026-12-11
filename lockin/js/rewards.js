// The reward loop. Finishing work gives XP (bigger for longer sessions and heavier
// assessments, with a combo for finishing several in a row). Clearing the day's quota
// earns a key; every 7-day streak earns a bonus key. A key opens the chest or spins
// the wheel, and both pay out an activity from your own list.
import { db, save } from './store.js';
import { dayKey, uid, esc, reduceMotion, clamp } from './util.js';
import { level, quota, streak, blockMins, rank } from './model.js';
import { Sfx, Hap, xpFloat } from './juice.js';
import { toast, icon } from './ui.js';

export const RARITY = {
  common: { label: 'Common', w: 55 },
  rare: { label: 'Rare', w: 28 },
  epic: { label: 'Epic', w: 13 },
  legendary: { label: 'Legendary', w: 4 },
};
let lastDone = 0, combo = 0;

export function completeTask(task, anchor) {
  if (task.done) return;
  const before = level();
  const now = Date.now();
  combo = now - lastDone < 15 * 60 * 1000 ? combo + 1 : 0;
  lastDone = now;
  const a = task.assessId ? db.assessments.find(x => x.id === task.assessId) : null;
  const base = 10 + Math.round(blockMins(task) / 15) * 5 + (a ? Math.round((Number(a.weight) || 0) / 5) : 0);
  const gain = Math.round(base * (1 + Math.min(combo, 4) * 0.25));
  task.done = true; task.doneAt = now; task.xp = gain;
  db.xp += gain;
  const q = quota();
  Sfx.thunk(q.done - 1);
  anchor && xpFloat(anchor, `+${gain} XP${combo ? ` ×${1 + Math.min(combo, 4) * 0.25}` : ''}`);
  let key = null;
  if (q.met && !q.earned) {
    db.rewards.earnedDays.push(dayKey());
    db.rewards.keys++;
    key = 'quota';
    const s = streak();
    if (s > 0 && s % 7 === 0) { db.rewards.keys++; key = 'streak'; }
  }
  save();
  const after = level();
  setTimeout(() => {
    if (after.lv > before.lv) { Sfx.fanfare(); Hap.buzz([20, 50, 20, 50, 40]); toast(`Level ${after.lv}: ${rank(after.lv)}`); }
    if (key) { Sfx.fanfare(); toast(key === 'streak' ? `${streak()}-day streak. Two keys earned` : 'Today’s quota cleared. Key earned', { action: 'Open reward', onAction: () => { location.hash = '#/rewards'; } }); }
  }, 520);
  return { gain, key };
}

export function undoTask(task) {
  if (!task.done) return;
  db.xp = Math.max(0, db.xp - (task.xp || 0));
  task.done = false; task.doneAt = null; task.xp = 0;
  const today = dayKey();
  if (db.rewards.earnedDays.includes(today) && !quota().met && db.rewards.keys > 0) {
    db.rewards.earnedDays = db.rewards.earnedDays.filter(d => d !== today);
    db.rewards.keys--;
  }
  save();
}

// ---------- picking a prize ----------
const pool = () => db.rewards.pool.filter(p => p.label?.trim());
function rollRarity() {
  const boost = streak() >= 7 ? 'rare' : null;
  const entries = Object.entries(RARITY).filter(([k]) => !boost || k !== 'common');
  const total = entries.reduce((t, [, r]) => t + r.w, 0);
  let x = Math.random() * total;
  for (const [k, r] of entries) { x -= r.w; if (x <= 0) return k; }
  return 'common';
}
export function chestPrize() {
  const items = pool();
  if (!items.length) return null;
  const order = ['common', 'rare', 'epic', 'legendary'];
  const i0 = order.indexOf(rollRarity());
  // If the list has nothing of that rarity, fall to the nearest rarity below, then above.
  for (const want of [...order.slice(0, i0 + 1).reverse(), ...order.slice(i0 + 1)]) {
    const of = items.filter(p => (p.rarity || 'common') === want);
    if (of.length) return of[Math.floor(Math.random() * of.length)];
  }
  return items[Math.floor(Math.random() * items.length)];
}
export function spendKey(prize, how) {
  if (db.rewards.keys <= 0 || !prize) return false;
  db.rewards.keys--;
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
