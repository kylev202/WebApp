// Game feel, adapted from unslop's components/effects/juice.html (MIT, Kyle's library):
// WebAudio sound variants (off until you turn them on), haptics where the browser has
// them, the hold-to-complete windup with cancel and payoff, rays, XP floats, number rolls.
import { db } from './store.js';
import { reduceMotion } from './util.js';

const rnd = (v, p) => v * (1 + (Math.random() * 2 - 1) * p);

export const Sfx = (() => {
  let ctx = null;
  const on = () => !!db.settings.sound;
  const C = () => { if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); return ctx; };
  const noise = (c, len) => { const b = c.createBuffer(1, Math.floor(c.sampleRate * len), c.sampleRate), d = b.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / d.length, 4); return b; };
  const env = (c, t, peak, a, dcy) => { const g = c.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(peak, t + a); g.gain.exponentialRampToValueAtTime(0.0001, t + a + dcy); return g; };
  function tick({ hz = 2400, body = 900, gain = 0.1 } = {}) {
    if (!on()) return; const c = C(), t = c.currentTime + Math.random() * 0.005;
    const n = c.createBufferSource(); n.buffer = noise(c, 0.02); const f = c.createBiquadFilter(); f.type = 'bandpass'; f.frequency.value = rnd(hz, 0.15); f.Q.value = 2; n.connect(f).connect(env(c, t, rnd(gain, 0.25), 0.001, 0.03)).connect(c.destination); n.start(t);
    const o = c.createOscillator(); o.type = 'sine'; o.frequency.setValueAtTime(rnd(body, 0.06), t); o.connect(env(c, t, rnd(gain * 0.5, 0.25), 0.001, 0.025)).connect(c.destination); o.start(t); o.stop(t + 0.06);
  }
  function note(hz, { gain = 0.14, len = 0.42 } = {}) {
    if (!on()) return; const c = C(), t = c.currentTime + Math.random() * 0.004, f = rnd(hz, 0.004);
    [[1, 'triangle', 1], [2, 'sine', 0.35], [3.01, 'sine', 0.12]].forEach(([m, type, g]) => { const o = c.createOscillator(); o.type = type; o.frequency.value = f * m; o.connect(env(c, t, rnd(gain * g, 0.15), 0.004, rnd(len, 0.15) / m)).connect(c.destination); o.start(t); o.stop(t + len + 0.2); });
  }
  function swell() {
    if (!on()) return { to() {}, stop() {} };
    const c = C(), t = c.currentTime, o = c.createOscillator(), o2 = c.createOscillator(), lp = c.createBiquadFilter(), g = c.createGain();
    o.type = 'sawtooth'; o2.type = 'sine'; lp.type = 'lowpass'; lp.Q.value = 6; g.gain.setValueAtTime(0.0001, t);
    o.connect(lp); o2.connect(lp); lp.connect(g).connect(c.destination); o.start(t); o2.start(t);
    return {
      to(p) { const now = c.currentTime, f = 140 + 360 * p * p; o.frequency.setTargetAtTime(f, now, 0.03); o2.frequency.setTargetAtTime(f * 2, now, 0.03); lp.frequency.setTargetAtTime(300 + 2400 * p, now, 0.03); g.gain.setTargetAtTime(0.02 + 0.08 * p, now, 0.03); },
      stop(fall) { const now = c.currentTime; if (fall) { o.frequency.setTargetAtTime(80, now, 0.06); lp.frequency.setTargetAtTime(200, now, 0.06); } g.gain.setTargetAtTime(0.0001, now, fall ? 0.07 : 0.015); o.stop(now + 0.4); o2.stop(now + 0.4); },
    };
  }
  // Rising notes as the day's list empties: each completion climbs the scale.
  const SCALE = [523, 587, 659, 784, 880, 1047, 1175, 1319];
  function thunk(step = 0) {
    if (!on()) return; const c = C(), t = c.currentTime;
    const o = c.createOscillator(); o.type = 'sine'; o.frequency.setValueAtTime(rnd(190, 0.05), t); o.frequency.exponentialRampToValueAtTime(52, t + 0.22); o.connect(env(c, t, 0.3, 0.004, 0.28)).connect(c.destination); o.start(t); o.stop(t + 0.35);
    const n = c.createBufferSource(); n.buffer = noise(c, 0.08); const lp = c.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = rnd(1400, 0.2); n.connect(lp).connect(env(c, t, 0.22, 0.002, 0.09)).connect(c.destination); n.start(t);
    const a = SCALE[step % SCALE.length], b = SCALE[(step + 2) % SCALE.length] * (step + 2 >= SCALE.length ? 2 : 1);
    setTimeout(() => note(a, { gain: 0.09 }), 70); setTimeout(() => note(b, { gain: 0.09 }), 130);
  }
  function fanfare() { if (!on()) return; [523, 659, 784, 1047].forEach((f, i) => setTimeout(() => note(f, { gain: 0.11, len: 0.6 }), i * 90)); }
  function whir(p) { tick({ hz: 1800 + p * 1600, body: 500 + p * 500, gain: 0.07 }); }
  return { tick, note, swell, thunk, fanfare, whir, prime() { if (on()) C(); } };
})();

