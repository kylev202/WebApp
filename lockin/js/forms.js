// Add and edit sheets. Every form: visible labels, forgiving input, Enter saves,
// errors next to the field, and deletes ask once by naming what goes.
import { db, save, add, remove, byId } from './store.js';
import { esc, dayKey, isTime, num, uid, toMin } from './util.js';
import { KINDS, units, unitById, UNIT_COLORS } from './model.js';
import { openSheet, closeSheet, toast, field, icon } from './ui.js';

let rerender = () => {};
export const setRerender = fn => { rerender = fn; };

const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const unitOptions = (sel, allowNone = false) => `${allowNone ? `<option value="">No unit</option>` : ''}${units().map(u => `<option value="${u.id}" ${u.id === sel ? 'selected' : ''}>${esc(u.code)} · ${esc(u.name)}</option>`).join('')}`;
const opt = (v, label, sel) => `<option value="${esc(v)}" ${String(v) === String(sel) ? 'selected' : ''}>${esc(label)}</option>`;
const inp = (name, value = '', attrs = '') => `<input class="input" name="${name}" value="${esc(value ?? '')}" ${attrs}>`;

function form(title, body, { onSubmit, onDelete, deleteLabel, submitLabel = 'Save' } = {}) {
  openSheet(title, `<form novalidate>${body}<p class="err" data-err role="alert" hidden></p>
    <div class="sheet-actions"><button class="btn lime" type="submit">${icon('check')} ${submitLabel}</button>${onDelete ? `<button class="btn danger" type="button" data-del>${icon('trash')} ${deleteLabel ?? 'Delete'}</button>` : ''}</div></form>`, {
    onMount(body) {
      const f = body.querySelector('form');
      const err = body.querySelector('[data-err]');
      f.addEventListener('submit', e => {
        e.preventDefault();
        body.querySelectorAll('[aria-invalid]').forEach(x => x.removeAttribute('aria-invalid'));
        const data = Object.fromEntries(new FormData(f));
        const problem = onSubmit(data, f);
        if (problem) {
          err.hidden = false; err.textContent = problem.msg;
          const el = f.elements[problem.field]; if (el) { el.setAttribute('aria-invalid', 'true'); el.focus(); }
          return;
        }
        closeSheet(); rerender();
      });
      body.querySelector('[data-del]')?.addEventListener('click', e => {
        const b = e.currentTarget;
        if (b.dataset.sure) { onDelete(); closeSheet(); rerender(); return; }
        b.dataset.sure = '1'; b.innerHTML = `${icon('trash')} Tap again to ${(deleteLabel ?? 'delete').toLowerCase()}`;
      });
      setTimeout(() => f.querySelector('input:not([type=hidden]), select')?.focus({ preventScroll: true }), 60);
    },
  });
}

// ---------- unit ----------
export function unitSheet(id = null) {
  const u = id ? byId('units', id) : { code: '', name: '', credits: 12.5, color: db.units.length % 6, target: 'HD' };
  form(id ? `Edit ${u.code}` : 'Add a unit', `
    <div class="grid2">${field('Unit code', inp('code', u.code, 'placeholder="COS20019" autocomplete="off" autocapitalize="characters"'))}
    ${field('Credit points', inp('credits', u.credits, 'inputmode="decimal"'))}</div>
    ${field('Unit name', inp('name', u.name, 'placeholder="Cloud Computing Architecture"'))}
    <div class="grid2">${field('Target', `<select class="input" name="target">${['HD', 'D', 'C', 'P'].map(b => opt(b, b, u.target)).join('')}</select>`)}
    ${field('Colour', `<select class="input" name="color">${UNIT_COLORS.map((_, i) => opt(i, ['Sage', 'Clay', 'Sky', 'Plum', 'Ochre', 'Teal'][i], u.color)).join('')}</select>`)}</div>`, {
    onSubmit(d) {
      const code = d.code.trim().toUpperCase().replace(/\s+/g, '');
      if (!code) return { field: 'code', msg: 'Give the unit a code, like COS20019.' };
      const fields = { code, name: d.name.trim() || code, credits: num(d.credits) || 12.5, target: d.target, color: Number(d.color) };
      if (id) Object.assign(u, fields); else add('units', { canvasId: null, ...fields }, 'u');
      save(); toast(id ? 'Unit saved' : `${code} added`);
    },
    onDelete: id ? () => {
      db.assessments = db.assessments.filter(a => a.unitId !== id);
      db.classes = db.classes.filter(c => c.unitId !== id);
      db.tasks = db.tasks.filter(t => t.unitId !== id || t.done);
      remove('units', id); toast(`${u.code} deleted`);
    } : null,
    deleteLabel: 'Delete unit and its work',
  });
}

