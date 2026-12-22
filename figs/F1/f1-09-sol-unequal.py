"""F1, Chapter 9, fig:eig-sol-unequal. The answer drawing of the problem with levels at -12 and -4 eV."""

from _f1_09 import FIRST, KEEP, SECOND
from _f1_09b import levels
from _f1_09c import electrons

from chb.figlib import WIDE, figure

LOW, HIGH, SHARE = levels(-12, -4, -3)
assert (round(LOW, 9), round(HIGH, 9), round(SHARE, 9)) == (-13, -3, 0.9)


@figure("f1-09-sol-unequal", size=(WIDE, 2.7), kind="drawing",
        alt="Left the level of the first atom at minus 12 with one electron, right the one of the second atom at minus 4 with one electron. In "
            "the middle the new levels at minus 13, with two electrons, and at minus 3, empty. The thick line from minus 12 to minus 13 has "
            "the share 0.9, and the thin line from minus 4 to minus 13 has 0.1.")
def sol_unequal(c):
    def y(e):
        return (e + 8) * 0.45

    for new, shares in ((LOW, (SHARE, 1 - SHARE)), (HIGH, (1 - SHARE, SHARE))):
        for x, old, s, k in ((-2.5, -12, shares[0], FIRST), (2.5, -4, shares[1], SECOND)):
            side = 1 if x > 0 else -1
            c.path([(x, y(old)), (side * 0.7, y(new))], color=k, width=0.6 + 2.2 * s, dash="solid" if s > 0.5 else "dashed")
    for x, e, k in ((-3.1, -12, FIRST), (3.1, -4, SECOND)):
        c.path([(x - 0.6, y(e)), (x + 0.6, y(e))], color=k, width=2.4)
        electrons(c, x, y(e), 1)
        c.text((x + (0.75 if x > 0 else -0.75), y(e)), f"−{-e}", pos="right" if x > 0 else "left", gap=0, color=k)
    for e, n in ((LOW, 2), (HIGH, 0)):
        c.path([(-0.7, y(e)), (0.7, y(e))], color=KEEP, width=2.4)
        electrons(c, 0, y(e), n)
        c.text((0, y(e) + (-0.45 if n else 0.4)), f"−{-round(e)}", pos="center", gap=0, color=KEEP)
    c.text((-1.6, y(-12.5) - 0.42), "0.9", pos="center", gap=0, color=FIRST)
    c.text((2.0, y(-8.6) - 0.35), "0.1", pos="center", gap=0, color=SECOND)
    c.text((-2.0, y(-7.6) + 0.35), "0.1", pos="center", gap=0, color=FIRST)
    c.text((1.6, y(-3.5) + 0.35), "0.9", pos="center", gap=0, color=SECOND)
    c.text((-3.1, 3.2), "first atom", pos="center", gap=0)
    c.text((3.1, 3.2), "second atom", pos="center", gap=0)
    c.view(-4.7, 4.7, -2.95, 3.5)
