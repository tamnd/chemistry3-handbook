"""P6, Chapter 12, fig:ups-rna. A hairpin of RNA under a pull: closed, half open and open."""

from _p6_12 import ENERGY, FULL, GREY, SMALL, WAY, arrow, page, pairs, sin, words

from chb.figlib import figure


@figure("p6-12-rna-opens", size=(FULL, 2.9), kind="structure",
        alt="Three states of a thread with ten pairs. Closed: two strands side by side with ten rungs and a loop at the top. Half "
        "open: five rungs are left, the lower strands spread. Open: one long thread without a rung. Arrows pull at both ends.")
def f(c):
    page(c, FULL, 2.9)
    for i, (n, s) in enumerate(((0, "closed: 10 pairs"), (5, "half open: 5 pairs"))):
        x = 1.9 + 3.5 * i
        a, b = pairs(c, x, 2.4, 10, n, gap=0.3, spread=0.8)
        for p, d in ((a, -1), (b, 1)):
            arrow(c, (p[0] + 0.05 * d, p[1]), (p[0] + 0.62 * d, p[1]), color=ENERGY, width=1.8)
        words(c, x, 1.2, s)
    y, x0, x1 = 3.1, 8.2, 12.5
    c.path([(x0 + (x1 - x0) * j / 80, y + 0.09 * sin(j * 0.75)) for j in range(81)], color=WAY, width=2.4)
    arrow(c, (x0 - 0.05, y), (x0 - 0.62, y), color=ENERGY, width=1.8)
    arrow(c, (x1 + 0.05, y), (x1 + 0.62, y), color=ENERGY, width=1.8)
    words(c, 10.35, 1.2, "open: one thread")
    c.segment((2.2, 4.5), (3.0, 6.1), color=GREY, width=0.6)
    words(c, 2.4, 6.35, "a pair, held by hydrogen bonds", pos="right", size=SMALL)
