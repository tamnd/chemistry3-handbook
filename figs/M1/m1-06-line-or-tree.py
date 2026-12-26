"""M1, Chapter 6, fig:gel-line-or-tree. Seven units with two arms, and seven with three."""

from _m1_06 import arm, go, page, unit, words

from chb.figlib import FULL, figure


@figure("m1-06-line-or-tree", size=(FULL, 2.1), kind="structure",
        alt="Left: seven dots in a zigzag row, with one open end at each side. Right: seven dots with three arms each in a branched tree, with nine open ends all around it.")
def line_or_tree(c):
    page(c, FULL, 2.1)
    at = [(1.35 + 0.62 * k, 3.05 + 0.18 * (-1) ** k) for k in range(7)]
    c.path(at, color="ink", width=1.4)
    for p in at:
        unit(c, p)
    arm(c, at[0], 196, 0.6)
    arm(c, at[-1], -16, 0.6)
    m = (10.0, 2.95)
    unit(c, m)
    free = 0
    for a in (90, 210, 330):
        p = go(m, a, 0.95)
        q = go(p, a + 60, 0.95)
        c.path([m, p, q], color="ink", width=1.4)
        arm(c, p, a - 60)
        arm(c, q, a + 120)
        arm(c, q, a)
        free += 3
        unit(c, p)
        unit(c, q)
    unit(c, m)
    assert free == 7 * 3 - 2 * 6 == 9
    words(c, 3.2, 0.45, "two arms: 7 units, 2 free ends")
    words(c, 10.0, 0.45, "three arms: 7 units, 9 free arms")
