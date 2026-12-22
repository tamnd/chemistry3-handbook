"""F4, Chapter 6, fig:dep-clay-chain. The home lab: the template, the chain from the side and the chain from the end."""

import math

import numpy as np
from _f4_06 import TETRA, clock, ends, page, polar

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"
CM = 6.0 / 1.53                                     # centimetres of the model for an angstrom of the molecule
assert [round(ends(a) * CM, 1) for a in (0, 60, 180)] == [10.0, 11.5, 15.1]
GREY, STICK = "#B9BEC6", "#B08D57"


@figure("f4-06-clay-chain", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three drawings. A paper template with two lines at 109.5 degrees, each 6.0 cm long, with circles for three balls. The "
            "chain of four clay balls flat on the table with the ends on opposite sides, and the distance d between the middles of the end "
            "balls. The chain seen along the middle toothpick, with paper marks at 0, 60 and 180 degrees behind it.")
def clay_chain(c):
    page(c, FULL, 2.4, low=0.0)
    s = 0.29                                        # centimetres on the page for one of the model
    # the template
    o = np.array([2.1, 2.9])
    c.path([(0.25, 1.35), (3.95, 1.35), (3.95, 4.2), (0.25, 4.2)], closed=True, width=0.7, color="muted", fill="white")
    ab = [o + polar(270 + k * TETRA / 2, 6 * s) for k in (-1, 1)]
    for p in ab:
        c.segment(o, p, width=1.0)
        c.circle(p, 0.26, n=36, width=0.8, color="ink")
    c.circle(o, 0.26, n=36, width=0.8, color="ink")
    c.arc(o, 0.62, 270 - TETRA / 2, 270 + TETRA / 2, color="accent", width=0.9)
    c.text(o + (0, -0.95), "109.5°", color="accent")
    c.text(o + (-1.15, -0.25), "6.0 cm", color="mutedtext")
    c.text((2.1, 0.4), "the template", color="mutedtext")
    # the chain with the ends on opposite sides
    lean = math.radians(180 - TETRA)
    q = [np.array([0.0, 0.0])]
    for a in (lean, 0.0, lean):
        q.append(q[-1] + 6 * s * np.array([math.cos(a), math.sin(a)]))
    q = np.array(q) + (np.array([6.9, 2.9]) - q[-1] / 2)
    for a, b in zip(q, q[1:]):
        c.segment(a, b, color=STICK, width=2.2)
    assert abs(np.linalg.norm(q[3] - q[0]) / s - 15.1) < 0.05
    ph.dimension(c, tuple(q[0]), tuple(q[3]), color="accent", ext=False)
    for k, p in enumerate(q):
        c.circle(p, 0.3, n=40, fill="#C8403B" if k in (0, 3) else GREY, width=0.7)
    c.text((q[0] + q[3]) / 2 + (-0.35, 0.45), "d", color="accent")
    c.text((6.9, 0.4), "from the side, at 180°", color="mutedtext")
    # along the middle toothpick
    o, long = np.array([11.35, 3.2]), 6 * s * math.sin(math.radians(TETRA))
    for a in range(0, 360, 30):
        c.segment(o + clock(a, 1.62), o + clock(a, 1.74), color="muted", width=0.8)
    for a in (0, 60, 180):
        c.text(o + clock(a, 1.98), f"{a}°", color="accent")
    for a, inner in ((60, 0.0), (0, 0.0)):
        p = o + clock(a, 0.8 * long)
        c.segment(o, p, color=STICK, width=2.2)
        c.circle(p, 0.3, n=40, fill="#C8403B", width=0.7)
    c.circle(o, 0.3, n=40, fill=GREY, width=0.7)
    c.text((11.35, 0.4), "from the end, at 60°", color="mutedtext")
