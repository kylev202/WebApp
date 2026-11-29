from lib import *
F = {}
px = lambda x: 40 + x * 60; py = lambda y: 150 - y * 6
para = 'M' + ' L'.join(f'{px(x / 10):.1f} {py((x / 10) ** 2):.1f}' for x in range(0, 46))
F[('w09-1', 'A derivative is a slope')] = dict(
 svg=svg(170, line(30, 150, 320, 150, LN2, 2), line(40, 160, 40, 20, LN2, 2), path(para, INK, 2.5, s=1), txt(70, 40, 'f(x) = x²', 12, 600, MUT, a='start', s=1),
  line(px(2), py(3), px(4.1), py(15.6), G, 3, s=2), f'<circle cx="{px(3)}" cy="{py(9)}" r="6" style="fill:var(--g)" class="s2"/>',
  line(px(3), 150, px(3), py(9), LN2, 1.5, dash='3 4', s=2), txt(px(3), 165, 'x = 3', 11, 600, MUT, s=2),
  txt(px(3) - 12, py(9) - 10, 'slope 6', 13, 800, GT, a='end', s=3)),
 alt='The curve x squared. At x = 3 a green tangent line touches the curve; its slope is 6.',
 cap='The derivative is the slope of the line that just touches the curve: at x = 3, x² rises 6 for every 1 across.')
wx = lambda w: 30 + w * 35; ly = lambda w: 140 - (w - 4) ** 2 * 6
bowl = 'M' + ' L'.join(f'{wx(w / 10):.1f} {ly(w / 10):.1f}' for w in range(0, 81))
ws = [0, 0.8, 1.44, 1.952, 2.362, 2.889]
ws = [0]; [ws.append(ws[-1] - 0.1 * 2 * (ws[-1] - 4)) for _ in range(6)]
dots = ''.join(f'<circle cx="{wx(w):.1f}" cy="{ly(w):.1f}" r="{6 if i == 0 else 4.5}" style="fill:var(--g)" class="s2"/>' for i, w in enumerate(ws))
steps = ''.join(arrow(wx(a) + 3, ly(a) + 4, wx(b) - 3, ly(b) - 2, G, 2, s=2, head=5) for a, b in zip(ws, ws[1:4]))
F[('w09-1', 'Gradient descent by hand')] = dict(
 svg=svg(170, path(bowl, INK, 2.5, s=1), line(20, 148, 320, 148, LN2, 2), txt(wx(4), 164, 'w = 4 (lowest loss)', 11, 600, MUT), f'<circle cx="{wx(4)}" cy="{ly(4)}" r="4" style="fill:var(--ink)"/>',
  dots, steps, txt(wx(0) + 8, ly(0) - 6, 'start w = 0', 11, 700, GT, a='start', s=2), txt(250, 40, 'loss = (w − 4)²', 12, 600, MUT, s=1),
  txt(160, 66, 'steps shrink as', 11, 600, GT, s=3), txt(160, 80, 'the slope flattens', 11, 600, GT, s=3)),
 alt='A bowl-shaped loss curve with its lowest point at w = 4. Green dots step down the left side from w = 0, each step smaller than the last.',
 cap='Each step goes downhill by learning rate × slope; near the bottom the slope is small, so the steps shrink.')
ly2 = lambda w: 140 - (w - 4) ** 2 * 13
bowl2 = 'M' + ' L'.join(f'{wx(w / 10):.1f} {ly2(w / 10):.1f}' for w in range(13, 68))
zs = [2.6]; [zs.append(zs[-1] - 1.1 * 2 * (zs[-1] - 4)) for _ in range(3)]
zig = ''.join(arrow(wx(a), ly2(a) - 4, wx(b), ly2(b) - 4, R, 2.5, s=2, head=8) for a, b in zip(zs, zs[1:]))
F[('w09-1', 'The learning rate matters')] = dict(
 svg=svg(174, path(bowl2, INK, 2.5, s=1), line(20, 148, 320, 148, LN2, 2), *[f'<circle cx="{wx(z):.1f}" cy="{ly2(z) - 4:.1f}" r="4.5" style="fill:var(--no-fill)" class="s2"/>' for z in zs], zig,
  txt(170, 166, 'learning rate 1.1: each jump lands further out', 12, 700, RT, s=3)),
 alt='The same bowl. Red arrows jump from one side to the other, landing higher each time: the steps overshoot and grow.',
 cap='Too big a step overshoots the bottom and climbs the other side, further each time.')
