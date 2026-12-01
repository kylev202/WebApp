// Runs Python for the lesson code editor, in the browser, with Pyodide. Nothing is sent to a server.
// One run: the page sends the lesson's files, this writes them to a fresh folder, runs one .py file and sends the files back
// (so a program that saves todo.json or moves files keeps its changes).
// input(): where the browser supports JS Promise Integration (Chrome, Edge), it waits for a line typed into the console.
// Elsewhere it reads the lines typed into the Input box before the run.
const DEFAULT_URL = 'https://cdn.jsdelivr.net/npm/pyodide@0.29.5/';
let py = null, booting = null, answer = null, lines = [];

const send = (type, data = {}) => postMessage({type, ...data});
self.labAsk = () => new Promise(r => { answer = r; send('input'); });
self.labNextLine = () => lines.length ? lines.shift() : undefined; // undefined is None in Python

const SETUP = `
import builtins, sys, os, json, shutil, traceback, js
LAB = '/home/pyodide/lab'
def _input(prompt=''):
    sys.stdout.write(str(prompt)); sys.stdout.flush()
    if _INTERACTIVE:
        from pyodide.ffi import run_sync
        line = run_sync(js.labAsk())
    else:
        line = js.labNextLine()
        if line is None:
            raise EOFError('input() ran out of lines. Type more lines in the Input box above the console.')
        print(line)  # show the answer after its prompt, as a terminal would
    return str(line)
builtins.input = _input
_INTERACTIVE = False

def _prep(files_json):
    os.chdir('/home/pyodide')  # can't delete the folder you're in
    if os.path.isdir(LAB): shutil.rmtree(LAB)
    os.makedirs(LAB)
    for name, text in json.loads(files_json).items():
        path = os.path.join(LAB, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f: f.write(text)
    os.chdir(LAB)

def _run(path, argv, interactive):
    global _INTERACTIVE
    _INTERACTIVE = bool(interactive)
    os.chdir(LAB)
    if LAB not in sys.path: sys.path.insert(0, LAB)
    for name, m in list(sys.modules.items()):  # your own modules are imported fresh each run
        if (getattr(m, '__file__', None) or '').startswith(LAB + '/'): del sys.modules[name]
    sys.argv = [path] + list(argv)
    g = {'__name__': '__main__', '__file__': path, '__builtins__': builtins}
    try:
        with open(path, encoding='utf-8') as f: src = f.read()
        exec(compile(src, path, 'exec'), g)
    except SystemExit as e:
        if e.code not in (None, 0): print(e.code if isinstance(e.code, str) else f'Exited with code {e.code}', file=sys.stderr)
    except BaseException as e:
        te = traceback.TracebackException(type(e), e, e.__traceback__.tb_next)  # hide this runner's frames
        te.stack = traceback.StackSummary.from_list([f for f in te.stack if f.filename != '<exec>'])
        print(''.join(te.format()), end='', file=sys.stderr)
    finally:
        sys.stdout.flush(); sys.stderr.flush()

def _collect():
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
    return json.dumps(out)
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
  if (m.type !== 'run') return;
  const interactive = typeof WebAssembly.Suspending === 'function';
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
