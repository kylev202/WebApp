import { db } from '../store.js';
import { esc, plural } from '../util.js';
import { level, rank, streak, quota } from '../model.js';
import { RARITY, wheelItems, wheelSvg } from '../rewards.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, cardHead, empty } from './common.js';

export function rewardsView() {
  const k = db.rewards.keys, lv = level(), s = streak(), q = quota();
  const items = wheelItems();
  return `${topbar('Rewards', { soft: k ? `${plural(k, 'key')} to spend.` : 'Earn a key today.' })}
  <div class="stats4">
    <div class="stat"><span class="label">Keys</span><div class="keys"><div class="key-icon">${icon('key', 'l')}</div><div class="mid num" data-roll="keys2">${k}</div></div><div class="foot">One opens the chest or spins the wheel</div></div>
    <div class="stat"><span class="label">Level</span><div class="mid">${lv.lv}<small>${esc(rank(lv.lv))}</small></div><div class="track" style="margin-top:10px"><i style="width:${lv.pct}%;--c:var(--ink)"></i></div></div>
    <div class="stat"><span class="label">Streak</span><div class="mid">${s}<small>${s === 1 ? 'day' : 'days'}</small></div><div class="foot">${7 - (s % 7)} more for a bonus key${s >= 7 ? ' · chests skip common' : ''}</div></div>
    <div class="stat"><span class="label">Today</span><div class="mid">${q.done}<small>/ ${q.want}</small></div><div class="foot">${q.earned ? 'Key already earned' : q.met ? 'Quota cleared' : `${q.want - q.done} to go for a key`}</div></div>
  </div>
  ${sectionHead('Spend a key', 'Pick your thrill')}
  <div class="reward-stage">
    <section class="card pad-l">${cardHead('Mystery chest', `<span class="tag">Rarity-based</span>`)}
      <div class="chest-box"><button class="chest" data-act="chest" ${k ? '' : 'disabled'} aria-label="${k ? 'Open the chest with a key' : 'Earn a key to open the chest'}"><span class="lid"></span><span class="base"></span><span class="glow"></span></button><div class="prize" data-prize="chest" role="dialog" aria-live="polite"></div></div>
      <button class="btn lime block" data-act="chest" ${k ? '' : 'disabled'}>${icon('key')} ${k ? 'Use a key to open' : 'No keys yet'}</button>
      <p class="muted" style="font-size:13px;margin-top:10px">Odds: common ${RARITY.common.w}%, rare ${RARITY.rare.w}%, epic ${RARITY.epic.w}%, legendary ${RARITY.legendary.w}%.</p></section>
    <section class="card pad-l">${cardHead('The wheel', `<span class="tag">Every slice equal</span>`)}
      ${items.length >= 2 ? `<div class="wheel-box" data-wheel>
        <svg class="pointer" viewBox="0 0 34 42" aria-hidden="true"><path d="M17 40 3 10a14 14 0 1 1 28 0z" fill="var(--accent)" stroke="var(--ink)" stroke-width="2.5"/><circle cx="17" cy="13" r="4.5" fill="var(--ink)"/></svg>
        ${wheelSvg(items)}<button class="hub" data-act="spin" ${k ? '' : 'disabled'} aria-label="${k ? 'Spin the wheel with a key' : 'Earn a key to spin'}">SPIN</button>
        <div class="prize" data-prize="wheel" role="dialog" aria-live="polite"></div></div>` : empty('Add at least two rewards', 'The wheel needs something to land on.')}
      <button class="btn block" data-act="spin" ${k && items.length >= 2 ? '' : 'disabled'}>${icon('wheel')} ${k ? 'Use a key to spin' : 'No keys yet'}</button></section>
  </div>
  <div class="bento" style="margin-top:14px">
    <div class="span-7 flex-m"><section class="card pad-l">${cardHead('Your rewards list', `<span class="muted" style="font-size:13px">${db.rewards.pool.length} activities</span>`)}
      <div data-pool>${db.rewards.pool.map(p => `<div class="pool-row"><span class="tag rar-${p.rarity || 'common'}" style="background:var(--rc);color:var(--rci)">${RARITY[p.rarity || 'common'].label}</span><span class="grow">${esc(p.label)}</span><button class="icon-btn flat" data-del-reward="${p.id}" aria-label="Remove ${esc(p.label)}">${icon('x')}</button></div>`).join('')}</div>
      <form data-add-reward class="reward-form">
        <label class="field" style="margin:0"><span>Something you love doing</span><input class="input" name="label" placeholder="Play one ranked game" autocomplete="off" maxlength="60"></label>
        <label class="field" style="margin:0"><span>Rarity</span><select class="input" name="rarity">${Object.entries(RARITY).map(([v, r]) => `<option value="${v}">${r.label}</option>`).join('')}</select></label>
        <button class="btn" type="submit" style="height:46px">${icon('plus')} Add</button></form>
      <p class="muted" style="font-size:13px;margin-top:10px">Make the legendary ones genuinely exciting. The rarer the reward, the bigger the hit.</p></section></div>
    <div class="span-5 flex-m"><section class="card pad-l">${cardHead('Claimed')}
      ${db.rewards.history.length ? `<div class="list">${db.rewards.history.slice(0, 12).map(h => `<div class="row"><span class="tag rar-${h.rarity}" style="background:var(--rc);color:var(--rci)">${RARITY[h.rarity]?.label ?? ''}</span><div class="grow"><div class="t">${esc(h.label)}</div><div class="d">${h.how === 'wheel' ? 'Wheel' : 'Chest'} · ${new Date(h.at).toLocaleDateString('en-AU', { weekday: 'short', day: 'numeric', month: 'short' })}</div></div></div>`).join('')}</div>` : empty('Nothing claimed yet', 'Finish today’s list to earn your first key.')}
      </section></div>
  </div>`;
}
