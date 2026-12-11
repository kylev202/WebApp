import { db } from '../store.js';
import { esc, fmt, fmt1, dayKey, time12, dayLabel, plural } from '../util.js';
import { units, result, band, unitColor, openAssessments, hoursFor, tasksOn, unitById, KINDS } from '../model.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, cardHead, deadlineRow, empty, taskRow } from './common.js';

const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];

export function unitsView() {
  const list = units();
  return `${topbar('Units', { soft: list.length ? plural(list.length, 'unit') : '', actions: `<button class="btn sm lime" data-act="add-unit">${icon('plus')} Unit</button>` })}
  ${list.length ? `<div class="bento">${list.map(u => `<div class="span-4 flex-m">${unitCard(u)}</div>`).join('')}</div>`
    : `<section class="card">${empty('No units yet', 'Import from Loop or Canvas, or add your first unit.', `<button class="btn sm" data-act="add-unit">${icon('plus')} Add a unit</button>`)}</section>`}`;
}

function unitCard(u) {
  const r = result(u.id);
  const next = openAssessments().find(a => a.unitId === u.id);
  const notes = (db.feed.notes ?? []).filter(n => String(n.unit).toUpperCase() === u.code).length;
  const proj = r.projected;
  const isHd = proj != null && band(proj) === 'HD';
  return `<a class="card unit-card" href="#/units/${u.id}" style="text-decoration:none">
    <div class="uc-top"><div><span class="unit-code"><span class="dot" style="--c:${unitColor(u)}"></span>${esc(u.code)}</span><div class="unit-name">${esc(u.name)}</div></div>
      <div class="band-badge ${isHd ? 'hd' : ''}">${proj != null ? band(proj) : '–'}<small>${proj != null ? 'pace' : 'no marks'}</small></div></div>
    <div class="uc-stats"><div><b>${r.average != null ? fmt(r.average) : '–'}</b><span>average</span></div><div><b>${fmt1(r.remaining)}%</b><span>still to come</span></div><div><b>${notes}</b><span>${notes === 1 ? 'note' : 'notes'}</span></div></div>
    <div class="row" style="padding:0;min-height:0;border:0"><div class="grow"><div class="d">${next ? `Next: ${esc(next.title)} · ${dayLabel(next.due)}` : 'Nothing due'}</div></div>${icon('right', 's')}</div>
  </a>`;
}

export function unitDetail(id) {
  const u = db.units.find(x => x.id === id);
  if (!u) return `${topbar('Unit not found')}<a class="btn" href="#/units">Back to units</a>`;
  const r = result(u.id);
  const open = openAssessments().filter(a => a.unitId === id);
  const done = db.assessments.filter(a => a.unitId === id && a.done);
  const cls = db.classes.filter(c => c.unitId === id).sort((a, b) => ((a.day + 6) % 7) - ((b.day + 6) % 7) || a.start.localeCompare(b.start));
  const notes = (db.feed.notes ?? []).filter(n => String(n.unit).toUpperCase() === u.code);
  const upcoming = db.tasks.filter(t => t.unitId === id && !t.done && t.date >= dayKey()).sort((a, b) => a.date.localeCompare(b.date) || (a.start || '').localeCompare(b.start || '')).slice(0, 6);
  const hd = r.ladder.find(x => x.name === 'HD');
  return `${topbar(u.code, { sub: 'Unit', soft: u.name, actions: `<a class="btn sm ghost" href="#/units">${icon('left', 's')} Units</a><button class="btn sm ghost" data-edit-unit="${u.id}">${icon('edit')} Edit</button>` })}
  <div class="stats4">
    <div class="stat"><span class="label">Average</span><div class="mid">${r.average != null ? fmt(r.average) : '–'}<small>%</small></div><div class="foot">${fmt1(r.weightDone)}% of the unit marked</div></div>
    <div class="stat"><span class="label">On pace for</span><div class="mid">${r.projected != null ? band(r.projected) : '–'}</div><div class="foot">target ${esc(u.target || 'HD')}</div></div>
    <div class="stat"><span class="label">HD needs</span><div class="mid">${hd.locked ? 'Banked' : hd.gone ? 'Gone' : `${fmt(Math.max(0, hd.need))}`}<small>${hd.locked || hd.gone ? '' : '%'}</small></div><div class="foot">${hd.locked ? 'banked already' : hd.gone ? 'out of reach' : `on the remaining ${fmt1(r.remaining)}%`}</div></div>
    <div class="stat"><span class="label">Study booked</span><div class="mid">${fmt1(upcoming.reduce((n, t) => n + (t.mins || 0), 0) / 60)}<small>h</small></div><div class="foot">${plural(upcoming.length, 'session')} coming</div></div>
  </div>
  <div class="bento" style="margin-top:14px">
    <div class="span-7 flex-m"><section class="card">${cardHead('Assessments', `<button class="icon-btn flat" data-act="add-assess" data-unit="${u.id}" aria-label="Add an assessment">${icon('plus')}</button>`)}
      ${open.length ? `<div class="list">${open.map(a => deadlineRow(a)).join('')}</div>` : empty('Nothing open', 'No upcoming assessments for this unit.')}
      ${done.length ? `<p class="muted" style="margin-top:10px;font-size:13.5px">${plural(done.length, 'finished assessment')}: ${done.map(a => `${esc(a.title)}${a.score != null && a.score !== '' ? ` (${fmt(a.score)}%)` : ''}`).join(', ')}</p>` : ''}</section></div>
    <div class="span-5 flex-m stack">
      <section class="card">${cardHead('Notes from Claude')}
        ${notes.length ? `<div class="list">${notes.map(n => `<a class="row" href="#/notes/${encodeURIComponent(n.path)}" style="text-decoration:none"><span class="u-bar" style="--c:${unitColor(u)}"></span><div class="grow"><div class="t">${esc(n.title)}</div><div class="d">${n.updated ? `Updated ${esc(n.updated)}` : esc(n.path)}</div></div>${icon('right', 's')}</a>`).join('')}</div>`
          : empty('No notes yet', 'Claude’s weekly routine writes structured notes for this unit here.')}</section>
      <section class="card">${cardHead('Weekly classes', `<button class="icon-btn flat" data-act="add-class" aria-label="Add a class">${icon('plus')}</button>`)}
        ${cls.length ? `<div class="list">${cls.map(c => `<button class="row" data-edit-class="${c.id}"><div class="when">${DAYS[c.day]}<small>${time12(c.start)}</small></div><div class="grow"><div class="t">${esc(c.kind)}</div><div class="d">${time12(c.start)}–${time12(c.end)}${c.room ? ` · ${esc(c.room)}` : ''}</div></div></button>`).join('')}</div>` : empty('No classes', 'Add lectures and tutorials so the planner works around them.')}</section>
    </div>
    <div class="span-12"><section class="card">${cardHead('Booked study for this unit')}
      ${upcoming.length ? `<div class="list">${upcoming.map(t => taskRow(t, { date: true })).join('')}</div>` : empty('Nothing booked', 'Rebuild your plan from the Plan page and sessions appear here.')}</section></div>
  </div>`;
}
