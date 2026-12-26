"""B1, Chapter 10, fig:swe-ends. The outer chains of a tree with 1 to 12 tiers, and the part of all chains that they are."""

from _b1 import page
from _b1_10 import CENTRE, GREY, OTHER, Frame, say
from chb.figlib import FULL, figure

H = 3.3
OUTER = [2 ** (n - 1) for n in range(1, 13)]
ALL = [2 ** n - 1 for n in range(1, 13)]
assert OUTER[-1] == 2048 and ALL[-1] == 4095


@figure("b1-10-ends-count", size=(FULL, H), kind="graph",
        alt="Two graphs over the number of tiers from 1 to 12. In the upper one, with a scale in steps of ten, the dots of the outer chains lie on a straight line from 1 to 2048. In the lower one the part of all chains that lies in the last tier begins at 1, falls to 0.67 with two tiers and 0.57 with three, and stays near one half.")
def f(c):
    page(c, FULL, H)
    up = Frame(c, (1.5, 3.95, 10.2, 7.55), (0.5, 12.5), (1, 10000), (), (1, 10, 100, 1000, 10000), up="outer chains", log=True, words={1000: "1000", 10000: "10,000"})
    low = Frame(c, (1.5, 1.25, 10.2, 2.75), (0.5, 12.5), (0, 1), range(1, 13), (0, 0.5, 1), "number of tiers", "part of all chains in the last tier")
    for n, a in enumerate(OUTER, 1):
        c.circle(up(n, a), 0.09, color="white", width=0.5, fill=CENTRE)
    c.path([low(n, a / b) for n, (a, b) in enumerate(zip(OUTER, ALL, strict=True), 1)], color=OTHER, width=1.8)
    for n, (a, b) in enumerate(zip(OUTER, ALL, strict=True), 1):
        c.circle(low(n, a / b), 0.07, color="white", width=0.5, fill=OTHER)
    p = up(12, 2048)
    say(c, 10.45, p[1], "12 tiers: 2048", CENTRE, "right")
    say(c, 10.45, p[1] - 0.55, "one tier more:", GREY, "right")
    say(c, 10.45, p[1] - 1.05, "twice as many", GREY, "right")
    say(c, 10.45, low(12, 0.5)[1], "one half", OTHER, "right")
