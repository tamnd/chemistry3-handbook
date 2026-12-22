"""F2, Chapter 11, fig:air-thick-glass. The air presses on an empty flask: a round wall, a flat bottom, and a star crack."""

import math

from _f2_11 import GLASS, STEEL, tint
from _f2_11_line import FILL

from chb.figlib import FULL, figure

BAD = "#C0392B"


def push(c, p, a, long=0.62, colour=STEEL):
    """An arrow that ends at p and comes from the direction a in degrees."""
    u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
    c.segment((p[0] + long * u[0], p[1] + long * u[1]), (p[0] + 0.07 * u[0], p[1] + 0.07 * u[1]), color=colour, width=1.2, arrow="->")


@figure("f2-11-thick-glass", size=(FULL, 1.95), kind="drawing",
        alt="Three empty flasks with arrows of the pressing air round them. (a) A round flask with a thick wall. (b) A flask with a thin flat bottom that bends inwards, marked in red. "
            "(c) A round flask with a small star of cracks in its wall, marked in red.")
def glass(c):
    c.view(0, 13.4, 0, 4.93)
    r = 1.3
    for i, letter in enumerate("abc"):
        x, y = 2.2 + 4.5 * i, 2.05
        c.text((x - 2.1, 4.55), f"({letter})", pos="right", gap=0, color="mutedtext")
        if letter != "b":
            c.circle((x, y), r, fill=FILL["vacuum"], color=GLASS, width=2.8)
            c.polygon([(x - 0.27, y + 1.2), (x + 0.27, y + 1.2), (x + 0.27, y + 2.1), (x - 0.27, y + 2.1)], fill=FILL["vacuum"], color=None)
            for a in (0, 30, 150, 180, 210, 240, 270, 300, 330):
                push(c, (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))), a)
        else:
            f = 0.75
            c.polygon([(x - 1.35, f), (x + 1.35, f), (x + 0.27, y + 1.25), (x + 0.27, y + 2.1), (x - 0.27, y + 2.1), (x - 0.27, y + 1.25)], fill=FILL["vacuum"], color=None)
            c.path([(x - 0.27, y + 1.25), (x - 1.35, f + 0.12), (x - 1.25, f)], color=GLASS, width=1.4)
            c.path([(x + 0.27, y + 1.25), (x + 1.35, f + 0.12), (x + 1.25, f)], color=GLASS, width=1.4)
            c.polygon([(x - 1.25 + 0.05 * k, f + 0.32 * math.sin(math.pi * k / 50) ** 2) for k in range(51)] + [(x + 1.25, f - 0.05), (x - 1.25, f - 0.05)], fill="white", color=None)
            c.path([(x - 1.25 + 0.05 * k, f + 0.32 * math.sin(math.pi * k / 50) ** 2) for k in range(51)], color=BAD, width=1.8)
            for u in (-0.8, 0.0, 0.8):
                push(c, (x + u, f + (0.3 if u == 0 else 0.1)), 270, 0.72, BAD if u == 0 else STEEL)
            for k in (0.3, 0.65):
                for s in (-1, 1):
                    p = (x + s * (0.27 + k * 1.08), y + 1.25 - k * (y + 1.25 - f - 0.12))
                    push(c, p, 27 if s > 0 else 153)
        c.path([(x - 0.27, y + 1.25), (x - 0.27, y + 2.1)], color=GLASS, width=2.2 if letter != "b" else 1.4)
        c.path([(x + 0.27, y + 1.25), (x + 0.27, y + 2.1)], color=GLASS, width=2.2 if letter != "b" else 1.4)
        c.rounded_rect(x - 0.42, y + 2.05, x + 0.42, y + 2.35, 0.05, fill=tint(STEEL, 0.4), color=STEEL, width=0.8)
        if letter == "c":
            q = (x + 0.45, y - 0.25)
            for k, a in enumerate((10, 62, 118, 170, 235, 300)):
                d = (0.42, 0.34, 0.45, 0.36, 0.42, 0.33)[k]
                u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
                c.path([q, (q[0] + 0.55 * d * u[0] - 0.04 * u[1], q[1] + 0.55 * d * u[1] + 0.04 * u[0]), (q[0] + d * u[0], q[1] + d * u[1])], color=BAD, width=1.1)

