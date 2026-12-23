"""E1, Chapter 3, fig:tee-day. A day with three meals, and the same day with four snacks between them."""

from _e1 import tint
from _e1_03 import ACID, HYDROXIDE, STRUT, film_ph, minutes_below

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

MEALS, SNACKS = (7.5, 12.5, 18.5), (10.0, 14.5, 16.0, 21.0)
DAYS = (("three meals", MEALS, HYDROXIDE), ("three meals and four snacks", MEALS + SNACKS, ACID))
assert [round(minutes_below([60 * t for t in d[1]])) for d in DAYS] == [25, 57]


@figure("e1-03-a-day-of-meals", size=(FULL, 2.75), kind="graph",
        alt="The pH in the film from 6 in the morning to midnight, twice. With three meals there are three short falls below 5.5. With four snacks more there are seven.")
def day(c):
    for k, (words, times, colour) in enumerate(DAYS):
        y = 3.3 - 3.3 * k
        f = ph.Frame(c, (6, 24), (4.8, 7.3), box=(0, y, 12.2, y + 2.1))
        c.path([f(6, 4.8), f(24, 4.8), f(24, 5.5), f(6, 5.5)], closed=True, color=None, fill=tint("#6B7280", 0.8), layer=BACK)
        f.axes(None, None, xticks=[6, 9, 12, 15, 18, 21, 24], yticks=[5.5, 7.0])
        c.path([f(6 + t / 60, film_ph(360 + t, [60 * m for m in times])) for t in range(0, 1081, 2)], color=colour, width=1.4)
        c.text((0.1, y + 2.45), STRUT + words, pos="right", gap=0)
        c.text((12.2, y + 2.45), STRUT + f"{len(times)} falls", pos="left", gap=0, color=colour)
    c.text((6.1, -0.95), STRUT + "hour of the day")
    c.view(-0.95, 12.5, -1.2, 6.1)
