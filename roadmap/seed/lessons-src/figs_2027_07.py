from lib import *
F = {}
def node(x, y, t, f='var(--bg)', c=LN2, tc=INK, s=0, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{f};stroke:{c};stroke-width:2px"{st(s)}/>' + txt(x, y + 4.5, t, 12, 700, tc, s=s, mono=True)
# W32-L2: BFS distances on the card's graph
P = {0: (40, 76), 1: (120, 30), 2: (120, 122), 3: (200, 76), 4: (290, 76)}
D = {0: 0, 1: 1, 2: 1, 3: 2, 4: 3}
COL = {0: (SB, B, BT), 1: (SG, G, GT), 2: (SY, Y, INK), 3: ('var(--bg)', RT, RT)}
F[('w32-2', 'BFS goes wide, DFS goes deep')] = dict(
 svg=svg(160,
  *[line(*P[a], *P[b], LN2, 2) for a, b in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]],
  *[node(*P[n], str(n), *COL[D[n]], s=D[n] + 1) for n in P],
  *[txt(P[n][0], P[n][1] + 32, f'd {D[n]}', 11, 700, COL[D[n]][2], s=D[n] + 1) for n in P]),
 alt='Graph with nodes 0 to 4. BFS from 0 reaches 1 and 2 at distance 1, then 3 at distance 2, then 4 at distance 3.',
 cap='BFS colours the graph in rings: each ring is one more edge from the start.')
# W33-L1: tool cycle
F[('w33-1', 'The cycle in four steps')] = dict(
 svg=svg(176,
  cell(10, 20, 'your code', 110, 36, SB, B, BT, s=1, mono=False), cell(220, 20, 'model', 110, 36, SG, G, GT, s=1, mono=False),
  arrow(122, 32, 218, 32, INK, 2.5, s=1), txt(170, 24, '1 message + tools', 11, 600, MUT, s=1),
  arrow(218, 50, 122, 50, INK, 2.5, s=2), txt(170, 70, '2 tool_use', 11, 700, INK, s=2, mono=True),
  path('M40 58 C 30 110, 100 110, 90 60', Y, 2.5, s=3), txt(64, 124, '3 run it', 11, 700, INK, s=3),
  path('M100 140 L 270 140 L 270 60', INK, 2.5, s=4), path('M264 68 L270 58 L276 68', INK, 2.5, s=4), txt(186, 158, '4 tool_result (same id)', 11, 700, INK, s=4, mono=True)),
 alt='Your code sends the message and tools to the model. The model replies with tool_use. Your code runs the tool, then sends tool_result with the same id back to the model.',
 cap='The model only asks; your code runs the tool and reports back.')
# W33-L2: agent loop
F[('w33-2', 'An agent is a loop')] = dict(
 svg=svg(150,
  cell(20, 56, 'call model', 96, 34, SB, B, BT, s=1, mono=False, size=12),
  cell(160, 14, 'run tools', 96, 34, SY, Y, INK, s=2, mono=False, size=12),
  cell(160, 100, 'answer', 96, 34, SG, G, GT, s=3, mono=False, size=12),
  arrow(118, 64, 158, 36, INK, 2.5, s=2), txt(164, 64, 'tool_use', 10, 700, MUT, a='start', s=2, mono=True),
  path('M208 12 C 208 -4, 68 -4, 68 52', INK, 2, s=2), path('M62 44 L68 54 L74 44', INK, 2, s=2),
  arrow(118, 82, 158, 112, INK, 2.5, s=3), txt(122, 120, 'end_turn', 10, 700, MUT, a='end', s=3, mono=True),
  txt(300, 76, 'max 5', 12, 700, RT, a='end', s=4), txt(300, 92, 'steps', 12, 700, RT, a='end', s=4)),
 alt='A loop: call the model; if it asks for tools, run them and call the model again; if it ends its turn, return the answer. A limit of 5 steps stops runaway loops.',
 cap='Round and round until the model answers, or the step limit stops it.')
# W33-L3: DAG with in-degrees
Q = {0: (40, 76), 1: (150, 30), 2: (150, 122), 3: (260, 76)}
F[('w33-3', "Kahn's algorithm: start from what's free")] = dict(
 svg=svg(160,
  *[arrow(Q[a][0] + 15, Q[a][1] + (-8 if Q[b][1] < Q[a][1] else 8 if Q[b][1] > Q[a][1] else 0), Q[b][0] - 17, Q[b][1], INK, 2) for a, b in [(0, 1), (0, 2), (1, 3), (2, 3)]],
  node(*Q[0], '0', SG, G, GT, 1), node(*Q[1], '1', s=2), node(*Q[2], '2', s=2), node(*Q[3], '3', s=3),
  txt(40, 108, 'in 0', 11, 700, GT, s=1), txt(150, 62, 'in 1', 11, 600, MUT, s=2), txt(150, 154, 'in 1', 11, 600, MUT, s=2), txt(260, 108, 'in 2', 11, 600, MUT, s=3),
  txt(330, 24, 'order: 0 1 2 3', 12, 700, INK, a='end', s=4, mono=True)),
 alt='Course 0 points to courses 1 and 2, which both point to course 3. In-degrees are 0, 1, 1 and 2. Kahn’s algorithm outputs 0, 1, 2, 3.',
 cap='Start with in-degree 0; each node removed frees the ones that waited on it.')
# W34-L3: heap tree and its array
F[('w34-3', 'A heap always knows its smallest')] = dict(
 svg=svg(178,
  line(170, 24, 110, 66, LN2, 2), line(170, 24, 230, 66, LN2, 2), line(110, 66, 80, 108, LN2, 2), line(110, 66, 140, 108, LN2, 2),
  node(170, 24, '1', SG, G, GT, 1), node(110, 66, '2', s=1), node(230, 66, '8', s=1), node(80, 108, '5', s=1), node(140, 108, '3', s=1),
  row(70, 126, ['1', '2', '8', '5', '3'], 36, 4, s=2), *[txt(88 + i * 40, 172, str(i), 10, 600, MUT, s=2, mono=True) for i in range(5)],
  txt(272, 116, 'children of i:', 11, 600, MUT, s=3), txt(272, 132, '2i+1, 2i+2', 11, 700, INK, s=3, mono=True)),
 alt='A min-heap tree with 1 at the root, children 2 and 8, and 2 has children 5 and 3. Below it, the same heap as the list 1, 2, 8, 5, 3 with indexes 0 to 4.',
 cap='Every parent is ≤ its children; the list stores the tree level by level.')
