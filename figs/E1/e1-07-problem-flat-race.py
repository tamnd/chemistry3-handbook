"""E1, Chapter 7, fig:bak-problem-flat-race. Three open bottles of cola: two in the kitchen, opened 12 hours apart, and one in the cold."""

import math

from _e1_07 import page, ph

from chb.figlib import WIDE, figure

H = 2.8
START, LEFT = 3.0, 0.40                                              # g and the share after a day at 23 °C, as in fig:bak-cola-loses-mass
LINES = (("A", 18, 24, "#BE123C"), ("B", 6, 24, "#B45309"), ("C", 24, 60, "#1D4ED8"))  # name, hours open at Tuesday noon, hours for the share
HOURS = [i / 4 for i in range(193)]


def held(hours, day):
    return START * LEFT ** (hours / day)


assert round(held(18, 24), 1) == 1.5 and round(held(6 + 12, 24), 1) == 1.5
assert round(24 * math.log(0.5) / math.log(LEFT)) == 18 and round(60 * math.log(0.5) / math.log(LEFT)) == 45


@figure("e1-07-problem-flat-race", size=(WIDE, H), kind="graph",
        alt="A graph of the gas in three bottles from Tuesday noon to Thursday noon. A falls from 1.5 g to 0.2 g. B falls from 2.4 g to 0.4 g and reaches 1.5 g at midnight. C "
            "falls from 2.1 g to 1.0 g, less steeply than the other two.")
def problem_flat_race(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 48), (0, 3), box=(0.9, 1.35, 9.4, 6.0))
    f.axes("", "", xticks=(0, 12, 24, 36, 48), xticklabels=("", "", "", "", ""), yticks=(0, 1, 2, 3), over=(0.2, 0.25))
    for x in (12, 24, 36, 48):
        c.segment(f(x, 0), f(x, 3), color="#D4D4D8", width=0.4)
    for y in (0.5, 1, 1.5, 2, 2.5, 3):
        c.segment(f(0, y), f(48, y), color="#D4D4D8", width=0.4)
    c.text((0.9, 6.6), "gas in the drink (g)", pos="right", gap=2)
    for x in (0, 12, 24, 36, 48):
        c.text((f(x, 0)[0], 0.95), "midnight" if x % 24 else "noon", size="footnotesize")
    for x, name in ((6, "Tuesday"), (24, "Wednesday"), (42, "Thursday")):
        c.text((f(x, 0)[0], 0.3), name, color="mutedtext")
    for name, age, day, colour in LINES:
        c.path([tuple(p) for p in f.pts(HOURS, [held(h + age, day) for h in HOURS])], color=colour, width=1.6)
        c.text(f(34, held(34 + age, day)), name, pos="below left" if name == "A" else "above right", gap=2, color=colour)
