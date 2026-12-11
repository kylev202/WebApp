import { db } from '../store.js';
import { esc, dayKey, addDays, weekStart, toMin, time12, fromMin, dayName, parseDay, minNow, dur, fmt1, shortDate, plural } from '../util.js';
import { agenda, duesOn, unitById, tasksOn } from '../model.js';
import { freeGaps, scoreWindow, prefs, isDayOff, isSkipped } from '../planner.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, cardHead } from './common.js';

export const planState = { week: 0, day: dayKey(), lastRun: null };

export function plan() {
  const ws = addDays(weekStart(), planState.week * 7);
  const days = Array.from({ length: 7 }, (_, i) => addDays(ws, i));
  if (!days.includes(planState.day)) planState.day = days.includes(dayKey()) ? dayKey() : days[0];
  const p = prefs();
  const label = planState.week === 0 ? 'This week' : planState.week === 1 ? 'Next week' : planState.week === -1 ? 'Last week' : `Week of ${shortDate(ws)}`;
  const sessions = days.flatMap(d => tasksOn(d).filter(t => t.start));
  const mins = sessions.reduce((n, t) => n + (toMin(t.end) - toMin(t.start)), 0);
  return `${topbar(label, { sub: `Plan · ${shortDate(days[0])} – ${shortDate(days[6])}` })}
  ${shortfall()}
  <div class="card" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin-bottom:14px">
    <button class="icon-btn" data-week="-1" aria-label="Previous week">${icon('left')}</button>
    <button class="icon-btn" data-week="1" aria-label="Next week">${icon('right')}</button>
    ${planState.week ? `<button class="btn sm ghost" data-week="0">Today</button>` : ''}
    <span class="muted" style="font-weight:600;margin-right:auto">${plural(sessions.length, 'session')} · ${dur(mins)} of study booked</span>
    <button class="btn sm ghost" data-act="add-class">${icon('class')} Class</button>
    <button class="btn sm ghost" data-act="add-shift">${icon('work')} Shift</button>
    <button class="btn sm ghost" data-act="add-task">${icon('plus')} Session</button>
    ${planState.week === 0 ? `<button class="btn sm ghost" data-act="skip-today" aria-pressed="${isSkipped(dayKey())}">${isSkipped(dayKey()) ? `${icon('refresh')} Study today after all` : `${icon('moon')} Can't study today`}</button>` : ''}
    <button class="btn sm lime" data-act="plan">${icon('wand')} Rebuild plan</button>
  </div>
  <div class="only-desk">${weekGrid(days, p)}</div>
  <div class="only-mob">${dayList(days)}</div>
  <div class="legend"><span><i style="background:var(--u2)"></i>Class</span><span><i style="background:repeating-linear-gradient(135deg,var(--surface-2) 0 3px,var(--surface-3) 3px 6px)"></i>Shift</span><span><i style="background:var(--accent);box-shadow:0 0 0 1px var(--ink)"></i>Study session</span><span><i style="background:var(--surface-3)"></i>Busy</span><span><i style="border:1.5px dashed var(--ink);background:color-mix(in oklab,var(--accent) 22%,transparent)"></i>Best free window</span><span><i style="border:1.5px dashed var(--line-2)"></i>Free window</span></div>
  ${sectionHead('How Lock in picks your study time', 'Planner settings')}
  ${prefsCard(p)}
  <div id="rules">${sectionHead('The planner never breaks these', 'Your study rules')}</div>
  ${rulesCard(p)}`;
}

function shortfall() {
  const r = planState.lastRun;
  if (!r) return '';
  const short = r.rows.filter(x => x.short >= 0.5);
  if (!short.length) return `<div class="banner good">${icon('check')}<div class="grow"><b>Plan rebuilt.</b> ${plural(r.sessions.length, 'session')} booked across the next ${prefs().horizon} days. Every deadline has its hours.</div></div>`;
  return `<div class="banner">${icon('alert')}<div class="grow"><b>${plural(r.sessions.length, 'session')} booked, but not everything fits.</b> ${short.map(x => `${esc(unitById(x.a.unitId).code)} ${esc(x.a.title)} is ${fmt1(x.short)}h short`).join('; ')}. Widen your study hours, allow more per day, or start earlier.</div></div>`;
}

