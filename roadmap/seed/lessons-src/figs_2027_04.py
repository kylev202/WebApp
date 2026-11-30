from lib import *
F = {}
def node(x, y, t, f='var(--bg)', c=LN2, tc=INK, s=0, r=15):
    return f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:{f};stroke:{c};stroke-width:2px"{st(s)}/>' + txt(x, y + 4.5, t, 12, 700, tc, s=s, mono=True)
# W19-L1: question A vs B on 6 yes / 6 no
def grp(x, y, yes, no, s):
    return cell(x, y, f'{yes}✓ {no}✗', 46, 28, SG if no == 0 else (SB if yes == 0 else 'var(--bg)'), G if no == 0 else (B if yes == 0 else LN2), INK, s=s, size=12)
F[('w19-1', 'Scoring two questions')] = dict(
 svg=svg(176,
  txt(84, 16, 'question A', 12, 700, GT, s=1), cell(52, 24, '6✓ 6✗', 64, 28, s=1, size=12),
  *[line(84, 52, x + 23, 90, LN2, 2, s=1) for x in [10, 61, 112]], grp(10, 90, 4, 0, 1), grp(61, 90, 2, 2, 1), grp(112, 90, 0, 4, 1),
  txt(84, 142, 'gain 0.667 bits', 13, 700, GT, s=1),
  txt(256, 16, 'question B', 12, 700, RT, s=2), cell(224, 24, '6✓ 6✗', 64, 28, s=2, size=12),
  *[line(256, 52, x + 23, 90, LN2, 2, s=2) for x in [204, 262]], grp(204, 90, 3, 3, 2), grp(262, 90, 3, 3, 2),
  txt(256, 142, 'gain 0 bits', 13, 700, RT, s=2),
  txt(170, 168, 'the tree asks A first', 12, 600, MUT, s=3)),
 alt='Question A splits 6 yes and 6 no into groups of 4 yes 0 no, 2 and 2, and 0 yes 4 no, gaining 0.667 bits. Question B splits them into two groups of 3 and 3, gaining nothing.',
 cap='Pure groups mean less doubt; a split that keeps the 50/50 mix tells you nothing.')
# W19-L2: two tables
F[('w19-2', 'Two tables and a key')] = dict(
 svg=svg(164,
  box(8, 10, 120, 74, 'var(--bg)', B, 8, s=1), txt(68, 30, 'conversations', 12, 700, BT, s=1), txt(20, 52, 'id  PK', 12, 600, INK, a='start', s=1, mono=True), txt(20, 72, 'created_at', 12, 500, MUT, a='start', s=1, mono=True),
  box(176, 10, 156, 146, 'var(--bg)', G, 8, s=2), txt(254, 30, 'messages', 12, 700, GT, s=2),
  *[txt(188, 52 + i * 18, t, 12, 600 if i < 2 else 500, INK if i < 2 else MUT, a='start', s=2, mono=True) for i, t in enumerate(['id  PK', 'conversation_id FK', 'role', 'text', 'sources', 'created_at'])],
  arrow(186, 70, 132, 52, Y, 2.5, s=3), txt(150, 104, 'one', 11, 700, MUT, s=3), txt(150, 118, 'to many', 11, 700, MUT, s=3)),
 alt='Two table boxes. conversations has id and created_at. messages has id, conversation_id, role, text, sources and created_at. An arrow from messages.conversation_id points to conversations.id: one conversation, many messages.',
 cap='The foreign key points each message at its conversation; every fact lives in one place.')
# W19-L3: queue from two stacks
def stk(x, items, s, label, c=B, f=SB, tc=BT):
    out = txt(x + 22, 148, label, 12, 700, MUT, s=s)
    for i, it in enumerate(items):
        out += cell(x, 100 - i * 34, it, 44, 30, f, c, tc, s=s)
    return out + line(x - 4, 132, x + 48, 132, LN2, 2, s=s)
