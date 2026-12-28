"""T3, Chapter 10, fig:lca-rounds. The electricity after each round."""

from _t3 import MASS, ROUND, page, says, words
from _t3_10 import LOOP, Paper, dot, rounds

from chb.figlib import figure


@figure("t3-10-rounds-stand-still", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Points for the kilowatt hours after 0 to 6 rounds: 4.00, 5.40, 5.62, 5.67, and then no change that one can see. A dashed line at 5.68. Beside the first arrows the steps: 1.40, 0.22, 0.05.")
def fig(c):
    page(c, 5.3, 3.0)
    f = Paper(c, (1.4, 13.0), (1.5, 6.7), (-0.3, 6.4), (3.6, 6.0))
    f.left([4, 5, 6], "kWh for one product")
    f.bottom([0, 1, 2, 3, 4, 5, 6], "rounds")
    y = f.at(0, LOOP[0])[1]
    c.segment((1.4, y), (13.0, y), color="ink", width=0.9, dash="dashed")
    words(c, 12.9, y + 0.3, f"{LOOP[0]:.2f} kWh", pos="left")
    for n in range(7):
        e = rounds(n)[0]
        p = f.at(n, e)
        if n < 3:
            q = f.at(n + 1, e)
            r = f.at(n + 1, rounds(n + 1)[0])
            c.segment(p, q, color=ROUND, width=0.8, dash="dotted")
            c.segment(q, r, color=ROUND, width=1.6)
            words(c, q[0] + 0.12, (q[1] + r[1]) / 2 - (0.0 if n == 0 else 0.25), f"+{rounds(n + 1)[0] - e:.2f}", pos="right", colour=ROUND)
        dot(c, p, colour=MASS)
        if n == 0:
            words(c, p[0] + 0.15, p[1] - 0.3, f"{e:.2f}", pos="right")
    says(c, 13.2, 0.35, "computed with our round numbers")