const editAttr = i => ({ class: `data-edit-class="${i.id}"`, shift: `data-edit-shift="${i.id}"`, study: `data-edit-task="${i.id}"`, busy: 'data-goto="rules"', due: `data-edit-assess="${i.id}"` }[i.kind] ?? '');
const offLabel = d => (isSkipped(d) ? 'Called off' : 'Day off');

function weekGrid(days, p) {
  const today = dayKey();
  const items = days.map(d => agenda(d).filter(i => i.start && i.kind !== 'due'));
  let lo = Math.floor(toMin(p.from) / 60), hi = Math.ceil(toMin(p.to) / 60);
  items.flat().forEach(i => { lo = Math.min(lo, Math.floor(toMin(i.start) / 60)); if (i.end) hi = Math.max(hi, Math.ceil(toMin(i.end) / 60)); });
  lo = Math.max(0, Math.min(lo, 8)); hi = Math.min(24, Math.max(hi, 18));
  const H = 46, top = m => ((m - lo * 60) / 60) * H;
  const hours = Array.from({ length: hi - lo }, (_, i) => lo + i);
  const cols = days.map((d, di) => {
    const evs = items[di].map(i => {
      const s = toMin(i.start), e = i.end ? Math.max(s + 20, toMin(i.end) > s ? toMin(i.end) : 1440) : s + 30;
      const cls = i.kind === 'study' ? `study ${i.done ? 'done' : ''}` : i.kind === 'busy' ? 'shift busy' : i.kind;
      const attr = editAttr(i);
      return `<button class="ev ${cls}" ${attr} style="top:${top(s)}px;height:${Math.max(24, top(e) - top(s) - 2)}px;--c:${i.color}"><b>${esc(i.title)}</b><span>${time12(i.start)}${i.end ? `–${time12(i.end)}` : ''}</span></button>`;
    }).join('');
    const wins = d >= today ? freeGaps(d).filter(([a, b]) => b - a >= 45).map(g => scoreWindow(d, g)) : [];
    const best = wins.reduce((b, w) => (!b || w.score > b.score ? w : b), null);
    const winHtml = wins.map(w => `<button class="ev window ${w === best ? 'best' : ''}" data-window="${d}|${fromMin(w.start)}|${fromMin(Math.min(w.end, w.start + p.session))}" style="top:${top(w.start)}px;height:${Math.max(24, top(w.end) - top(w.start) - 2)}px" aria-label="Free ${dur(w.len)} from ${time12(fromMin(w.start))}, score ${w.score}. Book a session"><b>${w === best ? `Best · ${w.score}` : `Free · ${w.score}`}</b><span>${dur(w.len)}</span></button>`).join('');
    const nowLine = d === today && minNow() >= lo * 60 && minNow() <= hi * 60 ? `<div class="cal-now" style="top:${top(minNow())}px"></div>` : '';
    const off = isDayOff(d, p) ? `<div class="cal-off"><span>${offLabel(d)}</span></div>` : '';
    return `<div class="cal-col ${d === today ? 'today' : ''} ${off ? 'off' : ''}" style="height:${hours.length * H}px">${off}${winHtml}${evs}${nowLine}</div>`;
  }).join('');
  const heads = days.map(d => `<div class="cal-head ${d === today ? 'today' : ''}"><span>${dayName(d)}</span> <b>${parseDay(d).getDate()}</b>
    <div class="dues">${duesOn(d).map(a => `<button class="tag hot" data-edit-assess="${a.id}" style="border:0">Due ${esc(unitById(a.unitId).code)}</button>`).join('')}</div></div>`).join('');
  return `<div class="cal-wrap"><div class="cal" style="--hour:${H}px"><div class="cal-head"></div>${heads}
    <div class="cal-hours" style="height:${hours.length * H}px">${hours.map(h => `<span style="top:${(h - lo) * H}px">${h === 0 ? '' : time12(`${h}:00`)}</span>`).join('')}</div>${cols}</div></div>`;
}

