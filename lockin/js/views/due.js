import { db } from '../store.js';
import { dayKey, addDays, fmt1, plural, sum } from '../util.js';
import { assessments, overdue, unitById } from '../model.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, deadlineRow, empty } from './common.js';

export function due() {
  const today = dayKey();
  const open = assessments().filter(a => !a.done && a.due);
  const late = overdue();
  const wk = open.filter(a => a.due >= today && a.due <= addDays(today, 7));
  const two = open.filter(a => a.due > addDays(today, 7) && a.due <= addDays(today, 21));
  const later = open.filter(a => a.due > addDays(today, 21));
  const done = assessments().filter(a => a.done).reverse();
  const pts = list => fmt1(sum(list.map(a => a.weight)));
  const exams = open.filter(a => ['exam', 'test', 'quiz'].includes(a.kind) && a.due >= today).length;
  const group = (label, title, list, note = '') => (list.length ? `${sectionHead(label, title, note ? `<span class="muted" style="font-weight:600">${note}</span>` : '')}<section class="card"><div class="list">${list.map(a => deadlineRow(a)).join('')}</div></section>` : '');
  return `${topbar('Deadlines', { soft: open.length ? `${plural(open.length - late.length, 'to go')}` : '', actions: `<button class="btn sm lime" data-act="add-assess">${icon('plus')} Add</button>` })}
  <div class="stats4">
    <div class="stat"><span class="label">Next 7 days</span><div class="mid">${wk.length}</div><div class="foot">${pts(wk)} grade points riding on them</div></div>
    <div class="stat"><span class="label">Next 3 weeks</span><div class="mid">${wk.length + two.length}</div><div class="foot">${pts([...wk, ...two])} grade points</div></div>
    <div class="stat"><span class="label">Tests and exams</span><div class="mid">${exams}</div><div class="foot">revision booked the days before</div></div>
    <div class="stat"><span class="label">Overdue</span><div class="mid" style="${late.length ? 'color:var(--hot)' : ''}">${late.length}</div><div class="foot">${late.length ? 'mark them or move them' : 'nothing slipped'}</div></div>
  </div>
  ${!open.length && !done.length ? `<section class="card" style="margin-top:14px">${empty('No deadlines yet', 'Sync Canvas, import from Loop, or add one. Each one gets a countdown and study hours booked before it.', `<button class="btn sm" data-act="add-assess">${icon('plus')} Add an assessment</button>`)}</section>` : ''}
  ${group('Overdue', 'Past due', late)}
  ${group('This week', 'Due in the next 7 days', wk)}
  ${group('Coming up', 'Next three weeks', two)}
  ${group('Later', 'Further out', later)}
  ${done.length ? `${sectionHead('Done', 'Submitted and sat', `<span class="muted" style="font-weight:600">${done.length}</span>`)}<details class="card"><summary style="cursor:pointer;font-weight:650;min-height:32px">Show ${plural(done.length, 'finished assessment')}</summary><div class="list" style="margin-top:8px">${done.map(a => deadlineRow(a, { compact: true })).join('')}</div></details>` : ''}
  <p class="muted" style="font-size:13px;margin-top:14px">The bar under each one: solid is study done, faded is study booked. Hours are estimated from the weight unless you set them.</p>`;
}
