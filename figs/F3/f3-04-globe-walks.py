"""F3, Chapter 4, fig:tru-globe-walks. The weighings of Rayleigh's globe, empty and full, in the order of the days."""

from _f3_04 import EMPTY, FILLED, LATER, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOW_EMPTY, LOW_FULL = 2.9080, 0.5320
DATES = ((0, "24 Sep"), (5, "29 Sep"), (10, "4 Oct"), (13, "7 Oct"), (17, "11 Oct"), (21, "15 Oct"))


@figure("f3-04-globe-walks", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Weights in milligrams above a fixed value against the date, from 24 September to 15 October 1892. The eight empty "
            "weighings go up and down between 0.7 and 1.4 before 4 October and lie near 2.4 after 7 October. The seven full "
            "ones lie between 0.2 and 0.4 before and between 1.6 and 2.0 after. A band marks the days when the tap got new grease.")
def globe_walks(c):
    f = ph.Frame(c, (-0.8, 24.5), (0, 3))
    c.path([f(10.25, 0), f(12.75, 0), f(12.75, 3), f(10.25, 3)], closed=True, color="light", fill="light", width=0.1)
    c.text(f(11.5, 0.42), "new", pos="center", size="footnotesize")
    c.text(f(11.5, 0.2), "grease", pos="center", size="footnotesize")
    c.path([f(-0.8, 3), f(-0.8, 0), f(24.5, 0)], width=0.5)
    for k in range(4):
        c.label(f(-0.8, k), str(k), pos="left", size="footnotesize", tick=True)
    for d, name in DATES:
        c.segment(f(d, 0), f(d, -0.07), width=0.5)
        c.text(f(d, -0.25), name, pos="center", size="footnotesize")
    c.text(f(-0.8, 3.22), "weights on the side of the globe, in mg above the fixed value", pos="right", gap=0)
    for rows, low, colour, name in ((EMPTY, LOW_EMPTY, LATER, "empty"), (FILLED, LOW_FULL, READ, "full")):
        points = [f(d, 1000 * (w - low)) for d, w in rows]
        assert all(0 < 1000 * (w - low) < 3 for d, w in rows)
        c.path(points, color=colour, width=0.8, dash="dashed")
        for p in points:
            c.point(p, color=colour, r=2.6)
        c.text((points[-1][0] + 0.25, points[-1][1]), name, pos="right", gap=0, color=colour)
