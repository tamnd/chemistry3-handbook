"""O1, Chapter 2, fig:drw-opening. A leaflet with the skeleton of ibuprofen. A hand covers it, and only the corner with the
acid group is free."""

import numpy as np
from _o1_02 import has, page, record, skeleton
from chb.figlib import FULL, figure
from chb.figlib.tikz import MARK

COLOURS = "real"
H = 2.75
DRUG = has(record("ibuprofen"), "acid")
SKIN, EDGE = "#E3B98F", "#7C5A3C"
# the parts of the hand: from, to, half the width
ARM = ((1.6, 1.15, 4.0, 2.0, 0.95),)
PALM = ((4.6, 2.3, 5.9, 2.75, 1.2),)
FINGERS = ((5.9, 1.75, 8.45, 1.92, 0.36), (6.0, 2.5, 8.75, 2.66, 0.38), (6.0, 3.25, 8.6, 3.4, 0.38), (5.9, 3.85, 8.0, 4.12, 0.36),
           (4.6, 3.0, 5.6, 5.1, 0.42))


def capsule(x0, y0, x1, y1, r):
    """The edge of a round bar."""
    a = np.arctan2(y1 - y0, x1 - x0)
    t = np.linspace(-np.pi / 2, np.pi / 2, 25)
    return [(x1 + r * np.cos(a + s), y1 + r * np.sin(a + s)) for s in t] + [(x0 - r * np.cos(a + s), y0 - r * np.sin(a + s)) for s in t]


def near(p, part):
    """Is this point under the bar?"""
    a, b = np.array(part[:2]), np.array(part[2:4])
    t = np.clip((p - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
    return np.hypot(*(p - a - t * (b - a))) < part[4]


@figure("o1-02-opening-corner", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A page of a leaflet for a medicine. A hand lies on the drawing of the molecule. Only the right corner of the drawing is "
            "free: a corner of the chain, a double line to an O, and the letters OH.")
def opening_corner(c):
    page(c, FULL, H)
    c.polygon([(2.2, 0.15), (12.9, 0.15), (12.9, 6.75), (2.2, 6.75)], fill="white", color="muted", width=0.8)
    c.text((7.55, 6.3), r"\strut What this medicine contains", size="small")
    rng = np.random.default_rng(3)
    for y, last in ((5.75, 12.3), (5.4, 11.4), (0.95, 12.3), (0.6, 9.8)):
        x = 2.8
        while x < last:
            w = min(rng.uniform(0.35, 1.1), last - x)
            c.segment((x, y), (x + w, y), color="light", width=2.6)
            x += w + 0.14
    d = skeleton(c, DRUG, (7.6, 3.2), bond=0.86)
    parts = ARM + PALM + FINGERS
    free = [n for n in range(1, 16) if not any(near(d.atom(n), p) for p in parts)]
    assert free == [9, 10, 11, 12, 13], free                    # a corner, a CH3, and the acid group
    for p in ARM + PALM + FINGERS[4:]:
        c.polygon(capsule(*p[:4], p[4] + 0.035), fill=EDGE, color=None, layer=MARK)
    for p in FINGERS[:4]:
        c.polygon(capsule(*p[:4], p[4] + 0.035), fill=EDGE, color=None, layer=MARK)
        c.polygon(capsule(*p), fill=SKIN, color=None, layer=MARK)
    for p in FINGERS[4:] + ARM + PALM:
        c.polygon(capsule(*p), fill=SKIN, color=None, layer=MARK)
    c.polygon([(0.0, 0.0), (2.6, 0.0), (2.75, 0.75), (2.0, 2.75), (0.0, 1.95)], fill="#5B7C99", color="#33506B", width=0.8, layer=MARK)
