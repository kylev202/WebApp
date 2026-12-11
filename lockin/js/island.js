// The reward island: a black pill at the top of the screen that grows open the moment
// you finish something, shows what you got and how close the next reward is, then shrinks
// away. One at a time; a new event replaces the one showing. Tap it to close.
import { esc, reduceMotion } from './util.js';
import { icon } from './ui.js';

let cur = null;

// opts: { title, xp, note, progress: { from, to, label }, chips: [{ icon, text, tone }], action: { label, href }, ms }
export function island(opts) {
  cur?.kill(true);
  const { title, xp = '', note = '', progress = null, chips = [], action = null } = opts;
  const ms = opts.ms ?? (chips.length || action ? 5600 : 3000);
  const el = document.createElement('div');
  el.className = 'island';
  el.setAttribute('role', 'status');
  el.setAttribute('aria-live', 'polite');
  el.innerHTML = `<div class="isl-top"><span class="isl-ic">${icon('check')}</span><b class="isl-title">${esc(title)}</b>${xp ? `<span class="isl-xp num">${esc(xp)}</span>` : ''}</div>
    ${note || progress || chips.length || action ? `<div class="isl-body">
      ${note ? `<p class="isl-note">${esc(note)}</p>` : ''}
      ${progress ? `<div class="isl-prog"><span>${esc(progress.label)}</span><div class="isl-track"><i style="width:${progress.from}%"></i></div></div>` : ''}
      ${chips.length ? `<div class="isl-chips">${chips.map(c => `<span class="isl-chip ${c.tone || ''}">${icon(c.icon || 'spark', 's')}${esc(c.text)}</span>`).join('')}</div>` : ''}
      ${action ? `<a class="isl-act" href="${esc(action.href)}">${esc(action.label)} ${icon('arrow', 's')}</a>` : ''}
    </div>` : ''}`;
  document.body.appendChild(el);

  const still = reduceMotion();
  if (!still) {
    el.animate([{ transform: 'translateX(-50%) scale(.32, .4)', opacity: 0, borderRadius: '999px' }, { transform: 'translateX(-50%) scale(1)', opacity: 1, borderRadius: '30px' }], { duration: 560, easing: 'cubic-bezier(.34,1.32,.64,1)' });
    [...el.querySelectorAll('.isl-body > *')].forEach((c, i) => c.animate([{ opacity: 0, transform: 'translateY(-6px)' }, { opacity: 1, transform: 'none' }], { duration: 320, delay: 160 + i * 70, easing: 'cubic-bezier(.23,1,.32,1)', fill: 'backwards' }));
  }
  // Fill the bar after the island opens, so you see it move toward the next reward.
  const bar = el.querySelector('.isl-track i');
  if (bar) setTimeout(() => { bar.style.width = `${progress.to}%`; }, still ? 0 : 380);

  let timer = 0, gone = false;
  const kill = (now = false) => {
    if (gone) return; gone = true; clearTimeout(timer);
    if (cur?.el === el) cur = null;
    if (now || still) { el.remove(); return; }
    el.animate([{ transform: 'translateX(-50%) scale(1)', opacity: 1 }, { transform: 'translateX(-50%) scale(.4, .5)', opacity: 0 }], { duration: 240, easing: 'cubic-bezier(.4,0,1,1)' }).onfinish = () => el.remove();
  };
  const arm = t => { clearTimeout(timer); timer = setTimeout(() => kill(), t); };
  el.addEventListener('pointerenter', () => clearTimeout(timer));
  el.addEventListener('pointerleave', () => arm(1600));
  el.addEventListener('click', e => { if (!e.target.closest('.isl-act')) kill(); else setTimeout(() => kill(), 50); });
  arm(ms);
  cur = { el, kill };
  return cur;
}
