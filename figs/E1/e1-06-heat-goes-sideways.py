"""E1, Chapter 6, fig:pan-sideways. The temperature across four plates over one ring of flame, computed.

A round plate, 2 mm thick, of radius 12 cm. The heat comes in as a ring at 6 cm with a width of 0.8 cm (one sigma), and it leaves
to air of 20 degrees on both sides with h = 30 W/(m^2 K). The balance of each ring of the plate is a system of equations with three
bands. It is linear, so each plate is scaled to 200 degrees at its hottest place.
"""

import numpy as np
from _e1 import page
from _e1_06 import COPPER, HOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

THICK, RADIUS, RING, WIDE, LOSS, AIR, TOP = 0.002, 0.12, 0.06, 0.008, 30.0, 20.0, 200.0


def plate(k, n=600):
    """The radius in cm and the temperature of a plate with the conductivity k."""
    dr = RADIUS / n
    r = (np.arange(n) + 0.5) * dr
    inner, outer = np.arange(n) * dr, (np.arange(n) + 1) * dr
    left, right = k * THICK * inner / dr, k * THICK * outer / dr
    right[-1] = 0
    a = np.diag(left + right + 2 * LOSS * r * dr) - np.diag(left[1:], -1) - np.diag(right[:-1], 1)
    rise = np.linalg.solve(a, np.exp(-((r - RING) ** 2) / (2 * WIDE**2)) * r * dr)
    return 100 * r, AIR + (TOP - AIR) * rise / rise.max()


PLATES = (("copper", 392, COPPER, "solid"), ("aluminium", 240, "#0F6868", "dashed"), ("iron", 69, "ink", "dash dot"), ("stainless steel", 16, "#86198F", "solid"))


@figure("e1-06-heat-goes-sideways", size=(FULL, 2.6), kind="graph",
        alt="A graph of the temperature across four plates, from 12 cm left of the middle to 12 cm right. All have two humps of 200 degrees at 6 cm. "
            "The copper line hardly sinks between them, to 192 degrees in the middle. Aluminium has 187, iron 158 and stainless steel only 87 degrees "
            "in the middle. At the edge the order is the same.")
def sideways(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (-12, 12), (0, 200), box=(1.0, 1.45, 10.2, 5.75))
    f.axes("", "", "", "", xticks=[-12, -6, 0, 6, 12], yticks=[0, 50, 100, 150, 200])
    c.text((1.25, 6.15), "temperature of the plate, °C", pos="right", gap=0)
    c.text((5.6, 0.62), "distance from the middle, cm", pos="center")
    ends = {}
    for name, k, colour, dash in PLATES:
        r, t = plate(k)
        f.curve((np.concatenate([-r[::-1], r]), np.concatenate([t[::-1], t])), color=colour, dash=dash)
        ends[name] = (t[0], t[-1])
    for name, _, colour, _ in PLATES:
        y = {"copper": 0.62, "aluminium": 0.12, "iron": 0.0, "stainless steel": 0.0}[name]
        c.text((10.3, f(12, ends[name][1])[1] + y * 0.6), name, pos="right", color=colour)
    for x in (-6, 6):
        p = f(x, 0)
        c.arrow((p[0], p[1] - 0.55 - 0.75), (p[0], p[1] - 0.6), color=HOT, width=2.0)
        c.text((p[0] + (0.15 if x > 0 else -0.15), p[1] - 1.05), "flame", pos="right" if x > 0 else "left", color=HOT)


if __name__ == "__main__":
    for name, k, *_ in PLATES:
        r, t = plate(k)
        print(name, round(t[0], 1), round(t[-1], 1))
