"""B2, Chapter 7, fig:cit-problem-stores. Three stores from which 5 percent leave in each turn."""

from _b2_07 import FULL, SMALL, Frame, figure, page, say

H = 2.7


@figure("b2-07-problem-three-stores", size=(FULL, H), kind="graph",
        alt="Helpers against turns from 0 to 80, three curves from 100. A falls through 50 near turn 13 and goes on to nearly 0. B falls and comes to rest near 40. C stays at 100.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 80), (0, 120), (1.5, 1.15, 12.4, 5.75))
    f.axes(range(0, 81, 10), (0, 20, 40, 60, 80, 100), "turns", "helpers in the circle")
    for t, new, dash, at in (("A", 0, "solid", (27, 33)), ("B", 2, "dashed", (27, 63)), ("C", 5, "solid", (27, 107))):
        row = [100.0]
        for _ in range(80):
            row.append(row[-1] * 0.95 + new)
        c.path([f(n, v) for n, v in enumerate(row)], width=1.8, dash=dash)
        say(c, *f(*at), t)
        assert t != "B" or abs(row[-1] - 41) < 0.05
    say(c, 12.6, 6.2, "computed for a model", "left", "mutedtext", SMALL)
