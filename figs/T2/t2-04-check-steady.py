"""T2, Chapter 4, fig:mfx-check-steady. Four profiles in a film, for the check question: a straight fall, a level line, a sagging curve and a line with a kink."""

from _t2 import MOLECULES, page, words
from _t2_04 import graph

from chb.figlib import FULL, figure

LINES = {"P": lambda x: 0.9 - 0.7 * x, "Q": lambda x: 0.55, "R": lambda x: 0.1 + 0.8 * (1 - x) ** 2.4,
         "S": lambda x: 0.9 - 0.4 * min(x, 1 / 3) * 3 if x < 2 / 3 else 0.5 - 0.4 * (3 * x - 2)}


@figure("t2-04-check-steady", size=(FULL, 2.1), kind="graph",
        alt="Four small graphs of a concentration across a film. P falls on a straight line, Q is level, R sags below the straight "
            "line, and S falls, stays level in the middle, and falls again.")
def views(c):
    page(c, FULL, 2.1)
    for k, (name, f) in enumerate(LINES.items()):
        x = 0.8 + 3.25 * k
        g = graph(c, (x, 1.0, x + 2.5, 4.2), (0, 1), (0, 1), [], [])
        c.path([g(i / 60, f(i / 60)) for i in range(61)], color=MOLECULES, width=1.9)
        words(c, x + 1.25, 4.6, name)
        words(c, x + 1.25, 0.5, "place in the film", colour="mutedtext")
