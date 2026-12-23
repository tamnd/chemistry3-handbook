"""S14, Chapter 11, fig:gia-carbon-family. Five forms of carbon with the neighbours of an atom and the directions of the net."""

import importlib

from _s14_11 import FLAT, GAP, LONE, MARK, STRUT, View, ball60, grown, near, page, paint, sheet

from chb.figlib import FULL, figure

tube = importlib.import_module("s14-11-roll-a-tube")


@figure("s14-11-carbon-family", size=(FULL, 2.35), kind="map",
        alt="Five small drawings in a row, each with two numbers. Diamond: 4 neighbours, the net goes on in 3 directions. Graphite: 3 neighbours, 2 directions, many layers. "
            "Graphene: 3 neighbours, 2 directions, one layer. Nanotube: 3 neighbours, 1 direction. C60: 3 neighbours, 0 directions.")
def carbon_family(c):
    page(c, FULL, 2.35)
    xs = [3.0 + 2.33 * k for k in range(5)]
    c.polygon([(1.85, 2.05), (13.4, 2.05), (13.4, 0.75), (1.85, 0.75)], fill="#F4F6F8", color=None, layer=0)
    y = 4.15
    p, _, b, stubs = grown(2)
    paint(c, View(xs[0], y, 0.36, az=17, el=14), p, b, stubs, r=0.08, width=1.4)
    for k in (-1, 0, 1):
        q, b = sheet(3, 2, z=k * GAP, shift=(0, FLAT if k == 0 else 0))
        paint(c, View(xs[1], y, 0.24, az=8, el=14), q, b, r=0.06, width=1.2, depth=(-5, 4))
    q, b = sheet(3, 3)
    paint(c, View(xs[2], y, 0.25, az=12, el=32), q, b, r=0.07, width=1.3)
    q = tube.bent(tube.strip(5), 360)
    m = sum(a[0] for a in q) / len(q)
    q = [(a[0] - m, a[1], a[2]) for a in q]
    paint(c, View(xs[3], y, 0.2, az=25, el=18), q, near(q, FLAT, 0.08), r=0.04, width=0.8, most=0.8)
    q = ball60()
    paint(c, View(xs[4], y, 0.25, az=14, el=-22), q, near(q, 1.4), r=0.05, width=1.1, most=0.85, depth=(-1.0, 3.2))
    for x, name, n, d in zip(xs, ("diamond", "graphite", "graphene", "nanotube", r"C$_{60}$"), (4, 3, 3, 3, 3), (3, 2, 2, 1, 0), strict=True):
        c.text((x, 2.45), STRUT + name)
        c.text((x, 1.72), STRUT + str(n), color=MARK, size="large")
        c.text((x, 1.07), STRUT + str(d), color=LONE, size="large")
    c.text((0.0, 1.72), STRUT + "neighbours", pos="right", color=MARK, gap=0)
    c.text((0.0, 1.07), STRUT + "directions", pos="right", color=LONE, gap=0)
    c.text((7.6, 0.3), STRUT + "in how many directions does the net go on?", color=LONE, size="footnotesize")
