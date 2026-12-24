"""F6, Chapter 1, fig:fcm-two-heaps. Copper left in ten pieces of slag from each of two sites, for a problem. The numbers are invented."""

from _f6_01 import COPPER, GREY, SOURCE, figure, page, say

NORTH = (0.4, 0.5, 0.5, 0.6, 0.6, 0.7, 0.7, 0.8, 0.9, 1.3)
SOUTH = (0.3, 0.6, 1.1, 1.8, 2.2, 2.9, 3.6, 4.4, 5.1, 8.0)
X0, X1 = 0.8, 11.0


@figure("f6-01-problem-two-heaps", size=(4.5, 2.0), aspect="auto", kind="graph",
        alt="Two rows of ten dots on a scale from 0 to 9 percent of copper in slag. North, a heap of 300 tons: 0.4, 0.5, 0.5, 0.6, 0.6, 0.7, 0.7, 0.8, 0.9, 1.3. South, a heap of 40 tons: "
            "0.3, 0.6, 1.1, 1.8, 2.2, 2.9, 3.6, 4.4, 5.1, 8.0.")
def heaps(c):
    page(c, 4.5, 2.0)
    at = lambda v: X0 + v / 9 * (X1 - X0)
    for v in range(10):
        c.segment((at(v), 0.95), (at(v), 4.4), color="light", width=0.6)
        say(c, at(v), 0.65, str(v), color=GREY)
    c.segment((X0, 0.95), (X1, 0.95), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.2, "copper left in a piece of slag, in percent of the mass")
    for y, values, colour, words in ((3.1, NORTH, SOURCE, "North: a heap of 300 tons"), (1.4, SOUTH, COPPER, "South: a heap of 40 tons")):
        seen = {}
        for v in values:
            k = seen[v] = seen.get(v, -1) + 1
            c.circle((at(v), y + 0.27 * k), 0.1, color=colour, fill=colour, width=0.4)
        say(c, 5.2, y + 0.75, words, pos="right", color=colour)