export const Hap = {
  get ok() { return 'vibrate' in navigator; },
  buzz(p) { if (db.settings.haptics && this.ok) try { navigator.vibrate(p); } catch {} },
};

// ---------- hold to complete ----------
// <button class="check" data-hold="id"> with ring, core, tick and rays inside.
export const checkMarkup = (id, on = false, extra = '', label = 'Hold to complete') => `
  <button class="check ${on ? 'on' : ''} ${extra}" data-hold="${id}" aria-pressed="${on}" aria-label="${on ? 'Completed. Tap to undo' : label}">
    <svg class="ring" viewBox="0 0 36 36" aria-hidden="true"><circle class="bgc" cx="18" cy="18" r="15.9" pathLength="100"/><circle class="fgc" cx="18" cy="18" r="15.9" pathLength="100"/></svg>
    <span class="core"></span>
    <svg class="tick" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>
    <span class="rays" aria-hidden="true">${'<i></i>'.repeat(10)}</span>
  </button>`;

const HOLD_MS = 620;
let hinted = 0;
export function bindHolds(root, { onComplete, onUndo, onHint }) {
  root.querySelectorAll('[data-hold]').forEach(el => {
    if (el._bound) return; el._bound = true;
    const fg = el.querySelector('.fgc'), core = el.querySelector('.core');
    let p = 0, dir = 0, last = 0, raf = 0, snd = null, t0 = 0, done = el.classList.contains('on');
    const render = () => { const e = p * p * (3 - 2 * p); fg.style.strokeDashoffset = 100 * (1 - p); if (!done) core.style.transform = `scale(${0.15 + 0.55 * e})`; if (p === 0 && !done) core.style.transform = 'scale(0)'; };
    const loop = now => {
      const dt = Math.min(50, now - (last || now)); last = now;
      p = Math.max(0, Math.min(1, p + dir * dt / (dir > 0 ? HOLD_MS : 200)));
      snd && snd.to(p);
      render();
      if (p >= 1 && dir > 0) { raf = 0; return complete(); }
      if (p <= 0 && dir < 0) { dir = 0; raf = 0; render(); return; }
      raf = requestAnimationFrame(loop);
    };
    const start = () => {
      if (done) return;
      if (reduceMotion()) { p = 1; complete(); return; }
      dir = 1; last = 0; t0 = performance.now(); snd = Sfx.swell(); Hap.buzz(4);
      if (!raf) raf = requestAnimationFrame(loop);
    };
    const release = () => {
      if (dir <= 0 || done) return;
      dir = -1; snd && snd.stop(true); snd = null;
      if (performance.now() - t0 < 220 && hinted < 3) { hinted++; onHint?.(el); }
      if (!raf) raf = requestAnimationFrame(loop);
    };
    function complete() {
      dir = 0; done = true; el._ct = performance.now(); snd && snd.stop(false); snd = null;
      el.classList.add('on'); el.setAttribute('aria-pressed', 'true'); el.setAttribute('aria-label', 'Completed. Tap to undo');
      core.style.transform = '';
      fg.style.strokeDashoffset = 0;
      payoff(el);
      onComplete?.(el.dataset.hold, el);
    }
    el.addEventListener('pointerdown', e => {
      if (e.button !== 0) return;
      if (done) return;
      e.preventDefault(); el.setPointerCapture?.(e.pointerId); start();
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(t => el.addEventListener(t, release));
    el.addEventListener('click', e => {
      e.stopPropagation();
      if (performance.now() - (el._ct || 0) < 600) return;
      if (done && e.detail <= 1) { done = false; p = 0; el.classList.remove('on'); el.setAttribute('aria-pressed', 'false'); el.setAttribute('aria-label', 'Hold to complete'); render(); Sfx.tick({ hz: 1200, body: 300 }); onUndo?.(el.dataset.hold, el); }
    });
    el.addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); if (done) { el.click(); return; } start(); } });
    el.addEventListener('keyup', e => { if (e.key === ' ' || e.key === 'Enter') release(); });
    el.addEventListener('contextmenu', e => e.preventDefault());
  });
}

