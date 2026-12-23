"""E1, Chapter 1, fig:soa-rain-has-none. The way of water from the sea to a cloud, as rain on two rocks, and out of two taps."""

import math

from _e1 import ion, page
from _e1_01 import SOLID, STRUT, WATER, bead, stream, tap, tint

from chb.figlib import FILL, FULL, figure

CALCIUM = r"\mathrm{Ca^{2+}}"
GRANITE, LIME = "#9A8F8A", "#EADFC2"


def cloud(c, x, y, s):
    balls = [(-0.9, 0, 0.45), (-0.35, 0.3, 0.6), (0.35, 0.25, 0.55), (0.95, 0, 0.42), (0, -0.05, 0.5)]
    for colour, grow in (("#6B7280", 0.04), ("#E5E7EB", 0)):
        for dx, dy, r in balls:
            c.circle((x + s * dx, y + s * dy), s * r + grow, color=None, fill=colour, n=40)


@figure("e1-01-rain-has-none", size=(FULL, 2.85), kind="map",
        alt="A cut through a landscape. Water goes up from the sea, without its ions, into a cloud. Rain falls on two hills. Through the grey granite it "
            "goes down and comes out of a tap with no calcium. Through the pale limestone it goes down, takes calcium ions with it, and comes out of a tap "
            "with them.")
def rain_has_none(c):
    page(c, FULL, 2.85)
    c.path([(0.1, 0.8), (3.0, 0.8), (3.0, 2.4), (0.1, 2.4)], closed=True, color=None, fill=tint(WATER, 0.6), layer=FILL)
    c.segment((0.1, 2.4), (3.0, 2.4), color=WATER, width=0.9)
    for p in ((0.65, 1.75), (1.7, 1.2), (2.4, 1.9)):
        ion(c, p, CALCIUM, 0.31)
    for x0, x1, fill, name in ((3.0, 8.15, GRANITE, "granite"), (8.15, 13.35, LIME, "limestone")):
        n = 40
        line = [(x0 + (x1 - x0) * j / n, 3.0 + 1.15 * math.sin(math.pi * j / n) ** 1.3 - 0.45 * (1 if x0 < 4 and j == 0 else 0)) for j in range(n + 1)]
        c.path([(x0, 0.8), *line, (x1, 0.8)], closed=True, color="ink", width=0.9, fill=fill, layer=FILL)
        c.text(((x0 + x1) / 2 - 0.9, 1.15), STRUT + name, color="white" if fill == GRANITE else "ink")
        if fill == GRANITE:
            for j in range(46):
                u, v = (j * 0.754878 + 0.1) % 1, (j * 0.569840 + 0.3) % 1
                q = (x0 + 0.3 + (x1 - x0 - 0.6) * u, 1.5 + 1.4 * v)
                c.circle(q, 0.035, color=None, fill="white" if j % 2 else "#4B4541")
        else:
            for j, y in enumerate((1.6, 2.15, 2.7)):
                c.segment((x0 + 0.05, y), (x1 - 0.05, y), color=SOLID, width=0.5)
                for i in range(5):
                    x = x0 + 0.55 + 1.0 * i + 0.5 * (j % 2)
                    if x < x1 - 0.1:
                        c.segment((x, y - 0.55 if j else 1.5), (x, y), color=SOLID, width=0.5)
        x = x0 + 3.7
        c.arrow((x0 + 2.55, 3.85), (x - 0.2, 1.95), color=WATER, width=2.0)
        c.rounded_rect(x - 0.15, 0.85, x + 1.2, 2.25, 0.1, color="muted", width=0.7, fill="white")
        tap(c, (x + 0.3, 1.6), 0.5)
        stream(c, x + 0.3, 1.6, 0.9, 0.06)
        if fill == LIME:
            for p in ((x0 + 2.3, 2.95), (x0 + 3.62, 2.85)):
                ion(c, p, CALCIUM, 0.31)
            ion(c, (x + 0.82, 1.18), CALCIUM, 0.27)
        c.text((x + 0.5, 0.42), STRUT + ("soft" if fill == GRANITE else "hard"))
    c.text((1.55, 0.42), STRUT + "the sea keeps its ions", color="mutedtext")
    for x in (0.9, 1.55, 2.2):
        c.arrow((x, 2.65), (x + 0.45, 4.2), color=WATER, width=1.0, dash="dashed")
    c.text((0.15, 4.65), STRUT + "only water goes up", pos="right", gap=0)
    for x in (5.6, 10.7):
        cloud(c, x, 6.2, 0.95)
        for j in range(12):
            u = -1.05 + 2.1 * (((j * 0.754878 + 0.2) % 1))
            bead(c, (x + u, 4.45 + 0.95 * ((j * 0.569840 + 0.1) % 1)), 0.06)
    c.arrow((2.75, 5.2), (4.35, 6.0), color=WATER, width=1.0, dash="dashed")
    c.text((8.15, 6.35), STRUT + "rain has none", pos="center")
