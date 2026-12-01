// Runs Python for the lesson code editor, in the browser, with Pyodide. Nothing is sent to a server.
// run:  the page sends the project's files, this writes them to a fresh folder, runs the main file and sends the files back
//       (so a program that saves todo.json or moves files keeps its changes).
// test: each test gets a fresh folder (your .py files plus the test's files), set input lines and arguments, then a check.
//       Results come back one by one, so the page can stop a test that never ends.
// input() in a run: where the browser supports JS Promise Integration (Chrome, Edge), it waits for a line typed into the console.
// Elsewhere it reads the lines typed into the Input box before the run.
const DEFAULT_URL = 'https://cdn.jsdelivr.net/npm/pyodide@0.29.5/';
let py = null, booting = null, answer = null, lines = [];

const send = (type, data = {}) => postMessage({type, ...data});
self.labAsk = () => new Promise(r => { answer = r; send('input'); });
self.labNextLine = () => lines.length ? lines.shift() : undefined; // undefined is None in Python
self.labSend = (type, json) => send(type, JSON.parse(json));

const SETUP = `
import builtins, sys, os, io, re, json, shutil, traceback, random, js
LAB = '/home/pyodide/lab'
_INTERACTIVE = False
_TEST = None  # during a test: {'lines': [...], 'shown': [...]}

def _input(prompt=''):
    sys.stdout.write(str(prompt)); sys.stdout.flush()
    if _TEST is not None:
        if not _TEST['lines']:
            raise EOFError("input() was called again, but the test had no more answers")
        line = _TEST['lines'].pop(0)
        _TEST['shown'].append(line + '\\n')  # the transcript shows your answer; the checks only see what the program printed
    elif _INTERACTIVE:
        from pyodide.ffi import run_sync
        line = run_sync(js.labAsk())
    else:
        line = js.labNextLine()
        if line is None:
            raise EOFError('input() ran out of lines. Type more lines in the Input box above the console.')
        print(line)  # show the answer after its prompt, as a terminal would
    return str(line)
builtins.input = _input

def _write_files(files):
    os.chdir('/home/pyodide')  # can't delete the folder you're in
    if os.path.isdir(LAB): shutil.rmtree(LAB)
    os.makedirs(LAB)
    for name, text in files.items():
        path = os.path.join(LAB, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f: f.write(text)
    os.chdir(LAB)

def _prep(files_json): _write_files(json.loads(files_json))

def _exec(path, argv):
    """Run one file as __main__. Returns (exit_code, last traceback line or None). Prints the traceback to stderr."""
    os.chdir(LAB)
    if LAB not in sys.path: sys.path.insert(0, LAB)
    for name, m in list(sys.modules.items()):  # your own modules are imported fresh each run
        if (getattr(m, '__file__', None) or '').startswith(LAB + '/'): del sys.modules[name]
    sys.argv = [path] + list(argv)
    g = {'__name__': '__main__', '__file__': path, '__builtins__': builtins}
    try:
        with open(path, encoding='utf-8') as f: src = f.read()
        exec(compile(src, path, 'exec'), g)
        return 0, None
    except SystemExit as e:
        if e.code not in (None, 0) and not isinstance(e.code, int): print(e.code, file=sys.stderr)
        elif e.code not in (None, 0): print(f'Exited with code {e.code}', file=sys.stderr)
        return (e.code if isinstance(e.code, int) else (0 if e.code is None else 1)), None
    except BaseException as e:
        te = traceback.TracebackException(type(e), e, e.__traceback__.tb_next)  # hide this runner's frames
        te.stack = traceback.StackSummary.from_list([f for f in te.stack if f.filename != '<exec>'])
        print(''.join(te.format()), end='', file=sys.stderr)
        return 1, ''.join(te.format_exception_only()).strip().splitlines()[-1]
    finally:
        try: sys.stdout.flush(); sys.stderr.flush()
        except Exception: pass

def _run(path, argv, interactive):
    global _INTERACTIVE
    _INTERACTIVE = bool(interactive)
    _exec(path, argv)

def _collect_dict():
    out = {}
    for root, dirs, names in os.walk(LAB):
        dirs[:] = sorted(d for d in dirs if d != '__pycache__')
        for n in sorted(names):
            p = os.path.join(root, n)
            if os.path.getsize(p) > 200_000: continue
            try:
                with open(p, encoding='utf-8') as f: out[os.path.relpath(p, LAB)] = f.read()
            except (UnicodeDecodeError, OSError):
                pass
    return out

def _collect(): return json.dumps(_collect_dict())

class _Tee(io.TextIOBase):
    def __init__(self, *bufs): self.bufs = bufs
    def writable(self): return True
    def write(self, s):
        for b in self.bufs: b.append(s)
        return len(s)

class _Fail(Exception): pass

def _one(user_files, main, t):
    global _TEST
    files = {k: v for k, v in user_files.items() if k.endswith('.py')}
    files.update(t.get('files') or {})
    _write_files(files)
    keep_random, keep_out, keep_err = dict(vars(random)), sys.stdout, sys.stderr
    T = {'__builtins__': builtins}
    outs, shown, errs, crashed, error, exit_code, asked = [], [], [], False, '', 0, 0
    try:
        if t.get('setup'): exec(t['setup'], T)
        for r in t.get('runs') or [{}]:
            o, e, sh = [], [], []
            left = list(r.get('stdin') or [])
            _TEST = {'lines': left, 'shown': sh}
            sys.stdout, sys.stderr = _Tee(o, sh), _Tee(e, sh)
            try:
                sh.append('$ python ' + ' '.join([main] + list(r.get('argv') or [])) + '\\n')
                exit_code, exc = _exec(main, r.get('argv') or [])
            finally:
                sys.stdout, sys.stderr, _TEST = keep_out, keep_err, None
            asked = len(r.get('stdin') or []) - len(left)  # how many answers the program read
            outs.append(''.join(o)); errs.append(''.join(e)); shown.append(''.join(sh))
            if exc: crashed, error = True, exc; break
    except BaseException as x:
        crashed, error = True, f'The test could not start: {x!r}'
    finally:
        sys.stdout, sys.stderr, _TEST = keep_out, keep_err, None
        for k in list(vars(random)):
            if k not in keep_random: delattr(random, k)
        for k, v in keep_random.items(): setattr(random, k, v)
    out = outs[-1] if outs else ''
    word = lambda w: re.compile(r'(?<!\\w)' + re.escape(w) + r'(?!\\w)', re.I)
    def expect(cond, msg):
        if not cond: raise _Fail(msg)
    def no_crash():
        if crashed and 'no more answers' in error:
            raise _Fail("It kept asking for input after the test's last answer. It should have stopped by then.")
        if crashed: raise _Fail(f'It crashed: {error}')
    ns = dict(T, out=out, outs=outs, err=''.join(errs), files=_collect_dict(), crashed=crashed, error=error, exit_code=exit_code, asked=asked,
              json=json, re=re, expect=expect, no_crash=no_crash,
              line_with=lambda w: next((l for l in out.splitlines() if word(w).search(l)), ''),
              last_line_with=lambda w: next((l for l in reversed(out.splitlines()) if word(w).search(l)), ''),
              nums=lambda l: [int(x) for x in re.findall(r'(?<![\\d.])\\d+(?![\\d.])', l or '')],
              shows=lambda w: bool(word(w).search(out)),
              pos=lambda w: (lambda m: m.start() if m else -1)(word(w).search(out)))
    ok, msg = True, ''
    try:
        exec(t.get('check') or 'no_crash()', ns)
    except _Fail as f:
        ok, msg = False, str(f)
    except Exception as x:
        ok, msg = False, f'The check could not finish: {type(x).__name__}: {x}'
    transcript = ''.join(shown)
    return {'ok': ok, 'msg': msg, 'shown': transcript[-4000:]}

def _test(files_json, main, tests_json):
    user = json.loads(files_json)
    for i, t in enumerate(json.loads(tests_json)):
        js.labSend('test-start', json.dumps({'i': i}))
        r = _one(user, main, t); r['i'] = i
        js.labSend('test-result', json.dumps(r))
`;

