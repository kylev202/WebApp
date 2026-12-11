import { db } from '../store.js';
import { esc, time12, dayLabel, daysBetween, dayKey, fmt1, plural, longDate } from '../util.js';
import { level, streak, unitById, unitColor, hoursFor, KINDS, countdownDays, rank } from '../model.js';
import { icon } from '../ui.js';
import { checkMarkup } from '../juice.js';
import { ensureQuests, questProgress, weekDots, weekKeys, WEEK_GOAL } from '../rewards.js';
import { dur } from '../util.js';

export function hud() {
  const lv = level(), s = streak();
  return `<div class="hud">
    <span class="chip hide-s" title="Streak: days in a row with something finished${db.rewards.freezes ? `. ${db.rewards.freezes} streak freeze${db.rewards.freezes > 1 ? 's' : ''} banked` : ''}">${icon('flame')}<span class="num" data-roll="streak">${s}</span> day${s === 1 ? '' : 's'}${db.rewards.freezes ? `<span class="freeze-dot" aria-label="${db.rewards.freezes} streak freeze${db.rewards.freezes > 1 ? 's' : ''}">${icon('shield', 's')}${db.rewards.freezes}</span>` : ''}</span>
    <a class="chip lime" href="#/rewards" title="Keys open the chest or spin the wheel">${icon('key')}<span class="num" data-roll="keys">${db.rewards.keys}</span><span class="vh">keys</span></a>
    <a class="chip ink" href="#/rewards" title="${esc(rank(lv.lv))}">Lv <span class="num" data-roll="lv">${lv.lv}</span></a>
  </div>`;
}

export function topbar(title, { sub = longDate(dayKey()), soft = '', actions = '' } = {}) {
  return `<header class="topbar"><div><p class="date">${esc(sub)}</p><h1>${esc(title)}${soft ? ` <span class="soft">${esc(soft)}</span>` : ''}</h1></div>
    <div class="hud">${actions}${hud()}</div></header>`;
}

export const sectionHead = (label, title, right = '') => `<div class="section"><div><span class="label">${esc(label)}</span><h2>${esc(title)}</h2></div>${right}</div>`;
export const cardHead = (label, right = '') => `<div class="card-h"><span class="label">${esc(label)}</span>${right}</div>`;

export function taskRow(t, { date = false } = {}) {
  const u = unitById(t.unitId);
  const when = date ? `${esc(dayLabel(t.date))}<small>${t.start ? time12(t.start) : 'any time'}</small>` : t.start ? `${time12(t.start)}<small>${t.end ? time12(t.end) : ''}</small>` : `<small>Any time</small>`;
  return `<div class="row ${t.done ? 'done' : ''}" data-task="${t.id}">
    ${checkMarkup(t.id, t.done)}
    <div class="when" ${date ? 'style="width:92px"' : ''}>${when}</div>
    <span class="u-bar" style="--c:${unitColor(u)}"></span>
    <button class="grow" style="border:0;background:none;text-align:left;padding:0;min-width:0" data-edit-task="${t.id}">
      <div class="t">${esc(t.title)}</div>
      <div class="d">${esc(u.code)}${t.source === 'claude' ? ' · from Claude' : t.source === 'planner' ? ' · planned' : ''}${t.note && t.source !== 'planner' ? ` · ${esc(t.note)}` : ''}</div>
    </button></div>`;
}

export function deadlineRow(a, { compact = false } = {}) {
  const u = unitById(a.unitId), d = countdownDays(a), h = hoursFor(a);
  const hot = d <= 3;
  const days = d < 0 ? `${-d}<small>days late</small>` : d === 0 ? `0<small>today${a.dueTime ? ` ${time12(a.dueTime)}` : ''}</small>` : `${d}<small>${d === 1 ? 'day' : 'days'}</small>`;
  return `<button class="dl ${hot ? 'hot' : ''}" data-edit-assess="${a.id}" style="width:100%;background:none;border-left:0;border-right:0;border-bottom:0;text-align:left;color:inherit">
    <div class="days">${days}</div>
    <div style="min-width:0"><div class="t">${esc(a.title)}</div>
      <div class="d"><span class="dot" style="--c:${unitColor(u)};display:inline-block;margin-right:6px"></span>${esc(u.code)} · ${esc(KINDS[a.kind] ?? 'Due')}${a.weight ? ` · ${fmt1(a.weight)}%` : ''} · ${dayLabel(a.due)}</div>
      ${compact ? '' : `<div class="track" title="${fmt1(h.done)}h done, ${fmt1(h.planned)}h planned of ${fmt1(h.need)}h"><i style="width:${h.pct}%;--c:var(--ink)"></i><i class="soft" style="width:${h.plannedPct}%;--c:var(--ink)"></i></div>`}
    </div>
    <div class="side">${compact ? '' : `<span class="tag ${h.toPlan > 0.5 ? 'warn' : 'good'}">${h.toPlan > 0.5 ? `${fmt1(h.toPlan)}h unplanned` : `${fmt1(h.left)}h to go`}</span>`}</div>
  </button>`;
}

// Daily quests: three small goals a day (see rewards.js).
const questCount = (q, p) => (q.id === 'mins' ? `${dur(p.have)} / ${dur(q.want)}` : q.id === 'long' ? (p.have ? 'Done' : 'Not yet') : `${p.have}/${q.want}`);
export function questList({ compact = false } = {}) {
  const qs = ensureQuests();
  if (!qs.list.length) return `<p class="muted quest-none">${tasksToday() ? 'Rest day. No quests today.' : 'Quests appear once today has something on the list.'}</p>`;
  return `<div class="quests ${compact ? 'compact' : ''}">${qs.list.map(q => {
    const p = questProgress(q), done = !!q.done;
    return `<div class="quest ${done ? 'done' : ''}"><span class="q-ic">${icon(done ? 'check' : 'target', 's')}</span>
      <div class="grow"><div class="t">${esc(q.label)}</div><div class="track"><i style="width:${done ? 100 : p.pct}%"></i></div></div>
      <span class="q-n num">${done ? '+15 XP' : questCount(q, p)}</span></div>`;
  }).join('')}</div>
  <p class="quest-foot ${qs.bonus ? 'on' : ''}">${icon(qs.bonus ? 'spark' : 'chest', 's')}${qs.bonus ? 'All cleared. Your next chest is rare or better.' : `Clear ${qs.list.length === 3 ? 'all three' : 'both'}: +40 XP and your next chest is rare or better.`}</p>`;
}
const tasksToday = () => db.tasks.some(t => t.date === dayKey());
export function weekGoal() {
  const n = weekKeys().length, dots = weekDots(), L = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
  return `<div class="week-goal"><div class="wg-dots" role="img" aria-label="${n} of ${WEEK_GOAL} key days this week">${dots.map((d, i) => `<span class="wg-dot ${d.got ? 'got' : ''} ${d.today ? 'today' : ''} ${d.rest && !d.got ? 'rest' : ''}" aria-hidden="true">${d.got ? icon('key', 's') : L[i]}</span>`).join('')}</div>
    <div class="wg-txt"><b class="num">${Math.min(n, WEEK_GOAL)}/${WEEK_GOAL}</b><span>${n >= WEEK_GOAL ? 'Weekly key earned' : `key days for a bonus key`}</span></div></div>`;
}

export const empty = (title, text, action = '') => `<div class="empty"><b>${esc(title)}</b><span>${esc(text)}</span>${action}</div>`;
export { plural, daysBetween };
