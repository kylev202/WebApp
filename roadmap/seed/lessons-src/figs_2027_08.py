from lib import *
F = {}
# W36-L3: recursion tree of ways(5), repeats highlighted
def nd(x, y, t, rep, s):
    return cell(x - 18, y, t, 36, 24, SY if rep else 'var(--bg)', Y if rep else LN2, INK, s=s, size=11)
T = [(170, 6, 'w5', 0, 1), (90, 44, 'w4', 0, 1), (250, 44, 'w3', 1, 2), (50, 82, 'w3', 0, 2), (130, 82, 'w2', 1, 3),
     (220, 82, 'w2', 1, 3), (280, 82, 'w1', 0, 3), (30, 120, 'w2', 0, 3), (70, 120, 'w1', 0, 3), (115, 120, 'w1', 0, 3), (150, 120, 'w0', 0, 3),
     (205, 120, 'w1', 0, 3), (240, 120, 'w0', 0, 3)]
L = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (3, 7), (3, 8), (4, 9), (4, 10), (5, 11), (5, 12)]
F[('w36-3', 'Plain recursion repeats itself')] = dict(
 svg=svg(164, *[line(T[a][0], T[a][1] + 24, T[b][0], T[b][1], LN2, 1.5, s=T[b][4]) for a, b in L], *[nd(*t) for t in T],
  txt(330, 20, 'yellow: computed before', 11, 700, INK, a='end', s=4)),
 alt='The call tree for ways(5). ways(3) appears twice and ways(2) three times; the repeated calls are highlighted.',
 cap='Every highlighted call is work already done somewhere else; memoisation does each once.')
# W37-L2: coin change table, coins [1, 3, 4]
dp = [0, 1, 2, 1, 1, 2, 2]
F[('w37-2', 'Coin Change: why greedy fails')] = dict(
 svg=svg(130,
  txt(8, 22, 'amount', 11, 600, MUT, a='start'), *[txt(86 + i * 36, 22, str(i), 11, 600, MUT, mono=True) for i in range(7)],
  txt(8, 50, 'dp', 11, 600, MUT, a='start'), *[cell(70 + i * 36, 32, str(v), 32, 30, SG if i == 6 else 'var(--bg)', G if i == 6 else LN2, GT if i == 6 else INK, s=1 + (i > 3)) for i, v in enumerate(dp)],
  path('M178 66 C 178 92, 286 92, 286 66', B, 2, s=3), txt(232, 104, 'dp[6] = dp[3] + 1 (coin 3)', 12, 700, BT, s=3),
  txt(232, 124, 'greedy 4 + 1 + 1 = 3 coins', 11, 600, RT, s=4)),
 alt='A table of fewest coins for amounts 0 to 6 with coins 1, 3 and 4: 0, 1, 2, 1, 1, 2, 2. dp[6] = dp[3] + 1 = 2, using 3 + 3. Greedy would use 3 coins.',
 cap='Each entry tries every last coin; dp[6] = 2 comes from 3 + 3.')
# W38-L1: latency tail
F[('w38-1', 'Measure speed with percentiles')] = dict(
 svg=svg(150,
  line(20, 120, 330, 120, LN2, 2), *[box(30 + i * 12, 120 - h, 10, h, SB, B, 2, s=1, sw=1) for i, h in enumerate([8, 30, 70, 96, 70, 30, 8])],
  *[box(270 + i * 12, 120 - h, 10, h, 'var(--bg)', RT, 2, s=2, sw=1.5) for i, h in enumerate([4, 8, 4])],
  line(72, 120, 72, 14, G, 2, s=3, dash='4 4'), txt(76, 22, 'p50 298', 11, 700, GT, a='start', s=3),
  line(110, 120, 110, 40, Y, 2, s=3, dash='4 4'), txt(114, 48, 'p95 388', 11, 700, INK, a='start', s=3),
  line(282, 120, 282, 40, RT, 2, s=4, dash='4 4'), txt(278, 34, 'p99 3,838', 11, 700, RT, a='end', s=4),
  txt(60, 140, '~300 ms', 11, 600, MUT, s=1), txt(288, 140, '~4,000 ms', 11, 600, RT, s=2)),
 alt='A histogram: most requests cluster around 300 ms, with a small separate group near 4,000 ms. p50 is 298 ms, p95 388 ms, and p99 3,838 ms.',
 cap='The mean (369 ms) looks fine; p99 shows the 1 in 100 users waiting about 4 seconds.')
# W39-L3: merge intervals
def bar(x0, x1, y, s, f=SB, c=B, lab=None, k=17):
    return box(20 + x0 * k, y, (x1 - x0) * k, 16, f, c, 4, s=s) + (txt(20 + (x0 + x1) / 2 * k, y + 12, lab, 10, 700, INK, s=s, mono=True) if lab else '')
F[('w39-3', 'Sort by start, then sweep')] = dict(
 svg=svg(138,
  bar(1, 3, 8, 1, lab='1-3'), bar(2, 6, 28, 1, lab='2-6'), bar(8, 10, 48, 1, lab='8-10'), bar(15, 18, 68, 1, lab='15-18'),
  bar(1, 6, 100, 2, SG, G, '1-6'), bar(8, 10, 100, 2, SG, G, '8-10'), bar(15, 18, 100, 2, SG, G, '15-18'),
  txt(330, 132, 'merged', 11, 700, GT, a='end', s=2)),
 alt='Intervals 1-3, 2-6, 8-10 and 15-18 drawn as bars, sorted by start. 1-3 and 2-6 overlap and merge into 1-6; the result is 1-6, 8-10, 15-18.',
 cap='After sorting, an overlap can only be with the interval just before.')
F[('w40-2', 'Keep the one that ends first')] = dict(
 svg=svg(120,
  bar(1, 10, 8, 1, 'var(--bg)', RT, '1-10', k=24), bar(2, 3, 30, 1, SG, G, '2-3', k=24), bar(4, 5, 30, 1, SG, G, '4-5', k=24),
  txt(330, 20, 'remove 1', 11, 700, RT, a='end', s=2), txt(330, 42, 'keep 2', 11, 700, GT, a='end', s=2),
  txt(170, 76, 'sorted by end: 2-3, 4-5, then 1-10 starts too early', 11, 600, MUT, s=3)),
 alt='One long interval 1-10 overlaps two short ones, 2-3 and 4-5. Keeping the earliest-ending intervals keeps both short ones and removes only 1-10.',
 cap='Earliest end first keeps the short intervals; one long one is the only removal.')
