"""E1, Chapter 7, fig:bak-starch-is-cut. A chain of eight glucose units, cut to pairs and then to single units, as a scheme."""

import math

from _e1_07 import CRUST, chain, page

from chb.figlib import FULL, figure, tint

H = 2.2
R = 0.34
YEAST = "#0F6868"
ROWS = [[8], [2, 2, 2, 2], [1] * 8]
assert {sum(row) for row in ROWS} == {8}


def tool(c, x, y, colour, r=0.62):
    """An enzyme over the chain: a round body with a hollow at its foot."""
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(-50, 231, 5)]
    c.path([*pts, (x - 0.3, y - 0.12), (x + 0.3, y - 0.12)], closed=True, color=colour, width=1.2, fill=tint(colour, 0.75))


@figure("e1-07-starch-is-cut", size=(FULL, H), kind="story",
        alt="Three rows of six-sided tiles, each tile a glucose unit. In the first row eight tiles hang in one chain, and an enzyme of the flour sits on the second joint. "
            "In the second row they are four pairs, and an enzyme of the yeast sits on a joint. In the third row they are eight single tiles.")
def starch_is_cut(c):
    page(c, FULL, H, 0.46)
    step, x0 = 2.35 * R, 3.9
    for row, y, words in zip(ROWS, (4.3, 2.5, 0.8), ("starch", "maltose", "glucose"), strict=True):
        c.text((0.1, y), words, pos="right", gap=0)
        x = x0
        for n in row:
            chain(c, x, y, n, R)
            x += step * n + (0.0 if len(row) == 1 else 0.36 / len(row) * 4)
    tool(c, x0 + 1.5 * step, 5.15, CRUST)
    c.text((x0 + 1.5 * step + 0.75, 5.55), "enzyme of the flour", pos="right", gap=2, color=CRUST)
    tool(c, x0 + 0.5 * step, 3.35, YEAST)
    c.text((x0 + 0.5 * step + 0.75, 3.75), "enzyme of the yeast", pos="right", gap=2, color=YEAST)
    for y in (3.9, 2.1):
        c.path([(0.75, y), (0.75, y - 0.9)], color="ink", width=0.8, arrow="->")
