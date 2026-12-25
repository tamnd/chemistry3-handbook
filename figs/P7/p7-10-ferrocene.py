"""P7, Chapter 10, fig:duk-ferrocene. Ferrocene in three views."""

import math

from _p7 import STRUT, tint
from _p7_10 import MARK

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

ORANGE, IRON, CARBON = "#D97706", "#B45309", "#374151"
GRAINS = [(3.2, 3.0), (4.0, 2.95), (4.9, 3.05), (5.8, 2.95), (6.7, 3.0), (3.7, 3.45), (4.5, 3.5), (5.4, 3.5), (6.2, 3.45), (4.2, 3.95), (5.0, 4.0), (5.8, 3.9), (5.1, 4.45)]


def ring(c, y, up):
    """A flat ring of five carbon atoms seen from the side, with a hydrogen atom on each."""
    ps, hs = [], []
    for k in range(5):
        a = math.radians(90 + 72 * k + (0 if up else 36))
        ps.append((5 + 1.75 * math.cos(a), y + 0.55 * math.sin(a)))
        hs.append((5 + 2.75 * math.cos(a), y + 0.86 * math.sin(a)))
    for p, h in zip(ps, hs, strict=True):
        c.segment(p, h, color="ink", width=0.9)
        c.circle(h, 0.16, color="ink", width=0.7, fill="white", layer=MARK)
    c.path(ps, closed=True, color="ink", width=1.4, fill=tint(CARBON, 0.85))
    for p in ps:
        c.circle(p, 0.24, color="ink", width=0.5, fill=CARBON, layer=MARK)


@figure("p7-10-ferrocene", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views. What you see: a small heap of orange grains in a glass dish. What the particles do: one iron atom between two flat rings, each of five carbon atoms with a hydrogen atom on each. What the symbols say: "
            "ferrocene turns into its ion with one positive charge and an electron, and both arrows show that it goes both ways.")
def ferrocene(see, do, symbols):
    pt.three_views(see, do, symbols, height=9.4)
    for k, (x, y) in enumerate(GRAINS):
        a = 0.7 * k
        see.path([(x + 0.42 * math.cos(a + t), y + 0.3 * math.sin(a + t)) for t in (0, 1.4, 2.6, 3.9, 5.1)], closed=True, color="#92400E", width=0.6, fill=ORANGE)
    see.path([(1.6, 4.4), (1.9, 2.55), (8.1, 2.55), (8.4, 4.4)], color="ink", width=1.4)
    see.text((5.0, 1.2), STRUT + "an orange solid", pos="center")
    ring(do, 7.2, True)
    ring(do, 3.4, False)
    do.circle((5, 5.3), 0.72, color="ink", width=0.8, fill=tint(IRON, 0.45), layer=MARK)
    do.text((5, 5.3), "Fe", pos="center")
    do.text((5.0, 1.2), STRUT + "iron, two rings", pos="center")
    symbols.label((5.0, 7.4), r"\mathrm{Fe(C_5H_5)_2}", pos="center")
    symbols.arrow((4.75, 6.7), (4.75, 5.1), color="ink", width=1.1)
    symbols.arrow((5.25, 5.1), (5.25, 6.7), color="ink", width=1.1)
    symbols.label((5.0, 4.3), r"\mathrm{Fe(C_5H_5)_2^{\;+} + e^-}", pos="center")
    symbols.text((5.0, 1.2), STRUT + "one electron", pos="center")