F[('w19-3', 'A queue from two stacks')] = dict(
 svg=svg(160, stk(20, ['1', '2', '3'], 1, 'in'), stk(96, [], 1, 'out'),
  arrow(150, 70, 190, 70, Y, 3, s=2), txt(170, 58, 'pour', 11, 700, INK, s=2),
  stk(200, [], 2, 'in'), stk(276, ['3', '2', '1'], 2, 'out', G, SG, GT), txt(298, 22, 'pop → 1', 12, 700, GT, s=3)),
 alt='Left: the in stack holds 1, 2, 3 with 3 on top; out is empty. After pouring, in is empty and out holds 3, 2, 1 with 1 on top, so pop returns 1, the oldest.',
 cap='Pouring reverses the order, so the oldest item ends up on top of out.')
# W20-L1: four outcomes
F[('w20-1', 'Two numbers that matter')] = dict(
 svg=svg(160,
  txt(130, 14, 'answered', 12, 700, MUT), txt(250, 14, 'refused', 12, 700, MUT),
  txt(64, 52, 'should', 12, 700, MUT, a='end'), txt(64, 66, 'answer', 12, 700, MUT, a='end'),
  txt(64, 112, 'should', 12, 700, MUT, a='end'), txt(64, 126, 'refuse', 12, 700, MUT, a='end'),
  cell(72, 24, 'true answer', 116, 54, SG, G, GT, s=1, mono=False, size=12), cell(192, 24, 'overcautious', 116, 54, SY, Y, INK, s=2, mono=False, size=12),
  cell(72, 84, 'dangerous', 116, 54, 'var(--bg)', RT, RT, s=3, mono=False, size=12), cell(192, 84, 'true refusal', 116, 54, SG, G, GT, s=1, mono=False, size=12)),
 alt='A 2 by 2 grid. Should answer and answered: true answer. Should answer but refused: overcautious. Should refuse but answered: dangerous. Should refuse and refused: true refusal.',
 cap='Accuracy reads the top row; the refusal rate reads the bottom row.')
# W20-L2: tree 3, 9, 20, 15, 7 with depth labels
F[('w20-2', 'Trees are recursive')] = dict(
 svg=svg(150,
  line(170, 26, 110, 72, LN2, 2), line(170, 26, 230, 72, LN2, 2), line(230, 72, 196, 118, LN2, 2), line(230, 72, 264, 118, LN2, 2),
  node(170, 26, '3', SB, B, BT, 1), node(110, 72, '9', s=2), node(230, 72, '20', s=2), node(196, 118, '15', s=3), node(264, 118, '7', s=3),
  txt(20, 30, 'depth 1', 11, 600, MUT, a='start', s=1), txt(20, 76, 'depth 2', 11, 600, MUT, a='start', s=2), txt(20, 122, 'depth 3', 11, 600, MUT, a='start', s=3)),
 alt='A tree: 3 at the root, children 9 and 20, and 20 has children 15 and 7. Labels show depth 1, 2 and 3.',
 cap='max_depth = 1 + the larger of the two subtrees’ depths: 1 + max(1, 2) = 3.')
# W21-L3: diameter path 4-2-1-3
F[('w21-3', 'Return one thing, track another')] = dict(
 svg=svg(150,
  line(170, 26, 110, 72, G, 4, s=2), line(170, 26, 230, 72, G, 4, s=2), line(110, 72, 76, 118, G, 4, s=2), line(110, 72, 144, 118, LN2, 2, s=1),
  node(170, 26, '1', s=1), node(110, 72, '2', s=1), node(230, 72, '3', s=1), node(76, 118, '4', s=1), node(144, 118, '5', s=1),
  txt(330, 112, 'path 4-2-1-3', 12, 700, GT, a='end', s=3), txt(330, 130, '3 edges', 12, 700, GT, a='end', s=3),
  txt(30, 30, 'at 1: left height 2', 11, 600, MUT, a='start', s=3), txt(30, 46, 'right height 1', 11, 600, MUT, a='start', s=3)),
 alt='A tree with root 1, children 2 and 3, and 2 has children 4 and 5. The path 4, 2, 1, 3 is highlighted: 3 edges, the diameter.',
 cap='The longest path through a node is left height + right height: 2 + 1 = 3.')