function boot(url) {
  if (booting) return booting;
  booting = (async () => {
    send('status', {state: 'loading'});
    importScripts(url + 'pyodide.js');
    py = await self.loadPyodide({indexURL: url});
    const stream = err => { const dec = new TextDecoder(); return {isatty: true, write: b => { send('out', {text: dec.decode(b, {stream: true}), err}); return b.length; }}; };
    py.setStdout(stream(false)); py.setStderr(stream(true));
    py.runPython(SETUP);
    send('status', {state: 'ready'});
  })();
  booting.catch(() => { booting = null; });
  return booting;
}

onmessage = async e => {
  const m = e.data;
  if (m.type === 'input') { const r = answer; answer = null; if (r) r(String(m.value)); return; }
  try {
    await boot(m.url || DEFAULT_URL);
  } catch (err) {
    return send('fail', {message: 'Python couldn’t load. Check your internet connection: the first run downloads Python (about 10 MB).'});
  }
  if (m.type === 'test') {
    try { py.globals.get('_test')(JSON.stringify(m.files), m.file, JSON.stringify(m.tests)); }
    catch (err) { send('out', {text: String(err && err.message || err) + '\n', err: true}); }
    return send('tests-done');
  }
  if (m.type !== 'run') return;
  const ua = navigator.userAgent, webkit = /Safari\//.test(ua) && !/Chrome\/|Chromium\/|Edg\//.test(ua); // same rule as the page
  const interactive = typeof WebAssembly.Suspending === 'function' && !webkit;
  lines = interactive ? [] : String(m.stdin || '').split('\n');
  if (lines.length && lines[lines.length - 1] === '') lines.pop();
  try {
    py.globals.get('_prep')(JSON.stringify(m.files));
    const run = py.globals.get('_run');
    if (interactive) await run.callPromising(m.file, m.argv || [], true);
    else run(m.file, m.argv || [], false);
    send('done', {files: JSON.parse(py.globals.get('_collect')())});
  } catch (err) {
    send('out', {text: String(err && err.message || err) + '\n', err: true});
    send('done', {files: null});
  }
};
