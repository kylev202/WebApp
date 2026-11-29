from lib import *
F = {}
# W6-L1: list of pointers vs one typed block
F[('w06-1', 'Arrays hold one type, fast')] = dict(
 svg=svg(168,
  txt(80, 16, 'Python list', 13, 700, MUT, s=1), row(35, 26, ['•', '•', '•'], 30, 0, s=1),
  arrow(50, 58, 30, 98, LN2, 2, s=1), arrow(80, 58, 82, 110, LN2, 2, s=1), arrow(110, 58, 135, 94, LN2, 2, s=1),
  cell(12, 100, '1', 34, 28, s=1), cell(60, 112, '"hi"', 46, 28, s=1, size=12), cell(118, 96, '3.0', 38, 28, s=1),
  txt(80, 160, 'pointers to scattered objects', 12, 400, MUT, s=1),
  txt(258, 16, 'NumPy array', 13, 700, GT, s=2), row(190, 50, ['1', '2', '3', '4'], 34, 0, fill=SG, stroke=G, s=2),
  txt(258, 104, 'int64 int64 int64 int64', 10, 500, MUT, s=2, mono=True), txt(258, 124, 'one type, one block', 12, 400, MUT, s=2)),
 alt='Left: a Python list holds pointers to objects scattered in memory. Right: a NumPy array holds four int64 numbers side by side in one block.',
 cap='A list points to objects all over memory; an array keeps same-type numbers in one block, so it can loop in fast compiled code.')
gx = [100, 148, 196]
F[('w06-1', 'Index and slice in any dimension')] = dict(
 svg=svg(128,
  *[cell(gx[c], 22 + r * 44, str(r * 3 + c + 1), 44, 36, s=1) for r in range(2) for c in range(3)],
  *[cell(100, 22 + r * 44, str(r * 3 + 1), 44, 36, fill=SG, stroke=G, tc=GT, s=2) for r in range(2)],
  txt(52, 70, 'm[:, 0]', 13, 700, GT, s=2, mono=True),
  box(94, 62, 154, 48, 'none', B, 10, s=3, sw=3), txt(292, 91, 'm[1]', 13, 700, BT, s=3, mono=True),
  ''),
 alt='A 2 by 3 grid holding 1 to 6. The first column, 1 and 4, is highlighted as m[:, 0]. The second row, 4 5 6, is outlined as m[1].',
 cap='A bare colon means “all of this axis”: m[:, 0] is every row of column 0; m[1] is row 1.')
# W6-L2
o = (120, 112)
F[('w06-2', 'A matrix is a move')] = dict(
 svg=svg(150,
  line(40, o[1], 240, o[1], LN2, 2), line(o[0], 140, o[0], 20, LN2, 2),
  arrow(o[0], o[1], o[0] + 70, o[1], G, 4, s=1), txt(o[0] + 72, o[1] + 22, '(1, 0)', 13, 700, GT, s=1, mono=True),
  path(f'M{o[0]+62} {o[1]-12} Q{o[0]+58} {o[1]-58} {o[0]+14} {o[1]-64}', BT, 2, dash='4 5', s=2),
  arrow(o[0], o[1], o[0], o[1] - 70, B, 4, s=2), txt(o[0] - 8, o[1] - 76, '(0, 1)', 13, 700, BT, a='end', s=2, mono=True),
  txt(270, 60, 'R rotates', 13, 600, INK, s=2), txt(270, 78, '90° anticlockwise', 13, 600, INK, s=2)),
 alt='Axes with a green arrow from the origin to (1, 0). A dashed curve shows it turning into a blue arrow pointing to (0, 1).',
 cap='The matrix R moves the arrow (1, 0) to (0, 1): every point in the plane turns 90°.')
def grid2(x, y, v, hl=None, fill=SG, stroke=G, s=1):
    out = ''
    for r in range(2):
        for c in range(2):
            on = hl and hl(r, c)
            out += cell(x + c * 40, y + r * 36, v[r][c], 36, 32, fill if on else 'var(--bg)', stroke if on else LN2, GT if on else INK, s=s)
    return out
F[('w06-2', 'Two 2×2 matrices by hand')] = dict(
 svg=svg(130,
  txt(48, 14, 'A', 13, 700, MUT), txt(148, 14, 'B', 13, 700, MUT), txt(268, 14, 'A @ B', 13, 700, MUT),
  grid2(10, 24, [['1', '2'], ['3', '4']], lambda r, c: r == 0, s=1), txt(98, 66, '@', 18, 700, MUT),
  grid2(110, 24, [['5', '6'], ['7', '8']], lambda r, c: c == 0, s=1), txt(198, 66, '=', 18, 700, MUT),
  grid2(230, 24, [['19', '22'], ['43', '50']], lambda r, c: r == 0 and c == 0, SY, Y, s=2),
  txt(170, 120, 'row 1 · column 1:  1×5 + 2×7 = 19', 13, 600, INK, s=3)),
 alt='A times B. Row one of A (1, 2) and column one of B (5, 7) are highlighted; they combine to 19, the top-left entry of the result.',
 cap='Each entry of the result is one row of A dotted with one column of B.')
