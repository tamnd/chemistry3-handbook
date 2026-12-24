"""B1, Chapter 11, fig:lip-cone. A cone and a shape that is nearly a cylinder, each in its box, and what many of them make."""

import math

import numpy as np
from _b1 import page
from _b1_11 import GREY, HEAD, TAIL, heading, lipid, polar, say, tint, upright
from chb.figlib import FULL, figure

H = 2.75
K = (math.sqrt(1 + 4 * (3 * 0.65 - 1)) - 1) / 2             # the small end of a cone with its tip cut off that fills 0.65 of its box


def oval(x, y, r, s, a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, 41))
    return np.column_stack([x + r * np.cos(t), y + s * np.sin(t)])


def box(c, x, y, r, h, k):
    """A round box with the top at y, and in it a shape with the radius r at the top and k r at the bottom."""
    s = 0.24 * r
    low = oval(x, y - h, max(k * r, 0.02), s * max(k, 0.03), 360, 180)
    c.polygon(np.vstack([oval(x, y, r, s, 0, 180)[::-1], low]), color=TAIL, width=1.0, fill=tint(TAIL, 0.6))
    c.path([(x - r, y), (x - r, y - h)], color=GREY, width=0.9, dash="dashed")
    c.path([(x + r, y), (x + r, y - h)], color=GREY, width=0.9, dash="dashed")
    c.path(oval(x, y - h, r, s, 180, 360), color=GREY, width=0.9, dash="dashed")
    c.path(oval(x, y - h, r, s, 0, 180), color=GREY, width=0.6, dash="dotted")
    c.polygon(oval(x, y, r, s), color=HEAD, width=1.1, fill=tint(HEAD, 0.55))


@figure("b1-11-cone-and-cylinder", size=(FULL, H), kind="drawing",
        alt="Two halves. Left: a molecule with one tail, a round box with a cone in it that fills one third, and twelve cones side by side that close to a ball. Right: a molecule with two tails, a box with a shape that fills 0.65 of it, and two rows of such shapes that make a flat sheet.")
def f(c):
    page(c, FULL, H)
    c.segment((6.73, 0.3), (6.73, 6.7), color="light", width=0.8)
    for x0, tails, k, p, name in ((0.0, 1, 0.0, r"$p = 1/3$", "a ball"), (6.75, 2, K, r"$p = 0.65$", "a sheet")):
        heading(c, x0 + 3.35, 6.5, "one tail" if tails == 1 else "two tails")
        lipid(c, (x0 + 0.65, 4.55), -90, tails, 2.0, 0.27, seed=tails + 3, width=1.6)
        box(c, x0 + 2.3, 4.55, 0.68, 2.0, k)
        say(c, x0 + 2.3, 5.1, "$a$")
        upright(c, x0 + 3.2, 2.55, 2.0, "$l$")
        say(c, x0 + 2.3, 1.6, p)
        say(c, x0 + 5.1, 0.7, name, GREY)
    say(c, 2.3, 0.7, "a third is full", GREY)
    say(c, 9.05, 0.7, "much is full", GREY)
    o, r = np.array((5.1, 3.55)), 1.05
    for i in range(12):
        a, b = 30 * i - 15, 30 * i + 15
        q = np.array([o + polar(t, r) for t in np.linspace(a, b, 7)])
        c.polygon(np.vstack([[o], q]), color=TAIL, width=0.8, fill=tint(TAIL, 0.6))
        c.circle(o + polar(30 * i, r + 0.18), 0.22, color=HEAD, width=1.0, fill=tint(HEAD, 0.55))
    for i in range(5):
        x = 10.7 + 0.55 * i
        for s in (1, -1):
            top, low = 3.55 + s * 1.15, 3.55 + s * 0.03
            c.polygon([(x - 0.27, top), (x + 0.27, top), (x + 0.27 * K, low), (x - 0.27 * K, low)], color=TAIL, width=0.8, fill=tint(TAIL, 0.6))
            c.circle((x, top + 0.12 * s), 0.22, color=HEAD, width=1.0, fill=tint(HEAD, 0.55))
