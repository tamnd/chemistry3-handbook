"""A1, Chapter 12, fig:elc-doors. A wall that takes in one kind of ion: the electrode, and its wall up close."""

import math

from _a1_12 import GREY, MINUS, PLUS, RIGHT, SEA, STRUT, ion, page, panel, tint, wire

from chb.figlib import FULL, figure

HOSTS = ((7.2, 4.9), (7.75, 3.75), (7.15, 2.55), (7.8, 1.45))


@figure("a1-12-doors-for-one-ion", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left: a tube with an inner liquid, a silver wire and a thin film across its end. Right: the film up close, between the sample and the inner liquid. Orange plus ions go into the film and sit in "
            "large rings there. Grey plus ions of another kind and blue minus ions stay in the sample. The minus ions stand close to the film.")
def doors(c):
    page(c, FULL, 2.7)
    # the electrode
    c.polygon([(1.1, 1.5), (2.5, 1.5), (2.5, 4.4), (1.1, 4.4)], fill=tint(SEA, 0.8), color=None)
    c.path([(1.1, 5.6), (1.1, 1.35)], color="ink", width=1.3)
    c.path([(2.5, 5.6), (2.5, 1.35)], color="ink", width=1.3)
    c.polygon([(1.1, 1.3), (2.5, 1.3), (2.5, 1.52), (1.1, 1.52)], fill=tint(RIGHT, 0.6), color=RIGHT, width=1.0)
    wire(c, 1.8, 6.1, 2.1, 3.3)
    c.text((1.8, 0.55), STRUT + "the wall is a thin film", color="mutedtext")
    c.path([(2.52, 1.52), (4.3, 6.0)], color=GREY, width=0.7, dash="dashed")
    c.path([(2.52, 1.3), (4.3, 0.95)], color=GREY, width=0.7, dash="dashed")
    # up close
    x0, a, b, x1, low, top = 4.3, 6.6, 8.4, 11.0, 0.95, 6.0
    c.polygon([(x0, low), (a, low), (a, top), (x0, top)], fill="#F3F4F6", color=None, layer=0)
    c.polygon([(a, low), (b, low), (b, top), (a, top)], fill=tint(RIGHT, 0.82), color=None, layer=0)
    c.polygon([(b, low), (x1, low), (x1, top), (b, top)], fill=tint(SEA, 0.84), color=None, layer=0)
    c.segment((a, low), (a, top), color=RIGHT, width=1.2)
    c.segment((b, low), (b, top), color=RIGHT, width=1.2)
    panel(c, x0, low, x1, top, "muted")
    for x, w in (((x0 + a) / 2, "the sample"), ((a + b) / 2, "the film"), ((b + x1) / 2, "inside")):
        c.text((x, 6.35), STRUT + w)
    for x, y in HOSTS:
        c.path([(x + 0.42 * math.cos(t), y + 0.42 * math.sin(t)) for t in [k * math.pi / 12 for k in range(25)]], color=RIGHT, width=2.6)
        ion(c, x, y, 1, 0.2)
    ion(c, 5.0, 4.95, 1, 0.2)
    ion(c, 5.4, 2.1, 1, 0.2)
    c.arrow((5.25, 4.95), (6.72, 4.92), color=PLUS, width=1.3)
    for x, y in ((4.75, 3.7), (5.75, 3.55), (4.7, 1.55)):
        ion(c, x, y, 1, 0.25, ink=GREY)
    c.arrow((6.02, 3.55), (6.55, 3.55), color=GREY, width=1.2)
    c.segment((6.52, 3.3), (6.52, 3.8), color="ink", width=2.2)
    for y in (4.3, 2.95, 1.75):
        ion(c, 6.33, y, -1, 0.17)
    for x, y in ((4.8, 2.7), (5.5, 1.35), (5.6, 5.55)):
        ion(c, x, y, -1, 0.17)
    for x, y in ((9.2, 5.1), (9.9, 3.4), (9.1, 1.9), (10.4, 4.6), (10.3, 1.6)):
        ion(c, x, y, 1, 0.2)
    for x, y in ((8.75, 4.2), (10.5, 2.6), (9.8, 5.5), (9.4, 2.7), (9.6, 4.3)):
        ion(c, x, y, -1, 0.17)
    for y, ink, z, r, w in ((4.6, PLUS, 1, 0.2, "goes in"), (3.6, GREY, 1, 0.25, "stays out"), (2.6, MINUS, -1, 0.17, "stays out")):
        ion(c, 11.45, y, z, r, ink=ink)
        c.text((11.8, y), STRUT + w, pos="right", gap=0)