// ---------- assessment ----------
export function assessSheet(id = null, preset = {}) {
  if (!db.units.length) { toast('Add a unit first'); return unitSheet(); }
  const a = id ? byId('assessments', id) : { unitId: preset.unitId ?? units()[0].id, title: '', kind: 'assignment', weight: '', due: '', dueTime: '', score: '', hours: '', done: false };
  form(id ? 'Edit assessment' : 'Add an assessment', `
    ${field('Unit', `<select class="input" name="unitId">${unitOptions(a.unitId)}</select>`)}
    ${field('Title', inp('title', a.title, 'placeholder="Assignment 2: Serverless app" autocomplete="off"'))}
    <div class="grid2">${field('Type', `<select class="input" name="kind">${Object.entries(KINDS).map(([k, v]) => opt(k, v, a.kind)).join('')}</select>`)}
    ${field('Weight %', inp('weight', a.weight, 'inputmode="decimal" placeholder="30"'))}</div>
    <div class="grid2">${field('Due date', inp('due', a.due, 'type="date"'))}${field('Time (optional)', inp('dueTime', a.dueTime, 'type="time"'))}</div>
    <div class="grid2">${field('Mark %', inp('score', a.score ?? '', 'inputmode="decimal" placeholder="Not back yet"'))}
    ${field('Study hours', inp('hours', a.hours ?? '', 'inputmode="decimal" placeholder="Estimate"'), 'Leave empty and Lock in estimates from the weight.')}</div>
    <label class="switch"><div><div class="t">Submitted / sat</div><div class="d">Done ones leave your deadlines list</div></div><input type="checkbox" name="done" ${a.done ? 'checked' : ''} style="width:22px;height:22px"></label>`, {
    onSubmit(d) {
      if (!d.title.trim()) return { field: 'title', msg: 'Name it so you know what it is, like “Quiz 3”.' };
      if (!d.due) return { field: 'due', msg: 'Add the due date: the planner works back from it.' };
      const w = num(d.weight);
      if (w < 0 || w > 100) return { field: 'weight', msg: 'Weight is a percentage between 0 and 100.' };
      const score = String(d.score).trim() === '' ? null : num(d.score);
      if (score != null && (score < 0 || score > 100)) return { field: 'score', msg: 'Enter the mark as a percentage, 0 to 100.' };
      const fields = { unitId: d.unitId, title: d.title.trim(), kind: d.kind, weight: w, due: d.due, dueTime: isTime(d.dueTime) ? d.dueTime : '', score, hours: num(d.hours) || null, done: !!d.done, weightLocked: true };
      if (id) Object.assign(a, fields); else add('assessments', { source: 'me', ...fields }, 'a');
      save(); toast(id ? 'Saved' : 'Added. Rebuild your plan to schedule it');
    },
    onDelete: id ? () => { db.tasks = db.tasks.filter(t => t.assessId !== id || t.done); remove('assessments', id); toast('Assessment deleted'); } : null,
  });
}

// ---------- class ----------
export function classSheet(id = null) {
  if (!db.units.length) { toast('Add a unit first'); return unitSheet(); }
  const c = id ? byId('classes', id) : { unitId: units()[0].id, kind: 'Lecture', day: 1, start: '10:30', end: '12:30', room: '' };
  form(id ? 'Edit class' : 'Add a weekly class', `
    ${field('Unit', `<select class="input" name="unitId">${unitOptions(c.unitId)}</select>`)}
    <div class="grid2">${field('Type', `<select class="input" name="kind">${['Lecture', 'Tutorial', 'Lab', 'Workshop', 'Seminar'].map(k => opt(k, k, c.kind)).join('')}</select>`)}
    ${field('Day', `<select class="input" name="day">${[1, 2, 3, 4, 5, 6, 0].map(i => opt(i, DAYS[i], c.day)).join('')}</select>`)}</div>
    <div class="grid2">${field('Starts', inp('start', c.start, 'type="time"'))}${field('Ends', inp('end', c.end, 'type="time"'))}</div>
    ${field('Room (optional)', inp('room', c.room, 'placeholder="ATC325"'))}`, {
    onSubmit(d) {
      if (!isTime(d.start) || !isTime(d.end) || toMin(d.end) <= toMin(d.start)) return { field: 'end', msg: 'The class needs to end after it starts.' };
      const fields = { unitId: d.unitId, kind: d.kind, day: Number(d.day), start: d.start, end: d.end, room: d.room.trim() };
      if (id) Object.assign(c, fields); else add('classes', fields, 'c');
      save(); toast('Class saved');
    },
    onDelete: id ? () => { remove('classes', id); toast('Class deleted'); } : null,
  });
}