export function payoff(el, step = 0) {
  Hap.buzz([14, 40, 28]);
  if (reduceMotion()) return;
  const rays = [...el.querySelectorAll('.rays i')];
  const n = rays.length || 1;
  rays.forEach((r, i) => {
    const a = (360 / n) * i;
    r.animate([
      { opacity: 1, transform: `rotate(${a}deg) translateY(-12px) scaleY(.3)` },
      { opacity: 1, transform: `rotate(${a}deg) translateY(-26px) scaleY(1)`, offset: 0.35 },
      { opacity: 0, transform: `rotate(${a}deg) translateY(-40px) scaleY(.3)` },
    ], { duration: 520, easing: 'cubic-bezier(.2,.8,.3,1)' });
  });
  el.querySelector('.core')?.animate([{ transform: 'scale(.4) rotate(-40deg)' }, { transform: 'scale(1.18)' }, { transform: 'scale(1)' }], { duration: 420, easing: 'cubic-bezier(.3,.7,.3,1)' });
  const card = el.closest('.card, .row');
  card?.animate([{ transform: 'translate(0,0)' }, { transform: 'translate(2px,-1px)' }, { transform: 'translate(-2px,1px)' }, { transform: 'translate(0,0)' }], { duration: 120 });
}

export function xpFloat(el, text) {
  const r = el.getBoundingClientRect();
  const f = document.createElement('div');
  f.className = 'xp-float'; f.textContent = text; f.setAttribute('aria-hidden', 'true');
  f.style.left = `${r.left + r.width / 2}px`; f.style.top = `${r.top}px`;
  document.body.appendChild(f);
  if (reduceMotion()) { setTimeout(() => f.remove(), 700); return; }
  f.animate([
    { transform: 'translate(-50%, 0) scale(.6)', opacity: 0 },
    { transform: 'translate(-50%, -26px) scale(1.1)', opacity: 1, offset: 0.25 },
    { transform: 'translate(-50%, -64px) scale(1)', opacity: 0 },
  ], { duration: 1100, easing: 'cubic-bezier(.2,.8,.3,1)' }).onfinish = () => f.remove();
}

// Roll a number from old to new text (odometer feel, used for XP and keys).
export function roll(el, next) {
  const txt = String(next);
  if (!el || el.textContent === txt) return;
  if (reduceMotion()) { el.textContent = txt; return; }
  const up = Number(txt) >= Number(el.textContent);
  el.animate([{ transform: 'none', opacity: 1 }, { transform: `translateY(${up ? -40 : 40}%)`, opacity: 0 }], { duration: 140, easing: 'cubic-bezier(.4,0,1,1)' }).onfinish = () => {
    el.textContent = txt;
    el.animate([{ transform: `translateY(${up ? 50 : -50}%)`, opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 260, easing: 'cubic-bezier(.2,.9,.3,1.2)' });
  };
}

// Spring helper for things that travel (the tab pill). Sub-stepped so 60/120Hz match.
export function spring(onFrame, { k = 420, c = 24 } = {}) {
  let x = null, v = 0, target = 0, raf = 0, last = 0;
  const loop = now => {
    const dt = Math.min(0.05, (now - (last || now)) / 1000) || 1 / 60; last = now;
    const steps = Math.ceil(dt / (1 / 240));
    for (let i = 0; i < steps; i++) { const h = dt / steps; const a = -k * (x - target) - c * v; v += a * h; x += v * h; }
    onFrame(x, v);
    if (Math.abs(x - target) < 0.2 && Math.abs(v) < 2) { x = target; v = 0; onFrame(x, 0); raf = 0; last = 0; return; }
    raf = requestAnimationFrame(loop);
  };
  return {
    set(to, jump = false) {
      target = to;
      if (x == null || jump || reduceMotion()) { x = to; v = 0; onFrame(x, 0); return; }
      if (!raf) raf = requestAnimationFrame(loop);
    },
  };
}
