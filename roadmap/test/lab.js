// Test of the IDE that build lessons open into (projects, brief, tests, editor, output), on a laptop and on a phone,
// plus Back in the normal lesson player.
// node test/lab.js <pyodide-dir> [outdir]
// <pyodide-dir> holds the pyodide npm package (npm pack pyodide@0.29.5, then untar), so the test runs without the CDN.
// The programs typed here are tiny and partly wrong on purpose: the test checks the IDE, not full solutions.
const {chromium, devices} = require('playwright');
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
const WORDS = 'counts = {}\nfor w in open("words.txt").read().lower().split():\n    counts[w] = counts.get(w, 0) + 1\nfor w, n in sorted(counts.items(), key=lambda p: p[1], reverse=True):\n    print(w, n)\n';
const GUESS = 'import random\nsecret = random.randint(1, 100)\nn = 0\nwhile True:\n    try:\n        g = int(input("Guess: "))\n    except ValueError:\n        print("Type a number")\n        continue\n    n += 1\n    if g < secret: print("too low")\n    elif g > secret: print("too high")\n    else:\n        print("got it in", n)\n        break\n';

(async () => {
  if (!fs.existsSync(path.join(pyo, 'pyodide.js'))) { console.log('usage: node test/lab.js <pyodide-dir>'); process.exit(2); }
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch();
  const errors = [];
  const newPage = async opts => {
    const ctx = await browser.newContext({deviceScaleFactor: 1, ...opts});
    await ctx.addInitScript(u => { window.__pyodideURL = u; }, base + 'pyo/');
    const page = await ctx.newPage();
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => m.type() === 'error' && !/fonts\.g/.test(m.text()) && errors.push(m.text()));
    return {ctx, page};
  };
  const openLesson = async (page, id) => {
    await page.evaluate(i => { const b = document.createElement('button'); b.dataset.act = 'lesson'; b.dataset.id = i; document.body.appendChild(b); b.click(); b.remove(); }, id);
    await page.waitForSelector('#lesson');
  };
  const status = page => page.textContent('#lab-status');
  const waitStatus = (page, re, timeout = 90000) => page.waitForFunction(r => new RegExp(r).test(document.querySelector('#lab-status').textContent), re.source, {timeout});
  const waitTests = page => page.waitForFunction(() => !document.querySelector('#pane-tests .tick.run') && /passing/.test(document.querySelector('#t-sum')?.textContent || ''), null, {timeout: 120000});

  // ---------- laptop, 1366 x 768 ----------
  const {ctx, page} = await newPage({viewport: {width: 1366, height: 768}});
  await page.goto(base); await page.waitForSelector('nav.tabs');
  // the first version of the editor saved W1-L5 files flat: they carry over
  await page.evaluate(() => localStorage.setItem('roadmap-lab-v1', JSON.stringify({'w01-5': {files: {'guess.py': '# old guess\n', 'word_counter.py': '# old wc\n'}}})));
  await openLesson(page, 'w01-5');
  ok(await page.$eval('#lesson', l => l.classList.contains('ide')), 'W1-L5 opens straight into the IDE');
  const projects = await page.$$eval('.ide-projects [data-pid]', b => b.map(x => x.textContent.replace(/\s+/g, ' ').trim()));
  ok(projects.length === 3 && /Word counter/.test(projects[0]) && /Guessing game/.test(projects[2]), `three projects: ${projects.join(' | ')}`);
  ok(await page.isVisible('#pane-brief') && await page.isVisible('#pane-code') && await page.isVisible('#pane-output'), 'laptop: brief, code and output are all on screen');
  ok((await page.$$eval('#pane-brief .must li', l => l.length)) === 6, 'the brief lists 6 things the word counter must do');
  ok(/Example run/.test(await page.textContent('#pane-brief')) && /You’ll need/.test(await page.textContent('#pane-brief')), 'the brief has an example run and doc links');
  ok((await page.inputValue('#lab-ed')) === '# old wc\n', 'code from the first editor version carries over');
  const cols = await page.evaluate(() => { const ta = document.querySelector('#lab-ed'); const c = document.createElement('canvas').getContext('2d'); c.font = getComputedStyle(ta).font; return Math.floor((ta.clientWidth - 24) / c.measureText('m').width); });
  ok(cols >= 80, `laptop editor fits ${cols} columns (at least 80)`);

  // hints come one at a time
  await page.click('#pane-brief [data-hint]');
  ok((await page.$$eval('#pane-brief .hint', h => h.length)) === 1 && /2 of 3/.test(await page.textContent('#pane-brief [data-hint]')), 'hints reveal one at a time');

  // tests with only comments: not run
  await page.fill('#lab-ed', '# nothing yet\n');
  await page.keyboard.press('Control+Shift+Enter').catch(() => {});
  await page.click('#lab-test-top');
  ok(await page.isVisible('#pane-tests') && /Write some code/.test(await page.textContent('#pane-tests')), 'tests on an empty program say to write code first');

  // auto-indent
  await page.fill('#lab-ed', '');
  await page.click('#lab-ed');
  await page.keyboard.type('for i in range(2):'); await page.keyboard.press('Enter'); await page.keyboard.type('print(i)');
  await page.keyboard.press('Enter'); await page.keyboard.press('Backspace'); await page.keyboard.type('print("end")');
  ok((await page.inputValue('#lab-ed')) === 'for i in range(2):\n    print(i)\nprint("end")', 'Enter after ":" indents and Backspace dedents');

  // run: a word counter that misses punctuation and the top 10
  await page.fill('#lab-ed', WORDS);
  await page.click('#lab-run');
  await waitStatus(page, /^Finished/, 120000);
  ok(/\$ python word_counter\.py/.test(await page.textContent('#lab-out')) && /\bthe 1\d/.test(await page.textContent('#lab-out')), 'Run prints the program output');

  // tests: some pass, some fail with a reason and the output
  await page.click('#lab-test-top'); await waitTests(page);
  const sum = await page.textContent('#t-sum');
  ok(/^[1-5] of 6 passing$/.test(sum), `tests report a partial pass: ${sum}`);
  const why = await page.$$eval('#pane-tests li.no .why', w => w.map(x => x.textContent));
  ok(why.some(w => /kilo|lima/.test(w)) && why.some(w => /run/.test(w)), `failures say what's wrong: ${why.join(' / ')}`);
  ok(await page.$('#pane-tests li.no details pre'), 'a failing test shows what the program printed');
  ok(/[1-5]\/6/.test(await page.textContent('.ide-projects [data-pid="words"]')), 'the project tab shows its tally');
  await page.click('#tab-brief');
  ok((await page.$$eval('#pane-brief .must .tick.ok', t => t.length)) >= 1, 'the brief ticks the requirements that pass');
  await page.screenshot({path: `${out}/laptop-brief.png`});

  // editing marks results as out of date
  await page.click('#tab-tests'); await page.click('#lab-ed'); await page.keyboard.press('Control+End'); await page.keyboard.type('# changed');
  ok(await page.isVisible('#t-stale'), 'changing the code marks the results as out of date');

  // a test that never ends is stopped
  await page.click('[data-pid="guess"]');
  ok((await page.inputValue('#lab-ed')) === '# old guess\n', 'switching project switches files');
  await page.fill('#lab-ed', 'import random\nsecret = random.randint(1, 100)\nwhile True:\n    pass\n');
  await page.click('#lab-test-top');
  await page.waitForFunction(() => /passing/.test(document.querySelector('#t-sum')?.textContent || ''), null, {timeout: 60000});
  ok(/never ends/.test(await page.textContent('#pane-tests')), 'a test stuck in a loop is stopped with a clear reason');

  // guessing game: input() in the output, then the tests
  await page.fill('#lab-ed', GUESS);
  await page.click('#lab-run');
  await page.waitForSelector('.con-in', {timeout: 60000});
  await page.evaluate(() => { const i = document.querySelector('.con-in'); i.value = 'ten'; i.dispatchEvent(new KeyboardEvent('keydown', {key: 'Enter', bubbles: true})); });
  await page.waitForSelector('.con-in'); ok(/Type a number/.test(await page.textContent('#lab-out')), 'input() waits in the output and takes an answer');
  await page.click('#lab-stop'); ok(/Stopped/.test(await status(page)), 'Stop ends a program waiting for input');
  await page.click('#lab-test-top'); await waitTests(page);
  ok((await page.textContent('#t-sum')) === '6 of 6 passing', `a correct guessing game passes every test: ${await page.textContent('#t-sum')}`);
  ok(await page.$('.ide-projects [data-pid="guess"] .pnum.all'), 'a project with every test passing gets the gold tick');
  await page.screenshot({path: `${out}/laptop-tests.png`});

  // notes: the lesson cards and a quick check
  await page.click('#tab-notes');
  ok((await page.$$eval('#pane-notes .note', n => n.length)) >= 2, 'Notes shows the lesson cards');
  await page.click('#pane-notes [data-qc="0:1"]');
  ok(/Right|Not quite/.test(await page.textContent('#pane-notes .q .why')), 'the quick check answers in place');

  // W3-L2: arguments, and files the program moves
  await page.click('[data-ls="close"]'); await openLesson(page, 'w03-2');
  ok(await page.isVisible('#lab-args'), 'W3-L2 has an arguments box');
  await page.fill('#lab-ed', 'import sys, os, shutil\nprint(sys.argv[1:])\nfor f in os.listdir("downloads"):\n    if f.endswith(".pdf"):\n        os.makedirs("downloads/pdf", exist_ok=True); shutil.move("downloads/" + f, "downloads/pdf/" + f)\n');
  await page.fill('#lab-args', 'downloads');
  await page.click('#lab-ed'); await page.keyboard.press('Control+Enter');
  await waitStatus(page, /^Finished/);
  ok(/\['downloads'\]/.test(await page.textContent('#lab-out')) && await page.isVisible('.ftabs [data-f="downloads/pdf/cv.pdf"]'), 'Ctrl+Enter runs with the arguments, and moved files show');
  page.once('dialog', d => d.accept());
  await page.click('#file-menu-btn'); await page.click('[data-m="reset"]');
  ok(await page.isVisible('.ftabs [data-f="downloads/cv.pdf"]'), '"Start again" puts the starter files back');

  // saved: reopen after a reload
  await page.reload(); await page.waitForSelector('nav.tabs');
  await openLesson(page, 'w01-5');
  ok((await page.getAttribute('[data-pid="guess"]', 'aria-selected')) === 'true' && (await page.inputValue('#lab-ed')) === GUESS, 'the open project and its code survive a reload');
  ok(/6 of 6/.test(await page.textContent('#tests-dot').catch(() => '')) || /6\/6/.test(await page.textContent('#tests-dot')), 'test results survive a reload');

  // Back in a normal lesson
  await page.click('[data-ls="close"]'); await openLesson(page, 'w01-1');
  ok(!(await page.$eval('#lesson', l => l.classList.contains('ide'))), 'lessons without projects keep the lesson player');
  const h1 = await page.textContent('#lesson h2');
  ok(!(await page.$('.ls-foot [data-ls="back"]')), 'no Back on the first step');
  await page.click('[data-ls="next"]'); const h2 = await page.textContent('#lesson h2');
  await page.click('[data-ls="back"]'); ok((await page.textContent('#lesson h2')) === h1 && h1 !== h2, 'Back returns to the previous slide');
  await page.focus('#lesson h2'); await page.keyboard.press('Enter'); await page.keyboard.press('ArrowLeft');
  ok((await page.textContent('#lesson h2')) === h1, 'Left arrow goes back');
  let guard = 0; while (!(await page.$('.opt')) && guard++ < 10) await page.click('[data-ls="next"]');
  await page.click('.opt[data-n="0"]'); await page.click('[data-ls="check"]'); const fb = await page.textContent('.ls-fb');
  await page.click('[data-ls="next"]'); await page.click('[data-ls="back"]');
  ok((await page.textContent('.ls-fb')) === fb && await page.$eval('.opt[data-n="0"]', b => b.disabled), 'going back to an answered question shows it as answered');
  await page.screenshot({path: `${out}/laptop-back.png`});

  // EN / VI: lesson text and quizzes switch, buttons stay English; in the IDE the brief and notes switch, the tests don't
  await page.click('[data-ls="close"]'); await openLesson(page, 'w01-1');
  const en = await page.textContent('#lesson h2');
  await page.click('[data-lang="vi"]');
  const vi = await page.textContent('#lesson h2');
  ok(vi !== en && /[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i.test(vi) && (await page.getAttribute('.ls-body', 'lang')) === 'vi', `VI switches the slide: ${vi}`);
  ok((await page.textContent('[data-ls="next"]')) === 'Continue', 'buttons stay in English');
  await page.reload(); await page.waitForSelector('nav.tabs'); await openLesson(page, 'w01-1');
  ok((await page.textContent('#lesson h2')) === vi, 'the language choice is remembered');
  await page.click('[data-ls="close"]'); await openLesson(page, 'w01-5');
  await page.click('[data-pid="words"]'); await page.click('#tab-brief');
  ok(/Bộ đếm từ/.test(await page.textContent('#pane-brief h3')), 'IDE: the brief is in Vietnamese');
  ok((await page.textContent('#pane-brief .must li')).includes('Prints each word with its count'), 'IDE: the test names stay in English');
  ok(/\$ python word_counter\.py\nthe 16/.test(await page.textContent('#pane-brief pre')), 'IDE: the example run stays as the program prints it');
  await page.click('#tab-tests'); ok(/Prints each word with its count/.test(await page.textContent('#pane-tests')), 'IDE: the Tests tab stays in English');
  await page.click('#tab-notes'); ok((await page.getAttribute('#pane-notes', 'lang')) === 'vi', 'IDE: notes are in Vietnamese');
  await page.click('[data-lang="en"]'); await page.click('#tab-brief');
  ok(/Word counter/.test(await page.textContent('#pane-brief h3')), 'EN switches the brief back');
  await page.route('**/lessons/vi/2027-01.json', r => r.fulfill({status: 200, contentType: 'application/json', body: '{}'}));
  await page.click('[data-ls="close"]'); await openLesson(page, 'w07-1');
  ok(!(await page.$('#lesson .lang')), 'no toggle on a lesson without a translation');
  await page.click('[data-ls="close"]');
  await ctx.close();

  // ---------- phone ----------
  // iPhone (WebKit): input() answers are typed before the run
  const ip = await newPage({...devices['iPhone 13'], deviceScaleFactor: 1});
  await ip.page.goto(base); await ip.page.waitForSelector('nav.tabs'); await openLesson(ip.page, 'w01-5');
  await ip.page.tap('#tab-output');
  ok(await ip.page.isVisible('#lab-stdin'), 'iPhone: an answers box stands in for typing during the run');
  await ip.ctx.close();
  const ph = await newPage({...devices['Pixel 7'], deviceScaleFactor: 1});
  const p2 = ph.page;
  await p2.goto(base); await p2.waitForSelector('nav.tabs');
  await openLesson(p2, 'w01-5');
  ok(await p2.isVisible('#pane-brief') && !(await p2.isVisible('#pane-code')), 'phone: opens on the brief, one pane at a time');
  ok(!(await p2.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1)), 'phone: no horizontal overflow');
  await p2.tap('#tab-code');
  ok(await p2.isVisible('#pane-code') && await p2.isVisible('.keys'), 'phone: Code tab has the editor and a key row');
  const fs16 = await p2.$eval('#lab-ed', t => parseFloat(getComputedStyle(t).fontSize));
  ok(fs16 >= 16, `phone: editor text is ${fs16}px, so iOS won't zoom`);
  await p2.fill('#lab-ed', 'print("hi")'); await p2.tap('#lab-ed');
  await p2.tap('.keys [data-key=":"]');
  ok((await p2.inputValue('#lab-ed')).includes(':'), 'phone: the key row types into the editor');
  await p2.fill('#lab-ed', 'name = input("Name: ")\nprint("hi", name)\n');
  await p2.tap('#lab-run');
  await p2.waitForSelector('.con-in', {timeout: 120000});
  ok(await p2.isVisible('#pane-output'), 'phone: Run switches to Output, where input() waits');
  await p2.fill('.con-in', 'Kyle'); await p2.press('.con-in', 'Enter');
  await waitStatus(p2, /^Finished/);
  ok(/hi Kyle/.test(await p2.textContent('#lab-out')), 'phone: the program gets the answer');
  await p2.screenshot({path: `${out}/phone-output.png`});
  await p2.tap('#tab-tests'); await p2.tap('#lab-test'); await waitTests(p2);
  ok(/of 6 passing/.test(await p2.textContent('#t-sum')), 'phone: tests run from the Tests tab');
  await p2.screenshot({path: `${out}/phone-tests.png`});
  await ph.ctx.close();

  ok(!errors.length, `no script errors ${errors.join(' | ')}`);
  await browser.close(); server.close();
})();
