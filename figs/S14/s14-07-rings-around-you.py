"""S14, Chapter 7, fig:rng-around-you. Paracetamol, vanillin and a piece of polystyrene, each with its ring."""

import numpy as np
from _s14 import page
from _s14_07 import PALE, arms, ring, second

from chb.figlib import FULL, figure

U = [np.array([np.cos(np.radians(90 - 60 * k)), np.sin(np.radians(90 - 60 * k))]) for k in range(6)]


@figure("s14-07-rings-around-you", size=(FULL, 2.0), kind="structure",
        alt="Three molecules with the same tinted ring of six. Paracetamol: OH at one corner, and across from it N with H, then a C with a double line to O "
            "and a CH3. Vanillin: the group CHO, and across from it OH, with OCH3 beside it. Polystyrene: the ring hangs on a chain of carbon "
            "atoms that goes on at both ends, in brackets with a small n.")
def around(c):
    page(c, FULL, 2.0)
    r = 0.72
    # paracetamol: HO-ring-NH-C(=O)-CH3
    at = (2.35, 2.4)
    p = ring(c, at, r, double="a", fill=PALE, start=30)
    arms(c, p, at, {3: "HO"} if False else {}, long=0.4)
    p = {k: q for k, q in enumerate(p, 1)}                             # start 30: 1 right above, 2 right below, 3 bottom, 4 left below, 5 left above, 6 top
    c.segment(p[6], p[6] + (0, 0.42), width=1.2)
    c.label(p[6] + (0, 0.66), r"\mathrm{NH}", pos="center", size="small")
    a = p[6] + (0.38, 0.8)
    b = a + 0.62 * np.array([np.cos(np.radians(30)), np.sin(np.radians(30))])
    c.segment(a, b, width=1.2)
    c.segment(b + (-0.05, 0.0), b + (-0.05, 0.5), width=1.2)
    c.segment(b + (0.06, 0.0), b + (0.06, 0.5), width=1.2)
    c.label(b + (0.0, 0.72), r"\mathrm{O}", pos="center", size="small")
    e = b + 0.55 * np.array([np.cos(np.radians(-30)), np.sin(np.radians(-30))])
    c.segment(b, e, width=1.2)
    c.label(e + (0.34, -0.08), r"\mathrm{CH_3}", pos="center", size="small")
    c.segment(p[3], p[3] - (0, 0.35), width=1.2)
    c.label(p[3] - (0, 0.58), r"\mathrm{OH}", pos="center", size="small")
    # vanillin: CHO on top, OCH3 at the lower right side, OH at the bottom
    at = (7.0, 2.4)
    p = {k: q for k, q in enumerate(ring(c, at, r, double="a", fill=PALE, start=30), 1)}
    c.segment(p[6], p[6] + (0, 0.42), width=1.2)
    c.label(p[6] + (0, 0.66), r"\mathrm{CHO}", pos="center", size="small")
    c.segment(p[3], p[3] - (0, 0.35), width=1.2)
    c.label(p[3] - (0, 0.58), r"\mathrm{OH}", pos="center", size="small")
    e = p[2] + 0.4 * np.array([np.cos(np.radians(-30)), np.sin(np.radians(-30))])
    c.segment(p[2], e, width=1.2)
    c.label(e + (0.47, -0.08), r"\mathrm{OCH_3}", pos="center", size="small")
    # polystyrene
    at = (11.45, 1.95)
    p = {k: q for k, q in enumerate(ring(c, at, r, double="a", fill=PALE, start=30), 1)}
    top = p[6] + (0, 0.55)
    c.segment(p[6], top, width=1.2)
    second_ = top + (-0.75, 0.43)
    c.segment(top, second_, width=1.2)
    c.segment(second_, second_ + (-0.6, -0.345), width=1.2)
    c.segment(top, top + (0.75, 0.43), width=1.2)
    y0, y1 = p[3][1] - 0.15, top[1] + 0.68
    for x, s in ((at[0] - 1.0, 1), (at[0] + 0.98, -1)):
        c.path([(x + 0.13 * s, y1), (x, y1), (x, y0), (x + 0.13 * s, y0)], width=1.0)
    c.label((at[0] + 1.08, y0 + 0.05), r"n", pos="right", size="small", gap=0)
    for x, words in ((2.35, "paracetamol"), (7.0, "vanillin"), (11.45, "polystyrene")):
        c.text((x, 0.3), r"\strut " + words)
