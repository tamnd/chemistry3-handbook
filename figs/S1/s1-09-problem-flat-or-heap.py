"""S1, Chapter 9, fig:grn-problem-flat-or-heap. Problem: juice, rice, milk and salt, each on a plate."""

import random

import numpy as np
from _s1 import CM, Art, card, dense, inside, oval, page, spline
from _s1_09 import SLOPE, heap, plate

from chb.figlib import FULL, figure

COLOURS = "real"


def rice(a, w, seed=2):
    """A heap of rice grains."""
    rng = random.Random(seed)
    h = w * np.tan(np.radians(SLOPE))
    p = dense([(-w, 0), (0, h), (w, 0), (0.6 * w, -0.12 * w), (-0.6 * w, -0.12 * w)], 0.1)
    a.shape(p, "#EFE7D2", None)
    for y in np.arange(h, -0.15 * w, -0.11):
        for x in np.arange(-w, w, 0.2):
            q = (x + rng.uniform(-0.05, 0.05), y)
            if inside(p, [q])[0]:
                a.shape(oval(q, 0.15, 0.055, rng.uniform(-50, 50), n=14), "#FFFDF4", "#9A8F74", 0.7)


@figure("s1-09-problem-flat-or-heap", size=(FULL, 1.75), kind="drawing",
        alt="Four cards, each with a plate. Orange juice lies flat on the first plate. Rice makes a heap on the second. Milk lies flat on the third. Salt "
            "makes a heap on the fourth.")
def problem_flat_or_heap(c):
    page(c, FULL, 1.75)
    for k, what in enumerate(("juice", "rice", "milk", "salt")):
        x0 = 0.05 + 3.39 * k
        card(c, x0, 0.05, x0 + 3.2, CM * 1.75 - 0.05, what)
        a = Art(c, (x0 + 1.6, 2.4))
        plate(a, 1.48)
        if what in ("juice", "milk"):
            fill, line = ("#F7A531", "#B8650F") if what == "juice" else ("#FFFFFF", "#8C98A8")
            a.shape(spline([(-1.02, 0), (-0.6, 0.17), (0.2, 0.19), (0.95, 0.09), (0.98, -0.07), (0.3, -0.18), (-0.6, -0.16)]), fill, line, 1.3)
        elif what == "rice":
            rice(Art(c, (x0 + 1.6, 2.3)), 1.0)
        else:
            heap(Art(c, (x0 + 1.6, 2.3)), "salt", 1.0)
