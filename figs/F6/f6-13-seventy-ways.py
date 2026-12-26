"""F6, Chapter 13, fig:nmt-seventy. The seventy ways, sorted by the number of tough mice that got the powder."""

from math import comb

from _f6_13 import FULL, GREY, INK, MARK, SLIP, Graph, figure, page, rect, say, tint

WAYS = [comb(4, k) * comb(4, 4 - k) for k in range(5)]
assert WAYS == [1, 16, 36, 16, 1] and sum(WAYS) == 70
WIDTH = 0.95 * FULL


@figure("f6-13-seventy-ways", size=(WIDTH, 2.5), aspect="auto", kind="graph",
        alt="A bar graph of the number of ways against the number of tough mice that got the powder. The bars for 0, 1, 2, 3 and 4 tough mice are 1, 16, 36, 16 and 1 high. The last one is orange.")
def ways(c):
    page(c, WIDTH, 2.5)
    g = Graph(c, (1.0, 1.2, 12.6, 5.7), (-0.6, 4.6), (0, 40))
    g.frame((0, 10, 20, 30, 40), range(5))
    for k, n in enumerate(WAYS):
        col = SLIP if k == 4 else MARK
        rect(c, g.x(k - 0.33), g.y(0), g.x(k + 0.33), g.y(n), col, tint(col, 0.6), 1.1)
        say(c, g.x(k), g.y(n) + 0.3, rf"${comb(4, k)} \times {comb(4, 4 - k)} = {n}$", color=INK)
    say(c, 1.0, 6.05, "ways, of 70", pos="right", color=GREY)
    say(c, 12.6, 0.35, "tough mice among the four that got the powder", pos="left", color=GREY)
    say(c, g.x(4), g.y(1) + 1.1, ["looks like a", "perfect powder"], color=SLIP)
