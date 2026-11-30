from lib import *
import math
F = {}
# W10-L1: the three points and the fitted line y = 2x + 0.5
px = lambda v: 40 + v * 80; py = lambda v: 150 - v * 18
F[('w10-1', 'One step by hand, then a thousand')] = dict(
 svg=svg(170,
  line(40, 150, 320, 150, LN2, 2), line(40, 150, 40, 10, LN2, 2),
  *[txt(px(v), 166, str(v), 11, 500, MUT) for v in [1, 2, 3]],
  *[f'<circle cx="{px(x)}" cy="{py(y)}" r="5" style="fill:var(--b)" class="s1"/>' for x, y in [(1, 2.5), (2, 4.5), (3, 6.5)]],
  line(px(0), py(0), px(3.4), py(0), RT, 2, s=2, dash='5 5'), txt(300, py(0) - 8, 'start: w 0, b 0', 11, 600, RT, a='end', s=2),
  line(px(0), py(0.45), px(3.4), py(1.033 * 3.4 + 0.45), Y, 2.5, s=3), txt(300, py(1.033 * 3.4 + 0.45) + 18, 'after 1 step', 11, 600, INK, a='end', s=3),
  line(px(0), py(0.5), px(3.4), py(2 * 3.4 + 0.5), G, 3, s=4), txt(px(3.4) - 6, py(2 * 3.4 + 0.5) + 4, 'w 2, b 0.5', 12, 700, GT, a='end', s=4)),
 alt='Three points at x 1, 2 and 3. A flat red line at zero is the start, a yellow line after one step tilts up, and a green line through all three points is the result after a thousand steps.',
 cap='Each step tilts and lifts the line a little; after enough steps it passes through every point.')
# W10-L2: stack trace for ([])
def stk(x, items, s, label):
    out = txt(x + 22, 152, label, 13, 700, INK, s=s, mono=True)
    for i, it in enumerate(items):
        out += cell(x, 108 - i * 36, it, 44, 32, SB, B, BT, s=s)
    return out + line(x - 4, 140, x + 48, 140, LN2, 2, s=s)
F[('w10-2', 'Valid Parentheses, traced')] = dict(
 svg=svg(162, stk(10, ['('], 1, '('), stk(92, ['(', '['], 2, '['), stk(174, ['('], 3, ']'), stk(256, [], 4, ')'),
  txt(278, 100, 'empty', 12, 700, GT, s=4), txt(278, 116, 'valid', 12, 700, GT, s=4)),
 alt='Four snapshots of a stack while reading ( [ ] ). After ( it holds (; after [ it holds ( and [; after ] the [ is popped; after ) the stack is empty, so the string is valid.',
 cap='Openers go on the stack; each closer must match and pop the top.')
# W11-L1: thin valley vs round bowl
def ell(cx, cy, rx, ry, s, c=LN2):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" style="fill:none;stroke:{c};stroke-width:2px"{st(s)}/>'
zig = 'M18 40 L44 82 L64 46 L84 78 L102 50 L120 74 L136 56 L148 66'
F[('w11-1', 'Why unscaled features zig-zag')] = dict(
 svg=svg(150,
  txt(80, 14, 'raw features', 12, 700, MUT, s=1), *[ell(80, 62, 70 - i * 18, 26 - i * 7, 1) for i in range(4)],
  path(zig, RT, 2.5, s=2), f'<circle cx="80" cy="62" r="4" style="fill:var(--ink)" class="s1"/>',
  txt(256, 14, 'scaled', 12, 700, GT, s=3), *[ell(256, 74, 54 - i * 14, 54 - i * 14, 3) for i in range(4)],
  arrow(214, 36, 250, 68, G, 3, s=4), f'<circle cx="256" cy="74" r="4" style="fill:var(--ink)" class="s3"/>',
  txt(80, 144, 'bounces across', 12, 600, RT, s=2), txt(256, 144, 'straight to the bottom', 12, 600, GT, s=4)),
 alt='Left: long thin oval contours with a red zig-zag path bouncing across them. Right: round contours with a green arrow going straight to the centre.',
 cap='Unscaled features make a thin valley, so downhill points across it; scaled features make a round bowl.')
# W11-L3: RPN stack for 2 1 + 3 *
F[('w11-3', 'Reverse Polish Notation')] = dict(
 svg=svg(162, stk(6, ['2'], 1, '2'), stk(70, ['2', '1'], 1, '1'), stk(134, ['3'], 2, '+'), stk(198, ['3', '3'], 3, '3'), stk(262, ['9'], 4, '*')),
 alt='Stack snapshots for 2 1 + 3 *: [2], [2, 1], then + leaves [3], then [3, 3], then * leaves [9].',
 cap='Numbers are pushed; each operator pops two and pushes the result.')
