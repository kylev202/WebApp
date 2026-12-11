import { topbar } from './common.js';
import { icon } from '../ui.js';

// First run: three ways in, plus a demo. The fastest way in comes first.
export function hello() {
  return `${topbar('Let’s get you set up.')}
  <div class="hello">
    <section class="card dark">
      <h2>Everything sorted. <span class="soft">You just do the study.</span></h2>
      <div>
        <p class="muted" style="max-width:46ch;font-size:16px;margin-bottom:18px">Lock in pulls your units and deadlines in, works out when you're free around classes and shifts, books the study time, and pays you in rewards for finishing it.</p>
        <div class="now-actions"><button class="btn lime" data-act="loop">${icon('download')} Bring in my Loop data<span class="arrow">${icon('arrow', 's')}</span></button>
        <button class="btn ghost" data-act="demo">Try a demo semester</button></div>
        <p class="muted" style="font-size:13px;margin-top:12px" data-loop-status></p>
      </div>
    </section>
    <section class="card pad-l">
      <div class="way"><div class="n">1</div><div><div class="t">From Loop</div><p>Units, assessments, classes, shifts and your relay settings, copied from Loop on this device in one tap.</p><button class="btn sm" data-act="loop">${icon('download')} Import from Loop</button></div></div>
      <div class="way"><div class="n">2</div><div><div class="t">From Canvas</div><p>Every unit, due date, weight and mark, through the relay you already set up for Loop.</p><a class="btn sm ghost" href="#/settings">${icon('link')} Connect Canvas</a></div></div>
      <div class="way"><div class="n">3</div><div><div class="t">From Claude</div><p>Your weekly routine writes notes per unit, assigns tasks and leaves you a brief.</p><button class="btn sm ghost" data-act="feed">${icon('refresh')} Check for Claude’s feed</button></div></div>
      <div class="way"><div class="n">4</div><div><div class="t">By hand</div><p>Add a unit, then its assessments and weekly classes.</p><button class="btn sm ghost" data-act="add-unit">${icon('plus')} Add a unit</button></div></div>
    </section>
  </div>`;
}
