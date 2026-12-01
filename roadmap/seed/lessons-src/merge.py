import json, re, io, contextlib, sys, os, zlib
MONTH = sys.argv[1] if len(sys.argv) > 1 else '2027-01'
FILES = ['cards1.py', 'cards2.py', 'cards3.py'] if MONTH == '2027-01' else [f"cards_{MONTH.replace('-', '_')}.py"]
C = {}; Q = {}; E = {}
for f in FILES:
    ns = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f)).read(), ns); C.update(ns['C']); Q.update(ns.get('Q', {})); E.update(ns.get('E', {}))
assign = re.compile(r'^[\w\s,\[\]\.]+=(?!=)')
def printify(code):  # bare top-level expressions become print(...); mutating calls (append, sort, ...) return None, so they stay statements
    out = []
    for ln in code.split('\n'):
        body, _, com = ln.partition('  #')
        b = body.rstrip()
        top = b and not b[0].isspace()
        if top and not re.match(r'(def|for|import|from|if|while|return|class|with|assert|try|except|else|elif|raise|print|global|%)\b|@|[\w.\[\]]+\.(append|extend|insert|remove|sort|reverse|clear|update|add|discard|write)\(', b) and not assign.match(b) and not b.endswith((':', ',', '(', '[')) and b.count('(') == b.count(')') and b.count('[') == b.count(']'):
            ln = f'print({b})' + (('  #' + com) if com else '')
        out.append(ln)
    return '\n'.join(out)
report = []
for lid, cards in C.items():
    g = {}
    for c in cards:
        parts = re.split(r'(`[^`]*`)', c['p'])
        c['p'] = ''.join(x if x.startswith('`') else re.sub(r'(?<![*\w])\*(?![*\s])([^*\n]+?)(?<![\s*])\*(?![*\w])', '\u201c\\1\u201d', x) for x in parts)
        if 'out' in c:
            if 'read_csv' in c.get('code', ''): del c['out']; continue
            c['code'] = printify(c['code'])
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf): exec('import numpy as np\nfrom collections import Counter\n' + c['code'], g)
            c['out'] = buf.getvalue().rstrip('\n')
            report.append((lid, c['h'], c['out']))
for r in report: print('==', r[0], '|', r[1], '\n' + r[2])
import os; path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lessons', MONTH + '.json')
L = json.load(open(path))
assert set(C) <= set(L), set(C) - set(L)
if MONTH == '2027-01': assert set(L) == set(C), set(L) ^ set(C)
for lid, cards in C.items():
    n = len(L[lid]['src'])
    for c in cards:
        assert 0 <= c['src'] < n, (lid, c['h'])
        ch = c.get('check')
        if ch:
            assert 0 <= ch['ok'] < len(ch['a']) and ch['why'] and 2 <= len(ch['a']) <= 4, (lid, c['h'])
            r = zlib.crc32(ch['q'].encode()) % len(ch['a'])  # rotate the options by a stable amount, so the right one isn't always in the same slot
            right = ch['a'][ch['ok']]; ch['a'] = ch['a'][r:] + ch['a'][:r]; ch['ok'] = ch['a'].index(right)
    assert 1 <= len(cards) <= 8, (lid, len(cards))
    L[lid]['cards'] = cards
for lid, qs in Q.items():
    assert lid in L, lid
    for q in qs: assert 0 <= q['ok'] < len(q['a']) and q['why'], (lid, q['q'])
    assert 1 <= len(qs) <= 5, (lid, len(qs))
    L[lid]['quiz'] = qs
for lid, e in E.items():  # /teach: explain it back ({q, pts}) and the one source to read first
    assert lid in L and e['q'] and 2 <= len(e['pts']) <= 4, lid
    L[lid]['explain'] = {'q': e['q'], 'pts': e['pts']}
    L[lid]['read'] = e.get('read', 0); assert 0 <= L[lid]['read'] < len(L[lid]['src']), lid
json.dump(L, open(path, 'w'), ensure_ascii=False, indent=1)
print('words per lesson:', {k: sum(len(c['p'].split()) for c in v) for k, v in C.items()})
