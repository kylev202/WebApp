from lib import *
F = {}
def node(x, y, t, f='var(--bg)', c=LN2, tc=INK, s=0, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{f};stroke:{c};stroke-width:2px"{st(s)}/>' + txt(x, y + 4.5, t, 12, 700, tc, s=s, mono=True)
# W30-L2: LCA(3, 5) = 4 in the card's BST
N = {6: (170, 22), 2: (100, 62), 8: (240, 62), 0: (60, 102), 4: (140, 102), 7: (210, 102), 9: (270, 102), 3: (115, 142), 5: (165, 142)}
E = [(6, 2), (6, 8), (2, 0), (2, 4), (8, 7), (8, 9), (4, 3), (4, 5)]
F[('w30-2', 'LCA in a BST: follow the values')] = dict(
 svg=svg(162,
  *[line(*N[a], *N[b], G if (a, b) in [(6, 2), (2, 4)] else LN2, 3.5 if (a, b) in [(6, 2), (2, 4)] else 2, s=2 if (a, b) in [(6, 2), (2, 4)] else 0) for a, b in E],
  *[node(*N[v], str(v), *((SY, Y, INK) if v in (3, 5) else (SG, G, GT) if v == 4 else ('var(--bg)', LN2, INK)), s=1 if v in (3, 5) else 3 if v == 4 else 0) for v in N],
  txt(330, 30, '3, 5 < 6: left', 11, 600, MUT, a='end', s=2), txt(330, 46, '3, 5 > 2: right', 11, 600, MUT, a='end', s=2), txt(330, 62, 'split at 4', 11, 700, GT, a='end', s=3)),
 alt='A binary search tree rooted at 6. To find the common ancestor of 3 and 5, go left from 6 (both smaller), right from 2 (both bigger), and stop at 4, where they split.',
 cap='Follow the values down one path; the answer is where p and q go different ways.')
