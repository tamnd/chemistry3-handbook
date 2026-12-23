"""O1, Chapter 5, fig:trn-check-lock. Three frames. Which of them can flip?"""

import numpy as np
from _o1_05r import page, words

from chb.figlib import FULL, figure

H = 1.75
L = 0.85                                                   # the length of a bond in cm
RING = L * np.array([[np.cos(np.radians(90 - 60 * k)), np.sin(np.radians(90 - 60 * k))] for k in range(6)])


def ring(c, o):
    c.path([o + q for q in (*RING, RING[0])], color="ink", width=1.1)


def hydrogen(c, p, way, front):
    """A hydrogen at the corner p, above (way 1) or below the ring on the page, on a full or on a broken wedge."""
    end = p + (0.0, 0.72 * way)
    if front:
        c.polygon([p, end + (0.075, 0), end - (0.075, 0)], color="ink", fill="ink", width=0.3)
    else:
        for t in np.linspace(0.12, 1, 7):
            m, w = p + t * (end - p), 0.02 + 0.06 * t
            c.segment(m - (w, 0), m + (w, 0), color="ink", width=0.8)
    c.text(end + (0, 0.2 * way), "H")


@figure("o1-05-check-lock-or-flip", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three drawings of molecules with rings of six. A has one ring with a tert-butyl group. B and C have two rings that share a bond, with a hydrogen at "
            "each end of it. In B one hydrogen is on a full wedge and one on a broken wedge. In C both are on full wedges.")
def lock_or_flip(c):
    page(c, FULL, H)
    y = 2.6
    o = np.array([1.5, y])
    ring(c, o)
    a = o + RING[1]
    b = a + L * np.array([np.cos(np.radians(30)), 0.5])
    c.segment(a, b, color="ink", width=1.1)
    for q in (30, 90, -30):
        c.segment(b, b + L * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]), color="ink", width=1.1)
    words(c, 2.2, 0.4, r"\textbf{A}")
    half = L * np.cos(np.radians(30))
    for x, same, name in ((6.9, False, "B"), (11.3, True, "C")):
        for s in (-1, 1):
            ring(c, np.array([x + s * half, y]))
        hydrogen(c, np.array([x, y + L / 2]), 1, True)
        hydrogen(c, np.array([x, y - L / 2]), -1, same)
        words(c, x, 0.4, rf"\textbf{{{name}}}")
