"""S14, Chapter 6, fig:shp-balloons-two-three-four. Two, three and four balloons at computed places."""

from _s14 import page
from _s14_06 import balloons

from chb.figlib import FULL, domains, figure


@figure("s14-06-balloons-two-three-four", size=(FULL, 1.95), kind="molecule-3d",
        alt="Three bunches of balloons that are tied at one point. Two balloons lie on one line, 180 degrees. Three lie in one plane, 120 "
            "degrees. Four stand in space: one points up, and three point down and outward, 109.5 degrees.")
def bunches(c):
    page(c, FULL, 1.95)
    for n, x, y, t, tl, s, name, a in ((2, 2.1, 2.6, 0, 0, 1.0, "on one line", "180"), (3, 6.75, 2.3, 0, 0, 1.0, "in one plane", "120"),
                                       (4, 11.35, 2.35, 36, 14, 1.0, "not in one plane", "109.5")):
        balloons(c, domains.directions(n)[0], t, tl, s, (x, y))
        c.text((x, 0.62), name, size="small")
        c.label((x, 0.22), rf"{a}^\circ", pos="center", size="small")
