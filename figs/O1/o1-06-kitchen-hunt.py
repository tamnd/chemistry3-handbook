"""O1, Chapter 6, fig:mir-kitchen. Twelve of the thirty things of the hunt, with the numbers of the list."""

import math

import numpy as np
from _o1_06 import STEEL, cup, glove, page, polar, spoon, tint, words

from chb.figlib import FULL, figure, physics

COLOURS = "real"


def helix(c, x, y0, y1, r, turns, colour, width, r1=None):
    """A winding that rises to the right on its front, as a corkscrew and most screws do. r1 is the radius at the upper end."""
    r1 = r if r1 is None else r1
    t = np.linspace(0, turns, int(40 * turns) + 1)
    px = [x + (r + (r1 - r) * k / turns) * math.cos(2 * math.pi * k) for k in t]
    py = [y0 + (y1 - y0) * k / turns for k in t]
    front = [math.sin(2 * math.pi * k + 1e-6) < 0 for k in t]
    for want, shade in ((False, "#7B8794"), (True, colour)):
        run = []
        for a, b, k in zip(px, py, front):
            if k == want:
                run.append((a, b))
            elif len(run) > 1:
                c.path(run, color="ink", width=width + 1.4)
                c.path(run, color=shade, width=width)
                run = []
            else:
                run = []
        if len(run) > 1:
            c.path(run, color="ink", width=width + 1.4)
            c.path(run, color=shade, width=width)


def corkscrew(c, x, y):
    c.segment((x, y + 1.05), (x, y + 1.85), color="ink", width=3.4)
    helix(c, x, y + 0.1, y + 1.1, 0.17, 4, STEEL, 1.6, 0.17)
    c.rounded_rect(x - 0.62, y + 1.72, x + 0.62, y + 2.0, 0.13, fill="#B08A55", color="ink", width=0.9)


def wine_glass(c, x, y):
    c.path([(x - 0.5, y + 2.0), (x - 0.52, y + 1.5), (x - 0.35, y + 1.1), (x, y + 0.95), (x + 0.35, y + 1.1), (x + 0.52, y + 1.5), (x + 0.5, y + 2.0)],
           fill="#F4F7FA", color="ink", width=1.1)
    physics.ellipse(c, (x, y + 2.0), 0.5, 0.09, fill="white", color="ink", width=1.0)
    c.segment((x, y + 0.95), (x, y + 0.12), color="ink", width=1.8)
    physics.ellipse(c, (x, y + 0.1), 0.42, 0.09, fill="#F4F7FA", color="ink", width=1.0)


def bowl(c, x, y):
    c.path([(x - 0.85, y + 1.2)] + [tuple(np.array([x, y + 1.2]) + (0.85 * math.cos(a), 0.95 * math.sin(a))) for a in np.linspace(math.pi, 2 * math.pi, 40)],
           closed=True, fill="#EEF2F6", color="ink", width=1.1)
    physics.ellipse(c, (x, y + 1.2), 0.85, 0.2, fill="white", color="ink", width=1.1)


def pasta(c, x, y):
    helix(c, x, y + 0.1, y + 1.95, 0.24, 3.5, "#EBC46A", 5.0)


def snail(c, x, y):
    """A shell with its opening at the right, as nearly all shells have it."""
    for k, (r, h) in enumerate(((0.72, 0.62), (0.52, 1.12), (0.34, 1.5), (0.18, 1.78))):
        physics.ellipse(c, (x - 0.02 * k, y + h), r, 0.52 * r + 0.08, fill="#D9B98A" if k % 2 == 0 else "#C79F68", color="ink", width=0.9)
    pts = [np.array([x + 0.36, y + 0.48]) + (0.3 * math.cos(a) + 0.08 * math.sin(a), 0.46 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)]
    c.path([tuple(p) for p in pts], closed=True, fill="#F6EBDA", color="ink", width=1.0)


def nut(c, x, y):
    o = np.array([x, y + 1.0])
    c.path([tuple(o + polar(60 * k, 0.8)) for k in range(6)], closed=True, fill=STEEL, color="ink", width=1.1)
    c.circle(tuple(o), 0.4, n=50, fill="white", color="ink", width=1.1)


def spring(c, x, y):
    helix(c, x, y + 0.1, y + 1.9, 0.4, 6, STEEL, 2.0)


def dice(c, x, y):
    """A cube on its corner view: 1 on the upper face, 2 on the right one and 3 on the left one."""
    o, s = np.array([x, y + 0.95]), 0.82                  # the corner that is nearest to the reader
    a, b, up = s * polar(-30 + 60), s * polar(210 - 60), np.array([0, -s])
    for e, f, shade, dots in ((a, up, "#F4F4F0", (0.27, 0.73)), (b, up, "#DADAD4", (0.25, 0.5, 0.75)), (a, b, "white", (0.5,))):
        c.path([tuple(o), tuple(o + e), tuple(o + e + f), tuple(o + f)], closed=True, fill=shade, color="ink", width=1.0)
        for k in dots:
            c.circle(tuple(o + k * e + k * f), 0.075, n=20, fill="ink", color=None)


def ladder(c, x, y):
    for s in (-1, 1):
        c.segment((x + 0.36 * s, y + 0.05), (x + 0.3 * s, y + 2.05), color="ink", width=4.4)
        c.segment((x + 0.36 * s, y + 0.07), (x + 0.3 * s, y + 2.03), color="#C79F68", width=2.8)
    for k in range(5):
        c.segment((x - 0.3, y + 0.3 + 0.36 * k), (x + 0.3, y + 0.3 + 0.36 * k), color="ink", width=2.6)


THINGS = [(1, "plain mug", lambda c, x, y: cup(c, x - 0.12, y + 0.1, 1.25)), (3, "teaspoon", lambda c, x, y: spoon(c, x, y + 0.05, 1.02)),
          (5, "corkscrew", corkscrew), (8, "wine glass", wine_glass), (9, "plain bowl", bowl), (10, "pasta spiral", pasta),
          (11, "snail shell", snail), (14, "glove", lambda c, x, y: glove(c, x + 0.1, y + 0.05, 1, 0.98)), (18, "metal nut", nut), (19, "spring", spring),
          (22, "dice", dice), (24, "ladder", ladder)]


@figure("o1-06-kitchen-hunt", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Twelve things with their numbers: a plain mug, a teaspoon, a corkscrew, a wine glass, a plain bowl, a pasta spiral, a snail shell, a glove, a "
            "hexagonal nut, a spring, a dice with 1, 2 and 3 to be seen, and a ladder.")
def hunt(c):
    page(c, FULL, 2.7)
    for k, (number, name, draw) in enumerate(THINGS):
        x, y = 1.18 + 2.22 * (k % 6), 4.25 - 3.4 * (k // 6)
        c.rounded_rect(x - 1.05, y - 0.72, x + 1.05, y + 2.45, 0.1, fill=tint("#64748B", 0.93), color=None, layer=0)
        draw(c, x, y)
        words(c, x, y - 0.4, rf"\small {number} {name}")
