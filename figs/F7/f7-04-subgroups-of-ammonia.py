"""F7, Chapter 4, fig:mtb-subgroups. The subgroups of the moves of ammonia as a tree."""

import itertools

from _f7 import page
from _f7_04 import DARK, PAPER, SIX, TEX, colour, square, then

from chb.figlib import WIDE, figure

AT = {("E",): (6.4, 0.75), ("E", "s1"): (6.0, 2.55), ("E", "s2"): (7.9, 2.55), ("E", "s3"): (9.8, 2.55), ("E", "C3", "C3^2"): (2.7, 3.95), SIX: (6.4, 5.85)}


@figure("f7-04-subgroups-of-ammonia", size=(WIDE, 2.6), kind="drawing",
        alt="Six boxes on four levels. At the bottom, with one move, only E. Over it, with two moves, three boxes: E with sigma 1, E with sigma 2, E with sigma 3. Higher, with three moves, E with the two turns. At the top all six moves. Lines go from E to each of the four boxes over it, and from each of them to the top.")
def tree(c):
    page(c, WIDE, 2.6)
    found = [s for n in range(1, 7) for s in itertools.combinations(SIX, n) if "E" in s and all(then(q, r) in s for q in s for r in s)]
    assert set(found) == set(AT) and len(found) == 6
    order = sorted(found, key=len)
    for low, high in itertools.combinations(order, 2):
        between = [m for m in order if set(low) < set(m) < set(high)]
        if set(low) < set(high) and not between:
            c.segment((AT[low][0], AT[low][1] + 0.34), (AT[high][0], AT[high][1] - 0.34), color="muted", width=1.0)
    for y, n in ((0.75, 1), (2.55, 2), (3.95, 3), (5.85, 6)):
        c.text((0.75, y), str(n), tick=True)
    c.text((0.2, 6.35), "moves", pos="right", gap=0, size="small", tick=True, color="mutedtext")
    for s, (x, y) in AT.items():
        w = 0.26 + 0.3 * len(s)
        square(c, (x - w, y - 0.34), (x + w, y + 0.34), color=DARK, fill=PAPER, width=1.1)
        for k, name in enumerate(s):
            c.label((x + 0.6 * (k - (len(s) - 1) / 2), y), TEX[name], pos="center", color=colour(name))
