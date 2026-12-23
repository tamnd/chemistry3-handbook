"""F3, Chapter 13, fig:con-misses-and-limits. The first five and the last five distances: how far off, and how sure."""

from _f3_13 import DOUBT, READ, tint
from _f3_13b import EARLY, LATE

from chb.figlib import FULL, figure


@figure("f3-13-misses-and-limits", size=(FULL, 1.75), kind="graph",
        alt="Four bars in thousand kilometres. The first five results are 201 from the length of today and their limits are 58 wide to each side. "
            "The last five are 83 away and their limits are 6.4 wide to each side.")
def misses_and_limits(c):
    x0, u = 5.9, 0.028
    for k, (when, (miss, half)) in enumerate((("first five, 1895 to 1931", EARLY), ("last five, 1959 to 1961", LATE))):
        y = 3.55 - 1.9 * k
        c.text((0, y - 0.3), when, pos="right", gap=0)
        for j, (value, colour, word) in enumerate(((miss, READ, "off by"), (half, DOUBT, "limits"))):
            v = y - 0.6 * j
            c.text((x0 - 0.15, v), word, pos="left", gap=0, color=colour)
            c.polygon([(x0, v - 0.2), (x0 + u * value, v - 0.2), (x0 + u * value, v + 0.2), (x0, v + 0.2)], fill=tint(colour, 0.35), color=colour, width=0.8)
            c.text((x0 + u * value + 0.15, v), f"{value:.0f}" if value > 10 else f"{value:.1f}", pos="right", gap=0)
    c.segment((x0, 0.7), (x0, 3.85), width=0.8)
    c.text((0, 0.2), "Means, in thousand kilometres. The limits go so far to each side.", pos="right", gap=0)
