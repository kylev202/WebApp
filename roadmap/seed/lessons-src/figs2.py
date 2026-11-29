from lib import *
import math
F = {}
# W7-2 chart chooser
bars = ''.join(box(18 + i * 22, 100 - h, 16, h, B, B, 3) for i, h in enumerate([62, 44, 30, 18]))
pts = [(124, 92), (146, 80), (168, 84), (190, 62), (212, 54), (228, 40)]
linec = path('M' + ' L'.join(f'{x} {y}' for x, y in pts), G, 3)
hist = ''.join(box(240 + i * 14, 100 - h, 14, h, Y, 'var(--gold-e)', 1, sw=1) for i, h in enumerate([10, 26, 48, 62, 46, 24, 8]))
F[('w07-2', 'Pick the chart for the job')] = dict(
 svg=svg(140, line(12, 102, 104, 102), line(120, 102, 230, 102), line(236, 102, 340, 102),
  f'<g class="s1">{bars}{txt(58, 124, "Bar", 13, 700)}{txt(58, 138, "compare groups", 11, 500, MUT)}</g>',
  f'<g class="s2">{linec}{txt(175, 124, "Line", 13, 700)}{txt(175, 138, "change over time", 11, 500, MUT)}</g>',
  f'<g class="s3">{hist}{txt(289, 124, "Histogram", 13, 700)}{txt(289, 138, "how values spread", 11, 500, MUT)}</g>'),
 alt='Three small charts: a bar chart labelled compare groups, a line chart labelled change over time, and a histogram labelled how values spread.',
 cap='Match the chart to the question: compare, track over time, or see the spread.')
# W7-3 buckets
bk = {1: '3', 2: '2', 3: '1'}
F[('w07-3', 'Top K Frequent: count, then bucket')] = dict(
 svg=svg(128,
  txt(170, 14, 'Counter: 1 → 3 times, 2 → 2 times, 3 → 1 time', 12, 500, MUT, s=1, mono=True),
  *[txt(27 + i * 44, 40, str(i), 11, 600, MUT, s=1) for i in range(7)], txt(8, 40, '', 11),
  *[cell(8 + i * 44, 48, bk.get(i, ''), 38, 34, SG if i in (2, 3) else 'var(--bg)', G if i in (2, 3) else LN2, GT if i in (2, 3) else INK, s=2 if i in bk else 1) for i in range(7)],
  arrow(300, 104, 92, 104, BT, 2.5, s=3), txt(196, 122, 'read from the top until you have k = 2: [1, 2]', 12, 600, BT, s=3)),
 alt='Seven buckets indexed by count 0 to 6. Bucket 3 holds the number 1, bucket 2 holds 2, bucket 1 holds 3. Reading from the highest bucket down gives 1 then 2.',
 cap='Bucket index = how often a number appears, so reading buckets from the top lists the most frequent first.')
def prow(y, label, vals, s, fill='var(--bg)', stroke=LN2, tc=INK):
    return txt(8, y + 21, label, 12, 600, MUT, a='start', s=s) + row(140, y, vals, 44, 4, fill=fill, stroke=stroke, tc=tc, s=s)
F[('w07-3', 'Product of Array Except Self')] = dict(
 svg=svg(170, prow(4, 'nums', ['1', '2', '3', '4'], 1), prow(46, 'left of i', ['1', '1', '2', '6'], 2, SB, B, BT),
  prow(88, 'right of i', ['24', '12', '4', '1'], 3, SB, B, BT), line(140, 128, 328, 128, LN2, 2, s=4), prow(134, 'left × right', ['24', '12', '8', '6'], 4, SG, G, GT)),
 alt='Rows: nums 1 2 3 4; products to the left 1 1 2 6; products to the right 24 12 4 1; multiplied together 24 12 8 6.',
 cap='The answer at each position is everything to its left times everything to its right.')
# W8-1 mean vs median
X = lambda v: 24 + v * 0.29
F[('w08-1', 'Centre: mean or median?')] = dict(
 svg=svg(122, line(20, 64, 320, 64, LN2, 2), *[txt(X(v), 84, str(v), 11, 500, MUT) for v in (0, 500, 1000)],
  *[f'<circle cx="{X(v):.1f}" cy="{58 - i * 11}" r="5" style="fill:var(--ink)" class="s1"/>' for i, v in enumerate([40, 45, 50, 55])],
  f'<circle cx="{X(1000):.1f}" cy="58" r="5.5" style="fill:var(--no-fill)" class="s1"/>', txt(X(1000), 46, 'one outlier', 11, 600, RT, a='end', s=1),
  arrow(X(50) + 34, 30, X(50) + 10, 40, G, 2.5, s=2), txt(X(50) + 38, 30, 'median 50', 12, 700, GT, a='start', s=2),
  arrow(X(238), 104, X(238), 74, B, 2.5, s=3), txt(X(238) + 6, 112, 'mean 238', 12, 700, BT, a='start', s=3)),
 alt='Four values clustered between 40 and 55 and one outlier at 1000. The median, 50, sits in the cluster; the mean, 238, is pulled towards the outlier.',
 cap='One extreme value drags the mean away from the typical value; the median stays put.')
def gauss(x): return math.exp(-x * x / 2)
cx, sd, base, top = 170, 46, 128, 96
pt = lambda z: (cx + z * sd, base - gauss(z) * top)
def band(a, b, fill, s):
    zs = [a + (b - a) * k / 40 for k in range(41)]
    d = f'M{pt(a)[0]:.1f} {base} ' + ' '.join(f'L{pt(z)[0]:.1f} {pt(z)[1]:.1f}' for z in zs) + f' L{pt(b)[0]:.1f} {base}z'
    return f'<path d="{d}" style="fill:{fill}" class="s{s}"/>'
