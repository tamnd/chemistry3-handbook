"""T3, Chapter 10, fig:lca-per-day. Kilograms for one day of wearing against the number of days."""

from _t3 import ENERGY, MASS, page, says, words
from _t3_10 import Paper, dot, per_day

from chb.figlib import figure


@figure("t3-10-per-day-of-wearing", size=(5.3, 3.1), kind="graph", aspect="auto",
        alt="Two curves that fall steeply and then flatten, against the number of days of wearing from 9 to 100. With the dryer: 0.35 kilograms for each day after 10 days, 0.077 after 50, 0.043 after 100. With a line in place of the dryer the curve lies a little lower.")
def fig(c):
    page(c, 5.3, 3.1)
    f = Paper(c, (1.6, 13.0), (1.85, 6.9), (0, 105), (0, 0.4))
    f.left([0, 0.1, 0.2, 0.3, 0.4], "kg CO$_2$e for one day of wearing")
    f.bottom([0, 10, 25, 50, 75, 100], "days on which it is worn")
    for line, ink, dash in ((False, ENERGY, "solid"), (True, MASS, "dashed")):
        c.path([f.at(d, per_day(d, line)) for d in [9 + 0.5 * i for i in range(185)]], color=ink, width=1.6, dash=dash)
    for d, dx in ((10, 0.2), (50, 0.0), (100, -0.35)):
        p = f.at(d, per_day(d))
        dot(c, p, colour=ENERGY)
        words(c, p[0] + dx + (0.1 if d == 10 else 0), p[1] + (0.1 if d == 10 else 0.4), f"{per_day(d):.2f}" if d == 10 else f"{per_day(d):.3f}", pos="right" if d == 10 else "center")
    c.segment((6.6, 5.9), (7.4, 5.9), color=ENERGY, width=1.6)
    words(c, 7.5, 5.9, "each wash, then the dryer", pos="right")
    c.segment((6.6, 5.3), (7.4, 5.3), color=MASS, width=1.6, dash="dashed")
    words(c, 7.5, 5.3, "each wash, then a line", pos="right")
    says(c, 13.2, 0.25, "computed for a wash after every second day")
