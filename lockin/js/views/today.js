import { db } from '../store.js';
import { esc, dayKey, time12, toMin, minNow, dur, fromMin, fmt1, dayName, plural, weekStart, addDays, shortDate, dayLabel, sum } from '../util.js';
import { tasksOn, agenda, openAssessments, overdue, quota, level, rank, gpaSummary, unitById, unitColor, blockMins } from '../model.js';
import { weekKeys, WEEK_GOAL } from '../rewards.js';
import { nowNext, isDayOff, isSkipped } from '../planner.js';
import { icon } from '../ui.js';
import { checkMarkup } from '../juice.js';
import { topbar, sectionHead, cardHead, taskRow, deadlineRow, empty, questList, weekGoal } from './common.js';
import { gauge } from './grades.js';
import { hello } from './hello.js';

const greet = () => { const h = new Date().getHours(); return h < 5 ? 'Late one' : h < 12 ? 'Morning' : h < 17 ? 'Afternoon' : 'Evening'; };

export function today() {
  if (!db.units.length && !db.tasks.length) return hello();
  const name = db.settings.name?.trim();
  const list = tasksOn(dayKey());
  const left = list.filter(t => !t.done).length;
  const q = quota();
  // Three zones, read top to bottom: what to do now and what Claude says about the day
  // and week; today's list and timeline; then deadlines and progress.
  return `${topbar(`${greet()}${name ? `, ${name}` : ''}.`, { soft: left ? `${plural(left, 'thing')} to lock in.` : list.length ? 'All clear today.' : '' })}
  ${banners()}
  <div class="bento">
    <div class="span-7 flex-m">${nowCard()}</div>
    <div class="span-5 flex-m">${claudeCard()}</div>
  </div>
  ${sectionHead('Today', `${dayName(dayKey(), true)}’s plan`, list.length ? `<span class="zone-meta num">${q.done} of ${q.want} done</span>` : '')}
  <div class="bento">
    <div class="span-7 flex-m">${listCard(list)}</div>
    <div class="span-5 flex-m">${timelineCard()}</div>
  </div>
  ${sectionHead('Ahead', 'Deadlines and progress')}
  <div class="bento">
    <div class="span-7 flex-m">${dueCard()}</div>
    <div class="span-5 flex-m stack">${progressCard()}${gpaCard()}</div>
  </div>`;
}

function banners() {
  const late = overdue();
  let out = '';
  if (db.settings.demo) out += `<div class="banner">${icon('alert')}<div class="grow"><b>Demo semester.</b> This is sample data so you can try everything. Clear it in Settings when you bring in your own.</div><a class="btn sm soft" href="#/settings">Settings</a></div>`;
  if (late.length) out += `<div class="banner hot">${icon('alert')}<div class="grow"><b>${plural(late.length, 'assessment')} past due:</b> ${late.slice(0, 3).map(a => `${esc(unitById(a.unitId).code)} ${esc(a.title)}`).join(', ')}. Mark it submitted or move the date.</div><a class="btn sm soft" href="#/due">Review</a></div>`;
  if (isDayOff(dayKey())) out += `<div class="banner good">${icon('moon')}<div class="grow"><b>${isSkipped(dayKey()) ? 'Today is called off.' : 'Day off.'}</b> No study booked today; it's spread over the other days. Rest properly.</div>${isSkipped(dayKey()) ? '<button class="btn sm soft" data-act="skip-today">Study today after all</button>' : ''}</div>`;
  if (db.feed.error) out += `<div class="banner">${icon('alert')}<div class="grow">${esc(db.feed.error)}</div><a class="btn sm soft" href="#/settings">Fix</a></div>`;
  return out;
}