# W9-2 evaluation loop
bx = [(10, 20), (190, 20), (190, 108), (10, 108)]
lab = [('30 real questions', 'English + Vietnamese'), ('Run them through', 'your app'), ('Check each answer', 'against its source page'), ('Accuracy score', 'for your resume')]
F[('w09-2', 'Test questions are your measuring stick')] = dict(
 svg=svg(176, *[box(x, y, 140, 50, SY if i == 3 else 'var(--bg)', Y if i == 3 else LN2, 10, s=i + 1 if i < 3 else 3) + txt(x + 70, y + 22, lab[i][0], 13, 700, INK, s=i + 1 if i < 3 else 3) + txt(x + 70, y + 39, lab[i][1], 11, 500, MUT, s=i + 1 if i < 3 else 3) for i, (x, y) in enumerate(bx)],
  arrow(152, 45, 186, 45, LN2, 2.5, s=2), arrow(260, 72, 260, 104, LN2, 2.5, s=3), arrow(188, 133, 154, 133, LN2, 2.5, s=3), path('M80 104 L80 74', LN2, 2.5, dash='4 5', s=3), txt(170, 172, 'build the set first, then measure every version', 11, 600, MUT, s=3)),
 alt='A loop of four boxes: 30 real questions, run them through your app, check each answer against its source page, accuracy score.',
 cap='The question set is the ruler: every version of the app gets measured against the same 30 questions.')
# W9-3 pattern chooser
qs = [('Pairs from both ends, sorted?', 'Two pointers', SB, B, BT), ('Best contiguous range?', 'Sliding window', SG, G, GT), ("Remember what you've seen?", 'Hash map', SY, Y, INK)]
F[('w09-3', 'Spot the pattern first')] = dict(
 svg=svg(150, *[box(4, 8 + i * 48, 196, 38, 'var(--bg)', LN2, 8, s=i + 1) + txt(14, 32 + i * 48, q, 12, 600, INK, a='start', s=i + 1) + arrow(204, 27 + i * 48, 222, 27 + i * 48, LN2, 2, s=i + 1, head=6) + box(226, 8 + i * 48, 110, 38, f, sc, 19, s=i + 1) + txt(281, 32 + i * 48, p, 12, 700, tc, s=i + 1) for i, (q, p, f, sc, tc) in enumerate(qs)]),
 alt='Three questions with answers: pairs from both ends of sorted data, use two pointers; best contiguous range, use a sliding window; need to remember what you have seen, use a hash map.',
 cap='Ask these before you code, and write the answer as a comment.')
H = [1, 8, 6, 2, 5, 4, 8, 3, 7]
bxx = lambda i: 22 + i * 34; by = lambda v: 146 - v * 14
F[('w09-3', 'Container With Most Water')] = dict(
 svg=svg(176, box(bxx(1) + 13, by(7), bxx(8) - bxx(1), 7 * 14, SB, 'none', 0, s=2, sw=0),
  *[box(bxx(i), by(h), 26, h * 14, B if i in (1, 8) else 'var(--surface-2)', B if i in (1, 8) else LN2, 3, s=1) for i, h in enumerate(H)], line(14, 146, 326, 146, LN2, 2),
  *[txt(bxx(i) + 13, 162, str(h), 11, 600, BT if i in (1, 8) else MUT, s=1) for i, h in enumerate(H)],
  txt(170, 20, '7 wide × 7 tall (the shorter wall) = 49', 12, 700, BT, s=3)),
 alt='Nine bars of heights 1, 8, 6, 2, 5, 4, 8, 3, 7. The bars of height 8 and 7, seven apart, are highlighted with water filled between them to height 7.',
 cap='Water held = distance between the walls × the shorter wall. The best pair here holds 49.')
