"""E1, Chapter 9, fig:scl-bleach. Water with iron on a cloth: rinsed, or met by chlorine bleach."""

import math

from _e1 import page
from _e1_09 import BAD, FE2, METAL, RUST, crust, ion

from chb.figlib import FULL, figure, tint


def cloth(c, x, y, w):
    """A cloth in section: threads as rings, and one thread that goes over and under them."""
    for k in range(10):
        c.circle((x + w * (k + 0.5) / 10, y), 0.13, color="muted", width=0.8, fill="white")
    c.path([(x + w * k / 200, y + 0.22 * math.sin(math.pi * k / 20)) for k in range(201)], color="muted", width=1.1)


@figure("e1-09-bleach-fixes-rust", size=(FULL, 1.2), kind="drawing",
        alt="Two pieces of cloth. Left: a drop of water with dissolved iron ions, without colour, lies on the cloth. Right: chlorine bleach has "
            "come to it, and the iron sits on the cloth as brown rust.")
def fixes(c):
    page(c, FULL, 1.2)
    cloth(c, 0.2, 0.7, 5.2)
    cloth(c, 8.0, 0.7, 5.2)
    c.path([*((2.8 + 1.75 * math.cos(math.radians(a)), 0.95 + 1.2 * math.sin(math.radians(a))) for a in range(0, 181, 6))], closed=True, color="#0284C7", width=0.9, fill=tint("#0284C7", 0.86))
    for p in ((2.0, 1.4), (2.85, 1.65), (3.65, 1.35)):
        ion(c, p, FE2, 0.33, METAL)
    c.text((2.8, 2.55), "iron in the water: no colour")
    c.arrow((5.75, 1.3), (7.6, 1.3), width=1.5)
    c.text((6.7, 1.75), "chlorine bleach", color=BAD)
    crust(c, 9.2, 12.0, 0.9, 0.3, 1, RUST)
    c.text((10.6, 1.75), "rust, a brown solid")
    c.text((2.8, 0.05), "it can still be rinsed out")
    c.text((10.6, 0.05), "now it sits in the cloth")
