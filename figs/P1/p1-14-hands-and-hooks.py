"""P1, Chapter 14, fig:sti-hands-and-hooks. Hydrogens to give and lone pairs to take them, in HF, H2O and NH3."""

import math

import numpy as np

from chb.figlib import FULL, domains, elements, figure

COLOURS = "real"
THREE = (("F", "HF", 1, 3), ("O", "H_2O", 2, 2), ("N", "NH_3", 3, 1))
PLACES = {1: (0,), 2: (-35, 215), 3: (-30, 90, 210)}
PAIRS = {3: (90, 180, 270), 2: (55, 125), 1: (270,)}


@figure("p1-14-hands-and-hooks", size=(FULL, 2.3), panels=3, kind="drawing",
        alt="Hydrogen fluoride has one hydrogen and three lone pairs, water has two and two, and ammonia has three and one. A "
            "crowd can make one hydrogen bond for each molecule of hydrogen fluoride, two for water, and one for ammonia.")
def hands_and_hooks(*panels):
    for c, (symbol, formula, give, take) in zip(panels, THREE, strict=True):
        for a in PAIRS[take]:
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            across, mid = np.array([-u[1], u[0]]), 1.5 * u
            shape = domains.outline(0.3 * u, mid, 0.55)
            c.path(shape, closed=True, fill="accent", color=None, opacity=0.3)
            c.path(shape, closed=True, color="ink", width=0.6)
            for s in (-1, 1):
                c.circle(mid + 0.2 * s * across, 0.07, n=20, fill="ink", color=None)
        for a in PLACES[give]:
            u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
            c.segment((0, 0), 1.9 * u, width=1.8)
            elements.atom(c, 1.95 * u, "H", r=0.42, show="symbol")
        elements.atom(c, (0, 0), symbol, r=0.62, show="symbol")
        c.label((0, -2.95), rf"\mathrm{{{formula}}}", pos="center")
        c.text((0, -3.6), f"gives {give}, takes {take}", pos="center")
        c.text((0, -4.25), f"{min(give, take)} bond{'s' if min(give, take) > 1 else ''} for each molecule", pos="center", color="accent")
        c.view(-3.0, 3.0, -4.6, 2.5)
