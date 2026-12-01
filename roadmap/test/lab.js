// Test of the code lab (the Python editor beside build lessons on desktop).
// node test/lab.js <pyodide-dir> [outdir]
// <pyodide-dir> holds the pyodide npm package (npm pack pyodide@0.29.5, then untar), so the test runs without the CDN.
const {chromium} = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const pyo = path.resolve(process.argv[2] || '');
const out = process.argv[3] || path.join(root, '.unslop/shots/lab');
fs.mkdirSync(out, {recursive: true});
const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
const TYPES = {'.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.wasm': 'application/wasm', '.zip': 'application/zip', '.svg': 'image/svg+xml', '.png': 'image/png'};
const server = http.createServer((req, res) => {
  const u = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = u.startsWith('/pyo/') ? path.join(pyo, u.slice(5)) : path.join(root, u === '/' ? 'index.html' : u);
  fs.readFile(file, (err, data) => { if (err) { res.writeHead(404); return res.end(); } res.writeHead(200, {'content-type': TYPES[path.extname(file)] || 'application/octet-stream'}); res.end(data); });
});

(async () => {
  if (!fs.existsSync(path.join(pyo, 'pyodide.js'))) { console.log('usage: node test/lab.js <pyodide-dir>'); process.exit(2); }
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({viewport: {width: 1440, height: 900}, deviceScaleFactor: 1});
  await ctx.addInitScript(u => { window.__pyodideURL = u; }, base + 'pyo/');
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => m.type() === 'error' && !/fonts\.g/.test(m.text()) && errors.push(m.text()));
  const openLesson = async id => {
    await page.evaluate(i => { const b = document.createElement('button'); b.dataset.act = 'lesson'; b.dataset.id = i; document.body.appendChild(b); b.click(); b.remove(); }, id);
    await page.waitForSelector('#lesson');
  };
  const ed = '#lab-ed', outText = () => page.textContent('#lab-out');
  const setCode = code => page.fill(ed, code);
  const runAndWait = async (timeout = 60000) => {
    await page.click('#lab-run');
    await page.waitForFunction(() => /^Finished|^Stopped/.test(document.querySelector('#lab-status').textContent), null, {timeout});
  };
  const pick = name => page.click(`.lab-files [data-f="${name}"]`);

  await page.goto(base);
  await page.waitForSelector('nav.tabs');
  await openLesson('w01-5');
  ok(await page.isVisible('.lab'), 'desktop: the lab shows beside W1-L5');
  const files = await page.$$eval('.lab-files [data-f]', b => b.map(x => x.dataset.f));
  ok(['word_counter.py', 'words.txt', 'todo.py', 'guess.py'].every(f => files.includes(f)), `starter files: ${files.join(', ')}`);
  ok(/Run word_counter\.py/.test(await page.textContent('#lab-run')), 'Run names the open file');
  ok(!(await page.isVisible('#lab-stop')), 'Stop is hidden when nothing runs');

  // auto-indent: Enter after a colon indents, Backspace removes one level
  await page.click(ed); await page.keyboard.press('Control+End');
  await page.keyboard.type('for i in range(2):'); await page.keyboard.press('Enter'); await page.keyboard.type('print(i)');
  await page.keyboard.press('Enter'); await page.keyboard.press('Backspace'); await page.keyboard.type('print("end")');
  ok((await page.inputValue(ed)).endsWith('for i in range(2):\n    print(i)\nprint("end")'), 'Enter after ":" indents and Backspace dedents');
  ok(await page.$eval('.ed-hl', h => !!h.querySelector('.kw') && !!h.querySelector('.st') && !!h.querySelector('.cm')), 'Python is highlighted');

  // word counter reads words.txt
  await setCode('from collections import Counter\nwords = open("words.txt").read().lower().split()\nfor w, n in Counter(words).most_common(3):\n    print(w, n)\n');
  await runAndWait(120000);
  const wc = await outText();
  ok(/^\$ python word_counter\.py/.test(wc) && /\bthe \d+/.test(wc), `word counter runs: ${wc.replace(/\n/g, ' | ').slice(0, 90)}`);
  ok(/^Finished in/.test(await page.textContent('#lab-status')), 'status says finished');

  // to-do saves todo.json, which then appears as a file
  await pick('todo.py');
  await setCode('import json\ntasks = [{"task": "Read chapter 9", "done": False}]\njson.dump(tasks, open("todo.json", "w"))\nprint("saved", len(tasks))\n');
  await runAndWait();
  ok(await page.isVisible('.lab-files [data-f="todo.json"]'), 'a file the program writes (todo.json) appears in Files');
  await pick('todo.json');
  ok(/Read chapter 9/.test(await page.inputValue(ed)), 'todo.json holds what the program saved');

  // guessing game: input() pauses for an answer typed into the console
  await pick('guess.py');
  await setCode('n = 0\nwhile True:\n    try:\n        g = int(input("Guess: "))\n    except ValueError:\n        print("Type a number")\n        continue\n    n += 1\n    if g < 42: print("too low")\n    elif g > 42: print("too high")\n    else:\n        print("got it in", n)\n        break\n');
  await page.click('#lab-run');
  for (const ans of ['ten', '50', '42']) {
    await page.waitForSelector('.con-in', {timeout: 30000}); await page.fill('.con-in', ans); await page.press('.con-in', 'Enter');
  }
  await page.waitForFunction(() => /^Finished/.test(document.querySelector('#lab-status').textContent), null, {timeout: 30000});
  const gg = await outText();
  ok(/Guess: ten\nType a number\nGuess: 50\ntoo high\nGuess: 42\ngot it in 2/.test(gg), `input() works in the console: ${gg.replace(/\n/g, ' | ')}`);
  await page.screenshot({path: `${out}/desktop-guess.png`});

  // errors: a clean traceback that points at your file
  await setCode('x = 1\nprint(x / 0)\n');
  await runAndWait();
  const er = await page.$eval('#lab-out', o => [...o.querySelectorAll('.e')].map(s => s.textContent).join(''));
  ok(/File "guess\.py", line 2/.test(er) && /ZeroDivisionError/.test(er) && !/_run|exec\(compile/.test(er), `traceback points at guess.py: ${er.replace(/\n/g, ' | ')}`);
  ok(/error/.test(await page.textContent('#lab-status')), 'status says it finished with an error');

  // Stop ends a program that never finishes; the next run works
  await setCode('while True:\n    pass\n');
  await page.click('#lab-run'); await page.waitForTimeout(800);
  ok(await page.isVisible('#lab-stop'), 'Stop shows while running');
  ok(!(await page.isVisible('#lab-run:not([disabled])')), 'Run is off while running');
  await page.click('#lab-stop');
  ok(/Stopped/.test(await page.textContent('#lab-status')), 'Stop ends an endless loop');
  await setCode('print("after stop")\n');
  await runAndWait(60000);
  ok(/after stop/.test(await outText()), 'runs again after Stop');

  // Ctrl+Enter runs; sys.argv comes from Arguments in W3-L2
  await page.click('[data-ls="close"]');
  await openLesson('w03-2');
  ok(await page.isVisible('#lab-args'), 'W3-L2 has an Arguments box');
  await setCode('import sys, os, shutil\nprint(sys.argv[1:])\nfor f in os.listdir("downloads"):\n    if f.endswith(".pdf"):\n        os.makedirs("downloads/pdf", exist_ok=True); shutil.move("downloads/" + f, "downloads/pdf/" + f)\n');
  await page.fill('#lab-args', 'downloads');
  await page.click(ed); await page.keyboard.press('Control+Enter');
  await page.waitForFunction(() => /^Finished/.test(document.querySelector('#lab-status').textContent), null, {timeout: 60000});
  ok(/\['downloads'\]/.test(await outText()), 'Ctrl+Enter runs, and Arguments reach sys.argv');
  ok(await page.isVisible('.lab-files [data-f="downloads/pdf/cv.pdf"]') && !(await page.$('.lab-files [data-f="downloads/cv.pdf"]')), 'moved files show where the program put them');
  page.once('dialog', d => d.accept());
  await page.click('[data-lab="reset"]');
  ok(await page.isVisible('.lab-files [data-f="downloads/cv.pdf"]'), 'Start again puts the starter files back');

  // saved on this device: reopen W1-L5 after a reload
  await page.reload(); await page.waitForSelector('nav.tabs');
  await openLesson('w01-5'); await pick('guess.py');
  ok((await page.inputValue(ed)) === 'print("after stop")\n', 'code is still there after a reload');

  // keys: Enter continues, 1-4 picks an answer
  await page.focus('#lesson h2'); await page.keyboard.press('Enter'); await page.keyboard.press('Enter'); await page.keyboard.press('Enter');
  await page.focus('#lesson h2'); await page.keyboard.press('2');
  ok(await page.$eval('.opt[data-n="1"]', b => b.getAttribute('aria-checked') === 'true'), 'key 2 picks the second answer');
  await page.screenshot({path: `${out}/desktop-quiz.png`});

  // a lesson with no lab stays one column; phones never see the lab
  await page.click('[data-ls="close"]'); await openLesson('w01-1');
  ok(!(await page.$('.lab')) && !(await page.$eval('#lesson', l => l.classList.contains('has-lab'))), 'lessons without a lab stay as they were');
  await page.click('[data-ls="close"]');
  await page.setViewportSize({width: 390, height: 844});
  await openLesson('w01-5');
  ok(!(await page.isVisible('.lab')), 'phone width: the lab is hidden');
  ok(!(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)), 'phone width: no horizontal overflow');
  ok(!errors.length, `no script errors ${errors.join(' | ')}`);
  await browser.close(); server.close();
})();
