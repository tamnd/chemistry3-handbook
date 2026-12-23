"""S14, Chapter 6, fig:shp-wedge-and-dashes. A model in a hand, and the same molecule in lines."""

import math

import numpy as np
from _s14 import page
from _s14_06 import on_paper, shape, stereo

from chb.figlib import FULL, figure, models, tint

SKIN = "#C98A5E"


def finger(c, tip, angle, r, long):
    """A finger that comes from the lower left, with its nail."""
    u = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    n, foot = np.array([-u[1], u[0]]), np.asarray(tip) - long * u
    t = np.linspace(-math.pi / 2, math.pi / 2, 24)
    round_ = [np.asarray(tip) + r * (math.cos(a) * u + math.sin(a) * n) for a in t]
    c.path([foot - 1.25 * r * n, *round_, foot + 1.25 * r * n], fill=tint(SKIN, 0.45), color="ink", width=0.9)
    nail = [np.asarray(tip) + r * (0.25 + 0.5 * math.cos(a)) * u + 0.45 * r * math.sin(a) * n for a in np.linspace(0, 2 * math.pi, 40)]
    c.path(nail, closed=True, fill=tint(SKIN, 0.8), color="ink", width=0.5)


@figure("s14-06-wedge-and-dashes", size=(FULL, 1.95), kind="molecule-3d",
        alt="Left, two fingers hold the left ball of a model of methane. One bond goes up and one goes left on the page, one comes toward "
            "the reader and one goes away. Right, the same molecule with letters: two plain lines, a full wedge and a row of short dashes. "
            "Words beside the lines say: in the page, toward you, away from you.")
def wedges(c):
    page(c, FULL, 1.95)
    way, s, at = on_paper(20), 1.05, (4.0, 2.3)
    view = {"turn": 0.0, "tilt": 0.0, "at": at, "scale": s}
    ends = [models._place(1.4 * d, **view)[0] for d in way]
    finger(c, ends[1] + np.array([-0.28, -0.42]), 22, 0.3, 2.6)
    shape(c, 4, places=way, bond=1.4, centre="C", ends="H", **view)
    finger(c, ends[1] + np.array([-0.32, 0.38]), -14, 0.26, 2.6)
    q = stereo(c, (9.3, 2.3), ("H", "H", "H", "H"), bond=1.4)
    for i, words in ((0, "in the page"), (1, "in the page"), (2, "toward you"), (3, "away from you")):
        c.text(q[i] + np.array([0.25, 0]) if i != 1 else q[i] - np.array([0, 0.25]), words, pos="right" if i != 1 else "below",
               size="footnotesize", color="mutedtext")
    c.arrow((6.35, 2.3), (7.15, 2.3), width=1.4)
