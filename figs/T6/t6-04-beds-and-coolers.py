"""T6, Chapter 4, section 5. More beds or deeper cooling: two staircases on the enlarged top of the map."""

# names
from _t6 import MADE, REMOVED, mark, page, plot, says, words
from _t6_04 import RISE, cool, end, limit, same

from chb.figlib import FULL, figure
# end

H = 3.45


@figure("t6-04-beds-and-coolers", size=(FULL, H), kind="graph",
        alt="Two enlarged maps from conversion 0.94 to 1. Left: three beds, each with 300 degrees at the inlet. They end at 0.957, 0.987 and 0.988, and the third one brings next to nothing. Right: two beds, the second one with 200 degrees at the inlet. It ends at 0.998.")
def way(c):
    page(c, FULL, H)
    for x0, title, inlets, last in ((1.75, "three beds, all from 300", (300, 300, 300), "0.988"), (8.3, "two beds, the second from 200", (300, 200), "0.998")):
        at = plot(c, (x0, 1.4, x0 + 4.7, 6.9), (190, 430), (0.94, 1.0), (200, 300, 400), (0.94, 0.96, 0.98, 1.0), "temperature, °C", "", grid=True, ytick=lambda v: f"{v:.2f}")
        words(c, x0 + 2.35, 7.95, title)
        limit(c, at, 190, 430, width=1.8)
        x, hot = 0.0, None
        for u in inlets:
            t, y = end(u, x)
            low = max(x, 0.94)
            if hot:
                cool(c, at(hot, x), at(u, x), width=1.7) if x < 0.98 else c.path([at(hot, x), at(u, x)], color=REMOVED, width=1.7)
            c.path([at(u + RISE * (low - x), low), at(t, y)], color=MADE, width=2.6)
            mark(c, *at(t, y), "ink")
            x, hot = y, t
        same(x, float(last), 3)
        words(c, at(hot, x)[0] + 0.15, at(hot, x)[1] + 0.3, last, pos="right")
    says(c, 13.35, 0.25, "computed")
