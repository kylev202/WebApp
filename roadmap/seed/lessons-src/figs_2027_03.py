from lib import *
F = {}
def chain(y, vals, s, x0=10, hl=None, back=False):
    out = ''
    for i, v in enumerate(vals):
        x = x0 + i * 72
        on = hl is not None and i in hl
        out += cell(x, y, v, 40, 30, SB if on else 'var(--bg)', B if on else LN2, BT if on else INK, s=s)
        if i < len(vals) - 1:
            out += arrow(x + 64, y + 15, x + 44, y + 15, INK, 2, s=s) if back else arrow(x + 44, y + 15, x + 66, y + 15, INK, 2, s=s)
    return out
# W14-L2: reverse 1 2 3 4
F[('w14-2', 'Reverse with three pointers')] = dict(
 svg=svg(150,
  txt(10, 14, 'before', 12, 700, MUT, a='start', s=1), chain(22, ['1', '2', '3', '4'], 1), txt(306, 42, 'None', 12, 600, MUT, a='start', s=1, mono=True),
  txt(10, 92, 'after', 12, 700, GT, a='start', s=2), chain(100, ['1', '2', '3', '4'], 2, hl={3}, back=True), txt(232, 140, 'new head', 12, 700, BT, s=2)),
 alt='Top: 1 points to 2, 2 to 3, 3 to 4, 4 to None. Bottom: the arrows point the other way and 4 is the new head.',
 cap='Each next pointer is turned around; the old tail becomes the head.')
# W15-L1: 2-3-1 network
inp = [(40, 50), (40, 110)]; hid = [(170, 30), (170, 80), (170, 130)]; outn = [(300, 80)]
def node(x, y, t, f, c, s): return f'<circle cx="{x}" cy="{y}" r="16" style="fill:{f};stroke:{c};stroke-width:2px"{st(s)}/>' + txt(x, y + 4.5, t, 11, 700, INK, s=s, mono=True)
F[('w15-1', 'Forward propagation in NumPy')] = dict(
 svg=svg(170,
  *[line(a[0] + 16, a[1], b[0] - 16, b[1], LN2, 1.5, s=2) for a in inp for b in hid],
  *[line(a[0] + 16, a[1], b[0] - 16, b[1], LN2, 1.5, s=3) for a in hid for b in outn],
  node(*inp[0], '1', 'var(--bg)', LN2, 1), node(*inp[1], '2', 'var(--bg)', LN2, 1),
  *[node(x, y, v, SB, B, 2) for (x, y), v in zip(hid, ['.27', '.73', '.96'])], node(*outn[0], '.53', SG, G, 3),
  txt(40, 162, 'x', 12, 700, MUT), txt(170, 162, 'a1 = g(W1 x + b1)', 11, 700, BT), txt(300, 162, 'a2', 12, 700, GT)),
 alt='Two inputs, 1 and 2, connect to three hidden neurons with values 0.27, 0.73 and 0.96, which connect to one output of 0.53.',
 cap='Each layer multiplies by its weights, adds a bias and applies the activation; the numbers come from the code.')
# W15-L2: cosine angles, vectors (3,4), (6,8), (-4,3)
o = (150, 140); k = 14
F[('w15-2', 'Cosine similarity measures direction')] = dict(
 svg=svg(160,
  line(40, o[1], 320, o[1], LN2, 2), line(o[0], 150, o[0], 10, LN2, 2),
  arrow(o[0], o[1], o[0] + 6 * k, o[1] - 8 * k, B, 3, s=1), txt(o[0] + 6 * k + 6, o[1] - 8 * k + 4, 'b (6, 8)', 12, 700, BT, a='start', s=1, mono=True),
  arrow(o[0], o[1], o[0] + 3 * k, o[1] - 4 * k, G, 4, s=1), txt(o[0] + 3 * k + 8, o[1] - 4 * k + 14, 'a (3, 4)', 12, 700, GT, a='start', s=1, mono=True),
  arrow(o[0], o[1], o[0] - 4 * k, o[1] - 3 * k, RT, 3, s=2), txt(o[0] - 4 * k - 4, o[1] - 3 * k - 6, 'c (-4, 3)', 12, 700, RT, a='end', s=2, mono=True),
  txt(20, 24, 'a, b: cos 1', 12, 700, GT, a='start', s=3), txt(20, 42, 'a, c: cos 0', 12, 700, RT, a='start', s=3)),
 alt='Three arrows from the origin. a (3, 4) and b (6, 8) point the same way, cosine 1. c (-4, 3) is at a right angle to a, cosine 0.',
 cap='Length doesn’t matter, only direction: b is twice as long as a but scores a perfect 1.')
