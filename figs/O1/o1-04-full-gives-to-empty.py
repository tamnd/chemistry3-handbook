"""O1, Chapter 4, fig:psh-full-empty. The full cloud of ammonia and the empty cloud of a proton, before and after."""

import numpy as np

from _o1 import POOR, RICH
from _o1_04 import page, tint, way, words

from chb.figlib import FULL, figure
from chb.figlib import molecules as mo

H = 1.95


def lobe(c, p, length, wide, colour):
    """A cloud that starts at the atom p and points to the right, with its two electrons."""
    t = np.linspace(0, 2 * np.pi, 90, endpoint=False)
    x, y = length * (1 - np.cos(t)) / 2, wide * np.sin(t) * np.sin(t / 2) ** 1.5
    c.polygon(np.column_stack([p[0] + x, p[1] + y]), fill=tint(colour, 0.75), color=colour, width=0.9)


def ammonia(c, p, four=False):
    for q in ((-0.62, 0.62), (-0.82, -0.15), (-0.42, -0.75)):
        q = np.array(q)
        u = q / np.hypot(*q)
        c.segment(p + 0.22 * u, p + q - 0.2 * u, width=1.0)
        mo._letters(c, p + q, "H")
    mo._letters(c, p, "N")


@figure("o1-04-full-gives-to-empty", size=(FULL, H), aspect="auto", kind="orbital",
        alt="Before: ammonia with a cloud on its right side that holds two electrons, and a proton with an empty round cloud, drawn "
            "with a dashed line. After: one cloud with two electrons lies between nitrogen and hydrogen, and the ion has a plus sign.")
def full_gives_to_empty(c):
    page(c, FULL, H)
    y = 2.9
    p = np.array([1.5, y])
    lobe(c, p, 1.75, 0.62, RICH)
    ammonia(c, p)
    for dx in (1.0, 1.25):
        c.circle((p[0] + dx, y), 0.055, fill="ink", color=None)
    q = np.array([5.0, y])
    c.circle(q, 0.68, color=POOR, width=1.0, dash="dashed", fill=tint(POOR, 0.95))
    mo._letters(c, q, "H")
    c.label(q + [0.3, 0.25], "+")
    way(c, 6.4, y, 1.0)
    p = np.array([9.3, y])
    lobe(c, p, 1.95, 0.66, RICH)
    c.circle(p + [1.25, 0], 0.68, color=POOR, width=0.8, dash="dashed")
    ammonia(c, p)
    mo._letters(c, p + [1.3, 0], "H")
    for dx in (0.62, 0.87):
        c.circle((p[0] + dx, y), 0.055, fill="ink", color=None)
    c.label(p + [0.25, 0.42], "+")
    words(c, 2.1, 1.0, "full: 2 electrons", RICH)
    words(c, 5.0, 1.0, "empty", POOR)
    words(c, 10.0, 1.0, "shared: one bond")
    words(c, 3.4, 0.35, "before", "mutedtext")
    words(c, 10.0, 0.35, "after", "mutedtext")