// ---------- shift ----------
export function shiftSheet(id = null, date = dayKey()) {
  const s = id ? byId('shifts', id) : { title: 'Work shift', date, day: null, start: '17:00', end: '22:00' };
  const repeat = s.day != null && !s.date;
  form(id ? 'Edit shift' : 'Add a work shift', `
    ${field('Name', inp('title', s.title, 'placeholder="Café shift"'))}
    <div class="field"><span>Repeats</span><div class="seg" role="group" data-seg="repeat"><button type="button" aria-pressed="${!repeat}" data-v="once">One day</button><button type="button" aria-pressed="${repeat}" data-v="weekly">Every week</button></div><input type="hidden" name="repeat" value="${repeat ? 'weekly' : 'once'}"></div>
    <div data-once ${repeat ? 'hidden' : ''}>${field('Date', inp('date', s.date ?? date, 'type="date"'))}</div>
    <div data-weekly ${repeat ? '' : 'hidden'}>${field('Day', `<select class="input" name="day">${[1, 2, 3, 4, 5, 6, 0].map(i => opt(i, DAYS[i], s.day ?? 6)).join('')}</select>`)}</div>
    <div class="grid2">${field('Starts', inp('start', s.start, 'type="time"'))}${field('Ends', inp('end', s.end, 'type="time"'), 'A shift past midnight ends at midnight here.')}</div>`, {
    onSubmit(d) {
      if (!isTime(d.start) || !isTime(d.end)) return { field: 'start', msg: 'Add a start and an end time.' };
      const weekly = d.repeat === 'weekly';
      if (!weekly && !d.date) return { field: 'date', msg: 'Pick the day of the shift.' };
      const fields = { title: d.title.trim() || 'Work shift', date: weekly ? null : d.date, day: weekly ? Number(d.day) : null, start: d.start, end: d.end };
      if (id) Object.assign(s, fields); else add('shifts', fields, 's');
      save(); toast('Shift saved. Rebuild your plan to work around it');
    },
    onDelete: id ? () => { remove('shifts', id); toast('Shift deleted'); } : null,
  });
  wireSeg();
}
function wireSeg() {
  const seg = document.querySelector('dialog [data-seg="repeat"]');
  seg?.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    seg.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const f = seg.closest('form'); f.elements.repeat.value = b.dataset.v;
    f.querySelector('[data-once]').hidden = b.dataset.v !== 'once';
    f.querySelector('[data-weekly]').hidden = b.dataset.v !== 'weekly';
  });
}

// ---------- task / study session ----------
export function taskSheet(id = null, preset = {}) {
  const t = id ? byId('tasks', id) : { title: '', unitId: preset.unitId ?? '', assessId: preset.assessId ?? '', date: preset.date ?? dayKey(), start: preset.start ?? '', end: preset.end ?? '', note: '' };
  const assessOpts = `<option value="">Not tied to one</option>${db.assessments.filter(a => !a.done).map(a => opt(a.id, `${unitById(a.unitId).code} · ${a.title}`, t.assessId)).join('')}`;
  form(id ? 'Edit task' : 'Add a task or session', `
    ${field('What', inp('title', t.title, 'placeholder="Week 6 lecture notes + quiz practice" autocomplete="off"'))}
    <div class="grid2">${field('Unit', `<select class="input" name="unitId">${unitOptions(t.unitId, true)}</select>`)}
    ${field('Counts towards', `<select class="input" name="assessId">${assessOpts}</select>`)}</div>
    ${field('Day', inp('date', t.date, 'type="date"'))}
    <div class="grid2">${field('From (optional)', inp('start', t.start ?? '', 'type="time"'))}${field('To', inp('end', t.end ?? '', 'type="time"'))}</div>
    ${field('Note', `<textarea class="input" name="note" rows="3">${esc(t.note ?? '')}</textarea>`)}
    ${t.source && t.source !== 'me' ? `<p class="muted" style="font-size:13px">Made by ${t.source === 'claude' ? 'Claude' : 'the planner'}. Editing it here keeps your changes until the next rebuild.</p>` : ''}`, {
    onSubmit(d) {
      if (!d.title.trim()) return { field: 'title', msg: 'Say what the task is.' };
      if (!d.date) return { field: 'date', msg: 'Pick a day.' };
      if (d.start && d.end && toMin(d.end) <= toMin(d.start)) return { field: 'end', msg: 'End after it starts.' };
      const a = d.assessId ? byId('assessments', d.assessId) : null;
      const fields = { title: d.title.trim(), unitId: d.unitId || a?.unitId || null, assessId: d.assessId || null, date: d.date, start: isTime(d.start) ? d.start : null, end: isTime(d.end) ? d.end : null, note: d.note.trim() };
      fields.mins = fields.start && fields.end ? toMin(fields.end) - toMin(fields.start) : 45;
      if (id) Object.assign(t, fields, t.source === 'planner' ? { source: 'me' } : {});
      else db.tasks.push({ id: uid('t'), done: false, doneAt: null, source: 'me', ...fields });
      save(); toast(id ? 'Saved' : 'Added to your day');
    },
    onDelete: id ? () => { remove('tasks', id); toast('Task deleted'); } : null,
  });
}