function nowCard() {
  const n = nowNext();
  const m = minNow();
  const bigTime = mins => (mins >= 60 ? `${Math.floor(mins / 60)}<small>h</small> ${mins % 60}<small>m</small>` : `${mins}<small>min</small>`);
  if (n.type === 'none') {
    return `<section class="card dark pad-l now" aria-label="Right now">${cardHead('Right now')}
      <div class="now-title">Nothing left to plan today. Rest counts too.</div>
      <div class="now-actions"><button class="btn lime" data-act="plan">${icon('wand')} Plan the next 3 weeks<span class="arrow">${icon('arrow', 's')}</span></button>
      <button class="btn ghost" data-act="add-task">${icon('plus')} Add a task</button></div></section>`;
  }
  if (n.type === 'window') {
    const w = n.window;
    return `<section class="card dark pad-l now" aria-label="Best time to study">${cardHead('Best time to study today', `<span class="tag lime">Score ${w.score}</span>`)}
      <div class="countdown-row"><div class="big">${time12(fromMin(w.start)).replace(/(am|pm)/, '<small>$1</small>')}</div>
        <div class="lbl">${dur(w.len)} free until ${time12(fromMin(w.end))}${w.why.length ? `. ${esc(w.why.join(', '))}` : ''}.</div></div>
      <div class="now-title">${openAssessments().length ? 'Nothing is booked in this window yet.' : 'No deadlines on the board yet.'}</div>
      <div class="now-actions"><button class="btn lime" data-act="plan">${icon('wand')} Build my study plan<span class="arrow">${icon('arrow', 's')}</span></button>
      <button class="btn ghost" data-act="add-task" data-start="${fromMin(w.start)}" data-end="${fromMin(Math.min(w.end, w.start + 90))}">${icon('plus')} Book this window</button></div></section>`;
  }
  const t = n.task, u = unitById(t.unitId);
  const label = { running: 'Happening now', next: 'Up next', missed: 'You missed this one', loose: 'On your list' }[n.type];
  const big = n.type === 'running' ? `${bigTime(n.mins)}` : n.type === 'next' ? bigTime(n.mins) : n.type === 'missed' ? 'Missed' : 'Now';
  const sub = n.type === 'running' ? `left · ends ${time12(t.end)}` : n.type === 'next' ? `to start · ${time12(t.start)}${t.end ? `–${time12(t.end)}` : ''}` : n.type === 'missed' ? `was ${time12(t.start)}–${time12(t.end)}. Do it now or move it.` : 'No set time. Fit it in your best window.';
  return `<section class="card dark pad-l now" aria-label="${esc(label)}">${cardHead(label, `<span class="tag" style="background:rgba(255,255,255,.1);color:inherit"><span class="dot" style="--c:${unitColor(u)}"></span>${esc(u.code)}</span>`)}
    <div class="countdown-row"><div class="big">${big}</div><div class="lbl">${esc(sub)}</div></div>
    <div class="now-top"><div class="now-title">${esc(t.title)}</div>${checkMarkup(t.id, t.done, 'big-check', 'Hold to finish this session')}</div>
    <div class="now-actions">
      <button class="btn lime" data-act="focus" data-id="${t.id}">${icon('play')} ${n.type === 'running' ? 'Focus mode' : 'Start now'}<span class="arrow">${icon('arrow', 's')}</span></button>
      <button class="btn ghost" data-edit-task="${t.id}">${icon('edit')} ${n.type === 'missed' ? 'Move it' : 'Edit'}</button>
    </div></section>`;
}

function listCard(list) {
  const q = quota();
  const ready = q.met;
  const body = list.length ? `<div class="list">${list.map(taskRow).join('')}</div>`
    : empty('Nothing on today’s list', 'Build your plan and study sessions land here, or add something yourself.', `<button class="btn sm" data-act="plan">${icon('wand')} Build my plan</button>`);
  return `<section class="card">${cardHead(`Today’s list · ${q.done}/${q.want}`, `<button class="icon-btn flat" data-act="add-task" aria-label="Add a task">${icon('plus')}</button>`)}
    ${body}
    <div class="quota ${ready ? 'ready' : ''}">
      <div class="mini-chest">${icon(ready ? 'key' : 'chest', 'l')}</div>
      <div class="grow"><b>${q.earned ? 'Key earned today. Go spend it.' : ready ? 'Quota cleared!' : q.want - q.done === 1 ? 'Just 1 more to earn today’s key' : `Finish ${q.want - q.done} more to earn today’s key`}</b>
        <div class="track"><i style="width:${q.pct}%"></i></div></div>
      ${q.earned || ready ? `<a class="btn sm" href="#/rewards">${icon('rewards')} Open</a>` : ''}
    </div>
    <p class="muted" style="font-size:13px;margin-top:10px">Hold a circle to lock a task in. Tap a finished one to undo.${isSkipped(dayKey()) ? '' : ` Sick or swamped? <button class="link-btn" data-act="skip-today">Can't study today</button>`}</p></section>`;
}

