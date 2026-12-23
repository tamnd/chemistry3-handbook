"""A1, Chapter 7, fig:edt-opening. Two kettles, cut open: one bright, one with a white crust on the heater and the wall."""

import math

from _a1_07 import GREY, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
STEEL, WATER, CRUST = "#5B6472", "#E3F1FA", "#F6F1E4"


def kettle(c, x, y, crust):
    """A kettle with the middle of its floor at (x, y)."""
    wall = [(-1.75, 0.0), (-1.45, 2.9), (1.45, 2.9), (1.75, 0.0)]

    def half(z):
        return 1.75 - 0.3 * z / 2.9
    c.polygon([(x + 1.6, y + 1.75), (x + 2.5, y + 2.75), (x + 2.2, y + 2.85), (x + 1.49, y + 2.45)], fill="#DDE3EA", color=STEEL, width=1.2)
    c.polygon([(x + p, y + q) for p, q in wall], fill="#EEF2F6", color=STEEL, width=2.2)
    c.polygon([(x - half(0.06) + 0.06, y + 0.06), (x + half(0.06) - 0.06, y + 0.06), (x + half(1.75) - 0.06, y + 1.75), (x - half(1.75) + 0.06, y + 1.75)],
              fill=WATER, color=None)
    c.segment((x - half(1.75) + 0.06, y + 1.75), (x + half(1.75) - 0.06, y + 1.75), color="#8FB3CC", width=1.0)
    c.path([(x - 1.52, y + 2.6), (x - 2.35, y + 2.6), (x - 2.55, y + 2.35), (x - 2.55, y + 0.95), (x - 2.35, y + 0.7), (x - 1.72, y + 0.7)], color=STEEL, width=4.5)
    c.polygon([(x - 1.5, y + 2.9), (x + 1.5, y + 2.9), (x + 1.2, y + 3.15), (x - 1.2, y + 3.15)], fill="#C6CFD9", color=STEEL, width=1.2)
    c.circle((x, y + 3.3), 0.16, n=24, fill="#C6CFD9", color=STEEL, width=1.0)
    coil = [(x - 1.2 + 2.4 * k / 120, y + 0.55 + 0.2 * math.sin(2 * math.pi * 4 * k / 120)) for k in range(121)]
    if crust:
        c.path(coil, color="#A89F86", width=17)
        c.path(coil, color=CRUST, width=15)
        for s in (-1, 1):
            z = [0.06 + 1.74 * k / 40 for k in range(41)]
            inner = [(x + s * (half(h) - 0.27 - 0.05 * math.sin(9 * h + s) - 0.03 * math.sin(23 * h)), y + h) for h in z]
            c.polygon([(x + s * (half(h) - 0.05), y + h) for h in z] + inner[::-1], fill=CRUST, color="#A89F86", width=0.8)
    c.path(coil, color="#8C5A3C" if crust else "#C9702F", width=4.0)


@figure("a1-07-opening-two-kettles", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two kettles, cut open, with clear water in both. In the kettle of the upper village the heater is bright. In the kettle of the lower village a thick white "
            "crust sits round the heater and on the wall below the water.")
def kettles(c):
    page(c, FULL, 2.35)
    for x, words, rock, crust in ((3.45, "the upper village", "water from granite", False), (10.05, "the lower village", "water from limestone", True)):
        kettle(c, x, 1.35, crust)
        c.text((x, 5.3), STRUT + words)
        c.text((x, 0.75), STRUT + rock, color="mutedtext")
    c.segment((6.73, 0.6), (6.73, 5.4), color=GREY, width=0.6, dash="dashed")
    c.text((6.73, 0.2), STRUT + "drawn, not photographed", color="mutedtext")