# W16-L3: cycle 3 -> 2 -> 0 -> -4 -> back to 2
F[('w16-3', 'Fast and slow pointers')] = dict(
 svg=svg(158,
  cell(10, 60, '3', 40, 30, s=1), arrow(54, 75, 82, 75, INK, 2, s=1),
  cell(86, 60, '2', 40, 30, SY, Y, s=1), arrow(130, 75, 158, 75, INK, 2, s=1),
  cell(162, 60, '0', 40, 30, s=1), arrow(206, 75, 234, 75, INK, 2, s=1), cell(238, 60, '-4', 40, 30, s=1),
  path('M258 94 C 258 136, 106 136, 106 96', INK, 2, s=2), path('M100 102 L106 94 L112 102', INK, 2, s=2),
  txt(182, 150, 'tail links back to 2', 12, 600, MUT, s=2),
  txt(30, 40, 'slow +1', 12, 700, BT, s=3), txt(110, 40, 'fast +2', 12, 700, RT, s=3), txt(258, 40, 'they meet', 12, 700, GT, s=3)),
 alt='Nodes 3, 2, 0, -4 in a row; the last node links back to node 2, forming a cycle. Slow moves one step and fast two; they meet inside the loop.',
 cap='Inside a cycle, fast gains one step per round on slow, so they must meet.')
# W17-1: learning curves
F[('w17-1', 'Learning curves tell you if data will help')] = dict(
 svg=svg(160,
  txt(85, 14, 'high bias', 12, 700, RT), line(14, 130, 160, 130, LN2, 2), line(14, 130, 14, 24, LN2, 2),
  path('M18 110 C 50 70, 80 64, 156 62', B, 2.5, s=1), path('M18 34 C 50 54, 80 58, 156 58', RT, 2.5, s=1),
  line(14, 92, 160, 92, G, 1.5, s=1, dash='4 4'), txt(156, 106, 'target', 10, 600, GT, a='end', s=1),
  txt(255, 14, 'high variance', 12, 700, BT, s=2), line(184, 130, 330, 130, LN2, 2, s=2), line(184, 130, 184, 24, LN2, 2, s=2),
  path('M188 118 C 220 112, 260 106, 326 100', B, 2.5, s=2), path('M188 30 C 220 52, 260 66, 326 78', RT, 2.5, s=2),
  line(184, 108, 330, 108, G, 1.5, s=2, dash='4 4'),
  txt(85, 150, 'flat: more data won’t help', 11, 600, MUT, s=3), txt(255, 150, 'gap closing: more data helps', 11, 600, MUT, s=3)),
 alt='Two learning-curve charts. High bias: training (blue) and validation (red) errors meet early, flat and above the target line. High variance: a wide gap between them that keeps narrowing as data grows.',
 cap='Blue is training error, red is validation error, each plotted against training set size.')
# W17-L3: array as linked list, [1, 3, 4, 2, 2]
F[('w17-3', 'An array can be a linked list')] = dict(
 svg=svg(164,
  txt(8, 18, 'index', 11, 600, MUT, a='start'), *[txt(78 + i * 52, 18, str(i), 11, 600, MUT, mono=True) for i in range(5)],
  txt(8, 44, 'value', 11, 600, MUT, a='start'), row(58, 26, ['1', '3', '4', '2', '2'], 40, 12, s=1),
  *[path(f'M{a} 60 C {a} {d}, {b} {d}, {b} 62', c, w, s=s_) + path(f'M{b - 5} 70 L{b} 61 L{b + 5} 70', c, w, s=s_)
    for a, b, d, c, w, s_ in [(78, 130, 84, INK, 2, 2), (130, 234, 100, INK, 2, 2), (234, 182, 84, INK, 2, 3), (182, 286, 116, INK, 2, 3), (286, 182, 132, RT, 2.5, 4)]],
  txt(170, 158, 'indexes 3 and 4 both point to 2: the cycle starts at 2', 11, 700, RT, s=4)),
 alt='The array 1 3 4 2 2 read as pointers: 0 to 1, 1 to 3, 3 to 2, 2 to 4, 4 back to 2. Two arrows enter index 2, where the cycle begins.',
 cap='Follow value as the next index; the repeated value is where two arrows meet.')
