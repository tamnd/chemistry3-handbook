"""O1, Chapter 13, fig:oxy-problem-three. Three students draw the opening of 2,2-dimethyloxirane with an acid; one drawing is right."""

import math

from _o1_13 import bent, page, words

from chb.figlib import FULL, figure

H = 2.1
RED = "#C8102E"


def pair(c, x, y, deg):
    """A lone pair at the direction deg from the letter at (x, y)."""
    t = math.radians(deg)
    for s in (-0.07, 0.07):
        c.circle((x + 0.25 * math.cos(t) - s * math.sin(t), y + 0.25 * math.sin(t) + s * math.cos(t)), 0.032, fill=RED, color=None)


@figure("o1-13-problem-three-openings", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three drawings of the ring with a proton on its oxygen atom. A: a methoxide ion comes from below to the branched carbon atom. B: a methanol molecule comes from below to the "
            "branched carbon atom. C: a methanol molecule comes to the branched carbon atom from above, from the side of the ring oxygen atom. In all three the bond between this carbon atom and the ring oxygen atom breaks.")
def three_openings(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABC"):
        x, y = 1.9 + 4.55 * k, 2.75
        words(c, x - 1.55, 4.85, letter, "accent")
        o, a, b = (x, y + 0.82), (x - 0.47, y), (x + 0.47, y)
        c.segment(a, b, color="ink", width=0.9)
        c.segment(a, (o[0] - 0.13, o[1] - 0.2), color="ink", width=0.9)
        c.segment(b, (o[0] + 0.13, o[1] - 0.2), color="ink", width=0.9)
        c.text(o, "$\\mathrm{O}$", color=RED)
        c.segment((o[0] - 0.12, o[1] + 0.2), (o[0] - 0.4, o[1] + 0.68), color="ink", width=0.9)
        c.text((o[0] - 0.52, o[1] + 0.9), "$\\mathrm{H}$")
        pair(c, *o, 65)
        c.text((o[0] - 0.33, o[1] + 0.06), "$+$", color=RED, size="scriptsize")
        for deg in (12, -112):
            t = math.radians(deg)
            c.segment(b, (b[0] + 0.85 * math.cos(t), b[1] + 0.85 * math.sin(t)), color="ink", width=0.9)
        bent(c, (x + 0.27, y + 0.4), (o[0] + 0.24, o[1] - 0.04), -0.3)
        if letter == "C":
            p = (b[0] + 1.35, y + 1.65)
            bent(c, (p[0] - 0.24, p[1] - 0.2), (b[0] + 0.1, b[1] + 0.12), -0.3)
            pair(c, *p, 220)
            pair(c, *p, 135)
            ch, h = 60, -30
        else:
            p = (b[0] + 1.05, y - 1.35)
            bent(c, (p[0] - 0.2, p[1] + 0.22), (b[0] + 0.07, b[1] - 0.14), 0.3)
            pair(c, *p, 135)
            pair(c, *p, 215)
            ch, h = 25, -60
        c.text(p, "$\\mathrm{O}$", color=RED)
        t = math.radians(ch)
        c.segment((p[0] + 0.2 * math.cos(t), p[1] + 0.2 * math.sin(t)), (p[0] + 0.8 * math.cos(t), p[1] + 0.8 * math.sin(t)), color="ink", width=0.9)
        t = math.radians(h)
        if letter == "A":
            pair(c, *p, h)
            c.text((p[0] + 0.02, p[1] + 0.33), "$-$", color=RED, size="scriptsize")
        else:
            c.segment((p[0] + 0.21 * math.cos(t), p[1] + 0.21 * math.sin(t)), (p[0] + 0.6 * math.cos(t), p[1] + 0.6 * math.sin(t)), color="ink", width=0.9)
            c.text((p[0] + 0.82 * math.cos(t), p[1] + 0.82 * math.sin(t)), "$\\mathrm{H}$")
    for x in (4.35, 8.9):
        c.segment((x, 0.4), (x, 4.9), color="light", width=0.8)
