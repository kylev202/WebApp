import { db } from '../store.js';
import { esc } from '../util.js';
import { icon } from '../ui.js';
import { topbar, sectionHead, cardHead } from './common.js';

const tog = (key, on, label, desc) => `<div class="switch"><div><div class="t" id="l-${key}">${label}</div><div class="d">${desc}</div></div><button class="toggle" role="switch" aria-checked="${!!on}" aria-labelledby="l-${key}" data-toggle="${key}"></button></div>`;
const seg = (key, opts, val) => `<div class="seg" role="group" data-setting="${key}">${opts.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${String(v) === String(val)}">${l}</button>`).join('')}</div>`;
const ago = ts => (ts ? new Date(ts).toLocaleString('en-AU', { weekday: 'short', hour: 'numeric', minute: '2-digit' }) : 'never');

export function settings() {
  const s = db.settings, b = s.gpa.bands;
  const repo = 'https://github.com/kylev202/WebApp/blob/main/lockin/claude/ROUTINE.md';
  return `${topbar('Settings')}
  <div class="bento">
    <div class="span-6 flex-m stack">
      <section class="card pad-l">${cardHead('You')}
        <label class="field"><span>Your first name</span><input class="input" data-set="name" value="${esc(s.name)}" placeholder="For the greeting" autocomplete="given-name"></label>
        <div class="field"><span>Theme</span>${seg('theme', [['auto', 'Match device'], ['light', 'Light'], ['dark', 'Dark']], s.theme)}</div>
        ${tog('sound', s.sound, 'Sound', 'Clicks, the windup and the payoff. Off until you turn it on.')}
        ${tog('haptics', s.haptics, 'Vibration', 'On Android phones. iPhones don’t allow it in the browser.')}
        ${tog('notify', s.notify, 'Reminders while the app is open', 'A heads-up 10 minutes before a session and for deadlines in the next 2 days.')}
        <p class="muted" style="font-size:13px;margin-top:10px">For reminders when the app is closed, add your plan to your phone’s calendar: Data → Add to my calendar.</p>
      </section>
      <section class="card pad-l">${cardHead('Rewards')}
        <div class="field"><span>Tasks to clear each day for a key</span>${seg('quota', [[0, 'All of them'], [1, '1'], [2, '2'], [3, '3'], [4, '4']], s.quota)}<span class="hint">“All of them” means every task on today’s list, at least one.</span></div>
      </section>
      <section class="card pad-l">${cardHead('Grades')}
        <div class="field"><span>GPA scale</span>${seg('scale', [[4, '4-point'], [7, '7-point']], s.gpa.scale)}</div>
        <div class="grid2"><label class="field"><span>GPA goal</span><input class="input" data-set="gpa.goal" inputmode="decimal" value="${s.gpa.goal}"></label><span></span></div>
        <div class="grid2" style="grid-template-columns:repeat(4,1fr)">${['HD', 'D', 'C', 'P'].map(k => `<label class="field"><span>${k} from</span><input class="input" data-set="gpa.bands.${k}" inputmode="decimal" value="${b[k]}"></label>`).join('')}</div>
        <span class="hint muted" style="font-size:12.5px">Swinburne: HD 80, D 70, C 60, P 50 on a 4-point scale.</span>
      </section>
    </div>
    <div class="span-6 flex-m stack">
      <section class="card pad-l">${cardHead('Loop')}
        <p class="muted" style="margin-bottom:12px">Copies units, assessments, weekly classes, recent shifts, and your relay and Canvas settings from Loop on this device. Safe to run again: nothing is duplicated.</p>
        <button class="btn" data-act="loop">${icon('download')} Import from Loop</button>
      </section>
      <section class="card pad-l">${cardHead('Canvas', `<span class="tag ${s.canvas.lastSync ? 'good' : ''}">${s.canvas.lastSync ? `Synced ${ago(s.canvas.lastSync)}` : 'Not synced'}</span>`)}
        <p class="muted" style="margin-bottom:12px">Canvas blocks websites from calling it directly, so requests go through the small relay you own (the same one Loop uses: <a href="https://github.com/kylev202/WebApp/blob/main/loops/relay/README.md" target="_blank" rel="noopener">set-up guide</a>). Your Canvas token stays on this device.</p>
        <form data-form="canvas">
          <label class="field"><span>Relay address</span><input class="input" name="relayUrl" value="${esc(s.relay.url)}" placeholder="loop-relay.you.workers.dev" inputmode="url" autocomplete="off"></label>
          <label class="field"><span>Relay token</span><input class="input" name="relayToken" type="password" value="${esc(s.relay.token)}" autocomplete="off"></label>
          <label class="field"><span>Canvas address</span><input class="input" name="domain" value="${esc(s.canvas.domain)}" placeholder="swinburne.instructure.com" inputmode="url" autocomplete="off"></label>
          <label class="field"><span>Canvas access token</span><input class="input" name="token" type="password" value="${esc(s.canvas.token)}" autocomplete="off"><span class="hint">Canvas → Account → Settings → New access token.</span></label>
          <p class="err" data-canvas-msg role="status"></p>
          <div class="sheet-actions"><button class="btn lime" type="submit">${icon('refresh')} Save and sync</button><button class="btn ghost" type="button" data-act="test-relay">Test relay</button></div>
        </form>
      </section>
      <section class="card pad-l">${cardHead('Claude, study manager', `<span class="tag ${db.feed.generatedAt ? 'good' : ''}">${db.feed.generatedAt ? `Feed ${ago(Date.parse(db.feed.generatedAt))}` : 'No feed yet'}</span>`)}
        <p class="muted" style="margin-bottom:12px">A weekly Claude routine reads <a href="${repo}" target="_blank" rel="noopener">lockin/claude/ROUTINE.md</a>, pulls your lesson files and unit resources from Canvas, writes notes per unit, and publishes this week’s tasks and a brief. Lock in picks it up on open.</p>
        <label class="field"><span>Feed passphrase</span><input class="input" type="password" data-set="feedPass" value="${esc(s.feedPass)}" autocomplete="off"><span class="hint">Only needed if the routine seals the feed (so marks and deadlines aren’t public on GitHub Pages).</span></label>
        <button class="btn ghost" data-act="feed">${icon('refresh')} Fetch Claude’s latest now</button>
      </section>
      <section class="card pad-l">${cardHead('Data')}
        <div class="sheet-actions" style="padding-top:0">
          <button class="btn soft" data-act="ics">${icon('calendar')} Add to my calendar (.ics)</button>
          <button class="btn soft" data-act="export">${icon('download')} Back up</button>
          <label class="btn soft" style="cursor:pointer">${icon('upload')} Restore<input type="file" accept="application/json" data-act="import" class="vh"></label>
        </div>
        <div class="sheet-actions">
          ${s.demo ? `<button class="btn danger" data-act="clear-demo">${icon('trash')} Clear the demo semester</button>` : `<button class="btn ghost" data-act="demo">Load a demo semester</button>`}
          <button class="btn danger" data-act="reset">${icon('trash')} Erase everything</button>
        </div>
        <p class="muted" style="font-size:13px;margin-top:10px">Everything is stored in this browser only. Back up before switching devices; tokens are left out of backups.</p>
      </section>
    </div>
  </div>`;
}
