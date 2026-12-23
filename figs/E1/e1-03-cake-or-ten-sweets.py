"""E1, Chapter 3, fig:tee-ten. Ten sweets at once and ten sweets one by one, with the minutes under pH 5.5."""

from _e1 import tint
from _e1_03 import ACID, HYDROXIDE, STRUT, film_ph, minutes_below

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

DAYS = (("all ten at four o'clock", [0] * 10, ACID), ("one each quarter of an hour", [15 * k for k in range(10)], HYDROXIDE))
SUM = [minutes_below(d[1]) for d in DAYS]
assert [round(v) for v in SUM] == [8, 82]


@figure("e1-03-cake-or-ten-sweets", size=(FULL, 3.1), kind="graph",
        alt="Two curves of pH against time for three hours. With ten sweets at once there is one fall below 5.5, eight minutes long. With one sweet each quarter of an hour "
            "there are ten falls, together 82 minutes.")
def ten(c):
    for k, (words, times, colour) in enumerate(DAYS):
        y = 3.75 - 3.75 * k
        f = ph.Frame(c, (0, 180), (4.8, 7.3), box=(0, y, 12.2, y + 2.5))
        c.path([f(0, 4.8), f(180, 4.8), f(180, 5.5), f(0, 5.5)], closed=True, color=None, fill=tint("#6B7280", 0.8), layer=BACK)
        f.axes(None, None, xticks=[0, 60, 120, 180], yticks=[5.5, 7.0], xticklabels=["4\\,\\mathrm{pm}", "5\\,\\mathrm{pm}", "6\\,\\mathrm{pm}", "7\\,\\mathrm{pm}"])
        c.path([f(t / 2, film_ph(t / 2, times)) for t in range(0, 361)], color=colour, width=1.6)
        c.text((0.1, y + 2.85), STRUT + words, pos="right", gap=0)
        c.text((12.2, y + 2.85), STRUT + f"{SUM[k]:.0f} minutes below 5.5", pos="left", gap=0, color=colour)
    c.view(-0.95, 12.5, -0.75, 7.1)
