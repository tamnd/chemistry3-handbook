"""P7, Chapter 4, fig:lay-two-in-series. Two capacitors in a row, and the potential across them."""

import math

from _p7 import STRUT, page
from _p7_04 import metal

from chb.figlib import FULL, figure


@figure("p7-04-two-in-series", size=(FULL, 2.9), kind="apparatus",
        alt="Above: a block of metal, a wire, two capacitors in a row called C hard and C cloud, and a wire into the water. On each one stand plus sigma at the left "
            "plate and minus sigma at the right plate. Below: the potential. It is level in the metal, falls in a straight line across the hard layer "
            "and then bends down to zero in the cloud.")
def series(c):
    page(c, FULL, 2.9)
    y = 5.75
    metal(c, 0.8, 5.1, 2.6, 6.4)
    c.text((1.7, y), STRUT + "metal")
    c.segment((2.6, y), (4.15, y), width=1.1)
    c.segment((4.45, y), (7.05, y), width=1.1)
    c.segment((7.35, y), (10.0, y), width=1.1)
    for x, name in ((4.3, r"C_\mathrm{hard}"), (7.2, r"C_\mathrm{cloud}")):
        for d in (-0.15, 0.15):
            c.segment((x + d, y - 0.45), (x + d, y + 0.45), width=1.8)
        c.label((x, y + 0.5), name, pos="above")
        c.label((x - 0.22, y - 0.28), r"+\sigma", pos="left")
        c.label((x + 0.22, y - 0.28), r"-\sigma", pos="right")
    c.text((10.1, y), STRUT + "middle of the water", pos="right", gap=1)
    low, top, mid = 0.95, 4.2, 2.45
    c.arrow((0.8, low), (12.6, low), width=0.8)
    c.arrow((0.8, low), (0.8, 4.75), width=0.8)
    c.text((0.95, 4.65), STRUT + "potential", pos="right", gap=0)
    c.path([(0.8, top), (3.6, top), (5.0, mid), *((5.0 + 0.1 * k, low + (mid - low) * math.exp(-0.1 * k / 1.45)) for k in range(1, 71))],
           width=1.9, color="accent")
    for x in (3.6, 5.0):
        c.segment((x, low), (x, 5.05), width=0.6, dash="dashed", color="muted")
    c.segment((3.4, mid), (5.0, mid), width=0.6, dash="dotted", color="muted")
    c.segment((3.25, mid), (3.25, top - 0.04), width=0.9, arrow="<->")
    c.label((3.2, (mid + top) / 2), r"\varphi_\mathrm{hard}", pos="left")
    c.segment((4.8, low), (4.8, mid), width=0.9, arrow="<->")
    c.label((4.75, (mid + low) / 2), r"\varphi_0", pos="left")
    c.text((2.0, 0.5), STRUT + "metal", color="mutedtext")
    c.text((4.3, 0.5), STRUT + "hard layer", color="mutedtext")
    c.text((7.2, 0.5), STRUT + "cloud", color="mutedtext")
    c.text((11.6, 0.5), STRUT + "distance")