function timelineCard() {
  const items = agenda(dayKey()).filter(i => i.start);
  const m = minNow();
  let placedNow = false;
  const rows = items.map(i => {
    const past = (i.end ? toMin(i.end) : toMin(i.start) + 30) <= m;
    let pre = '';
    if (!placedNow && toMin(i.start) > m) { pre = '<div class="tl-now" aria-label="Now"></div>'; placedNow = true; }
    return `${pre}<div class="tl-item ${i.kind} ${past ? 'past' : ''}" style="--c:${i.color}">
      <div class="tm">${time12(i.start)}</div><span class="pin"></span>
      <div><div class="tt">${esc(i.title)}</div><div class="ts">${i.end ? `until ${time12(i.end)} · ` : ''}${esc(i.sub || '')}</div></div></div>`;
  }).join('');
  return `<section class="card">${cardHead(`${dayName(dayKey(), true)} at a glance`, `<a class="btn sm ghost" href="#/plan">Week ${icon('right', 's')}</a>`)}
    ${items.length ? `<div class="tl">${rows}${placedNow ? '' : '<div class="tl-now" aria-label="Now"></div>'}</div>` : empty('A clear day', 'No classes, shifts or sessions with a time today.')}</section>`;
}

function dueCard() {
  const next = openAssessments().slice(0, 4);
  return `<section class="card">${cardHead('Coming up', `<a class="btn sm ghost" href="#/due">All deadlines ${icon('right', 's')}</a>`)}
    ${next.length ? `<div class="list">${next.map(a => deadlineRow(a)).join('')}</div>` : empty('No deadlines yet', 'Sync Canvas or add your assessments and they count down here.', `<button class="btn sm" data-act="add-assess">${icon('plus')} Add an assessment</button>`)}</section>`;
}

function progressCard() {
  const lv = level();
  return `<section class="card">${cardHead('Progress', `<a class="btn sm ghost" href="#/rewards">Rewards ${icon('right', 's')}</a>`)}
    <div class="level-bar"><div class="lv"><small>LV</small>${lv.lv}</div>
      <div class="grow"><b>${esc(rank(lv.lv))}</b><div class="track" style="margin-top:8px"><i style="width:${lv.pct}%"></i></div>
      <div class="muted num" style="font-size:12.5px;margin-top:6px">${lv.into} / ${lv.need} XP to level ${lv.lv + 1}</div></div></div>
    <div class="sub-h"><span class="label">Daily quests</span></div>
    ${questList({ compact: true })}
    <div class="sub-h"><span class="label">Weekly goal</span></div>
    ${weekGoal()}</section>`;
}

function gpaCard() {
  const g = gpaSummary();
  return `<a class="card" href="#/grades" style="display:block;text-decoration:none;color:inherit">${cardHead(`GPA goal ${Number(g.goal).toFixed(1)}`, icon('right', 's'))}
    ${gauge(g.proj ?? g.now, g.scale, g.goal, g.proj != null ? 'projected' : 'no marks yet')}
    <p class="muted" style="font-size:13.5px;text-align:center;margin-top:8px">${g.rated.length ? (g.atRisk.length ? `${g.atRisk.length} unit${g.atRisk.length > 1 ? 's' : ''} below HD pace` : 'Every marked unit on HD pace') : 'Marks appear as they come back'}</p></a>`;
}

