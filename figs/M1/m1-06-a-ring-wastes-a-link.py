"""M1, Chapter 6, fig:gel-a-ring-wastes-a-link. Six units, five links, with and without a ring."""

import math

from _m1_06 import WRONG, arm, page, panel, unit, words

from chb.figlib import FULL, figure

def draw(c, at, pairs, hot=()):
    """Units with three arms at these places, the links between them, and the free arms in the widest gaps."""
    free = 0
    for i, j in pairs:
        c.segment(at[i], at[j], color=WRONG if (i, j) in hot else "ink", width=2.6 if (i, j) in hot else 1.6)
    for i, p in enumerate(at):
        busy = [math.degrees(math.atan2(at[b if a == i else a][1] - p[1], at[b if a == i else a][0] - p[0])) for a, b in pairs if i in (a, b)]
        while len(busy) < 3:
            busy.sort()
            gaps = [((busy[(k + 1) % len(busy)] - busy[k]) % 360 or 360, busy[k]) for k in range(len(busy))] if busy else [(360, 60)]
            wide, a = max(gaps)
            a += wide / (3 if len(busy) == 1 else 2)
            arm(c, p, a, 0.42)
            busy.append((a + 180) % 360 - 180)
            free += 1
        unit(c, p, 0.14)
    return free


@figure("m1-06-a-ring-wastes-a-link", size=(FULL, 2.2), kind="structure",
        alt="Two panels with six units of three arms each and five links. Left: all six units are one tree with eight free arms. Right: five units are one molecule in which three units form a ring, and the sixth unit lies outside with three free arms.")
def a_ring_wastes_a_link(c):
    page(c, FULL, 2.2)
    for x in (0.2, 6.85):
        panel(c, x, 0.95, x + 6.4, 5.35)
    left = [(1.2, 3.8), (2.3, 3.2), (3.4, 3.8), (4.5, 3.2), (5.6, 3.8), (2.3, 2.0)]
    assert draw(c, left, [(0, 1), (1, 2), (2, 3), (3, 4), (1, 5)]) == 6 * 3 - 10
    right = [(8.1, 3.9), (9.1, 3.2), (10.2, 3.8), (10.2, 2.55), (11.2, 4.35), (12.2, 2.0)]
    assert draw(c, right, [(0, 1), (1, 2), (2, 3), (1, 3), (2, 4)], hot=[(1, 3)]) == 6 * 3 - 10
    words(c, 3.4, 0.5, "5 links: 6 units together")
    words(c, 10.05, 0.5, "5 links: only 5 units together")
    words(c, 9.35, 2.1, "a ring", WRONG, "left")