# W6-L3: three steps of Two Sum II
def tsrow(y, l, r, label, s, found=False):
    out = ''
    for i, v in enumerate([2, 7, 11, 15]):
        on = i in (l, r)
        out += cell(16 + i * 46, y, str(v), 40, 32, (SG if found else SB) if on else 'var(--bg)', (G if found else B) if on else LN2, (GT if found else BT) if on else INK, s=s)
    out += txt(16 + l * 46 + 20, y + 46, 'L', 12, 700, BT if not found else GT, s=s) + txt(16 + r * 46 + 20, y + 46, 'R', 12, 700, BT if not found else GT, s=s)
    return out + txt(208, y + 21, label, 13, 600, GT if found else INK, a='start', s=s)
F[('w06-3', 'Two Sum II, step by step')] = dict(
 svg=svg(176, tsrow(8, 0, 3, '2 + 15 = 17, too big', 1), tsrow(64, 0, 2, '2 + 11 = 13, too big', 2), tsrow(120, 0, 1, '2 + 7 = 9, found', 3, True)),
 alt='Three rows of the array 2, 7, 11, 15. Row 1: pointers on 2 and 15, sum 17, too big. Row 2: 2 and 11, sum 13, too big. Row 3: 2 and 7, sum 9, found.',
 cap='Each “too big” moves R one step left. Three steps instead of checking all six pairs.')
# W7-1
cols = [(20, 30, ''), (54, 92, 'Suburb'), (150, 64, 'Rooms'), (218, 104, 'Price')]
data = [('0', 'Brunswick', '2', '680,000'), ('1', 'Carlton', '3', '940,000'), ('2', 'Hawthorn', '3', '1,200,000')]
def tbl():
    out = ''
    for (x, w, h) in cols:
        out += box(x, 24, w, 26, 'var(--surface-2)', LN2, 4) + txt(x + w / 2, 41, h, 12, 700, INK)
    for r, vals in enumerate(data):
        for (x, w, _), v in zip(cols, vals):
            out += box(x, 54 + r * 30, w, 26, 'var(--bg)', LN2, 4) + txt(x + w / 2, 71 + r * 30, v, 12, 500, MUT if x == 20 else INK, mono=x != 54)
    return out
F[('w07-1', 'A DataFrame is a table')] = dict(
 svg=svg(170, f'<g class="s1">{tbl()}</g>',
  box(14, 50, 42, 98, 'none', Y, 8, s=2, sw=3), txt(35, 164, 'index', 12, 700, INK, s=2),
  box(213, 18, 114, 130, 'none', B, 10, s=3, sw=3), txt(270, 164, 'one column = a Series', 12, 700, BT, s=3),
  txt(150, 12, 'sample rows', 11, 500, MUT)),
 alt='A small table with an index column 0 to 2 and columns Suburb, Rooms and Price. The index is outlined; the Price column is outlined and labelled a Series.',
 cap='A DataFrame is labelled rows (the index) and named columns; each column on its own is a Series.')
def gb_row(x, y, g, v, s, w=80):
    c = (SG, G, GT) if g == 'A' else (SB, B, BT)
    return box(x, y, w, 22, c[0], c[1], 5, s) + txt(x + w / 2, y + 15.5, f'{g}  {v}', 12, 600, c[2], s=s, mono=True)
inp = [('A', 600), ('B', 900), ('A', 700), ('B', 1000), ('A', 650)]
F[('w07-1', 'Group and summarise')] = dict(
 svg=svg(176,
  txt(50, 14, 'table', 12, 700, MUT), txt(170, 14, 'split', 12, 700, MUT, s=2), txt(290, 14, 'apply + combine', 12, 700, MUT, s=3),
  *[gb_row(10, 26 + i * 28, g, v, 1) for i, (g, v) in enumerate(inp)],
  arrow(96, 94, 124, 94, LN2, 2, s=2),
  *[gb_row(130, 26 + i * 28, 'A', v, 2) for i, v in enumerate([600, 700, 650])],
  *[gb_row(130, 120 + i * 28, 'B', v, 2) for i, v in enumerate([900, 1000])],
  arrow(216, 94, 244, 94, LN2, 2, s=3),
  gb_row(250, 54, 'A', 650, 3), gb_row(250, 134, 'B', 950, 3), txt(290, 96, 'medians', 11, 500, MUT, s=3)),
 alt='Five rows labelled A or B are split into an A group (600, 700, 650) and a B group (900, 1000). Each group is reduced to its median: A 650, B 950.',
 cap='groupby splits the rows by a column, summarises each group, and combines the results into one small table.')
