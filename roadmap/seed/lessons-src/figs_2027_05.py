from lib import *
F = {}
def node(x, y, t, f='var(--bg)', c=LN2, tc=INK, s=0, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{f};stroke:{c};stroke-width:2px"{st(s)}/>' + txt(x, y + 4.5, t, 12, 700, tc, s=s, mono=True)
# W23-L1: security group
F[('w23-1', 'Open only what you need')] = dict(
 svg=svg(150,
  box(150, 20, 176, 112, 'var(--bg)', B, 10, s=1, sw=3), txt(238, 40, 'security group', 12, 700, BT, s=1),
  cell(184, 56, 'EC2: your app', 108, 30, SB, B, BT, s=1, mono=False, size=12),
  arrow(20, 50, 148, 66, G, 3, s=2), txt(20, 40, 'anyone → port 80', 12, 700, GT, a='start', s=2, mono=True),
  arrow(20, 98, 148, 86, G, 3, s=3), txt(20, 116, 'your IP → port 22', 12, 700, GT, a='start', s=3, mono=True),
  txt(238, 120, 'everything else: blocked', 11, 700, RT, s=4)),
 alt='A box labelled security group around the EC2 app. Arrows allow anyone on port 80 and only your IP on port 22; everything else is blocked.',
 cap='Allow the app’s port to the world and SSH to you; block the rest.')
# W24-L3: BST and orders
F[('w24-3', 'Three depth-first orders')] = dict(
 svg=svg(176,
  line(170, 22, 110, 64, LN2, 2), line(170, 22, 230, 64, LN2, 2), line(110, 64, 80, 106, LN2, 2), line(110, 64, 140, 106, LN2, 2), line(230, 64, 260, 106, LN2, 2),
  node(170, 22, '5', s=1), node(110, 64, '3', s=1), node(230, 64, '7', s=1), node(80, 106, '2', s=1), node(140, 106, '4', s=1), node(260, 106, '8', s=1),
  txt(10, 146, 'pre   5 3 2 4 7 8', 12, 600, MUT, a='start', s=2, mono=True),
  txt(10, 164, 'in    2 3 4 5 7 8', 12, 700, GT, a='start', s=3, mono=True), txt(330, 164, 'sorted', 12, 700, GT, a='end', s=3),
  txt(330, 146, 'post  2 4 3 8 7 5', 12, 600, MUT, a='end', s=2, mono=True)),
 alt='A binary search tree with root 5, left child 3 with children 2 and 4, right child 7 with right child 8. Pre-order 5 3 2 4 7 8, post-order 2 4 3 8 7 5, in-order 2 3 4 5 7 8, which is sorted.',
 cap='In-order on a binary search tree comes out sorted.')
# W25-L1: k-means scatter from the card
pts = [(1, 1), (1.5, 2), (1, 0.5), (8, 8), (9, 9.5), (8.5, 8)]
X = lambda v: 30 + v * 30; Y = lambda v: 150 - v * 13
F[('w25-1', 'k-means in two moves')] = dict(
 svg=svg(162,
  line(20, 150, 330, 150, LN2, 2), line(20, 150, 20, 10, LN2, 2),
  *[f'<circle cx="{X(a)}" cy="{Y(b)}" r="6" style="fill:var(--b)" class="s1"/>' for a, b in pts[:3]],
  *[f'<circle cx="{X(a)}" cy="{Y(b)}" r="6" style="fill:var(--g)" class="s1"/>' for a, b in pts[3:]],
  txt(X(6.75), Y(6.88) - 14, 'step 0 centre', 11, 600, RT, s=2),
  path(f'M{X(6.75)-6} {Y(6.88)-6} l12 12 m0 -12 l-12 12', RT, 3, s=2),
  path(f'M{X(8.5)-7} {Y(8.5)-7} l14 14 m0 -14 l-14 14', INK, 3.5, s=3), path(f'M{X(1.17)-7} {Y(1.17)-7} l14 14 m0 -14 l-14 14', INK, 3.5, s=3),
  txt(X(8.5), Y(8.5) + 30, '(8.5, 8.5)', 11, 700, INK, s=3, mono=True), txt(X(1.17) + 16, Y(1.17) - 22, '(1.17, 1.17)', 11, 700, INK, a='start', s=3, mono=True)),
 alt='Six points: three near (1, 1) and three near (8.5, 8.5). A bad first centre sits between the groups at (6.75, 6.88); after the next step the centres settle at (1.17, 1.17) and (8.5, 8.5).',
 cap='Even from a bad start, assign-then-update pulls each centre into its group.')
# W25-L2: subsets decision tree for [1, 2, 3]
F[('w25-2', 'Choose, explore, un-choose')] = dict(
 svg=svg(176,
  cell(146, 8, '[ ]', 48, 26, SB, B, BT, s=1, size=12),
  *[line(170, 34, x + 24, 62, LN2, 2, s=2) for x in [36, 146, 256]],
  cell(36, 62, '[1]', 48, 26, s=2, size=12), cell(146, 62, '[2]', 48, 26, s=2, size=12), cell(256, 62, '[3]', 48, 26, s=2, size=12),
  line(60, 88, 30, 116, LN2, 2, s=3), line(60, 88, 96, 116, LN2, 2, s=3), line(170, 88, 170, 116, LN2, 2, s=3),
  cell(4, 116, '[1,2]', 52, 26, s=3, size=11), cell(72, 116, '[1,3]', 52, 26, s=3, size=11), cell(144, 116, '[2,3]', 52, 26, s=3, size=11),
  line(30, 142, 30, 150, LN2, 2, s=4), cell(2, 150, '[1,2,3]', 60, 22, SG, G, GT, s=4, size=11),
  txt(250, 130, 'every node is', 11, 600, MUT, s=4), txt(250, 144, 'one subset: 8 total', 11, 600, MUT, s=4)),
 alt='A tree of choices starting at the empty set. Its children are [1], [2] and [3]; [1] leads to [1,2] and [1,3]; [2] leads to [2,3]; [1,2] leads to [1,2,3]. Every node is a subset, 8 in all.',
 cap='Each path adds one later number; backtracking walks this tree depth first.')
