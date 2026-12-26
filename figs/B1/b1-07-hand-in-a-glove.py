"""B1, Chapter 7, fig:enz-glove. A pocket with three places, and two molecules that are mirror images. The mirror image is computed: two groups on
their places, and the other two of the four change their places. Drawn, not measured."""

import math

from _b1 import PROTEIN, STRUT, WRONG, cross, hook, page, tint
from chb.figlib import FULL, figure

LOW = {"disc": (-1.6, 0.9), "square": (1.45, 0.9), "triangle": (0.05, -0.95)}            # places on the floor
MID, UP = (0.05, -0.1, 1.35), (0.05, -0.1, 2.75)                                              # the middle atom, and the end of the group on top
COLOUR = "#374151"


def flat(shape, u, v, r):
    """The outline of a shape that lies on the floor."""
    if shape == "disc":
        return [(u + r * math.cos(t / 20 * math.pi), v + r * math.sin(t / 20 * math.pi)) for t in range(40)]
    if shape == "square":
        s = 0.88 * r
        return [(u - s, v - s), (u + s, v - s), (u + s, v + s), (u - s, v + s)]
    return [(u + 1.25 * r * math.cos(math.radians(a)), v + 1.25 * r * math.sin(math.radians(a)) - 0.12 * r) for a in (90, 210, 330)]


@figure("b1-07-hand-in-a-glove", size=(FULL, 2.5), kind="structure",
        alt="The same pocket floor twice, with a round, a square and a three-cornered place. On the left a molecule stands with its round, its square "
            "and its three-cornered group on the three places, and the small ball H points up. On the right stands its mirror image. The round and the "
            "square group are on their places, but the three-cornered group points up, and H stands over the empty place.")
def draw(c):
    page(c, FULL, 2.5)
    for k, x0 in enumerate((3.3, 10.05)):
        def at(u, v, z=0.0, x0=x0):
            return x0 + u + 0.35 * v, 2.0 + 0.5 * v + z
        c.polygon([at(-2.5, -1.75), at(2.5, -1.75), at(2.5, 2.1), at(-2.5, 2.1)], fill=tint(PROTEIN, 0.8), color=PROTEIN, width=0.9)
        c.polygon([at(-2.5, -1.75), at(2.5, -1.75), at(2.5, -1.75, -0.35), at(-2.5, -1.75, -0.35)], fill=tint(PROTEIN, 0.6), color=PROTEIN, width=0.9)
        for shape, (u, v) in LOW.items():
            empty = k == 1 and shape == "triangle"
            c.polygon([at(*p) for p in flat(shape, u, v, 0.6)], fill="white", color=WRONG if empty else PROTEIN, width=1.4 if empty else 0.9)
        m = at(*MID)
        order = ("disc", "square", "triangle")
        for shape in order:
            u, v = LOW[shape]
            if k == 1 and shape == "triangle":
                c.segment(m, at(u, v, 0.42), color=COLOUR, width=1.8)
                q = at(u, v, 0.42)
                c.circle(q, 0.2, fill="white", color=COLOUR, width=1.0)
                c.label(q, r"\mathrm{H}", pos="center")
                continue
            c.segment(m, at(u, v), color=COLOUR, width=1.8)
            c.polygon([at(*p) for p in flat(shape, u, v, 0.4)], fill=tint(COLOUR, 0.35), color=COLOUR, width=0.9)
        t = at(*UP)
        c.segment(m, t, color=COLOUR, width=1.8)
        if k == 0:
            c.circle(t, 0.2, fill="white", color=COLOUR, width=1.0)
            c.label(t, r"\mathrm{H}", pos="center")
        else:
            c.polygon([(t[0] + a, t[1] + b) for a, b in flat("triangle", 0, 0, 0.36)], fill=tint(COLOUR, 0.35), color=COLOUR, width=0.9)
        c.circle(m, 0.16, fill=COLOUR, color=COLOUR)
        (hook if k == 0 else cross)(c, x0 - 1.75, 5.75, 0.19)
        c.text((x0 - 1.45, 5.75), STRUT + ("meets all three" if k == 0 else "meets only two"), pos="right", gap=0)
    c.segment((6.72, 1.2), (6.72, 5.9), color="muted", width=0.8, dash="dashed")
