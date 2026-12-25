"""B1, Chapter 9, fig:inh-new. New enzyme after a pause of two days: replaced by chance, and in a queue of ten days."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import plain, say
from chb.figlib import FULL, figure

PAUSE, LIFE = 2, 10


def chance(t):
    return 1 - 0.9 ** max(t - PAUSE, 0)


def queue(t):
    return min(max(t - PAUSE, 0) / LIFE, 1)


@figure("b1-09-new-ones-come", size=(FULL, 2.9), kind="graph",
        alt="The share of cells with working enzyme against days from 0 to 16. Both lines stay at 0 for two days. The line of the queue then climbs straight to 100 percent at day 12. The curve of chance is at 65 percent on day 12 and "
            "at 77 percent on day 16. Two open rings stand at day 2, nothing, and at day 12, all.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.5, 1.35, 9.0, 5.0, (0, 16), (0, 1.08), (0, 2, 4, 6, 8, 10, 12, 14, 16), (0, 0.25, 0.5, 0.75, 1), "days after the inhibitor has gone", "share of the cells with working enzyme", fx=plain, fy=plain)
    days = [16 * k / 160 for k in range(161)]
    assert [round(chance(PAUSE + d), 2) for d in (3, 7, 10)] == [0.27, 0.52, 0.65] and [round(queue(PAUSE + d), 2) for d in (3, 7, 10)] == [0.3, 0.7, 1.0]
    c.path([at(d, chance(d)) for d in days], color="#1D4ED8", width=2.2, dash="dashed")
    c.path([at(d, queue(d)) for d in days], color="#0F6868", width=2.2)
    for p in ((2, 0), (12, 1)):
        c.circle(at(*p), 0.15, n=36, fill="white", color="ink", width=1.7)
    x = at(16, 0)[0] + 0.15
    say(c, (x, at(0, 1)[1]), "in a queue", "right", "#0F6868")
    say(c, (x, at(0, chance(16))[1]), "by chance", "right", "#1D4ED8")
    say(c, at(12, 1), "paper of 1975", 300, "ink", gap=9)
