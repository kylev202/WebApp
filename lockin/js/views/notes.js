import { db } from '../store.js';
import { esc } from '../util.js';
import { unitColor, units } from '../model.js';
import { icon } from '../ui.js';
import { md } from '../md.js';
import { topbar, cardHead, empty } from './common.js';

// Notes are markdown files the Claude routine writes under notes/<UNIT>/,
// listed in notes/index.json. The list is cached with the feed; the file is fetched when opened.
const cache = new Map();

export function notes(path = null) {
  const list = db.feed.notes ?? [];
  if (!list.length) {
    return `${topbar('Notes')}<section class="card pad-l">${empty('No notes yet', 'Claude’s weekly routine reads your lesson files and unit resources and writes structured notes for each unit into this folder. Once it has run, tap refresh.', `<button class="btn sm" data-act="feed">${icon('refresh')} Check now</button>`)}</section>`;
  }
  const sel = path ?? list[0].path;
  const byUnit = new Map();
  list.forEach(n => { const k = String(n.unit || 'General').toUpperCase(); if (!byUnit.has(k)) byUnit.set(k, []); byUnit.get(k).push(n); });
  const nav = [...byUnit].map(([code, ns]) => {
    const u = units().find(x => x.code === code);
    return `<div style="margin-bottom:10px"><span class="label" style="padding:4px 12px">${u ? `<span class="dot" style="--c:${unitColor(u)}"></span>` : ''}${esc(code)}</span>
      ${ns.map(n => `<a class="note-link" href="#/notes/${encodeURIComponent(n.path)}" ${n.path === sel ? 'aria-current="true"' : ''} style="text-decoration:none">${esc(n.title)}${n.updated ? `<small>${esc(n.updated)}</small>` : ''}</a>`).join('')}</div>`;
  }).join('');
  const body = cache.has(sel) ? cache.get(sel) : null;
  if (!body) load(sel);
  return `${topbar('Notes', { soft: `${list.length} from Claude`, actions: `<button class="icon-btn" data-act="feed" aria-label="Refresh notes">${icon('refresh')}</button>` })}
  <div class="notes-layout">
    <nav class="card note-nav" aria-label="Notes">${nav}</nav>
    <article class="card pad-l"><div class="prose" data-note>${body ?? '<p class="muted">Loading…</p>'}</div></article>
  </div>`;
}

async function load(path) {
  if (!/^[\w./ -]+\.md$/i.test(path) || path.includes('..')) { cache.set(path, '<p>That note path isn’t allowed.</p>'); return; }
  try {
    const res = await fetch(`notes/${path}?t=${Date.now()}`, { cache: 'no-store' });
    if (!res.ok) throw new Error(res.status);
    cache.set(path, md(await res.text()));
  } catch {
    cache.set(path, '<p>Couldn’t load this note. Check your connection, then refresh.</p>');
  }
  const el = document.querySelector('[data-note]');
  if (el && decodeURIComponent(location.hash.split('/').slice(2).join('/') || '') === path) el.innerHTML = cache.get(path);
  else if (el && !location.hash.split('/')[2]) el.innerHTML = cache.get(path);
}
export const clearNoteCache = () => cache.clear();
