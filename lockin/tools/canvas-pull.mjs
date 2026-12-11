#!/usr/bin/env node
// Pull what the routine needs from Canvas into a local, git-ignored folder:
// courses, assignments (with weights, due dates, marks), modules and their items,
// pages, and the course files list. Lecture files are downloaded so Claude can read them.
//   CANVAS_DOMAIN=swinburne.instructure.com CANVAS_TOKEN=... node lockin/tools/canvas-pull.mjs lockin/.canvas [--no-files]
// Needs network access to the Canvas host from the routine's environment.
import { mkdirSync, writeFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const domain = process.env.CANVAS_DOMAIN, token = process.env.CANVAS_TOKEN;
const out = process.argv[2] || 'lockin/.canvas';
const maxFileMb = Number(process.env.CANVAS_MAX_FILE_MB || 25);
const skipFiles = process.argv.includes('--no-files'); // daily runs: deadlines and announcements only
if (!domain || !token) { console.error('Set CANVAS_DOMAIN and CANVAS_TOKEN'); process.exit(1); }
const H = { Authorization: `Bearer ${token}`, Accept: 'application/json', 'User-Agent': 'LockinRoutine/1' };

async function get(path) {
  let url = path.startsWith('http') ? path : `https://${domain}/api/v1/${path}`;
  const all = [];
  while (url) {
    const res = await fetch(url, { headers: H });
    if (res.status === 403 || res.status === 401) { console.warn(`  skip ${path}: ${res.status}`); return all.length ? all : null; }
    if (!res.ok) throw new Error(`${res.status} ${url}`);
    const data = await res.json();
    if (!Array.isArray(data)) return data;
    all.push(...data);
    url = (res.headers.get('link') || '').split(',').find(l => l.includes('rel="next"'))?.match(/<([^>]+)>/)?.[1] ?? null;
  }
  return all;
}
const save = (p, d) => { mkdirSync(join(p, '..'), { recursive: true }); writeFileSync(p, typeof d === 'string' ? d : JSON.stringify(d, null, 2)); };
const safe = s => String(s).replace(/[^\w.-]+/g, '_').slice(0, 120);

const courses = (await get('courses?enrollment_state=active&per_page=50&include[]=term')).filter(c => c.name && !c.access_restricted_by_date);
save(join(out, 'courses.json'), courses);
for (const c of courses) {
  const code = (String(c.course_code ?? c.name).toUpperCase().match(/[A-Z]{3,5}\d{3,5}[A-Z]?/) ?? [String(c.id)])[0];
  const dir = join(out, code);
  console.log(`${code} · ${c.name}`);
  save(join(dir, 'course.json'), c);
  const groups = await get(`courses/${c.id}/assignment_groups?include[]=assignments&include[]=submission&per_page=50`);
  if (groups) save(join(dir, 'assignment_groups.json'), groups);
  const modules = await get(`courses/${c.id}/modules?include[]=items&per_page=50`);
  if (modules) save(join(dir, 'modules.json'), modules);
  const pages = skipFiles ? null : await get(`courses/${c.id}/pages?per_page=100`);
  if (pages) {
    for (const p of pages.slice(0, 80)) {
      const full = await get(`courses/${c.id}/pages/${encodeURIComponent(p.url)}`);
      if (full?.body) save(join(dir, 'pages', `${safe(p.url)}.html`), full.body);
    }
  }
  const announcements = await get(`announcements?context_codes[]=course_${c.id}&per_page=20`);
  if (announcements) save(join(dir, 'announcements.json'), announcements);
  if (skipFiles) continue;
  const files = await get(`courses/${c.id}/files?per_page=100&sort=updated_at&order=desc`);
  if (files) {
    save(join(dir, 'files.json'), files.map(f => ({ id: f.id, name: f.display_name, size: f.size, type: f['content-type'], updated: f.updated_at, folder: f.folder_id })));
    for (const f of files.filter(f => /pdf|presentation|word|text|markdown/i.test(f['content-type'] || '') && f.size < maxFileMb * 1e6)) {
      const dest = join(dir, 'files', safe(f.display_name));
      if (existsSync(dest)) continue;
      const res = await fetch(f.url, { headers: { 'User-Agent': 'LockinRoutine/1' } });
      if (res.ok) { mkdirSync(join(dir, 'files'), { recursive: true }); writeFileSync(dest, Buffer.from(await res.arrayBuffer())); }
    }
  }
}
console.log(`done -> ${out}`);