function dayList(days) {
  const d = planState.day;
  const chips = days.map(k => {
    const n = tasksOn(k).filter(t => t.start && !t.done).length;
    return `<button class="day-chip ${isDayOff(k) ? 'off' : ''}" data-day="${k}" aria-pressed="${k === d}"><span>${dayName(k)}</span><b>${parseDay(k).getDate()}</b><span class="pips">${'<i></i>'.repeat(Math.min(n, 4))}</span></button>`;
  }).join('');
  const items = agenda(d);
  const wins = d >= dayKey() ? freeGaps(d).filter(([a, b]) => b - a >= 45).map(g => scoreWindow(d, g)).sort((a, b) => b.score - a.score) : [];
  const rows = items.map(i => {
    const attr = editAttr(i);
    return `<button class="row ${i.done ? 'done' : ''}" ${attr}><div class="when">${i.start ? time12(i.start) : 'Due'}<small>${i.end ? time12(i.end) : ''}</small></div><span class="u-bar" style="--c:${i.kind === 'study' ? 'var(--accent)' : i.color}"></span><div class="grow"><div class="t">${esc(i.title)}</div><div class="d">${esc({ class: 'Class', shift: 'Work', study: 'Study session', due: 'Deadline', busy: 'Busy' }[i.kind])} · ${esc(i.sub || '')}</div></div></button>`;
  }).join('');
  return `<div class="day-chips" role="group" aria-label="Pick a day">${chips}</div>
  <section class="card">${cardHead(`${dayName(d, true)} ${shortDate(d)}`, isDayOff(d) ? `<span class="tag">${offLabel(d)}</span>` : '')}
    ${items.length ? `<div class="list">${rows}</div>` : '<p class="muted">Nothing booked.</p>'}
    ${wins.length ? `<div style="margin-top:14px"><span class="label">Free windows</span><div class="list" style="margin-top:6px">${wins.slice(0, 4).map((w, i) => `<button class="row" data-window="${d}|${fromMin(w.start)}|${fromMin(Math.min(w.end, w.start + prefs().session))}"><div class="window-score" style="width:44px;height:44px;border-radius:14px;${i ? 'background:var(--surface-2)' : ''}">${w.score}<small>score</small></div><div class="grow"><div class="t">${time12(fromMin(w.start))} – ${time12(fromMin(w.end))}</div><div class="d">${dur(w.len)}${w.why.length ? ` · ${esc(w.why.join(', '))}` : ''}</div></div>${icon('plus')}</button>`).join('')}</div></div>` : ''}
  </section>`;
}

