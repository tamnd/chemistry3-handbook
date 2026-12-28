"""An octahedron with arrows, for the counts of bands of I3, Chapter 3.

    octa(c, (2.0, 3.0), 0.7, {"up": 1, "down": -1}, sides=SIX)     # one gets longer, one gets shorter
    total(c, (2.0, 1.0), {"up": 1, "down": -1}, 0.7)              # the sum of the arrows

The six ways are up, down, left, right, front and back. A corner in sides is a carbon monoxide (filled), the others are another neighbour L (open).
"""

import math

from _i3 import DISC, EDGE, GIFT, OTHER

from chb.figlib import tint

WAYS = {"up": (0, 1), "down": (0, -1), "right": (1, 0), "left": (-1, 0), "front": (-0.6, -0.5), "back": (0.6, 0.5)}
SPACE = {"up": (0, 0, 1), "down": (0, 0, -1), "right": (0, 1, 0), "left": (0, -1, 0), "front": (1, 0, 0), "back": (-1, 0, 0)}
SIX = tuple(WAYS)
# which corners are carbon monoxide
SHAPE = {"all six": SIX, "one L": ("up", "front", "back", "left", "right"), "trans": ("front", "back", "left", "right"), "cis": ("up", "down", "front", "right"),
         "fac": ("up", "front", "right"), "mer": ("up", "down", "right")}
A, B, D = 0.3989, 0.5839, math.sqrt(0.5)
# the patterns of the model in data/I3/f7-band-counts: place, strength, how far each one swings
TRANS = ((None, 0, dict.fromkeys(("front", "back", "left", "right"), 0.5)), (None, 0, {"front": -0.5, "back": -0.5, "left": 0.5, "right": 0.5}),
         (1820, 2, {"left": -D, "right": D}), (1820, 2, {"front": D, "back": -D}))
CIS = ((1995, 0.32, {"up": B, "down": B, "front": A, "right": A}), (1856, 0.68, {"up": -A, "down": -A, "front": B, "right": B}),
       (1835, 1.0, {"front": -D, "right": D}), (1820, 2, {"up": D, "down": -D}))


def octa(c, p, arm, swing=None, sides=SIX, r=0.13, long=0.62, metal=0.17, hue=GIFT, only=None):
    """The shape at p. swing says for each corner how far it gets longer (more than zero, arrow outward) or shorter (arrow inward)."""
    at = lambda w, s: (p[0] + s * WAYS[w][0], p[1] + s * WAYS[w][1])
    size = lambda w: math.hypot(*WAYS[w])
    order = ("back", "left", "right", "up", "down", "front")
    for w in order:
        if w == "front":
            c.circle(p, metal, fill=DISC, color=EDGE, width=1.0)
        c.segment(at(w, metal / size(w) * 0.9), at(w, arm), color="#7B8797", width=1.6)
        if w in sides:
            c.circle(at(w, arm), r, fill=hue, color=hue, width=1.0)
        else:
            c.circle(at(w, arm), r, fill="white", color=EDGE, width=1.2)
        a = (swing or {}).get(w, 0)
        if abs(a) > 0.01:
            near, far = arm + (r + 0.05) / size(w), arm + (r + 0.05) / size(w) + max(long * abs(a), 0.27 / size(w))
            q = (at(w, near), at(w, far))
            c.arrow(*(q if a > 0 else q[::-1]), color=OTHER, width=1.5)


def total(c, p, swing, long=0.7, width=2.6):
    """The sum of the arrows, from a dot at p."""
    s = [sum(a * SPACE[w][k] for w, a in swing.items()) for k in range(3)]
    e = (s[1] + 0.6 * s[0] * -1, s[2] - 0.5 * s[0])
    if math.hypot(*e) > 0.05:
        c.arrow((p[0] - e[0] * long / 2, p[1] - e[1] * long / 2), (p[0] + e[0] * long / 2, p[1] + e[1] * long / 2), color=OTHER, width=width)
    else:
        c.circle(p, 0.07, fill=tint(OTHER, 0.3), color=OTHER, width=1.0)
    return math.sqrt(sum(u * u for u in s))


def check():
    for shape in (TRANS, CIS):
        for k, (_, strength, swing) in enumerate(shape):
            assert abs(sum(a * a for a in swing.values()) - 1) < 1e-3
            s = [sum(a * SPACE[w][i] for w, a in swing.items()) for i in range(3)]
            assert abs(sum(u * u for u in s) - strength) < 0.005, (k, s)
            for _, _, other in shape[:k]:
                assert abs(sum(a * other.get(w, 0) for w, a in swing.items())) < 1e-3
    print("the patterns of the octahedra: checked")


if __name__ == "__main__":
    check()