# W12-L1: train vs validation error against complexity
tr = 'M30 40 C 90 90, 150 118, 310 128'; va = 'M30 46 C 90 96, 140 112, 170 108 S 260 70, 310 38'
F[('w12-1', 'Overfitting: memorising, not learning')] = dict(
 svg=svg(170,
  line(30, 140, 320, 140, LN2, 2), line(30, 140, 30, 20, LN2, 2), txt(175, 162, 'model complexity', 12, 600, MUT), txt(22, 30, 'error', 12, 600, MUT, a='start'),
  path(tr, B, 3, s=1), txt(316, 116, 'training', 12, 700, BT, a='end', s=1),
  path(va, RT, 3, s=2), txt(316, 30, 'validation', 12, 700, RT, a='end', s=2),
  line(165, 140, 165, 104, G, 2, s=3, dash='4 4'), txt(165, 96, 'best', 12, 700, GT, s=3),
  txt(80, 112, 'underfit', 11, 600, MUT, s=3), txt(268, 112, 'overfit', 11, 600, MUT, s=3)),
 alt='Training error falls steadily as complexity grows. Validation error falls, bottoms out in the middle, then rises again. The best model sits at the validation minimum.',
 cap='Training error always falls with complexity; validation error turns back up once the model starts memorising.')
# W12-L2: request path
steps = ['uvicorn', 'middleware', 'routing', 'validation', 'your function']
F[('w12-2', "A request's path through FastAPI")] = dict(
 svg=svg(232,
  *[cell(70, 8 + i * 44, s_, 200, 32, SB if i < 4 else SG, B if i < 4 else G, BT if i < 4 else GT, s=1 + i // 2, mono=False, size=13) for i, s_ in enumerate(steps)],
  *[arrow(170, 40 + i * 44, 170, 50 + i * 44, LN2, 2, s=1 + i // 2) for i in range(4)],
  txt(30, 28, 'request', 11, 600, MUT, s=1), txt(310, 202, 'JSON', 11, 600, GT, a='end', s=3), txt(310, 216, 'response', 11, 600, GT, a='end', s=3)),
 alt='A vertical flow: uvicorn, then middleware, then routing, then validation, then your function, which returns the JSON response.',
 cap='Bad input stops at validation with a 422, before your function ever runs.')
# W12-L3: binary search for 23
nums = ['2', '5', '8', '12', '16', '23', '38', '56', '72', '91']
def bs(y, lo, hi, mid, s, hit=False):
    out = ''
    for i, v in enumerate(nums):
        inr = lo <= i <= hi
        f, sc, tc = (SY, Y, INK) if i == mid and hit is False else (SG, G, GT) if i == mid else ((SB, B, BT) if inr else ('var(--bg)', LN, MUT))
        out += cell(8 + i * 33, y, v, 30, 28, f, sc, tc, s=s, size=12)
    return out
F[('w12-3', 'Searching for 23, step by step')] = dict(
 svg=svg(124, bs(8, 0, 9, 4, 1), bs(48, 5, 9, 7, 2), bs(88, 5, 6, 5, 3, True)),
 alt='Three rows of the sorted list. Row 1: whole range, middle 16. Row 2: range 23 to 91, middle 56. Row 3: range 23 to 38, middle 23, found.',
 cap='Each check discards half of the blue range; 23 is found on the third check.')
# W13-L4: yes/no line over speeds
F[('w13-4', 'Search the answer, not the array')] = dict(
 svg=svg(118,
  *[cell(10 + i * 40, 30, str(i + 1), 36, 30, SB if i < 3 else SG, B if i < 3 else G, BT if i < 3 else GT, s=1) for i in range(8)],
  *[txt(28 + i * 40, 80, 'no' if i < 3 else 'yes', 12, 700, RT if i < 3 else GT, s=2) for i in range(8)],
  txt(10, 18, 'speed k', 12, 600, MUT, a='start'), arrow(148, 112, 148, 92, G, 2.5, s=3), txt(160, 110, 'first yes: k = 4', 13, 700, GT, a='start', s=3)),
 alt='Speeds 1 to 8. Speeds 1 to 3 are marked no, speeds 4 to 8 are marked yes. An arrow points at 4, the first yes.',
 cap='For piles [3, 6, 7, 11] and 8 hours, every speed from 4 up works; binary search finds the boundary.')