function prefsCard(p) {
  const seg = (key, opts, val) => `<div class="seg" role="group" data-pref="${key}">${opts.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${String(v) === String(val)}">${l}</button>`).join('')}</div>`;
  return `<section class="card pad-l"><div class="bento" style="gap:18px 24px">
    <div class="span-6 flex-m"><div class="field"><span>When you think best</span>${seg('peak', [['morning', 'Morning'], ['afternoon', 'Afternoon'], ['evening', 'Evening'], ['night', 'Night']], p.peak)}<span class="hint">Windows in these hours score higher and fill first.</span></div></div>
    <div class="span-6 flex-m"><div class="field"><span>Session length</span>${seg('session', [[45, '45m'], [60, '1h'], [90, '1.5h'], [120, '2h']], p.session)}<span class="hint">With a ${p.breakMin}-minute break between sessions.</span></div></div>
    <div class="span-6 flex-m"><div class="field"><span>Most study in a day</span>${seg('perDay', [[120, '2h'], [180, '3h'], [240, '4h'], [360, '6h']], p.perDay)}</div></div>
    <div class="span-6 flex-m"><div class="field"><span>Start working this far ahead</span>${seg('horizon', [[10, '10 days'], [14, '2 weeks'], [21, '3 weeks'], [28, '4 weeks']], p.horizon)}</div></div>
    <div class="span-6 flex-m"><div class="grid2"><label class="field"><span>Study from</span><input class="input" type="time" data-pref-time="from" value="${p.from}"></label><label class="field"><span>Until</span><input class="input" type="time" data-pref-time="to" value="${p.to}"></label></div></div>
    <div class="span-6 flex-m"><p class="muted" style="font-size:14px">Shifts block 30 minutes either side for travel. A window straight after a shift scores lower; one straight after class scores a little higher. Rebuilding replaces only the sessions the planner made.</p></div>
  </div></section>`;
}

const WEEK = [[1, 'Mon'], [2, 'Tue'], [3, 'Wed'], [4, 'Thu'], [5, 'Fri'], [6, 'Sat'], [0, 'Sun']];
const daysText = ds => (ds.length === 7 ? 'Every day' : WEEK.filter(([n]) => ds.includes(n)).map(([, l]) => l).join(', '));

function rulesCard(p) {
  const early = [[0, 'On the day'], [1, '1 day early'], [2, '2 days early'], [3, '3 days early']];
  const blocks = db.settings.study.busy ?? [];
  return `<section class="card pad-l"><div class="bento" style="gap:18px 24px">
    <div class="span-6 flex-m"><div class="grid2"><label class="field"><span>Weekend study from</span><input class="input" type="time" data-pref-time="wkndFrom" value="${p.wkndFrom || p.from}"></label><label class="field"><span>Until</span><input class="input" type="time" data-pref-time="wkndTo" value="${p.wkndTo || p.to}"></label></div>
      <p class="muted" style="font-size:13px;margin-top:8px">${p.wkndFrom ? `Weekends: ${time12(p.wkndFrom)}–${time12(p.wkndTo)}. <button class="link-btn" data-act="wknd-same">Same as weekdays</button>` : 'Same as weekdays until you change it.'}</p></div>
    <div class="span-6 flex-m"><div class="field"><span>Hand work in</span><div class="seg" role="group" data-pref="finishEarly">${early.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${v === p.finishEarly}">${l}</button>`).join('')}</div><span class="hint">Assignments, reports, labs and presentations get their last session this many days before the deadline. Tests and exams get revision up to the day before.</span></div></div>
    <div class="span-6 flex-m"><div class="field"><span>Days off</span><div class="seg wrap" role="group" aria-label="Days off">${WEEK.map(([n, l]) => `<button type="button" data-dayoff="${n}" aria-pressed="${p.daysOff.includes(n)}">${l}</button>`).join('')}</div><span class="hint">No study is booked on these days. Classes and shifts still show.</span></div></div>
    <div class="span-6 flex-m"><div class="field"><span>Other busy times</span>
      ${blocks.length ? `<div class="list">${blocks.map(b => `<div class="pool-row"><span class="grow">${esc(b.label || 'Busy')}</span><span class="muted" style="font-size:13.5px;white-space:nowrap">${daysText(b.days)} · ${time12(b.from)}–${time12(b.to)}</span><button class="icon-btn flat" data-del-busy="${b.id}" aria-label="Remove ${esc(b.label || 'busy time')}">${icon('x')}</button></div>`).join('')}</div>` : '<span class="hint">Gym, church, family dinner: anything that isn\'t a class or a shift.</span>'}
    </div></div>
    <form class="span-12 busy-form" data-form="busy">
      <label class="field"><span>Busy with</span><input class="input" name="label" placeholder="Gym" maxlength="40" autocomplete="off"></label>
      <fieldset class="field"><legend>On</legend><div class="seg wrap">${WEEK.map(([n, l]) => `<label class="seg-check"><input type="checkbox" name="d" value="${n}"><span>${l}</span></label>`).join('')}</div></fieldset>
      <label class="field"><span>From</span><input class="input" type="time" name="from" value="19:00" required></label>
      <label class="field"><span>Until</span><input class="input" type="time" name="to" value="20:00" required></label>
      <button class="btn ink" type="submit">${icon('plus')} Add</button>
      <p class="hint" data-busy-msg role="status"></p>
    </form>
  </div></section>`;
}
