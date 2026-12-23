"""S13, Chapter 12, fig:dec-carbon-goes-round. From the air to a plant, to a deer, and into the ground."""

import math

from _s13 import page
from _s13_12 import ALPHA, LIVE, tint

from chb.figlib import FULL, figure

GREEN, BROWN, SOIL = "#4D7C0F", "#92400E", "#A8A29E"


def leafy(c, x, y):
    """A small plant with five leaves on a stem."""
    c.segment((x, y), (x, y + 1.5), color=GREEN, width=1.6)
    for a, h in ((25, 0.45), (155, 0.7), (30, 1.0), (150, 1.2), (90, 1.45)):
        u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts = [(x + 0.75 * s * u - 0.17 * w * math.sin(math.pi * s) * v, y + h + 0.75 * s * v + 0.17 * w * math.sin(math.pi * s) * u)
               for w, run in ((1, range(13)), (-1, range(12, -1, -1))) for s in (k / 12 for k in run)]
        c.path(pts, closed=True, color=GREEN, width=0.7, fill=tint(GREEN, 0.5))


def deer(c, x, y, k=1.0):
    """A deer from the side, in a few straight lines."""
    body = [(-1.15, 1.0), (-1.05, 1.42), (0.55, 1.45), (1.0, 2.05), (0.98, 2.32), (1.18, 2.3), (1.6, 2.02), (1.52, 1.86), (1.22, 1.9), (0.95, 1.2),
            (0.85, 0.95), (0.8, 0.0), (0.66, 0.0), (0.62, 0.85), (-0.72, 0.85), (-0.8, 0.0), (-0.95, 0.0), (-0.98, 0.7)]
    c.path([(x + k * u, y + k * v) for u, v in body], closed=True, color=BROWN, width=0.9, fill=tint(BROWN, 0.6))
    for w in (0, 0.13):
        c.path([(x + k * (1.02 + w), y + 2.3 * k), (x + k * (0.88 + w), y + 2.75 * k), (x + k * (1.1 + w), y + 3.0 * k)], color=BROWN, width=1.0)
        c.segment((x + k * (0.88 + w), y + 2.75 * k), (x + k * (0.66 + w), y + 2.95 * k), color=BROWN, width=1.0)
    c.circle((x + 1.2 * k, y + 2.12 * k), 0.035 * k, color="ink", fill="ink", width=0.3)


@figure("s13-12-carbon-goes-round", size=(FULL, 2.75), kind="drawing",
        alt="A meadow with the sky over it and the ground under it. In the sky a neutron hits nitrogen and carbon-14 is made. It goes "
            "into the carbon dioxide of the air. Arrows lead from the air to a plant and from the plant to a deer. On the right a "
            "bone lies in the ground, and no arrow leads to it.")
def round_(c):
    page(c, FULL, 2.75)
    ground = 2.1
    c.path([(0, 0), (13.46, 0), (13.46, ground), (0, ground)], closed=True, color=None, fill=tint(SOIL, 0.6))
    c.segment((0, ground), (13.46, ground), color="ink", width=0.9)
    c.text((2.2, 6.55), "high in the air", color="muted", size="footnotesize")
    c.label((2.2, 6.0), r"\mathrm{n} + {}^{14}\mathrm{N} \to {}^{14}\mathrm{C} + \mathrm{p}", pos="center")
    c.arrow((3.9, 5.9), (5.5, 5.35), color=ALPHA, width=1.3)
    c.text((7.0, 5.2), "carbon dioxide")
    c.text((7.0, 4.75), "in the air")
    c.arrow((5.5, 4.6), (3.0, 3.75), color=ALPHA, width=1.3)
    leafy(c, 2.3, ground)
    c.arrow((3.3, 2.75), (5.1, 2.75), color=ALPHA, width=1.3)
    c.text((4.2, 3.1), "eaten", size="footnotesize")
    deer(c, 6.6, ground, 0.8)
    c.text((1.05, 2.5), "a plant", size="footnotesize")
    c.text((8.75, 2.5), "a deer", size="footnotesize")
    c.segment((9.7, 0.3), (9.7, 6.5), color="muted", width=0.7, dash="dashed")
    c.text((11.6, 6.0), "after its death")
    c.text((11.6, 3.3), "nothing comes in,", color=ALPHA)
    c.text((11.6, 2.85), "carbon-14 gets less", color=ALPHA)
    x, y = 11.6, 1.1
    c.path([(x - 0.8, y - 0.1), (x + 0.8, y - 0.1), (x + 0.8, y + 0.1), (x - 0.8, y + 0.1)], closed=True, color=None, fill="white")
    for s in (-1, 1):
        for w in (-1, 1):
            c.circle((x + 0.88 * s, y + 0.15 * w), 0.2, color="ink", width=0.7, fill="white")
        c.path([(x + 0.7 * s, y - 0.1), (x + 0.95 * s, y - 0.1), (x + 0.95 * s, y + 0.1), (x + 0.7 * s, y + 0.1)], closed=True, color=None, fill="white")
        c.segment((x - 0.7, y + 0.11 * s), (x + 0.7, y + 0.11 * s), color="ink", width=0.8)
    c.text((x, 0.45), "a bone in the soil", size="footnotesize")
    c.text((4.9, 1.1), "alive: the share stays the same", color=LIVE)
