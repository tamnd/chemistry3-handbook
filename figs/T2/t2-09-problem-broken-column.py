"""T2, Chapter 9, fig:dst-problem-broken-column. Ten thermometers on a good day and today. The readings are invented."""

from _t2_09 import FULL, HEAT, UPPER, dot, graph, page, words

from chb.figlib import figure

GOOD = [82, 84, 87, 90, 93, 96, 99, 102, 105, 107]
TODAY = [84, 86, 89, 92, 94, 96, 97, 97, 101, 104]
assert all(b > a for a, b in zip(GOOD, GOOD[1:], strict=False)) and TODAY[6] == TODAY[7] == 97 and TODAY[0] > GOOD[0] and TODAY[9] < GOOD[9]


@figure("t2-09-problem-broken-column", size=(FULL, 3.4), kind="graph",
        alt="Temperature against the number of the tray. On the good day it climbs at each tray, from 82 to 107 degrees. Today it goes from 84 to 104 "
            "degrees, and trays 7 and 8 both show 97 degrees.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.6, 1.4, 10.4, 7.4), (0.5, 10.5), (80, 110), list(range(1, 11)), [80, 85, 90, 95, 100, 105, 110], "tray", "temperature in °C")
    for run, ink, full in ((GOOD, UPPER, False), (TODAY, HEAT, True)):
        c.path([g(i, t) for i, t in enumerate(run, 1)], color=ink, width=1.0, dash="solid" if full else "dashed")
        for i, t in enumerate(run, 1):
            if full:
                dot(c, g(i, t), ink, r=0.11)
            else:
                c.circle(g(i, t), 0.16 if t == TODAY[i - 1] else 0.11, fill="#FFFFFF", color=ink, width=1.3)
    for y, ink, full, t in ((5.8, UPPER, False, "good day"), (5.2, HEAT, True, "today")):
        if full:
            dot(c, (10.95, y), ink, r=0.11)
        else:
            c.circle((10.95, y), 0.11, fill="#FFFFFF", color=ink, width=1.3)
        words(c, 11.2, y, t, pos="right", colour=ink)
    words(c, 10.85, 2.2, ["invented", "readings"], pos="right", colour="mutedtext")
