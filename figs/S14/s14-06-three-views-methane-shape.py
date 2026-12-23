"""S14, Chapter 6, fig:shp-three-views-methane-shape. Methane as you see it, as particles and in symbols."""

import math

from _s14_06 import dashes, plain, wedge

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch
from chb.figlib import models, molecules

METHANE = molecules.structure("structures/methane.yaml")
PLACES = [(2.1, 8.0, 15, 20), (6.0, 8.3, 70, -30), (8.3, 5.6, 40, 50), (4.4, 5.3, 110, 10), (1.6, 3.4, 200, 35), (6.6, 2.3, 150, -15), (3.6, 1.3, 95, 60)]


def tongue(c, x, y, h, w, fill):
    side = [(0.0, 0.0), (0.6, 0.05), (1.0, 0.25), (0.85, 0.5), (0.4, 0.78), (0.0, 1.0)]
    c.path([(x + w * a, y + h * b) for a, b in side] + [(x - w * a, y + h * b) for a, b in side[-2:0:-1]], closed=True, smooth=True, fill=fill, color=None)


@figure("s14-06-three-views-methane-shape", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of methane. What you see: a ring of small blue flames under a pan. What the particles do: seven molecules "
            "of methane, each turned in another way, with much room between them. What the symbols say: C with two plain lines, a wedge and "
            "a row of dashes to four H, and the formula of methane.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.polygon([(1.6, 6.6), (8.4, 6.6), (8.2, 9.0), (1.8, 9.0)], fill=tint("#6B7280", 0.55), color="ink", width=1.0)
    see.segment((8.35, 8.6), (9.9, 8.9), width=3.0)
    see.segment((0.6, 6.3), (9.4, 6.3), width=2.0)
    for k in range(6):
        x = 2.6 + 0.96 * k
        tongue(see, x, 4.0, 2.0, 0.36, "#4C8FD6")
        tongue(see, x, 4.05, 1.0, 0.2, "#BFE0F7")
    see.polygon([(2.0, 3.2), (8.0, 3.2), (7.7, 4.0), (2.3, 4.0)], fill=tint("#374151", 0.2), color="ink", width=1.0)
    see.text((5, 1.4), "the gas has no colour")
    for x, y, a, b in PLACES:
        models.molecule(do, METHANE, turn=a, tilt=b, scale=0.95, at=(x, y))
        do.fixed = None
    at = (5.0, 5.9)
    ends = {}
    for kind, a, f in (("up", 90, plain), ("left", 205, plain), ("wedge", -52, wedge), ("dash", -10, dashes)):
        q = (at[0] + 2.6 * math.cos(math.radians(a)), at[1] + 2.6 * math.sin(math.radians(a)))
        f(symbols, at, q, a=0.55, b=0.5, **({"r": 0.24} if kind in ("wedge", "dash") else {}))
        symbols.label(q, r"\mathrm{H}", pos="center")
        ends[kind] = q
    symbols.label(at, r"\mathrm{C}", pos="center")
    symbols.label((5.0, 1.4), r"\mathrm{CH_4}", pos="center")
