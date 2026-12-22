"""F1, Chapter 3, fig:bal-chapter-map. The table that sends the column to zero, and six things that follow from it."""

import math

from _f1_03 import BLUE, CHO, FAMILY, FLAME, GREEN, PROPANE, RED, VIOLET, check, excess, grid

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

NU = check(FLAME, (-1, -5, 3, 4), CHO)
assert excess(PROPANE, NU) == [0, 0, 0] and 100 / 5 == 20 and FAMILY[5][1] == -5


@figure("f1-03-chapter-map", size=(FULL, 3.5), kind="drawing",
        alt="In the middle the atom table of propane times the column -1, -5, 3, 4 gives a column of zeros. Around it are six small pictures: a scale with charges, a table "
            "with ones on its diagonal, blue and green boxes, four burette readings with one marked, two arrows with their sum, and two curves with a flat sum.")
def chapter_map(c):
    p = grid(c, (6.3, 7.9), PROPANE, dx=0.85, dy=0.8, size="footnotesize")
    q = grid(c, (11.2, 8.3), [[v] for v in NU], dy=0.8, size="footnotesize", shade={(i, 0): BLUE for i in range(4)})
    grid(c, (14.1, 7.9), [[0], [0], [0]], dy=0.8, size="footnotesize")
    c.label((12.65, p(1, 0)[1]), "=", pos="center")
    assert q(0, 0) == (11.2, 8.3)
    c.text((10.3, 5.05), "one table, one column, and zero", pos="center")
    # above: charge, steps, free numbers
    c.segment((0.5, 12.0), (4.5, 12.0), color="ink", width=1.4)
    c.polygon([(2.5, 12.0), (2.15, 11.3), (2.85, 11.3)], color="ink", width=1.1)
    for x, s, col in ((0.8, "+", RED), (1.5, "+", RED), (3.5, "-", BLUE), (4.2, "-", BLUE)):
        c.circle((x, 12.38), 0.3, fill="white", color=col, width=1.1)
        c.label((x, 12.38), s, pos="center", color=col, size="footnotesize")
    c.text((2.5, 10.4), "a row for the charge", pos="center")
    grid(c, (8.9, 12.6), [[1, 0, 0, "a"], [0, 1, 0, "b"], [0, 0, 1, "c"]], dx=0.85, dy=0.62, size="footnotesize", shade={(i, i): BLUE for i in range(3)})
    c.text((10.3, 10.4), "steps with the rows", pos="center")
    for i in range(7):
        col = BLUE if i < 5 else GREEN
        c.polygon([(15.5 + 0.75 * i, 11.6), (16.1 + 0.75 * i, 11.6), (16.1 + 0.75 * i, 12.2), (15.5 + 0.75 * i, 12.2)], color=col, fill=col, width=1.0)
    c.text((18.0, 10.4), "how many are free", pos="center")
    # below: the burette, sums of reactions, conserved sums
    f = pl.Frame(c, (0, 8), (0, 110), box=(0.6, 0.9, 4.6, 3.4))
    f.axes("", "V", "", "", xticks=(), yticks=(), over=0.2)
    for k in (1, 3, 5, 7):
        c.circle(f(k, 100 / k), 0.13, color=GREEN if k == 5 else "muted", fill=GREEN if k == 5 else "white", width=1.1)
    c.segment(f(0, 20), f(8, 20), color=GREEN, width=1.0, dash="dashed")
    c.text((2.5, 0), "the experiment chooses", pos="center")
    c.arrow((8.2, 1.2), (10.1, 3.2), color=BLUE, width=1.5)
    c.arrow((10.3, 3.2), (12.2, 2.0), color=VIOLET, width=1.5)
    c.arrow((8.3, 1.1), (12.1, 1.8), color=RED, width=1.8)
    c.text((10.3, 0), "reactions add up", pos="center")
    g = pl.Frame(c, (0, 4), (0, 1.25), box=(16.0, 0.9, 20.0, 3.4))
    g.axes("t", "", "", "", xticks=(), yticks=(), over=0.2)
    c.curve(g.fn(lambda t: math.exp(-t), 0, 3.9), color=BLUE, width=1.4)
    c.curve(g.fn(lambda t: 1 - math.exp(-t), 0, 3.9), color=VIOLET, width=1.4)
    c.segment(g(0, 1), g(3.9, 1), color=RED, width=1.8)
    c.text((18.0, 0), "sums that stay", pos="center")
    c.view(-0.2, 21.0, -0.5, 13.3)
