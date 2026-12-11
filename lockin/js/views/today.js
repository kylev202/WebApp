import { db } from '../store.js';
import { esc, dayKey, time12, toMin, minNow, dur, fromMin, fmt1, dayName, plural } from '../util.js';
import { tasksOn, agenda, openAssessments, overdue, quota, level, rank, gpaSummary, unitById, unitColor } from '../model.js';
import { nowNext, isDayOff, isSkipped } from '../planner.js';
import { icon } from '../ui.js';
import { checkMarkup } from '../juice.js';
import { topbar, cardHead, taskRow, deadlineRow, empty } from './common.js';
import { gauge } from './grades.js';
import { hello } from './hello.js';

const greet = () => { const h = new Date().getHours(); return h < 5 ? 'Late one' : h < 12 ? 'Morning' : h < 17 ? 'Afternoon' : 'Evening'; };

export function today() {
  if (!db.units.length && !db.tasks.length) return hello();
  const name = db.settings.name?.trim();
  const list = tasksOn(dayKey());
  const left = list.filter(t => !t.done).length;
  return `${topbar(`${greet()}${name ? `, ${name}` : ''}.`, { soft: left ? `${plural(left, 'thing')} to lock in.` : list.length ? 'All clear today.' : '' })}
  ${banners()}
  <div class="bento">
    <div class="span-8 flex-m">${nowCard()}</div>
    <div class="span-4 flex-m stack m-o4">${levelCard()}${gpaCard()}</div>
    <div class="span-7 flex-m m-o1">${listCard(list)}</div>
    <div class="span-5 flex-m m-o2">${timelineCard()}</div>
    <div class="span-7 flex-m m-o3">${dueCard()}</div>
    <div class="span-5 flex-m m-o5">${claudeCard()}</div>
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
      <div class="grow"><b>${q.earned ? 'Key earned today. Go spend it.' : ready ? 'Quota cleared!' : `Finish ${q.want - q.done} more to earn today’s key`}</b>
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

function levelCard() {
  const lv = level();
  return `<section class="card">${cardHead('Progress')}
    <div class="level-bar"><div class="lv"><small>LV</small>${lv.lv}</div>
      <div class="grow"><b>${esc(rank(lv.lv))}</b><div class="track" style="margin-top:8px"><i style="width:${lv.pct}%"></i></div>
      <div class="muted num" style="font-size:12.5px;margin-top:6px">${lv.into} / ${lv.need} XP to level ${lv.lv + 1}</div></div></div></section>`;
}

function gpaCard() {
  const g = gpaSummary();
  return `<a class="card" href="#/grades" style="display:block;text-decoration:none;color:inherit">${cardHead(`GPA goal ${Number(g.goal).toFixed(1)}`, icon('right', 's'))}
    ${gauge(g.proj ?? g.now, g.scale, g.goal, g.proj != null ? 'projected' : 'no marks yet')}
    <p class="muted" style="font-size:13.5px;text-align:center;margin-top:8px">${g.rated.length ? (g.atRisk.length ? `${g.atRisk.length} unit${g.atRisk.length > 1 ? 's' : ''} below HD pace` : 'Every marked unit on HD pace') : 'Marks appear as they come back'}</p></a>`;
}

function claudeCard() {
  const w = db.feed.week;
  const notes = db.feed.notes ?? [];
  const td = db.feed.today?.date === dayKey() ? db.feed.today.message : null;
  const when = db.feed.generatedAt ? new Date(db.feed.generatedAt).toLocaleString('en-AU', { weekday: 'short', day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' }) : null;
  if (!w && !notes.length && !td) {
    return `<section class="card">${cardHead('Claude, your study manager')}
      ${empty('No brief from Claude yet', 'Set up the weekly routine and Claude writes your notes, assigns the week’s tasks and leaves a brief here.', `<a class="btn sm ghost" href="#/settings">How to set it up</a>`)}</section>`;
  }
  return `<section class="card">${cardHead(`From Claude${when ? ` · ${when}` : ''}`, `<button class="icon-btn flat" data-act="feed" aria-label="Fetch Claude’s latest">${icon('refresh')}</button>`)}
    ${td ? `<div class="today-brief"><span class="label">Today</span><p>${esc(td)}</p></div>` : ''}
    ${w?.message ? `<p style="font-size:16px;line-height:1.5">${esc(w.message)}</p>` : ''}
    ${w?.focus?.length ? `<div class="list" style="margin-top:10px">${w.focus.slice(0, 4).map(f => `<div class="row"><span class="dot" style="--c:var(--accent);box-shadow:0 0 0 1.5px var(--ink)"></span><div class="grow"><div class="t">${esc(f.title ?? f)}</div>${f.why ? `<div class="d">${esc(f.why)}</div>` : ''}</div></div>`).join('')}</div>` : ''}
    ${notes.length ? `<a class="btn sm ghost" href="#/notes" style="margin-top:12px">${icon('notes')} ${plural(notes.length, 'note')} to read</a>` : ''}</section>`;
}