curve = 'M' + ' L'.join(f'{pt(z)[0]:.1f} {pt(z)[1]:.1f}' for z in [-3.4 + k * 0.1 for k in range(69)])
F[('w08-1', 'The normal distribution')] = dict(
 svg=svg(172, band(-3, 3, 'var(--surface-2)', 3), band(-2, 2, SB, 2), band(-1, 1, SG, 1), path(curve, INK, 2.5), line(10, base, 330, base, LN2, 2),
  txt(cx, 112, '68%', 13, 800, GT, s=1), txt(cx - 1.5 * sd, 122, '95%', 11, 700, BT, s=2), txt(cx + 1.5 * sd, 122, '', 11, 700, BT, s=2),
  *[txt(cx + z * sd, base + 16, ('mean' if z == 0 else f'{z:+d} sd'), 11, 500, MUT) for z in (-3, -2, -1, 0, 1, 2, 3)],
  txt(cx + 2.6 * sd, 70, '99.7% within ±3', 11, 700, MUT, s=3)),
 alt='A bell curve. The middle band within one standard deviation is shaded and labelled 68%; the band within two is labelled 95%; within three, 99.7%.',
 cap='About 68% of values fall within 1 standard deviation, 95% within 2, 99.7% within 3.')
# W8-2 window
sx = lambda i: 14 + i * 39
def wrow(y, lo, hi, s, rep=None):
    out = ''.join(cell(sx(i), y, ch, 35, 32, RT and (SY if i == rep else 'var(--bg)'), Y if i == rep else LN2, s=s) for i, ch in enumerate('abcabcbb'))
    return out + box(sx(lo) - 4, y - 4, sx(hi) + 39 - sx(lo), 40, 'none', G, 10, s=s, sw=3)
F[('w08-2', 'Longest substring without repeats')] = dict(
 svg=svg(150, wrow(10, 0, 2, 1), txt(170, 66, 'window “abc”, length 3', 12, 600, GT, s=1),
  wrow(84, 1, 3, 2, rep=3), txt(170, 140, 'a repeats: left jumps past the first a', 12, 600, INK, s=2)),
 alt='The string abcabcbb. First the window covers abc, length 3. Then the next a repeats, so the window moves to cover bca.',
 cap='The window grows right; when a letter repeats, its left edge jumps forward. It never moves back.')
P = [7, 1, 5, 3, 6, 4]
px = lambda i: 40 + i * 52; py = lambda v: 120 - v * 13
F[('w08-2', 'Buy and sell: track the lowest so far')] = dict(
 svg=svg(150, line(24, 124, 320, 124, LN2, 2), *[txt(px(i), 142, f'day {i + 1}', 10, 500, MUT) for i in range(6)],
  path('M' + ' L'.join(f'{px(i)} {py(v)}' for i, v in enumerate(P)), INK, 2.5, s=1), *[f'<circle cx="{px(i)}" cy="{py(v)}" r="4" style="fill:var(--ink)" class="s1"/>' for i, v in enumerate(P)],
  f'<circle cx="{px(1)}" cy="{py(1)}" r="8" style="fill:var(--g)" class="s2"/>', txt(px(1) + 14, py(1) + 5, 'buy at 1', 12, 700, GT, a='start', s=2),
  f'<circle cx="{px(4)}" cy="{py(6)}" r="8" style="fill:var(--b)" class="s3"/>', txt(px(4), py(6) - 14, 'sell at 6', 12, 700, BT, s=3),
  arrow(px(4) + 22, py(1), px(4) + 22, py(6) + 4, BT, 2, s=3), txt(px(4) + 28, (py(1) + py(6)) / 2 + 4, 'profit 5', 12, 700, BT, a='start', s=3)),
 alt='Prices over six days: 7, 1, 5, 3, 6, 4. Buy on day 2 at 1, sell on day 5 at 6, for a profit of 5.',
 cap='Remember the lowest price so far; each day, check what selling today would earn.')
# W8-3 tree
def node(x, y, w, t1, t2, fill='var(--bg)', stroke=LN2, s=0):
    return box(x, y, w, 40, fill, stroke, 8, s) + txt(x + w / 2, y + 17, t1, 13, 800, INK, s=s) + txt(x + w / 2, y + 32, t2, 10, 500, MUT, s=s)
F[('w08-3', 'The 1% test problem')] = dict(
 svg=svg(196, node(120, 4, 100, '10,000', 'people', s=1),
  line(150, 44, 82, 70, LN2, 2, s=1), line(190, 44, 258, 70, LN2, 2, s=1),
  node(32, 70, 100, '100', 'sick (1%)', s=1), node(208, 70, 100, '9,900', 'well', s=1),
  line(62, 110, 44, 136, LN2, 2, s=2), line(102, 110, 120, 136, LN2, 2, s=2), line(238, 110, 214, 136, LN2, 2, s=2), line(278, 110, 296, 136, LN2, 2, s=2),
  node(6, 136, 76, '99', 'test positive', SY, Y, s=2), node(88, 136, 64, '1', 'negative', s=2),
  node(176, 136, 76, '99', 'test positive', SY, Y, s=2), node(258, 136, 76, '9,801', 'negative', s=2),
  txt(170, 192, '198 positives, only 99 really sick: 50%', 12, 700, INK, s=3)),
 alt='A tree: 10,000 people split into 100 sick and 9,900 well. Of the sick, 99 test positive. Of the well, 99 also test positive. So 198 positives, of which 99 are real.',
 cap='The rare condition makes as many false positives as true ones, so a positive is right only half the time.')
