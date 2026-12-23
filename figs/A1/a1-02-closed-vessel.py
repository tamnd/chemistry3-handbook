"""A1, Chapter 2, fig:sep-closed-vessel. A closed vessel for hot acid, cut open, and the ring of vessels in its oven."""

import math

from _a1_02 import ANALYTE, STRUT, TITRANT, box, lines, page

from chb.figlib import FULL, figure

H = 2.75
JACKET, LINER = "#9CA3AF", "#F3F4F6"


@figure("a1-02-closed-vessel", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Left: a thick vessel cut open. From outside to inside it has a strong jacket, an inner cup of fluoropolymer, and acid with the sample. The lid is held down by a "
            "frame, and a relief valve sits in it. Right: ten such vessels from above, in a ring in an oven behind a steel door.")
def vessel(c):
    page(c, FULL, H)
    x = 5.2
    box(c, x - 1.45, 0.45, x + 1.45, 4.6, fill=JACKET, color="#374151", width=1.2)
    box(c, x - 1.0, 0.85, x + 1.0, 4.6, fill=LINER, color="#374151", width=1.0)
    box(c, x - 0.72, 1.12, x + 0.72, 4.6, fill="white", color="#374151", width=0.8)
    box(c, x - 0.7, 1.14, x + 0.7, 2.3, fill="#FBE7C6", color=None)
    c.segment((x - 0.7, 2.3), (x + 0.7, 2.3), color=TITRANT, width=1.0)
    for u, v in ((-0.4, 1.3), (-0.05, 1.45), (0.3, 1.28), (0.1, 1.9), (-0.3, 1.85)):
        c.circle((x + u, v), 0.07, n=16, fill="#7FB069", color="#3F6B2E", width=0.5)
    box(c, x - 1.45, 4.6, x + 1.45, 5.1, fill=LINER, color="#374151", width=1.0)
    box(c, x - 1.85, 5.1, x + 1.85, 5.5, fill="#6B7280", color="#374151", width=1.0)
    for s in (-1.7, 1.7):
        c.segment((x + s, 0.3), (x + s, 5.1), color="#6B7280", width=3.4)
    box(c, x - 1.85, 0.05, x + 1.85, 0.42, fill="#6B7280", color="#374151", width=1.0)
    c.path([(x + 0.4, 4.6), (x + 0.4, 6.0)], color="#374151", width=3.0)
    c.path([(x + 0.4, 4.6), (x + 0.4, 6.0)], color="white", width=1.4)
    box(c, x + 0.15, 5.95, x + 0.65, 6.3, fill="#FCA5A5", color="#BE123C", width=1.0)
    for y, t, to in ((5.3, "a frame holds the lid", x - 1.85), (3.6, "strong jacket", x - 1.25), (2.85, "cup of fluoropolymer", x - 0.86), (1.65, "acid and sample", x - 0.5)):
        c.text((2.95, y), STRUT + t, pos="left")
        c.segment((3.0, y), (to, y), color="ink", width=0.7)
        c.circle((to, y), 0.05, n=14, fill="ink", color=None)
    c.text((x + 0.95, 6.15), STRUT + "relief valve", pos="right", color="#BE123C")
    a, b, r = 10.7, 3.1, 1.65
    box(c, a - 2.35, b - 2.35, a + 2.35, b + 2.35, fill="#F8FAFC", color="#374151", width=2.2)
    box(c, a - 2.35, b - 2.62, a + 2.35, b - 2.35, fill="#6B7280", color="#374151", width=1.0)
    c.circle((a, b), 2.12, n=80, fill="white", color="muted", width=0.9)
    for k in range(10):
        t = 2 * math.pi * k / 10
        c.circle((a + r * math.cos(t), b + r * math.sin(t)), 0.36, n=36, fill=JACKET, color="#374151", width=0.9)
        c.circle((a + r * math.cos(t), b + r * math.sin(t)), 0.18, n=28, fill="#FBE7C6", color="#374151", width=0.7)
    lines(c, a, b, ("ten vessels", "from above"), color="mutedtext")
    c.text((a, 0.2), STRUT + "door of steel", color="mutedtext")
    assert ANALYTE
