"""T6, Chapter 6, fig:rwy-check-pancake. Check question: the same amount as a cube, as a flat plate and as eight small cubes."""

from _t6 import TANK, page, says, tint, words
from _t6_06 import cube, same

from chb.figlib import FULL, figure


@figure("t6-06-check-pancake", size=(FULL, 2.5), kind="drawing",
        alt="The same volume in three shapes. P is one cube with an edge of 2. Q is a flat plate, 4 long, 4 wide and one half high. "
            "R is eight small cubes with an edge of 1 that stand apart.")
def views(c):
    page(c, FULL, 2.5)
    cube(c, 0.7, 2.1, 1.4, TANK)
    d = 0.35
    x, y, a, b, h = 3.5, 2.1, 2.8, 2.8, 0.35
    f = tint(TANK, 0.8)
    c.path([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], closed=True, color=TANK, width=1.4, fill=f)
    c.path([(x, y + h), (x + d * b, y + h + d * b), (x + a + d * b, y + h + d * b), (x + a, y + h)], closed=True, color=TANK, width=1.4, fill=tint(TANK, 0.88))
    c.path([(x + a, y), (x + a + d * b, y + d * b), (x + a + d * b, y + h + d * b), (x + a, y + h)], closed=True, color=TANK, width=1.4, fill=tint(TANK, 0.7))
    for i in range(4):
        for j in range(2):
            cube(c, 8.6 + 1.08 * i, 2.1 + 1.4 * j, 0.7, TANK)
    for x, t in ((1.4, "P"), (4.9, "Q"), (10.6, "R")):
        words(c, x, 1.45, t)
    same(2 ** 3, 4 * 4 * 0.5, 9)
    words(c, 6.73, 5.75, "the same amount, three times", colour="mutedtext")
    says(c, 13.2, 0.35, "drawn, equal volumes")
