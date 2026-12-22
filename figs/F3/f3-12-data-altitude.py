"""F3, Chapter 12, fig:awt-data-altitude. Mean delta against altitude for the 81 places between 37 and 41 degrees north,
with one line through all and one line for each of the two groups."""

import math

from _f3_12 import HEAVY, LIGHT, MEAN
from _f3_12_rivers import MEANS, STATIONS, fit, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def height(s):
    return 0.3048 * float(STATIONS[s]["altitude_ft"])


BELT = {s: (height(s), m) for s, m in MEANS.items() if 37 <= float(STATIONS[s]["latitude"]) <= 41 and not math.isnan(height(s))}
LOW = [p for p in BELT.values() if p[0] < 500]
HIGH = [p for p in BELT.values() if p[0] > 1000]
RED = sorted((STATIONS[s]["name"].split(" River")[0], *map(round, p)) for s, p in BELT.items() if p[0] < 500 and p[1] < -70)
SLOPE, START = fit(list(BELT.values()))


def slope_and_u(points):
    """The slope for 100 m and its standard uncertainty."""
    a, b = fit(points)
    m = mean([x for x, _ in points])
    s2 = sum((y - a * x - b) ** 2 for x, y in points) / (len(points) - 2)
    return 100 * a, 100 * math.sqrt(s2 / sum((x - m) ** 2 for x, _ in points))


assert (len(BELT), len(LOW), len(HIGH)) == (81, 49, 32) and f"{100 * SLOPE:.1f}" == "-3.8"
assert RED == [("Missouri", 240, -86), ("Mokelumne", 5, -75), ("Sacramento", 146, -86), ("San Joaquin", 0, -79)]
assert [f"{v:.1f}" for v in slope_and_u(LOW) + slope_and_u(HIGH)] == ["1.0", "1.6", "-1.0", "0.5"]
assert f"{mean([y for _, y in LOW if y >= -70]):.0f}" == "-45"


@figure("f3-12-data-altitude", size=(WIDE, 2.8), aspect="auto", kind="graph",
        alt="Mean delta of hydrogen against altitude for 81 places. They make two groups. One lies below 500 metres near minus 50, the other between 1000 "
            "and 3000 metres near minus 110. A steep broken line joins the two. The line inside each group is almost level. Four red dots at low places lie "
            "below their group.")
def data_altitude(c):
    f = ph.Frame(c, (0, 3100), (-150, 0))
    f.axes("", "", xticks=(0, 1000, 2000, 3000), yticks=(-150, -100, -50, 0), over=(0, 0))
    c.text(f(0, 11), "mean $\\delta$ of hydrogen in ‰", pos="right", gap=0)
    c.text(f(3100, -175), "altitude in m", pos="left", gap=0)
    c.path([f(0, START), f(2600, START + 2600 * SLOPE)], color="muted", width=0.9, dash="dashed")
    for group, x0, x1 in ((LOW, 0, 500), (HIGH, 1000, 3000)):
        a, b = fit(group)
        c.path([f(x0, a * x0 + b), f(x1, a * x1 + b)], color=MEAN, width=1.3)
    for x, y in BELT.values():
        red = x < 500 and y < -70
        c.point(f(x, y), color=HEAVY if red else LIGHT, r=2.4 if red else 1.8)
    c.text(f(40, -98), "from high mountains", pos="right", gap=0, color=HEAVY)
    c.text(f(650, -40), "49 low places", pos="right", gap=0, color=MEAN)
    c.text(f(1900, -86), "32 high places", pos="right", gap=0, color=MEAN)
