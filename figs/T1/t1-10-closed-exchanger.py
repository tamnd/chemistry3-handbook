"""T1, Chapter 10, Section 4. A heat exchanger with both flows, and the same one with the cold side closed."""

from _t1_10 import ENERGY, FULL, GREY, MARK, WATER, arrow, curve, figure, page, panel, plot, rect, tint, words

H = 3.5


def shut(c, x, y, s=0.26):
    """A closed valve: two filled triangles."""
    for d in (-1, 1):
        c.path([(x + d * s, y - 0.62 * s), (x + d * s, y + 0.62 * s), (x, y)], closed=True, width=1.1, fill="ink", layer=MARK)


@figure("t1-10-closed-exchanger", size=(FULL, H), kind="drawing",
        alt="Left: a heat exchanger. Heat comes in from below, a cold liquid flows in and out again and carries it away. The small graph under it shows a flat temperature. Right: the same exchanger with a closed valve at each end of the cold side. Heat still comes in and no arrow leads out. The small graph shows a temperature that climbs out of the picture.")
def way(c):
    page(c, FULL, H)
    for k, title in enumerate(("in is out", "in, and no way out")):
        x = 0.1 + 6.7 * k
        panel(c, x, 0.1, x + 6.5, 8.75, title)
        rect(c, x + 1.7, 5.9, x + 4.8, 7.3, width=1.2, fill=tint(WATER, 0.72) if k == 0 else tint(ENERGY, 0.78))
        words(c, x + 3.25, 6.6, "cold liquid" if k == 0 else "liquid, closed in")
        if k == 0:
            arrow(c, [(x + 0.3, 6.6), (x + 1.65, 6.6)], "mass", WATER)
            arrow(c, [(x + 4.85, 6.95), (x + 6.2, 6.95)], "mass", WATER)
            arrow(c, [(x + 4.85, 6.3), (x + 6.2, 6.3)], "energy")
            words(c, x + 5.55, 5.8, "heat out", colour=ENERGY)
        else:
            for x0, x1, xv in ((0.4, 1.7, 1.05), (4.8, 6.1, 5.45)):
                c.segment((x + x0, 6.6), (x + x1, 6.6), width=1.4)
                shut(c, x + xv, 6.6)
            words(c, x + 5.5, 7.15, "shut", colour=GREY)
        for d in (2.4, 3.25, 4.1):
            arrow(c, [(x + d, 4.75), (x + d, 5.8)], "energy")
        words(c, x + 4.4, 5.2, "heat in", pos="right", colour=ENERGY)
        at = plot(c, (x + 0.8, 1.05, x + 5.6, 3.3), (0, 10), (0, 10), (), (), "time", "temperature", drop=0.4)
        if k == 0:
            curve(c, at, lambda t: 3.5, 0, 9.8, ENERGY)
        else:
            curve(c, at, lambda t: 3.5 if t < 2 else 3.5 + 0.85 * (t - 2), 0, 9.6, ENERGY, n=96)
            c.segment(at(2, 0), at(2, 3.5), color="muted", width=0.7, dash="dashed")
            words(c, at(2.2, 0)[0], at(0, 1.1)[1], "valves shut", pos="right", colour=GREY)
