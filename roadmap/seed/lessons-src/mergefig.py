import json, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
MONTH = sys.argv[1] if len(sys.argv) > 1 else '2027-01'
MODS = ['figs1', 'figs2', 'figs3'] if MONTH == '2027-01' else ['figs_' + MONTH.replace('-', '_')]
F = {}
for m in MODS: F.update(__import__(m).F)
import os; path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lessons', MONTH + '.json')
L = json.load(open(path))
for lid in L:
    for c in L[lid]['cards']: c.pop('fig', None)
done = set()
for (lid, h), f in F.items():
    hit = [c for c in L[lid]['cards'] if c['h'] == h]
    assert len(hit) == 1, (lid, h)
    hit[0]['fig'] = f; done.add((lid, h))
json.dump(L, open(path, 'w'), ensure_ascii=False, indent=1)
print(len(done), 'figures;', 'per lesson:', {k: sum(1 for c in v['cards'] if 'fig' in c) for k, v in L.items()})
