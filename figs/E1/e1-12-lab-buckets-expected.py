"""E1, Chapter 12, fig:pil-buckets-expected. The computed levels of both runs of the jug."""

from _e1 import page
from _e1_12 import ACTIVE, BAND, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HALVE, ADD = [20.0], [10.0]
for _ in range(5):
    HALVE.append(HALVE[-1] / 2)
    ADD.append(ADD[-1] / 2 + 10)
assert all(abs(a - (20 - 10 * 0.5 ** k)) < 1e-12 for k, a in enumerate(ADD)) and all(a < 20 for a in ADD)
assert [round(a, 1) for a in ADD] == [10, 15, 17.5, 18.8, 19.4, 19.7]
assert HALVE[:5] == [20, 10, 5, 2.5, 1.25] and 10 + 5 * 10 == 60


@figure("e1-12-lab-buckets-expected", size=(FULL, 2.55), kind="graph",
        alt="Drops in the jug against the round from 0 to 5. The first run goes down through 20, 10, 5, 2.5 and 1.25. The second goes up through 10, 15, 17.5, 18.8, 19.4 and 19.7 and stays below a dashed "
            "line at 20. A thin straight line, a jug that forgets nothing, leaves the graph at 30.")
def both(c):
    page(c, FULL, 2.55)
    f = ph.Frame(c, (0, 5), (0, 30), box=(1.6, 1.0, 9.0, 5.5))
    f.axes("", "", "", "", xticks=range(6), yticks=(0, 5, 10, 15, 20, 25, 30), over=(0.25, 0.25))
    c.path([f(0, 20), f(5, 20)], color="ink", width=0.8, dash="dashed")
    c.path([f(0, 10), f(2, 30)], color="muted", width=0.8)
    for ys, col, square in ((HALVE, ACTIVE, False), (ADD, BAND, True)):
        c.path([f(k, y) for k, y in enumerate(ys)], color=col, width=1.0)
        for k, y in enumerate(ys):
            p = f(k, y)
            if square:
                c.path([(p[0] - 0.1, p[1] - 0.1), (p[0] + 0.1, p[1] - 0.1), (p[0] + 0.1, p[1] + 0.1), (p[0] - 0.1, p[1] + 0.1)], closed=True, color="white", width=0.4, fill=col)
            else:
                c.circle(p, 0.11, color="white", width=0.4, fill=col)
    words(c, 9.35, f(0, 26.5)[1], "a jug that forgets nothing", pos="right", color="mutedtext")
    c.segment((9.25, f(0, 26.5)[1]), (f(1.72, 26.5)[0], f(0, 26.5)[1]), color="light", width=0.6)
    words(c, 9.35, f(0, 20)[1] + 0.05, "second run, below 20", pos="right", color=BAND)
    words(c, 9.35, f(0, 1.6)[1], "first run, above 0", pos="right", color=ACTIVE)
    words(c, 0.1, 6.15, "drops in the jug", pos="right")
    words(c, 9.35, 0.45, "rounds", pos="left")
