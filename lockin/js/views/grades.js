import { db } from '../store.js';
import { esc, fmt, fmt1, dayLabel, plural } from '../util.js';
import { gpaSummary, result, band, unitColor, KINDS, isMarked, units } from '../model.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, cardHead, empty } from './common.js';

// Semicircle gauge: value on the scale, with the goal marked in lime.
export function gauge(value, scale = 4, goal = 4, sub = '') {
  const L = 251.3; // half circumference, r = 80
  const pct = value != null ? Math.max(0, Math.min(1, value / scale)) : 0;
  const ga = Math.PI * (1 - goal / scale);
  const gx = 100 + 80 * Math.cos(ga), gy = 100 - 80 * Math.sin(ga);
  const gx2 = 100 + 98 * Math.cos(ga), gy2 = 100 - 98 * Math.sin(ga);
  return `<div class="gauge" role="img" aria-label="GPA ${value != null ? value.toFixed(2) : 'not yet'} of ${scale}, goal ${goal}">
    <svg viewBox="0 0 200 112"><path class="g-bg" d="M20 100 A80 80 0 0 1 180 100"/>
      <path class="g-fg" d="M20 100 A80 80 0 0 1 180 100" stroke-dasharray="${L}" stroke-dashoffset="${L * (1 - pct)}"/>
      <line class="g-goal" x1="${gx.toFixed(1)}" y1="${gy.toFixed(1)}" x2="${gx2.toFixed(1)}" y2="${gy2.toFixed(1)}"/></svg>
    <div class="g-val"><b>${value != null ? value.toFixed(2) : '–'}</b><span>${esc(sub)}</span></div></div>`;
}

export function grades() {
  const g = gpaSummary();
  const b = db.settings.gpa.bands;
  if (!db.units.length) return `${topbar('Grades')}<section class="card">${empty('No units yet', 'Add or import your units and this page tracks every mark against your 4.0.')}</section>`;
  const gap = g.proj != null ? g.goal - g.proj : null;
  return `${topbar('Grades', { soft: `Goal ${Number(g.goal).toFixed(1)} GPA` })}
  <div class="stats4">
    <div class="stat"><span class="label">GPA now</span><div class="mid">${g.now != null ? g.now.toFixed(2) : '–'}<small>/ ${g.scale}</small></div><div class="foot">${plural(g.rated.length, 'unit')} with marks</div></div>
    <div class="stat"><span class="label">Projected</span><div class="mid">${g.proj != null ? g.proj.toFixed(2) : '–'}</div><div class="foot">${gap == null ? 'needs a mark first' : gap <= 0.001 ? 'on track for the goal' : `${gap.toFixed(2)} short of ${fmt1(g.goal)}`}</div></div>
    <div class="stat"><span class="label">Weighted average</span><div class="mid">${g.wam != null ? fmt1(g.wam) : '–'}<small>%</small></div><div class="foot">HD from ${b.HD}%</div></div>
    <div class="stat"><span class="label">Below HD pace</span><div class="mid">${g.atRisk.length}</div><div class="foot">${g.atRisk.length ? g.atRisk.map(x => esc(x.u.code)).join(', ') : 'none'}</div></div>
  </div>
  ${sectionHead('Per unit', 'What each unit still needs')}
  <div class="bento">${units().map(u => `<div class="span-6 flex-m">${unitGrades(u)}</div>`).join('')}</div>
  <p class="muted" style="font-size:13px;margin-top:14px">Bands: HD ${b.HD}+, D ${b.D}+, C ${b.C}+, P ${b.P}+ on a ${g.scale}-point scale (Swinburne style). Change them in Settings if your uni differs.</p>`;
}

function unitGrades(u) {
  const r = result(u.id);
  const hd = r.ladder.find(x => x.name === 'HD');
  const line = r.remaining <= 0.5 ? `Fully marked: ${fmt(r.average)}%, ${band(r.average)}.`
    : hd.locked ? 'HD is already banked, even with zeros on the rest.'
    : hd.gone ? `HD is out of reach: even 100% on the rest lands at ${fmt(r.earned + r.remaining)}.`
    : r.average == null ? `Nothing marked yet. An HD needs ${fmt(hd.need)}% across everything.`
    : `HD needs ${fmt(Math.max(0, hd.need))}% on the remaining ${fmt1(r.remaining)}%. You average ${fmt(r.average)}.`;
  const rows = r.list.slice().sort((a, b) => (a.due || '').localeCompare(b.due || '')).map(a => `<tr>
    <td><b style="font-weight:650">${esc(a.title)}</b><div class="muted" style="font-size:12.5px">${esc(KINDS[a.kind] ?? '')}${a.due ? ` · ${dayLabel(a.due)}` : ''}</div></td>
    <td>${fmt1(a.weight)}%</td>
    <td><label class="vh" for="m-${a.id}">Mark for ${esc(a.title)}</label><input id="m-${a.id}" inputmode="decimal" data-mark="${a.id}" value="${isMarked(a) ? a.score : ''}" placeholder="–"></td>
    <td>${isMarked(a) ? `<span class="tag ${band(a.score) === 'HD' ? 'lime' : ''}">${band(a.score)}</span>` : ''}</td></tr>`).join('');
  return `<section class="card">${cardHead(u.code, `<span class="band-badge ${r.average != null && band(r.projected) === 'HD' ? 'hd' : ''}" style="width:44px;height:44px;border-radius:14px;font-size:16px">${r.average != null ? band(r.projected) : '–'}</span>`)}
    <div class="unit-name" style="margin:-6px 0 10px">${esc(u.name)}</div>
    <p style="margin-bottom:12px">${esc(line)}</p>
    <div class="ladder" style="margin-bottom:12px">${r.ladder.map(x => `<span class="tag ${x.locked ? 'good' : x.gone ? '' : x.name === 'HD' ? 'lime' : ''}">${x.name} ${x.locked ? 'banked' : x.gone ? 'out of reach' : r.remaining > 0 ? `needs ${fmt(Math.max(0, x.need))}%` : '–'}</span>`).join('')}</div>
    ${r.list.length ? `<table class="marks"><thead><tr><th>Assessment</th><th>Weight</th><th>Mark %</th><th></th></tr></thead><tbody>${rows}</tbody></table>`
      : `<p class="muted">No assessments yet. <button class="btn sm ghost" data-act="add-assess" data-unit="${u.id}">${icon('plus')} Add one</button></p>`}
    ${r.totalWeight && Math.abs(r.totalWeight - 100) > 1 ? `<p class="muted" style="font-size:13px;margin-top:10px">Weights add to ${fmt1(r.totalWeight)}%, not 100. Add the missing pieces so the numbers are exact.</p>` : ''}
  </section>`;
}
