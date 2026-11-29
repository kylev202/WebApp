// On-device storage for the Placement Roadmap. Nothing leaves the phone.
// The plan (months, weeks, lessons, skills, projects…) ships in data/plan.json.
// Your progress (ticks, hours, marks, notes, reports, results) is saved in this browser's localStorage
// as changes on top of the plan, so a newer plan.json still shows up on lessons you've already ticked.
// It offers the small part of a document-database API the app uses: doc(), collection(), get/set/update/delete,
// orderBy/limit/where and onSnapshot.
(() => {
  const KEY = 'roadmap-progress-v1';
  const clone = v => v === undefined ? v : JSON.parse(JSON.stringify(v));
  const rid = () => Math.random().toString(36).slice(2, 12);
  const isObj = v => v && typeof v === 'object' && !Array.isArray(v);
  const merge = (a, b) => { const o = {...a}; for (const [k, v] of Object.entries(b)) o[k] = isObj(v) && isObj(a[k]) ? merge(a[k], v) : v; return o; };

  async function open() {
    // Tests pass the plan in window.__seed ({path: {content, progress}}); the app fetches data/plan.json.
    let plan;
    if (window.__seed) { plan = {}; for (const [p, d] of Object.entries(window.__seed)) plan[p] = {...d.content, ...d.progress}; }
    else { const r = await fetch('data/plan.json', {cache: 'no-cache'}); if (!r.ok) throw new Error('plan ' + r.status); plan = await r.json(); }
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch { saved = {}; }
    for (const [p, d] of Object.entries(window.__extra || {})) saved[p] = merge(saved[p] || {}, d);

    const store = new Map(Object.entries(plan));
    for (const [p, d] of Object.entries(saved)) {
      if (d === null) store.delete(p);
      else if (d.__replace) { const {__replace, ...rest} = d; store.set(p, rest); }
      else store.set(p, merge(store.get(p) || {}, d));
    }
    const listeners = new Set();
    const notify = () => setTimeout(() => listeners.forEach(l => l()), 0);
    function persist() {
      // keep only the newest 300 activity entries so storage doesn't fill up over the year
      const acts = Object.keys(saved).filter(k => k.startsWith('activity/') && saved[k]).sort((a, b) => (saved[b].at || '').localeCompare(saved[a].at || ''));
      for (const k of acts.slice(300)) { delete saved[k]; store.delete(k); }
      try { localStorage.setItem(KEY, JSON.stringify(saved)); }
      catch { throw {code: 'quota_exceeded', message: 'storage full'}; }
    }
    const meta = {fromCache: false, hasPendingWrites: false};
    const snapDoc = path => { const d = store.get(path); return {id: path.split('/').pop(), exists: !!d, data: () => clone(d), metadata: meta}; };
    function docRef(path) {
      return {
        id: path.split('/').pop(), path,
        get: async () => snapDoc(path),
        set: async d => { saved[path] = {...clone(d), __replace: true}; store.set(path, clone(d)); persist(); notify(); },
        update: async d => {
          if (window.__failNext > 0) { window.__failNext--; throw {code: 'unavailable', message: 'simulated failure'}; }
          if (!store.has(path)) throw {code: 'invalid_argument', message: 'missing ' + path};
          saved[path] = saved[path] === null ? clone(d) : merge(saved[path] || {}, clone(d));
          store.set(path, merge(store.get(path), clone(d))); persist(); notify();
        },
        delete: async () => { saved[path] = path in plan ? null : undefined; if (saved[path] === undefined) delete saved[path]; store.delete(path); persist(); notify(); },
        onSnapshot: next => { const l = () => next(snapDoc(path)); listeners.add(l); setTimeout(l, 0); return () => listeners.delete(l); },
      };
    }
    function query(col, order = null, lim = null, filters = []) {
      const depth = col.split('/').length + 1;
      const run = () => {
        let docs = [...store.keys()].filter(p => p.startsWith(col + '/') && p.split('/').length === depth).sort().map(snapDoc);
        for (const [f, op, v] of filters) docs = docs.filter(d => { const x = d.data()[f]; return op === '==' ? x === v : op === '!=' ? x !== v : op === '<' ? x < v : op === '<=' ? x <= v : op === '>' ? x > v : op === '>=' ? x >= v : true; });
        if (order) docs.sort((a, b) => { const x = a.data()[order[0]], y = b.data()[order[0]]; return (x === y ? 0 : x === undefined ? 1 : y === undefined ? -1 : x < y ? -1 : 1) * (order[1] === 'desc' ? -1 : 1); });
        if (lim) docs = docs.slice(0, lim);
        return {docs, size: docs.length, empty: !docs.length, metadata: meta};
      };
      return {
        where: (f, op, v) => query(col, order, lim, [...filters, [f, op, v]]),
        orderBy: (f, dir = 'asc') => query(col, [f, dir], lim, filters),
        limit: n => query(col, order, n, filters),
        get: async () => run(),
        onSnapshot: next => { const l = () => next(run()); listeners.add(l); setTimeout(l, 0); return () => listeners.delete(l); },
        doc: id => docRef(`${col}/${id || rid()}`),
        add: async d => { const r = docRef(`${col}/${rid()}`); await r.set(d); return r; },
      };
    }
    window.__mock = {get: p => clone(store.get(p)), list: c => [...store.keys()].filter(k => k.startsWith(c + '/')).map(k => [k, clone(store.get(k))])};
    return {doc: docRef, collection: p => query(p)};
  }
  window.RoadmapStore = {open};
})();
