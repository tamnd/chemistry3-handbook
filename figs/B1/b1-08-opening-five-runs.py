"""B1, Chapter 8, fig:mmk-opening. The five runs of 1913: the sugar that has been split against the time."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import MARKS, RUN, dot, plain, samples, say
from chb.figlib import FULL, figure


@figure("b1-08-opening-five-runs", size=(FULL, 3.2), kind="graph",
        alt="Split sugar in millimoles per litre against the time in minutes, for five runs with 20.8 to 333 millimoles per litre at the start. All five begin close together. "
            "The run with the least sugar flattens below 20, and the one with the most goes up nearly straight, to 71 after 117 minutes.")
def draw(c):
    page(c, FULL, 3.2)
    at = graph(c, 1.4, 1.35, 9.6, 5.9, (0, 220), (0, 85), range(0, 201, 50), range(0, 81, 20), "time in minutes", "sugar split, in mmol/L", fx=plain, fy=plain)
    rows = samples()
    assert len(rows) == 29
    for s0, colour in RUN.items():
        run = [(t, s0 * x) for s, t, x in rows if s == s0]
        c.path([at(0, 0)] + [at(*p) for p in run], color=colour, width=1.6, dash=MARKS[s0])
        for p in run:
            dot(c, at(*p), colour, 0.095)
        t, y = run[-1]
        side = 135 if s0 == 166.7 else "right"            # the two strongest runs lie on each other
        say(c, at(t, y), f"{s0:g} mmol/L", side, colour, gap=6)
