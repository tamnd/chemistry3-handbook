"""E1, Chapter 8, fig:lau-citrate. A calcium ion held by three oxygen atoms of citrate, drawn flat."""

import math

from _e1 import ion, page
from _e1_08 import STRUT

from chb.figlib import FULL, figure

O, CA = "#BE123C", "#86198F"
AT = {"mid": (4.7, 3.0), "ca": (8.6, 3.0)}


def bond(c, p, q, double=False, a=0.0, b=0.0):
    """A bond from p to q that stops a and b short of its ends, for the letters."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    n = (-0.055 * u[1], 0.055 * u[0])
    for s in (1, -1) if double else (0,):
        c.segment((p[0] + a * u[0] + s * n[0], p[1] + a * u[1] + s * n[1]), (q[0] - b * u[0] + s * n[0], q[1] - b * u[1] + s * n[1]), width=1.3)


@figure("e1-08-citrate-holds", size=(FULL, 2.4), kind="structure",
        alt="A flat drawing of citrate with a calcium ion beside it. Three oxygen atoms of the citrate, one in the middle and one of each of two acid groups, "
            "point to the ion with dashed lines. A third acid group points away. Three water molecules stand on the other side of the ion.")
def citrate(c):
    page(c, FULL, 2.4)
    mid, ca = AT["mid"], AT["ca"]
    up, down = (5.35, 4.35), (4.7, 1.55)
    low, left, far = (6.0, 1.0), (3.3, 3.0), (2.35, 4.05)
    ends = {"oh": (6.35, 3.0), "up": (6.85, 4.55), "low": (7.15, 1.65)}
    for a, b in ((mid, up), (mid, down), (down, low), (mid, left), (left, far)):
        bond(c, a, b)
    bond(c, mid, ends["oh"], b=0.24)
    bond(c, up, ends["up"], b=0.26)
    bond(c, low, ends["low"], b=0.26)
    for p, q in ((up, (4.75, 5.4)), (low, (6.25, 0.25 + 0.1))):
        bond(c, p, q, True, b=0.2)
        c.text(q, "O", color=O)
    bond(c, far, (2.9, 5.1), True, b=0.2)
    c.text((2.9, 5.1), "O", color=O)
    bond(c, far, (1.15, 3.75), b=0.28)
    c.label((1.05, 3.73), r"\mathrm{O^{-}}", pos="center", color=O)
    c.label(ends["oh"], r"\mathrm{O}", pos="center", color=O)
    bond(c, ends["oh"], (6.35, 2.35), a=0.2, b=0.17)
    c.text((6.35, 2.2), "H")
    for n in ("up", "low"):
        c.label(ends[n], r"\mathrm{O^{-}}", pos="center", color=O)
    for p in ends.values():
        d = math.dist(p, ca)
        u = ((ca[0] - p[0]) / d, (ca[1] - p[1]) / d)
        c.segment((p[0] + 0.3 * u[0], p[1] + 0.3 * u[1]), (ca[0] - 0.42 * u[0], ca[1] - 0.42 * u[1]), color=CA, width=1.1, dash="dashed")
    ion(c, ca, r"\mathrm{Ca^{2+}}", r=0.38, colour=CA)
    for a in (48, 0, -48):
        t = math.radians(a)
        p = (ca[0] + 1.75 * math.cos(t), ca[1] + 1.75 * math.sin(t))
        c.label((p[0] + 0.1, p[1]), r"\mathrm{OH_{2}}", pos="center", color="#0369A1")
        c.segment((ca[0] + 0.42 * math.cos(t), ca[1] + 0.42 * math.sin(t)), (ca[0] + 1.35 * math.cos(t), ca[1] + 1.35 * math.sin(t)), color="muted", width=0.8, dash="dotted")
    c.text((12.0, 3.0), STRUT + "water")
    c.text((1.5, 2.95), STRUT + "this arm")
    c.text((1.5, 2.53), STRUT + "stays free")
    c.text((3.0, 0.35), STRUT + "citrate", color="mutedtext")
