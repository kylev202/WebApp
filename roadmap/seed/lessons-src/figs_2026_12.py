from lib import *
F = {}
# W2-L4: dynamic array doubling (numbers from the card: capacity 1, 2, 4, 8)
def blocks(y, cap, used, s):
    return ''.join(cell(70 + i * 30, y, '•' if i < used else '', 26, 24, SG if i < used else 'var(--bg)', G if i < used else LN2, GT, s=s) for i in range(cap))
F[('w02-4', 'Why append is O(1) on average')] = dict(
 svg=svg(170,
  txt(8, 21, 'cap 1', 12, 600, MUT, a='start', s=1), blocks(6, 1, 1, 1),
  txt(8, 59, 'cap 2', 12, 600, MUT, a='start', s=2), blocks(44, 2, 2, 2), txt(140, 61, 'copy 1', 12, 600, RT, a='start', s=2),
  txt(8, 97, 'cap 4', 12, 600, MUT, a='start', s=3), blocks(82, 4, 4, 3), txt(200, 99, 'copy 2', 12, 600, RT, a='start', s=3),
  txt(8, 135, 'cap 8', 12, 600, MUT, a='start', s=4), blocks(120, 8, 5, 4), txt(170, 162, 'copy 4, then 3 free appends', 12, 600, INK, s=4)),
 alt='Rows of blocks with capacity 1, 2, 4 and 8. Each time the block fills, the items are copied into one twice as big, then several appends need no copy.',
 cap='Each resize copies everything, but the next resize is twice as far away, so the copying averages out to a constant per append.')
# W3-L3: chaining (keys 10, 18, 26, 7 with m = 8 from the card)
F[('w03-3', 'Collisions and the load factor')] = dict(
 svg=svg(176,
  *[cell(20, 8 + i * 20, str(i), 30, 18, size=11, s=1) for i in range(8)],
  arrow(52, 57, 84, 57, LN2, 2, s=2), cell(86, 46, '10', 40, 22, SB, B, BT, s=2), arrow(128, 57, 152, 57, LN2, 2, s=2),
  cell(154, 46, '18', 40, 22, SB, B, BT, s=2), arrow(196, 57, 220, 57, LN2, 2, s=2), cell(222, 46, '26', 40, 22, SB, B, BT, s=2),
  arrow(52, 157, 84, 157, LN2, 2, s=3), cell(86, 146, '7', 40, 22, SG, G, GT, s=3),
  txt(174, 92, 'slot 2 holds a chain of 3', 12, 600, MUT, s=2),
  txt(250, 140, 'α = 4 / 8', 13, 700, INK, s=3, mono=True), txt(250, 158, '= 0.5', 13, 700, INK, s=3, mono=True)),
 alt='Eight slots numbered 0 to 7. Keys 10, 18 and 26 all land in slot 2 and form a chain; key 7 sits alone in slot 7. Load factor 4 over 8 equals 0.5.',
 cap='Keys that collide share a chain; the load factor is the average chain length.')
# W4-L2: Boyer-Moore votes on [2, 2, 1, 1, 1, 2, 2]
vals = ['2', '2', '1', '1', '1', '2', '2']; cnt = [1, 2, 1, 0, 1, 0, 1]; cand = ['2', '2', '2', '2', '1', '1', '2']
F[('w04-2', 'Majority Element: three answers')] = dict(
 svg=svg(128,
  txt(4, 30, 'item', 12, 600, MUT, a='start'), row(64, 12, vals, 34, 4, s=1),
  txt(4, 72, 'cand', 12, 600, MUT, a='start'), row(64, 54, cand, 34, 4, fill=SB, stroke=B, tc=BT, s=2),
  txt(4, 114, 'count', 12, 600, MUT, a='start'), row(64, 96, [str(c) for c in cnt], 34, 4, s=3),
  box(64 + 6 * 38 - 3, 51, 40, 38, 'none', G, 8, s=4, sw=3)),
 alt='The list 2 2 1 1 1 2 2 with the candidate and count after each item. The count drops to 0 twice; the final candidate is 2.',
 cap='Matches add a vote, others remove one; the majority still stands at the end.')
