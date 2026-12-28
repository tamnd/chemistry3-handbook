"""M3, Chapter 13. The clay bar at the edge of the table under a paperback, and the empty sheet of the lab."""

import math

from _m3 import BACK, CERAMIC, GREY, LINE, MARK, PULL, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-lab-clay-bar", size=(FULL, 3.4), kind="apparatus",
        alt="On the left a bar of clay lies on a table. Four centimetres of it are under a light paperback whose edge is level with "
            "the edge of the table, and eight centimetres stick out over the edge and sag. Behind the free end stands a box with a "
            "sheet of lined paper. A second sheet is taped to the floor below. On the right is an empty graph for the height of the "
            "end, with steps of ten for the time: 1, 10, 100 and 1000 minutes.")
def views(c):
    page(c, FULL, 3.4)
    s, E, T, F = 0.36, 5.3, 4.7, 1.35
    rect(c, 0.4, T - 0.35, E, T, colour=LINE, fill="#C9A77A")
    rect(c, 0.9, F, 1.25, T - 0.35, colour=LINE, fill="#C9A77A")
    rect(c, 4.5, F, 4.85, T - 0.35, colour=LINE, fill="#C9A77A")
    c.segment((0.4, F), (9.9, F), color=LINE, width=1.4)
    rect(c, E + 2.35, F, E + 4.2, T + 0.55, colour=LINE, fill="#EADBC4", layer=BACK)
    rect(c, E + 2.5, T - 8.5 * 0.5 * s, E + 4.05, T + 0.35, colour=GREY, fill="#ffffff", layer=BACK)
    for k in range(0, 9):
        c.segment((E + 2.5, T - 0.5 * s * k), (E + 4.05, T - 0.5 * s * k), color="#93C5FD", width=0.8, layer=BACK)
    def bar(sag):
        """The outline of the bar, 12 cm long and 1 cm high, when its end hangs down by sag cm. The shape is that of a sagging arm with an even load."""
        d = lambda u: -sag * (u**4 - 4 * u**3 + 6 * u**2) / 3
        top = [(E + 8 * s * u, T + s * (1 + d(u))) for u in (i / 40 for i in range(41))]
        low = [(E + 8 * s * u, T + s * d(u)) for u in (i / 40 for i in range(41))]
        return [(E - 4 * s, T), (E - 4 * s, T + s), *top, *reversed(low)]
    c.path(bar(0), closed=True, color=GREY, width=1.0, dash="dashed")
    c.path(bar(1.6), closed=True, color=LINE, width=1.1, fill=tint(CERAMIC, 0.45))
    tilt = math.atan2(1.0, 9.0)
    co, si = math.cos(tilt), math.sin(tilt)
    Q = lambda u, v: (E - 4 * s + s * (u * co - v * si), T + s * (1 + u * si + v * co) + 0.02)
    right = (4 + 1.6 * si) / co
    c.path([Q(-9, 0), Q(right - 1.6 * si, 0), Q(right, 1.6), Q(-9, 1.6)], closed=True, color=LINE, width=1.1, fill="#93B4D8")
    for v in (0.45, 0.8, 1.15):
        c.path([Q(-8.8, v), Q(right - 0.5, v)], color="#ffffff", width=0.7)
    c.segment((E, T + 0.05), (E, T + 1.75), color=PULL, width=0.9, dash="dashed")
    words(c, E, T + 2.0, "book and table: one edge", colour=PULL)
    words(c, 0.4, T + 1.35, "light paperback", pos="right", gap=0)
    c.path([(E, T - 0.75), (E + 8 * s, T - 0.75)], arrow="<->", color=PULL, width=1.2)
    words(c, E + 1.05, T - 1.1, "8 cm", colour=PULL)
    words(c, E + 2.45, T + 1.05, "lined paper", pos="right", gap=0)
    rect(c, E + 0.4, F, E + 4.0, F + 0.07, colour=GREY, fill="#ffffff")
    for u in (E + 0.4, E + 4.0):
        c.segment((u - 0.2, F + 0.05), (u + 0.2, F + 0.05), color=CERAMIC, width=3.0, layer=MARK)
    words(c, E + 2.2, F - 0.35, "sheet, taped to the floor")
    x0, y0, x1, y1 = 10.55, 2.35, 13.1, 6.3
    rect(c, x0, y0, x1, y1, colour=GREY, width=0.8, fill="#ffffff", layer=BACK)
    c.path([(x0, y1 + 0.1), (x0, y0), (x1 + 0.1, y0)], color=LINE, width=1.3)
    for p in range(4):
        x = x0 + 0.2 + 0.7 * p
        c.segment((x, y0), (x, y1), color="light", width=0.8, layer=BACK)
        words(c, x, y0 - 0.33, str(10**p))
    words(c, (x0 + x1) / 2, y0 - 0.85, "minutes", colour="mutedtext")
    words(c, x0 - 0.1, y1 + 0.55, "height of the end", pos="right", gap=0, colour="mutedtext")
    says(c, 13.2, 0.3, "drawn")
