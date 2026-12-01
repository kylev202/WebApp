# Vietnamese lesson text.
#   python3 -I vi_tool.py export 2026-12   prints every translatable English string as "key: text" (newlines as \n)
#   python3 -I vi_tool.py build [month…]   reads vi/<month>.txt (same keys, Vietnamese text) and writes lessons/vi/<month>.json
# Translated: card headings, text, tips and figure captions; quiz questions, answers and explanations; and in build lessons
# the project brief (title, goal, details, hints, doc link labels, intro, outro); card quick checks (cq, ca<n>, cwhy) and explain it back (ex.q, ex.p<n>). Code, outputs, figures, sources,
# example runs and IDE test names stay in English. A key missing from vi/<month>.txt falls back to English in the app.
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LESSONS = os.path.join(HERE, '..', '..', 'lessons')


def strings(month):
    L = json.load(open(os.path.join(LESSONS, month + '.json')))
    out = []
    for lid, les in L.items():
        for i, c in enumerate(les.get('cards', [])):
            for f in ('h', 'p', 'tip'):
                if c.get(f): out.append((f'{lid}.c{i}.{f}', c[f]))
            if (c.get('fig') or {}).get('cap'): out.append((f'{lid}.c{i}.cap', c['fig']['cap']))
            ch = c.get('check')
            if ch:
                out.append((f'{lid}.c{i}.cq', ch['q']))
                for j, a in enumerate(ch['a']): out.append((f'{lid}.c{i}.ca{j}', a))
                out.append((f'{lid}.c{i}.cwhy', ch['why']))
        ex = les.get('explain')
        if ex:
            out.append((f'{lid}.ex.q', ex['q']))
            for j, pt in enumerate(ex['pts']): out.append((f'{lid}.ex.p{j}', pt))
        for i, q in enumerate(les.get('quiz', [])):
            out.append((f'{lid}.q{i}.q', q['q']))
            for j, a in enumerate(q['a']): out.append((f'{lid}.q{i}.a{j}', a))
            if q.get('why'): out.append((f'{lid}.q{i}.why', q['why']))
        lab = les.get('lab')
        if lab:
            for f in ('intro', 'outro'):
                if lab.get(f): out.append((f'{lid}.lab.{f}', lab[f]))
            for p in lab.get('projects', []):
                k = f"{lid}.lab.{p['id']}"
                out.append((f'{k}.title', p['title'])); out.append((f'{k}.goal', p['goal']))
                for j, s in enumerate(p.get('specs', [])): out.append((f'{k}.spec{j}', s))
                for j, s in enumerate(p.get('hints', [])): out.append((f'{k}.hint{j}', s))
                for j, s in enumerate(p.get('need', [])): out.append((f'{k}.need{j}', s['label']))
    return out


def marks(s):  # markup and code that must survive translation unchanged
    return sorted(re.findall(r'`[^`]+`', s)), s.count('**'), s.count('\n- ') + s.startswith('- ')


def build(month):
    src = os.path.join(HERE, 'vi', month + '.txt')
    if not os.path.exists(src): return print(month, 'no vi file yet')
    en = dict(strings(month)); vi = {}
    for n, line in enumerate(open(src, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if not line.strip() or line.startswith('#'): continue
        k, sep, v = line.partition(': ')
        assert sep, f'{src}:{n}: expected "key: text"'
        vi[k.strip()] = v.replace('\\n', '\n')
    same = {en[k]: v for k, v in vi.items() if k in en}  # identical English text elsewhere (W4-L3 reuses W1-L5's briefs) reuses the translation
    for k, t in en.items():
        if k not in vi and t in same: vi[k] = same[t]
    extra = set(vi) - set(en); missing = [k for k in en if k not in vi]
    assert not extra, f'{month}: keys not in the English lessons: {sorted(extra)[:5]}'
    for k, v in vi.items():
        a, b = marks(en[k]), marks(v)
        assert a[0] == b[0], f'{month} {k}: inline code changed: {a[0]} vs {b[0]}'
        assert a[1] == b[1] and a[2] == b[2], f'{month} {k}: bold or list markup changed'
    out = {}
    for k, v in vi.items():  # nest: lesson -> cards/quiz/lab
        lid, rest = k.split('.', 1)
        o = out.setdefault(lid, {})
        m = re.fullmatch(r'c(\d+)\.(h|p|tip|cap)', rest)
        if m: o.setdefault('cards', {}).setdefault(m[1], {})[m[2]] = v; continue
        m = re.fullmatch(r'c(\d+)\.(cq|cwhy|ca(\d+))', rest)
        if m:
            ch = o.setdefault('cards', {}).setdefault(m[1], {}).setdefault('check', {})
            if m[3] is not None: ch.setdefault('a', {})[m[3]] = v
            else: ch['q' if m[2] == 'cq' else 'why'] = v
            continue
        m = re.fullmatch(r'ex\.(q|p(\d+))', rest)
        if m:
            ex = o.setdefault('explain', {})
            if m[2] is not None: ex.setdefault('pts', {})[m[2]] = v
            else: ex['q'] = v
            continue
        m = re.fullmatch(r'q(\d+)\.(q|why|a(\d+))', rest)
        if m:
            q = o.setdefault('quiz', {}).setdefault(m[1], {})
            if m[3] is not None: q.setdefault('a', {})[m[3]] = v
            else: q[m[2]] = v
            continue
        m = re.fullmatch(r'lab\.(intro|outro)', rest)
        if m: o.setdefault('lab', {})[m[1]] = v; continue
        m = re.fullmatch(r'lab\.(\w+)\.(title|goal|spec\d+|hint\d+|need\d+)', rest)
        assert m, k
        o.setdefault('lab', {}).setdefault('projects', {}).setdefault(m[1], {})[m[2]] = v
    os.makedirs(os.path.join(LESSONS, 'vi'), exist_ok=True)
    json.dump(out, open(os.path.join(LESSONS, 'vi', month + '.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{month}: {len(vi)} of {len(en)} strings in Vietnamese' + (f', {len(missing)} fall back to English (first: {missing[0]})' if missing else ''))


if __name__ == '__main__':
    cmd, months = sys.argv[1], sys.argv[2:]
    if cmd == 'export':
        for k, v in strings(months[0]): print(f"{k}: {v.replace(chr(10), chr(92) + 'n')}")
    elif cmd == 'build':
        for m in months or sorted(f[:-5] for f in os.listdir(LESSONS) if f.endswith('.json')): build(m)
