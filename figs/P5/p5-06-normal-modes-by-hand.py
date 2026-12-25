"""P5, Chapter 6, fig:nmd-by-hand. One H atom of water is pulled out, and the motion of its bond falls into three dances."""

import math

import numpy as np
from _p5 import SHAKE, page, says
from _p5_06 import BOND, ENDS, O16, bent, water, water_places

from chb.figlib import figure

PULL = 10.0                              # pm, along the left bond
LIGHT = 2.99792458e-5                    # cm/fs
SPAN = 340.0                             # fs
DANCES = water()
MASS = np.repeat([O16, *ENDS["H2O"]], 2)
START = np.zeros(6)
START[2:4] = PULL * np.array(water_places()[1]) / BOND


def parts():
    """The part of each dance in the stretch of the left bond at the start, in pm."""
    out = []
    along = np.array(water_places()[1]) / BOND
    for place, ways in DANCES:
        v = ways.ravel()
        share = float((MASS * v) @ START / ((MASS * v) @ v))
        out.append((place, share * float((ways[1] - ways[0]) @ along)))
    return out


PARTS = parts()
assert abs(sum(p for _, p in PARTS) - PULL) < 1e-6


@figure("p5-06-normal-modes-by-hand", size=(5.3, 3.0), kind="graph",
        alt="Four curves over 340 femtoseconds. The upper one is the stretch of the left O-H bond; it starts at 10 pm and its swings die near 170 fs and come back. Under it its three parts: the dance in step with a steady height near 5 pm, the dance against each other near 5 pm, and the bend, which is nearly zero.")
def hand(c):
    page(c, 5.3, 3.0)
    bent(c, 1.35, 6.6, size=0.8)
    half = math.radians(52.25)
    x, y = 1.35 - 0.8 * math.sin(half), 6.6 - 0.8 * math.cos(half)
    c.arrow((x - 0.2 * math.sin(half), y - 0.2 * math.cos(half)), (x - 0.75 * math.sin(half), y - 0.75 * math.cos(half)), color=SHAKE, width=1.6)
    c.text((1.35, 5.35), r"\strut pulled 10 pm", size="small", color=SHAKE)
    x0, wide, scale = 4.6, 8.2, 0.075
    order = [("sum", None), ("in step", 1), ("against each other", 2), ("bend", 0)]
    for (name, n), mid in zip(order, (6.35, 4.35, 2.95, 1.75), strict=True):
        c.segment((x0, mid), (x0 + wide, mid), color="light", width=0.7)
        chosen = PARTS if n is None else [PARTS[n]]
        c.path([(x0 + wide * k / 1600, mid + scale * sum(p * math.cos(2 * math.pi * LIGHT * w * SPAN * k / 1600) for w, p in chosen)) for k in range(1601)],
               color=SHAKE if n is None else "ink", width=1.4 if n is None else 1.0)
        c.text((x0 - 0.15, mid), r"\strut " + ("this O-H bond" if n is None else name), pos="left", size="small", gap=0)
    c.segment((x0, 1.1), (x0 + wide, 1.1), width=0.8)
    for t in (0, 100, 200, 300):
        c.segment((x0 + wide * t / SPAN, 1.1), (x0 + wide * t / SPAN, 1.0), width=0.8)
        c.text((x0 + wide * t / SPAN, 0.98), rf"\strut {t}", pos="below", size="small", gap=0)
    c.text((x0 + wide / 2, 0.55), r"\strut time in fs", pos="below", size="small", gap=0)
    says(c, 13.2, 0.25, "computed")
