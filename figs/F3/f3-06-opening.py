"""F3, Chapter 6, fig:prp-opening. The two mean masses of Rayleigh, and the ends of the two bars seen through a lens."""

from _f3_06 import GAP, M1, M2, MEAN, READ, U1, U2, block

from chb.figlib import FULL, figure


@figure("f3-06-opening", size=(FULL * 0.95, 2.3), kind="graph",
        alt="Two long bars that look equally long: nitrogen from the air, 2.3102 grams, and from compounds, 2.2995 grams. To the right a lens shows the "
            "ends of both, 100 times larger. There the first bar is longer by 0.0107 grams. The range at the end of the first is too small to see, "
            "and that of the second is about a tenth of the gap on both sides together. Data: rayleigh-1894.")
def opening(c):
    unit, y1, y2, h = 2.9, 2.55, 0.85, 0.75
    for y, m, colour, name in ((y1, M1, READ, "from the air"), (y2, M2, MEAN, "from compounds")):
        block(c, 0, y, m * unit, h, colour)
        c.text((0, y + h + 0.32), name + f", {m:.4f} g", pos="right", gap=0, color=colour)
    end = M1 * unit
    c.polygon([(end - 0.24, 0.6), (end + 0.16, 0.6), (end + 0.16, 3.55), (end - 0.24, 3.55)], color="muted", width=0.8)
    x0, x1, big = 9.0, 14.6, 250.0                     # the lens: big units for 1 g, from 2.294 g
    c.segment((end + 0.16, 3.55), (x0, 4.1), color="muted", width=0.6)
    c.segment((end + 0.16, 0.6), (x0, 0.0), color="muted", width=0.6)
    c.polygon([(x0, 0), (x1, 0), (x1, 4.1), (x0, 4.1)], color="muted", width=0.9)

    def at(m):
        return x0 + (m - 2.294) * big
    for y, m, u, colour in ((y1, M1, U1, READ), (y2, M2, U2, MEAN)):
        block(c, x0, y, at(m) - x0, h, colour)
        a, b = at(m - u), at(m + u)
        c.segment((a, y + h / 2), (b, y + h / 2), width=1.6)
        for x in (a, b):
            c.segment((x, y + 0.2), (x, y + h - 0.2), width=1.3)
    c.segment((at(M2), y2 + h), (at(M2), 2.35), color="muted", width=0.7, dash="dashed")
    c.arrow((at(M1) - 0.9, 2.1), (at(M1), 2.1), width=0.9)
    c.arrow((at(M2) + 0.9, 2.1), (at(M2), 2.1), width=0.9)
    c.segment((at(M2), 2.1), (at(M1), 2.1), width=0.9)
    c.text(((at(M1) + at(M2)) / 2 + 0.1, 1.55), f"{GAP:.4f} g", pos="right", gap=0)