// Claude's brief: today's line from the daily run, the week's from the weekly run.
// Under each, the app's own numbers for the day and the week, so the card is useful even
// before Claude has written anything (and says clearly which part is Claude's).
const ago = iso => {
  const t = new Date(iso), m = Math.round((Date.now() - t) / 60000);
  if (!Number.isFinite(m)) return '';
  if (m < 1) return 'just now';
  if (m < 60) return `${m} min ago`;
  if (m < 24 * 60) return `${Math.round(m / 60)}h ago`;
  return t.toLocaleString('en-AU', { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' });
};
function claudeCard() {
  const f = db.feed, d = dayKey(), ws = weekStart(d), we = addDays(ws, 6);
  const td = f.today?.date === d ? f.today.message : null;
  const w = f.week?.message || f.week?.focus?.length ? f.week : null;
  const stale = w?.start && w.start < ws;
  const notes = f.notes ?? [];
  const any = td || w || notes.length;

  // Today, from the plan
  const list = tasksOn(d), q = quota();
  const leftMins = sum(list.filter(t => !t.done).map(blockMins));
  const next = openAssessments()[0];
  const nextTxt = next ? `${unitById(next.unitId).code} ${next.title}, ${dayLabel(next.due).toLowerCase()}` : null;
  const dayFallback = list.length
    ? `${q.done === list.length ? 'Everything on today’s list is done.' : `${plural(list.length - q.done, 'session')} left today (${dur(leftMins)}).`}${nextTxt ? ` Nearest deadline: ${nextTxt}.` : ''}`
    : `Nothing booked today.${nextTxt ? ` Nearest deadline: ${nextTxt}.` : ''}`;

  // This week, from the plan
  const wk = db.tasks.filter(t => t.date >= ws && t.date <= we);
  const wkDone = sum(wk.filter(t => t.done).map(blockMins)) / 60, wkAll = sum(wk.map(blockMins)) / 60;
  const wkDue = openAssessments().filter(a => a.due <= we).length;
  const h1 = n => `${fmt1(n)}h`;

  return `<section class="card claude" aria-label="Claude’s brief">${cardHead('Claude · your study manager', any ? `<button class="icon-btn flat" data-act="feed" aria-label="Fetch Claude’s latest">${icon('refresh')}</button>` : '')}
    <div class="brief">
      <div class="brief-h"><span class="label">Today</span><span class="brief-when">${esc(dayName(d))} ${esc(shortDate(d))}</span></div>
      ${td ? `<p class="brief-msg">${esc(td)}</p>` : `<p class="brief-msg soft"><span class="brief-src">From your plan</span> ${esc(dayFallback)}</p>`}
      <div class="brief-stats"><span><b class="num">${q.done}/${q.want}</b> done</span><span><b class="num">${dur(leftMins)}</b> left</span>${next ? `<span>next due <b>${esc(dayLabel(next.due))}</b></span>` : ''}</div>
    </div>
    <div class="brief">
      <div class="brief-h"><span class="label">${stale ? 'Last week' : 'This week'}</span><span class="brief-when">${esc(shortDate(ws))} – ${esc(shortDate(we))}</span></div>
      ${w?.message ? `<p class="brief-msg">${esc(w.message)}</p>` : `<p class="brief-msg soft"><span class="brief-src">From your plan</span> ${wkAll ? `${h1(wkAll)} of study booked this week, ${h1(wkDone)} done.` : 'No study booked this week yet.'}${wkDue ? ` ${plural(wkDue, 'deadline')} before Sunday.` : ''}</p>`}
      ${w?.focus?.length ? `<ul class="brief-focus">${w.focus.slice(0, 3).map(x => `<li><b>${esc(x.title ?? x)}</b>${x.why ? `<span>${esc(x.why)}</span>` : ''}</li>`).join('')}</ul>` : ''}
      ${stale ? `<p class="brief-note">Claude’s weekly run hasn’t written this week’s brief yet.</p>` : ''}
      <div class="brief-stats"><span><b class="num">${h1(wkDone)}</b> of ${h1(wkAll)} done</span><span><b class="num">${wkDue}</b> due</span><span><b class="num">${Math.min(weekKeys().length, WEEK_GOAL)}/${WEEK_GOAL}</b> key days</span></div>
    </div>
    <div class="brief-foot">${any ? `${f.generatedAt ? `<span>Updated ${esc(ago(f.generatedAt))}</span>` : '<span></span>'}${notes.length ? `<a class="btn sm ghost" href="#/notes">${icon('notes')} ${plural(notes.length, 'note')}</a>` : ''}`
      : `<span>Claude writes a brief here every morning and a plan every Sunday.</span><a class="btn sm ghost" href="#/settings">Set it up</a>`}</div>
  </section>`;
}
